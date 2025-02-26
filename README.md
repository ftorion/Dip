## Дипломная работа на тему "Приложения для мониторинага и отслеживания задач проектов"

Десктопное приложение с динамической генерацией HTML-шаблонов с использованием:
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
- Доступны изменения с desktop на web решения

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

## Форма авторизации и регистрации

![Фото](https://github.com/user-attachments/assets/c9245e10-d264-42cd-8fbd-61055d72893f)

---
# Файловая архитектура проекта
```
dir
│ 
├──client/
│  │ 
│  ├── src/ # CSS/JS/Изображения
│  │   │
│  │   ├── css/
│  │   │   │  
│  │   │   └── base.css
│  │   │
│  │   └── js/
│  │        │  
│  │        └── script.js
│  │  
│  ├── templates/ #HTML-шаблоны
│  │        │  
│  │        └── login.html
│  │  
│  ├── main.py # Основной код
│  ├── resources.py # Файл маршрутизации стилей внутри PySide6
│  ├── resources.qrc # Файл HTML,JS,CSS
│  ├── README.md
│  └── requirements.txt # Библиотеки
│
└── server/
      │
      ├──main.py
      └──.env
```
