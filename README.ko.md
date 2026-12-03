<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/logo.svg" width="96" alt="원과 선 그래프로 구성한 Investor Lenses 로고">

# Investor Lenses

Claude Code와 Codex에 뛰어난 투자자의 판단력을 더하는 에이전트 스킬 모음입니다. 첫 스킬은 SEC 공시에 근거한 버핏의 판단 틀, buffett-lens입니다.

[English](README.md) · SEC 데이터 조회: Python 3.10 이상 · 스킬 CLI: Node.js

[![라이선스](https://img.shields.io/github/license/elfenomenokim/investor-lenses)](LICENSE)

[무엇을 하나요](#무엇을-하나요) · [설치](#설치) · [바로 써 보기](#바로-써-보기) · [정말 도움이 되나요](#정말-도움이-되나요)

</div>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/demo/dark.gif">
    <img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/demo/light.gif" width="900" alt="터미널 데모: Codex 설치 확인, 코카콜라의 SEC 매출과 출처 조회, 에이전트가 관망으로 판단한 근거">
  </picture>
</p>

**코딩 에이전트에 가치투자자의 판단력을 더합니다.** `buffett-lens`는 Claude Code, Codex 같은
에이전트에서 쓰는 Agent Skill입니다. 기업을 물으면 에이전트가 워런 버핏의 주주서한이 설명하는 순서대로
따져 봅니다. 이해할 수 있는 사업인지, 해자가 숫자에 드러나는지, 주주가 실제로 버는 돈이 얼마인지,
어느 가격이어야 안전마진이 생기는지를 봅니다. 숫자는 SEC 공시에서 직접 가져옵니다. 근거가 부족하면
가치를 지어내지 않고 **Too hard**라고 말합니다.

## 무엇을 하나요

- **주인의 눈으로 단계별로 따집니다.** 능력 범위 → 해자 → 오너 어닝 → 내재가치 범위 → 안전마진 →
  현금·인덱스펀드·자사주 매입과의 비교. 답은 매수, 보유, 관찰, 패스, **Too hard** 중 하나로 끝나고,
  판단을 바꿀 사실과 다시 볼 시점을 함께 적습니다.
- **실제 숫자를 읽습니다.** 함께 들어 있는 `scripts/sec_facts.py`(파이썬 표준 라이브러리, API 키 불필요)가
  SEC EDGAR에서 최대 10년치 10-K 수치를 가져옵니다. 매출, 이익률, 현금흐름, 설비투자, 부채, 자사주 매입에
  오너 어닝 근사치, ROE, ROIC까지 계산합니다. 모든 값에 공시번호와 제출일이 붙고, 은행과 보험사는 업종에
  맞지 않는 지표를 빼고 보여 줍니다.
- **가치평가 도구를 갖췄습니다.** 오너 어닝, 투시 이익, 유보 1달러 테스트, 자사주 매입 효과,
  주식으로 하는 인수 판단, 세후 실질수익률, 이벤트형 투자.
- **업종을 압니다.** 보험과 플로트, 재보험, 은행, 소비재 브랜드, 철도, 유틸리티, 에너지, 주택, 미디어,
  기술 업종별 판단법과 금리, 인플레이션, GNP 대비 시가총액 같은 시장 점검을 담았습니다.
- **실제 사례에서 배웁니다.** BNSF, 뱅크오브아메리카, 일본 종합상사, 페트로차이나, 테스코, 덱스터 등
  버핏이 실제로 내린 판단 15건과 각각의 교훈을 담았습니다.
- **출처를 밝힙니다.** 인용은 버크셔 해서웨이 주주서한 원문과 대조해 연도를 달았습니다. 원문을 확인하지
  못한 문장은 따옴표 없이 풀어 썼습니다.
- **분석가처럼 말합니다.** 기본은 쉬운 설명이고, 원할 때만 버핏의 1인칭으로 답합니다.

## 답은 이렇게 나옵니다

SEC 스크립트 출력(2021~2025 회계연도 10-K, 주가 미제공)을 주고 코카콜라를 물었을 때의 답입니다.

> **숫자로 본 해자:** 5년 동안 영업이익률 21~29%, ROIC(근사치) 14~17%를 지켰습니다. 매출은 연 5.5%씩
> 늘어 387억 달러에서 479억 달러가 됐고, 희석 주식 수는 약 43억 주로 그대로였습니다.
>
> **오너 어닝:** 순이익 + 감가상각 − 설비투자는 4년간 93~100억 달러였고 2025년에 120억 달러였습니다.
> 영업현금흐름 − 설비투자는 2024년 47억, 2025년 53억 달러로 더 약했고, 배당 88억 달러에 못 미쳤습니다.
> 설비투자가 감가상각의 두 배 수준이라 유지 투자가 감가상각보다 클 가능성이 큽니다. 범위는 **80~100억 달러**,
> 기준값은 약 90억 달러로 봅니다.
>
> **안전마진(가정):** 순부채 약 350억 달러. 할인율 8%, 성장률 3%면 오너 어닝 90억 달러의 가치는 약 1,800억
> 달러, **주당 약 42달러**입니다. 20~25% 여유를 두면 진입 기준은 **32~34달러** 부근입니다.
>
> **판단: 관찰.** 가격이 기준에 오거나, 현금 전환이 설명된 뒤에도 오너 어닝이 120억 달러를 지키면 매수 쪽으로,
> 영업현금흐름 − 설비투자가 50억 달러 근처에 머물거나 부채가 계속 늘면 패스 쪽으로 기웁니다.

(스킬을 켠 Claude Sonnet, 2026-12-03, 일부 줄임. 리서치 보조이며 투자 조언이 아닙니다.)

## 설치

- **스킬 CLI:** `npx skills add elfenomenokim/investor-lenses --skill buffett-lens`
- **Claude Code 마켓플레이스:** `/plugin marketplace add elfenomenokim/investor-lenses` 후
  `/plugin install buffett-lens@investor-lenses`
- **직접 복사:** `skills/buffett-lens/` 폴더 전체를 프로젝트의 `.claude/skills/`(Claude Code)나
  `.agents/skills/`(Codex)에 넣습니다. `references/`와 `scripts/`도 함께 두세요.

## 바로 써 보기

```sh
npx skills add elfenomenokim/investor-lenses --skill buffett-lens --agent codex --yes
export SEC_USER_AGENT="Your Name you@example.com"   # SEC는 모든 요청에 연락처를 요구합니다
python3 .agents/skills/buffett-lens/scripts/sec_facts.py KO --years 5
```

그다음 에이전트에게 이렇게 물어보세요.

> buffett-lens로 애플을 봐 줘. 최신 연간 SEC 데이터를 가져와서 해자가 숫자에 드러나는지 보고,
> 오너 어닝을 추정하고, 어느 가격이면 안전마진이 생기는지 알려 줘.

## 정말 도움이 되나요

출처를 가리고 시험했습니다. 같은 모델(Claude Sonnet)이 투자 질문 15개에 두 번씩, 스킬을 켜고 한 번
끄고 한 번 답했습니다. 다른 지침이 전혀 없는 깨끗한 환경이었습니다. 채점은 다른 계열 모델(GPT)이 어느
답이 스킬을 썼는지 모르는 상태에서 정해진 기준으로 했습니다.

| 30쌍 중 | 횟수 |
| --- | --- |
| buffett-lens를 쓴 답이 더 좋았음 | **15** |
| 둘 다 비슷했음 | 14 |
| 스킬 없는 답이 더 좋았음 | 1 |

차이가 가장 큰 곳은 자신 있게 답하면 오히려 틀리는 문제였습니다. 1년치 이익과 보도자료만 줬더니 기본
모델은 "잠정" 40억~150억 달러 범위를 냈고, 스킬을 쓴 쪽은 **Too hard**라고 답하며 필요한 문서를
적었습니다. 단순한 가치 계산은 둘 다 잘했습니다. 한 번 진 경우는 스킬이 확인되지 않은 출처를 인용했기
때문입니다. 표본이 작고 모델이 채점했습니다. 문항, 정답 기준, 실행기는 [evals/](evals/results-v0.1.0.md)에
있습니다(`evals/run_eval.py`는 `claude`와 `codex` CLI, 또는 직접 지정한 명령이 필요합니다).

## 무엇이 다른가요

"버핏처럼 말해"라는 프롬프트는 사업을 확인하지 않고 그럴듯한 글만 만듭니다. OpenBB와 FinRobot은 데이터와
멀티 에이전트를 아우르는 넓은 플랫폼입니다. buffett-lens는 한 투자자의 판단 틀을 지금 쓰는 에이전트에
그대로 얹는 도구이고, 1차 공시에 근거하며, 파이썬 표준 라이브러리 외에 의존성이 없습니다.

## 파일

| 파일 | 내용 |
| --- | --- |
| [`SKILL.md`](skills/buffett-lens/SKILL.md) | 언제 쓰고 어떻게 판단에 이르는지 |
| [`references/persona.md`](skills/buffett-lens/references/persona.md) | 원칙, 기준값, 시점별 견해, 말투 |
| [`references/work.md`](skills/buffett-lens/references/work.md) | 가치평가 공식, 업종별 판단법, 점검표, 사례 |
| [`scripts/sec_facts.py`](skills/buffett-lens/scripts/sec_facts.py) | 출처가 붙은 SEC 재무 수치, 옵션은 `--help` |

## 한계

- 미국 국내 10-K 제출 기업만 지원합니다(20-F/40-F, 분기 자료 미지원). 주가는 제공하지 않으니 가격이 걸린
  판단에는 가격과 기준일을 주세요.
- 비어 있는 수치는 0이 아니고, 전체 설비투자가 곧 유지 투자는 아닙니다.
- 리서치 보조 도구이며 개인 맞춤 투자 조언이 아닙니다. 수치는 공시 원문과 대조하세요.

**기여:** 설치와 확인 절차는 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요.  
**라이선스:** [MIT](LICENSE).  
**비공식:** 워런 버핏이나 버크셔 해서웨이와 관련이 없으며 이들의 보증을 받지 않았습니다. [NOTICE.md](NOTICE.md)를 참고하세요.
