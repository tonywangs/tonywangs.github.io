(() => {
  const chart = document.querySelector('.github-chart');
  if (!chart || matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  window.addEventListener('primary-media-ready', () => {
    if (!chart.naturalWidth) return;
    const veil = document.createElement('canvas');
    veil.setAttribute('aria-hidden', 'true');
    veil.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;pointer-events:none';
    veil.width = 1326;
    veil.height = 208;
    const ctx = veil.getContext('2d');
    if (!ctx) return;

    // Sample the actual chart so the unfinished week never sparkles in empty space.
    let pixels;
    try {
      ctx.drawImage(chart, 0, 0);
      pixels = ctx.getImageData(0, 0, 663, 104).data;
    } catch {
      // Local file previews may block pixel reads. Skip glints on the partial week.
    }
    ctx.clearRect(0, 0, veil.width, veil.height);
    ctx.scale(2, 2);
    const cells = [];
    for (let week = 0; week < 53; week++) {
      for (let day = 0; day < 7; day++) {
        const x = 27 + week * 12;
        const y = 20 + day * 12;
        if (pixels && !pixels[((y + 5) * 663 + x + 5) * 4 + 3]) continue;
        // The chart is rotated, so increasing x travels down the page.
        const start = week * 10 + Math.random() * 225 + 22 * Math.sin(day + week / 3);
        cells.push({ x, y, start, duration: 155 + Math.random() * 95,
          shine: !pixels && week === 52 ? 0 : 0.35 + Math.random() * 0.65 });
      }
    }

    const began = performance.now();
    function paint(now) {
      const elapsed = now - began;
      if (elapsed >= 1020) {
        veil.remove();
        return;
      }
      const paper = getComputedStyle(document.documentElement).getPropertyValue('--paper');
      ctx.clearRect(0, 0, 663, 104);
      ctx.fillStyle = paper;
      ctx.globalAlpha = Math.max(0, 1 - elapsed / 650);
      ctx.fillRect(0, 0, 663, 19);
      ctx.fillRect(0, 19, 26, 85);
      for (const { x, y, start, duration, shine } of cells) {
        const t = Math.max(0, (elapsed - start) / duration);
        if (t >= 1) continue;
        ctx.fillStyle = paper;
        ctx.globalAlpha = Math.max(0, 1 - t * 2.4);
        ctx.fillRect(x - 1, y - 1, 12, 12);
        if (!t) continue;
        // A narrow reflection opens across the face, then melts into its real color.
        const width = 10 * Math.min(1, t * 3.5);
        ctx.globalAlpha = shine * Math.sin(Math.PI * Math.sqrt(t));
        ctx.fillStyle = '#d1e5ff';
        ctx.fillRect(x + (10 - width) / 2, y, width, 10);
        ctx.fillStyle = '#fff';
        ctx.fillRect(x + 8 * t, y, 1.5, 10);
      }
      requestAnimationFrame(paint);
    }
    paint(began);
    chart.parentElement.append(veil);
  }, { once: true });
})();
