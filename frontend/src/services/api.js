const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export async function sendChatQuestion(question, conversationId) {
  const response = await fetch(`${API_URL}/api/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      question,
      conversation_id: conversationId,
    }),
  });

  let body;
  try {
    body = await response.json();
  } catch {
    throw new Error("The assistant returned an invalid response");
  }
  if (!response.ok) {
    throw new Error(body.detail || "Unable to reach FinBase Assistant");
  }
  return body;
}
