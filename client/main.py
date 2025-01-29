import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtCore import QUrl, QObject, Slot
from PySide6.QtWebEngineCore import QWebEngineSettings

# Импортируем скомпилированные ресурсы
import resources

class JSBridge(QObject):
    @Slot(str)
    def sendMessage(self, message):
        print("Message from JS:", message)

class Browser(QWebEngineView):
    def __init__(self):
        self.bridge = JSBridge()
        self.channel = QWebChannel()  # Создаем объект QWebChannel
        super().__init__()
        self.init_webview()
        # Загружаем HTML из ресурсов
    def init_webview(self):
        # Регистрируем наш bridge в канале
        self.channel.registerObject("pyBridge", self.bridge)
        # Устанавливаем канал для страницы
        self.page().setWebChannel(self.channel)
        self.settings().setAttribute(
            QWebEngineSettings.LocalContentCanAccessRemoteUrls, True
        )
        self.load(QUrl("qrc:src/html/index.html"))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Browser()
    window.show()
    sys.exit(app.exec())