import random
import time
import renderer
from core.games.map import Map
from config import map_size
from core.entity.entities import Argon, SHIP, Entity, Gold
from core.math_utils import Vec2
from core.item import items


map = Map(Vec2(10, 10))
setlevel = None
ITEM_MOVE_INTERVAL = 1.0
DIRECTIONS = (Vec2(0, 1), Vec2(0, -1), Vec2(-1, 0), Vec2(1, 0))
_last_item_move = 0.0


def move_random_item(map):
    occupied = [(x, y) for y, row in enumerate(map.grid) for x, cell in enumerate(row) if cell is not None]
    random.shuffle(occupied)

    for x, y in occupied:
        directions = list(DIRECTIONS)
        random.shuffle(directions)
        for d in directions:
            nx, ny = x + d.x, y + d.y
            inside = 0 <= nx < map.world_size.x and 0 <= ny < map.world_size.y
            if inside and map.grid[ny][nx] is None:
                item = map.grid[y][x]
                map.grid[y][x] = None
                map.grid[ny][nx] = item
                item.set_pos(Vec2(nx, ny))
                return True
    return False
def have_item(map):
    for x in range(map_size):
        for y in range(map_size):
            if map.grid[x][y] != None:
                return True
def new_level(world_size, map):
    world_size = Vec2(world_size, world_size)
    print("level 1 loaded")
    all_argons = []
    for i in range(world_size.y):
        for j in range(world_size.x):
            if random.randint(0, 1):
                map.grid[i][j] = Argon(Vec2(j, i))
                all_argons.append(map.grid[i][j])

def new_level2(world_size, map):

    global chosen_class

    world_sizes = [world_size, world_size]
    print("level 2 loaded")

    for i in range(0, world_sizes[0]):
        for j in range(0, world_sizes[1]):
            if random.randint(0,1) == 0:

                chosen_class = random.choice([Gold, Argon])
                map.grid[i][j] = chosen_class(Vec2(j,i))









def new_level3(world_size, map):
    world_size = [world_size, world_size]
    print("level 3 loaded")
    for i in range(world_size[0]):
        for j in range(world_size[1]):
            if random.randint(0,1) == 1:
                if random.randint(0,1)==1:
                    chosen_class = random.choice([Gold, Argon])
                    map.grid[i][j] = chosen_class(Vec2(j, i))
    return map


def update_state(world_size, map, setlevel):

    global _last_item_move

    if setlevel == 0 or None:
        pass
    def have_item(map):
        for x in range(map_size):
            for y in range(map_size):
                if map.grid[x][y] != None:
                      return True
        else:
            False

    match setlevel:
        case 1:
            if have_item(map) == False:
                img = "/assets/world_assets/bomb.png"
                renderer.win(img)
        case 2:
            if have_item(map) == False:
                img = "/assets/world_assets/bomb.png"
                renderer.win(img)
        case 3:
            now = time.time()
            if now - _last_item_move >= ITEM_MOVE_INTERVAL:
                _last_item_move = now
                move_random_item(map)

            if have_item(map) == False:
                img = "/assets/world_assets/bomb.png"
                renderer.win(img)






def harvest(map):
        player_pos = SHIP.get_pos().to_int()
        if map.grid[player_pos.y][player_pos.x]:
            item = map.grid[player_pos.y][player_pos.x]
            iteme = f"{item}"
            map.grid[player_pos.y][player_pos.x] = None
            match iteme:
                case "<Argon Sprite(in 0 groups)>":
                    items.argon.increment()
                case "<Gold Sprite(in 0 groups)>":
                    items.gold.increment()
            item.delete()
            for entity in map:
                if isinstance(entity, Entity):
                    return True
                else:
                    ...
            return True
        else:
            return False






