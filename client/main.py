import sys, json
from PySide6.QtWidgets import QApplication
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtCore import QUrl, QObject, Slot, QPoint, Signal
from PySide6.QtWebEngineCore import QWebEngineSettings
from jinja2 import Environment, FileSystemLoader
from PySide6.QtGui import QColor, QMouseEvent
from PySide6.QtCore import Qt

import resources
import bcrypt
import requests, os
from dotenv import load_dotenv, set_key


load_dotenv()
BASE_URL = os.getenv("BASE_URL")


class DraggableWebView(QWebEngineView):
    def __init__(self):
        super().__init__()
        self.dragging = False
        self.drag_position = QPoint()

    def mousePressEvent(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton:
            self.dragging = True
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event: QMouseEvent):
        if self.dragging and event.buttons() & Qt.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_position)
            event.accept()

    def mouseReleaseEvent(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton:
            self.dragging = False
            event.accept()


class JSBridge(QObject):
    switchWindow = Signal(str)  # Обязательно объявите сигнал
    def __init__(self):
        super().__init__()
        self.view = None


    @Slot()
    def closeWindow(self):
        if self.view:
            self.view.close()

    @Slot(str)
    def Request(self, res):
        obj= json.loads(res)
        """"Запросы к серверу"""
        if obj.get("type") == 'registret':
            salt = bcrypt.gensalt()
            password = str(obj.get("password"))
            print(password)
            bytes  = password.encode('utf-8') 
            print(bytes)
            password_hashed = bcrypt.hashpw(bytes , salt)
            def register_user(username: str, password: str):
                url = f"{BASE_URL}/register"
                data = {
                    "username": username,
                    "password": password
                        }
                response = requests.post(url, json=data)
                return response.json()
            register_user(obj.get("username"), str(password_hashed))
                


        elif obj.get("type") == "singin":
            self.switchWindow.emit("menu")

            # salt = bcrypt.gensalt()
            # password_hashed = bcrypt.hashpw(obj.get("password"), salt)
            

            # def login_user(username: str = obj.get("username"), password: str = password_hashed):
            #     url = f"{BASE_URL}/login"
            #     data = {
            #         "username": username,
            #         "password": password
            #     }
            #     response = requests.post(url, data=data)
            #     print(response)
            #     return response.json()
            
            # token = login_user()

            # def save_tokens_to_env(access_token: str, refresh_token: str):
            #     set_key(".env", "ACCESS_TOKEN", access_token)
            #     set_key(".env", "REFRESH_TOKEN", refresh_token)
            
            # save_tokens_to_env(token.get("access_token"), token.get("refresh_token"))
    

class Authorization(DraggableWebView):
    def __init__(self):
        super().__init__()
        # Настройки прозрачности
        self.title = "test"
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.settings().setAttribute(QWebEngineSettings.ScrollAnimatorEnabled, False)
        self.settings().setAttribute(QWebEngineSettings.ShowScrollBars, False)
        self.setFixedSize(750, 550)
        self.init_webview()
        self.channel = QWebChannel()
        self.bridge = JSBridge()
        self.bridge.view = self # Ссылка на окно
        self.bridge.switchWindow.connect(self.handle_window_switch)

        # Регистрация объекта
        self.channel.registerObject("pyBridge", self.bridge)
        self.page().setWebChannel(self.channel)

    def handle_window_switch(self, window_type):
        if window_type == "menu":
            self.menu = Menu()
            self.menu.show()
            self.close()

    def init_webview(self):
        self.page().setBackgroundColor(QColor(0, 0, 0, 0))  # Прозрачный фон
        
        # Добавляем CSS для прозрачности
        self.settings().setAttribute(QWebEngineSettings.LocalContentCanAccessRemoteUrls, True)
    
        # CSS стиль для прозрачности
        style = """
        body { 
            background: transparent !important;
            margin: 0;
            padding: 0;
        }
        .form {
            background: rgba(255, 255, 255, 0.95) !important;
            border-radius: 15px;
            box-shadow: 0 0 20px rgba(0,0,0,0.2);
        }
        """
        self.page().setHtml(f"""
        <style>{style}</style>
        {env.get_template("login.html").render()}
        """)

class Menu(DraggableWebView):
    def __init__(self):
        super().__init__()
        self.bridge = JSBridge()  # Инициализируем bridge для Menu
        self.bridge.view = self
        self.bridge.switchWindow.connect(self.handle_window_switch)
        self.title= "effect" 
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.channel = QWebChannel()
        self.channel.registerObject("pyBridge", self.bridge)
        self.page().setWebChannel(self.channel)

        self.setFixedSize(1200, 800)
        self.init_webview()

    
    def handle_window_switch(self, window_type):
        if window_type == "auth":
            self.auth = Authorization()
            self.auth.show()
            self.close()

    def init_webview(self):
        self.page().setBackgroundColor(QColor(0, 0, 0, 0))
        
        style =  self.page().setHtml(f"""{env.get_template("index.html").render()}""")

if __name__ == "__main__":
    env = Environment(loader=FileSystemLoader("templetes"))
    app = QApplication(sys.argv)
    app.setAttribute(Qt.AA_UseDesktopOpenGL)  # Для лучшей производительности
    
    # Устанавливаем стиль для прозрачности
    app.setStyleSheet("QWidget { background: transparent; }")
    window = Authorization()
    window.show()
    sys.exit(app.exec())