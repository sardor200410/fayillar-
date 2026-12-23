sonlar = []
with open("sonlar.txt", "r", encoding="utf-8") as f:
  for qator in f:
   for qiymat in qator.split(","):
    qiymat = qiymat.strip()
    if qiymat:
     sonlar.append(float(qiymat))

yigindi = sum(sonlar)
eng_katta = max(sonlar)
ortacha = yigindi / len(sonlar)

print("yig'indi:", yigindi)
print("max:", eng_katta)
print("o'rtacha:", ortacha)
