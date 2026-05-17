import  sys
import pygame

class AlienInvasion:  #класс управления ресурсами и поведением игры
    def __init__(self):
        pygame.init() # Инициация


        self.screen = pygame.display.set_mode((2500,960)) #создаем окно в графическом ресурсе
        pygame.display.set_caption('Alien Invasion')
        self.bg_color = (230,230,230) #фон игры

    def run_game(self):
        while True:
            for event in pygame.event.get(): #бесконечно слушает событие пока не выходит
                if event.type == pygame.QUIT:
                    sys.exit()
            pygame.display.flip() #отображение последнего отрисованного экрана

if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()