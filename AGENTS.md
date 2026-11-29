# AGENTS.md — 이 저장소를 고치는 AI 에이전트에게 (Antigravity · Gemini 등)

이 파일에는 이 저장소를 고치는 AI 에이전트가 지킬 규칙과 작업 순서가 있습니다.
- 사람용 안내: [README.md](README.md)
- 검사 방법과 근거: [방법.md](방법.md)

**일을 시작하기 전에 이 파일을 끝까지 읽어 주세요.**

## 1. 이 앱

- 인공와우 사용자(40대 이상 포함)가 링크 하나로 혼자 하는 ‘TMTF 검사’(시간 변조 탐지)입니다.
- 설치 없는 **정적 웹앱**으로, GitHub Pages로 배포합니다. 서버는 없습니다.
- 기록은 참가자 브라우저(localStorage `ciTmtf.v1`)에만 남습니다. 참가자가 ‘결과 파일 저장’을 눌러 JSON 파일을 직접 보냅니다.
- 빌드 도구 · 프레임워크(React 등) · npm 의존성을 들이지 마세요. 지금 파일 그대로 배포됩니다.

## 2. 바꾸지 말 것 (바꿔야 한다면 먼저 사용자에게 물을 것)

1. **절차**
   - 3구간, 광대역 잡음, 0.5 s, 쉼 0.5 s
   - 무작위 변조 위상, 10 ms 직선 경사, 흔들기 없음, 첫 소리 앞 무음 0.25 s
   - 계단: Won 규칙. 0 dB에서 시작해 반전 4번까지 4 dB, 그 뒤 2 dB. 반전 14번 중 마지막 10번 평균
   - 0 dB에서 4번 틀리면 멈춤. 맞음 · 틀림을 바로 보여 줌
   - 코드 위치: `js/app.js`의 `COND` · `PR` · `PROC_KEY`
2. **자극 · 계단 코드** `js/stim.js` · `js/track.js` · `js/protocols.js`
   - Lean 4와, 따로 짠 파이썬(`tools/tmtf_ref.py`)으로 대조해 검증한 코드입니다. 되도록 건드리지 마세요.
   - 바꾼다면 `tools/tmtf_ref.py` · `tools/lean/`도 같이 맞추고 전수 검산을 통과시키세요.
3. **‘모르겠음’**
   - 세 자리 가운데 무작위 하나를 고른 것으로 칩니다(치우침 없는 찍기).
   - 없애거나 “누르지 말라”는 문구를 넣지 마세요. 정말 모를 때만 누르게 한 데이터 오염 방지 규칙입니다.
4. **개인정보**
   - 이름 · 연락처를 묻지 않습니다.
   - 저장소 주인이나 참가자의 개인정보, 측정 기록, 장치 정보, 컴퓨터 경로(`C:\Users\…`)를 파일 · 커밋 · 문서에 넣지 마세요.
   - 커밋 작성자는 지금 git 설정(noreply 주소) 그대로 둡니다.
   - 예외: README · README.en의 ‘만든 사람 · 이해관계’ 단락은 저장소 주인이 직접 밝힌 내용이므로 지우거나 바꾸지 마세요.
5. **밖으로 보내는 기능 금지**
   - 분석 도구, 서버 전송, 외부 스크립트(CDN), 쿠키를 넣지 마세요.
   - README의 개인정보 약속과 build 해시 무결성 때문입니다.
6. **기록은 지우지 않기**
   - 버린 측정, 멈춤 창 문구와 답, 화면 가려짐, 받지 않은 키, 출력 끊김까지 남깁니다.
   - 고르지 않은 칸은 `null`입니다. 기본값을 답으로 치지 않습니다.
7. **결과 표시**
   - ‘재지 못함’은 숫자가 아닙니다. 0 dB로 평균 내지 마세요.
   - 한 번만 잰 값은 참고 값입니다.
   - 문헌 수치와 견주어 순위를 매기지 마세요.
   - “진단이 아님” 문구를 유지하세요.

## 3. 참가자 화면의 글

- 짧고 쉬운 문장, 큰 글씨, 큰 단추로 씁니다.
- 참가자 화면에는 전문 용어를 쓰지 않습니다. 예: 역치, 계단, 반전, 채점, 기준, 흔들기, dB.
  - 연구자용 ‘받은 결과 보기’에는 써도 됩니다.
- 색만으로 뜻을 전하지 말고 글자도 함께 씁니다.
- 휴대폰(가로 375 px)에서 가로로 넘치지 않게 합니다. 어두운 화면도 확인하세요.

## 4. 고친 뒤 꼭 할 일

1. **판 번호를 올립니다.**
   - `js/app.js`의 `APP_VERSION`과 `index.html`의 `?v=` 다섯 곳을 같은 번호로 올립니다.
   - 안 맞으면 화면 점검이 실패합니다. 판 번호가 바뀌어야 이미 열린 화면에 새로 고침 안내가 나갑니다.
   - `CITATION.cff`의 `version` · `date-released`와 README · README.en의 ‘인용하기’ 판 번호도 같은 번호로 맞춥니다.
2. **전수 검산을 돌립니다:** `tools\전수검산.bat` (= `python -I -X utf8 tools/run_checks.py`). 6단계가 모두 통과해야 합니다.
   1. 자극 · 계단 JS = 파이썬
   2. 화면 흐름 점검: `tools/app_check.js` + `tools/app_check_scope.js`
   3. 결과 파일 다시 만들기: `tools/verify_result.py` (+ 검산기 자체 점검 `tools/verify_result_check.py`)
   4. Lean 4 빌드
   5. 공리 감사
   6. JS ↔ Lean 대조

   필요한 것: Python 3 + numpy, deno, Lean 4(elan, `%USERPROFILE%\.elan`, 버전은 `tools/lean/lean-toolchain`)
3. **새 기능에는 시험을 더합니다.** 위치는 `tools/app_check_scope.js`입니다. 가짜 화면, 빠른 시계, 듣는 사람 모형을 씁니다.
4. **통과 기록을 함께 커밋합니다.** 통과하면 `검증_통과.json`이 갱신됩니다. 화면은 이 기록으로 ‘검산 통과 코드’를 판단합니다.
5. **줄바꿈을 바꾸지 마세요.**
   - `.gitattributes`가 `* -text`입니다. 파일 바이트가 그대로 배포되어야 해시가 맞습니다.
   - `js/stim.js` · `js/track.js` · `tools/전수검산.bat`은 CRLF, 나머지는 LF입니다.
6. **커밋 메시지는 한국어로**, 무엇을 왜 바꿨는지 씁니다.

미리 보기:
- 저장소 폴더에서 `python -m http.server 8820` → http://localhost:8820
- `file://`로 열어도 검사는 되지만, 그때는 build 확인을 하지 않습니다.

## 5. 파일

| 파일 | 내용 |
|---|---|
| `index.html` · `style.css` · `js/app.js` | 참가자 화면, 기록, 검사 흐름, 결과, 결과 파일, 받은 결과 보기 |
| `js/protocols.js` · `js/stim.js` · `js/track.js` | 절차, 자극(씨앗으로 되풀이되는 잡음 · SAM · RMS 맞춤), 적응 계단 — 검증된 코드 |
| `tools/run_checks.py` · `tools/전수검산.bat` | 전수 검산 6단계 → `검증_통과.json` |
| `tools/cross_check.*` · `tools/tmtf_ref.py` | 자극 · 계단 JS = 파이썬 대조 (따로 짠 기준 구현) |
| `tools/app_check.js` · `tools/app_check_scope.js` | 화면 흐름 점검 |
| `tools/verify_result.py` | 결과 파일만으로 계단 · 소리 다시 만들기 (받은 파일 점검에도 씀) |
| `tools/verify_result_check.py` | 위 검산기가 제대로 견주는지 — 표본화율이 바뀐 이어하기 회기 · 소리 기록을 지운 파일 · 값을 바꾼 파일로 판정을 확인 |
| `tools/lean/` | Lean 4 형식 검증 — `README.txt` |

## 6. 결과 파일 (`format: "ci-tmtf-public"`, `formatVersion: 1`)

- 형식을 바꾸면 `formatVersion`을 올리세요.
- ‘받은 결과 보기’(`js/app.js`)와 `tools/verify_result.py`는 옛 판 파일도 계속 읽어야 합니다.
- 칸을 지우지 말고, 새 칸을 더하세요.

## 7. 배포

- GitHub `mi-rae-lab/ci-tmtf-test`: **공개(Public)**이며 GitHub Pages(`main` · `/ (root)`, Enforce HTTPS 자동 강제)가 켜져 있습니다.
- 다시 공개하는 순서:
  1. Settings → General → Danger Zone → Change visibility → public
  2. Settings → Pages → Deploy from a branch → `main` · `/ (root)` → Save
  3. 1–2분 뒤 https://mi-rae-lab.github.io/ci-tmtf-test/ 가 다시 열립니다.
- 공개하기 전 점검:
  - 개인정보 검색(이름 · 메일 · 참가자 기호 · 컴퓨터 경로)
  - 전수 검산 통과
  - 배포된 파일 해시가 `검증_통과.json`과 같은지

## 8. 알려진 일 · 해 볼 만한 것

- **1.0.1:** 어떤 PC의 크롬에서는 처음 받은 `index.html`의 해시가 서버 것과 달랐습니다. 서버는 매번 같은 바이트를 줬으므로 오는 길에 바뀐 것으로 보이지만, 원인은 확인하지 못했습니다. 그래서 시작을 막지 않고 회기 `build.differ`에 기록합니다. 시작을 막는 것은 판 번호가 바뀌었을 때뿐입니다.
- **해 볼 만한 것** (사용자와 먼저 상의할 것):
  - 아이폰 사파리 실제 시험
  - 블루투스로 들을 때 앞부분 잘림 안내 다듬기
  - 화면 읽기 프로그램용 이름표
  - 받은 결과 보기에서 같은 번호의 회기 묶어 보기
  - 영어 화면
  - 전체 구간 1 Hz 간격 변조 주파수 선택 추가
