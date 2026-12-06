🌐 [English](README.md) | **한국어 (Korean)**

# 📖 클로드 코드 최신 사용법 & 변경사항 가이드 (Claude Code Usage Guides & Changelog Handbook)

> 도구 목록이 아닌, 최신 모델과 공식 문서(2026년 11~12월 기준) 변화에 맞춰 바뀐 Claude Code 사용법·세팅·검증·신기능·Opus 5.5 프롬프트 실전 안내서

[🏠 메인으로 돌아가기](../README.ko.md) · [🌐 웹 가이드 페이지](https://godstale.github.io/Agent-Toolbox/guides.html?lang=ko) · [🧰 도구 실시간 검색](https://godstale.github.io/Agent-Toolbox/?lang=ko)

총 **5개** 가이드 수록 · 최종 업데이트: `2026-12-06`

## 가이드 목차

| 번호 | 가이드 제목 | 주제 | 바로가기 |
|---:|---|---|---|
| 1 | **11월 공식 문서 기준 완전히 바뀐 Claude Code 사용법** | `Best Practices` | [문서 읽기](01-official-best-practices-2026-11.ko.md) |
| 2 | **현시점 정석 Claude Code 세팅: 자동 모드·거부 목록·샌드박스·훅 & 설정 보안** | `Setup & Security` | [문서 읽기](02-permissions-security-and-setup.ko.md) |
| 3 | **클로드 코드 팀의 버그 검증 체계 · 코드 모드 · 모델 선택 & 고수의 프롬프트 패턴** | `Verification & Prompts` | [문서 읽기](03-verification-and-prompt-patterns.ko.md) |
| 4 | **Claude 프로젝트(Beta)·데스크톱 앱 활용법과 최신 신기능 7종·API 크레딧** | `New Features` | [문서 읽기](04-projects-desktop-and-workspace-features.ko.md) |
| 5 | **Anthropic Opus 5.5 프롬프트 작성 12계명 & 실전 운용 지침** | `Opus 5.5 Prompting` | [문서 읽기](05-opus-5-5-prompting-12-commandments.ko.md) |

## 1. 11월 공식 문서 기준 완전히 바뀐 Claude Code 사용법

2026년 11월 25일 앤트로픽 공식 문서 개편 기준: 버려야 할 옛 습관 3가지(강조 문구, 구형 사고 프롬프트, 긴 CLAUDE.md), 꼭 해야 할 2가지(구체적 지시·인터뷰, 자가 검증 증거), 헤맬 때 쓰는 비상 버튼 3종(Esc, /rewind, /clear) 정리.

- 버려야 할 습관 ①: IMPORTANT, NEVER, YOU MUST 같은 과도한 강조 문구는 최신 모델에서 오히려 과잉 반응을 유발
- 버려야 할 습관 ②: '깊게 생각해', 'ultrathink' 같은 구형 문구 대신 /effort 5단계(low, medium, high, xhigh, max)로 추론 강도 조절
- 버려야 할 습관 ③: 길어진 CLAUDE.md 다이어트 — 코드만 읽어서는 알 수 없는 프로젝트 고유 제약만 남기고 /doctor prompt-audit 활용
- 필수 습관 ①: 파일·증상·기대 결과를 구체적으로 전달하고, 요구사항이 막히면 Claude에게 먼저 인터뷰(질문)를 요청
- 필수 습관 ②: '완료했습니다'라는 주장이 아니라 테스트 출력·스크린샷 등 스스로 검증할 방법과 실행 증거를 요구
- 비상 버튼 3종: Esc(즉시 중단) · Esc 두 번 또는 /rewind(체크포인트 되감기, Bash 직접 수정은 미추적) · /clear(컨텍스트 초기화)

👉 [전체 가이드 자세히 읽기 →](01-official-best-practices-2026-11.ko.md)

**참고 자료:** [YouTube: AI 비밀무기 (11/25 공식문서 기준 최신 활용법)](https://www.youtube.com/watch?v=GWydKZ8udfo) · [Anthropic 공식 문서: Claude Code 모범 사례](https://code.claude.com/docs/ko/best-practices) · [Anthropic 공식 문서: 모델 설정 (Effort 5단계)](https://code.claude.com/docs/ko/model-config) · [Anthropic 공식 문서: 체크포인트 (Checkpointing)](https://code.claude.com/docs/ko/checkpointing)

## 2. 현시점 정석 Claude Code 세팅: 자동 모드·거부 목록·샌드박스·훅 & 설정 보안

앤트로픽 클로드 코드 팀(리디아 할리)이 정리한 정석 세팅 기준. 자동 모드(Auto Mode) 기본 전환 배경(사람 14% vs 분류기 89%), permissions.deny 하드 블록, /sandbox 격리, exit 2 검증 훅, 그리고 최근 보고된 .claude/settings.json 공급망 오염 대응법 정리.

- 자동 모드(Auto Mode) 기본 전환: 수동 승인 피로로 인한 위험 차단율(사람 14% vs 분류기 89%) 격차 해소, autoMode.environment로 신뢰 범위 기술
- 거부 목록(permissions.deny): 분류기 판단보다 먼저 작동하는 하드 블록으로 .env 읽기, rm -rf, 강제 푸시 등 되돌릴 수 없는 명령 원천 차단
- 무엇을 막을지 고르는 3가지 질문: ① 되돌릴 수 있는가? ② 외부 시스템에 영향을 주는가? ③ 비밀 값(시크릿)이 노출되는가?
- 다층 격리 보안: 거부 목록만으로 막기 어려운 서드파티 스크립트 유출은 OS 수준 /sandbox와 클라우드 세션 격리로 보완
- 말 대신 시스템으로 강제: CLAUDE.md에 반복 기재해도 어기는 규칙은 거부 목록과 TaskCompleted·Stop 훅(실패 시 exit 2 반환)으로 전환
- 공급망 보안 주의: 외부 저장소 클론 시 .claude/settings.json의 hooks 항목을 실행 전 반드시 확인 (GTIG 보고 공급망 공격 대응)

👉 [전체 가이드 자세히 읽기 →](02-permissions-security-and-setup.ko.md)

**참고 자료:** [YouTube: 마일드코드 (클로드 코드 팀 정석 세팅)](https://www.youtube.com/watch?v=Swgj9hHdW9U) · [Lydia Hallie 강연: Rethinking Claude Code Best Practices](https://www.youtube.com/watch?v=vlfCjWuv4es) · [블로그 심층 정리: Claude Code 7가지 변화 (Post #1168)](https://godstale.mycafe24.com/?p=1168) · [블로그 심층 정리: .claude/settings.json 공급망 오염 경보 (Post #1184)](https://godstale.mycafe24.com/?p=1184)

## 3. 클로드 코드 팀의 버그 검증 체계 · 코드 모드 · 모델 선택 & 고수의 프롬프트 패턴

최근 2주간 업데이트된 실전 엔지니어링 가이드 통합: 코드 90%를 AI가 짜는 클로드 코드 팀의 verify 스킬·3종 테스트·커밋 게이트, 도구 호출을 JS로 묶는 Code Mode, Claude 4종 모델 선택 기준, 그리고 Fable 5.2 화제작 50편의 설계·비평가 루프 패턴.

- verify 스킬(.claude/skills/verify): 수정한 웹·모바일·서버 앱을 실제 실행해 확인하는 절차를 프로젝트별 스킬로 고정
- AI 시대의 3대 테스트: E2E(종단간) 테스트 · 속성 기반(Property-Based) 테스트 · 차등(Differential) 테스트 + 3회 연속 실패 시 사람 전환 규칙
- 보상 해킹 방지: AI 리뷰어가 수정 브랜치가 아닌 기준 브랜치(Base Branch)의 REVIEW.md를 읽도록 채점 기준 격리
- 코드 모드(Code Mode, v2.1.323+): CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1로 여러 도구 호출을 JS로 병렬 실행·필터링 (Ctrl+O로 코드 확인)
- 4종 모델 선택 기준: 기본 시작점은 Opus 5.5 + effort medium, 모델 교체 전 effort 조절 및 서브에이전트 모델 분리(Haiku/Sonnet)로 캐시 보호
- 고수의 프롬프트 3원칙: 사전 설계(치수·레이아웃 고정) · 외부 전문 도구 분업 · 코드 못 보는 독립 시각 비평가(Critic) 루프와 끝 조건 명시

👉 [전체 가이드 자세히 읽기 →](03-verification-and-prompt-patterns.ko.md)

**참고 자료:** [블로그 심층 정리: 클로드 코드 팀의 버그 검증 체계 (Post #1181)](https://godstale.mycafe24.com/?p=1181) · [블로그 심층 정리: Code Mode · 리디아 할리 · 4종 모델 선택 기준 (Post #1171)](https://godstale.mycafe24.com/?p=1171) · [블로그 심층 정리: Fable 5.2 화제작 50편 프롬프트 패턴 (Post #1179)](https://godstale.mycafe24.com/?p=1179) · [Anthropic Dev Blog: How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)

## 4. Claude 프로젝트(Beta)·데스크톱 앱 활용법과 최신 신기능 7종·API 크레딧

터미널을 넘어 코디네이터 기반 클라우드 병렬 작업을 지원하는 Claude Projects(Beta)와 데스크톱 단축키·/btw 활용법, 그리고 11월 공개된 7대 신기능(미팅·화이트보드·시트·데이터·인터랙티브 커넥터·테마·어드바이저)과 Max/Ultra 월간 API 크레딧 수령 절차 정리.

- Claude 프로젝트(Beta): 코디네이터가 작업을 쪼개 독립 클라우드 스레드에 배정 (노트북을 닫아도 실행 지속, 지침 16,000자·프로젝트 메모리 자동 공유)
- 규칙 배치 구분: 저장소 단일 규칙은 CLAUDE.md, 여러 저장소 공통 규칙은 프로젝트 지침, 작업 중 결정은 프로젝트 메모리(로컬 ~/.claude·훅은 클라우드 미전달)
- 데스크톱 앱 생산성 팁: Cmd+/(단축키), 창 분할·고정(Pin), 내장 브라우저 UI 주석, 사이드 채팅(/btw), 문단별 인라인 답글 쌓기, 예약 작업
- 협업 워크스페이스 4종: Claude Meetings(화상 회의 실시간 참여) · Whiteboards(공유 캔버스) · Sheets(협업 시트) · Data(정식 출시, Certified 지표)
- 확장·최적화 3종: Interactive Connectors(MCP Apps 실시간 UI) · Claude Themes(Mods 기반 $.theme.set) · Advisor(/advisor, Sonnet 실행 + Opus 자문)
- Max($100)·Ultra($200) 월간 API 크레딧: 자동 적립이 아니므로 Settings > Billing에서 Console 조직을 직접 연결해야 수령 가능 (매월 소멸, 이월 불가)

👉 [전체 가이드 자세히 읽기 →](04-projects-desktop-and-workspace-features.ko.md)

**참고 자료:** [블로그 심층 정리: Claude 프로젝트(Beta)·데스크톱 기능 정리 (Post #1175)](https://godstale.mycafe24.com/?p=1175) · [블로그 심층 정리: 앤트로픽 클로드 핵심 신기능 7종 (Post #1177)](https://godstale.mycafe24.com/?p=1177) · [블로그 심층 정리: 클로드 10대 기능 & API 크레딧 (Post #1178)](https://godstale.mycafe24.com/?p=1178)

## 5. Anthropic Opus 5.5 프롬프트 작성 12계명 & 실전 운용 지침

Anthropic이 공개한 Opus 5.5 프롬프트 12계명 총정리: medium effort 기본값·세션 중 변경(캐시 유지), AGENTS.md 지원, 장시간 대화 재참조 방지, 자가 체크리스트로 중단 방지, 시간 예산 지정, 디자인 시스템 & PIL/OpenCV Zoom·Crop 토큰 절감 팁.

- Effort 운용: medium으로 시작하고 작업 난이도에 따라 대화 도중 변경 가능(프롬프트 캐시 유지), Opus에게 직접 effort 테스트 요청 가능
- AGENTS.md 지원 & 추론 추출 차단: Claude Code에서 AGENTS.md 사용 가능, 증류 방지를 위해 추론 원문 추출(reasoning extraction)은 차단됨
- 장시간 대화·초장기 작업 안정화: '별도 지시 없으면 이전 답변은 완료로 간주' 지침으로 짧은 질문 늘어짐 방지, 자가 체크리스트로 중간 멈춤 방지
- 시간 예산(Time Budget) & 속도 단축: 작업 시간 제한을 주면 속도를 자동 조절하며, '시간이 중요하다'고 명시하면 완료 시간 단축
- UI & 시각 자료 최적화: 디자인 시스템 제공으로 템플릿 UI 탈피, 차트·스크린샷 작업에 PIL/OpenCV Zoom·Crop 툴 제공으로 토큰 대폭 절감

👉 [전체 가이드 자세히 읽기 →](05-opus-5-5-prompting-12-commandments.ko.md)

---

### 도구 카테고리 둘러보기

[💻 IT · 코딩 & 개발 워크플로우](../01-coding-and-dev/README.ko.md) · [⚡ 생산성 · 협업 & 비즈니스](../02-productivity-and-business/README.ko.md) · [🎨 미디어 · 디자인 & 크리에이티브](../03-media-and-creative/README.ko.md) · [🎮 게임 개발 & 에셋 제작](../04-game-dev/README.ko.md) · [📚 교육 · 학습 & 연구](../05-education-and-research/README.ko.md) · [🖥️ 로컬 AI · 모델 서빙 & 인프라](../06-local-ai-and-infra/README.ko.md) · [🛡️ 보안 · 역공학 & OSINT](../07-security-and-osint/README.ko.md)
