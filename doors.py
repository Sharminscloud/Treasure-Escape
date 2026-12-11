
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time

chosen=0
correct=random.randint(1,2)
won=False
wrong_time=0
back_until=0


def box(x,y,z,w,d,h,r,g,b):
    glPushMatrix()
    glColor3f(r,g,b)
    glTranslatef(x,y,z)
    glScalef(w,d,h)
    glutSolidCube(1)
    glPopMatrix()


# brown wooden door with stone frame
def door(x,num):
    box(x-84,1500,115,18,36,230,0.6,0.6,0.68)
    box(x+84,1500,115,18,36,230,0.6,0.6,0.68)
    box(x,1500,238,188,38,20,0.6,0.6,0.68)
    box(x,1498,226,175,30,10,0.42,0.43,0.5)

    if chosen==num:
        if num==1:
            x-=185
        else:
            x+=185

    box(x,1500,110,145,24,205,0.53,0.28,0.13)

    # wooden lines and panels
    box(x-43,1486,110,5,4,192,0.38,0.19,0.09)
    box(x+43,1486,110,5,4,192,0.38,0.19,0.09)
    box(x,1485,155,115,5,7,0.72,0.41,0.23)
    box(x,1485,62,115,5,7,0.72,0.41,0.23)

    if num==1:
        box(x+48,1472,105,14,14,14,1,0.8,0.12)
    else:
        box(x-48,1472,105,14,14,14,1,0.8,0.12)


def draw_doors():
    door(-120,1)
    door(120,2)


# golden treasure inside the correct room
def treasure():
    x=-120
    if chosen==2:
        x=120

    box(x,1810,125,210,16,250,0.64,0.66,0.73)
    box(x-104,1680,125,12,270,250,0.67,0.69,0.76)
    box(x+104,1680,125,12,270,250,0.67,0.69,0.76)

    # chest
    box(x,1640,40,100,70,65,0.55,0.29,0.11)
    box(x,1640,80,114,85,22,1,0.72,0.08)
    box(x-30,1599,43,10,6,65,1,0.78,0.1)
    box(x+30,1599,43,10,6,65,1,0.78,0.1)
    box(x,1598,51,18,8,24,1,0.9,0.17)


def text(x,y,s,r=1,g=1,b=1):
    glColor3f(r,g,b)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0,1000,0,800)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    glRasterPos2f(x,y)

    for ch in s:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18,ord(ch))

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)


# final game will pass the actual stage here
def choose_door(key,stage):
    global chosen,won,wrong_time

    if stage!=3 or chosen!=0:
        return None

    if key==b'1':
        chosen=1
    elif key==b'2':
        chosen=2
    else:
        return None

    if chosen==correct:
        won=True
        return 'won'
    else:
        wrong_time=time.time()
        return 'wrong'


def reset_doors():
    global chosen,correct,won,wrong_time,back_until
    chosen=0
    correct=random.randint(1,2)
    won=False
    wrong_time=0
    back_until=0


def update_doors():
    global wrong_time

    if wrong_time!=0 and time.time()-wrong_time>=1.5:
        wrong_time=0
        return 'back'
    return None


def draw_stage3():
    if won:
        treasure()

    draw_doors()

    text(20,755,'STAGE 3 - LUCKY DOORS',0.15,0.27,0.48)
    text(345,715,'DOOR A (1)',0.18,0.2,0.32)
    text(555,715,'DOOR B (2)',0.18,0.2,0.32)

    if won:
        text(360,665,'YOU WON THE TREASURE!',0.12,0.65,0.18)
        text(455,632,'TREASURE',0.8,0.5,0)
    elif wrong_time!=0 or time.time()<back_until:
        text(395,665,'BACK TO STAGE 1!',0.95,0.08,0.1)
    else:
        text(405,665,'Choose Door 1 or 2',0.2,0.27,0.43)


# below is only for testing without other group members
def keyboard(key,x,y):
    if key==b'r':
        reset_doors()
        print('Dorja abar bondho hoyeche')
    else:
        result=choose_door(key,3)
        if result=='won':
            print('Correct door!')
        elif result=='wrong':
            print('Wrong door!')

    glutPostRedisplay()


def camera():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(90,1.25,0.1,3000)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(0,1120,330,0,1550,115,0,0,1)


def display():
    glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glViewport(0,0,1000,800)

    camera()

    # temporary light background
    glColor3f(0.73,0.85,1)
    glBegin(GL_QUADS)
    glVertex3f(-3500,1980,-1700)
    glVertex3f(3500,1980,-1700)
    glVertex3f(3500,1980,2600)
    glVertex3f(-3500,1980,2600)
    glEnd()

    draw_stage3()
    glutSwapBuffers()


def idle():
    global back_until

    if update_doors()=='back':
        reset_doors()
        back_until=time.time()+2
        print('BACK TO STAGE 1! (robot will return after integration)')

    glutPostRedisplay()


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE|GLUT_RGB|GLUT_DEPTH)
    glutInitWindowSize(1000,800)
    glutCreateWindow(b'Treasure Escape - Member 3')

    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)
    glutIdleFunc(idle)
    glutMainLoop()


if __name__=='__main__':
    main()
