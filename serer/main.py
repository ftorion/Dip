from datetime import datetime, timedelta
from typing import Optional
import os
from dotenv import load_dotenv

from fastapi import FastAPI, Depends, HTTPException, status, Query
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session, joinedload

from model import SessionLocal, create_database, User, ChatProject, ChatParticipant, Project, Task, ProjectParticipant, Message, TaskStatus, Status, RoleProject
from schemas import *
from sqlalchemy.orm import load_only

load_dotenv()
app = FastAPI()

# Конфигурация
SECRET_KEY = os.getenv("SECRET_KEY")
REFRESH_SECRET_KEY = os.getenv("REFRESH_SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE = 30  # minutes
REFRESH_TOKEN_EXPIRE = 7  # days

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
async def startup():
    create_database()

# Auth utils
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict):
    expires = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE)
    data.update({"exp": expires})
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(data: dict):
    expires = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRE)
    data.update({"exp": expires})
    return jwt.encode(data, REFRESH_SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(
    token: str = Depends(oauth2_scheme), 
    db: Session = Depends(get_db)
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        login: str = payload.get("sub")
        if login is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.login == login).first()
    if user is None:
        raise credentials_exception
    return user

# Эндпоинты
@app.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.login == user.login).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Login already registered")
    
    hashed_password = get_password_hash(user.password)
    new_user = User(
        login=user.login,
        password_hash=hashed_password,
        email=user.email,
        created_at=datetime.now()
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.login == form_data.username).first()
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect login or password",
        )
    
    return {
        "access_token": create_access_token({"sub": user.login}),
        "refresh_token": create_refresh_token({"sub": user.login}),
        "token_type": "bearer",
    }

@app.get("/me", response_model=UserResponse)
def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user

@app.post("/create_project", response_model=ProjectResponse)
def create_project(
    project: ProjectCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_project = Project(
        project_name=project.project_name,
        creater_id=current_user.user_id,
        created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
    
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    # Add creator to participants
    participant = ProjectParticipant(
        project_id=new_project.project_id,
        user_id=current_user.user_id,
        created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
    db.add(participant)
    db.commit()
    
    return new_project

@app.delete("/del_project/{project_id}")
def delete_project(project_id: int,current_user: User = Depends(get_current_user), db: Session = Depends(get_db)): 
    project = db.query(Project).get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    if project.creater_id != current_user.user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    db.delete(project)
    db.commit()
    return {"message": "Project deleted"}

@app.post("/create_chat")
def create_chat(
    chat_data: ChatCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user2 = db.query(User).get(chat_data.user2_id)
    if not user2:
        raise HTTPException(status_code=404, detail="User not found")
    
    new_chat = ChatProject(
        chat_name=f"{current_user.login} & {user2.login}",
        created_at=datetime.now(),
        is_group_chat=False,
        creater_id=current_user.user_id
    )
    
    db.add(new_chat)
    db.commit()
    
    # Add participants
    participants = [
        ChatParticipant(user_id=current_user.user_id, chat_id=new_chat.chat_id, joined_at=datetime.now()),
        ChatParticipant(user_id=user2.user_id, chat_id=new_chat.chat_id, joined_at=datetime.now())
    ]
    db.add_all(participants)
    db.commit()
    
    return {"chat_id": new_chat.chat_id}

@app.post("/create_task", response_model=TaskResponse)
def create_task(
    task_data: TaskCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project = db.query(Project).get(task_data.project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Check permissions
    if project.creater_id != current_user.user_id:
        participant = db.query(ProjectParticipant).filter(
            ProjectParticipant.project_id == task_data.project_id,
            ProjectParticipant.user_id == current_user.user_id
        ).first()
        if not participant:
            raise HTTPException(status_code=403, detail="No access")
    
    new_task = Task(
        task_name=task_data.task_name,
        task_description=task_data.description,
        creator_id=current_user.user_id,
        created_at=datetime.now(),
        project_id=task_data.project_id
    )
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@app.get("/get_projects", response_model=list[ProjectResponse])
def get_projects(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    participated = db.query(Project).join(ProjectParticipant).filter(
        ProjectParticipant.user_id == current_user.user_id
    ).all()
    return participated

@app.delete("/del_task/{task_id}", response_model=DeleteResponse)
def delete_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Получаем задачу
    task = db.query(Task).filter(Task.task_id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Проверяем права доступа
    project = db.query(Project).filter(Project.project_id == task.project_id).first()
    
    # Может удалять создатель задачи или создатель проекта
    if task.creator_id != current_user.user_id and project.creater_id != current_user.user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to delete this task"
        )
    
    # Удаляем связанные статусы задачи
    db.query(TaskStatus).filter(TaskStatus.task_id == task_id).delete()
    
    # Удаляем саму задачу
    db.delete(task)
    db.commit()
    
    return {"message": "Task deleted successfully"}

@app.get("/chats/", response_model=list[ChatResponse])
def get_user_chats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение списка чатов текущего пользователя"""
    try:
        # Явное указание условия JOIN и жадная загрузка
        chats = db.query(ChatProject).\
        join(ChatParticipant, ChatProject.chat_id == ChatParticipant.chat_id).\
        options(
            load_only(
                ChatProject.chat_id,
                ChatProject.chat_name,
                ChatProject.created_at,
                ChatProject.is_group_chat,
                ChatProject.creater_id
            )
        ).\
        filter(ChatParticipant.user_id == current_user.user_id).\
        all()
            
        return chats
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Database error: {str(e)}"
        )


@app.get("/chats/{chat_id}/messages", response_model=list[MessageResponse])
async def get_chat_messages(
    chat_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Получение сообщений из чата"""
    participant = db.query(ChatParticipant).filter(
        ChatParticipant.chat_id == chat_id,
        ChatParticipant.user_id == current_user.user_id
    ).first()
    
    if not participant:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not a participant of this chat"
        )
    
    messages = db.query(Message).filter(
        Message.chat_id == chat_id
    ).order_by(Message.sent_at.asc()).all()
    
    return messages

@app.post("/chats/{chat_id}/messages", response_model=MessageResponse)
async def send_message(
    chat_id: int,
    message_data: MessageCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Отправка сообщения в чат"""
    participant = db.query(ChatParticipant).filter(
        ChatParticipant.chat_id == chat_id,
        ChatParticipant.user_id == current_user.user_id
    ).first()
    
    if not participant:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not a participant of this chat"
        )
    
    new_message = Message(
        chat_id=chat_id,
        user_id=current_user.user_id,
        message_text=message_data.message_text,
        sent_at=datetime.now()
    )
    
    db.add(new_message)
    db.commit()
    db.refresh(new_message)
    
    return new_message

@app.delete("/del_chat/{chat_id}")
def delete_chat(
    chat_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Удаление чата"""
    chat = db.query(ChatProject).get(chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    
    if chat.creater_id != current_user.user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    # Удаляем связанные сообщения и участников
    db.query(Message).filter(Message.chat_id == chat_id).delete()
    db.query(ChatParticipant).filter(ChatParticipant.chat_id == chat_id).delete()
    
    db.delete(chat)
    db.commit()
    return {"message": "Chat deleted successfully"}

@app.get("/assigned", response_model=list[AssignedTaskResponse])
def get_assigned_tasks(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Получение списка задач, назначенных текущему пользователю
    """
    try:
        # Явное указание условия JOIN
        assigned_tasks = db.query(Task)\
            .join(TaskStatus, Task.task_id == TaskStatus.task_id)\
            .filter(TaskStatus.executor_id == current_user.user_id)\
            .all()

        result = []
        for task in assigned_tasks:
            status = db.query(Status).get(task.status_id)
            project = db.query(Project).get(task.project_id)

            result.append({
                "task_id": task.task_id,
                "task_name": task.task_name,
                "description": task.task_description,
                "status": status.status_name if status else "Не указан",
                "project_name": project.project_name if project else "Не указан",
                "created_at": task.created_at,
                "deadline": task.deadline,
                "project_id": task.project_id
            })
            
        return result  # Возвращаем результат ВНЕ блока try

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Ошибка при получении задач: {str(e)}"
        )
@app.delete("/projects/{project_id}/remove_user/{user_id}")
def remove_user_from_project(
    project_id: int,
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Проверка существования проекта
    project = db.query(Project).get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Проверка прав (только создатель проекта может удалять)
    if project.creater_id != current_user.user_id:
        raise HTTPException(status_code=403, detail="Only project owner can remove users")
    
    # Поиск участника для удаления
    participant = db.query(ProjectParticipant).filter(
        ProjectParticipant.project_id == project_id,
        ProjectParticipant.user_id == user_id
    ).first()
    
    if not participant:
        raise HTTPException(status_code=404, detail="User not found in project")
    
    db.delete(participant)
    db.commit()
    return {"message": "User removed from project"}

# Эндпоинт для добавления участника в проект
@app.post("/projects/{project_id}/add_user/{user_id}")
def add_user_to_project(
    project_id: int,
    user_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Проверка существования проекта
    project = db.query(Project).get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    
    # Проверка прав (только создатель проекта может добавлять)
    if project.creater_id != current_user.user_id:
        raise HTTPException(status_code=403, detail="Only project owner can add users")
    
    # Проверка существования пользователя
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Проверка, не является ли пользователь уже участником
    existing = db.query(ProjectParticipant).filter(
        ProjectParticipant.project_id == project_id,
        ProjectParticipant.user_id == user_id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="User already in project")
    
    # Добавление участника
    new_participant = ProjectParticipant(
        project_id=project_id,
        user_id=user_id,
        created_at=datetime.now(),
        id_role=None  # Можно указать роль по умолчанию
    )
    
    db.add(new_participant)
    db.commit()
    return {"message": "User added to project"}

@app.get("/projects/{project_id}", response_model=FullProjectResponse)
def get_project_details(
    project_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Проверка участия пользователя
    participant = db.query(ProjectParticipant).filter(
        ProjectParticipant.project_id == project_id,
        ProjectParticipant.user_id == current_user.user_id
    ).first()
    
    if not participant:
        raise HTTPException(status_code=403, detail="Access denied")

    # Получение проекта
    project = db.query(Project).filter(Project.project_id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Получение участников с ролями
    participants_query = db.query(
        User.user_id,
        User.login,
        User.email,
        RoleProject.role_name
    ).join(ProjectParticipant, User.user_id == ProjectParticipant.user_id)\
     .outerjoin(RoleProject, ProjectParticipant.id_role == RoleProject.id)\
     .filter(ProjectParticipant.project_id == project_id)

    participants_data = [{
        "user_id": p.user_id,
        "login": p.login,
        "email": p.email,
        "role": p.role_name
    } for p in participants_query.all()]

    # Получение задач
    tasks = db.query(Task).filter(Task.project_id == project_id).all()
    tasks_data = [{
        "task_id": t.task_id,
        "task_name": t.task_name,
        "description": t.task_description,  # Используем правильное имя поля из БД
        "created_at": t.created_at,
        "project_id": t.project_id,
        "creator_id": t.creator_id
    } for t in tasks]

    # Получение ролей проекта
    roles = db.query(RoleProject).filter(RoleProject.progect_id == project_id).all()
    roles_data = [{"id": r.id, "name": r.role_name} for r in roles]

    # Получение статусов
    statuses = db.query(Status)\
                .join(Task, Status.status_id == Task.status_id)\
                .filter(Task.project_id == project_id)\
                .distinct()\
                .all()
    
    statuses_data = [{"status_id": s.status_id, "status_name": s.status_name , "status_description" : s.status_description} for s in statuses]

    return {
        "project": {
            "project_id": project.project_id,
            "project_name": project.project_name,
            "creater_id": project.creater_id,
            "created_at": project.created_at
        },
        "participants": participants_data,
        "tasks": tasks_data,
        "roles": roles_data,
        "statuses": statuses_data
    }
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)