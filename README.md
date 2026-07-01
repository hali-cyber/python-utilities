<h1 align="center">Python Utilities</h1>

<p align="center">Small command-line tools in Python — networking &amp; security.</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/CLI-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="CLI">
</p>

---

A small collection of practical Python scripts I use day to day.

## Tools

### 1. Internet Speed Test — `speedtest.py`

Measures download, upload and ping from the command line using the Speedtest network.

```bash
pip install speedtest-cli
python speedtest.py
```

Example output:

```
Download: 94.20 Mbps
Upload:   38.10 Mbps
Ping:     12.30 ms
```

### 2. Secure Password Generator — `password_generator.py`

Generates a random password of the requested length (minimum 8 characters) using letters, digits and symbols.

```bash
python password_generator.py
# Enter the desired length (min 8): 16
```

> **Security note.** For passwords, prefer Python's `secrets` module over `random`: `secrets` is designed for cryptographic use, while `random` is not. Swapping `random.choice` for `secrets.choice` makes the generated passwords cryptographically strong — a small change worth making.

## Requirements

- Python 3.8+
- `speedtest-cli` (only for the speed test): `pip install speedtest-cli`

## License

MIT

---

**IT** — Piccola raccolta di script Python da riga di comando: test di velocità della connessione e generatore di password. Vedi la nota di sicurezza sull'uso del modulo `secrets`.
# python-utilities
Small command-line Python tools — networking &amp; secuity
