// putting the html elements into js variables
const chatWindow = document.getElementById("chat-window");
const userInput = document.getElementById("user-input");
const sendButton = document.getElementById("send-button");

// the function to add a message to the chat window
const addMessage = (sender, message) => {
    const line = document.createElement('div');
    line.textContent = sender + ": " + message;
    chatWindow.appendChild(line);
}

// send the message to the backend and rceive reply
async function sendMessage() {
        const message = userInput.value.trim();
        if (message ==="") return;
        addMessage("You", message);
        userInput.value = "";

        try {
            const response = await fetch("http://127.0.0.1:8000/chat", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({message: message})
            });

            const data = await response.json();
            addMessage("AI", data.reply);
        } catch (error) {
            addMessage("Error", "Could not send message.");
            console.error(error);
        }
}

sendButton.addEventListener("click", sendMessage);
