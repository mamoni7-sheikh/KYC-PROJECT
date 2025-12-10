import { useState } from "react";
import { submitKYC } from "../services/api";

export default function UploadPage() {
  const [loading, setLoading] = useState(false);
  const [successId, setSuccessId] = useState(null);

  const [name, setName] = useState("");
  const [idNumber, setIdNumber] = useState("");
  const [docType, setDocType] = useState("Aadhaar");

  const [docFront, setDocFront] = useState(null);
  const [docBack, setDocBack] = useState(null);
  const [selfie, setSelfie] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    const formData = new FormData();
    formData.append("name", name);
    formData.append("id_number", idNumber);
    formData.append("document_type", docType);
    formData.append("document_front", docFront);
    formData.append("document_back", docBack);
    formData.append("selfie", selfie);

    try {
      const result = await submitKYC(formData);
      setSuccessId(result.submission_id);
    } catch (err) {
      alert("Upload failed");
    }

    setLoading(false);
  };

  if (successId) {
    return (
      <div className="p-10 text-center">
        <h1 className="text-3xl font-bold text-green-600">KYC Submitted!</h1>
        <p>Your submission ID:</p>
        <p className="text-xl font-bold">{successId}</p>
        <p>Use this ID to check your status.</p>
      </div>
    );
  }

  return (
    <div className="flex justify-center px-4 py-10">
      <div className="bg-white shadow-xl rounded-2xl p-10 w-full max-w-2xl">
        <h1 className="text-3xl font-bold mb-6">KYC Verification</h1>

        <form onSubmit={handleSubmit} className="space-y-6">

          <input placeholder="Full Name"
            className="border p-3 w-full"
            onChange={(e) => setName(e.target.value)}
          />

          <input placeholder="ID Number"
            className="border p-3 w-full"
            onChange={(e) => setIdNumber(e.target.value)}
          />

          <select className="border p-3 w-full"
            onChange={(e) => setDocType(e.target.value)}
          >
            <option>Aadhaar</option>
            <option>PAN</option>
          </select>

          {/* Uploads */}
          <input type="file" onChange={(e) => setDocFront(e.target.files[0])} />
          <input type="file" onChange={(e) => setDocBack(e.target.files[0])} />
          <input type="file" onChange={(e) => setSelfie(e.target.files[0])} />

          <button
            className="bg-indigo-600 text-white p-3 rounded w-full"
            disabled={loading}
          >
            {loading ? "Uploading..." : "Submit KYC"}
          </button>

        </form>
      </div>
    </div>
  );
}
