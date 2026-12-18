"""Cetak contoh sintetis empat pertandingan."""
import json


def sample():
    cutoff = "2026-12-18T09:00:00+07:00"

    def team(i):
        history = []
        for j in range(1, 6):
            date = f"2026-11-0{j}T"
            history.append(dict(match_id=f"demo-{i}-{j}", kickoff_at=date+"10:00Z",
                                finished_at=date+"12:00Z", available_at=date+"13:00Z",
                                status="completed", competitive=True, scope="90m",
                                opponent=f"Fiktif {j}", competition="Liga sintetis",
                                venue="home", goals_for=2, goals_against=1,
                                xg_for=2.4-i/10, xg_against=1.6,
                                xg_provider="demo", xg_definition="pre-shot",
                                source_url="https://example.org/synthetic"))
        return dict(team=f"Tim contoh {i}", synthetic=True, matches=history)

    games = [dict(id=m, kickoff="2026-12-19T20:00Z", home=team(i*2), away=team(i*2+1))
             for i, m in enumerate("ABCD")]
    return dict(synthetic=True, as_of=cutoff, fixtures=games,
                quotes={"A+B@2.5": dict(all_in=0.4, at=cutoff, source="sintetis")})


if __name__ == "__main__":
    print(json.dumps(sample(), indent=2))
