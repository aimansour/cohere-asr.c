"""Derive fixed controls from the 31 s, mono, 16 kHz PCM recording."""
import hashlib
import wave
from pathlib import Path

source = Path("real.wav")
assert hashlib.sha256(source.read_bytes()).hexdigest() == "19fd124aed006c0c89a6d80d71eba2f93d2abaf0449641fc13a732a5dee9ee6b"
with wave.open(str(source)) as f:
    assert (f.getsampwidth(), f.getframerate(), f.getnchannels(), f.getnframes()) == (2,16000,1,496000)
    x = f.readframes(f.getnframes())

def write(name, data):
    with wave.open(name+".wav","wb") as out:
        out.setparams((1,2,16000,0,"NONE","not compressed"))
        out.writeframes(data)

write("mute",x[:40800*2]+bytes(24000*2)+x[64800*2:])
write("cut",x[176000*2:])
write("middle",x[374400*2:430880*2]+x[:291840*2])
write("end",x[192000*2:287680*2]+x[66400*2:197920*2]+x[37600*2:69280*2])
with Path("cases.tsv").open("w") as cases:
    for mode in ("verbatim","clean"):
        for name in ("real","mute","cut","middle","end"):
            print("ar",mode,name+".wav",sep="\t",file=cases)

