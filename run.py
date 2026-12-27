import subprocess,sys
from pathlib import Path
for name in ['study','results','bounds','access','capacity','diagnose','plots']:
    subprocess.run([sys.executable,name+'.py'],cwd=Path(__file__).resolve().parent,check=True)
