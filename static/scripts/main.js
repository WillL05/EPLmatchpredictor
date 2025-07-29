body = document.querySelector("body");

header = document.createElement("header");
body.insertBefore(header, body.firstChild);

nav = document.createElement("nav");
header.appendChild(nav);

nav_brand = document.createElement("h1");
nav_brand.innerText = "EPL Match Predictor";
nav_brand.setAttribute("class", "nav-brand");
nav.appendChild(nav_brand);

//adding event listeners
document.addEventListener("click", (e) => {
  const isDropdownBtn = e.target.matches(["[data-dropdown-btn]"]);
  if (!isDropdownBtn && e.target.closest("[data-dropdown]") != null) return;

  let currentDropdown;
  if (isDropdownBtn) {
    currentDropdown = e.target.closest("[data-dropdown]");
    currentDropdown.classList.toggle("active");
  }
  document.querySelectorAll("[data-dropdown].active").forEach((dropdown) => {
    if (dropdown === currentDropdown) return;
    dropdown.classList.remove("active");
  });
});

//team selection
document.querySelectorAll("[data-team-name]").forEach((team) => {
  team.addEventListener("click", () => {
    const currentDropdown = querySelectorAll("[data-dropdown].active");
    currentDropdown.classList.remove("active");
  });
});
