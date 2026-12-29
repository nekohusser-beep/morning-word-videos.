(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const SEC = { '4556215141': 'Tote Bags', '4556215011': 'Tote Bags', '4556226812': 'Tote Bags', '4556227158': 'Notebooks & Journals', '4556227186': 'Notebooks & Journals', '4557309352': 'Water Bottles', '4556227944': 'Stickers' };
  const id = location.pathname.split('/').pop();
  const want = SEC[id];
  for (let i = 0; i < 30 && !document.querySelector('#shop-section-select'); i++) await sleep(500);
  await sleep(600);
  const s = document.querySelector('#shop-section-select');
  const setSel = v => { Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value').set.call(s, v); s.dispatchEvent(new Event('change', { bubbles: true })); };
  let opt = [...s.options].find(o => o.text.trim() === want);
  let made = false;
  if (!opt) {
    setSel([...s.options].find(o => /Add a section/.test(o.text)).value);
    await sleep(1500);
    const d = [...document.querySelectorAll('[role=dialog],[aria-modal=true]')].filter(d => d.getBoundingClientRect().width > 0).pop();
    const inp = d.querySelector('input#section');
    Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(inp, want);
    inp.dispatchEvent(new Event('input', { bubbles: true }));
    inp.dispatchEvent(new Event('change', { bubbles: true }));
    await sleep(400);
    [...d.querySelectorAll('button')].find(b => b.innerText.trim() === 'Save').click();
    await sleep(2500);
    made = true;
    opt = [...s.options].find(o => o.text.trim() === want);
    if (opt && (s.options[s.selectedIndex] || {}).text.trim() !== want) setSel(opt.value);
  } else setSel(opt.value);
  await sleep(500);
  const cur = (s.options[s.selectedIndex] || {}).text.trim();
  let pub = 'HELD';
  if (cur === want) {
    [...document.querySelectorAll('button')].find(b => b.innerText.trim() === 'Publish changes').click();
    for (let i = 0; i < 24; i++) { await sleep(500); if (/successfully updated/i.test(document.body.innerText) || /tools\/listings/.test(location.pathname)) { pub = 'ok'; break; } }
  }
  const l = JSON.parse(localStorage.getItem('__tj3log'));
  if (pub === 'ok') { l[id].sec = 'moved' + (made ? ' (new section)' : ''); localStorage.setItem('__tj3log', JSON.stringify(l)); }
  return JSON.stringify({ id, want, cur, made, pub });
})()
