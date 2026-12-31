(function () {
  "use strict";

  const grid = document.getElementById("project-grid");
  const filters = Array.from(document.querySelectorAll("[data-filter]"));

  function appendLink(parent, label, url) {
    const link = document.createElement("a");
    link.textContent = label;
    link.href = url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    parent.appendChild(link);
  }

  function appendMeta(parent, label, value) {
    const item = document.createElement("p");
    const strong = document.createElement("strong");
    strong.textContent = label + ": ";
    item.appendChild(strong);
    item.append(value);
    parent.appendChild(item);
  }

  function renderProject(project) {
    const article = document.createElement("article");
    article.className = "project";
    article.dataset.area = project.area;

    const title = document.createElement("h2");
    title.textContent = project.title;
    article.appendChild(title);

    appendMeta(article, "Ciclo de vida", project.lifecycle);
    appendMeta(article, "Estado", project.demo.status);

    const links = document.createElement("div");
    links.className = "project-links";
    appendLink(links, "Diploma", project.diploma.url);
    appendLink(links, "Repositorio", project.repository.url);
    appendLink(links, "Demo", project.demo.url);
    appendLink(links, "README", project.documentation.readmeUrl);
    appendLink(links, "SECURITY", project.documentation.securityUrl);
    article.appendChild(links);

    if (project.limitations.length) {
      const limitations = document.createElement("p");
      limitations.className = "limitations";
      limitations.textContent = "Limitaciones: " + project.limitations.join(" ");
      article.appendChild(limitations);
    }

    return article;
  }

  function applyFilter(area) {
    filters.forEach((button) => {
      const active = button.dataset.filter === area;
      button.classList.toggle("is-active", active);
      button.setAttribute("aria-pressed", String(active));
    });
    Array.from(grid.children).forEach((card) => {
      card.hidden = area !== "all" && card.dataset.area !== area;
    });
  }

  filters.forEach((button) => {
    button.addEventListener("click", () => applyFilter(button.dataset.filter));
  });

  fetch("projects.json", { cache: "no-store" })
    .then((response) => {
      if (!response.ok) throw new Error("No se pudo cargar projects.json");
      return response.json();
    })
    .then((manifest) => {
      manifest.projects.forEach((project) => grid.appendChild(renderProject(project)));
      applyFilter("all");
    })
    .catch((error) => {
      const message = document.createElement("p");
      message.className = "load-error";
      message.textContent = error.message;
      grid.appendChild(message);
    });
})();
