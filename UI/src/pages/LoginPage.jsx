import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { login } from "../services/authApi";

export default function LoginPage({ onLogin }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    try {
      const data = await login(email, password);

      localStorage.setItem("token", data.access_token);

      console.log("Token stored:", data.access_token);
      console.log("User ID:", data.user_id);

      onLogin({
        user_id: data.user_id,
        email: data.email,
        username: data.username,
      });

      navigate("/chat");
    } catch (err) {
      setError("Invalid email or password",err);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <div className="w-full max-w-md bg-white shadow rounded p-6">
        <h2 className="text-xl font-semibold text-center mb-6">
          Login
        </h2>

        <form onSubmit={handleSubmit} className="space-y-4">
          <input
            type="email"
            placeholder="Email"
            className="w-full border rounded px-3 py-2"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />

          <input
            type="password"
            placeholder="Password"
            className="w-full border rounded px-3 py-2"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />

          {error && (
            <p className="text-red-600 text-sm">{error}</p>
          )}

          <button
            type="submit"
            className="w-full text-white py-2 rounded"
            style={{ backgroundColor: "var(--westpac-red)" }}
          >
            Login
          </button>

          <p
            className="text-sm text-center underline cursor-pointer"
            onClick={() => navigate("/signup")}
          >
            Create account
          </p>
        </form>
      </div>
    </div>
  );
}
