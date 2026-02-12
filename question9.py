import re
import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://en.wikipedia.org/wiki/Machine_learning"

def clean_text(tag) -> str:
    text = tag.get_text(" ", strip=True)
    return re.sub(r"\s+", " ", text)

def get_row(tr):
    cells = tr.find_all(["th", "td"])
    return [clean_text(c) for c in cells]

def is_junk_table(table) -> bool:
    classes = set(table.get("class", []))
    bad = {
        "navbox", "vertical-navbox", "sidebar", "infobox", "metadata",
        "ambox", "mbox-small", "plainlinks", "nowraplinks"
    }
    if classes & bad:
        return True
    role = (table.get("role") or "").lower()
    if role == "presentation":
        return True
    class_str = " ".join(table.get("class", [])).lower()
    return ("navbox" in class_str) or ("vertical-navbox" in class_str)

def table_ok(table) -> bool:
    data_rows = 0
    has_multi_col = False
    for tr in table.find_all("tr"):
        tds = tr.find_all("td")
        if len(tds) > 0:
            data_rows += 1
        if len(tds) >= 2:
            has_multi_col = True
    return data_rows >= 3 and has_multi_col

def extract_df(table) -> pd.DataFrame:
    rows = []
    for tr in table.find_all("tr"):
        row = get_row(tr)
        if row:
            rows.append(row)

    max_cols = max(len(r) for r in rows)

    header = None
    for tr in table.find_all("tr"):
        ths = tr.find_all("th")
        if ths:
            candidate = [clean_text(th) for th in ths]
            if len(candidate) == max_cols:
                header = candidate
                break

    if header is None:
        header = [f"col{i}" for i in range(1, max_cols + 1)]

    padded = [r + [""] * (max_cols - len(r)) for r in rows]
    df = pd.DataFrame(padded, columns=header)

    df = df[df.apply(lambda r: list(r.values) != header, axis=1)]
    return df

headers = {"User-Agent": "Mozilla/5.0"}
resp = requests.get(URL, headers=headers, timeout=20)
resp.raise_for_status()

soup = BeautifulSoup(resp.text, "html.parser")
content = soup.find("div", id="mw-content-text")
if content is None:
    raise RuntimeError("mw-content-text not found")

tables = content.find_all("table")

target = None
for t in tables:
    if is_junk_table(t):
        continue
    if table_ok(t):
        target = t
        break

if target is None:
    for t in tables:
        if table_ok(t):
            target = t
            break

if target is None:
    raise RuntimeError("No suitable table found on the page")

df = extract_df(target)
df.to_csv("wiki_table.csv", index=False)
