document.addEventListener('DOMContentLoaded', function() {
    const form = document.querySelector('.formcarry-container form');
    const notification = document.createElement('div');
    notification.className = 'notification';
    
    // Стили для уведомления (можно вынести в CSS)
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 25px;
        background: #4CAF50;
        color: white;
        border-radius: 5px;
        display: none;
        box-shadow: 0 2px 5px rgba(0,0,0,0.2);
        z-index: 1000;
    `;
    document.body.appendChild(notification);

    form.addEventListener('submit', function(e) {
        e.preventDefault(); // Отменяем стандартную отправку формы
        
        // Получаем данные формы
        const formData = {
            name: document.getElementById('fc-generated-1-name').value,
            email: document.getElementById('fc-generated-1-email').value,
            message: document.getElementById('fc-generated-1-message').value
        };

        // Простая валидация
        if (!formData.name || !formData.email || !formData.message) {
            showNotification('Пожалуйста, заполните все поля!', 'error');
            return;
        }

        // Показываем уведомление
        showNotification('Форма успешно отправлена!');
        
        // Очищаем форму после отправки
        form.reset();
    });

    function showNotification(text, type = 'success') {
        notification.textContent = text;
        
        // Меняем стили в зависимости от типа уведомления
        notification.style.backgroundColor = type === 'error' ? '#f44336' : '#4CAF50';
        
        notification.style.display = 'block';
        setTimeout(() => {
            notification.style.display = 'none';
        }, 3000);
    }
});