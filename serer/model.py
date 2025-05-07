from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Boolean, ForeignKey, JSON
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.orm import declarative_base
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:123321@localhost:5433/server")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class User(Base):
    __tablename__ = 'user'
    
    user_id = Column(Integer, primary_key=True, autoincrement=True)
    login = Column(Text, nullable=False, unique=True)
    name = Column(String(254), default="None")
    password_hash = Column(Text, nullable=False)
    phone = Column(Text, default="None")
    email = Column(Text, nullable=False)
    surname = Column(String(254), default="None")
    patronymic = Column(String(255), default="None")
    created_at = Column(DateTime)

class ChatProject(Base):
    __tablename__ = 'Chat_progect'
    
    chat_id = Column(Integer, primary_key=True, autoincrement=True)
    chat_name = Column(String(255), nullable=False)
    created_at = Column(DateTime, nullable=False)
    is_group_chat = Column(Boolean, nullable=False)
    creater_id = Column(Integer, ForeignKey('user.user_id'), nullable=False)

    creator = relationship("User", back_populates="created_chats")

User.created_chats = relationship("ChatProject", back_populates="creator")

class ChatParticipant(Base):
    __tablename__ = 'chat_participants'
    
    user_id = Column(Integer, ForeignKey('user.user_id'), primary_key=True)
    joined_at = Column(DateTime, nullable=False)
    chat_id = Column(Integer, ForeignKey('Chat_progect.chat_id'), primary_key=True)

class Message(Base):
    __tablename__ = 'Message'
    
    message_id = Column(Integer, primary_key=True, autoincrement=True)
    chat_id = Column(Integer, ForeignKey('Chat_progect.chat_id'), nullable=False)
    user_id = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    message_text = Column(Text, nullable=False)
    sent_at = Column(DateTime, nullable=False)

class Project(Base):
    __tablename__ = 'project'
    
    project_id = Column(Integer, primary_key=True, autoincrement=True)
    project_name = Column(String(255), nullable=False)
    creater_id = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    created_at = Column(DateTime, nullable=False)

class RoleProject(Base):
    __tablename__ = 'Role_progect'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    role_name = Column(String(255), nullable=False)
    role_rights = Column(JSON, nullable=False)
    progect_id = Column(Integer, ForeignKey('project.project_id'), nullable=False)

class ProjectParticipant(Base):
    __tablename__ = 'Project_participants'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    project_id = Column(Integer, ForeignKey('project.project_id'), nullable=False)
    user_id = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    created_at = Column(DateTime, nullable=False)
    id_role = Column(Integer, ForeignKey('Role_progect.id'))

class Task(Base):
    __tablename__ = 'tasks'
    
    task_id = Column(Integer, primary_key=True, autoincrement=True)
    task_name = Column(Text, nullable=False)
    task_description = Column(Text, nullable=False)
    task_file = Column(Text)
    creator_id = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    created_at = Column(DateTime, nullable=False)
    project_id = Column(Integer, ForeignKey('project.project_id'), nullable=False)
    status_id = Column(Integer, ForeignKey('status.status_id'))

class Status(Base):
    __tablename__ = 'status'
    status_id = Column(Integer, primary_key=True, autoincrement=True)
    status_name = Column(String(255), nullable=False)
    status_description = Column(Text)
    progect_id = Column(Integer, ForeignKey('project.project_id'), nullable=False)

class TaskStatus(Base):
    __tablename__ = 'Task_status'
    
    task_status_id = Column(Integer, primary_key=True, autoincrement=True)
    task_id = Column(Integer, ForeignKey('tasks.task_id'), nullable=False)
    executor_id = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    status_id = Column(Integer, ForeignKey('status.status_id'), nullable=False)

def create_database():
    Base.metadata.create_all(bind=engine)