registerFeatureButton("Export ZIP", "#4f46e5", async (btn) => {
  if (!window.currentFile) return;
  setStatus("Building ZIP...");
  btn.disabled = true;
  try {
    const res = await apiPost("export", window.currentFile);
    const blob = await res.blob();
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "extracted.zip";
    a.click();
    URL.revokeObjectURL(a.href);
    setStatus("ZIP downloaded.");
  } catch (err) {
    setStatus("Error: " + err.message);
  } finally {
    btn.disabled = false;
  }
});
