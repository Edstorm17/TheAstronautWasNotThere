import random
import time
import renderer
from core.games.map import Map
from config import map_size
from core.entity.entities import Argon, SHIP, Gold, Bomb, ItemEntity
from math_utils import Vec2
from core.item import items
from core import code_processor

map = Map(Vec2(10, 10))
setlevel = None
completed_level = 0

ITEM_MOVE_INTERVAL = 1.0
DIRECTIONS = (Vec2(0, 1), Vec2(0, -1), Vec2(-1, 0), Vec2(1, 0))
_last_item_move = 0.0

GOLD_RUSH_TIME = 30.0
_rush_start = None


MINEFIELD = [
    "B.G.....B.",
    "...B...B..",
    ".BA....GB.",
    "....B.....",
    "B.B..B...B",
    "...B......",
    "B..G...AB.",
    ".BB..B...B",
    "......B...",
    "...AB....B",
]

GOLD_RUSH = [
    "........G.",
    "......G...",
    "....G.....",
    "..G.......",
    "G.........",
    "........G.",
    "......G...",
    "....G.....",
    "..G.......",
    "..........",
]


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


def count_items(map):
    #nbrs de trucs a harvst
    return sum(isinstance(cell, ItemEntity) for cell in map)


def clear_map(map):
    for row in map.grid:
        for i, cell in enumerate(row):
            if cell is not None:
                row[i] = None
                cell.delete()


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


def load_layout(layout, map):

    classes = {"A": Argon, "G": Gold, "B": Bomb}
    for y, line in enumerate(reversed(layout)):   # y = 0 is the bottom row
        for x, symbol in enumerate(line):
            if symbol in classes:
                map.grid[y][x] = classes[symbol](Vec2(x, y))
    SHIP.set_pos(Vec2(0, 0))


def new_level4(world_size, map):
   #minefeild
    print("level 4 loaded")
    load_layout(MINEFIELD, map)
    renderer.show_message("Harvest everything. Avoid the bombs!")


def new_level5(world_size, map):
    #speedrun harvest
    global _rush_start
    _rush_start = None
    print("level 5 loaded")
    load_layout(GOLD_RUSH, map)
    renderer.show_message(f"Get all the gold in {GOLD_RUSH_TIME:.0f} seconds!")


LEVELS = {1: new_level, 2: new_level2, 3: new_level3, 4: new_level4, 5: new_level5}


def is_unlocked(level):
    return level <= completed_level + 1


def load_level(level):
    global setlevel
    clear_map(map)
    LEVELS[level](map_size, map)
    setlevel = level
    renderer.game_won = False


def finish_level():
    global setlevel, completed_level
    level = setlevel
    completed_level = max(completed_level, level)
    setlevel = None
    clear_map(map)

    if level == max(LEVELS):
        renderer.win()
    else:
        renderer.show_message(f"Level {level} finished! Next: level {level + 1}")


def fail_level(reason):
    #reset

    code_processor.stop_process()
    load_level(setlevel)
    renderer.show_message(f"{reason} Level {setlevel} restarted.")


def update_state(world_size, map, setlevel):
    global _last_item_move, _rush_start

    if setlevel is None:
        renderer.status_text = "" if renderer.game_won else f"Levels finished: {completed_level}/{len(LEVELS)}"
        return

    items_left = count_items(map)
    renderer.status_text = f"Level {setlevel}   Items left: {items_left}"

    if items_left == 0:
        finish_level()
        return

    now = time.time()
    ship_x, ship_y = SHIP.get_pos().to_int()

    match setlevel:
        case 3:
            if now - _last_item_move >= ITEM_MOVE_INTERVAL:
                _last_item_move = now
                move_random_item(map)
        case 4:
            if isinstance(map.grid[ship_y][ship_x], Bomb):
                fail_level("Boom!")
        case 5:
            if _rush_start is None and (ship_x, ship_y) != (0, 0):
                _rush_start = now
            time_left = GOLD_RUSH_TIME if _rush_start is None else GOLD_RUSH_TIME - (now - _rush_start)
            renderer.status_text += f"   Time: {max(time_left, 0):.1f}"
            if time_left <= 0:
                fail_level("Time's up!")


def harvest(map):
    player_pos = SHIP.get_pos().to_int()
    item = map.grid[player_pos.y][player_pos.x]
    if isinstance(item, ItemEntity):   # bombs can't be harvested
        iteme = f"{item}"
        map.grid[player_pos.y][player_pos.x] = None
        match iteme:
            case "<Argon Sprite(in 0 groups)>":
                items.argon.increment()
            case "<Gold Sprite(in 0 groups)>":
                items.gold.increment()
        item.delete()
        return True
    else:
        return False