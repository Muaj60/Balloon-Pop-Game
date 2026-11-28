"""
Balloon Pop Game
Computer Graphics Lab - Lab Work 01

How to play:
- Move the mouse to aim.
- Left-click a balloon to pop it and earn 1 point.
- The game lasts for 30 seconds.
- Press R to restart after Game Over.
- Press Esc to quit.

This game uses Python's built-in tkinter library.
"""

import math
import random
import tkinter as tk


# -------------------- Game settings --------------------
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GAME_TIME = 30
BALLOON_RADIUS = 24
SPAWN_INTERVAL = 850  # milliseconds


class BalloonPopGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Balloon Pop Game")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root,
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
            bg="#dff4ff",
            highlightthickness=0
        )
        self.canvas.pack()

        self.score = 0
        self.time_left = GAME_TIME
        self.balloons = []
        self.running = True

        self.draw_background()
        self.create_interface()

        # Mouse and keyboard controls
        self.canvas.bind("<Button-1>", self.on_click)
        self.root.bind("<r>", self.restart)
        self.root.bind("<R>", self.restart)
        self.root.bind("<Escape>", lambda event: self.root.destroy())

        # Start the game
        self.spawn_balloon()
        self.move_balloons()
        self.update_timer()

    def draw_background(self):
        """Draw grass and simple clouds."""
        self.canvas.create_rectangle(
            0, WINDOW_HEIGHT - 55, WINDOW_WIDTH, WINDOW_HEIGHT,
            fill="#9bd18b", outline=""
        )

        clouds = [(100, 120), (360, 170), (650, 115)]
        for x, y in clouds:
            self.canvas.create_oval(
                x, y, x + 70, y + 25,
                fill="white", outline=""
            )
            self.canvas.create_oval(
                x + 20, y - 12, x + 55, y + 25,
                fill="white", outline=""
            )

    def create_interface(self):
        """Create score, timer, and instruction text."""
        self.score_text = self.canvas.create_text(
            20, 20, anchor="nw",
            text=f"Score: {self.score}",
            font=("Arial", 18, "bold"),
            fill="#17324d"
        )

        self.timer_text = self.canvas.create_text(
            WINDOW_WIDTH - 20, 20, anchor="ne",
            text=f"Time: {self.time_left}",
            font=("Arial", 18, "bold"),
            fill="#17324d"
        )

        self.canvas.create_text(
            WINDOW_WIDTH // 2, 65,
            text="Click the balloons before time runs out!",
            font=("Arial", 14),
            fill="#24506b"
        )

    def spawn_balloon(self):
        """Create a balloon near the bottom of the game window."""
        if not self.running:
            return

        x = random.randint(
            BALLOON_RADIUS + 10,
            WINDOW_WIDTH - BALLOON_RADIUS - 10
        )
        y = WINDOW_HEIGHT + BALLOON_RADIUS

        colors = ["#ff5c70", "#ffb347", "#9b7ede", "#35b9a5", "#4d91e8"]
        color = random.choice(colors)

        oval_id = self.canvas.create_oval(
            x - BALLOON_RADIUS, y - BALLOON_RADIUS,
            x + BALLOON_RADIUS, y + BALLOON_RADIUS,
            fill=color, outline="white", width=2
        )

        string_id = self.canvas.create_line(
            x, y + BALLOON_RADIUS,
            x + 4, y + BALLOON_RADIUS + 22,
            fill="#52616b", width=2
        )

        self.balloons.append({
            "oval": oval_id,
            "string": string_id,
            "x": x,
            "y": y,
            "speed": random.uniform(2.0, 4.0)
        })

        self.root.after(SPAWN_INTERVAL, self.spawn_balloon)

    def on_click(self, event):
        """Detect a click on a balloon, pop it, and increase the score."""
        if not self.running:
            return

        # Check the newest balloon first.
        for balloon in reversed(self.balloons):
            dx = event.x - balloon["x"]
            dy = event.y - balloon["y"]
            distance = math.sqrt(dx ** 2 + dy ** 2)

            # Collision detection: click must be inside the balloon.
            if distance <= BALLOON_RADIUS:
                self.canvas.delete(balloon["oval"])
                self.canvas.delete(balloon["string"])
                self.balloons.remove(balloon)

                self.score += 1
                self.canvas.itemconfigure(
                    self.score_text,
                    text=f"Score: {self.score}"
                )
                break

    def move_balloons(self):
        """Move balloons upward and remove them after they leave the screen."""
        if not self.running:
            return

        for balloon in self.balloons[:]:
            balloon["y"] -= balloon["speed"]
            x = balloon["x"]
            y = balloon["y"]

            self.canvas.coords(
                balloon["oval"],
                x - BALLOON_RADIUS, y - BALLOON_RADIUS,
                x + BALLOON_RADIUS, y + BALLOON_RADIUS
            )

            self.canvas.coords(
                balloon["string"],
                x, y + BALLOON_RADIUS,
                x + 4, y + BALLOON_RADIUS + 22
            )

            if y < -BALLOON_RADIUS:
                self.canvas.delete(balloon["oval"])
                self.canvas.delete(balloon["string"])
                self.balloons.remove(balloon)

        self.root.after(30, self.move_balloons)

    def update_timer(self):
        """Count down and finish the game when the timer reaches zero."""
        if not self.running:
            return

        self.canvas.itemconfigure(
            self.timer_text,
            text=f"Time: {self.time_left}"
        )

        if self.time_left <= 0:
            self.end_game()
            return

        self.time_left -= 1
        self.root.after(1000, self.update_timer)

    def end_game(self):
        """Stop the game and display the final score."""
        self.running = False

        self.canvas.create_rectangle(
            170, 205, 630, 395,
            fill="#17324d", outline="white", width=3
        )

        self.canvas.create_text(
            WINDOW_WIDTH // 2, 250,
            text="GAME OVER",
            font=("Arial", 32, "bold"),
            fill="white"
        )

        self.canvas.create_text(
            WINDOW_WIDTH // 2, 305,
            text=f"Your final score: {self.score}",
            font=("Arial", 22),
            fill="#ffe082"
        )

        self.canvas.create_text(
            WINDOW_WIDTH // 2, 355,
            text="Press R to Restart  |  Press Esc to Quit",
            font=("Arial", 14),
            fill="white"
        )

    def restart(self, event=None):
        """Reset the game after Game Over."""
        if self.running:
            return

        self.canvas.delete("all")
        self.score = 0
        self.time_left = GAME_TIME
        self.balloons = []
        self.running = True

        self.draw_background()
        self.create_interface()

        self.spawn_balloon()
        self.move_balloons()
        self.update_timer()


if __name__ == "__main__":
    root = tk.Tk()
    game = BalloonPopGame(root)
    root.mainloop()
