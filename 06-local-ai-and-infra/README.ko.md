🌐 [English](README.md) | **한국어 (Korean)**

# 🖥️ 로컬 AI · 모델 서빙 & 인프라 (Local AI, Serving & Infrastructure)

> 로컬 LLM 추론·파인튜닝 엔진, LLM 게이트웨이, 초경량 온디바이스 모델, 문서 파싱/OCR, 에이전트 샌드박스

[🏠 메인으로 돌아가기](../README.ko.md) · [🔍 웹에서 실시간 검색하기](https://godstale.github.io/Agent-Toolbox/?lang=ko&cat=06-local-ai-and-infra) · [📂 GitHub 내 검색](https://github.com/godstale/Agent-Toolbox/search?q=path%3A06-local-ai-and-infra)

총 **27개** 항목 수록 · 최종 업데이트: `2026-12-07` · ⭐ GitHub 스타 기준일: `2026-12-07`

## 세부 분류 목차

- [로컬 LLM 추론 & 파인튜닝 엔진](#로컬-llm-추론-파인튜닝-엔진) (11)
- [LLM 게이트웨이 & 초경량 모델](#llm-게이트웨이-초경량-모델) (5)
- [문서 파싱 & OCR](#문서-파싱-ocr) (4)
- [에이전트 샌드박스 & OS 유틸리티](#에이전트-샌드박스-os-유틸리티) (7)

## 로컬 LLM 추론 & 파인튜닝 엔진

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **llama.cpp** | GGUF 포맷 기반으로 일반 PC와 서버에서 로컬 LLM을 빠르고 정밀하게 추론하는 C/C++ 표준 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 138k | [github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) |
| **vLLM** | PagedAttention 기반으로 대규모 동시 요청을 고처리량으로 서빙하는 프로덕션 LLM 추론 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 98.4k | [github.com/vllm-project/vllm](https://github.com/vllm-project/vllm) |
| **Strata** | 초거대 로컬 MoE 모델을 소비자 하드웨어에서 효율적으로 구동하기 위한 로컬 추론 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 55.5k | [github.com/Niko1221/Strata](https://github.com/Niko1221/Strata) |
| **Colibri** | 수천억 파라미터급 초대형 모델을 RAM에 다 올리지 않고 필요한 부분만 SSD 디스크에서 꺼내 구동하는 로컬 LLM 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1155)) | `Framework/Harness` | 55.2k | [github.com/JustVugg/colibri](https://github.com/JustVugg/colibri) |
| **AirLLM** | 모델 레이어를 한 장씩만 GPU 메모리에 올려 적은 VRAM에서도 대형 LLM을 추론할 수 있게 해주는 도구. | `Library` | 44k | [github.com/lyogavin/airllm](https://github.com/lyogavin/airllm) |
| **FreeToken** | 자주 쓰는 모델 가중치만 GPU에 올려 8GB 노트북에서도 로컬 대형 코딩 모델을 빠르게 실행하는 추론 도구 (Linux+NVIDIA). ([심층 가이드](https://godstale.mycafe24.com/?p=1155)) | `Framework/Harness` | 17.9k | [github.com/FlashML-org/FreeToken](https://github.com/FlashML-org/FreeToken) |
| **Unsloth** | 로컬 GPU 환경에서 LLM 파인튜닝 속도를 높이고 메모리 사용량을 크게 줄여주는 오픈소스 학습 라이브러리. ([심층 가이드](https://godstale.mycafe24.com/?p=848)) | `Library` | 81.9k | [github.com/unslothai/unsloth](https://github.com/unslothai/unsloth) |
| **Open WebUI** | 내 PC에 설치해 ChatGPT처럼 로컬·API 모델을 사용하고 실시간 음성 대화까지 지원하는 오픈소스 웹 인터페이스. | `App` | 160.4k | [github.com/open-webui/open-webui](https://github.com/open-webui/open-webui) |
| **ggml** | llama.cpp 등의 기반이 되는 C/C++ 텐서 연산·양자화 핵심 라이브러리. | `Library` | 16.4k | [github.com/ggml-org/ggml](https://github.com/ggml-org/ggml) |
| **FlashAttention** | GPU 온칩 메모리(SRAM) 타일링으로 정확한 어텐션 연산의 메모리 I/O 병목을 줄이는 오픈소스 커널 라이브러리. ([심층 가이드](https://godstale.mycafe24.com/llm-attention-mechanisms-evolution/)) | `Library` | 25.4k | [github.com/Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) |
| **DeepSeek-V3** | Multi-Head Latent Attention(MLA)으로 KV 캐시 메모리를 크게 줄인 오픈 웨이트 MoE 언어 모델. ([심층 가이드](https://godstale.mycafe24.com/llm-attention-mechanisms-evolution/)) | `Model` | 105k | [github.com/deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) |

## LLM 게이트웨이 & 초경량 모델

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **OmniRoute** | 수백 개의 LLM 모델을 하나의 통합 API 엔드포인트로 라우팅하는 MIT 라이선스 오픈소스 게이트웨이. | `Tool/CLI` | 92.7k | [github.com/cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) |
| **freellmapi** | 무료 티어를 제공하는 34개 제공사와 600여 개 모델 엔드포인트를 개인 실험용으로 정리한 저장소. | `Resource/Guide` | 63.2k | [github.com/tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) |
| **Cactus Compute (Needle & Mirage)** | 스마트폰·웨어러블·브라우저에서 도는 14MB 도구호출 모델(Needle)과 22MB 비전·OCR 모델(Mirage) 초경량 에지 AI 스위트. | `Model` | 15.2k | [github.com/cactus-compute/cactus](https://github.com/cactus-compute/cactus) |
| **Magpie (yetone/magpie)** | Claude, ChatGPT, Copilot 등 여러 AI 코딩 구독을 로컬 게이트웨이 하나로 묶어 한도 소진 시 자동 전환·이어쓰기를 지원하는 도구. | `Tool/CLI` | 46.5k | [github.com/yetone/magpie](https://github.com/yetone/magpie) |
| **SubQ Savant** | 최대 400만 토큰의 초장문 컨텍스트를 한 번에 읽고 처리하는 장문 특화 AI 모델. | `Model` | - | [subq.ai/introducing-subq-savant](https://subq.ai/introducing-subq-savant) |

## 문서 파싱 & OCR

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **MarkItDown (Microsoft)** | PDF, Word, Excel, PowerPoint 등 다양한 문서를 LLM이 읽기 좋은 마크다운으로 초고속 변환하는 마이크로소프트 도구. ([심층 가이드](https://godstale.mycafe24.com/?p=867)) | `Tool/CLI` | 200.2k | [github.com/microsoft/markitdown](https://github.com/microsoft/markitdown) |
| **Docling (IBM)** | 표 구조와 스캔 문서 인식 정확도가 뛰어난 IBM 오픈소스 문서 파싱 라이브러리. | `Library` | 71.6k | [github.com/docling-project/docling](https://github.com/docling-project/docling) |
| **PaddleOCR (PaddleOCR-VL)** | 스캔본, 표, 순서도, 사진 속 숫자 인식에 강점을 가진 오픈소스 다국어 OCR 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=855)) | `Library` | 93.9k | [github.com/PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) |
| **MinerU 2.5** | 복잡한 학술 논문과 PDF 문서를 수식·표 포함 마크다운으로 깔끔하게 추출하는 오픈소스 문서 OCR 도구. ([심층 가이드](https://godstale.mycafe24.com/?p=855)) | `Tool/CLI` | 84.8k | [github.com/opendatalab/MinerU](https://github.com/opendatalab/MinerU) |

## 에이전트 샌드박스 & OS 유틸리티

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **NVIDIA OpenShell** | AI 에이전트의 파일·프로세스·네트워크 접근과 자격 증명을 정책 기반으로 격리하는 NVIDIA 오픈소스 샌드박스. | `Tool/CLI` | 22.3k | [github.com/NVIDIA/OpenShell](https://github.com/NVIDIA/OpenShell) |
| **CubeSandbox** | AI 에이전트가 실행하는 코드를 안전하게 격리하는 텐센트 클라우드 기반 초경량 샌드박스. | `Tool/CLI` | 13.6k | [github.com/TencentCloud/CubeSandbox](https://github.com/TencentCloud/CubeSandbox) |
| **Flue** | 에이전트 실행 환경을 가볍게 격리해 안전한 자동화 작업을 지원하는 오픈소스 샌드박스. | `Tool/CLI` | 8.7k | [github.com/withastro/flue](https://github.com/withastro/flue) |
| **Omarchy v4.0** | Basecamp(Omacom 재단)가 개발자 환경에 맞춰 구성한 Arch 기반 리눅스 배포판. | `App` | 48.2k | [github.com/omacom/omarchy](https://github.com/omacom/omarchy) |
| **Hyprland** | 부드러운 애니메이션과 자동 타일링 레이아웃을 제공하는 Wayland 기반 리눅스 창 관리자. | `App` | 40.9k | [github.com/hyprwm/Hyprland](https://github.com/hyprwm/Hyprland) |
| **OpenLogi** | 무거운 Logitech Options+를 대체하기 위해 Rust로 작성된 가벼운 오픈소스 마우스·키보드 설정 도구. | `App` | 26.6k | [github.com/AprilNEA/OpenLogi](https://github.com/AprilNEA/OpenLogi) |
| **DiscImageStudio** | 이미지를 CD·DVD·BD-R 광학 디스크 기록면에 직접 새길 수 있는 디스크 이미지로 변환하는 오픈소스 도구. | `App` | 11.5k | [github.com/JiaFeiMiao-K-Cat/DiscImageSt...](https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio) |

---

### 다른 카테고리 둘러보기

[💻 IT · 코딩 & 개발 워크플로우](../01-coding-and-dev/README.ko.md) · [⚡ 생산성 · 협업 & 비즈니스](../02-productivity-and-business/README.ko.md) · [🎨 미디어 · 디자인 & 크리에이티브](../03-media-and-creative/README.ko.md) · [🎮 게임 개발 & 에셋 제작](../04-game-dev/README.ko.md) · [📚 교육 · 학습 & 연구](../05-education-and-research/README.ko.md) · **🖥️ 로컬 AI · 모델 서빙 & 인프라** · [🛡️ 보안 · 역공학 & OSINT](../07-security-and-osint/README.ko.md)
