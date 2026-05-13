from fastapi import FastAPI, HTTPException  # Importa o FastAPI (framework) e HTTPException (para erros HTTP)
from pydantic import BaseModel  # Importa BaseModel para criar modelos de dados com validação automática

app = FastAPI()  # Cria a instância principal da aplicação FastAPI

# Dicionário simulando um banco de dados em memória com 3 usuários iniciais
usuarios = {
    1: {"nome": "Ana Silva", "email": "ana@email.com", "idade": 28},    # Usuário de id 1
    2: {"nome": "Carlos Souza", "email": "carlos@email.com", "idade": 35},  # Usuário de id 2
    3: {"nome": "Mariana Lima", "email": "mariana@email.com", "idade": 22},  # Usuário de id 3
}

class Usuario(BaseModel):  # Define o modelo de dados que será usado nas requisições POST e PUT
    nome: str   # Campo obrigatório do tipo texto
    email: str  # Campo obrigatório do tipo texto
    idade: int  # Campo obrigatório do tipo inteiro


@app.get("/")  # Rota GET na raiz "/" — retorna um resumo da API
def home():
    return {"Usuarios": len(usuarios)}  # Retorna a quantidade total de usuários cadastrados


@app.get("/usuarios")  # Rota GET "/usuarios" — retorna todos os usuários
def listar_usuarios():
    return usuarios  # Retorna o dicionário completo de usuários


@app.get("/usuarios/{id_usuario}")  # Rota GET com parâmetro de caminho — busca um usuário pelo id
def pegar_usuario(id_usuario: int):  # id_usuario é extraído da URL e convertido para inteiro
    if id_usuario in usuarios:  # Verifica se o id existe no dicionário
        return usuarios[id_usuario]  # Retorna os dados do usuário encontrado
    raise HTTPException(status_code=404, detail="Usuário não encontrado")  # Retorna erro 404 se não existir


@app.post("/usuarios/{id_usuario}")  # Rota POST — cria um novo usuário com o id informado na URL
def criar_usuario(id_usuario: int, usuario: Usuario):  # Recebe o id pela URL e os dados pelo corpo da requisição
    if id_usuario in usuarios:  # Verifica se já existe um usuário com esse id
        raise HTTPException(status_code=400, detail="Usuário já existe")  # Retorna erro 400 se já existir
    usuarios[id_usuario] = usuario.model_dump()  # Converte o modelo Pydantic para dicionário e salva
    return {"mensagem": "Usuário criado com sucesso", "usuario": usuarios[id_usuario]}  # Confirma a criação


@app.put("/usuarios/{id_usuario}")  # Rota PUT — atualiza os dados de um usuário existente
def atualizar_usuario(id_usuario: int, usuario: Usuario):  # Recebe o id pela URL e os novos dados pelo corpo
    if id_usuario not in usuarios:  # Verifica se o usuário existe antes de atualizar
        raise HTTPException(status_code=404, detail="Usuário não encontrado")  # Retorna erro 404 se não existir
    usuarios[id_usuario] = usuario.model_dump()  # Substitui os dados antigos pelos novos
    return {"mensagem": "Usuário atualizado com sucesso", "usuario": usuarios[id_usuario]}  # Confirma a atualização


@app.delete("/usuarios/{id_usuario}")  # Rota DELETE — remove um usuário pelo id
def deletar_usuario(id_usuario: int):  # Recebe o id do usuário a ser deletado pela URL
    if id_usuario not in usuarios:  # Verifica se o usuário existe antes de deletar
        raise HTTPException(status_code=404, detail="Usuário não encontrado")  # Retorna erro 404 se não existir
    deletado = usuarios.pop(id_usuario)  # Remove o usuário do dicionário e guarda os dados dele
    return {"mensagem": "Usuário deletado com sucesso", "usuario": deletado}  # Confirma a exclusão com os dados removidos
