export default function FileUploader({ label, onChange }) {
  return (
    <div>
      <label className="text-gray-700 font-medium mb-1 block">{label}</label>
      <input
        type="file"
        onChange={(e) => onChange(e.target.files[0])}
        className="block w-full border border-gray-300 rounded-lg p-2 focus:ring-2 focus:ring-indigo-500"
      />
    </div>
  );
}
