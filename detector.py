import pyautogui

def popup_detectado():
    try:
        local = pyautogui.locateOnScreen(
            "imagens/parabens.png",
            confidence=0.8
        )
        return local is not None
    except:
        return False


def clicar_fechar():
    try:
        botao = pyautogui.locateOnScreen(
            "imagens/fechar.png",
            confidence=0.8
        )

        if botao:
            pyautogui.click(pyautogui.center(botao))

    except:
        pass