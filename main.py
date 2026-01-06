from users import create_user, find_user
from auth import hash_password, verify_password


def menu():
    print("\n1 - Cadastrar")
    print("2 - Login")
    print("0 - Sair")


#o programa roda dentro do laço
while True:
    menu()
    
    option = input("Escolha: ")

    if option == "1":
        username = input("Usuário: ") #pede usuario
        password = input("Senha: ") #pede senha
        
        create_user(username, hash_password(password)) #cria um usuario com a senha ja com hash
        print("Usuário criado com sucesso!")


    elif option == "2":
        username = input("Usuário: ") #pede usuario
        password = input("Senha: ") #pede senha

        user = find_user(username) #verifica os usuarios

        #se ja tiver usuario cadastrado e a senha correta...
        if user and verify_password(password, user["password"]):
            print("Login realizado com sucesso!")
        else:
            print("Usuário ou senha inválidos")


    elif option == "0":
        print("Encerrando")
        #parar o laço 
        break
