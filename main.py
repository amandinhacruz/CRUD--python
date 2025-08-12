from entity.usuario import User
list_user = []
def menu():
    print("Escolha uma opção: ")
    print("1 - Criar usuário")
    print("2 - Deletar usuário")
    print("3 - Atualizar usuário")
    print("4 - Listar usuário")
    print("5 - Sair")
    return input("Digite o número da opção: ")


def check_option(option):
    if option.isnumeric():
        if int(option) < 1 or int(option) > 5:
            return True
    elif option.isalpha():
        return True
def check_menu_value():
    check_value = menu()
    while check_option(check_value):
        print("Valor Inválido")
        check_value = menu()
    return int(check_value)

def check_dataBase(list_values):
    return len(list_values) + 1

def create_user(list_user):
    print("*******************")
    nome = input("Digite o nome do usuário: ")
    telefone = input("Digite o telefone do usuário: ")
    email = input("Digite o e-mail do usuário: ")
    id = check_dataBase(list_user)
    return User(nome, telefone, email, id)

def save_user(user):
  list_user.append(user)

def search_user(user_id):
    for user in list_user:
        if user.get_id() == id:
            return user

def delete_user(user_id):
    if len(list_user) == 0:
        print("Nenhum usuário encontrado!")
        return

    user = search_user(user_id)
    if user is not None:
        print("**************")
        print(user.to_string())
        print(f"user in list: {user in list_user}, index: {list_user.index(user)}")
        list_user.remove(user)
        print("Usuário removido com sucesso.")
    else:
        print("Usuário não encontrado.")
def main():
    value = check_menu_value()
    while value != 5:
        if value == 1:
            save_user(create_user(list_user))
        if value == 2:
            id = int(input("Digite o Id do usuário:"))
            delete_user(id)
        value = check_menu_value()

if __name__=="__main__":
        main()
