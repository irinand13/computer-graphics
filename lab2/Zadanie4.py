#!/usr/bin/env python3
import sys
import random

from glfw.GLFW import *

from OpenGL.GL import *
from OpenGL.GLU import *


def startup():
    update_viewport(None, 400, 400)
    glClearColor(0.5, 0.5, 0.5, 1.0)


def shutdown():
    pass


def rysuj_prostokat(x, y, a, b, d = 0.0):

    if d == 0.0:
        d = 1

    scale_a = a / d
    scale_b = b / d


    
    glColor3f(1.0, 0.0, 1.0)
    glBegin(GL_TRIANGLES)

    glVertex2f(x, y) # origin point
    glVertex2f(x + scale_a, y) # dół prawo
    glVertex2f(x + scale_a, y + scale_b) # góra prawo

    glVertex2f(x, y) # origin point
    glVertex2f(x, y + scale_b) # góra lewo
    glVertex2f(x + scale_a, y + scale_b) # góra prawo

    glEnd()

   

def carpet_Sierpinski(x, y, a, b, l):

    if l == 0:
        rysuj_prostokat(x, y, a, b)
        return

    na = a/3
    nb = b/3

    for i in range(3):
        for j in range(3):
            if i == 1 and j == 1:
                continue
            carpet_Sierpinski(x + i * na, y + j * nb, na, nb, l - 1)



    

def render(time):
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(1.0, 0.0, 1.0)
    carpet_Sierpinski(-60.0, -40.0, 120.0, 80.0, 4) 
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
