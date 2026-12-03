#!/usr/bin/env python3
import math
import math
import sys

from glfw.GLFW import *

from OpenGL.GL import glClearColor
from OpenGL.GL import *
from OpenGL.GLU import *

component = 0
component_names = ["ambient R", "ambient G", "ambient B",
                   "diffuse R", "diffuse G", "diffuse B",
                   "specular R", "specular G", "specular B"]

viewer = [0.0, 0.0, 10.0]

active_light = 0
theta = [90.0, 200.0]
phi = [0.0, 30.0]
r = [10.0, 10.0]
r_min = 5.0
r_max = 30.0

pix2angle = 1.0
left_mouse_button_pressed = 0
right_mouse_button_pressed = 0
mouse_x_pos_old = 0
mouse_y_pos_old = 0
delta_y = 0
delta_x = 0

mat_ambient = [1.0, 1.0, 1.0, 1.0]
mat_diffuse = [1.0, 1.0, 1.0, 1.0]
mat_specular = [1.0, 1.0, 1.0, 1.0]
mat_shininess = 20.0

light0_ambient = [0.1, 0.1, 0.0, 1.0]
light0_diffuse = [0.8, 0.8, 0.0, 1.0]
light0_specular = [1.0, 1.0, 1.0, 1.0]
light0_position = [0.0, 0.0, 10.0, 1.0]

light1_ambient = [0.0, 0.0, 0.1, 1.0]
light1_diffuse = [0.0, 0.3, 0.9, 1.0]     
light1_specular = [0.5, 0.5, 1.0, 1.0]
light1_position = [-10.0, 5.0, 5.0, 1.0] 

att_constant = 1.0
att_linear = 0.05
att_quadratic = 0.001


def xyz(theta, phi, r):
    theta_rad = math.radians(theta)
    phi_rad = math.radians(phi)

    xs = r * math.cos(theta_rad) * math.cos(phi_rad)
    ys = r * math.sin(phi_rad)
    zs = r * math.sin(theta_rad) * math.cos(phi_rad)
    return xs, ys, zs

def draw_light(pos, color):                      
    glPushMatrix()
    glTranslatef(pos[0], pos[1], pos[2])
    glDisable(GL_LIGHTING)
    glColor3f(color[0], color[1], color[2])
    quadric = gluNewQuadric()
    gluQuadricDrawStyle(quadric, GLU_LINE)
    gluSphere(quadric, 0.5, 6, 5)
    gluDeleteQuadric(quadric)
    glEnable(GL_LIGHTING)
    glPopMatrix()


def get_value(index):
    if index < 3:
        return light0_ambient, index
    elif index < 6:
        return light0_diffuse, index - 3
    else:
        return light0_specular, index - 6


def print_light_values():
    print("Wybrana składowa:", component_names[component])
    print("  ambient :", light0_ambient[:3])
    print("  diffuse :", light0_diffuse[:3])
    print("  specular:", light0_specular[:3])

def change_parameters(delta):
    arr, i = get_value(component)
    arr[i] = round(min(1.0,max(0.0, arr[i] + delta)),1)

    glLightfv(GL_LIGHT0, GL_AMBIENT, light0_ambient)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, light0_diffuse)
    glLightfv(GL_LIGHT0, GL_SPECULAR, light0_specular)

    print_light_values()





def startup():
    update_viewport(None, 400, 400)
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glEnable(GL_DEPTH_TEST)

    glMaterialfv(GL_FRONT, GL_AMBIENT, mat_ambient)
    glMaterialfv(GL_FRONT, GL_DIFFUSE, mat_diffuse)
    glMaterialfv(GL_FRONT, GL_SPECULAR, mat_specular)
    glMaterialf(GL_FRONT, GL_SHININESS, mat_shininess)

    glLightfv(GL_LIGHT0, GL_AMBIENT, light0_ambient)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, light0_diffuse)
    glLightfv(GL_LIGHT0, GL_SPECULAR, light0_specular)
    glLightfv(GL_LIGHT0, GL_POSITION, light0_position)

    glLightf(GL_LIGHT0, GL_CONSTANT_ATTENUATION, att_constant)
    glLightf(GL_LIGHT0, GL_LINEAR_ATTENUATION, att_linear)
    glLightf(GL_LIGHT0, GL_QUADRATIC_ATTENUATION, att_quadratic)

    glLightfv(GL_LIGHT1, GL_AMBIENT, light1_ambient)
    glLightfv(GL_LIGHT1, GL_DIFFUSE, light1_diffuse)
    glLightfv(GL_LIGHT1, GL_SPECULAR, light1_specular)
    glLightfv(GL_LIGHT1, GL_POSITION, light1_position)
    
    glLightf(GL_LIGHT1, GL_CONSTANT_ATTENUATION, att_constant)
    glLightf(GL_LIGHT1, GL_LINEAR_ATTENUATION, att_linear)
    glLightf(GL_LIGHT1, GL_QUADRATIC_ATTENUATION, att_quadratic)

    glShadeModel(GL_SMOOTH)
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_LIGHT1)

    print("Sterowanie: SPACJA - zmiana składowej, GÓRA/DÓŁ - +/- 0.1")
    print_light_values()


def shutdown():
    pass


def render(time):
    global delta_x, delta_y            


    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    gluLookAt(viewer[0], viewer[1], viewer[2],
        0.0, 0.0, 0.0, 0.0, 1.0, 0.0)

    i = active_light                                
    if left_mouse_button_pressed:                  
        theta[i] += delta_x * pix2angle
        phi[i] += delta_y * pix2angle
    if right_mouse_button_pressed:                 
        r[i] += delta_x * 0.01
        r[i] = max(min(r[i], r_max), r_min)
    delta_x = 0                               
    delta_y = 0   


    pos0 = xyz(theta[0], phi[0], r[0])   
    pos1 = xyz(theta[1], phi[1], r[1])   

    glLightfv(GL_LIGHT0, GL_POSITION, [pos0[0], pos0[1], pos0[2], 1.0])  
    glLightfv(GL_LIGHT1, GL_POSITION, [pos1[0], pos1[1], pos1[2], 1.0])  

    draw_light(pos0, light0_diffuse)                
    draw_light(pos1, light1_diffuse)             

    quadric = gluNewQuadric()
    gluQuadricDrawStyle(quadric, GLU_FILL)      
    gluSphere(quadric, 3.0, 10, 10)                 
    gluDeleteQuadric(quadric)

    glFlush()


def update_viewport(window, width, height):
    global pix2angle
    pix2angle = 360.0 / width

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluPerspective(70, 1.0, 0.1, 300.0)

    if width <= height:
        glViewport(0, int((height - width) / 2), width, width)
    else:
        glViewport(int((width - height) / 2), 0, height, height)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


def keyboard_key_callback(window, key, scancode, action, mods):
    global component, active_light

    if key == GLFW_KEY_L and action == GLFW_PRESS:  
        active_light = 1 - active_light            
   

    if key == GLFW_KEY_ESCAPE and action == GLFW_PRESS:
        glfwSetWindowShouldClose(window, GLFW_TRUE)

    if action == GLFW_PRESS or action == GLFW_REPEAT:
        if key == GLFW_KEY_SPACE and action == GLFW_PRESS:
            component = (component + 1) % 9
            print_light_values()
        elif key == GLFW_KEY_UP:
            change_parameters(+0.1)
        elif key == GLFW_KEY_DOWN:
            change_parameters(-0.1)    




def mouse_motion_callback(window, x_pos, y_pos):
    global delta_x, delta_y, mouse_x_pos_old, mouse_y_pos_old   
    delta_x = x_pos - mouse_x_pos_old
    delta_y = y_pos - mouse_y_pos_old                           
    mouse_x_pos_old = x_pos
    mouse_y_pos_old = y_pos     


def mouse_button_callback(window, button, action, mods):
    global left_mouse_button_pressed, right_mouse_button_pressed  
    if button == GLFW_MOUSE_BUTTON_LEFT:                           
        left_mouse_button_pressed = 1 if action == GLFW_PRESS else 0
    if button == GLFW_MOUSE_BUTTON_RIGHT:                          
        right_mouse_button_pressed = 1 if action == GLFW_PRESS else 0


def main():
    if not glfwInit():
        sys.exit(-1)

    window = glfwCreateWindow(400, 400, __file__, None, None)
    if not window:
        glfwTerminate()
        sys.exit(-1)

    glfwMakeContextCurrent(window)
    glfwSetFramebufferSizeCallback(window, update_viewport)
    glfwSetKeyCallback(window, keyboard_key_callback)
    glfwSetCursorPosCallback(window, mouse_motion_callback)
    glfwSetMouseButtonCallback(window, mouse_button_callback)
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
