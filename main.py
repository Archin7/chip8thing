import sys

# The machine has 4096 bytes of RAM. The first line of input is the size of the ROM
# in bytes (loaded at 0x200). Each later line is one hex address.


def region(addr, rom_len):
    """Return the name of the region that holds `addr`."""
    # TODO: INTERPRETER, FONT, ROM, FREE or INVALID, as described in the exercise.
    return ""


def main():
    lines = sys.stdin.read().split("\n")
    rom_len = int(lines[0].strip())
    out = []
    for line in lines[1:]:
        line = line.strip()
        if line:
            out.append(region(int(line, 16), rom_len))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
