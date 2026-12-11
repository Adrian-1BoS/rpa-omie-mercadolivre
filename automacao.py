import pyautogui as pg
import time
pg.PAUSE = 0.6

# pg.write > escrever um texto
# pg.click > clicar do mause
# pg.press > apertar uma tecla
# pg.hotkey > para atalhos como ctrl c ctrl v

#Passo 1 entrar no omie https://portal.omie.com.br/meus-aplicativos
# abrir navegador

pg.press("win")
pg.write("calculadora")
pg.press("enter")
time.sleep(2)
pg.press("win")
pg.write("chrome")
pg.press("enter")
pg.write("https://portal.omie.com.br/meus-aplicativos")
pg.press("enter")

#aqui vamos abrir a aba de vendas do ML pelo atalho na barra de tarefa
pg.hotkey("ctrl", "t")
pg.click(x=446, y=100)

time.sleep(6)
pg.click(x=551, y=282)
pg.scroll(-300)
pg.click(x=125, y=461)

#Aqui ele voltara para o OMIE
time.sleep(1)
pg.hotkey("ctrl", "pagedown")

# PAUSA DE 2 segundos
time.sleep(2)

pg.click(x=345, y=619)
#pode variar, o normal é o valor (x=362, y=565). Por motivo de "live" o botão "acesso" estava em (x=345, y=619)

time.sleep(4)
pg.click(x=362, y=565)

time.sleep(2)
pg.click(x=566, y=461)

# Define o número de repetições
repetitions = 1

for _ in range(repetitions):
    # Abre o pedido do cliente no Omie
    time.sleep(5)
    pg.click(x=125, y=393, clicks=2)

    # Frete e outros ... aqui vou preencher tudo de acordo
    time.sleep(9)
    pg.click(x=499, y=392)

    time.sleep(4)
    pg.click(x=425, y=453)
    pg.write("MERCADO ENVIOS SERVICOS DE LOGISTICA LTDA.")
    pg.press("tab")

    time.sleep(0.5)
    pg.click(x=311, y=515, clicks=2)
    pg.write("1")

    pg.click(x=459, y=515)
    pg.write("Volume")

    pg.click(x=736, y=454)
    time.sleep(1)
    pg.click(x=632, y=497)

    pg.click(x=699, y=581)
    pg.write("0")
    # Frete e + concluído

    # Informações adicionais
    pg.click(x=683, y=395)
    pg.click(x=547, y=450)
    time.sleep(1)
    pg.click(x=302, y=194)
    #nessa acao de baixo ele copiara o n° da venda. Muito importante para colocarmos o preço no produto futuramente
    pg.click(x=281, y=511)
    pg.hotkey("ctrl","c")

    #aqui ele vai voltar para a pagina de itens
    pg.click(x=241, y=391)
    pg.click(x=348, y=438)

    #aqui voltaremos para o ML
    pg.hotkey("ctrl", "pagedown")

    #no ML aqui ele chega na parte que nos intereça, as vendas de hoje(x=239, y=166).
    time.sleep(2)

    pg.click(x=239, y=166)
    pg.hotkey("ctrl", "a")
    #aqui ele colou o n° do anuncio que esta la no omie
    pg.hotkey("ctrl", "v")
    pg.press("enter")

    #aqui ele abrira a venda do ML
    time.sleep(3)
    pg.click(x=277, y=353)
    pg.click(x=419, y=360)

    #copiara o valor da compra
    time.sleep(2)
    pg.click(x=1207, y=546, clicks=2)
    pg.hotkey("ctrl", "c")

    #agora vamos para a calculadora para filtrar a quantia de compra de 1 unico produto

    pg.hotkey("alt", "tab")

    pg.press("delete")

    pg.hotkey("ctrl", "v")
    time.sleep(1)
    pg.click(x =- 51, y=471)
    #aqui pegaremos a quantidade de unidades vendidas e dividiremos pelo volor da compra

    pg.hotkey("alt", "tab")

    pg.click(x=726, y=605, clicks=2)

    pg.hotkey("ctrl", "c")

    pg.hotkey("alt", "tab")

    pg.hotkey("ctrl", "v")
    pg.press("enter")

    pg.hotkey("ctrl", "a")
    pg.hotkey("ctrl", "c")
    pg.hotkey("alt", "tab")
    time.sleep(1)
    pg.click(x=18, y=60)

    #filtor ok

    #voltaremos para a pagina do omie
    pg.hotkey("ctrl", "pageup")

    #colemos o valor da calculadora no preço da nota
    time.sleep(2)
    pg.click(x=315, y=343)
    pg.hotkey("ctrl", "v")

    # Salvando
    pg.click(x=97, y=190)

    #Sai
    time.sleep(10)
    pg.click(x=30, y=149)
    time.sleep(8)
    #pg.click(x=30, y=149)

    # Ação de arrastar
    time.sleep(4)
    pg.moveTo(x=125, y=393)
    pg.dragTo(x=789, y=388, duration=0.6)