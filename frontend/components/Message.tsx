import SourceList from "./SourceList";

export default function Message({
  role,
  text,
  sources = [],
}: {
  role: "user" | "assistant";
  text: string;
  sources?: string[];
}) {
  const isUser = role === "user";

  return (
    <div
      style={{
        display: "flex",
        justifyContent: isUser ? "flex-end" : "flex-start",
        marginBottom: 12,
      }}
    >
      <div
        style={{
          maxWidth: "70%",
          padding: 12,
          borderRadius: 12,
          backgroundColor: isUser ? "#2563eb" : "#e5e7eb",
          color: isUser ? "white" : "#111",
        }}
      >
        <div style={{ whiteSpace: "pre-wrap" }}>{text}</div>

        {!isUser && sources.length > 0 && (
          <div style={{ marginTop: 10 }}>
            <SourceList sources={sources} />
          </div>
        )}
      </div>
    </div>
  );
}
