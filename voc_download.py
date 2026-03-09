import argparse
import subprocess
import sys
from pathlib import Path

from utils.general import download


VOC_RELEASE = "https://github.com/ultralytics/yolov5/releases/download/v1.0/"
VOC2007_TRAINVAL = VOC_RELEASE + "VOCtrainval_06-Nov-2007.zip"
VOC2007_TEST = VOC_RELEASE + "VOCtest_06-Nov-2007.zip"


def parse_args():
    parser = argparse.ArgumentParser(description="Download and prepare VOC2007 dataset for this lab.")
    parser.add_argument(
        "--root",
        type=str,
        default=".",
        help="Dataset download root. Default is repository root.",
    )
    parser.add_argument(
        "--skip-test",
        action="store_true",
        help="Download only VOC2007 trainval set (skip VOC2007 test set).",
    )
    parser.add_argument(
        "--convert",
        action="store_true",
        help="Run data/voc2yolo.py after download to generate YOLO labels and txt files.",
    )
    return parser.parse_args()


def ensure_voc2007(root: Path, include_test: bool):
    root.mkdir(parents=True, exist_ok=True)
    urls = [VOC2007_TRAINVAL]
    if include_test:
        urls.append(VOC2007_TEST)

    print(f"[INFO] Download root: {root}")
    print(f"[INFO] Download files: {len(urls)}")
    download(urls, dir=root, delete=False)

    voc2007_dir = root / "VOCdevkit" / "VOC2007"
    if not voc2007_dir.exists():
        raise FileNotFoundError(
            f"VOC2007 directory not found after download: {voc2007_dir}\n"
            "Please check unzip result and disk space."
        )
    print(f"[OK] Dataset ready: {voc2007_dir}")
    return voc2007_dir


def run_conversion(repo_root: Path):
    script = repo_root / "data" / "voc2yolo.py"
    if not script.exists():
        raise FileNotFoundError(f"Conversion script not found: {script}")

    print("[INFO] Running annotation conversion: data/voc2yolo.py")
    cmd = [sys.executable, str(script)]
    subprocess.run(cmd, cwd=repo_root, check=True)
    print("[OK] Conversion finished.")


def main():
    args = parse_args()
    repo_root = Path(__file__).resolve().parent
    root = Path(args.root).expanduser().resolve()

    ensure_voc2007(root, include_test=not args.skip_test)

    if args.convert:
        run_conversion(repo_root)

    print("\nDone.")
    print("Expected dataset path:")
    print(f"  {root / 'VOCdevkit' / 'VOC2007'}")
    print("If your VOC.yaml uses path: VOCdevkit/VOC2007, run this script with --root .")


if __name__ == "__main__":
    main()
