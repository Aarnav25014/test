import sys
import re

input_path = sys.argv[1]
output_path = sys.argv[2]

with open(input_path, "r") as f:
    assembly_lines = f.readlines()

cleaned = []
pc = 0

#CLEANUP
for line in assembly_lines:
    line = re.split(r';|#', line)[0].strip()

    if not line:
        continue

    line = line.replace(",", " ")
    line = " ".join(line.split())

    # split label and instruction if present
    if ":" in line:
        label, rest = line.split(":", 1)
        label = label.strip()
        rest = rest.strip()

        cleaned.append((pc, label + ":"))
        pc += 1

        if rest:
            cleaned.append((pc, rest))
            pc += 1
    else:
        cleaned.append((pc, line))
        pc += 1


#FIRST PASS:BUILD SYMBOL TABLE
symbol_table = {}

for pc, instr in cleaned:
    if instr[-1]==":":
        label = instr[:-1]
        symbol_table[label] = pc



#SECOND PASS:REPLACE LABEL WITH IMMEDIATE(decimal)
final_list = []

for pc, instr in cleaned:
    # keep labels unchanged
    if instr[-1]==":":
        final_list.append((pc, instr))
        continue

    parts = instr.split()
    last_token = parts[-1]

    # if last token is a label, replace with immediate
    if last_token in symbol_table:
        label_addr = symbol_table[last_token]
        immediate = label_addr - pc   # offset
        parts[-1] = str(immediate)
        instr = " ".join(parts)

    final_list.append((pc, instr))

#----FINAL INSTRUCTION SET --> final_list
#----FINAL INSTRUCTION FORMAT -->  (opcode) s1 s2 s3
#----FINAL LABEL FORMAT --> (LABEL):
#----IMIDIATES AND PC ARE IN DECIMAL
#----ERROR HANDLING IS YET TO BE IMPLEMENTED
