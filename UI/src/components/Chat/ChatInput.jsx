import { useState } from "react";
import { Send } from "lucide-react";

export default function ChatInput({ onSend }) {
  const [input, setInput] = useState("");

  const handleSend = () => {
    if (!input.trim()) return;

    onSend(input);
    setInput("");
  };

  return (
    <div className="flex gap-2 p-3 border-t">
      <textarea
        className="flex-1 border rounded px-3 py-2"
        placeholder="Type your message..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            handleSend();
          }
        }}
      />

      <button
        onClick={handleSend}
        className="px-4 rounded flex items-center justify-center"
        style={{ backgroundColor: "var(--westpac-red)" }}
      >
        <Send size={18} color="white" />
      </button>
    </div>
  );
}
