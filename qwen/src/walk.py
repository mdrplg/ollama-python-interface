from pathlib import Path
from collections import namedtuple

PySource=namedtuple('PySource', ['path', 'text'])
Notes=[]
here=Path().resolve()
for Current, Dirz, Files in here.walk(top_down=True):
    print(f"Dir: {Current}  Dirs: {len(Dirz)}  Files: {len(Files)}")
    for f in Files:
        F = Path(Current) / f
        if F.suffix=='.py':
            T = F.read_text()
            Notes.append(PySource(path=F.as_posix(), text=T))
RptFile = here  / 'walk_report.txt'
with RptFile.open('w') as Rpt:
    for i in Notes:
        Rpt.write(f"--- {i.path} ---\n")
        Rpt.write(i.text)
        Rpt.write("\n\n")



