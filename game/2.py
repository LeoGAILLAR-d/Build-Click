import sys
import pygame
import math
import random
import time
import os.path
from tkinter import *
from pygame.locals import *

pygame.init()

screen_width =1600
screen_height=900

SIZE = (screen_width,screen_height)
FPS = 30
loaded = False

scene=0


son0 = pygame.mixer.Sound("1.mp3")
son1 = pygame.mixer.Sound("2.mp3")
son2 = pygame.mixer.Sound("bird.mp3")
son3 = pygame.mixer.Sound("3.mp3")

son_clic = pygame.mixer.Sound("clic.mp3")

ssave = pygame.mixer.Sound("save.wav")
sload = pygame.mixer.Sound("load.wav")
ssave.set_volume(2)
sload.set_volume(2)

b1 = pygame.image.load("b1.png")
b2 = pygame.image.load("b2.png")
b3 = pygame.image.load("b3.png")
b4 = pygame.image.load("b4.png")
b5 = pygame.image.load("b4.png")

eouverture = pygame.image.load("eouverture.png")

cm = pygame.image.load("cm.png")
icps = pygame.image.load("cps.png")

b4 = pygame.transform.scale(b4, (1600, 400))
b5 = pygame.transform.scale(b5, (1600, 400))

v1 = pygame.image.load("v1.png")

isable=pygame.image.load("sable.png")
igravier=pygame.image.load("gravier.png")
iciment=pygame.image.load("ciment.png")
ipetit_cairon=pygame.image.load("petit_cairon.png")
icairon=pygame.image.load("cairon.png")
iparpaing=pygame.image.load("parping.png")
isaint_cairon=pygame.image.load("saint_cairon.png")


icone=40

isable = pygame.transform.scale(isable, (icone, icone))
igravier = pygame.transform.scale(igravier, (icone, icone))
iciment = pygame.transform.scale(iciment, (icone, icone))
ipetit_cairon = pygame.transform.scale(ipetit_cairon, (icone, icone))
icairon = pygame.transform.scale(icairon, (icone, icone))
iparpaing = pygame.transform.scale(iparpaing, (icone, icone))
isaint_cairon = pygame.transform.scale(isaint_cairon, (icone, icone))


ienfant= pygame.image.load("enfant.png")
ienfanto= pygame.image.load("enfanto.png")
istagiaire= pygame.image.load("stagiaire.png")
iinterimaire= pygame.image.load("interimaire.png")
imacon_en_dificulte= pygame.image.load("macon_en_dificulte.png")
imacon_pro= pygame.image.load("macon_pro.png")
ichef= pygame.image.load("chef.png")
iIA= pygame.image.load("IA.png")



pygame.mixer.init()
senfant = pygame.mixer.Sound("enfant.wav")
sstagiaire1 = pygame.mixer.Sound("stagiaire1.wav")
sstagiaire2 = pygame.mixer.Sound("stagiaire2.wav")
sinterimaire = pygame.mixer.Sound("interimaire.wav")
smacon_en_dificulte= pygame.mixer.Sound("macon_en_dificulte.wav")
smacon_pro = pygame.mixer.Sound("macon_profesionnel.wav")
schef= pygame.mixer.Sound("chef_de_chantier.wav")
sIA1= pygame.mixer.Sound("IA1.mp3")
sIA2= pygame.mixer.Sound("IA2.mp3")

f1=pygame.mixer.Sound("fusion1.mp3")
f2=pygame.mixer.Sound("fusion2.mp3")
f3=pygame.mixer.Sound("fusion3.mp3")
f4=pygame.mixer.Sound("fusion4.mp3")


senfant.set_volume(0.5)
sstagiaire1.set_volume(0.5)
sstagiaire2.set_volume(0.5)
sinterimaire.set_volume(0.5)
smacon_en_dificulte.set_volume(0.5)
smacon_pro.set_volume(0.5)
schef.set_volume(0.5)
sIA1.set_volume(0.5)
sIA2.set_volume(0.5)

son1.play(loops=-1)
son2.play(loops=-1)
son3.play(loops=-1)

son2.set_volume(0.5)
son3.set_volume(0)

fpsClock = pygame.time.Clock()

screen = pygame.display.set_mode(SIZE)
pygame.display.set_caption("Cairon Clicker")

BLACK = pygame.Color(0, 0, 0)
WHITE = pygame.Color(255, 255, 255)
CIEL = pygame.Color(129, 201, 186)
GRIS= pygame.Color(196, 196,196)

BUTTON_BG_COLOR = pygame.Color(106, 145, 137)
BUTTON_BORDER_COLOR = pygame.Color(110, 145, 145)

font = pygame.font.SysFont("sysfont", 24)

PIERRE_IMAGE = pygame.image.load("pierre.png")

score=0

sable = 0
gravier = 0
ciment = 0
petit_cairon = 0
cairon = 0
parpaing = 0
saint_cairon = 0



CPS = 0.0

b4_width = b4.get_width()
b5_width = b5.get_width()


xs4 = 0
xs5 = b4.get_width()



xb = SIZE[0]
yb = SIZE[1] // 4 +170  # au premier quart de la fenêtre en partant du haut
angle = math.radians(33)
speedb = 0.5
image_rectb = b3.get_rect()
"""
volet
"""

def venfant(screen, x, y, text):
    font = pygame.font.SysFont('Arial', 16)
    tooltip = font.render(text, True, (255, 255, 255), (0, 0, 0))
    tooltip_rect = tooltip.get_rect()
    tooltip_rect.x = x + 10
    tooltip_rect.y = y - tooltip_rect.height - 5
    pygame.draw.rect(screen, (255, 255, 255), (tooltip_rect.x - 5, tooltip_rect.y - 5, tooltip_rect.width + 10, tooltip_rect.height + 10))
    screen.blit(tooltip, tooltip_rect)

def vstagiaire(screen, x, y, text):
    font = pygame.font.SysFont('Arial', 16)
    tooltip = font.render(text, True, (255, 255, 255), (0, 0, 0))
    tooltip_rect = tooltip.get_rect()
    tooltip_rect.x = x + 10
    tooltip_rect.y = y - tooltip_rect.height - 5
    pygame.draw.rect(screen, (255, 255, 255), (tooltip_rect.x - 5, tooltip_rect.y - 5, tooltip_rect.width + 10, tooltip_rect.height + 10))
    screen.blit(tooltip, tooltip_rect)

def vinterimaire(screen, x, y, text):
    font = pygame.font.SysFont('Arial', 16)
    tooltip = font.render(text, True, (255, 255, 255), (0, 0, 0))
    tooltip_rect = tooltip.get_rect()
    tooltip_rect.x = x + 10
    tooltip_rect.y = y - tooltip_rect.height - 5
    pygame.draw.rect(screen, (255, 255, 255), (tooltip_rect.x - 5, tooltip_rect.y - 5, tooltip_rect.width + 10, tooltip_rect.height + 10))
    screen.blit(tooltip, tooltip_rect)
"""
conseil
"""




# Liste des textes à afficher
texts = [
    "Votre score augmente a chacune de vos actions",
    "Vous pouvez employer un enfant en lui donnant 100 sables. Il produira 0.1 sable/sec.",
    "Employez du personnel pour vous aider à obtenir du sable.",
    "Il y a une petite chance d'obtenir du gravier à chaque clic sur la pierre.",
    "D'après certains, le saint cairon pourrait être obtenu en un clic sur la pierre.",
    "Convertissez vos ressources dans le volet de droite.",
    "Les employés sont incapables d'obtenir du gravier."
    "Le jeu sauvegarde automatiquement votre progression."

]
texte_bouton = font.render("Cliquez ici pour avoir des conseils.", True, BLACK)

rect_bc = texte_bouton.get_rect()
rect_bc.center = (160, 870)

"""
save
"""



def save_game():

    with open("sauvegarde.txt", "w") as f:
        f.write(str(sable) + "\n")
        f.write(str(gravier) + "\n")
        f.write(str(ciment) + "\n")
        f.write(str(petit_cairon) + "\n")
        f.write(str(cairon) + "\n")
        f.write(str(parpaing) + "\n")
        f.write(str(saint_cairon) + "\n")
        f.write(str(enfant) + "\n")
        f.write(str(stagiaire) + "\n")
        f.write(str(interimaire) + "\n")
        f.write(str(macon_en_dificulte) + "\n")
        f.write(str(macon_pro) + "\n")
        f.write(str(chef) + "\n")
        f.write(str(IA) + "\n")
        f.write(str(score) + "\n")
        f.write(str(CPS) + "\n")



def load_game():

    global sable
    global gravier
    global ciment
    global petit_cairon
    global cairon
    global parpaing
    global saint_cairon
    global enfant
    global stagiaire
    global interimaire
    global macon_en_dificulte
    global macon_pro
    global chef
    global IA
    global score
    global CPS

    try:
        with open("sauvegarde.txt", "r") as f:
            sable = round(float(f.readline().strip()))
            gravier = round(float(f.readline().strip()))
            ciment = round(float(f.readline().strip()))
            petit_cairon = round(float(f.readline().strip()))
            cairon = round(float(f.readline().strip()))
            parpaing = round(float(f.readline().strip()))
            saint_cairon = round(float(f.readline().strip()))
            enfant = round(float(f.readline().strip()))
            stagiaire = round(float(f.readline().strip()))
            interimaire = round(float(f.readline().strip()))
            macon_en_dificulte = round(float(f.readline().strip()))
            macon_pro = round(float(f.readline().strip()))
            chef = round(float(f.readline().strip()))
            IA = round(float(f.readline().strip()))
            score = round(float(f.readline().strip()))
            CPS = float(f.readline().strip())
    except FileNotFoundError:
        pass



"""
reinitialisation
"""
reset_pos = (1500, 850)
reset_rect = pygame.Rect(reset_pos[0], reset_pos[1], 80, 30)





def reset():

    global sable, gravier, ciment, petit_cairon, cairon, parpaing, saint_cairon, enfant, stagiaire, intérimaire, macon_en_dificulte, macon_pro, chef, IA, score, CPS
    sable = 0
    gravier = 0
    ciment = 0
    petit_cairon = 0
    cairon = 0
    parpaing = 0
    saint_cairon = 0
    enfant = 0
    stagiaire = 0
    interimaire = 0
    macon_en_dificulte = 0
    macon_pro = 0
    chef = 0
    IA = 0
    score = 0
    CPS = 0


reset_text = font.render("Reset", True, BLACK)


"""
bouton sable-gravier
"""

# Dimensions du bouton
bsg_width = 225
bsg_height = 60
bsg_x = 1361
bsg_y = 258

def draw_bsg(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, bsg_width, bsg_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + bsg_width / 2, y + bsg_height / 2)
    screen.blit(text_surface, text_rect)

# Dimensions du bouton
bgc_width = 225
bgc_height = 60
bgc_x = 1361
bgc_y = bsg_y +66

def draw_bgc(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, bgc_width, bgc_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + bgc_width / 2, y + bgc_height / 2)
    screen.blit(text_surface, text_rect)

# Dimensions du bouton
bcpc_width = 225
bcpc_height = 60
bcpc_x = 1361
bcpc_y = bgc_y +66

def draw_bcpc(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, bgc_width, bgc_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + bcpc_width / 2, y + bcpc_height / 2)
    screen.blit(text_surface, text_rect)


# Dimensions du bouton
bpcc_width = 225
bpcc_height = 60
bpcc_x = 1361
bpcc_y = bcpc_y +66

def draw_bpcc(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, bpcc_width, bpcc_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + bpcc_width / 2, y + bpcc_height / 2)
    screen.blit(text_surface, text_rect)




# Dimensions du bouton
bcp_width = 225
bcp_height = 60
bcp_x = 1361
bcp_y = bpcc_y +66

def draw_bcp(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, bcp_width, bcp_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + bcp_width / 2, y + bcp_height / 2)
    screen.blit(text_surface, text_rect)


# Dimensions du bouton
bps_width = 225
bps_height = 60
bps_x = 1361
bps_y = bcp_y +66

def draw_bps(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, bps_width,bps_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + bps_width / 2, y + bps_height / 2)
    screen.blit(text_surface, text_rect)
"""
"""
def update_sable():
    global sable
    sable += CPS / FPS

"""
bouton emploie
"""

"""
"""
enfant=0

enfant_width = 370
enfant_height = 60
enfant_x = 4
enfant_y = 258

def draw_enfant(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, enfant_width, enfant_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + enfant_width / 2, y + enfant_height / 2)
    screen.blit(text_surface, text_rect)



"""
"""
stagiaire=0

stagiaire_width = 370
stagiaire_height = 60
stagiaire_x = 4
stagiaire_y = enfant_y+66

def draw_stagiaire(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, stagiaire_width, stagiaire_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + stagiaire_width / 2, y + stagiaire_height / 2)
    screen.blit(text_surface, text_rect)


"""
"""
interimaire=0

interimaire_width = 370
interimaire_height = 60
interimaire_x = 4
interimaire_y = stagiaire_y+66

def draw_interimaire(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, interimaire_width, interimaire_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + interimaire_width / 2, y + interimaire_height / 2)
    screen.blit(text_surface, text_rect)





def collidepoint(self, point):
    return self.rect.collidepoint(point)

"""
"""
macon_en_dificulte=0

macon_en_dificulte_width = 370
macon_en_dificulte_height = 60
macon_en_dificulte_x = 4
macon_en_dificulte_y = interimaire_y+66

def draw_macon_en_dificulte(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, macon_en_dificulte_width, macon_en_dificulte_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + macon_en_dificulte_width / 2, y + macon_en_dificulte_height / 2)
    screen.blit(text_surface, text_rect)





def collidepoint(self, point):
    return self.rect.collidepoint(point)
"""
"""
macon_pro=0

macon_pro_width = 370
macon_pro_height = 60
macon_pro_x = 4
macon_pro_y = macon_en_dificulte_y+66

def draw_macon_pro(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, macon_pro_width, macon_pro_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + macon_pro_width / 2, y + macon_pro_height / 2)
    screen.blit(text_surface, text_rect)





def collidepoint(self, point):
    return self.rect.collidepoint(point)
"""
"""
chef=0

chef_width = 370
chef_height = 60
chef_x = 4
chef_y = macon_pro_y+66

def draw_chef(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, chef_width,chef_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + chef_width / 2, y + chef_height / 2)
    screen.blit(text_surface, text_rect)

"""
"""
IA=0

IA_width = 370
IA_height = 60
IA_x = 4
IA_y = chef_y+66

def draw_IA(screen, x, y, text):

    pygame.draw.rect(screen, WHITE, (x, y, IA_width,IA_height))


    text_surface = font.render(text, True, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.center = (x + IA_width / 2, y + IA_height / 2)
    screen.blit(text_surface, text_rect)




def collidepoint(self, point):
    return self.rect.collidepoint(point)






pierre_rect = Rect(550, 200, PIERRE_IMAGE.get_width(), PIERRE_IMAGE.get_height())



bfsable= pygame.draw.rect(screen, WHITE, ((1400, 100), (1600, 200)), 1)

def click_pierre():
    global sable
    global gravier
    global score
    son_clic.play()
    if random.random() < 0.995:
        sable += 1
        score+=1
    else:
        gravier += 1
        score+=2



while True:


    screen.fill(CIEL)


    update_sable()


    sauvegarde="sauvegarde.txt"
    if not loaded and os.path.exists(sauvegarde):
           load_game()
           loaded = True

    save_game()


    for event in pygame.event.get():
       if event.type == QUIT:
            pygame.quit()

    if event.type == MOUSEBUTTONDOWN:
     mouse_pos = event.pos
     mouse_button = event.button
     if event.button == 1 and pierre_rect.collidepoint(event.pos):
        click_pierre()




        # Déplacer l'image
    xb -= math.cos(angle) * speedb
    yb -= math.sin(angle) * speedb

    # Si l'image sort de l'écran, la ramener à droite
    if yb > 675 :
        xb = SIZE[0]
        yb = SIZE[1] // 4 +170

    screen.blit(b3, (xb, yb))



    # Afficher l'image à la position x
    screen.blit(b4, (xs4, 0))
    screen.blit(b5, (xs5, 0))


    # Déplacer l'image vers la gauche

    xs4 -= 1
    xs5 -= 1



    if xs4 <= -b4_width:
        xs4 = 1600
    elif xs5 <= -b5_width:
        xs5 = 1600


    screen.blit(b2, (0,0))
    screen.blit(b1, (0,0))
    screen.blit(PIERRE_IMAGE, pierre_rect)
    #compteur de ressource

    screen.blit(cm, (675,660))



    xicone=685

    text_surface =    font.render(str(int(sable)) +" Sable ", False, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.topleft = (750, 700)
    screen.blit(text_surface, text_rect)
    screen.blit(isable, (700,xicone))


    text_surface =  font.render(str(int(gravier))+ " Gravier" , False, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.topleft = (750, 700+27*1)
    screen.blit(text_surface, text_rect)
    screen.blit(igravier, (700,xicone+27*1))

    text_surface =  font.render(str(int(ciment))+ " Ciment" , False, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.topleft = (750, 700+27*2)
    screen.blit(text_surface, text_rect)
    screen.blit(iciment, (700,xicone+27*2))

    text_surface =  font.render(str(int(petit_cairon))+ " Petit Cairon" , False, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.topleft = (750, 700+27*3)
    screen.blit(text_surface, text_rect)
    screen.blit(ipetit_cairon, (700,xicone+27*3))

    text_surface =  font.render(str(int(cairon))+ " Cairon" , False, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.topleft = (750, 700+27*4)
    screen.blit(text_surface, text_rect)
    screen.blit(icairon, (700,xicone+27*4))

    text_surface =  font.render(str(int(parpaing))+ " Parpaing" , False, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.topleft = (750, 700+27*5)
    screen.blit(text_surface, text_rect)
    screen.blit(iparpaing, (700,xicone+27*5))

    text_surface =  font.render(str(int(saint_cairon))+ " Saint Cairon" , False, BLACK)
    text_rect = text_surface.get_rect()
    text_rect.topleft = (750, 700+27*6)
    screen.blit(text_surface, text_rect)
    screen.blit(isaint_cairon, (700,xicone+27*6))

    screen.blit(v1, (1348,240))




    if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_pos = pygame.mouse.get_pos()

            if mouse_pos[0] >= bsg_x and mouse_pos[0] <= bsg_x + bsg_width and mouse_pos[1] >= bsg_y and mouse_pos[1] <= bsg_y + bsg_height:
                random_sound = random.choice([f1, f2, f3, f4,])
                random_sound.play()
                gravier += sable/100
                sable -= sable
                score +=20*sable/100


    draw_bsg(screen, bsg_x, bsg_y, str(round(sable)) + " sables = " + str(round(sable/100)) + " graviers")


    if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_pos = pygame.mouse.get_pos()

            if mouse_pos[0] >= bgc_x and mouse_pos[0] <= bgc_x + bgc_width and mouse_pos[1] >= bgc_y and mouse_pos[1] <= bgc_y + bgc_height:
                random_sound = random.choice([f1, f2, f3, f4,])
                random_sound.play()
                if gravier >= 100:
                    ciment += 1
                    gravier -= 100
                    score +=30


    draw_bgc(screen, bgc_x, bgc_y, "100 graviers = 1 ciment")


    if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_pos = pygame.mouse.get_pos()

            if mouse_pos[0] >= bcpc_x and mouse_pos[0] <= bcpc_x + bcpc_width and mouse_pos[1] >= bcpc_y and mouse_pos[1] <= bcpc_y + bcpc_height:
                random_sound = random.choice([f1, f2, f3, f4,])
                random_sound.play()
                if ciment >= 100:
                    petit_cairon += 1
                    ciment -= 100
                    score +=40


    draw_bcpc(screen, bcpc_x, bcpc_y, "100 ciments = 1 petit cairon")


    if event.type == pygame.MOUSEBUTTONDOWN:

        mouse_pos = pygame.mouse.get_pos()

        if mouse_pos[0] >= bpcc_x and mouse_pos[0] <= bpcc_x + bpcc_width and mouse_pos[1] >= bpcc_y and mouse_pos[1] <= bpcc_y + bpcc_height:
            random_sound = random.choice([f1, f2, f3, f4,])
            random_sound.play()
            if petit_cairon >= 100:
                cairon += 1
                petit_cairon -= 100
                score +=50


    draw_bpcc(screen, bpcc_x, bpcc_y, "100 petit cairons = 1 cairon")

    if event.type == pygame.MOUSEBUTTONDOWN:

        mouse_pos = pygame.mouse.get_pos()

        if mouse_pos[0] >= bcp_x and mouse_pos[0] <= bcp_x + bcp_width and mouse_pos[1] >= bcp_y and mouse_pos[1] <= bcp_y + bcp_height:
            random_sound = random.choice([f1, f2, f3, f4,])
            random_sound.play()
            if cairon >= 100:
                parping += 1
                cairon -= 100
                score +=60


    draw_bcp(screen,bcp_x, bcp_y, "100 cairons = 1 parping")

    if event.type == pygame.MOUSEBUTTONDOWN:

        mouse_pos = pygame.mouse.get_pos()

        if mouse_pos[0] >= bps_x and mouse_pos[0] <= bps_x + bps_width and mouse_pos[1] >= bps_y and mouse_pos[1] <= bps_y + bps_height:
            random_sound = random.choice([f1, f2, f3, f4,])
            random_sound.play()
            if parping >= 100:
                saint_cairon += 1
                parping -= 100
                score +=70


    draw_bps(screen,bps_x, bps_y, "100 parpings = 1 saint cairon")

    texte_score = font.render("Score: " + str(score), True, BLACK)
    screen.blit(texte_score, (10, 10))




    angle -= math.pi / 4000


    """
    emploie
    """
    """"""
    prix_enfant_initial = 15
    prix_enfant = round(prix_enfant_initial * 1.15**enfant)
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = pygame.mouse.get_pos()
        if mouse_pos[0] >= enfant_x and mouse_pos[0] <= enfant_x + enfant_width and mouse_pos[1] >= enfant_y and mouse_pos[1] <= enfant_y + enfant_height:
            if sable >= prix_enfant:
                senfant.play()
                enfant += 1
                sable -=prix_enfant
                CPS+=0.1


    draw_enfant(screen, enfant_x, enfant_y, str(enfant) + " enfant (" + str(prix_enfant) + " sables)")
    screen.blit(ienfant, (enfant_x, enfant_y+7))

    """"""
    prix_stagiaire_initial =100
    prix_stagiaire = round(prix_stagiaire_initial * 1.15**stagiaire)
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = pygame.mouse.get_pos()
        if mouse_pos[0] >= stagiaire_x and mouse_pos[0] <= stagiaire_x + stagiaire_width and mouse_pos[1] >= stagiaire_y and mouse_pos[1] <= stagiaire_y + stagiaire_height:
            if sable >= prix_stagiaire:
                random_sound = random.choice([sstagiaire1, sstagiaire2,])
                random_sound.play()
                stagiaire += 1
                sable -=prix_stagiaire
                CPS+=0.5


    draw_stagiaire(screen, stagiaire_x, stagiaire_y, str(stagiaire) + " stagiaire (" + str(prix_stagiaire) + " sables)")
    screen.blit(istagiaire, (stagiaire_x, stagiaire_y+7))
    """"""
    prix_interimaire_initial =500
    prix_interimaire = round(prix_interimaire_initial * 1.15**interimaire)
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = pygame.mouse.get_pos()
        if mouse_pos[0] >= interimaire_x and mouse_pos[0] <= interimaire_x + interimaire_width and mouse_pos[1] >= interimaire_y and mouse_pos[1] <= interimaire_y + interimaire_height:
            if sable >= prix_interimaire:
                sinterimaire.play()
                interimaire += 1
                sable -=prix_interimaire
                CPS+=4


    draw_interimaire(screen, interimaire_x, interimaire_y, str(interimaire) + " intérimaire (" + str(prix_interimaire) + " sables)")
    screen.blit(iinterimaire, (interimaire_x, interimaire_y+7))
    """"""
    prix_macon_en_dificulte_initial =3000
    prix_macon_en_dificulte = round(prix_macon_en_dificulte_initial * 1.15**macon_en_dificulte)
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = pygame.mouse.get_pos()
        if mouse_pos[0] >= macon_en_dificulte_x and mouse_pos[0] <= macon_en_dificulte_x + macon_en_dificulte_width and mouse_pos[1] >= macon_en_dificulte_y and mouse_pos[1] <= macon_en_dificulte_y + macon_en_dificulte_height:
            if sable >= prix_macon_en_dificulte:
                smacon_en_dificulte.play()
                macon_en_dificulte += 1
                sable -=prix_macon_en_dificulte
                CPS+=10


    draw_macon_en_dificulte(screen,macon_en_dificulte_x, macon_en_dificulte_y, str(macon_en_dificulte) + " maçon en dificulté (" + str(prix_macon_en_dificulte) + " sables)")
    screen.blit(imacon_en_dificulte, (macon_en_dificulte_x, macon_en_dificulte_y+7))
    """"""
    prix_macon_pro_initial =10000
    prix_macon_pro = round(prix_macon_pro_initial * 1.15**macon_pro)
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = pygame.mouse.get_pos()
        if mouse_pos[0] >= macon_pro_x and mouse_pos[0] <= macon_pro_x + macon_pro_width and mouse_pos[1] >= macon_pro_y and mouse_pos[1] <= macon_pro_y + macon_pro_height:
            if sable >= prix_macon_pro:
                smacon_pro.play()
                macon_pro += 1
                sable -=prix_macon_pro
                CPS+=40


    draw_macon_pro(screen ,macon_pro_x, macon_pro_y, str(macon_pro) + " maçon professionnel (" + str(prix_macon_pro) + " sables)")
    screen.blit(imacon_pro, (macon_pro_x, macon_pro_y+7))
    """"""
    prix_chef_initial =40000
    prix_chef = round(prix_chef_initial * 1.15**chef)
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = pygame.mouse.get_pos()
        if mouse_pos[0] >= chef_x and mouse_pos[0] <= chef_x + chef_width and mouse_pos[1] >= chef_y and mouse_pos[1] <= chef_y + chef_height:
            if sable >= prix_chef:
                schef.play()
                chef += 1
                sable -=prix_chef
                CPS+=100


    draw_chef(screen ,chef_x, chef_y, str(chef) + " chef de chantier (" + str(prix_chef) + " sables)")
    screen.blit(ichef, (chef_x, chef_y+7))

    """"""
    prix_IA_initial =200000
    prix_IA = round(prix_IA_initial * 1.15**IA)
    if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = pygame.mouse.get_pos()
        if mouse_pos[0] >= IA_x and mouse_pos[0] <= IA_x + IA_width and mouse_pos[1] >= IA_y and mouse_pos[1] <= IA_y + IA_height:
            if sable >= prix_IA:
                random_sound = random.choice([sIA1, sIA2,])
                random_sound.play()
                IA += 1
                sable -=prix_IA
                CPS+=400


    draw_chef(screen ,IA_x, IA_y, str(IA) + " IA (" + str(prix_IA) + " sables)")
    screen.blit(iIA, (IA_x, IA_y+7))




    """
    cps
    """
    marge=19
    screen.blit(icps, (1005-marge-5, 330-marge))
    text_surface = font.render(str(round(CPS,2)) + " sable/sec ", False, BLACK)
    text_rect = text_surface.get_rect(topleft=(1005, 330))
    screen.blit(text_surface, text_rect)


    """
    reset
    """

    pygame.draw.rect(screen, WHITE, reset_rect)
    screen.blit(reset_text, (reset_pos[0]+10, reset_pos[1]+5))

    if event.type == pygame.MOUSEBUTTONDOWN:
        if event.button == 1:
            if reset_rect.collidepoint(event.pos):
                    reset()



    """volet"""

    if enfant > 1:
        te="Un jeune enfant pas en forme. Il produit 0,1 sable/sec quand il est payé. Au total, vos " + str(enfant) + " enfants produisent " + str(float(enfant) * 0.1) + " sable/sec."
    else:
        te="Un jeune enfant pas en forme. Il produit 0,1 sable/sec quand il est payé."

    if stagiaire > 1:
        ts="Un stagiaire loyal. Il produit 0.5 sable/sec des le matin. Au total, vos " + str(stagiaire) + " stagiaires produisent " + str(float(stagiaire) * 0.5) + " sable/sec."
    else:
        ts="Un stagiaire loyal. Il produit 0.5 sable/sec des le matin"

    if interimaire > 1:
        ins="Un intérimaire efficace . Il produit 4 sable/sec. Au total, vos " + str(interimaire) + " interimaires produisent " + str(float(interimaire) * 4) + " sable/sec."
    else:
        ins="Un intérimaire efficace . Il produit 4 sable/sec."


    if stagiaire > 1:
        ts="Un stagiaire loyal. Il produit 0.5 sable par seconde des le matin. Au total, vos " + str(stagiaire) + " stagiaires produisent " + str(float(stagiaire) * 0.5) + " sable/sec."
    else:
        ts="Un stagiaire loyal. Il produit 0.5 sable par seconde des le matin"


    if stagiaire > 1:
        ts="Un stagiaire loyal. Il produit 0.5 sable par seconde des le matin. Au total, vos " + str(stagiaire) + " stagiaires produisent " + str(float(stagiaire) * 0.5) + " sable/sec."
    else:
        ts="Un stagiaire loyal. Il produit 0.5 sable par seconde des le matin"

    if stagiaire > 1:
        ts="Un stagiaire loyal. Il produit 0.5 sable par seconde des le matin. Au total, vos " + str(stagiaire) + " stagiaires produisent " + str(float(stagiaire) * 0.5) + " sable/sec."
    else:
        ts="Un stagiaire loyal. Il produit 0.5 sable par seconde des le matin"


    if stagiaire > 1:
        ts="Un stagiaire loyal. Il produit 0.5 sable par seconde des le matin. Au total, vos " + str(stagiaire) + " stagiaires produisent " + str(float(stagiaire) * 0.5) + " sable/sec."
    else:
        ts="Un stagiaire loyal. Il produit 0.5 sable par seconde des le matin"



    mouse_pos = pygame.mouse.get_pos()

    if enfant_x <= mouse_pos[0] <= enfant_x + ienfant.get_width() and enfant_y <= mouse_pos[1] <= enfant_y + ienfant.get_height():
        venfant(screen, enfant_x, enfant_y, te)

    if stagiaire_x <= mouse_pos[0] <= stagiaire_x + istagiaire.get_width() and stagiaire_y <= mouse_pos[1] <= stagiaire_y + istagiaire.get_height():
        vstagiaire(screen, stagiaire_x, stagiaire_y, ts)

    if interimaire <= mouse_pos[0] <= interimaire_x + iinterimaire.get_width() and interimaire_y <= mouse_pos[1] <= interimaire_y + iinterimaire.get_height():
        vinterimaire(screen, interimaire_x, interimaire_y, ins)






    if event.type == pygame.MOUSEBUTTONDOWN and rect_bc.collidepoint(event.pos):
            # Choisir un texte aléatoire parmi la liste
            texte_aleatoire = random.choice(texts)
            # Mettre à jour le texte sur le bouton
            texte_bouton = font.render(texte_aleatoire, True, BLACK)

      # Affichage du bouton
    screen.blit(texte_bouton, rect_bc)

    pygame.display.update()
    fpsClock.tick(9999)


