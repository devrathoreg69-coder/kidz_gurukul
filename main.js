// Shared behaviour for every page
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const root = document.documentElement;

// Short success / error message
function notify(msg, bad = false) {
  const t = $('#toast');
  t.textContent = msg;
  t.className = bad ? 'bad' : '';
  clearTimeout(notify.timer);
  notify.timer = setTimeout(() => (t.textContent = ''), 6000);
}

// Dark / light mode (remembered when storage is available)
try { root.dataset.theme = localStorage.getItem('theme') || 'light'; } catch {}
$('#theme').onclick = () => {
  root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('theme', root.dataset.theme); } catch {}
};

// Mobile menu
const menu = $('.menu'), burger = $('#burger');
function setMenu(open) {
  menu.classList.toggle('open', open);
  burger.setAttribute('aria-expanded', open);
}
burger.onclick = () => setMenu(!menu.classList.contains('open'));
addEventListener('keydown', e => e.key === 'Escape' && setMenu(false));

// Highlight the current page
const page = location.pathname.split('/').pop() || 'index.html';
$$('.menu a').forEach(a => {
  if (a.getAttribute('href') === page) {
    a.classList.add('active');
    a.setAttribute('aria-current', 'page');
  }
});

// Back to top
const top_ = $('#top');
addEventListener('scroll', () => (top_.hidden = scrollY < 500), { passive: true });
top_.onclick = () => scrollTo({ top: 0, behavior: 'smooth' });

// Hero carousel
const slides = $$('.slide');
if (slides.length) {
  let i = 0, timer;
  const go = n => {
    slides[i].classList.remove('on');
    i = (n + slides.length) % slides.length;
    slides[i].classList.add('on');
  };
  const play = () => (timer = setInterval(() => go(i + 1), 6000));
  const pause = $('#pause');
  $('#prev').onclick = () => go(i - 1);
  $('#next').onclick = () => go(i + 1);
  pause.onclick = () => {
    if (timer) { clearInterval(timer); timer = null; pause.textContent = 'Play'; }
    else { play(); pause.textContent = 'Pause'; }
  };
  play();
}

// Scroll reveal and animated counters
function count(el) {
  const end = +el.dataset.count, start = performance.now();
  (function step(now) {
    const p = Math.max(0, Math.min((now - start) / 1500, 1));
    el.textContent = Math.round(end * p) + el.dataset.suffix;
    if (p < 1) requestAnimationFrame(step);
  })(start);
}
if ('IntersectionObserver' in window) {
  root.classList.add('js');
  const seen = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('show');
    if (e.target.dataset.count) count(e.target);
    seen.unobserve(e.target);
  }), { threshold: 0.1 });
  $$('.reveal, [data-count]').forEach(el => seen.observe(el));
}

// FAQ accordion
$$('.faq button').forEach(b => (b.onclick = () => {
  b.setAttribute('aria-expanded', b.parentElement.classList.toggle('open'));
}));
