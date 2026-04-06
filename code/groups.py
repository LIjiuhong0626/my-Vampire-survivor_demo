from settings import *

class Allsprites(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.offset = pygame.Vector2()
        self.display_surf = pygame.display.get_surface() # 把屏幕拿了过来， 这里相当于是一个引用
        
        self.ground_sprites = pygame.sprite.Group()
        self.need_sprites = pygame.sprite.Group()# 组中组

    def draw(self, pos): #本来sprites就有这个函数， 这里完全重写了， 没有继承
        self.offset.x = - pos.x + WINDOW_WIDTH / 2
        self.offset.y = - pos.y + WINDOW_HEIGHT / 2


        for sprite in self.ground_sprites:
            self.display_surf.blit(sprite.image, sprite.rect.topleft + self.offset) # 是把图片左上角投到pos， 所以这里用topleft 

        sorted_need = sorted(self.need_sprites, key = lambda item: item.rect.centery) #此时所有位置都计算好了， 为要开始画在背后屏幕上，等全部画好了， 就开始投影
        for sprite in sorted_need:
            self.display_surf.blit(sprite.image, sprite.rect.topleft + self.offset) # 是把图片左上角投到pos， 所以这里用topleft 
        