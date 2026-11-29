const screenshots = [
    {
        src: "images/projects/resume-analyzer.png",
        alt: "AI Resume Analyzer upload form"
    },
    {
        src: "images/projects/resume_analyzer_results.png",
        alt: "AI Resume Analyzer analysis results"
    }
];
const preview = document.querySelector("#Projects .project-preview");
const card = preview.closest(".Project-Card");
const dots = card.querySelectorAll(".gallery-dot");
let currentIndex = 0;

function    showScreenshot (index){
    currentIndex = index;
    preview.src = screenshots[currentIndex].src;
    preview.alt = screenshots[currentIndex].alt;

    dots.forEach(function(dot, dotIndex) {
        const isActive = dotIndex === currentIndex;
        dot.classList.toggle("is-active", isActive);
        dot.setAttribute("aria-current", String(isActive));
    });

}

dots.forEach(function(dot, dotIndex) {
    dot.addEventListener("click", function() {
        showScreenshot(dotIndex);
    });
});

const nextButton = card.querySelector(".gallery-next");

nextButton.addEventListener("click", function() {
    const nextIndex = (currentIndex + 1) % screenshots.length;
    showScreenshot(nextIndex);
});

const prevButton = card.querySelector(".gallery-prev");

prevButton.addEventListener("click", function() {
    const prevIndex = (currentIndex - 1 + screenshots.length) % screenshots.length;

    showScreenshot(prevIndex);
});
showScreenshot(0);

