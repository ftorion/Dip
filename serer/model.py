from sqlalchemy import Column, Integer, String, Text, Date, Boolean, ForeignKey, JSON
from sqlalchemy.orm import relationshi, sessionmaker, relationship, create_engine
from sqlalchemy.schema import Identity
from sqlalchemy.ext.declarative import declarative_base

DATABASE_URL = "postgresql://username:password@localhost/dbname"
engine = create_engine(DATABASE_URL)

Base = declarative_base()
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class User(Base):
    __tablename__ = 'user'
    user_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    Login = Column(Text, nullable=False)
    Name = Column(String(255), nullable=False)
    password_hash = Column(Text, nullable=False)
    phone = Column(Text)
    email = Column(Text, nullable=False)
    surname = Column(String(255), nullable=False)
    patronymic = Column(String(255))
    created_at = Column(Date, nullable=False)

class ChatProgect(Base):
    __tablename__ = 'Chat_progect'
    chat_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    chat_name = Column(String(255), nullable=False)
    created_at = Column(Date, nullable=False)
    is_group_chat = Column(Boolean, nullable=False)
    Creater = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    
    creater = relationship("User")

class ChatParticipant(Base):
    __tablename__ = 'chat_participants'
    user_id = Column(Integer, ForeignKey('user.user_id'), primary_key=True)
    chat_id = Column(Integer, ForeignKey('Chat_progect.chat_id'), primary_key=True)
    joined_at = Column(Date, nullable=False)
    
    chat = relationship("ChatProgect")
    user = relationship("User")

class Message(Base):
    __tablename__ = 'Message'
    message_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    chat_id = Column(Integer, ForeignKey('Chat_progect.chat_id'), nullable=False)
    user_id = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    message_text = Column(Text, nullable=False)
    sent_at = Column(Date, nullable=False)
    
    chat = relationship("ChatProgect")
    user = relationship("User")

class Progect(Base):
    __tablename__ = 'Progect'
    Progect_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    Progect_name = Column(String(255), nullable=False)
    Creater = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    created_at = Column(Date, nullable=False)
    
    creater = relationship("User")

class RoleProgect(Base):
    __tablename__ = 'Role_progect'
    id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    Role_Name = Column(String(255), nullable=False)
    Role_rights = Column(JSON, nullable=False)
    Progect = Column(Integer, ForeignKey('Progect.Progect_id'), nullable=False)
    
    progect = relationship("Progect")

class ProjectParticipant(Base):
    __tablename__ = 'Project_participants'
    id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    Progect_id = Column(Integer, ForeignKey('Progect.Progect_id'), nullable=False)
    user_id = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    created_at = Column(Date, nullable=False)
    id_Role = Column(Integer, ForeignKey('Role_progect.id'))
    
    progect = relationship("Progect")
    user = relationship("User")
    role = relationship("RoleProgect")

class Task(Base):
    __tablename__ = 'Tasks'
    Tasks_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    Tasks_name = Column(Text, nullable=False)
    Tasks_description = Column(Text, nullable=False)
    Tasks_file = Column(Text)
    Tasks_creater = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    created_at = Column(Date, nullable=False)
    Progect_id = Column(Integer, ForeignKey('Progect.Progect_id'), nullable=False)
    
    creater = relationship("User")
    progect = relationship("Progect")

class Status(Base):
    __tablename__ = 'status'
    status_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    status_name = Column(String(255), nullable=False)
    status_description = Column(Text, nullable=False)

class TaskStatus(Base):
    __tablename__ = 'Task_status'
    Task_status_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    Task_is = Column(Integer, ForeignKey('Tasks.Tasks_id'), nullable=False)
    executor = Column(Integer, ForeignKey('user.user_id'), nullable=False)
    status_id = Column(Integer, ForeignKey('status.status_id'), nullable=False)
    
    task = relationship("Task")
    executor_user = relationship("User")
    status = relationship("Status")