const form = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const sendBtn = document.getElementById("sendBtn");
const welcome = document.getElementById("welcome");
const newChatBtn = document.getElementById("newChatBtn");
const clearBtn = document.getElementById("clearBtn");
const connectionText = document.getElementById("connectionText");

let conversationId = createConversationId();

function createConversationId() {
  return (window.crypto && crypto.randomUUID) ? crypto.randomUUID() : `chat-${Date.now()}-${Math.random()}`;
}

function addMessage(role, text) {
  if (welcome) welcome.remove();
  const wrapper = document.createElement("div");
  wrapper.className = `message ${role}`;
  const avatar = document.createElement("div");
  avatar.className = "avatar";
  avatar.textContent = role === "user" ? "Y" : "K";
  const body = document.createElement("div");
  body.className = "message-body";
  const label = document.createElement("div");
  label.className = "message-role";
  label.textContent = role === "user" ? "You" : "Kryptix AI";
  const content = document.createElement("div");
  content.className = "message-text";
  // textContent prevents user/model text from being interpreted as HTML.
  content.textContent = text;
  body.append(label, content);
  wrapper.append(avatar, body);
  messages.append(wrapper);
  messages.scrollTop = messages.scrollHeight;
  return wrapper;
}

function setBusy(busy) {
  sendBtn.disabled = busy;
  input.disabled = busy;
  sendBtn.textContent = busy ? "…" : "↑";
}

async function sendMessage(text) {
  const message = text.trim();
  if (!message || sendBtn.disabled) return;
  addMessage("user", message);
  input.value = "";
  input.style.height = "auto";
  setBusy(true);

  const typing = addMessage("assistant", "Kryptix AI is thinking…");
  typing.querySelector(".message-text").classList.add("typing");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message, conversation_id: conversationId})
    });
    const data = await response.json();
    typing.remove();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    addMessage("assistant", data.reply);
  } catch (error) {
    typing.remove();
    addMessage("assistant", `Sorry — ${error.message}`);
  } finally {
    setBusy(false);
    input.focus();
  }
}

form.addEventListener("submit", event => {
  event.preventDefault();
  sendMessage(input.value);
});

input.addEventListener("input", () => {
  input.style.height = "auto";
  input.style.height = `${Math.min(input.scrollHeight, 150)}px`;
});
input.addEventListener("keydown", event => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});

document.querySelectorAll(".suggestion").forEach(button => {
  button.addEventListener("click", () => sendMessage(button.textContent));
});

async function resetChat() {
  try {
    await fetch("/api/reset", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({conversation_id: conversationId})
    });
  } catch (_) {
    // A new ID still gives the user a fresh conversation if reset fails.
  }
  conversationId = createConversationId();
  messages.innerHTML = "";
  const intro = document.createElement("div");
  intro.className = "welcome";
  intro.innerHTML = '<div class="welcome-icon">✦</div><p class="eyebrow">YOUR AI ASSISTANT</p><h1>Ideas start with<br><span>a conversation.</span></h1><p class="welcome-copy">A fresh conversation is ready. What would you like to explore?</p>';
  messages.append(intro);
}
newChatBtn.addEventListener("click", resetChat);
clearBtn.addEventListener("click", resetChat);

fetch("/api/health")
  .then(response => response.json())
  .then(data => {
    connectionText.textContent = data.api_configured ? `${data.model} · Ready` : "API key not configured";
  })
  .catch(() => { connectionText.textContent = "Backend unavailable"; });
