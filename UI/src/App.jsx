import { useEffect, useState } from "react";
import { Routes, Route, Navigate } from "react-router-dom";

import LoginPage from "./pages/LoginPage";
import SignupPage from "./pages/SignupPage";
import ChatPage from "./pages/ChatPage";

import { getCurrentUser } from "./services/authApi";

export default function App() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getCurrentUser()
      .then((data) => setUser(data))
      .catch(() => {
        localStorage.removeItem("token");
        setUser(null);
      })
      .finally(() => setLoading(false));
  }, []);

  if (loading) return null;

  return (
    <Routes>
      <Route
        path="/login"
        element={<LoginPage onLogin={setUser} />}
      />

      <Route
        path="/signup"
        element={<SignupPage onSignup={setUser} />}
      />

      <Route
        path="/chat"
        element={
          user ? (
            <ChatPage user={user} />
          ) : (
            <Navigate to="/login" />
          )
        }
      />

      <Route
        path="/"
        element={<Navigate to="/login" />}
      />
    </Routes>
  );
}
