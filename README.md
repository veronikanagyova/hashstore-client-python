# HashStore Client (Python)

Klient pre komunikáciu so serverom pomocou vlastného textového protokolu cez TCP.

## Architektúra

- `connection.py` – správa TCP spojenia
- `protocol.py` – parsovanie odpovedí servera
- `commands.py` – implementácia príkazov
- `main.py` – CLI rozhranie

## Funkcionalita

- LIST – výpis súborov
- GET – stiahnutie súboru
- UPLOAD – nahratie súboru
- DELETE – vymazanie súboru

## Použitie

```bash
python main.py list
python main.py upload test.txt "test file"
python main.py get <hash>
python main.py delete <hash>