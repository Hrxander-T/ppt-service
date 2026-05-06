registerFeatureButton("Summarize", "#0891b2", async (btn) => {
  if (!window.currentFile) return;
  setStatus("Summarizing...");
  btn.disabled = true;
  const box = createResultBox("summary-box");
  box.style.display = "none";
  try {
    const res = await apiPost("summarize", window.currentFile);
    const data = await res.json();
    box.innerHTML = `
      <h2>Topic</h2><p>${data.topic}</p><br>
      <h2>Summary</h2><p>${data.summary}</p><br>
      <h2>Key Takeaways</h2>
      <ul>${data.takeaways.map(t => `<li>${t}</li>`).join("")}</ul>`;
    box.style.display = "block";
    setStatus("Done.");
  } catch (err) {
    setStatus("Error: " + err.message);
  } finally {
    btn.disabled = false;
  }
});
