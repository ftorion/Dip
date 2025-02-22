import sys, json
from PySide6.QtWidgets import QApplication
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtCore import QUrl, QObject, Slot, QPoint
from PySide6.QtWebEngineCore import QWebEngineSettings
from jinja2 import Environment, FileSystemLoader
from PySide6.QtGui import QColor, QMouseEvent
from PySide6.QtCore import Qt

import resources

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
    def __init__(self):
        super().__init__()

    @Slot()
    def closeWindow(self):
        if self.view:
            self.view.close()

    @Slot(str)
    def Request(self, res):
        print("12312", res)
    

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
        self.bridge.view = self  # Ссылка на окно
        
        # Регистрация объекта
        self.channel.registerObject("pyBridge", self.bridge)
        self.page().setWebChannel(self.channel)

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
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        
        self.channel = QWebChannel()
        self.channel.registerObject("pyBridge", self.bridge)
        self.page().setWebChannel(self.channel)
        self.setFixedSize(1200, 800)
        self.init_webview()

    def init_webview(self):
        self.page().setBackgroundColor(QColor(0, 0, 0, 0))
        
        style = """
        body { 
            background: transparent !important;
            margin: 0;
            padding: 0;
        }
        .main-content {
            background: rgba(255, 255, 255, 0.95) !important;
            border-radius: 15px;
            box-shadow: 0 0 30px rgba(0,0,0,0.3);
        }
        """
        self.page().setHtml(f"""
        <style>{style}</style>
        {env.get_template("index.html").render()}
        """)

if __name__ == "__main__":
    env = Environment(loader=FileSystemLoader("templetes"))
    app = QApplication(sys.argv)
    app.setAttribute(Qt.AA_UseDesktopOpenGL)  # Для лучшей производительности
    
    # Устанавливаем стиль для прозрачности
    app.setStyleSheet("QWidget { background: transparent; }")
    
    window = Authorization()
    window.show()
    sys.exit(app.exec())