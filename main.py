import pyautogui
import time
import pyperclip

from codigo_generator import gerar_codigo
from detector import popup_detectado, clicar_fechar
from logger import salvar_codigo
from config import TEMPO_ESPERA


# POSIÇÕES FIXAS NA TELA
MENU_PRESENTE = (1103, 794)
CAMPO_CODIGO = (921, 514)
BOTAO_CONFIRMAR = (953, 748)


print("\nBOT RPA iniciado\n")


# LIMPAR CAMPO DE TEXTO
def limpar_campo():

    pyautogui.click(CAMPO_CODIGO)
    time.sleep(0.2)

    pyautogui.hotkey("ctrl", "a")
    time.sleep(0.1)

    pyautogui.press("backspace")
    time.sleep(0.1)

    # limpeza extra
    for _ in range(6):
        pyautogui.press("backspace")



# COLAR CÓDIGO COM VERIFICAÇÃO
def colar_codigo(codigo):

    tentativas = 0

    while tentativas < 2:

        limpar_campo()

        pyperclip.copy(codigo)
        time.sleep(0.2)

        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.2)

        # copiar conteúdo do campo
        pyautogui.hotkey("ctrl", "a")
        pyautogui.hotkey("ctrl", "c")

        texto = pyperclip.paste().strip()

        # verificar se colou corretamente
        if texto == codigo:

            return True

        print("Falha ao colar, tentando novamente...")

        tentativas += 1

    return False


# LOOP PRINCIPAL
while True:

    try:

        codigo = gerar_codigo()

        # abrir menu
        pyautogui.click(MENU_PRESENTE)
        time.sleep(0.1)

        # clicar campo
        pyautogui.click(CAMPO_CODIGO)
        time.sleep(0.08)

        # colar código com verificação
        sucesso = colar_codigo(codigo)

        if not sucesso:

            print("Não conseguiu colar o código, pulando...")
            continue

        # pressionar ENTER
        pyautogui.press("enter")
        time.sleep(0.08)

        # clicar confirmar
        pyautogui.click(BOTAO_CONFIRMAR)

        # esperar resposta
        time.sleep(TEMPO_ESPERA)

        # verificar popup
        if popup_detectado():

            print("CÓDIGO VÁLIDO:", codigo)

            salvar_codigo(codigo)

            clicar_fechar()

            time.sleep(0.08)

        print("Testado:", codigo)

        # limpar campo
        limpar_campo()


    except Exception as erro:

        print("Erro detectado:", erro)

        pyautogui.press("esc")
        time.sleep(0.08)