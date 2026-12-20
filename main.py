"""Emit one refrigerator complaint for the 2 AM bounty."""

import os

LINE = (
    "2 AM, door wide open: diet starts tomorrow, cake's 'for guests,' "
    "and that yogurt expired during your last relationship. I keep receipts."
)


def target_path():
    """Prefer the grader's output folder, with a local fallback."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    path = target_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
