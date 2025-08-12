class User:
    def __init__(self, nome, email, telefone, id):
        self.__nome = nome
        self.__email = email
        self.__telefone = telefone
        self.__id = id

    def get_nome(self):
        return self.__nome

    def get_email(self):
        return self.__email

    def get_telefone(self):
        return self.__telefone

    def get_id(self):
        return self.__id

    def set_email(self, email):
        self.__email = email

    def set_telefone(self, telefone):
        self.__telefone = telefone

    def to_String(self):
        return f"{self.get_nome()} - {self.get_email()} - {self.get_telefone()}"


