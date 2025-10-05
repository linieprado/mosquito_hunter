import pgzrun
from random import randint, random, choice
from math import hypot
try:
    from pygame import Rect
except Exception:
    Rect = None

WIDTH, HEIGHT = 800, 480
TITLE = "Mosquito Hunter"

STATE = "menu"
sound_on = True
PHASES = [(2,60),(5,110),(7,160)]
current_phase = 0
total_remaining = sum(p[0] for p in PHASES)
mosquitos = []
clouds = []

racket_frames = ["racket_0","racket_1"]
racket_idx = 0
racket_timer = 0.0
racket = Actor(racket_frames[0], (WIDTH//2, HEIGHT//2))

class Button:
    def __init__(self, text, center, size=(220,52)):
        self.text=text; self.w,self.h=size; self.center=center
        self.rect = Rect(center[0]-self.w//2, center[1]-self.h//2, self.w, self.h) if Rect else None
    def draw(self):
        if self.rect:
            screen.draw.filled_rect(self.rect,(245,245,245)); screen.draw.rect(self.rect,(30,30,30))
        screen.draw.text(self.text, center=self.center, fontsize=34, color="black")
    def contains(self,pos):
        if self.rect: return self.rect.collidepoint(pos)
        x,y=pos; cx,cy=self.center; return abs(x-cx)<self.w//2 and abs(y-cy)<self.h//2

btn_start = Button("Iniciar", (WIDTH//2, HEIGHT//2-40))
btn_sound = Button("Som: ON", (WIDTH//2, HEIGHT//2+20))
btn_quit  = Button("Sair", (WIDTH//2, HEIGHT//2+80))

btn_back  = Button("Voltar", (WIDTH-80, 28), size=(100,36))

class Mosquito:
    def __init__(self,x,y,speed):
        self.x,self.y=x,y; self.speed=speed
        self.vx = choice([-1,1]) * speed * 0.7
        self.vy = choice([-1,1]) * speed * 0.7
        self.anim=["mosquito_0","mosquito_1"]; self.anim_idx=0; self.anim_timer=0.0
        self.actor=Actor(self.anim[self.anim_idx],(x,y))
        self.radius=16
    def update(self,dt):
        self.anim_timer+=dt
        if self.anim_timer>=0.1:
            self.anim_timer=0.0; self.anim_idx=(self.anim_idx+1)%2; self.actor.image=self.anim[self.anim_idx]
        if random()<0.02:
            self.vx += choice([-1,1])*self.speed*0.2; self.vy += choice([-1,1])*self.speed*0.2
        vmax=self.speed; self.vx=max(-vmax,min(vmax,self.vx)); self.vy=max(-vmax,min(vmax,self.vy))
        self.x+=self.vx*dt; self.y+=self.vy*dt
        if self.x<16 or self.x>WIDTH-16: self.vx*=-1; self.x=max(16,min(WIDTH-16,self.x))
        if self.y<16 or self.y>HEIGHT-16: self.vy*=-1; self.y=max(16,min(HEIGHT-16,self.y))
        self.actor.pos=(self.x,self.y)
    def draw(self): self.actor.draw()
    def hit_test(self,pos):
        dx=pos[0]-self.x; dy=pos[1]-self.y; return dx*dx+dy*dy<=self.radius*self.radius

def spawn_phase(i):
    global mosquitos
    mosquitos=[]
    count,speed=PHASES[i]
    for _ in range(count):
        x=randint(60,WIDTH-60); y=randint(60,HEIGHT-60)
        mosquitos.append(Mosquito(x,y,speed))

def setup_clouds():
    global clouds; clouds=[]
    for i in range(3):
        sp="cloud_big" if i%2==0 else "cloud_small"
        y=randint(40,180); x=randint(0,WIDTH-1); speed=randint(10,30)
        clouds.append({"actor":Actor(sp,(x,y)),"speed":speed})

def reset_game():
    global current_phase, total_remaining, STATE
    current_phase=0; total_remaining=sum(p[0] for p in PHASES)
    spawn_phase(current_phase); setup_clouds(); STATE="playing"

def draw():
    screen.clear(); screen.fill((120,180,255))
    for c in clouds: c["actor"].draw()
    if STATE=="menu":
        screen.draw.text("Mosquito Hunter", center=(WIDTH//2,90), fontsize=64, color="white")
        btn_start.draw(); btn_sound.draw(); btn_quit.draw()
        screen.draw.text("Divirta-se eliminando os mosquitos!", center=(WIDTH//2, HEIGHT-40), fontsize=32, color="white")
    elif STATE == "playing":
        btn_back.draw()
        screen.draw.text(f"Restam: {total_remaining}", (12,12), fontsize=36, color="white")
        screen.draw.text(f"Fase {current_phase+1}/3", (12,50), fontsize=28, color="white")
        for m in mosquitos: m.draw()
        racket.draw()
    else:
        screen.draw.text("Uauu, mosquitos eliminados!", center=(WIDTH//2, HEIGHT//2), fontsize=48, color="white")
        screen.draw.text("Clique para voltar ao menu", center=(WIDTH//2, HEIGHT//2+60), fontsize=32, color="white")

def on_mouse_move(pos):
    racket.pos=pos

def on_mouse_down(pos):
    global STATE, sound_on, current_phase, total_remaining
    if STATE == "menu":
        if btn_start.contains(pos):
            music.stop()
            safe_play_music("game_bg.wav")
            reset_game()
        elif btn_sound.contains(pos):
            sound_on = not sound_on
            btn_sound.text = f"Sound: {'ON' if sound_on else 'OFF'}"
            music.set_volume(0.5 if sound_on else 0.0)
        elif btn_quit.contains(pos):
            # sair do jogo de verdade
            if sound_on:
                sounds.hit.play()
            music.stop()
            print("Saindo do jogo... até logo!")
            import sys
            sys.exit()
    elif STATE == "playing":
        if btn_back.contains(pos):
            music.stop()
            safe_play_music("menu_bg.wav")
            STATE = "menu"
            return

        # clique de acerto nos mosquitos
        for m in list(mosquitos):
            if m.hit_test(pos):
                mosquitos.remove(m)
                total_remaining -= 1
                if sound_on:
                    sounds.hit.play()
                break

        # avançar de fase / fim do jogo
        if not mosquitos:
            current_phase += 1
            if current_phase >= len(PHASES):
                music.stop()
                STATE = "end"
            else:
                spawn_phase(current_phase)
    else:
        safe_play_music("menu_bg.wav")
        STATE = "menu"

def update(dt):
    global racket_idx, racket_timer
    racket_timer+=dt
    if racket_timer>=0.15:
        racket_timer=0.0; racket_idx=(racket_idx+1)%2; racket.image=racket_frames[racket_idx]
    for c in clouds:
        a=c["actor"]; a.x+=c["speed"]*dt
        if a.x>WIDTH+60: a.x=-60
    if STATE!="playing": return
    for m in mosquitos: m.update(dt)

def safe_play_music(name):
    try:
        music.play(name); music.set_volume(0.5 if sound_on else 0.0)
    except KeyError:
        print(f"[warn] music '{name}' missing; no music.")

def on_key_down(key):
    global STATE
    if key==keys.ESCAPE:
        safe_play_music("menu_bg.wav"); STATE="menu"

setup_clouds(); safe_play_music("menu_bg.wav")
pgzrun.go()
