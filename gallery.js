// Category filter and lightbox
const box = $('#lightbox');
let current = 0;
const visible = () => $$('.shot').filter(s => !s.hidden);

function show(n) {
  const list = visible();
  current = (n + list.length) % list.length;
  const img = $('img', list[current]);
  $('img', box).src = img.src;
  $('img', box).alt = img.alt;
  $('p', box).textContent = img.alt;
}
$$('.filters button').forEach(b => (b.onclick = () => {
  $$('.filters button').forEach(x => x.classList.toggle('on', x === b));
  $$('.shot').forEach(s => (s.hidden = b.dataset.f !== 'all' && s.dataset.cat !== b.dataset.f));
}));
$$('.shot').forEach(s => (s.onclick = () => { show(visible().indexOf(s)); box.showModal(); }));
$('#lb-prev').onclick = () => show(current - 1);
$('#lb-next').onclick = () => show(current + 1);
$('#lb-close').onclick = () => box.close();
box.addEventListener('keydown', e => {
  if (e.key === 'ArrowLeft') show(current - 1);
  if (e.key === 'ArrowRight') show(current + 1);
});
