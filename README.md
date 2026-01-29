# RISC-V Compliance Automation Tool

This project provides automation scripts to assist with RISC-V compliance testing, supporting the goals of the LFX mentorship project.

## Scripts

### 1. `udb_gen.py`
Generates Unified Database (UDB) files (JSON format) specifying the extensions and parameters supported by a RISC-V core.

### 2. `linker_gen.py`
Generates a GNU linker script (`.ld`) based on a core's memory map configuration.

### 3. `runner.py`
A test runner that executes compliance tests (simulated) and parses logs to report Pass/Fail status.

## Usage

1. **Generate UDB**:
   ```bash
   python3 udb_gen.py --isa rv32imc --output core_config.json
   ```

2. **Generate Linker Script**:
   ```bash
   python3 linker_gen.py --ram-start 0x80000000 --ram-size 0x10000 --output link.ld
   ```

3. **Run Tests**:
   ```bash
   python3 runner.py --test-dir ./tests --config core_config.json
   ```
