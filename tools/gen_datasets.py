"""
gen_datasets.py -- generate docs/datasets.md, the Zenodo nsf-ooi catalog page of the corpus.

Two inputs:
  1. LIVE metadata for every record in the Zenodo community `nsf-ooi` (title, DOI, authors,
     date, type, license, files and sizes), fetched from the public Zenodo API. Zenodo makes
     this metadata obligatory on upload, so the page can be refreshed as the community grows.
  2. tools/zenodo_curation.json -- per-record curation keyed by Zenodo record id: topic,
     shallow-profiler relevance, a note on what documentation the record carries, a short
     summary and impact-rated caveats. Records in the community that are NOT in the curation file are listed
     under "Not yet curated" so nothing is silently dropped.

Output: docs/datasets.md (then add/keep its entry in docs/llms.txt and git push to publish).

Usage (stdlib only, no installs):
    python tools/gen_datasets.py                    # fetch live from Zenodo
    python tools/gen_datasets.py --from-json FILE   # use a saved list of API hits (offline)
    python tools/gen_datasets.py --out other.md     # write elsewhere (for testing)
"""
import argparse
import datetime as dt
import html
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURATION = ROOT / "tools" / "zenodo_curation.json"
OUT = ROOT / "docs" / "datasets.md"
API = "https://zenodo.org/api/records?communities=nsf-ooi&size=25&page={page}&sort=mostrecent"

TOPIC_ORDER = [
    "Shallow-profiler derived products",
    "Shallow-profiler platform instruments",
    "Physical oceanography",
    "Air-sea fluxes and meteorology",
    "Biogeochemistry and optics",
    "Acoustics",
    "Imagery and fauna annotations",
    "Software and guides",
]
DOC_FILE_RE = re.compile(
    r"(read[_ ]?me|methods|example|notebook|\.pdf$|\.md$|\.txt$|\.ya?ml$|\.rtf$|\.docx?$"
    r"|\.ipynb$|\.mlx$|\.m$)", re.I)


def fetch_records():
    hits, page, total = [], 1, None
    while total is None or len(hits) < total:
        req = urllib.request.Request(
            API.format(page=page),
            headers={"Accept": "application/json", "User-Agent": "prototype-userguide-gen/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
        total = data["hits"]["total"]
        hits.extend(data["hits"]["hits"])
        page += 1
        if page > 20:
            break
    return hits


def strip_html(s):
    if not s:
        return ""
    s = re.sub(r"(?i)<br\s*/?>|</p>|</li>", "\n", s)
    s = re.sub(r"(?i)<li>", "- ", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return re.sub(r"\n{3,}", "\n\n", s).strip()


def fmt_size(n):
    if not n:
        return "no files listed"
    for unit, div in (("GB", 2**30), ("MB", 2**20), ("KB", 2**10)):
        if n >= div:
            return f"{n / div:.1f} {unit}"
    return f"{n} B"


def person(c):
    name = c.get("name", "")
    if "," in name:
        last, first = [p.strip() for p in name.split(",", 1)]
        name = f"{first} {last}".strip()
    aff = c.get("affiliation")
    return f"{name} ({aff})" if aff else name


def one_record(h, cur):
    m = h["metadata"]
    files = h.get("files") or []
    total = sum(f.get("size", 0) for f in files)
    docs = [f["key"] for f in files if DOC_FILE_RE.search(f["key"])]
    authors = [person(c) for c in m.get("creators", [])]
    author_txt = "; ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")
    doi = h.get("doi") or m.get("doi")
    lic = (m.get("license") or {}).get("id", "n/a")
    rtype = (m.get("resource_type") or {}).get("title", "n/a")
    L = [f"### {m['title']}", ""]
    L.append(f"- DOI: https://doi.org/{doi} ; Zenodo record: https://zenodo.org/records/{h['id']}")
    L.append(f"- Contributors: {author_txt}")
    L.append(f"- Published: {m.get('publication_date')} ; type: {rtype} ; license: {lic}")
    L.append(f"- Size: {fmt_size(total)} in {len(files)} file(s)"
             + (f" ; documentation-like files: {', '.join(docs[:6])}" if docs else ""))
    if cur:
        L.append(f"- Documentation: {cur['basis']}")
        sp = cur.get("sp", {})
        L.append(f"- Shallow-profiler relevance: **{sp.get('level', 'none')}**. {sp.get('note', '')}")
        L.append("")
        L.append(cur["summary"])
        if cur.get("caveats"):
            L.append("")
            L.extend(f"- {c}" for c in cur["caveats"])
    else:
        L.append("- Not yet curated (new record; add it to tools/zenodo_curation.json).")
        desc = strip_html(m.get("description"))
        L.append("")
        L.append((desc[:700] + " ...") if len(desc) > 700 else desc)
    L.append("")
    return L


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from-json", default=None, help="saved list of API hits (offline mode)")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()

    if args.from_json:
        hits = json.loads(Path(args.from_json).read_text(encoding="utf-8-sig"))
        if isinstance(hits, dict):
            hits = [hits]
    else:
        hits = fetch_records()
    cur_all = json.loads(CURATION.read_text(encoding="utf-8"))["records"]
    hits.sort(key=lambda h: h["metadata"].get("publication_date", ""), reverse=True)

    curated = [h for h in hits if str(h["id"]) in cur_all]
    uncurated = [h for h in hits if str(h["id"]) not in cur_all]
    today = dt.date.today().isoformat()

    L = ["# Zenodo nsf-ooi community: published OOI-derived datasets and software", ""]
    L += [
        "*Unofficial. Part of [prototype-userguide](llms.txt). Generated "
        f"{today} from the public Zenodo API (community `nsf-ooi`) plus a curation file; "
        "official sources take precedence. Summaries are AI-assisted and drawn from each "
        "record's Zenodo description and attached documentation.*", "",
        f"**{len(hits)} records** in the community on {today}; {len(curated)} are curated below "
        f"and {len(uncurated)} are not yet curated. Community: https://zenodo.org/communities/nsf-ooi",
        "",
        "## How to use this page",
        "",
        "- Use it to answer **\"is there already a published dataset, code, or guide for X?\"** and to "
        "point a user to a DOI. Do not invent file names or variable names: only what is stated "
        "here or in the linked record.",
        "- **Shallow-profiler relevance** is rated `direct` (contains or serves RCA shallow-profiler "
        "data or platform information), `related` (same region, same array, or a useful method or "
        "validation source) or `none`. Start with the `direct` records below.",
        "- **Documentation** lines say what a record carries (README, methods report, variable "
        "dictionary, example code, or only the Zenodo description) so a reader knows what to "
        "expect before downloading.",
        "- Caveats carry impact ratings like the rest of this guide: **[HIGH]** will mislead an "
        "analysis if ignored; **[MEDIUM]** matters for some analyses; **[LOW]** is a minor defect.",
        "",
    ]

    direct = [h for h in curated if cur_all[str(h["id"])].get("sp", {}).get("level") == "direct"]
    L += ["## Start here for the shallow profilers (RCA)", ""]
    for h in direct:
        c = cur_all[str(h["id"])]
        L.append(f"- **{h['metadata']['title']}** "
                 f"(https://doi.org/{h.get('doi') or h['metadata'].get('doi')}): "
                 f"{c['sp'].get('note', '')}")
    L.append("")

    topics = list(TOPIC_ORDER) + sorted(
        {cur_all[str(h['id'])]['topic'] for h in curated} - set(TOPIC_ORDER))
    for t in topics:
        grp = [h for h in curated if cur_all[str(h["id"])]["topic"] == t]
        if not grp:
            continue
        L += [f"## {t}", ""]
        for h in grp:
            L += one_record(h, cur_all[str(h["id"])])

    if uncurated:
        L += ["## Not yet curated", "",
              "These records are in the community but have no curated summary yet.", ""]
        for h in uncurated:
            L += one_record(h, None)

    L += ["---", "",
          "*Regenerate with `python tools/gen_datasets.py` in the prototype-userguide repo; curation "
          "lives in `tools/zenodo_curation.json`.*", ""]

    out = Path(args.out)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    print(f"wrote {out} ({len(hits)} records: {len(curated)} curated, {len(uncurated)} not)")


if __name__ == "__main__":
    main()
