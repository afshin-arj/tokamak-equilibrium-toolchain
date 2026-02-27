# tokamak-equilibrium-toolchain

Multi-machine tokamak equilibrium toolchain (ST + conventional). Includes bootstrap scripts that
**auto-install** pinned upstream dependencies.

© 2026 Afshin Arjhangmehr

## Quick start

Linux/macOS:
```bash
./bootstrap.sh
source .venv/bin/activate
tokameq --help
```

Windows:
```bat
bootstrap.cmd
.venv\Scripts\activate
tokameq --help
```

### Dependency modes

- **PyPI pinned (fast)**: `DEPS_MODE=pypi ./bootstrap.sh`
- **Vendor clone (default)**: `./bootstrap.sh`

Pinned versions are in `deps.lock.yaml`.

## CI
GitHub Actions runs bootstrap (PyPI pinned) + tests + `tokameq synth` smoke.
