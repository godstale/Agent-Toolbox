🌐 [English](05-opus-5-5-prompting-12-commandments.md) | **한국어 (Korean)**

# 5. Anthropic Opus 5.5 프롬프트 작성 12계명 & 실전 운용 지침

> Anthropic이 공개한 **Claude Opus 5.5 프롬프트 작성 12계명**을 정리하고, Claude Code(`CLAUDE.md` · `AGENTS.md`)와 장시간 작업 워크플로우에 바로 적용할 수 있도록 실전 지침으로 구성했습니다.

[🏠 메인으로 돌아가기](../README.ko.md) · [📖 가이드 목록으로](README.ko.md) · [🌐 웹 가이드 페이지](https://godstale.github.io/Agent-Toolbox/guides.html?lang=ko)

---

## 1. 추론 강도(Effort Level) & 설정 운용 (1~5계명)

| # | 계명 | 실전 적용 포인트 |
|---:|---|---|
| **1** | **Effort Level은 `medium`으로 시작하라** | 처음부터 `high`/`max`를 켜기보다 `medium`을 기본값으로 두고 필요할 때만 올리는 편이 속도·비용·품질 균형이 가장 좋습니다. |
| **2** | **Effort Level 테스트를 Opus에게 직접 시킬 수 있다** | 작업 난이도에 맞는 적정 추론 강도를 감으로 고르지 말고, Opus에게 직접 난이도별 effort 수준을 점검·제안하도록 요청할 수 있습니다. |
| **3** | **Claude Code에서 `AGENTS.md`를 사용할 수 있다** | 기존 `CLAUDE.md`뿐 아니라 업계 공용 표준인 `AGENTS.md`도 Claude Code가 읽고 적용할 수 있어 멀티 에이전트 저장소 관리가 간편해졌습니다. |
| **4** | **대화 도중에 Effort 변경 가능 (프롬프트 캐시 유지)** | 세션 중간에 `/effort`를 바꿔도 프롬프트 캐시가 깨지지 않으므로, 탐색·초안은 `low`/`medium`, 핵심 설계·디버깅 순간에만 `high`로 전환하세요. |
| **5** | **사용량 초기화 횟수 적립 (Opus 5.5)** | 사용량 초기화 횟수가 적립되는 정책이 도입되었습니다(Opus 5.5 기준 만료일 확인 필요). |

---

## 2. 장시간 세션 · 체크리스트 · 시간 예산 관리 (6~10계명)

| # | 계명 | 실전 적용 포인트 |
|---:|---|---|
| **6** | **증류 방지를 위해 추론 추출(Reasoning Extraction) 차단** | 내부 추론 과정을 그대로 뽑아내는 요청은 차단되므로, 사고 원문 대신 **최종 근거·결정 요약·검증 결과**를 구조화해 요구하세요. |
| **7** | **장시간 대화에서 이전 답변 재참조 방지 지침 추가** | 대화가 길어지면 단순 질문에도 과거 답변을 다시 훑느라 응답이 늘어질 수 있습니다. 시스템/프로젝트 지침에 *"별도로 언급하지 않는 한 이전 답변의 작업은 이미 완료된 것으로 간주하라"*고 명시하면 깔끔하게 해결됩니다. |
| **8** | **초장기 작업의 중간 멈춤 방지: 자가 체크리스트 활용** | 매우 긴 작업 중 스스로 멈추는 현상을 막으려면, 시작 시 **Opus가 직접 체크 항목을 만들고 진행 중간마다 완료 항목을 체크**하며 다음 단계로 넘어가도록 지시하세요. |
| **9** | **시간 예산(Time Budget)을 명시해 속도 조절** | Opus 5.5에는 주어진 시간 제한에 맞춰 작업 깊이와 속도를 스스로 조율하는 기능이 포함되어 있습니다. *"10분 안에 핵심 수정과 테스트까지 마무리해줘"*처럼 시간 예산을 줄 수 있습니다. |
| **10** | **프롬프트에 '시간이 중요하다'고 명시하면 완료 시간 단축** | 빠른 응답이나 신속한 프로토타이핑이 필요할 때 *"시간이 중요하다(Time is important)"*는 제약을 프롬프트에 넣으면 불필요한 우회를 줄여 완료 시간이 눈에 띄게 줄어듭니다. |

---

## 3. UI 디자인 & 시각 자료(차트·스크린샷) 최적화 (11~12계명)

| # | 계명 | 실전 적용 포인트 |
|---:|---|---|
| **11** | **디자인 시스템을 제공해 기본 템플릿 UI에서 벗어나라** | 색상 토큰·타이포그래피·컴포넌트 규칙이 담긴 디자인 시스템(예: `DESIGN.md`, Astryx, impeccable 등)을 함께 전달하면 흔한 AI 템플릿 수준을 넘어 완성도 높은 UI를 얻을 수 있습니다. |
| **12** | **차트·스크린샷 작업에 Zoom/Crop 툴(PIL/OpenCV) 제공** | Opus는 차트와 스크린샷 이해력이 매우 뛰어납니다. 고해상도 이미지를 통째로 반복 전송하는 대신 **PIL이나 OpenCV 기반의 Zoom/Crop 도구**를 붙여 주면 훨씬 적은 토큰으로 정밀한 시각 분석이 가능합니다. |

---

## 4. `CLAUDE.md` / `AGENTS.md` 바로 적용 템플릿

아래 지침을 프로젝트의 `CLAUDE.md` 또는 `AGENTS.md`에 추가하거나, 세션 시작 시 Claude에게 적용을 요청할 수 있습니다.

```markdown
## Opus 5.5 Working Guidelines
- Start with `medium` effort; adjust mid-session when complexity changes (prompt cache is preserved).
- Assume prior completed turns are done unless I explicitly ask to revisit them—keep short follow-up answers concise.
- For long multi-step tasks, write a numbered checklist first and check off each item as you complete it until all items are done.
- Respect any stated time budget or urgency constraints by prioritizing high-impact steps first.
- For UI work, follow the repository's design system (`DESIGN.md` or component tokens) rather than generic defaults.
- When inspecting dense charts or screenshots, use local PIL/OpenCV zoom & crop scripts to inspect details with fewer tokens.
```

---

👈 이전 가이드: [4. Claude 프로젝트(Beta)·데스크톱 앱 활용법과 최신 신기능 7종·API 크레딧](04-projects-desktop-and-workspace-features.ko.md) · 📖 [가이드 전체 목록으로](README.ko.md)
