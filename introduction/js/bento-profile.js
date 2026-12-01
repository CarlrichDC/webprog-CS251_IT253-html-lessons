function myFunction() {
  document.getElementById("demo").innerHTML = "Paragraph changed.";
}

function filterBento(group, btn) {
  document.querySelectorAll(".btn-chip").forEach((b) => b.classList.remove("active"));
  if (btn) btn.classList.add("active");

  document.querySelectorAll("[data-group]").forEach((el) => {
    const groups = el.getAttribute("data-group").split(" ");
    if (group === "all" || groups.includes(group)) {
      el.classList.remove("is-hidden");
    } else {
      el.classList.add("is-hidden");
    }
  });
}

function focusCard(id) {
  const target = document.getElementById(id);
  if (target) {
    target.scrollIntoView({ behavior: "smooth", block: "center" });
  }
}
