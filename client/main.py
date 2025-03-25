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
import requests, os, json
import hashlib
from dotenv import load_dotenv, set_key

""""
доделат отопражения проектов 
сделать вкладку с проектами 
доделать вкладку с сообщениями 
доделать вкладку вкладку задачи 
релизовать настройки 
доделать форму редактирования 

"""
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


#запись перезапись токена
def save_tokens_to_env(access_token: str, refresh_token: str):
                set_key(".env", "ACCESS_TOKEN", access_token)
                set_key(".env", "REFRESH_TOKEN", refresh_token)
                return 

#конектор для js
class JSBridge(QObject):
    switchWindow = Signal(str)  # Обязательно объявите сигнал
    def __init__(self):
        super().__init__()
        self.view = None


    @Slot()
    def closeWindow(self):
        if self.view:
            sys.exit(app.exec())

    @Slot(str)
    def Request(self, res):
        obj= json.loads(res)
        #Функция для хеширования поролей
        def hash_password(password):
            return hashlib.sha256(password.encode()).hexdigest()
        """"Запросы к серверу"""
        if obj.get("type") == 'registret':
            def register_user(username: str = obj.get("username"), password: str = obj.get("password"), email : str = obj.get('email')):
                url = f"{BASE_URL}/register"
                hash_pass = hash_password(password)
                data = {
                        "login": f"{username}",
                        "email": f"{email}",
                        "password": f"{hash_pass}"
                        }
                headers = {"Content-Type": "application/json"}
                response = requests.post(url, data=json.dumps(data), headers=headers)
                return response.status_code
            
            response = register_user()
            if response == "200":
                print("goot")
            else:
                print("asd")


        elif obj.get("type") == "singin":

            def login_user(username: str = obj.get("username"), password: str = obj.get("password")):
                url = f"{BASE_URL}/login"
                hash_pass = hash_password(password)
                data = {
                    "username": f"{username}",
                    "password": f"{hash_pass}"
                    }
                response = requests.post(url, data=data)
                token = response.json()
                save_tokens_to_env(token.get("access_token"), token.get("refresh_token"))
                del token
                return response.status_code
            

            response = login_user()
            if response == 200:
                self.switchWindow.emit("menu")
            else:
                print("Не верный логин или пароль")


    @Slot()
    def quit_acaunt(self):
        save_tokens_to_env("-", "-")
        self.switchWindow.emit("auth")

    

class Authorization(DraggableWebView):
    def __init__(self):
        super().__init__()
        # Настройки прозрачности
        self.setWindowTitle("Effect")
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
    
        # CSS стиль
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
        self.setWindowTitle("Effect")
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
        self.update_template()  # Инициализация шаблона

    def update_template(self, data=None):
       
        if data is None:
            data = {}  # По умолчанию пустой словарь
        html_content = env.get_template("index.html").render(data=data)
        self.page().setHtml(html_content)

if __name__ == "__main__":
    env = Environment(loader=FileSystemLoader("templetes"))
    app = QApplication(sys.argv)
    app.setAttribute(Qt.AA_UseDesktopOpenGL)  # Для лучшей производительности
    
    # Устанавливаем стилей
    app.setStyleSheet("QWidget { background: transparent; }")
    window = Authorization()
    window.show()
    sys.exit(app.exec())