(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const setVal = (el, v) => {
    const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
    Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, v);
    el.dispatchEvent(new Event('input', { bubbles: true }));
    el.dispatchEvent(new Event('change', { bubbles: true }));
  };
  const visDialog = () => [...document.querySelectorAll('[role=dialog],[aria-modal=true]')].filter(d => d.getBoundingClientRect().width > 0).pop();
  const btnIn = (root, txt) => [...root.querySelectorAll('button')].find(b => b.innerText.trim() === txt && b.getBoundingClientRect().width > 0);
  const id = location.pathname.split('/').pop();
  const all = JSON.parse(localStorage.getItem('__tj3data') || '{}');
  const D = all[id];
  const res = { id, p: D ? D.p : null };
  if (!D) { res.err = 'no data'; return JSON.stringify(res); }
  for (let i = 0; i < 30 && !document.querySelector('#listing-title-input'); i++) await sleep(500);
  if (!document.querySelector('#listing-title-input')) { res.err = 'no form'; return JSON.stringify(res); }
  await sleep(800);

  // 1. Alt text on the first (featured) photo
  try {
    const img = [...document.querySelectorAll('img')].find(i => /etsystatic/.test(i.src) && i.getBoundingClientRect().width > 60);
    let p = img, btn = null;
    for (let i = 0; i < 5 && p && !btn; i++) { p = p.parentElement; if (p && p.tagName === 'BUTTON') btn = p; }
    (btn || img).click(); await sleep(1500);
    let d = visDialog();
    const a = d && btnIn(d, 'Alt text');
    if (!a) throw new Error('no alt button');
    a.click(); await sleep(1300);
    const ta = document.querySelector('#alt-text-input');
    if (!ta) throw new Error('no alt box');
    setVal(ta, D.a); await sleep(500);
    d = visDialog();
    const ap = btnIn(d, 'Apply');
    ap.click(); await sleep(1300);
    d = visDialog();
    const dn = d && btnIn(d, 'Done');
    if (dn) { dn.click(); await sleep(900); }
    res.alt = 'ok';
  } catch (e) {
    res.alt = 'ERR ' + String(e.message || e).slice(0, 40);
    for (let k = 0; k < 3; k++) { const d = visDialog(); if (!d) break; const c = btnIn(d, 'Cancel') || btnIn(d, 'Done') || [...d.querySelectorAll('button')].find(b => /close/i.test(b.getAttribute('aria-label') || '')); if (c) c.click(); await sleep(700); }
  }

  // 2. Title
  const te = document.querySelector('#listing-title-input');
  setVal(te, D.t); await sleep(300);
  res.title = te.value === D.t ? 'ok' : 'MISMATCH';

  // 3. Description: new keyword opening on top, the whole live description kept below it
  const de = document.querySelector('#listing-description-textarea');
  if (!de.value.startsWith(D.o)) setVal(de, D.o + '\n\n' + de.value);
  await sleep(300);
  res.desc = de.value.startsWith(D.o) ? 'ok' : 'MISMATCH';

  // 4. Tags: clear, then add the 13
  const delBtns = () => [...document.querySelectorAll('button')].filter(b => /^Delete tag /.test((b.getAttribute('aria-label') || b.innerText || '').trim()));
  let guard = 0;
  while (delBtns().length && guard < 40) { delBtns()[0].click(); await sleep(150); guard++; }
  const ti = document.querySelector('#listing-tags-input');
  const addBtn = [...document.querySelectorAll('button')].find(b => { if (b.innerText.trim() !== 'Add') return false; let q = b; for (let i = 0; i < 4; i++) q = q.parentElement; return !!(q && q.querySelector('#listing-tags-input')); });
  for (const t of D.g) { setVal(ti, t); await sleep(150); addBtn.click(); await sleep(250); }
  const now = delBtns().map(b => (b.getAttribute('aria-label') || b.innerText).trim().replace(/^Delete tag /, ''));
  res.tags = JSON.stringify(now) === JSON.stringify(D.g) ? 'ok' : 'MISMATCH ' + now.length;

  // 5. Shop section
  const s = document.querySelector('#shop-section-select');
  const cur = (s.options[s.selectedIndex] || {}).text;
  if ((cur || '').trim() === D.s) res.sec = 'same';
  else {
    const opt = [...s.options].find(o => o.text.trim() === D.s);
    if (opt) {
      Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value').set.call(s, opt.value);
      s.dispatchEvent(new Event('change', { bubbles: true }));
      await sleep(300);
      res.sec = (s.options[s.selectedIndex] || {}).text.trim() === D.s ? 'moved' : 'MISMATCH';
    } else res.sec = 'MISSING ' + D.s;
  }

  // 6. Publish only if every field checked out
  const bad = ['title', 'desc', 'tags'].filter(k => res[k] !== 'ok');
  if (bad.length || /MISMATCH/.test(res.sec)) { res.pub = 'HELD ' + bad.join(','); }
  else {
    const pc = [...document.querySelectorAll('button')].find(b => b.innerText.trim() === 'Publish changes');
    pc.click();
    let ok = false;
    for (let i = 0; i < 24; i++) { await sleep(500); if (/successfully updated/i.test(document.body.innerText) || /tools\/listings/.test(location.pathname)) { ok = true; break; } }
    const d = visDialog();
    res.pub = ok ? 'ok' : ('?' + (d ? ' ' + d.innerText.replace(/\n+/g, ' ').slice(0, 120) : ''));
  }
  const log = JSON.parse(localStorage.getItem('__tj3log') || '{}');
  log[id] = Object.assign({}, res, { at: new Date().toISOString() });
  localStorage.setItem('__tj3log', JSON.stringify(log));
  return JSON.stringify(res);
})()
