# Sentinel

Sentinel je aplikácia pre Windows, ktorá zobrazuje využitie procesora, pamäte, diskov a spustené procesy.

## Spustenie

V PowerShelli v priečinku projektu spustite:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Ak aktivácia prostredia nefunguje, použite priamo jeho Python:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Funkcie

- Využitie procesora a pamäte.
- Čítanie a zápis na disk v MB/s.
- Zoznam procesov s ich PID, CPU, pamäťou a diskovou aktivitou.
- Zoradenie procesov kliknutím na názov stĺpca.
- Obnovenie systémových údajov každú sekundu.

Niektoré procesy Windows nemusia byť dostupné na čítanie. Upozornenia a história udalostí zatiaľ nie sú zapnuté.
