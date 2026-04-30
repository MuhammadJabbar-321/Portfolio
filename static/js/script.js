// Navbar toggle
function toggleMenu() {
    document.querySelector(".nav-links").classList.toggle("active");
}

// Typing effect
let text = "Full Stack Developer | AI Engineer | Problem Solver";
let i = 0;

function typeWriter() {
    let el = document.getElementById("typing");
    if (!el) return;

    if (i < text.length) {
        el.innerHTML += text.charAt(i);
        i++;
        setTimeout(typeWriter, 50);
    }
}

window.onload = function () {
    typeWriter();
};