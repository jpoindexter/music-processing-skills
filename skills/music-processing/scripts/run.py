"""Allow an installed router to run from its own folder."""
import runpy
from pathlib import Path

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[3] / "run.py"), run_name="__main__")
