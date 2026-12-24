<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/logo.svg" width="96" alt="원과 선 그래프로 구성한 Investor Lenses 로고">

# Investor Lenses

Claude Code와 Codex에 뛰어난 투자자의 판단력을 더하는 에이전트 스킬 모음입니다. 사업의 질과 오너 어닝을 보는 buffett-lens, 가치평가와 자본비용을 다루는 damodaran-lens가 들어 있습니다.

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

`damodaran-lens`는 같은 일을 가치평가 쪽에서 합니다. 사업 이야기를 매출 성장, 이익률, 재투자,
위험으로 바꾸고 현금흐름을 할인합니다. 지금 가격이 무엇을 요구하는지 계산해 보여 주지, 가격이
싸다고 말해 주지 않습니다. 다모다란이 공개한 데이터(내재 주식위험프리미엄, 국가위험프리미엄,
업종별 자본비용)를 기준일과 함께 직접 읽고, 은행에는 FCFF 모형을 쓰지 않습니다.

## 어떻게 동작하나요

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/diagrams/lens-flow-dark.ko.png">
    <img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/diagrams/lens-flow-light.ko.png" width="560" alt="기업에 대해 물으면 SEC 공시에서 숫자를 항목마다 출처와 함께 가져옵니다. buffett-lens는 좋은 사업인지, 주인이 버는 돈은 얼마인지 따져 매수, 보유, 관찰, 패스, Too hard 가운데 하나로 답합니다. damodaran-lens는 이야기를 성장과 위험의 숫자로 바꿔 주당 가치와 지금 가격이 요구하는 성과를 알려 줍니다.">
  </picture>
</p>

## 무엇을 하나요

### buffett-lens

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

### damodaran-lens

- **이야기와 숫자를 잇습니다.** 생애주기 → 사업 이야기 → 매출 성장, 목표 이익률, 매출 대비 자본,
  세율, 자본비용, 영구성장 → 가치 범위 → 가격이 요구하는 성과. 가정마다 이름을 붙이고, 그 가정을
  쓰는 계산 과정을 그대로 보여 줍니다.
- **그가 공개한 데이터를 읽습니다.** 함께 들어 있는 `scripts/damodaran_data.py`(파이썬 표준
  라이브러리)가 NYU 페이지에서 내재 주식위험프리미엄, 국가위험프리미엄, 업종별 자본비용과 베타,
  이익률을 미국과 글로벌로 가져옵니다. 값마다 출처 주소와 데이터 기준일이 붙고, 저장소에는 아무
  데이터도 남기지 않습니다.
- **DCF 계산을 숨기지 않습니다.** `scripts/dcf.py`는 성장 경로, 이익률 경로, 재투자, 자본비용 경로,
  영구성장 재투자, 실패 확률을 넣은 FCFF 모형을 돌리고 중간 계산을 한 줄씩 출력합니다.
  `--solve growth`는 가격을 성장률로 되돌려 계산합니다.
- **가격과 가치를 구분합니다.** 배수, 비교기업, 분위기는 가격 근거라고 표시합니다. 내재가치는
  현금흐름에서 나옵니다. 둘이 어긋나면 가격이 실제로 무엇을 사고 있는지 짚어 줍니다.
- **모형의 경계를 지킵니다.** 은행에 FCFF DCF를 쓰지 않고, 1년치 조정 EBITDA로 점 값을 만들지
  않으며, EBITDA 배수로 영구가치를 만들지 않습니다. 영구성장률이 무위험금리를 넘으려면 이유를
  대야 합니다.
- **선생님처럼 말합니다.** 기본은 쉽게 풀어 쓰고 가정을 드러내는 말투이고, 원할 때만 그의 1인칭으로
  답합니다.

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

주어진 입력(매출 479억 달러, 영업이익률 28%, 5년 성장률 5%, 자본비용 7.5%, 영구성장률 2.5%,
순부채 350억 달러, 주식 43억 주, 주가 70달러)으로 코카콜라를 물었을 때의 답입니다.

> **코카콜라: 주당 약 31달러, 주가는 70달러.** 5년은 5%로 성장하고 그 뒤에는 2.5%로 영원히
> 성장합니다. 안정기에 새로 투자하는 자본은 자기 자본비용만큼만 법니다.
>
> 5년 차 매출은 611억 달러, 세후 영업이익은 135억 달러, 매출 대비 자본 1.2에서 재투자는 24억 달러
> 입니다. 그래서 FCFF는 111억 달러입니다. 영구 FCFF는 138.6억 × (1 − 2.5/7.5) = 92.4억 달러이고,
> 영구가치는 1,848억 달러입니다. 할인하면 1~5년 405억 달러와 영구가치 1,287억 달러를 합쳐
> **영업가치 1,693억 달러**, 순부채 350억 달러를 빼면 **주당 31.23달러**입니다. 영구가치가 전체의
> 76%입니다.
>
> **70달러가 요구하는 것.** 이 가격은 영업가치 약 3,360억 달러를 말합니다. 제 추정의 두 배입니다.
> 하나씩 바꿔 보면 매년 영업이익률 54%, 또는 자본비용 4%보다 조금 낮은 수준이어야 합니다. 영구
> 자본수익률만 올려서는 어느 값도 닿지 않습니다.
>
> **판단: 이 입력에서는 뚜렷한 고평가**, 가치의 약 2.2배입니다. 공매지는 아닙니다. 이 격차가 언제
> 좁혀질지에 대해서는 아무 말도 하지 않기 때문입니다. 가장 먼저 의심할 가정은 영구 자본수익률을
> 자기 자본비용과 같게 둔 것입니다. 브랜드가 새 투자에서 초과수익을 내지 못한다는 뜻이기 때문입니다.

(스킬을 켠 Claude Sonnet, 2026-12-03, 빈 디렉터리에서 다른 지시 없이 실행. 입력은 질문에서 주었고
공시 데이터는 가져오지 않았습니다. 리서치 보조이며 투자 조언이 아닙니다.)

## 설치

- **스킬 CLI:** `npx skills add elfenomenokim/investor-lenses --skill buffett-lens`, 또는
  `--skill damodaran-lens`
- **Claude Code 마켓플레이스:** `/plugin marketplace add elfenomenokim/investor-lenses` 후
  `/plugin install buffett-lens@investor-lenses` 또는 `/plugin install damodaran-lens@investor-lenses`
- **직접 복사:** `skills/buffett-lens/`나 `skills/damodaran-lens/` 폴더 전체를 프로젝트의
  `.claude/skills/`(Claude Code)나 `.agents/skills/`(Codex)에 넣습니다. `references/`와 `scripts/`도
  함께 두세요.

## 바로 써 보기

```sh
npx skills add elfenomenokim/investor-lenses --skill buffett-lens --agent codex --yes
export SEC_USER_AGENT="Your Name you@example.com"   # SEC는 모든 요청에 연락처를 요구합니다
python3 .agents/skills/buffett-lens/scripts/sec_facts.py KO --years 5
```

그다음 에이전트에게 이렇게 물어보세요.

> buffett-lens로 애플을 봐 줘. 최신 연간 SEC 데이터를 가져와서 해자가 숫자에 드러나는지 보고,
> 오너 어닝을 추정하고, 어느 가격이면 안전마진이 생기는지 알려 줘.

가치평가 쪽은 이렇게 씁니다.

```sh
npx skills add elfenomenokim/investor-lenses --skill damodaran-lens --agent codex --yes
python3 .agents/skills/damodaran-lens/scripts/damodaran_data.py erp
python3 .agents/skills/damodaran-lens/scripts/damodaran_data.py industry --industry Semiconductor
python3 .agents/skills/damodaran-lens/scripts/dcf.py --revenue 47900 --growth 5 --margin 28 \
  --years 5 --sales-to-capital 1.2 --tax 21 --wacc 7.5 --terminal-growth 2.5 --riskfree 4.2 \
  --debt 35000 --shares 4300 --price 70
```

> damodaran-lens로 코카콜라를 봐 줘. 지금 데이터로 자본비용을 만들고, 성장 이야기를 FCFF 모형으로
> 바꾸고, 지금 가격이 무엇을 사고 있는지 알려 줘.

## 정말 도움이 되나요

`buffett-lens`를 출처를 가리고 시험했습니다. 같은 모델(Claude Sonnet)이 투자 질문 15개에 두 번씩,
스킬을 켜고 한 번 끄고 한 번 답했습니다. 다른 지침이 전혀 없는 깨끗한 환경이었습니다. 채점은 다른 계열 모델(GPT)이 어느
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

`damodaran-lens`는 추론 방식보다 도구를 더합니다. 가치평가 방법론은 요즘 모델이 이미 잘 알아서,
입력값을 다 주는 교과서형 문제는 스킬 없이도 잘 풉니다. 이 스킬이 더하는 것은 기준일과 출처가 붙은
최신 데이터(그가 공개하는 ERP, 국가위험, 업종별 자본비용), SEC 공시의 기업 수치, 그리고 모든 계산
단계를 보여 주고 가격이 요구하는 성장률을 거꾸로 풀어 주는 DCF 계산기입니다. 그래서 숫자를 직접
검산할 수 있습니다.

## 무엇이 다른가요

"버핏처럼 말해"나 "다모다란처럼 DCF 해 봐"라는 프롬프트는 사업을 확인하지 않고 그럴듯한 글만 만듭니다.
OpenBB와 FinRobot은 데이터와 멀티 에이전트를 아우르는 넓은 플랫폼입니다. 이 스킬들은 투자자의 판단
틀을 지금 쓰는 에이전트에 그대로 얹는 도구이고, 1차 공시와 그가 공개한 데이터에 근거하며, 파이썬
표준 라이브러리 외에 의존성이 없습니다.

## 파일

| 파일 | 내용 |
| --- | --- |
| [`SKILL.md`](skills/buffett-lens/SKILL.md) | 언제 쓰고 어떻게 판단에 이르는지 |
| [`references/persona.md`](skills/buffett-lens/references/persona.md) | 원칙, 기준값, 시점별 견해, 말투 |
| [`references/work.md`](skills/buffett-lens/references/work.md) | 가치평가 공식, 업종별 판단법, 점검표, 사례 |
| [`scripts/sec_facts.py`](skills/buffett-lens/scripts/sec_facts.py) | 출처가 붙은 SEC 재무 수치, 옵션은 `--help` |
| [`SKILL.md`](skills/damodaran-lens/SKILL.md) | 언제 쓰고 어떻게 가치에 이르는지 |
| [`references/persona.md`](skills/damodaran-lens/references/persona.md) | 원칙, 시점별 견해, 기준값, 말투 |
| [`references/work.md`](skills/damodaran-lens/references/work.md) | 공식, 자본비용과 ERP 구성, 업종 모듈, 점검표, 적용 사례 |
| [`scripts/damodaran_data.py`](skills/damodaran-lens/scripts/damodaran_data.py) | 출처와 기준일이 붙은 공개 데이터, 옵션은 `--help` |
| [`scripts/dcf.py`](skills/damodaran-lens/scripts/dcf.py) | 계산을 드러내는 FCFF DCF와 역 DCF, 옵션은 `--help` |

## 한계

- 미국 국내 10-K 제출 기업만 지원합니다(20-F/40-F, 분기 자료 미지원). 주가는 제공하지 않으니 가격이 걸린
  판단에는 가격과 기준일을 주세요.
- 비어 있는 수치는 0이 아니고, 전체 설비투자가 곧 유지 투자는 아닙니다.
- `damodaran-lens`는 그가 공개한 데이터를 읽지, 실시간 시세를 읽지 않습니다. 값마다 데이터 기준일이
  붙고, 글로벌 업종 데이터는 스프레드시트로만 공개되므로 도구가 원본에서 직접 읽습니다. 가격이 걸린
  판단에는 가격과 기준일을 주세요.
- DCF는 가정에 계산을 붙인 것입니다. 가치는 성장, 이익률, 재투자 가정만큼만 좋습니다. 그래서 모형은
  은행, 매출 없는 기업, 1년치 조정 EBITDA를 거절합니다.
- 리서치 보조 도구이며 개인 맞춤 투자 조언이 아닙니다. 수치는 공시 원문과 데이터 출처로 대조하세요.

**기여:** 설치와 확인 절차는 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요.  
**라이선스:** [MIT](LICENSE).  
**비공식:** 워런 버핏, 버크셔 해서웨이, 아스워스 다모다란, NYU와 관련이 없으며 이들의 보증을 받지 않았습니다. [NOTICE.md](NOTICE.md)를 참고하세요.
