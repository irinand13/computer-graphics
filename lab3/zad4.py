#!/usr/bin/env python3
import random
import sys
import numpy

from glfw.GLFW import *

from OpenGL.GL import *
from OpenGL.GLU import *


N = 40

tab = numpy.zeros((N, N, 3))
colors = numpy.zeros((N, N, 3)) 
normals = numpy.zeros((N, N, 3)) 


def add_colors():
    for i in range(N):
        for j in range(N):
            colors[i][j][0] = random.random()
            colors[i][j][1] = random.random()
            colors[i][j][2] = random.random()

    for i in range(N):
        colors[i][N - 1] = colors[N - 1 - i][0]


    for j in range(N):
        colors[0][j] = colors[0][0]
        colors[N - 1][j] = colors[0][0]     


def make_points():
    u_values = numpy.linspace(0.0, 1.0, N)
    v_values = numpy.linspace(0.0, 1.0, N)

    for i in range(N):
        for j in range(N):
            u = u_values[i]
            v = v_values[j]

            X = (-90) * u**5 + 225 * u**4 - 270 * u**3 + 180 * u**2 - 45 * u 

            tab[i][j][0] =((-90) * u**5 + 225 * u**4 - 270 * u**3 + 180 * u**2 - 45 * u) * numpy.cos(numpy.pi * v)
            tab[i][j][1] = 160 * u**4 - 320 * u**3 + 160 * u**2 - 5 
            tab[i][j][2] = ((-90) * u**5 + 225 * u**4 - 270 * u**3 + 180 * u**2 - 45 * u) * numpy.sin(numpy.pi * v)

            Xu = -450 * u**4 + 900 * u**3 - 810 * u**2 + 360 * u - 45
            yu = 640 * u**3 - 960 * u**2 + 320 * u
            xu = Xu * numpy.cos(numpy.pi * v)
            zu = Xu * numpy.sin(numpy.pi * v)
            xv = -numpy.pi * X * numpy.sin(numpy.pi * v)
            zv = numpy.pi * X * numpy.cos(numpy.pi * v)

            nx = yu * zv
            ny = zu * xv - xu * zv
            nz = -yu * xv

            length = numpy.sqrt(nx**2 + ny**2 + nz**2)

            if length < 1e-9:
               
                if u < 0.25 or u > 0.75:
                    nx, ny, nz = 0.0, -1.0, 0.0
                else:
                    nx, ny, nz = 0.0, 1.0, 0.0
            else:
                nx, ny, nz = nx / length, ny / length, nz / length  
                if u > 0.5:                                         
                    nx, ny, nz = -nx, -ny, -nz

            normals[i][j][0] = nx
            normals[i][j][1] = ny
            normals[i][j][2] = nz




def startup():
    update_viewport(None, 400, 400)
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glEnable(GL_DEPTH_TEST)
    add_colors()
    make_points()

    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, [1.0, 1.0, 1.0, 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, [1.0, 1.0, 1.0, 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 20.0)

    glLightfv(GL_LIGHT0, GL_AMBIENT, [0.1, 0.1, 0.0, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE, [0.8, 0.8, 0.0, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])

    glShadeModel(GL_SMOOTH)
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    



def paint_points():
      
    for i in range(N - 1):
        
        glBegin(GL_TRIANGLE_STRIP) 
        for j in range(N):
            glNormal3f(normals[i][j][0], normals[i][j][1], normals[i][j][2])
            glColor3f(colors[i][j][0], colors[i][j][1], colors[i][j][2])
            glVertex3f(tab[i][j][0], tab[i][j][1], tab[i][j][2])

            glNormal3f(normals[i + 1][j][0], normals[i + 1][j][1], normals[i + 1][j][2])
            glColor3f(colors[i + 1][j][0], colors[i + 1][j][1], colors[i + 1][j][2])
            glVertex3f(tab[i + 1][j][0], tab[i + 1][j][1], tab[i + 1][j][2])
            
        glEnd()

        


def spin(angle):
    glRotatef(angle, 1.0, 0.0, 0.0)
    glRotatef(angle, 0.0, 1.0, 0.0)
    glRotatef(angle, 0.0, 0.0, 1.0)


def shutdown():
    pass


def axes():
    glBegin(GL_LINES)

    glColor3f(1.0, 0.0, 0.0)
    glVertex3f(-5.0, 0.0, 0.0)
    glVertex3f(5.0, 0.0, 0.0)

    glColor3f(0.0, 1.0, 0.0)
    glVertex3f(0.0, -5.0, 0.0)
    glVertex3f(0.0, 5.0, 0.0)

    glColor3f(0.0, 0.0, 1.0)
    glVertex3f(0.0, 0.0, -5.0)
    glVertex3f(0.0, 0.0, 5.0)

    glEnd()


def render(time):
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    glLightfv(GL_LIGHT0, GL_POSITION, [0.0, 0.0, -10.0, 1.0])

    spin(time * 180 / numpy.pi)

    paint_points()

    glDisable(GL_LIGHTING) 
    axes()
    glEnable(GL_LIGHTING)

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
        glOrtho(-7.5, 7.5, -7.5 / aspect_ratio, 7.5 / aspect_ratio, 7.5, -7.5)
    else:
        glOrtho(-7.5 * aspect_ratio, 7.5 * aspect_ratio, -7.5, 7.5, 7.5, -7.5)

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
