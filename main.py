# main.py
import flet as ft
import flet.canvas as cv
from core.snake_engine import SnakeEngine


def main(page: ft.Page):
    page.title = "Turn-Based Snake Puzzle"
    page.window.width = 500
    page.window.height = 700
    page.window.resizable = False
    page.theme_mode = ft.ThemeMode.DARK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    engine = SnakeEngine(grid_size=15, max_food=3)
    CELL_SIZE = 28
    CANVAS_SIZE = engine.grid_size * CELL_SIZE

    score_label = ft.Text(value="Score: 0", size=28, weight=ft.FontWeight.BOLD, color="#48bb78")
    status_label = ft.Text(value="Press any Arrow Key to step forward!", size=16, color="#a0aec0")

    game_canvas = cv.Canvas(width=CANVAS_SIZE, height=CANVAS_SIZE, shapes=[])

    board_container = ft.Container(
        content=game_canvas,
        width=CANVAS_SIZE,
        height=CANVAS_SIZE,
        bgcolor="#1a202c",
        border=ft.Border.all(2, "#2d3748"),
        border_radius=8
    )

    def draw_game():
        game_canvas.shapes.clear()

        # 1. Draw Food
        for food_r, food_c in engine.food_list:
            game_canvas.shapes.append(
                cv.Rect(
                    x=food_c * CELL_SIZE, y=food_r * CELL_SIZE,
                    width=CELL_SIZE, height=CELL_SIZE,
                    paint=ft.Paint(color="#fc8181")
                )
            )

        # 2. Draw Snake
        for idx, (r, c) in enumerate(engine.snake):
            color = "#48bb78" if idx == 0 else "#2f855a"
            game_canvas.shapes.append(
                cv.Rect(
                    x=c * CELL_SIZE + 1, y=r * CELL_SIZE + 1,
                    width=CELL_SIZE - 2, height=CELL_SIZE - 2,
                    paint=ft.Paint(color=color)
                )
            )

        # 3. Update HUD
        score_label.value = f"Score: {engine.score}"

        if engine.game_over:
            status_label.value = "GAME OVER! Press 'R' to Restart."
            status_label.color = "#fc8181"
            board_container.border = ft.Border.all(3, "#fc8181")
        else:
            status_label.value = "Awaiting next move..."
            status_label.color = "#63b3ed"
            board_container.border = ft.Border.all(2, "#2d3748")

        page.update()

    def trigger_reset(e=None):
        engine.reset_game()
        status_label.value = "Press any Arrow Key to step forward!"
        status_label.color = "#a0aec0"
        board_container.border = ft.Border.all(2, "#2d3748")
        draw_game()

    def handle_keyboard(e: ft.KeyboardEvent):
        key = e.key.upper().replace(" ", "")

        if key == "R" or key == "ESCAPE":
            trigger_reset()
            return

        if engine.game_over:
            return

        dir_map = {
            "ARROWUP": (-1, 0), "W": (-1, 0),
            "ARROWDOWN": (1, 0), "S": (1, 0),
            "ARROWLEFT": (0, -1), "A": (0, -1),
            "ARROWRIGHT": (0, 1), "D": (0, 1)
        }

        if key in dir_map:
            # First, point the snake in the right direction
            engine.change_direction(dir_map[key])
            # Second, forcefully move it forward EXACTLY one step!
            engine.move()
            # Finally, redraw the screen to show the new position
            draw_game()

    page.on_keyboard_event = handle_keyboard

    page.add(
        ft.Container(
            content=ft.Column(
                controls=[
                    score_label,
                    status_label,
                    ft.Divider(height=10, color="transparent"),
                    board_container,
                    ft.Divider(height=20, color="transparent"),
                    ft.ElevatedButton(
                        content=ft.Text("Reset Game", color="white", weight=ft.FontWeight.BOLD),
                        icon=ft.Icons.REFRESH,
                        bgcolor="#2b6cb0",
                        on_click=trigger_reset,
                        width=420,
                        height=45
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            ),
            padding=20
        )
    )

    draw_game()


if __name__ == "__main__":
    ft.run(main)