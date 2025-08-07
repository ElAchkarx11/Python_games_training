import pgzrun 
from pgzero.actor import Actor
#Verificar a instalação do pygamezero helper no link https://www.aposteriori.com.sg/pygame-zero-helper/

#There are a good amount of functions, like
""" 
    screen.draw.line()
    screen.draw.circle()
    screen.draw.filled_circle()
    screen.draw.rect()
    screen.draw.filled_rect() 
"""

WIDTH = 800
HEIGHT = 600

runner = Actor('run__000')
runner_frames = ['run__000','run__002','run__003','run__004','run__005','run__006','run__007','run__008','run__009']
runner.images = runner_frames
runner_frames_index = 0
animation_timer = 0

def draw():
    #Aqui desenha um retangulo, e dentro define um rect com (left, top, hight, widht) e a cor
    screen.draw.filled_rect(Rect(0,0, 800,400), (163,232,254))
    screen.draw.filled_rect(Rect(0,400, 800,200),(88, 242, 152))
    runner.draw()

def update():
    global animation_timer, runner_frames_index, runner_frames
    animation_timer += 1
    if animation_timer >= 3:
        animation_timer = 0
        runner_frames_index =  (runner_frames_index + 1) % len(runner_frames)
        runner.image = runner_frames[runner_frames_index]
        
        
    

pgzrun.go()