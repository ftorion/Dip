document.querySelector('.chat-input button').addEventListener('click', function() {
    const input = document.querySelector('.chat-input input');
    const messageContent = input.value.trim();

    if (messageContent) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message', 'you');

        const messageHeader = document.createElement('div');
        messageHeader.classList.add('message-header');

        const username = document.createElement('span');
        username.classList.add('username');
        username.textContent = 'Вы';

        const timestamp = document.createElement('span');
        timestamp.classList.add('timestamp');
        timestamp.textContent = new Date().toLocaleTimeString([], { 
            hour: '2-digit', 
            minute: '2-digit'
        });

        messageHeader.appendChild(username);
        messageHeader.appendChild(timestamp);

        const content = document.createElement('div');
        content.classList.add('message-content');
        content.textContent = messageContent;

        messageElement.appendChild(messageHeader);
        messageElement.appendChild(content);

        document.querySelector('.chat-messages').appendChild(messageElement);
        input.value = '';
        document.querySelector('.chat-messages').scrollTop = document.querySelector('.chat-messages').scrollHeight;
    }
});

window.onload = function() {
    const chatMessages = document.querySelector('.chat-messages');
    chatMessages.scrollTop = chatMessages.scrollHeight;
};