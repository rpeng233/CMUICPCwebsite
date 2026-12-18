#!/usr/bin/env python3
"""Runs a solution of Problem I against the interactor on test data.

  python3 run.py <solution binary> [<interactor binary>] [-s strategy ...] [-n seeds] [tests ...]

Without test names every XX.in of this folder is used. Each test is played
once per strategy and seed (default: all strategies, seed 1). Prints the
wall time of the slowest run (interactor included), the largest CPU time
of the solution, and exits with 1 on any failure.
"""
import glob, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
STRATS = ["first", "last", "random", "uselatest", "avoidlatest", "alternate", "true", "minimax", "mix"]


def play(sol, inter, tin, tans, strat, seed, log=None, timeout=60):
    a = [inter, tin, tans, strat, str(seed)] + ([log] if log else [])
    t0 = time.time()
    pi = subprocess.Popen(a, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    ps = subprocess.Popen([sol], stdin=pi.stdout, stdout=pi.stdin)
    pi.stdout.close(); pi.stdin.close()
    pi.stdout = pi.stdin = None
    try:
        err = pi.communicate(timeout=timeout)[1].decode()
    except subprocess.TimeoutExpired:
        pi.kill(); ps.kill(); pi.communicate(); ps.wait()
        return False, "timeout", time.time() - t0, 0.0
    _, status, ru = os.wait4(ps.pid, 0)
    return pi.returncode == 0 and status == 0, err.strip(), time.time() - t0, ru.ru_utime + ru.ru_stime


def main():
    args = sys.argv[1:]
    strats, seeds, pos = [], 1, []
    i = 0
    while i < len(args):
        if args[i] == "-s": strats.append(args[i + 1]); i += 2
        elif args[i] == "-n": seeds = int(args[i + 1]); i += 2
        else: pos.append(args[i]); i += 1
    sol = os.path.abspath(pos[0])
    inter = os.path.join(HERE, "interactor")
    rest = pos[1:]
    if rest and not rest[0].endswith(".in"):
        inter = os.path.abspath(rest[0]); rest = rest[1:]
    tests = rest or sorted(glob.glob(os.path.join(HERE, "[0-9]*.in")))
    strats = strats or STRATS
    worst, cpu, bad = (0, ""), (0, ""), 0
    for tin in tests:
        tans = tin[:-3] + ".ans"
        for s in strats:
            for seed in range(1, seeds + 1):
                ok, msg, dt, ct = play(sol, inter, tin, tans, s, seed)
                worst = max(worst, (dt, "%s %s" % (os.path.basename(tin), s)))
                cpu = max(cpu, (ct, "%s %s" % (os.path.basename(tin), s)))
                if not ok:
                    bad += 1
                    print("FAIL %s strategy=%s seed=%d: %s" % (os.path.basename(tin), s, seed, msg))
    print("runs failed: %d; slowest run: %.3fs wall, interactor included (%s); largest CPU time of the solution: %.3fs (%s)"
          % (bad, worst[0], worst[1], cpu[0], cpu[1]))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
