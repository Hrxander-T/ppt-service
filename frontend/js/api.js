const API = "http://localhost:8000";

async function apiPost(endpoint, file) {
  const formData = new FormData();
  formData.append("file", file);
  const res = await fetch(`${API}/${endpoint}`, { method: "POST", body: formData });
  if (!res.ok) throw new Error(`Server error: ${res.status}`);
  return res;
}
