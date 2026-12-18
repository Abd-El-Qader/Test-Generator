# stress.py — universal stress tester for Python / C++ solutions
# needs gen.py with Generator(seed)."any_generator_function" -> input string (from previous template)
import argparse
import os
import subprocess
import sys
from pathlib import Path

from gen import Generator
from checker import check


def build_cmd(path: str):
    """Return the command to run a .py, .cpp, or prebuilt binary."""
    p = Path(path)
    if p.suffix == ".py":
        return [sys.executable, str(p)]
    if p.suffix == ".cpp":
        exe = p.with_suffix(".exe" if os.name == "nt" else "")
        # recompile only if source is newer than the binary
        if not exe.exists() or exe.stat().st_mtime < p.stat().st_mtime:
            print(f"compiling {p} ...")
            subprocess.run(
                ["g++", "-O2", "-std=c++17", str(p), "-o", str(exe)], check=True
            )
        return [str(exe.resolve())]
    return [str(p.resolve())]  # already-compiled binary


def run(cmd, inp, timeout):
    p = subprocess.run(cmd, input=inp, capture_output=True, text=True, timeout=timeout)
    if p.returncode != 0:
        raise RuntimeError(f"exit code {p.returncode}\n{p.stderr.strip()}")
    return " ".join(p.stdout.split())  # normalize whitespace


def save_fail(inp, got=None, exp=None):
    Path("fail.in").write_text(inp)
    if got is not None:
        Path("fail.got").write_text(got + "\n")
    if exp is not None:
        Path("fail.exp").write_text(exp + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fast", default="sol.cpp")  # your greedy
    ap.add_argument("--multi", type=bool, default=0)
    if not ap.parse_args().multi:
        ap.add_argument("--slow", default="brute.cpp")  # obviously-correct brute
    ap.add_argument("--tests", type=int, default=10000)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--timeout", type=float, default=3.0)
    args = ap.parse_args()

    fast, slow = build_cmd(args.fast), build_cmd(args.slow)

    for seed in range(args.start, args.start + args.tests):
        inp = str(Generator(seed).rand_array())  # only line should be change

        # for many valid outputs (implement check function in checker.py, and check EDGE_CASES)
        if args.multi:
            try:
                got = run(fast, inp, args.timeout)
            except RuntimeError as e:
                print(f"ERROR on seed {seed}: {e}")
                print("--- input ---\n" + inp)
                save_fail(inp)
                return

            if not check(inp, got):
                print(f"INVALID on seed {seed}")
                save_fail(inp, got)
                return

            if (seed - args.start + 1) % 1000 == 0:
                print(f"passed {seed - args.start + 1} tests")

        else:
            try:
                got = run(fast, inp, args.timeout)
                exp = run(slow, inp, args.timeout)
            except RuntimeError as e:
                print(f"ERROR on seed {seed}: {e}")
                print("--- input ---\n" + inp)
                save_fail(inp)
                return

            if got != exp:
                print(f"MISMATCH on seed {seed}")
                print("--- input ---\n" + inp)
                print(f"{args.fast}: {got}")
                print(f"{args.slow}: {exp}")
                save_fail(inp, got, exp)
                return

            if (seed - args.start + 1) % 1000 == 0:
                print(f"passed {seed - args.start + 1} tests")

    print(f"OK: all {args.tests} tests passed")


main()
