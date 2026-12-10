from typing import Callable

import pygame_gui
from pygame import Event

class ElementWrapper:
    """permet de regrouper sous le même master otus les """
    def __init__(self, element_internal, event_funcs: dict[int, Callable[[Event], bool]], manager):
        self.element_internal = element_internal
        self.event_funcs = event_funcs
        self.manager = manager
        manager.register_events(self)

class Button(ElementWrapper):
    """gère la création de boutons """
    def __init__(self, relative_rect, text, object_id, manager, click_func: Callable[..., bool] = lambda e: False, container=None, **kwargs):
        self.id = object_id
        self.button = pygame_gui.elements.UIButton(relative_rect=relative_rect, text=text, object_id=object_id, manager=manager.manager, container=container, **kwargs)
        self.button.show()
        # if click_func is not None:
        super().__init__(self.button, {pygame_gui.UI_BUTTON_PRESSED: click_func}, manager)

    def killl(self):
        """tu la code window désiré"""
        self.manager.unregister_events(self)
        self.button.kill()
        del self