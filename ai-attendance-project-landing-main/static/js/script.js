document.addEventListener('DOMContentLoaded', () => {
    const root = document.documentElement;
    const themeToggle = document.querySelector('.theme-toggle');
    const savedTheme = localStorage.getItem('snapclass-theme');
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;

    root.dataset.theme = savedTheme || (prefersDark ? 'dark' : 'light');

    themeToggle?.addEventListener('click', () => {
        const nextTheme = root.dataset.theme === 'dark' ? 'light' : 'dark';
        root.dataset.theme = nextTheme;
        localStorage.setItem('snapclass-theme', nextTheme);
    });

    const revealTargets = document.querySelectorAll(
        '.section-heading, .dashboard-shell, .portal-card, .ai-card, .showcase-copy, .showcase-media, .logo-band'
    );

    revealTargets.forEach((element) => element.classList.add('reveal'));

    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add('revealed');
                revealObserver.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.12,
        rootMargin: '0px 0px -60px 0px'
    });

    revealTargets.forEach((element) => revealObserver.observe(element));
});
