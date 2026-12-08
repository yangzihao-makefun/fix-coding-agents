import os

# Targets the two failure modes that burn the most trust: hallucinated APIs
# (closed by grepping the installed library, not memory) and declaring done
# without proof (closed by running the failing test before and after, and
# naming what stayed unverified). Paste-ready as a system-prompt line.
LINE = (
    "Never invent an API: grep the installed library for every call you use, "
    "run the failing test before and after your fix, and report anything "
    "you could not verify instead of claiming done."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
