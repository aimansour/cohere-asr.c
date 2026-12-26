import argparse, json, wave
from pathlib import Path
import additional  # prepares the sample controls, spoken year, and TSV

with wave.open("model/tests/audio/pt_br-1829__row_000739.wav") as f:
    pt = f.readframes(84800)
additional.write("partial",pt[:26560*2].ljust(4*32000, b"\0")+pt)
additional.write("complete",pt)
with Path("more.tsv").open("w") as out:
    out.write(Path("cases.tsv").read_text())
    for name in ("partial","complete"):
        print("pt","verbatim",name+".wav",sep="\t",file=out)
    for line in Path("extra.tsv").read_text().splitlines()[5:]:
        print(line,file=out)
    for lang,filename,points in [
        ("pl","pl_pl-1735__row_000378",(1984,1992,2000)),
        ("ar","ar_eg-1795__row_000336",(1744,1760,1776))
    ]:
        with wave.open("model/tests/audio/"+filename+".wav") as f:
            speech=f.readframes(f.getnframes())
        for pos in points:
            for ms in (1600,3200):
                name=f"{lang}-{pos}-{ms}"
                additional.write(name,speech[:320*pos]+bytes(ms*32)+speech[320*pos:])
                print(lang,"verbatim",name+".wav",sep="\t",file=out)
assert len(Path("more.tsv").read_text().splitlines()) == 37

