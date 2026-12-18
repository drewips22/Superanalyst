"""Eksperimen poly. Semua harga dalam USDC per satu unit pembayaran."""
from decimal import Decimal
from math import fsum, prod

from skills.superanalyst.scripts.stats import (
    number, poisson_pmf, required_text, summarize, timestamp,
)

VERSION = "poly-0.1"
LINES = (2.5, 3.5, 4.5)


def forecast(data):
    cutoff = timestamp(data["as_of"], "as_of")
    games, teams, excluded = {}, set(), {}
    for game in data["fixtures"]:
        mid = required_text(game["id"], "id")
        if mid in games or mid in excluded or "+" in mid or "@" in mid:
            raise ValueError("ID laga tidak unik atau memakai +/@")
        if timestamp(game["kickoff"], "kickoff") <= cutoff:
            raise ValueError("Cutoff harus sebelum kickoff")
        pair = [summarize({**game[k], "as_of": data["as_of"]}) for k in ("home", "away")]
        for team in pair:
            if team["synthetic"] is not data["synthetic"] or team["team"] in teams:
                raise ValueError("Tim berulang atau status sintetis berbeda")
            teams.add(team["team"])
        if any(t["metrics"][k]["n"] != 5 for t in pair for k in ("xg_for", "xg_against")):
            excluded[mid] = "Perlu lima pasang xG/xGA per tim"
            continue
        if pair[0]["xg_series"] != pair[1]["xg_series"]:
            excluded[mid] = "Seri xG berbeda"
            continue
        rate = sum(t["metrics"][k]["mean"] for t in pair
                   for k in ("xg_for", "xg_against")) / 2
        pmf = poisson_pmf(rate)
        games[mid] = dict(teams=[t["team"] for t in pair], rate=rate,
                          over={str(line): fsum(pmf[int(line)+1:]) for line in LINES})
    order = sorted(games, key=lambda m: (-games[m]["rate"], m))
    combos = []
    for size in range(2, min(4, len(order)) + 1):
        ids = sorted(order[:size])
        for line in LINES:
            key = "+".join(ids) + "@" + str(line)
            p = prod(games[m]["over"][str(line)] for m in ids)
            row = dict(id=key, matches=ids, over=line, probability=p,
                       ev=None, status="observasi")
            quote = data.get("quotes", {}).get(key)
            if quote is not None:
                price = quote["all_in"]
                number(price, "all_in", high=1)
                if not price or timestamp(quote["at"], "at") != cutoff:
                    raise ValueError("Perlu harga positif pada waktu snapshot")
                required_text(quote["source"], "source")
                row.update(ev=p / price - 1, status="kandidat simulasi" if p > price else "lewat")
            combos.append(row)
    if set(data.get("quotes", {})) - {c["id"] for c in combos}:
        raise ValueError("Kuotasi tidak cocok dengan combo")
    return dict(model=VERSION, calibrated=False, inputs=data, games=games,
                excluded=excluded, combos=combos)


def grade(snapshot, results):
    if set(results) - set(snapshot["games"]):
        raise ValueError("ID hasil tidak dikenal")
    if forecast(snapshot["inputs"]) != snapshot:
        raise ValueError("Snapshot tidak konsisten")
    rows = []
    for c in snapshot["combos"]:
        hits = []
        for mid in c["matches"]:
            if mid in results:
                goals = results[mid]
                number(goals, "total 90m", integer=True)
                hits.append(goals > c["over"])
        hit = False if False in hits else True if len(hits) == len(c["matches"]) else None
        # Only completed scores are known. Never model a live leg from its partial score.
        hold = prod(snapshot["games"][m]["over"][str(c["over"])]
                    for m in c["matches"] if m not in results) if hit is None else None
        rows.append(dict(id=c["id"], hit=hit, status=c["status"],
                         hold_if_remaining_pregame=hold,
                         brier=None if hit is None else (c["probability"] - hit)**2))
    return dict(model=VERSION, scores=rows, results=results)


def audit(rows):
    seen = set()
    done = correct = profitable = sales = 0
    cost = pnl = sale_pnl = Decimal(0)
    for row in rows:
        key = required_text(row["Combo ID"], "Combo ID")
        if key in seen:
            raise ValueError("ID combo berulang")
        seen.add(key)
        verdict = row["Hasil prediksi"]
        if verdict == "Pending":
            continue
        if verdict not in ("Benar", "Salah"):
            raise ValueError("Hasil tidak dikenal")
        buy, sell, redeem = [Decimal(row[k + " USDC"]) for k in ("Beli", "Jual", "Redeem")]
        if not all(x.is_finite() and x >= 0 for x in (buy, sell, redeem)) or buy == 0:
            raise ValueError("Arus kas tidak valid")
        net = sell + redeem - buy
        cost += buy
        pnl += net
        done += 1
        correct += verdict == "Benar"
        profitable += net > 0
        if sell:
            sales += 1
            sale_pnl += net
    return dict(scope="Riwayat wallet, bukan prediksi poly", closed=done,
                pending=len(seen)-done, correct=correct, profitable=profitable,
                accuracy=correct/done if done else None, sales=sales,
                sale_position_pnl=str(sale_pnl), pnl=str(pnl), cost=str(cost),
                roi=float(pnl/cost) if cost else None)
