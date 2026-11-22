import random
from collections import deque

GRID_SIZE = 5
START_HP = 100
MAX_HP = 100
MONSTER_DAMAGE = 20
TRAP_DAMAGE = 10
MEDKIT_HEAL = 30
NUM_MONSTERS = 3
NUM_TRAPS = 2
NUM_MEDKITS = 2
NUM_EMPTY_CHESTS = 1
INVENTORY_SIZE = 3

ITEM_NAMES = {
    'key': 'ключ',
    'sword': 'меч',
    'medkit': 'аптечка',
}


class Room:
    def __init__(self):
        self.rtype = 'empty'
        self.content = None
        self.visited = False
        self.cleared = False
        self.dropped_items = []   # предметы, лежащие на полу


class Game:
    def __init__(self):
        self.hp = START_HP
        self.inventory = []
        self.player_pos = (0, 0)
        self.won = False
        self.dead = False
        self.setup_maze()

    def has_sword(self):
        return 'sword' in self.inventory

    def has_key(self):
        return 'key' in self.inventory

    # ---------- генерация ----------
    def neighbors(self, pos):
        r, c = pos
        out = []
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < GRID_SIZE and 0 <= nc < GRID_SIZE:
                out.append((nr, nc))
        return out

    def reachable_without_monsters(self, start):
        visited = {start}
        queue = deque([start])
        while queue:
            pos = queue.popleft()
            for nb in self.neighbors(pos):
                if nb not in visited and self.grid[nb[0]][nb[1]].rtype != 'monster':
                    visited.add(nb)
                    queue.append(nb)
        return visited

    def setup_maze(self):
        for _ in range(200):
            self.grid = [[Room() for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
            start = (0, 0)
            self.grid[0][0].rtype = 'start'

            all_pos = [(r, c) for r in range(GRID_SIZE) for c in range(GRID_SIZE)
                       if (r, c) != start]
            random.shuffle(all_pos)

            # портал
            pr, pc = all_pos.pop()
            self.grid[pr][pc].rtype = 'portal'

            # гарантированный сундук с ключом
            kr, kc = all_pos.pop()
            self.grid[kr][kc].rtype = 'chest'
            self.grid[kr][kc].content = 'key'

            # монстры
            for _ in range(NUM_MONSTERS):
                mr, mc = all_pos.pop()
                self.grid[mr][mc].rtype = 'monster'

            # меч — в зоне, достижимой без боя
            reach = self.reachable_without_monsters(start)
            candidates = [p for p in reach if self.grid[p[0]][p[1]].rtype == 'empty']
            if not candidates:
                continue  # монстры перекрыли старт — регенерируем

            sr, sc = random.choice(candidates)
            self.grid[sr][sc].rtype = 'chest'
            self.grid[sr][sc].content = 'sword'
            all_pos.remove((sr, sc))

            # ловушки
            for _ in range(NUM_TRAPS):
                tr, tc = all_pos.pop()
                self.grid[tr][tc].rtype = 'trap'

            # аптечки
            for _ in range(NUM_MEDKITS):
                mr, mc = all_pos.pop()
                self.grid[mr][mc].rtype = 'chest'
                self.grid[mr][mc].content = 'medkit'

            # пустой сундук
            for _ in range(NUM_EMPTY_CHESTS):
                mr, mc = all_pos.pop()
                self.grid[mr][mc].rtype = 'chest'
                self.grid[mr][mc].content = 'empty'

            return
        raise RuntimeError("Не удалось сгенерировать лабиринт")

    # ---------- инвентарь ----------
    def auto_sort_inventory(self):
        self.inventory.sort()

    def format_inventory(self):
        slots = self.inventory + ['—'] * (INVENTORY_SIZE - len(self.inventory))
        return '[' + ', '.join(slots) + ']'

    def try_pickup(self, item):
        """Пытается подобрать предмет (с предложением замены при переполнении).
        Возвращает True, если предмет в итоге оказался в инвентаре."""
        name = ITEM_NAMES.get(item, item)
        if len(self.inventory) < INVENTORY_SIZE:
            self.inventory.append(item)
            self.auto_sort_inventory()
            print(f"Подобрано: {name}")
            return True

        print(f"Инвентарь полон {self.format_inventory()}. Новый предмет: {name}")
        for i, it in enumerate(self.inventory, 1):
            print(f"  {i}. заменить {ITEM_NAMES.get(it, it)}")
        print("  0. не брать")
        while True:
            choice = input("Выбор: ").strip()
            if choice == '0':
                return False
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(self.inventory):
                    old = self.inventory[idx]
                    self.inventory[idx] = item
                    self.auto_sort_inventory()
                    r, c = self.player_pos
                    self.grid[r][c].dropped_items.append(old)
                    old_name = ITEM_NAMES.get(old, old)
                    print(f"Вы заменили {old_name} на {name}. "
                          f"{old_name.capitalize()} остался(ась) здесь на полу.")
                    return True
            except ValueError:
                pass
            print("Неверный выбор. Введите номер слота или 0.")

    def use_medkit(self):
        if 'medkit' not in self.inventory:
            print("У вас нет аптечки.")
            return
        if self.hp >= MAX_HP:
            print("Здоровье уже полное.")
            return
        self.inventory.remove('medkit')
        self.auto_sort_inventory()
        self.hp = min(MAX_HP, self.hp + MEDKIT_HEAL)
        print(f"Вы использовали аптечку. HP: {self.hp}/{MAX_HP}")

    # ---------- отображение ----------
    def show_map(self):
        print("Карта (? — неизвестно, @ — вы, $ — лежат предметы):")
        for r in range(GRID_SIZE):
            line = ''
            for c in range(GRID_SIZE):
                room = self.grid[r][c]
                if (r, c) == self.player_pos:
                    line += '@ '
                elif not room.visited:
                    line += '? '
                elif room.dropped_items:
                    line += '$ '
                else:
                    sym = {
                        'start': 'S',
                        'empty': '.',
                        'chest': 'C',
                        'monster': 'M' if not room.cleared else 'm',
                        'trap': 'T' if not room.cleared else 't',
                        'portal': 'P',
                    }.get(room.rtype, '?')
                    line += sym + ' '
            print(line)

    def show_status(self):
        print("\n" + "=" * 42)
        print(f"HP: {self.hp}/{MAX_HP}")
        print(f"Инвентарь ({len(self.inventory)}/{INVENTORY_SIZE}): "
              f"{self.format_inventory()}")
        self.show_map()
        r, c = self.player_pos
        room = self.grid[r][c]
        names = {
            'start': 'стартовая комната',
            'empty': 'пустая комната',
            'chest': 'комната с сундуком' + (' (открыт)' if room.cleared else ''),
            'monster': 'комната с монстром' if not room.cleared else 'побеждённый монстр',
            'trap': 'комната с ловушкой' if not room.cleared else 'обезвреженная ловушка',
            'portal': 'комната с порталом',
        }
        print(f"Вы в ({r},{c}) — {names.get(room.rtype, room.rtype)}")
        if room.dropped_items:
            floor = ', '.join(ITEM_NAMES.get(it, it) for it in room.dropped_items)
            print(f"На полу: {floor}")
        print("=" * 42)

    # ---------- события комнат ----------
    def handle_dropped_items(self):
        """Предлагает подобрать предметы с пола. Новые выброшенные во время
        замены предметы в этом проходе повторно не предлагаются."""
        r, c = self.player_pos
        room = self.grid[r][c]
        if not room.dropped_items:
            return
        items = list(room.dropped_items)
        room.dropped_items = []
        for item in items:
            name = ITEM_NAMES.get(item, item)
            print(f"\nНа полу лежит: {name}")
            if not self.try_pickup(item):
                print(f"Вы оставили {name} на полу.")
                room.dropped_items.append(item)

    def open_chest(self, room):
        room.cleared = True
        content = room.content
        room.content = None
        if content == 'empty':
            print("Сундук пуст.")
            return
        name = ITEM_NAMES.get(content, content)
        print(f"В сундуке {name}!")
        if not self.try_pickup(content):
            print(f"{name.capitalize()} остался(ась) здесь на полу.")
            room.dropped_items.append(content)

    def handle_room(self, prev_pos):
        r, c = self.player_pos
        room = self.grid[r][c]

        # Сначала — подбор с пола
        self.handle_dropped_items()

        # Затем — событие комнаты
        if room.rtype == 'monster' and not room.cleared:
            if self.has_sword():
                print("Вы автоматически применили меч и убили монстра!")
                room.cleared = True
            else:
                print(f"Монстр атакует! Вы теряете {MONSTER_DAMAGE} HP и отступаете.")
                self.hp -= MONSTER_DAMAGE
                self.player_pos = prev_pos
                if self.hp <= 0:
                    self.dead = True
        elif room.rtype == 'trap' and not room.cleared:
            print(f"Вы попали в ловушку! Потеряно {TRAP_DAMAGE} HP. Ловушка обезврежена.")
            self.hp -= TRAP_DAMAGE
            room.cleared = True
            if self.hp <= 0:
                self.dead = True
        elif room.rtype == 'chest' and not room.cleared:
            self.open_chest(room)
        elif room.rtype == 'portal':
            if self.has_key():
                self.won = True
            else:
                print("Портал закрыт — нужен ключ.")
        elif room.rtype == 'start':
            print("Вы в стартовой комнате.")

        room.visited = True

    # ---------- игровой цикл ----------
    def play(self):
        print("=" * 50)
        print("ЛАБИРИНТ")
        print("=" * 50)
        print("Найдите ключ, примените его на портал и победите.")
        print(f"Инвентарь ограничен: {INVENTORY_SIZE} слота.")
        print("w/a/s/d — движение, h — аптечка, g — подобрать,")
        print("i — инвентарь, q — выход.\n")

        while True:
            self.show_status()

            if self.dead:
                print("\nВы погибли. Игра окончена.")
                break
            if self.won:
                print("\nПоздравляем! Вы открыли портал и победили!")
                break

            cmd = input("Ход: ").strip().lower()

            if cmd == 'q':
                print("Выход.")
                break
            if cmd == 'i':
                print(f"Инвентарь ({len(self.inventory)}/{INVENTORY_SIZE}): "
                      f"{self.format_inventory()}")
                continue
            if cmd == 'h':
                self.use_medkit()
                continue
            if cmd == 'g':
                self.handle_dropped_items()
                continue

            direction = {'w': (-1, 0), 's': (1, 0), 'a': (0, -1), 'd': (0, 1)}
            if cmd not in direction:
                print("Неизвестная команда.")
                continue

            dr, dc = direction[cmd]
            nr, nc = self.player_pos[0] + dr, self.player_pos[1] + dc
            if not (0 <= nr < GRID_SIZE and 0 <= nc < GRID_SIZE):
                print("Там стена.")
                continue

            prev_pos = self.player_pos
            self.player_pos = (nr, nc)
            self.handle_room(prev_pos)


if __name__ == '__main__':
    game = Game()
    game.play()
