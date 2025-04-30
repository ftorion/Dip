function sendMessage() {
    const input = document.getElementById('messageInput');
    const text = input.value.trim();
    console.log(text)
    
    if (text) {
        const container = document.getElementById('chatMessages');
        if (window.pyBridge && typeof window.pyBridge.Send_message === 'function'){
            window.pyBridge.Send_message(text)
        }
        
        // Создание сообщения
        const msg = document.createElement('div');
        msg.className = 'message outgoing';
        msg.innerHTML = `<div class="message-bubble">${text}</div>`;
        
        container.appendChild(msg);
        
        // Принудительный запуск анимации
        void msg.offsetWidth; // Триггер перерисовки
        
        // Автопрокрутка с учетом анимации
        setTimeout(() => {
            container.scrollTo({
                top: container.scrollHeight,
                behavior: 'smooth'
            });
        }, 200);

        input.value = '';
    }
}
// Инициализация для существующих сообщений
document.querySelectorAll('.message').forEach((el, index) => {
    el.style.animationDelay = `${index * 0.1}s`;
});