# -*- coding: utf-8 -*-
"""결과 파일만으로 다시 만들기 (Claude, 2026-11-24 — 와우TMTF tools/verify_records.py 를 참가자용 결과 파일에 맞게 옮김). 파일을 읽기만 함.
앱 코드를 쓰지 않고 따로 짠 tools/tmtf_ref.py 로:
  1 계단: 측정마다 기록된 정오만 같은 절차(회기 P)의 계단에 넣어 시행마다 깊이 · 반전 · 반전 시행 · 역치 · SD · 재지 못함 · 0 dB 시행 · 우연 판정이 기록과 같은지.
          버린 측정(회기 사건 track-abandoned 의 trialList — ‘그만’ · 화면이 닫힘)도 깊이 · 반전이 이어지는지.
  2 자극: 시행마다 구간별 소리를 씨앗 · 절차 · 변조 주파수 · 깊이 · 정답 구간 · 표본화 주파수로 다시 만들어 기록된 RMS(0.001 dB 반올림) ·
          봉우리(0.01 dB 반올림) · 위상과 같은지 — 측정 · 연습 · 버린 측정 · 가려져 버린 시행(trial-void.heard) 모두.
          표본화 주파수는 그 소리를 만든 때의 것: 시행의 sr(1.2.14부터) → 측정의 audio.sampleRate → 그 시행 전 마지막 이어하기(session-resume)의 것 →
          회기를 시작한 화면의 것 (중간 저장한 검사를 다른 표본화율의 화면에서 이어 한 경우).
          다시 만든 구간 수를 기대한 수(시행 × 구간)와 맞댐 — 씨앗 · 세기 · 봉우리 · 정답 자리 기록이 없어 다시 만들지 못한 시행이 있으면 통과가 아니라
          ‘검증할 수 없음’(1.2.14: 전에는 소리 기록이 빠진 파일이 구간 0개를 다시 만들고도 통과했음).
판정(마지막 줄): 통과(종료 코드 0) · 실패(1 — 다른 곳이 있음) · 검증할 수 없음(1 — 다른 곳은 없지만 다시 만들지 못한 시행이 있음)
사용:  python -I -X utf8 tools/verify_result.py <결과.json> [<결과.json> …] [--quick(자극 빼고)]     (numpy 필요)"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tmtf_ref import make, staircase  # noqa: E402


def finite(v):
    # bool은 Python에서 int의 하위 형이지만 검사 기록의 숫자가 아님
    return type(v) in (int, float) and math.isfinite(v)


def records(obj, key):
    rows = obj.get(key, [])
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise ValueError(f'{key} 항목은 기록의 배열이어야 함')
    return rows


def check_track(P, tr, rec, legacy=False):
    """기록된 정오로 계단을 다시 돌려 기록과 견줌 — 다른 점 목록"""
    for i, t in enumerate(tr):
        if t.get('c') not in (0, 1) or not finite(t.get('d')):
            return [f'{i + 1}번째 정오 또는 깊이 기록 오류']
        if 'a' in t and not (type(t['a']) is int and 0 <= t['a'] < P['nAFC']):
            return [f'{i + 1}번째 답 자리 기록 오류']
    s = staircase(P, [bool(t['c']) for t in tr])
    pr = []
    if 'error' in s:
        return [s['error']]
    dd = next((i for i, (t, d) in enumerate(zip(tr, s['ds'])) if abs(t['d'] - d) > 1e-9), None)
    if dd is not None:
        pr.append(f"{dd + 1}번째 깊이 기록 {tr[dd]['d']} · 다시 {s['ds'][dd]}")
    if any('a' in t and 'tg' in t and t.get('u', 0) == 0 and (t['a'] == t['tg']) != bool(t['c']) for t in tr):
        pr.append('답 · 정답 구간과 정오가 다른 시행')
    if any('a' in t and 'tg' in t and t.get('u', 0) == 1 and (t['a'] == t['tg']) != bool(t['c']) for t in tr):
        pr.append('모르겠음 시행의 무작위 자리와 정오가 다름')
    if rec is None:
        return pr
    if s['rev'] != rec.get('reversals'):
        pr.append('반전 다름')
    if 'revAt' in rec and s['revAt'] != rec['revAt']:
        pr.append('반전 시행(revAt) 다름')
    # v1에서 생략한 통계는 허용하되 값이 있는 칸은 null 여부까지 대조
    for key, ref, label in (('thr', 'thr', '역치'), ('sd', 'sd', 'SD'), ('pChance', 'p', '우연 p')):
        if legacy and key != 'thr' and key not in rec:
            continue
        val, expected = rec.get(key), s[ref]
        if expected is None:
            same = val is None
        elif key == 'pChance':
            same = finite(val) and math.isclose(val, expected, rel_tol=1e-9)
        else:
            same = finite(val) and abs(val - expected) <= 1e-9
        if not same or (not legacy and key not in rec):
            pr.append(f"{label} 다시 {expected} · 기록 {rec.get(key, '누락')}")
    for key, label in (('ceiling', '재지 못함'), ('atChance', '우연'), ('incomplete', '미완')):
        if legacy and key not in rec and not s[key]:
            continue
        if rec.get(key) is not s[key]:
            pr.append(f"{label} 판정 다시 {s[key]} · 기록 {rec.get(key, '누락')}")
    if (s['n0'], s['k0']) != (rec.get('n0'), rec.get('k0')):
        pr.append(f"0 dB 시행 다시 {s['k0']}/{s['n0']} · 기록 {rec.get('k0')}/{rec.get('n0')}")
    if not s['done']:
        pr.append('규칙상 아직 안 끝남')
    if rec.get('nTrials') is not None and rec['nTrials'] != len(tr):
        pr.append(f"시행 수 기록 {rec['nTrials']} · 실제 {len(tr)}")
    return pr


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    quick = '--quick' in sys.argv
    if not args:
        print('사용: python -I -X utf8 tools/verify_result.py <결과.json> …')
        return 2
    bad = []
    n_run = n_ok = n_ab = n_ab_ok = n_sess = 0
    n_iv = n_tr = n_exp = n_unver = 0
    unver = []
    worst_pk = worst_rms = 0.0
    def check_file(path):
        nonlocal n_run, n_ok, n_ab, n_ab_ok, n_sess
        name = os.path.basename(path)
        with open(path, encoding='utf-8') as f:
            o = json.load(f)
        if not isinstance(o, dict) or o.get('format') != 'ci-tmtf-public' or not o.get('sessions'):
            bad.append(f'{name}: 이 검사의 결과 파일이 아님')
            return
        for se in records(o, 'sessions'):
            n_sess += 1
            legacy = se.get('formatVersion', o.get('formatVersion', 1)) == 1
            P = se.get('P')
            fs = ((se.get('env') or {}).get('audio') or {}).get('sampleRate')
            if not isinstance(P, dict) or type(P.get('nAFC')) is not int or P['nAFC'] not in (2, 3):
                bad.append(f"{name} 회기 {se.get('id')}: 절차(P) 또는 구간 수 오류")
                continue
            runs, events = records(se, 'runs'), records(se, 'events')
            for r in runs:
                n_run += 1
                tr = records(r, 'trials')
                pr = check_track(P, tr, r, legacy) if tr else ['시행 없음']
                if pr:
                    bad.append(f"{name} 측정 {r.get('order')} ({r.get('fm')} Hz): " + ' · '.join(pr))
                else:
                    n_ok += 1
            for e in events:
                if e.get('type') == 'track-abandoned':
                    n_ab += 1
                    tl = records(e, 'trialList')
                    if 'trialList' not in e or any(t.get('c') not in (0, 1) or not finite(t.get('d')) for t in tl):
                        bad.append(f'{name} 버린 측정 시행 기록 오류')
                        continue
                    s = staircase(e.get('P') or P, [bool(t['c']) for t in tl])
                    okk = 'error' not in s and all(abs(t['d'] - d) <= 1e-9 for t, d in zip(tl, s['ds'])) and s['rev'] == e.get('reversals') and ('revAt' not in e or s['revAt'] == e['revAt'])
                    if okk and e.get('depthNow') is not None and tl:
                        okk = abs(e['depthNow'] - s['nextDepth']) <= 1e-9
                    if okk:
                        n_ab_ok += 1
                    else:
                        bad.append(f"{name} 버린 측정 {e.get('fm')} Hz ({e.get('stopVia')}): 계단이 이어지지 않음")
            if quick:
                continue

            n_afc = P['nAFC']
            resumes = sorted((e.get('t') or '', (e.get('audio') or {}).get('sampleRate')) for e in events
                             if e.get('type') == 'session-resume' and (e.get('audio') or {}).get('sampleRate'))

            def fs_at(at):
                """그 시각에 열려 있던 화면의 표본화율: 그 전 마지막 이어하기(session-resume)의 것, 없으면 회기를 시작한 화면의 것"""
                r = fs
                for t0, sr in resumes:
                    if at and t0 <= at:
                        r = sr
                return r

            def check(where, t, fm, rfs=None):
                nonlocal n_iv, n_tr, n_exp, n_unver, worst_pk, worst_rms
                # 무효 시행도 먼저 기대 구간에 넣음. heard 또는 tg가 없어도 분모가 줄지 않음.
                n_exp += n_afc
                if not isinstance(t, dict):
                    t = {}
                tg, d = t.get('tg'), t.get('d')
                rfs = t['sr'] if 'sr' in t else rfs or fs_at(t.get('at'))
                seeds, rms, pk = t.get('seeds'), t.get('rms'), t.get('pk')
                lack = []
                if not isinstance(seeds, list) or len(seeds) != n_afc or not all(type(v) is int and 0 <= v < 2**32 for v in seeds):
                    lack.append('씨앗')
                for label, values in (('세기(RMS)', rms), ('봉우리', pk)):
                    if not isinstance(values, list) or len(values) != n_afc or not all(finite(v) for v in values):
                        lack.append(label)
                if type(tg) is not int or not 0 <= tg < n_afc:
                    lack.append('정답 자리')
                if not finite(fm) or fm <= 0:
                    lack.append('주파수')
                if not finite(d) or not -40 <= d <= 0:
                    lack.append('깊이')
                if (not legacy or 'phase' in t) and not finite(t.get('phase')):
                    lack.append('위상')
                # 잘못 적힌 표본화율이나 길이로 거대한 FFT 배열을 만들지 않게 한 구간의 표본 수를 확인
                if not finite(rfs) or rfs <= 0 or not finite(P.get('dur')) or not 2 <= rfs * P['dur'] <= 2**20:
                    lack.append('표본화율')
                if lack:
                    n_unver += 1
                    unver.append(f"{name} {where}: {' · '.join(lack)} 기록 누락 또는 형식 오류")
                    return
                n_tr += 1
                for i, seed in enumerate(seeds):
                    n_iv += 1
                    o2 = make(rfs, P['dur'], P['band'], fm, d if i == tg else None, P['phase'], P['rampMs'], P['rampShape'], 0, seed)
                    dp, dr = abs(o2['peakDb'] - t['pk'][i]), abs(o2['rmsDb'] - t['rms'][i])
                    worst_pk, worst_rms = max(worst_pk, dp), max(worst_rms, dr)
                    if dp > 0.0051 or dr > 0.00051 or (i == tg and d is not None and t.get('phase') is not None and abs((o2['phase'] or 0) - t['phase']) > 1e-9):
                        bad.append(f"{name} {where} 구간 {i + 1}: 봉우리 기록 {t['pk'][i]} · 다시 {o2['peakDb']:.4f}, RMS 기록 {t['rms'][i]} · 다시 {o2['rmsDb']:.4f}")

            for r in runs:
                rfs = (r.get('audio') or {}).get('sampleRate')
                for j, t in enumerate(r.get('trials') or []):
                    check(f"측정 {r.get('order')} 시행 {j + 1}", t, r.get('fm'), rfs)
            for j, t in enumerate(records(se, 'practiceTrials')):
                check(f'연습 {j + 1}', t, t.get('fm'))
            for e in events:
                if e.get('type') == 'track-abandoned' and isinstance(e.get('trialList'), list):
                    for j, t in enumerate(e['trialList']):
                        check(f"버린 측정 {e.get('fm')} Hz 시행 {j + 1}", t, e.get('fm'))
                if e.get('type') == 'trial-void':
                    check(f"무효 시행 {e.get('fm')} Hz", e.get('heard'), e.get('fm'))

    for path in args:
        try:
            check_file(path)
        except (OSError, ValueError, KeyError, AttributeError, TypeError, ArithmeticError, IndexError, RecursionError) as exc:
            bad.append(f"{os.path.basename(path)}: 기록을 읽거나 재현할 수 없음 ({type(exc).__name__})")
    print(f'계단: 회기 {n_sess}개 · 측정 {n_run}개 중 {n_ok}개 같음 · 버린 측정 {n_ab}개 중 {n_ab_ok}개 이어짐')
    if not quick:
        print(f'자극: 시행 {n_tr}개 · 구간 {n_iv}개 다시 만듦 (기대 {n_exp}개) — 봉우리 최대 차 {worst_pk:.4f} dB (기록 0.01 반올림) · RMS 최대 차 {worst_rms:.5f} dB (0.001 반올림)')
        if n_unver:
            print(f'  ! 소리 기록이 없어 다시 만들지 못한 시행 {n_unver}개 (구간 {n_exp - n_iv}개) — 그 시행의 소리는 검증하지 못함')
            for u in unver[:5]:
                print('    ·', u)
    for b in bad[:15]:
        print('  ✗', b)
    if bad or n_run == 0:
        print(f'판정: 실패 — {len(bad)}개{"" if n_run else " · 측정 없음"} (읽기만 — 파일 {len(args)}개)')
        return 1
    if not quick and n_iv != n_exp:
        print(f'판정: 검증할 수 없음 — 계단은 같지만 소리는 구간 {n_exp}개 중 {n_iv}개만 다시 만듦 (읽기만 — 파일 {len(args)}개)')
        return 1
    print(f'판정: 통과{" (자극 빼고)" if quick else ""} (읽기만 — 파일 {len(args)}개)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
