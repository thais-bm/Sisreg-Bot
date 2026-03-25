# Funcoes de segurança

import jwt
from pwdlib import PasswordHash
from jwt.exceptions import InvalidTokenError
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

password_hash = PasswordHash.recommended()
oauth_scheme = OAuth2PasswordBearer(tokenUrl='/auth/login')

SECRET_KEY = "blablablabla"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
ALGORITHM = 'HS256'

# ======= Funções relacionadas a senhas ======= 
def verify_password(plain_password, hashed_password) -> bool:
    """Compara a senha escrita com a senha codificada"""
    if isinstance(hashed_password, bytes):
        hashed_password = hashed_password.decode('utf-8')
    return password_hash.verify(plain_password, hashed_password)

def get_password_hash(password):
    """Cria o hash codificado com base na senha"""
    return password_hash.hash(password)

# ======= Funções relacionadas ao token ======= 
def create_acess_token(data: dict):
    """Cria token de login com base em um dicionario"""
    to_encode = data.copy()
    expire = datetime.now(tz=ZoneInfo('UTC')) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({'exp': expire})
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return encoded_jwt

def create_recovery_token(user):
    """Cria token de recuperacao de conta"""
    pass
    
def verify_recovery_token(token: str):
    """Verifica o token de recuperaçaõ de conta"""
    pass

# ======= Funções relacionadas a verificação ======= 
def get_current_user():
    pass


