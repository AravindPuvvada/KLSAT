
import { Link, useNavigate, useLocation } from "react-router-dom";
import { clearAccessToken } from "../../services/api";

function Navbar() {
  const navigate = useNavigate();
  const location = useLocation();

  const isAuthenticated = Boolean(
    sessionStorage.getItem("access_token")
  );

  // Clear session and return to homepage
  const handleLogout = () => {
    clearAccessToken();
    navigate("/", { replace: true });
  };

  return (
    <nav className="w-full border-b border-gray-200 bg-white">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">

        <Link to="/" className="text-xl font-bold text-blue-600">
          KL SAT
        </Link>

        <div className="flex items-center gap-6 text-sm font-medium">

          <Link to="/" className="text-gray-700 hover:text-blue-600">
            Home
          </Link>

          {isAuthenticated ? (
            <>
              <Link
                to="/dashboard"
                className="text-gray-700 hover:text-blue-600"
              >
                Dashboard
              </Link>

              <button
                onClick={handleLogout}
                className="rounded-md bg-red-600 px-4 py-2 text-white hover:bg-red-700"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link
                to="/login"
                className="text-gray-700 hover:text-blue-600"
              >
                Login
              </Link>

              <Link
                to="/register"
                className="rounded-md bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"
              >
                Register
              </Link>
            </>
          )}

        </div>
      </div>
    </nav>
  );
}

export default Navbar;
