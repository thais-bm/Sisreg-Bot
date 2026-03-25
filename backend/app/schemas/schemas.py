from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import List, Optional
from datetime import datetime
import re

# --- SCHEMAS DE POSTO ---
class PostoBase(BaseModel):
    nome_posto: str

class PostoRead(PostoBase):
    id: int
    class ConfigDict:
        from_attributes = True

# --- SCHEMAS DE USUÁRIO ---
class UserBase(BaseModel):
    nome: str
    email: EmailStr
    telefone: str
    
    @field_validator('telefone')
    @classmethod
    def validate_phone(cls, v):
        # Regex simples para validar formato +55 DDD Número
        # Aceita: +5592988887777 ou 5592988887777
        pattern = r"^\+?55\d{2}9?\d{8}$"
        if not re.match(pattern, v):
            raise ValueError("Telefone deve estar no formato +55DDD9XXXXXXXX")
        return v

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserRead(UserBase):
    id: int
    class ConfigDict:
        from_attributes = True

# --- SCHEMAS DE PACIENTE ---
class PatientBase(BaseModel):
    nome_completo: str

class PatientCreate(PatientBase):
    posto_ids: List[int]

class PatientRead(PatientBase):
    id: int
    postos: List[str] = []

    @field_validator('postos', mode='before')
    @classmethod
    def extract_names(cls, v):
        if isinstance(v, list) and v and not isinstance(v[0], str):
            return [p.nome_posto for p in v]
        return v

    class ConfigDict:
        from_attributes = True

# --- SCHEMAS DE AGENDAMENTO ---
class AppointmentCreate(BaseModel):
    paciente_id: int
    numero_solicitacao: str
    texto_completo: str

class AppointmentRead(BaseModel):
    id: int
    texto_completo: str
    notificado: bool
    data_descoberta: datetime
    class ConfigDict:
        from_attributes = True