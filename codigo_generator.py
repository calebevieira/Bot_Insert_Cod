import secrets

# caracteres permitidos (sem 0,O,I,1)
CARACTERES = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"

# tamanho do código
TAMANHO_CODIGO = 6

# conjunto para evitar repetição
codigos_gerados = set()


def gerar_codigo():

    while True:

        codigo = ''.join(secrets.choice(CARACTERES) for _ in range(TAMANHO_CODIGO))

        # evita repetir código
        if codigo not in codigos_gerados:
            codigos_gerados.add(codigo)
            return codigo