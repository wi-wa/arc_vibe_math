#!/usr/bin/env python3
"""Convert PDFs to markdown with marker, keeping mathematics as LaTeX.

Usage (from the repository root):
    tools/py tools/pdf2md.py PAPER.pdf [MORE.pdf ...] [-o OUTDIR] [--mode balanced|fast]
                             [--server URL] [--pages RANGE]

For each PDF it writes OUTDIR/<name>.md and, if the PDF has figures, OUTDIR/<name>_images/.
OUTDIR defaults to the folder of each PDF, so pass -o to write into your own directory.
Every page starts with a comment `<!-- page N -->`, counting from 1 as a PDF viewer does.

Modes:
  balanced (default)  Text of born-digital pages comes from the PDF. Pages with math,
                      tables or scans go to the Surya OCR vision model, served by vLLM on
                      a GPU. Unless --server gives the URL of a running server
                      (http://host:port/v1), one is started on the least busy GPU for this
                      command and stopped at the end. Startup takes a few minutes, so
                      convert several PDFs in one command. If no GPU is free, falls back to
                      fast mode.
  fast                No GPU, no server: math is read by a small ONNX model on the CPU.
                      Takes seconds, but displayed equations are sometimes garbled.

--pages takes 0-based pages, for example "0-4,10".
"""
import argparse
import atexit
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

TOOLS = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(TOOLS, ".cache")
VLLM = os.path.join(TOOLS, ".venv-vllm", "bin", "vllm")
CHECKPOINT = "datalab-to/surya-ocr-2.5"
# Server settings follow surya's own vLLM launcher for an 80 GB A100, using half the GPU memory.
VLLM_ARGS = [
    "--dtype", "bfloat16", "--max-model-len", "24576", "--max-num-seqs", "104",
    "--max-num-batched-tokens", "16384", "--gpu-memory-utilization", "0.5",
    "--enable-prefix-caching",
    "--mm-processor-kwargs", json.dumps({"min_pixels": 3136, "max_pixels": 6291456}),
]
MIN_FREE_MIB = 45000

# Model files and marker's font were downloaded into tools/.cache by setup.sh. Always read them
# from there, whatever caches the calling environment names. Anything the libraries write while
# running (onnxruntime keeps a database there) goes to a temporary directory instead, so a run
# never writes into tools/.
os.environ["HF_HOME"] = os.path.join(CACHE, "huggingface")
os.environ["FONT_DIR"] = os.path.join(CACHE, "datalab", "marker", "fonts")
RUN_CACHE = tempfile.mkdtemp(prefix="pdf2md-cache-")
atexit.register(shutil.rmtree, RUN_CACHE, True)
os.environ["XDG_CACHE_HOME"] = RUN_CACHE


def log(message):
    print("pdf2md: " + message, file=sys.stderr, flush=True)


def pick_gpu():
    """Index of the idle GPU with the most free memory, or None."""
    try:
        out = subprocess.run(
            ["nvidia-smi", "--query-gpu=index,memory.used,memory.total,utilization.gpu",
             "--format=csv,noheader,nounits"],
            stdout=subprocess.PIPE, universal_newlines=True, timeout=30, check=True).stdout
    except Exception:
        return None
    best = None
    for line in out.strip().splitlines():
        index, used, total, util = [int(x.strip()) for x in line.split(",")]
        free = total - used
        if free >= MIN_FREE_MIB and util < 10 and (best is None or free > best[1]):
            best = (index, free)
    return None if best is None else best[0]


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def healthy(url):
    try:
        with urllib.request.urlopen(url + "/health", timeout=5) as r:
            return r.status == 200
    except Exception:
        return False


def has_mtp_head():
    """Surya's launcher turns on speculative decoding when the checkpoint has an MTP head."""
    from huggingface_hub import hf_hub_download
    try:
        with open(hf_hub_download(CHECKPOINT, "config.json", local_files_only=True)) as f:
            config = json.load(f)
    except Exception:
        return False
    for c in (config, config.get("text_config") or {}):
        for key in ("num_nextn_predict_layers", "mtp_num_hidden_layers"):
            if isinstance(c.get(key), int) and c.get(key) > 0:
                return True
    return False


def start_server():
    """Start vLLM with the Surya model on a free GPU; return its /v1 URL or None."""
    if not os.path.exists(VLLM):
        log("tools/.venv-vllm is missing, so balanced mode is unavailable")
        return None
    gpu = pick_gpu()
    if gpu is None:
        log("no idle GPU with %d MiB free" % MIN_FREE_MIB)
        return None
    scratch = tempfile.mkdtemp(prefix="pdf2md-vllm-")
    port = free_port()
    env = dict(os.environ)
    env.update({
        "CUDA_VISIBLE_DEVICES": str(gpu),
        "HF_HUB_OFFLINE": "1",
        # FlashInfer's sampler is compiled at startup, which fails with this system's gcc 8.5;
        # vLLM's PyTorch sampler needs no compiler.
        "VLLM_USE_FLASHINFER_SAMPLER": "0",
        # Compilation caches are written per run, never into tools/.
        "VLLM_CACHE_ROOT": os.path.join(scratch, "vllm"),
        "XDG_CACHE_HOME": os.path.join(scratch, "cache"),
        "TRITON_CACHE_DIR": os.path.join(scratch, "triton"),
        "TORCHINDUCTOR_CACHE_DIR": os.path.join(scratch, "inductor"),
    })
    cmd = [VLLM, "serve", CHECKPOINT, "--served-model-name", CHECKPOINT,
           "--host", "127.0.0.1", "--port", str(port)] + VLLM_ARGS
    if has_mtp_head():
        cmd += ["--speculative-config", json.dumps({"method": "mtp", "num_speculative_tokens": 2})]
    log_path = os.path.join(scratch, "vllm.log")
    log("starting vLLM on GPU %d, port %d (log: %s)" % (gpu, port, log_path))
    with open(log_path, "w") as log_file:
        proc = subprocess.Popen(cmd, env=env, stdout=log_file, stderr=subprocess.STDOUT,
                                start_new_session=True)

    def stop():
        if proc.poll() is None:
            os.killpg(proc.pid, signal.SIGTERM)
            try:
                proc.wait(60)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
        shutil.rmtree(scratch, ignore_errors=True)

    atexit.register(stop)
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, lambda *_: sys.exit(1))

    url = "http://127.0.0.1:%d" % port
    deadline = time.time() + 1200
    while time.time() < deadline:
        if healthy(url):
            log("vLLM is ready")
            return url + "/v1"
        if proc.poll() is not None:
            break
        time.sleep(5)
    with open(log_path) as f:
        tail = f.read()[-3000:]
    log("vLLM did not start; last lines of its log:\n" + tail)
    stop()
    return None


def tidy(markdown, stem, images, name):
    """Page markers as comments, image links into <stem>_images/, a provenance line on top."""
    markdown = re.sub(r"\{(\d+)\}-{48}", lambda m: "<!-- page %d -->" % (int(m.group(1)) + 1), markdown)
    for image in images:
        markdown = markdown.replace("](%s)" % image, "](%s_images/%s)" % (stem, image))
    return "<!-- Converted from %s by tools/pdf2md.py. -->\n\n%s\n" % (name, markdown.strip())


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("pdfs", nargs="+")
    parser.add_argument("-o", "--outdir")
    parser.add_argument("--mode", choices=("balanced", "fast"), default="balanced")
    parser.add_argument("--server", help="URL of a running Surya vLLM server, ending in /v1")
    parser.add_argument("--pages", help="0-based page range, e.g. 0-4,10")
    args = parser.parse_args()
    for pdf in args.pdfs:
        if not os.path.isfile(pdf):
            parser.error("no such file: %s" % pdf)

    mode = args.mode
    if mode == "balanced":
        url = args.server or start_server()
        if url:
            os.environ["SURYA_INFERENCE_URL"] = url
            os.environ["SURYA_INFERENCE_BACKEND"] = "vllm"
            os.environ.setdefault("SURYA_INFERENCE_PARALLEL", "64")
        else:
            log("falling back to fast mode")
            mode = "fast"

    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    from marker.config.parser import ConfigParser  # imported after the environment is set
    from marker.converters.pdf import PdfConverter
    from marker.models import create_model_dict
    from marker.output import text_from_rendered

    config = {"output_format": "markdown", "mode": mode, "paginate_output": True, "disable_tqdm": True}
    if args.pages:
        config["page_range"] = args.pages
    config_parser = ConfigParser(config)
    converter = PdfConverter(
        config=config_parser.generate_config_dict(),
        artifact_dict=create_model_dict(no_server=(mode == "fast")),
        processor_list=config_parser.get_processors(),
        renderer=config_parser.get_renderer(),
    )

    failures = 0
    for pdf in args.pdfs:
        outdir = args.outdir or os.path.dirname(os.path.abspath(pdf))
        stem = os.path.splitext(os.path.basename(pdf))[0]
        start = time.time()
        try:
            text, _, images = text_from_rendered(converter(pdf))
        except Exception as exc:  # keep going with the other PDFs
            failures += 1
            log("FAILED %s: %r" % (pdf, exc))
            continue
        os.makedirs(outdir, exist_ok=True)
        if images:
            image_dir = os.path.join(outdir, stem + "_images")
            os.makedirs(image_dir, exist_ok=True)
            for name, image in images.items():
                image.save(os.path.join(image_dir, name))
        with open(os.path.join(outdir, stem + ".md"), "w", encoding="utf-8") as f:
            f.write(tidy(text, stem, images, os.path.basename(pdf)))
        log("%s -> %s (%d images, %.0f s, %s mode)"
            % (pdf, os.path.join(outdir, stem + ".md"), len(images), time.time() - start, mode))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
