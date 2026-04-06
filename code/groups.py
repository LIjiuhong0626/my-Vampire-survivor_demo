from settings import *

class Allsprites(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.offset = pygame.Vector2()
        self.display_surf = pygame.display.get_surface() # 把屏幕拿了过来， 这里相当于是一个引用

    def draw(self, pos): #本来sprites就有这个函数， 这里完全重写了， 没有继承
        self.offset.x = - pos.x + WINDOW_WIDTH / 2
        self.offset.y = - pos.y + WINDOW_HEIGHT / 2

        for sprite in self:
            self.display_surf.blit(sprite.image, sprite.rect.topleft + self.offset) # 是把图片左上角投到pos， 所以这里用topleft 
        