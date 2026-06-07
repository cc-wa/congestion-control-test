# AGENTS.md

## Project overview

Minimal Python UDP congestion-control prototype ("MyCC") with two standalone scripts:

- `receiver.py` — binds a UDP port and echoes `ACK` for each datagram
- `sender.py` — sends 1 KB UDP packets with AIMD-style rate control

Stdlib only (`socket`, `time`, `sys`). No `requirements.txt`, package manager, Docker, or test suite.

## Cursor Cloud specific instructions

### Services

| Process | Command | Notes |
|---------|---------|-------|
| Receiver | `python3 receiver.py --port <PORT> --duration <SEC>` | Start first; binds `0.0.0.0` |
| Sender | `python3 sender.py --ip <IP> --port <PORT> --duration <SEC>` | Point at receiver host/port |

Both processes exit after `--duration` seconds. For local E2E, use `127.0.0.1` and the same port on both sides.

### Startup order

1. Start the receiver in a background tmux session (or separate terminal).
2. Wait ~1 second for the socket to bind.
3. Run the sender against the receiver's IP and port.

### Validation

- **Syntax:** `python3 -m py_compile sender.py receiver.py`
- **E2E:** receiver + sender on `127.0.0.1:9999` for 5 seconds should show increasing bitrate and many ACKs with zero losses under normal localhost conditions.

### Gotchas

- **Port in use:** if a previous receiver is still running, `receiver.py` fails with `OSError: [Errno 98] Address already in use`. Kill the old process or pick another port.
- **No lint/test config:** there is no `pytest`, `ruff`, `flake8`, or CI in this repo. `py_compile` and the E2E sender/receiver pair are the practical checks.
- **Pantheon integration:** the README references Pantheon (Stanford CC evaluation platform), but that stack is external and not required to run this repo.
