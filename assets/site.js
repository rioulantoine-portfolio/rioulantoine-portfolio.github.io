// Interactions légères : bascule BUT 1 / BUT 2, visionneuse d'images, menu actif, apparitions.
document.documentElement.classList.add("js");

// Bascule d'année dans chaque compétence
document.querySelectorAll(".comp").forEach((comp) => {
  const boutons = comp.querySelectorAll(".bascule button");
  boutons.forEach((b) => {
    b.addEventListener("click", () => {
      boutons.forEach((x) => x.setAttribute("aria-selected", String(x === b)));
      comp.querySelectorAll(".annee").forEach((a) => { a.hidden = a.dataset.annee !== b.dataset.annee; });
    });
  });
});

// Visionneuse
const vis = document.querySelector(".visionneuse");
if (vis && typeof vis.showModal === "function") {
  const img = vis.querySelector("img");
  const leg = vis.querySelector("p");
  document.addEventListener("click", (ev) => {
    const z = ev.target.closest(".zoom");
    if (!z) return;
    img.src = z.dataset.src;
    img.alt = z.dataset.legende || "";
    leg.textContent = z.dataset.legende || "";
    vis.showModal();
  });
  vis.querySelector(".fermer").addEventListener("click", () => vis.close());
  vis.addEventListener("click", (ev) => { if (ev.target === vis) vis.close(); });
} else {
  // Navigateurs sans <dialog> : on ouvre l'image dans un nouvel onglet
  document.addEventListener("click", (ev) => {
    const z = ev.target.closest(".zoom");
    if (z) window.open(z.dataset.src, "_blank", "noopener");
  });
}

// Lien de menu actif selon la section visible
const liens = new Map([...document.querySelectorAll(".barre nav a")].map((a) => [a.getAttribute("href").slice(1), a]));
const obsMenu = new IntersectionObserver((entrees) => {
  entrees.forEach((en) => {
    if (en.isIntersecting) {
      liens.forEach((a) => a.classList.remove("actif"));
      liens.get(en.target.id)?.classList.add("actif");
    }
  });
}, { rootMargin: "-45% 0px -50% 0px" });
liens.forEach((_, id) => { const s = document.getElementById(id); if (s) obsMenu.observe(s); });

// Apparitions douces
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const cibles = document.querySelectorAll(".section-tete, .comp, .carte, .mission, .frise li, .biblio-item");
  const obs = new IntersectionObserver((entrees) => {
    entrees.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("vu"); obs.unobserve(en.target); } });
  }, { rootMargin: "0px 0px -8% 0px" });
  cibles.forEach((c) => { c.classList.add("apparait"); obs.observe(c); });
}
