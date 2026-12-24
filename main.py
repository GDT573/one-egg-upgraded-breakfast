import os
entry = "Steam the egg in its shell for 6 minutes, chill and peel, then crisp it in chili crisp until lacy; serve jammy over hot rice with scallions."
os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w', encoding='utf-8').write(entry)
print(entry)
