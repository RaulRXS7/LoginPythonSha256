#aqui vou apenas guardar e buscar usuarios



#lista de armazenam dos usuarios
users = []

def create_user(username, password_hash): #criando função pra receber nome e senha já com sha256
    users.append({ #salvando um novo item
        "username": username, #contendo nome
        "password": password_hash #e senha com hash
    })

def find_user(username): #criando função de busca por nome
    for user in users: #para todos os usuarios...
        if user["username"] == username: #...se encontrar usuario com o nome inserido...
            return user #...retorne
    return None #caso contrário retorne não encontrado


