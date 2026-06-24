import sys     #p encerrar o programa com sys.exit()
import pygame  #biblioteca principal do jogo
from cores import Cores
from game import Game
from menu import desenhar_menu, desenhar_ranking, salvar_score, outline

pygame.init()   #inicia todos os modulos do pygame

titulo_fonte  = pygame.font.Font('fontes/Dark Alley.ttf', 55)
fonte_numeros = pygame.font.SysFont('Times New Normal', 33, bold = True)

score_surface = titulo_fonte.render('score', True, Cores.roxo_escuro)
prox_surface  = titulo_fonte.render('next',  True, Cores.roxo_escuro)
game_surface  = titulo_fonte.render('GAME',  True, Cores.roxo_escuro)
over_surface  = titulo_fonte.render('OVER',  True, Cores.roxo_escuro)

#define os retângulos dos painéis laterais (score e próxima peça)
score_rect = pygame.Rect(350, 90, 170, 60)
prox_rect  = pygame.Rect(350, 240, 170, 180)

#posiciona os títulos "score" e "next" acima de seus painéis
score_titulo_rect = score_surface.get_rect(centerx = score_rect.centerx, bottom = score_rect.top + 5)
prox_titulo_rect  = prox_surface.get_rect(centerx = prox_rect.centerx,   bottom = prox_rect.top  + 5)

painel_centerx = 435
game_rect = game_surface.get_rect(centerx = painel_centerx, top = 460)
over_rect = over_surface.get_rect(centerx = painel_centerx, top = game_rect.bottom + 5)

largura = 10 * 30
altura  = 20 * 30
imagem_fundo_menu = pygame.image.load('degrade.png')
imagem_fundo_menu = pygame.transform.scale(imagem_fundo_menu, (590, 650))
imagem_fundo_jogo = pygame.image.load('labirinto2.jpg')
imagem_fundo_jogo = pygame.transform.scale(imagem_fundo_jogo, (560, 620))

#retângulo que envolve a área da grade na tela (com margem de 4px na borda)
grid_rect = pygame.Rect(39, 9, largura + 4, altura + 4)

tela = pygame.display.set_mode((560, 620))
pygame.display.set_caption('ghostris - tetris in pygame')

clock = pygame.time.Clock()  #controla o FPS do loop
game  = Game()               #cria a instância do jogo

GAME_UPDATE = pygame.USEREVENT               #cria um evento personalizado para a queda automática
pygame.time.set_timer(GAME_UPDATE, 200)      #dispara esse evento a cada 200ms (5x por segundo)

#estados possíveis da tela
MENU    = 'menu'
JOGANDO = 'jogando'
RANKING = 'ranking'
estado  = MENU
score_salvo = False  #evita salvar o score mais de uma vez por partida

btn_jogar   = pygame.Rect(0, 0, 1, 1) #p inicializar vazio
btn_ranking = pygame.Rect(0, 0, 1, 1)
btn_voltar  = pygame.Rect(0, 0, 1, 1)

while True:
    if estado == MENU:
        #desenha o menu e recebe os rects dos botões para detectar cliques
        btn_jogar, btn_ranking = desenhar_menu(tela, imagem_fundo_menu)

    elif estado == RANKING:
        btn_voltar = desenhar_ranking(tela, imagem_fundo_menu)

    elif estado == JOGANDO:
        if game.game_over and not score_salvo:  #salva o score apenas uma vez ao perder
            salvar_score(game.score)
            score_salvo = True

        #renderiza o valor atual do score como texto
        score_valor_surface = fonte_numeros.render(str(game.score), True, Cores.branco)

        tela.blit(imagem_fundo_jogo, (0, 0))
        tela.fill(Cores.roxo, grid_rect)

        #desenha o título "score" com contorno (efeito de negrito + outline branco)
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                tela.blit(titulo_fonte.render('score', True, Cores.roxo),
                          (score_titulo_rect.x + dx, score_titulo_rect.y + dy))
        outline(tela, titulo_fonte, 'score', Cores.roxo, Cores.branco, score_titulo_rect, espessura=3)

        for dx in range(-2, 3):
            for dy in range(-2, 3):
                tela.blit(titulo_fonte.render('next', True, Cores.roxo),
                          (prox_titulo_rect.x + dx, prox_titulo_rect.y + dy))
        outline(tela, titulo_fonte, 'next', Cores.roxo, Cores.branco, prox_titulo_rect, espessura = 3)

        if game.game_over:  #se o jogo acabou -> mostra o game over
            for dx in range(-2, 3):
                for dy in range(-2, 3):
                    tela.blit(titulo_fonte.render('GAME', True, Cores.roxo),
                              (game_rect.x + dx, game_rect.y + dy))
            outline(tela, titulo_fonte, 'GAME', Cores.roxo, Cores.branco, game_rect, espessura = 3)
            for dx in range(-2, 3):
                for dy in range(-2, 3):
                    tela.blit(titulo_fonte.render('OVER', True, Cores.roxo),
                              (over_rect.x + dx, over_rect.y + dy))
            outline(tela, titulo_fonte, 'OVER', Cores.roxo, Cores.branco, over_rect, espessura = 3)

        pygame.draw.rect(tela, (50, 0, 50), score_rect, 0, 10)  #painel do score com borda arredondada
        tela.blit(score_valor_surface, score_valor_surface.get_rect(  # centraliza o número no painel
            centerx=score_rect.centerx, centery=score_rect.centery))
        pygame.draw.rect(tela, (50, 0, 50), prox_rect, 0, 10)  #painel da próx peça
        game.draw(tela, prox_rect)  #desenha a grade, peça atual e próxima peça

    #processamento de eventos (teclado, mouse, fechar janela)
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if estado == MENU:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        game.reset()
                        score_salvo = False
                        estado = JOGANDO
                    elif event.key == pygame.K_r:
                        estado = RANKING
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if btn_jogar.collidepoint(event.pos):
                        game.reset()
                        score_salvo = False
                        estado = JOGANDO
                    elif btn_ranking.collidepoint(event.pos):
                        estado = RANKING

            elif estado == RANKING:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        estado = MENU
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if btn_voltar.collidepoint(event.pos):
                        estado = MENU

            elif estado == JOGANDO:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        estado = MENU
                    if game.game_over:
                        if event.key == pygame.K_SPACE:
                            estado = MENU
                        if event.key == pygame.K_UP:  #seta cima: reinicia a partida
                            game.reset()
                            score_salvo = False
                    else:
                        if event.key == pygame.K_LEFT:
                            game.mover_esquerda()
                        if event.key == pygame.K_RIGHT:
                            game.mover_direita()
                        if event.key == pygame.K_DOWN:
                            game.mover_baixo()
                            game.update_score(0, 1)
                        if event.key == pygame.K_UP:
                            game.rotacao()
                if event.type == GAME_UPDATE and not game.game_over:  #timer automático de queda
                    game.mover_baixo()  #desce a peça sem pontuar


    pygame.display.update()  #atualiza a tela com tudo que foi desenhado neste frame
    clock.tick(60) #limita o loop a 60 fps