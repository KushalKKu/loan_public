import { useEffect, useRef, useState } from "react";
import MessageBubble from "./MessageBubble";
import ChatInput from "./ChatInput";
import { sendMessage } from "../../services/chatApi";

export default function ChatWindow({ user }) {
  const [messages, setMessages] = useState([
    { sender: "bot", text: "Welcome! How can I help you today?" },
  ]);

  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async (text) => {
    // add user message
    setMessages((prev) => [...prev, { sender: "user", text }]);

    try {
      console.log("User ID in ChatWindow:", user?.user_id);

      const res = await sendMessage(String(user?.user_id), text);

      setMessages((prev) => [
        ...prev,
        { sender: "bot", text: res.response },
      ]);
    } catch (e) {
        console.log(e)
      setMessages((prev) => [
        ...prev,
        { sender: "bot", text: "Something went wrong." },
      ]);
    }
  };

  return (
    <div className="flex-1 flex flex-col bg-white h-full">
      <div
        className="flex-1 p-4 overflow-y-auto space-y-3"
        style={{ maxHeight: "calc(100vh - 180px)" }}
      >
        {messages.map((m, i) => (
          <MessageBubble
            key={i}
            sender={m.sender}
            text={m.text}
          />
        ))}

        <div ref={bottomRef} />
      </div>

      <ChatInput onSend={handleSend} />
    </div>
  );
}
