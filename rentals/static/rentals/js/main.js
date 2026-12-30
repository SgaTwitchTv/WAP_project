const navigation = document.querySelector(".navbar");
const toggle = navigation.querySelector(".menu-toggle");
const mobile = window.matchMedia("(max-width: 62rem)");

function setMenu(open) {
    toggle.setAttribute("aria-expanded", String(open));
    toggle.textContent = open ? "Close" : "Menu";
}

function syncNavigation() {
    toggle.hidden = !mobile.matches;
    setMenu(false);
}

syncNavigation();
mobile.addEventListener("change", syncNavigation);

toggle.addEventListener("click", () => {
    setMenu(toggle.getAttribute("aria-expanded") !== "true");
});

document.addEventListener("click", (event) => {
    if (!navigation.contains(event.target) || event.target.closest("a")) {
        setMenu(false);
    }
});

navigation.addEventListener("focusout", (event) => {
    if (!navigation.contains(event.relatedTarget)) setMenu(false);
});

navigation.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setMenu(false);
        toggle.focus();
    }
});
