import os,re
from pathlib import Path
i=Path(os.environ.get("MAKEFUN_INPUT_DIR","/input"))
f=sorted(i.glob("*.in"))[0];s=f.read_text().strip()
o=Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output"));o.mkdir(parents=True,exist_ok=True)
if s[0]=="E":
 r="".join(c+(str(len(m)) if len(m)>1 else "") for m,c in re.findall(r"((.)\2*)",s[2:]))
else:
 r="".join(c*int(n or 1) for c,n in re.findall(r"([a-z])(\d*)",s[2:]))
(o/(f.stem+".out")).write_text(r+"\n")
