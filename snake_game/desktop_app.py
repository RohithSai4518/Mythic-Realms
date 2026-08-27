"""
Snake Game - Native Desktop GUI Application
===========================================
High frame-rate Tkinter desktop client for the Snake Game.
"""

import tkinter as tk
from typing import Optional

from snake_game.core.game_engine import GameMode, GameState, SnakeGameEngine


class SnakeDesktopApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("🐍 Retro Snake Deluxe - Desktop Edition")
        self.root.geometry("820x620")
        self.root.configure(bg="#08090f")
        self.root.resizable(False, False)

        self.engine = SnakeGameEngine(grid_width=32, grid_height=22, mode=GameMode.ARCADE, base_speed=8.5)
        self.cell_size = 24

        # Header Frame
        self.header = tk.Frame(self.root, bg="#101420", padx=10, pady=6)
        self.header.pack(fill=tk.X)

        self.score_label = tk.Label(self.header, text="SCORE: 0", font=("Consolas", 13, "bold"), fg="#FFD700", bg="#101420")
        self.score_label.pack(side=tk.LEFT, padx=12)

        self.high_label = tk.Label(self.header, text="HIGH: 0", font=("Consolas", 13, "bold"), fg="#00E5FF", bg="#101420")
        self.high_label.pack(side=tk.LEFT, padx=12)

        self.mode_label = tk.Label(self.header, text="MODE: ARCADE", font=("Consolas", 13, "bold"), fg="#00FF66", bg="#101420")
        self.mode_label.pack(side=tk.RIGHT, padx=12)

        # Canvas
        self.canvas = tk.Canvas(
            self.root,
            width=self.engine.grid.width * self.cell_size,
            height=self.engine.grid.height * self.cell_size,
            bg="#0c0f17",
            highlightthickness=2,
            highlightbackground="#00FF66"
        )
        self.canvas.pack(pady=8)

        # Bottom Controls Frame
        self.footer = tk.Frame(self.root, bg="#08090f")
        self.footer.pack(fill=tk.X, padx=15)

        tk.Label(self.footer, text="Controls: WASD / Arrows | Space: Pause / Restart", font=("Segoe UI", 10), fg="#8590a8", bg="#08090f").pack(side=tk.LEFT)

        self._bind_keys()
        self.last_time = tk.Event()
        self._game_loop()

    def _bind_keys(self):
        self.root.bind("<Up>", lambda e: self.engine.handle_input("UP"))
        self.root.bind("<Down>", lambda e: self.engine.handle_input("DOWN"))
        self.root.bind("<Left>", lambda e: self.engine.handle_input("LEFT"))
        self.root.bind("<Right>", lambda e: self.engine.handle_input("RIGHT"))
        self.root.bind("<w>", lambda e: self.engine.handle_input("UP"))
        self.root.bind("<s>", lambda e: self.engine.handle_input("DOWN"))
        self.root.bind("<a>", lambda e: self.engine.handle_input("LEFT"))
        self.root.bind("<d>", lambda e: self.engine.handle_input("RIGHT"))
        self.root.bind("<space>", lambda e: self._handle_space())

    def _handle_space(self):
        if self.engine.state == GameState.GAME_OVER:
            self.engine.restart()
        else:
            self.engine.toggle_pause()

    def _game_loop(self):
        dt = 0.025 # 40 TPS
        self.engine.update(dt)
        self._render()
        self.root.after(25, self._game_loop)

    def _render(self):
        self.canvas.delete("all")
        cs = self.cell_size

        # Obstacles
        for o in self.engine.obstacle_map.obstacles:
            self.canvas.create_rectangle(o.x * cs, o.y * cs, (o.x + 1) * cs, (o.y + 1) * cs, fill="#455a64", outline="#90a4ae")

        # Food
        for f in self.engine.food_spawner.items:
            x1, y1 = f.point.x * cs + 2, f.point.y * cs + 2
            x2, y2 = (f.point.x + 1) * cs - 2, (f.point.y + 1) * cs - 2
            color = "#FF1744"
            if f.food_type.value == "GOLDEN":
                color = "#FFD700"
            elif f.food_type.value == "FREEZE":
                color = "#00E5FF"
            elif f.food_type.value == "GHOST":
                color = "#D500F9"
            self.canvas.create_oval(x1, y1, x2, y2, fill=color, outline="#FFFFFF")

        # Snake Body
        snake = self.engine.snake
        for i, p in enumerate(snake.body):
            x1, y1 = p.x * cs + 1, p.y * cs + 1
            x2, y2 = (p.x + 1) * cs - 1, (p.y + 1) * cs - 1
            fill_color = "#00FF66" if i == 0 else "#00B050"
            if snake.is_ghost:
                fill_color = "#D500F9"
            elif snake.is_frozen:
                fill_color = "#00E5FF"
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill_color, outline="#003311")

        # Update Header
        self.score_label.config(text=f"SCORE: {self.engine.score}")
        self.high_label.config(text=f"HIGH: {self.engine.score_manager.get_top_score()}")

        # Game Over / Pause Overlay
        if self.engine.state == GameState.GAME_OVER:
            w = self.canvas.winfo_reqwidth()
            h = self.canvas.winfo_reqheight()
            self.canvas.create_rectangle(0, 0, w, h, fill="#000000", stipple="gray50")
            self.canvas.create_text(w // 2, h // 2 - 20, text="GAME OVER", fill="#FF1744", font=("Consolas", 28, "bold"))
            self.canvas.create_text(w // 2, h // 2 + 20, text="Press SPACE to Restart", fill="#00FF66", font=("Consolas", 14))
        elif self.engine.state == GameState.PAUSED:
            w = self.canvas.winfo_reqwidth()
            h = self.canvas.winfo_reqheight()
            self.canvas.create_text(w // 2, h // 2, text="PAUSED (Space to Resume)", fill="#00E5FF", font=("Consolas", 20, "bold"))


def launch_desktop():
    root = tk.Tk()
    app = SnakeDesktopApp(root)
    root.mainloop()


if __name__ == "__main__":
    launch_desktop()
