document.addEventListener('DOMContentLoaded', () => {
    console.log('🔥 QueryForge Dashboard loaded');
    animateStats();
    simulateFeed();
});

function animateStats() {
    document.querySelectorAll('.stat-val').forEach(el => {
        const text = el.textContent;
        const hasB = text.includes('B');
        const hasM = text.includes('M');
        const hasX = text.includes('x');
        let target = parseFloat(text.replace(/[^0-9.]/g, ''));
        let current = 0;
        const duration = 1000;
        const step = target / (duration / 16);
        const animate = () => {
            current += step;
            if (current >= target) { el.textContent = text; return; }
            if (hasB) el.textContent = (current).toFixed(2) + 'B';
            else if (hasM) el.textContent = (current).toFixed(1) + 'M';
            else if (hasX) el.textContent = current.toFixed(1) + 'x';
            else el.textContent = Math.round(current);
            requestAnimationFrame(animate);
        };
        animate();
    });
}

function simulateFeed() {
    const items = document.querySelectorAll('.feed-item');
    setInterval(() => {
        items.forEach(item => {
            const timeEl = item.querySelector('.feed-t');
            if (timeEl) {
                const current = parseInt(timeEl.textContent) || 0;
                timeEl.textContent = (current + 1) + 's';
            }
        });
    }, 1000);
}
