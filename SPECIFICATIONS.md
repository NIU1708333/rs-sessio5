# SPECIFICATIONS.md — Sistema Tasks_app (v1.0)

## 1. Visió General
Tasks_app és una eina CLI lleugera per ajudar als estudiants a gestionar les seves tasques acadèmiques diàries.

## 2. User Stories (Històries d'Usuari)
- US-01: Com a estudiant, vull afegir una tasca amb títol i assignatura per recordar els meus deures.
- US-02: Com a estudiant, vull veure la llista de totes les tasques registrades, tant pendents com completades, per organitzar el meu temps.

## 3. Model de Dades (Mermaid)
```mermaid
classDiagram
    class Tasca {
        +int id
        +string títol
        +string assignatura
        +string estat
        +string data_llimit
    }
```
*Nota: `data_llimit` és opcional (tipus data/string, format `YYYY-MM-DD`); absent o `null` si no s'indica.*

## 4. Requisits
- RF-01 : El sistema tasks_app ha de guardar les tasques en un fitxer JSON de persistència local.
- RF-02 : Si el fitxer `data/tasks.json` no existeix, el sistema tasks_app ha de crear `data/tasks.json`  inicialitzat amb una llista JSON buida ([])
- RF-03 : El sistema tasks_app ha de proveir a l'estudiant la capacitat de crear una nova tasca amb estat 'pendent' mitjançant el comandament add --title <títol> --subject <assignatura>.
- RF-04: El sistema tasks_app ha de proveir a l'estudiant la capacitat de visualitzar totes les tasques registrades, tant pendents com completades (incloent-hi el seu ID, títol, assignatura i estat) mitjançant el comandament list.

## 5. Criteris d’acceptació i proves (Gherkin scenarios)
- GS-01: Creació correcta d'una tasca
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py add --title 'Pràctica 1' --subject 'RS'
  aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  i la tasca queda registrada al fitxer `data/tasks.json`.

- GS-02: Llistat de tasques quan `data/tasks.json` no conté registres
  Atès que la base de dades JSON no conté encara tasques
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra `Registre de tasques buit.`

- GS-03: Llistat de tasques quan data/tasks.json conté registres
  Atès que el fitxer `data/tasks.json` conté les següents tasques:
    | id | títol          | assignatura | estat   |
    | 1  | Pràctica 1     | RS          | pendent |
    | 2  | Examen parcial | SO          | pendent |
  quan l’estudiant executa `python src/tasks_app.py list`
  aleshores el sistema mostra per pantalla:
    "[1] Pràctica 1 (RS) - estat: pendent"
    "[2] Examen parcial (SO) - estat: pendent"

---

## 6. Sprint 2 — Data límit, modificació i estat de tasques

Aquesta secció estén les especificacions del Sprint 1 sense substituir-les. Les dates es comparen amb la data actual del sistema; en les proves s'utilitza una data de referència fixada (rellotge simulat) per no dependre de la data real d'execució. El camp JSON `data_llimit` és opcional: si no s'indica, resta absent o amb valor `null` i la tasca es considera sense data límit.

### 6.1 User Stories (Sprint 2)
- US-03: Com a estudiant, vull afegir una data límit a una tasca amb `add --due YYYY-MM-DD` per planificar la seva entrega.
- US-04: Com a estudiant, vull modificar el títol, l'assignatura o la data límit d'una tasca mitjançant `--id ID` per corregir errors sense recrear la tasca.
- US-05: Com a estudiant, vull marcar una tasca com a completada mitjançant una ordre CLI per seguir el meu progrés.
- US-06: Com a estudiant, vull veure `[CADUCADA]` en una tasca pendent la data límit de la qual ja ha passat per detectar retards; el marcador només s'aplica a tasques pendents, no a completades.
- US-07: Com a estudiant, vull veure `[URGENT]` en una tasca pendent que caduca en menys de 7 dies per prioritzar la feina; el marcador només s'aplica a tasques pendents, no a completades.

### 6.2 Requisits funcionals (Sprint 2)
- RF-05: El sistema tasks_app ha de crear una tasca amb estat `pendent` i una data límit opcional mitjançant `add --title <títol> --subject <assignatura> [--due YYYY-MM-DD]`, desant la data al camp `data_llimit` en format `YYYY-MM-DD`.
- RF-06: El sistema tasks_app ha de validar que `--due` sigui una data calendarística vàlida en format `YYYY-MM-DD`; si el format és invàlid o la data no existeix, ha de mostrar `Error: data invàlida. Cal format YYYY-MM-DD.` i no crear ni modificar la tasca.
- RF-07: El sistema tasks_app ha de modificar una tasca existent identificada amb `update --id ID` mitjançant els atributs opcionals `--title`, `--subject` i `--due`, que són els únics atributs modificables; ha d'actualitzar només els indicats i conservar la resta, inclòs l'estat. La data límit només es modifica quan s'indica explícitament `--due`; no s'inclou l'eliminació d'una data límit existent perquè no hi ha cap opció definida per fer-ho (si no s'indica `--due`, la data límit es conserva).
- RF-08: El sistema tasks_app ha de mostrar `Error: cal indicar almenys un atribut (--title, --subject o --due).` i no modificar la tasca quan `update --id ID` s'executi sense cap atribut modificable.
- RF-09: El sistema tasks_app ha de mostrar `Error: no existeix la tasca amb ID <ID>.` i no crear ni modificar cap registre quan l'ID indicat a `update` o `complete` no existeixi.
- RF-10: El sistema tasks_app ha de marcar com a `completada` una tasca mitjançant `complete --id ID`; si la tasca ja era completada, ha de conservar l'estat i no aplicar cap altra modificació.
- RF-11: El sistema tasks_app ha de mostrar el marcador `[CADUCADA]` al llistat d'una tasca amb estat `pendent` la data límit de la qual és anterior al dia actual.
- RF-12: El sistema tasks_app ha de mostrar el marcador `[URGENT]` al llistat d'una tasca amb estat `pendent` la data límit de la qual és igual al dia actual o d'aquí a menys de 7 dies (0 a 6 dies).
- RF-13: El sistema tasks_app no ha de mostrar `[CADUCADA]` ni `[URGENT]` per a tasques completades ni per a tasques sense data límit; els marcadors són excloents entre si i s'afegeixen al final de la línia de llistat.

### 6.3 Criteris d'acceptació i proves (Gherkin, Sprint 2)
- GS-04: Creació d'una tasca amb data límit vàlida
  Atès que el fitxer `data/tasks.json` no conté encara tasques
  Quan l'estudiant executa `python src/tasks_app.py add --title 'Pràctica 2' --subject 'RS' --due 2026-12-20`
  Aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  I la tasca queda desada amb `data_llimit: 2026-12-20` i estat `pendent`.

- GS-05: Creació d'una tasca sense data límit
  Atès que el fitxer `data/tasks.json` no conté encara tasques
  Quan l'estudiant executa `python src/tasks_app.py add --title 'Apunts' --subject 'SO'`
  Aleshores el sistema confirma `Tasca [ID: 1] creada amb èxit`
  I la tasca queda desada sense data límit i amb estat `pendent`.

- GS-06: Modificació del títol d'una tasca
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent` amb `data_llimit: 2026-12-20`
  Quan l'estudiant executa `python src/tasks_app.py update --id 1 --title 'Pràctica 1 revisada'`
  Aleshores el sistema confirma `Tasca [ID: 1] modificada amb èxit`
  I la tasca conserva l'assignatura `RS`, la data límit i l'estat `pendent`.

- GS-07: Modificació de l'assignatura d'una tasca
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent` amb `data_llimit: 2026-12-20`
  Quan l'estudiant executa `python src/tasks_app.py update --id 1 --subject 'RS2'`
  Aleshores el sistema confirma `Tasca [ID: 1] modificada amb èxit`
  I la tasca conserva el títol `Pràctica 1`, la data límit i l'estat `pendent`.

- GS-08: Modificació de la data límit d'una tasca
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent` amb `data_llimit: 2026-12-20`
  Quan l'estudiant executa `python src/tasks_app.py update --id 1 --due 2026-12-23`
  Aleshores el sistema confirma `Tasca [ID: 1] modificada amb èxit`
  I la tasca queda desada amb `data_llimit: 2026-12-23` i conserva títol, assignatura i estat.

- GS-09: Modificació sense atributs indicats
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent`
  Quan l'estudiant executa `python src/tasks_app.py update --id 1`
  Aleshores el sistema mostra `Error: cal indicar almenys un atribut (--title, --subject o --due).`
  I la tasca roman sense canvis.

- GS-10: Modificació amb un ID inexistent
  Atès que el fitxer `data/tasks.json` conté només la tasca amb ID 1
  Quan l'estudiant executa `python src/tasks_app.py update --id 99 --title 'Prova'`
  Aleshores el sistema mostra `Error: no existeix la tasca amb ID 99.`
  I cap tasca queda modificada.

- GS-11: Data invàlida en crear una tasca
  Atès que el fitxer `data/tasks.json` no conté encara tasques
  Quan l'estudiant executa `python src/tasks_app.py add --title 'Pràctica 3' --subject 'RS' --due 2026-02-30`
  Aleshores el sistema mostra `Error: data invàlida. Cal format YYYY-MM-DD.`
  I no es crea cap tasca.

- GS-12: Data invàlida en modificar una tasca
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent` amb `data_llimit: 2026-12-20`
  Quan l'estudiant executa `python src/tasks_app.py update --id 1 --due 2026-13-01`
  Aleshores el sistema mostra `Error: data invàlida. Cal format YYYY-MM-DD.`
  I la tasca conserva `data_llimit: 2026-12-20`.

- GS-13: Marcar una tasca com a completada
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent`
  Quan l'estudiant executa `python src/tasks_app.py complete --id 1`
  Aleshores el sistema confirma `Tasca [ID: 1] marcada com a completada`
  I la tasca queda desada amb estat `completada`.

- GS-14: Completar una tasca ja completada
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: completada`
  Quan l'estudiant executa `python src/tasks_app.py complete --id 1`
  Aleshores el sistema confirma `Tasca [ID: 1] marcada com a completada`
  I la tasca conserva l'estat `completada` i la resta d'atributs sense canvis.

- GS-15: Completar una tasca amb un ID inexistent
  Atès que el fitxer `data/tasks.json` conté només la tasca amb ID 1
  Quan l'estudiant executa `python src/tasks_app.py complete --id 99`
  Aleshores el sistema mostra `Error: no existeix la tasca amb ID 99.`
  I cap tasca queda modificada.

- GS-16: Llistat d'una tasca pendent caducada
  Atès que els tests fixen la data de referència (rellotge simulat) a 2026-12-16 i el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent` amb `data_llimit: 2026-12-15`
  Quan l'estudiant executa `python src/tasks_app.py list`
  Aleshores el sistema mostra `"[1] Pràctica 1 (RS) - estat: pendent [CADUCADA]"`.

- GS-17: Llistat d'una tasca pendent urgent
  Atès que els tests fixen la data de referència (rellotge simulat) a 2026-12-16 i el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent` amb `data_llimit: 2026-12-22`
  Quan l'estudiant executa `python src/tasks_app.py list`
  Aleshores el sistema mostra `"[1] Pràctica 1 (RS) - estat: pendent [URGENT]"`.

- GS-18: Llistat d'una tasca pendent amb data límit a 7 dies vista
  Atès que els tests fixen la data de referència (rellotge simulat) a 2026-12-16 i el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent` amb `data_llimit: 2026-12-23`
  Quan l'estudiant executa `python src/tasks_app.py list`
  Aleshores el sistema mostra `"[1] Pràctica 1 (RS) - estat: pendent"`
  I no mostra `[URGENT]` ni `[CADUCADA]`.

- GS-19: Llistat d'una tasca completada amb data límit passada
  Atès que els tests fixen la data de referència (rellotge simulat) a 2026-12-16 i el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: completada` amb `data_llimit: 2026-12-15`
  Quan l'estudiant executa `python src/tasks_app.py list`
  Aleshores el sistema mostra `"[1] Pràctica 1 (RS) - estat: completada"`
  I no mostra `[CADUCADA]` ni `[URGENT]`.

- GS-20: Llistat d'una tasca pendent sense data límit
  Atès que els tests fixen la data de referència (rellotge simulat) a 2026-12-16 i el fitxer `data/tasks.json` conté la tasca `[1] Apunts (SO) - estat: pendent` sense `data_llimit`
  Quan l'estudiant executa `python src/tasks_app.py list`
  Aleshores el sistema mostra `"[1] Apunts (SO) - estat: pendent"`
  I no mostra `[CADUCADA]` ni `[URGENT]`.

- GS-21: Llistat d'una tasca pendent amb data límit avui
  Atès que els tests fixen la data de referència (rellotge simulat) a 2026-12-16 i el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent` amb `data_llimit: 2026-12-16`
  Quan l'estudiant executa `python src/tasks_app.py list`
  Aleshores el sistema mostra `"[1] Pràctica 1 (RS) - estat: pendent [URGENT]"`
  I no mostra `[CADUCADA]`.

- GS-22: Modificació simultània de títol, assignatura i data límit
  Atès que el fitxer `data/tasks.json` conté la tasca `[1] Pràctica 1 (RS) - estat: pendent` amb `data_llimit: 2026-12-20`
  Quan l'estudiant executa `python src/tasks_app.py update --id 1 --title 'Nou títol' --subject 'Nova assignatura' --due 2026-12-23`
  Aleshores el sistema confirma `Tasca [ID: 1] modificada amb èxit`
  I la tasca queda desada amb títol `Nou títol`, assignatura `Nova assignatura` i `data_llimit: 2026-12-23`, i conserva l'estat `pendent`.

### 6.4 Casos límit
| Cas límit | Comportament requerit | Escenaris |
| --- | --- | --- |
| ID inexistent a `update` o `complete` | Error `Error: no existeix la tasca amb ID <ID>.`; cap modificació | GS-10, GS-15 |
| Data invàlida a `add` o `update` | Error `Error: data invàlida. Cal format YYYY-MM-DD.`; cap creació ni modificació | GS-11, GS-12 |
| `update` sense atributs indicats | Error `Error: cal indicar almenys un atribut (--title, --subject o --due).`; tasca intacta | GS-09 |
| Tasca ja completada | `complete` és idempotent; no mostra marcadors encara que la data hagi passat | GS-14, GS-19 |
| Tasca sense data límit | Es mostra sense marcadors | GS-05, GS-20 |
