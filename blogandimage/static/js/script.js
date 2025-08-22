
setTimeout(() => {
    document.querySelectorAll('.alert').forEach(alert => {
        alert.style.transition = "opacity 0.5s";
        alert.style.opacity = "0";
        setTimeout(() => alert.remove(), 500);
    });
}, 3000);


document.querySelectorAll('.profile-pic').forEach(img => {
    img.addEventListener('mouseenter', () => {
        img.style.transform = "scale(1.05)";
        img.style.transition = "0.3s";
    });
    img.addEventListener('mouseleave', () => {
        img.style.transform = "scale(1)";
    });
});

document.addEventListener("DOMContentLoaded", function () {
    const cards = document.querySelectorAll(".hover-card");
    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("animate__animated", "animate__fadeInUp");
                }
            });
        },
        { threshold: 0.1 }
    );

    cards.forEach(card => observer.observe(card));
});
