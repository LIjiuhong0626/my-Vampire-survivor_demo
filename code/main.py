from settings import *
from random import randint
from player import Player
from sprites import Collisionsprites, Sprite
from pytmx import load_pygame
from groups import Allsprites
import pygame

class Game():
    def __init__(self):
        # general setup
        pygame.init()
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('Vampire Survivor')
        self.running = True
        
        # time
        self.clock = pygame.time.Clock() #已经开始计时了
        self.FPS = 60

        #group
        self.all_sprites = Allsprites()
        self.collision_sprites = pygame.sprite.Group()

        # setup
        self.setup()

        # import
        self.player = Player(self.collision_sprites, self.all_sprites)

    def setup(self):
        map = load_pygame(join('..', 'data', 'maps', 'world.tmx'))
        for x, y, image in map.get_layer_by_name('Ground').tiles():
            Sprite((x * TILE_SIZE, y * TILE_SIZE), image, self.all_sprites)
        
        for obj in map.get_layer_by_name('Objects'):
            Collisionsprites((obj.x, obj.y), obj.image, (self.all_sprites, self.collision_sprites))

        for obj in map.get_layer_by_name('Collisions'):
            Collisionsprites((obj.x, obj.y), pygame.Surface((obj.width, obj.height)), self.collision_sprites) #视觉上不存在， 因为只有all——sprite才画了， 但是有坐标

    def run(self):
        while self.running:
            dt = self.clock.tick(self.FPS) / 1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            # update
            self.all_sprites.update(dt)

            # draw
            self.all_sprites.draw(self.player.rect) #会把image 搬到相应的 rect上 此时player已经计算好了

            # display
            pygame.display.update()

if __name__ == '__main__':
    game = Game()
    game.run()