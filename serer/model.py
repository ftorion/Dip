from sqlmodel import create_engine, SQLModel

engine = create_engine("postgresql://user:password@localhost/dbname")

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

if __name__ == "__main__":
    create_db_and_tables()


from sqlmodel import create_engine, SQLModel

engine = create_engine("postgresql://user:password@localhost/dbname")

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

if __name__ == "__main__":
    create_db_and_tables()


    from datetime import date, datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import Column, JSON, Text

# Базовый класс для наследования
class BaseModel(SQLModel):
    id: Optional[int] = Field(default=None, primary_key=True)

# Модель пользователя
class User(BaseModel, table=True):
    __tablename__ = "users"
    
    login: str = Field(index=True, unique=True)
    name: str
    password_hash: str
    phone: Optional[str] = None
    email: str = Field(index=True, unique=True)
    surname: str
    patronymic: Optional[str] = None
    created_at: date = Field(default=date.today())
    
    # Relationships
    created_chats: List["ChatProject"] = Relationship(back_populates="creator")
    messages: List["Message"] = Relationship(back_populates="user")
    project_participants: List["ProjectParticipant"] = Relationship(back_populates="user")
    created_tasks: List["Task"] = Relationship(back_populates="task_creator")

# Модель чата
class ChatProject(BaseModel, table=True):
    __tablename__ = "chat_projects"
    
    chat_name: str
    created_at: date = Field(default=date.today())
    is_group_chat: bool = False
    creator_id: int = Field(foreign_key="users.id")
    
    # Relationships
    creator: User = Relationship(back_populates="created_chats")
    participants: List["ChatParticipant"] = Relationship(back_populates="chat")
    messages: List["Message"] = Relationship(back_populates="chat")

# Модель участников чата (Many-to-Many)
class ChatParticipant(BaseModel, table=True):
    __tablename__ = "chat_participants"
    
    user_id: int = Field(foreign_key="users.id")
    chat_id: int = Field(foreign_key="chat_projects.id")
    joined_at: date = Field(default=date.today())
    
    # Relationships
    user: User = Relationship()
    chat: ChatProject = Relationship(back_populates="participants")

# Модель сообщений
class Message(BaseModel, table=True):
    __tablename__ = "messages"
    
    chat_id: int = Field(foreign_key="chat_projects.id")
    user_id: int = Field(foreign_key="users.id")
    message_text: str = Field(sa_column=Column(Text))
    sent_at: datetime = Field(default=datetime.now())
    
    # Relationships
    chat: ChatProject = Relationship(back_populates="messages")
    user: User = Relationship(back_populates="messages")

# Модель проекта
class Project(BaseModel, table=True):
    __tablename__ = "projects"
    
    project_name: str
    creator_id: int = Field(foreign_key="users.id")
    created_at: date = Field(default=date.today())
    
    # Relationships
    roles: List["RoleProject"] = Relationship(back_populates="project")
    participants: List["ProjectParticipant"] = Relationship(back_populates="project")
    tasks: List["Task"] = Relationship(back_populates="project")

# Модель ролей проекта
class RoleProject(BaseModel, table=True):
    __tablename__ = "role_projects"
    
    role_name: str
    role_rights: dict = Field(sa_column=Column(JSON))
    project_id: int = Field(foreign_key="projects.id")
    
    # Relationships
    project: Project = Relationship(back_populates="roles")
    participants: List["ProjectParticipant"] = Relationship(back_populates="role")

# Модель участников проекта (Many-to-Many с ролью)
class ProjectParticipant(BaseModel, table=True):
    __tablename__ = "project_participants"
    
    project_id: int = Field(foreign_key="projects.id")
    user_id: int = Field(foreign_key="users.id")
    created_at: date = Field(default=date.today())
    role_id: Optional[int] = Field(foreign_key="role_projects.id")
    
    # Relationships
    project: Project = Relationship(back_populates="participants")
    user: User = Relationship(back_populates="project_participants")
    role: Optional["RoleProject"] = Relationship(back_populates="participants")

# Модель задач
class Task(BaseModel, table=True):
    __tablename__ = "tasks"
    
    task_name: str = Field(sa_column=Column(Text))
    task_description: str = Field(sa_column=Column(Text))
    task_file: Optional[str] = None  # Путь к файлу
    task_creator_id: int = Field(foreign_key="users.id")
    created_at: date = Field(default=date.today())
    project_id: int = Field(foreign_key="projects.id")
    
    # Relationships
    task_creator: User = Relationship(back_populates="created_tasks")
    project: Project = Relationship(back_populates="tasks")
    statuses: List["TaskStatus"] = Relationship(back_populates="task")

# Модель статусов
class Status(BaseModel, table=True):
    __tablename__ = "statuses"
    
    status_name: str
    status_description: str = Field(sa_column=Column(Text))
    
    # Relationships
    task_statuses: List["TaskStatus"] = Relationship(back_populates="status")

# Модель статусов задач
class TaskStatus(BaseModel, table=True):
    __tablename__ = "task_statuses"
    
    task_id: int = Field(foreign_key="tasks.id")
    executor_id: int = Field(foreign_key="users.id")
    status_id: int = Field(foreign_key="statuses.id")
    
    # Relationships
    task: Task = Relationship(back_populates="statuses")
    executor: User = Relationship()
    status: Status = Relationship(back_populates="task_statuses")