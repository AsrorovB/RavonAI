const statusEl = document.getElementById("status");
const modelSelect = document.getElementById("model-select");
const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const messagesEl = document.getElementById("messages");
const welcome = document.getElementById("welcome");
const sendButton = document.getElementById("send-button");
let history = [];

function addMessage(role, content) {
  welcome.style.display = "none";
  const el = document.createElement("div");
  el.className = `message ${role}`;
  const label = document.createElement("div");
  label.className = "role";
  label.textContent = role === "user" ? "ШУМО" : "RAVONAI";
  const body = document.createElement("div");
  body.textContent = content;
  el.append(label, body);
  messagesEl.appendChild(el);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  return el;
}

async function checkStatus() {
  try {
    const res = await fetch("/api/status");
    const data = await res.json();
    if (!res.ok) throw new Error(data.message || "Ollama offline");
    statusEl.classList.remove("offline");
    statusEl.innerHTML = '<span class="status-dot"></span><span>Ollama пайваст аст</span>';
    if (data.models.length) {
      modelSelect.innerHTML = "";
      data.models.forEach(name => {
        const option = document.createElement("option");
        option.value = name;
        option.textContent = name;
        modelSelect.appendChild(option);
      });
      if (data.models.includes(data.default_model)) modelSelect.value = data.default_model;
    }
  } catch {
    statusEl.classList.add("offline");
    statusEl.innerHTML = '<span class="status-dot"></span><span>Ollama пайваст нест</span>';
  }
}

async function sendMessage(message) {
  const clean = message.trim();
  if (!clean) return;
  addMessage("user", clean);
  const previousHistory = history.slice();
  history.push({role: "user", content: clean});
  input.value = "";
  input.style.height = "auto";
  sendButton.disabled = true;
  const waiting = addMessage("assistant", "Як лаҳза...");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message: clean, model: modelSelect.value, history: previousHistory})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Хатои номаълум");
    waiting.querySelector("div:last-child").textContent = data.answer || "Ҷавоби холӣ омад.";
    history.push({role: "assistant", content: data.answer || ""});
  } catch (error) {
    waiting.querySelector("div:last-child").textContent = `Хато: ${error.message}`;
  } finally {
    sendButton.disabled = false;
    input.focus();
    messagesEl.scrollTop = messagesEl.scrollHeight;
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
document.querySelectorAll(".suggestion").forEach(button => {
  button.addEventListener("click", () => sendMessage(button.textContent));
});
document.getElementById("new-chat").addEventListener("click", () => {
  history = [];
  messagesEl.innerHTML = "";
  welcome.style.display = "";
  input.focus();
});
checkStatus();
