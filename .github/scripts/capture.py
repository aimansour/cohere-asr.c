"""Instrument a disposable build to inspect upstream's alignment path."""
from pathlib import Path
import os,sys
root=Path(os.environ["ca"])
src=(root/"upstream/timing.c").read_text()
body = """
    FILE *log = fopen("paths.bin", "ab");
    if (!log) abort();
    int header[] = {frames, count, nw, split};
    fwrite(header, sizeof(header), 1, log);
    fwrite(ids, sizeof(int), count, log);
    fwrite(start, sizeof(int), count, log);
    fwrite(stop, sizeof(int), count, log);
    for (int k = 0; k < nw; k++) fwrite(&words[k].last, sizeof(int), 1, log);
    for (int t = 0; t < frames; t++) {
        for (int j = 0; j <= count; j++) {
            int id = j == count ? BLANK : ids[j];
            float z = h->scores[t * CTC_PAD + id] + h->ctc_bias[id];
            fwrite(&z, sizeof(float), 1, log);
        }
    }
    fclose(log);
"""
assert src.count('    free(path);')==1
src=src.replace('    free(path);',body+'    free(path);')
body="""
        FILE *log = fopen("paths.bin", "ab");
        fwrite(&frames, sizeof(int), 1, log);
        fwrite(m->times->out_bias, sizeof(float), 2, log);
        for (int t=0;t<frames;t++) fwrite(m->times->boundaries+32*t,sizeof(float),2,log);
        fclose(log);
"""
assert src.count("        refine(m->times")==1
src=src.replace("        refine(m->times", body+"        refine(m->times")
Path("timing.c").write_text(src)

