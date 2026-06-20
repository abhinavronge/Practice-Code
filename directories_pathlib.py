from pathlib import Path

path = Path(r"C:\Users\abhir\OneDrive\Documents\Python")
print(path.exists())

path2 = Path()
for i in path2.open('*.*'):
    print(i)
