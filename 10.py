def nusxa(manba, nishon):
    try:
      with open(manba, "r", encoding="utf-8") as f:
       qatorlar = f.read().splitlines()
    except FileNotFoundError:
     return False

    qatorlar.reverse()

    with open(nishon, "w", encoding="utf-8") as f:
     for qator in qatorlar:
      f.write(qator + "\n")

    return True
