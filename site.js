// HabitBit v2: plain scrolling. Only the welcome screen (on load) and How it works (on a timer) animate.
const VIVID = ['#10B981', '#5AC8FA', '#FFCC00', '#4F8DF5', '#A78BFA', '#2DD4BF', '#9F8FE8', '#E06C5F', '#84CC16', '#FF8A5B', '#38BDF8', '#E0A15E', '#F59E0B', '#818CF8', '#6366F1'];
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (x) => 1 - Math.pow(1 - x, 3);
const hash = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
// habit colours used on the welcome wall (one per row), same family as the guide covers
const ROWS = ['#10B981', '#5AC8FA', '#FFCC00', '#A78BFA', '#FF8A5B', '#2DD4BF', '#4F8DF5', '#E0A15E'];
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

// ── welcome: wordmark slides up, the habit wall fills from the centre ──
const wall = document.getElementById('wall');
if (wall) {
    const cols = 30, rows = 16, tiles = [];
    for (let i = 0; i < cols * rows; i++) {
        const t = document.createElement('i'), c = i % cols, r = Math.floor(i / cols);
        t.style.setProperty('--c', ROWS[r % ROWS.length]); { const v = hash(i + 31); t.className = 'l' + (v < 0.3 ? 1 : v < 0.55 ? 2 : v < 0.78 ? 3 : 4); } // intensity, like a year of check-ins
        wall.appendChild(t);
        if (hash(i + 99) < 0.78) tiles.push({ el: t, at: Math.hypot((c - cols / 2) / cols, (r - rows / 2) / rows) + hash(i) * 0.12 });
    }
    tiles.sort((a, b) => a.at - b.at);
    const start = () => {
        if (reduced) { tiles.forEach((t) => t.el.classList.add('on')); return; }
        const t0 = performance.now(), dur = 3200;
        const step = (now) => {
            const n = Math.floor(ease(clamp((now - t0) / dur)) * tiles.length);
            for (let k = 0; k < n; k++) tiles[k].el.classList.add('on');
            if (n < tiles.length) requestAnimationFrame(step);
        };
        requestAnimationFrame(step);
    };
    setTimeout(start, 500);
}
requestAnimationFrame(() => requestAnimationFrame(() => document.querySelectorAll('.welcome .mask').forEach((m) => m.classList.add('is-in'))));

// ── how it works: one tap → week → month → year, plays on its own when in view ──
const zoom = document.getElementById('zoom');
const words = [...document.querySelectorAll('#zoom-words .step-word .mask')];
const shots = [...document.querySelectorAll('.zoom-shot')];
const LAYOUT = [{ cols: 1, rows: 1, n: 1 }, { cols: 7, rows: 1, n: 7 }, { cols: 7, rows: 5, n: 31 }, { cols: 53, rows: 7, n: 365 }];
const canvas = document.getElementById('zoom-grid');
const ctx = canvas?.getContext('2d');

function drawGrid(step, local) {
    if (!ctx) return;
    const dpr = devicePixelRatio || 1, W = canvas.clientWidth, H = canvas.clientHeight;
    if (canvas.width !== Math.round(W * dpr) || canvas.height !== Math.round(H * dpr)) { canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr); }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    const L = LAYOUT[step], gapR = step === 3 ? 0.22 : 0.18;
    const cell = Math.min(W / (L.cols + (L.cols - 1) * gapR), H / (L.rows + (L.rows - 1) * gapR), step === 0 ? 120 : 64);
    const gap = cell * gapR, r = cell * 0.24;
    const shown = step === 0 ? (local > 0.15 ? 1 : 0) : Math.ceil(ease(local) * L.n);
    for (let i = 0; i < L.n; i++) {
        const c = step === 3 ? Math.floor(i / 7) : i % L.cols, row = step === 3 ? i % 7 : Math.floor(i / L.cols);
        const x = c * (cell + gap), y = row * (cell + gap), done = step === 0 || hash(i * 3 + step) < 0.8;
        ctx.beginPath(); ctx.roundRect(x, y, cell, cell, r);
        if (i < shown && done) {
            const g = ctx.createLinearGradient(x, y, x + cell, y + cell); g.addColorStop(0, '#5BE3B0'); g.addColorStop(1, '#0E9F6E');
            ctx.fillStyle = g;
        } else ctx.fillStyle = 'rgba(255,255,255,0.06)';
        ctx.fill();
    }
}
function setStep(step) {
    words.forEach((m, i) => { m.classList.toggle('is-in', i === step); m.classList.toggle('is-past', i !== step && i < step); });
    shots.forEach((s, i) => s.classList.toggle('is-on', i <= step));
}
if (zoom) {
    const STEP_MS = [1800, 2200, 2600, 3600];
    let step = 0, t0 = 0, visible = false, raf = 0;
    const loop = (now) => {
        if (!t0) { t0 = now; setStep(step); }
        drawGrid(step, clamp((now - t0) / (STEP_MS[step] * 0.75)));
        if (now - t0 > STEP_MS[step]) {
            step = (step + 1) % 4; t0 = now;
            if (step === 0) shots.forEach((s) => s.classList.remove('is-on'));
            setStep(step);
        }
        if (visible) raf = requestAnimationFrame(loop);
    };
    if (reduced) { setStep(3); drawGrid(3, 1); }
    else new IntersectionObserver(([e]) => {
        visible = e.isIntersecting;
        if (visible) { t0 = 0; raf = requestAnimationFrame(loop); } else cancelAnimationFrame(raf);
    }, { threshold: 0.35 }).observe(zoom);
}

// ── videos play only while on screen (saves battery; nothing moves with the scroll) ──
document.querySelectorAll('video.autoplay').forEach((v) => {
    new IntersectionObserver(([e]) => { if (e.isIntersecting) v.play().catch(() => {}); else v.pause(); }, { threshold: 0.3 }).observe(v);
});

// final grid: drawn filled, no animation
const finalGrid = document.getElementById('final-grid');
if (finalGrid) {
    for (let i = 0; i < 24 * 14; i++) { const c = document.createElement('i'); c.style.setProperty('--c', VIVID[i % VIVID.length]); if (hash(i + 7) < 0.7) c.className = 'on'; finalGrid.appendChild(c); }
}

// slogan: reveal once, when it is on screen
const slogan = document.querySelector('.hero .mega');
if (slogan) new IntersectionObserver(([e], obs) => { if (e.isIntersecting) { slogan.classList.add('is-in'); obs.disconnect(); } }, { threshold: 0.4 }).observe(slogan);
