import os
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def warehouse_path(tmp_path_factory):
    path = tmp_path_factory.mktemp("db") / "shop.duckdb"
    env = {**os.environ, "SHOP_DUCKDB_PATH": str(path)}
    result = subprocess.run(
        ["dbt", "build", "--profiles-dir", ".", "--project-dir", "."],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        pytest.fail(result.stdout)
    return str(path)
