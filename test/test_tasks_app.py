import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


ARREL = Path(__file__).resolve().parent.parent
SCRIPT = ARREL / "src" / "tasks_app.py"
MODEL = ARREL / "src" / "models.py"


@pytest.fixture
def projecte_aillat(tmp_path):
    directori_src = tmp_path / "src"
    directori_src.mkdir()
    shutil.copy2(MODEL, directori_src / "models.py")
    shutil.copy2(SCRIPT, directori_src / "tasks_app.py")

    directori_dades = tmp_path / "data"
    directori_dades.mkdir()
    fitxer_tasques = directori_dades / "tasks.json"
    fitxer_tasques.write_text("[]", encoding="utf-8")
    return tmp_path, fitxer_tasques


@pytest.fixture
def projecte_amb_tasca_amb_data_llimit(projecte_aillat):
    _, fitxer_tasques = projecte_aillat
    tasca = {
        "id": 1,
        "títol": "Pràctica 1",
        "assignatura": "RS",
        "estat": "pendent",
        "data_llimit": "2026-12-20",
    }
    fitxer_tasques.write_text(
        json.dumps([tasca], ensure_ascii=False), encoding="utf-8"
    )
    return projecte_aillat


@pytest.fixture
def projecte_amb_tasca_sense_data_llimit(projecte_aillat):
    _, fitxer_tasques = projecte_aillat
    tasca = {
        "id": 1,
        "títol": "Pràctica 1",
        "assignatura": "RS",
        "estat": "pendent",
    }
    fitxer_tasques.write_text(
        json.dumps([tasca], ensure_ascii=False), encoding="utf-8"
    )
    return projecte_aillat


def executar_cli(projecte, *arguments, check=True):
    directori, _ = projecte
    return subprocess.run(
        [sys.executable, "src/tasks_app.py", *arguments],
        cwd=directori,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=check,
    )


def test_gs01_afegir_tasca(projecte_aillat):
    resultat = executar_cli(
        projecte_aillat,
        "add",
        "--title",
        "Pràctica 1",
        "--subject",
        "RS",
    )

    assert resultat.stdout.strip() == "Tasca [ID: 1] creada amb èxit"

    _, fitxer_tasques = projecte_aillat
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
        }
    ]


def test_gs02_llistat_buit(projecte_aillat):
    resultat = executar_cli(projecte_aillat, "list")

    assert resultat.stdout.splitlines() == ["Registre de tasques buit."]


def test_gs03_llistat_amb_tasques(projecte_aillat):
    _, fitxer_tasques = projecte_aillat
    fitxer_tasques.write_text(
        json.dumps(
            [
                {
                    "id": 1,
                    "títol": "Pràctica 1",
                    "assignatura": "RS",
                    "estat": "pendent",
                },
                {
                    "id": 2,
                    "títol": "Examen parcial",
                    "assignatura": "SO",
                    "estat": "pendent",
                },
            ],
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    resultat = executar_cli(projecte_aillat, "list")

    assert resultat.stdout.splitlines() == [
        "[1] Pràctica 1 (RS) - estat: pendent",
        "[2] Examen parcial (SO) - estat: pendent",
    ]


def test_gs04_afegir_tasca_amb_data_llimit(projecte_aillat):
    resultat = executar_cli(
        projecte_aillat,
        "add",
        "--title",
        "Pràctica 2",
        "--subject",
        "RS",
        "--due",
        "2026-12-20",
    )

    assert resultat.stdout.strip() == "Tasca [ID: 1] creada amb èxit"

    _, fitxer_tasques = projecte_aillat
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Pràctica 2",
            "assignatura": "RS",
            "estat": "pendent",
            "data_llimit": "2026-12-20",
        }
    ]


def test_gs05_afegir_tasca_sense_data_llimit(projecte_aillat):
    resultat = executar_cli(
        projecte_aillat,
        "add",
        "--title",
        "Apunts",
        "--subject",
        "SO",
    )

    assert resultat.stdout.strip() == "Tasca [ID: 1] creada amb èxit"

    _, fitxer_tasques = projecte_aillat
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Apunts",
            "assignatura": "SO",
            "estat": "pendent",
        }
    ]


def test_gs11_data_invalida_en_crear_tasca(projecte_aillat):
    directori, fitxer_tasques = projecte_aillat
    resultat = subprocess.run(
        [
            sys.executable,
            "src/tasks_app.py",
            "add",
            "--title",
            "Pràctica 3",
            "--subject",
            "RS",
            "--due",
            "2026-02-30",
        ],
        cwd=directori,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )

    assert resultat.stdout.strip() == (
        "Error: data invàlida. Cal format YYYY-MM-DD."
    )
    assert json.loads(fitxer_tasques.read_text(encoding="utf-8")) == []


def test_gs06_modificacio_del_titol(projecte_amb_tasca_amb_data_llimit):
    resultat = executar_cli(
        projecte_amb_tasca_amb_data_llimit,
        "update",
        "--id",
        "1",
        "--title",
        "Pràctica 1 revisada",
    )

    assert resultat.stdout.strip() == "Tasca [ID: 1] modificada amb èxit"

    _, fitxer_tasques = projecte_amb_tasca_amb_data_llimit
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Pràctica 1 revisada",
            "assignatura": "RS",
            "estat": "pendent",
            "data_llimit": "2026-12-20",
        }
    ]


def test_gs07_modificacio_de_l_assignatura(
    projecte_amb_tasca_amb_data_llimit,
):
    resultat = executar_cli(
        projecte_amb_tasca_amb_data_llimit,
        "update",
        "--id",
        "1",
        "--subject",
        "RS2",
    )

    assert resultat.stdout.strip() == "Tasca [ID: 1] modificada amb èxit"

    _, fitxer_tasques = projecte_amb_tasca_amb_data_llimit
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Pràctica 1",
            "assignatura": "RS2",
            "estat": "pendent",
            "data_llimit": "2026-12-20",
        }
    ]


def test_gs08_modificacio_de_la_data_llimit(
    projecte_amb_tasca_amb_data_llimit,
):
    resultat = executar_cli(
        projecte_amb_tasca_amb_data_llimit,
        "update",
        "--id",
        "1",
        "--due",
        "2026-12-23",
    )

    assert resultat.stdout.strip() == "Tasca [ID: 1] modificada amb èxit"

    _, fitxer_tasques = projecte_amb_tasca_amb_data_llimit
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
            "data_llimit": "2026-12-23",
        }
    ]


def test_gs09_modificacio_sense_atributs(
    projecte_amb_tasca_sense_data_llimit,
):
    resultat = executar_cli(
        projecte_amb_tasca_sense_data_llimit,
        "update",
        "--id",
        "1",
        check=False,
    )

    assert resultat.stdout.strip() == (
        "Error: cal indicar almenys un atribut (--title, --subject o --due)."
    )

    _, fitxer_tasques = projecte_amb_tasca_sense_data_llimit
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
        }
    ]


def test_gs10_modificacio_amb_id_inexistent(
    projecte_amb_tasca_sense_data_llimit,
):
    resultat = executar_cli(
        projecte_amb_tasca_sense_data_llimit,
        "update",
        "--id",
        "99",
        "--title",
        "Prova",
        check=False,
    )

    assert resultat.stdout.strip() == (
        "Error: no existeix la tasca amb ID 99."
    )

    _, fitxer_tasques = projecte_amb_tasca_sense_data_llimit
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
        }
    ]


def test_gs12_data_invalida_en_modificar(
    projecte_amb_tasca_amb_data_llimit,
):
    resultat = executar_cli(
        projecte_amb_tasca_amb_data_llimit,
        "update",
        "--id",
        "1",
        "--due",
        "2026-13-01",
        check=False,
    )

    assert resultat.stdout.strip() == (
        "Error: data invàlida. Cal format YYYY-MM-DD."
    )

    _, fitxer_tasques = projecte_amb_tasca_amb_data_llimit
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
            "data_llimit": "2026-12-20",
        }
    ]


def test_gs22_modificacio_simultania_dels_tres_atributs(
    projecte_amb_tasca_amb_data_llimit,
):
    resultat = executar_cli(
        projecte_amb_tasca_amb_data_llimit,
        "update",
        "--id",
        "1",
        "--title",
        "Nou títol",
        "--subject",
        "Nova assignatura",
        "--due",
        "2026-12-23",
    )

    assert resultat.stdout.strip() == "Tasca [ID: 1] modificada amb èxit"

    _, fitxer_tasques = projecte_amb_tasca_amb_data_llimit
    tasques = json.loads(fitxer_tasques.read_text(encoding="utf-8"))
    assert tasques == [
        {
            "id": 1,
            "títol": "Nou títol",
            "assignatura": "Nova assignatura",
            "estat": "pendent",
            "data_llimit": "2026-12-23",
        }
    ]


def test_task_2_1_model_serialitza_data_llimit():
    sys.path.insert(0, str(ARREL / "src"))
    from models import Task

    tasca = Task(
        id=1,
        titol="Pràctica 2",
        assignatura="RS",
        data_llimit="2026-12-20",
    )
    assert tasca.to_dict() == {
        "id": 1,
        "títol": "Pràctica 2",
        "assignatura": "RS",
        "estat": "pendent",
        "data_llimit": "2026-12-20",
    }


def test_task_2_1_model_omet_data_llimit_quan_absent():
    sys.path.insert(0, str(ARREL / "src"))
    from models import Task

    tasca = Task(id=1, titol="Apunts", assignatura="SO")
    assert "data_llimit" not in tasca.to_dict()


def test_task_2_1_model_carrega_tasca_antiga_sense_data_llimit():
    sys.path.insert(0, str(ARREL / "src"))
    from models import Task

    tasca = Task.from_dict(
        {
            "id": 1,
            "títol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
        }
    )
    assert tasca.data_llimit is None
    assert tasca.to_dict() == {
        "id": 1,
        "títol": "Pràctica 1",
        "assignatura": "RS",
        "estat": "pendent",
    }


def test_task_2_1_model_carrega_data_llimit_null():
    sys.path.insert(0, str(ARREL / "src"))
    from models import Task

    tasca = Task.from_dict(
        {
            "id": 1,
            "títol": "Pràctica 1",
            "assignatura": "RS",
            "estat": "pendent",
            "data_llimit": None,
        }
    )
    assert tasca.data_llimit is None


def test_task_2_1_cli_compatible_amb_tasca_sense_data_llimit(projecte_aillat):
    _, fitxer_tasques = projecte_aillat
    fitxer_tasques.write_text(
        json.dumps(
            [
                {
                    "id": 1,
                    "títol": "Pràctica 1",
                    "assignatura": "RS",
                    "estat": "pendent",
                }
            ],
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    resultat = executar_cli(projecte_aillat, "list")

    assert resultat.stdout.splitlines() == [
        "[1] Pràctica 1 (RS) - estat: pendent",
    ]
