registerFeatureButton("Key Insights", "#059669", async (btn) => {
  if (!window.currentFile) return;
  setStatus("Extracting insights...");
  btn.disabled = true;
  const box = createResultBox("insights-box");
  box.style.display = "none";
  try {
    const res = await apiPost("insights", window.currentFile);
    const data = await res.json();
    box.innerHTML = `
      <h2>Key Insights</h2>
      <p style="color:#888; font-size:13px; margin-bottom:12px;">Theme: ${data.stats.dominant_theme} · ${data.stats.total_slides} slides</p>
      <div>${data.insights.map(i => `
        <div class="insight-item">
          <span class="insight-badge badge-${i.type}">${i.type}</span>
          ${i.text}
          <span style="color:#bbb; font-size:12px; margin-left:8px;">slide ${i.slide}</span>
        </div>`).join("")}
      </div>`;
    box.style.display = "block";
    setStatus("Done.");
  } catch (err) {
    setStatus("Error: " + err.message);
  } finally {
    btn.disabled = false;
  }
});
