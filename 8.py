with open("matn.txt", "r", encoding="utf-8") as f:
    matn = f.read()

qator_soni = len(matn.splitlines())
soz_soni = len(matn.split())
belgi_soni = len(matn)

print("qator:", qator_soni)
print("so'z:", soz_soni)
print("belgi:", belgi_soni)
