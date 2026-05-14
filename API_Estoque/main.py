# py -m pip install fastapi #
# py -m pip install uvicorn # 
# py -m uvicorn main:app --reload / Comando de execução do projeto
# Métodos GET / POST / PUT / DELETE API -  Esses são os 4 métodos HTTP principais que toda API REST usa.




from fastapi import FastAPI, HTTPException

app = FastAPI()

estoque = {
    1: {
        "nome": "Notebook Dell Inspiron 15",
        "categoria": "Eletrônicos",
        "preco": 3499.90,
        "quantidade": 12,
        "fornecedor": "Dell Brasil",
    },
    2: {
        "nome": "Mouse Logitech MX Master 3",
        "categoria": "Periféricos",
        "preco": 549.00,
        "quantidade": 45,
        "fornecedor": "Logitech",
    },
    3: {
        "nome": "Teclado Mecânico Redragon Kumara",
        "categoria": "Periféricos",
        "preco": 289.90,
        "quantidade": 30,
        "fornecedor": "Redragon",
    },
    4: {
        "nome": "Monitor LG UltraWide 29\"",
        "categoria": "Monitores",
        "preco": 1899.00,
        "quantidade": 8,
        "fornecedor": "LG Electronics",
    },
    5: {
        "nome": "Cadeira Gamer ThunderX3",
        "categoria": "Mobiliário",
        "preco": 1299.50,
        "quantidade": 5,
        "fornecedor": "ThunderX3",
    },
}

@app.get ("/")
def home():
     return {"Usuarios": len(estoque)}

@app.get ("/estoque")
def listar_estoque():
     return estoque

@app.get("/estoque/{id_estoque}")  
def pegar_usuario(id_estoque: int):  
    if id_estoque in estoque:  
        return estoque[id_estoque]  
    raise HTTPException(status_code=404, detail="Estoque não encontrado")

@app.put

@app.post

@app.delet

