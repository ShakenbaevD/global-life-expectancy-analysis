"""Build the self-contained 2014 explorer with the Python standard library."""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TABLES = ROOT / "results/tables"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def build():
    geography = json.loads((HERE / "map-shapes.json").read_text(encoding="utf-8"))
    coefs = {row[""]: float(row["coef"]) for row in rows(TABLES / "t16_final_model.csv")}
    countries = []
    for row in rows(ROOT / "data/clean/life_expectancy_2014_clean.csv"):
        assert row["Year"] == "2014" and row["Set"] in ("train", "test")
        am = float(row["Adult Mortality"])
        row.update({"const": 1, "AM recording error": int(am < 40)})
        fit = sum(b * float(row[key]) for key, b in coefs.items())
        countries.append(dict(name=row["Country"], test=row["Set"] == "test",
                              actual=float(row["Life expectancy"]), fit=fit,
                              mortality=am, hdi=float(row["HDI"]), school=float(row["Schooling"])))
    mapped = {name for name, *_ in geography["shapes"] + geography["dots"]}
    names = {r["name"] for r in countries}
    assert len(names) == len(countries) == 171 and names <= mapped, names - mapped
    test = [r for r in countries if r["test"]]
    assert len(test) == 43 and sum(r["mortality"] < 40 for r in test) == 8
    assert sum(r["mortality"] < 40 for r in countries) == 27
    errors = [r["actual"] - r["fit"] for r in test]
    rmse = math.sqrt(sum(e*e for e in errors) / len(errors))
    models = rows(TABLES / "t12_model_comparison.csv")
    final = next(r for r in models if r["Model"] == "OLS, selected + AM fix")
    assert abs(rmse - float(final["Test RMSE"])) < 1e-8
    assert abs(sum(map(abs, errors))/len(errors) - float(final["Test MAE"])) < 1e-8
    assert round(rmse, 2) == 2.90, "Update the exhibit text for a new model."
    payload = json.dumps(dict(**geography, countries=countries), allow_nan=False,
                         separators=(",", ":")).replace("<", r"\u003c")
    page = (HERE / "explorer.html").read_text(encoding="utf-8")
    assert page.count("__DATA__") == 1
    out = ROOT / "reports/Life-Expectancy-Map.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page.replace("__DATA__", payload), encoding="utf-8")
    print(f"{out.name} | {len(names)} countries | test RMSE {rmse:.6f} years")


if __name__ == "__main__":
    build()
