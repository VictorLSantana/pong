
import pygame

# Constantes
LARGURA_TELA    = 1200
ALTURA_TELA     = 800

LARGURA_RAQUETE = LARGURA_TELA/100
ALTURA_RAQUETE  = ALTURA_TELA/10
RAIO_BOLA       = 15

VELOCIDADE_BOLA = 20
FPS             = 60


# Cores
PRETO    = (0, 0, 0)
BRANCO   = (255, 255, 255)
VERMELHO = (255, 0, 0)
VERDE    = (0, 255, 0)
AZUL     = (0, 0, 255)

class PingPong:
    def __init__(self):
        # Configurações iniciais
        pygame.init() # iniciar módulos da biblioteca
        pygame.display.set_caption("Pong")  # título na janela do jogo
        self.tela    = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA)) # tela do jogo
        self.fonte   = pygame.font.SysFont("Helvetica", 35)
        self.relogio = pygame.time.Clock()
        self.bola    = {"x": LARGURA_TELA/2,
                        "y": ALTURA_TELA/2
                        }
        self.direcao_x = 1
        self.direcao_y = 1
        
        
    def atualiza_tela(self):
        self.tela.fill(PRETO) # fundo da tela
        
        texto = self.fonte.render(f"Pontuação: {0} X {0}", True, BRANCO) # texto pontuação
        self.tela.blit(texto, [LARGURA_TELA/2 - 150, 0]) # texto pontuação
        
        # Desenha a bola
        self.colisao(self.bola["x"], self. bola["y"])  # determina a direção da bolinha + ou - a velocidade
        
        self.bola["x"] = self.bola["x"]+(self.direcao_x*VELOCIDADE_BOLA)
        self.bola["y"] = self.bola["y"]+(self.direcao_y*VELOCIDADE_BOLA)
        
        x, y = self.bola["x"], self.bola["y"]
        
        pygame.draw.circle(self.tela, VERMELHO, (x, y), RAIO_BOLA)
        
        # Desenha raquete
        pygame.draw.rect(self.tela, BRANCO, pygame.Rect(30, 0, LARGURA_RAQUETE, ALTURA_RAQUETE))
        pygame.draw.rect(self.tela, BRANCO, pygame.Rect(LARGURA_TELA-LARGURA_RAQUETE-30, 0, LARGURA_RAQUETE, ALTURA_RAQUETE))
        

        pygame.display.flip() # faz as alterações na tela
        self.relogio.tick(FPS) # trava o jogo num determinado fps
        
    def rodar_jogo(self):
        # Inputs do jogador
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit() # encerra o jogo
                quit() # encerra o python
                
        self.atualiza_tela()
    
    def colisao(self, x, y):
        if x <= (0+RAIO_BOLA/2) or x >= (LARGURA_TELA-(RAIO_BOLA/2)):
            self.direcao_x *= (-1)
        if y <= (0+RAIO_BOLA/2) or y >= (ALTURA_TELA-(RAIO_BOLA/2)):
            self.direcao_y *= (-1)
        
    
    
        
        
if __name__ == "__main__":
    jogo = PingPong()
    while True:
        jogo.rodar_jogo()




