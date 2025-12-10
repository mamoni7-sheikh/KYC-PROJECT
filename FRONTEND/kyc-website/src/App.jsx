import { Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import UploadPage from "./pages/UploadPage";
import StatusPage from "./pages/StatusPage";
import AdminDashboard from "./pages/AdminDashboard";
import ManualReview from "./pages/ManualReview";

export default function App() {
  return (
    <div className="bg-gray-100 min-h-screen">
      {/* Top Navigation */}
      <Navbar />

      {/* Page Content */}
      <div className="container mx-auto px-4 py-6">
        <Routes>
          <Route path="/" element={<UploadPage />} />
          <Route path="/status" element={<StatusPage />} />
          <Route path="/admin" element={<AdminDashboard />} />
          <Route path="/admin/review/:id" element={<ManualReview />} />
        </Routes>
      </div>
    </div>
  );
}
