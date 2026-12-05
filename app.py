from flask import Flask, render_template, send_file

from data_access import dataset_path, load_answers, load_dataset

app = Flask(__name__)

LINK_COLUMNS = {"booking_url", "Website", "Company URL", "Email"}
EMPTY_VALUES = {"", "nan", "None", "NaT"}


def _column_label(name):
    if "_" in name or name == name.lower():
        return name.replace("_", " ").title()
    return name


def _prepare(frame):
    cleaned = frame.fillna("")
    columns = list(cleaned.columns)
    labels = {column: _column_label(column) for column in columns}
    records = cleaned.astype(str).to_dict(orient="records")
    for record in records:
        for key, value in record.items():
            if value in EMPTY_VALUES:
                record[key] = ""
    return columns, labels, records


@app.route("/")
def index():
    disney = load_dataset("disney")
    ingredients = load_dataset("ingredients")
    return render_template(
        "index.html",
        answers=load_answers(),
        disney_count=len(disney),
        ingredients_count=len(ingredients),
        active="home",
    )


@app.route("/disney")
def disney():
    columns, labels, records = _prepare(load_dataset("disney"))
    return render_template(
        "table.html",
        page_title="Disney Cruise Data",
        dataset_name="Disney Cruise Line",
        intro="Cleaned itineraries collected from disneycruise.disney.go.com.",
        count=len(records),
        unit="itineraries",
        columns=columns,
        labels=labels,
        records=records,
        link_columns=LINK_COLUMNS,
        download_url="/download/disney",
        active="disney",
    )


@app.route("/ingredients")
def ingredients():
    columns, labels, records = _prepare(load_dataset("ingredients"))
    return render_template(
        "table.html",
        page_title="Ingredients Network Data",
        dataset_name="Ingredients Network",
        intro="Cleaned supplier records collected from ingredientsnetwork.com.",
        count=len(records),
        unit="companies",
        columns=columns,
        labels=labels,
        records=records,
        link_columns=LINK_COLUMNS,
        download_url="/download/ingredients",
        active="ingredients",
    )


@app.route("/download/disney")
def download_disney():
    return send_file(
        dataset_path("disney"),
        as_attachment=True,
        download_name="disney_results.csv",
        mimetype="text/csv",
    )


@app.route("/download/ingredients")
def download_ingredients():
    return send_file(
        dataset_path("ingredients"),
        as_attachment=True,
        download_name="ingredients_results.csv",
        mimetype="text/csv",
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
