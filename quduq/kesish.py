"""Qahramonlar varag'idan eshak va bo'taloqni shaffof fonda kesib oladi."""
import cv2, numpy as np
im = cv2.imread("qahramonlar.png")
bg = cv2.GaussianBlur(im, (0, 0), 2)
for nom, (x0, y0, x1, y1) in {"eshak": (45, 0, 560, 692), "botaloq": (840, 110, 1235, 690), "tulki": (495, 0, 790, 690)}.items():
    c = im[y0:y1, x0:x1]; h, w = c.shape[:2]
    m = np.full((h, w), cv2.GC_PR_BGD, np.uint8)
    lab = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(int)
    fon = np.median(lab[:20, -40:].reshape(-1, 3), 0)
    d = np.abs(lab - fon).sum(2)
    m[d > (70 if nom == "eshak" else 45)] = cv2.GC_PR_FGD
    b, f = np.zeros((1, 65)), np.zeros((1, 65))
    m[:, :6] = m[:, -6:] = cv2.GC_BGD
    cv2.grabCut(c, m, None, b, f, 6, cv2.GC_INIT_WITH_MASK)
    a = np.isin(m, (1, 3)).astype(np.uint8)
    n, l, st, _ = cv2.connectedComponentsWithStats(a)
    a = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
    inv = 1 - a; n, l, st, _ = cv2.connectedComponentsWithStats(inv)
    for i in range(1, n):
        if st[i, 4] < 250: a[l == i] = 1
    a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), .8)
    a = np.clip((a - .35) / .5, 0, 1)
    cv2.imwrite(f"{nom}.png", np.dstack([c, (a * 255).astype(np.uint8)]))
