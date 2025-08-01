import glfw
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np
import math

# Initialize the library
if not glfw.init():
    raise Exception("glfw can not be initialized!")

# Get the primary monitor
monitor = glfw.get_primary_monitor()
mode = glfw.get_video_mode(monitor)

# Create a full-screen window
window = glfw.create_window(mode.size.width, mode.size.height, "3D Solar System", monitor, None)
if not window:
    glfw.terminate()
    raise Exception("glfw window can not be created!")

# Make the window's context current
glfw.make_context_current(window)

# Define the planets and their properties
planets = [
    {"name": "Mercury", "distance": 2.5, "radius": 0.2, "orbit_speed": 4.79, "rotation_speed": 58.6, "color": (0.8, 0.8, 0.8)},
    {"name": "Venus", "distance": 3.5, "radius": 0.4, "orbit_speed": 3.50, "rotation_speed": 243, "color": (1.0, 0.9, 0.5)},
    {"name": "Earth", "distance": 5.0, "radius": 0.5, "orbit_speed": 2.98, "rotation_speed": 1, "color": (0.2, 0.6, 1.0)},
    {"name": "Mars", "distance": 6.5, "radius": 0.3, "orbit_speed": 2.41, "rotation_speed": 1.03, "color": (1.0, 0.5, 0.2)},
    {"name": "Jupiter", "distance": 9.0, "radius": 0.9, "orbit_speed": 1.31, "rotation_speed": 0.41, "color": (0.9, 0.6, 0.4)},
    {"name": "Saturn", "distance": 11.5, "radius": 0.7, "orbit_speed": 0.97, "rotation_speed": 0.45, "color": (0.9, 0.8, 0.6)},
    {"name": "Uranus", "distance": 13.5, "radius": 0.6, "orbit_speed": 0.68, "rotation_speed": 0.72, "color": (0.6, 0.8, 1.0)},
    {"name": "Neptune", "distance": 15.0, "radius": 0.6, "orbit_speed": 0.54, "rotation_speed": 0.67, "color": (0.4, 0.5, 1.0)}
]

angle_x = 90  # Initial top-down view
angle_y = 0
zoom = 30.0  # Initial zoom level

def draw_sphere(radius, slices, stacks):
    quadric = gluNewQuadric()
    gluSphere(quadric, radius, slices, stacks)

def draw_oval_orbit(a, b):
    glBegin(GL_LINE_LOOP)
    for i in range(360):
        angle = 2 * math.pi * i / 360
        x = a * math.cos(angle)
        z = b * math.sin(angle)
        glVertex3f(x, 0, z)
    glEnd()

# Set up the view
glEnable(GL_DEPTH_TEST)
glMatrixMode(GL_PROJECTION)
gluPerspective(45, mode.size.width/mode.size.height, 0.1, 100.0)

# Main loop
while not glfw.window_should_close(window):
    glfw.poll_events()
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    glTranslatef(0.0, 0.0, -zoom)
    glRotatef(angle_x, 1, 0, 0)
    glRotatef(angle_y, 0, 1, 0)
    
    # Draw the sun
    glColor3f(1.0, 1.0, 0.0)
    draw_sphere(1.0, 50, 50)
    
    # Draw the planets and their orbits
    for planet in planets:
        glPushMatrix()
        
        # Draw the orbit
        glColor3f(1.0, 1.0, 1.0)
        draw_oval_orbit(planet["distance"], planet["distance"] * 0.75)  # Oval orbit
        
        # Orbit around the sun
        angle = glfw.get_time() * planet["orbit_speed"]
        x = planet["distance"] * math.cos(angle)
        z = planet["distance"] * 0.75 * math.sin(angle)
        glTranslatef(x, 0.0, z)
        
        # Rotation around its own axis
        glRotatef(glfw.get_time() * 360 / planet["rotation_speed"], 0.0, 1.0, 0.0)
        
        # Draw the planet
        glColor3f(*planet["color"])
        draw_sphere(planet["radius"], 30, 30)
        
        glPopMatrix()

# Handle user input for viewing angles and zooming
    if glfw.get_key(window, glfw.KEY_UP) == glfw.PRESS:
        angle_x -= 1
    if glfw.get_key(window, glfw.KEY_DOWN) == glfw.PRESS:
        angle_x += 1
    if glfw.get_key(window, glfw.KEY_LEFT) == glfw.PRESS:
        angle_y -= 1
    if glfw.get_key(window, glfw.KEY_RIGHT) == glfw.PRESS:
        angle_y += 1
    if glfw.get_key(window, glfw.KEY_LEFT_CONTROL) == glfw.PRESS or glfw.get_key(window, glfw.KEY_RIGHT_CONTROL) == glfw.PRESS:
        zoom -= 0.5
    if glfw.get_key(window, glfw.KEY_LEFT_SHIFT) == glfw.PRESS or glfw.get_key(window, glfw.KEY_RIGHT_SHIFT) == glfw.PRESS:
        zoom += 0.5

# Limit zoom range
    if zoom < 1.0:
        zoom = 1.0
    if zoom > 100.0:
        zoom = 100.0

    # Handle exit input
    if glfw.get_key(window, glfw.KEY_ESCAPE) == glfw.PRESS:
        glfw.set_window_should_close(window, True)
    
    # Swap front and back buffers
    glfw.swap_buffers(window)

# Clean up and exit
glfw.terminate()
