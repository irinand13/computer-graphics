#!/usr/bin/env python3
import sys
import random

from glfw.GLFW import *

from OpenGL.GL import *
from OpenGL.GLU import *


def startup():
    update_viewport(None, 400, 400)
    glClearColor(0.5, 0.5, 0.5, 1.0)

    global seed
    seed = random.randint(0, 1000)


def shutdown():
    pass


def rysuj_prostokat(x, y, a, b, d=0.0):
    max_dx = a * d
    max_dy = b * d

   
    lewy_dol = (x + random.uniform(-max_dx, max_dx),
                y + random.uniform(-max_dy, max_dy))

    prawy_dol = (x + a + random.uniform(-max_dx, max_dx),
                 y + random.uniform(-max_dy, max_dy))

    prawa_gora = (x + a + random.uniform(-max_dx, max_dx),
                  y + b + random.uniform(-max_dy, max_dy))

    lewa_gora = (x + random.uniform(-max_dx, max_dx),
                 y + b + random.uniform(-max_dy, max_dy))


    glColor3f(random.random(), random.random(), random.random())
    glBegin(GL_TRIANGLES)

    glColor3f(random.random(), random.random(), random.random())
    glVertex2f(*lewy_dol)
    glVertex2f(*prawy_dol)
    glVertex2f(*prawa_gora)

    glColor3f(random.random(), random.random(), random.random())
    glVertex2f(*lewy_dol)
    glVertex2f(*lewa_gora)
    glVertex2f(*prawa_gora)

    glEnd()


def render(time):
    glClear(GL_COLOR_BUFFER_BIT)
    random.seed(seed)
    

    glColor3f(random.random(), random.random(), random.random())
    rysuj_prostokat(0.0, 0.0, 50.0, 50.0, 0.5) 

    glFlush()


def update_viewport(window, width, height):
    if width == 0:
        width = 1
    if height == 0:
        height = 1
    aspect_ratio = width / height

    glMatrixMode(GL_PROJECTION)
    glViewport(0, 0, width, height)
    glLoadIdentity()

    if width <= height:
        glOrtho(-100.0, 100.0, -100.0 / aspect_ratio, 100.0 / aspect_ratio,
                1.0, -1.0)
    else:
        glOrtho(-100.0 * aspect_ratio, 100.0 * aspect_ratio, -100.0, 100.0,
                1.0, -1.0)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


def main():
    if not glfwInit():
        sys.exit(-1)

    window = glfwCreateWindow(400, 400, __file__, None, None)
    if not window:
        glfwTerminate()
        sys.exit(-1)

    glfwMakeContextCurrent(window)
    glfwSetFramebufferSizeCallback(window, update_viewport)
    glfwSwapInterval(1)

    startup()
    while not glfwWindowShouldClose(window):
        render(glfwGetTime())
        glfwSwapBuffers(window)
        glfwPollEvents()
    shutdown()

    glfwTerminate()


if __name__ == '__main__':
    main()
