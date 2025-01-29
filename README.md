# Динамические шаблоны в PySide6

Десктопное приложение с динамической генерацией HTML-шаблонов, аналогично Django, с использованием:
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

---

## ⚙️ Установка

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/yourusername/yourproject.git
   cd yourproject

```
client/
│
├── src/             # CSS/JS/Изображения
│   ├── html/
│   │    ├── static/
│   │    │      └── templates #HTML-шаблоны
│   │    └── index.html
│   ├── css/
│   │   └── styles.css
│   └── js/
│        └── main.js
├── main.py             # Основной код
├── resources.py # Фаел маршрутизации стилей внутри PySide6
├── resources.qrc # Фаел HTML,JS,CSS
├── README.md
└── requirements.txt # Библиотеки
```