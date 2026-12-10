import renderer
from core.entity import entities
import pygame
from core.games.game1 import harvest, map
from math_utils import Vec2

arrow_down_counter_y = 0
arrow_down_counter_x = 0

# button : left click=1, middle click=2, right click=3, wheelup=4, wheeldown=5

class Mouse:
    """prend les inputs de la souris en temps réel tout le temps"""
    def __init__(self):
        self.buttons_down = [False]*3
        self.displacement = Vec2()
        self.mousewheel = Vec2()

    def button_down(self, pos: Vec2, button, touch):
        match button:
            case 1 | 2 | 3:
                self.buttons_down[button-1] = True
            case 4:
                renderer.zoom(1, pos)
            case 5:
                renderer.zoom(-1, pos)

    def button_up(self, pos: Vec2, button, touch):
        if button <= 3:
            self.buttons_down[button-1] = False

    def motion(self, pos: Vec2, rel : Vec2, buttons, touch):
        self.displacement = rel

        if buttons[0]: # and ui.gui.is_game_manager():
            renderer.scroll(rel)

class Keyboard:
    """surveille le keyboard a tout moment pour tous les input et le redirige vers la chose qui est focalisé dessus"""
    def __init__(self):
        self.keys_down = {}

    def key_down(self, key, mod, unicode, scancode, items):
        self.keys_down[key] = True

        global arrow_down_counter_y
        global arrow_down_counter_x
        if key == pygame.K_UP:#up
            entities.SHIP.move(Vec2(0, 1))


        if key == pygame.K_RIGHT:# right arrow

            entities.SHIP.move(Vec2(1,0))

        if key == pygame.K_LEFT: #left arrow

            entities.SHIP.move(Vec2(-1, 0))


        if key == pygame.K_DOWN:#down arrow
            entities.SHIP.move(Vec2(0, -1))

        if key == pygame.K_SPACE:
            harvest(map)

        if key == pygame.K_ESCAPE:
            pygame.quit()
    def key_up(self, key, mod, unicode, scancode):
        self.keys_down[key] = False

    def get_key_state(self, key):
        return self.keys_down.get(key, False)

mouse = Mouse()
keyboard = Keyboard()