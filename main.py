import pygame as pg
import pendulumobj as pend
import numpy
import math
import sys
import os

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class Button():

    def __init__(self, surface, x, y, image, scale):
        
        width = image.get_width()
        height = image.get_height()

        self.surface = surface

        self.image = pg.transform.scale(image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def draw(self):

        self.surface.blit(self.image, (self.rect.x, self.rect.y))
    
    def collision(self):
        # get mouse position
        pos = pg.mouse.get_pos()

        if self.rect.collidepoint(pos):
            if pg.mouse.get_pressed()[0] == 1:
                return True
        
        return False

def checkCollide(mousepos: list[2], pos: list[2], radius: float):

    radius = radius + 0.5 * radius

    if mousepos[0] >= pos[0] - radius and mousepos[0] <= pos[0] + radius:
        if mousepos[1] >= pos[1] - radius and mousepos[1] <= pos[1] + radius:
            return True
    
    return False


def main():
    # main function to execute pygame

    FPS = 60
    numNODES = 1
    numUNIONS = 1

    g = 9.81

    # initialize pygame
    pg.init()

    displayInfo = pg.display.Info()

    size = 0.8 * displayInfo.current_h

    screen = pg.display.set_mode((size, size))

    pg.display.set_caption("Pendulum v1.0")

    a = pg.image.load(resource_path("img/pendulum.ico"))

    pg.display.set_icon(a)

    # create nodes

    center = pend.NODE(screen, [0, 0], 0, 0, 0, "cyan", size * 0.005)

    # creating a 0,0 position at center node position we can make calculations like a normal cartesian plane
    centerplane = [center.surfacePosition[0], center.surfacePosition[1]]

    nodeuwu = pend.NODE(screen, [100, -30], 0, 10, 0.5, (255, 200, 100), size * 0.015)

    # create unions

    unionuwu = pend.UNION(screen, (center, nodeuwu), (255, 255, 255), size * 0.01)

    # create pendulum
    pendulum = pend.PENDULUM(screen, size, center, [nodeuwu], [unionuwu])

    # create buttons
    buttons = []

    # load images
    downarrow = pg.image.load(resource_path("img/downarrow.png"))
    uparrow = pg.image.load(resource_path("img/uparrow.png"))

    # friction
    upf = Button(screen, 190, 10, uparrow, 0.1)
    dof = Button(screen, 192, 30, downarrow, 0.1)

    # gravity
    upg = Button(screen, 295, 10, uparrow, 0.1)
    dog = Button(screen, 297, 30, downarrow, 0.1)


    def calculateXYPosition(node: pend.NODE):

        # taking our center plane as our reference plane
        x = node.position[0]
        y = node.position[1]

        unionuwu.updateLen()

        pendradius = unionuwu.length

        angle = numpy.arctan2(y, x)

        #print(x, y, angle)

        sim = pendulum.calculateSimulation(angle, node.velocity, g, pendradius, nodeuwu.friction)

        # here we calculate the normalized positions, solving the no linear EDO
        angularPosition = [item[0] for item in sim]
        angularVelocity = [item[1] for item in sim]

        positions = []

        for (angle, angularvel) in zip(angularPosition, angularVelocity):
            positions.append([pendradius * numpy.cos(angle), pendradius * numpy.sin(angle), angularvel])

        return positions
    
    positions = calculateXYPosition(nodeuwu)
    
    def resetpos():
        nonlocal positions
        #print("Position reset")
        nodeuwu.updatePos([100, -30], 0)
        unionuwu.updateLen()
        pendulum.drawPendulum()
        positions = calculateXYPosition(nodeuwu)

        pg.display.flip()

    
    clock = pg.time.Clock()

    font = pg.font.Font(None, 20)

    running = True
    
    moving = False

    paused = False

    reset = False

    it = 0

    while running:

        for event in pg.event.get():

            if event.type == pg.QUIT:
                running = False

            # check for keys down
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    paused = True
                elif event.key == pg.K_ESCAPE:
                    running = False
                    pg.quit()
                elif event.key == pg.K_r:
                    reset = True
                    #print("Position reset")
                    nodeuwu.updatePos([100, -100], 0)
                    unionuwu.updateLen()
                    pendulum.drawPendulum()
                    positions = calculateXYPosition(nodeuwu)

                    pg.display.flip()

            # check for release of keys
            elif event.type == pg.KEYUP:
                if event.key == pg.K_SPACE:
                    paused = False

            # check for mouse dragging node
            elif event.type == pg.MOUSEBUTTONDOWN:
                #print(f"CLick pos: {event.pos}")
                if checkCollide(event.pos, nodeuwu.surfacePosition, nodeuwu.radius):
                    moving = True
                elif upf.collision():
                    nodeuwu.friction += 0.1

                    nodeuwu.friction = round(nodeuwu.friction, 1)
                    it = 0
                    #print(f"New positions calculated. \nFROM: {nodeuwu.position}")
                    positions = calculateXYPosition(nodeuwu)
                    pos = positions[it%len(positions)]
                    nodeuwu.updatePos(pos[0:2], pos[2])
                    #print(f"TO: {nodeuwu.position}")
                    pendulum.drawPendulum()

                elif dof.collision():
                    nodeuwu.friction -= 0.1
                
                    nodeuwu.friction = round(nodeuwu.friction, 1)
                    it = 0
                    #print(f"New positions calculated. \nFROM: {nodeuwu.position}")
                    positions = calculateXYPosition(nodeuwu)
                    pos = positions[it%len(positions)]
                    nodeuwu.updatePos(pos[0:2], pos[2])
                    #print(f"TO: {nodeuwu.position}")
                    pendulum.drawPendulum()
                
                elif upg.collision():
                    g += 0.1

                    g = round(g, 2)
                    it = 0
                    #print(f"New positions calculated. \nFROM: {nodeuwu.position}")
                    positions = calculateXYPosition(nodeuwu)
                    pos = positions[it%len(positions)]
                    nodeuwu.updatePos(pos[0:2], pos[2])
                    #print(f"TO: {nodeuwu.position}")
                    pendulum.drawPendulum()

                elif dog.collision():
                    g -= 0.1
                
                    g = round(g, 2)
                    it = 0
                    #print(f"New positions calculated. \nFROM: {nodeuwu.position}")
                    positions = calculateXYPosition(nodeuwu)
                    pos = positions[it%len(positions)]
                    nodeuwu.updatePos(pos[0:2], pos[2])
                    #print(f"TO: {nodeuwu.position}")
                    pendulum.drawPendulum()
                
            
            elif event.type == pg.MOUSEBUTTONUP:
                moving = False

            elif event.type == pg.MOUSEMOTION and moving:
                uwupos = pg.mouse.get_pos()
                xy = [uwupos[0] - centerplane[0], centerplane[1] - uwupos[1]]
                #print(f"Moving node to: {uwupos}\n XY: {xy}\n with center: {centerplane}")
                nodeuwu.updatePos(xy, 0)
                pendulum.drawPendulum()
                it = -1
                pg.display.flip() 



        screen.fill("black")

        # draw elements

        # draw text
        fpsset = font.render(f"FPS set: {FPS}", 0, (255, 255, 255))
        fpsavg = font.render(f"FPS avg: {int(clock.get_fps())}", 0, (255, 255, 255))
        mass = font.render(f"mass: {nodeuwu.mass}", 0, (255, 255, 255))
        x = font.render(f"x coordinate: {math.trunc(nodeuwu.position[0])}", 0, (255, 255, 255))
        y = font.render(f"y coordinate: {math.trunc(nodeuwu.position[1])}", 0, (255, 255, 255))
        angle = font.render(f"Angle: {int(numpy.arctan2(nodeuwu.position[1], nodeuwu.position[0]) * 180 / math.pi)}°", 0, (255, 255, 255))
        angularvel = font.render(f"Angular velocity: {round(nodeuwu.velocity, 3)}", 0, (255, 255, 255))
        friction = font.render(f"Friction: {nodeuwu.friction}", 0, (255, 255, 255))
        gravity = font.render(f"Gravity: {g}", 0, (255, 255, 255))

        screen.blit(fpsset, (10, 10))
        screen.blit(fpsavg, (10, 30))
        screen.blit(mass, (10, 50))
        screen.blit(x, (10, 70))
        screen.blit(y, (10, 90))
        screen.blit(angle, (10, 110))
        screen.blit(angularvel, (10, 130))
        screen.blit(friction, (120, 22))
        screen.blit(gravity, (220, 22))

        # draw center crux
        pg.draw.line(screen, "white", (size * 0.5, size * 0.45), (size * 0.5, size * 0.55))
        pg.draw.line(screen, "white", (size * 0.45, size * 0.5), (size * 0.55, size * 0.5))

        # draw buttons
        upf.draw()
        dof.draw()

        upg.draw()
        dog.draw()

        if paused or reset:
            reset = False
            continue


        if not moving:
        # first update nodes positions
            if it < len(positions) and it != -1:
                pos = positions[it%len(positions)]
                #print(pos)                  
                nodeuwu.updatePos(pos[0:2], pos[2])
                pendulum.drawPendulum()
                it += 1
                #print(nodeuwu.surfacePosition, nodeuwu.position)
            else:
                it = 0
                #print(f"New positions calculated. \nFROM: {nodeuwu.position}")
                positions = calculateXYPosition(nodeuwu)
                pos = positions[it%len(positions)]
                nodeuwu.updatePos(pos[0:2], pos[2])
                #print(f"TO: {nodeuwu.position}")
                pendulum.drawPendulum()
            
            pg.display.flip()


        clock.tick(FPS)
    
    pg.quit()
    

if __name__ == "__main__":

    main()