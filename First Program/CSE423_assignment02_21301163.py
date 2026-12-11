from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time
import os

w,h= 500,500
bowl = 250
dx = random.randint(20,480)
dy= 460
clr = [1,0.45,0.7]
pause= False
over =False
cheat = False
sc = 0
spd = 120

t = time.time()

def new_dia(): 
 global dx,dy,clr

 dx=random.randint(20,480)
 dy = 460
 a = random.randint(0,2)

 if a == 0: 
  clr= [1,0.45,0.7]
 elif a == 1 :
  clr = [0.72, 0.60,1]
 else:
  clr= [0.44,0.79,1]

def zon(x1,y1,x2,y2):
 a = x2-x1
 b =y2-y1

 if abs(a)>= abs(b):
  if a>=0 and b>=0:
   return 0
  elif a<0 and b>=0: 
   return 3
  elif a<0 and b< 0: 
   return 4
  else: 
   return 7

 else: 
  if a>=0 and b>=0: 
   return 1
  elif a<0 and b >=0: 
   return 2
  elif a<0 and b<0: 
   return 5
  else:
   return 6

def to0(x,y,z):
 if z==0: return x,y
 if z==1: return y,x
 if z== 2: return y,-x
 if z==3: return -x,y
 if z==4:return -x,-y
 if z==5: return -y, -x
 if z==6: return -y,x
 return x,-y

def back0(x,y,z):
 if z==0: return x,y
 if z==1: return y,x
 if z==2:  return -y,x
 if z==3:  return -x,y
 if z==4: return -x,-y
 if z==5:  return -y,-x
 if z==6: return y,-x
 return x,-y

def line(x1,y1, x2,y2):
 x1,y1 =int(x1), int(y1)
 x2,y2 = int(x2),int(y2)

 z =zon(x1,y1,x2,y2)

 x1,y1=to0(x1,y1,z)
 x2,y2 = to0(x2,y2,z)

 if x1>x2:
  x1,x2 =x2,x1
  y1,y2 = y2,y1

 a = x2-x1
 b=y2-y1
 d = 2 *b-a
 e = 2*b
 ne =2*(b-a)
 y = y1

 glBegin(GL_POINTS)
 for x in range(x1,x2+1): 
  p,q= back0(x,y,z)
  glVertex2f(p,q)
  if d>0: 
   y += 1
   d+= ne
  else:
   d += e

 glEnd()

def diam():
 glColor3f(clr[0],clr[1],clr[2])

 x,y = int(dx),int(dy)

 line(x,y+15,x+10,y)
 line(x+10,y,x,y-15)
 line(x,y-15,x-10,y)
 line(x-10,y,x,y+15)

def dhora():
 if over ==True:
  glColor3f(1,0,0)
 else:
  glColor3f(1,1,1)

 line(bowl-45,40,bowl+45,40)
 line(bowl+45,40,bowl+35,20)
 line(bowl+35,20,bowl-35,20)
 line(bowl-35,20,bowl-45,40)

def btn(): 
 glColor3f(0,1,0.9)
 line(35,470,15,450)
 line(15,450,35,430)
 line(15,450,50,450)

 glColor3f(1,0.7,0.2)

 if pause==True: 
  line(240,430,240,470)
  line(240,470,265,450)
  line(265,450,240,430)
 else: 
  line(240,430,240,470)
  line(260,430,260,470)

 glColor3f(1,0.2,0.2)
 line(450, 430, 485,470)
 line(450,470, 485,430)

def display(): 
 glClearColor(0.09,0.07, 0.15,1)
 glClear(GL_COLOR_BUFFER_BIT)
 glLoadIdentity()
 btn()
 dhora()
 if over ==False: 
  diam()
 glutSwapBuffers()


def restart(): 
 global bowl,sc,spd,pause,over,cheat,t

 bowl= 250
 sc = 0
 spd= 120
 pause = False
 over =False
 cheat =False
 t= time.time()

 new_dia()
 print("Starting Over")

def animate(): 
 global dy,bowl,sc,spd,over,t

 now = time.time()
 dt = min(now-t,0.05)
 t =now

 if pause == False and over== False:

  if cheat ==True:
   dis = dx-bowl
   step= 750* dt

   if abs(dis)<=step:
    bowl = dx
   elif dis>0:
    bowl +=step
   else:
    bowl -= step

   bowl = max(45,min (455,bowl))

  dy -=spd*dt
  spd +=5*dt

  if dy-15<=40 and dy+15 >=20 and dx+10>=bowl-45 and dx-10<=bowl+45:
   sc += 1
   print("Score:",sc)
   new_dia()

  elif dy+15 <20:
   over= True
   print("Game Over! Score:",sc)

 glutPostRedisplay()

def specialkey(key,x,y):
 global bowl

 if pause == True or over== True or cheat == True:
  return

 if key== GLUT_KEY_LEFT:
  bowl = max(45, bowl-20)

 elif key == GLUT_KEY_RIGHT:
  bowl = min(455,bowl+20)

 glutPostRedisplay()
 
def keylisten(key,x,y):
 global cheat

 if key == b'c' and over== False: 
  cheat = not cheat

 glutPostRedisplay()

def mouse(btn,state,x,y): 
 global pause

 if btn != GLUT_LEFT_BUTTON or state != GLUT_DOWN: 
  return

 y = h-y

 if 10<=x<=55 and 425<=y<=475:
  restart()

 elif 230<=x<=275 and 425<=y<=475: 
  if over == False: 
   pause = not pause

 elif 445<=x<=490 and 425<=y<=475:
  print("Goodbye! Score:",sc, flush=True)
  os._exit(0)

 glutPostRedisplay()

def play():
 glViewport(0,0,w,h)
 glMatrixMode(GL_PROJECTION)
 glLoadIdentity()
 glOrtho(0,500,0,500,0,1)
 glMatrixMode(GL_MODELVIEW)
 glLoadIdentity()

def main(): 
 glutInit()
 glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)
 glutInitWindowSize(500,500)
 glutInitWindowPosition(100,100)
 glutCreateWindow(b'Catch the Diamonds')

 play()
 glutDisplayFunc(display)
 glutIdleFunc(animate)
 glutSpecialFunc(specialkey)
 glutKeyboardFunc(keylisten)
 glutMouseFunc(mouse)
 glutMainLoop()

if __name__ == '__main__': 
 main()
