from fastapi import FastAPI, HTTPException

app = FastAPI()

vendas = {
    1: {"item": "Camiseta", "preco": 49.90, "quantidade": 10},
    2: {"item": "Calça Jeans", "preco": 129.90, "quantidade": 5},
    3: {"item": "Tênis", "preco": 199.90, "quantidade": 8},
    4: {"item": "Boné", "preco": 39.90, "quantidade": 15},
}

@app.get("/")  #Decorator
def home():
    return {"Vendas": len(vendas)}

@app.get("/vendas/{id_venda}")
def pegar_venda(id_venda: int):
    if id_venda in vendas:
        return vendas[id_venda]
    else:
        raise HTTPException(status_code=404, detail="Venda não encontrada")



