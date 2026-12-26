import wave
def write(name, data):
    with wave.open(name+".wav","wb") as out:
        out.setparams((1,2,16000,0,"NONE","not compressed"))
        out.writeframes(data)
with open("inputs.tsv","w") as out:
    for lang,filename,points in [
        ("pl","pl_pl-1735__row_000378",(1984,1992,2000)),
        ("ar","ar_eg-1795__row_000336",(1744,1760,1776))
    ]:
        with wave.open("model/tests/audio/"+filename+".wav") as f:
            speech=f.readframes(f.getnframes())
        for pos in points:
            for ms in (1600,3200):
                name=f"{lang}-{pos}-{ms}"
                write(name,speech[:320*pos]+bytes(ms*32)+speech[320*pos:])
                print(lang,"verbatim",name+".wav",sep="\t",file=out)
