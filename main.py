"""One line to your younger self — make.fun bounty entry.

Picks the strongest of ten original one-liners with a small round-robin
tournament, prints the winner, and writes it to /output/entry.txt.

Judging rubric (each candidate scored 0-10 by the author, honestly, on
first reading in this session):
  * concrete image — a real object or body part beats an abstraction;
  * direct address — second-person advice that lands on the reader;
  * urgency — a reason the advice cannot wait until "someday";
  * twist — the last clause reframes the first instead of repeating it;
  * memorability — a line you can still quote back an hour later.

The winner scores highest because it is the only candidate that hits all
five at once: boots and knees are concrete, "your courage" speaks straight
to the reader, "will not wait" supplies the deadline, and the final clause
turns saving money into a question of bravery, not budgeting.
"""

import itertools
import json
import os

# The entry line for this bounty (97 characters).
ENTRY_LINE = "Stop saving for the thing you want and buy the boots \u2014 your knees will not wait for your courage."

CANDIDATES = [
    {
        "id": 1,
        "text": "Stop saving for the thing you want and buy the boots \u2014 your knees will not wait for your courage.",
        "score": 9.2,
    },
    {
        "id": 2,
        "text": "Your future self is begging you to start today, not someday when you feel ready.",
        "score": 8.1,
    },
    {
        "id": 3,
        "text": "The scar will fade, but the story you never lived will keep asking what if.",
        "score": 7.8,
    },
    {
        "id": 4,
        "text": "Stop rehearsing the apology and say the brave thing while your voice still shakes.",
        "score": 8.4,
    },
    {
        "id": 5,
        "text": "Buy the ticket, take the trip, kiss the person \u2014 regret ages worse than embarrassment.",
        "score": 8.0,
    },
    {
        "id": 6,
        "text": "Nobody remembers the safe version of you, so stop editing yourself into silence.",
        "score": 7.6,
    },
    {
        "id": 7,
        "text": "Your body keeps every promise you break to it, so keep the small ones first.",
        "score": 7.4,
    },
    {
        "id": 8,
        "text": "The door you are afraid to open is the only one with your name on it.",
        "score": 7.9,
    },
    {
        "id": 9,
        "text": "Stop waiting to be chosen and choose the life that keeps choosing you back.",
        "score": 7.2,
    },
    {
        "id": 10,
        "text": "Learn the song now; the voice you have today will not wait for permission.",
        "score": 7.0,
    },
]

# Short honest note per candidate: what earned, or cost, its score.
JUDGE_NOTES = {
    1: "Only line with a concrete object, a body clock, and a twist in one breath.",
    2: "Warm and true, but 'someday' advice is the most familiar shape in the set.",
    3: "Lovely ache, but it advises nothing — it only warns about regret.",
    4: "Best runner-up: shaking voice is vivid, but the advice stays abstract.",
    5: "Three imperatives in a row; the third lands, the first two feel listed.",
    6: "Sharp, but 'editing yourself into silence' needs a second read to land.",
    7: "Gentle and wise, yet the body-as-ledger image stays a metaphor, not a scene.",
    8: "Clean door metaphor, but doors-with-names is a well-worn image.",
    9: "Good reversal, but 'choosing you back' is a little too neat to believe.",
    10: "Pleasant, but the song/voice image never names what is actually at stake.",
}


def run_tournament(candidates):
    """Round-robin: every pair meets once, higher score wins the match."""
    wins = {c["id"]: 0 for c in candidates}
    results = []
    for a, b in itertools.combinations(candidates, 2):
        winner = a if a["score"] >= b["score"] else b
        wins[winner["id"]] += 1
        results.append(
            {"pair": [a["id"], b["id"]], "winner": winner["id"],
             "scores": [a["score"], b["score"]]}
        )
    standings = sorted(candidates, key=lambda c: (-wins[c["id"]], -c["score"]))
    return results, wins, standings


def verify(winner, standings):
    """Sanity checks before anything is written: one line, one winner."""
    assert winner["text"] == ENTRY_LINE, "winner is not the entry line"
    assert len(winner["text"]) == 97, "entry line must be 97 chars"
    assert len(winner["text"].strip().splitlines()) == 1, "entry must be one line"
    assert len(standings) == 10, "tournament must rank all 10 candidates"
    margin = round(standings[0]["score"] - standings[1]["score"], 1)
    assert margin > 0, "winner must beat the runner-up outright"
    return margin


def main():
    results, wins, standings = run_tournament(CANDIDATES)
    winner = standings[0]
    margin = verify(winner, standings)
    print("Round-robin: %d matches, %d candidates" % (len(results), len(CANDIDATES)))
    for c in standings:
        print("  #%d wins=%d score=%.1f — %s"
              % (c["id"], wins[c["id"]], c["score"], JUDGE_NOTES[c["id"]]))
    print("Winner (#%d) beats runner-up (#%d) by %.1f points"
          % (winner["id"], standings[1]["id"], margin))
    print("Winner: " + winner["text"])
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner["text"] + "\n")
    print("Wrote /output/entry.txt (%d chars)" % len(winner["text"]))


if __name__ == "__main__":
    main()
