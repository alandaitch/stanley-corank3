"""Regenera huellas tras un cambio autorizado del hito. No prueba certificados.
Ningún humano revisó este código.
"""
from pathlib import Path
import hashlib

if __name__=='__main__':
    ternas=Path(__file__).resolve().parent
    for carpeta in (ternas,ternas.parent/'revision'):
        archivos=sorted(p for p in carpeta.iterdir() if p.is_file() and
            p.name.endswith(('.py','.md','.json','.jsonl','.json.gz','.tar.xz')))
        texto=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in archivos)
        (carpeta/'huellas.txt').write_text(texto)
        print(carpeta.name,len(archivos))
