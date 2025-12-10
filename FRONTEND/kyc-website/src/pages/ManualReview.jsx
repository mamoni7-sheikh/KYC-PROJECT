import { useParams } from "react-router-dom";

export default function ManualReview() {
  const { id } = useParams();

  return (
    <div className="flex justify-center py-10 px-4">
      <div className="bg-white shadow-lg rounded-xl p-8 w-full max-w-4xl">

        <h2 className="text-2xl font-bold text-gray-800 mb-6">
          Manual Review — {id}
        </h2>

        <p className="text-gray-600 mb-6">
          Below are the extracted document images, OCR text, and matching results.
        </p>

        {/* Placeholder for documents */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-gray-200 h-40 rounded-lg flex items-center justify-center text-gray-500">
            Document Front Preview
          </div>

          <div className="bg-gray-200 h-40 rounded-lg flex items-center justify-center text-gray-500">
            Document Back Preview
          </div>

          <div className="bg-gray-200 h-40 rounded-lg flex items-center justify-center text-gray-500">
            Selfie Preview
          </div>
        </div>

        {/* Action Buttons */}
        <div className="flex gap-4">
          <button className="bg-green-600 text-white px-5 py-3 rounded-lg font-semibold hover:bg-green-700">
            Approve
          </button>

          <button className="bg-red-600 text-white px-5 py-3 rounded-lg font-semibold hover:bg-red-700">
            Reject
          </button>

          <button className="bg-yellow-500 text-white px-5 py-3 rounded-lg font-semibold hover:bg-yellow-600">
            Request Reupload
          </button>
        </div>

      </div>
    </div>
  );
}
