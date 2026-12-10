import pygame
import pygame_gui.elements
from ui.simple_element import ElementWrapper, Button
from math_utils import Vec2

class GUIManager:
    """Le gestionnaire de toutes les fênetres/Boutons et Ui elements pour gérer:
    - les évènements enregistrés
    - la mise à mort de la fenêtre"""
    def __init__(self, ui_manager):
        self.manager = ui_manager
        self.registered_events: dict[int, list[ElementWrapper]] = {}

    def initialize(self):
        """Édouard classique sa sert absolument à rien """
        pass

    def register_events(self, element: ElementWrapper):
        for k in {k: v for k, v in element.event_funcs.items() if v}.keys():
            self.register_event(k, element)

    def register_event(self, event_id, element: ElementWrapper):
        if self.registered_events.get(event_id) is None:
            self.registered_events[event_id] = [element]
        else:
            self.registered_events[event_id].append(element)

    def handle_event(self, event) -> bool:
        ret = False
        if event.type in self.registered_events:
            for ele in self.registered_events[event.type]:
                if hasattr(event, 'ui_element'):
                    if not event.ui_element.alive():
                        continue
                    if event.ui_element == ele.element_internal:
                        if ele.event_funcs[event.type](event):
                            ret = True
                else:
                    if ele.event_funcs[event.type](event):
                        ret = True
        return ret

    def killl(self):
        self.killed = True
        self.registered_events = {}
        self.container.kill()
        self.move.killl()
        self.b1.killl()
        self.b2.killl()
        self.b3.killl()
        self.text_box.kill()
        self.text_box_2.kill()


class GameGUIManager(GUIManager):
    def __init__(self, ui_manager):
        super().__init__(ui_manager)
        self.moving_elements: list[tuple[pygame_gui.core.ui_element.UIElement, Vec2, Vec2]] = []

        def on_add_button_pressed(event) -> bool:
            from ui.code_editor import CodeWindow
            CodeWindow(self)
            return True

        def on_tree_button_pressed(event) -> bool:
            global _active_manager
            _active_manager = tree_gui_manager
            _active_manager.initialize()
            return True

        def on_docs_button_pressed(event):
            from ui.docs import DocsWindow
            DocsWindow(self)
            return True

        Button(relative_rect=pygame.Rect((0, 0), (50, 50)), text="", object_id="#add_button", manager=self, click_func=on_add_button_pressed)
        Button(relative_rect=pygame.Rect((60, 0), (50, 50)), text="Tree", object_id="#tree", manager=self, click_func=on_tree_button_pressed)
        Button(relative_rect=pygame.Rect((120, 0), (50, 50)), text="Docs", object_id="#docs", manager=self, click_func=on_docs_button_pressed)

    def update_moving_elements(self, scroll_factor: Vec2):
        for e, p, s in self.moving_elements:
            new_p = (p + scroll_factor)
            e.set_position(new_p.to_tuple())
            # if scale:
            #     e.set_dimensions(tuple(s * scale))
            #     for child in e.get_container().elements:
            #         child.set_dimensions(tuple(s * scale), clamp_to_container=False)

    def is_mouse_over_element(self):
        mouse_pos = pygame.mouse.get_pos()
        for e, _, _ in self.moving_elements:
            if e.rect.collidepoint(mouse_pos):
                return True
        return False

class TreeGUIManager(GUIManager):
    def __init__(self, manager):
        super().__init__(manager)

    def initialize(self):
        from ui.tree import TreeWindow
        TreeWindow(self)

_active_manager: GUIManager | None = None
game_gui_manager: GameGUIManager | None = None
tree_gui_manager: TreeGUIManager  | None = None

def init(ui_manager):
    global game_gui_manager, _active_manager, tree_gui_manager
    game_gui_manager = GameGUIManager(ui_manager)
    tree_gui_manager = TreeGUIManager(ui_manager)

    _active_manager = game_gui_manager

def current_manager():
    global _active_manager
    return _active_manager

def reset_manager():
    global _active_manager, game_gui_manager
    _active_manager = game_gui_manager

def update_moving_elements(scroll):
    if isinstance(_active_manager, GameGUIManager):
        _active_manager.update_moving_elements(scroll)

def is_game_manager():
    global _active_manager
    return isinstance(_active_manager, GameGUIManager)

def is_mouse_over_element():
    if is_game_manager():
        mouse_pos = pygame.mouse.get_pos()
        for e, _, _ in _active_manager.moving_elements:
            if e.rect.collidepoint(mouse_pos):
                return True
    return False