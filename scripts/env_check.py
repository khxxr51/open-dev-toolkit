import platform
import shutil
import subprocess
import sys


def check_command(cmd: list[str]) -> str | None:
    if shutil.which(cmd[0]) is None:
        return None
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        output = (result.stdout or result.stderr).strip().splitlines()
        return output[0] if output else "installed"
    except Exception:
        return "installed (version check failed)"


def main() -> None:
    print("=== Open Dev Toolkit: Environment Check ===\n")
    print(f"OS          : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python      : {sys.version.split()[0]}\n")

    tools = [
        ["git", "--version"],
        ["node", "--version"],
        ["npm", "--version"],
        ["code", "--version"],
        ["docker", "--version"],
    ]

    for tool_cmd in tools:
        name = tool_cmd[0]
        version = check_command(tool_cmd)
        if version:
            print(f"[OK] {name:<10} -> {version}")
        else:
            print(f"[--] {name:<10} -> not found")


if __name__ == "__main__":
    main()
