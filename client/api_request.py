import requests
from PySide6.QtCore import QObject, Signal

class APIClient(QObject):
    login_success = Signal()
    login_failed = Signal(str)
    projects_loaded = Signal(list)
    
    def __init__(self):
        super().__init__()
        self.base_url = "http://localhost:8000"
        self.token = None
    
    def me(self):
        headers = self._get_auth_header()
        try:
            response = requests.get(
                f"{self.base_url}/me",
                headers=headers
            )
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            return 0
    def up_user(self, user_id, role):
        """Получение задач, назначенных текущему пользователю"""
        headers = self._get_auth_header()
        try:
            response = requests.post(
                f"{self.base_url}/projects/{self.current_project}/add_user/{user_id}/{role}",
                headers=headers
            )
            if response.status_code == 200:
                return response.json()
            else:
                return response.json()
        except Exception as e:
            return 0
        
    def del_user(self, user_id):
        """Получение задач, назначенных текущему пользователю"""
        headers = self._get_auth_header()
        try:
            response = requests.get(
                f"{self.base_url}/projects/{self.current_project}/remove_user/{user_id}",
                headers=headers
            )
            if response.status_code == 200:
                return response.json()
            else:
                return response.json()
        except Exception as e:
            return 0

    def get_assigned_tasks(self):
        """Получение задач, назначенных текущему пользователю"""
        headers = self._get_auth_header()
        try:
            response = requests.get(
                f"{self.base_url}/assigned",
                headers=headers
            )
            if response.status_code == 200:
                return response.json()
            else:
                return response.json()
        except Exception as e:
            return 0

    def register(self, login: str, password: str, email: str) -> None:
        """Регистрация нового пользователя"""
        try:
            response = requests.post(
                f"{self.base_url}/register",
                json={
                    "login": login,
                    "password": password,
                    "email": email
                }
            )
            
            if response.status_code == 200:
                self.register_success.emit(response.json())
            else:
                error_msg = response.json().get("detail", "Unknown error")
                self.register_failed.emit(f"Ошибка регистрации: {error_msg}")
                
        except requests.exceptions.RequestException as e:
            self.register_failed.emit(f"Ошибка соединения: {str(e)}")
        
    def login(self, username, password):
        try:
            response = requests.post(
                f"{self.base_url}/login",
                data={"username": username, "password": password}
            )
            if response.status_code == 200:
                self.token = response.json()["access_token"]
                self.login_success.emit()
                return 200
            else:
                self.login_failed.emit("Неверные учетные данные")
                return 400
                
        except requests.exceptions.RequestException as e:
            self.login_failed.emit(f"Ошибка соединения: {str(e)}")
    
    def get_projects(self):
        headers = {"Authorization": f"Bearer {self.token}"}
        try:
            response = requests.get(
                f"{self.base_url}/get_projects",
                headers=headers
            )
            if response.status_code == 200:
                return response.json()
        except requests.exceptions.RequestException as e:
            print("Error:", e)
    
    def create_project(self, name: str) -> None:
        """Создание нового проекта"""
        headers = self._get_auth_header()
        try:
            response = requests.post(
                f"{self.base_url}/create_project",
                json={"project_name": name},
                headers=headers
            )
            if response.status_code == 200:
                self.project_created.emit(response.json())
        except requests.exceptions.RequestException as e:
            self.error_occurred.emit(str(e))

    def delete_project(self, project_id: int) -> None:
        """Удаление проекта"""
        headers = self._get_auth_header()
        try:
            response = requests.delete(
                f"{self.base_url}/del_project/{project_id}",
                headers=headers
            )
            if response.status_code == 200:
                self.project_deleted.emit(project_id)
        except requests.exceptions.RequestException as e:
            self.error_occurred.emit(str(e))
    #endregion

    #region Chats
    def create_chat(self, user2_id: int) -> None:
        """Создание чата с пользователем"""
        headers = self._get_auth_header()
        try:
            response = requests.post(
                f"{self.base_url}/create_chat",
                json={"user2_id": user2_id},
                headers=headers
            )
            if response.status_code == 200:
                self.chat_created.emit(response.json())
        except requests.exceptions.RequestException as e:
            self.error_occurred.emit(str(e))

    def delete_chat(self) -> None:
        """Удаление чата"""
        headers = self._get_auth_header()
        try:
            response = requests.delete(
                f"{self.base_url}/del_chat/{self.current_chat_id}",
                headers=headers
            )
            if response.status_code == 200:
                self.chat_deleted.emit(self.current_chat_id)
        except requests.exceptions.RequestException as e:
            self.error_occurred.emit(str(e))
    #endregion

    #region Tasks
    def create_task(self, task_data: dict[str, any]) -> None:
        """Создание новой задачи"""
        headers = self._get_auth_header()
        try:
            task_data.update({'project_id': self.current_project})
            response = requests.post(
                f"{self.base_url}/create_task",
                json=task_data,
                headers=headers
            )
            if response.status_code == 200:
                self.task_created.emit(response.json())
        except requests.exceptions.RequestException as e:
            self.error_occurred.emit(str(e))

    def update_task(self, task_id: int, update_data: dict[str, any]) -> None:
        """Обновление задачи"""
        headers = self._get_auth_header()
        try:
            response = requests.put(
                f"{self.base_url}/update_task/{task_id}",
                json=update_data,
                headers=headers
            )
            if response.status_code == 200:
                self.task_updated.emit(response.json())
        except requests.exceptions.RequestException as e:
            self.error_occurred.emit(str(e))

    def delete_task(self, task_id: int) -> None:
        """Удаление задачи"""
        headers = self._get_auth_header()
        try:
            response = requests.delete(
                f"{self.base_url}/del_task/{task_id}",
                headers=headers
            )
            if response.status_code == 200:
                return 
        except requests.exceptions.RequestException as e:
            return

    def get_task(self, task_id: int) -> None:
        """Получение информации о задаче"""
        headers = self._get_auth_header()
        try:
            response = requests.get(
                f"{self.base_url}/get_task/{task_id}",
                headers=headers
            )
            if response.status_code == 200:
                self.task_loaded.emit(response.json())
        except requests.exceptions.RequestException as e:
            self.error_occurred.emit(str(e))
    #endregion 
    def get_all_chats(self):
        """Получение списка всех чатов пользователя"""
        headers = self._get_auth_header()
        try:
            response = requests.get(
                f"{self.base_url}/chats/",
                headers=headers
            )
            if response.status_code == 200:
                return response.json()

        except Exception as e:
            self.error_occurred.emit(str(e))

    def get_chat_messages(self):
        """Получение сообщений чата"""
        headers = self._get_auth_header()
        try:
            response = requests.get(
                f"{self.base_url}/chats/{self.current_chat_id}/messages",
                headers=headers
            )
            if response.status_code == 200:
                return {"chat_id": self.current_chat_id, "message": response.json()}
            else:
                self.error_occurred.emit(f"Ошибка получения сообщений: {response.text}")
        except Exception as e:
            self.error_occurred.emit(str(e))

    def send_message(self, message_text: str):
        """Отправка сообщения в текущий чат"""
        if not self.current_chat_id:
            self.error_occurred.emit("Чат не выбран")
            return

        headers = self._get_auth_header()
        try:
            response = requests.post(
                f"{self.base_url}/chats/{self.current_chat_id}/messages",
                json={"message_text": message_text},
                headers=headers
            )
            if response.status_code == 200:
                self.get_chat_messages(self.current_chat_id)  # Обновляем сообщения
            else:
                self.error_occurred.emit(f"Ошибка отправки: {response.text}")
        except Exception as e:
            self.error_occurred.emit(str(e))

    def delete_chat(self):
        """Удаление чата"""
        headers = self._get_auth_header()
        try:
            response = requests.delete(
                f"{self.base_url}/del_chat/{self.current_chat_id}",
                headers=headers
            )
            if response.status_code == 200:
                self.chat_deleted.emit(self.current_chat_id)
                self.get_all_chats()  # Обновляем список чатов
            else:
                self.error_occurred.emit(f"Ошибка удаления: {response.text}")
        except Exception as e:
            self.error_occurred.emit(str(e))

    
    def set_current_chat(self, chat_id: int):
        """Установка текущего активного чата"""
        self.current_chat_id = chat_id
    #endregion
    def set_current_project(self, project_id : int):
        """Установка текущего активного чата"""
        self.current_project = project_id

    #region Utils
    def _get_auth_header(self) -> dict[str, str]:
        if not self.token:
            raise ValueError("Токен авторизации отсутствует")
        return {"Authorization": f"Bearer {self.token}"}

    #region Utils
    def _get_auth_header(self):
        """Формирование заголовка авторизации"""
        if not self.token:
            raise ValueError("Токен авторизации отсутствует")
        return {"Authorization": f"Bearer {self.token}"}
    #endregion
    

    def update_task_status(self, task_id: int, new_status: str):
        """Обновление статуса задачи"""
        headers = self._get_auth_header()
        try:
            response = requests.put(
                f"{self.base_url}/tasks/{task_id}/status",
                json={"status": new_status},
                headers=headers
            )
            if response.status_code == 200:
                self.task_status_updated.emit(response.json())
                self.get_assigned_tasks()  # Обновляем список задач
            else:
                self.error_occurred.emit(f"Ошибка: {response.text}")
        except Exception as e:
            self.error_occurred.emit(str(e))
    def get_info_project(self):
        headers = self._get_auth_header()
        try:
            response = requests.get(
                f"{self.base_url}/projects/{self.current_project}",
                headers=headers
            )
            if response.status_code == 200:
                return response.json()
            else:
                self.error_occurred.emit(f"Ошибка: {response.text}")
        except Exception as e:
            self.error_occurred.emit(str(e))

    #region WebSocket
    def connect_to_websocket(self):
        """Подключение к WebSocket для уведомлений"""
        # Реализация WebSocket требует использования QWebSocket
        # Это упрощенный пример, нужна дополнительная реализация
        from PySide6.QtWebSockets import QWebSocket
        self.websocket = QWebSocket()
        self.websocket.open(f"ws://localhost:8000/ws?token={self.token}")
        self.websocket.textMessageReceived.connect(self._handle_ws_message)

    def _handle_ws_message(self, message: str):
        """Обработка входящих WebSocket сообщений"""
        # Здесь можно парсить сообщения и эмитить соответствующие сигналы
        print("WebSocket message:", message)
    #endregion