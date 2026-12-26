from pathlib import Path
import array,wave
with wave.open("model/tests/audio/pt_br-1829__row_000739.wav") as f:
 assert f.getframerate()==16000 and f.getnchannels()==1 and f.getsampwidth()==2
 pt=f.readframes(84800)
with Path("inputs.tsv").open("w") as lines:
 for ms,gain in [(1660,1),(1660,4),(1660,16),(1580,1),(1620,1),(1700,1),(1740,1),(1820,1),(0,1)]:
    name=f"pt-{ms}-{gain}.wav"
    samples=array.array('h',pt[:32*ms])
    data=array.array('h',[round(x/gain) for x in samples]).tobytes().ljust(128000,b'\0')+pt
    with wave.open(name,'wb') as out:
        out.setparams((1,2,16000,0,'NONE','not compressed'))
        out.writeframes(data)
    print('pt','verbatim',name,sep='\t',file=lines)

