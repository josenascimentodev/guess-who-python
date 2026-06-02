import random
import unicodedata

pessoas = [
    {
        "nome": "José",
        "idade": 16,
        "nacionalidade": "brasil"
    },
    {
        "nome": "Kevin",
        "idade": 16,
        "nacionalidade": "cabo verde"
    },
    {
        "nome": "Luis",
        "idade": 18,
        "nacionalidade": "cabo verde"
    },
    {
        "nome": "Rodrigo",
        "idade": 16,
        "nacionalidade": "portugal"
    },
    {
        "nome": "Carlos",
        "idade": 16,
        "nacionalidade": "brasil"
    },
    {
        "nome": "Adilson",
        "idade": 18,
        "nacionalidade": "guiné-bissau"
    },
    {
        "nome": "Edmauro",
        "idade": 18,
        "nacionalidade": "angola"
    },
    {
        "nome": "Mustafa",
        "idade": 16,
        "nacionalidade": "guiné-bissau"
    },
    {
        "nome": "Ruben",
        "idade": 16,
        "nacionalidade": "portugal"
    },
    {
        "nome": "Felipe",
        "idade": 41,
        "nacionalidade": "portugal"
    }
]

def normalizar(texto):
    texto = texto.strip()
    texto = texto.lower()

    texto = ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    )

    return texto

def definir_tentativas():
    print("Escolha a dificuldade do jogo:")
    print("1. Fácil")
    print("2. Médio")
    print("3. Difícil")
    escolha = input("Digite o número da dificuldade desejada: ")
    while True:
        if escolha == "1":
            return 10
        elif escolha == "2":
            return 5
        elif escolha == "3":
            return 3
        else:
            print("Opção inválida. Por favor, escolha uma dificuldade válida.")
            escolha = input("Digite o número da dificuldade desejada: ")

def escolher_pessoa():
    pessoasecreta = random.choice(pessoas)
    return pessoasecreta

def procurar_pessoa():
    while True:
      pessoa_tentativa = input("Tente adivinhar a pessoa secreta: ")
      for pessoa in pessoas:
          if normalizar(pessoa["nome"]) == normalizar(pessoa_tentativa):
              return pessoa
      else:
          print("Pessoa não encontrada. Tente novamente.")
          pass

def verificar_dados(pessoa_secreta, pessoa_tentativa, tentativa_restante, tentativa_inicial):
    if pessoa_secreta["nome"] == pessoa_tentativa["nome"]:
        return (f"Você ganhou! A pessoa secreta era: {pessoa_secreta['nome']}. \n pontuação: {calcular_pontuacao(tentativa_restante,tentativa_inicial)}")
    
    elif pessoa_secreta["idade"] == pessoa_tentativa["idade"] and pessoa_secreta["nacionalidade"] != pessoa_tentativa["nacionalidade"]:
        return (f"{pessoa_tentativa['idade']} ✓\n{pessoa_tentativa['nacionalidade']} ☓\nTentativas restantes: {tentativa_restante}")
    
    elif pessoa_secreta["nacionalidade"] == pessoa_tentativa["nacionalidade"] and pessoa_secreta["idade"] != pessoa_tentativa["idade"]:
        if pessoa_secreta['idade'] < pessoa_tentativa['idade']:
            return (f"{pessoa_tentativa['idade']} ↓\n{pessoa_tentativa['nacionalidade']} ✓\nTentativas restantes: {tentativa_restante}")
        else:
            return (f"{pessoa_tentativa['idade']} ↑\n{pessoa_tentativa['nacionalidade']} ✓\nTentativas restantes: {tentativa_restante}")
    
    elif pessoa_secreta["idade"] == pessoa_tentativa["idade"] and pessoa_secreta["nacionalidade"] == pessoa_tentativa["nacionalidade"]:
        return (f"{pessoa_tentativa['idade']} ✓\n{pessoa_tentativa['nacionalidade']} ✓\nTentativas restantes: {tentativa_restante}")
    
    else:
        if pessoa_secreta['idade'] < pessoa_tentativa['idade']:
            return (f"{pessoa_tentativa['idade']} ↓\n{pessoa_tentativa['nacionalidade']} ☓\nTentativas restantes: {tentativa_restante}")
        else:
            return (f"{pessoa_tentativa['idade']} ↑\n{pessoa_tentativa['nacionalidade']} ☓\nTentativas restantes: {tentativa_restante}")

def calcular_pontuacao(tentativa_restante,tentativa_inicial):
    pontuação = tentativa_restante / tentativa_inicial * 100
    pontuação = round(pontuação)
    return pontuação

def jogar():
    tentativa_inicial = definir_tentativas()
    tentativa_restante = tentativa_inicial
    pessoa_secreta = escolher_pessoa()
    while tentativa_restante > 0:
        pessoa_tentativa = procurar_pessoa()
        resultado = verificar_dados(pessoa_secreta, pessoa_tentativa, tentativa_restante, tentativa_inicial)
        if pessoa_secreta["nome"] != pessoa_tentativa["nome"]:
            print(resultado)
            tentativa_restante -= 1
        else:
            print(resultado)
            break
    else:
        print(f"Você perdeu! A pessoa secreta era: {pessoa_secreta['nome']}.")

print("Bem-vindo ao jogo de adivinhação de pessoas!")
print("Seu objetivo é tentar adivinhar a pessoa secreta.")
jogar()
