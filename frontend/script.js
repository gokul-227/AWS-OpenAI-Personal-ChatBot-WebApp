// API Gateway URL from deployment
const API_URL = 'https://fqtouui635.execute-api.us-east-1.amazonaws.com/prod/chat';

const chatMessages = document.getElementById('chat-messages');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const exampleBtns = document.querySelectorAll('.example-btn');

function addMessage(message, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
    messageDiv.textContent = message;
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function addLoadingMessage() {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message bot-message';
    messageDiv.innerHTML = '<div class="loading"></div>';
    messageDiv.id = 'loading-message';
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    return messageDiv;
}

async function sendMessage(question) {
    if (!question.trim()) return;
    
    addMessage(question, true);
    const loadingMsg = addLoadingMessage();
    
    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ question: question })
        });
        
        const data = await response.json();
        loadingMsg.remove();
        
        if (data.response) {
            addMessage(data.response);
        } else {
            addMessage('Sorry, I encountered an error. Please try again.');
        }
    } catch (error) {
        loadingMsg.remove();
        addMessage('Sorry, I could not connect to the server. Please check if the API URL is configured correctly.');
        console.error('Error:', error);
    }
}

sendBtn.addEventListener('click', () => {
    sendMessage(userInput.value);
    userInput.value = '';
});

userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        sendMessage(userInput.value);
        userInput.value = '';
    }
});

exampleBtns.forEach(btn => {
    btn.addEventListener('click', () => {
        const question = btn.getAttribute('data-question');
        sendMessage(question);
    });
});

// Welcome message
addMessage('Hello! I can help you with information about movies, games, and travel destinations. What would you like to know?');