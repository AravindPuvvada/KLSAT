
import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import { authAPI } from "../../services/api";


function Register() {

  const navigate = useNavigate();

  const [formData, setFormData] = useState({
    email: "",
    password: "",
    phone_number: "",
    gender: "",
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

  // Submit registration details
  const handleSubmit = async (event) => {
    event.preventDefault();

    setLoading(true);
    setError("");

    try {
      await authAPI.register(formData);

      // Redirect to login after successful registration
      navigate("/login", {
        replace: true,
        state: {
          message: "Registration successful! Please login.",
        },
      });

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
          Create Account
        </h1>

        <p className="mt-2 text-sm text-gray-600">
          Register to start managing your IoT projects.
        </p>

        <form onSubmit={handleSubmit} className="mt-6 space-y-4">

          <input
            type="email"
            name="email"
            placeholder="Email address"
            value={formData.email}
            onChange={handleChange}
            required
            maxLength={255}
            className="w-full rounded-md border border-gray-300 px-4 py-3 outline-none focus:border-blue-600"
          />

          <input
            type="password"
            name="password"
            placeholder="Password"
            value={formData.password}
            onChange={handleChange}
            required
            minLength={8}
            maxLength={128}
            className="w-full rounded-md border border-gray-300 px-4 py-3 outline-none focus:border-blue-600"
          />

          <input
            type="tel"
            name="phone_number"
            placeholder="Phone number"
            value={formData.phone_number}
            onChange={handleChange}
            maxLength={20}
            className="w-full rounded-md border border-gray-300 px-4 py-3 outline-none focus:border-blue-600"
          />

          <select
            name="gender"
            value={formData.gender}
            onChange={handleChange}
            className="w-full rounded-md border border-gray-300 bg-white px-4 py-3 outline-none focus:border-blue-600"
          >
            <option value="">Select gender (optional)</option>
            <option value="Male">Male</option>
            <option value="Female">Female</option>
            <option value="Other">Other</option>
            <option value="Prefer not to say">Prefer not to say</option>
          </select>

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
            {loading ? "Creating account..." : "Register"}
          </button>

        </form>

        <p className="mt-6 text-center text-sm text-gray-600">
          Already have an account?{" "}
          <Link
            to="/login"
            className="font-medium text-blue-600 hover:underline"
          >
            Login
          </Link>
        </p>

      </div>
    </main>
  );
}

export default Register;
