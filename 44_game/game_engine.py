import json
from collections import deque
from heapq import heappush, heappop
from copy import deepcopy

class GridGameEngine:
    def __init__(self, grid_size=10):
        self.grid_size = grid_size
        self.grid = [[None for _ in range(grid_size)] for _ in range(grid_size)]
        self.players = {}
        self.units = {}
        self.turn = 0
        self.replay_log = []
        self.game_over = False
        
    def add_player(self, player_id, name):
        self.players[player_id] = {"name": name, "units": [], "score": 0}
        self.log_event("player_join", {"player_id": player_id, "name": name})
        
    def spawn_unit(self, unit_id, player_id, x, y):
        if not self._is_valid_pos(x, y) or self.grid[y][x]:
            return False
        self.units[unit_id] = {"player": player_id, "x": x, "y": y, "hp": 100}
        self.grid[y][x] = unit_id
        self.players[player_id]["units"].append(unit_id)
        self.log_event("spawn", {"unit_id": unit_id, "player_id": player_id, "x": x, "y": y})
        return True
        
    def move_unit(self, unit_id, target_x, target_y):
        if unit_id not in self.units or not self._is_valid_pos(target_x, target_y):
            return False
        unit = self.units[unit_id]
        if self.grid[target_y][target_x]:
            return False
        self.grid[unit["y"]][unit["x"]] = None
        unit["x"], unit["y"] = target_x, target_y
        self.grid[target_y][target_x] = unit_id
        self.log_event("move", {"unit_id": unit_id, "x": target_x, "y": target_y})
        return True
        
    def attack_unit(self, attacker_id, target_id):
        if attacker_id not in self.units or target_id not in self.units:
            return False
        attacker = self.units[attacker_id]
        target = self.units[target_id]
        if abs(attacker["x"] - target["x"]) + abs(attacker["y"] - target["y"]) > 1:
            return False
        target["hp"] -= 30
        self.log_event("attack", {"attacker": attacker_id, "target": target_id, "damage": 30})
        if target["hp"] <= 0:
            self._remove_unit(target_id)
            self.players[attacker["player"]]["score"] += 10
        return True
        
    def _remove_unit(self, unit_id):
        unit = self.units[unit_id]
        self.grid[unit["y"]][unit["x"]] = None
        player_id = unit["player"]
        self.players[player_id]["units"].remove(unit_id)
        del self.units[unit_id]
        self.log_event("destroy", {"unit_id": unit_id})
        
    def pathfind_astar(self, start_x, start_y, goal_x, goal_y):
        if not self._is_valid_pos(goal_x, goal_y) or self.grid[goal_y][goal_x]:
            return []
        heap = [(0, start_x, start_y, [])]
        visited = set()
        while heap:
            _, x, y, path = heappop(heap)
            if (x, y) in visited:
                continue
            visited.add((x, y))
            new_path = path + [(x, y)]
            if x == goal_x and y == goal_y:
                return new_path
            for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
                nx, ny = x + dx, y + dy
                if self._is_valid_pos(nx, ny) and (nx, ny) not in visited:
                    if self.grid[ny][nx] is None or (nx == goal_x and ny == goal_y):
                        cost = len(new_path) + abs(nx - goal_x) + abs(ny - goal_y)
                        heappush(heap, (cost, nx, ny, new_path))
        return []
        
    def ai_move_unit(self, unit_id, goal_x, goal_y):
        if unit_id not in self.units:
            return False
        unit = self.units[unit_id]
        path = self.pathfind_astar(unit["x"], unit["y"], goal_x, goal_y)
        if len(path) > 1:
            next_pos = path[1]
            return self.move_unit(unit_id, next_pos[0], next_pos[1])
        return False
        
    def _is_valid_pos(self, x, y):
        return 0 <= x < self.grid_size and 0 <= y < self.grid_size
        
    def log_event(self, event_type, data):
        self.replay_log.append({"turn": self.turn, "type": event_type, "data": data})
        
    def next_turn(self):
        self.turn += 1
        self.log_event("turn", {"turn": self.turn})
        
    def check_victory(self):
        active_players = [p for p in self.players if self.players[p]["units"]]
        if len(active_players) <= 1:
            self.game_over = True
            winner = active_players[0] if active_players else None
            self.log_event("game_over", {"winner": winner})
            return winner
        return None
        
    def save_replay(self, filename="replay.json"):
        with open(filename, "w") as f:
            json.dump(self.replay_log, f, indent=2)
            
    def load_replay(self, filename="replay.json"):
        with open(filename, "r") as f:
            return json.load(f)
            
    def display_grid(self):
        print(f"\n=== Turn {self.turn} ===")
        for y in range(self.grid_size):
            row = ""
            for x in range(self.grid_size):
                cell = self.grid[y][x]
                if cell:
                    unit = self.units[cell]
                    row += f"P{unit['player']}"
                else:
                    row += " . "
            print(row)
        print("\nPlayers:")
        for pid, pdata in self.players.items():
            print(f"  Player {pid}: {pdata['name']} | Units: {len(pdata['units'])} | Score: {pdata['score']}")

# Demo Game
def run_demo():
    print("🎮 Multiplayer Grid Strategy Game Engine\n")
    
    engine = GridGameEngine(grid_size=8)
    
    # Initialize players
    engine.add_player(1, "Alice")
    engine.add_player(2, "Bob")
    
    # Spawn units
    engine.spawn_unit("u1", 1, 1, 1)
    engine.spawn_unit("u2", 1, 2, 1)
    engine.spawn_unit("u3", 2, 6, 6)
    engine.spawn_unit("u4", 2, 5, 6)
    
    engine.display_grid()
    
    # Turn 1: Player movements
    engine.next_turn()
    engine.move_unit("u1", 2, 2)
    engine.move_unit("u3", 5, 5)
    engine.display_grid()
    
    # Turn 2: AI pathfinding
    engine.next_turn()
    print("\n🤖 AI Pathfinding: u2 moving toward (4, 4)")
    path = engine.pathfind_astar(2, 1, 4, 4)
    print(f"Path calculated: {path}")
    engine.ai_move_unit("u2", 4, 4)
    engine.move_unit("u4", 4, 5)
    engine.display_grid()
    
    # Turn 3: More movements
    engine.next_turn()
    engine.ai_move_unit("u2", 4, 4)
    engine.move_unit("u1", 3, 3)
    engine.move_unit("u3", 4, 4)
    engine.display_grid()
    
    # Turn 4: Combat
    engine.next_turn()
    print("\n⚔️ Combat: u1 attacks u3")
    engine.move_unit("u1", 3, 4)
    engine.attack_unit("u1", "u3")
    engine.display_grid()
    
    # Turn 5: More combat
    engine.next_turn()
    engine.attack_unit("u1", "u3")
    engine.attack_unit("u1", "u3")
    engine.attack_unit("u1", "u3")
    engine.display_grid()
    
    # Check victory
    winner = engine.check_victory()
    if winner:
        print(f"\n🏆 Game Over! Winner: Player {winner}")
    
    # Save replay
    engine.save_replay("game_replay.json")
    print("\n💾 Replay saved to 'game_replay.json'")
    
    # Show replay summary
    print(f"\n📼 Replay Summary: {len(engine.replay_log)} events recorded")
    print("Sample events:")
    for event in engine.replay_log[:5]:
        print(f"  Turn {event['turn']}: {event['type']} - {event['data']}")

if __name__ == "__main__":
    run_demo()
