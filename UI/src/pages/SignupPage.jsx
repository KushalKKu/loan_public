import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { register } from "../services/authApi";

export default function SignupPage({ onSignup }) {
  const [form, setForm] = useState({
    email: "",
    username: "",
    password: "",
    full_name: "",
  });

  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    try {
      const data = await register(form);

      localStorage.setItem("token", data.access_token);

      onSignup({
        user_id: data.user_id,
        email: data.email,
        username: data.username,
      });

      navigate("/chat");
    } catch (err) {
      setError("Signup failed",err);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <div className="w-full max-w-md bg-white shadow rounded p-6">
        <h2 className="text-xl font-semibold text-center mb-6">
          Sign Up
        </h2>

        <form onSubmit={handleSubmit} className="space-y-3">
          <input
            name="email"
            placeholder="Email"
            value={form.email}
            onChange={handleChange}
            className="w-full border p-2 rounded"
          />

          <input
            name="username"
            placeholder="Username"
            value={form.username}
            onChange={handleChange}
            className="w-full border p-2 rounded"
          />

          <input
            name="password"
            type="password"
            placeholder="Password"
            maxLength={64}
            value={form.password}
            onChange={handleChange}
            className="w-full border p-2 rounded"
          />

          <input
            name="full_name"
            placeholder="Full Name"
            value={form.full_name}
            onChange={handleChange}
            className="w-full border p-2 rounded"
          />

          {error && (
            <p className="text-red-600 text-sm">{error}</p>
          )}

          <button
            type="submit"
            className="w-full text-white py-2 rounded"
            style={{ backgroundColor: "var(--westpac-red)" }}
          >
            Create Account
          </button>
        </form>
      </div>
    </div>
  );
}
