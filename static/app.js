const $ = (id) => document.getElementById(id);
let toastTimer;

function toast(message) {
  const el = $("toast");
  el.textContent = message;
  el.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove("show"), 3600);
}

function setActiveTab(tabName) {
  document.querySelectorAll(".nav-item[data-tab]").forEach((button) => {
    button.classList.toggle("active", button.dataset.tab === tabName);
  });
  document.querySelectorAll(".tab-panel").forEach((panel) => {
    panel.classList.toggle("active", panel.id === tabName);
  });
  const activeButton = document.querySelector(`.nav-item[data-tab="${tabName}"]`);
  const sectionName = activeButton?.querySelector("span:not(.nav-icon)")?.textContent.trim();
  if ($("currentSection")) $("currentSection").textContent = sectionName || "Workspace";
  if (tabName === "gallery") loadGallery();
  window.scrollTo({ top: 0, behavior: "smooth" });
}

document.querySelectorAll(".nav-item[data-tab]").forEach((button) => {
  button.addEventListener("click", () => setActiveTab(button.dataset.tab));
});

$("prompt").addEventListener("input", () => {
  // Match the Flask API prompt limit.
  $("promptCount").textContent = `${$("prompt").value.length} / 2048`;
});

async function jsonPost(url, data) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || "Request failed");
  return result;
}

async function formPost(url, form) {
  const response = await fetch(url, { method: "POST", body: form });
  const result = await response.json();
  if (!response.ok) throw new Error(result.error || "Request failed");
  return result;
}

function setBusy(button, busy, label) {
  if (busy) {
    button.dataset.originalHtml = button.innerHTML;
    button.disabled = true;
    button.innerHTML = `<span class="button-spark">✧</span><span>${label}</span><span class="button-arrow">…</span>`;
  } else {
    button.disabled = false;
    if (button.dataset.originalHtml) button.innerHTML = button.dataset.originalHtml;
  }
}

function showResult(targetId, filename, statusText) {
  const target = $(targetId);
  const image = document.createElement("img");
  image.src = `/generated/${encodeURIComponent(filename)}?v=${Date.now()}`;
  image.alt = "AI generated result";
  target.replaceChildren(image);
  if (targetId === "preview") {
    $("previewStatus").innerHTML = '<i class="footer-dot"></i> ' + (statusText || "Generated successfully");
    $("downloadLink").href = `/generated/${encodeURIComponent(filename)}`;
    $("downloadLink").classList.remove("hidden");
  }
}

$("enhance").addEventListener("click", async () => {
  const button = $("enhance");
  if (!$("prompt").value.trim()) return toast("Type an idea before enhancing the prompt.");
  button.disabled = true;
  try {
    const result = await jsonPost("/api/enhance-prompt", { prompt: $("prompt").value });
    $("prompt").value = result.prompt;
    $("prompt").dispatchEvent(new Event("input"));
    toast("Prompt enhanced successfully");
  } catch (error) {
    toast(error.message);
  } finally {
    button.disabled = false;
  }
});

$("generateBtn").addEventListener("click", async () => {
  const button = $("generateBtn");
  const prompt = $("prompt").value.trim();
  if (!prompt) return toast("Enter a prompt first.");
  setBusy(button, true, "Creating your artwork");
  $("previewStatus").innerHTML = '<i class="footer-dot"></i> AI is creating your image…';
  try {
    const result = await jsonPost("/api/generate", {
      prompt,
      style: $("style").value,
      size: $("size").value,
    });
    showResult("preview", result.filename, "Your artwork is ready");
    toast("Your image is ready ✨");
  } catch (error) {
    $("previewStatus").innerHTML = '<i class="footer-dot"></i> Generation failed';
    toast(error.message);
  } finally {
    setBusy(button, false);
  }
});

$("editBtn").addEventListener("click", async () => {
  const button = $("editBtn");
  const file = $("editFile").files[0];
  const prompt = $("editPrompt").value.trim();
  if (!file) return toast("Choose an image to edit.");
  if (!prompt) return toast("Describe the change you want to make.");
  if (!file.type.startsWith("image/")) return toast("Please select a valid image file.");
  setBusy(button, true, "Transforming your image");
  try {
    const form = new FormData();
    form.append("image", file);
    form.append("prompt", prompt);
    const result = await formPost("/api/edit", form);
    showResult("editPreview", result.filename);
    toast("Image transformed successfully ✨");
  } catch (error) {
    toast(error.message);
  } finally {
    setBusy(button, false);
  }
});

async function loadGallery() {
  const grid = $("galleryGrid");
  grid.innerHTML = '<div class="gallery-loading">Gathering your creations…</div>';
  try {
    const response = await fetch("/api/gallery");
    if (!response.ok) throw new Error("Could not load gallery");
    const data = await response.json();
    grid.replaceChildren();
    if (!data.items?.length) {
      const empty = document.createElement("div");
      empty.className = "gallery-empty";
      empty.textContent = "Your gallery is empty. Create your first AI image to see it here.";
      grid.appendChild(empty);
      return;
    }
    data.items.forEach((item, index) => {
      const card = document.createElement("article");
      card.className = "gallery-item";
      card.style.animationDelay = `${Math.min(index * 45, 350)}ms`;
      const link = document.createElement("a");
      link.href = `/generated/${encodeURIComponent(item.filename)}`;
      link.target = "_blank";
      link.rel = "noopener";
      const image = document.createElement("img");
      image.src = link.href;
      image.alt = item.operation || "Saved AI artwork";
      image.loading = "lazy";
      link.appendChild(image);
      const meta = document.createElement("div");
      const title = document.createElement("b");
      title.textContent = item.operation || "AI artwork";
      const date = document.createElement("small");
      date.textContent = item.created_at || "Saved locally";
      meta.append(title, date);
      card.append(link, meta);
      grid.appendChild(card);
    });
  } catch (error) {
    grid.innerHTML = '<div class="gallery-empty">Could not load your gallery. Please refresh and try again.</div>';
    toast(error.message);
  }
}

$("refreshGallery").addEventListener("click", loadGallery);
