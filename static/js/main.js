// ── Mobile nav toggle ────────────────────────────────────
const navToggle = document.getElementById("nav-toggle");
const navLinks  = document.getElementById("nav-links");

if (navToggle && navLinks) {
    navToggle.addEventListener("click", () => {
        navLinks.classList.toggle("open");
    });
}

// ── Scroll reveal ─────────────────────────────────────────
const revealEls = document.querySelectorAll(".reveal");

if (revealEls.length) {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry, i) => {
            if (entry.isIntersecting) {
                setTimeout(() => {
                    entry.target.classList.add("visible");
                }, i * 80);
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.08 });

    revealEls.forEach(el => observer.observe(el));
}
