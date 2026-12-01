(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  const intro = $(".intro");
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const dismiss = () => {
    if (!intro) return;
    intro.hidden = true;
    sessionStorage.setItem("aos-intro", "1");
  };
  if (intro) {
    if (reduce || sessionStorage.getItem("aos-intro") === "1") dismiss();
    else {
      intro.addEventListener("click", dismiss);
      intro.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === "Escape" || e.key === " ") dismiss(); });
      window.setTimeout(dismiss, 2800);
    }
  }

  const burger = $(".nav-burger");
  const menu = $(".nav-menu");
  if (burger && menu) {
    const close = () => { menu.hidden = true; burger.setAttribute("aria-expanded", "false"); };
    burger.addEventListener("click", () => {
      const open = menu.hidden;
      menu.hidden = !open;
      burger.setAttribute("aria-expanded", String(open));
    });
    menu.addEventListener("click", (e) => { if (e.target.closest("a")) close(); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });
  }

  const bar = $(".progress > span");
  if (bar) {
    const tick = () => {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.width = (max > 0 ? (window.scrollY / max) * 100 : 0) + "%";
    };
    window.addEventListener("scroll", tick, { passive: true });
    tick();
  }

  const demo = $(".demo button");
  if (demo) demo.addEventListener("click", () => $(".demo")?.remove());

  if (!reduce && "IntersectionObserver" in window) {
    const io = new IntersectionObserver((ents) => {
      ents.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    $$("[data-r]").forEach((el) => io.observe(el));
  } else {
    $$("[data-r]").forEach((el) => el.classList.add("is-in"));
  }

  const pad = $(".keypad");
  if (pad) {
    const keys = $$(".key", pad);
    const screen = $(".keypad .screen");
    const sequence = ["2", "6", "3", "9"]; // ANDY
    let i = 0;
    const light = (d) => {
      keys.forEach((k) => k.classList.toggle("is-lit", k.dataset.d === d));
    };
    const step = () => {
      if (!pad.isConnected) return;
      const d = sequence[i % sequence.length];
      light(d);
      if (screen) {
        const shown = "ANDY".slice(0, (i % 4) + 1);
        screen.textContent = "(904) 281-" + shown;
      }
      i += 1;
    };
    if (!reduce) {
      step();
      window.setInterval(step, 700);
    } else if (screen) {
      screen.textContent = "(904) 281-ANDY";
    }
    keys.forEach((k) => {
      k.addEventListener("click", () => {
        light(k.dataset.d);
        if (screen) screen.textContent = "Pressed " + (k.querySelector("small")?.textContent || k.dataset.d);
      });
    });
  }

  const form = $("form[data-consult]");
  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const fd = new FormData(form);
      const name = (fd.get("name") || "").toString().trim();
      const phone = (fd.get("phone") || "").toString().trim();
      const email = (fd.get("email") || "").toString().trim();
      const matter = (fd.get("matter") || "").toString().trim();
      const note = (fd.get("note") || "").toString().trim();
      const kinds = fd.getAll("kind").join(", ");
      const lines = [
        "Consultation request from the RGWebD demo site.",
        "Name: " + name,
        "Phone: " + phone,
        "Email: " + email,
        "Preferred: " + matter,
        "Area: " + kinds,
        "",
        note,
      ];
      const href = "mailto:snoberlaw@gmail.com?subject=" +
        encodeURIComponent("Consultation request") +
        "&body=" + encodeURIComponent(lines.join("\n"));
      window.location.href = href;
    });
  }

  const year = $("[data-year]");
  if (year) year.textContent = String(new Date().getFullYear());
})();
