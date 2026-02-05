from fastapi import FastAPI, Depends, HTTPException, Query, Header
from typing import Optional

app = FastAPI()


# Dependência 1: lê as credenciais
def get_credentials(
    username: Optional[str] = Query(None),
    password: Optional[str] = Query(None),
    x_username: Optional[str] = Header(None),
    x_password: Optional[str] = Header(None),
):
    """
    Lê username e password da query string ou dos headers.
    Prioriza query string, mas aceita headers.
    """

    user = username or x_username
    pwd = password or x_password

    return {
        "username": user,
        "password": pwd
    }


# Dependência 2: valida o usuário
def check_user(credentials: dict = Depends(get_credentials)):
    username = credentials.get("username")
    password = credentials.get("password")

    # Critério simples de validação (exemplo)
    if username != "admin" or password != "1234":
        raise HTTPException(
            status_code=401,
            detail="Credenciais inválidas"
        )

    return username


# Rota que recebe o usuário via dependência
@app.get("/me")
def me(current_user: str = Depends(check_user)):
    return {"message": f"Olá, {current_user}"}


# Rota protegida via decorator
@app.get("/status", dependencies=[Depends(check_user)])
def status():
    return {"status": "ok"}
