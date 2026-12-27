import React from "react";
import { useState } from "react";

export default function ChatInput({ onSend, disabled }) {
  const [value, setValue] = useState("");

  function submit(event) {
    event.preventDefault();
    if (!value.trim()) return;
    onSend(value.trim());
    setValue("");
  }

  return (
    <form className="chat-input" onSubmit={submit}>
      <input
        aria-label="Ask your question"
        value={value}
        onChange={(event) => setValue(event.target.value)}
        placeholder="Ask your question..."
        disabled={disabled}
      />
      <button type="submit" disabled={disabled || !value.trim()}>
        Send
      </button>
    </form>
  );
}
