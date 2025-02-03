import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtCore import QUrl, QObject, Slot
from PySide6.QtWebEngineCore import QWebEngineSettings
from jinja2 import Environment, FileSystemLoader
from PySide6.QtGui import QWheelEvent
from PySide6.QtCore import Qt

import resources # ипорт ресурсов путей PySyde6

class JSBridge(QObject):
    @Slot(str)
    def sendMessage(self, message):
        print("Message from JS:", message)
# Авторизация и Регистрация 
class Authorization(QWebEngineView):
      def __init__(self):
        super().__init__()
        self.setWindowFlag(Qt.WindowMaximizeButtonHint, False)
        self.channel = QWebChannel() # Создаем объект QWebChannel
        self.bridge = JSBridge()
        self.bridge.view = self
        self.setFixedSize(450, 700)# Фиксируем размер окна
        self.init_webview()
      def init_webview(self):
        self.channel.registerObject("pyBridge", self.bridge) # Регистрируем наш bridge в канале
        self.page().setWebChannel(self.channel) # Устанавливаем канал для страницы
        self.settings().setAttribute(
            QWebEngineSettings.LocalContentCanAccessRemoteUrls, True
        )

        # динамическая шаблонизация и добавка через QT стилей
        def render_template(context = {"title": "Динамический шаблон",},templ = env.get_template("authorization.html")):
                html = templ.render(**context)
                self.setHtml(html)

        render_template()


# Главное окно    
class Menu(QWebEngineView):
    # Иницилизация класса браузера
    def __init__(self):
        super().__init__()
        self.setWindowFlag(Qt.WindowMaximizeButtonHint, False)
        self.channel = QWebChannel() # Создаем объект QWebChannel
        self.bridge = JSBridge()
        self.bridge.view = self
        self.setFixedSize(1200, 800)# Фиксируем размер окна
        self.init_webview()

    # Загружаем HTML из ресурсов
    def init_webview(self):
        self.channel.registerObject("pyBridge", self.bridge) # Регистрируем наш bridge в канале
        self.page().setWebChannel(self.channel) # Устанавливаем канал для страницы
        self.settings().setAttribute(
            QWebEngineSettings.LocalContentCanAccessRemoteUrls, True
        )

        # динамическая шаблонизация и добавка через QT стилей
        def render_template(context = {"title": "Динамический шаблон",},templ = env.get_template("base.html")):
                html = templ.render(**context)
                self.setHtml(html)

        render_template()

# Иницализация
if __name__ == "__main__":
    env = Environment(loader=FileSystemLoader("templetes")) # jinja2 иницилизация
    app = QApplication(sys.argv) # иницилизация приложения
    window = Authorization()
    window.show()
    sys.exit(app.exec()) # выход из перложения