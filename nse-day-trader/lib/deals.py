"""NSE bulk and block deals from NSE's public archive (the latest session's files)."""

import csv
import io

import nsecore as n

FILES = {"bulk": "/content/equities/bulk.csv", "block": "/content/equities/block.csv"}


def _num(x):
    try:
        return float(str(x).replace(",", "").strip())
    except ValueError:
        return 0.0


def load(kind):
    txt = n.cached_fetch("%s.csv" % kind, n.NSE_ARCHIVE + FILES[kind], 1800)
    rows = []
    rd = csv.reader(io.StringIO(txt))
    head = None
    for r in rd:
        if not r or not any(x.strip() for x in r):
            continue
        if head is None:
            head = [h.strip().lower() for h in r]
            continue
        rec = dict(zip(head, [x.strip() for x in r]))
        qty = _num(rec.get("quantity traded", 0))
        px = _num(rec.get("trade price / wght. avg. price", 0))
        rows.append({"kind": kind, "date": rec.get("date", ""), "symbol": rec.get("symbol", "").upper(),
                     "name": rec.get("security name", ""), "client": rec.get("client name", ""),
                     "side": rec.get("buy/sell", "").upper(), "qty": int(qty), "price": px,
                     "value_cr": round(qty * px / 1e7, 2)})
    return rows


def all_deals():
    """Bulk and block deals, with a block trade that also shows up in the bulk file kept once."""
    out = []
    for k in ("block", "bulk"):
        try:
            out.extend(load(k))
        except n.NSEError:
            pass
    seen, uniq = set(), []
    for r in out:
        key = (r["date"], r["symbol"], r["client"].upper(), r["side"], r["qty"], round(r["price"], 2))
        if key in seen:
            continue
        seen.add(key)
        uniq.append(r)
    return uniq
