from samples import *
fixture="model/tests/audio/ar_eg-1795__row_000336.wav"
with wave.open(fixture) as w:
    assert w.getsampwidth()==2 and w.getframerate()==16000
    original=w.readframes(w.getnframes())
head=Path("cases.tsv").read_text().splitlines()[:5]
with Path("extra.tsv").open('w') as f:
    print(*head,sep='\n',file=f)
    print("ar","verbatim",fixture,sep="\t",file=f)
    for pos in (26880,27829,35483,42552):
        for ms in (320,480,960):
            key=f"year-{pos}-{ms}"
            write(key,original[:2*pos]+bytes(32*ms)+original[2*pos:])
            print("ar","verbatim",key+".wav",sep="\t",file=f)

