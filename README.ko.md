<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/logo.svg" width="96" alt="원과 선 그래프로 구성한 Investor Lenses 로고">

# Investor Lenses

Investor Lenses는 투자 분석용 에이전트 스킬 모음입니다.

[English](README.md) · SEC 데이터 조회: Python 3.10 이상 · 스킬 CLI: Node.js

[![라이선스](https://img.shields.io/github/license/elfenomenokim/investor-lenses)](LICENSE)

[설치](#설치) · [빠른 시작](#빠른-시작) · [명령과 파일](#명령과-파일)

</div>

첫 스킬인 `buffett-lens`는 워런 버핏의 기준으로 사업의 질, 주주이익,
기업가치와 자본 배분을 살펴봅니다. 기본은 분석가의 시점입니다. 요청할
때만 버핏의 1인칭 말투를 씁니다.

## 설치

- **스킬 CLI:** `npx skills add elfenomenokim/investor-lenses --skill buffett-lens`
- **Claude Code 마켓플레이스:** Claude Code에서 `/plugin marketplace add elfenomenokim/investor-lenses`를
  실행한 뒤 `/plugin install buffett-lens@investor-lenses`를 실행합니다.
- **Claude Code에 수동 설치:** 이 저장소의 `skills/buffett-lens/` 폴더를
  프로젝트의 `.claude/skills/`에 복사합니다.
- **Codex에 수동 설치:** 같은 폴더를 프로젝트의 `.agents/skills/`에
  복사합니다. `SKILL.md`와 함께 `references/`, `scripts/`도 옮겨야 합니다.

## 빠른 시작

프로젝트에서 아래 명령으로 Codex에 설치한 뒤 SEC 조회 도구의 사용법을
확인할 수 있습니다. 다른 에이전트를 쓰면 위의 설치 방법을 따릅니다.

```sh
npx skills add elfenomenokim/investor-lenses --skill buffett-lens --agent codex --yes
npx skills list --agent codex
python3 .agents/skills/buffett-lens/scripts/sec_facts.py --help
```

macOS에서 로컬 패키지로 같은 절차를 실행했을 때의 출력 일부입니다.

```text
Found 1 skill
Selected 1 skill: buffett-lens
…
buffett-lens ./.agents/skills/buffett-lens
…
Annual fundamentals from SEC XBRL company facts (10-K only).
```

설치한 뒤 에이전트에 이렇게 요청합니다.

> buffett-lens로 애플(AAPL)을 분석해줘. 최근 연간 SEC 공시에서 경제적 해자가
> 수치로 드러나는지 봐줘. 주주이익의 범위와 판단을 뒤집을 조건을 제시해줘.
> 안전마진을 판단하기 전에 나에게 주가와 기준일을 물어봐.

실제 SEC 데이터를 조회하려면 `SEC_USER_AGENT`에 본인 이름과 연락 가능한
이메일 주소를 설정하세요. POSIX 셸에서는 아래처럼 실행합니다.

```sh
export SEC_USER_AGENT="Your Name you@example.com"
python3 .agents/skills/buffett-lens/scripts/sec_facts.py AAPL --years 5 --json
```

## 왜 만들었나

버핏의 말투만 흉내 내라고 하면 사업을 확인하지 않고도 그럴듯한 답이
나옵니다. 이 스킬은 버핏의 판단 기준에 SEC EDGAR 공시 조회를 더했습니다.
공시 수치와 주주이익을 추정할 때 필요한 가정을 구분합니다. 기업가치를
추정할 근거가 부족하면 **판단 보류(Too hard)**로 답할 수 있습니다.

[OpenBB](https://github.com/OpenBB-finance/OpenBB)는 여러 공급자의 데이터와
폭넓은 분석 기능을 제공하고, [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot)은
여러 에이전트가 참여하는 금융 분석을 구성할 수 있습니다. 기존 에이전트에
버핏의 판단 기준을 더하려면 이 스킬을 쓰면 됩니다. SEC 조회에는 Python
표준 라이브러리만 필요합니다.

## 명령과 파일

| 파일 | 내용 |
| --- | --- |
| [`SKILL.md`](skills/buffett-lens/SKILL.md) | 적용할 질문과 판단 순서 |
| [`references/persona.md`](skills/buffett-lens/references/persona.md) | 확인된 견해, 말투, 시대별 경계 |
| [`references/work.md`](skills/buffett-lens/references/work.md) | 판단 기준, 사례, 기업가치 점검 항목 |
| [`scripts/sec_facts.py`](skills/buffett-lens/scripts/sec_facts.py) | SEC 공시 조회. 입력 옵션은 `--help`에서 확인 |

## 평가

출처를 가린 A/B 시험입니다. 15문항을 두 번씩, 모두 30쌍으로 2026-12-03에 실행했습니다([전체 결과](evals/results-v0.1.0.md)).
같은 모델(Claude Sonnet)이 지침이 없는 깨끗한 환경에서 `buffett-lens`를 켠 상태와 끈 상태로 답했고,
다른 계열 모델(GPT)이 어느 쪽 답인지 모른 채 정해진 기준으로 채점했습니다.

| | buffett-lens 사용 | 미사용 |
| --- | --- | --- |
| 이긴 쌍 | **15** | 1 |
| 비김 | 14 | 14 |
| 평균 점수(6점 만점) | **4.23** | 3.47 |

자신 있게 답하면 오히려 틀리는 문제에서 차이가 가장 컸습니다. 자료가 부족하거나 능력 범위 밖의 사업이면
가치 범위를 지어내지 않고 **Too hard**라고 멈췄습니다(F08, F09). 단순한 가치 계산은 기본 모델도 이미 잘해서
대부분 비겼습니다. 표본이 작고 모델이 채점했으며 사람 검토는 없습니다. 한 번 진 경우는 스킬이 확인되지 않은
출처를 인용했기 때문입니다. `evals/run_eval.py`로 다시 돌려 볼 수 있습니다(`claude`와 `codex` CLI가 필요하며, 다른 답변·채점 명령을 넣어도 됩니다).


## 한계

- 미국 국내 공시 기업의 연간 10-K를 조회합니다. 분기 공시와 외국 발행인의
  공시 양식은 지원하지 않습니다. 주가 데이터도 제공하지 않습니다.
  가격이 필요한 판단에는 주가와 기준일을 입력해야 합니다.
- 공시는 일정한 주기로 나옵니다. 누락된 수치는 0이 아닙니다. 전체 설비투자액으로
  유지보수에 필요한 투자액을 단정할 수 없습니다.
- 리서치를 돕는 도구이며, 개인 맞춤형 투자 조언은 아닙니다. 결과에 의존하기 전에
  원본 공시의 수치와 추정 가정을 확인하세요.

**기여:** 설치와 확인 절차는 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요.  
**라이선스:** [MIT](LICENSE).  
**비공식:** 워런 버핏이나 버크셔 해서웨이와 관련이 없으며 이들의 보증을 받지 않았습니다. [NOTICE.md](NOTICE.md)를 참고하세요.
