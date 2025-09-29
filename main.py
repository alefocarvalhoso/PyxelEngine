from object_3d import *
from camera import *
from projection import *
import pygame as pg




class SoftwareRender:
    def __init__(self):
        icon = pg.image.load("resources\Textures\Icon\px_logo.png")
        pg.init()
        pg.display.set_icon(icon)
        self.RES = self.WIDTH, self.HEIGHT = 1600, 900
        self.H_WIDTH, self.H_HEIGHT = self.WIDTH // 2, self.HEIGHT // 2
        self.FPS = 60
        self.screen = pg.display.set_mode(self.RES)
        self.clock = pg.time.Clock()
        self.create_objects()


    def create_objects(self):
        self.camera = Camera(self, [-5, 6, -55])
        self.projection = Projection(self)
        self.object = self.get_object_from_file('resources/PostalDude.obj')
        self.object.rotate_y(-math.pi / 4)

    def get_object_from_file(self, filename):
        vertex, faces = [], []
        with open(filename) as f:
            for line in f:
                if line.startswith('v '):
                    vertex.append([float(i) for i in line.split()[1:]] + [1])
                elif line.startswith('f'):
                    faces_ = line.split()[1:]
                    faces.append([int(face_.split('/')[0]) - 1 for face_ in faces_])
        return Object3D(self, vertex, faces)

    def draw(self):
        self.screen.fill(pg.Color('black'))
        self.object.draw()
    
    def DrawUID(self):
        #Names
        self.font = pg.font.SysFont('Arial', 36)
        self.text_surface = self.font.render(f"Pyxel Engine", True, (0, 0, 0)) 
        self.UIDRect = pg.draw.rect(self.screen, pg.Color('white'), (0, 0, 1600, 39))
        self.screen.blit(self.text_surface, (0, 0))
        pg.display.flip()
    

    def run(self):
        while True:
            self.draw()
            self.DrawUID()
            self.camera.control()
            [exit() for i in pg.event.get() if i.type == pg.QUIT]
           
            pg.display.flip()
            self.clock.tick(self.FPS)
   

if __name__ == '__main__':
    app = SoftwareRender()
    app.run()