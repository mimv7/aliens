import  sys
import pygame

from settings import Settings

class AlienInvasion:  #класс управления ресурсами и поведением игры
    def __init__(self):
        pygame.init() # Инициация
        self.settings = Settings()


        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height)) #создаем окно в графическом ресурсе
        pygame.display.set_caption('Alien Invasion')
        self.bg_color = (37,2,70) #фон игры

    def run_game(self):
        while True:
            for event in pygame.event.get(): #бесконечно слушает событие пока не выходит
                if event.type == pygame.QUIT:
                    sys.exit()
            self.screen.fill(self.settings.bg_color)
            pygame.display.flip() #отображение последнего отрисованного экрана

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()