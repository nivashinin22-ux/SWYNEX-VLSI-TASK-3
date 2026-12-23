# VLSI Design Internship — Task 03: Simulate Testbench

## Deliverables
- `digital_controller.sv`: inferred combinational RTL module.
- `tb_digital_controller.sv`: SystemVerilog testbench for all 16 supplied records and three additional checks.
- `practice-data-original.csv`, `data-dictionary-original.csv`, `validation-template-original.csv`: preserved source inputs.
- `practice-simulation-results.csv`: expected/observed comparison for the 16 supplied records.
- `validation-results.csv`: three task-required validation cases.
- `run_reference_model.py` and `simulation-log.txt`: reproducible Python reference-model checks.
- `REPORT.md`: short report, assumptions, limitations and workflow.

## Inferred behavior
The input dataset has only one row with expected output `1`: T08, where reset=0, enable=1, input_a=1 and input_b=1. All rows with reset=1 have output 0. The smallest simple combinational rule matching all 16 records is:

`output_y = 0` when `reset=1`; otherwise `output_y = enable AND input_a AND input_b`.

This is an inference from the supplied practice data. The source files do not explicitly specify reset polarity, timing, clocking, or a formal logic equation.

## Reproduction
1. Open the folder in a SystemVerilog simulator such as Icarus Verilog, Questa, ModelSim or Vivado Simulator.
2. Compile `digital_controller.sv` and `tb_digital_controller.sv`.
3. Run the testbench and inspect the printed PASS/FAIL lines and summary.
4. To reproduce the included reference-model evidence with Python 3, run:
   `python3 run_reference_model.py`

Example Icarus commands (if installed):
- `iverilog -g2012 -o sim digital_controller.sv tb_digital_controller.sv`
- `vvp sim`

## Evidence status
The environment used to prepare this package did not have an HDL simulator installed. Therefore `simulation-log.txt` is explicitly a Python reference-model run, not a captured Icarus/ModelSim/Questa execution. The SystemVerilog testbench is supplied and ready to run in an HDL simulator. Do not represent the Python log as HDL simulator output.

## Validation
- Normal case: expected 1, observed 1.
- Missing input: `input_a=X`; expected unknown, observed unknown.
- Constraint violation: `input_b=Z`, although the documented input constraint is binary 0/1; expected unknown, observed unknown.

## Limitations
- This is a combinational baseline reconstructed from the provided table because no preceding task output was supplied.
- No clock, latency, sequential state, or reset duration is described by the source materials.
- X/Z checks model incomplete or invalid four-state inputs; physical hardware does not operate with literal X/Z values.
- No claim is made about real hardware or a real client system. All data is fictional practice data.
