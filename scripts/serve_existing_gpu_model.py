"""Serve existing model weights with the isolated GPU environment."""

from pathlib import Path

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        app_dir=str(Path(__file__).resolve().parents[1] / "services/m10-scorer"),
        host="127.0.0.1",
        port=18110,
    )
