#!/usr/bin/env python3
"""
Reference-model checks for Task 03.
This script evaluates the inferred combinational rule in Python.
It is NOT an HDL simulator and does not execute the Verilog testbench.
"""
import csv
from pathlib import Path

def output(reset, enable, a, b):
    # Active-high reset dominates. Otherwise output = enable & a & b.
    if reset == 1:
        return "0"
    if reset == 0 and enable == 0:
        return "0"
    if reset == 0 and enable == 1:
        if a == 0 or b == 0:
            return "0"
        if a in ("X", "Z") or b in ("X", "Z"):
            return "X"
        return str(int(a) & int(b))
    return "X"

def main():
    path = Path(__file__).with_name("practice-data-original.csv")
    print("REFERENCE-MODEL SIMULATION LOG")
    print("Rule: reset=1 -> output 0; otherwise output=enable AND input_a AND input_b")
    print("case_id expected observed result")
    passed = 0
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            obs = output(int(row["reset"]), int(row["enable"]),
                         int(row["input_a"]), int(row["input_b"]))
            exp = str(int(row["expected_output"]))
            status = "PASS" if obs == exp else "FAIL"
            passed += status == "PASS"
            print(f'{row["case_id"]:>6} {exp:>8} {obs:>8} {status}')
    print(f"Practice cases: {passed}/16 passed")

    extra = [
        ("T01 normal", 0, 1, 1, 1, "1"),
        ("T02 missing input", 0, 1, "X", 1, "X"),
        ("T03 constraint violation", 0, 1, 1, "Z", "X"),
    ]
    print("\\nAdditional validation")
    for name, rst, en, a, b, exp in extra:
        obs = output(rst, en, a, b)
        print(f"{name}: expected={exp}, observed={obs}, "
              f"{'PASS' if obs == exp else 'FAIL'}")

if __name__ == "__main__":
    main()
