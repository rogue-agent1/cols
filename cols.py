#!/usr/bin/env python3
"""cols - Extract and format columns from text. Zero deps."""
import sys
def main():
    delim = None
    out_delim = "\t"
    columns = []
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "-d": delim = args[i+1]; i += 2
        elif args[i] == "-o": out_delim = args[i+1]; i += 2
        else: columns.extend(int(x)-1 for x in args[i].split(",")); i += 1
    if not columns: columns = list(range(100))
    for line in sys.stdin:
        parts = line.rstrip().split(delim) if delim else line.rstrip().split()
        selected = [parts[c] if c < len(parts) else "" for c in columns]
        print(out_delim.join(selected))
if __name__ == "__main__": main()
