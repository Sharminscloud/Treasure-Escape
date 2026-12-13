from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

px = 0
py = 50
pz = 0
box_x = 0
box_y = 350
box_z = 40
box_direction = 1
box_speed = 2
game_over = False

camera_angle = 0
camera_height = 350
camera_distance = 400

fovY= 65


def draw_robot():
    glPushMatrix()


    # Move the entire robot to its current position
    glTranslatef(px, py, pz)


    # Body
    glPushMatrix()
    glColor3f(0.3, 0.6, 0.9)
    glTranslatef(0, 0, 55)
    glScalef(35, 25, 45)
    glutSolidCube(1)
    glPopMatrix()


    # Head
    glPushMatrix()
    glColor3f(0.8, 0.85, 0.9)
    glTranslatef(0, 0, 90)
    glScalef(28, 28, 25)
    glutSolidCube(1)
    glPopMatrix()


    # Left arm
    glPushMatrix()
    glColor3f(0.5, 0.5, 0.5)
    glTranslatef(-25, 0, 55)
    glScalef(12, 15, 35)
    glutSolidCube(1)
    glPopMatrix()


    # Right arm
    glPushMatrix()
    glTranslatef(25, 0, 55)
    glScalef(12, 15, 35)
    glutSolidCube(1)
    glPopMatrix()


    # Left leg
    glPushMatrix()
    glTranslatef(-10, 0, 17)
    glScalef(12, 18, 30)
    glutSolidCube(1)
    glPopMatrix()


    # Right leg
    glPushMatrix()
    glTranslatef(10, 0, 17)
    glScalef(12, 18, 30)
    glutSolidCube(1)
    glPopMatrix()


    glPopMatrix()
 

def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    glColor3f(1,1,1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()

    gluOrtho2D(0, 1000, 0, 800) 

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
   
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)


def draw_box():
    glPushMatrix()

    glColor3f(0.9, 0.3, 0.2)
    glTranslatef(box_x, box_y, box_z)
    glScalef(150, 50, 50)
    glutSolidCube(1)

    glPopMatrix()


def draw_shapes():

    glPushMatrix()  
    draw_robot()
    draw_box()


    glPopMatrix()  




def keyboardListener(key, x, y):
    global px, py, box_x, box_direction, game_over


    if key == b'r':
        if game_over:


            px = 0
            py = 50
            box_x = 0
            box_direction = 1
            game_over = False
            return
       
    if game_over:
        return


    if key == b'w':
        py += 10


    elif key == b's':
        py -= 10


    elif key == b'a':
        px -= 10


    elif key == b'd':
        px += 10

    px = max(-265, min(px, 265))    




def specialKeyListener(key, x, y):

    global camera_angle, camera_height

    if key == GLUT_KEY_LEFT:
        camera_angle -= 5
    elif key == GLUT_KEY_RIGHT:
        camera_angle += 5
    elif key == GLUT_KEY_UP:
        camera_height += 20
    elif key == GLUT_KEY_DOWN:
        camera_height -= 20

    camera_height = max(150, min(camera_height, 800))


def mouseListener(button, state, x, y):

    pass

def setupCamera():

    
    glMatrixMode(GL_PROJECTION)  
    glLoadIdentity()  
    gluPerspective(fovY, 1.25, 0.1, 2500) 
    glMatrixMode(GL_MODELVIEW)  
    glLoadIdentity()  

    angle = math.radians(camera_angle)

    cam_x = px + camera_distance * math.sin(angle)
    cam_y = py - camera_distance * math.cos(angle)
    cam_z = camera_height

    gluLookAt(
        cam_x, cam_y, cam_z,
        px, py + 100, pz + 40,
        0, 0, 1
    )


def check_collision():
    if abs(px - box_x) < 100 and abs(py - box_y) < 50:
        return True


    return False


def idle():
    global box_x, box_direction, game_over


    if game_over:
        return


    box_x += box_speed* box_direction


    if box_x >= 200:
        box_direction = -1
    elif box_x <= -200:
        box_direction = 1    
    glutPostRedisplay()


    if not game_over and check_collision():
        game_over = True
       
def draw_environment():
    # Floor tiles
    for x in range(-300, 300, 60):
        for y in range(0, 1800, 60):
            if (x // 60 + y // 60) % 2 == 0:
                glColor3f(0.85, 0.85, 0.85)
            else:
                glColor3f(0.65, 0.65, 0.65)

            glBegin(GL_QUADS)
            glVertex3f(x, y, 0)
            glVertex3f(x + 60, y, 0)
            glVertex3f(x + 60, y + 60, 0)
            glVertex3f(x, y + 60, 0)
            glEnd()

    # Left wall
    glColor3f(0.4, 0.4, 0.5)
    glBegin(GL_QUADS)
    glVertex3f(-300, 0, 0)
    glVertex3f(-300, 1800, 0)
    glVertex3f(-300, 1800, 100)
    glVertex3f(-300, 0, 100)
    glEnd()

    # Right wall
    glBegin(GL_QUADS)
    glVertex3f(300, 0, 0)
    glVertex3f(300, 1800, 0)
    glVertex3f(300, 1800, 100)
    glVertex3f(300, 0, 100)
    glEnd()


def showScreen():   

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()  
    glViewport(0, 0, 1000, 800) 


    setupCamera()
    draw_environment()
    draw_shapes()


    if game_over:
            draw_text(400, 400, "GAME OVER!")


    glutSwapBuffers()


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)  
    glutInitWindowSize(1000, 800)  
    glutInitWindowPosition(0, 0)  
    wind = glutCreateWindow(b"3D OpenGL Intro")  
     
    glutDisplayFunc(showScreen) 
    glutKeyboardFunc(keyboardListener)
    glutSpecialFunc(specialKeyListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(idle)  


    print("Initial robot position:", px, py)
    print("Initial box position:", box_x, box_y)
    print("Initial collision:", check_collision())


    glutMainLoop() 


if __name__ == "__main__":
    main()