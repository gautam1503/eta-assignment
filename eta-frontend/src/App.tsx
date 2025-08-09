import { BrowserRouter, Routes, Route } from "react-router-dom";
import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
import Register from "./pages/Register";
import PrivateRoute from "./components/PrivateRoute";
import ApplyLeave from "./pages/ApplyLeave";
import LeaveStatus from "./pages/LeaveStatus";
import AdminDashboard from "./pages/AdminDashboard";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route
          path="/dashboard"
          element={<PrivateRoute><Dashboard /></PrivateRoute>}
        />
        <Route path="/" element={<Register />} />
        
        {/* HRMS Routes */}
        <Route
          path="/apply-leave"
          element={<PrivateRoute><ApplyLeave /></PrivateRoute>}
        />
        <Route
          path="/leave-status"
          element={<PrivateRoute><LeaveStatus /></PrivateRoute>}
        />
        <Route
          path="/admin-dashboard"
          element={<PrivateRoute><AdminDashboard /></PrivateRoute>}
        />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
