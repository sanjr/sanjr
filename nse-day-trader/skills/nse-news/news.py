#!/usr/bin/env python3
"""NSE News Monitor: headlines, today's move and bulk/block deals for the stocks you watch.

  news.py --tickers RELIANCE,TCS [--hours 24]
  news.py --from-scan [--top 10]          the hits in trader/scan.json
  news.py --from-plan                     the stock in trader/plan.json
  news.py ... --json | --write            trader/news.json

Headlines come from Google News RSS (India edition), searched by company name;
each one is tagged (results, order win, deal/stake, regulatory, ...). Free and
unofficial: a headline is not a fact until the company files it on NSE.
"""

import argparse
import datetime
import email.utils
import json
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET

_here = os.path.dirname(os.path.abspath(__file__))
for _lib in (os.path.join(_here, "..", "..", "lib"), os.path.join(_here, "..", "lib")):   # plugin layout, or ~/.claude/skills/lib
    if os.path.exists(os.path.join(_lib, "nsecore.py")):
        sys.path.insert(0, _lib)
        break
import nsecore as n  # noqa: E402
import deals  # noqa: E402

TAGS = [
    ("results", r"\b(q[1-4]|quarter(ly)?|results?|earnings|net profit|profit|revenue|ebitda|margin|guidance)\b"),
    ("order win", r"\b(order|contract|bags|wins?|won|l1 bidder|loi)\b"),
    ("deal/stake", r"\b(block deal|bulk deal|stake|ofs|offer for sale|promoter|pledge|acquir\w*|merger|demerger)\b"),
    ("corporate action", r"\b(dividend|bonus|split|buyback|buy-back|record date|rights issue)\b"),
    ("fundraise", r"\b(qip|ipo|ncd|fund ?rais\w*|raises?|preferential)\b"),
    ("regulatory", r"\b(sebi|rbi|probe|raid|ed |cbi|fraud|penalty|fine|show[- ]cause|ban|gst notice|tax demand)\b"),
    ("analyst", r"\b(target price|upgrade[sd]?|downgrade[sd]?|buy rating|sell rating|overweight|underweight|brokerage|outperform)\b"),
    ("rating", r"\b(crisil|icra|care ratings|moody'?s|fitch|s&p)\b"),
    ("management", r"\b(ceo|cfo|md|chairman|resign\w*|appoint\w*|steps down)\b"),
    ("operations", r"\b(plant|fire|shutdown|strike|outage|launch\w*|capacity|expansion)\b"),
]
GOOGLE = "https://news.google.com/rss/search?q=%s&hl=en-IN&gl=IN&ceid=IN:en"
NOISE = re.compile(r"(share price\W+live|stock price today|live updates|price chart|stock price & chart|share price today)", re.I)


def clean_name(short, sym):
    s = re.sub(r"\(INDIA\)|\b(LTD|LIMITED|CORPORATION|CORP|COMPANY)\b\.?", "", short.upper())
    s = re.sub(r"\s+", " ", s).strip(" .-&")
    return s.title() if len(s) >= 3 else sym


def tag(title):
    t = title.lower()
    return [name for name, rx in TAGS if re.search(rx, t)]


def headlines(sym, hours):
    name = clean_name(n.company_name(sym), sym)
    days = max(1, int((hours + 23) // 24))
    q = '"%s" when:%dd' % (name, days)
    xml = n.http_get(GOOGLE % urllib.parse.quote(q))
    root = ET.fromstring(xml)
    now = n.now_ist()
    out, seen = [], set()
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        src = (it.findtext("source") or "").strip()
        if src and title.endswith(" - " + src):
            title = title[: -len(src) - 3]
        key = re.sub(r"\W+", " ", title.lower()).strip()[:80]
        if not title or key in seen or NOISE.search(title):
            continue
        seen.add(key)
        try:
            dt = email.utils.parsedate_to_datetime(it.findtext("pubDate"))
            t = dt.astimezone(n.IST).replace(tzinfo=None)
        except (TypeError, ValueError):
            continue
        if (now - t).total_seconds() > hours * 3600:
            continue
        out.append({"time": t.strftime("%Y-%m-%d %H:%M"), "title": title, "source": src,
                    "tags": tag(title), "link": it.findtext("link") or ""})
    out.sort(key=lambda x: x["time"], reverse=True)
    return name, out


def move(sym, now):
    d = now.date()
    db = n.daily(sym, d - datetime.timedelta(days=15), d)
    if len(db) < 2:
        return None
    last, prev = db[-1], db[-2]
    if last.t.date() != d:
        prev = last
        last = None
    m = {"prev_close": prev.c, "prev_date": prev.t.date().isoformat()}
    if last is not None:
        m.update(open=last.o, last=last.c, high=last.h, low=last.l,
                 chg_pct=round(100 * (last.c / prev.c - 1), 2), gap_pct=round(100 * (last.o / prev.c - 1), 2),
                 volume=last.v, avg_volume=int(sum(b.v for b in db[-11:-1]) / max(1, len(db[-11:-1]))))
    return m


def main():
    p = argparse.ArgumentParser(description="NSE news monitor")
    p.add_argument("--tickers")
    p.add_argument("--from-scan", action="store_true")
    p.add_argument("--from-plan", action="store_true")
    p.add_argument("--top", type=int, default=10)
    p.add_argument("--hours", type=float, default=24)
    p.add_argument("--max", type=int, default=8, help="headlines per stock")
    p.add_argument("--json", action="store_true")
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    syms = []
    if a.tickers:
        syms += [n.normalize_symbol(x) for x in a.tickers.split(",") if x.strip()]
    if a.from_scan:
        sc = n.read_json(n.tpath("scan.json"))
        if not sc:
            raise n.NSEError("no trader/scan.json: run /nse-scanner --write first")
        syms += [h["symbol"] for h in sc["hits"][: a.top]]
    if a.from_plan:
        pl = n.read_json(n.tpath("plan.json"))
        if not pl:
            raise n.NSEError("no trader/plan.json")
        syms.append(pl["symbol"])
    syms = list(dict.fromkeys(syms))
    if not syms:
        raise n.NSEError("name stocks with --tickers, --from-scan or --from-plan")
    for s in syms:
        n.lookup(s)
    now = n.now_ist()
    try:
        all_d = deals.all_deals()
    except n.NSEError:
        all_d = []
    out = []
    for s in syms:
        rec = {"symbol": s}
        try:
            rec["query"], hl = headlines(s, a.hours)
            rec["headlines"] = hl[: a.max]
            rec["headline_count"] = len(hl)
        except (n.NSEError, ET.ParseError) as e:
            rec["headlines"], rec["error"] = [], "news: %s" % e
        try:
            rec["move"] = move(s, now)
        except n.NSEError as e:
            rec["move"] = None
            rec["error"] = (rec.get("error", "") + " price: %s" % e).strip()
        rec["deals"] = [d for d in all_d if d["symbol"] == s]
        out.append(rec)
    doc = {"made": now.isoformat(sep=" "), "hours": a.hours, "stocks": out}
    if a.write:
        n.write_json(n.tpath("news.json"), doc)
    if a.json:
        print(json.dumps(doc, indent=1, ensure_ascii=False))
        return
    for r in out:
        m = r.get("move")
        head = "%s" % r["symbol"]
        if m and "last" in m:
            head += "  %.2f  %+.2f%% today (gap %+.2f%%, volume %s vs %s avg)" % (
                m["last"], m["chg_pct"], m["gap_pct"], "{:,}".format(m["volume"]), "{:,}".format(m["avg_volume"]))
        elif m:
            head += "  last close %.2f (%s); no session today yet" % (m["prev_close"], m["prev_date"])
        print(head)
        if r.get("error"):
            print("  (%s)" % r["error"])
        if not r["headlines"]:
            print("  no headlines in the last %g hours for \"%s\"" % (a.hours, r.get("query", r["symbol"])))
        for h in r["headlines"]:
            print("  %s  %s%s  [%s]" % (h["time"][5:], h["title"], (" (" + ", ".join(h["tags"]) + ")") if h["tags"] else "",
                                        h["source"]))
        for d in r["deals"]:
            print("  %s DEAL %s: %s %s %s shares at %.2f (Rs %.2f cr)" % (
                d["kind"].upper(), d["date"], d["client"], d["side"], "{:,}".format(d["qty"]), d["price"], d["value_cr"]))
        print()
    print("Headlines are unofficial; check the company's NSE filing before acting. Times are IST.")


if __name__ == "__main__":
    n.main_guard(main)
