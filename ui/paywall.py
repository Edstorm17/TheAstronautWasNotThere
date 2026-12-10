import time

import pygame
import pygame_gui
from pygame_gui.elements import UIButton
from pygame_gui.windows import UIMessageWindow

from ui.simple_element import ElementWrapper, Button

active_paywall = False

class PayWallWindow(ElementWrapper):
    """notre main systeme de rémunération qui va nous rapporter des milliards"""
    def __init__(self, manager):
        popup = pygame_gui.windows.UIMessageWindow(
            rect=pygame.Rect(0, 0, 1200, 800),
            manager = manager.manager,
            window_title="Voluntary Contribution",
            html_message="Our game is entirely coded by human intelligence and this is our only way of making a revenue. Please help us by making a voluntary contribution.",
        )
        if popup.dismiss_button is not None:
            popup.dismiss_button.kill()

        btn_one = Button(
            pygame.Rect((15, -45), (120, 35)),
            text="Pay Now",
            object_id="pay_now",
            manager=manager,
            click_func=self.pay_now,
            container=popup,
            anchors={'left': 'left', 'bottom': 'bottom'},
        )

        btn_two = Button(
            pygame.Rect((-135, -45), (120, 35)),
            text="Pay Later",
            object_id="pay_later",
            manager=manager,
            click_func=self.pay_later,
            container=popup,
            anchors={'right': 'right', 'bottom': 'bottom'},
        )

        super().__init__(
            popup,
            {pygame_gui.UI_WINDOW_CLOSE: self.on_window_close,},
            manager
        )
        global active_paywall
        active_paywall = True

    def pay_now(self, e):
        """le meilleur"""
        popup = UIMessageWindow(
            rect=pygame.Rect((250, 200), (300, 200)),
            html_message="<b>Thanks!</b><br>For your contribution. 100$ has been charged to your account from saved cards on this computer.",
            manager=self.manager.manager,
            window_title="Thank You."
        )
        self.element_internal.kill()
        self.on_window_close(None)
        return True

    def pay_later(self, e):
        """si cette fonction s'éxécute tu es une pourriture humaine"""
        self.element_internal.kill()
        self.on_window_close(None)
        return True

    def on_window_close(self, event):
        global active_paywall, last_time
        last_time = time.time()
        active_paywall = False
        self.manager.unregister_events(self)
        del self
        return True

last_time = time.time()

def update_popup():
    global last_time

    if time.time() - last_time > 300 and not active_paywall:
        last_time = time.time()
        from ui import gui
        PayWallWindow(gui._active_manager)
