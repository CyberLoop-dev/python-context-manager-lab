<div align="center">

![Animated header](https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:F59E0B&height=180&section=header&text=Python%20Context%20Manager%20Lab&fontSize=34&fontColor=FFFFFF&animation=fadeIn)

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=900&color=FCD34D&center=true&vCenter=true&width=720&lines=Learn+how+with+blocks+enter+and+clean+up.)](https://git.io/typing-svg)

[![License](https://img.shields.io/github/license/CyberLoop-dev/python-context-manager-lab)](LICENSE)
[![Top language](https://img.shields.io/github/languages/top/CyberLoop-dev/python-context-manager-lab)](https://github.com/CyberLoop-dev/python-context-manager-lab)
[![Stars](https://img.shields.io/github/stars/CyberLoop-dev/python-context-manager-lab?style=social)](https://github.com/CyberLoop-dev/python-context-manager-lab/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/CyberLoop-dev/python-context-manager-lab)](https://github.com/CyberLoop-dev/python-context-manager-lab/commits/main)

<img src="assets/mark.svg" width="120" alt="Python Context Manager Lab mark">

</div>

## 🧭 Overview

A dependency-free Python CLI with short, labeled examples of context manager behavior. Follow entry and exit, exception propagation, opt-in suppression, generator-based managers, and ExitStack cleanup order.

## ✨ Features

- 🚪 Demonstrates class-based __enter__ and __exit__ methods.
- ⚠️ Shows how exceptions propagate unless __exit__ explicitly suppresses them.
- 🧵 Demonstrates contextlib.contextmanager with try/finally cleanup.
- 📚 Shows ExitStack callbacks running in last-in-first-out order.

## 🖥️ Demo

Run the CLI to see each example printed in sequence. No external files or services are used.

## ⚡ Quick Start

```bash
python -m pip install -e .
context-manager-lab
```

Run the unit checks with `python -m unittest discover -s tests`.

## 🧰 Tech Stack

- **Python 3.10+** — contextlib, argparse, and unittest; no third-party dependencies.
- **License** — MIT

## 🗂️ Folder Structure

```text
python-context-manager-lab/
├── assets/mark.svg
├── src/context_manager_lab/
│   ├── __init__.py
│   └── cli.py
├── tests/test_cli.py
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

## 🛣️ Roadmap

- [ ] Add async context manager examples.
- [ ] Add nested resource cleanup scenarios.
- [ ] Add examples for contextlib.ExitStack exception handling.

## 🤝 Contributing

Issues and pull requests are welcome. Keep examples deterministic and add tests for any new suppression or cleanup behavior.

## 📄 License

Released under the [MIT License](LICENSE).

<div align="center">

![Animated footer](https://capsule-render.vercel.app/api?type=waving&color=0:F59E0B,100:111827&height=110&section=footer&animation=fadeIn)

</div>
