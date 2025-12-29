document.addEventListener("DOMContentLoaded", () => {
    console.log("UI Loaded 🎨");

    const params = new URLSearchParams(window.location.search);
    const type = params.get("type");

    if (!type) return; // safety check

    document.querySelectorAll(".nav-tabs a").forEach(link => {
        if (link.dataset.type === type) {
            link.classList.add("active");
        }
    });
});
