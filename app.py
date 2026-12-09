
import os
import csv
from pathlib import Path

from flask import (
    Flask,
    render_template,
    send_from_directory,
    abort
)
from dotenv import load_dotenv


# ============================================================
# 1. APPLICATION PATHS AND CONFIGURATION
# ============================================================

# Main project directory (the folder containing this app.py)
BASE_DIR = Path(__file__).resolve().parent

# Website frontend directories
WEBSITE_DIR = BASE_DIR / "Website"
TEMPLATE_DIR = WEBSITE_DIR / "templates"
STATIC_DIR = WEBSITE_DIR / "static"

# Load environment variables from the main project directory
load_dotenv(BASE_DIR / ".env")


# ============================================================
# 2. FLASK APPLICATION INITIALIZATION
# ============================================================

app = Flask(
    __name__,
    template_folder=str(TEMPLATE_DIR),
    static_folder=str(STATIC_DIR)
)

app.config["SECRET_KEY"] = os.getenv(
    "SECRET_KEY",
    "development-key-change-before-deployment"
)

app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024


# ============================================================
# 3. PROJECT RESOURCE PATHS
# ============================================================

# Existing Power BI folder
POWER_BI_FOLDER = BASE_DIR / "05_Power_BI"

# Existing output tables folder
OUTPUT_TABLES_FOLDER = BASE_DIR / "09_Outputs" / "tables"

# KPI summary CSV
KPI_FILE = OUTPUT_TABLES_FOLDER / "eda_kpi_summary.csv"

# Optional Power BI PDF export
PDF_FILENAME = "Smart_Demand_Intelligence.pdf"

# GitHub repository URL
GITHUB_URL = os.getenv(
    "GITHUB_URL",
    "https://github.com/vishalkumar54singh/"
    "Smart_E-Commerce_Intelligence_System"
)


# ============================================================
# 4. DASHBOARD CONFIGURATION
# ============================================================

DASHBOARDS = [
    {
        "id": 1,
        "slug": "executive-overview",
        "title": "Executive Overview",
        "description": (
            "A consolidated view of e-commerce "
            "business performance and key metrics."
        ),
        "image": "01.png",
        "icon": "bi-house-door"
    },
    {
        "id": 2,
        "slug": "demand-intelligence",
        "title": "Demand Intelligence",
        "description": (
            "Explore historical demand patterns "
            "and sales trends."
        ),
        "image": "02.png",
        "icon": "bi-graph-up-arrow"
    },
    {
        "id": 3,
        "slug": "customer-intelligence",
        "title": "Customer Intelligence",
        "description": (
            "Explore customer behavior, segments "
            "and purchasing patterns."
        ),
        "image": "03.png",
        "icon": "bi-people"
    },
    {
        "id": 4,
        "slug": "product-intelligence",
        "title": "Product Intelligence",
        "description": (
            "Analyze product categories, sales "
            "and product performance."
        ),
        "image": "04.png",
        "icon": "bi-box-seam"
    },
    {
        "id": 5,
        "slug": "operations-intelligence",
        "title": "Operations Intelligence",
        "description": (
            "Explore delivery performance and "
            "operational efficiency."
        ),
        "image": "05.png",
        "icon": "bi-truck"
    },
    {
        "id": 6,
        "slug": "ai-ml-intelligence",
        "title": "AI / ML Intelligence",
        "description": (
            "Explore machine learning experiments, "
            "forecasting and anomaly analysis."
        ),
        "image": "06.png",
        "icon": "bi-cpu"
    }
]


# ============================================================
# 5. KPI LOADING FUNCTION
# ============================================================

def load_kpis():
    """
    Read KPI values from the existing EDA summary CSV.

    Expected CSV columns:
        metric, value

    Returns an empty dictionary if the file is unavailable.
    """

    kpi_values = {}

    if not KPI_FILE.is_file():
        return {}

    try:
        with open(
            KPI_FILE,
            mode="r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                metric = (row.get("metric") or "").strip()
                value = (row.get("value") or "").strip()

                if not metric or not value:
                    continue

                try:
                    kpi_values[metric] = float(
                        value.replace(",", "")
                    )
                except ValueError:
                    continue

    except (OSError, csv.Error):
        return {}

    return kpi_values


def format_number(value):
    """Format numeric values with comma separators."""

    return f"{value:,.0f}"


def format_currency(value):
    """Format revenue in Brazilian Real."""

    return f"R$ {value / 1_000_000:.2f}M"


def get_dashboard_kpis():
    """
    Prepare dashboard KPI cards using the existing CSV.

    Missing metrics are displayed as Unavailable.
    No KPI values are fabricated.
    """

    raw = load_kpis()

    cards = [
        {
            "title": "Total Revenue",
            "value": (
                format_currency(raw["Total Product Revenue"])
                if "Total Product Revenue" in raw
                else "Unavailable"
            ),
            "icon": "bi-currency-dollar",
            "description": "Product revenue from EDA summary"
        },
        {
            "title": "Total Orders",
            "value": (
                format_number(raw["Total Orders"])
                if "Total Orders" in raw
                else "Unavailable"
            ),
            "icon": "bi-cart-check",
            "description": "Orders in EDA summary"
        },
        {
            "title": "Total Customers",
            "value": (
                format_number(raw["Unique Customers"])
                if "Unique Customers" in raw
                else "Unavailable"
            ),
            "icon": "bi-people",
            "description": "Unique customers in EDA summary"
        },
        {
            "title": "Average Order Value",
            "value": (
                f"R$ {raw['Average Order Value']:,.2f}"
                if "Average Order Value" in raw
                else "Unavailable"
            ),
            "icon": "bi-receipt",
            "description": "Average order value in EDA summary"
        }
    ]

    return cards


# ============================================================
# 6. COMMON TEMPLATE DATA
# ============================================================

@app.context_processor
def inject_common_data():

    return {
        "dashboards": DASHBOARDS,
        "github_url": GITHUB_URL,
        "project_name": (
            "Smart E-Commerce Demand & "
            "Operations Intelligence System"
        )
    }


# ============================================================
# 7. HOMEPAGE
# ============================================================

@app.route("/")
def index():

    return render_template(
        "home.html"
    )


# ============================================================
# 8. DASHBOARD NAVIGATION
# ============================================================

@app.route("/dashboard/<int:dashboard_id>")
def dashboard(dashboard_id):

    if dashboard_id < 1 or dashboard_id > len(DASHBOARDS):
        abort(404)

    current_dashboard = DASHBOARDS[dashboard_id - 1]

    return render_template(
        "index.html",
        current_dashboard=current_dashboard,
        kpis=get_dashboard_kpis(),
        pdf_available=(
            POWER_BI_FOLDER / PDF_FILENAME
        ).is_file()
    )


# ============================================================
# 9. SERVE EXISTING DASHBOARD SCREENSHOTS
# ============================================================

@app.route("/dashboard-image/<int:dashboard_id>")
def dashboard_image(dashboard_id):

    if dashboard_id < 1 or dashboard_id > len(DASHBOARDS):
        abort(404)

    filename = DASHBOARDS[dashboard_id - 1]["image"]

    image_path = POWER_BI_FOLDER / filename

    if not image_path.is_file():
        abort(404)

    return send_from_directory(
        str(POWER_BI_FOLDER),
        filename
    )


# ============================================================
# 10. OPTIONAL POWER BI PDF VIEWER
# ============================================================

@app.route("/dashboard-pdf")
def dashboard_pdf():

    pdf_path = POWER_BI_FOLDER / PDF_FILENAME

    if not pdf_path.is_file():
        abort(404)

    return send_from_directory(
        str(POWER_BI_FOLDER),
        PDF_FILENAME,
        mimetype="application/pdf",
        as_attachment=False
    )


# ============================================================
# 11. PROJECT DETAILS PAGE
# ============================================================

@app.route("/project-details")
def project_details():

    return render_template("project_details.html")


# ============================================================
# 12. ABOUT PAGE
# ============================================================

@app.route("/about")
def about():

    return render_template("about.html")


# ============================================================
# 13. FAVICON
# ============================================================

@app.route("/favicon.ico")
def favicon():

    return "", 204


# ============================================================
# 14. ERROR HANDLING
# ============================================================

@app.errorhandler(404)
def page_not_found(error):

    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(error):

    return (
        "An internal server error occurred.",
        500
    )


# ============================================================
# 15. APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )
