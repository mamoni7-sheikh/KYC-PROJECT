import { Link } from "react-router-dom";

export default function AdminDashboard() {
  const data = [
    { id: "101", name: "Rahul Sharma", status: "SUBMITTED" },
    { id: "102", name: "Priya Singh", status: "PROCESSING" },
    { id: "103", name: "Amit Verma", status: "MANUAL_REVIEW" },
  ];

  return (
    <div className="flex justify-center px-4 py-10">
      <div className="w-full max-w-5xl">

        <h1 className="text-3xl font-bold text-gray-900 mb-8">Admin Dashboard</h1>

        {/* Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-10">
          <MetricCard label="Total Submissions" value="120" color="indigo" />
          <MetricCard label="Completed" value="90" color="green" />
          <MetricCard label="Pending Review" value="30" color="yellow" />
        </div>

        {/* Table */}
        <div className="bg-white shadow-xl rounded-2xl p-6">
          <table className="w-full text-left">
            <thead>
              <tr className="border-b">
                <th className="py-3">ID</th>
                <th>Name</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>

            <tbody>
              {data.map((row) => (
                <tr key={row.id} className="border-b">
                  <td className="py-3">{row.id}</td>
                  <td>{row.name}</td>
                  <td>{row.status}</td>
                  <td>
                    <Link to={`/admin/review/${row.id}`} className="text-indigo-600 underline">
                      Review
                    </Link>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

      </div>
    </div>
  );
}

function MetricCard({ label, value, color }) {
  const colors = {
    indigo: "bg-indigo-100 text-indigo-700",
    green: "bg-green-100 text-green-700",
    yellow: "bg-yellow-100 text-yellow-700",
  };

  return (
    <div className={`shadow rounded-2xl p-6 ${colors[color]}`}>
      <p className="text-sm">{label}</p>
      <h2 className="text-3xl font-bold">{value}</h2>
    </div>
  );
}
