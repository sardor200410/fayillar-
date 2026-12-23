with open("baholar.txt", "r", encoding="utf-8") as f:
    qatorlar = [q.strip() for q in f if q.strip()]

with (
    open("otganlar.txt", "w", encoding="utf-8") as otgan_f,
    open("qoldi.txt", "w", encoding="utf-8") as qoldi_f,
):
    for qator in qatorlar:
        ism, ball_str = qator.split(",")
        ball = int(ball_str.strip())
        if ball > 70:
            otgan_f.write(f"{ism.strip()},{ball}\n")
        else:
            qoldi_f.write(f"{ism.strip()},{ball}\n")

print("Bajarildi!")
print("O'tganlar:", "otganlar.txt")
print("Qolganlar:", "qoldi.txt")