import { useEffect, useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import Navbar from "../components/Navbar";

const Dashboard = () => {
  const navigate = useNavigate();

  return (
    <div className="max-w-4xl mx-auto mt-10 p-6">
      <Navbar />
      
      {/* Welcome Section */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-800 mb-2">HRMS Dashboard</h1>
        <p className="text-gray-600">Welcome to the Human Resource Management System</p>
      </div>

      {/* Navigation Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <Link
          to="/apply-leave"
          className="bg-blue-600 text-white p-6 rounded-lg shadow-md hover:bg-blue-700 transition-colors"
        >
          <h3 className="text-xl font-semibold mb-2">Apply for Leave</h3>
          <p className="text-blue-100">Submit a new leave request</p>
        </Link>
        
        <Link
          to="/leave-status"
          className="bg-green-600 text-white p-6 rounded-lg shadow-md hover:bg-green-700 transition-colors"
        >
          <h3 className="text-xl font-semibold mb-2">Leave Status</h3>
          <p className="text-green-100">View your leave requests and status</p>
        </Link>
        
        <Link
          to="/admin-dashboard"
          className="bg-purple-600 text-white p-6 rounded-lg shadow-md hover:bg-purple-700 transition-colors"
        >
          <h3 className="text-xl font-semibold mb-2">Admin Dashboard</h3>
          <p className="text-purple-100">Manage leave requests (Admin only)</p>
        </Link>
      </div>

      {/* Quick Stats */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
        <div className="bg-white p-4 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-700">Leave Management</h3>
          <p className="text-2xl font-bold text-blue-600">Active</p>
        </div>
        
        <div className="bg-white p-4 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-700">Employee Portal</h3>
          <p className="text-2xl font-bold text-green-600">Ready</p>
        </div>
        
        <div className="bg-white p-4 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-700">Admin Panel</h3>
          <p className="text-2xl font-bold text-purple-600">Available</p>
        </div>
        
        <div className="bg-white p-4 rounded-lg shadow">
          <h3 className="text-lg font-semibold text-gray-700">System Status</h3>
          <p className="text-2xl font-bold text-green-600">Online</p>
        </div>
      </div>

      {/* System Information */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-xl font-semibold mb-4">System Features</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <h3 className="font-semibold text-gray-700 mb-2">Employee Features:</h3>
            <ul className="text-gray-600 space-y-1">
              <li>• Apply for leave requests</li>
              <li>• View leave status and history</li>
              <li>• Track leave statistics</li>
              <li>• Real-time status updates</li>
            </ul>
          </div>
          <div>
            <h3 className="font-semibold text-gray-700 mb-2">Admin Features:</h3>
            <ul className="text-gray-600 space-y-1">
              <li>• Review and approve/reject leaves</li>
              <li>• View all employee requests</li>
              <li>• Filter by status</li>
              <li>• Redis cache integration</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
