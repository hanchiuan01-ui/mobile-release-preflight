import re


def run(version, previous, current, *done):
    if not re.fullmatch(r"(0|[1-9][0-9]*)([.](0|[1-9][0-9]*)){2}", version):
        raise ValueError("Expected major.minor.patch")
    if not 0 <= int(previous) < int(current):
        raise ValueError("Build number must increase")
    required = {"screenshots", "privacy", "notes", "tests"}
    if set(done) - required:
        raise ValueError("Unknown checklist item")
    missing = sorted(required - set(done))
    return "Missing: " + ", ".join(missing) if missing else "Checklist complete"


if __name__ == "__main__":
    import sys
    try:
        print(run(*sys.argv[1:]))
    except (TypeError, ValueError, OSError) as error:
        sys.exit(str(error))
