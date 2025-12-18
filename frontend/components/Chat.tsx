"use client";

import { useState } from "react";
import { askQuestion } from "../lib/api";
import Message from "./Message";

type ChatMessage = {
  role: "user" | "assistant";
  text: string;
  sources?: string[];
};

export default function Chat() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!input.trim()) return;

    const question = input;

    // User message
    setMessages((prev) => [
      ...prev,
      { role: "user", text: question },
    ]);

    setInput("");
    setLoading(true);

    try {
      const res = await askQuestion(question);

      // Assistant message
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: res.answer,
          sources: res.sources,
        },
      ]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: "❌ Unable to contact backend.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div
      style={{
        maxWidth: 700,
        margin: "40px auto",
        border: "1px solid #ddd",
        borderRadius: 10,
        display: "flex",
        flexDirection: "column",
        height: "70vh",
      }}
    >
      {/* Header */}
      <div
        style={{
          padding: 16,
          borderBottom: "1px solid #ddd",
          fontWeight: "bold",
          background: "#f9fafb",
        }}
      >
        💬 RAG Q&A Assistant
      </div>

      {/* Messages */}
      <div
        style={{
          flex: 1,
          padding: 16,
          overflowY: "auto",
          background: "#fafafa",
        }}
      >
        {messages.map((msg, i) => (
          <Message
            key={i}
            role={msg.role}
            text={msg.text}
            sources={msg.sources}
          />
        ))}

        {loading && (
          <div style={{ color: "#666", fontSize: 14 }}>
            🤖 Assistant is typing...
          </div>
        )}
      </div>

      {/* Input */}
      <form
        onSubmit={handleSubmit}
        style={{
          display: "flex",
          padding: 12,
          borderTop: "1px solid #ddd",
          gap: 8,
        }}
      >
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a question..."
          style={{
            flex: 1,
            padding: 10,
            borderRadius: 6,
            border: "1px solid #ccc",
            fontSize: 15,
          }}
        />
        <button
          type="submit"
          disabled={loading}
          style={{
            padding: "0 16px",
            borderRadius: 6,
            border: "none",
            background: "#2563eb",
            color: "white",
            fontWeight: "bold",
            cursor: "pointer",
          }}
        >
          Send
        </button>
      </form>
    </div>
  );
}
