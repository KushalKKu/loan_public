const BASE_URL = "http://localhost:8000/chat";

export async function sendMessage(user_id, text) {
  console.log("sendMessage called with:", { user_id, text });

  const token = localStorage.getItem("token");
  console.log("Token:", token);

  const res = await fetch(BASE_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify({ user_id, text }),
  });

  if (!res.ok) {
    throw new Error("Chat failed");
  }

  return res.json();
}
