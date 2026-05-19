import glob, os
from menu import TxtPersistence

p = TxtPersistence(os.path.join(os.path.abspath('.'), 'Data', 'txt'))
files = sorted(glob.glob('Data/txt/*_todos_*.txt'))
if not files:
    print('NO_FILES')
else:
    for f in files:
        ok = p.verify(f)
        print(os.path.basename(f), 'OK' if ok else 'CORRUPT')
