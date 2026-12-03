#!/usr/bin/env python3
"""TEAM-F2 citation verifier: Crossref + arXiv + DBLP. Prints verified hits only."""
import json, sys, time, urllib.parse, urllib.request

UA = {"User-Agent": "TEAM-F2-prior-art/1.0 (mailto:teamf2@example.org)"}

def get(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")

def crossref(q, rows=4, filt=None):
    u = "https://api.crossref.org/works?rows=%d&query.bibliographic=%s" % (rows, urllib.parse.quote(q))
    if filt: u += "&filter=" + filt
    try:
        d = json.loads(get(u))
        out = []
        for it in d["message"]["items"]:
            title = (it.get("title") or [""])[0]
            authors = ", ".join(a.get("family","?") for a in (it.get("author") or [])[:6])
            year = (it.get("issued",{}).get("date-parts") or [[None]])[0][0]
            venue = (it.get("container-title") or [""])[0]
            out.append({"title": title, "authors": authors, "year": year, "venue": venue,
                        "doi": it.get("DOI",""), "url": "https://doi.org/"+it.get("DOI","") if it.get("DOI") else ""})
        return out
    except Exception as e:
        return [{"error": str(e)[:120]}]

def arxiv(q, rows=4):
    u = "http://export.arxiv.org/api/query?search_query=%s&max_results=%d&sortBy=relevance" % (urllib.parse.quote(q), rows)
    try:
        xml = get(u)
        out = []
        for entry in xml.split("<entry>")[1:]:
            t = entry.split("<title>")[1].split("</title>")[0].strip().replace("\n"," ")
            auths = []
            for a in entry.split("<name>")[1:]:
                auths.append(a.split("</name>")[0])
            pub = entry.split("<published>")[1].split("</published>")[0][:4]
            idu = entry.split("<id>")[1].split("</id>")[0].strip()
            out.append({"title": t, "authors": ", ".join(auths[:6]), "year": pub, "venue": "arXiv", "url": idu})
        return out
    except Exception as e:
        return [{"error": str(e)[:120]}]

def dblp(q, rows=6):
    u = "https://dblp.org/search/publ/api?q=%s&h=%d&format=json" % (urllib.parse.quote(q), rows)
    try:
        d = json.loads(get(u))
        hits = d.get("result",{}).get("hits",{}).get("hit",[]) or []
        out = []
        for h in hits:
            info = h.get("info",{})
            a = info.get("authors",{}).get("author",[])
            if isinstance(a, dict): a=[a]
            out.append({"title": info.get("title",""), "authors": ", ".join(x.get("text","?") for x in a[:6]),
                        "year": info.get("year",""), "venue": info.get("venue",""), "url": info.get("ee","") or info.get("url","")})
        return out
    except Exception as e:
        return [{"error": str(e)[:120]}]

def doi_lookup(doi):
    try:
        it = json.loads(get("https://api.crossref.org/works/" + doi))["message"]
        title = (it.get("title") or [""])[0]
        authors = ", ".join(a.get("family","?") for a in (it.get("author") or [])[:8])
        year = (it.get("issued",{}).get("date-parts") or [[None]])[0][0]
        venue = (it.get("container-title") or [""])[0]
        return [{"title": title, "authors": authors, "year": year, "venue": venue, "url": "https://doi.org/"+it.get("DOI","")}]
    except Exception as e:
        return [{"error": str(e)[:120] + " DOI=" + doi}]

if __name__ == "__main__":
    mode, query = sys.argv[1], sys.argv[2]
    rows = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    res = {"crossref": crossref, "arxiv": arxiv, "dblp": dblp, "doi": doi_lookup}[mode](query, rows)
    print(json.dumps(res, indent=1))
