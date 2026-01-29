import { Bot, User, Volume2 } from "lucide-react";
import ReactMarkdown from "react-markdown";

let isSpeaking = false;

function toggleSpeak(text) {
  const synth = window.speechSynthesis;

  // If already speaking → stop
  if (isSpeaking) {
    synth.cancel();
    isSpeaking = false;
    return;
  }

  if (!synth) return;

  synth.cancel(); // stop any previous speech

  const chunks =
    text.match(/[^.!?]+[.!?]*/g) || [text];

  const voices = synth.getVoices();

  const voice =
    voices.find(
      (v) => v.name.includes("Google") && v.lang === "en-US"
    ) ||
    voices.find((v) => v.lang === "en-US") ||
    voices[0];

  let index = 0;
  isSpeaking = true;

  function speakNext() {
    if (!isSpeaking || index >= chunks.length) {
      isSpeaking = false;
      return;
    }

    const utterance = new SpeechSynthesisUtterance(
      chunks[index]
    );
    utterance.voice = voice;
    utterance.rate = 0.95;
    utterance.pitch = 1;

    utterance.onend = () => {
      index++;
      speakNext();
    };

    synth.speak(utterance);
  }

  speakNext();
}

export default function MessageBubble({ sender, text }) {
  const isUser = sender === "user";

  return (
    <div
      className={`flex items-start gap-2 max-w-md ${
        isUser ? "ml-auto flex-row-reverse" : ""
      }`}
    >
      {/* Avatar */}
      <div className="mt-1">
        {isUser ? <User size={20} /> : <Bot size={20} />}
      </div>

      <div className="relative">
        {/* Bubble */}
        <div
          className="p-3 rounded-lg text-sm message-bubble"
          style={{
            backgroundColor: isUser
              ? "var(--westpac-red)"
              : "var(--westpac-light)",
            color: isUser ? "white" : "black",
          }}
        >
          <ReactMarkdown>{text}</ReactMarkdown>
        </div>

        {/* Speaker icon */}
        <button
          onClick={() => toggleSpeak(text)}
          className={`absolute -bottom-5 ${
            isUser ? "left-1" : "right-1"
          } opacity-60 hover:opacity-100`}
          title="Read aloud"
        >
          <Volume2 size={16} />
        </button>
      </div>
    </div>
  );
}
