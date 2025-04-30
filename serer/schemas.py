from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    login: str
    email: EmailStr

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserResponse(UserBase):
    user_id: int
    name: Optional[str]
    surname: Optional[str]
    patronymic: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str

class ProjectCreate(BaseModel):
    project_name: str = Field(..., min_length=3, max_length=255)

class ProjectResponse(BaseModel):
    project_id: int
    project_name: str
    creater_id: int
    created_at: datetime

    class Config:
        orm_mode = True

class TaskCreate(BaseModel):
    task_name: str = Field(..., min_length=3)
    description: str = Field(..., min_length=10)
    project_id: int = Field(..., gt=0)

class TaskUpdate(BaseModel):
    task_name: Optional[str] = None
    description: Optional[str] = None
    status_id: Optional[int] = None

class TaskResponse(BaseModel):
    task_id: int
    task_name: str
    description: str
    created_at: datetime
    project_id: int
    creator_id: int

    class Config:
        orm_mode = True

class ChatCreate(BaseModel):
    user2_id: int = Field(..., gt=0)

class DeleteResponse(BaseModel):
    message: str

class AssignedTaskResponse(BaseModel):
    task_id: int
    task_name: str
    description: Optional[str] = None
    status: str
    project_name: str
    created_at: datetime
    deadline: Optional[datetime] = None  # если есть поле с сроком выполнения
    project_id: int

    class Config:
        orm_mode = True

class ChatResponse(BaseModel):
    chat_id: int
    chat_name: str
    created_at: datetime
    is_group_chat: bool
    creater_id: int

    class Config:
        orm_mode = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

class MessageResponse(BaseModel):
    message_id: int
    chat_id: int
    user_id: int
    message_text: str
    sent_at: datetime

    class Config:
        orm_mode = True

class MessageCreate(BaseModel):
    message_text: str = Field(..., min_length=1, max_length=1000)

class StatusResponse(BaseModel):
    status_id: int
    status_name: str
    status_description : str

    class Config:
        orm_mode = True

class RoleResponse(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True


class ParticipantResponse(BaseModel):
    user_id: int
    login: str
    email: str
    role: Optional[str]  # Может быть None, если роль не назначена

    class Config:
        orm_mode = True

class TaskResponse(BaseModel):
    task_id: int
    task_name: str
    description: str  # Теперь соответствует task_description из БД через маппинг
    created_at: datetime
    project_id: int
    creator_id: int

    class Config:
        orm_mode = True

class FullProjectResponse(BaseModel):
    project: ProjectResponse
    participants: list[ParticipantResponse]
    tasks: list[TaskResponse]
    roles: list[RoleResponse]
    statuses: list[StatusResponse]