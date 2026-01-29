import argparse
import sys

def generate_linker_script(ram_start, ram_size, stack_size, output_file):
    """
    Generates a basic GNU linker script for a RISC-V core.
    """
    
    # Calculate stack top (usually end of RAM)
    # This is a simplified view; often stack grows down from the end of RAM.
    
    linker_template = f"""/* Generated Linker Script for RISC-V */

OUTPUT_ARCH( "riscv" )

ENTRY( _start )

MEMORY
{{
  ram (wxa!ri) : ORIGIN = {ram_start}, LENGTH = {ram_size}
}}

SECTIONS
{{
  .text : {{
    PROVIDE(_text_start = .);
    *(.text.init) *(.text .text.*)
    PROVIDE(_text_end = .);
  }} >ram

  .rodata : {{
    PROVIDE(_rodata_start = .);
    *(.rodata .rodata.*)
    PROVIDE(_rodata_end = .);
  }} >ram

  .data : {{
    . = ALIGN(4096);
    PROVIDE(_data_start = .);
    *(.sdata .sdata.*) *(.data .data.*)
    PROVIDE(_data_end = .);
  }} >ram

  .bss : {{
    PROVIDE(_bss_start = .);
    *(.sbss .sbss.*) *(.bss .bss.*)
    PROVIDE(_bss_end = .);
  }} >ram

  PROVIDE(_stack_size = {stack_size});
  PROVIDE(_stack_top = ORIGIN(ram) + LENGTH(ram));
}}
"""

    try:
        with open(output_file, "w") as f:
            f.write(linker_template)
        print(f"Successfully generated linker script: {output_file}")
    except Exception as e:
        print(f"Error writing linker script: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Generate RISC-V Linker Script.")
    parser.add_argument("--ram-start", required=True, help="Start address of RAM (e.g., 0x80000000)")
    parser.add_argument("--ram-size", required=True, help="Size of RAM (e.g., 0x10000)")
    parser.add_argument("--stack-size", default="0x1000", help="Stack size (default: 0x1000)")
    parser.add_argument("--output", default="link.ld", help="Output file path (default: link.ld)")

    args = parser.parse_args()

    generate_linker_script(args.ram_start, args.ram_size, args.stack_size, args.output)

if __name__ == "__main__":
    main()
