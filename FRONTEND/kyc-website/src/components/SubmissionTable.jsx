import { Link } from "react-router-dom";

export default function SubmissionTable({ rows }) {
  if (!rows?.length)
    return <div className="text-gray-500 p-4">No submissions found.</div>;

  return (
    <table className="w-full border-collapse">
      <thead>
        <tr className="bg-gray-200 text-left">
          <th className="p-3">ID</th>
          <th className="p-3">Name</th>
          <th className="p-3">Status</th>
          <th className="p-3">Action</th>
        </tr>
      </thead>

      <tbody>
        {rows.map((item) => (
          <tr key={item.id} className="border-b">
            <td className="p-3">{item.id}</td>
            <td className="p-3">{item.name}</td>
            <td className="p-3">{item.status}</td>
            <td className="p-3">
              <Link
                className="text-indigo-600 hover:underline"
                to={`/admin/review/${item.id}`}
              >
                Review
              </Link>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
