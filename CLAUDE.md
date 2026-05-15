# CLAUDE.md — sample-app

## What this project is

A simple options-selector UI with A/B/C buttons, a light/dark mode toggle, and a chime sound on selection. Ships in two forms:

- **Web version** (`index.html`) — single HTML file, opens in any browser, no server needed
- **Python desktop version** (`app.py`) — Windows desktop app built with `customtkinter` and `winsound`

---

## File structure

```
sample-app/
├── index.html          # Web version (HTML/CSS/JS, Web Audio API)
├── app.py              # Python desktop version
├── dist/
│   └── SampleApp.exe   # Compiled standalone executable (Windows)
├── build/              # PyInstaller intermediates — safe to delete
├── SampleApp.spec      # PyInstaller build config — keep this
└── .gitignore          # Excludes build/, dist/, *.spec, __pycache__
```

---

## Python environment

Python 3.12 is installed at:
```
C:\Users\keith\AppData\Local\Programs\Python\Python312\python.exe
```

Use the full path when running Python or pip — `python` and `python3` are not on the system PATH.

---

## Dependencies

```
customtkinter   # Modern tkinter UI framework with built-in dark/light mode
pyinstaller     # Packages app.py into a standalone .exe
```

Install:
```powershell
C:\Users\keith\AppData\Local\Programs\Python\Python312\python.exe -m pip install customtkinter pyinstaller
```

---

## Running the app

**Web version** — open in Chrome:
```powershell
start chrome "C:\Users\keith\Projects\sample-app\index.html"
```

**Python version** — run from source:
```powershell
C:\Users\keith\AppData\Local\Programs\Python\Python312\python.exe app.py
```

**Compiled exe:**
```powershell
.\dist\SampleApp.exe
```

---

## Recompiling the exe

If `SampleApp.exe` is running, kill it first:
```powershell
taskkill /F /IM SampleApp.exe
```

Then rebuild:
```powershell
C:\Users\keith\AppData\Local\Programs\Python\Python312\python.exe -m PyInstaller `
  --onefile `
  --windowed `
  --name "SampleApp" `
  --collect-all customtkinter `
  app.py
```

Output lands in `dist\SampleApp.exe`.

---

## Architecture notes

### app.py
- `customtkinter` handles all UI and theming — `ctk.set_appearance_mode("light" | "dark")` flips the full palette
- `winsound.Beep(freq, duration_ms)` plays chimes; runs in a `threading.Thread` so the UI never blocks
- Chime frequencies: A=523Hz (C5), B=659Hz (E5), C=784Hz (G5)
- Window opens centered on screen at 400×340, resizable

### index.html
- CSS custom properties on `[data-theme]` attribute drive the light/dark toggle
- Web Audio API (`OscillatorNode` + `GainNode`) synthesizes chimes — sine wave with 20ms attack and 600ms exponential decay
- No external dependencies or server required

---

## Git

Repo tracks `index.html`, `app.py`, and `.gitignore`. Build artifacts (`build/`, `dist/`, `*.spec`) are excluded.

```powershell
git log --oneline    # view history
git diff             # see uncommitted changes
```
