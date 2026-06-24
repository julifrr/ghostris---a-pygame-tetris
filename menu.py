import json    #p ler e salvar o arquivo de scores
import os      #p verificar se o arquivo de scores existe
import pygame
from cores import Cores

ARQUIVO_SCORES = 'scores.json'  #nome do arquivo onde os scores ficam salvo

def carregar_scores():  #le os scores salvos do arquivo JSON
    if os.path.exists(ARQUIVO_SCORES):
        with open(ARQUIVO_SCORES, 'r') as f:
            return json.load(f)            # se o arquivo existe -> le e retorna a lista de scores
    return []  #se não existir ainda -> retorna lista vazia

def salvar_score(novo_score):  #adc um novo score e deixa só o TOP 5
    scores = carregar_scores()         #carrega scores existentes
    scores.append(novo_score)          #adiciona o novo score
    scores = sorted(scores, reverse=True)[:5]  #ordena do maior para o menor e pega só os 5 melhores
    with open(ARQUIVO_SCORES, 'w') as f:
        json.dump(scores, f)           #salva a lista atualizada no arquivo

def outline(tela, fonte, texto, cor_texto, cor_borda, rect, espessura=2):  #desenha o texto com contorno
    sombra = fonte.render(texto, True, cor_borda)  #o texto na cor da borda
    for dx in range(-espessura, espessura + 1):    # p cada deslocamento horizontal
        for dy in range(-espessura, espessura + 1):                     # e vertical
            if dx != 0 or dy != 0:                 #evita redesenhar no centro exato
                tela.blit(sombra, (rect.x + dx, rect.y + dy))  #desenha a sombra meio deslocada
    tela.blit(fonte.render(texto, True, cor_texto), rect)  #desenha o texto principal por cima

def desenhar_menu(tela, imagem_fundo):  #desenha a tela do menu principal e retorna os botões
    titulo_fonte = pygame.font.Font('fontes/Dark Alley.ttf', 95)
    fonte_botao  = pygame.font.Font('fontes/Dark Alley.ttf', 34)

    tela.blit(imagem_fundo, (0, 0))

    titulo = titulo_fonte.render('GHOSTRIS', True, Cores.verde_beetle)
    titulo_rect = titulo.get_rect(centerx=280, top=75)
    for dx in range(-1, 2):   #loop para "negrito manual" -> sobrepõe o texto levemente deslocado
        for dy in range(-1, 2):
            tela.blit(titulo_fonte.render('GHOSTRIS', True, Cores.verde_beetle),
                      (titulo_rect.x + dx, titulo_rect.y + dy))  #desenha em posições vizinhas

    btn_jogar = pygame.Rect(165, 260, 230, 52)  #retangulo invisivel do botao 'jogar'
    jogar_pontos = [                            #vertice do quadrilatero meio torto
        (btn_jogar.left + 5, btn_jogar.top),
        (btn_jogar.right - 3, btn_jogar.top + 4),
        (btn_jogar.right, btn_jogar.bottom - 5),
        (btn_jogar.left + 2, btn_jogar.bottom),
    ]
    pygame.draw.polygon(tela, (50, 0, 50), jogar_pontos)       # pinta o botão
    pygame.draw.polygon(tela, Cores.branco, jogar_pontos, 2)   # desenha a borda branca (espessura 2)

    jogar_surf = fonte_botao.render('jogar', True, Cores.verde_beetle)
    jogar_rect = jogar_surf.get_rect(center = btn_jogar.center)
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            tela.blit(fonte_botao.render('jogar', True, Cores.verde_beetle),
                      (jogar_rect.x + dx, jogar_rect.y + dy))

    subtitulo_fonte = pygame.font.Font('fontes/Dark Alley Straight.ttf', 25)
    subtitulo = subtitulo_fonte.render('tetris in pygame', True, Cores.branco)
    subtitulo_rect = subtitulo.get_rect(centerx=280, top=168)
    tela.blit(subtitulo, subtitulo_rect) #desenha o subtitulo

    btn_ranking = pygame.Rect(165, 322, 230, 52)  #retangulo invisivel do botao 'ranking'
    rank_pontos = [  #vertices do quadrilatero do botao de ranking
        (btn_ranking.left + 3, btn_ranking.top + 4),
        (btn_ranking.right, btn_ranking.top),
        (btn_ranking.right - 4, btn_ranking.bottom),
        (btn_ranking.left, btn_ranking.bottom - 3),
    ]
    pygame.draw.polygon(tela, (50, 0, 50), rank_pontos)
    pygame.draw.polygon(tela, Cores.branco, rank_pontos, 2)

    rank_surf = fonte_botao.render('ranking', True, Cores.verde_beetle)
    rank_rect = rank_surf.get_rect(center=btn_ranking.center)
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            tela.blit(fonte_botao.render('ranking', True, Cores.verde_beetle),
                      (rank_rect.x + dx, rank_rect.y + dy))

    return btn_jogar, btn_ranking  #retorna os rects dos botões para detectar cliques no loop principal

def desenhar_ranking(tela, imagem_fundo):  #desenha a tela de ranking e retorna o botão voltar
    titulo_fonte       = pygame.font.Font('fontes/Dark Alley.ttf', 60)
    fonte_numeros_rank = pygame.font.SysFont('Times New Normal', 28, bold=True)
    fonte_pts          = pygame.font.SysFont('Times New Normal', 28, bold=True)
    fonte_pequena      = pygame.font.Font('fontes/Dark Alley.ttf', 29)

    tela.blit(imagem_fundo, (0, 0))  # Desenha o fundo

    titulo = titulo_fonte.render('RANKING', True, Cores.verde_beetle)
    titulo_rect = titulo.get_rect(centerx=280, top=50)
    for dx in range(-1, 2):  # Efeito negrito no título
        for dy in range(-1, 2):
            tela.blit(titulo_fonte.render('RANKING', True, Cores.verde_beetle),
                      (titulo_rect.x + dx, titulo_rect.y + dy))

    scores = carregar_scores()  #carrega o top 5 salvo
    caixa_pontos = [   #vértices do polígono que envolve a lista de scores
        (120, 132),    # superior esquerdo
        (420, 140),    # superior direito
        (410, 470),    # inferior direito
        (120, 460)     # inferior esquerdo
    ]
    pygame.draw.polygon(tela, (50, 0, 50), caixa_pontos)      #cor da caixa
    pygame.draw.polygon(tela, Cores.branco, caixa_pontos, 2)  #borda da caixa

    if scores:
        medalhas = ['1°', '2°', '3°', '4°', '5°']
        for i, s in enumerate(scores):
            numero = f'{medalhas[i]}   {s}'
            pts = ' pts'
            num_surf = fonte_numeros_rank.render(numero, True, Cores.verde_beetle)
            pts_surf = fonte_pts.render(pts, True, Cores.verde_beetle)
            num_rect = num_surf.get_rect(centerx=240, top=160 + i * 45)  #espaço de 45px entre cada linha
            pts_rect = pts_surf.get_rect(left=num_rect.right, top=160 + i * 45)  # 'pts' colado à direita do número
            outline(tela, fonte_numeros_rank, numero, Cores.roxo, Cores.branco_listra, num_rect, espessura=1)
            outline(tela, fonte_pts, pts, Cores.roxo, Cores.branco_listra, pts_rect, espessura=1)
    else:  # Se não há nenhum score ainda
        vazio = fonte_pequena.render('nenhuma pontuacao ainda!', True, Cores.roxo)
        vazio_rect = vazio.get_rect(centerx=280, top=290)
        outline(tela, fonte_pequena, 'nenhuma pontuacao ainda!', Cores.roxo, Cores.branco, vazio_rect, espessura=2)

    btn_voltar = pygame.Rect(190, 530, 180, 40)  #botao 'exit' pra voltar pro menu
    voltar_pontos = [
        (btn_voltar.left + 5, btn_voltar.top),
        (btn_voltar.right - 3, btn_voltar.top + 4),
        (btn_voltar.right, btn_voltar.bottom - 5),
        (btn_voltar.left + 2, btn_voltar.bottom),
    ]
    pygame.draw.polygon(tela, (50, 0, 50), voltar_pontos)
    pygame.draw.polygon(tela, Cores.branco, voltar_pontos, 2)

    for dx in range(-1, 2):  #desenha o texto 'exit' centralizado no botão com efeito negrito
        for dy in range(-1, 2):
            tela.blit(fonte_pequena.render('exit', True, Cores.verde_beetle),
                      (btn_voltar.centerx - fonte_pequena.size('exit')[0] // 2 + dx,   #centraliza o x manualmente
                       btn_voltar.centery - fonte_pequena.size('exit')[1] // 2 + dy))  #centraliza o y manualmente

    return btn_voltar  #retorna o rect do botão para detectar clique no loop principal