# 커밋 컨벤션 (RED → GREEN → REVIEW)

이 저장소는 `.claude/skills/test-driven-development/SKILL.md`에 정의된 Human-in-the-loop RED → GREEN → REVIEW 워크플로우를 따른다. 커밋은 **RED 종료 시점(Plan.md)** 과 **REVIEW 종료 시점(Green 코드)**, 단 두 곳에서만 발생하며, 두 시점 모두 커밋 실행 전 사람 파트너의 확인을 받는다. 이 문서는 커밋 로그만 봐도 각 TDD 사이클의 흐름(목표 → 계획 → 구현 → 리뷰)이 재구성될 수 있도록 커밋 메시지 형식을 정한다.

## 사이클 번호

사이클마다 순번을 매긴다(`Cycle 1`, `Cycle 2`, ...). `Plan.md` 최상단에 사이클 번호와 목표를 적고, 그 사이클에 속한 두 커밋(RED, REVIEW) 모두 같은 번호를 커밋 메시지에 포함시켜 서로 짝지어지도록 한다.

## 커밋 시점 1 — RED (Plan.md)

**제목:**
```
test(cycle-N): RED - <목표 한 줄 요약>
```

**본문:**
```
목표: <Plan.md의 goal을 한두 문장으로>

작성한 실패 테스트:
- test_<한글 테스트명 1>
- test_<한글 테스트명 2>

RED 검증: <pytest 실행 결과 요약 — 실패 사유가 기능 부재임을 확인했다는 사실>

Refs: Plan.md (Cycle N)
```

- `test(cycle-N): ...` 접두사로 "이 커밋은 테스트/계획 단계"임을 명시한다.
- 본문의 "작성한 실패 테스트" 목록은 실제 커밋에 포함된 테스트 함수명과 정확히 일치해야 한다(Plan.md만 커밋하는 사이클이라면 "다음 GREEN 단계에서 작성할 테스트 목록"으로 대체).
- RED 검증 결과를 반드시 한 줄이라도 남긴다 — 나중에 "이 테스트가 정말 실패하는 것을 보고 시작했는가"를 커밋 로그만으로 확인할 수 있어야 한다.

## 커밋 시점 2 — REVIEW (Green 코드)

**제목:**
```
feat(cycle-N): GREEN - <목표 한 줄 요약>
```
(버그 수정 사이클이면 `feat` 대신 `fix` 사용)

**본문:**
```
구현: <Plan.md의 goal을 만족시키기 위해 만든 프로덕션 코드 요약>

GREEN 검증: 전체 테스트 통과 확인 (실패 0건)

REVIEW 결과:
- 스코프: Plan.md 범위 내에서 구현됨 / <범위를 벗어난 부분과 처리 방식>
- 리팩토링: <수행한 리팩토링 내역, 없으면 "없음">

Refs: Plan.md (Cycle N)
```

- 제목의 `feat`/`fix`는 이 커밋이 실제 동작 변경(Green 코드)을 담고 있음을 나타낸다.
- "REVIEW 결과" 항목은 SKILL.md의 REVIEW 단계 체크(Plan 외 구현 여부, 리팩토링 필요 여부)를 그대로 커밋 메시지에 옮겨 적은 것이다. 리뷰에서 사람 파트너와 논의된 내용이 있으면 요약해서 남긴다.

## 예시

```
test(cycle-1): RED - 거터 게임 점수는 0점이어야 한다

목표: 모든 투구가 0핀인 게임에서 score()가 0을 반환한다.

작성한 실패 테스트:
- test_거터_게임의_점수는_0이다

RED 검증: ModuleNotFoundError로 실패 (game 모듈이 아직 없음)

Refs: Plan.md (Cycle 1)
```

```
feat(cycle-1): GREEN - 거터 게임 점수는 0점이어야 한다

구현: Game 클래스에 roll()/score() 추가, score()는 rolls 합계를 반환.

GREEN 검증: 전체 테스트 통과 확인 (실패 0건)

REVIEW 결과:
- 스코프: Plan.md 범위 내에서 구현됨
- 리팩토링: 없음

Refs: Plan.md (Cycle 1)
```

## 공통 규칙

- 두 커밋 모두 Claude Code의 표준 커밋 트레일러(`Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>`)를 포함한다.
- GREEN 단계 자체는 커밋하지 않는다 — REVIEW를 거친 뒤 그 결과를 하나의 커밋으로 남긴다.
- 커밋 메시지에 적은 사이클 번호, 테스트 목록, Refs는 실제 diff와 어긋나면 안 된다. 어긋난다면 커밋 전에 메시지를 고친다.
