
import pygame
import random
import sys
import math

pygame.init()

# ==========================================
# 1. CONFIGURAÇÕES
# ==========================================

LARGURA = 800
ALTURA = 640
TILE = 40
HUD_ALTURA = 40

janela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Slime: Tesouros das Grutas")

relogio = pygame.time.Clock()

fonte = pygame.font.SysFont("Arial", 22, bold=True)
fonte_pequena = pygame.font.SysFont("Arial", 17)

# Cores
FUNDO = (15, 19, 24)
PAREDE = (62, 66, 76)
BORDA_PAREDE = (91, 94, 105)
CHAO = (32, 43, 42)
BRANCO = (245, 245, 245)
VERDE = (80, 220, 105)

# ==========================================
# 2. MAPA DO LABIRINTO
# ==========================================

# # = parede
# . = caminho
# S = passagem secreta

mapa = [
    "####################",
    "#....#.............#",
    "#....#..####.......#",
    "#.......#..........#",
    "###.###.#.####.###.#",
    "#...#...#....#.....#",
    "#...#.######.#.###.#",
    "#......#....S.#....#",
    "######.#.####.###..#",
    "#......#......#....#",
    "#.##########..#....#",
    "#............S#....#",
    "#.####.............#",
    "#..................#",
    "####################"
]

# Converter o mapa em listas para podermos alterar a passagem secreta
mapa = [list(linha) for linha in mapa]

# ==========================================
# 3. JOGADOR - SLIME
# ==========================================

jogador = pygame.Rect(
    TILE + 7,
    HUD_ALTURA + TILE + 7,
    26,
    26
)

velocidade = 4

# ==========================================
# 4. TESOUROS E VALORES
# ==========================================

tesouros = {
    "moeda": {
        "valor": 1,
        "cor": (255, 205, 45)
    },
    "prata": {
        "valor": 5,
        "cor": (205, 215, 225)
    },
    "cristal": {
        "valor": 10,
        "cor": (65, 220, 235)
    },
    "diamante": {
        "valor": 25,
        "cor": (100, 160, 255)
    }
}

pontuacao = 0
colecionaveis = []

# ==========================================
# 5. CRIAR TESOUROS
# ==========================================

def criar_tesouro(tipo):

    caminhos = []

    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):

            if mapa[linha][coluna] == ".":
                caminhos.append((linha, coluna))

    while caminhos:

        linha, coluna = random.choice(caminhos)

        x = coluna * TILE + 11
        y = HUD_ALTURA + linha * TILE + 11

        novo = pygame.Rect(x, y, 18, 18)

        if not novo.colliderect(jogador):

            return {
                "tipo": tipo,
                "rect": novo
            }

        caminhos.remove((linha, coluna))

    return None


# Criar tesouros iniciais
for tipo, quantidade in [
    ("moeda", 3),
    ("prata", 2),
    ("cristal", 2),
    ("diamante", 1)
]:

    for _ in range(quantidade):

        tesouro = criar_tesouro(tipo)

        if tesouro:
            colecionaveis.append(tesouro)

# ==========================================
# 6. COLISÕES COM AS PAREDES
# ==========================================

def existe_parede(rect):

    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):

            if mapa[linha][coluna] in ("#", "S"):

                parede = pygame.Rect(
                    coluna * TILE,
                    HUD_ALTURA + linha * TILE,
                    TILE,
                    TILE
                )

                if rect.colliderect(parede):
                    return True

    return False


# ==========================================
# 7. PASSAGENS SECRETAS
# ==========================================

mensagem = ""
tempo_mensagem = 0

def verificar_passagem_secreta():

    global mensagem, tempo_mensagem

    centro_x = jogador.centerx
    centro_y = jogador.centery

    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):

            if mapa[linha][coluna] == "S":

                x = coluna * TILE + TILE // 2
                y = HUD_ALTURA + linha * TILE + TILE // 2

                distancia = math.hypot(
                    centro_x - x,
                    centro_y - y
                )

                if distancia < 65:

                    mapa[linha][coluna] = "."

                    mensagem = "Passagem secreta descoberta!"
                    tempo_mensagem = pygame.time.get_ticks() + 2500


# ==========================================
# 8. DESENHAR O LABIRINTO
# ==========================================

def desenhar_mapa():

    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):

            x = coluna * TILE
            y = HUD_ALTURA + linha * TILE

            if mapa[linha][coluna] in ("#", "S"):

                pygame.draw.rect(
                    janela,
                    PAREDE,
                    (x, y, TILE, TILE)
                )

                pygame.draw.rect(
                    janela,
                    BORDA_PAREDE,
                    (x + 2, y + 2, TILE - 4, TILE - 4),
                    2
                )

                # Pequenos detalhes das rochas
                pygame.draw.circle(
                    janela,
                    (105, 107, 115),
                    (x + 10, y + 10),
                    3
                )

            else:

                pygame.draw.rect(
                    janela,
                    CHAO,
                    (x, y, TILE, TILE)
                )

                # Pequena decoração no chão
                pygame.draw.circle(
                    janela,
                    (48, 66, 58),
                    (x + 30, y + 29),
                    2
                )


# ==========================================
# 9. DESENHAR O SLIME
# ==========================================

def desenhar_slime():

    x = jogador.x
    y = jogador.y

    # Sombra
    pygame.draw.ellipse(
        janela,
        (10, 15, 15),
        (x + 2, y + 19, 25, 9)
    )

    # Corpo verde
    pygame.draw.ellipse(
        janela,
        VERDE,
        (x, y, 27, 26)
    )

    # Brilho no corpo
    pygame.draw.ellipse(
        janela,
        (150, 255, 165),
        (x + 5, y + 3, 9, 5)
    )

    # Olhos
    pygame.draw.circle(
        janela, BRANCO,
        (x + 9, y + 12), 5
    )

    pygame.draw.circle(
        janela, BRANCO,
        (x + 20, y + 12), 5
    )

    # Pupilas
    pygame.draw.circle(
        janela, (25, 35, 35),
        (x + 10, y + 12), 2
    )

    pygame.draw.circle(
        janela, (25, 35, 35),
        (x + 21, y + 12), 2
    )

    # Bochechas
    pygame.draw.circle(
        janela, (255, 130, 145),
        (x + 4, y + 18), 2
    )

    pygame.draw.circle(
        janela, (255, 130, 145),
        (x + 24, y + 18), 2
    )


# ==========================================
# 10. DESENHAR OS TESOUROS
# ==========================================

def desenhar_tesouros():

    for item in colecionaveis:

        rect = item["rect"]
        tipo = item["tipo"]

        cor = tesouros[tipo]["cor"]

        if tipo in ("moeda", "prata"):

            pygame.draw.circle(
                janela,
                cor,
                rect.center,
                9
            )

            pygame.draw.circle(
                janela,
                (255, 255, 220),
                (rect.centerx - 3, rect.centery - 3),
                2
            )

        else:

            pontos = [
                (rect.centerx, rect.top),
                (rect.right, rect.centery),
                (rect.centerx, rect.bottom),
                (rect.left, rect.centery)
            ]

            pygame.draw.polygon(
                janela,
                cor,
                pontos
            )

            pygame.draw.polygon(
                janela,
                BRANCO,
                pontos,
                2
            )


# ==========================================
# 11. CICLO PRINCIPAL DO JOGO
# ==========================================

executando = True

while executando:

    relogio.tick(60)

    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            executando = False

    # Verificar passagens secretas
    verificar_passagem_secreta()

    # Controlos
    teclas = pygame.key.get_pressed()

    dx = 0
    dy = 0

    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        dx = -velocidade

    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        dx = velocidade

    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        dy = -velocidade

    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        dy = velocidade

    # Movimento horizontal
    jogador.x += dx

    if existe_parede(jogador):
        jogador.x -= dx

    # Movimento vertical
    jogador.y += dy

    if existe_parede(jogador):
        jogador.y -= dy

    # ======================================
    # 12. APANHAR TESOUROS
    # ======================================

    for item in colecionaveis[:]:

        if jogador.colliderect(item["rect"]):

            tipo = item["tipo"]

            pontuacao += tesouros[tipo]["valor"]

            colecionaveis.remove(item)

            # Criar outro tesouro do mesmo tipo
            novo = criar_tesouro(tipo)

            if novo:
                colecionaveis.append(novo)

    # ======================================
    # 13. DESENHAR TUDO
    # ======================================

    janela.fill(FUNDO)

    desenhar_mapa()

    desenhar_tesouros()

    desenhar_slime()

    # Painel superior
    pygame.draw.rect(
        janela,
        (25, 30, 38),
        (0, 0, LARGURA, HUD_ALTURA)
    )

    texto_pontos = fonte.render(
        f"Tesouros: {pontuacao}",
        True,
        BRANCO
    )

    janela.blit(
        texto_pontos,
        (15, 8)
    )

    texto_ajuda = fonte_pequena.render(
        "WASD / Setas: Mover",
        True,
        (190, 200, 205)
    )

    janela.blit(
        texto_ajuda,
        (580, 12)
    )

    # Mensagem de passagem secreta
    if pygame.time.get_ticks() < tempo_mensagem:

        aviso = fonte.render(
            mensagem,
            True,
            (130, 255, 170)
        )

        janela.blit(
            aviso,
            (210, 45)
        )

    pygame.display.flip()


# ==========================================
# 14. ENCERRAR
# ==========================================

pygame.quit()
sys.exit()
