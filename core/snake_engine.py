# core/snake_engine.py
import random


class SnakeEngine:
    def __init__(self, grid_size=15, max_food=3):
        self.grid_size = grid_size
        self.max_food = max_food  # NEW: Controls how many blocks are on screen
        self.reset_game()

    def reset_game(self):
        mid = self.grid_size // 2
        self.snake = [(mid, mid), (mid, mid - 1), (mid, mid - 2)]

        self.direction = (0, 1)
        self.next_direction = (0, 1)

        self.score = 0
        self.game_over = False

        # NEW: Initialize an empty list and fill it with food!
        self.food_list = []
        self._replenish_food()

    def _spawn_single_food(self):
        # Keep picking random spots until we find one that is completely empty
        while True:
            food_pos = (random.randint(0, self.grid_size - 1), random.randint(0, self.grid_size - 1))
            if food_pos not in self.snake and food_pos not in self.food_list:
                return food_pos

    def _replenish_food(self):
        # Add new food blocks until we reach the max amount
        while len(self.food_list) < self.max_food:
            self.food_list.append(self._spawn_single_food())

    def change_direction(self, dir_tuple):
        if (dir_tuple[0] * -1, dir_tuple[1] * -1) != self.direction:
            self.next_direction = dir_tuple

    def move(self):
        if self.game_over:
            return

        self.direction = self.next_direction
        head_r, head_c = self.snake[0]
        dr, dc = self.direction
        new_head = (head_r + dr, head_c + dc)

        # Check Wall Collisions
        if (new_head[0] < 0 or new_head[0] >= self.grid_size or
                new_head[1] < 0 or new_head[1] >= self.grid_size):
            self.game_over = True
            return

        # Check Self Collisions
        if new_head in self.snake:
            self.game_over = True
            return

        # Move the head forward
        self.snake.insert(0, new_head)

        # NEW: Check if the head hit ANY of the food blocks in the list
        if new_head in self.food_list:
            self.score += 10
            self.food_list.remove(new_head)  # Remove the specific block eaten
            self._replenish_food()  # Spawn a new one to replace it
            # (We skip popping the tail here, so the snake grows!)
        else:
            self.snake.pop()