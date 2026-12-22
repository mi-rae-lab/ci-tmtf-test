# TMTF (Temporal Modulation Transfer Function) 검사 — 인공와우 사용자용

**한국어** · [English](README.en.md)

> **English summary:** A free, open-source, browser-based TMTF (Temporal Modulation Transfer Function) test for cochlear implant users. It runs entirely in the browser with no installation, no server and no data collection; participants export their own result file. Sounds are presented through the listener's everyday sound processor (broadband noise, 7 modulation rates from 10 to 300 Hz, 3-interval forced choice, adaptive staircase). The stimulus and staircase code is cross-checked against an independent Python implementation and verified in Lean 4. Not a diagnostic tool. → [English README](README.en.md)

‘쉬—’ 하는 소리 세 개 중 **떨리는 소리 하나**를 찾는 듣기 검사입니다.
얼마나 약한 떨림까지 구별할 수 있는지를 떨림 속도(10–300 Hz, 7개 표준 주파수)마다 측정합니다.
연구에서는 이를 시간 변조 탐지, TMTF(Temporal Modulation Transfer Function)라고 합니다.

이 TMTF 검사는 인공와우 사용자를 위한 검사입니다.
연구용 인터페이스(연구실 전용 장비)로 전극에 직접 전기 자극을 주지 않고, 평소 쓰는 음성처리기(인공와우 외부기기)를 거쳐 소리를 듣습니다.
이처럼 음성처리기를 통한 음향 자극(acoustic stimulation via the sound processor)으로 TMTF를 측정한 선행 연구(Won 등 2011 · De Ruiter 등 2015 · Park 등 2015)를 바탕으로 만들었습니다.

## 바로 해보기

**https://mi-rae-lab.github.io/ci-tmtf-test/**

별도 설치 없이 위 주소를 크롬·엣지·사파리에서 열면 바로 사용할 수 있습니다.

## 이 검사를 하면 알 수 있는 것

- **미세한 소리 떨림 감지 수준**: 느린 떨림(10 Hz)부터 빠른 떨림(300 Hz)까지 얼마나 약한 떨림을 구별할 수 있는지 그래프로 확인할 수 있습니다.
- **말소리·음악의 시간 변화 참고**: 말소리의 음절·자음·억양과 음악의 박자·음높이·음색은 모두 소리의 빠른 크기 변화(시간 변조)에 실려 전달됩니다.
- **양쪽 귀 및 설정 전후 비교**: 왼쪽·오른쪽 귀를 따로 해보거나, 음성처리기 설정·프로그램을 바꾸기 전과 후를 같은 조건으로 비교해 볼 수 있습니다.
- **상담용 보고서 저장**: 검사가 끝나면 **전문가용 보고서(`.html`)**로 저장해 청능사나 인공와우 엔지니어와 상담할 때 참고 자료로 활용할 수 있습니다.

### TMTF로 알 수 있는 청각 과학 (말소리 · 음악 · 일상 소리)

TMTF(시간 변조 전달 함수)는 청각계가 **소리의 빠른 크기 변화(시간 포락선)**를 얼마나 세밀하게 따라가는지를 나타내는 대표적인 음향심리학 지표입니다. 의학적 진단이 아닌 일반적인 청각 과학 원리로 보면, 측정하는 떨림 속도 영역마다 일상 소리에서 대응하는 정보는 다음과 같습니다.

| 떨림 속도 영역 | 말소리에서 관여하는 시간 단서 | 음악 · 일상 소리에서 관여하는 시간 단서 |
|---|---|---|
| **느린 떨림 (약 10 Hz)** | 음절·단어의 강약, 말의 리듬과 문장 흐름 (대화 포락선은 주로 2–20 Hz) | 박자·리듬의 강약, 비브라토(5–8 Hz), 트레몰로 |
| **중간 떨림 (약 50–100 Hz)** | 파열음·마찰음 등 자음의 짧은 세기 변화, 성인 남성 목소리의 주기적 진동 단서 | 타악기의 빠른 어택(attack), 저음 악기의 진동감, 화음의 맥놀이·거칠기(roughness) |
| **빠른 떨림 (약 150–300 Hz)** | 여성·어린이 목소리의 기본 주파수(피치), 억양·성조·화자 구별에 쓰이는 시간 단서 | 멜로디의 시간적 음높이(피치) 변화, 악기 고유의 미세한 음색(timbre) 질감 |

- **전체 곡선의 모양 (저역통과 특성):** 사람의 청각은 일반적으로 느린 떨림에 민감하고 빨라질수록 감지하기 어려워지는 저역통과(low-pass) 형태를 보입니다(Viemeister, 1979).
- **집단 연구에서 보고된 경향:** 선행 인공와우 청각 연구(Won 등 2011; Park 등 2015; De Ruiter 등 2015)에서는 집단 수준에서 TMTF 민감도가 말소리(자음·단어) 인지도나 음악·피치 지각 지표와 통계적 상관을 보이는 경향이 보고되어 있습니다.
- *참고: 위 내용은 청각학·음향심리학의 일반적인 과학적 사실이며, 개인의 청력·말소리 이해도·음악 능력을 단정하거나 의학적으로 진단하는 기준이 아닙니다.*

## 준비할 것

- 조용한 장소
- 약 25분 (중간에 저장하고 나중에 이어서 할 수 있습니다)
- 평소 사용하는 음성처리기 프로그램과 볼륨
- 컴퓨터 사용을 권장합니다 (휴대폰·태블릿도 가능)
  - 아이폰은 측면 무음 스위치를 해제해야 소리가 납니다.

## 진행 순서

1. **시작하기**를 누르고 검사할 귀와 소리 듣는 방법을 선택합니다.
   - 한쪽 귀만 검사할 때는 반대쪽 음성처리기(인공와우 외부기기)나 보청기를 잠시 빼 주세요.
2. **소리 재생**을 누르고 기기 볼륨을 편안하게 잘 들리는 크기로 맞춥니다.
   - 처음 재생할 때는 기기 볼륨을 절반 이하로 낮춘 상태에서 시작해 주세요. 소리는 1.5초에 걸쳐 서서히 커집니다.
   - 소리 앞부분이 잘리는 것을 막기 위해 소리가 재생될 때 거의 들리지 않는 아주 낮은 유지 신호가 자동으로 켜집니다(원하면 끌 수 있습니다).
   - 볼륨을 맞춘 뒤에는 검사가 끝날 때까지 바꾸지 말아 주세요.
3. **짧은 소리 점검**을 2번 진행합니다(각 3초 대기 후 짧은 소리 4개). 앞부분이 잘리는지 확인하며, 원하면 건너뛸 수 있습니다.
4. **연습**을 3번 진행합니다. 연습 결과는 최종 기록에 포함되지 않습니다.
5. **본 검사**를 진행합니다. 소리가 날 때 1 · 2 · 3번 칸에 차례로 불이 켜집니다.
   - 떨리는 소리의 번호를 선택해 주세요. 키보드 1 · 2 · 3도 사용할 수 있습니다.
   - 떨림이 아주 조금이라도 느껴지면 그 번호를 선택해 주세요. 세 소리가 완전히 똑같이 들릴 때만 **모르겠음**(키보드 0)을 눌러 주세요.
   - 소리가 너무 크거나 불편하면 **소리 끄기** 단추(또는 키보드 `Esc`)를 눌러 즉시 멈춘 뒤 볼륨을 조정하고 이어갈 수 있습니다.
   - 집중하느라 머리가 아프거나 피곤하면 검사 도중 **잠깐 쉬기**를 눌러 진행 상태를 유지한 채 숨을 돌린 뒤 **이어서 듣기**로 바로 계속할 수 있습니다.
   - 더 길게 쉬고 싶을 때는 쉬는 화면에서 **저장하고 나중에 이어하기**를 눌러 지금 상태를 브라우저에 저장해 두고, 나중에(내일도) 첫 화면의 **이어서 하기**로 같은 귀와 비슷한 볼륨으로 이어 진행할 수 있습니다.
   - 검사 중 앱이나 창이 갑자기 닫히면 같은 기기의 같은 브라우저에서 다시 열고 **검사 복구**를 누르세요. 저장된 완료 구간은 그대로 두고, 중단된 구간만 처음부터 다시 검사합니다. 다른 탭에서 검사 중이면 그 탭으로 돌아가세요. 브라우저에 기록이 남아 있어야 복구할 수 있습니다.
   - 처음에는 쉽지만, 맞힐수록 떨림이 미세해져 점점 어려워집니다.
6. 검사가 끝나면 **결과 파일 저장**을 누르고, 화면을 닫기 전에 다운로드한 파일(.json)이 있는지 확인해 주세요. **파일 공유하기**가 보이면 이 단추로 파일을 저장하거나 청능사나 연구자에게 전달할 수도 있습니다.
   - 청능사나 인공와우 엔지니어와 상담할 때는 **전문가용 보고서 저장**(`.html`, 브라우저에서 열어 인쇄·PDF 저장 가능, 참고용)을 함께 활용하실 수 있습니다.
   - 시간이 되시면 **한 번 더 하기**를 진행해 주세요. 두 번 측정하면 결과가 더 정확해집니다.

## 면책 조항 및 법적 고지 (Medical Device Disclaimer)

> **본 도구는 연구 및 교육 목적으로 제작되었으며, 공식적인 의학적 진단 기기를 대체하지 않습니다.**  
> **For research and educational purposes only. This software is not a medical device and does not replace official medical diagnostic instruments or professional clinical care.**

- **비의료기기 고지:** 본 도구는 대한민국 「의료기기법」·「디지털의료제품법」 및 해외(미국 FDA·EU MDR 등)에 따른 인허가·인증을 받은 의료기기(디지털의료기기소프트웨어, SaMD)가 아니며, 질병의 진단·치료·경감·처치·예방·모니터링 또는 인공와우 맵(MAP) 직접 설정·변경 용도로 제작·제공되지 않습니다.
- **음압 미보정 및 청력 보호:** 범용 컴퓨터·스마트폰과 브라우저에서 실행되므로 음압(dB SPL)이 교정되어 있지 않습니다. 반드시 편안한 볼륨으로 사용하시고, 과도한 음량으로 인한 청각 불편·손상에 유의해 주세요.
- **연구·임상 활용 시 법령 준수:** 면책 문구만으로 실제 임상 진료·진단 목적 사용에 대한 법적 규제가 면제되지는 않습니다. 사람을 대상으로 한 학술 연구에 활용할 때는 기관생명윤리위원회(IRB) 심의·참가자 동의 등 관련 법령(「생명윤리 및 안전에 관한 법률」 등)을 준수해야 하며, 임상시험에 해당하는 경우 관계 당국(식약처 등)의 사전 승인 여부를 별도로 확인해야 합니다.
- **무보증 및 책임 제한:** 본 소프트웨어는 MIT 라이선스에 따라 “있는 그대로(AS IS)” 어떠한 명시적·묵시적 보증 없이 제공됩니다. 결과 해석·의료적 판단·음성처리기 설정 변경은 반드시 자격 있는 의사·청능사와 상의해 주세요.

## 꼭 알아두세요

- **의학적 진단 도구가 아닙니다.** 음성처리기 설정(맵) 변경은 반드시 청능사와 상의해 주세요.
- 결과는 **청취자, 음성처리기, 소리 전달 경로가 모두 합쳐진 값**입니다.
  - 음성처리기 프로그램, 볼륨, 연결 방법이 바뀌면 결과도 달라질 수 있습니다.
  - 따라서 다른 사람의 수치와 직접 비교하기는 어렵습니다.
- 블루투스 연결은 소리 앞부분이 끊길 수 있습니다.

## 청력 보호 · 안전장치

ISO 14971 위험관리 관점(설계상 안전 → 방호 수단 → 안전 정보)을 참고해, 문헌 기반 자극 수식을 해치지 않는 범위에서 다중 청력 안전장치를 적용했습니다.

- **충분한 디지털 헤드룸과 `-1 dBFS` 출력 리미터:** 모든 자극은 `-26 dBFS`(`TARGET_RMS = 0.05`)로 생성되며, 출력 직전 `DynamicsCompressorNode`(`-1 dBFS` 브릭월 리미터)와 비정상 표본(`NaN`·`Infinity`·`> 0.99`) 차단 가드를 거쳐 돌발 피크 출력을 제한합니다(정상 자극에는 무손실 통과).
- **소리 크기 맞추기 1.5초 점진적 페이드인(Soft-Start):** 기기 볼륨이 실수로 높게 설정된 상태의 급작스런 놀람을 줄이기 위해 볼륨 맞춤 잡음은 1.5초에 걸쳐 서서히 커집니다(본 검사 시행은 문헌 절차 그대로 10 ms 직선 경사 유지).
- **1탭 즉시 `소리 끄기` 및 `Esc` 긴급 정지:** 검사·소리 점검·볼륨 맞추기 화면에서 확인 창 없이 즉시 오디오를 차단할 수 있습니다. 본 검사에서 음소거하면 18 Hz 유지 신호까지 함께 멈추며, 볼륨을 낮춘 뒤 **소리 다시 재생**을 누르면 진행 기록을 잃지 않고 원래 설정으로 복원한 뒤 3초 안정 대기를 거쳐 이어갈 수 있습니다.
- **사전 안내 및 높은 볼륨 경고:** 소리 크기 맞추기 상단에 청력 보호 안내를 표시하며, 기기 볼륨 수치에 `80%` 이상이 입력되면 즉시 경고를 띄웁니다.
- *참고: 위 소프트웨어 안전장치는 범용 기기의 물리적 음압(dB SPL) 교정이나 의료기기 규격 인증을 대체하지 않습니다.*

## 개인정보 · 보안

- **브라우저 내부 처리 원칙 (GitHub Pages 공개 페이지 포함):** 본 앱은 별도 백엔드 서버·데이터베이스·쿠키·분석 도구(Google Analytics 등)·외부 CDN/폰트/스크립트를 사용하지 않습니다. 최초 정적 파일 6개 및 `검증_통과.json` 읽기(`GET`, `credentials: 'omit'`, `no-referrer`) 외에는 별도의 네트워크 전송을 하지 않으며, 소리 생성·검사 진행·그래프·보고서·결과 파일 열기가 **브라우저 내부에서만** 작동하도록 설계했습니다.
- **엄격한 CSP 및 HTTPS:** `default-src 'none'`, `connect-src 'self'`, `font-src 'none'`, `media-src 'none'`, `frame-src 'none'`, `worker-src 'none'`, `form-action 'none'`, `object-src 'none'`, `no-referrer` 정책과 원격 HTTP → HTTPS 자동 전환을 적용했습니다.
- **입력 정보 보호:** 이름·연락처를 묻지 않으며, 입력 칸에 `spellcheck="false"`를 적용해 클라우드 맞춤법 검사로의 텍스트 유출을 줄입니다. 메모 칸에 전화번호·이메일·주민등록번호 패턴이 입력되면 브라우저 내부에서 즉시 경고를 표시합니다.
- **로컬 저장 및 즉시 삭제:** 결과는 **이 기기의 브라우저(`localStorage`)에만** 저장되며, 참가자가 직접 저장이나 공유를 선택할 때만 파일로 내보냅니다. 공용 기기를 사용한 뒤에는 첫 화면의 **‘이 기기 기록 지우기’**로 저장된 기록을 즉시 완전 삭제할 수 있습니다.
- **서버 로그에 남지 않는 해시 링크(`#id=`):** 링크로 참가 번호를 전달할 때 `?id=` 대신 **`#id=P02`**(URL 해시)를 사용하면 HTTP 요청에 번호가 실리지 않아 GitHub Pages 정적 서버 로그에 남지 않습니다.
- **자동화된 보안 점검:** GitHub Actions(`Security & Verification Checks`), CodeQL 정적 보안 분석(현재 열린 경고 0건, 난수 거부 표집 적용), Secret scanning, Dependabot을 통해 변경마다 보안·개인정보 규칙을 자동 점검합니다.
- **지속적인 보안 점검 및 업데이트:** 외부 전송 차단과 브라우저 내부 처리를 원칙으로 엄격하게 만들었으나, 모든 환경에서 보안이 완벽하다고 보장할 수는 없습니다. 앞으로도 잠재적 취약점을 꾸준히 점검하고 보안 업데이트를 지속적으로 반영하겠습니다.
- 결과 파일에는 귀, 듣는 방법, 시행마다의 답과 반응 시간, 브라우저와 화면 정보가 들어 있습니다(나이 등 선택 항목은 고른 것만 포함).

---

## 검사를 보내는 분께

- **링크로 번호 붙이기 (`#` 해시 권장 — 서버 미전송):** 주소 뒤에 `#id=P02`를 붙여 보내면 번호 칸이 채워지며, `#` 뒤 내용은 서버로 전송되지 않습니다(기존 `?id=P02`도 하위 호환).
  - 예: `https://mi-rae-lab.github.io/ci-tmtf-test/#id=P02`
- **떨림 속도 바꾸기:** `#hz=10,50,100`처럼 적으면 그 값들로 검사합니다.
  - 기본값은 Won 등(2011) 표준 7개 주파수인 **10 · 50 · 75 · 100 · 150 · 200 · 300 Hz**(무작위 순서 제시)입니다. (참고: 원논문 실험실에서는 광대역 잡음을 65 dBA로 보정 출력했으나, 웹 환경은 음압 미보정이므로 편안한 볼륨으로 맞춥니다.)
  - 고를 수 있는 값은 5–300 Hz의 5 Hz 간격과 2 · 4 · 8 · 16 · 32 · 64 · 128 · 256 · 512 Hz입니다.
  - 하나라도 틀린 값이 있으면 기본값으로 합니다. 최대 12개입니다.
  - 둘 다 쓰려면 `#id=P02&hz=10,50,100`처럼 `&`로 잇습니다.
- **영어 화면 링크:** 주소 뒤에 `#lang=en`을 붙이거나 화면 오른쪽 위의 `EN` / `KO` 단추로 전환할 수 있습니다.
  - 예: `https://mi-rae-lab.github.io/ci-tmtf-test/#id=P02&lang=en`
- **결과 파일 열기:** 첫 화면 맨 아래 **결과 파일 열기 (청능사·연구자용)**에서 파일을 고르면 다음을 봅니다(`formatVersion: 1`과 `2` 모두 지원).
  - 표와 그림, 측정마다의 계단 그림, 유지 신호 방식 및 짧은 소리 점검(온셋) 결과
  - 같은 참가 번호 회기가 둘 이상이면 표와 겹친 그래프로 자동 비교 (단, 유지 신호 방식이 다른 회기는 합치지 않고 분리)
  - 계단 다시 돌리기, 구간 세기, 정답 자리별 맞힘(모르겠음 제외) 점검
  - 전문가용 보고서(`.html`), 측정 CSV, 시행 CSV로 저장할 수도 있습니다.
  - 같은 검사의 파일을 여럿 열면(중간 백업 · 완료본) 더 진행된 파일을 쓰고, 어느 파일을 쓰는지 알려 줍니다.
  - 파일은 그 화면 안에서만 읽습니다.
- **결과 파일 따로 점검하기:** 앱 코드를 쓰지 않고 따로 짠 파이썬으로 계단과 소리를 다시 만들어 봅니다(numpy 필요).

  ```
  python -I -X utf8 tools/verify_result.py 받은파일.json
  ```
  마지막 줄의 판정은 통과 · 실패 · 검증할 수 없음(소리 기록이 없어 다시 만들지 못한 시행이 있음) 가운데 하나입니다.
- **연구에 쓰려면** 기관 생명윤리위원회(IRB) 심의와 참가자 동의가 먼저 필요합니다.

## 검사 방법 (요약)

자세한 내용은 [방법.md](방법.md)에 있습니다.

| | |
|---|---|
| 과제 | 3구간 중 다른 하나 고르기 (0.5초 소리 × 3, 사이 0.5초) |
| 소리 | 광대역 가우스 잡음, 정현 진폭 변조. 변조 시작 위상은 구간마다 무작위. 세 소리의 평균 세기(RMS)는 정확히 같게 맞춤 |
| 켜짐·꺼짐 | 10 ms 직선 경사, 첫 소리 앞 무음 0.25초 |
| 계단 | 2-down 1-up(70.7% 지점). 변조 100%(0 dB)에서 시작해 반전 4번까지 4 dB, 그 뒤 2 dB. 반전 14번 중 마지막 10번 평균 |
| 끝 규칙 | 0 dB에서 4번 틀리면 ‘재지 못함’으로 멈춤 (앱 자체 안전 규칙 · 평균 제외) |
| 반복 | 한 바퀴(주파수마다 1번), 원하면 한 바퀴 더. 두 값이 3 dB 넘게 다르면 그것만 한 번 더 (Won 등 2011 · Park 등 2015) |
| 피드백 | 답할 때마다 맞음 · 틀림을 보여 줌 |

## 검증

자극과 계단 코드(`js/stim.js` · `js/track.js` · `js/protocols.js`)는 다음 세 가지로 확인했습니다. 화면 흐름은 가짜 화면으로 처음부터 끝까지 돌려 봤습니다.

- 따로 짠 파이썬과 대조 (`tools/cross_check.py`, `tools/verify_result.py`, 검산기 점검 `tools/verify_result_check.py`)
- **Lean 4 + Mathlib4 형식 증명** (`tools/lean/TMTF/*.lean`, 공리 감사 `MyAudit.lean`)
- JS ↔ Lean 줄 단위 대조 (`tools/lean/cross_check.js`, `CrossCheck.lean`)

### Lean 4 · Mathlib4 버전 및 전수 검산 결과

- **Lean 4**: `leanprover/lean4:v4.36.0` ([`tools/lean/lean-toolchain`](tools/lean/lean-toolchain))
- **Mathlib4**: `leanprover-community/mathlib4` 태그 **`v4.36.0`** (커밋 `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, [`tools/lean/lakefile.toml`](tools/lean/lakefile.toml) · [`tools/lean/lake-manifest.json`](tools/lean/lake-manifest.json))
- **Lean·Mathlib 4.37.1 호환성 검토** — 별도 복사본에서 기존 증명이 오류 없이 빌드됐습니다. 정리 이름 변경에 따른 경고 2건을 해소한 뒤 6단계 전수 검산을 모두 통과했습니다.
- **형식 증명 범위**: core 유리수·정수·32비트 모형 10개 모듈 + Mathlib4 실수(`ℝ`)·복소수(`ℂ`) 해석 모듈([`tools/lean/TMTF/RealAnalytic.lean`](tools/lean/TMTF/RealAnalytic.lean), 공개 정리 43개: 실수 RMS 정규화, `10^(D/20)`·`Real.sin` 과변조 방지, 임의 `K ≥ 3`·무작위 위상 `φ` 의 SAM 세기 `1 + m²/2` 및 Viemeister `1/√(1 + m²/2)` 보정, `cos²` 경사, 버터워스 실수 이득, Box–Muller, 켤레 대칭 IDFT 순수 실수 출력 및 Parseval 항등식, Levitt `1/√2`, `measureDepth` 정확 복원)
- **최근 6단계 전수 검산 결과 (`2026-12-17`, 앱 `1.2.23`, `build f410541714d0`, 총 100.3 s — 전체 통과)**:

| 단계 | 항목 | 결과 | 소요 | 핵심 수치 |
|---:|---|---|---:|---|
| 1 | 자극 · 계단 JS = 파이썬 | 통과 | 6.6 s | 자극 750개(RMS 최대 차 `2.44e-11` dB) · 난수 0 씨앗 48개 · 계단 210개 일치 |
| 2 | 화면 코드 점검 (`app_check.js`) | 통과 | 56.4 s | 161 / 161 통과 (7개 주파수 · 중간 저장/이어하기 · 강제 종료 복구 · 탭 간 동기화 · CSP/XSS · 다국어 · 터치 · 청력 안전) |
| 3 | 결과 파일 독립 재현 (`verify_result.py` · `verify_result_check.py`) | 통과 | 24.3 s | 측정 15/15 · 시행 583개 / 구간 1,749개 일치 · 검산기 자체 점검 23/23 통과 |
| 4 | Lean 4 + Mathlib4 처음부터 재빌드 | 통과 | 5.5 s | `4198 jobs` 완료 · `warning` · `error` · `sorry` 0건 |
| 5 | Lean 공리 감사 (`MyAudit.lean`) | 통과 | 3.3 s | `consts=455` · `theorems=333` · `axiomDecls=0` · `UNION {Classical.choice, Quot.sound, propext}` · **`NONSTANDARD 0`** |
| 6 | JS ↔ Lean 줄 단위 대조 | 통과 | 4.1 s | `RNG 307/307` · `RAMP 120/120` · `GAIN 140/140` · `TRACK 360/360` · `PV 131/131` 전 항목 일치 |

- 상세 검증 보고서 및 전체 정리 목록: [tools/lean/검증_결과.md](tools/lean/검증_결과.md) · 원본 통과 기록: [검증_통과.json](검증_통과.json)

### 부동소수점 정밀도 및 검증 경계

- **형식 증명과 부동소수점의 경계:** Lean 4 + Mathlib4는 수학적 모형(`ℚ`·`ℤ`·`UInt32` 및 `ℝ`·`ℂ`)의 성질을 형식 증명하며, **IEEE-754 `Float32`/`Float64` 반올림 오차 자체를 Lean 커널로 형식 증명하지는 않습니다.** 대신 실제 JS 부동소수점 실행 결과는 1·3·6단계 수치 대조로 IEEE-754 정밀도 한계까지 엄격히 검증합니다.
- **내부 연산 정밀도:** `js/stim.js`의 FFT·스펙트럼·계단·확률 계산은 `Float64`(64비트 배정밀도)로 수행하며, Web Audio API 출력 버퍼만 표준 규격에 따라 `Float32`(32비트 단정밀도)로 변환합니다.
- **실측 부동소수점 오차 (전수 검산 실측치):**
  - **JS ↔ 독립 Python/NumPy 대조 (자극 750개 · 난수 0 씨앗 48개 · 계단 210개):** `Float32` 표본 최대 차 **`0.00`**(완전 일치), 봉우리 최대 차 **`3.55 × 10⁻¹⁵ dB`**(`Float64` 머신 엡실론 수준), RMS 최대 차 **`2.44 × 10⁻¹¹ dB`**, 표본 합 최대 차 **`1.49 × 10⁻⁸`**, 위상 오차 `< 10⁻¹² rad`, 계단 역치·반전·우연 판정 완전 일치(`p` 상대 차 `≤ 10⁻¹²`).
  - **JS 부동소수점 ↔ Lean 4 정확한 유리수/32비트 대조:** 이항 꼬리 확률 `PV`(131/131) 최대 상대 차 **`8.55 × 10⁻¹⁶`**(허용 `10⁻⁹`, `Float64` 한계 수준), `Float32` 출력 DFT 대역 이득 `GAIN`(140/140) 최대 상대 차 **`8.42 × 10⁻⁷`**(허용 `2 × 10⁻⁵`, `Float32` 24비트 가수 한계 수준), 난수 `RNG`·경사 `RAMP`·계단 `TRACK`은 정수/비트 단위 오차 0 완전 일치.
  - **결과 JSON 독립 재합성 (`verify_result.py`, 1,749개 구간):** JSON 저장 시 소수 반올림 자릿수(`RMS 0.001 dB` · `봉우리 0.01 dB`) 한계 안에서 전 구간 일치(실측 최대 차 RMS `0.00040 dB`, 봉우리 `0.0050 dB`).

```
tools\전수검산.bat        (또는 python -I -X utf8 tools/run_checks.py)
```

- 필요: Python 3 + numpy, [deno](https://deno.com), Lean 4(elan, 최초 클론 시 `tools/lean` 에서 `lake exe cache get`)
- 6단계가 모두 통과하면 `검증_통과.json`에 기록이 남습니다.
- 검사 화면은 회기를 시작할 때 자기 파일의 해시를 이 기록과 맞대어 회기에 적습니다.
- 새 판이 나왔을 때만 새로 고침을 안내합니다. 해시만 다르면 막지 않고 기록에 남깁니다.

| 파일 · 폴더 | 내용 |
|---|---|
| `index.html` · `style.css` · `js/app.js` | 참가자 화면, 기록, 검사 흐름, 결과, 받은 결과 보기 |
| `js/protocols.js` · `js/stim.js` · `js/track.js` | 절차, 자극(씨앗으로 되풀이되는 잡음), 적응 계단 |
| `tools/` | 전수 검산 (`run_checks.py`, `cross_check.*`, `tmtf_ref.py`, `app_check*.js`, `verify_result.py`, `verify_result_check.py`, `lean/`) |
| `.github/` | GitHub Actions 자동 검산·보안 CI (`workflows/ci-checks.yml`) 및 Dependabot 설정 (`dependabot.yml`) |
| `방법.md` · `방법.en.md` · `검증_통과.json` · `SECURITY.md` · `AGENTS.md` | 문헌 대조 상세 방법(한·영), 6단계 전수 검산 통과 기록, 보안 정책, 저장소 유지·검산 규칙 |

## 웹 표준

별도 빌드 도구나 외부 프레임워크 없이 웹 표준을 준수해 제작했습니다.

- **시맨틱 HTML5 · 표준 CSS3:** `<header>`, `<main>`, `<section>`, `<footer>`, `<details>` 등 의미 있는 마크업과 반응형 레이아웃, 시스템 다크 모드(`prefers-color-scheme`), 동작 줄이기(`prefers-reduced-motion`)를 지원합니다.
- **표준 Web API:** 별도 플러그인이나 외부 스크립트 없이 브라우저 내장 표준 API(Web Audio API, Web Crypto API, Web Storage, Screen Wake Lock, Content Security Policy)만으로 동작합니다.
- **웹 접근성(WAI-ARIA) 및 터치 사용성:** 키보드 조작, 포커스 표시, `role`·`aria-label`·`aria-live`·`aria-pressed`·`aria-current` 속성을 적용하고 색상만으로 정보를 전달하지 않습니다. 터치 기기에서는 빠른 연타 시 의도치 않은 두 번 터치 확대를 방지(`touch-action: manipulation` 및 비활성 영역 가드)하면서도 두 손가락 핀치 확대(WCAG 접근성)는 유지합니다.

## 관련 도구

인공와우 사용자의 시간 변조 탐지를 재는 다른 공개 도구도 있습니다. 연구 목적에 따라 아래 도구가 더 맞을 수 있습니다.

- **EasyMDT** (Landsberger & Stupak, 2022): 광대역 잡음의 변조 탐지 역치를 표준화된 절차로 재서, 연구실 사이 결과를 바로 견줄 수 있게 만든 소프트웨어입니다. https://doi.org/10.1097/AUD.0000000000001107
- **PART** (Lelo de Larrea-Mancera 등, 2020): 시간 포락선 진폭 변조 검사를 포함한 여러 청각 검사를 태블릿·휴대폰·컴퓨터에서 하는 무료 앱입니다. https://doi.org/10.1121/10.0002108
- **AUDITO** (Goehring & Carlyon, 2026): 인공와우 연구를 위한 웹 기반 듣기 검사 시스템으로, 원격 검사로 검증되었습니다. https://doi.org/10.1177/23312165261416179

이 저장소는 링크 하나로 설치·서버 없이 음성처리기를 거친 TMTF(7개 주파수)를 재고, 소스 전체와 검증 기록(파이썬 대조 · Lean 4)을 공개한다는 점이 다릅니다.

## 인용하기

연구에 쓰셨다면 저장소 오른쪽의 **Cite this repository** 단추나 [CITATION.cff](CITATION.cff)의 정보로 인용해 주세요.

> mi-rae-lab. (2026). *TMTF Test for Cochlear Implant Users: a browser-based Temporal Modulation Transfer Function test* (Version 1.2.23) [Computer software]. https://github.com/mi-rae-lab/ci-tmtf-test

## 참고 문헌

자극·계단 절차의 원문 대조와 차이점은 [방법.md](방법.md)에 정리되어 있습니다.

1. Levitt, H. (1971). Transformed up-down methods in psychoacoustics. *The Journal of the Acoustical Society of America*, 49(2B), 467–477. https://doi.org/10.1121/1.1912375
2. Viemeister, N. F. (1979). Temporal modulation transfer functions based upon modulation thresholds. *The Journal of the Acoustical Society of America*, 66(5), 1364–1380. https://doi.org/10.1121/1.383531
3. Won, J. H., Drennan, W. R., Nie, K., Jameyson, E. M., & Rubinstein, J. T. (2011). Acoustic temporal modulation detection and speech perception in cochlear implant listeners. *The Journal of the Acoustical Society of America*, 130(1), 376–388. https://doi.org/10.1121/1.3592521
4. Shen, Y., & Richards, V. M. (2013). Temporal modulation transfer function for efficient assessment of auditory temporal resolution. *The Journal of the Acoustical Society of America*, 133(2), 1031–1042. https://doi.org/10.1121/1.4773271
5. Park, M.-H., Won, J. H., Horn, D. L., & Rubinstein, J. T. (2015). Acoustic temporal modulation detection in normal-hearing and cochlear implanted listeners: Effects of hearing mechanism and development. *Journal of the Association for Research in Otolaryngology*, 16(3), 389–399. https://doi.org/10.1007/s10162-014-0499-z
6. De Ruiter, A. M., Debruyne, J. A., Chenault, M. N., Francart, T., & Brokx, J. P. L. (2015). Amplitude modulation detection and speech recognition in late-implanted prelingually and postlingually deafened cochlear implant users. *Ear and Hearing*, 36(5), 557–566. https://doi.org/10.1097/AUD.0000000000000162
7. Goehring, T., & Carlyon, R. P. (2026). A web-based listening test system for cochlear implant research and its validation for remote testing. *Trends in Hearing*, 30, 23312165261416179. https://doi.org/10.1177/23312165261416179

## 만든 사람 · 이해관계

저는 인공와우 사용자입니다. 제가 듣는 소리를 객관적으로 알고 싶어서 이 검사를 만들었습니다.

이 도구와 관련된 이해관계는 없습니다. 연구비 지원을 받지 않았고, 인공와우 제조사나 다른 회사와 관계가 없으며, 상업적 목적도 없습니다.

## 제작

이 도구는 Claude Opus 5.5, Fable 5.2, Gemini 4 Neon, GPT Astra 6.2의 도움으로 제작되었습니다.

## 라이선스

MIT — [LICENSE](LICENSE)
