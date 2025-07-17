body = document.querySelector("body");

header = document.createElement("header");
body.insertBefore(header, body.firstChild);

nav = document.createElement("nav");
header.appendChild(nav);

nav_brand = document.createElement("h1");
nav_brand.innerText = "EPL Match Predictor";
nav_brand.setAttribute("class", "nav-brand");
nav.appendChild(nav_brand);

// Dropdown team selector
dropdown = document.querySelectorAll(".dropdown");
