from pathlib import Path

import pygame
import pygame_gui
import utils

from ui.simple_element import ElementWrapper

class DocsWindow(ElementWrapper):
    """ouvre la documentation"""
    def __init__(self, manager):
        doc_text = utils.read_file(Path("assets/ui_assets/docs.html"))

        window = pygame_gui.windows.UIMessageWindow(
            rect=pygame.Rect(0, 0, 800, 600),
            html_message=doc_text,
            manager=manager.manager,
            window_title="Docs"
        )

        self.clicked_on = False

        super().__init__(
            window,
            {
                pygame_gui.UI_WINDOW_CLOSE: self.on_window_close,
                pygame.MOUSEMOTION: lambda e: window.rect.collidepoint(pygame.mouse.get_pos()) & self.clicked_on,
                pygame.MOUSEBUTTONDOWN: self.on_click,
                pygame.MOUSEBUTTONUP: self.on_up
            },
            manager
        )

    def on_window_close(self, event):
        self.manager.unregister_events(self)
        del self
        return False

    def on_click(self, event):
        if event.button <= 3:
            self.clicked_on = True
            return False
        else:
            return True

    def on_up(self, event):
        if event.button <= 3:
            self.clicked_on = False
            return False
        else:
            return True