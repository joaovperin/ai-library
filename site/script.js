(() => {
  // 1. Theme switch (clean-editorial-light <-> midnight-indigo)
  const STORAGE_KEY = "ai-library-theme";
  const root = document.documentElement;
  const themeBtn = document.getElementById("theme-toggle");
  const themeLabel = document.getElementById("theme-toggle-label");
  const themeMeta = document.querySelector('meta[name="theme-color"]');

  const applyTheme = (theme) => {
    const isDark = theme === "dark";
    root.dataset.theme = isDark ? "dark" : "light";
    if (themeBtn) {
      themeBtn.setAttribute("aria-pressed", String(isDark));
      themeBtn.setAttribute("aria-label", isDark ? "Mudar para tema claro" : "Mudar para tema escuro");
    }
    if (themeLabel) {
      themeLabel.textContent = isDark ? "Claro" : "Escuro";
    }
    if (themeMeta) {
      themeMeta.setAttribute("content", isDark ? "#020617" : "#0F766E");
    }
  };

  let savedTheme = null;
  try {
    savedTheme = window.localStorage.getItem(STORAGE_KEY);
  } catch {
    savedTheme = null;
  }

  const initialTheme =
    savedTheme === "dark" || savedTheme === "light"
      ? savedTheme
      : window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches
        ? "dark"
        : "light";

  applyTheme(initialTheme);

  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = root.dataset.theme === "dark" ? "light" : "dark";
      applyTheme(next);
      try {
        window.localStorage.setItem(STORAGE_KEY, next);
      } catch {
        // Ignore storage errors in restricted environments
      }
    });
  }

  // 2. Accordion for agentic prompt
  const promptAccordion = document.getElementById("agent-prompt-accordion");
  const promptTrigger = document.getElementById("agent-prompt-trigger");
  const promptBody = document.getElementById("agent-prompt-body");

  if (promptAccordion && promptTrigger && promptBody) {
    promptTrigger.addEventListener("click", () => {
      const isOpen = promptAccordion.dataset.open === "true";
      const nextOpen = !isOpen;
      promptAccordion.dataset.open = String(nextOpen);
      promptTrigger.setAttribute("aria-expanded", String(nextOpen));
      promptBody.hidden = !nextOpen;
    });
  }

  // 3. Generic copy buttons (Prompt + CLI)
  const copyButtons = document.querySelectorAll("[data-copy-target]");
  copyButtons.forEach((button) => {
    const labelEl = button.querySelector("[data-copy-label]");
    const defaultText = labelEl ? labelEl.textContent : button.textContent;
    const copiedText = button.dataset.copiedText || "Copiado!";
    let timer = null;

    button.addEventListener("click", async () => {
      const targetId = button.dataset.copyTarget;
      const targetEl = targetId ? document.getElementById(targetId) : null;
      const textToCopy = targetEl ? targetEl.textContent.trim() : "";
      if (!textToCopy) {
        return;
      }

      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          await navigator.clipboard.writeText(textToCopy);
        }
        button.classList.add("is-copied");
        if (labelEl) {
          labelEl.textContent = copiedText;
        }
      } catch {
        if (labelEl) {
          labelEl.textContent = "Selecione para copiar";
        }
      }

      if (timer) {
        window.clearTimeout(timer);
      }
      timer = window.setTimeout(() => {
        button.classList.remove("is-copied");
        if (labelEl) {
          labelEl.textContent = defaultText;
        }
      }, 2400);
    });
  });

  // 4. Pix copy button with reveal fallback
  const pixButton = document.getElementById("copy-pix-btn");
  const pixReveal = document.getElementById("pix-reveal");
  const pixLabel = document.getElementById("copy-pix-label");

  if (pixButton && pixReveal && pixLabel) {
    const pixKey = pixButton.dataset.pixKey || "";
    const defaultText = pixLabel.textContent || "Copiar Pix";
    let resetTimer = null;

    pixButton.addEventListener("click", async () => {
      pixReveal.hidden = false;

      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          await navigator.clipboard.writeText(pixKey);
        }
        pixButton.classList.add("is-copied");
        pixLabel.textContent = "Chave Pix copiada!";
      } catch {
        pixLabel.textContent = "Chave Pix exibida abaixo";
      }

      if (resetTimer) {
        window.clearTimeout(resetTimer);
      }

      resetTimer = window.setTimeout(() => {
        pixButton.classList.remove("is-copied");
        pixLabel.textContent = defaultText;
      }, 2600);
    });
  }
})();
