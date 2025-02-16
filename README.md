![image](https://github.com/user-attachments/assets/d2f9d98f-959d-47bb-91c9-97513d477ecb)# Дипломная работа на тему "Приложения для маниторинага и отслеживания задач проектов"

Десктопное приложение с динамической генерацией HTML-шаблонов с ипользованием:
- **PySide6** для GUI
- **Jinja2** для шаблонизации
- **QWebChannel** для взаимодействия Python ↔ JavaScript

---


## 🌟 Особенности
- Интеграция Python с HTML/CSS/JS
- Динамическая генерация контента через Jinja2-шаблоны
- Двустороннее взаимодействие Python ↔ JavaScript
- Поддержка стилей (CSS) и скриптов (JavaScript)
- Кроссплатформенность (Windows/Linux/macOS)
- Легко модифицируемый интерфейс за счёт HTML/CSS/JavaScript
- Доступна изменения с desktop на web решения

---

## ⚙️ Установка

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/yourusername/yourproject.git
   cd yourproject
   ```
2. Установка зависимостей:
   ```bash
   python3 pip install requirements.txt
   ```
   ```PowerShell
   pip install requirements.txt
   ```
3. Запуск
   ```bash
   python3 main.py
   ```
   ```PowerShell
   python main.py
   ```
---

## Форма авторизации и регестрации

![image](https://github.com/user-attachments/assets/c9245e10-d264-42cd-8fbd-61055d72893f)
)](video/v1.4.mp4)

---
# Файловая архитектура проекта
```
client/
│
├── src/ # CSS/JS/Изображения
│   │  
│   ├── css/
│   │   │  
│   │   └── base.css
│   │
│   └── js/
│        │  
│        └── script.js
│  
├── templates/ #HTML-шаблоны
│        │  
│        └── login.html
│  
├── main.py # Основной код
├── resources.py # Фаел маршрутизации стилей внутри PySide6
├── resources.qrc # Фаел HTML,JS,CSS
├── README.md
└── requirements.txt # Библиотеки
```
