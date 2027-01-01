
import pygame

# Constantes
LARGURA_TELA       = 1200
ALTURA_TELA        = 500

LARGURA_RAQUETE    = LARGURA_TELA/70
ALTURA_RAQUETE     = ALTURA_TELA/5
RAIO_BOLA          = 15

VELOCIDADE_BOLA    = 5
VELOCIDADE_RAQUETE = VELOCIDADE_BOLA * 3
FPS                = 60


# Cores
PRETO    = (0, 0, 0)
BRANCO   = (255, 255, 255)
VERMELHO = (200, 0, 0)
VERDE    = (25, 112, 25)
AZUL     = (25, 25, 112)

caminho_bolinha = []

class PingPong:
    def __init__(self):
        # Configurações iniciais
        pygame.init() # iniciar módulos da biblioteca
        pygame.display.set_caption("Pong")  # título na janela do jogo
        self.tela       = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA)) # tela do jogo
        self.fonte      = pygame.font.SysFont("Helvetica", 35)
        self.relogio    = pygame.time.Clock()
        self.bola       = {
                         "x": LARGURA_TELA/2,
                         "y": ALTURA_TELA/2
                         }
        self.raquete       = {
                         "x": 50,
                         "y": ALTURA_TELA/2,
                         "direcao": 0
                         }
        self.direcao_x  = 1
        self.direcao_y  = 1
        self.pontuacao = 0
        
        
    def atualiza_tela(self):
        # Fundo da tela
        self.tela.fill(AZUL) 
        
        # Texto pontuação
        texto = self.fonte.render(f"Pontuação: {self.pontuacao}", True, VERDE) 
        self.tela.blit(texto, [LARGURA_TELA/2 - 150, 0])
        
        # Desenha a bola, a direção em x e y mudam se a bolinha colidir com as paredes
        self.colisao(self.bola["x"], self. bola["y"])  # determina a direção da bolinha + ou - a velocidade
       
        # A bolinha se desloca posição atual (+ ou -) a velocidade da bolinha 
        self.bola["x"] = self.bola["x"]+(self.direcao_x*VELOCIDADE_BOLA) 
        self.bola["y"] = self.bola["y"]+(self.direcao_y*VELOCIDADE_BOLA)
        
        # Desenha a bolinha na tela
        bolinha_x, bolinha_y = self.bola["x"], self.bola["y"]
        caminho_bolinha.append([bolinha_x, bolinha_y])
        # for bolinha in caminho_bolinha:
        #     pygame.draw.circle(self.tela, VERMELHO, bolinha, RAIO_BOLA)
        pygame.draw.circle(self.tela, VERMELHO, (bolinha_x, bolinha_y), RAIO_BOLA)
            
            
        
        # Desenha raquete
        raquete_x = self.raquete["x"]
        self.raquete["y"] = self.raquete["y"] + (self.raquete["direcao"] * VELOCIDADE_RAQUETE)
        raquete_y = self.raquete["y"]
        pygame.draw.rect(self.tela, BRANCO, pygame.Rect(raquete_x, raquete_y, LARGURA_RAQUETE, ALTURA_RAQUETE))
        

        pygame.display.flip() # faz as alterações na tela
        self.relogio.tick(FPS) # trava o jogo num determinado fps
        
    def rodar_jogo(self):
        # Inputs do jogador
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit() # encerra o jogo
                quit() # encerra o python
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    self.raquete["direcao"] = -1
                if evento.key == pygame.K_DOWN:
                    self.raquete["direcao"] = 1
            else:
                self.raquete["direcao"] = 0
                
        self.atualiza_tela()
    
    def colisao(self, x, y):
        if  x >= (LARGURA_TELA-(RAIO_BOLA)):
            self.direcao_x *= (-1)
        
        if x <= (self.raquete["x"]+LARGURA_RAQUETE+RAIO_BOLA) and self.raquete["y"] <= self.bola["y"] <=self.raquete["y"] +ALTURA_RAQUETE:
            self.direcao_x *= (-1)
            self.pontuacao += 1
        
        elif x < (self.raquete["x"]+LARGURA_RAQUETE+RAIO_BOLA):
            pygame.quit() # encerra o jogo
            quit() # encerra o python
        
        if y <= (0+RAIO_BOLA) or y >= (ALTURA_TELA-(RAIO_BOLA)):
            self.direcao_y *= (-1)
            
        
if __name__ == "__main__":
    jogo = PingPong()
    while True:
        jogo.rodar_jogo()




