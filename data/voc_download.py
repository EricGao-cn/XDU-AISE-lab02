import runpy
from pathlib import Path


if __name__ == "__main__":
    repo_script = Path(__file__).resolve().parents[1] / "voc_download.py"
    runpy.run_path(str(repo_script), run_name="__main__")
