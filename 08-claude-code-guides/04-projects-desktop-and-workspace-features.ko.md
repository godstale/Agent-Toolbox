🌐 [English](04-projects-desktop-and-workspace-features.md) | **한국어 (Korean)**

# 4. Claude 프로젝트(Beta)·데스크톱 앱 활용법과 최신 신기능 7종·API 크레딧

> 터미널 단일 세션을 넘어 **코디네이터 기반 클라우드 병렬 작업(Claude Projects Beta)**, **Claude 데스크톱 앱 실전 단축키·기능**, **2026년 11월 공개된 클로드 신기능 7종**, 그리고 **Max·Ultra 월간 API 크레딧 수령 방법**을 정리했습니다.

[🏠 메인으로 돌아가기](../README.ko.md) · [📖 가이드 목록으로](README.ko.md) · [🌐 웹 가이드 페이지](https://godstale.github.io/Agent-Toolbox/guides.html?lang=ko)

---

## 1. Claude 프로젝트(Beta): 코디네이터 기반 클라우드 병렬 작업 (Post #1175)

Claude Code 탭에 도입된 **프로젝트(Beta)**는 단순 파일 폴더가 아니라, 상위 **코디네이터(Coordinator)**가 목표를 나누어 여러 독립 클라우드 **스레드(Thread)**에 병렬 위임하는 작업 공간입니다.

| 구분 | 서브에이전트 | 일반 로컬 세션 | Claude 프로젝트 (Beta) |
|---|---|---|---|
| **실행 위치** | 한 세션 내부 | 내 컴퓨터(로컬) | 독립 세션 (기본 클라우드, 필요 시 `Work locally`) |
| **수명** | 부모 세션과 함께 종료 | 창을 닫을 때까지 | 프로젝트가 유지되는 동안 지속 |
| **조율 주체** | 부모 세션 | 사용자 직접 | 코디네이터 (Claude) |
| **공통 배경 전달** | 부모가 매번 프롬프트 전달 | 사용자가 반복 입력 | 프로젝트 지침(최대 16,000자)·메모리 자동 로드 |
| **노트북을 닫으면** | 중단 | 중단 | **클라우드 스레드는 계속 실행** |

### 규칙은 어디에 적어야 할까?
- **`CLAUDE.md` (저장소 내부):** 특정 저장소의 빌드 명령·코드 스타일. 클라우드 스레드는 저장소 루트의 `CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/rules/`만 읽으며 내 PC의 `~/.claude/CLAUDE.md`, 로컬 `.mcp.json`, 로컬 훅은 클라우드로 넘어가지 않습니다.
- **프로젝트 지침 (Memory 탭):** 여러 저장소에 걸친 작업 방식, PR 규칙(예: draft PR 생성, 머지 전 승인), 승인 기준.
- **프로젝트 메모리 (Memory 탭):** 작업 중 결정 사항과 주의점을 Claude가 자동 기록(중요한 결정은 "이건 기억해"라고 명시 권장).

### 사용량(한도)과 캐시 관리 팁
- 새 프로젝트 기본값이 **Opus + 높은 effort**이므로 초반에는 `Project settings > General`에서 모델과 effort를 낮추고 "스레드를 먼저 제안하고 승인 후 시작해"라고 지시하는 편이 안전합니다.
- 구독 플랜 프롬프트 캐시 수명(TTL, 1시간)이 지나 오래 쉰 스레드에 다시 말을 걸면 전체 대화를 새로 읽으므로, **새 작업은 새 스레드**로 여는 편이 한도 관리에 유리합니다.
- 현재 Pro·Max 대상 점진 롤아웃(데스크톱·웹·모바일 지원, CLI/IDE 확장 미지원, 1인 소유).

---

## 2. Claude 데스크톱 앱 실전 생산성 팁 (일반 세션 기준, Post #1175)

| 하고 싶은 작업 | 조작 방법 및 포인트 |
|---|---|
| **새 기능·단축키 확인** | `Cmd + /`로 단축키 목록 열기 |
| **세션 정리** | `Cmd + N`으로 새 세션 생성, 사이드바에 **섹션(Section)**을 만들어 드래그 분류 |
| **창 분할·고정** | 분할창(Pane) 분리, 새 창 **항상 위에 고정(Pin)**, `Cmd` 드래그로 창 맞바꾸기(Swap) |
| **시각 피드백** | 스크린샷 위에 직접 그려 첨부하거나 **내장 브라우저 UI 요소를 클릭해 주석** 전달 |
| **사이드 채팅 (`/btw`)** | 원본 세션을 분기(fork)해 옆 질문 처리 (`SendMessage`로 원본 세션과 소통) |
| **인라인 답글 쌓기** | AI 응답 문단마다 답글을 달아 두었다가 한꺼번에 전송 (기획·인터뷰 대화에 유용) |
| **예약 작업 · 보관** | 미래 1회성 작업을 예약하고 세션은 보관(Archive)해 사이드바를 깔끔하게 유지 |

---

## 3. 2026년 11월 클로드 핵심 신기능 7종 요약 (Post #1177)

| 기능 | 상태 | 주요 지원 환경 | 핵심 활용 |
|---|---|---|---|
| **1. Claude Meetings** | 베타 | Team · Enterprise (Google Meet 우선) | 화상 회의 실시간 참여, 회의 중 문서·보드 공동 생성 및 회의 허브 정리 |
| **2. Claude Whiteboards** | 베타 | 유료 플랜 전체 | 공유 캔버스 브레인스토밍, 포스트잇 자동 분류, 영역 지정 질문 |
| **3. Claude Sheets** | 베타 | 유료 플랜 전체 | 대화창 옆에서 다중 탭·수식·드롭다운 스프레드시트 공동 편집 및 셀 변경 추적 |
| **4. Claude Data** | **정식(GA)** | 유료 플랜 전체 (구 Dashboards) | Snowflake·BigQuery·Salesforce 연동, Certified 인증 쿼리 배지, 데이터 스토리 |
| **5. Interactive Connectors** | 순차 적용 | MCP Apps 지원 앱 (Notion·Box·Adobe 등) | 외부 앱 실제 UI를 대화창 옆에 열어 승인 기반 공동 편집 |
| **6. Claude Themes** | 공개 (v2.1.324+) | Claude Code 데스크톱 앱 | Mods 기반 `$.theme.set` API로 색상·애니메이션 배경 커스터마이징 (`theme-examples`) |
| **7. Claude Advisor** | 베타 | Messages API · Claude Code (`/advisor`) | 일상 실행은 Sonnet/Haiku, 핵심 분기 판단만 Opus에게 자문하는 자동 분업 |

---

## 4. 요금제 개편 및 Max·Ultra 월간 API 크레딧 수령법 (Post #1178)

기존 Max 20x 요금제가 **Ultra**로 개명되었으며, **Max(월 $100)**와 **Ultra(월 $200)** 구독자는 매달 각각 **$100 · $200 상당의 Claude Platform API 크레딧**을 받을 수 있습니다.

- **직접 연결 필수 (자동 적립 아님):** `claude.ai` → `Settings > Billing`에서 본인의 Claude Console(API) 조직을 **`Link organization`**으로 연결해야 수령됩니다.
- **사용 범위와 만료:** 개발용 Platform API 호출에 사용되며 **매 결제 주기 말에 소멸(이월 불가)**합니다. 대화형 Claude Code 웹·CLI의 일반 채팅 한도를 늘리는 용도로는 사용할 수 없습니다.
- **Ultra 5시간 한도 완화:** 인증된 Ultra 계정은 5시간 단기 한도가 해제되어(주간 총량 한도는 유지) 장시간 작업 시 끊김이 줄어듭니다.

---

## 참고 자료

- hellollama 심층 정리: [Claude 프로젝트(Beta)·데스크톱 기능과 Orca 채팅 UI·봇 정리 (Post #1175)](https://godstale.mycafe24.com/?p=1175)
- hellollama 심층 정리: [앤트로픽 클로드 핵심 신기능 7종 총정리 (Post #1177)](https://godstale.mycafe24.com/?p=1177)
- hellollama 심층 정리: [클로드 10대 기능 업데이트 & API 크레딧 수령법 (Post #1178)](https://godstale.mycafe24.com/?p=1178)

---

👈 이전 가이드: [3. 버그 검증 체계 · 코드 모드 · 모델 선택 & 프롬프트 패턴](03-verification-and-prompt-patterns.ko.md) · 👉 다음 가이드: [5. Anthropic Opus 5.5 프롬프트 작성 12계명 & 실전 운용 지침](05-opus-5-5-prompting-12-commandments.ko.md)
