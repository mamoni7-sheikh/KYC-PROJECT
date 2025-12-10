import { useState } from "react";
import { getKYCStatus } from "../services/api";

export default function StatusPage() {
  const [id, setId] = useState("");
  const [status, setStatus] = useState(null);

  const fetchStatus = async () => {
    const res = await getKYCStatus(id);
    setStatus(res);
  };

  return (
    <div className="p-10">
      <h1 className="text-3xl font-bold">Check KYC Status</h1>

      <input
        className="border p-3 w-full mt-4"
        placeholder="Enter Submission ID"
        onChange={(e) => setId(e.target.value)}
      />

      <button
        className="bg-blue-600 text-white p-3 rounded mt-4"
        onClick={fetchStatus}
      >
        Check
      </button>

      {status && (
        <div className="mt-6 p-5 bg-gray-100 rounded">
          <p>Status: {status.status}</p>
          <p>OCR Result: {status.ocr_result}</p>
          <p>Face Match: {status.face_match}</p>
          <p>Liveness: {status.liveness}</p>
        </div>
      )}
    </div>
  );
}
