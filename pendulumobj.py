import pygame as pg
import pendulumsol as psol
import numpy as np

class NODE(pg.sprite.Sprite):

    def __init__(self, surface: pg.Surface, position: list, velocity, mass: float, friction: float, color, radius: float):
        # position is the position in cartesian plane (x, y)
        # the surface needs to be a squared surface
        
        pg.sprite.Sprite.__init__(self)

        self.center = surface.get_width()/2

        #print(self.center)

        self.position = position
        self.surfacePosition = [self.position[0] + self.center, self.center - self.position[1]]

        self.velocity = velocity

        self.mass = mass
        self.color = color
        self.surface = surface
        self.radius = radius
        self.friction = friction

        return
    
    def updatePos(self, newPos, newVel):
        # update xy position

        self.position = newPos
        self.surfacePosition = [self.position[0] + self.center, self.center - self.position[1]]

        self.velocity = newVel

    def drawNode(self):

        pg.draw.circle(self.surface, self.color, self.surfacePosition, self.radius)

        return


class UNION(pg.sprite.Sprite):

    def __init__(self, surface, nodes: list[2], color, width) -> None:
        
        pg.sprite.Sprite.__init__(self)

        self.nodes = nodes # tuple (node1, node2)
        self.surface = surface
        self.color = color
        self.width = int(width)

        self.length = np.sqrt(pow(nodes[1].position[0], 2) + pow(nodes[1].position[1], 2))

    def updateLen(self):
        self.length = np.sqrt(pow(self.nodes[1].position[0], 2) + pow(self.nodes[1].position[1], 2))

    def drawUnion(self):

        pg.draw.line(self.surface, self.color, self.nodes[0].surfacePosition, self.nodes[1].surfacePosition, self.width)

class PENDULUM(pg.sprite.Sprite):

    def __init__(self, surface, size, centerNode, nodes, unions):
        
        pg.sprite.Sprite.__init__(self)

        self.centerNode = centerNode
        self.nodes = nodes
        self.unions = unions
        self.size = size
        self.surface = surface

    def calculateSimulation(self, initialangle, initialvel, g, l, f):
        # returns the simulation to simple pendulum with initial angle, and returns all the new angles of the simulation
        #print(l%int(self.size/2))
        sim = psol.solveSystem(initialangle, initialvel, g, l/(self.size/2), f, 10, 60*10)
        #print(positions)

        return sim
    
    def drawPendulum(self):

        self.centerNode.drawNode()
        
        for union in self.unions:
            union.drawUnion()

        for node in self.nodes:
            node.drawNode()

        

        
        