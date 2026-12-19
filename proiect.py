# 1. AI / PREDICȚIE SIMPLĂ:
# Istoric (4 zile) al ritmului de lucru pentru 3 activități (fiecare rând = o zi)
istoric_ritm = [
    [1.0, 1.2, 0.8],
    [1.1, 1.2, 0.9],
    [1.2, 1.3, 1.0],
    [1.3, 1.4, 1.1]
]

# Ponderi pentru cele 4 zile (suma lor este 1.0; ultimele zile cântăresc mai mult)
ponderi = [0.1, 0.2, 0.3, 0.4]

nr_zile_istoric = len(istoric_ritm)
nr_activitati = len(istoric_ritm[0])

# Calculăm ritmul estimat pentru fiecare activitate: sumă(pondere[z] * ritm[z][a])
ritm_estimat = []
for a in range(nr_activitati):
    suma = 0.0
    for z in range(nr_zile_istoric):
        suma += ponderi[z] * istoric_ritm[z][a]
    ritm_estimat.append(suma)

print("Ritmul estimat pe activitate:", [round(x, 2) for x in ritm_estimat])

# 2. ALGEBRĂ (VECTORI ȘI MATRICE):
# Prioritatea fiecărei activități
prioritate = [4.0, 5.0, 3.0]

# Timpul (în ore) alocat pe 2 zile (rânduri) pentru 3 activități (coloane)
timp_alocat = [
    [2.0, 2.5, 1.5],  # Ziua 1 -> 6.0 ore
    [1.5, 3.0, 2.0]   # Ziua 2 -> 6.5 ore
]

# Progresul estimat = timp_alocat * ritm_estimat (element cu element pe fiecare zi)
progres_estimat = []
for zi in timp_alocat:
    rand_progres = []
    for a in range(nr_activitati):
        rand_progres.append(zi[a] * ritm_estimat[a])
    progres_estimat.append(rand_progres)

# Scorul pe fiecare zi = produs scalar între progresul zilei și vectorul de prioritate
scor_pe_zi = []
for rand_progres in progres_estimat:
    scor = 0.0
    for a in range(nr_activitati):
        scor += rand_progres[a] * prioritate[a]
    scor_pe_zi.append(scor)

print("Scorul estimat pe fiecare zi (înainte de optimizare):", [round(x, 2) for x in scor_pe_zi])

# 3. OPTIMIZARE:
# Limită maximă de ore pe zi
limita_ore_zi = 6.0
timp_optim = []

for zi in timp_alocat:
    total_zi = sum(zi)
    if total_zi > limita_ore_zi:
        factor = limita_ore_zi / total_zi
        zi_noua = [ore * factor for ore in zi]
    else:
        zi_noua = zi[:]
    timp_optim.append(zi_noua)

# Recalculăm progresul și scorul după optimizare
scor_optim_pe_zi = []
for zi in timp_optim:
    scor = 0.0
    for a in range(nr_activitati):
        progres = zi[a] * ritm_estimat[a]
        scor += progres * prioritate[a]
    scor_optim_pe_zi.append(scor)

print("\nTimp optim pe zi (limita =", limita_ore_zi, "ore):")
for zi in timp_optim:
    print([round(ore, 2) for ore in zi])

print("Scorul estimat după optimizare:", [round(x, 2) for x in scor_optim_pe_zi])

