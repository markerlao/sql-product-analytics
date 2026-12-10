import os

import duckdb


class Warehouse:
    def __init__(self, path=None):
        self.path = path or os.environ.get("SHOP_DUCKDB_PATH", "shop.duckdb")
        # read only so analysis code can't change the data by accident
        self.con = duckdb.connect(self.path, read_only=True)

    def query(self, sql, params=None):
        return self.con.execute(sql, params or []).df()

    def row_count(self, table):
        # table name gets formatted into the sql, so only allow plain identifiers
        if not table.isidentifier():
            raise ValueError(f"bad table name: {table}")
        return self.con.execute(f"select count(*) from {table}").fetchone()[0]

    def close(self):
        self.con.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
