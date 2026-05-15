import threading
import winsound
import customtkinter as ctk

CHIME_FREQS = {"A": 523, "B": 659, "C": 784}
CHIME_DURATION_MS = 300


def play_chime(freq: int) -> None:
    threading.Thread(target=winsound.Beep, args=(freq, CHIME_DURATION_MS), daemon=True).start()


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sample App")
        self.resizable(True, True)

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self._selected: str | None = None
        self._option_buttons: dict[str, ctk.CTkButton] = {}

        self._build_ui()
        self._center_window(400, 340)

    def _build_ui(self) -> None:
        self.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(self, text="Choose an Option", font=ctk.CTkFont(size=22, weight="bold")).grid(
            row=0, column=0, pady=(36, 24)
        )

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.grid(row=1, column=0, pady=0)

        for col, letter in enumerate("ABC"):
            btn = ctk.CTkButton(
                btn_frame,
                text=letter,
                width=80,
                height=80,
                font=ctk.CTkFont(size=28, weight="bold"),
                corner_radius=16,
                command=lambda l=letter: self._select(l),
            )
            btn.grid(row=0, column=col, padx=10)
            self._option_buttons[letter] = btn

        self._readout = ctk.CTkLabel(self, text="No option selected", text_color="gray")
        self._readout.grid(row=2, column=0, pady=(20, 0))

        toggle_frame = ctk.CTkFrame(self, fg_color="transparent")
        toggle_frame.grid(row=3, column=0, pady=(28, 36))

        ctk.CTkLabel(toggle_frame, text="Light").grid(row=0, column=0, padx=(0, 8))

        self._toggle = ctk.CTkSwitch(
            toggle_frame,
            text="Dark",
            command=self._toggle_theme,
            onvalue="dark",
            offvalue="light",
        )
        self._toggle.grid(row=0, column=1)

    def _select(self, letter: str) -> None:
        self._selected = letter
        self._readout.configure(text=f"Option {letter} selected", text_color=("gray20", "gray80"))
        for lbl, btn in self._option_buttons.items():
            if lbl == letter:
                btn.configure(fg_color=("#4f46e5", "#6366f1"), hover_color=("#4338ca", "#4f46e5"))
            else:
                btn.configure(fg_color=("#3B8ED0", "#1F6AA5"), hover_color=("#36719F", "#144870"))
        play_chime(CHIME_FREQS[letter])

    def _toggle_theme(self) -> None:
        ctk.set_appearance_mode(self._toggle.get())

    def _center_window(self, w: int, h: int) -> None:
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}")


if __name__ == "__main__":
    App().mainloop()
