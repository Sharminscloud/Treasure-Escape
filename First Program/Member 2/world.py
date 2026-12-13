
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import random


# Finalized corridor dimensions
X_MIN = -300
X_MAX = 300
Y_MIN = 0
Y_MAX = 1800
FLOOR_Z = 0

# Environment settings
TILE_SIZE = 60
WALL_HEIGHT = 100

# Stage boundaries
STAGE_2_START = 600
STAGE_3_START = 1200

# Camera settings
camera_angle = 0
camera_height = 350
camera_distance = 400
fovY = 65


sphere_radius = 35
sphere_speed = 150
sphere_x = random.randint(-265, 265)
sphere_y = 900
sphere_z = 300
sphere_quadric = None
sphere_speed = 0.5



def floor():
    size = TILE_SIZE
    glBegin(GL_QUADS)

    for x in range(X_MIN, X_MAX, size):
        for y in range(Y_MIN, Y_MAX, size):

            if (x//size + y//size) % 2 == 0:
                glColor3f(1, 1, 1)
            else:
                glColor3f(0.7, 0.5, 0.90)

            glVertex3f(x, y, FLOOR_Z)
            glVertex3f(x + size, y, FLOOR_Z)
            glVertex3f(x + size, y + size, FLOOR_Z)
            glVertex3f(x, y + size, FLOOR_Z)

    glEnd()


def walls():

    glBegin(GL_QUADS)

    glColor3f(0, 0, 1)
    glVertex3f(X_MIN, Y_MIN, FLOOR_Z)
    glVertex3f(X_MIN, Y_MAX, FLOOR_Z)
    glVertex3f(X_MIN, Y_MAX, WALL_HEIGHT)
    glVertex3f(X_MIN, Y_MIN, WALL_HEIGHT)

    glColor3f(0, 0, 1)
    glVertex3f(X_MAX, Y_MIN, FLOOR_Z)
    glVertex3f(X_MAX, Y_MAX, FLOOR_Z)
    glVertex3f(X_MAX, Y_MAX, WALL_HEIGHT)
    glVertex3f(X_MAX, Y_MIN, WALL_HEIGHT)
    glEnd()


def draw_sphere():
    global sphere_quadric

    if sphere_quadric is None:
        sphere_quadric = gluNewQuadric()

    glPushMatrix()
    glColor3f(1, 0, 0)
    glTranslatef(sphere_x, sphere_y, sphere_z)
    gluSphere(sphere_quadric, sphere_radius, 20, 20)
    glPopMatrix()


def falling_sphere(game_over=False, won=False):
    global sphere_x, sphere_z

    if game_over or won:
        return

    sphere_z -= sphere_speed
    if sphere_z <= sphere_radius:
        sphere_x = random.randint(-265, 265)
        sphere_z = 300

def setupCamera(px, py, pz):

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, 16/9, 0.1, 3500)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    angle = math.radians(camera_angle)
    camera_x = px + camera_distance * math.sin(angle)
    camera_y = py - camera_distance * math.cos(angle)
    camera_z = pz + camera_height

    gluLookAt(camera_x, camera_y, camera_z,px, py + 100, pz + 40,0, 0, 1)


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
    glutPostRedisplay()


def idle():
    falling_sphere()
    glutPostRedisplay()

def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    setupCamera(0, 700, 0)
    floor()
    walls()
    draw_sphere()
    glutSwapBuffers()


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(1280, 720)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"3D Treasure Escape - Member B")
    glutDisplayFunc(showScreen)
    glutSpecialFunc(specialKeyListener)
    glutIdleFunc(idle)
    glutMainLoop()


if __name__ == "__main__":
    main()
