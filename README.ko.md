<div align="center">

<img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/logo.svg" width="96" height="96" alt="Investor Lenses 로고">

# Investor Lenses

**미국 주식, 살 만할까? 클로드나 코덱스가 SEC 공시 숫자로 따져 답합니다.**

[English](https://github.com/elfenomenokim/investor-lenses/blob/main/README.md) · [설치](#설치) · [처음 써 보기](#처음-써-보기) · [자세한 설명](https://github.com/elfenomenokim/investor-lenses/blob/main/docs/ko/details.md)

[![tests](https://github.com/elfenomenokim/investor-lenses/actions/workflows/tests.yml/badge.svg)](https://github.com/elfenomenokim/investor-lenses/actions/workflows/tests.yml) [![라이선스](https://img.shields.io/github/license/elfenomenokim/investor-lenses)](https://github.com/elfenomenokim/investor-lenses/blob/main/LICENSE)

</div>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/demo/dark.gif">
    <img src="https://raw.githubusercontent.com/elfenomenokim/investor-lenses/main/docs/demo/light.gif" width="900" alt="코카콜라 매출을 SEC 공시에서 읽고, 에이전트가 관망(Watch)으로 답하는 화면">
  </picture>
</p>

종목을 물으면 AI는 기억에 있는 말로도 그럴듯하게 답합니다. Investor Lenses는 공시를 읽고 가정을 드러내게 만드는 무료 에이전트 스킬 두 개입니다. `buffett-lens`는 좋은 사업인지 따지고, `damodaran-lens`는 값을 매깁니다.

이렇게 물어보면 됩니다.

- "buffett-lens로 봐 줘. 코스트코는 해자가 숫자에 보여?"
- "코카콜라는 얼마에 사야 안전마진이 생겨? buffett-lens로 봐 줘."
- "코카콜라가 70달러면 얼마나 성장해야 해? damodaran-lens로 계산해 줘."

해자는 경쟁사가 따라오기 어려운 강점이고, 안전마진은 계산한 가치보다 싸게 사서 남기는 여유입니다.

## 다른 점

- **숫자를 직접 확인할 수 있습니다.** 함께 든 스크립트가 SEC에서 연간 보고서(10-K) 수치를 가져옵니다. 값마다 공시번호와 제출일이 붙습니다. API 키는 필요 없습니다.
- **결론을 냅니다.** 매수, 보유, 관망, 패스, **Too hard**(판단하기 어려움) 가운데 하나로 답하도록 되어 있습니다. 무엇이 바뀌면 생각을 바꿀지도 함께 적습니다.
- **모르면 모른다고 합니다.** 1년치 이익과 보도자료만 줬을 때, 스킬 없는 모델은 40억~150억 달러라는 가치 범위를 냈습니다. 스킬을 켠 쪽은 Too hard라며 필요한 문서를 적었습니다.
- **어느 쪽 답인지 가리고 비교했습니다.** 30쌍 가운데 스킬을 쓴 답이 나은 게 15쌍, 비슷한 게 14쌍, 못한 게 1쌍이었습니다. 작은 표본을 [AI가 채점한 결과](https://github.com/elfenomenokim/investor-lenses/blob/main/docs/ko/details.md#어떻게-시험했나)입니다.
- **계산 과정을 보여 줍니다.** `damodaran-lens`는 현금흐름 모형을 한 줄씩 출력하고, 지금 주가가 얼마나 성장해야 맞는 값인지 거꾸로 계산합니다.

## 설치

스킬은 무료입니다. 클로드 코드나 코덱스(요금제는 따로), Python 3.10 이상, 그리고 아래 명령에는 [Node.js](https://nodejs.org/)가 필요합니다. 작업하는 폴더에서 실행하세요.

```sh
npx skills add elfenomenokim/investor-lenses --skill buffett-lens --agent claude-code --yes
npx skills add elfenomenokim/investor-lenses --skill damodaran-lens --agent claude-code --yes
```

코덱스는 두 줄 모두 `--agent codex`로 바꿉니다.

Node.js가 없으면 클로드 코드 안에서 아래 줄을 입력하면 됩니다.

```text
/plugin marketplace add elfenomenokim/investor-lenses
/plugin install buffett-lens@investor-lenses
/plugin install damodaran-lens@investor-lenses
```

그다음 클로드 코드를 끄고 아래 2번부터 이어서 하세요.

## 처음 써 보기

**1. 스킬을 설치합니다.** 위 방법 가운데 하나면 됩니다.

**2. SEC에 보낼 연락처를 정합니다.** SEC는 요청할 때마다 이름과 이메일을 요구합니다. 본인 것을 영문으로 넣으세요. 스크립트가 SEC에 그대로 보냅니다. 설치한 터미널에서 이어서 입력합니다.

```sh
export SEC_USER_AGENT="Your Name you@example.com"
```

윈도우 PowerShell은 이렇게 씁니다.

```powershell
$env:SEC_USER_AGENT="Your Name you@example.com"
```

**3. 같은 터미널, 같은 폴더에서 에이전트를 켭니다.** `claude` 또는 `codex`. 터미널을 새로 열면 2번을 다시 해야 합니다.

**4. 물어보세요.** 스크립트를 실행해도 되는지 물으면 허용합니다.

```text
buffett-lens로 코카콜라를 봐 줘. 해자가 숫자에 보여? 얼마에 사야 안전마진이 생겨?
```

답에는 어느 10-K를 읽었는지(제출일 포함)와 결론 하나가 있어야 합니다. 위 데모는 **관망(Watch)**으로 끝났습니다.

## 알아 둘 것

- **투자 조언이 아니라 조사 도우미입니다.** 수치는 공시 원문과 대조하세요.
- **10-K를 내는 미국 기업만 됩니다.** 스크립트는 연간 수치만 읽고 주가는 주지 않습니다. 가격을 따지려면 가격과 날짜를 알려 주세요.
- **가치 범위는 판단입니다.** 성장률과 할인율을 에이전트가 정하므로 물을 때마다 달라질 수 있습니다.
- **스크립트를 안 돌렸다면 기억에서 꺼낸 숫자일 수 있습니다.** 돌려 달라고 하세요.
- **맥에서 써 봤습니다.** 리눅스와 윈도우는 SEC 스크립트의 도움말만 시험합니다.
- **대화 내용은 AI 서비스에 전달됩니다.** 보유 종목처럼 알리기 싫은 내용은 넣지 마세요.

[답변 예시, 가치 계산 명령, 전체 한계](https://github.com/elfenomenokim/investor-lenses/blob/main/docs/ko/details.md) · [바뀐 점](https://github.com/elfenomenokim/investor-lenses/blob/main/CHANGELOG.md) · [기여](https://github.com/elfenomenokim/investor-lenses/blob/main/CONTRIBUTING.md)

---

기업을 보는 데 도움이 됐다면 별 하나 눌러 주세요. 다른 투자자가 찾기 쉬워집니다. 숫자가 틀리면 [이슈](https://github.com/elfenomenokim/investor-lenses/issues)로 알려 주세요.

[MIT](https://github.com/elfenomenokim/investor-lenses/blob/main/LICENSE) · 워런 버핏, 버크셔 해서웨이, 아스워스 다모다란, NYU와 관련이 없고 보증도 받지 않았습니다. [NOTICE](https://github.com/elfenomenokim/investor-lenses/blob/main/NOTICE.md)를 참고하세요.
