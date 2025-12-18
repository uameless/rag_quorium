export default function SourceList({ sources }: { sources: string[] }) {
  return (
    <div style={{ fontSize: 13, marginTop: 4 }}>
      <div style={{ fontWeight: "bold", marginBottom: 4 }}>
        📎 Sources
      </div>
      <ul style={{ paddingLeft: 16 }}>
        {sources.map((src, i) => (
          <li key={i}>{src}</li>
        ))}
      </ul>
    </div>
  );
}
