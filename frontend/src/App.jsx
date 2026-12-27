import { useEffect, useMemo, useRef, useState } from "react";
import Header from "./components/Header";
import ChatMessage from "./components/ChatMessage";
import ChatInput from "./components/ChatInput";
import LoadingIndicator from "./components/LoadingIndicator";
import ErrorMessage from "./components/ErrorMessage";
import { sendChatQuestion } from "./services/api";

const suggestions = [
  ["Fixed Deposits", "What is the minimum FD deposit?"],
  ["Payments & UPI", "How long does UPI auto-reversal take?"],
  ["Credit Cards", "What is the Neo credit card cashback?"],
  ["Personal Loans", "What is the loan foreclosure charge?"],
];

export default function App() {
  const chatWindowRef = useRef(null);
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      text: "Hello! Ask me anything about FinBase financial products and services.",
      sources: [],
    },
  ]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [conversationId, setConversationId] = useState(
    () => `session_${crypto.randomUUID()}`
  );

  const suggestedQuestions = useMemo(() => suggestions, []);

  useEffect(() => {
    const chatWindow = chatWindowRef.current;
    if (chatWindow) {
      chatWindow.scrollTop = chatWindow.scrollHeight;
    }
  }, [messages, loading, error]);

  async function sendQuestion(question) {
    setMessages((current) => [...current, { role: "user", text: question }]);
    setLoading(true);
    setError("");
    try {
      const response = await sendChatQuestion(question, conversationId);
      if (!response.answer) {
        throw new Error("The assistant returned an empty response");
      }
      setMessages((current) => [
        ...current,
        {
          role: "assistant",
          text: response.answer,
          sources: response.sources,
          grounded: response.grounded,
        },
      ]);
    } catch (sendError) {
      setError(sendError.message);
    } finally {
      setLoading(false);
    }
  }

  function resetChat() {
    setConversationId(`session_${crypto.randomUUID()}`);
    setMessages([
      {
        role: "assistant",
        text: "Hello! Ask me anything about FinBase financial products and services.",
        sources: [],
      },
    ]);
    setError("");
  }

  return (
    <main className="app-shell">
      <section className="chat-card">
        <Header onReset={resetChat} />
        <div className="suggestions">
          {suggestedQuestions.map(([label, question]) => (
            <button
              type="button"
              key={label}
              onClick={() => sendQuestion(question)}
              disabled={loading}
            >
              <strong>{label}</strong>
              <span>{question}</span>
            </button>
          ))}
        </div>
        <div className="chat-window" ref={chatWindowRef}>
          {messages.map((message, index) => (
            <ChatMessage message={message} key={index} />
          ))}
          {loading && <LoadingIndicator />}
          {error && <ErrorMessage message={error} />}
        </div>
        <ChatInput onSend={sendQuestion} disabled={loading} />
      </section>
    </main>
  );
}
