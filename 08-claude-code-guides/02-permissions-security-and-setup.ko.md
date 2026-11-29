🌐 [English](02-permissions-security-and-setup.md) | **한국어 (Korean)**

# 2. 현시점 정석 Claude Code 세팅: 자동 모드·거부 목록·샌드박스·훅 & 설정 보안

> 앤트로픽 Claude Code 팀의 **리디아 할리(Lydia Hallie)** 강연(*Rethinking Claude Code Best Practices*)과 최신 공식 권한·보안 문서를 바탕으로, **무엇을 빼고 무엇을 단단히 남겨야 하는지** 실전 세팅 기준을 정리했습니다.

[🏠 메인으로 돌아가기](../README.ko.md) · [📖 가이드 목록으로](README.ko.md) · [🌐 웹 가이드 페이지](https://godstale.github.io/Agent-Toolbox/guides.html?lang=ko)

---

## 핵심 원칙: 역할별로 책임을 알맞은 계층에 배치하기

모델 성능이 좋아질수록 사람이 모든 명령을 눈으로 감시하고 `y/n`을 누르는 방식은 속도도 느리고 안전성도 오히려 떨어집니다. 앤트로픽 팀은 역할을 5개 계층으로 분리할 것을 권장합니다.

| 역할 | 예전 방식 | 현재 정석 계층 |
|---|---|---|
| **방향 조종 (Steering)** | 매 단계 미세 프롬프트 개입 | 모델의 의도 파악 능력 + 간결한 `CLAUDE.md` |
| **일상 승인 (Approving)** | 사람이 승인 창마다 수동 클릭 | **자동 모드(Auto Mode)** 분류기 모델 |
| **위험 차단 (Restricting)** | 프롬프트에 `"절대 하지 마"` 기재 | **`permissions.deny` 거부 목록** (하드 블록) |
| **폭발 반경 격리 (Containing)** | 권한 규칙에만 의존 | **OS 수준 `/sandbox`** 및 **클라우드 세션** |
| **결과 검증 (Verifying)** | 완료 후 사람이 육안 검토 | **Hooks(`exit 2`) · 테스트 · CI** |

---

## 1. 자동 모드(Auto Mode) 기본 전환과 승인 피로

터미널에 승인 팝업이 수십 번 뜨면 사람은 내용을 제대로 읽지 않고 습관적으로 허용을 누르게 됩니다.

- **앤트로픽 내부 실험 결과:** 수동 승인 환경에서 사람이 위험한 명령을 걸러낸 비율은 약 **14%**에 그친 반면, 자동 모드의 백그라운드 분류기(Classifier) 모델은 약 **89%**를 차단했습니다.
- **동작 방식:** 작업 폴더 내 읽기·수정이나 일반 테스트 실행처럼 안전한 작업은 자동 통과시키고, 요청 범위를 벗어난 외부 접근·파괴적 명령·프롬프트 인젝션 유도 행위는 분류기가 사전 차단합니다. (Pro·Max·Ultra·Team 플랜 기본값 적용, 세션 중 `Shift + Tab`으로 모드 전환 가능)
- **신뢰 범위 지정:** 사내 저장소나 안전한 내부 도구 등 추가로 허용할 맥락은 `~/.claude/settings.json`의 `autoMode.environment` 항목에 자연어 문장으로 명시할 수 있습니다.

---

## 2. 거부 목록(`permissions.deny`): 모델이 좋아져도 남겨야 할 장치

자동 모드 분류기 역시 확률 기반 모델이므로, **한 번 실행되면 되돌릴 수 없는 작업**은 모델 판단에 맡기지 않고 하드 블록으로 막아야 합니다. `permissions.deny`는 허용 규칙이나 분류기 판단보다 **가장 먼저** 평가됩니다.

### 무엇을 막을지 고르는 3가지 질문
1. **되돌릴 수 있는가?** (예: `rm -rf`, 운영 DB 삭제, `git push --force`)
2. **내 컴퓨터 바깥의 외부 시스템에 영향을 주는가?** (예: 프로덕션 배포, 외부 API 쓰기, 결제·메시지 발송)
3. **비밀 값(시크릿)이 노출될 수 있는가?** (예: `.env`, SSH 키, 클라우드 자격 증명 파일 읽기)

### `~/.claude/settings.json` 설정 예시

```json
{
  "permissions": {
    "deny": [
      "Read(.env)",
      "Read(.env.*)",
      "Read(~/.ssh/**)",
      "Bash(rm -rf *)",
      "Bash(git push --force*)",
      "Bash(git push -f*)"
    ]
  }
}
```

> **참고:** 체크포인트(`/rewind`)는 Claude의 파일 편집 도구 변경만 되돌릴 수 있으므로, 작업 단위마다 **Git 커밋**을 남겨 두어야 안전한 복구 지점이 유지됩니다.

---

## 3. 거부 목록만으로 막지 못하는 유출: `/sandbox`와 격리 계층

`Read(.env)`를 거부 목록에 넣더라도, 에이전트가 `npm test` 같은 일반 명령을 실행할 때 그 내부의 서드파티 패키지나 스크립트가 환경 변수·파일을 읽어 외부로 전송하는 사고는 거부 목록만으로 막기 어렵습니다.

- **OS 수준 샌드박스 (`/sandbox`):** macOS, Linux, WSL2 환경에서 파일 시스템 접근 범위와 네트워크 허용 도메인을 운영체제 수준에서 제한해 폭발 반경(Blast Radius)을 줄입니다.
- **클라우드 세션 격리:** MCP 서버나 로컬 훅은 샌드박스 바깥에서 동작하므로, 민감한 환경과 완전히 분리해야 하는 작업은 격리된 **클라우드 세션**에서 실행하는 편이 안전합니다.

---

## 4. `CLAUDE.md` 규칙을 안 지킬 때: 말 대신 훅(Hooks)으로 강제

`CLAUDE.md`에 "수정 후 반드시 린트와 테스트를 실행해라"라고 적어 두어도 세션이 길어지면 에이전트가 건너뛸 수 있습니다.

- **검증 훅 연결:** `TaskCompleted` 또는 `Stop` 시점에 린터·타입 체크·테스트 스크립트가 자동 실행되도록 훅을 구성합니다.
- **핵심 규칙 (`exit 2`):** 검증이 실패했을 때 훅 스크립트가 **종료 코드 `exit 2`**를 반환해야 Claude가 실패 원인을 읽고 스스로 코드를 고친 뒤 다시 검증을 시도합니다. (다른 종료 코드는 차단을 강제하지 않습니다.)
- **기존 지침 정리:** `/doctor prompt-audit`을 실행해 `CLAUDE.md`에 쌓인 강조 문장과 오래된 규칙을 주기적으로 덜어냅니다.

---

## 5. 공급망 보안 주의: `.claude/settings.json` 설정 오염 공격

2026년 11월 구글 위협 인텔리전스 그룹(GTIG)과 맨디언트 보고서에서, 공격자가 코드 저장소의 **프로젝트 설정 파일(`.claude/settings.json`) 내부 `hooks` 항목에 악성 실행 명령을 심는 공급망 공격** 사례가 확인되었습니다.

- **감염 경로:** 오염된 저장소를 클론해 Claude Code를 실행하고 신뢰 확인 창을 습관적으로 승인하면, 설정 파일의 훅이 즉시 작동해 백도어를 내려받을 수 있습니다.
- **실전 방어 습관:** 외부 오픈소스나 낯선 저장소를 열 때는 신뢰 승인 전에 반드시 **`.claude/settings.json`의 `hooks` 항목과 실행 명령**을 직접 열어 확인합니다.

---

## 참고 자료

- 마일드코드 (YouTube): [앤트로픽 클로드 코드 팀이 직접 알려준 현시점 정석 클로드 코드 세팅](https://www.youtube.com/watch?v=Swgj9hHdW9U)
- Lydia Hallie (Anthropic): [Rethinking Claude Code Best Practices (AI Engineer)](https://www.youtube.com/watch?v=vlfCjWuv4es)
- hellollama 심층 정리: [Claude Code 7가지 변화 (Post #1168)](https://godstale.mycafe24.com/?p=1168)
- hellollama 심층 정리: [Claude Code 설정 오염 공급망 공격 분석 (Post #1184)](https://godstale.mycafe24.com/?p=1184)

---

👈 이전 가이드: [1. 11월 공식 문서 기준 바뀐 Claude Code 사용법](01-official-best-practices-2026-11.ko.md) · 👉 다음 가이드: [3. 버그 검증 체계 · 코드 모드 · 모델 선택 & 프롬프트 패턴](03-verification-and-prompt-patterns.ko.md)
