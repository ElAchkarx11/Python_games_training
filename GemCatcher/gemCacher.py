import pgzrun
from pgzero.actor import Actor
import random

#Definindo tamanho da tela
WIDHT = 800
HEIGHT = 600

#Heart(Player Life)
heart = Actor("hud_heartfull")
heart.x = 40 
heart.y = 60
heart_stage = ['hud_heartempty','hud_hearthalf','hud_hearthalf','hud_heartfull']
ship_life = 3

#Definindo o ator do player
ship = Actor('playership1_blue')
ship.pos = (350, 300)
ship_two = Actor('playership1_orange')
ship_two.pos = (350, 300)
ship_stage = ['playership1_blue', 'playership1_green', 'playership1_orange']

ship_green = Actor('playership1_green')
ship_green.pos = (WIDHT/2 + 120, HEIGHT/2)
ship_blue = Actor('playership1_blue')
ship_blue.pos = (WIDHT/2, HEIGHT/2)
ship_orange = Actor('playership1_orange')
ship_orange.pos = (WIDHT/2 - 120, HEIGHT/2)

#score
player_one_score = 0
player_two_score = 0

#Game Over
game_over = False

#Game Config
timer = 0

game_stage = "choose_ship"

    
NUM_GEMS = 2  # Quantas gems você quer ao mesmo tempo
gems = []
gem_stage = ['gem_blue', 'gem_yellow', 'gem_red', 'gem_green']
for i in range(NUM_GEMS):
    g = Actor(gem_stage[random.randint(0, 3)])
    g.x = random.randint(100, 700)
    g.y = 0
    gems.append(g)


#O programa lê as direções de uma forma específica, onde
# X ---------> 
# Y
# |
# |
# V

#Podemos adicionar também posições relativas ao mouse utilizando eventos como
#on_mouse_move, com os parâmetros (pos, rel, buttons)
#Aqui estou dizendo que a direção da gem está indo para baixo
def on_mouse_move(pos,rel,buttons):
    if game_stage != 'choose_ship':
        ship.x = pos[0]

def on_mouse_down(pos):
    global ship, game_stage
    if game_stage == 'choose_ship':
        if ship_green.collidepoint(pos):
            ship.image = 'playership1_green'
            print("clicado no verde")
        elif ship_blue.collidepoint(pos):
            ship.image = 'playership1_blue'
            print("clicado no azul")
        elif ship_orange.collidepoint(pos):
            ship.image = 'playership1_orange'
            print("clicado no laranja")
    game_stage = "playing"
    

#Desenhando a nave na tela
#Faz com que seja verificado ao iniciar a tela, ou ao voltar para ela, ou atualize alguma variável
def draw():
    #Preciso atribuir a função clear para a screen
    #Pois caso não, o meu sistema vai continuar desenhando players sem apagar
    #O anterior. Posso utilizar também o screen.fill((cor em rgb))
    screen.clear()
    #Criando uma codicional para que caso o game_over seja True, 
    #dita a finalização da condição
    if game_over:
        #os parâmtros são (Texto_desejado, posição na tela, cor(color=), fontsize)
        #Aqui é exposto na tela o texto desejado, nesse caso score
        screen.draw.text(f"Game Over!", center=(WIDHT/2, HEIGHT/2), \
            color=(255,255,255), fontsize=60) 
        screen.draw.text(f"Score Final do player 1: {player_one_score}", center=(WIDHT/2, HEIGHT/2 + 50), \
            color=(255,255,255), fontsize=30)
        screen.draw.text(f"Score Final do player 2: {player_two_score}", center=(WIDHT/2, HEIGHT/2 + 100), \
            color=(255,255,255), fontsize=30) 
    if not game_over:
        if game_stage == "choose_ship":
            screen.draw.text("Escolha sua nave:", center=(WIDHT/2,HEIGHT/2-100), \
            color=(255,255,255), fontsize=60)
            ship_green.draw()
            ship_blue.draw()
            ship_orange.draw()
        if game_stage == "playing":
            ship.draw()
            ship_two.draw()
            for g in gems:
                g.draw()
            heart.draw()
            screen.draw.text(f"Player one: {player_one_score}", (15, 10), \
                color=(255,255,255), fontsize=30)
            screen.draw.text(f"Player two: {player_two_score}", (15, 40), \
                color=(255,255,255), fontsize=30)
#Sempre estará verificando as condições dentro desse bloco
def update():
    global player_one_score, player_two_score, game_over, ship_life
    if game_stage != "choose_ship":
        #aqui utilizamos o "keyboard" atribuindo o "left"(botão esquerdo)
        #como parâmetro
        
        if keyboard.left:
            ship_two.x -= 5
        if keyboard.right:
            ship_two.x += 5
        if game_over != True:
            heart.image = heart_stage[ship_life]
            for g in gems:
                g.y += 4
                if g.y > 600:
                    ship_life -= 1
                    g.x = random.randint(50,700)
                    g.image = gem_stage[random.randint(0,3)]
                    g.y = 0
                if g.colliderect(ship):
                    g.y = 0
                    g.x = random.randint(50,700)
                    g.image = gem_stage[random.randint(0,3)]
                    player_one_score += 1
                if g.colliderect(ship_two):
                    g.y = 0
                    g.x = random.randint(50,700)
                    g.image = gem_stage[random.randint(0,3)]
                    player_two_score += 1
        #Representando a quantidade de vida do personagem com corações, 
        # a cada vida retirada a sprite muda 
        if ship_life <= 0:
            game_over = True

        #Aqui estamos dizendo que caso a gem toque na nave, volta para posição inicial
        #Para isso usamos collidirect, com o objeto que queremos verificar colisão
        #e o parâmetro o objeto que queremos colidir

#rodando o script
pgzrun.go()