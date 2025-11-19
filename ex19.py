def saudar(name):
    return f" Olá, {name}! Seja bem-vindo (a) ao mundo python!"
 
name_usuario = input("Digite seu nome: ")

mensagem = saudar(name_usuario)
print(mensagem)