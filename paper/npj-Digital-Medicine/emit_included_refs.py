#!/usr/bin/env python3
"""Build the reference entries for the studies that contribute to the primary analysis.

Run:  python3 paper/npj-Digital-Medicine/emit_included_refs.py [--refresh]

Outputs (in this folder)
  refs_included.bib          one entry per primary-analysis study, key = lower-case study id (st001 ...)
  refs_included_meta.json    study id -> cite key, first author, year, venue, DOI and how the record was found
  refs_included_crossref.json  cached Crossref records, so that re-runs do not need the network

How a study's report of record is found, in this order
  1. a DOI recorded in screening/S3/study_groups.csv for a report whose screening register status is
     "published";
  2. otherwise a non-arXiv DOI found by the A-012 title check (screening/S3/preprint_published_check.csv);
  3. otherwise a Crossref bibliographic query on the record title, accepted only if the returned title
     is the same up to punctuation and case.
Nothing is invented: a study for which no Crossref record is found is listed in the meta file under
"unresolved" and gets no entry, and main.tex fails to compile if the text cites it.

Only public bibliographic metadata leaves the machine (a DOI or a published article title in the
query string); the request carries a generic User-Agent.
"""
from __future__ import annotations

import csv
import datetime
import difflib
import json
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = HERE / "refs_included_crossref.json"
UA = "reference-metadata-check/1.0 (systematic review manuscript draft)"
sys.path.insert(0, str(ROOT / "analysis"))



# Corrections to Crossref/register metadata found in the citation reviews (2026-12-16); applied to the
# generated text so that a regeneration keeps them. Each (old, new) is applied when old is present.
BIB_FIXES = [
    ("SU, Yihang", "Su, Yihang"),
    ("booktitle={Poster Volume 0007 The 2026 Twenty-Second International Conference on Intelligent Computing July 23-26, 2026 Toronto, Canada}",
     "booktitle={Proceedings of the 22nd International Conference on Intelligent Computing (ICIC 2026), Poster Volume 7}"),
]


def apply_bib_fixes(text: str) -> str:
    for old, new in BIB_FIXES:
        text = text.replace(old, new)
    return text


# Words whose capitals are kept when sn-nature.bst sets a title in sentence case ("t" change.case$):
# proper nouns that are not recognisable from their spelling. Acronyms and camel-case names (LLM, MedQA,
# iMAD) are recognised from their capitals and protected in any case.
PROPER = {"Pareto", "Bayesian", "Markov", "Nash", "Monte", "Carlo", "Shapley", "Socratic", "Delphi",
          "Chinese", "English", "Gaussian", "Turing", "Bloom", "Elo"}


def protect_title(title: str) -> str:
    """Sentence-case-ready title: no outer braces; acronyms, camel-case names, proper nouns and a capital
    that opens a sentence after '?', '!' or '.' are braced, so the bst lowercases only ordinary words."""
    out, prev = [], ""
    for tok in re.split(r"(\s+)", title):
        if not tok.strip() or "{" in tok or "\\" in tok:
            out.append(tok)
            prev = tok if tok.strip() else prev
            continue
        parts = tok.split("-")
        new = []
        for i, part in enumerate(parts):
            m = re.match(r"^([^A-Za-z0-9]*)([A-Za-z0-9][A-Za-z0-9.']*?)([^A-Za-z0-9]*)$", part)
            if not m:
                new.append(part)
                continue
            lead, core, tail = m.groups()
            caps_inside = any(c.isupper() for c in core[1:])
            single_cap = len(core) == 1 and core.isupper() and len(parts) > 1
            opens = i == 0 and core[:1].isupper() and re.search(r"[?!.]$", prev or "") is not None
            if caps_inside or single_cap or core in PROPER or opens:
                core = "{" + core + "}"
            new.append(lead + core + tail)
        out.append("-".join(new))
        prev = tok
    return "".join(out)


def arxiv_case(text: str) -> str:
    """'arXiv' keeps its case wherever the bst would capitalise it (a note or a field that opens with it)."""
    return re.sub(r"(?<!\{)\b[Aa]r[Xx]iv\b(?!\})", "{arXiv}", text)

def norm(title: str) -> str:
    t = unicodedata.normalize("NFKD", title or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def crossref(url: str, cache: dict) -> dict | None:
    if url in cache:
        return cache[url]
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        data = json.loads(urllib.request.urlopen(req, timeout=40).read())
    except Exception as exc:                                   # network or 404: leave unresolved
        print(f"  ! no Crossref record ({exc.__class__.__name__}) for {url[-70:]}")
        data = None
    cache[url] = data
    return data


# Studies for which Crossref holds no record. Every field comes from the front matter of the full text
# held in the project (extraction/text/) or from the screening register, and each entry says whether a
# peer-reviewed venue could be confirmed. "pub_verified": False marks a study whose peer-reviewed status
# must be confirmed before submission (amendment A-012).
def _manual(kind, title, author, container, year, note, verified, why, **extra):
    return ({**extra, "type": "proceedings-article" if kind == "inproceedings" else "posted-content",
             "group-title": [container] if kind == "misc" else None, "container-title": [container],
             "title": [title], "author": [{"family": a.split(",")[0].strip(), "given": a.split(",")[1].strip()}
                                          for a in author], "issued": {"date-parts": [[year]]},
             "DOI": "", "pub_verified": verified, "note": note},
            f"{why} (manual entry, front matter of the full text)")


MANUAL = {
    "ST002": _manual("inproceedings",
                     "Graph-of-Agents: A Graph-based Framework for Multi-Agent LLM Collaboration",
                     ["Yun, Sukwon", "Peng, Jie", "Li, Pingzhi", "Fan, Wendong", "Chen, Jie", "Zou, James",
                      "Li, Guohao", "Chen, Tianlong"],
                     "International Conference on Learning Representations (ICLR)", 2026, "arXiv:2604.17148",
                     True, "front matter: published as a conference paper at ICLR 2026"),
    "ST104": _manual("inproceedings",
                     "StateBridge: Training-free Hidden-state Alignment for Latent Communication in LLM Multi-Agent Systems",
                     ["Peng, Yanwen", "Zhang, Delvin Ce", "Wang, Xi", "Aletras, Nikolaos"],
                     "Conference on Language Modeling (COLM)", 2026, "arXiv:2608.13317",
                     True, "front matter: published as a conference paper at COLM 2026"),
    "ST129": _manual("inproceedings",
                     "Should we be going MAD? A Look at Multi-Agent Debate Strategies for LLMs",
                     ["Smit, Andries Petrus", "Grinsztajn, Nathan", "Duckworth, Paul", "Barrett, Thomas D.", "Pretorius, Arnu"],
                     "Proceedings of the 41st International Conference on Machine Learning", 2024,
                     "", True,
                     "proceedings.mlr.press/v235/smit24a (checked 2026-12-16, review round 3); the full text held is the arXiv version",
                     series="Proceedings of Machine Learning Research", volume="235", page="45883-45905",
                     url="https://proceedings.mlr.press/v235/smit24a.html"),
    "ST079": _manual("inproceedings",
                     "Skill-Based Mixture-of-Experts: Adaptive Routing for Heterogeneous Reasoning via Inferred Skills",
                     ["Chen, Justin Chih-Yao", "Yun, Sukwon", "Stengel-Eskin, Elias", "Chen, Tianlong", "Bansal, Mohit"],
                     "Proceedings of the 43rd International Conference on Machine Learning", 2026, "", True,
                     "proceedings.mlr.press/v306/chen26fy, PMLR 306:18006-18025 (checked 2026-12-16, round1_plan.md section 6)",
                     series="Proceedings of Machine Learning Research", volume="306", page="18006-18025",
                     url="https://proceedings.mlr.press/v306/chen26fy.html"),
    "ST115": _manual("inproceedings",
                     "Agent Primitives: Reusable Latent Building Blocks for Multi-Agent Systems",
                     ["Jin, Haibo", "Kuang, Peng", "Yu, Ye", "Yuan, Xiaopeng", "Wang, Haohan"],
                     "Proceedings of the 43rd International Conference on Machine Learning", 2026, "", True,
                     "proceedings.mlr.press/v306/jin26c, PMLR 306:53883-53901 (checked 2026-12-16, round1_plan.md "
                     "section 6); the screening register still records the arXiv preprint (status blank)",
                     series="Proceedings of Machine Learning Research", volume="306", page="53883-53901",
                     url="https://proceedings.mlr.press/v306/jin26c.html"),
}


# Crossref metadata is followed as found, with one documented exception: the Crossref record of the
# MedAgentBoard proceedings paper (doi:10.52202/085713-4851) lists the sixth author as "Wang, Wang";
# the paper itself (extraction/text/arXiv_2505.12371.txt, author block) gives "Zixiang Wang".
AUTHOR_FIXES = {"ST063": [("Wang, Wang", "Wang, Zixiang")]}


def entry_for(m: dict) -> dict:
    """Turn one Crossref work into bib fields."""
    def year_of(key: str):
        parts = (m.get(key) or {}).get("date-parts") or []
        return parts[0][0] if parts and parts[0] and parts[0][0] else None

    # The print year is used only once it has arrived; chapters that are online first and carry a
    # future print year (Lecture Notes in Computer Science volumes) are cited by their online year.
    print_year, online_year = year_of("published-print"), year_of("published-online")
    year = (print_year if print_year and print_year <= datetime.date.today().year
            else online_year or year_of("issued") or year_of("created"))
    title = re.sub(r"<[^>]+>", "", (m.get("title") or [""])[0]).strip()
    title = re.sub(r"\s+", " ", title)
    authors = []
    for a in m.get("author", []) or []:
        fam, giv = (a.get("family") or "").strip(), (a.get("given") or "").strip()
        if fam:
            authors.append(f"{fam}, {giv}".strip().rstrip(","))
    containers = m.get("container-title") or [""]
    container = containers[0]
    out = {"title": title, "author": authors, "year": year, "pub_verified": m.get("pub_verified", True),
           "note": m.get("note", ""),
           "volume": m.get("volume") or "", "number": m.get("issue") or "",
           "pages": m.get("page") or m.get("article-number") or "",
           "doi": m.get("DOI") or "", "type": m.get("type") or "", "series": m.get("series") or "",
           "url": m.get("url") or ""}
    if m.get("type") == "proceedings-article":
        out["kind"], out["container"] = "inproceedings", container
    elif m.get("type") == "book-chapter":
        # Crossref lists the series first and the book second (Lecture Notes in Computer Science).
        # Cited as a proceedings paper: sn-nature renders @incollection without separating the title
        # from the book title.
        out["kind"] = "inproceedings"
        out["series"] = containers[0] if len(containers) > 1 else ""
        out["container"] = containers[-1]
        out["publisher"] = m.get("publisher") or ""
    elif m.get("type") == "posted-content":
        out["kind"], out["container"] = "misc", (m.get("group-title") or [""])[0] if m.get("group-title") else "preprint"
    else:
        out["kind"], out["container"] = "article", container
    return out


def main() -> None:
    refresh = "--refresh" in sys.argv
    cache = {} if refresh or not CACHE.exists() else json.loads(CACHE.read_text(encoding="utf-8"))

    from lib.dataset import load_reconciled
    from lib.selection import primary_spec
    rows, _ = load_reconciled()
    studies = sorted({r.study for r in rows if primary_spec(r)})

    groups: dict[str, list[dict]] = {}
    for g in csv.DictReader((ROOT / "screening" / "S3" / "study_groups.csv").open(encoding="utf-8")):
        groups.setdefault(g["study_id"], []).append(g)
    status = {r["record_id"]: (r.get("pub_status") or "").strip()
              for r in csv.DictReader((ROOT / "screening" / "S3" / "S3_final.csv").open(encoding="utf-8"))}
    alt = {r["record_id"]: r for r in csv.DictReader(
        (ROOT / "screening" / "S3" / "preprint_published_check.csv").open(encoding="utf-8"))}

    meta: dict[str, dict] = {"unresolved": []}
    bib: list[str] = []
    for sid in studies:
        recs = groups.get(sid, [])
        rec = next((r for r in recs if status.get(r["record_id"]) == "published"), recs[0] if recs else None)
        if rec is None:
            meta["unresolved"].append({"study": sid, "why": "not in study_groups.csv"})
            continue
        rid, title = rec["record_id"], rec["title"]
        dois = [d.strip() for d in re.split(r"[;,\s]+", rec.get("dois") or "") if d.strip()]
        m, how = None, None
        # 1. DOI recorded for the report of record
        for doi in dois:
            m = crossref("https://api.crossref.org/works/" + urllib.parse.quote(doi), cache)
            m = m["message"] if m else None
            if m:
                how = f"DOI recorded for {rid} ({'published' if status.get(rid) == 'published' else 'status blank or preprint'})"
                break
        # 2. non-arXiv DOI from the A-012 title check
        if not m and rid in alt:
            doi = (alt[rid].get("doi") or "").replace("https://doi.org/", "").strip()
            if doi and "arxiv" not in doi.lower():
                m = crossref("https://api.crossref.org/works/" + urllib.parse.quote(doi), cache)
                m = m["message"] if m else None
                if m:
                    how = f"DOI of the published version found by the A-012 title check for {rid} (Crossref record)"
        # 3. title query: exact match first, then a near-exact match (ratio >= 0.95), which is recorded
        #    as such in the meta file so that it can be checked by hand.
        if not m:
            for param in ("query.bibliographic", "query.title"):
                q = crossref(f"https://api.crossref.org/works?rows=5&{param}=" + urllib.parse.quote(title), cache)
                items = ((q or {}).get("message") or {}).get("items", [])
                best = next((it for it in items if norm((it.get("title") or [""])[0]) == norm(title)), None)
                how = f"Crossref {param} for {rid} (exact title match)"
                if best is None:
                    cands = [(difflib.SequenceMatcher(None, norm((it.get("title") or [""])[0]), norm(title)).ratio(), it)
                             for it in items]
                    cands = [c for c in cands if c[0] >= 0.95]
                    if cands:
                        best = max(cands, key=lambda c: c[0])[1]
                        how = f"Crossref {param} for {rid} (near-exact title match, ratio {max(c[0] for c in cands):.3f})"
                if best is not None:
                    break
            m = best
        if not m and sid in MANUAL:
            m, how = MANUAL[sid]
        if not m:
            meta["unresolved"].append({"study": sid, "record": rid, "title": title, "dois": dois,
                                       "why": "no Crossref record by DOI or exact title; needs a manual entry"})
            continue
        e = entry_for(m)
        key = sid.lower()
        for wrong, right in AUTHOR_FIXES.get(sid, []):
            e["author"] = [a.replace(wrong, right) for a in e["author"]]
        meta[sid] = {"key": key, "record": rid, "first": e["author"][0].split(",")[0] if e["author"] else "",
                     "pub_verified": e.get("pub_verified", True), "year_first": rec.get("year", ""),
                     "surnames": [a.split(",")[0].strip() for a in e["author"]],
                     "given": [a.split(",")[1].strip() if "," in a else "" for a in e["author"]],
                     "n_authors": len(e["author"]), "year": e["year"], "kind": e["kind"],
                     "container": e["container"], "doi": e["doi"], "title": e["title"], "found": how}
        author = " and ".join(e["author"]) if e["author"] else ""
        fields = [f"  title={{{protect_title(e['title'])}}}"]
        if author:
            fields.insert(0, f"  author={{{author}}}")
        if e["kind"] in ("inproceedings", "incollection"):
            fields.append(f"  booktitle={{{e['container']}}}")
            if e.get("series"):
                fields.append(f"  series={{{e['series']}}}")
            if e.get("publisher"):
                fields.append(f"  publisher={{{e['publisher']}}}")
        elif e["kind"] == "article":
            fields.append(f"  journal={{{e['container']}}}")
        else:
            fields.append(f"  howpublished={{{arxiv_case(e['container'])}}}")
        if e["volume"]:
            fields.append(f"  volume={{{e['volume']}}}")
        if e["number"]:
            fields.append(f"  number={{{e['number']}}}")
        if e["pages"]:
            pages = re.sub(r"[-–]", "--", e["pages"])
            fields.append(f"  pages={{{pages}}}")
        if e["year"]:
            fields.append(f"  year={{{e['year']}}}")
        if e["doi"]:
            fields.append(f"  doi={{{e['doi']}}}")
        # sn-nature.bst does not print the doi field. A locator is printed as a URL only where the entry has
        # no page range (preprints, proceedings without pages); otherwise venue, volume and pages suffice,
        # as in the journal's reference style.
        url = e.get("url") or (f"https://doi.org/{e['doi']}" if e["doi"] else "")
        if url and not e["pages"]:
            fields.append(f"  url={{{url}}}")
        if e.get("note"):
            fields.append(f"  note={{{arxiv_case(e['note'])}}}")
        if not e.get("pub_verified", True):
            how += " -- PEER-REVIEWED STATUS TO BE CONFIRMED"
        bib.append(f"% {sid} | {how}\n@{e['kind']}{{{key},\n" + ",\n".join(fields) + "\n}\n")

    (HERE / "refs_included.bib").write_text(
        "% GENERATED by emit_included_refs.py -- do not edit by hand. Source: Crossref metadata for the\n"
        "% report of record of each study in the primary analysis (see refs_included_meta.json).\n\n"
        + apply_bib_fixes("\n".join(bib)), encoding="utf-8")
    (HERE / "refs_included_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    CACHE.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    print(f"{len(bib)} of {len(studies)} primary-analysis studies have a reference entry -> refs_included.bib")
    for sid, v in meta.items():
        if sid != "unresolved":
            print(f"  {sid} {v['key']:<7} {v['first']:<18} {v['year']} {v['kind']:<13} {v['container'][:46]} | {v['found'][:60]}")
    for u in meta["unresolved"]:
        print("  UNRESOLVED", u)


if __name__ == "__main__":
    main()
