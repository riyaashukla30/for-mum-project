// EDIT THESE: your own words for "Things That Make You, You"
const notes = [
  ["Your smile", "My instant mood fixer."],
  ["Your scolding", "Love, just with the volume turned up."],
  ["Your “khana khaya?”", "Three of the sweetest words ever."],
  ["Your hugs", "No charger works faster."]
];
document.getElementById('notes').innerHTML =
  notes.map(([t, s]) => `<li><b>${t}</b><span>${s}</span></li>`).join('');

const shots = [...document.querySelectorAll('figure[data-caption]')];
const box = document.getElementById('box'), big = box.querySelector('img'), cap = box.querySelector('figcaption');
let i = 0, last, startX = 0;
function show(n) {
  i = (n + shots.length) % shots.length;
  const img = shots[i].querySelector('img');
  big.src = img.src; big.alt = img.alt; cap.textContent = shots[i].dataset.caption;
}
function open(n) { last = shots[n]; show(n); box.hidden = false; document.body.style.overflow = 'hidden'; document.getElementById('close').focus(); }
function close() { box.hidden = true; document.body.style.overflow = ''; last.focus(); }
shots.forEach((f, n) => {
  f.tabIndex = 0;
  f.onclick = () => open(n);
  f.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(n); } };
});
document.getElementById('close').onclick = close;
document.getElementById('prev').onclick = () => show(i - 1);
document.getElementById('next').onclick = () => show(i + 1);
box.onclick = e => { if (e.target === box) close(); };
addEventListener('keydown', e => {
  if (box.hidden) return;
  if (e.key === 'Escape') close();
  if (e.key === 'ArrowLeft') show(i - 1);
  if (e.key === 'ArrowRight') show(i + 1);
});
box.addEventListener('touchstart', e => startX = e.touches[0].clientX, { passive: true });
box.addEventListener('touchend', e => {
  const d = e.changedTouches[0].clientX - startX;
  if (Math.abs(d) > 50) show(i + (d < 0 ? 1 : -1));
});
