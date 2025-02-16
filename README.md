# Дипломная работа на тему "Приложения для маниторинага и отслеживания задач проектов"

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
# Файловая архитектура проекта
```
client/
│
├── src/ # CSS/JS/Изображения
│   │  
│   ├── css/
│   │   │  
│   │   └── styles.css
│   │
│   └── js/
│        │  
│        └── scripts.js
│  
├── templates/ #HTML-шаблоны
│        │  
│        └── index.html
│  
├── main.py # Основной код
├── resources.py # Фаел маршрутизации стилей внутри PySide6
├── resources.qrc # Фаел HTML,JS,CSS
├── README.md
└── requirements.txt # Библиотеки
```
