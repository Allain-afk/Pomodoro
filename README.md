# 🍅 Pomodoro Timer

A simple, beginner-friendly Pomodoro Timer desktop app built with Python and Tkinter.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)

## Features

- ⏱️ 25-minute work sessions / 5-minute breaks
- 🔄 Automatic mode switching
- ▶️ Start, Pause, and Reset controls
- 🔔 Sound notifications
- 🎨 Clean, modern UI with color-coded modes

## Quick Start

### Run with Python
```bash
python pomodoro.py
```

### Build Executable
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=pomodoro.ico --name "PomodoroTimer" pomodoro.py
```

The `.exe` will be in the `dist/` folder.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Console window appears | Add `--windowed` flag |
| Antivirus flags .exe | Add `dist/` folder to exclusions |
| "Failed to execute script" | Remove `--windowed` to see errors |

## License

MIT License - Feel free to use and modify!
