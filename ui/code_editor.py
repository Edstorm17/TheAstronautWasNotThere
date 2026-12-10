
import pygame
import re

import pygame_gui

import renderer
import ui.gui
from core import code_processor
from math_utils import Vec2
from ui.simple_element import ElementWrapper, Button

focused : classmethod[CodeWindow]= None
from ui.colors import Colors
text = ""
lines = [""]
box_x = 50
box_y = 50
timer = 0
line_height = 85
windows = []

class CodeWindow(ElementWrapper):
    """This code makes codes windows to allow player to code in game. This class work with a Manager set by the ElementWrapper"""
    def __init__(self, manager):
        self.length : dict[int, int] = {0:0, }
        self.space : int = 0
        self.width : int= 170
        self.height : int = 70
        self.text : dict[int, str] = {0: ""}
        self.pos : dict[int, int] = {0:0}
        self.focused : bool = False
        self.line_n : int = 0
        self.l : int = 0
        self.container = pygame_gui.elements.UIPanel(relative_rect=pygame.Rect((300, 100), (self.width, self.height )), manager=manager.manager)
        self.moving : bool = False
        self.error : bool = False
        self.text_box_2 = pygame_gui.elements.UITextBox(
            html_text="",
            relative_rect=pygame.Rect((0, 25), (30, (24 * 1))),
            manager=manager.manager,
            container=self.container)

        self.text_box = pygame_gui.elements.UITextBox(
            html_text="",
            relative_rect=pygame.Rect((30, 25), (300, (360 + 24 * 1))),
            manager=manager.manager,
            container=self.container,
        )
        super().__init__(self.container ,{
            pygame.MOUSEBUTTONDOWN: self.on_click,
            pygame.MOUSEBUTTONUP: self.on_up,
            pygame.KEYDOWN: self.on_key_down,
            pygame.MOUSEMOTION: self.on_motion
        }, manager)
        windows.append(self)
        self.move = Button(relative_rect=pygame.Rect((45, 0), (45, 25)), text="move", object_id="move", manager=manager,container=self.container)
        self.b1 = Button(relative_rect=pygame.Rect((0, 0), (45, 25)), text="Play", object_id="play", manager=manager, container=self.container, click_func=self.run)
        self.b2 = Button(relative_rect=pygame.Rect((90, 0), (45, 25)), text="Stop", object_id="scale", manager=manager, container=self.container,click_func=lambda e: code_processor.stop_process())
        self.b3 = Button(relative_rect=pygame.Rect((135, 0), (28, 25)), text="Del", object_id="Del", manager=manager,container=self.container, click_func=self.kill_window)
        self.killed : bool = False
        manager.moving_elements.append((self.element_internal, Vec2(300 - renderer.scroll_factor.x, 100 - renderer.scroll_factor.y), Vec2(260, 70)))

    def kill_window(self, event):
        self.manager.unregister_events(self)
        self.container.kill()
        self.move.killl()
        self.b1.killl()
        self.b2.killl()
        self.b3.killl()
        self.text_box.kill()
        self.text_box_2.kill()
        del self
        return True

    def errorr(self, error):
        """le gestionnaire d'erreurs"""
        self.error = True
        ll = pygame_gui.elements.UITextBox(
            html_text=f"ERROR <font color=F01313>{str(error)}",
            relative_rect=pygame.Rect((90,90),(len(str(error))*4,30)),
            manager=self.manager.manager,
        )
        bb = Button(relative_rect=pygame.Rect((90,70),(30,20)),text="Del",object_id="kill", manager=self.manager, container=None, click_func=lambda e: self.kill_error(bb, ll))
        self.error = True
        self.text_box.set_dimensions(((300 + self.length[max] * 4), 600))

    def kill_error(self, but: pygame_gui.elements.UIButton, box: pygame_gui.elements.UITextBox):
        """ferme les erreurs"""
        but.killl()
        box.kill()
        self.error = False
        return True

    def run(self, e) -> bool:
        """losqu'une nouvelle fenêtre de code se lance, elle ajoute automatiquement les fonctions
        avec un certain évènement pour les checks a chaque tick """

        text = getattr(self, "text", None)
        tex:str = ""
        for i in range(len(text)):
            tex += text[i] + "\n"

        source = tex.replace("\\n", "\n")

        processor = code_processor.new_processor(self.errorr)
        ls = source.splitlines()

        for raw in ls:
            line = raw.split(";")[0].split("#")[0].strip().lower()
            if not line:
                return True
            tokens = line.replace(",", " ").split()
            op, args = tokens[0], tokens[1:]
            processor.append_line((op, args))

        return True

    def on_motion(self, event) -> bool:
        """handler des mouvements de ui """
        if self.moving:
            entry = next(ele for ele in self.manager.moving_elements if ele[0] == self.element_internal)
            self.manager.moving_elements.remove(entry)
            new_pos: Vec2 = entry[1]+event.rel
            self.manager.moving_elements.append((self.element_internal, new_pos, entry[2]))
            self.element_internal.set_position((new_pos+renderer.scroll_factor).to_tuple())

            return True

        return self.element_internal.rect.collidepoint(pygame.mouse.get_pos())

    def on_up(self, event) -> bool:
        """désactive le mouvement lorsque le click gauche est intérompu"""
        self.moving = False
        return False

    def on_click(self, event) -> bool:
        """c'est la fonction pour décider quels sont les fonctions activées par"""
        global focused
        if not is_mouse_over(self):
            return False
        if self.move.element_internal.rect.collidepoint(pygame.mouse.get_pos()):
            self.moving = True
        if not self.killed:
            self.focused = True
            focused = self
        return False

    def on_key_down(self, event) -> bool:
        """C'est le moyen de mettre le text entré par l'utilisateur dans la text box
        \n il handle
        - les backspace
        - les touches enter
        - toutes les lettres et nombres
        """
        global max
        global focused
        if focused == self and not self.killed:
            if event.key == pygame.K_BACKSPACE:
                if self.text[self.line_n] == "":
                    if self.line_n > 0:
                        self.line_n -= 1

                else:
                    self.text[self.line_n] = self.text[self.line_n][0:self.pos[self.line_n]-1:1] + self.text[self.line_n][self.pos[self.line_n]::1]
                    if self.length[self.line_n] > 0:
                        self.length[self.line_n] -= 1
                    else:
                        if self.line_n > 0:
                            self.line_n -= 1
                    self.pos[self.line_n] -=1


            # la clé enter est pris en compte pour faire une nouvelle ligne
            elif event.key == 13:
                self.line_n += 1
                if self.line_n in self.text:
                    self.pos[self.line_n] = self.length[self.line_n]
                    self.text[self.line_n] = self.text[self.line_n] + self.text[self.line_n-1][self.pos[self.line_n-1]::1]
                    self.text[self.line_n-1] = self.text[self.line_n-1][0:self.pos[self.line_n-1]:]
                    self.length[self.line_n] = len(self.text[self.line_n])
                else:
                    self.text[self.line_n] = self.text[self.line_n - 1][self.pos[self.line_n - 1]::1]
                    self.text[self.line_n - 1] = self.text[self.line_n - 1][0:self.pos[self.line_n - 1]:]
                    self.length[self.line_n] = len(self.text[self.line_n])
                    self.pos[self.line_n] = 0


            else:
                if event.key in [pygame.K_LEFT,pygame.K_RIGHT,pygame.K_UP,pygame.K_DOWN]:
                    match event.key:
                        case pygame.K_LEFT:
                            if self.pos[self.line_n] > 0:
                                self.pos[self.line_n] -= 1
                        case pygame.K_RIGHT:
                            if self.length[self.line_n] > self.pos[self.line_n]:
                                self.pos[self.line_n] += 1
                        case pygame.K_DOWN:
                            self.line_n += 1
                            if self.line_n not in self.length:
                                self.length[self.line_n] = 0
                            if self.line_n in self.text :
                                if len(self.text[self.line_n]) > self.pos[self.line_n-1]:
                                    self.pos[self.line_n] = len(self.text[self.line_n])
                            else:
                                self.pos[self.line_n] = 0
                                self.text[self.line_n] = ""
                        case pygame.K_UP:
                            if self.line_n > 0:
                                self.line_n -= 1
                                if len(self.text[self.line_n]) > self.pos[self.line_n+1]:
                                    self.pos[self.line_n] = len(self.text[self.line_n])
                    pass
                else:
                    if self.text[self.line_n] != "":
                        self.text[self.line_n] = self.text[self.line_n][0:self.pos[self.line_n]:] + event.unicode + self.text[self.line_n][self.pos[self.line_n]::]
                    else:
                        self.text[self.line_n] += event.unicode
                    self.pos[self.line_n] += 1
                    self.length[self.line_n] += 1
                    #print(focused.text)

            max = 0
            for i in range(len(self.length)):
                if self.length[max] < self.length[i]:
                    max = i
            self.container.set_dimensions((self.width + self.length[max]*4 ,self.height + 24 * self.line_n),clamp_to_container=True)
            draw_text()
            return True


def draw_text():
    """transforme le texte string en html """
    from ui.gui import GameGUIManager
    global timer
    max = 0
    #
    #
    if focused is not None and isinstance(focused.manager, GameGUIManager):
        for i in range(len(focused.length)):
            if focused.length[max] < focused.length[i]:
                max = i
        t = focused.text.copy()
        t[focused.line_n] = t[focused.line_n][0:focused.pos[focused.line_n]:] +"|" +t[focused.line_n][focused.pos[focused.line_n]::]
        p : str = ""
        for i in range(len(focused.text)):
            p += t[i] + "\n"
            if t[i] != "":
                l = i
        col = Colors().fetch()
        for mot in col.keys():
                for i in col[mot]:
                    p = re.sub(fr"{i}", fr'<font color="{mot}">\1</font>', p)
                pass
        p = p.replace("\n", "<br>")
        t:str = ""
        for i in range(len(focused.length)):
            t += f"{i}.<br>"
        if focused.error:
            focused.text_box.set_dimensions(((300 + focused.length[max] * 4), (600)))
        else:
            focused.text_box.set_dimensions(((300 + focused.length[max] * 4), (360 + (25 * l))))
        focused.text_box.set_text(p)
        focused.text_box_2.set_dimensions((300,25+25*(l+1)))
        focused.text_box_2.set_text(t)
        focused.container.set_dimensions((focused.width + focused.length[max] * 4,focused.height + (25 * (l))))
    else:
        print("problemo")

def is_mouse_over(element: ElementWrapper):
    """si la souris est sur un élément, fait une fonction"""
    return element.element_internal.rect.collidepoint(pygame.mouse.get_pos())