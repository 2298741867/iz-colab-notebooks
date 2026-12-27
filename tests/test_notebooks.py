import ast
import json
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient
from nbformat.validator import validate

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = [
    ROOT / "notebooks" / "iZ.WorlD.ipynb",
    ROOT / "notebooks" / "Copy_of_iZ_WorlD.ipynb",
]


def _load_notebook(path: Path):
    return json.loads(path.read_text())


def _code_sources(nb):
    for index, cell in enumerate(nb["cells"]):
        if cell.get("cell_type") == "code":
            yield index, "".join(cell.get("source", []))


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.name)
def test_notebook_schema_is_valid(path):
    notebook = nbformat.read(path, as_version=4)
    validate(notebook)


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.name)
def test_notebook_code_cells_parse(path):
    notebook = _load_notebook(path)
    for index, source in _code_sources(notebook):
        cleaned = []
        for line in source.splitlines():
            if line.lstrip().startswith(("!", "%")):
                cleaned.append("# MAGIC " + line)
            else:
                cleaned.append(line)
        ast.parse("\n".join(cleaned), filename=f"{path.name}:cell{index}")


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.name)
def test_drive_mount_cell_skips_outside_colab(path):
    notebook = _load_notebook(path)
    mount_cells = [
        source
        for _, source in _code_sources(notebook)
        if "from google.colab import drive" in source
    ]
    assert mount_cells, f"{path.name} is missing the Google Drive mount cell"
    for source in mount_cells:
        assert "except ImportError" in source
        namespace = {}
        exec(compile(source, f"{path.name}:drive-mount", "exec"), namespace, namespace)


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.name)
def test_horizon_length_matches_gregorian_year(path):
    notebook = _load_notebook(path)
    first_code = next(source for _, source in _code_sources(notebook))
    namespace = {}
    exec(compile(first_code, f"{path.name}:horizon", "exec"), namespace, namespace)
    calculate_horizon = namespace["calculate_horizon"]
    assert calculate_horizon(2027) == 13
    assert calculate_horizon(2028) == 14
    assert calculate_horizon(2100) == 13
    assert calculate_horizon(2000) == 14


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.name)
def test_notebook_executes_without_errors(path):
    notebook = nbformat.read(path, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=180,
        kernel_name="python3",
        resources={"metadata": {"path": str(ROOT)}},
    )
    client.execute()
    for index, cell in enumerate(notebook.cells):
        if cell.get("cell_type") != "code":
            continue
        errors = [output for output in cell.get("outputs", []) if output.get("output_type") == "error"]
        assert not errors, f"{path.name} cell {index} failed: {errors[0].get('ename')}: {errors[0].get('evalue')}"


def test_copy_notebook_colab_badge_points_to_this_repo():
    notebook = _load_notebook(ROOT / "notebooks" / "Copy_of_iZ_WorlD.ipynb")
    markdown = "".join(notebook["cells"][0].get("source", []))
    assert "2298741867/iz-colab-notebooks/blob/main/notebooks/Copy_of_iZ_WorlD.ipynb" in markdown
    assert "2298741867/.github/blob/main/Copy_of_iZ_WorlD.ipynb" not in markdown
