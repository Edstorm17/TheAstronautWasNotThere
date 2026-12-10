import pygame
import pygame_gui

import config
import input
import renderer
from core import code_processor
from core.item.items import init_items
from core.games import game1

from ui import paywall
from ui import gui
pygame.init()
pygame.display.set_caption(config.TITLE)

screen = pygame.display.set_mode(config.WINDOW_SIZE)
clock = pygame.time.Clock()
ui_manager = pygame_gui.UIManager(config.WINDOW_SIZE, theme_path="assets/ui_assets/theme.json")
items = init_items()
renderer.init(screen)
gui.init(ui_manager)
timer = 0
running = True

def handle_events(events):
    """la boucle prnicipal baclava !"""
    for event in events:
        if not (gui._active_manager.handle_event(event) or ui_manager.process_events(event)):

            match event.type:
                case pygame.QUIT:
                    global running
                    running = False
                case pygame.MOUSEBUTTONDOWN:
                    input.mouse.button_down(event.pos, event.button, event.touch)
                case pygame.MOUSEBUTTONUP:
                    input.mouse.button_up(event.pos, event.button, event.touch)
                case pygame.MOUSEMOTION:
                    input.mouse.motion(event.pos, event.rel, event.buttons, event.touch)
                case pygame.KEYDOWN:
                    input.keyboard.key_down(event.key, event.mod, event.unicode, event.scancode, items)
                case pygame.KEYUP:
                    input.keyboard.key_up(event.key, event.mod, event.unicode, event.scancode)

while running:
    time_delta = clock.tick(60)/1000

    game1.update_state(10, game1.map, game1.setlevel)

    code_processor.process_next_if_available()
    paywall.update_popup()

    handle_events(pygame.event.get())

    ui_manager.update(time_delta)
    renderer.draw_all(items)
    ui_manager.draw_ui(screen)

    pygame.display.flip()