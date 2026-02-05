# FastAPI – Exemplo de Dependências

Este projeto demonstra o uso de **dependências no FastAPI** para autenticação simples.

## O que é uma dependência no FastAPI?

Uma dependência é uma função que o FastAPI executa antes de uma rota.
Ela pode:
- Ler dados da requisição
- Validar informações
- Bloquear o acesso à rota
- Retornar dados reutilizáveis (ex: usuário autenticado)

As dependências são declaradas usando `Depends()`.

---

## Como rodar o projeto

1. Crie um ambiente virtual (opcional)
2. Instale as dependências:

```bash
pip install fastapi uvicorn
