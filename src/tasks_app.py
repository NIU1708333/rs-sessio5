import argparse
import json
from datetime import datetime
from pathlib import Path

try:
    from models import Task
except ImportError:
    from src.models import Task


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "tasks.json"
ERROR_DATA_INVALIDA = "Error: data invàlida. Cal format YYYY-MM-DD."
ERROR_ATRIBUTS = (
    "Error: cal indicar almenys un atribut (--title, --subject o --due)."
)
ERROR_ID_NO_EXISTEIX = "Error: no existeix la tasca amb ID {identificador}."


def carregar_tasques():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]", encoding="utf-8")
        return []
    with DATA_FILE.open(encoding="utf-8") as fitxer:
        dades = json.load(fitxer)
    return [Task.from_dict(registre) for registre in dades]


def desar_tasques(tasques):
    with DATA_FILE.open("w", encoding="utf-8") as fitxer:
        json.dump(
            [tasca.to_dict() for tasca in tasques],
            fitxer,
            ensure_ascii=False,
            indent=2,
        )
        fitxer.write("\n")


def data_valida(data_llimit):
    if len(data_llimit) != 10:
        return False
    if data_llimit[4] != "-" or data_llimit[7] != "-":
        return False
    if not (
        data_llimit[:4].isdigit()
        and data_llimit[5:7].isdigit()
        and data_llimit[8:].isdigit()
    ):
        return False
    try:
        datetime.strptime(data_llimit, "%Y-%m-%d")
    except ValueError:
        return False
    return True


def afegir_tasca(titol, assignatura, data_llimit=None):
    if data_llimit is not None and not data_valida(data_llimit):
        print(ERROR_DATA_INVALIDA)
        return
    tasques = carregar_tasques()
    identificador = max((tasca.id for tasca in tasques), default=0) + 1
    tasca = Task(
        id=identificador,
        titol=titol,
        assignatura=assignatura,
        estat="pendent",
        data_llimit=data_llimit,
    )
    tasques.append(tasca)
    desar_tasques(tasques)
    print(f"Tasca [ID: {identificador}] creada amb èxit")


def actualitzar_tasca(
    identificador, titol=None, assignatura=None, data_llimit=None
):
    if titol is None and assignatura is None and data_llimit is None:
        print(ERROR_ATRIBUTS)
        return
    if data_llimit is not None and not data_valida(data_llimit):
        print(ERROR_DATA_INVALIDA)
        return

    tasques = carregar_tasques()
    tasca = next(
        (element for element in tasques if element.id == identificador),
        None,
    )
    if tasca is None:
        print(ERROR_ID_NO_EXISTEIX.format(identificador=identificador))
        return

    if titol is not None:
        tasca.titol = titol
    if assignatura is not None:
        tasca.assignatura = assignatura
    if data_llimit is not None:
        tasca.data_llimit = data_llimit

    desar_tasques(tasques)
    print(f"Tasca [ID: {identificador}] modificada amb èxit")


def llistar_tasques():
    tasques = carregar_tasques()
    if not tasques:
        print("Registre de tasques buit.")
        return
    for tasca in tasques:
        print(
            f"[{tasca.id}] {tasca.titol} "
            f"({tasca.assignatura}) - estat: {tasca.estat}"
        )


def construir_parser():
    parser = argparse.ArgumentParser(
        description="Gestiona les tasques acadèmiques."
    )
    subparsers = parser.add_subparsers(dest="comandament", required=True)

    parser_add = subparsers.add_parser("add", help="Crea una tasca nova.")
    parser_add.add_argument(
        "--title", required=True, help="Títol de la tasca."
    )
    parser_add.add_argument(
        "--subject", required=True, help="Assignatura de la tasca."
    )
    parser_add.add_argument(
        "--due", help="Data límit de la tasca en format YYYY-MM-DD."
    )

    parser_update = subparsers.add_parser(
        "update", help="Modifica una tasca existent."
    )
    parser_update.add_argument(
        "--id", required=True, type=int, help="ID de la tasca a modificar."
    )
    parser_update.add_argument("--title", help="Títol nou de la tasca.")
    parser_update.add_argument(
        "--subject", help="Assignatura nova de la tasca."
    )
    parser_update.add_argument(
        "--due", help="Data límit nova en format YYYY-MM-DD."
    )

    subparsers.add_parser("list", help="Mostra totes les tasques.")
    return parser


def main():
    arguments = construir_parser().parse_args()
    if arguments.comandament == "add":
        afegir_tasca(arguments.title, arguments.subject, arguments.due)
    elif arguments.comandament == "update":
        actualitzar_tasca(
            arguments.id,
            titol=arguments.title,
            assignatura=arguments.subject,
            data_llimit=arguments.due,
        )
    elif arguments.comandament == "list":
        llistar_tasques()


if __name__ == "__main__":
    main()
