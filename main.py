"""Fastest run-length encoder.

Reads the single input file in /input (one line of lowercase letters) and
writes its run-length encoding to the matching file in /output, turning
aaabbc into a3b2c1.

Method: a big-integer XOR of the data with itself shifted by one byte marks
every position that ends a run (the byte there differs from the next one).
Translating that to 0/1 marker bytes and interleaving the markers with the
letters gives a byte string that splits, on the 1 markers, into one piece
per run: a run of three a's becomes the piece b"a\\x00a\\x00a".  A dict maps
each such piece to its encoding (b"a3"); pieces for runs longer than the
precomputed table are built once on demand and cached.  All the per-run
work (split, dict lookup, join) runs in C, which is several times faster
than a Python-level loop or itertools.groupby on the large tests.

Two shapes get a shortcut: a line with no repeated letter is just the
letters interleaved with "1"s, and a line that is a single run is the
letter plus the line length.
"""

import os

# Byte translation: 0 stays 0, every other byte becomes 1.
_TO_MARKER = bytes([0] + [1] * 255)


class _RunTable(dict):
    """Maps a run piece (letter, 0, letter, 0, ..., letter) to its encoding."""

    def __missing__(self, piece):
        if not piece:
            return b""
        encoding = piece[:1] + str((len(piece) + 1) // 2).encode()
        self[piece] = encoding
        return encoding


def _build_table(max_run=10):
    table = _RunTable()
    table[b""] = b""
    for letter in range(97, 123):  # a-z
        single = bytes([letter])
        for run in range(1, max_run + 1):
            piece = (single + b"\x00") * (run - 1) + single
            table[piece] = single + str(run).encode()
    return table


_TABLE = _build_table()


def encode(data):
    """Return the run-length encoding of a line of lowercase letters."""
    if not data:
        return b""
    value = int.from_bytes(data, "little")
    markers = (value ^ (value >> 8)).to_bytes(len(data), "little")
    markers = markers.translate(_TO_MARKER)
    runs = markers.count(b"\x01")
    if runs == len(data):
        # No letter repeats: every run has length 1.
        out = bytearray(len(data) * 2)
        out[0::2] = data
        out[1::2] = b"1" * len(data)
        return bytes(out)
    if runs == 1:
        return data[:1] + str(len(data)).encode()
    expanded = bytearray(len(data) * 2)
    expanded[0::2] = data
    expanded[1::2] = markers
    pieces = bytes(expanded).split(b"\x01")
    return b"".join(map(_TABLE.__getitem__, pieces))


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().rstrip(b"\r\n")
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "wb") as f:
        f.write(encode(data))


main()
