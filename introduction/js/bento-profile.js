function myFunction() {
  document.getElementById("demo").innerHTML = "Paragraph changed.";
}

function filterBento(category, btnEl) {
  const cards = document.querySelectorAll(".bento-card[data-category]");
  const buttons = document.querySelectorAll(".filter-btn");

  buttons.forEach((btn) => btn.classList.remove("active"));
  if (btnEl) {
    btnEl.classList.add("active");
  }

  cards.forEach((card) => {
    const categories = card.getAttribute("data-category").split(" ");
    if (category === "all" || categories.includes(category)) {
      card.classList.remove("hidden-card");
    } else {
      card.classList.add("hidden-card");
    }
  });
}

function toggleBentoTheme() {
  document.body.classList.toggle("light-bento");
  const statusEl = document.getElementById("themeStatus");
  if (statusEl) {
    statusEl.textContent = document.body.classList.contains("light-bento")
      ? "Mode: Light Bento"
      : "Mode: Dark Bento";
  }
}
