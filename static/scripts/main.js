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

    for (let i = 0; i < 20; i++) {
      
    }
  }
  document.querySelectorAll("[data-dropdown].active").forEach((dropdown) => {
    if (dropdown === currentDropdown) return;
    dropdown.classList.remove("active");
  });
});
