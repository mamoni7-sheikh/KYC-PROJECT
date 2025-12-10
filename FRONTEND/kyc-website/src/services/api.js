const API_BASE = "http://127.0.0.1:8000";

export async function submitKYC(formData) {
  const res = await fetch(`${API_BASE}/submit_kyc`, {
    method: "POST",
    body: formData,
  });
  return res.json();
}

export async function getKYCStatus(id) {
  const res = await fetch(`${API_BASE}/kyc_status/${id}`);
  return res.json();
}
