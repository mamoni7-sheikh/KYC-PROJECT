export default function SuccessMessage({ title, message }) {
  return (
    <div className="bg-green-100 border border-green-400 rounded-lg p-6 text-center">
      <h2 className="text-2xl font-bold text-green-700 mb-2">{title}</h2>
      <p className="text-green-700">{message}</p>
    </div>
  );
}
