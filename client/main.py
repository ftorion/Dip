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
import os, json
from dotenv import load_dotenv, set_key
from api_request import APIClient

client = APIClient()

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


#конектор для js
class JSBridge(QObject):
    switchWindow = Signal(str)

    def __init__(self):
        super().__init__()
        self.view = None

    @Slot(dict)
    def create_task(self, res):
        client.create_task(res)

    @Slot(int)
    def del_task(self, res):
        client.delete_task(res)

    @Slot(str, str)
    def update_task(self, ids, res):
        client.update_task(ids, res)
    
    @Slot()
    def create_status(self):
        pass

    @Slot()
    def create_role(self):
        pass
    @Slot(int, int)
    def up_user(self, user_ids, role):
        client.up_user(user_ids, role)
    
    @Slot(str)
    def del_user(self, user_ids):
        print(user_ids)
        # client.del_user(user_ids)

    @Slot()
    def closeWindow(self):
        if self.view:
            sys.exit(app.exec())

    @Slot(str)
    def setChat(self, ids):
        print(ids)
        client.set_current_chat(int(ids))
    
    @Slot(str)
    def setPtoject(self, ids):
        print(ids)
        client.set_current_project(int(ids))


    @Slot(str)
    def Send_message(self, msg):
        client.send_message(msg)

    @Slot(str)
    def Request(self, res):
        obj= json.loads(res)
        if obj.get("type") == 'registret':
            def register_user(username: str = obj.get("username"), password: str = obj.get("password"), email : str = obj.get('email')):
                return client.register(username, password, email)
            response = register_user()

        elif obj.get("type") == "singin":
            def login_user(username: str = obj.get("username"), password: str = obj.get("password")):
                return client.login(username, password)
            response = login_user()
            if response == 200:
                self.switchWindow.emit("menu")
            else:
                print("Не верный логин или пароль")


    @Slot()
    def quit_acaunt(self):
        self.switchWindow.emit("auth")
    
    @Slot(str, str)
    def Creare(self, typers, res):
        if str(typers) == "Chat":
            client.create_chat(res)
        elif str(typers) == "Project":
            client.create_project(res)
            
    @Slot(str)
    def Frame(self, res):
        obj = str(res)
        if self.current_window and isinstance(self.current_window, Menu):
            if obj == "home":
                self.current_window.update_template(data={"filename" : "templates/home.html"})
            elif obj == "task":
                self.current_window.update_template(data={"filename" : "templates/task_teble.html"})
            elif obj == "Project":
                print(client.get_info_project())
                self.current_window.update_template(data={"filename" : "templates/project.html", "project_info": client.get_info_project()})
            elif obj == "Chat":
                self.current_window.update_template(data={"filename" : "templates/chat.html", "chats" : client.get_chat_messages(), })

    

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
            self.menu.bridge.current_window = self.menu
            self.menu.show()
            self.close()

    def init_webview(self):
        self.page().setBackgroundColor(QColor(0, 0, 0, 0))  # Прозрачный фон
        self.settings().setAttribute(QWebEngineSettings.LocalContentCanAccessRemoteUrls, True)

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
            data = {
                "filename" : "templates/home.html"
            }
        # Добавляем тип шаблона в данные
        data_up = {
            "Chat" : client.get_all_chats(),
            "project" : client.get_projects(),
            "task" : client.get_assigned_tasks(),
            "me" : client.me()
        }
        html_content = env.get_template("index.html").render(**data, **data_up)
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