# TASKS.md - Tasks_app

## Increment 1: MVP - Creació i Llistat de Tasques

Objectiu: Tenir una versió CLI funcional per afegir i consultar tasques en JSON.

### Tasques d'Execució:

- [x] Tasca 1.1: Crear estructura de directoris (`src/`, `test/`, `data/`) i fitxer `data/tasks.json` inicial. (Requisits RF-01 i RF-02)
- [x] Tasca 1.2: Implementar model de dades `Task` a `src/models.py` amb mètodes de serialització JSON.
- [x] Tasca 1.3: Desenvolupar Tasks_app a `src/tasks_app.py` amb opcions `add` i `list`. (Requisits RF-03 i RF-04)
- [x] Tasca 1.4: Crear test d'integració a `test/test_tasks_app.py` segons els escenaris GS-01, GS-02 i GS-03.
- [x] Tasca 1.5: Validar execució amb OpenCode i verificar que tots els tests passen (`python3 -m pytest test`).

## Increment 2: Sprint 2 — Data límit, modificació i estat de tasques

Objectiu: Incorporar la data límit, la modificació per ID, la finalització de tasques i els marcadors `[CADUCADA]` i `[URGENT]` segons `SPECIFICATIONS.md` (secció 6). Les tasques s'executen en l'ordre indicat: model → comandes → marcadors → tests → validació.

### Tasques d'Execució:

- [x] Tasca 2.1: Estendre el model `Task` amb el camp opcional `data_llimit` i la seva serialització JSON, mantenint les tasques sense data límit. (Requisits RF-05 i RF-13; escenaris GS-04, GS-05 i GS-20)
- [ ] Tasca 2.2: Afegir l'argument `--due YYYY-MM-DD` a l'ordre `add`, validar la data i desar-la al camp `data_llimit`. (Requisits RF-05 i RF-06; escenaris GS-04, GS-05 i GS-11)
- [ ] Tasca 2.3: Implementar l'ordre `update --id ID` amb `--title`, `--subject` i `--due`, modificant només els atributs indicats, inclosa la modificació simultània dels tres, i validant atributs omesos, ID inexistent i data invàlida. (Requisits RF-06, RF-07, RF-08 i RF-09; escenaris GS-06, GS-07, GS-08, GS-09, GS-10, GS-12 i GS-22)
- [ ] Tasca 2.4: Implementar l'ordre `complete --id ID` per portar l'estat a `completada`, amb comportament idempotent i validació d'ID inexistent. (Requisits RF-09 i RF-10; escenaris GS-13, GS-14 i GS-15)
- [ ] Tasca 2.5: Mostrar `[CADUCADA]` al final de la línia de `list` per a tasques pendents amb data límit anterior al dia actual. (Requisit RF-11; escenari GS-16)
- [ ] Tasca 2.6: Mostrar `[URGENT]` al final de la línia de `list` per a tasques pendents amb data límit avui o d'aquí a menys de 7 dies. (Requisit RF-12; escenaris GS-17, GS-18 i GS-21)
- [ ] Tasca 2.7: Excloure els marcadors de tasques completades i sense data límit, garantint que `[CADUCADA]` i `[URGENT]` no apareguin junts. (Requisit RF-13; escenaris GS-05, GS-19, GS-20 i GS-21)
- [ ] Tasca 2.8: Crear tests d'integració per a totes les comandes i marcadors del Sprint 2, amb una data de referència controlada (rellotge simulat) per a les proves de dates. (Requisits RF-05 a RF-13; escenaris GS-04 a GS-22)
- [ ] Tasca 2.9: Validar execució amb OpenCode i verificar que tots els tests passen (`python3 -m pytest test`). (Requisits RF-05 a RF-13; escenaris GS-04 a GS-22)
