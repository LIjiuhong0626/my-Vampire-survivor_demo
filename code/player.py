from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, collision_sprites, groups):
        super().__init__(groups)
      
        self.image = pygame.image.load(join('..', 'images', 'player', 'down', '0.png')).convert_alpha()
        self.rect = self.image.get_frect(center = pos)
        self.collision_sprites = collision_sprites
        self.direction = pygame.Vector2()
        self.speed = 300
        self.hitbox = self.rect.inflate(-70, -70)

        # animate
        self.state = 'down'
        self.frame_speed = 5
        self.frame_index = 0
        self.frames = {}
        all_path = list(walk(join("..", "images", "player")))
        for state in all_path[0][1]:
            self.frames[state] = []
            for path, _, items in list(walk(join("..", "images", "player", state))):
                for item in sorted(items, key= lambda image: int(image.split('.')[0])):
                    self.frames[state].append(pygame.image.load(join(path, item)).convert_alpha())
    
    def input(self):
        key = pygame.key.get_pressed()
        self.direction.x = int(key[pygame.K_d]) - int(key[pygame.K_a])
        self.direction.y = int(key[pygame.K_s]) - int(key[pygame.K_w])
        self.direction = self.direction.normalize() if self.direction else self.direction
    
    def collision(self, state):
        # 参数：(单个精灵, 精灵组, 是否碰撞后删除组里的精灵)
        # hits = pygame.sprite.spritecollide(self, self.collision_sprites, False) # 不用pygame.sprite.collide_mask 因为位置修正和这个检测是不一样的， 如果用这个会抽搐

        for sprite in self.collision_sprites:
            if sprite.rect.colliderect(self.hitbox):
                if state == 'horizontal':
                    if self.direction.x > 0: 
                        self.hitbox.right = sprite.rect.left # 不用方向， 因为我们是修正位置， 如果只改方向为0， 我们还是进去了
                    if self.direction.x < 0:
                        self.hitbox.left = sprite.rect.right
                if state == 'vertical':
                    if self.direction.y > 0: 
                        self.hitbox.bottom = sprite.rect.top
                    if self.direction.y < 0:
                        self.hitbox.top = sprite.rect.bottom

    def move(self, dt):
        self.hitbox.centerx += dt * self.direction.x * self.speed
        self.collision('horizontal')
        self.hitbox.centery += dt * self.direction.y * self.speed
        self.collision('vertical') # 此时还是绘画阶段， 可以分开画, 这一步相当于在修正， 因为我们进去了， 但是， 还没有画呢
        # 全过程变换的都是hitbox， 只有最后把hitbox赋值给rect
        self.rect.center = self.hitbox.center # 一定要有这个， 不然hitbox的坐标变了， 但是投影还是用的rect， 手动保证这两个和意一定重合， 即一个变了， 另一个要跟着变

    def animate(self, dt):
        if self.direction.x > 0:
            self.state = 'right'
        if self.direction.x < 0:
            self.state = 'left'
        if self.direction.y > 0:
            self.state = 'down'
        if self.direction.y < 0:
            self.state = 'up'

        self.frame_index = self.frame_index + self.frame_speed * dt if self.direction else 0 # 当没有速度的时候就会设置为0
        self.image = self.frames[self.state][int(self.frame_index) % len(self.frames[self.state])]

    def update(self, dt):
        self.input()
        self.move(dt)
        self.animate(dt)
        
        