import React from "react";
export default function ChatMessage({ message }) {
  const isUser = message.role === "user";
  return (
    <div className={`message-row ${isUser ? "user" : "assistant"}`}>
      <div className="message">
        <div className="message-text">{message.text}</div>
        {!isUser && message.sources?.length > 0 && (
          <div className="sources">
            <strong>Sources</strong>
            {message.sources.map((source, index) => (
              <div className="source-card" key={`${source.document}-${index}`}>
                <span>{source.document}</span>
                {source.section && <span>Section: {source.section}</span>}
                {source.page && <span>Page: {source.page}</span>}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
