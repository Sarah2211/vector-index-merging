from pathlib import Path
import subprocess

class ExternalExecutable:
    def __init__(self, executable):
        self.executable = Path(executable)

    def check(self):
        if not self.executable.exists():
            raise FileNotFoundError(
                f"Expected executable not found: {self.executable}. "
                "Build the third-party project first."
            )

    def run(self, args, cwd=None):
        self.check()
        cmd = [str(self.executable), *map(str, args)]
        completed = subprocess.run(
            cmd, cwd=cwd, text=True, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, check=False
        )
        if completed.returncode:
            raise RuntimeError(
                f"Command failed ({completed.returncode}): {' '.join(cmd)}\n"
                f"{completed.stdout}"
            )
        return completed.stdout
