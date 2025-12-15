document.getElementById("send-btn").addEventListener("click", async () => {
    const input = document.getElementById("message-input");
    const userMessage = input.value.trim();
    if (!userMessage) return;

    addMessage("user", userMessage);
    input.value = "";

    const response = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: userMessage })
    });

    const data = await response.json();
    addMessage("bot", data.response);
});

function addMessage(sender, text) {
    const container = document.getElementById("chat-messages");
    const div = document.createElement("div");
    div.className = sender === "user" ? "user-message" : "bot-message";
    div.textContent = text;
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
}
