// Interactions légères : bascule BUT 1 / BUT 2, visionneuse d'images, menu actif, apparitions.
document.documentElement.classList.add("js");

// Onglets d'année (BUT 1, BUT 2, BUT 3) avec navigation au clavier
const onglets = [...document.querySelectorAll('.onglets [role="tab"]')];
function choisirAnnee(btn, focus) {
  onglets.forEach((b) => {
    const actif = b === btn;
    b.setAttribute("aria-selected", String(actif));
    b.tabIndex = actif ? 0 : -1;
    document.getElementById(b.getAttribute("aria-controls")).hidden = !actif;
  });
  if (focus) btn.focus();
}
onglets.forEach((b, i) => {
  b.addEventListener("click", () => {
    choisirAnnee(b);
    // Si on avait défilé loin dans l'année précédente, on remonte au début de la nouvelle
    const panneau = document.getElementById(b.getAttribute("aria-controls"));
    const onglet = document.querySelector(".onglets");
    const haut = panneau.getBoundingClientRect().top - onglet.offsetHeight - 80;
    if (haut < 0) scrollBy({ top: haut, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  });
  b.addEventListener("keydown", (ev) => {
    const pas = { ArrowRight: 1, ArrowLeft: -1 }[ev.key];
    if (pas) { ev.preventDefault(); choisirAnnee(onglets[(i + pas + onglets.length) % onglets.length], true); }
  });
});
// Un lien vers une compétence d'un onglet caché ouvre d'abord le bon onglet
function suivreAncre() {
  const cible = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  const panneau = cible && cible.closest(".panneau");
  if (panneau && panneau.hidden) {
    choisirAnnee(document.getElementById(panneau.getAttribute("aria-labelledby")));
    cible.scrollIntoView();
  }
}
addEventListener("hashchange", suivreAncre);
suivreAncre();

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
