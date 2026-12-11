from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLUT import GLUT_BITMAP_HELVETICA_18
from OpenGL.GLU import *
import random
import math
import time


px,py = 0, 0
ang = 0
life = 5
sc =0
mis =0
ovr = False
cheat =False
vision =False
fp = False
cam =0
camh= 650
look = 0
bals =[]
bulets =[]
t = time.time()
shot = 0




# enemy starting pos
def newB():
    x = random.randint(-520,  520)
    y =random.randint(-520,520)
    while math.hypot(x-px,y-py) < 230:
        x = random.randint(-520, 520)
        y = random.randint(-520,520)
    return [x,y,random.random()*6]




def rst():
    global px, py,ang,life, sc,mis,ovr,cheat,vision,fp, cam,camh,look,bals,bulets, t,shot
    px,py,ang = 0,0,0
    life,sc,mis =5,0, 0
    ovr,cheat,vision,fp = False,False,False,False
    cam, camh,look = 0,650,0
    bals = [newB() for i in range(5)]
    bulets =[]
    t = time.time()
    shot = 0
    print('Starting Over')




def cub(x,y,z,a, b,c,r,g, bl):
    glPushMatrix()
    glTranslatef(x,y,z)
    glScalef(a,b,c)
    glColor3f(r, g,bl)
    glutSolidCube(1)
    glPopMatrix()




def sphr(x,y,z, r,red,green,blue):
    glPushMatrix()
    glTranslatef(x,y,z)
    glColor3f(red,green,blue)
    gluSphere(gluNewQuadric(), r,12,10)
    glPopMatrix()




def txt(x,y,s):
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 1000,0,800)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    glColor3f(1,1,1)
    glRasterPos2f(x,y)
    for ch in s:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(ch))
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)




#floor & walls
def flor():
    for i in range(12):
        for j in range(12):
            x=-600+i*100
            y=-600+j*100
            if (i+j)%2==0: glColor3f(1,1,1)
            else: glColor3f(0.7,0.5, 0.95)
            glBegin(GL_QUADS)
            glVertex3f(x,y,0)
            glVertex3f(x+100,y,0)
            glVertex3f(x+100,y+100, 0)
            glVertex3f(x,y+100, 0)
            glEnd()
    cub(-600,0, 35,10,1200,70, 0,0,1)
    cub(600, 0,35,10,1200,70, 0,1,0)
    cub(0,600,35,1200, 10,70, 0,1,1)
    cub(0,-600, 35,1200,10,70,0,0,1)




def player():
    glPushMatrix()
    glTranslatef(px, py,0)
    glRotatef(ang,0, 0,1)
    if ovr:
        glTranslatef(0,0,25)
        glRotatef(90,1,0, 0)
        glTranslatef(0, 0, -25)
    # pa
    for x in [-15, 15]:
        glPushMatrix()
        glTranslatef(x,0, 5)
        glColor3f(0,0,1)
        gluCylinder(gluNewQuadric(),13, 8, 50,10,4)
        glPopMatrix()
    cub(0, 0,75,55,36,80,0.35,0.45,0.2)
    sphr(0,0,134,22,0,0,0)
    # haat
    for x in [-38, 38]:
        glPushMatrix()
        glTranslatef(x, 0, 70)
        glColor3f(1,0.8,0.6)
        gluCylinder(gluNewQuadric(), 12,10,36,10,4)
        glPopMatrix()
    # gun
    glPushMatrix()
    glTranslatef(0, 20,95)
    glRotatef(-90,1,0,0)
    glColor3f(0.5,0.5,0.5)
    gluCylinder(gluNewQuadric(), 10,7,90,12,4)
    glPopMatrix()
    glPopMatrix()






def fp_gun():
    glPushMatrix()
    glTranslatef(px, py, 0)
    glRotatef(ang, 0, 0,1)
    cub(-19,58,88,15,65, 15, 1, 0.8, 0.6)
    cub(19,58,88,15,65,15,1, 0.8,0.6)
    glTranslatef(0,28,96)
    glRotatef(-90,1, 0,0)
    glColor3f(0.5,0.5,0.5)
    gluCylinder(gluNewQuadric(),11,7,115, 12, 4)
    glPopMatrix()


def shotru(b):
    x, y,p=b
    r=35*(1+0.12*math.sin(p))
    sphr(x,y, r, r,1,0,0)
    sphr(x,y, 2*r, 18*(r/35),0,0,0)




def gunfire():
    global shot
    if ovr: return
    now=time.time()
    if now-shot<0.25: return
    a=math.radians(ang)
    bulets.append([px-math.sin(a)*110, py+math.cos(a)*110, ang])
    shot=now




# update bults, enemies & score
def move(dt):
    global ang,life,sc, mis,ovr
    if ovr: return
    if cheat:
        ang=(ang+100*dt)%360
        a=math.radians(ang)
        fx=-math.sin(a)
        fy=math.cos(a)
        for b in bals:
            dx=b[0]-px
            dy=b[1]-py
            if dx*fx+dy*fy>75 and abs(dx*fy-dy*fx)<45:
                gunfire()
                break


    for bullet in bulets[:]:
        a=math.radians(bullet[2])
        bullet[0]-=math.sin(a)*650*dt
        bullet[1]+=math.cos(a)*650*dt
        hit=False
        for i in range(5):
            if math.hypot(bullet[0]-bals[i][0],bullet[1]-bals[i][1])<44:
                sc+=1
                bals[i]=newB()
                bulets.remove(bullet)
                hit=True
                break
        if hit: continue
        if abs(bullet[0])>600 or abs(bullet[1])>600:
            bulets.remove(bullet)
            mis+=1


    for i in range(5):
        b=bals[i]
        b[2]+=3*dt
        dx=px-b[0]
        dy=py-b[1]
        dist=math.hypot(dx,dy)
        if dist>1:
            b[0]+=dx/dist*30*dt
            b[1]+=dy/dist*30*dt
        if math.hypot(px-b[0],py-b[1])<55:
            life-=1
            bals[i]=newB()
    if life<=0 or mis>=10:
        ovr=True
        print('Game Over! Score:',sc)




def keyboard(key, x, y):
    global px,py,ang,cheat, vision,look
    if key==b'r':
        rst()
        return
    if ovr: return
    a=math.radians(ang)
    if key==b'w':
        px-=math.sin(a)*20
        py+=math.cos(a)*20
    elif key==b's':
        px+=math.sin(a)*20
        py-=math.cos(a)*20
    elif key==b'a' and not cheat:
        ang +=6
    elif key==b'd' and not cheat:
        ang -=6
    elif key==b'c':
        cheat=not cheat
        look = ang
    elif key==b'v' and cheat:
        vision=not vision
        look =ang
    px=max(-550,min(550,px))
    py=max(-550, min(550, py))
    glutPostRedisplay()




def special(key, x,y):
    global cam,camh
    if key==GLUT_KEY_LEFT:
        cam -= 5
    elif key==GLUT_KEY_RIGHT:
        cam +=5
    elif key==GLUT_KEY_UP:
        camh = min(1100,camh+30)
    elif key==GLUT_KEY_DOWN:
        camh = max(180,camh-30)
    glutPostRedisplay()




def mouse(btn, state, x,y):
    global fp,look
    if state!=GLUT_DOWN: return
    if btn==GLUT_LEFT_BUTTON:
        gunfire()
    elif btn == GLUT_RIGHT_BUTTON:
        fp =not fp
        look =ang
    glutPostRedisplay()




#camera position
def camera():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(90,1.25,0.1,2000)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    if fp and not ovr:
        a=ang
        if cheat and not vision:
            a=look
        a=math.radians(a)
        x=px-math.sin(a)*35
        y=py+math.cos(a)*35
        gluLookAt(x, y, 125, x-math.sin(a)*500,y+math.cos(a)*500,90,0,0,1)
    else:
        a=math.radians(cam)
        gluLookAt(900*math.sin(a), -900*math.cos(a), camh, 0,0,0,0,0,1)




def display():
    glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0, 0, 1000, 800)
    camera()
    flor()
    for b in bals:
        shotru(b)
    for b in bulets:
        cub(b[0],b[1],80,14, 14, 14, 1, 0.8,0)
    if fp and not ovr:
        fp_gun()
    else:
        player()
    if ovr:
        txt(10,770,'Game is Over. Your Score is '+str(sc))
        txt(10,740,'Press R to RESTART the Game.')
    else:
        txt(10, 770, 'Player Life Remaining: '+str(life))
        txt(10, 740, 'Game Score: '+str(sc))
        txt(10, 710,'Player Bullet Missed: '+str(mis))
    glutSwapBuffers()




def idle():
    global t
    now=time.time()
    dt= min(now-t,0.05)
    t=now
    move(dt)
    glutPostRedisplay()




def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE|GLUT_RGB|GLUT_DEPTH)
    glutInitWindowSize(1000,800)
    glutInitWindowPosition(0,0)
    glutCreateWindow(b'Bullet Frenzy')
    rst()
    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special)
    glutMouseFunc(mouse)
    glutIdleFunc(idle)
    glutMainLoop()


if __name__=='__main__':
    main()
