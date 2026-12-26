🌐 [English](README.md) | **한국어 (Korean)**

# 🖥️ 로컬 AI · 모델 서빙 & 인프라 (Local AI, Serving & Infrastructure)

> 로컬 LLM 추론·파인튜닝 엔진, LLM 게이트웨이, 초경량 온디바이스 모델, 문서 파싱/OCR, 에이전트 샌드박스

[🏠 메인으로 돌아가기](../README.ko.md) · [🔍 웹에서 실시간 검색하기](https://godstale.github.io/Agent-Toolbox/?lang=ko&cat=06-local-ai-and-infra) · [📂 GitHub 내 검색](https://github.com/godstale/Agent-Toolbox/search?q=path%3A06-local-ai-and-infra)

총 **55개** 항목 수록 · 최종 업데이트: `2026-12-26` · ⭐ GitHub 스타 기준일: `2026-12-26`

## 세부 분류 목차

- [로컬 LLM 추론 & 파인튜닝 엔진](#로컬-llm-추론-파인튜닝-엔진) (31)
- [LLM 게이트웨이 & 초경량 모델](#llm-게이트웨이-초경량-모델) (5)
- [문서 파싱 & OCR](#문서-파싱-ocr) (4)
- [에이전트 샌드박스 & OS 유틸리티](#에이전트-샌드박스-os-유틸리티) (15)

## 로컬 LLM 추론 & 파인튜닝 엔진

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **llama.cpp** | GGUF 포맷 기반으로 일반 PC와 서버에서 로컬 LLM을 빠르고 정밀하게 추론하는 C/C++ 표준 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 140.7k | [github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) |
| **vLLM** | PagedAttention 기반으로 대규모 동시 요청을 고처리량으로 서빙하는 프로덕션 LLM 추론 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 99.6k | [github.com/vllm-project/vllm](https://github.com/vllm-project/vllm) |
| **Strata** | 초거대 로컬 MoE 모델을 소비자 하드웨어에서 효율적으로 구동하기 위한 로컬 추론 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 69.3k | [github.com/Niko1221/Strata](https://github.com/Niko1221/Strata) |
| **Colibri** | 자주 쓰는 전문가는 GPU(CUDA·Vulkan)에, 덜 쓰는 전문가는 RAM과 NVMe SSD로 분산해 실행하는 C 기반 계층형 MoE 추론 엔진 (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/?p=1155)) | `Framework/Harness` | 57.7k | [github.com/JustVugg/colibri](https://github.com/JustVugg/colibri) |
| **AirLLM** | 모델 레이어를 한 장씩만 GPU 메모리에 올려 적은 VRAM에서도 대형 LLM을 추론할 수 있게 해주는 도구. | `Library` | 44.6k | [github.com/lyogavin/airllm](https://github.com/lyogavin/airllm) |
| **FreeToken** | 자주 쓰는 모델 가중치만 GPU에 올려 8GB 노트북에서도 로컬 대형 코딩 모델을 빠르게 실행하는 추론 도구 (Linux+NVIDIA). ([심층 가이드](https://godstale.mycafe24.com/?p=1155)) | `Framework/Harness` | 18.1k | [github.com/FlashML-org/FreeToken](https://github.com/FlashML-org/FreeToken) |
| **Unsloth** | 로컬 GPU 환경에서 LLM 파인튜닝 속도를 높이고 메모리 사용량을 크게 줄여주는 오픈소스 학습 라이브러리. ([심층 가이드](https://godstale.mycafe24.com/?p=848)) | `Library` | 85.2k | [github.com/unslothai/unsloth](https://github.com/unslothai/unsloth) |
| **Open WebUI** | 내 PC에 설치해 ChatGPT처럼 로컬·API 모델을 사용하고 실시간 음성 대화까지 지원하는 오픈소스 웹 인터페이스. | `App` | 162.1k | [github.com/open-webui/open-webui](https://github.com/open-webui/open-webui) |
| **ggml** | llama.cpp 등의 기반이 되는 C/C++ 텐서 연산·양자화 핵심 라이브러리. | `Library` | 16.4k | [github.com/ggml-org/ggml](https://github.com/ggml-org/ggml) |
| **FlashAttention** | GPU 온칩 메모리(SRAM) 타일링으로 정확한 어텐션 연산의 메모리 I/O 병목을 줄이는 오픈소스 커널 라이브러리. ([심층 가이드](https://godstale.mycafe24.com/llm-attention-mechanisms-evolution/)) | `Library` | 25.5k | [github.com/Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) |
| **DeepSeek-V3** | Multi-Head Latent Attention(MLA)으로 KV 캐시 메모리를 크게 줄인 오픈 웨이트 MoE 언어 모델. ([심층 가이드](https://godstale.mycafe24.com/llm-attention-mechanisms-evolution/)) | `Model` | 105.1k | [github.com/deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) |
| **Qwen4-35B-A3B** | 알리바바 Qwen 팀이 Apache 2.0 라이선스로 공개한 네이티브 멀티모달·100만 토큰 컨텍스트 희소 MoE 모델(본체 35B·활성 3B, 20B n-gram 임베딩, 2B MTP). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-open-weights-exl3-looped-recurrent-depth/)) | `Model` | - | [huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| **Qwen4-35B-A3B-EXL3-16GB** | 16GB VRAM GPU에서 KV 캐시 여유를 두고 실행할 수 있도록 2.67bpw(12.99GiB)로 압축한 Qwen4-35B-A3B ExLlamaV3 양자화 모델. ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-open-weights-exl3-looped-recurrent-depth/)) | `Model` | - | [huggingface.co/Mia-AiLab/Qwen4-35B-A3B-...](https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB) |
| **Looped-Qwen4-35B-A3B (v2.2)** | Qwen4-35B-A3B 베이스 가중치를 동결한 채 L12~L27 레이어를 반복 통과시켜 구조화 계획·코드 수정의 사고 토큰을 줄이는 24.4MB Zero-LoRA 순환 깊이 어댑터(MIT). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-open-weights-exl3-looped-recurrent-depth/)) | `Tool/CLI` | - | [huggingface.co/sliderforthewin/Looped-Q...](https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B) |
| **oMLX** | 연속 배치 처리와 RAM·SSD 2단계 캐싱을 지원하며 macOS 메뉴 막대에서 관리하는 Apple Silicon 전용 로컬 LLM 추론 서버(Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `Tool/CLI` | 26.3k | [github.com/jundot/omlx](https://github.com/jundot/omlx) |
| **Magnitude** | 대형 MoE 모델 가중치를 GPU·시스템 RAM·NVMe SSD에 분산 배치해 메모리보다 큰 오픈 모델을 일반 PC·맥에서 실행하는 Rust 기반 로컬 추론 엔진(Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `Tool/CLI` | 25.3k | [github.com/magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) |
| **Basalt** | NVIDIA Blackwell 세대(RTX 50 시리즈·DGX Spark)에 특화해 최적화한 로컬 LLM 추론 엔진(MIT). ([심층 가이드](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `Tool/CLI` | 10.1k | [github.com/jesdga95/basalt](https://github.com/jesdga95/basalt) |
| **Project Maya** | 8GB VRAM 단일 GPU부터 16 GPU까지 초거대 MoE 모델을 전용 양자화 티어와 웹 대시보드로 구동하는 로컬 추론 패키지(MIT). ([심층 가이드](https://godstale.mycafe24.com/local-ai-inference-engines-comparison-2026-guide/)) | `Framework/Harness` | 4.5k | [github.com/mw00/project-maya](https://github.com/mw00/project-maya) |
| **DwarfStar (ds4)** | Redis 창시자 antirez가 C로 만든 DeepSeek V4·GLM-5 특화 로컬 추론 엔진(Metal·CUDA·ROCm, 맥 2대 RDMA 지원, MIT). ([심층 가이드](https://godstale.mycafe24.com/local-ai-inference-engines-comparison-2026-guide/)) | `Framework/Harness` | 25.3k | [github.com/antirez/ds4](https://github.com/antirez/ds4) |
| **TensorFold** | Python·MLX 없이 Zig 단일 바이너리로 Metal·CUDA·ROCm 커널을 실행하며 무손실(exact) 스페큘레이티브 디코딩을 지원하는 로컬 추론 엔진(Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/local-ai-inference-engines-comparison-2026-guide/)) | `Framework/Harness` | 2.9k | [github.com/ashhart/TensorFold](https://github.com/ashhart/TensorFold) |
| **Qwen4-35B-A3B GSQ-RCO GGUF** | ISTA-DASLab이 GSQ·RCO 비균일 양자화로 Qwen4-35B-A3B를 2.75~4.50비트 GGUF로 압축하고 BF16 n-gram SSD 오프로딩을 지원하는 모델 저장소 (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-gsq-rco-3-25bit-16gb-vram-local-guide/)) | `Model` | - | [huggingface.co/ISTA-DASLab/Qwen4-35B-A3...](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |
| **GSQ (Gumbel-Softmax Quantization)** | 좌표별 그리드 할당과 그룹 스케일을 함께 학습해 1~3비트 스칼라 양자화의 정확도 손실을 줄이고 GGUF K-Quant와도 호환되는 사후 양자화 도구 (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-gsq-rco-3-25bit-16gb-vram-local-guide/)) | `Tool/CLI` | 195 | [github.com/IST-DASLab/GSQ](https://github.com/IST-DASLab/GSQ) |
| **RCO (Riemannian Constrained Optimization)** | 목표 파일 크기 예산을 정확히 지키면서 텐서별 민감도에 따라 양자화 비트·가지치기를 배분하는 최적화 도구 (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-gsq-rco-3-25bit-16gb-vram-local-guide/)) | `Tool/CLI` | 122 | [github.com/IST-DASLab/RCO](https://github.com/IST-DASLab/RCO) |
| **Unsloth Qwen4-35B-A3B GGUF** | 로컬 실행용으로 Unsloth가 제공하는 Qwen4-35B-A3B GGUF 양자화 모델 모음 (Apache-2.0, Hugging Face 다운로드 3,600만 회 이상). ([심층 가이드](https://godstale.mycafe24.com/?p=1201)) | `Model` | - | [huggingface.co/unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **loopedqwen** | Qwen4-35B-A3B의 중간 레이어를 반복 통과시키는 Looped Qwen4 실험의 코드·벤치마크 근거·재현 절차 저장소 (MIT, 저장소 설명에는 이전 실험명 Qwen3.8 MLX가 남아 있음). ([심층 가이드](https://godstale.mycafe24.com/?p=1201)) | `Tool/CLI` | 582 | [github.com/jasontitus/loopedqwen](https://github.com/jasontitus/loopedqwen) |
| **Amazon Ergo** | Amazon FMR이 소프트웨어 엔지니어링·에이전트 작업용으로 공개한 1.1조 파라미터(활성 550억)·100만 토큰 문맥 MoE 오픈웨이트 모델 (MXFP4 약 626GB, 커스텀 라이선스라 개인 로컬 실행은 어려움). ([심층 가이드](https://godstale.mycafe24.com/?p=1198)) | `Model` | - | [huggingface.co/Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) |
| **Amperite** | NVIDIA Blackwell 전용 Basalt 추론 엔진을 Ampere(sm_86, RTX 3060~3090 Ti·A2000~A6000)로 포팅해 .basalt 팩과 멀티 GPU 피어 모드를 지원하는 로컬 LLM 엔진 (MIT). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-rtx30-amperite-basalt-local-guide/)) | `Tool/CLI` | 71 | [github.com/Artiik373/amperite](https://github.com/Artiik373/amperite) |
| **Basalt-Ada** | jesdga95/basalt에 NVIDIA Ada Lovelace(RTX 40 시리즈) 지원을 추가한 커뮤니티 포크 로컬 LLM 엔진 (MIT). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-rtx30-amperite-basalt-local-guide/)) | `Tool/CLI` | 36 | [github.com/ilfarpro/basalt-ada](https://github.com/ilfarpro/basalt-ada) |
| **MFlashKV** | GPU·NPU 가속기 커널이 CPU를 거치지 않고 NVMe SSD의 4 KiB KV 캐시 블록을 직접 읽고 쓰게 하는 MiniMax의 오픈소스 엔진 (MIT, 쓰기 예제는 SSD 내용을 덮어쓰므로 전용 SSD에서만 실행). ([심층 가이드](https://godstale.mycafe24.com/minimax-mflashkv-ssd-kv-cache-offloading-guide/)) | `Tool/CLI` | 3.5k | [github.com/MiniMax-AI/MFlashKV](https://github.com/MiniMax-AI/MFlashKV) |
| **MiniMax M4** | 총 2.74T 파라미터(토큰당 활성 66B), 100만 토큰 컨텍스트의 멀티모달 MoE 오픈웨이트 모델. 기술 보고서는 공개되었으나 가중치는 아직 미공개('곧 공개' 예고)이며, 희소 어텐션 MSA2와 MFlashKV SSD 오프로딩을 결합. ([심층 가이드](https://godstale.mycafe24.com/minimax-mflashkv-ssd-kv-cache-offloading-guide/)) | `Model` | 1.4k | [github.com/MiniMax-AI/MiniMax-M4](https://github.com/MiniMax-AI/MiniMax-M4) |
| **Locally Uncensored** | 로컬 LLM 채팅, 이미지·영상 생성, 코딩 에이전트를 하나의 데스크톱 앱에 통합한 오픈소스 로컬 AI 스튜디오 (AGPL-3.0, Windows·Linux, Docker 불필요). ([심층 가이드](https://godstale.mycafe24.com/github-trending-dec-3rd-week-2026-agent-tools-local-engines/)) | `App` | 10.4k | [github.com/PurpleDoubleD/locally-uncens...](https://github.com/PurpleDoubleD/locally-uncensored) |

## LLM 게이트웨이 & 초경량 모델

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **OmniRoute** | 수백 개의 LLM 모델을 하나의 통합 API 엔드포인트로 라우팅하는 MIT 라이선스 오픈소스 게이트웨이. | `Tool/CLI` | 96.5k | [github.com/cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) |
| **freellmapi** | 무료 티어를 제공하는 34개 제공사와 600여 개 모델 엔드포인트를 개인 실험용으로 정리한 저장소. | `Resource/Guide` | 69.1k | [github.com/tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) |
| **Cactus Compute (Needle & Mirage)** | 스마트폰·웨어러블·브라우저에서 도는 14MB 도구호출 모델(Needle)과 22MB 비전·OCR 모델(Mirage) 초경량 에지 AI 스위트. | `Model` | 15.6k | [github.com/cactus-compute/cactus](https://github.com/cactus-compute/cactus) |
| **Magpie (yetone/magpie)** | Claude, ChatGPT, Copilot 등 여러 AI 코딩 구독을 로컬 게이트웨이 하나로 묶어 한도 소진 시 자동 전환·이어쓰기를 지원하는 도구. | `Tool/CLI` | 52.4k | [github.com/yetone/magpie](https://github.com/yetone/magpie) |
| **SubQ Savant** | 최대 400만 토큰의 초장문 컨텍스트를 한 번에 읽고 처리하는 장문 특화 AI 모델. | `Model` | - | [subq.ai/introducing-subq-savant](https://subq.ai/introducing-subq-savant) |

## 문서 파싱 & OCR

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **MarkItDown (Microsoft)** | PDF, Word, Excel, PowerPoint 등 다양한 문서를 LLM이 읽기 좋은 마크다운으로 초고속 변환하는 마이크로소프트 도구. ([심층 가이드](https://godstale.mycafe24.com/?p=867)) | `Tool/CLI` | 204.5k | [github.com/microsoft/markitdown](https://github.com/microsoft/markitdown) |
| **Docling (IBM)** | 표 구조와 스캔 문서 인식 정확도가 뛰어난 IBM 오픈소스 문서 파싱 라이브러리. | `Library` | 72.4k | [github.com/docling-project/docling](https://github.com/docling-project/docling) |
| **PaddleOCR (PaddleOCR-VL)** | 스캔본, 표, 순서도, 사진 속 숫자 인식에 강점을 가진 오픈소스 다국어 OCR 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=855)) | `Library` | 95k | [github.com/PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) |
| **MinerU 2.5** | 복잡한 학술 논문과 PDF 문서를 수식·표 포함 마크다운으로 깔끔하게 추출하는 오픈소스 문서 OCR 도구. ([심층 가이드](https://godstale.mycafe24.com/?p=855)) | `Tool/CLI` | 85.7k | [github.com/opendatalab/MinerU](https://github.com/opendatalab/MinerU) |

## 에이전트 샌드박스 & OS 유틸리티

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **NVIDIA OpenShell** | AI 에이전트의 파일·프로세스·네트워크 접근과 자격 증명을 정책 기반으로 격리하는 NVIDIA 오픈소스 샌드박스. | `Tool/CLI` | 22.8k | [github.com/NVIDIA/OpenShell](https://github.com/NVIDIA/OpenShell) |
| **CubeSandbox** | AI 에이전트가 실행하는 코드를 안전하게 격리하는 텐센트 클라우드 기반 초경량 샌드박스. | `Tool/CLI` | 13.7k | [github.com/TencentCloud/CubeSandbox](https://github.com/TencentCloud/CubeSandbox) |
| **Flue** | 에이전트 실행 환경을 가볍게 격리해 안전한 자동화 작업을 지원하는 오픈소스 샌드박스. | `Tool/CLI` | 8.8k | [github.com/withastro/flue](https://github.com/withastro/flue) |
| **Omarchy v4.0** | Basecamp(Omacom 재단)가 개발자 환경에 맞춰 구성한 Arch 기반 리눅스 배포판. | `App` | 49.1k | [github.com/omacom/omarchy](https://github.com/omacom/omarchy) |
| **Hyprland** | 부드러운 애니메이션과 자동 타일링 레이아웃을 제공하는 Wayland 기반 리눅스 창 관리자. | `App` | 41.1k | [github.com/hyprwm/Hyprland](https://github.com/hyprwm/Hyprland) |
| **OpenLogi** | 무거운 Logitech Options+를 대체하기 위해 Rust로 작성된 가벼운 오픈소스 마우스·키보드 설정 도구. | `App` | 27.7k | [github.com/AprilNEA/OpenLogi](https://github.com/AprilNEA/OpenLogi) |
| **DiscImageStudio** | 이미지를 CD·DVD·BD-R 광학 디스크 기록면에 직접 새길 수 있는 디스크 이미지로 변환하는 오픈소스 도구. | `App` | 12.3k | [github.com/JiaFeiMiao-K-Cat/DiscImageSt...](https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio) |
| **CrossDesk** | WebRTC 기반 직접 스트리밍과 웹 브라우저 클라이언트를 지원하는 경량 크로스플랫폼 오픈소스 원격 데스크톱(GPL-3.0). ([심층 가이드](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `App` | 14.9k | [github.com/kunkundi/crossdesk](https://github.com/kunkundi/crossdesk) |
| **Bitcoin Core** | 비트코인 네트워크의 공식 레퍼런스 노드 구현체로, 풀 노드·지갑·RPC를 제공하는 C++ 오픈소스 (MIT, AI 프로젝트 아님 — 2026-12 CVE-2026-117348 보안 패치로 v30.5·v31.3·v32.1 업데이트 권고). ([심층 가이드](https://godstale.mycafe24.com/?p=1207)) | `App` | 92.5k | [github.com/bitcoin/bitcoin](https://github.com/bitcoin/bitcoin) |
| **Daytona** | AI 에이전트가 만든 코드를 실행하는 격리 샌드박스 클라우드 서비스 (Linux·Windows·macOS 지원, 초 단위 과금). 오픈소스 저장소 daytonaio/daytona는 2026년 6월 이후 유지보수가 중단됨. ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | - | [www.daytona.io](https://www.daytona.io) |
| **E2B** | AI 에이전트용 보안 클라우드 샌드박스(microVM)를 제공하는 오픈소스 인프라 (Apache-2.0, 사이트 e2b.dev). ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | 15.4k | [github.com/e2b-dev/E2B](https://github.com/e2b-dev/E2B) |
| **Modal** | GPU 추론과 격리된 에이전트 샌드박스 실행 환경을 함께 제공하는 서버리스 클라우드 플랫폼 (가입 필요, 유료). ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | - | [modal.com](https://modal.com) |
| **Cloudflare Containers & Sandbox SDK** | 격리된 Linux 컨테이너에서 에이전트 코드를 실행하는 Cloudflare의 샌드박스 (대기 시간의 CPU 비용을 제외하는 활성 CPU 과금, 네트워크 단계 시크릿 주입 지원). ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | - | [developers.cloudflare.com/containers](https://developers.cloudflare.com/containers/) |
| **Vercel Sandbox** | Firecracker microVM 기반으로 코드를 격리 실행하는 Vercel의 샌드박스 서비스 (서울 리전 지원). ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | - | [vercel.com/docs/vercel-sandbox](https://vercel.com/docs/vercel-sandbox) |
| **Amazon Bedrock AgentCore** | Firecracker microVM 격리, 스냅샷 복원, 유휴 시 0 스케일링, MCP 게이트웨이를 제공하는 AWS 관리형 에이전트 런타임. ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Framework/Harness` | - | [aws.amazon.com/bedrock/agentcore](https://aws.amazon.com/bedrock/agentcore/) |

---

### 다른 카테고리 둘러보기

[💻 IT · 코딩 & 개발 워크플로우](../01-coding-and-dev/README.ko.md) · [⚡ 생산성 · 협업 & 비즈니스](../02-productivity-and-business/README.ko.md) · [🎨 미디어 · 디자인 & 크리에이티브](../03-media-and-creative/README.ko.md) · [🎮 게임 개발 & 에셋 제작](../04-game-dev/README.ko.md) · [📚 교육 · 학습 & 연구](../05-education-and-research/README.ko.md) · **🖥️ 로컬 AI · 모델 서빙 & 인프라** · [🛡️ 보안 · 역공학 & OSINT](../07-security-and-osint/README.ko.md)
