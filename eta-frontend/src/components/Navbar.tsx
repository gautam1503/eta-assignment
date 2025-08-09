import "./Navbar.css"  
import { Link, useNavigate } from "react-router-dom";

const Navbar = () => {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("accessToken");
    localStorage.removeItem("refreshToken");
    navigate("/login");
  };

  return (
    <nav className="navbar">
      <h1 className="text-3xl font-bold tracking-wider text-yellow-300">
        <Link to="/dashboard">HRMS System</Link>
      </h1>

      <div className="flex items-center gap-8 text-lg">
        <Link
          to="/dashboard"
          className="hover:text-yellow-400 transition duration-300"
        >
          Dashboard
        </Link>
        <Link
          to="/apply-leave"
          className="hover:text-yellow-400 transition duration-300"
        >
          Apply Leave
        </Link>
        <Link
          to="/leave-status"
          className="hover:text-yellow-400 transition duration-300"
        >
          Leave Status
        </Link>
        <Link
          to="/admin-dashboard"
          className="hover:text-yellow-400 transition duration-300"
        >
          Admin Panel
        </Link>
        <button
          onClick={handleLogout}
          className="logout-btn"
        >
          Logout
        </button>
      </div>
    </nav>
  );
};

export default Navbar;
