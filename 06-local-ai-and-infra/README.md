🌐 **English** | [한국어 (Korean)](README.ko.md)

# 🖥️ Local AI, Serving & Infrastructure

> Local LLM inference & fine-tuning engines, LLM gateways, ultra-light edge models, document parsing/OCR, and agent sandboxes

[🏠 Back to Home](../README.md) · [🔍 Interactive Web Search](https://godstale.github.io/Agent-Toolbox/?lang=en&cat=06-local-ai-and-infra) · [📂 Search in GitHub](https://github.com/godstale/Agent-Toolbox/search?q=path%3A06-local-ai-and-infra)

**46 tools** listed · Last updated: `2026-12-18` · ⭐ GitHub stars as of `2026-12-19`

## Subcategories

- [Local LLM Inference & Fine-Tuning Engines](#local-llm-inference-fine-tuning-engines) (28)
- [LLM Gateways & Ultra-Light Edge Models](#llm-gateways-ultra-light-edge-models) (5)
- [Document Parsing & OCR](#document-parsing-ocr) (4)
- [Agent Sandboxes & OS Utilities](#agent-sandboxes-os-utilities) (9)

## Local LLM Inference & Fine-Tuning Engines

| Name | Description | Type | ⭐ Stars | URL |
|---|---|---|---:|---|
| **llama.cpp** | Standard C/C++ inference engine for fast, quantized local LLM execution using the GGUF format. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 139.8k | [github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) |
| **vLLM** | High-throughput production LLM serving engine powered by PagedAttention. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 99.1k | [github.com/vllm-project/vllm](https://github.com/vllm-project/vllm) |
| **Strata** | Local inference engine optimized for running ultra-large Mixture-of-Experts (MoE) models on consumer hardware. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 66.1k | [github.com/Niko1221/Strata](https://github.com/Niko1221/Strata) |
| **Colibri** | C-based tiered MoE inference engine (Apache-2.0) that keeps frequently used experts on the GPU (CUDA, Vulkan) and spills less-used ones to RAM and NVMe SSD. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=1155)) | `Framework/Harness` | 57.2k | [github.com/JustVugg/colibri](https://github.com/JustVugg/colibri) |
| **AirLLM** | Python library loading one model layer at a time to run large LLMs on low-VRAM GPUs. | `Library` | 44.5k | [github.com/lyogavin/airllm](https://github.com/lyogavin/airllm) |
| **FreeToken** | Fast local inference engine keeping hot weights on GPU so 8GB NVIDIA Linux laptops can run large local coding models. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=1155)) | `Framework/Harness` | 18.1k | [github.com/FlashML-org/FreeToken](https://github.com/FlashML-org/FreeToken) |
| **Unsloth** | Open-source fine-tuning library accelerating local LLM training while cutting GPU memory usage. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=848)) | `Library` | 84.7k | [github.com/unslothai/unsloth](https://github.com/unslothai/unsloth) |
| **Open WebUI** | Self-hosted ChatGPT-style web interface for local and API models with real-time voice conversation support. | `App` | 161.5k | [github.com/open-webui/open-webui](https://github.com/open-webui/open-webui) |
| **ggml** | Foundational C/C++ tensor library for machine learning and quantization that powers llama.cpp and local LLM runtimes. | `Library` | 16.4k | [github.com/ggml-org/ggml](https://github.com/ggml-org/ggml) |
| **FlashAttention** | Open-source kernel library that tiles attention in on-chip GPU memory (SRAM) to cut the memory I/O bottleneck of exact attention. ([Deep Dive (KR)](https://godstale.mycafe24.com/llm-attention-mechanisms-evolution/)) | `Library` | 25.5k | [github.com/Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) |
| **DeepSeek-V3** | Open-weight Mixture-of-Experts language model that uses Multi-Head Latent Attention (MLA) to sharply reduce KV cache memory. ([Deep Dive (KR)](https://godstale.mycafe24.com/llm-attention-mechanisms-evolution/)) | `Model` | 105k | [github.com/deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) |
| **Qwen4-35B-A3B** | Alibaba Qwen team's Apache 2.0 open-weight, natively multimodal sparse MoE model with a 1M-token context (35B body, 3B active, 20B n-gram embeddings, 2B MTP). ([Deep Dive (KR)](https://godstale.mycafe24.com/qwen4-35b-a3b-open-weights-exl3-looped-recurrent-depth/)) | `Model` | - | [huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| **Qwen4-35B-A3B-EXL3-16GB** | ExLlamaV3 quantization of Qwen4-35B-A3B at 2.67bpw (12.99GiB) that leaves KV-cache headroom to run on a 16GB VRAM GPU. ([Deep Dive (KR)](https://godstale.mycafe24.com/qwen4-35b-a3b-open-weights-exl3-looped-recurrent-depth/)) | `Model` | - | [huggingface.co/Mia-AiLab/Qwen4-35B-A3B-...](https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB) |
| **Looped-Qwen4-35B-A3B (v2.2)** | 24.4MB Zero-LoRA recurrent-depth adapter (MIT) that freezes the Qwen4-35B-A3B base and loops layers L12-L27 to cut thinking tokens in structured planning and code-fix tasks. ([Deep Dive (KR)](https://godstale.mycafe24.com/qwen4-35b-a3b-open-weights-exl3-looped-recurrent-depth/)) | `Tool/CLI` | - | [huggingface.co/sliderforthewin/Looped-Q...](https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B) |
| **oMLX** | Apple Silicon-only local LLM inference server (Apache-2.0) with continuous batching and RAM-plus-SSD tiered caching, managed from the macOS menu bar. ([Deep Dive (KR)](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `Tool/CLI` | 26k | [github.com/jundot/omlx](https://github.com/jundot/omlx) |
| **Magnitude** | Rust local inference engine (Apache-2.0) that spreads large MoE weights across GPU, system RAM, and NVMe SSD so open models larger than memory run on ordinary PCs and Macs (speed claims are the vendor's own). ([Deep Dive (KR)](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `Tool/CLI` | 22.6k | [github.com/magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) |
| **Basalt** | Local LLM inference engine (MIT) tuned specifically for NVIDIA Blackwell GPUs (RTX 50 series, DGX Spark); benchmark figures are the author's own. ([Deep Dive (KR)](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `Tool/CLI` | 8.5k | [github.com/jesdga95/basalt](https://github.com/jesdga95/basalt) |
| **Project Maya** | MIT local inference package running very large MoE models on anything from one 8GB GPU up to 16 GPUs, with its own quantization tiers and a web dashboard. ([Deep Dive (KR)](https://godstale.mycafe24.com/local-ai-inference-engines-comparison-2026-guide/)) | `Framework/Harness` | 4.2k | [github.com/mw00/project-maya](https://github.com/mw00/project-maya) |
| **DwarfStar (ds4)** | Local inference engine written in C by Redis creator antirez, focused on DeepSeek V4 and GLM-5 (Metal, CUDA, ROCm, and two-Mac RDMA; MIT). ([Deep Dive (KR)](https://godstale.mycafe24.com/local-ai-inference-engines-comparison-2026-guide/)) | `Framework/Harness` | 24.8k | [github.com/antirez/ds4](https://github.com/antirez/ds4) |
| **TensorFold** | Apache-2.0 inference engine shipped as a single Zig binary (no Python or MLX) with Metal, CUDA, and ROCm kernels and exact speculative decoding. ([Deep Dive (KR)](https://godstale.mycafe24.com/local-ai-inference-engines-comparison-2026-guide/)) | `Framework/Harness` | 2.8k | [github.com/ashhart/TensorFold](https://github.com/ashhart/TensorFold) |
| **Qwen4-35B-A3B GSQ-RCO GGUF** | Apache-2.0 model repo where ISTA-DASLab compresses Qwen4-35B-A3B to 2.75-4.50-bit GGUF with non-uniform GSQ and RCO quantization, plus BF16 n-gram SSD offloading. ([Deep Dive (KR)](https://godstale.mycafe24.com/qwen4-35b-a3b-gsq-rco-3-25bit-16gb-vram-local-guide/)) | `Model` | - | [huggingface.co/ISTA-DASLab/Qwen4-35B-A3...](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |
| **GSQ (Gumbel-Softmax Quantization)** | Apache-2.0 post-training quantization toolkit that jointly learns per-coordinate grid assignments and group scales to cut accuracy loss at 1-3 bits, compatible with INT kernels and GGUF K-Quants. ([Deep Dive (KR)](https://godstale.mycafe24.com/qwen4-35b-a3b-gsq-rco-3-25bit-16gb-vram-local-guide/)) | `Tool/CLI` | 187 | [github.com/IST-DASLab/GSQ](https://github.com/IST-DASLab/GSQ) |
| **RCO (Riemannian Constrained Optimization)** | Apache-2.0 optimization tool that allocates quantization bits and pruning per tensor by sensitivity while meeting an exact target file-size budget. ([Deep Dive (KR)](https://godstale.mycafe24.com/qwen4-35b-a3b-gsq-rco-3-25bit-16gb-vram-local-guide/)) | `Tool/CLI` | 106 | [github.com/IST-DASLab/RCO](https://github.com/IST-DASLab/RCO) |
| **Unsloth Qwen4-35B-A3B GGUF** | Unsloth's GGUF quantizations of Qwen4-35B-A3B for local inference (Apache-2.0, 36M+ Hugging Face downloads). ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=1201)) | `Model` | - | [huggingface.co/unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **loopedqwen** | Repo with the code, benchmark evidence, and reproduction steps for the Looped Qwen4 experiment that re-runs middle layers of Qwen4-35B-A3B (MIT; the repo description still carries the earlier Qwen3.8 MLX experiment name). ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=1201)) | `Tool/CLI` | 576 | [github.com/jasontitus/loopedqwen](https://github.com/jasontitus/loopedqwen) |
| **Amazon Ergo** | Amazon FMR's open-weight MoE model for software engineering and agentic work (1.1T parameters, 55B active, 1M-token context; MXFP4 is about 626GB under a custom license, so personal local use is impractical). ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=1198)) | `Model` | - | [huggingface.co/Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) |
| **Amperite** | MIT-licensed local LLM engine porting the Blackwell-only Basalt inference engine to NVIDIA Ampere (sm_86: RTX 3060-3090 Ti, A2000-A6000), with .basalt packs and a multi-GPU peer mode. ([Deep Dive (KR)](https://godstale.mycafe24.com/qwen4-35b-a3b-rtx30-amperite-basalt-local-guide/)) | `Tool/CLI` | 56 | [github.com/Artiik373/amperite](https://github.com/Artiik373/amperite) |
| **Basalt-Ada** | MIT-licensed community fork of jesdga95/basalt that adds NVIDIA Ada Lovelace (RTX 40 series) support to the local LLM engine. ([Deep Dive (KR)](https://godstale.mycafe24.com/qwen4-35b-a3b-rtx30-amperite-basalt-local-guide/)) | `Tool/CLI` | 27 | [github.com/ilfarpro/basalt-ada](https://github.com/ilfarpro/basalt-ada) |

## LLM Gateways & Ultra-Light Edge Models

| Name | Description | Type | ⭐ Stars | URL |
|---|---|---|---:|---|
| **OmniRoute** | MIT-licensed open-source LLM gateway routing hundreds of models behind a single unified API endpoint. | `Tool/CLI` | 95k | [github.com/cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) |
| **freellmapi** | Community directory cataloging 34 free-tier LLM providers and 600+ endpoints for personal experimentation. | `Resource/Guide` | 67k | [github.com/tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) |
| **Cactus Compute (Needle & Mirage)** | Ultra-light edge AI suite featuring a 14MB tool-calling model (Needle) and a 22MB single-pass vision/OCR model (Mirage). | `Model` | 15.5k | [github.com/cactus-compute/cactus](https://github.com/cactus-compute/cactus) |
| **Magpie (yetone/magpie)** | Open-source local gateway pooling multiple AI coding subscriptions (Claude, ChatGPT, Copilot, etc.) with automatic quota fallback. | `Tool/CLI` | 50.4k | [github.com/yetone/magpie](https://github.com/yetone/magpie) |
| **SubQ Savant** | Ultra-long-context AI model capable of reading and reasoning over up to 4 million tokens in a single pass. | `Model` | - | [subq.ai/introducing-subq-savant](https://subq.ai/introducing-subq-savant) |

## Document Parsing & OCR

| Name | Description | Type | ⭐ Stars | URL |
|---|---|---|---:|---|
| **MarkItDown (Microsoft)** | Fast Microsoft utility converting PDF, Word, Excel, and PowerPoint files into clean LLM-friendly Markdown. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=867)) | `Tool/CLI` | 202.7k | [github.com/microsoft/markitdown](https://github.com/microsoft/markitdown) |
| **Docling (IBM)** | IBM's open-source document parsing library with strong accuracy on complex tables and scanned PDFs. | `Library` | 72.2k | [github.com/docling-project/docling](https://github.com/docling-project/docling) |
| **PaddleOCR (PaddleOCR-VL)** | Open-source multilingual OCR engine excelling at scans, tables, flowcharts, and photographed numbers. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=855)) | `Library` | 94.7k | [github.com/PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) |
| **MinerU 2.5** | Open-source PDF and academic paper OCR tool extracting formulas and tables cleanly into Markdown. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=855)) | `Tool/CLI` | 85.4k | [github.com/opendatalab/MinerU](https://github.com/opendatalab/MinerU) |

## Agent Sandboxes & OS Utilities

| Name | Description | Type | ⭐ Stars | URL |
|---|---|---|---:|---|
| **NVIDIA OpenShell** | Open-source policy-based sandbox from NVIDIA isolating agent file, process, network, and credential access. | `Tool/CLI` | 22.6k | [github.com/NVIDIA/OpenShell](https://github.com/NVIDIA/OpenShell) |
| **CubeSandbox** | Ultra-lightweight sandbox from Tencent Cloud for safely isolating AI agent code execution. | `Tool/CLI` | 13.7k | [github.com/TencentCloud/CubeSandbox](https://github.com/TencentCloud/CubeSandbox) |
| **Flue** | Lightweight open-source sandbox environment for safe automated agent execution. | `Tool/CLI` | 8.7k | [github.com/withastro/flue](https://github.com/withastro/flue) |
| **Omarchy v4.0** | Developer-focused Arch Linux distribution maintained by Basecamp's Omacom foundation. | `App` | 48.7k | [github.com/omacom/omarchy](https://github.com/omacom/omarchy) |
| **Hyprland** | Dynamic tiling Wayland compositor for Linux with smooth animations and flexible layouts. | `App` | 41k | [github.com/hyprwm/Hyprland](https://github.com/hyprwm/Hyprland) |
| **OpenLogi** | Lightweight open-source Rust alternative to Logitech Options+ for mouse and keyboard configuration. | `App` | 27.2k | [github.com/AprilNEA/OpenLogi](https://github.com/AprilNEA/OpenLogi) |
| **DiscImageStudio** | Open-source C# tool that converts artwork into optical disc data for etching visible images onto CD/DVD/BD-R surfaces. | `App` | 12.1k | [github.com/JiaFeiMiao-K-Cat/DiscImageSt...](https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio) |
| **CrossDesk** | Lightweight cross-platform open-source remote desktop (GPL-3.0) with WebRTC direct streaming and a web browser client; check which relay server it uses before deploying on internal networks. ([Deep Dive (KR)](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `App` | 14.4k | [github.com/kunkundi/crossdesk](https://github.com/kunkundi/crossdesk) |
| **Bitcoin Core** | Reference full-node, wallet, and RPC implementation of the Bitcoin network in C++ (MIT). Not an AI project; included because it trended weekly: CVE-2026-117348 was patched in v30.5, v31.3, and v32.1, so node operators should update. ([Deep Dive (KR)](https://godstale.mycafe24.com/?p=1207)) | `App` | 92.5k | [github.com/bitcoin/bitcoin](https://github.com/bitcoin/bitcoin) |

---

### Browse Other Categories

[💻 Coding & Dev Workflows](../01-coding-and-dev/README.md) · [⚡ Productivity, Collaboration & Business](../02-productivity-and-business/README.md) · [🎨 Media, Design & Creative](../03-media-and-creative/README.md) · [🎮 Game Dev & Assets](../04-game-dev/README.md) · [📚 Education, Learning & Research](../05-education-and-research/README.md) · **🖥️ Local AI, Serving & Infrastructure** · [🛡️ Security, Reverse Engineering & OSINT](../07-security-and-osint/README.md)
