"""FL Attorneys scraper API: DataGuru Python SDK example.

Runs DataGuru's FL Attorneys APIs and prints the JSON they return:
  - Florida Attorneys: $0.001 per record returned ($1.00 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py florida-attorneys
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def florida_attorneys(dg):
    """Florida Attorneys: Search every member of The Florida Bar by bar number, name, firm, city, ZIP or standing. Returns firm, full address, office, cell and fax numbers, email, membership status and eligibility to practise. Refreshed weekly from the Bar's public member directory."""
    return dg.call(
        "florida-attorneys",
        last_name="Garcia",
        city="Miami",
        page_size=5,
    )


EXAMPLES = {
    "florida-attorneys": florida_attorneys,
}
DEFAULT = ['florida-attorneys']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
