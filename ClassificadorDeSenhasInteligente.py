senha = input("Digite a senha: ")

pontos = 0

if "123" in senha:
    print("Senha inválida: contém a sequência 123")

else:

    if len(senha) >= 8:
        pontos = pontos + 1
    else:
        print("A senha deve ter pelo menos 8 caracteres")

    tem_numero = False
    
    for l in senha:
        
        if l >= "0" and l <= "9":
            tem_numero = True

    if tem_numero:
        pontos = pontos + 1
    
    else:
        print("A senha deve conter pelo menos um número")

    maiuscula = False
    minuscula = False

    for n in senha:
        
        if n >= "A" and n <= "Z":
            maiuscula = True
        
        if n >= "a" and n <= "z":
            minuscula = True

    if maiuscula and minuscula:
        pontos = pontos + 1
    
    else:
        print("A senha deve ter letras maiúsculas e minúsculas")


    especial = False
    especiais = "!@#$%&*"

    for m in senha:
        
        if m in especiais:
            especial = True

    if especial:
        
        pontos = pontos + 1
    
    else:
        print("A senha deve ter pelo menos um caractere especial (!@#$%&*)")


    if " " in senha:
        print("A senha não pode conter espaços")


    print("Pontuação:", pontos)

    if pontos <= 2:
        print("Classificação: Fraca")
    
    elif pontos == 3:
        print("Classificação: Média")
    
    else:
        print("Classificação: Forte")