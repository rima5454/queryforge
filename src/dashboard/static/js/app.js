document.addEventListener('DOMContentLoaded', () => {
    console.log('🔥 QueryForge Console loaded');
    typeCommand();
    startLogUpdates();
});

const commands = [
    'queryforge optimize "SELECT * FROM orders WHERE user_id IN (SELECT id FROM users)"',
    'queryforge compare slow-queries.sql --backends all',
    'queryforge analyze access.log --top 20 --format table',
    'queryforge optimize --backend mimo "SELECT COUNT(*) FROM products p LEFT JOIN categories c"',
];

let cmdIndex = 0;
let charIndex = 0;

function typeCommand() {
    const el = document.getElementById('typing');
    if (!el) return;

    const cmd = commands[cmdIndex];
    if (charIndex < cmd.length) {
        el.textContent += cmd[charIndex];
        charIndex++;
        setTimeout(typeCommand, 50 + Math.random() * 80);
    } else {
        setTimeout(() => {
            el.textContent = '';
            charIndex = 0;
            cmdIndex = (cmdIndex + 1) % commands.length;
            typeCommand();
        }, 3000);
    }
}

function startLogUpdates() {
    const logArea = document.querySelector('.log-area');
    if (!logArea) return;

    const messages = [
        { status: 'OK', text: 'optimized complex JOIN — MiMo 4.8x' },
        { status: 'OK', text: 'optimized WHERE clause — Claude 3.2x' },
        { status: 'OK', text: 'batch completed — 312 queries' },
        { status: 'WARN', text: 'rate limit approaching — Gemini' },
        { status: 'OK', text: 'index suggestion applied — orders(user_id)' },
        { status: 'OK', text: 'optimized GROUP BY — GPT 5.7x' },
        { status: 'OK', text: 'schema advice generated — 3 tables' },
    ];

    setInterval(() => {
        const msg = messages[Math.floor(Math.random() * messages.length)];
        const now = new Date();
        const time = now.toTimeString().slice(0, 8);
        const statusClass = msg.status === 'OK' ? 'log-ok' : 'log-warn';

        const line = document.createElement('div');
        line.className = 'log-line';
        line.innerHTML = `<span class="log-t">${time}</span> <span class="${statusClass}">${msg.status}</span> ${msg.text}`;

        logArea.insertBefore(line, logArea.firstChild);

        // Keep only last 15 entries
        while (logArea.children.length > 15) {
            logArea.removeChild(logArea.lastChild);
        }
    }, 4000);
}
