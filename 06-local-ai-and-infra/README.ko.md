🌐 [English](README.md) | **한국어 (Korean)**

# 🖥️ 로컬 AI · 모델 서빙 & 인프라 (Local AI, Serving & Infrastructure)

> 로컬 LLM 추론·파인튜닝 엔진, LLM 게이트웨이, 초경량 온디바이스 모델, 문서 파싱/OCR, 에이전트 샌드박스

[🏠 메인으로 돌아가기](../README.ko.md) · [🔍 웹에서 실시간 검색하기](https://godstale.github.io/Agent-Toolbox/?lang=ko&cat=06-local-ai-and-infra) · [📂 GitHub 내 검색](https://github.com/godstale/Agent-Toolbox/search?q=path%3A06-local-ai-and-infra)

총 **77개** 항목 수록 · 최종 업데이트: `2026-12-30` · ⭐ GitHub 스타 기준일: `2026-12-30`

## 세부 분류 목차

- [로컬 LLM 추론 & 파인튜닝 엔진](#로컬-llm-추론-파인튜닝-엔진) (44)
- [LLM 게이트웨이 & 초경량 모델](#llm-게이트웨이-초경량-모델) (8)
- [문서 파싱 & OCR](#문서-파싱-ocr) (4)
- [에이전트 샌드박스 & OS 유틸리티](#에이전트-샌드박스-os-유틸리티) (21)

## 로컬 LLM 추론 & 파인튜닝 엔진

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **llama.cpp** | GGUF 포맷 기반으로 일반 PC와 서버에서 로컬 LLM을 빠르고 정밀하게 추론하는 C/C++ 표준 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 141.3k | [github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) |
| **vLLM** | PagedAttention 기반으로 대규모 동시 요청을 고처리량으로 서빙하는 프로덕션 LLM 추론 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 99.9k | [github.com/vllm-project/vllm](https://github.com/vllm-project/vllm) |
| **Strata** | 초거대 로컬 MoE 모델을 소비자 하드웨어에서 효율적으로 구동하기 위한 로컬 추론 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=1100)) | `Framework/Harness` | 71.8k | [github.com/Niko1221/Strata](https://github.com/Niko1221/Strata) |
| **Colibri** | 자주 쓰는 전문가는 GPU(CUDA·Vulkan)에, 덜 쓰는 전문가는 RAM과 NVMe SSD로 분산해 실행하는 C 기반 계층형 MoE 추론 엔진 (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/?p=1155)) | `Framework/Harness` | 58k | [github.com/JustVugg/colibri](https://github.com/JustVugg/colibri) |
| **AirLLM** | 모델 레이어를 한 장씩만 GPU 메모리에 올려 적은 VRAM에서도 대형 LLM을 추론할 수 있게 해주는 도구. | `Library` | 44.7k | [github.com/lyogavin/airllm](https://github.com/lyogavin/airllm) |
| **FreeToken** | 자주 쓰는 모델 가중치만 GPU에 올려 8GB 노트북에서도 로컬 대형 코딩 모델을 빠르게 실행하는 추론 도구 (Linux+NVIDIA). ([심층 가이드](https://godstale.mycafe24.com/?p=1155)) | `Framework/Harness` | 18.2k | [github.com/FlashML-org/FreeToken](https://github.com/FlashML-org/FreeToken) |
| **Unsloth** | 로컬 GPU 환경에서 LLM 파인튜닝 속도를 높이고 메모리 사용량을 크게 줄여주는 오픈소스 학습 라이브러리. ([심층 가이드](https://godstale.mycafe24.com/?p=848)) | `Library` | 85.8k | [github.com/unslothai/unsloth](https://github.com/unslothai/unsloth) |
| **Open WebUI** | 내 PC에 설치해 ChatGPT처럼 로컬·API 모델을 사용하고 실시간 음성 대화까지 지원하는 오픈소스 웹 인터페이스. | `App` | 162.5k | [github.com/open-webui/open-webui](https://github.com/open-webui/open-webui) |
| **ggml** | llama.cpp 등의 기반이 되는 C/C++ 텐서 연산·양자화 핵심 라이브러리. | `Library` | 16.5k | [github.com/ggml-org/ggml](https://github.com/ggml-org/ggml) |
| **FlashAttention** | GPU 온칩 메모리(SRAM) 타일링으로 정확한 어텐션 연산의 메모리 I/O 병목을 줄이는 오픈소스 커널 라이브러리. ([심층 가이드](https://godstale.mycafe24.com/llm-attention-mechanisms-evolution/)) | `Library` | 25.5k | [github.com/Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention) |
| **DeepSeek-V3** | Multi-Head Latent Attention(MLA)으로 KV 캐시 메모리를 크게 줄인 오픈 웨이트 MoE 언어 모델. ([심층 가이드](https://godstale.mycafe24.com/llm-attention-mechanisms-evolution/)) | `Model` | 105.1k | [github.com/deepseek-ai/DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) |
| **Qwen4-35B-A3B** | 알리바바 Qwen 팀이 Apache 2.0 라이선스로 공개한 네이티브 멀티모달·100만 토큰 컨텍스트 희소 MoE 모델(본체 35B·활성 3B, 20B n-gram 임베딩, 2B MTP). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-open-weights-exl3-looped-recurrent-depth/)) | `Model` | - | [huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| **Qwen4-35B-A3B-EXL3-16GB** | 16GB VRAM GPU에서 KV 캐시 여유를 두고 실행할 수 있도록 2.67bpw(12.99GiB)로 압축한 Qwen4-35B-A3B ExLlamaV3 양자화 모델. ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-open-weights-exl3-looped-recurrent-depth/)) | `Model` | - | [huggingface.co/Mia-AiLab/Qwen4-35B-A3B-...](https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB) |
| **Looped-Qwen4-35B-A3B (v2.2)** | Qwen4-35B-A3B 베이스 가중치를 동결한 채 L12~L27 레이어를 반복 통과시켜 구조화 계획·코드 수정의 사고 토큰을 줄이는 24.4MB Zero-LoRA 순환 깊이 어댑터(MIT). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-open-weights-exl3-looped-recurrent-depth/)) | `Tool/CLI` | - | [huggingface.co/sliderforthewin/Looped-Q...](https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B) |
| **oMLX** | 연속 배치 처리와 RAM·SSD 2단계 캐싱을 지원하며 macOS 메뉴 막대에서 관리하는 Apple Silicon 전용 로컬 LLM 추론 서버(Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `Tool/CLI` | 26.6k | [github.com/jundot/omlx](https://github.com/jundot/omlx) |
| **Magnitude** | 대형 MoE 모델 가중치를 GPU·시스템 RAM·NVMe SSD에 분산 배치해 메모리보다 큰 오픈 모델을 일반 PC·맥에서 실행하는 Rust 기반 로컬 추론 엔진(Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `Tool/CLI` | 26.2k | [github.com/magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) |
| **Basalt** | NVIDIA Blackwell 세대(RTX 50 시리즈·DGX Spark)에 특화해 최적화한 로컬 LLM 추론 엔진(MIT). ([심층 가이드](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `Tool/CLI` | 11.1k | [github.com/jesdga95/basalt](https://github.com/jesdga95/basalt) |
| **Project Maya** | 8GB VRAM 단일 GPU부터 16 GPU까지 초거대 MoE 모델을 전용 양자화 티어와 웹 대시보드로 구동하는 로컬 추론 패키지(MIT). ([심층 가이드](https://godstale.mycafe24.com/local-ai-inference-engines-comparison-2026-guide/)) | `Framework/Harness` | 4.6k | [github.com/mw00/project-maya](https://github.com/mw00/project-maya) |
| **DwarfStar (ds4)** | Redis 창시자 antirez가 C로 만든 DeepSeek V4·GLM-5 특화 로컬 추론 엔진(Metal·CUDA·ROCm, 맥 2대 RDMA 지원, MIT). ([심층 가이드](https://godstale.mycafe24.com/local-ai-inference-engines-comparison-2026-guide/)) | `Framework/Harness` | 25.4k | [github.com/antirez/ds4](https://github.com/antirez/ds4) |
| **TensorFold** | Python·MLX 없이 Zig 단일 바이너리로 Metal·CUDA·ROCm 커널을 실행하며 무손실(exact) 스페큘레이티브 디코딩을 지원하는 로컬 추론 엔진(Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/local-ai-inference-engines-comparison-2026-guide/)) | `Framework/Harness` | 2.9k | [github.com/ashhart/TensorFold](https://github.com/ashhart/TensorFold) |
| **Qwen4-35B-A3B GSQ-RCO GGUF** | ISTA-DASLab이 GSQ·RCO 비균일 양자화로 Qwen4-35B-A3B를 2.75~4.50비트 GGUF로 압축하고 BF16 n-gram SSD 오프로딩을 지원하는 모델 저장소 (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-gsq-rco-3-25bit-16gb-vram-local-guide/)) | `Model` | - | [huggingface.co/ISTA-DASLab/Qwen4-35B-A3...](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |
| **GSQ (Gumbel-Softmax Quantization)** | 좌표별 그리드 할당과 그룹 스케일을 함께 학습해 1~3비트 스칼라 양자화의 정확도 손실을 줄이고 GGUF K-Quant와도 호환되는 사후 양자화 도구 (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-gsq-rco-3-25bit-16gb-vram-local-guide/)) | `Tool/CLI` | 201 | [github.com/IST-DASLab/GSQ](https://github.com/IST-DASLab/GSQ) |
| **RCO (Riemannian Constrained Optimization)** | 목표 파일 크기 예산을 정확히 지키면서 텐서별 민감도에 따라 양자화 비트·가지치기를 배분하는 최적화 도구 (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-gsq-rco-3-25bit-16gb-vram-local-guide/)) | `Tool/CLI` | 129 | [github.com/IST-DASLab/RCO](https://github.com/IST-DASLab/RCO) |
| **Unsloth Qwen4-35B-A3B GGUF** | 로컬 실행용으로 Unsloth가 제공하는 Qwen4-35B-A3B GGUF 양자화 모델 모음 (Apache-2.0, Hugging Face 다운로드 3,600만 회 이상). ([심층 가이드](https://godstale.mycafe24.com/?p=1201)) | `Model` | - | [huggingface.co/unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **loopedqwen** | Qwen4-35B-A3B의 중간 레이어를 반복 통과시키는 Looped Qwen4 실험의 코드·벤치마크 근거·재현 절차 저장소 (MIT, 저장소 설명에는 이전 실험명 Qwen3.8 MLX가 남아 있음). ([심층 가이드](https://godstale.mycafe24.com/?p=1201)) | `Tool/CLI` | 587 | [github.com/jasontitus/loopedqwen](https://github.com/jasontitus/loopedqwen) |
| **Amazon Ergo** | Amazon FMR이 소프트웨어 엔지니어링·에이전트 작업용으로 공개한 1.1조 파라미터(활성 550억)·100만 토큰 문맥 MoE 오픈웨이트 모델 (MXFP4 약 626GB, 커스텀 라이선스라 개인 로컬 실행은 어려움). ([심층 가이드](https://godstale.mycafe24.com/?p=1198)) | `Model` | - | [huggingface.co/Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) |
| **Amperite** | NVIDIA Blackwell 전용 Basalt 추론 엔진을 Ampere(sm_86, RTX 3060~3090 Ti·A2000~A6000)로 포팅해 .basalt 팩과 멀티 GPU 피어 모드를 지원하는 로컬 LLM 엔진 (MIT). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-rtx30-amperite-basalt-local-guide/)) | `Tool/CLI` | 72 | [github.com/Artiik373/amperite](https://github.com/Artiik373/amperite) |
| **Basalt-Ada** | jesdga95/basalt에 NVIDIA Ada Lovelace(RTX 40 시리즈) 지원을 추가한 커뮤니티 포크 로컬 LLM 엔진 (MIT). ([심층 가이드](https://godstale.mycafe24.com/qwen4-35b-a3b-rtx30-amperite-basalt-local-guide/)) | `Tool/CLI` | 42 | [github.com/ilfarpro/basalt-ada](https://github.com/ilfarpro/basalt-ada) |
| **MFlashKV** | GPU·NPU 가속기 커널이 CPU를 거치지 않고 NVMe SSD의 4 KiB KV 캐시 블록을 직접 읽고 쓰게 하는 MiniMax의 오픈소스 엔진 (MIT, 쓰기 예제는 SSD 내용을 덮어쓰므로 전용 SSD에서만 실행). ([심층 가이드](https://godstale.mycafe24.com/minimax-mflashkv-ssd-kv-cache-offloading-guide/)) | `Tool/CLI` | 3.5k | [github.com/MiniMax-AI/MFlashKV](https://github.com/MiniMax-AI/MFlashKV) |
| **MiniMax M4** | 총 2.74T 파라미터(토큰당 활성 66B), 100만 토큰 컨텍스트의 멀티모달 MoE 오픈웨이트 모델. 기술 보고서는 공개되었으나 가중치는 아직 미공개('곧 공개' 예고)이며, 희소 어텐션 MSA2와 MFlashKV SSD 오프로딩을 결합. ([심층 가이드](https://godstale.mycafe24.com/minimax-mflashkv-ssd-kv-cache-offloading-guide/)) | `Model` | 1.4k | [github.com/MiniMax-AI/MiniMax-M4](https://github.com/MiniMax-AI/MiniMax-M4) |
| **Locally Uncensored** | 로컬 LLM 채팅, 이미지·영상 생성, 코딩 에이전트를 하나의 데스크톱 앱에 통합한 오픈소스 로컬 AI 스튜디오 (AGPL-3.0, Windows·Linux, Docker 불필요). ([심층 가이드](https://godstale.mycafe24.com/github-trending-dec-3rd-week-2026-agent-tools-local-engines/)) | `App` | 10.7k | [github.com/PurpleDoubleD/locally-uncens...](https://github.com/PurpleDoubleD/locally-uncensored) |
| **Thinking Machines Inkling 2 Mini** | Thinking Machines Lab이 Apache-2.0으로 공개한 26.4B(활성 3.4B~5.4B) 루프드 트랜스포머 로컬 멀티모달 모델. ([심층 가이드](https://godstale.mycafe24.com/?p=1242)) | `Model` | - | [huggingface.co/thinkingmachines/Inkling...](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |
| **Sabi Noema 1.5** | Qwen3.8-27B에 LoopRes(R=2)를 적용한 Apache-2.0 코딩·에이전트 모델 (16GB GGUF 제공, 전용 루프 추론 패치 필요). ([심층 가이드](https://godstale.mycafe24.com/?p=1242)) | `Model` | - | [huggingface.co/sabicap/sabi-noema-1.5](https://huggingface.co/sabicap/sabi-noema-1.5) |
| **Z.ai GLM-5.4** | 78개 층 중 중간 28개 층을 2회 반복해 106층 깊이를 구현한 754B(활성 약 32B) 멀티모달 MoE 오픈웨이트 모델 (자체 라이선스). ([심층 가이드](https://godstale.mycafe24.com/?p=1242)) | `Model` | - | [huggingface.co/zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4) |
| **Mistral NemoChonk Nano 95B-A7B Preview** | NVIDIA와 공동 학습한 1M 컨텍스트 멀티모달 MoE 프리뷰 모델군의 Nano(95B, 활성 7B)로 단일 GPU 구동을 겨냥하며 Flash(422B)도 함께 소개됐습니다 (Mistral 5 Ecosystem Open-Weight License). ([심층 가이드](https://godstale.mycafe24.com/?p=1242)) | `Model` | - | [huggingface.co/mistralai/NemoChonk-Nano...](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| **Tencent Hy4.1 Flash** | 220B(활성 약 12B) 1M 컨텍스트 멀티모달 MoE 모델로 OSWorld 2.1 74.9%를 기록했습니다 (Tencent Hy License). ([심층 가이드](https://godstale.mycafe24.com/?p=1242)) | `Model` | - | [huggingface.co/tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash) |
| **Muse Glimmer 1.5 30B** | Meta Superintelligence Labs가 Apache-2.0으로 공개한 30B Dense 멀티모달·1M 컨텍스트 로컬 에이전트·코딩 모델. ([심층 가이드](https://godstale.mycafe24.com/?p=1245)) | `Model` | - | [huggingface.co/meta-models/Muse-Glimmer...](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) |
| **muse-inference** | Meta가 Muse 모델군(Glimmer 1.5 등)을 Apple Silicon·NVIDIA CUDA·AMD ROCm에서 바로 실행하도록 함께 공개한 Apache-2.0 로컬 추론 런타임. ([심층 가이드](https://godstale.mycafe24.com/?p=1245)) | `Tool/CLI` | 793 | [github.com/meta-models/muse-inference](https://github.com/meta-models/muse-inference) |
| **Qwen4-35B-A3B Multilingual-Fix LoRA** | 별도 학습 없이 최종 출력층에 Ridge 회귀 기반 언어 감지기 37개를 적용해 Qwen4-35B-A3B의 한자·외국어 혼입을 줄이는 17.67MiB 커뮤니티 LoRA (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/?p=1244)) | `Model` | - | [huggingface.co/LPFchan/Qwen4-35B-A3B-Mu...](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA) |
| **Splash** | Apple Silicon(M3 이상, macOS 26.4 이상) 전용으로 커스텀 Metal 커널·DFlash 2 추측 디코딩·SSD 메모리 스트리밍을 결합한 로컬 추론 엔진 (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/?p=1244)) | `Tool/CLI` | 5.3k | [github.com/incoai/splash](https://github.com/incoai/splash) |
| **MemT-1.0** | 트랜스포머 층 옆에 고정 크기 Native Memory Block과 MoS(Mixture-of-Storage)를 붙여 대화 길이와 무관한 기억 상태를 유지하는 공식 코드 (PolyForm Noncommercial 1.0.0, 비상업 한정). ([심층 가이드](https://godstale.mycafe24.com/?p=1246)) | `Framework/Harness` | 686 | [github.com/MemTensor/MemT-1.0](https://github.com/MemTensor/MemT-1.0) |
| **MemT-1.0-Nano** | Qwen3.6 백본 기반 MemT-1.0 소형 모델 가중치 (약 70GB, Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/?p=1246)) | `Model` | - | [huggingface.co/MemTensor/MemT-1.0-Nano](https://huggingface.co/MemTensor/MemT-1.0-Nano) |
| **MemT-1.0-Flash** | DeepSeek-V4-Flash 백본 기반 MemT-1.0 중형 모델 가중치 (MIT). ([심층 가이드](https://godstale.mycafe24.com/?p=1246)) | `Model` | - | [huggingface.co/MemTensor/MemT-1.0-Flash](https://huggingface.co/MemTensor/MemT-1.0-Flash) |
| **MemT-1.0-Pro** | NVIDIA와 협업해 Nemotron 3 Ultra 백본으로 제작한 MemT-1.0 대형 모델 가중치 (자체 라이선스). ([심층 가이드](https://godstale.mycafe24.com/?p=1246)) | `Model` | - | [huggingface.co/MemTensor/MemT-1.0-Pro](https://huggingface.co/MemTensor/MemT-1.0-Pro) |

## LLM 게이트웨이 & 초경량 모델

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **OmniRoute** | 수백 개의 LLM 모델을 하나의 통합 API 엔드포인트로 라우팅하는 MIT 라이선스 오픈소스 게이트웨이. ([심층 가이드](https://godstale.mycafe24.com/?p=1226)) | `Tool/CLI` | 97.9k | [github.com/cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) |
| **freellmapi** | 무료 티어를 제공하는 34개 제공사와 600여 개 모델 엔드포인트를 개인 실험용으로 정리한 저장소. | `Resource/Guide` | 70.7k | [github.com/tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) |
| **Cactus Compute (Needle & Mirage)** | 스마트폰·웨어러블·브라우저에서 도는 14MB 도구호출 모델(Needle)과 22MB 비전·OCR 모델(Mirage) 초경량 에지 AI 스위트. | `Model` | 15.7k | [github.com/cactus-compute/cactus](https://github.com/cactus-compute/cactus) |
| **Magpie (yetone/magpie)** | Claude, ChatGPT, Copilot 등 여러 AI 코딩 구독을 로컬 게이트웨이 하나로 묶어 한도 소진 시 자동 전환·이어쓰기를 지원하는 도구. | `Tool/CLI` | 53.6k | [github.com/yetone/magpie](https://github.com/yetone/magpie) |
| **SubQ Savant** | 최대 400만 토큰의 초장문 컨텍스트를 한 번에 읽고 처리하는 장문 특화 AI 모델. | `Model` | - | [subq.ai/introducing-subq-savant](https://subq.ai/introducing-subq-savant) |
| **Gemini Helium** | Google DeepMind가 2026-12-18 정식 출시한 고효율 모델로 1M 컨텍스트, API 입력 $1.50·출력 $7.50(100만 토큰당)이며 xhigh 설정에서는 출력 토큰이 많아집니다. ([심층 가이드](https://godstale.mycafe24.com/?p=1241)) | `Model` | - | [blog.google/innovation-and-ai/models-an...](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) |
| **OpenAI GPT-6.3 Astra** | 2026-12-11 출시된 OpenAI 플래그십 멀티모달·추론 모델로 네이티브 오디오·비디오와 24시간 지속 추론을 지원하며 API는 100만 토큰당 $8/$40입니다. ([심층 가이드](https://godstale.mycafe24.com/?p=1243)) | `Model` | - | [openai.com/index/introducing-gpt-6-3-astra](https://openai.com/index/introducing-gpt-6-3-astra/) |
| **Gemini Decision 2** | 긴 텍스트 생성을 생략하고 판정 확률·신뢰도 점수만 반환해 대량 문서 판정을 빠르게 처리하는 Gemini 전용 모델 (출력 토큰 $0). ([심층 가이드](https://godstale.mycafe24.com/?p=1241)) | `Model` | - | [blog.google/innovation-and-ai/models-an...](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) |

## 문서 파싱 & OCR

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **MarkItDown (Microsoft)** | PDF, Word, Excel, PowerPoint 등 다양한 문서를 LLM이 읽기 좋은 마크다운으로 초고속 변환하는 마이크로소프트 도구. ([심층 가이드](https://godstale.mycafe24.com/?p=867)) | `Tool/CLI` | 205.5k | [github.com/microsoft/markitdown](https://github.com/microsoft/markitdown) |
| **Docling (IBM)** | 표 구조와 스캔 문서 인식 정확도가 뛰어난 IBM 오픈소스 문서 파싱 라이브러리. | `Library` | 72.6k | [github.com/docling-project/docling](https://github.com/docling-project/docling) |
| **PaddleOCR (PaddleOCR-VL)** | 스캔본, 표, 순서도, 사진 속 숫자 인식에 강점을 가진 오픈소스 다국어 OCR 엔진. ([심층 가이드](https://godstale.mycafe24.com/?p=855)) | `Library` | 95.2k | [github.com/PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) |
| **MinerU 2.5** | 복잡한 학술 논문과 PDF 문서를 수식·표 포함 마크다운으로 깔끔하게 추출하는 오픈소스 문서 OCR 도구. ([심층 가이드](https://godstale.mycafe24.com/?p=855)) | `Tool/CLI` | 89.3k | [github.com/opendatalab/MinerU](https://github.com/opendatalab/MinerU) |

## 에이전트 샌드박스 & OS 유틸리티

| 이름 (Name) | 설명 (Description) | 유형 | ⭐ 스타 | 바로가기 (URL) |
|---|---|---|---:|---|
| **NVIDIA OpenShell** | AI 에이전트의 파일·프로세스·네트워크 접근과 자격 증명을 정책 기반으로 격리하는 NVIDIA 오픈소스 샌드박스. | `Tool/CLI` | 22.9k | [github.com/ai-openshell/openshell](https://github.com/ai-openshell/openshell) |
| **CubeSandbox** | AI 에이전트가 실행하는 코드를 안전하게 격리하는 텐센트 클라우드 기반 초경량 샌드박스. | `Tool/CLI` | 13.8k | [github.com/TencentCloud/CubeSandbox](https://github.com/TencentCloud/CubeSandbox) |
| **Flue** | 에이전트 실행 환경을 가볍게 격리해 안전한 자동화 작업을 지원하는 오픈소스 샌드박스. | `Tool/CLI` | 8.8k | [github.com/withastro/flue](https://github.com/withastro/flue) |
| **Omarchy v4.0** | Basecamp(Omacom 재단)가 개발자 환경에 맞춰 구성한 Arch 기반 리눅스 배포판. | `App` | 49.2k | [github.com/omacom/omarchy](https://github.com/omacom/omarchy) |
| **Hyprland** | 부드러운 애니메이션과 자동 타일링 레이아웃을 제공하는 Wayland 기반 리눅스 창 관리자. | `App` | 41.1k | [github.com/hyprwm/Hyprland](https://github.com/hyprwm/Hyprland) |
| **OpenLogi** | 무거운 Logitech Options+를 대체하기 위해 Rust로 작성된 가벼운 오픈소스 마우스·키보드 설정 도구. | `App` | 28.1k | [github.com/AprilNEA/OpenLogi](https://github.com/AprilNEA/OpenLogi) |
| **DiscImageStudio** | 이미지를 CD·DVD·BD-R 광학 디스크 기록면에 직접 새길 수 있는 디스크 이미지로 변환하는 오픈소스 도구. | `App` | 12.4k | [github.com/JiaFeiMiao-K-Cat/DiscImageSt...](https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio) |
| **CrossDesk** | WebRTC 기반 직접 스트리밍과 웹 브라우저 클라이언트를 지원하는 경량 크로스플랫폼 오픈소스 원격 데스크톱(GPL-3.0). ([심층 가이드](https://godstale.mycafe24.com/github-trending-weekly-dec-2nd-2026-ai-agents-local-inference-design/)) | `App` | 15.1k | [github.com/kunkundi/crossdesk](https://github.com/kunkundi/crossdesk) |
| **Bitcoin Core** | 비트코인 네트워크의 공식 레퍼런스 노드 구현체로, 풀 노드·지갑·RPC를 제공하는 C++ 오픈소스 (MIT, AI 프로젝트 아님 — 2026-12 CVE-2026-117348 보안 패치로 v30.5·v31.3·v32.1 업데이트 권고). ([심층 가이드](https://godstale.mycafe24.com/?p=1207)) | `App` | 92.6k | [github.com/bitcoin/bitcoin](https://github.com/bitcoin/bitcoin) |
| **Daytona** | AI 에이전트가 만든 코드를 실행하는 격리 샌드박스 클라우드 서비스 (Linux·Windows·macOS 지원, 초 단위 과금). 오픈소스 저장소 daytonaio/daytona는 2026년 6월 이후 유지보수가 중단됨. ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | - | [www.daytona.io](https://www.daytona.io) |
| **E2B** | AI 에이전트용 보안 클라우드 샌드박스(microVM)를 제공하는 오픈소스 인프라 (Apache-2.0, 사이트 e2b.dev). ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | 15.4k | [github.com/e2b-dev/E2B](https://github.com/e2b-dev/E2B) |
| **Modal** | GPU 추론과 격리된 에이전트 샌드박스 실행 환경을 함께 제공하는 서버리스 클라우드 플랫폼 (가입 필요, 유료). ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | - | [modal.com](https://modal.com) |
| **Cloudflare Containers & Sandbox SDK** | 격리된 Linux 컨테이너에서 에이전트 코드를 실행하는 Cloudflare의 샌드박스 (대기 시간의 CPU 비용을 제외하는 활성 CPU 과금, 네트워크 단계 시크릿 주입 지원). ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | - | [developers.cloudflare.com/containers](https://developers.cloudflare.com/containers/) |
| **Vercel Sandbox** | Firecracker microVM 기반으로 코드를 격리 실행하는 Vercel의 샌드박스 서비스 (서울 리전 지원). ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Tool/CLI` | - | [vercel.com/docs/vercel-sandbox](https://vercel.com/docs/vercel-sandbox) |
| **Amazon Bedrock AgentCore** | Firecracker microVM 격리, 스냅샷 복원, 유휴 시 0 스케일링, MCP 게이트웨이를 제공하는 AWS 관리형 에이전트 런타임. ([심층 가이드](https://godstale.mycafe24.com/ai-agent-cloud-sandbox-infrastructure-comparison-guide/)) | `Framework/Harness` | - | [aws.amazon.com/bedrock/agentcore](https://aws.amazon.com/bedrock/agentcore/) |
| **Cloudflare Sandbox SDK** | Cloudflare Workers와 Durable Objects 위에서 Firecracker microVM 기반 격리 코드 실행 환경을 띄우는 공식 SDK (Apache-2.0). ([심층 가이드](https://godstale.mycafe24.com/?p=1230)) | `Library` | 1.2k | [github.com/cloudflare/sandbox-sdk](https://github.com/cloudflare/sandbox-sdk) |
| **Argus** | 30일 리소스 이력과 파일 점유 추적을 지원하는 Rust·GPUI 기반 Windows 작업 관리자 (AGPL-3.0). ([심층 가이드](https://godstale.mycafe24.com/?p=1237)) | `App` | 44.8k | [github.com/Ray-lea/Argus](https://github.com/Ray-lea/Argus) |
| **Arke** | Rust와 GPUI로 만든 고속 Windows 파일 탐색기 (Linux 베타 지원, AGPL-3.0). ([심층 가이드](https://godstale.mycafe24.com/?p=1238)) | `App` | 32.4k | [github.com/Koimsurai/Arke](https://github.com/Koimsurai/Arke) |
| **TailRemote** | 0.5MB 네이티브 호스트로 Tailscale·LAN 환경에서 브라우저 원격 데스크톱을 제공하는 도구 (AGPL-3.0). ([심층 가이드](https://godstale.mycafe24.com/?p=1238)) | `Tool/CLI` | 20.3k | [github.com/LewisOrton/tailremote](https://github.com/LewisOrton/tailremote) |
| **iDroid** | 루팅이나 에뮬레이션 없이 안드로이드 일반 앱에서 iOS 등을 네이티브 실행하는 실험 프로젝트 (GPL-3.0, 실험 단계). ([심층 가이드](https://godstale.mycafe24.com/?p=1238)) | `Tool/CLI` | 23.8k | [github.com/tiann/iDroid](https://github.com/tiann/iDroid) |
| **Anthropic sandbox-runtime (srt)** | 명령 앞에 srt를 붙여 Docker 없이 macOS Seatbelt·Linux Bubblewrap 등 OS 격리 기능으로 AI 에이전트·MCP 서버의 파일 쓰기와 네트워크 도메인을 제한하는 경량 샌드박스 (Apache-2.0, 베타 연구 프리뷰). 파일 읽기는 기본 전체 허용이라 ~/.ssh·.env 같은 경로는 denyRead로 직접 막아야 함. ([심층 가이드](https://godstale.mycafe24.com/?p=1268)) | `Tool/CLI` | 8.8k | [github.com/anthropics/sandbox-runtime](https://github.com/anthropics/sandbox-runtime) |

---

### 다른 카테고리 둘러보기

[💻 IT · 코딩 & 개발 워크플로우](../01-coding-and-dev/README.ko.md) · [⚡ 생산성 · 협업 & 비즈니스](../02-productivity-and-business/README.ko.md) · [🎨 미디어 · 디자인 & 크리에이티브](../03-media-and-creative/README.ko.md) · [🎮 게임 개발 & 에셋 제작](../04-game-dev/README.ko.md) · [📚 교육 · 학습 & 연구](../05-education-and-research/README.ko.md) · **🖥️ 로컬 AI · 모델 서빙 & 인프라** · [🛡️ 보안 · 역공학 & OSINT](../07-security-and-osint/README.ko.md)
