async function sendMessage() {
    let input = document.getElementById("userInput");
    let chatBox = document.getElementById("chat-box");

    let userText = input.value.trim();
    if (userText === "") return;

    chatBox.innerHTML += `<div class="user">You: ${userText}</div>`;

    input.value = "";

    let response = await fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: userText })
    });

    let data = await response.json();

    chatBox.innerHTML += `<div class="bot">Bot: ${data.response}</div>`;
    chatBox.scrollTop = chatBox.scrollHeight;
}

document.getElementById("userInput").addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});
