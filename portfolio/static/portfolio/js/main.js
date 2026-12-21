/* Interactions du portfolio : langue FR/EN, menu, filtres, fiches, galerie, copie d'e-mail. */
(function () {
  const header = document.querySelector(".site-header");
  const menuButton = document.querySelector(".menu-toggle");
  const nav = document.querySelector("#site-nav");
  const filterGroup = document.querySelector(".filters");
  const filterButtons = Array.from(document.querySelectorAll("[data-filter]"));
  const cards = Array.from(document.querySelectorAll(".project-card"));
  const grid = document.querySelector(".projects-grid");
  const countEl = document.querySelector("#project-count");
  const emptyEl = document.querySelector("#projects-empty");
  const modal = document.querySelector("#modal");
  const modalBody = document.querySelector("#modal-body");
  const dialog = modal.querySelector(".modal-dialog");
  const lightbox = document.querySelector("#lightbox");
  const lightboxImg = document.querySelector("#lightbox-img");
  const lightboxCaption = document.querySelector("#lightbox-caption");
  const toast = document.querySelector("#toast");
  const copyButton = document.querySelector("#copy-email");
  const emailLink = document.querySelector("#email-address");

  let lastFocus = null;
  let toastTimer = 0;

  const LANG_KEY = "gloria-portfolio-lang";
  const langButtons = Array.from(document.querySelectorAll("[data-set-lang]"));
  let currentLang = document.documentElement.lang === "en" ? "en" : "fr";
  let currentFilter = "Tout";

  const MESSAGES = {
    fr: {
      copied: "Email copié",
      copyFailed: "Copie impossible. L'adresse est sélectionnée.",
    },
    en: {
      copied: "Email copied",
      copyFailed: "Copy failed. The address is selected.",
    },
  };

  function translateTree(root, lang) {
    const suffix = lang === "en" ? "en" : "fr";
    root.querySelectorAll("[data-fr]").forEach((element) => {
      const value = element.dataset[suffix];
      if (typeof value === "string" && element.textContent !== value) element.textContent = value;
    });
    ["alt", "aria-label", "content", "title"].forEach((attr) => {
      const key = "data-" + attr + "-" + suffix;
      root.querySelectorAll("[" + key + "]").forEach((element) => {
        element.setAttribute(attr, element.getAttribute(key));
      });
    });
    root.querySelectorAll("[data-href-" + suffix + "]").forEach((element) => {
      element.setAttribute("href", element.getAttribute("data-href-" + suffix));
    });
    root.querySelectorAll("[data-prefix-" + suffix + "]").forEach((element) => {
      const figure = element.closest("figure");
      const caption = figure ? figure.querySelector("figcaption") : null;
      if (caption) element.setAttribute("aria-label", element.getAttribute("data-prefix-" + suffix) + caption.textContent.trim());
    });
  }

  function updateCount() {
    const visible = cards.filter((card) => !card.hidden).length;
    if (currentLang === "en") {
      countEl.textContent = visible + (visible > 1 ? " projects" : " project");
    } else {
      countEl.textContent = visible + (visible > 1 ? " projets" : " projet");
    }
  }

  function rememberLang(lang) {
    try {
      window.localStorage.setItem(LANG_KEY, lang);
    } catch (error) {
      /* stockage indisponible : la langue reste valable pour cette page */
    }
  }

  function updateUrl(lang) {
    if (!window.history || !window.history.replaceState) return;
    try {
      const url = new URL(window.location.href);
      url.searchParams.set("lang", lang);
      window.history.replaceState(window.history.state, "", url.pathname + url.search + url.hash);
    } catch (error) {
      /* URL non modifiable (ex. fichier local) */
    }
  }

  function applyLanguage(lang, options) {
    const settings = options || {};
    currentLang = lang === "en" ? "en" : "fr";
    document.documentElement.lang = currentLang;
    translateTree(document, currentLang);
    document.querySelectorAll("template").forEach((template) => {
      translateTree(template.content, currentLang);
    });
    if (!modal.hidden) translateTree(modalBody, currentLang);
    if (!lightbox.hidden) syncLightbox();
    updateCount();
    langButtons.forEach((button) => {
      button.setAttribute("aria-pressed", button.dataset.setLang === currentLang ? "true" : "false");
    });
    if (settings.remember) rememberLang(currentLang);
    if (settings.updateUrl) updateUrl(currentLang);
    document.documentElement.classList.remove("lang-pending");
  }

  function setMenu(open) {
    nav.classList.toggle("is-open", open);
    menuButton.setAttribute("aria-expanded", open ? "true" : "false");
  }

  function applyFilter(name) {
    filterButtons.forEach((button) => {
      button.setAttribute("aria-checked", button.dataset.filter === name ? "true" : "false");
    });
    let visible = 0;
    cards.forEach((card) => {
      const categories = (card.dataset.categories || "").split("|");
      const show = name === "Tout" || categories.includes(name);
      card.hidden = !show;
      if (show) visible += 1;
    });
    grid.classList.toggle("is-filtered", name !== "Tout");
    currentFilter = name;
    updateCount();
    emptyEl.hidden = visible !== 0;
  }

  function focusable(container) {
    return Array.from(
      container.querySelectorAll('a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])')
    ).filter((element) => !element.closest("[hidden]"));
  }

  function bindGallery(root) {
    const slides = Array.from(root.querySelectorAll(".gallery-slide"));
    if (!slides.length) {
      root._gallery = null;
      return;
    }
    const label = root.querySelector("[data-count]");
    const thumbs = Array.from(root.querySelectorAll("[data-goto]"));
    const navButtons = root.querySelectorAll("[data-prev], [data-next]");
    const api = {
      index: 0,
      slides: slides,
      show: function (next) {
        api.index = (next + slides.length) % slides.length;
        slides.forEach((slide, index) => {
          slide.hidden = index !== api.index;
        });
        thumbs.forEach((thumb, index) => {
          thumb.setAttribute("aria-current", index === api.index ? "true" : "false");
        });
        if (label) label.textContent = (api.index + 1) + " / " + slides.length;
        if (!lightbox.hidden) syncLightbox();
      },
    };
    navButtons.forEach((button) => {
      button.hidden = slides.length < 2;
    });
    root.querySelector("[data-prev]").addEventListener("click", function () {
      api.show(api.index - 1);
    });
    root.querySelector("[data-next]").addEventListener("click", function () {
      api.show(api.index + 1);
    });
    thumbs.forEach((thumb) => {
      thumb.addEventListener("click", function () {
        api.show(Number(thumb.dataset.goto));
      });
    });
    root.querySelectorAll("[data-zoom]").forEach((button) => {
      button.addEventListener("click", openLightbox);
    });

    const stage = root.querySelector("[data-stage]");
    let startX = 0;
    stage.addEventListener("touchstart", function (event) {
      startX = event.changedTouches[0].clientX;
    }, { passive: true });
    stage.addEventListener("touchend", function (event) {
      const delta = event.changedTouches[0].clientX - startX;
      if (delta > 48) api.show(api.index - 1);
      if (delta < -48) api.show(api.index + 1);
    });

    root._gallery = api;
    api.show(0);
  }

  let captureSource = null;

  function syncCaptureLightbox() {
    if (!captureSource) return;
    const image = captureSource.querySelector("img");
    lightboxImg.src = image.currentSrc || image.src;
    lightboxImg.alt = image.alt;
    lightboxImg.width = 1280;
    lightboxImg.height = 800;
    lightboxCaption.textContent =
      currentLang === "en"
        ? captureSource.dataset.captionEn || captureSource.dataset.captionFr || ""
        : captureSource.dataset.captionFr || "";
    lightbox.querySelector("[data-lightbox-prev]").hidden = true;
    lightbox.querySelector("[data-lightbox-next]").hidden = true;
  }

  function openCaptureLightbox(button) {
    captureSource = button;
    syncCaptureLightbox();
    if (!modal.hidden) dialog.inert = true;
    lightbox.hidden = false;
    lightbox.querySelector("[data-lightbox-close]").focus();
  }

  function syncLightbox() {
    if (captureSource) {
      syncCaptureLightbox();
      return;
    }
    const gallery = modalBody._gallery;
    if (!gallery) return;
    const slide = gallery.slides[gallery.index];
    const image = slide.querySelector("img");
    const caption = slide.querySelector("figcaption");
    lightboxImg.src = image.currentSrc || image.src;
    lightboxImg.alt = image.alt;
    lightboxImg.width = image.width || image.naturalWidth;
    lightboxImg.height = image.height || image.naturalHeight;
    lightboxCaption.textContent = caption ? caption.textContent : "";
    const single = gallery.slides.length < 2;
    lightbox.querySelector("[data-lightbox-prev]").hidden = single;
    lightbox.querySelector("[data-lightbox-next]").hidden = single;
  }

  function openLightbox() {
    if (!modalBody._gallery) return;
    syncLightbox();
    dialog.inert = true;
    lightbox.hidden = false;
    lightbox.querySelector("[data-lightbox-close]").focus();
  }

  function closeLightbox(restore) {
    if (lightbox.hidden) return;
    lightbox.hidden = true;
    dialog.inert = false;
    const source = captureSource;
    captureSource = null;
    if (restore === false) return;
    if (source) {
      source.focus();
      return;
    }
    const zoom = modalBody.querySelector(".gallery-slide:not([hidden]) .zoom");
    if (zoom) zoom.focus();
  }

  function openModal(id) {
    const template = document.getElementById("projet-" + id);
    if (!template) return;
    lastFocus = document.activeElement;
    modalBody.replaceChildren(template.content.cloneNode(true));
    const title = modalBody.querySelector("h2");
    if (title) title.id = "modal-title";
    bindGallery(modalBody);
    modal.hidden = false;
    document.body.classList.add("modal-open");
    modal.querySelector(".modal-top [data-close]").focus();
  }

  function closeModal() {
    closeLightbox(false);
    modal.hidden = true;
    modalBody.replaceChildren();
    modalBody._gallery = null;
    document.body.classList.remove("modal-open");
    if (lastFocus && typeof lastFocus.focus === "function") lastFocus.focus();
    lastFocus = null;
  }

  function showToast(message) {
    toast.hidden = false;
    toast.textContent = message;
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () {
      toast.hidden = true;
    }, 2400);
  }

  langButtons.forEach((button) => {
    button.addEventListener("click", function () {
      applyLanguage(button.dataset.setLang, { remember: true, updateUrl: true });
    });
  });

  // Si la langue vient de ?lang=..., on la mémorise aussi.
  try {
    const requested = new URLSearchParams(window.location.search).get("lang");
    if (requested === "en" || requested === "fr") rememberLang(requested);
  } catch (error) {
    /* rien à faire */
  }
  applyLanguage(currentLang);

  menuButton.addEventListener("click", function () {
    setMenu(menuButton.getAttribute("aria-expanded") !== "true");
  });
  nav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", function () {
      setMenu(false);
    });
  });

  filterButtons.forEach((button) => {
    button.addEventListener("click", function () {
      applyFilter(button.dataset.filter);
    });
  });
  filterGroup.addEventListener("keydown", function (event) {
    const keys = ["ArrowRight", "ArrowLeft", "ArrowUp", "ArrowDown"];
    if (!keys.includes(event.key)) return;
    event.preventDefault();
    const current = filterButtons.findIndex((button) => button.getAttribute("aria-checked") === "true");
    const delta = event.key === "ArrowRight" || event.key === "ArrowDown" ? 1 : -1;
    const next = filterButtons[(current + delta + filterButtons.length) % filterButtons.length];
    next.click();
    next.focus();
  });

  grid.addEventListener("click", function (event) {
    const capture = event.target.closest("[data-capture]");
    if (capture) {
      openCaptureLightbox(capture);
      return;
    }
    const opener = event.target.closest("[data-open]");
    if (!opener) return;
    openModal(opener.dataset.open);
  });

  modal.addEventListener("click", function (event) {
    const capture = event.target.closest("[data-capture]");
    if (capture) {
      openCaptureLightbox(capture);
      return;
    }
    if (event.target.closest("[data-close]")) closeModal();
  });

  lightbox.querySelector("[data-lightbox-close]").addEventListener("click", function () {
    closeLightbox();
  });
  lightbox.querySelector("[data-lightbox-prev]").addEventListener("click", function () {
    if (modalBody._gallery) modalBody._gallery.show(modalBody._gallery.index - 1);
  });
  lightbox.querySelector("[data-lightbox-next]").addEventListener("click", function () {
    if (modalBody._gallery) modalBody._gallery.show(modalBody._gallery.index + 1);
  });
  lightbox.addEventListener("click", function (event) {
    if (event.target === lightbox) closeLightbox();
  });

  let lightboxStartX = 0;
  lightbox.querySelector("[data-lightbox-stage]").addEventListener("touchstart", function (event) {
    lightboxStartX = event.changedTouches[0].clientX;
  }, { passive: true });
  lightbox.querySelector("[data-lightbox-stage]").addEventListener("touchend", function (event) {
    if (!modalBody._gallery) return;
    const delta = event.changedTouches[0].clientX - lightboxStartX;
    if (delta > 48) modalBody._gallery.show(modalBody._gallery.index - 1);
    if (delta < -48) modalBody._gallery.show(modalBody._gallery.index + 1);
  });

  copyButton.addEventListener("click", async function () {
    const email = emailLink.dataset.email;
    try {
      await navigator.clipboard.writeText(email);
      showToast(MESSAGES[currentLang].copied);
    } catch (error) {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(emailLink);
      selection.removeAllRanges();
      selection.addRange(range);
      showToast(MESSAGES[currentLang].copyFailed);
    }
  });

  function onScroll() {
    header.classList.toggle("is-stuck", window.scrollY > 8);
  }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
      if (!lightbox.hidden) {
        closeLightbox();
        return;
      }
      if (!modal.hidden) {
        closeModal();
        return;
      }
      if (nav.classList.contains("is-open")) setMenu(false);
      return;
    }

    if (event.key === "Tab") {
      const container = !lightbox.hidden ? lightbox : !modal.hidden ? modal : null;
      if (!container) return;
      const items = focusable(container);
      if (!items.length) return;
      const first = items[0];
      const last = items[items.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
      return;
    }

    if ((event.key === "ArrowRight" || event.key === "ArrowLeft") && !modal.hidden && modalBody._gallery) {
      if (filterGroup.contains(document.activeElement)) return;
      event.preventDefault();
      const delta = event.key === "ArrowRight" ? 1 : -1;
      modalBody._gallery.show(modalBody._gallery.index + delta);
    }
  });

  window.addEventListener("resize", function () {
    if (window.innerWidth >= 860) setMenu(false);
  });
})();
