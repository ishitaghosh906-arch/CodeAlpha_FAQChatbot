
// ==========================================
// 1. GET HTML ELEMENTS
// ==========================================

const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const chatArea = document.getElementById("chatArea");
const welcomeScreen = document.getElementById("welcomeScreen");
const newChatBtn = document.getElementById("newChatBtn");

let isLoading = false;


// ==========================================
// 2. CREATE MESSAGE ELEMENT
// ==========================================

function addMessage(message, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message");

    if (sender === "user") {
        messageDiv.classList.add("user-message");
    }

    const avatar = document.createElement("div");
    avatar.classList.add("message-avatar");

    avatar.textContent = sender === "user" ? "YOU" : "AI";

    const content = document.createElement("div");
    content.classList.add("message-content");

    const paragraph = document.createElement("p");

    // Safely display text
    paragraph.textContent = message;

    content.appendChild(paragraph);

    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);

    chatArea.appendChild(messageDiv);

    chatArea.scrollTop = chatArea.scrollHeight;

    return messageDiv;
}


// ==========================================
// 3. SHOW TYPING INDICATOR
// ==========================================

function showTypingIndicator() {

    const typingDiv = document.createElement("div");

    typingDiv.classList.add("message");
    typingDiv.id = "typingIndicator";

    typingDiv.innerHTML = `
        <div class="message-avatar">AI</div>

        <div class="message-content">
            <div class="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    `;

    chatArea.appendChild(typingDiv);

    chatArea.scrollTop = chatArea.scrollHeight;

    return typingDiv;
}


// ==========================================
// 4. SEND MESSAGE TO FLASK BACKEND
// ==========================================

async function sendMessage(customMessage = null) {

    if (isLoading) return;

    const message = customMessage !== null
        ? customMessage.trim()
        : userInput.value.trim();

    if (!message) return;

    // Hide welcome screen
    if (welcomeScreen) {
        welcomeScreen.style.display = "none";
    }

    // Display user message
    addMessage(message, "user");

    userInput.value = "";

    isLoading = true;
    sendBtn.disabled = true;

    // Show typing animation
    const typingIndicator = showTypingIndicator();

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });


        const data = await response.json();

        typingIndicator.remove();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        // Display chatbot response
        addMessage(data.answer, "bot");

    }

    catch (error) {

        typingIndicator.remove();

        addMessage(
            error.message || "Unable to connect to the server. Please try again.",
            "bot"
        );

        console.error("Chatbot Error:", error);

    }

    finally {

        isLoading = false;
        sendBtn.disabled = false;

        userInput.focus();

    }

}


// ==========================================
// 5. SEND BUTTON EVENT
// ==========================================

sendBtn.addEventListener("click", function () {

    sendMessage();

});


// ==========================================
// 6. ENTER KEY EVENT
// ==========================================

userInput.addEventListener("keydown", function (event) {

    if (event.key === "Enter") {

        event.preventDefault();

        sendMessage();

    }

});


// ==========================================
// 7. SUGGESTION CARD EVENTS
// ==========================================

const suggestionCards = document.querySelectorAll(".suggestion-card");

suggestionCards.forEach(card => {

    card.addEventListener("click", function () {

        const question = this.dataset.question;

        sendMessage(question);

    });

});


// ==========================================
// 8. NEW CONVERSATION BUTTON
// ==========================================

newChatBtn.addEventListener("click", function () {

    // Remove previous messages
    const messages = chatArea.querySelectorAll(".message");

    messages.forEach(message => message.remove());

    // Show welcome screen again
    if (welcomeScreen) {
        welcomeScreen.style.display = "block";
    }

    userInput.value = "";

    userInput.focus();

});


// ==========================================
// 9. INITIAL SETUP
// ==========================================

window.addEventListener("load", function () {

    userInput.focus();

});
