# Product-Analytics-SQL

How I'd analyse a Shopee-style marketplace with SQL. The project uses dbt and DuckDB to look at where shoppers drop out between viewing a product and paying, how many come back in later weeks, and how price and rating vary across categories.

Work in progress. Day 1 has the dbt project, a staging model, tests and CI running on a tiny fixture.

## Data

| Source | What it is | Real Shopee data? |
|---|---|---|
| [REES46 eCommerce behavior data](https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store) (Kaggle) | Real view, cart and purchase events from a large multi-category online store. I use one month, sampled. | No. It's a different store, used here as a stand-in for marketplace behaviour. |
| [Bright Data Shopee sample](https://github.com/luminati-io/Shopee-dataset-samples) | 1,001 real Shopee product listings with price, rating and category. | Yes |
| `seeds/sample_events.csv` | About 40 rows I made up in the REES46 format so CI can run without downloading anything. | No, and not real data at all |

The funnel and retention numbers come from REES46, so they describe that store and not Shopee. Only the price and rating analysis uses Shopee data.

## How to run

```bash
pip install -r requirements.txt
dbt build --profiles-dir .   # builds into shop.duckdb
pytest -q                    # runs its own dbt build into a temp file
ruff check .
```

Set `SHOP_DUCKDB_PATH` to put the DuckDB file somewhere else.

## Layout

```
seeds/            tiny fixture in the REES46 schema
models/staging/   stg_events: typed, deduped events
tests/            dbt data tests (.sql) and pytest tests (.py)
analytics/        Warehouse, a small read-only DuckDB wrapper for Python code
```

## Results

Nothing measured yet. Numbers go here once the real data is loaded.

## Credits

The dbt + DuckDB project layout is adapted from [dbt-labs/jaffle_shop_duckdb](https://github.com/dbt-labs/jaffle_shop_duckdb) (Apache-2.0).

Built with AI coding assistance. The design decisions below are mine.

## Decisions & what I'd change

<!-- Write this yourself, 150-250 words. Some prompts:
- Why REES46 as a stand-in for Shopee, and what could make its funnel look different from a real Shopee funnel?
- Why dedupe exact repeated rows in staging instead of later in the funnel models?
- Why dbt + DuckDB instead of plain SQL files or pandas?
- Why a made-up fixture for CI instead of a slice of the real data?
- What would you change if you had a full year of events instead of one month?
-->
