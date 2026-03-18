import tkinter as tk
from tkinter import font


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.current_player = "X"
        self.board = [""] * 9
        self.game_over = False
        self.scores = {"X": 0, "O": 0, "Draw": 0}

        self.WIN_CONDITIONS = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # cols
            [0, 4, 8], [2, 4, 6],              # diagonals
        ]

        self._build_ui()

    def _build_ui(self):
        COLORS = {
            "bg":        "#1e1e2e",
            "panel":     "#2a2a3e",
            "btn":       "#313244",
            "btn_hover": "#45475a",
            "X":         "#89b4fa",
            "O":         "#f38ba8",
            "draw":      "#a6e3a1",
            "text":      "#cdd6f4",
            "subtext":   "#6c7086",
            "win_hi":    "#f9e2af",
        }
        self._colors = COLORS

        title_font  = font.Font(family="Segoe UI", size=18, weight="bold")
        status_font = font.Font(family="Segoe UI", size=13)
        cell_font   = font.Font(family="Segoe UI", size=36, weight="bold")
        score_font  = font.Font(family="Segoe UI", size=11)
        btn_font    = font.Font(family="Segoe UI", size=11, weight="bold")

        # Title
        tk.Label(
            self.root, text="Tic-Tac-Toe",
            bg=COLORS["bg"], fg=COLORS["text"],
            font=title_font, pady=12
        ).pack()

        # Score bar
        score_frame = tk.Frame(self.root, bg=COLORS["panel"], padx=20, pady=8)
        score_frame.pack(fill="x", padx=20)

        self.score_labels = {}
        for label, key, color in [("X", "X", COLORS["X"]), ("Draw", "Draw", COLORS["draw"]), ("O", "O", COLORS["O"])]:
            col = tk.Frame(score_frame, bg=COLORS["panel"])
            col.pack(side="left", expand=True)
            tk.Label(col, text=label, bg=COLORS["panel"], fg=color, font=score_font).pack()
            lbl = tk.Label(col, text="0", bg=COLORS["panel"], fg=COLORS["text"], font=title_font)
            lbl.pack()
            self.score_labels[key] = lbl

        # Status
        self.status_var = tk.StringVar(value="X's turn")
        self.status_label = tk.Label(
            self.root, textvariable=self.status_var,
            bg=COLORS["bg"], fg=COLORS["X"],
            font=status_font, pady=10
        )
        self.status_label.pack()

        # Board
        board_frame = tk.Frame(self.root, bg=COLORS["subtext"], padx=2, pady=2)
        board_frame.pack(padx=20)

        self.buttons = []
        for i in range(9):
            row, col = divmod(i, 3)
            btn = tk.Button(
                board_frame,
                text="", width=4, height=2,
                font=cell_font,
                bg=COLORS["btn"], fg=COLORS["text"],
                activebackground=COLORS["btn_hover"],
                activeforeground=COLORS["text"],
                relief="flat", bd=0,
                cursor="hand2",
                command=lambda idx=i: self._on_click(idx),
            )
            btn.grid(row=row, column=col, padx=2, pady=2)
            btn.bind("<Enter>", lambda e, b=btn: self._on_hover(b, True))
            btn.bind("<Leave>", lambda e, b=btn: self._on_hover(b, False))
            self.buttons.append(btn)

        # Reset button
        tk.Button(
            self.root,
            text="New Game",
            font=btn_font,
            bg=COLORS["panel"], fg=COLORS["text"],
            activebackground=COLORS["btn_hover"],
            activeforeground=COLORS["text"],
            relief="flat", bd=0,
            padx=20, pady=8,
            cursor="hand2",
            command=self._reset,
        ).pack(pady=14)

    def _on_hover(self, btn, entering):
        if btn["text"] == "" and not self.game_over:
            btn.configure(bg=self._colors["btn_hover"] if entering else self._colors["btn"])

    def _on_click(self, idx):
        if self.game_over or self.board[idx]:
            return

        self.board[idx] = self.current_player
        color = self._colors[self.current_player]
        self.buttons[idx].configure(text=self.current_player, fg=color, state="disabled",
                                    disabledforeground=color)

        winner_line = self._check_winner()
        if winner_line:
            self._end_game(winner=self.current_player, line=winner_line)
        elif "" not in self.board:
            self._end_game(winner=None, line=None)
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
            next_color = self._colors[self.current_player]
            self.status_var.set(f"{self.current_player}'s turn")
            self.status_label.configure(fg=next_color)

    def _check_winner(self):
        for line in self.WIN_CONDITIONS:
            a, b, c = line
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                return line
        return None

    def _end_game(self, winner, line):
        self.game_over = True
        if winner:
            self.scores[winner] += 1
            self.score_labels[winner].configure(text=str(self.scores[winner]))
            self.status_var.set(f"{winner} wins!")
            self.status_label.configure(fg=self._colors["win_hi"])
            for idx in line:
                self.buttons[idx].configure(bg=self._colors["win_hi"],
                                            disabledforeground="#1e1e2e")
        else:
            self.scores["Draw"] += 1
            self.score_labels["Draw"].configure(text=str(self.scores["Draw"]))
            self.status_var.set("It's a draw!")
            self.status_label.configure(fg=self._colors["draw"])

    def _reset(self):
        self.board = [""] * 9
        self.game_over = False
        self.current_player = "X"
        self.status_var.set("X's turn")
        self.status_label.configure(fg=self._colors["X"])
        for btn in self.buttons:
            btn.configure(
                text="", state="normal",
                bg=self._colors["btn"], fg=self._colors["text"],
            )


if __name__ == "__main__":
    root = tk.Tk()
    TicTacToe(root)
    root.mainloop()
