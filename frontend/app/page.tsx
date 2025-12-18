import Chat from "../components/Chat";

export default function Home() {
  return (
    <main style={{ maxWidth: 800, margin: "40px auto" }}>
      <h1>RAG Q&A Chatbot</h1>
      <Chat />
    </main>
  );
}
