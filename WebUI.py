from pathlib import Path

from xduclassvideodownloader.core.paths import set_runtime_dir


set_runtime_dir(Path(__file__).resolve().parent)

from xduclassvideodownloader.web.app import main  # noqa: E402


if __name__ == "__main__":
    main()
