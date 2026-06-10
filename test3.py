from Bai3 import determine_winner


def test_team_a_wins():
    match = {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 0,
        "status": "Completed",
    }
    result = determine_winner(match)
    assert result == "T1"


def test_match_draw():
    match = {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 1,
        "score_b": 1,
        "status": "Completed",
    }
    result = determine_winner(match)
    assert result == "Draw"


def test_match_pending():
    match = {
        "match_id": "M03",
        "team_a": "GAM",
        "team_b": "TS",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    }
    result = determine_winner(match)
    assert result == "Not Started"
    