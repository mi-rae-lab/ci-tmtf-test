// 화면 흐름 점검 다음에 같은 가상 브라우저에서 실행한다. 모든 검사는 합성 데이터만 사용한다.
globalThis.__scope = globalThis.__scope.then(async () => {
  const H = globalThis.__H, wait = ms => new Promise(r => H.realSetTimeout(r, ms));
  const read = () => JSON.parse(H.store.get(STORE_KEY));
  async function until(test) {
    const start = H.realNow();
    while (!test()) {
      if (H.realNow() - start > 5000) throw new Error('대기 시간 초과');
      await wait(1);
    }
  }
  async function tryOk(name, test) {
    try { const [ok, detail] = await test(); H.ok(name, !!ok, detail); }
    catch (e) { H.ok(name, false, e.stack || e.message); }
  }
  const old = { id: 'synthetic', start: iso(), end: iso(), updated: iso(), runs: [], events: [] };
  const clean = () => {
    H.confirmAnswer = true;
    $('#homeClearAll').click();
    showPage('pgHome');
    H.downloads.length = 0;
  };
  await tryOk('1.2.19 동일 원문은 파싱 생략 · 같은 rev의 실제 변경과 쓰기 실패 후 재시도', async () => {
    clean();
    DB.sessions = [structuredClone(old)]; saveStore();
    const raw = H.store.get(STORE_KEY), parse = JSON.parse, set = localStorage.setItem;
    let reads = 0, cached, quota;
    try {
      JSON.parse = (...args) => { if (args[0] === raw) reads++; return parse(...args); };
      DB.sessions[0].events.push({ type: 'test' });
      cached = saveStore() && reads === 0;
      const last = H.store.get(STORE_KEY), rev = DB.rev;
      localStorage.setItem = () => { throw new DOMException('test', 'QuotaExceededError'); };
      quota = !saveStore() && saveDirty && DB.rev === rev && STORE.syncedRaw === last;
    } finally { JSON.parse = parse; localStorage.setItem = set; }
    const other = read(); other.sessions.push({ ...old, id: 'other' });
    H.store.set(STORE_KEY, JSON.stringify(other));
    const both = saveStore() && read().sessions.length === 2 && read().sessions[0].events.length === 1;
    return [cached && quota && both, '반복 읽기=' + reads + ' 실패 보존=' + quota + ' 병합=' + both];
  });
  await tryOk('1.2.19 깨진 회기가 섞여도 정상 회기를 읽고 원본 보관 · 삭제 시 캐시 해제', async () => {
    clean();
    const raw = JSON.stringify({ sessions: [null, old, { runs: [null] }] });
    H.store.set(STORE_KEY, raw); loadStore(); closeOrphans(); renderHome();
    const kept = DB.sessions.length === 1 && DB.sessions[0].id === old.id && H.store.get(STORE.moved) === raw;
    saveStore(); clean();
    return [kept && !STORE.syncedRaw && !unreadableKeys().length, '사본과 정상 기록=' + kept];
  });
  await tryOk('1.2.19 공유 도중 다른 결과가 열려도 원래 회기에만 저장 이력 기록', async () => {
    clean();
    const a = structuredClone(old), b = { ...old, id: 'second' };
    DB.sessions = [a, b]; SHOWN = a; saveStore();
    const share = navigator.share;
    try {
      let finish;
      navigator.share = () => new Promise(resolve => { finish = resolve; });
      const pending = $('#shareFile').onclick();
      SHOWN = b; finish(); await pending;
      return [a.exports?.length === 1 && !b.exports && !$('#sendState').textContent, '다른 회기로 이동'];
    } finally { navigator.share = share; clean(); }
  });
  let sample;
  await tryOk('1.2.19 마지막 측정과 종료 사건의 중복 쓰기 방지 · 다른 탭 삭제 뒤 추가 검사 제안 닫기', async () => {
    async function start(short) {
      clean();
      $('#goSetup').click(); $('#earPick [data-v="R"]').click(); $('#pathPick [data-v="wired"]').click();
      $('#setupNext').click();
      if (!$('#volOk').checked) $('#volOk').click();
      if (!keepUserOff) $('#keepToggle').click();
      $('#soundNext').click(); $('#onsetSkip').click();
      await until(() => S?.cur?.phase === 'playing');
      $('#stopBtn').click();
      if (short) { S.plan = S.plan.slice(0, 1); S.session.plan = S.plan.slice(); }
    }
    const set = localStorage.setItem;
    let writes = 0;
    try {
      await start(false);
      localStorage.setItem = (k, v) => { if (k === STORE_KEY) writes++; return set(k, v); };
      $('#bEnd').click();
      const done = read().sessions[0];
      const once = writes === 1 && done.focusEndShown && done.events.slice(-2).map(e => e.type).join() === 'session-end,session-close';
      await start(true);
      $('#bNext').click();
      for (let i = 0; i < 4; i++) {
        await until(() => awaiting);
        H.key(String(1 + (awaiting.tg + 1) % 3));
      }
      await until(() => !!S?.offer);
      sample = read().sessions[0];
      H.store.delete(STORE_KEY);
      handleStorageEvent({ key: STORE_KEY, newValue: null });
      H.visibility(true); H.visibility(false); $('#toHome').click();
      const cleared = !S && !SHOWN && !DB.sessions.length && !H.store.has(STORE_KEY);
      return [once && sample.focusEndShown && sample.runs.length === 1 && cleared, '한 번 저장=' + once + ' 삭제 유지=' + cleared];
    } finally { localStorage.setItem = set; }
  });
  await tryOk('1.2.19 다른 탭의 삭제 후 새 기록과 지연된 ‘한 번 더’가 지운 결과를 되살리지 않음', async () => {
    const offer = () => {
      clean();
      const session = structuredClone(sample);
      S = { session, idx: 1, plan: session.plan.slice(), t0: performance.now(), offer: { kind: 'again', fms: [10] } };
      DB.sessions = [session]; JUST = session;
      saveStore(); showEnd(session, { offers: true });
    };
    offer();
    H.store.set(STORE_KEY, JSON.stringify({ rev: 'fresh', sessions: [old] }));
    globalThis.dispatchEvent(Object.assign(new Event('storage'), { key: STORE_KEY, newValue: null }));
    H.visibility(true); H.visibility(false);
    const fresh = !S && !SHOWN && read().sessions.length === 1 && read().sessions[0].id === old.id;
    offer();
    H.store.delete(STORE_KEY);
    $('#againBtn').click();
    const gone = !S && !SHOWN && !DB.sessions.length && !H.store.has(STORE_KEY);
    return [fresh && gone, '삭제 후 새 검사=' + fresh + ' 지연된 입력=' + gone];
  });
  await tryOk('1.2.19 이어하기 표본화율 — 시행 → 측정 → 회기 순으로 화면 · 보고서 · 두 CSV에 반영', async () => {
    const s = sanitizeSession(sample);
    s.env.audio.sampleRate = 48000;
    s.runs[0].trials.forEach(t => { t.sr = 44100; });
    s.runs.push(structuredClone(s.runs[0]));
    s.runs[1].audio.sampleRate = 44100;
    s.runs[0].audio.sampleRate = 48000; // 실제 시행은 44100 Hz
    for (const t of s.runs[1].trials) delete t.sr; // 구판 측정 기록으로 보완
    const shown = [viewSessHtml(s, ''), specialistReportHtml([s])].every(h => h.includes('48000 Hz') && h.includes('44100 Hz'));
    VIEW.sessions = [{ s, src: 'resume.json' }];
    try {
      renderViewer(true);
      $('#vCsvRuns').click(); $('#vCsvTrials').click();
      const csvs = await H.takeDownloads();
      const rows = await Promise.all(csvs.map(async c => H.parseCsv(await c.blob.text()).filter(r => r.length > 1)));
      const csv = rows.length === 2 && rows.every(([head, ...body]) => body.length && body.every(r => r[head.indexOf('표본화Hz')] === '44100'));
      delete s.runs[1].audio;
      return [shown && csv && viewSessHtml(s, '').includes('>48000 Hz</td>'), `표시=${shown} CSV=${csv}`];
    } finally { clearViewerState(); }
  });
  await tryOk('1.2.19 375 px에서 촘촘한 눈금은 두 줄 모두 간격 확보 · 모든 측정점과 표 유지 · 정상 평균만 채운 원', () => {
    const fms = parseFms('150,155,160,165,170,175,180,185,190,195,200,205'), s = { runs: fms.map(fm => ({ fm, thr: -14 })) };
    const origW = window.innerWidth;
    try {
      window.innerWidth = 375;
      const charts = [chartHtml(s), reportChartSvg(s), compareChartSvg([{ s }], fms)];
      const spacing = charts.every(svg => {
        const ticks = [...svg.matchAll(/<text class="tick" x="([^"]+)" y="([^"]+)" text-anchor="middle">(\d+)<\/text>/g)];
        return ticks[0]?.[3] === '150' && ticks.at(-1)?.[3] === '205' && ticks.every((a, i) => !ticks.slice(0, i).some(b => a[2] === b[2] && a[1] - b[1] < 26));
      });
      const singles = charts.slice(0, 2).every(h => !h.includes('class="pt"') && h.match(/class="pt2"/g)?.length === fms.length);
      const table = endTableHtml(s);
      s.runs.push({ fm: 150, thr: -12 }, { fm: 155, thr: -4, atChance: true });
      const means = [chartHtml(s), reportChartSvg(s)].every(h => h.match(/class="pt"/g)?.length === 1);
      return [spacing && singles && means && fms.every(f => table.includes(`>${f} Hz</td>`)), `간격=${spacing} 개별=${singles} 평균=${means}`];
    } finally { window.innerWidth = origW; }
  });
  // 준비 화면의 잡음과 예시음. 실제 소리를 내지 않는 가짜 AudioContext에서 확인한다.
  {
    showPage('pgSound');
    const tap = id => $(id).click(), startCount = () => H.audioLog.filter(e => e.ev === 'start').length;
    tap('#noisePlay');
    const first = PRE.noise.at(-1), oldSource = live.at(-1);
    tap('#demoMod');
    const stoppedAt = first.stoppedAt;
    tap('#noiseStop');
    H.ok('예시음 전환으로 중단한 잡음은 한 번만 정지 기록', !!stoppedAt && first.stoppedAt === stoppedAt && noiseTimer === null);
    tap('#noisePlay');
    oldSource.onended();
    const playing = !!$('#noiseState').textContent && noiseTimer !== null;
    tap('#soundBack');
    H.ok('이전 종료 이벤트 무시 · 뒤로 가면 정지 기록과 안내 정리', playing && !!PRE.noise.at(-1).stoppedAt && noiseTimer === null && !$('#noiseState').textContent);
    showPage('pgSound');
    tap('#noisePlay');
    H.visibility(true); H.visibility(false);
    H.ok('화면이 가려지면 잡음 정지 · 돌아와도 자동 재생 없음', !!PRE.noise.at(-1).stoppedAt && !live.length && noiseTimer === null);
    const resume = ctx.resume;
    const before = [startCount(), PRE.noise.length, PRE.demo.length].join();
    try {
      await ctx.suspend();
      let release;
      ctx.resume = () => new Promise(resolve => { release = () => resume.call(ctx).then(resolve); });
      tap('#noisePlay'); H.key('Escape'); await release(); await wait(1);
      await ctx.suspend();
      tap('#demoFlat'); tap('#soundBack'); showPage('pgSound'); await release(); await wait(1);
      H.ok('복구 전 Esc · 뒤로 가기 후 늦게 재생되거나 기록되지 않음',
        before === [startCount(), PRE.noise.length, PRE.demo.length].join() && !live.length);
    } finally { ctx.resume = resume; await ctx.resume(); }
  }
  clean();
});
