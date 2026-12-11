line = "My phone died at 1%, taking my maps, my dignity, and the last photo of where I parked."
print(line, end="")
import os; os.makedirs('/output', exist_ok=True); open('/output/entry.txt','w').write(line)

