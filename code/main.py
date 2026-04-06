from settings import *
from random import randint, choice
from player import Player
from sprites import Collisionsprites, Sprite, Enemy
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
        self.FPS = 120

        # enemy timer
        self.enemy_event = pygame.event.custom_type()
        pygame.time.set_timer(self.enemy_event, 1000)
        self.spawn_position = []

        #group
        self.all_sprites = Allsprites()
        self.ground_sprites = pygame.sprite.Group()
        self.need_sprites = pygame.sprite.Group() # 这是干什么， 这是为了进行y排序的时候减少一个步骤

        self.collision_sprites = pygame.sprite.Group()

        # load images
        self.load_image()

        # setup
        self.setup()

    def load_image(self):
        self.enemy_frames = {}
        self.enemy_list = list(walk(join('..', 'images', 'enemies')))[0][1]

        for e in self.enemy_list:
            self.enemy_frames[e] = []
            for path, _, images in list(walk(join('..', 'images', 'enemies', e))):
                images = sorted(images, key= lambda x: int(x.split('.')[0]))
                for image in images:
                    self.enemy_frames[e].append(pygame.image.load(join('..', 'images', 'enemies', e, image)).convert_alpha())

    def setup(self):
        map = load_pygame(join('..', 'data', 'maps', 'world.tmx'))
        for x, y, image in map.get_layer_by_name('Ground').tiles():
            Sprite((x * TILE_SIZE, y * TILE_SIZE), image, (self.all_sprites, self.ground_sprites))
        
        for obj in map.get_layer_by_name('Objects'):
            Collisionsprites((obj.x, obj.y), obj.image, (self.all_sprites, self.collision_sprites, self.need_sprites)) # 为什么all里面draw指画 need和ground， 还有传all_sprites， 因为这个要负责所有的update

        for obj in map.get_layer_by_name('Collisions'):
            Collisionsprites((obj.x, obj.y), pygame.Surface((obj.width, obj.height)), self.collision_sprites) #视觉上不存在， 因为只有all——sprite才画了， 但是有坐标
        
        self.all_sprites.ground_sprites = self.ground_sprites
        self.all_sprites.need_sprites = self.need_sprites #这里传的是地址， 两个东西的地址变成一样的了， 以后后面的这个更新了， 也不会有问题

        for obj in map.get_layer_by_name('Entities'):
            if obj.name == 'Player':
                self.player = Player((obj.x, obj.y), self.collision_sprites, (self.all_sprites, self.need_sprites)) #初始的导入
            else:
                self.spawn_position.append((obj.x, obj.y))

    def spwan_enemy(self):
        Enemy(choice(self.spawn_position), 
              choice(list(self.enemy_frames.values())), 
            self.player, 
            self.collision_sprites, 
            (self.all_sprites, self.need_sprites))
        
        
    def run(self):
        while self.running:
            dt = self.clock.tick(self.FPS) / 1000
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == self.enemy_event:
                    self.spwan_enemy()
                

            
            # update
            self.all_sprites.update(dt) # 默认函数

            # draw
            self.all_sprites.draw(self.player.rect) #会把image 搬到相应的 rect上 此时player已经计算好了

            # display
            pygame.display.update()

        pygame.quit()

if __name__ == '__main__':
    game = Game()
    game.run()