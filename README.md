# Estimare ritm de lucru și optimizare timp

Aici am pus codul din `proiect.py` care estimează ritmul de lucru pe mai multe activități, calculează un scor zilnic pe baza priorităților și ajustează orele alocate când se depășește limita zilnică.

## Ce face
- **Predicție simplă (medie ponderată):** ia istoricul pe 4 zile pentru 3 activități și calculează ritmul estimat dând greutate mai mare zilelor mai recente (`ponderi = [0.1, 0.2, 0.3, 0.4]`).
- **Calcule cu vectori și matrice:** înmulțește orele alocate pe 2 zile cu ritmul estimat și face produsul scalar cu vectorul de priorități ca să scoată un scor pe fiecare zi.
- **Optimizare zilnică:** dacă totalul de ore dintr-o zi sare de `6.0` ore, scalează proporțional timpii (`limita_ore_zi / total_zi`) și recalculează scorul.

## Cu ce e făcut
- Limbaj: Python 3 (doar funcții și liste standard, fără biblioteci externe)
- Fișier principal: `proiect.py` – conține toate cele trei etape (predicție, scor pe zi, optimizare) și afișează rezultatele în consolă
