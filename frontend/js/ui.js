const dropZone = document.getElementById("drop-zone");
const fileInput = document.getElementById("file-input");
const status = document.getElementById("status");
const actionsEl = document.getElementById("actions");

window.currentFile = null;

function setStatus(msg) { status.textContent = msg; }

function setFile(file) {
  if (!file || !file.name.endsWith(".pptx")) {
    setStatus("Please upload a .pptx file.");
    return;
  }
  window.currentFile = file;
  dropZone.textContent = `✓ ${file.name}`;
  dropZone.classList.add("has-file");
  setStatus("");
  document.querySelectorAll(".feature-btn").forEach(b => b.disabled = false);
}

function registerFeatureButton(label, color, onClick) {
  const btn = document.createElement("button");
  btn.textContent = label;
  btn.className = "feature-btn";
  btn.style.background = color;
  btn.style.color = "white";
  btn.disabled = true;
  btn.addEventListener("click", () => onClick(btn));
  actionsEl.appendChild(btn);
  return btn;
}

function createResultBox(id) {
  const existing = document.getElementById(id);
  if (existing) return existing;
  const box = document.createElement("div");
  box.id = id;
  box.className = "result-box";
  document.getElementById("results").appendChild(box);
  return box;
}

document.addEventListener("dragover", e => e.preventDefault());
document.addEventListener("drop", e => e.preventDefault());
dropZone.addEventListener("dragenter", e => e.preventDefault());
dropZone.addEventListener("dragover", e => { e.preventDefault(); dropZone.classList.add("dragover"); });
dropZone.addEventListener("dragleave", () => dropZone.classList.remove("dragover"));
dropZone.addEventListener("drop", e => { e.preventDefault(); dropZone.classList.remove("dragover"); setFile(e.dataTransfer.files[0]); });
dropZone.addEventListener("click", () => fileInput.click());
fileInput.addEventListener("change", () => setFile(fileInput.files[0]));
