from settings import *

class Sprite(pygame.sprite.Sprite):
    def __init__(self, pos, image,groups):
        super().__init__(groups)
        self.image = image
        self.rect = self.image.get_frect(topleft = pos)
        self.ground = True

class Collisionsprites(pygame.sprite.Sprite):
    def __init__(self, pos, image, groups):
        super().__init__(groups)
        self.image = image
        self.rect = self.image.get_frect(topleft = pos)

class Enemy(pygame.sprite.Sprite): # 与player几乎一模一样
    def __init__(self, pos, frames, player, collision_sprites, groups):
        super().__init__(groups)
        self.collision_sprites = collision_sprites
        self.player = player
        self.frames = frames
        self.image = frames[0]
        self.rect = self.image.get_frect(center = pos) # 此时的rect， 但是之后不是image要变吗， 之后就完全没有依赖image了， 之后是吧image投到 相应的位置上
        self.hitbox = self.rect.inflate(-50, -30)
        self.speed = 100

        # animate
        self.frame_index = 0
        self.frame_speed = 5
        self.direction = pygame.Vector2()
        print(f"新怪诞生！ID: {id(self)} | 初始位置: {self.rect.center}")

    def animate(self, dt):
        self.frame_index = self.frame_index + self.frame_speed * dt
        self.image = self.frames[int(self.frame_index) % len(self.frames)]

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

    def move(self,dt): #碰撞逻辑都是一样的， 只不过一个是通过键盘改变方向， 一个是自动追踪
        d1 = pygame.Vector2(self.player.rect.center)
        d2 = pygame.Vector2(self.rect.center)
        d = d1 - d2

        self.direction = d.normalize() if d else d # 不能是0， 因为这样就不是vector了， 就不能进行.x

        self.hitbox.centerx += dt * self.direction.x * self.speed
        self.collision('horizontal')
        self.hitbox.centery += dt * self.direction.y * self.speed
        self.collision('vertical') # 此时还是绘画阶段， 可以分开画, 这一步相当于在修正， 因为我们进去了， 但是， 还没有画呢
        # 全过程变换的都是hitbox， 只有最后把hitbox赋值给rect
        self.rect.center = self.hitbox.center

    def update(self, dt):
        self.move(dt)
        self.animate(dt)
