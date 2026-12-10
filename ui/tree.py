import pygame
import pygame_gui
import ui.gui
import config
from ui.code_editor import ElementWrapper, Button
from core.item import items


class TreeWindow(ElementWrapper):
    """ouvre la barre d'amélioration"""
    def __init__(self, manager):
        ele = pygame_gui.elements.UIWindow(rect=pygame.Rect(0, 0, 800, 600), manager=manager.manager, window_display_title="Upgrades", always_on_top=True, draggable=False)

        self.clicked_on = False
        super().__init__(ele, {
            pygame_gui.UI_WINDOW_CLOSE: self.on_window_close,
            pygame.MOUSEMOTION: lambda e: ele.rect.collidepoint(pygame.mouse.get_pos()) | self.clicked_on,
            pygame.MOUSEBUTTONDOWN: self.on_click,
            pygame.MOUSEBUTTONUP: self.on_up
        }, manager)

        Button(relative_rect=pygame.Rect((100, 100), (200, 75)), text=f"Rock yield: {' '.join([str(v) for v in get_price('#yield_upgd')])}", object_id="#yield_upgd", manager=manager, click_func=self.on_upgrade, container=ele)

    def on_upgrade(self, event):
        upg_id = event.ui_element.object_ids[-1]
        price = get_price(upg_id)

        if items.items[price[1]].get_amount() < price[0]:
            return True

        items.items[price[1]].add(-price[0])
        config.upgrade_level[upg_id] = config.upgrade_level.get(upg_id, 0) + 1
        event.ui_element.set_text(event.ui_element.text.split(": ")[0] + f": {' '.join([str(v) for v in get_price('#yield_upgd')])}")
        return True

    def on_click(self, event):
        self.clicked_on = True
        return False

    def on_up(self, event):
        self.clicked_on = False
        return False

    def on_window_close(self, event) -> bool:
        ui.gui.reset_manager()
        return True

def get_price(upgrade: str):
    return config.upgrade_prices[upgrade][0]*2**config.upgrade_level.get(upgrade, 0), config.upgrade_prices[upgrade][1]