
import { useState } from "react";
import { Link, useNavigate, useLocation } from "react-router-dom";

import { authAPI, setAccessToken } from "../../services/api";


function Login() {

  const navigate = useNavigate();
  const location = useLocation();

  const message = location.state?.message;

  const [formData, setFormData] = useState({
    email: "",
    password: "",
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Update form values
  const handleChange = (event) => {
    setFormData({
      ...formData,
      [event.target.name]: event.target.value,
    });
  };

  // Authenticate user
  const handleSubmit = async (event) => {
    event.preventDefault();

    setLoading(true);
    setError("");

    try {
      const response = await authAPI.login(formData);

      // Store JWT for authenticated API requests
      setAccessToken(response.access_token);

      // Navigate to dashboard without reloading
      navigate("/dashboard", { replace: true });

    } catch (err) {
      setError(err.message);

    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="flex min-h-[80vh] items-center justify-center bg-gray-50 px-4 py-10">

      <div className="w-full max-w-md rounded-lg border border-gray-200 bg-white p-8 shadow-sm">

        <h1 className="text-2xl font-bold text-gray-900">
          Welcome Back
        </h1>

        <p className="mt-2 text-sm text-gray-600">
          Login to manage your IoT projects.
        </p>

        {/* Registration success message */}
        {message && (
          <p className="mt-4 text-sm text-green-600">
            {message}
          </p>
        )}

        <form onSubmit={handleSubmit} className="mt-6 space-y-4">

          <input
            type="email"
            name="email"
            placeholder="Email address"
            value={formData.email}
            onChange={handleChange}
            required
            className="w-full rounded-md border border-gray-300 px-4 py-3 outline-none focus:border-blue-600"
          />

          <input
            type="password"
            name="password"
            placeholder="Password"
            value={formData.password}
            onChange={handleChange}
            required
            className="w-full rounded-md border border-gray-300 px-4 py-3 outline-none focus:border-blue-600"
          />

          {error && (
            <p className="text-sm text-red-600">
              {error}
            </p>
          )}

          <button
            type="submit"
            disabled={loading}
            className="w-full rounded-md bg-blue-600 py-3 font-medium text-white hover:bg-blue-700 disabled:opacity-50"
          >
            {loading ? "Logging in..." : "Login"}
          </button>

        </form>

        <p className="mt-6 text-center text-sm text-gray-600">
          Don't have an account?{" "}
          <Link
            to="/register"
            className="font-medium text-blue-600 hover:underline"
          >
            Register
          </Link>
        </p>

      </div>

    </main>
  );
}

export default Login;
