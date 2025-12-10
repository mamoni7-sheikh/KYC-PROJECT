import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav className="bg-white shadow-md py-3">
      <div className="container mx-auto flex justify-between items-center px-6">
        <h1 className="text-2xl font-bold text-indigo-600">KYC Platform</h1>

        <div className="space-x-6 text-lg font-medium">
          <Link to="/" className="hover:text-indigo-600">Upload</Link>
          <Link to="/status" className="hover:text-indigo-600">Status</Link>
          <Link to="/admin" className="hover:text-indigo-600">Admin</Link>
        </div>
      </div>
    </nav>
  );
}
