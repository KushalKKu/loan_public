import Header from "../components/Layout/Header";
import ChatWindow from "../components/Chat/ChatWindow";

export default function ChatPage({ user }) {
  return (
    <div className="h-screen flex flex-col">
      <Header user={user} />
      <ChatWindow user={user} />
    </div>
  );
}
