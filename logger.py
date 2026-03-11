def salvar_codigo(codigo):

    with open("logs/codigos_validos.txt", "a") as arquivo:
        arquivo.write(codigo + "\n")