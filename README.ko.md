🌐 [English](README.md) | **한국어 (Korean)**

# 🧰 Agent Toolbox

**AI 에이전트·스킬·오픈소스·앱 분야별 큐레이션 저장소**

AI 에이전트(Claude Code, Codex, Gemini 등)와 함께 활용할 수 있는 최신 GitHub 오픈소스, 스킬(Skills), MCP 서버, 앱, 라이브러리, 학습 자료를 **사용 분야별**로 정리한 저장소입니다.  
모든 항목은 **`[Name, Description, URL]`** 표준 구조로 관리되며, 누구나 한눈에 파악할 수 있도록 쉽고 담백한 설명을 제공합니다.

[![Version](https://img.shields.io/badge/Version-v1.0.1-brightgreen?style=flat-square)](CHANGELOG.md) ![Total Tools](https://img.shields.io/badge/Tools-433-blue?style=flat-square) ![Categories](https://img.shields.io/badge/Categories-7-green?style=flat-square) ![Guides](https://img.shields.io/badge/Claude%20Code%20Guides-5-purple?style=flat-square) ![Updated](https://img.shields.io/badge/Updated-2027--01--01-orange?style=flat-square)

> ⭐ GitHub 스타 수 기준일: `2027-01-01` (`scripts/update_stars.py`로 갱신). 웹 검색 페이지에서 **인기순**과 **이번 주 급상승순** 정렬을 쓸 수 있습니다.

## 🔍 도구 검색하기 (Search)

> **⚡ 실시간 검색창 (언어 자동 감지 EN/KO):** [**Agent Toolbox 검색 페이지 열기 (GitHub Pages)**](https://godstale.github.io/Agent-Toolbox/?lang=ko)  
> 키워드 입력창, 카테고리 필터, 유형별 필터로 원하는 도구를 즉시 찾을 수 있습니다.

GitHub 화면에서 바로 검색하려면 키보드에서 **`/`** 키를 누르거나 아래 인기 키워드 버튼을 클릭하세요:

[`🔎 Claude Code`](https://github.com/godstale/Agent-Toolbox/search?q=Claude+Code) [`🔎 MCP`](https://github.com/godstale/Agent-Toolbox/search?q=MCP) [`🔎 Skill`](https://github.com/godstale/Agent-Toolbox/search?q=Skill) [`🔎 Worktree`](https://github.com/godstale/Agent-Toolbox/search?q=Worktree) [`🔎 Sprite`](https://github.com/godstale/Agent-Toolbox/search?q=Sprite) [`🔎 Motion`](https://github.com/godstale/Agent-Toolbox/search?q=Motion) [`🔎 Local LLM`](https://github.com/godstale/Agent-Toolbox/search?q=Local+LLM) [`🔎 OCR`](https://github.com/godstale/Agent-Toolbox/search?q=OCR) [`🔎 Security`](https://github.com/godstale/Agent-Toolbox/search?q=Security) [`🔎 Design`](https://github.com/godstale/Agent-Toolbox/search?q=Design) [`🔎 Godot`](https://github.com/godstale/Agent-Toolbox/search?q=Godot) [`🔎 Memory`](https://github.com/godstale/Agent-Toolbox/search?q=Memory)

## 🔥 최신 AI 에이전트 트렌드 요약

- **프로그래밍 언어가 에이전트 하네스로: Blood·Rattle과 파생 도구 3종**: 프롬프트와 스킬을 넘어 AI 에이전트를 위한 언어 자체를 설계하는 흐름이 나타났습니다. OpenCode 팀 Anomaly의 Blood(MIT, 프리알파)는 증분 검사와 선택적 테스트로 수정 후 재검증을 약 0.2초로 줄이려 하고, Anthropic Rattle(Apache-2.0)은 AI가 쓴 시스템 코드를 증명 보조기로 검증하는 연구용 언어입니다. Blood Browser·Bloodshot·Firecrawl Blood 같은 파생 도구가 빠르게 나왔지만, 실제 웹 수집 속도는 Rust 버전과 거의 같았고 fcb는 JavaScript 렌더링을 지원하지 않으며 Blood 본체도 하위 호환성을 보장하지 않습니다. — [관련 심층 포스트](https://godstale.mycafe24.com/?p=1270)
- **에이전트 도구 켜기 전 3가지 점검: 접근 범위·데이터 반출·라이선스 (srt·NOCA·Anarlog·MLflow)**: 12월 5주 GitHub 트렌딩에서 에이전트 도구마다 실행 전에 설정과 약관을 확인해야 하는 항목이 공통으로 드러났습니다. Anthropic srt(Apache-2.0, 베타)는 파일 쓰기·네트워크는 막지만 읽기는 기본 전체 허용이라 denyRead를 직접 지정해야 하고, NVIDIA NOCA(v0.0.2)는 대상 컴퓨터 안에서 로그인된 계정 권한을 그대로 쓰므로 빈 가상머신에 붙여야 합니다. Anarlog는 전사·요약 모델 중 하나만 로컬이면 회의 내용이 외부로 나갈 수 있고, MLflow는 익명 텔레메트리가 기본 켜져 있으며, Deep-Live-Cam 모델은 비상업 연구용입니다. — [관련 심층 포스트](https://godstale.mycafe24.com/?p=1268)
- **3D·CAD·게임 엔진에 MCP 연결이 번진다: Epic 공식 Unreal 플러그인·Blender MCP·RhinoMCP**: 코딩 에이전트가 3D·CAD·게임 엔진 프로그램을 직접 조작하는 MCP 연결이 늘고 있습니다. Epic Games는 언리얼 엔진 5.8 이상에 MCP 서버를 내장하고 Claude Code용 공식 스킬 플러그인(MIT)을 냈으며, 건축에서는 RhinoMCP(MIT)가 Rhino 8에서 도면을 직접 그립니다. Blender MCP는 커뮤니티 프로젝트(GPL-3.0)이고 Rhino·Unreal은 사전 설정이 필요하며, 건축 도면은 법규·인허가를 전문가가 따로 확인해야 합니다. — [관련 심층 포스트](https://godstale.mycafe24.com/?p=1262)
- **루프드 트랜스포머가 오픈웨이트로 번진다: Inkling 2 Mini·Sabi Noema 1.5·GLM-5.4**: 일부 중간 층을 여러 번 반복 통과시켜 파라미터를 늘리지 않고 연산 깊이를 키우는 루프드 트랜스포머가 오픈웨이트 모델에 잇따라 쓰입니다. Inkling 2 Mini는 24개 층 중 12개를 3회 반복해 48층 효과를 내고(Apache-2.0), Sabi Noema 1.5는 Qwen3.8-27B에 LoopRes(R=2)를 적용했으며, GLM-5.4는 78개 층 중 28개를 2회 반복해 106층 깊이를 만듭니다. 표준 추론 엔진은 반복 층을 건너뛰어 전용 패치가 필요한 경우가 있고 GLM-5.4는 약 780GB 크기에 자체 라이선스라는 점, 성능 수치는 개발사 자체 측정이라는 점을 확인해야 합니다. — [관련 심층 포스트](https://godstale.mycafe24.com/?p=1242)

## 📖 클로드 코드 최신 사용법 & 변경사항 가이드

> 도구 목록이 아닌, 최신 모델과 공식 문서(2026년 11~12월 기준) 변화에 맞춰 바뀐 Claude Code 사용법·세팅·검증·신기능·Opus 5.5 프롬프트 실전 안내서  
> 👉 [**전체 가이드 허브 열기 (`08-claude-code-guides/README.ko.md`)**](08-claude-code-guides/README.ko.md) · [**웹 가이드 페이지 열기 (GitHub Pages)**](https://godstale.github.io/Agent-Toolbox/guides.html?lang=ko)

| 번호 | 가이드 제목 | 주제 | 핵심 내용 | 바로가기 |
|---:|---|---|---|---|
| 1 | **11월 공식 문서 기준 완전히 바뀐 Claude Code 사용법** | `Best Practices` | 2026년 11월 25일 앤트로픽 공식 문서 개편 기준: 버려야 할 옛 습관 3가지(강조 문구, 구형 사고 프롬프트, 긴 CLAUDE.md), 꼭 해야 할 2가지(구체적 지시·인터뷰, 자가 검증 증거), 헤맬 때 쓰는 비상 버튼 3종(Esc, /rewind, /clear) 정리. | [읽기](08-claude-code-guides/01-official-best-practices-2026-11.ko.md) |
| 2 | **현시점 정석 Claude Code 세팅: 자동 모드·거부 목록·샌드박스·훅 & 설정 보안** | `Setup & Security` | 앤트로픽 클로드 코드 팀(리디아 할리)이 정리한 정석 세팅 기준. 자동 모드(Auto Mode) 기본 전환 배경(사람 14% vs 분류기 89%), permissions.deny 하드 블록, /sandbox 격리, exit 2 검증 훅, 그리고 최근 보고된 .claude/settings.json 공급망 오염 대응법 정리. | [읽기](08-claude-code-guides/02-permissions-security-and-setup.ko.md) |
| 3 | **클로드 코드 팀의 버그 검증 체계 · 코드 모드 · 모델 선택 & 고수의 프롬프트 패턴** | `Verification & Prompts` | 최근 2주간 업데이트된 실전 엔지니어링 가이드 통합: 코드 90%를 AI가 짜는 클로드 코드 팀의 verify 스킬·3종 테스트·커밋 게이트, 도구 호출을 JS로 묶는 Code Mode, Claude 4종 모델 선택 기준, 그리고 Fable 5.2 화제작 50편의 설계·비평가 루프 패턴. | [읽기](08-claude-code-guides/03-verification-and-prompt-patterns.ko.md) |
| 4 | **Claude 프로젝트(Beta)·데스크톱 앱 활용법과 최신 신기능 7종·API 크레딧** | `New Features` | 터미널을 넘어 코디네이터 기반 클라우드 병렬 작업을 지원하는 Claude Projects(Beta)와 데스크톱 단축키·/btw 활용법, 그리고 11월 공개된 7대 신기능(미팅·화이트보드·시트·데이터·인터랙티브 커넥터·테마·어드바이저)과 Max/Ultra 월간 API 크레딧 수령 절차 정리. | [읽기](08-claude-code-guides/04-projects-desktop-and-workspace-features.ko.md) |
| 5 | **Anthropic Opus 5.5 프롬프트 작성 12계명 & 실전 운용 지침** | `Opus 5.5 Prompting` | Anthropic이 공개한 Opus 5.5 프롬프트 12계명 총정리: medium effort 기본값·세션 중 변경(캐시 유지), AGENTS.md 지원, 장시간 대화 재참조 방지, 자가 체크리스트로 중단 방지, 시간 예산 지정, 디자인 시스템 & PIL/OpenCV Zoom·Crop 토큰 절감 팁. | [읽기](08-claude-code-guides/05-opus-5-5-prompting-12-commandments.ko.md) |

## 📂 분야별 카테고리 (Categories)

| 분야 (Category) | 수록 수 | 주요 다루는 내용 | 폴더 바로가기 |
|---|---:|---|---|
| 💻 **IT · 코딩 & 개발 워크플로우** | 124개 | 코딩 에이전트 스킬, 멀티 에이전트 오케스트레이션·하네스, 코드 리뷰·지식 그래프, 테스트·CLI 및 백엔드 개발 도구 | [`01-coding-and-dev/`](01-coding-and-dev/README.ko.md) |
| ⚡ **생산성 · 협업 & 비즈니스** | 50개 | 업무·문서 자동화, 에이전트 메모리·위키, 회의 요약, 마케팅·SEO, 금융·가계부, 구직 및 스마트홈 연동 | [`02-productivity-and-business/`](02-productivity-and-business/README.ko.md) |
| 🎨 **미디어 · 디자인 & 크리에이티브** | 95개 | AI 영상·모션그래픽, 음성(TTS/STT)·작곡, 이미지·3D·CAD 생성, UI/UX Anti-Slop 디자인 스킬 및 웹 그래픽스 | [`03-media-and-creative/`](03-media-and-creative/README.ko.md) |
| 🎮 **게임 개발 & 에셋 제작** | 50개 | Godot·Bevy 등 게임 엔진 에이전트 스킬, 스프라이트 시트·도트 애니메이션 생성기, 픽셀 이펙트, 무료 에셋 | [`04-game-dev/`](04-game-dev/README.ko.md) |
| 📚 **교육 · 학습 & 연구** | 23개 | 오픈 AI 커리큘럼, 개인 튜터·AI 교실, 학술 논문·과학 연구 스킬, 학습 보조 스킬 및 프롬프트 레퍼런스 | [`05-education-and-research/`](05-education-and-research/README.ko.md) |
| 🖥️ **로컬 AI · 모델 서빙 & 인프라** | 77개 | 로컬 LLM 추론·파인튜닝 엔진, LLM 게이트웨이, 초경량 온디바이스 모델, 문서 파싱/OCR, 에이전트 샌드박스 | [`06-local-ai-and-infra/`](06-local-ai-and-infra/README.ko.md) |
| 🛡️ **보안 · 역공학 & OSINT** | 14개 | 보안 감사 스킬·CLI, 스킬 악성코드 스캐너, 리버스 엔지니어링·클린룸 분석, OSINT 점검 및 통합 인증 | [`07-security-and-osint/`](07-security-and-osint/README.ko.md) |

## 📋 전체 목록 한눈에 보기 (Quick Browse)

각 분야를 클릭해 펼쳐 보거나, 분야별 폴더의 `README.ko.md`에서 세부 분류별로 열람할 수 있습니다.

<details>
<summary><strong>💻 IT · 코딩 & 개발 워크플로우 (124개)</strong> — 클릭해서 펼치기</summary>

👉 [전체 상세 페이지 보기 (`01-coding-and-dev/README.ko.md`)](01-coding-and-dev/README.ko.md)

| 이름 (Name) | 설명 (Description) | URL |
|---|---|---|
| **Superpowers** | 기획 확인, 구현 계획, TDD 작성, 2단계 코드 리뷰로 이어지는 개발 워크플로우 스킬 모음 (필요한 하위 스킬만 선택 사용 권장). | [링크](https://github.com/obra/superpowers) |
| **Matt Pocock Skills (Grill-me 포함)** | 현업 엔지니어 맷 포콕의 AI 코딩 스킬 모음. 인터뷰 방식으로 기획을 검증하는 Grill-me와 세션 회고(/retro) 등을 제공. | [링크](https://github.com/mattpocock/skills) |
| **addyosmani/agent-skills** | 애디 오스마니가 정리한 프로덕트 수준 에이전트 스킬 모음 (spec, plan, build, test, review, simplify, ship 단계 지원). | [링크](https://github.com/addyosmani/agent-skills) |
| **pstack (Lauren Tan)** | 로렌 탄이 공개한 실전 코딩 에이전트 플러그인·스킬 묶음. 단계별 구현과 검증 루프를 구조화. | [링크](https://github.com/cursor/plugins/tree/main/pstack) |
| **Andrej Karpathy Skills** | 안드레이 카파시가 지적한 LLM 코딩 함정을 막기 위해 제3자가 단일 CLAUDE.md로 정리한 지침 (카파시 본인의 저장소가 아니며, 저장소에 LICENSE 파일 없음). | [링크](https://github.com/multica-ai/andrej-karpathy-skills) |
| **Ponytail** | 토큰 절약과 불필요한 코드 작성을 줄이기 위한 간결한 시니어 개발자 스타일 코딩 스킬. | [링크](https://github.com/DietrichGebert/ponytail) |
| **unclebob/ub-mode** | '클린 코드' 저자 로버트 C. 마틴(엉클 밥)의 개발 규율과 TDD 원칙을 에이전트에 적용하는 스킬. | [링크](https://github.com/unclebob/ub-mode) |
| **GoogleChrome/modern-web-guidance-src** | 코딩 에이전트가 오래된 폴리필 대신 최신 HTML·CSS·네이티브 브라우저 API와 Baseline 기준을 쓰도록 돕는 구글 크롬 공식 스킬·CLI. | [링크](https://github.com/GoogleChrome/modern-web-guidance-src) |
| **anthropics/skills (Skill Creator 포함)** | 앤트로픽 공식 에이전트 스킬 모음. 문서(pptx·xlsx 등) 작업 스킬과 스킬 제작·평가용 Skill Creator를 포함. | [링크](https://github.com/anthropics/skills) |
| **Supabase Agent Skills** | Supabase 데이터베이스, 인증, 마이그레이션 등 데이터 저장·관리 작업을 에이전트에 가르치는 공식 스킬 모음. | [링크](https://github.com/supabase/agent-skills) |
| **Vercel Agent Skills** | Next.js, React 서버 컴포넌트 및 배포 최적화를 위한 Vercel Labs 공식 에이전트 스킬 모음. | [링크](https://github.com/vercel-labs/agent-skills) |
| **Google Cloud Skills (google/skills)** | 구글 클라우드(GCP) 서비스 활용법을 100개 이상의 에이전트 스킬로 정리한 공식 저장소. | [링크](https://github.com/google/skills) |
| **android/skills** | CameraX, Jetpack Compose 등 안드로이드 앱 개발용 구글 공식 에이전트 스킬 모음. | [링크](https://github.com/android/skills) |
| **affaan-m/ECC (Everything Claude Code)** | 계획·리뷰·보안 역할의 서브에이전트와 수백 개의 스킬·훅을 통합한 대규모 에이전트 하네스. | [링크](https://github.com/affaan-m/ECC) |
| **Paseo** | Claude Code, Codex 등 여러 코딩 에이전트를 격리된 Git Worktree에서 동시에 돌리고 웹·모바일에서 제어·병합하는 워크스페이스 (Apache-2.0, 서드파티 구성요소 별도). | [링크](https://github.com/getpaseo/paseo) |
| **Worktrunk** | Git Worktree를 활용해 여러 코딩 AI에 각자 독립된 작업 폴더를 배정하고 완료 후 병합하는 CLI 도구. | [링크](https://github.com/max-sixty/worktrunk) |
| **OpenRig** | 리드 에이전트와 워커 에이전트로 역할을 분담해 작업을 지휘하는 에이전트 오케스트레이션 도구. | [링크](https://github.com/mvschwarz/openrig) |
| **ruflo** | Claude Code와 Codex 위에 올려 다중 에이전트 흐름을 조율하는 오케스트레이션 도구. | [링크](https://github.com/ruvnet/ruflo) |
| **DeepSeek Harness / DSH Desktop** | 모델·도구·스킬·작업 기록을 하나로 묶어 AI 에이전트를 실행하는 플러그인형 하네스 환경. | [링크](https://github.com/deepseek-ai/deepseek-harness) |
| **Google Research Harness²** | 에이전트 실행 환경을 스스로 실험하고 개선하는 자가 개선 하네스 연구 저장소. | [링크](https://github.com/google-research/harness2) |
| **GSD (Get Sh*t Done)** | 스펙 기반 개발과 컨텍스트 윈도우 관리에 초점을 맞춘 AI 코딩 워크플로우 프레임워크. (저장소는 2026-05-31 이후 보관(archived) 상태.) | [링크](https://github.com/gsd-build/get-shit-done) |
| **Agency Agents** | 개발·기획·아키텍처 등 분야별 전문 에이전트 페르소나를 명령어나 데스크톱 앱으로 손쉽게 설치·관리하는 도구. | [링크](https://github.com/msitarzewski/agency-agents) |
| **codex-plugin-cc** | Claude Code 세션 안에서 OpenAI Codex를 직접 호출해 코드 리뷰나 하위 작업을 위임하는 플러그인. | [링크](https://github.com/openai/codex-plugin-cc) |
| **t3code** | 채팅 중심 UI, Visual Replies, 승인 기반 Guest Links, T3 Connect 원격 접속을 제공하며 PC의 Claude Code·Codex·Cursor 등을 웹·데스크톱·휴대폰에서 관리하는 앱 (MIT, 상표권은 별도 제한). | [링크](https://github.com/pingdotgg/t3code) |
| **OpenMausBot** | 메신저 스타일 화면에서 Claude, Codex 등 로컬 코딩 에이전트를 권한 제어와 함께 운영하는 오픈소스 데스크톱 앱. | [링크](https://github.com/milind-soni/OpenMausBot) |
| **Nodeterm** | 여러 AI 에이전트 터미널을 무한 캔버스 위에 노드 형태로 띄워두고 상태를 한눈에 모니터링하는 앱. | [링크](https://github.com/eneskirca/nodeterm) |
| **Hermes Agent** | Nous Research의 오픈소스 로컬 AI 에이전트 및 봇 모드 실행 프레임워크. | [링크](https://github.com/NousResearch/hermes-agent) |
| **codebase-memory-mcp** | Tree-sitter로 코드베이스 전체를 오프라인 지식 그래프로 인덱싱해 탐색 토큰을 크게 줄여주는 로컬 MCP 서버. | [링크](https://github.com/DeusData/codebase-memory-mcp) |
| **Trail-code (구 Graft)** | 로컬에서 함수 호출 지도를 만들어 프롬프트마다 관련 파일 위치를 붙이고 수정 영향 범위(blast radius)를 알려주는 컨텍스트 레이어. | [링크](https://github.com/trailhq/trail-code) |
| **code-review-graph** | 저장소를 의존성 그래프로 구성해 AI가 리뷰에 꼭 필요한 파일만 읽도록 돕는 도구. | [링크](https://github.com/tirth8205/code-review-graph) |
| **open-code-review** | 알리바바 사내 코드 리뷰 경험을 바탕으로 규칙 매칭은 결정적으로, 맥락 판단은 LLM으로 분리한 코드 리뷰 도구. | [링크](https://github.com/alibaba/open-code-review) |
| **plannotator** | 에이전트가 세운 작업 계획과 코드 변경 사항을 브라우저에서 댓글로 검토해 한 번에 피드백을 돌려보내고, 받은편지함(Inbox)으로 여러 에이전트의 질문·검토 요청을 모아 처리하는 도구. | [링크](https://github.com/backnotprop/plannotator) |
| **Understand-Anything** | 대규모 코드베이스를 멀티 에이전트와 Tree-sitter로 탐색해 지식 그래프와 웹 대시보드로 시각화하는 플러그인. | [링크](https://github.com/KnowifyLab/Understand-Anything) |
| **Graphify** | 코드·문서·PDF를 로컬 Tree-sitter 기반 지식 그래프로 매핑해 에이전트 탐색 비용을 줄여주는 CLI 및 스킬. | [링크](https://github.com/Graphify-Labs/graphify) |
| **Archify** | 코드베이스나 시스템 설명을 분석해 아키텍처 다이어그램으로 자동 변환하는 도구. | [링크](https://github.com/tt-a1i/archify) |
| **NVIDIA SkillEvaluator** | AI 에이전트 스킬(SKILL.md)의 스키마·보안·실제 성능 향상 효과를 다단계로 검증하는 NVIDIA 오픈소스 평가 프레임워크. | [링크](https://github.com/NVIDIA/SkillEvaluator) |
| **chrome-devtools-mcp** | 에이전트가 실제 Chrome 브라우저를 열어 네트워크, 콘솔, 성능 프로파일까지 직접 점검하는 구글 공식 MCP 서버 (BSD-3-Clause). | [링크](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| **vercel-labs/agent-desktop** | OS 접근성 트리를 읽어 AI 에이전트가 Mac·Windows·Linux 데스크톱 앱을 직접 조작하도록 돕는 오픈소스 CLI·스킬. | [링크](https://github.com/vercel-labs/agent-desktop) |
| **vercel-labs/agent-browser** | 에이전트가 셸 명령으로 웹 브라우저를 간결하게 탐색·조작할 수 있도록 만든 CLI 도구. | [링크](https://github.com/vercel-labs/agent-browser) |
| **browser-use** | LLM 에이전트가 웹 브라우저의 클릭·입력·스크롤 작업을 자율적으로 수행하도록 연결하는 오픈소스 프레임워크. | [링크](https://github.com/browser-use/browser-use) |
| **Playwright** | 마이크로소프트의 크로스 브라우저 자동화 및 E2E UI 테스트 오픈소스 프레임워크. | [링크](https://github.com/microsoft/playwright) |
| **tester-army/e2e** | 기존 코드 테스트에 자연어 단계를 섞어 작성할 수 있는 E2E 테스트 프레임워크. | [링크](https://github.com/e2e-inc/e2e) |
| **Google ARTEMIS** | 자연어 지시로 안드로이드 앱 UI를 자동 조작하고 테스트하는 구글의 UI 테스트 에이전트. | [링크](https://github.com/google/artemis) |
| **CLI-Anything** | GUI 프로그램이나 일반 소프트웨어를 CLI 명령으로 감싸 에이전트가 실행할 수 있게 해주는 스킬·도구. | [링크](https://github.com/HKUDS/CLI-Anything) |
| **JetBrains Thinkrail** | JetBrains 인큐베이터에서 공개한 가벼운 데스크톱 AI 코딩 도구 (오픈소스 코딩 에이전트 pi 내장). | [링크](https://github.com/JetBrains/thinkrail) |
| **Open Interpreter** | 로컬 및 오픈 모델이 터미널에서 직접 코드를 실행해 작업을 처리하도록 돕는 오픈소스 코딩 에이전트. | [링크](https://github.com/openinterpreter/openinterpreter) |
| **Ghostty** | GPU 가속과 네이티브 UI를 지원하는 빠르고 가벼운 macOS·Linux용 터미널 에뮬레이터. | [링크](https://github.com/ghostty-org/ghostty) |
| **Expo Exact** | React 없이 선언형 뷰 언어로 웹·macOS·iOS·Linux 네이티브 앱을 만드는 AI 친화적 Rust 기반 크로스플랫폼 런타임. | [링크](https://github.com/expo/exact) |
| **drawDB** | 설치 없이 브라우저에서 바로 데이터베이스 ERD를 설계하고 SQL을 생성하는 오픈소스 편집기. | [링크](https://github.com/drawdb-io/drawdb) |
| **Appwrite** | 인증, 데이터베이스, 파일 저장소, 서버 함수, 호스팅을 한 번에 제공하는 오픈소스 백엔드(BaaS) 플랫폼. | [링크](https://github.com/appwrite/appwrite) |
| **Floci** | 외부 클라우드 계정 없이 내 PC에서 AWS·클라우드 환경을 빠르게 에뮬레이션하는 경량 오픈소스 도구. | [링크](https://github.com/floci-io/floci) |
| **Arcane** | 터미널 명령 대신 깔끔한 웹 대시보드에서 Docker 컨테이너·볼륨·Compose 스택을 관리하는 오픈소스 UI. | [링크](https://github.com/getarcaneapp/arcane) |
| **Coder** | 개발자와 AI 에이전트가 Docker·Terraform 기반으로 격리된 원격 개발 환경을 셀프 호스팅하는 플랫폼. | [링크](https://github.com/coder/coder) |
| **Supabase CLI** | 데이터베이스 스키마 마이그레이션, Edge Functions, 인증을 터미널에서 직접 제어하는 공식 CLI. | [링크](https://github.com/supabase/cli) |
| **Vercel CLI** | 프론트엔드·서버리스 배포와 환경 변수를 터미널과 에이전트 루프에서 직접 관리하는 공식 CLI. | [링크](https://github.com/vercel/vercel) |
| **GitHub CLI (gh)** | 이슈, PR, Actions 워크플로우, 릴리스를 터미널에서 에이전트와 함께 제어하는 GitHub 공식 CLI. | [링크](https://cli.github.com/) |
| **Google MCP Toolbox (genai-toolbox)** | 구글이 제공하는 데이터베이스·클라우드 연동용 오픈소스 MCP 서버 툴박스. | [링크](https://github.com/googleapis/mcp-toolbox) |
| **awesome-mcp-servers** | 전 세계 개발자들이 만든 Model Context Protocol(MCP) 서버를 분야별로 정리한 대표 큐레이션 목록. | [링크](https://github.com/punkpeye/awesome-mcp-servers) |
| **public-apis** | 개발자와 에이전트 프로젝트에 활용할 수 있는 무료 공개 API를 카테고리별로 모아둔 대표 북마크 저장소. | [링크](https://github.com/public-apis/public-apis) |
| **claude-quickstarts** | Claude API와 에이전트 기반 프로젝트를 빠르게 시작할 수 있도록 Anthropic이 제공하는 공식 템플릿 모음. | [링크](https://github.com/anthropics/claude-quickstarts) |
| **claude-code-tips** | 깃허브에서 화제가 된 Claude Code 실전 활용 팁과 워크플로우 노하우를 정리한 가이드. | [링크](https://github.com/ykdojo/claude-code-tips) |
| **RAD Debugger** | Epic Games가 공개한 다중 프로세스 지원 네이티브 디버거 (Windows 및 Linux 예비 지원). | [링크](https://github.com/EpicGames/raddebugger) |
| **LLVM Project** | Rust, Swift, Clang 등 현대 언어의 최적화와 기계어 생성을 담당하는 공용 컴파일러 인프라. | [링크](https://github.com/llvm/llvm-project) |
| **{fmt}** | 파이썬과 비슷한 직관적인 문법으로 안전하고 빠른 문자열 포매팅을 제공하는 C++ 오픈소스 라이브러리. | [링크](https://github.com/fmtlib/fmt) |
| **Modular Mojo** | 파이썬 문법 친화성과 시스템 언어급 성능을 결합한 AI 개발용 프로그래밍 언어 및 컴파일러. | [링크](https://github.com/modular/modular) |
| **LoopForge** | 텐센트가 공개한 AI 에이전트 팀 협업·위임 워크스페이스. 여러 에이전트에게 팀 단위 작업을 체계적으로 맡기고 관리. | [링크](https://github.com/Tencent/LoopForge) |
| **AG-UI** | AI 에이전트를 웹이나 앱 프론트엔드 화면에 연결하는 오픈 표준 프로토콜. MCP·A2A 규격과 함께 활용. | [링크](https://github.com/ag-ui-protocol/ag-ui) |
| **Gortex** | Tree-sitter(257개 언어)로 코드베이스를 로컬 지식 그래프로 인덱싱해 AI 에이전트의 탐색 성능과 토큰 효율을 높이는 Go 기반 MCP 엔진. | [링크](https://github.com/zzet/gortex) |
| **fast-anything** | 기존 프로젝트에서 성능 병목이 되는 필요한 부분만 선별해 Rust로 변환·가속해 주는 도구. | [링크](https://github.com/EL4CTEO/fast-anything) |
| **rust-anything** | 기존 앱(TS·Python·Go 등)을 Rust로 단계적 마이그레이션하면서 입출력 동작 동등성까지 자동 검증해 주는 CLI·에이전트 스킬. | [링크](https://github.com/erkamyaman/rust-anything) |
| **AppStoreCompliance** | 애플 App Store·구글 Play 제출 전 120여 종 심사 거절 원인과 개인정보·규제 준수 여부를 사전 점검해 주는 도구·플레이북. | [링크](https://github.com/mjmirza/app-store-compliance) |
| **MADR** | 마크다운으로 아키텍처 결정 기록(ADR)을 작성하고 Git으로 관리하는 오픈소스 템플릿 표준. AI 에이전트에게 설계 결정의 배경과 트레이드오프를 전달하는 데 유용. | [링크](https://github.com/adr/madr) |
| **Orca** | Claude Code, Codex, Grok 등 본인 구독 에이전트를 데스크톱·모바일·원격 런타임에서 병렬 실행하고 Git 워크트리 격리·봇으로 자동화하는 오픈소스 에이전트 IDE (MIT). | [링크](https://github.com/stablyai/orca) |
| **OpenCode** | 특정 모델 벤더에 묶이지 않고 터미널·데스크톱 앱에서 build(개발)/plan(읽기 전용) 모드를 Tab 키로 전환하는 MIT 오픈소스 AI 코딩 에이전트. | [링크](https://github.com/anomalyco/opencode) |
| **Vercel Skills CLI** | 여러 AI 코딩 에이전트에 Agent Skills를 설치·관리하는 Vercel Labs의 공개 CLI (npx skills, MIT). OpenGame 진입 스킬 설치에도 사용. | [링크](https://github.com/vercel-labs/skills) |
| **OpenUI** | JSON 대비 토큰을 줄인 스트리밍 전용 언어 OpenUI Lang으로 LLM 응답을 React·Vue·Svelte·모바일·메신저(Slack·Discord 등) 네이티브 UI로 렌더링하는 MIT 오픈소스 생성형 UI 프레임워크. | [링크](https://github.com/thesysdev/openui) |
| **OpenUI Agent Skill** | Claude Code·Codex·Cursor 등 AI 코딩 에이전트가 OpenUI 컴포넌트 라이브러리와 OpenUI Lang 기반 생성형 UI 앱을 설계·디버깅하도록 돕는 공식 Agent Skill. | [링크](https://github.com/thesysdev/skills/tree/main/skills/openui) |
| **OpenWorker** | 앤드류 응이 공개한 로컬 우선 데스크톱 AI 비서 앱과 에이전트용 Harness SDK(승인 게이트·Ollama 로컬 모델·25개 이상 외부 도구 연동, MIT). | [링크](https://github.com/andrewyng/openworker) |
| **QM (Quartermaster)** | Y Combinator 내부용으로 개발해 MIT로 공개한 팀 단위 멀티플레이어 AI 에이전트 하네스(Slack·웹 연동, 격리 워크스페이스·권한 관리). | [링크](https://github.com/yc-software/qm) |
| **Claude Code** | Anthropic의 터미널·IDE·SDK용 AI 코딩 에이전트. v2.1.334부터 1M 컨텍스트 모델의 기본 자동 압축(autocompact) 임계치를 400K 토큰 근처로 조정하고 /autocompact·/config·환경변수로 제어 지원. | [링크](https://github.com/anthropics/claude-code) |
| **Google Anneal** | Cargo에서 Rust MIR을 추출해 Lean 4로 unsafe 코드 안전성과 개발자 명세를 형식 검증하는 구글의 알파 단계 오픈소스 프레임워크(Apache-2.0). | [링크](https://github.com/google/anneal) |
| **OpenAI Codex Capture Plugin** | 실행 중인 앱을 Codex가 직접 조작해 스크린샷·전후 비교·짧은 시연 영상을 만들고 GitHub PR이나 GitLab MR에 첨부하는 OpenAI 공식 선택형 플러그인(공유 전 민감 정보 확인 필요). | [링크](https://help.openai.com/en/articles/20001731-capturing-screenshots-and-videos-in-codex) |
| **ICM Architect** | 번호를 붙인 폴더와 마크다운 파일로 AI 에이전트 작업 흐름을 새로 설계하거나 기존 폴더를 재구성하는 에이전트 스킬(MIT). | [링크](https://github.com/RinDig/icm-architect) |
| **OpenCLI** | 로그인된 Chrome 세션을 확장 프로그램과 로컬 데몬으로 연결해 170개 이상 웹사이트를 CLI 명령과 JSON으로 다루는 도구(Apache-2.0, 사이트 이용약관 확인 필요). | [링크](https://github.com/jackwener/OpenCLI) |
| **Laravel for Rust** | 라라벨 팀이 Tokio·Axum 기반으로 만든 Rust 풀스택 웹 프레임워크(MIT, 0.x 초기 버전). | [링크](https://github.com/laravel/rust) |
| **Paseo Hub** | GitHub·Linear·Slack·Discord 이벤트와 스케줄을 로컬 Paseo 데몬의 에이전트 세션으로 자동 연결하는 셀프호스팅 자동화 컨트롤 플레인 (Apache-2.0). | [링크](https://github.com/getpaseo/hub) |
| **better-claude** | Claude Code에 /timeline Git 스냅샷 되돌리기, 음성 요약, 이미지 미리보기, 구독 사용량 미터 등을 더하는 소형 플러그인·모드 모음 (MIT). | [링크](https://github.com/midudev/better-claude) |
| **claude-code-mods (hamzafer)** | 다음 단계 프롬프트 제안, 계정 사용량 표시줄, 보안 가드 등 Claude Code용 함수 훅 기반 모드와 테마 저장소 (MIT). | [링크](https://github.com/hamzafer/claude-code-mods) |
| **awesome-claude-code-mods** | 9,500개 이상의 Claude Code 모드를 설치 전 접근 권한 정보와 함께 색인한 커뮤니티 디렉터리 (CC0-1.0). | [링크](https://github.com/karanb192/awesome-claude-code-mods) |
| **Herdr** | Rust로 만든 경량 에이전트 네이티브 터미널 런타임·멀티플렉서로 Claude Code·Codex 등의 작업 상태(working/idle/blocked)를 추적하고 백그라운드에서 유지 (Apache-2.0). | [링크](https://github.com/herdrdev/herdr) |
| **OpenAI Plugins** | Figma·Notion·GitHub·Slack 등 60개 이상 외부 서비스를 연결하는 OpenAI 공식 Codex 플러그인 모음 (저장소에 라이선스 파일 없음). | [링크](https://github.com/openai/plugins) |
| **claude-code-best-practice** | Claude Code 신규 버전에 맞춰 출처가 달린 실전 요령 80여 개를 지속 갱신하는 커뮤니티 참고 저장소 (MIT). | [링크](https://github.com/shanraisshan/claude-code-best-practice) |
| **Context7** | AI 코딩 에이전트에 최신 라이브러리 공식 문서를 실시간으로 연결해 오래된 문법 오류를 줄이는 MCP 도구 (MIT). | [링크](https://github.com/upstash/context7) |
| **Monid** | 에이전트용 도구와 소셜 데이터 조회를 한곳에서 연결하는 오픈소스 라우터로, 저장소는 'OpenRouter for agent tools'로 소개합니다 (MIT). | [링크](https://github.com/monid-ai/monid) |
| **Gemini Skills** | 코딩 에이전트가 최신 Gemini API 규격을 따르도록 안내하는 Google 공식 스킬 모음 (Apache-2.0). | [링크](https://github.com/google-gemini/gemini-skills) |
| **Anthropic Claude Plugins Official** | Anthropic이 직접 관리하는 공식 Claude Code 플러그인 디렉터리 (Apache-2.0). | [링크](https://github.com/anthropics/claude-plugins-official) |
| **gstack** | Y Combinator 대표 게리 탄이 공개한 실브라우저 QA·코드 리뷰·위험 명령 차단 에이전트 스킬 모음 (MIT). | [링크](https://github.com/garrytan/gstack) |
| **Caveman** | 코드와 숫자는 유지하고 불필요한 설명 문장을 줄여 에이전트 토큰 사용량을 절약하는 스킬 및 로컬 프록시 (Apache-2.0). | [링크](https://github.com/JuliusBrussee/caveman) |
| **DeepSeek 3FS** | AI 학습·추론용 고성능 분산 파일 시스템으로 이레이저 코딩과 KVCache 전용 경로를 추가한 DeepSeek 저장소 (MIT). | [링크](https://github.com/deepseek-ai/3FS) |
| **PR-Agent** | GitHub PR에 /review 댓글로 코드 문제점과 누락된 테스트를 자동 검토하는 오픈소스 리뷰 도구로, 저장소는 qodo-ai에서 The-PR-Agent로 이전되었습니다 (MIT). | [링크](https://github.com/The-PR-Agent/pr-agent) |
| **Elephant-Goldfish Model** | 전체 맥락을 기억하는 설계 에이전트(코끼리)와 맥락 없이 새 시각으로 검토하는 리뷰 에이전트(금붕어)를 분리한 Google 오픈소스 플러그인 (Apache-2.0). | [링크](https://github.com/google/elephant-goldfish-model) |
| **claw-code** | 사람 개입 없이 AI 에이전트들이 Rust로 개발·유지보수하는 실험적 터미널 코딩 도구로, 저장소가 스스로 '박물관 전시물' 성격을 내세워 실무 도입은 신중해야 합니다 (MIT). | [링크](https://github.com/ultraworkers/claw-code) |
| **FreeHand** | Microsoft Research가 공개한 초경량 에이전트 하네스로 약 200단어 프롬프트, 단일 bash 도구, 자체 관리 컨텍스트와 비용·토큰 계기판을 갖췄습니다 (MIT). | [링크](https://github.com/microsoft/FreeHand) |
| **DSH Go** | DeepSeek Harness·Claude Code·Codex·Antigravity를 모바일과 PC에서 실행·원격 제어하는 커뮤니티 클라이언트 (AGPL-3.0, 비공식). | [링크](https://github.com/ccch1mneyyy/dsh-Go) |
| **Freefall** | 음성과 화면 기반으로 macOS 백그라운드 실행과 Windows·Linux 프리뷰를 지원하는 OpenAI Skydive 오픈소스 대안 (MIT). | [링크](https://github.com/walidboulanouar/freefall) |
| **DeskDive** | 21 MiB 이하 Rust 단일 바이너리로 빠른 로컬 화면 캡처와 즉시 제어권 회수를 제공하는 컴퓨터 조작 에이전트 (Apache-2.0). | [링크](https://github.com/lymvista/DeskDive) |
| **NVIDIA NOCA** | 호스트·OpenShell 샌드박스·대상 VM 3계층 격리와 외부 결정론적 검증으로 안전성을 높인 NVIDIA 컴퓨터 조작 에이전트 (Apache-2.0). | [링크](https://github.com/NVIDIA/NOCA) |
| **Gemini Computer Use (Mac)** | macOS 15 이상 Apple Silicon Mac에서 별도 백그라운드 가상 화면으로 앱과 파일을 조작하는 Gemini 에이전트 기능 (2026-12-15 한국 포함 4개국 개인 계정에 무료, 현재 영어 전용). | [링크](https://blog.google/innovation-and-ai/products/gemini-app/computer-use-mac/) |
| **OpenAI Skydive** | ChatGPT Pro·Business 등 유료 요금제 사용자가 실제 macOS 화면 위에서 실시간 커서·음성으로 작업을 맡기는 OpenAI 데스크톱 에이전트 (유료 전용). | [링크](https://openai.com/index/meet-skydive/) |
| **RSCode** | 기존 VS Code 설정과 확장 호환을 목표로 Rust로 재구현한 오픈소스 코드 편집기 (Apache-2.0). | [링크](https://github.com/rokartur/rscode) |
| **Agent Theater** | Claude Code의 로컬 작업 로그를 읽어 실시간 2D 픽셀아트 무대로 시각화하는 플러그인 (PolyForm Internal Use 1.0.0, 사내 사용 한정). | [링크](https://github.com/tarqmamdouh/agent-theater) |
| **claude-image-view** | 터미널 Claude Code 입력창에 붙여 넣은 이미지를 [Image #1] 대신 썸네일로 미리 보여 주는 모드 (MIT). | [링크](https://github.com/jarrodwatts/claude-image-view) |
| **Pi** | 통합 LLM API, 에이전트 루프, TUI, 코딩 에이전트 CLI를 갖춘 최소 기능 AI 에이전트 툴킷 (MIT). 접근 제어가 약해 중요 자료가 있는 PC에서는 격리 환경 실행 권장. | [링크](https://github.com/earendil-works/pi) |
| **OpenClaw** | 내 PC에서 상주하며 20종 이상의 메신저와 예약 작업으로 개인 업무를 처리하는 AI 비서 (MIT). 질문이 연결한 LLM 회사로 전송되므로 폴더·계정 권한을 미리 제한할 것. | [링크](https://github.com/openclaw/openclaw) |
| **Mobile Dive** | Skydive 방식의 화면 인식 제어를 아이폰 단독으로 구현한 iOS 앱. 애플 CoreDevice와 로컬 VPN으로 음성 명령 기반 앱 검색·지도 안내를 수행 (Apache-2.0). | [링크](https://github.com/PallavAg/mobile-dive) |
| **Reverse API Engineer** | 웹사이트에서 평소처럼 조작한 네트워크 트래픽을 분석해 타입이 지정된 Python·TypeScript API 클라이언트와 MCP 서버 코드를 자동 생성 (MIT). 대상 사이트의 자동 수집 약관 확인 필요. | [링크](https://github.com/kalil0321/reverse-api-engineer) |
| **Obscura** | Rust와 V8로 새로 만든 AI 에이전트용 헤드리스 브라우저로 CDP(Playwright·Puppeteer)와 MCP를 기본 지원 (Apache-2.0). 스크린샷 렌더링 모드는 메모리와 시간이 늘어남. | [링크](https://github.com/h4ckf0r0day/obscura) |
| **300 Free Resource Websites** | 디자인·개발·보안 등 19개 분야 무료 웹사이트 300곳을 링크 작동 여부와 가입·워터마크 조건과 함께 정리한 큐레이션 저장소 (라이선스 미명시). | [링크](https://github.com/Moh4696/300-free-resource-websites) |
| **Agentic Awesome Skills** | 4,009개 이상의 재사용 AI 에이전트 스킬 모음과 프로젝트 구조를 분석해 필요한 스킬만 고르는 AAS Core 설치기 (MIT). 외부 스킬에는 실행 스크립트가 있을 수 있어 설치 전 검토 필요. | [링크](https://github.com/sickn33/agentic-awesome-skills) |
| **Cost X-Ray** | Claude Code·Codex가 실제로 보내는 API 요청을 로컬 프록시로 분석해 기본 도구·MCP·스킬·대화별 토큰과 달러 비용 비중을 보여 주는 진단 도구 (MIT, macOS·Linux). | [링크](https://github.com/tigerless-labs/cost-xray) |
| **Blood** | OpenCode 팀(Anomaly)이 AI 코딩 에이전트를 주 사용자로 상정해 공개한 실험 프로그래밍 언어. 변경 범위만 약 0.2초에 증분 검사하고 오류 시 최소 재현 입력을 자동 축소 (MIT, 초기 단계). | [링크](https://github.com/anomalyco/blood) |
| **MLflow** | AI 에이전트·LLM 앱의 호출 과정·토큰·지연 시간을 추적하고, v3.19.0에서 실제 기록(Trace)을 평가·회귀 테스트 데이터셋으로 전환하는 오픈소스 AI 엔지니어링 플랫폼 (Apache-2.0). 익명 텔레메트리가 기본 켜져 있어 사내 서버에서는 MLFLOW_DISABLE_TELEMETRY=true로 끄는 것을 권장. | [링크](https://github.com/mlflow/mlflow) |
| **Blood Browser** | Chromium 없이 Blood로 처음부터 구현해 26MB 단일 파일로 동작하며 Playwright·Puppeteer·Selenium·MCP를 지원하는 경량 헤드리스 브라우저 (MIT). 새 구현이라 기존 브라우저와의 호환성은 직접 확인 필요 | [링크](https://github.com/context-dot-dev/blood-browser) |
| **Cursor Plugins** | 개발 도구·SaaS·금융뿐 아니라 Gopuff 식료품 주문·Tesla 차량 제어·Eight Sleep 침대 온도 조절까지 638개 공식 플러그인을 모아둔 Cursor 및 Grok Bot 생태계 공식 저장소. 다수 소비자·금융 플러그인은 Grok Bot 연동이 전제이고 저장소 루트에 통합 LICENSE 없음 | [링크](https://github.com/cursor/plugins) |

</details>

<details>
<summary><strong>⚡ 생산성 · 협업 & 비즈니스 (50개)</strong> — 클릭해서 펼치기</summary>

👉 [전체 상세 페이지 보기 (`02-productivity-and-business/README.ko.md`)](02-productivity-and-business/README.ko.md)

| 이름 (Name) | 설명 (Description) | URL |
|---|---|---|
| **OfficeCLI** | 마이크로소프트 오피스 설치 없이 단일 바이너리로 워드·엑셀·파워포인트 문서를 자동 수정하는 CLI 도구. | [링크](https://github.com/iOfficeAI/OfficeCLI) |
| **Taskwarrior** | 터미널에서 가볍고 빠르게 할 일과 이슈를 관리하는 오픈소스 커맨드라인 태스크 트래커. | [링크](https://github.com/GothenburgBitFactory/taskwarrior) |
| **Obsidian** | 마크다운 파일 기반 개인 지식 관리 앱. Claude Code 등 로컬 에이전트와 결합해 개인 비서·위키로 활용. | [링크](https://obsidian.md/) |
| **Meetily** | 클라우드 전송 없이 로컬에서 회의를 실시간 받아쓰고 화자 구분과 요약까지 처리하는 오픈소스 AI 회의 비서. | [링크](https://github.com/Zackriya-Solutions/meetily) |
| **i-have-adhd** | AI 에이전트가 긴 서론에 핵심을 묻어버리지 않고 결론부터 명확하게 답하도록 유도하는 응답 스타일 스킬. | [링크](https://github.com/ayghri/i-have-adhd) |
| **claude-mem** | 세션이 종료되면 맥락이 사라지는 문제를 보완해 작업 내용을 요약 저장하고 다음 세션에 필요한 만큼 복원하는 도구. | [링크](https://github.com/thedotmack/claude-mem) |
| **OpenViking** | AI 에이전트가 장기 맥락과 지식을 체계적으로 저장·조회할 수 있도록 설계된 컨텍스트 데이터베이스. | [링크](https://github.com/volcengine/OpenViking) |
| **Hindsight** | 에이전트의 과거 작업 기록과 회고 내용을 축적해 이후 판단에 반영하는 기억 시스템으로, Vectorize가 Hindsight AI로 사명을 바꾸면서 저장소가 hindsightai/hindsight로 이전되었습니다 (MIT). | [링크](https://github.com/hindsightai/hindsight) |
| **context-mode** | 코딩 에이전트의 도구 출력을 로컬 샌드박스와 SQLite FTS5에 격리해 컨텍스트 창 사용량을 줄이는 MCP 플러그인 (Elastic License 2.0, 오픈소스 라이선스 아님). | [링크](https://github.com/mksglu/context-mode) |
| **WeKnora** | 사내 문서를 넣으면 AI 에이전트가 상호 연결된 구조화 위키로 자동 정리해 주는 텐센트 오픈소스 지식 플랫폼. | [링크](https://github.com/Tencent/WeKnora) |
| **Semantica** | AI가 대화와 문서의 맥락을 지식 그래프로 기억하고 답변의 출처 근거까지 추적하게 하는 메모리 인프라. | [링크](https://github.com/semantica-ai) |
| **NVIDIA Auto-Ontology** | 사내 DB 스키마와 비즈니스 용어를 온톨로지로 컴파일해 자연어 질문을 정확한 SQL로 변환하는 오픈소스 프레임워크. | [링크](https://github.com/NVIDIA/auto-ontology) |
| **Agent-Reach** | 유료 공식 API 없이도 트위터(X), 레딧, 유튜브 등 주요 플랫폼의 웹 정보를 에이전트가 직접 수집·열람하게 돕는 도구. | [링크](https://github.com/Panniantong/agent-reach) |
| **Firecrawl** | 웹페이지를 LLM이 읽기 좋은 마크다운과 구조화 데이터로 변환하는 에이전트 특화 크롤링·검색 도구. | [링크](https://github.com/firecrawl/firecrawl) |
| **Scrapling** | 웹페이지 구조가 바뀌어도 원하는 요소를 스스로 다시 찾아내는 적응형 파이썬 크롤러 (MCP 연동 지원, 사용 시 사이트 약관 준수 필요). | [링크](https://github.com/D4Vinci/Scrapling) |
| **last30days-skill** | 최근 30일간의 레딧·X·유튜브·해커뉴스 여론과 논의를 모아 한 장의 리포트로 요약해 주는 리서치 스킬. | [링크](https://github.com/mvanhorn/last30days-skill) |
| **NotebookLM Skill (NotebookLM-PI)** | Google NotebookLM 리서치 워크플로우를 Claude Code 터미널 환경에서 연동해 활용하는 스킬. (저장소는 2026-09-10 이후 보관(archived) 상태.) | [링크](https://github.com/PleasePrompto/notebooklm-skill) |
| **marketingskills** | 전환율 최적화(CRO), 카피라이팅, SEO 등 마케터 실무용 에이전트 스킬 50여 종 모음. | [링크](https://github.com/coreyhaines31/marketingskills) |
| **claude-seo** | Claude Code용 SEO·GEO(생성형 검색 최적화) 점검 플러그인. 기술 감사, 스키마, 보안 노출 점검까지 지원. | [링크](https://github.com/AgriciDaniel/claude-seo) |
| **open-seo** | 웹사이트의 검색엔진 최적화 상태를 자동 점검하는 오픈소스 SEO 감사 도구. | [링크](https://github.com/open-seo) |
| **anthropics/knowledge-work-plugins** | 영업, 법무, 운영 등 비개발 직무별 업무 흐름을 지원하는 앤트로픽 공식 플러그인 모음. | [링크](https://github.com/anthropics/knowledge-work-plugins) |
| **anthropics/financial-services** | 투자 은행 및 자산관리 실무 분석을 위해 앤트로픽이 공개한 금융 특화 에이전트 모음. | [링크](https://github.com/anthropics/financial-services) |
| **Sure (we-promise/sure)** | 상업용 가계부 앱 Maybe Finance를 커뮤니티가 이어받아 발전시킨 자체 호스팅 오픈소스 개인 금융·가계부 웹앱. | [링크](https://github.com/we-promise/sure) |
| **daily_stock_analysis** | 관심 종목의 시세와 뉴스를 매일 수집해 LLM이 리포트를 작성하고 메신저·메일로 발송하는 자동화 도구 (학습·참고용). | [링크](https://github.com/ZhuLinsen/daily_stock_analysis) |
| **Vibe-Trading** | 자연어로 트레이딩 전략을 지시하고 백테스트·시뮬레이션을 수행하는 오픈소스 개인 트레이딩 에이전트 프레임워크. | [링크](https://github.com/HKUDS/Vibe-Trading) |
| **Kronos** | 금융 차트 데이터를 학습해 주가 흐름을 예측하는 연구용 모델 (실제 매매용 아님). | [링크](https://github.com/shiyu-coder/Kronos) |
| **Google TimesFM** | 구글 리서치가 공개한 시계열 데이터 예측 전용 파운데이션 모델. | [링크](https://github.com/google-research/timesfm) |
| **JobFinderOS (AI Job Search)** | Claude Code 위에서 채용 공고 평가, 이력서 맞춤 수정, 자소서·면접 준비를 자동화하는 AI 구직 비서. | [링크](https://github.com/matthewprice/JobFinderOS) |
| **Block Buzz** | Block(구 Square)이 공개한 사람과 AI 에이전트가 같은 채널에서 함께 일하는 협업 플랫폼. | [링크](https://github.com/block) |
| **Macro Workspace** | 메일, 채팅, 문서, 할 일, 에이전트를 한 작업공간에 모으고 공유 AI 메모리로 연결하는 협업 앱. | [링크](https://github.com/macro-org) |
| **ha-mcp (Home Assistant MCP)** | 스마트홈 플랫폼 Home Assistant를 Claude·ChatGPT에 연결해 자연어로 기기 제어와 자동화를 구성하는 MCP 서버. | [링크](https://github.com/homeassistant-ai/ha-mcp) |
| **AIRI** | 실시간 음성 대화와 Minecraft 플레이까지 지원하는 셀프호스팅 오픈소스 AI 컴패니언. | [링크](https://github.com/moeru-ai/airi) |
| **WorldMonitor** | 65개 이상의 실시간 글로벌 API 데이터를 3D 지구본 위에 시각화하는 오픈소스 대시보드 (AGPL). | [링크](https://github.com/koala73/worldmonitor) |
| **God's Eye View** | 실제 항공·선박·위성·교통 데이터를 3D 지구본에 올려 브라우저에서 관측하는 시각화 도구. | [링크](https://github.com/bilawalsidhu/gods-eye-view) |
| **Univer** | 엑셀 스프레드시트, 워드 문서, 슬라이드 편집기를 웹 애플리케이션에 직접 내장할 수 있는 오픈소스 라이브러리. | [링크](https://github.com/dream-num/univer) |
| **Ghost Downloader 3** | 일반 파일, 토렌트(Magnet/BT), 스트림 영상(M3U8/DASH)까지 앱 하나로 고속 멀티스레드 다운로드하는 크로스플랫폼 오픈소스 앱. | [링크](https://github.com/XiaoYouChR/Ghost-Downloader-3) |
| **AI Job Search** | Claude Code와 LaTeX 기반으로 채용 공고 평가, 맞춤형 이력서·커버레터 작성, 면접 준비를 자동화하는 로컬 구직 프레임워크 (MIT). | [링크](https://github.com/ai-job-search-dev/ai-job-search) |
| **Headroom** | 도구 출력·로그·JSON·RAG 청크를 LLM에 보내기 전에 로컬에서 압축해 입력 토큰을 줄이는 라이브러리·프록시·MCP 서버 (Apache-2.0, 효과는 제작자 벤치마크 기준). | [링크](https://github.com/headroomlabs-ai/headroom) |
| **AFFiNE** | 문서 정리와 화이트보드를 하나로 통합하고 로컬 우선 저장·MCP 문서 연동을 지원하는 오픈소스 지식 관리 앱(코어 MIT, 서버 일부 별도 라이선스). | [링크](https://github.com/toeverything/AFFiNE) |
| **LangBot** | Discord·Slack·LINE·Telegram·WeChat 등 메신저에 AI 에이전트와 워크플로·지식베이스·플러그인을 연결하는 오픈소스 봇 플랫폼 (Apache-2.0). | [링크](https://github.com/langbot-app/LangBot) |
| **Claude Explore** | Anthropic이 엄선한 공개 아티팩트와 사내 공유 아티팩트를 둘러보고 '내 버전 만들기'로 복제해 대화로 수정할 수 있는 클로드 웹·데스크톱 베타 기능. | [링크](https://claude.ai/explore) |
| **Knowledge Wiki (Anthropic Quickstart)** | 문서 묶음을 한 번 읽어 출처·충돌 정보를 남긴 마크다운 지식 위키로 만들어 두고 소형 모델이 읽기 전용으로 답하게 하는 Anthropic의 Managed Agents 참조 구현 노트북(MIT, 비용 절감 수치는 Anthropic 자체 벤치마크). | [링크](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki) |
| **Flectar Mail** | Electron 없이 순수 Rust 엔진으로 HTML 메일을 렌더링해 유휴 메모리 약 20MB를 목표로 한 초경량 메일 앱 (AGPL-3.0, 베타, Windows·macOS·Linux·Android·iOS). | [링크](https://github.com/flectar/mail) |
| **anarlog** | 회의방 봇 없이 로컬 오디오를 직접 녹음·전사·요약하는 Rust 기반 오픈소스 회의 노트 앱 (MIT). | [링크](https://github.com/fastrepl/anarlog) |
| **Yogurt** | 별도 회의 봇 없이 내 컴퓨터 안에서 회의를 녹음·받아쓰기·요약하는 무료 로컬 AI 회의록 앱 (MIT). | [링크](https://github.com/FrigadeHQ/yogurt) |
| **Rusty Teams** | Rust로 새로 만든 비공식 Microsoft Teams 경량 클라이언트로 한국어와 코딩 에이전트 초안 연동을 지원합니다 (MIT). | [링크](https://github.com/danieldaeschle/rusty-teams) |
| **Agent Memory** | Claude Code와 Codex가 API 키 없이 로컬 마크다운 폴더 하나로 의사결정 기록을 공유하고 한 줄 요약 검색으로 토큰을 줄이는 장기 기억 런타임 (MIT). | [링크](https://github.com/tigerless-labs/agent-memory) |
| **Horizon** | 해커뉴스·레딧·블로그·Bluesky·GitHub 트렌딩 글을 모아 AI가 0~10점으로 채점하고 중복을 합쳐 일일 마크다운 브리핑을 만들어 주는 오픈소스 AI 뉴스 레이더 (MIT, v2.1.0). 로컬 Ollama 모델도 연결할 수 있고, 정기 수신은 스케줄·전달 채널을 따로 설정해야 함. | [링크](https://github.com/Thysrael/Horizon) |
| **Firecrawl Blood (fcb)** | Rust 기반 Firecrawl Local의 스크래핑·크롤링·매핑·MCP 기능을 Blood로 재구현한 실험용 경량 바이너리 CLI (AGPL-3.0). JavaScript 렌더링 미지원, 제작자도 실사용은 Rust 버전 권장 | [링크](https://github.com/firecrawl/firecrawl-blood) |
| **Karpathy LLM Wiki** | 원본 노트를 불변 소스로 두고 로컬 LLM 에이전트가 ingest·query·lint 과정을 통해 마크다운 위키와 index.md·log.md를 누적 유지보수하는 안드레 카파시의 지식 베이스 패턴 (GitHub Gist 문서이며 설치형 도구 아님) | [링크](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) |

</details>

<details>
<summary><strong>🎨 미디어 · 디자인 & 크리에이티브 (95개)</strong> — 클릭해서 펼치기</summary>

👉 [전체 상세 페이지 보기 (`03-media-and-creative/README.ko.md`)](03-media-and-creative/README.ko.md)

| 이름 (Name) | 설명 (Description) | URL |
|---|---|---|
| **HyperFrames** | 에이전트가 작성한 HTML/CSS/GSAP 코드를 헤드리스 크롬으로 결정론적 영상으로 렌더링하는 코드형 비디오 엔진. | [링크](https://github.com/heygen-com/hyperframes) |
| **Remotion** | React 코드로 모션그래픽과 영상을 프로그래밍 방식으로 제작·렌더링하는 대표 오픈소스 프레임워크. | [링크](https://www.remotion.dev/showcase) |
| **OpenMontage** | 참고 릴스 분석부터 기획·편집까지 다중 에이전트 파이프라인으로 영상을 자동 제작하는 오픈소스 도구. | [링크](https://github.com/OpenMontageInc/OpenMontage) |
| **MoneyPrinterTurbo** | 주제 한 줄만 입력하면 대본, 음성, 자막, 배경음악까지 결합된 숏폼 영상을 자동 생성하는 오픈소스 도구. | [링크](https://github.com/harry0703/MoneyPrinterTurbo) |
| **video-use** | 타임스탬프 자막을 분석해 코딩 에이전트가 영상 컷 편집 목록을 작성하고 편집하게 돕는 도구. | [링크](https://github.com/browser-use/video-use) |
| **claude-video** | 영상 파일에서 프레임 이미지와 자막을 추출해 Claude가 시각적으로 분석할 수 있게 돕는 도구. | [링크](https://github.com/bradautomates/claude-video) |
| **OpenCut** | 브라우저에서 가볍게 실행되는 오픈소스 웹 기반 영상 편집기. | [링크](https://github.com/opencut-app/opencut) |
| **ArtCraft** | 2D 합성 및 3D 무대·포즈·카메라 구도를 직접 잡은 뒤 60여 종 AI 모델로 영상을 생성하는 오픈소스 데스크톱 IDE. | [링크](https://github.com/storytold/artcraft) |
| **Lemo-Opuscar** | Claude Code에서 영화 스타일의 영상 연출과 구성을 보조하는 크리에이티브 도구함. | [링크](https://github.com/lemomo-ai/lemo-opuscar) |
| **Manim (Community)** | 수학·알고리즘·기술 설명용 2D/3D 애니메이션을 파이썬 코드로 렌더링하는 오픈소스 엔진 (Claude Code 연동 활용). | [링크](https://github.com/ManimCommunity/manim) |
| **Opus 5.5 Motion Graphic Collection (claudevideo.org)** | Claude Opus 5.5로 제작된 코드 기반 모션그래픽 영상과 프롬프트를 모아둔 레퍼런스 컬렉션. | [링크](https://claudevideo.org/) |
| **awesome-opus5-5-videos** | 커뮤니티가 Claude Opus 5.5로 제작한 화제의 모션그래픽 영상과 프롬프트 큐레이션 저장소. | [링크](https://github.com/yihui-dev/awesome-opus5-5-videos) |
| **Skillry Motion Graphics Reference** | Opus 5.5 코드 렌더링 영상 사례와 프롬프트 구성을 함께 열람할 수 있는 레퍼런스 사이트. | [링크](https://skillry.dev/ai-videos/opus-5-5) |
| **Prompt Motion** | 코드 기반 AI 모션그래픽 제작을 위한 프롬프트 패턴과 레퍼런스 모음. | [링크](https://prompt-motion.com/) |
| **리틱체 (REATIC Font)** | 타이틀 디자인과 모션그래픽 스트레치 효과에 특화된 상업적 무료 한글 폰트 패밀리 (9종). | [링크](https://noonnu.cc/) |
| **Voicebox** | 목소리 클로닝부터 음성 받아쓰기까지 지원하는 오픈소스 AI 보이스 스튜디오. | [링크](https://github.com/jamiepine/voicebox) |
| **VoiceStudio** | 외부 서버 없이 로컬에서 음성을 생성하고 녹음·잘라내기·편집까지 지원하는 오픈소스 보이스 도구. | [링크](https://github.com/debpalash/VoiceStudio) |
| **Chatterbox (Chatterbox-nano)** | 일반 노트북에서도 가볍게 구동할 수 있는 Resemble AI의 오픈소스 음성합성(TTS) 모델. | [링크](https://github.com/resemble-ai/chatterbox) |
| **ACE-Step** | 허깅페이스와 깃허브에 공개된 오픈소스 AI 음악·작곡 생성 모델. | [링크](https://github.com/ACE-Music/ACE-Step) |
| **Suno** | 가사와 스타일 프롬프트만으로 보컬 포함 완성곡을 생성하는 대표 AI 작곡 서비스. | [링크](https://suno.com/) |
| **Deepgram Nova-3 / ElevenLabs / Cartesia Sonic** | 초저지연 받아쓰기(Deepgram Nova-3), 한국어 자연어 합성(ElevenLabs v3), 실시간 음성(Cartesia Sonic) 등 상용 음성 API. | [링크](https://deepgram.com/) |
| **ComfyUI** | 생성형 AI 모델과 연산을 노드(Node) 그래프로 연결해 이미지·비디오·3D·오디오 워크플로를 구축하는 대표 오픈소스 GUI 엔진. | [링크](https://github.com/Comfy-Org/ComfyUI) |
| **Meta Segment Anything (SAM)** | 텍스트나 클릭만으로 이미지·영상 속 특정 물체를 분리하고 배경을 제거하는 메타의 세그멘테이션 모델. | [링크](https://github.com/facebookresearch/segment-anything) |
| **HiDream** | 로컬 GPU 환경에서 고품질 이미지를 직접 생성할 수 있는 오픈소스 이미지 생성 모델. | [링크](https://github.com/HiDream-ai/HiDream-I1) |
| **Compositor** | 약 8~10MB의 초경량 용량으로 동작하는 macOS용 오픈소스 포토샵 대안 이미지 편집기. | [링크](https://github.com/robbietilton/Compositor) |
| **WaterMarks-Remover** | 이미지 워터마크 제거와 메타데이터 정리를 지원하는 오픈소스 유틸리티. | [링크](https://github.com/guillaumemeyer/watermarks-remover) |
| **TRELLIS.2 (Microsoft)** | 사진이나 문장으로 고품질 3D 에셋을 생성하고 재질이나 일부 영역만 부분 수정할 수 있는 마이크로소프트 오픈소스 3D 모델. | [링크](https://github.com/microsoft/TRELLIS.2) |
| **Modly** | 로컬 그래픽카드를 활용해 이미지나 프롬프트에서 3D 모델을 생성하는 오픈소스 도구. | [링크](https://github.com/lightningpixel/modly) |
| **Rodin Gen-2.5 (Hyper3D)** | 단일 이미지나 텍스트에서 정교한 3D 메시와 텍스처를 생성하는 상용 3D 생성 플랫폼. | [링크](https://hyper3d.ai/) |
| **text-to-cad** | 자연어 설명으로 3D 부품을 설계하고 STEP·STL·3MF·GLB 파일로 출력하는 오픈소스 CAD 도구. | [링크](https://github.com/earthtojake/text-to-cad) |
| **Pascal Editor** | 브라우저에서 바로 실행되며 MCP와 에이전트 스킬을 기본 지원하는 오픈소스 3D 건축 설계 도구. | [링크](https://github.com/pascalorg/editor) |
| **Three.js** | 웹 브라우저에서 WebGL·WebGPU 기반 3D 씬과 인터랙티브 그래픽을 구현하는 표준 자바스크립트 라이브러리. | [링크](https://github.com/mrdoob/three.js) |
| **Anime.js** | 가볍고 직관적인 문법으로 웹 2D·SVG·CSS 애니메이션을 구현하는 MIT 라이선스 라이브러리. | [링크](https://github.com/juliangarnier/anime) |
| **react-force-graph** | 2D·3D·VR 환경에서 노드-엣지(Node-Edge) 지식 그래프를 인터랙티브하게 시각화하는 React 라이브러리. | [링크](https://github.com/vasturiano/react-force-graph) |
| **Meta Astryx** | 메타가 사내에서 8년간 사용해 온 React 19 + StyleX 기반 디자인 시스템. 에이전트가 CLI·MCP로 공식 부품을 조회해 환각을 방지. | [링크](https://github.com/meta/astryx) |
| **impeccable** | 코딩 에이전트가 뽑아내는 평범한 UI를 polish·bolder·critique·audit 명령으로 세련되게 다듬는 디자인 언어 스킬. | [링크](https://github.com/pbakaus/impeccable) |
| **taste-skill** | AI 코딩 에이전트에게 구체적인 시각적 취향과 Anti-Slop 프론트엔드 기준을 심어주는 디자인 스킬. | [링크](https://github.com/Leonxlnx/taste-skill) |
| **ui-ux-pro-max-skill** | 50여 종 UI 스타일, 색상 팔레트, 타이포그래피, UX 가이드라인을 에이전트에 제공하는 종합 디자인 스킬. | [링크](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| **Nutlope/hallmark** | 기존 글꼴·색을 읽고 50개 테마 후보와 8개 브라우저 폭 검사를 거쳐 AI 티 나는 디자인을 개선하는 스킬. | [링크](https://github.com/Nutlope/hallmark) |
| **jakubkrehel/skills** | 디자인 엔지니어 Jakub Krehel의 여백·글꼴·색·접근성·문구 점검 UI 스킬 14종 모음. | [링크](https://github.com/jakubkrehel/skills) |
| **google-labs-code/stitch-skills** | 구글 Stitch 디자인 시스템과 MCP를 연동해 일관된 멀티페이지 UI를 생성하는 공식 스킬 모음. | [링크](https://github.com/google-labs-code/stitch-skills) |
| **diagram-design** | Claude Code로 27종의 고품질 아키텍처·개념 다이어그램을 자체완결 HTML로 생성하는 스킬. | [링크](https://github.com/cathrynlavery/diagram-design) |
| **kill-ai-slop** | AI가 생성한 UI와 디자인 결과물에서 천편일률적인 AI 특유의 느낌을 걷어내는 보정 스킬. | [링크](https://github.com/yetone/kill-ai-slop) |
| **im-not-ai / humanizer** | AI가 작성한 글의 번역투와 기계적 패턴을 자연스러운 사람 문체로 다듬어 주는 글쓰기 후처리 스킬. | [링크](https://github.com/blader/humanizer) |
| **ffmpeg-skill** | 영상 자르기, 자막 삽입, 리프레이밍 등 42개 FFmpeg 도구를 클라우드·API 키 없이 로컬에서 AI 에이전트가 직접 실행하게 해주는 스킬·MCP. | [링크](https://github.com/kajisho5/ffmpeg-skill) |
| **video-shotcraft** | 제품 사이트 화면을 캡처해 150여 종 홍보 영상 스킬과 음악·효과음으로 Remotion 기반 프로모션 영상을 제작하는 에이전트 스킬. | [링크](https://github.com/vincentwei1021/video-shotcraft) |
| **DriveBlox** | 주행 영상을 코드 정의 블록 월드(Blocks World)와 인스턴스 메모리로 변환해 일관되게 재생성하는 주행 영상 생성 모델. | [링크](https://minseop-kwak.github.io/DriveBlox/) |
| **VoltAgent/awesome-design-md** | 유명 서비스들의 디자인 시스템과 UI 규칙을 AI 에이전트가 바로 읽을 수 있는 마크다운(DESIGN.md)으로 정리한 큐레이션 저장소. | [링크](https://github.com/VoltAgent/awesome-design-md) |
| **Gemini 4 Live & Live Translate** | 초저지연 실시간 양방향 음성·영상 대화와 70개 이상 언어 실시간 음성 통역을 지원하는 구글의 최신 멀티모달 라이브 모델. | [링크](https://blog.google/innovation-and-ai/models-and-research/gemini-models/) |
| **ByteDance Seed TTS 3.0** | 대본 내 80여 종 오디오 제어 태그로 호흡·웃음·감정 등 목소리 연기를 세밀하게 연출하는 바이트댄스(BytePlus) 음성합성(TTS) 모델. | [링크](https://docs.byteplus.com/en/docs/byteplus-voice) |
| **Baidu Unlimited-SVG** | 일반 래스터 이미지를 깔끔한 벡터 SVG 파일로 재구성해 주는 바이두의 오픈소스 모델. | [링크](https://unlimited-svg.github.io/) |
| **ArtReveal** | 문과 서랍을 실제로 여닫을 수 있는 관절형(Articulated) 가구 3D 모델을 생성하는 연구 모델. | [링크](https://learnsyslab.github.io/artreveal/) |
| **SAFE-Hair** | 인물 사진에서 머리카락을 한 올 단위(Strand-level) 3D 구조로 정밀 복원하는 3D 헤어 생성 모델. | [링크](https://safe-hair.github.io/) |
| **GaussianDiT** | 3D Gaussian Splatting과 Diffusion Transformer로 방 하나 전체를 통째로 3D 씬으로 생성하는 모델. | [링크](https://gaussiandit.github.io/) |
| **Sculta (구 Forma)** | AI 에이전트를 위해 순수 Rust로 만든 초경량 헤드리스 3D 모델링 엔진·CLI·MCP 서버. 선언적 파이프 언어와 의미 기반 선택자를 쓰며, npm 패키지 sculta-3d(WASM)로도 실행 가능 (MIT, 이전 GPL-3.0에서 변경). | [링크](https://github.com/wrong-nebula/sculta) |
| **OpenDesign** | OpenGame을 만든 nexu-io의 로컬 우선 오픈소스 협업 AI 디자인 워크스페이스. 모션·프로토타입·웹사이트·영상 등을 에이전트와 함께 제작 (Apache-2.0). | [링크](https://github.com/nexu-io/open-design) |
| **Cohere Transcribe 2** | 한국어 포함 14개 언어, 10ms 단어 타임스탬프, 강제 정렬, Verbatim/Clean 모드를 지원하는 Apache 2.0 2B 오픈웨이트 음성인식(ASR) 모델. | [링크](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) |
| **Cohere Transcribe 2 Nano** | 450M 파라미터 크기로 원본 대비 1/4 용량에서 14개 언어 인식과 타임스탬프·vLLM 8,120 RTFx 고속 처리를 지원하는 경량 Apache 2.0 ASR 모델. | [링크](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) |
| **Juice-1** | 단일 파일 웹·모바일 UI의 시각적 레이아웃과 타이포그래피에 특화되어 스튜디오·API·MCP로 코딩 에이전트와 연동되는 MagicPath의 27B 디자인 모델. | [링크](https://tryjuice.ai/) |
| **FLUX 3.1 Image** | 텍스트→이미지 생성과 마스크·바운딩박스·최대 10장 참조 이미지 편집을 단일 모델로 통합하고 최대 4K 해상도를 지원하는 Black Forest Labs의 이미지 모델. | [링크](https://bfl.ai/blog/flux-3-1) |
| **Fish Audio S3 Pro** | 첫 오디오 지연 40~80ms, 68개 언어, 숫자·이메일·주소 문맥 정규화를 지원하는 실시간 음성 에이전트용 저지연 TTS 모델(Transcribe Stream 2 동시 공개). | [링크](https://fish.audio/blog/fish-audio-s3-pro/) |
| **AutoClip** | 긴 영상이나 유튜브 링크를 로컬에서 하이라이트 쇼츠로 분할하고 자막·썸네일·게시 문구까지 생성하는 오픈소스 영상 클리핑·MCP 도구(MIT). | [링크](https://github.com/zhouxiaoka/autoclip) |
| **Gemini Nano Banana 3** | 객체 개별 분리 편집, 3~6개 RGBA 레이어 분해, 라이브 텍스트 편집 가능 SVG 출력, HEX 색상·지정 폰트 제어, 최대 8K 업스케일을 지원하는 구글의 이미지 생성·편집 모델. | [링크](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) |
| **Real-ESRGAN** | 저해상도 일러스트·배경 이미지를 로컬에서 4배 이상 고해상도로 복원·확대하는 BSD-3-Clause 오픈소스 AI 업스케일러(2024년 8월 이후 업데이트 중단). | [링크](https://github.com/xinntao/Real-ESRGAN) |
| **UI Pattern Atlas** | 604개 UI·UX 패턴과 65쌍 비교를 한글·생김새·서비스명으로 찾고 React/Tailwind 코드 복사와 무료 MCP 서버를 쓰는 오픈소스 UI 사전(MIT, 사이트: ui-pattern-atlas.pages.dev). | [링크](https://github.com/ydj515/ui-pattern-atlas) |
| **Gestalt** | 직접 코드를 짜는 대신 크리에이티브 디렉터로서 코딩·에셋 모델에 구현을 지시해 웹 UI를 만드는 디자인 오케스트레이션 서비스 (가입 후 API 키로 사용, 벤치마크 순위는 개발사 발표 기준). | [링크](https://gestalt.stream) |
| **Handy** | 단축키로 음성을 녹음해 완전 오프라인으로 텍스트를 입력해 주는 무료 오픈소스 받아쓰기 데스크톱 앱 (macOS·Windows·Linux, MIT, 공식 사이트 handy.computer). | [링크](https://github.com/cjpais/Handy) |
| **Pocket City** | OpenStreetMap 지도 데이터와 AI 리서치로 원하는 동네·랜드마크를 계절·행사 전환이 가능한 오프라인 3D 손그림 미니 지도로 만드는 Claude Code·Codex·Cursor 스킬 (비상업 무료). | [링크](https://april-zhu.com/pocketcity/) |
| **MiniMax H3** | 텍스트·이미지·영상·오디오 입력을 통합 처리하고 스테레오 오디오가 동기화된 영상을 생성하는 MiniMax의 33B 오픈웨이트 멀티모달 영상 모델 (별도 커뮤니티 라이선스). | [링크](https://huggingface.co/MiniMaxAI/MiniMax-H3) |
| **FreeVideo** | Video DeltaNet과 int8 최적화로 RTX 30 시리즈 이상 8GB VRAM·16GB RAM PC에서 MiniMax H3 영상·이미지를 로컬 생성하게 해 주는 앱 (Apache-2.0). | [링크](https://github.com/FlashML-org/FreeVideo) |
| **ACE Music v1 Flash** | 프롬프트와 가사로 곡 전체를 내 컴퓨터에서 재생보다 빠르게 스트리밍 생성하는 로컬 추론용 오픈웨이트 음악 모델 (Apache-2.0, macOS·Windows·Linux). | [링크](https://github.com/ACE-Music/ACE-Music-V1-Flash) |
| **Vidu S3** | Shengshu Technology의 실시간 1080p 인터랙티브 아바타(Avatar)·영상 편집(Editing) 오픈소스 모델과 추론 코드 (Vidu S3 커뮤니티 모델 라이선스, 체크포인트는 별도 다운로드). | [링크](https://github.com/shengshu-ai/Vidu-S3) |
| **Cinetic** | 코딩 에이전트가 대본·타이밍·모션·음악 컷편집을 거쳐 수정 가능한 코드로 제품 소개 영상을 만드는 스킬 (MIT). | [링크](https://github.com/Leonxlnx/cinetic) |
| **Claude Animated Shorts** | Three.js와 Remotion으로 3D 배경 속 2D 캐릭터 애니메이션 쇼츠를 만드는 Claude 스킬 (MIT). | [링크](https://github.com/mromidev/claude-animated-shorts) |
| **Popost** | 10개 이상 SNS 링크의 영상·카드뉴스 구도를 분석해 편집 가능한 HTML 캔버스 코드로 리메이크하는 에이전트 도구 (자체 Popost License). | [링크](https://github.com/PopostAI/popost) |
| **MiniMax-H3 (Comfy-Org)** | ComfyUI 로컬 워크플로에서 MiniMax H3를 실행할 수 있도록 Comfy-Org가 패키징한 모델 배포 저장소 (라이선스는 모델 카드 확인). | [링크](https://huggingface.co/Comfy-Org/MiniMax-H3) |
| **MiniMax-H3-GGUF (Unsloth)** | 12GB급 소비자용 GPU에서도 메모리 오프로딩으로 MiniMax H3를 시험 실행할 수 있게 변환한 Unsloth GGUF 양자화 모델. | [링크](https://huggingface.co/unsloth/MiniMax-H3-GGUF) |
| **Google DeepMind Lyria 4** | 곡 구조를 먼저 설계하고 48kHz 최대 5분 완곡 생성·구간 재작성·스템 교체·장르 전환을 지원하는 Google DeepMind 음악 생성 모델. | [링크](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/) |
| **Meta Muse Realtime Voice** | 70개 이상 언어(한국어 집중 검증 포함)와 200개 이상 음성을 지원하고 대화 중 백그라운드 에이전트에 작업을 위임하는 Meta 실시간 음성 모델. | [링크](https://research.meta.ai/blog/muse-realtime-voice) |
| **Claude Quick Write & Voice Mode** | 데스크톱 앱 커서 위치에 음성으로 바로 입력하는 Quick Write, 한국어 포함 최대 50개 언어 음성 모드, 모바일 실시간 통역 베타를 묶은 Claude 음성 기능. | [링크](https://claude.com/resources/articles/talk-instead-of-type) |
| **ACE-Step 1.5** | Mac·AMD·Intel·CUDA 로컬 PC에서 게임 배경음과 음악을 무료로 생성하는 오픈소스 음악 모델 (MIT). | [링크](https://github.com/ACE-Music/ACE-Step-1.5) |
| **librosa** | 오디오 파일의 박자·템포·음향 특징을 수치로 추출해 영상 컷 편집 타이밍을 맞추는 데 쓰는 Python 오디오 분석 라이브러리 (ISC). | [링크](https://github.com/librosa/librosa) |
| **MCP for Blender** | LLM이 Blender를 직접 제어해 모델링·재질·조명·카메라 애니메이션을 만들게 연결하는 커뮤니티 MCP로, 옛 이름 blender-mcp에서 바뀌었습니다 (비공식, GPL-3.0). | [링크](https://github.com/ahujasid/mcp-for-blender) |
| **Google GNM** | 상업 이용이 가능한 Apache-2.0 오픈소스 3D 파라메트릭 인체 모델(GNM Head·Body 프리뷰)과 단안 표정 추론 스택 (Generative aNthropometric Model). | [링크](https://github.com/google/GNM) |
| **React Three Rapier** | React Three Fiber 3D 장면에 충돌·중력·마찰 등 실제 물리 시뮬레이션을 적용하는 Rapier 엔진 래퍼 (MIT). | [링크](https://github.com/pmndrs/react-three-rapier) |
| **MengTo Skills** | 디자이너 MengTo가 공개한 앱·게임·웹 VFX·UI용 에이전트 스킬 모음 (MIT). | [링크](https://github.com/MengTo/Skills) |
| **RhinoMCP** | Rhino 8과 Claude Code 같은 AI 에이전트를 MCP로 연결해 Python 스크립트로 2D 도면과 3D 형상을 직접 그리고 수정하는 오픈소스 브리지 (MIT). | [링크](https://github.com/jingcheng-chen/rhinomcp) |
| **Higgsfield MCP** | Claude·ChatGPT·Claude Code에서 이미지·영상 생성 모델을 자연어로 호출하는 Higgsfield의 호스팅 MCP·CLI 연동 (Higgsfield 계정 로그인 필요). | [링크](https://higgsfield.ai/mcp) |
| **NVIDIA Audio2Face-3D** | 대사 음성에서 ARKit 호환 블렌드셰이프 기반 립싱크와 표정 애니메이션을 만드는 NVIDIA의 오픈소스 모델·SDK·샘플 모음 (SDK는 MIT). | [링크](https://github.com/NVIDIA/Audio2Face-3D) |
| **transitions.dev** | 66개(무료 51개) 웹 UI 모션 전환 라이브러리와 라이브 수정·되돌리기를 지원하는 에이전트 스킬. 표준 라이선스 파일이 없고 일부 유료이므로 사용 조건 확인 필요. | [링크](https://github.com/Jakubantalik/transitions.dev) |
| **Open UI (21ar)** | 500개 이상 실제 앱의 2,400개+ UI 인터랙션 영상과 구현 가이드(DESIGN.md)를 모은 큐레이션 저장소 (라이선스 미명시). 생성형 UI 프레임워크 OpenUI(thesysdev)와는 다른 프로젝트. | [링크](https://github.com/21ar/open-ui) |
| **Google DemoLab** | Gemini 팀이 인터랙티브 데모 사이트 제작 노하우를 공개한 스킬·프롬프트·스크립트 모음. nano-banana-parallax(4K 2.5D 패럴랙스 웹)와 리서치·시각화·디자인 스킬 포함 (Apache-2.0). | [링크](https://github.com/google-gemini/demolab) |
| **NVIDIA NanoCode2Video (Nanolize)** | AI가 Blender 등 3D 코드를 작성하고 렌더링 결과를 보며 스스로 수정해 편집 가능한 3D 영상을 만드는 NVIDIA Research 프로젝트와 비용 절감용 스킬 (Apache-2.0). | [링크](https://github.com/NVlabs/nanolize) |
| **Deep-Live-Cam** | 사진 한 장으로 웹캠·영상 속 얼굴을 실시간 교체하는 오픈소스 프로그램 (코드 AGPL-3.0, 핵심 InsightFace 모델은 비상업 연구용). 실제 인물 얼굴은 동의를 받고 딥페이크임을 표시해야 하며, 릴리스 탭의 Ultimate 빌드는 유료 후원 트랙. | [링크](https://github.com/hacksider/Deep-Live-Cam) |
| **Bloodshot** | 3D 모델링·패스 트레이싱·물리 시뮬레이션·2D 모션·사운드 믹싱을 Blood 코드로 통합해 단일 바이너리로 렌더링하는 코드 우선 영상 스튜디오 (MIT) (0.1.0, 초기 단계) | [링크](https://github.com/anomalyco/bloodshot) |

</details>

<details>
<summary><strong>🎮 게임 개발 & 에셋 제작 (50개)</strong> — 클릭해서 펼치기</summary>

👉 [전체 상세 페이지 보기 (`04-game-dev/README.ko.md`)](04-game-dev/README.ko.md)

| 이름 (Name) | 설명 (Description) | URL |
|---|---|---|
| **pixelfx** | 이미지 파일 없이 코드로 불·폭발·얼음·번개 등 244종 픽셀 이펙트를 렌더링하고 투명 스프라이트 시트로 내보내는 MIT 라이브러리. | [링크](https://github.com/patch-gg/pixelfx) |
| **sprite-gen** | 그림 한 장에서 배경이 투명한 2D 게임 스프라이트 시트와 반복 동작 아틀라스를 생성·정렬하는 Python CLI 및 에이전트 스킬. | [링크](https://github.com/aldegad/sprite-gen) |
| **PerfectPixel Studio** | AI 생성 스프라이트의 배경 번짐과 프레임 떨림을 크로마키 매팅·무게중심 정렬·자동 검증 루프로 보정하는 스튜디오 앱. | [링크](https://github.com/gykim80/perfectpixel-studio) |
| **Agent Sprite Forge** | 마스터 캐릭터 이미지 한 장으로 대기·걷기·달리기·공격 동작 시트와 맵·타일 리소스를 투명 PNG·GIF로 제작하는 에이전트 스킬. | [링크](https://github.com/0x0funky/agent-sprite-forge) |
| **Codixel** | 참고 이미지를 도트 캐릭터로 변환하고 배경 제거·색상 양자화·코드 기반 애니메이션을 붙이는 Claude Code 스킬. | [링크](https://github.com/mankidev/codixel) |
| **Pixelbolt** | 색·모양·움직임이 담긴 JSON 설계도로 결정론적 도트 스프라이트·타일·이펙트를 렌더링하는 CLI·웹 스튜디오·MCP 서버. | [링크](https://github.com/skulitom/Pixelbolt) |
| **Sprite Sheet Diffusion** | 로컬 GPU에서 캐릭터 참고 이미지와 자세 순서를 입력해 일관된 2D 동작 프레임을 생성하는 확산 모델. | [링크](https://github.com/chenganhsieh/Sprite-Sheet-Diffusion) |
| **Game-Dev Agentic Skills** | Godot 4.7+와 Bevy 엔진용 에이전트 스킬 및 장르별 설계도 모음 (필요한 스킬을 골라 선택 설치 권장). | [링크](https://github.com/thedivergentai/Game-Dev-Agentic-Skills) |
| **Claude Code Game Studios** | 기획·엔지니어링·QA 등 역할별 서브에이전트 체계를 구성해 Claude Code를 1인 게임 개발 스튜디오처럼 운영하는 프레임워크. | [링크](https://github.com/Donchitos/Claude-Code-Game-Studios) |
| **Kenney Assets** | 2D 스프라이트, 타일맵, UI, 3D 로우폴리 모델, 효과음을 CC0(퍼블릭 도메인) 무료 라이선스로 제공하는 인디게임 표준 에셋 라이브러리. | [링크](https://kenney.nl/assets) |
| **Higgsfield Playable** | 텍스트나 참고 게임 플레이 영상을 바탕으로 실행 가능한 브라우저 게임 코드와 리소스를 함께 생성하는 프로토타이핑 서비스. | [링크](https://higgsfield.ai/playable) |
| **AnyPS5** | PS5 실행 파일을 에뮬레이터 없이 Linux·Windows용으로 다시 링크하는 실험적 오픈소스 프로젝트. | [링크](https://github.com/boykopovar/AnyPS5) |
| **Quixel Megascans (Fab)** | 언리얼·게임·3D 제작에 쓰이는 초고품질 포토스캔 3D 에셋·표면·식생 라이브러리 전체(약 23,000개)를 Fab에서 무료 제공. | [링크](https://www.fab.com/sellers/Quixel) |
| **OpenGame** | Claude Code, Codex, Cursor 등 22종 로컬 AI 코딩 에이전트에 웹 게임 템플릿, 자동 플레이테스트, 예고편 렌더링 MCP 도구를 연결하는 오픈소스 게임 스튜디오 (Apache-2.0, 0.0.1 초기 단계). | [링크](https://github.com/nexu-io/opengame) |
| **plinkfx** | 303종 게임 효과음(각 4개 변형, LUFS 음량 정규화)을 코드 파라미터로 정의하고 3.1kB 웹 플레이어·WAV/OGG CLI·30ms 중복 방지를 제공하는 오픈소스(소리 CC0 1.0, 코드 MIT). | [링크](https://github.com/maximilianfeix/plinkfx) |
| **pixelcore** | 이미지·영상 생성 AI 없이 WebGL2 엔진과 코드만으로 조명·그림자가 계산된 픽셀 아트, 루프 애니메이션, 플레이 가능한 HTML 게임을 만드는 에이전트 스킬 (MIT). | [링크](https://github.com/xikhar/pixelcore) |
| **Unity MCP** | AI 에이전트가 Unity Editor의 에셋·씬·스크립트·VFX 파티클을 직접 제어하게 연결하는 오픈소스 MCP 브리지 (MIT). | [링크](https://github.com/CoplayDev/unity-mcp) |
| **Godot AI** | Godot 4.7 이상 에디터와 AI 코딩 에이전트를 연결해 씬·HUD·코드를 제어하는 무료 MCP 서버·애드온 (MIT). | [링크](https://github.com/hi-godot/godot-ai) |
| **Unity Agent Plugin & Skills** | Unity Technologies가 공식 제공하는 코딩 에이전트용 Unity 워크플로 스킬과 에디터 제어 플러그인 (Unity Companion License, Unity 의존 프로젝트용). | [링크](https://github.com/Unity-Technologies/skills) |
| **blender-skills** | 블록아웃부터 리깅·애니메이션·엔진 내보내기까지 94개 전문 Blender 워크플로 스킬을 제공하는 MCP 기반 모음 (MIT). | [링크](https://github.com/arjun988/blender-skills) |
| **threejs-skills** | Three.js 최신 API 기준으로 셰이더·포스트프로세싱·성능 코드를 정확히 작성하도록 돕는 13개 에이전트 스킬 모음 (MIT). | [링크](https://github.com/CloudAI-X/threejs-skills) |
| **threejs-game-skills** | 브라우저 3D 게임의 게임플레이·그래픽·UI·QA를 단계별로 제작하는 Three.js 에이전트 스킬 모음 (MIT). | [링크](https://github.com/majidmanzarpour/threejs-game-skills) |
| **claude-gamedev-kit** | 자연어 한 문장으로 게임 사양 작성·설계·빌드 사이클을 분업 처리하는 Claude Code 게임 개발 킷 (MIT). | [링크](https://github.com/dudwns0921/claude-gamedev-kit) |
| **GameFactory-3A** | 기획부터 이미지·3D·모션·오디오·코드까지 UE5·Unity·Godot·Three.js 연동을 지원하는 3A 게임 생성 프레임워크 (Apache-2.0). | [링크](https://github.com/OpenDCAI/GameFactory-3A) |
| **video-to-game** | 10~15초 게임 플레이 영상을 분석해 fal.ai 에셋과 Three.js 코드로 플레이 가능한 웹 게임으로 바꾸는 스킬 (MIT, fal 유료 키 필요). | [링크](https://github.com/lovisdotio/video-to-game) |
| **Just Add Z** | 사진 1장에서 3D 캐릭터 생성·리깅·Mixamo 동작 적용·스킬 이펙트를 Claude 채팅으로 처리하는 워크스페이스 (MIT). | [링크](https://github.com/lurkar/just-add-z) |
| **raea** | Rust와 Bevy 기반으로 React/TypeScript 코드를 로컬 GPU에서 3D 게임·영상으로 렌더링하는 엔진 (FSL-1.1, 이후 Apache-2.0 전환). | [링크](https://github.com/shinyobjectz/raea) |
| **Motion2MixamoRig** | 일반 영상 속 사람의 움직임을 추출해 Adobe Mixamo 리깅 3D 캐릭터에 리타게팅하는 오픈소스 파이프라인 (Apache-2.0). | [링크](https://github.com/MaxLiu22/Motion2MixamoRig) |
| **2dimg2motion** | 정적 2D 캐릭터 이미지를 스타일이 일관된 투명 배경 애니메이션 시퀀스와 스프라이트 시트로 바꾸는 에이전트 스킬 (MIT). | [링크](https://github.com/WU-HAOTIAN34/2dimg2motion) |
| **PixelOE** | 대비 인식 윤곽 보강(Contrast-Aware Outline Expansion) 방식으로 일러스트를 디테일이 살아 있는 도트풍 이미지로 변환하는 오픈소스 (Apache-2.0). | [링크](https://github.com/KohakuBlueleaf/PixelOE) |
| **pixel-asset-gen** | AI 모델이나 API 키 없이 순수 Python 수학 알고리즘으로 캐릭터·적·지형·이펙트 도트 스프라이트와 Godot 애니메이션을 일괄 생성하는 도구 (MIT). | [링크](https://github.com/MozeeB/pixel-asset-gen) |
| **texel-studio** | 디퓨전 대신 AI 에이전트가 붓 도구로 한 칸씩 직접 칠하고 스스로 검수하며 로컬 Ollama 연동을 지원하는 픽셀 아트 스튜디오 (자체 Texel Studio License). | [링크](https://github.com/EYamanS/texel-studio) |
| **aseprite-mcp (diivi)** | Claude Code 등 AI 에이전트가 Aseprite API를 Lua 스크립트로 제어해 캔버스·레이어·애니메이션을 편집하는 MCP 서버 (MIT). | [링크](https://github.com/diivi/aseprite-mcp) |
| **aseprite-mcp (MalloyTheDev)** | 165개 도구로 Aseprite를 헤드리스 제어하고 프레임 비교·팔레트 준수·루프 검증까지 수행하는 MCP 서버 (MIT). | [링크](https://github.com/MalloyTheDev/aseprite-mcp) |
| **Pixelorama** | 레이어·애니메이션 타임라인·어니언 스키닝·타일맵·3D 레이어를 지원하는 무료 오픈소스 도트 편집기 (MIT). | [링크](https://github.com/Orama-Interactive/Pixelorama) |
| **nb3-pixel-character-craft** | CC0 2-Bone IK 8방향 등각·4방향 탑다운·횡스크롤 마네킹과 격자 추출기로 픽셀 캐릭터 시트를 만드는 에이전트 스킬 (코드와 에셋 이중 라이선스). | [링크](https://github.com/cayden970207/nb3-pixel-character-craft) |
| **SpriteCast** | 3D 마네킹 86종 동작과 CC0 이펙트 253종을 바탕으로 정확한 카메라 각도의 8방향 도트 스프라이트를 뽑는 Claude Code 플러그인 (MIT). | [링크](https://github.com/Sunghwan0112/spritecast) |
| **Picxel** | Codex 세션의 이미지 도구와 로컬 격자 알고리즘으로 참고 그림을 32·64·128px 투명 PNG 도트 에셋으로 변환하는 스킬 (GPL-3.0). | [링크](https://github.com/See-Sol-Lab/Picxel) |
| **pixel-cat** | 네트워크 호출 없이 로컬에서 이미지·GIF·영상·스프라이트 시트를 픽셀 아트로 변환하는 오프라인 에이전트 도구 (MIT). | [링크](https://github.com/pyros-projects/pixel-cat) |
| **gorest-2d-animation-spritesheet-generator** | 12·16프레임 스프라이트 시트를 배경 위에 올려 걷기 장면을 실시간으로 미리 보고 Codex로 편집하는 로컬 워크스페이스 (코드 MIT). | [링크](https://github.com/NO6KIKO/gorest-2d-animation-spritesheet-generator) |
| **MonoPix** | 흐릿한 AI 픽셀 그림을 설치 없이 브라우저(mono-pix.com)에서 정확한 픽셀 격자로 보정하는 무료 오픈소스 (MIT). | [링크](https://github.com/handsupmin/mono-pix) |
| **Eteru ThreeJS VFX** | 브라우저에서 4,800여 종 이상 절차적 3D VFX를 미리 보고 로컬 MCP 24개 도구로 편집해 5대 엔진용 아틀라스·3D 모듈로 내보내는 도구 (Apache-2.0). | [링크](https://github.com/SunneV/Eteru-ThreeJS-VFX) |
| **TsubuNova** | API 키나 무거운 엔진 없이 오프라인 브라우저에서 파티클·셰이더를 조합해 Unreal·Unity·Godot·PNG 시트로 내보내는 3D VFX 에디터 (MIT). | [링크](https://github.com/HarukiExplorer/TsubuNova) |
| **UE-VFX-Skill** | 참고 영상이나 시안을 바탕으로 Unreal Engine 5 나이아가라(Niagara) 이펙트를 설계·수정하는 Claude Code·Codex 스킬 (MIT, 문서는 중국어 중심). | [링크](https://github.com/DaxingVFX/UE-VFX-Skill) |
| **three.quarks** | 웹 에디터(quarks.art)와 WebGL/WebGPU 배치 렌더러를 지원하는 Three.js용 범용 파티클·VFX 엔진 (MIT). | [링크](https://github.com/Alchemist0823/three.quarks) |
| **GODOT-VFX-LIBRARY** | Godot 4 액션 게임용 파티클 35종 이상, 셰이더 17종 이상, 화면 흔들림·프리즈 프레임 매니저를 담은 라이브러리 (MIT). | [링크](https://github.com/haowg/GODOT-VFX-LIBRARY) |
| **PixelForge AI** | 244종 pixelfx 절차적 도트 VFX와 로컬 MCP 브러시, Unity·Godot 4·Phaser·Aseprite 내보내기를 결합한 스튜디오 (AGPL-3.0). | [링크](https://github.com/Suturobery/pixelforge-ai) |
| **VFXKit Lite** | Godot 4 전용 검기·타격·번개 3종 스킬 이펙트를 모던·툰·PSX 3가지 화풍으로 제공하는 무료 샘플 이펙트 팩 (itch.io). | [링크](https://guardianhatch.itch.io/vfxkit-lite) |
| **Unreal Engine Skills for Claude Code** | Epic Games가 공개한 Claude Code용 공식 스킬 플러그인으로, UE 5.8+ 내장 MCP 서버(30개 이상 툴셋)를 통해 액터 배치·블루프린트·머티리얼·나이아가라 VFX를 조작 (MIT). | [링크](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) |
| **Wet Pixels** | 이미지 생성 AI 없이 로컬 Python 툴킷과 Claude Code·Codex 스킬로 2D 도트 스프라이트를 편집·내보내고, Godot 4.8에서 실시간 3D 조명·날씨·빗물 반사를 구현하는 오픈소스 도구 (MIT, v0.2.0-alpha.1). 초기 알파 단계이며 Claude Code·Codex 사용료는 별도 | [링크](https://github.com/DeadInternetStudios/wet-pixels) |

</details>

<details>
<summary><strong>📚 교육 · 학습 & 연구 (23개)</strong> — 클릭해서 펼치기</summary>

👉 [전체 상세 페이지 보기 (`05-education-and-research/README.ko.md`)](05-education-and-research/README.ko.md)

| 이름 (Name) | 설명 (Description) | URL |
|---|---|---|
| **Microsoft AI-For-Beginners** | PyTorch와 TensorFlow를 함께 다루는 마이크로소프트의 24강 무료 AI 입문 커리큘럼. | [링크](https://github.com/microsoft/AI-For-Beginners) |
| **LLM Agent Book (AI-Agent-Book)** | AI 에이전트 아키텍처 설계 이론과 90여 개 실습 코드를 무료 공개한 오픈소스 교재. | [링크](https://github.com/kyopark2014/llm-agent-book) |
| **500+ AI/ML/DL Projects with Code** | 기초 선형대수부터 딥러닝·컴퓨터 비전·자율 에이전트까지 수백 개 실습 코드를 모은 오픈 학습 저장소. | [링크](https://github.com/ashishpatel26/500-AI-Machine-learning-Deep-learning-Computer-vision-NLP-Projects-with-code) |
| **awesome-llm-apps** | 100개 이상의 AI 에이전트와 RAG 앱 예제를 복제해 바로 실행해 볼 수 있는 실전 레퍼런스 저장소. | [링크](https://github.com/Shubhamsaboo/awesome-llm-apps) |
| **nanochat (Andrej Karpathy)** | 단일 스크립트로 데이터 준비부터 학습·대화까지 미니 ChatGPT를 직접 만들어 보는 카파시의 교육용 오픈소스. | [링크](https://github.com/karpathy/nanochat) |
| **DeepTutor** | 학습자의 이력을 누적 기억해 개인 맞춤형 커리큘럼을 생성해 주는 오픈소스 개인 과외 AI. | [링크](https://github.com/HKUDS/DeepTutor) |
| **OpenMAIC** | 주제를 입력하면 슬라이드·퀴즈·시뮬레이션을 만들고 AI 선생님과 반 친구들이 토론 수업을 진행하는 AI 교실 플랫폼. | [링크](https://github.com/THU-MAIC/OpenMAIC) |
| **book-to-skill** | 기술서 PDF를 챕터별로 분할해 필요할 때만 적은 토큰으로 호출하는 에이전트 스킬로 변환 (저작권상 무단 배포 금지). | [링크](https://github.com/virgiliojr94/book-to-skill) |
| **academic-research-skills** | 문헌 조사부터 구조화, 초안 작성, 마무리 검증까지 이어지는 학술 논문 연구 파이프라인 스킬. | [링크](https://github.com/Imbad0202/academic-research-skills) |
| **PaperOrchestra** | 문헌 조사·도표 생성·개요·집필 역할을 여러 에이전트로 분담해 학술 논문 작성을 보조하는 멀티 에이전트 파이프라인. | [링크](https://github.com/Ar9av/PaperOrchestra) |
| **Scientific Agent Skills** | 생물·화학·의학·물리·데이터 분석 도구 사용법과 검증 절차를 160여 종의 스킬로 정리한 과학 연구 저장소. | [링크](https://github.com/K-Dense-AI/scientific-agent-skills) |
| **System Prompts Leaks Archive** | Claude, GPT, Gemini 등 주요 AI 서비스의 공개된 시스템 프롬프트 설계 패턴을 학습용으로 모아둔 저장소. | [링크](https://github.com/LouisShark/chatgpt_system_prompt) |
| **MiniMind** | 순수 PyTorch로 토크나이저부터 사전학습·SFT·DPO·RL까지 초경량 LLM을 처음부터 직접 학습하며 원리를 배우는 오픈소스 저장소. | [링크](https://github.com/jingyaogong/minimind) |
| **Google DeepMind Formal Papers** | 약 27,940편의 수학·컴퓨터과학 논문을 Lean 4로 자동 형식화하고 공유 라이브러리 PaperLib을 Apache 2.0으로 공개한 연구 저장소. | [링크](https://github.com/google-deepmind/formal-papers) |
| **MedGemma 2** | Gemma 4 기반으로 EHR 도구 호출(SQL/FHIR)과 근거 인용을 지원하는 구글의 오픈웨이트 의료 AI 모델(26B MoE 및 엣지용 E4B). | [링크](https://blog.google/innovation-and-ai/technology/health/medgemma-2/) |
| **CellGemma** | 5억 6,400만 개 이상 세포 상태를 학습해 약물·유전자 편집에 대한 세포 반응을 예측하는 Google DeepMind의 오픈 생물학 파운데이션 모델. | [링크](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) |
| **Anthropic Formal Math** | Anthropic이 Claude가 작성한 수학·계산이론 예비 논문과 Lean 4 형식 검증 코드를 공개하는 연구 저장소(Apache-2.0). | [링크](https://github.com/anthropics/formal-math) |
| **asd-ste100-skill** | 항공우주 간이 기술 영어 표준(ASD-STE100) 규칙으로 모호하고 장황한 영문 기술 문서·에이전트 지시문을 정보 손실 없이 재작성하는 Claude Code 스킬 (MIT). | [링크](https://github.com/danyuchn/asd-ste100-skill) |
| **Game-Anything** | 배우고 싶은 개념을 인터랙티브 브라우저 게임으로 생성하고 자동 품질 검증(ga verify)까지 수행하는 HKUDS의 에이전트 스킬·하네스 (MIT). | [링크](https://github.com/HKUDS/Game-Anything) |
| **OpenAI Math Repository** | OpenAI가 공개한 수학 연구 논문과 증명 시도 아카이브 (Apache-2.0). | [링크](https://github.com/openai/math) |
| **Rattle** | Anthropic이 공개한 Rust 유사 의존 타입 언어·AnTT 증명 보조기·x86-64 형식 모델 연구 프리뷰 (Apache-2.0, README에 유지보수 중단·보안 미감사 명시, 실무 사용 금지). | [링크](https://github.com/anthropics/rattle) |
| **lm_understand-logs** | MIT CSAIL의 Weight-Space Programming 연구('LLMs can natively read & write neural network weights') 전체 실험 로그와 재현 코드 저장소 (데이터·코드 등 3종 라이선스 혼합, 로그는 CC BY 4.0). | [링크](https://github.com/RikiyaT/lm_understand-logs) |
| **prompts.chat** | 구 Awesome ChatGPT Prompts에서 확장된 오픈소스 프롬프트 플랫폼으로 변수 템플릿·스킬·MCP 연동·사내 셀프호스팅을 지원 (표준 라이선스 파일 없음). | [링크](https://github.com/f/prompts.chat) |

</details>

<details>
<summary><strong>🖥️ 로컬 AI · 모델 서빙 & 인프라 (77개)</strong> — 클릭해서 펼치기</summary>

👉 [전체 상세 페이지 보기 (`06-local-ai-and-infra/README.ko.md`)](06-local-ai-and-infra/README.ko.md)

| 이름 (Name) | 설명 (Description) | URL |
|---|---|---|
| **llama.cpp** | GGUF 포맷 기반으로 일반 PC와 서버에서 로컬 LLM을 빠르고 정밀하게 추론하는 C/C++ 표준 엔진. | [링크](https://github.com/ggml-org/llama.cpp) |
| **vLLM** | PagedAttention 기반으로 대규모 동시 요청을 고처리량으로 서빙하는 프로덕션 LLM 추론 엔진. | [링크](https://github.com/vllm-project/vllm) |
| **Strata** | 초거대 로컬 MoE 모델을 소비자 하드웨어에서 효율적으로 구동하기 위한 로컬 추론 엔진. | [링크](https://github.com/Niko1221/Strata) |
| **Colibri** | 자주 쓰는 전문가는 GPU(CUDA·Vulkan)에, 덜 쓰는 전문가는 RAM과 NVMe SSD로 분산해 실행하는 C 기반 계층형 MoE 추론 엔진 (Apache-2.0). | [링크](https://github.com/JustVugg/colibri) |
| **AirLLM** | 모델 레이어를 한 장씩만 GPU 메모리에 올려 적은 VRAM에서도 대형 LLM을 추론할 수 있게 해주는 도구. | [링크](https://github.com/lyogavin/airllm) |
| **FreeToken** | 자주 쓰는 모델 가중치만 GPU에 올려 8GB 노트북에서도 로컬 대형 코딩 모델을 빠르게 실행하는 추론 도구 (Linux+NVIDIA). | [링크](https://github.com/FlashML-org/FreeToken) |
| **Unsloth** | 로컬 GPU 환경에서 LLM 파인튜닝 속도를 높이고 메모리 사용량을 크게 줄여주는 오픈소스 학습 라이브러리. | [링크](https://github.com/unslothai/unsloth) |
| **Open WebUI** | 내 PC에 설치해 ChatGPT처럼 로컬·API 모델을 사용하고 실시간 음성 대화까지 지원하는 오픈소스 웹 인터페이스. | [링크](https://github.com/open-webui/open-webui) |
| **OmniRoute** | 수백 개의 LLM 모델을 하나의 통합 API 엔드포인트로 라우팅하는 MIT 라이선스 오픈소스 게이트웨이. | [링크](https://github.com/cheaper-inference/OmniRoute) |
| **freellmapi** | 무료 티어를 제공하는 34개 제공사와 600여 개 모델 엔드포인트를 개인 실험용으로 정리한 저장소. | [링크](https://github.com/tashfeenahmed/freellmapi) |
| **Cactus Compute (Needle & Mirage)** | 스마트폰·웨어러블·브라우저에서 도는 14MB 도구호출 모델(Needle)과 22MB 비전·OCR 모델(Mirage) 초경량 에지 AI 스위트. | [링크](https://github.com/cactus-compute/cactus) |
| **MarkItDown (Microsoft)** | PDF, Word, Excel, PowerPoint 등 다양한 문서를 LLM이 읽기 좋은 마크다운으로 초고속 변환하는 마이크로소프트 도구. | [링크](https://github.com/microsoft/markitdown) |
| **Docling (IBM)** | 표 구조와 스캔 문서 인식 정확도가 뛰어난 IBM 오픈소스 문서 파싱 라이브러리. | [링크](https://github.com/docling-project/docling) |
| **PaddleOCR (PaddleOCR-VL)** | 스캔본, 표, 순서도, 사진 속 숫자 인식에 강점을 가진 오픈소스 다국어 OCR 엔진. | [링크](https://github.com/PaddlePaddle/PaddleOCR) |
| **MinerU 2.5** | 복잡한 학술 논문과 PDF 문서를 수식·표 포함 마크다운으로 깔끔하게 추출하는 오픈소스 문서 OCR 도구. | [링크](https://github.com/opendatalab/MinerU) |
| **NVIDIA OpenShell** | AI 에이전트의 파일·프로세스·네트워크 접근과 자격 증명을 정책 기반으로 격리하는 NVIDIA 오픈소스 샌드박스. | [링크](https://github.com/ai-openshell/openshell) |
| **CubeSandbox** | AI 에이전트가 실행하는 코드를 안전하게 격리하는 텐센트 클라우드 기반 초경량 샌드박스. | [링크](https://github.com/TencentCloud/CubeSandbox) |
| **Flue** | 에이전트 실행 환경을 가볍게 격리해 안전한 자동화 작업을 지원하는 오픈소스 샌드박스. | [링크](https://github.com/withastro/flue) |
| **Omarchy v4.0** | Basecamp(Omacom 재단)가 개발자 환경에 맞춰 구성한 Arch 기반 리눅스 배포판. | [링크](https://github.com/omacom/omarchy) |
| **Hyprland** | 부드러운 애니메이션과 자동 타일링 레이아웃을 제공하는 Wayland 기반 리눅스 창 관리자. | [링크](https://github.com/hyprwm/Hyprland) |
| **OpenLogi** | 무거운 Logitech Options+를 대체하기 위해 Rust로 작성된 가벼운 오픈소스 마우스·키보드 설정 도구. | [링크](https://github.com/AprilNEA/OpenLogi) |
| **DiscImageStudio** | 이미지를 CD·DVD·BD-R 광학 디스크 기록면에 직접 새길 수 있는 디스크 이미지로 변환하는 오픈소스 도구. | [링크](https://github.com/JiaFeiMiao-K-Cat/DiscImageStudio) |
| **ggml** | llama.cpp 등의 기반이 되는 C/C++ 텐서 연산·양자화 핵심 라이브러리. | [링크](https://github.com/ggml-org/ggml) |
| **Magpie (yetone/magpie)** | Claude, ChatGPT, Copilot 등 여러 AI 코딩 구독을 로컬 게이트웨이 하나로 묶어 한도 소진 시 자동 전환·이어쓰기를 지원하는 도구. | [링크](https://github.com/yetone/magpie) |
| **SubQ Savant** | 최대 400만 토큰의 초장문 컨텍스트를 한 번에 읽고 처리하는 장문 특화 AI 모델. | [링크](https://subq.ai/introducing-subq-savant) |
| **FlashAttention** | GPU 온칩 메모리(SRAM) 타일링으로 정확한 어텐션 연산의 메모리 I/O 병목을 줄이는 오픈소스 커널 라이브러리. | [링크](https://github.com/Dao-AILab/flash-attention) |
| **DeepSeek-V3** | Multi-Head Latent Attention(MLA)으로 KV 캐시 메모리를 크게 줄인 오픈 웨이트 MoE 언어 모델. | [링크](https://github.com/deepseek-ai/DeepSeek-V3) |
| **Qwen4-35B-A3B** | 알리바바 Qwen 팀이 Apache 2.0 라이선스로 공개한 네이티브 멀티모달·100만 토큰 컨텍스트 희소 MoE 모델(본체 35B·활성 3B, 20B n-gram 임베딩, 2B MTP). | [링크](https://huggingface.co/Qwen/Qwen4-35B-A3B) |
| **Qwen4-35B-A3B-EXL3-16GB** | 16GB VRAM GPU에서 KV 캐시 여유를 두고 실행할 수 있도록 2.67bpw(12.99GiB)로 압축한 Qwen4-35B-A3B ExLlamaV3 양자화 모델. | [링크](https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB) |
| **Looped-Qwen4-35B-A3B (v2.2)** | Qwen4-35B-A3B 베이스 가중치를 동결한 채 L12~L27 레이어를 반복 통과시켜 구조화 계획·코드 수정의 사고 토큰을 줄이는 24.4MB Zero-LoRA 순환 깊이 어댑터(MIT). | [링크](https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B) |
| **oMLX** | 연속 배치 처리와 RAM·SSD 2단계 캐싱을 지원하며 macOS 메뉴 막대에서 관리하는 Apple Silicon 전용 로컬 LLM 추론 서버(Apache-2.0). | [링크](https://github.com/jundot/omlx) |
| **Magnitude** | 대형 MoE 모델 가중치를 GPU·시스템 RAM·NVMe SSD에 분산 배치해 메모리보다 큰 오픈 모델을 일반 PC·맥에서 실행하는 Rust 기반 로컬 추론 엔진(Apache-2.0). | [링크](https://github.com/magnitudedev/magnitude) |
| **Basalt** | NVIDIA Blackwell 세대(RTX 50 시리즈·DGX Spark)에 특화해 최적화한 로컬 LLM 추론 엔진(MIT). | [링크](https://github.com/jesdga95/basalt) |
| **CrossDesk** | WebRTC 기반 직접 스트리밍과 웹 브라우저 클라이언트를 지원하는 경량 크로스플랫폼 오픈소스 원격 데스크톱(GPL-3.0). | [링크](https://github.com/kunkundi/crossdesk) |
| **Project Maya** | 8GB VRAM 단일 GPU부터 16 GPU까지 초거대 MoE 모델을 전용 양자화 티어와 웹 대시보드로 구동하는 로컬 추론 패키지(MIT). | [링크](https://github.com/mw00/project-maya) |
| **DwarfStar (ds4)** | Redis 창시자 antirez가 C로 만든 DeepSeek V4·GLM-5 특화 로컬 추론 엔진(Metal·CUDA·ROCm, 맥 2대 RDMA 지원, MIT). | [링크](https://github.com/antirez/ds4) |
| **TensorFold** | Python·MLX 없이 Zig 단일 바이너리로 Metal·CUDA·ROCm 커널을 실행하며 무손실(exact) 스페큘레이티브 디코딩을 지원하는 로컬 추론 엔진(Apache-2.0). | [링크](https://github.com/ashhart/TensorFold) |
| **Qwen4-35B-A3B GSQ-RCO GGUF** | ISTA-DASLab이 GSQ·RCO 비균일 양자화로 Qwen4-35B-A3B를 2.75~4.50비트 GGUF로 압축하고 BF16 n-gram SSD 오프로딩을 지원하는 모델 저장소 (Apache-2.0). | [링크](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |
| **GSQ (Gumbel-Softmax Quantization)** | 좌표별 그리드 할당과 그룹 스케일을 함께 학습해 1~3비트 스칼라 양자화의 정확도 손실을 줄이고 GGUF K-Quant와도 호환되는 사후 양자화 도구 (Apache-2.0). | [링크](https://github.com/IST-DASLab/GSQ) |
| **RCO (Riemannian Constrained Optimization)** | 목표 파일 크기 예산을 정확히 지키면서 텐서별 민감도에 따라 양자화 비트·가지치기를 배분하는 최적화 도구 (Apache-2.0). | [링크](https://github.com/IST-DASLab/RCO) |
| **Unsloth Qwen4-35B-A3B GGUF** | 로컬 실행용으로 Unsloth가 제공하는 Qwen4-35B-A3B GGUF 양자화 모델 모음 (Apache-2.0, Hugging Face 다운로드 3,600만 회 이상). | [링크](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| **loopedqwen** | Qwen4-35B-A3B의 중간 레이어를 반복 통과시키는 Looped Qwen4 실험의 코드·벤치마크 근거·재현 절차 저장소 (MIT, 저장소 설명에는 이전 실험명 Qwen3.8 MLX가 남아 있음). | [링크](https://github.com/jasontitus/loopedqwen) |
| **Amazon Ergo** | Amazon FMR이 소프트웨어 엔지니어링·에이전트 작업용으로 공개한 1.1조 파라미터(활성 550억)·100만 토큰 문맥 MoE 오픈웨이트 모델 (MXFP4 약 626GB, 커스텀 라이선스라 개인 로컬 실행은 어려움). | [링크](https://huggingface.co/Amazon-FMR/Ergo) |
| **Amperite** | NVIDIA Blackwell 전용 Basalt 추론 엔진을 Ampere(sm_86, RTX 3060~3090 Ti·A2000~A6000)로 포팅해 .basalt 팩과 멀티 GPU 피어 모드를 지원하는 로컬 LLM 엔진 (MIT). | [링크](https://github.com/Artiik373/amperite) |
| **Basalt-Ada** | jesdga95/basalt에 NVIDIA Ada Lovelace(RTX 40 시리즈) 지원을 추가한 커뮤니티 포크 로컬 LLM 엔진 (MIT). | [링크](https://github.com/ilfarpro/basalt-ada) |
| **Bitcoin Core** | 비트코인 네트워크의 공식 레퍼런스 노드 구현체로, 풀 노드·지갑·RPC를 제공하는 C++ 오픈소스 (MIT, AI 프로젝트 아님 — 2026-12 CVE-2026-117348 보안 패치로 v30.5·v31.3·v32.1 업데이트 권고). | [링크](https://github.com/bitcoin/bitcoin) |
| **Daytona** | AI 에이전트가 만든 코드를 실행하는 격리 샌드박스 클라우드 서비스 (Linux·Windows·macOS 지원, 초 단위 과금). 오픈소스 저장소 daytonaio/daytona는 2026년 6월 이후 유지보수가 중단됨. | [링크](https://www.daytona.io) |
| **E2B** | AI 에이전트용 보안 클라우드 샌드박스(microVM)를 제공하는 오픈소스 인프라 (Apache-2.0, 사이트 e2b.dev). | [링크](https://github.com/e2b-dev/E2B) |
| **Modal** | GPU 추론과 격리된 에이전트 샌드박스 실행 환경을 함께 제공하는 서버리스 클라우드 플랫폼 (가입 필요, 유료). | [링크](https://modal.com) |
| **Cloudflare Containers & Sandbox SDK** | 격리된 Linux 컨테이너에서 에이전트 코드를 실행하는 Cloudflare의 샌드박스 (대기 시간의 CPU 비용을 제외하는 활성 CPU 과금, 네트워크 단계 시크릿 주입 지원). | [링크](https://developers.cloudflare.com/containers/) |
| **Vercel Sandbox** | Firecracker microVM 기반으로 코드를 격리 실행하는 Vercel의 샌드박스 서비스 (서울 리전 지원). | [링크](https://vercel.com/docs/vercel-sandbox) |
| **Amazon Bedrock AgentCore** | Firecracker microVM 격리, 스냅샷 복원, 유휴 시 0 스케일링, MCP 게이트웨이를 제공하는 AWS 관리형 에이전트 런타임. | [링크](https://aws.amazon.com/bedrock/agentcore/) |
| **MFlashKV** | GPU·NPU 가속기 커널이 CPU를 거치지 않고 NVMe SSD의 4 KiB KV 캐시 블록을 직접 읽고 쓰게 하는 MiniMax의 오픈소스 엔진 (MIT, 쓰기 예제는 SSD 내용을 덮어쓰므로 전용 SSD에서만 실행). | [링크](https://github.com/MiniMax-AI/MFlashKV) |
| **MiniMax M4** | 총 2.74T 파라미터(토큰당 활성 66B), 100만 토큰 컨텍스트의 멀티모달 MoE 오픈웨이트 모델. 기술 보고서는 공개되었으나 가중치는 아직 미공개('곧 공개' 예고)이며, 희소 어텐션 MSA2와 MFlashKV SSD 오프로딩을 결합. | [링크](https://github.com/MiniMax-AI/MiniMax-M4) |
| **Locally Uncensored** | 로컬 LLM 채팅, 이미지·영상 생성, 코딩 에이전트를 하나의 데스크톱 앱에 통합한 오픈소스 로컬 AI 스튜디오 (AGPL-3.0, Windows·Linux, Docker 불필요). | [링크](https://github.com/PurpleDoubleD/locally-uncensored) |
| **Gemini Helium** | Google DeepMind가 2026-12-18 정식 출시한 고효율 모델로 1M 컨텍스트, API 입력 $1.50·출력 $7.50(100만 토큰당)이며 xhigh 설정에서는 출력 토큰이 많아집니다. | [링크](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) |
| **OpenAI GPT-6.3 Astra** | 2026-12-11 출시된 OpenAI 플래그십 멀티모달·추론 모델로 네이티브 오디오·비디오와 24시간 지속 추론을 지원하며 API는 100만 토큰당 $8/$40입니다. | [링크](https://openai.com/index/introducing-gpt-6-3-astra/) |
| **Gemini Decision 2** | 긴 텍스트 생성을 생략하고 판정 확률·신뢰도 점수만 반환해 대량 문서 판정을 빠르게 처리하는 Gemini 전용 모델 (출력 토큰 $0). | [링크](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) |
| **Thinking Machines Inkling 2 Mini** | Thinking Machines Lab이 Apache-2.0으로 공개한 26.4B(활성 3.4B~5.4B) 루프드 트랜스포머 로컬 멀티모달 모델. | [링크](https://huggingface.co/thinkingmachines/Inkling-2-Mini) |
| **Sabi Noema 1.5** | Qwen3.8-27B에 LoopRes(R=2)를 적용한 Apache-2.0 코딩·에이전트 모델 (16GB GGUF 제공, 전용 루프 추론 패치 필요). | [링크](https://huggingface.co/sabicap/sabi-noema-1.5) |
| **Z.ai GLM-5.4** | 78개 층 중 중간 28개 층을 2회 반복해 106층 깊이를 구현한 754B(활성 약 32B) 멀티모달 MoE 오픈웨이트 모델 (자체 라이선스). | [링크](https://huggingface.co/zai-org/GLM-5.4) |
| **Mistral NemoChonk Nano 95B-A7B Preview** | NVIDIA와 공동 학습한 1M 컨텍스트 멀티모달 MoE 프리뷰 모델군의 Nano(95B, 활성 7B)로 단일 GPU 구동을 겨냥하며 Flash(422B)도 함께 소개됐습니다 (Mistral 5 Ecosystem Open-Weight License). | [링크](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| **Tencent Hy4.1 Flash** | 220B(활성 약 12B) 1M 컨텍스트 멀티모달 MoE 모델로 OSWorld 2.1 74.9%를 기록했습니다 (Tencent Hy License). | [링크](https://huggingface.co/tencent/Hy4.1-flash) |
| **Muse Glimmer 1.5 30B** | Meta Superintelligence Labs가 Apache-2.0으로 공개한 30B Dense 멀티모달·1M 컨텍스트 로컬 에이전트·코딩 모델. | [링크](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) |
| **muse-inference** | Meta가 Muse 모델군(Glimmer 1.5 등)을 Apple Silicon·NVIDIA CUDA·AMD ROCm에서 바로 실행하도록 함께 공개한 Apache-2.0 로컬 추론 런타임. | [링크](https://github.com/meta-models/muse-inference) |
| **Qwen4-35B-A3B Multilingual-Fix LoRA** | 별도 학습 없이 최종 출력층에 Ridge 회귀 기반 언어 감지기 37개를 적용해 Qwen4-35B-A3B의 한자·외국어 혼입을 줄이는 17.67MiB 커뮤니티 LoRA (Apache-2.0). | [링크](https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA) |
| **Splash** | Apple Silicon(M3 이상, macOS 26.4 이상) 전용으로 커스텀 Metal 커널·DFlash 2 추측 디코딩·SSD 메모리 스트리밍을 결합한 로컬 추론 엔진 (Apache-2.0). | [링크](https://github.com/incoai/splash) |
| **MemT-1.0** | 트랜스포머 층 옆에 고정 크기 Native Memory Block과 MoS(Mixture-of-Storage)를 붙여 대화 길이와 무관한 기억 상태를 유지하는 공식 코드 (PolyForm Noncommercial 1.0.0, 비상업 한정). | [링크](https://github.com/MemTensor/MemT-1.0) |
| **MemT-1.0-Nano** | Qwen3.6 백본 기반 MemT-1.0 소형 모델 가중치 (약 70GB, Apache-2.0). | [링크](https://huggingface.co/MemTensor/MemT-1.0-Nano) |
| **MemT-1.0-Flash** | DeepSeek-V4-Flash 백본 기반 MemT-1.0 중형 모델 가중치 (MIT). | [링크](https://huggingface.co/MemTensor/MemT-1.0-Flash) |
| **MemT-1.0-Pro** | NVIDIA와 협업해 Nemotron 3 Ultra 백본으로 제작한 MemT-1.0 대형 모델 가중치 (자체 라이선스). | [링크](https://huggingface.co/MemTensor/MemT-1.0-Pro) |
| **Cloudflare Sandbox SDK** | Cloudflare Workers와 Durable Objects 위에서 Firecracker microVM 기반 격리 코드 실행 환경을 띄우는 공식 SDK (Apache-2.0). | [링크](https://github.com/cloudflare/sandbox-sdk) |
| **Argus** | 30일 리소스 이력과 파일 점유 추적을 지원하는 Rust·GPUI 기반 Windows 작업 관리자 (AGPL-3.0). | [링크](https://github.com/Ray-lea/Argus) |
| **Arke** | Rust와 GPUI로 만든 고속 Windows 파일 탐색기 (Linux 베타 지원, AGPL-3.0). | [링크](https://github.com/Koimsurai/Arke) |
| **TailRemote** | 0.5MB 네이티브 호스트로 Tailscale·LAN 환경에서 브라우저 원격 데스크톱을 제공하는 도구 (AGPL-3.0). | [링크](https://github.com/LewisOrton/tailremote) |
| **iDroid** | 루팅이나 에뮬레이션 없이 안드로이드 일반 앱에서 iOS 등을 네이티브 실행하는 실험 프로젝트 (GPL-3.0, 실험 단계). | [링크](https://github.com/tiann/iDroid) |
| **Anthropic sandbox-runtime (srt)** | 명령 앞에 srt를 붙여 Docker 없이 macOS Seatbelt·Linux Bubblewrap 등 OS 격리 기능으로 AI 에이전트·MCP 서버의 파일 쓰기와 네트워크 도메인을 제한하는 경량 샌드박스 (Apache-2.0, 베타 연구 프리뷰). 파일 읽기는 기본 전체 허용이라 ~/.ssh·.env 같은 경로는 denyRead로 직접 막아야 함. | [링크](https://github.com/anthropics/sandbox-runtime) |

</details>

<details>
<summary><strong>🛡️ 보안 · 역공학 & OSINT (14개)</strong> — 클릭해서 펼치기</summary>

👉 [전체 상세 페이지 보기 (`07-security-and-osint/README.ko.md`)](07-security-and-osint/README.ko.md)

| 이름 (Name) | 설명 (Description) | URL |
|---|---|---|
| **openai/codex-security** | 저장소의 위협 모델을 세우고 취약점 후보를 샌드박스에서 검증한 뒤 패치까지 제안하는 OpenAI 공식 보안 CLI·SDK. | [링크](https://github.com/openai/codex-security) |
| **Cloudflare security-audit-skill** | 코딩 에이전트를 독립적이고 일관된 보안 감사관으로 동작하게 만드는 Cloudflare 오픈소스 다단계 감사 스킬. | [링크](https://github.com/cloudflare/security-audit-skill) |
| **NVIDIA SkillSpector** | 외부에서 받은 AI 에이전트 스킬 내부의 악성 명령이나 프롬프트 인젝션을 탐지하는 NVIDIA 보안 스캐너. | [링크](https://github.com/NVIDIA/SkillSpector) |
| **Claude-BugHunter** | 버그 바운티와 모의 해킹 점검 절차를 정리한 스킬 묶음 (반드시 본인 소유 또는 서면 허가를 받은 자산에만 사용). | [링크](https://github.com/elementalsouls/Claude-BugHunter) |
| **Craft Anything** | 외부 동작과 화면을 관찰해 클린룸(Study→Build→Check) 방식으로 분석·재구현하는 Rust 기반 MCP·CLI 엔진 (저작권·약관 준수 필수). | [링크](https://github.com/storytold/craft-anything) |
| **REA (Reverse Engineer Anything)** | 실행 파일·앱·웹사이트의 구조와 동작 원리를 로컬에서 분석하는 역공학 MCP 도구 겸 스킬 (법·라이선스 확인 필수). | [링크](https://github.com/morluto/rea) |
| **reverse-skill** | IDA, Ghidra 같은 역공학·모의침투 워크플로우 스킬 20여 개를 단일 라우터로 연결한 스킬 모음. | [링크](https://github.com/zhaoxuya520/reverse-skill) |
| **Ghidra** | 미국 국가안보국(NSA)이 오픈소스로 공개한 대표 소프트웨어 리버스 엔지니어링 분석 프레임워크. | [링크](https://github.com/NationalSecurityAgency/ghidra) |
| **Sherlock** | 400개 이상의 웹사이트에서 특정 아이디(Username) 사용 여부를 조회하는 오픈소스 OSINT 도구. | [링크](https://github.com/sherlock-project/sherlock) |
| **Holehe** | 이메일 주소 하나로 어떤 온라인 서비스에 가입되어 있는지 확인하는 개인 보안 점검용 OSINT 도구. | [링크](https://github.com/megadose/holehe) |
| **authentik** | SSO, OAuth2, SAML, LDAP를 지원하는 셀프호스팅 오픈소스 통합 인증(IdP) 서버. | [링크](https://github.com/goauthentik/authentik) |
| **Heretic** | 재학습 없이 오픈 웨이트 모델의 거절·아첨·AI 슬롭 성향을 조정하는 연구용 도구 (AGPL-3.0, 2026-12 기준 저장소가 아카이브되어 유지보수 중단, 윤리·안전 범위 내 사용). | [링크](https://github.com/p-e-w/heretic) |
| **Infisical** | API 키·비밀번호·인증서 관리와 AI 에이전트용 중간 비밀 금고(토큰·비용 추적)를 제공하는 오픈소스 시크릿 관리 플랫폼(코어 MIT Expat, ee/ 별도). | [링크](https://github.com/Infisical/infisical) |
| **Decepticon** | 모의 침투(레드팀) 훈련용 자율 보안 에이전트 프레임워크(Apache-2.0). 소유자의 서면 허가를 받은 시스템의 점검에만 사용해야 합니다. | [링크](https://github.com/BitterSecurity/Decepticon) |

</details>

## 📝 관련 블로그 & 데이터 구조

- **블로그 허브 포스트:** [AI 스킬·도구·앱 총정리 허브 (hellollama)](https://godstale.mycafe24.com/?p=1115) — 도구별 심층 분석, 비교표, 실전 세팅 가이드는 워드프레스 블로그와 함께 동기화되어 관리됩니다.
- **변경 이력 (Changelog):** [`CHANGELOG.md`](CHANGELOG.md) — 버전별 업데이트 내역.
- **단일 데이터 소스:** [`data/tools.json`](data/tools.json) (`name`, `description`, `url` 필수 구조)
- **문서 자동 생성:** `python scripts/build_docs.py` 실행 시 영문(`README.md`)·한글(`README.ko.md`) 문서와 웹 검색 데이터(`docs/tools.json`)가 일괄 갱신됩니다.
