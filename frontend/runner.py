import subprocess
from pathlib import Path

ENGINE_PATH = Path(__file__).resolve().parent.parent / "fortran" / "allDigitsOdd"

def run_all_digits_odd(n: int) -> str:
    process = subprocess.run(
        [str(ENGINE_PATH)],
        input=f"{n}\n",
        text=True,
        capture_output=True
    )
    return process.stdout
