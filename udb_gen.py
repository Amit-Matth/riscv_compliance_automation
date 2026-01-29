import argparse
import json
import yaml
import sys

def parse_isa_string(isa_str):
    """
    Parses a RISC-V ISA string (e.g., 'rv32imac') into a dictionary of features.
    """
    isa_str = isa_str.lower()
    
    if isa_str.startswith("rv32"):
        xlen = 32
        extensions = isa_str[4:]
    elif isa_str.startswith("rv64"):
        xlen = 64
        extensions = isa_str[4:]
    else:
        raise ValueError("ISA string must start with rv32 or rv64")

    # Basic dictionary for UDB
    udb = {
        "xlen": xlen,
        "extensions": [],
        "modes": ["machine"] # Defaulting to machine mode
    }

    # Map characters to extension names
    # This is a simplified mapping for demonstration
    ext_map = {
        'i': "I",
        'm': "M",
        'a': "A",
        'c': "C",
        'f': "F",
        'd': "D",
        'v': "V",
        'h': "H"
    }

    for char in extensions:
        if char in ext_map:
            udb["extensions"].append(ext_map[char])
        elif char == 'g':
             udb["extensions"].extend(["I", "M", "A", "F", "D"])
    
    # Sort extensions for consistency
    udb["extensions"] = sorted(list(set(udb["extensions"])))
    
    return udb

def main():
    parser = argparse.ArgumentParser(description="Generate RISC-V Unified Database (UDB) file.")
    parser.add_argument("--isa", required=True, help="ISA string (e.g., rv32imc, rv64gc)")
    parser.add_argument("--output", default="udb.json", help="Output file path (default: udb.json)")
    parser.add_argument("--format", choices=["json", "yaml"], default="json", help="Output format")

    args = parser.parse_args()

    try:
        udb_data = parse_isa_string(args.isa)
        
        # Add some metadata
        final_data = {
            "core": {
                "name": "Generic RISC-V Core",
                "isa": args.isa,
                "configuration": udb_data
            }
        }

        if args.format == "json":
            with open(args.output, 'w') as f:
                json.dump(final_data, f, indent=4)
        else:
            with open(args.output, 'w') as f:
                yaml.dump(final_data, f, default_flow_style=False)
        
        print(f"Successfully generated UDB file: {args.output}")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
