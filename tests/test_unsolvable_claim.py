"""Tests of the UNSOLVABLE claim check (loop_pipeline/answer_loop/unsolvable_claim.py): pure Python."""

from loop_pipeline.answer_loop.unsolvable_claim import cited_rules, check_claim, counts, reason_text


def problem(large=3, oversized_capacity=2, rare=1, special_capacity=2, extra_books=0, series=None):
    """Books B1.. (the first `large` are Large, the next `rare` are Rare) and four shelves."""
    books = {}
    for i in range(large + rare + extra_books):
        book = {"topic": "Biology", "size": "Large" if i < large else "Normal", "rare": large <= i < large + rare}
        if series and i in series["members"]:
            book["series"] = series["name"]
        books[f"B{i + 1}"] = book
    shelves = {
        "S1": {"capacity": oversized_capacity, "size": "Oversized", "collection": "General"},
        "S2": {"capacity": 10, "size": "Normal", "collection": "General"},
        "S3": {"capacity": special_capacity, "size": "Normal", "collection": "Special"},
    }
    return {"books": books, "shelves": shelves, "topics": {}}


def reply(reason):
    return f"Let me think.\n\n{reason}\n\nUNSOLVABLE\n"


def test_counts():
    c = counts(problem())
    assert (c["books"], c["capacity"], c["large"], c["oversized"], c["rare"], c["special"]) == (4, 14, 3, 2, 1, 2)


def test_cited_rules_forms():
    assert cited_rules("Rule 5 fails") == {5}
    assert cited_rules("Rules 4, 5 and 6 conflict") == {4, 5, 6}
    assert cited_rules("rule 5/6 and Rule 7") == {5, 6, 7}
    assert cited_rules("rules 2 & 4") == {2, 4}
    assert cited_rules("nothing here, 5 books") == set()


def test_true_reason_is_supported():
    claim = check_claim(reply("Rule 5: 3 books are Large, but the Oversized shelves hold only 2 books."), problem())
    assert claim["status"] == "supported" and claim["rules"] == [5] and claim["message"] is None


def test_count_that_holds_is_unsupported_and_names_the_numbers():
    claim = check_claim(reply("Rule 5: the Large books do not fit."), problem(oversized_capacity=5))
    assert claim["status"] == "unsupported"
    assert "3 books are Large" in claim["message"] and "hold 5 books" in claim["message"]
    assert "solution" not in claim["message"].lower().replace("assignment", "")   # does not say solvable


def test_rules_outside_the_counts_are_unchecked():
    assert check_claim(reply("Rule 1 and Rule 9 together make this impossible."), problem())["status"] == "unchecked"
    assert check_claim(reply("Rule 3 and Rule 4 together make this impossible."), problem())["status"] == "unsupported"
    assert check_claim(reply("The shelves are full."), problem())["status"] == "unchecked"


def test_rule_8_is_neutral():
    claim = check_claim(reply("By Rule 8 the answer is UNSOLVABLE because of Rule 5: 3 Large books, 2 Oversized places."),
                        problem())
    assert claim["status"] == "supported" and claim["rules"] == [5]


def test_total_capacity():
    p = problem(extra_books=20)   # 24 books, 14 places
    assert check_claim(reply("Rule 4: 24 books, 14 places."), p)["status"] == "supported"
    assert check_claim(reply("Rule 4: too many books."), problem())["status"] == "unsupported"


def test_large_and_rare_together():
    p = problem(large=2, oversized_capacity=2, rare=0)
    p["books"]["B1"]["rare"] = True
    p["books"]["B2"]["rare"] = True       # two books both Large and Rare; no shelf is Oversized and Special
    assert check_claim(reply("Rules 5 and 6: two books are Large and Rare."), p)["status"] == "supported"


def test_series_that_fits_nowhere():
    p = problem(large=0, rare=0, extra_books=4, series={"name": "Series1", "members": {0, 1, 2, 3}})
    p["shelves"]["S1"]["capacity"] = 3
    p["shelves"]["S2"]["capacity"] = 3
    p["shelves"]["S3"]["capacity"] = 3
    assert check_claim(reply("Rule 7: Series1 has 4 books and no shelf holds 4."), p)["status"] == "supported"
    p["shelves"]["S2"]["capacity"] = 4
    claim = check_claim(reply("Rule 7: Series1 does not fit."), p)
    assert claim["status"] == "unsupported" and "Series1: 4 books, fits on 1 shelf" in claim["message"]


def test_revision_request_is_not_part_of_the_reason():
    text = ("Rule 5: 3 books are Large, the Oversized shelves hold 2 books.\n\n### SHACL REVISION REQUEST\n"
            "> The SHACL for Rule 3 and Rule 9 is fine.\n\nUNSOLVABLE")
    assert check_claim(text, problem())["status"] == "supported"
    assert "Rule 3" not in reason_text(text)


def test_only_the_end_of_the_reply_counts():
    early = "Rule 3 says topics must match. Rule 9 gives the parents. " + "x" * 1500
    text = early + "\nConclusion, Rule 5: 3 Large books, only 2 Oversized places.\n\nUNSOLVABLE"
    assert check_claim(text, problem())["status"] == "supported"


def series_problem(second_topic):
    p = problem(large=0, rare=0, extra_books=2, series={"name": "Series1", "members": {0, 1}})
    p["books"]["B2"]["topic"] = second_topic
    p["topics"] = {"Biology": [], "Genetics": ["Biology"], "Music": []}
    return p


def test_series_with_incompatible_topics_is_supported():
    text = reply("Series1 has B1 (Biology) and B2 (Music). Rule 3 and Rule 7: one shelf cannot hold both topics.")
    claim = check_claim(text, series_problem("Music"))
    assert claim["status"] == "supported"
    assert claim["rules"] == [3, 7]


def test_series_with_compatible_topics_is_unsupported():
    text = reply("Series1 has B1 (Biology) and B2 (Genetics). Rule 3 and Rule 7: one shelf cannot hold both.")
    claim = check_claim(text, series_problem("Genetics"))
    assert claim["status"] == "unsupported"
    assert "compatible topics only" in claim["message"]


def fact_problem():
    return {"books": {"B1": {"topic": "Biology", "size": "Large", "rare": True},
                      "B2": {"topic": "Biology", "rare": True},
                      "B3": {"topic": "Biology"}},
            "shelves": {"S1": {"capacity": 4, "size": "Oversized", "collection": "Special"},
                        "S2": {"capacity": 3}},
            "topics": {"Biology": []}}


def test_fact_errors_name_the_values_that_differ():
    from loop_pipeline.answer_loop.unsolvable_claim import fact_errors
    text = "B1 and B2 are Large and Rare, so they need S1. S2 has capacity 2. B3 is Rare."
    assert fact_errors(text, fact_problem()) == [
        "B2 is not Large (the problem gives it size Normal).",
        "S2 has capacity 3 in the problem, not 2.",
        "B3 is not Rare (the problem gives it rare false)."]


def test_fact_errors_skip_assumptions_denials_and_remaining_capacity():
    from loop_pipeline.answer_loop.unsolvable_claim import fact_errors
    text = ("If B3 is Rare, it needs S1. B3 is not Rare. After B1 is placed, S2 has capacity 1 left. "
            "B1 is Large. S1 has capacity 4.")
    assert fact_errors(text, fact_problem()) == []


def test_facts_option_adds_the_wrong_facts_to_every_unsolvable_claim_except_a_proven_one():
    p = fact_problem()
    unchecked = check_claim(reply("B3 is Rare, so the problem cannot be solved."), p, facts=True)
    assert unchecked["status"] == "unchecked" and "B3 is not Rare" in unchecked["message"]
    unsupported = check_claim(reply("Rule 4: B3 is Rare and there are too many books."), p, facts=True)
    assert unsupported["status"] == "unsupported"
    assert unsupported["message"].startswith("Some facts in your reasoning differ")
    assert "do not show the conflict" in unsupported["message"]
    off = check_claim(reply("B3 is Rare, so the problem cannot be solved."), p)
    assert off["message"] is None and off["fact_errors"] == []
    proven = check_claim(reply("Rule 4 and B3 is Rare: 3 books, capacity 7."), problem(large=3, oversized_capacity=1),
                         facts=True)   # a wrong fact never turns a claim into "supported" or hides one
    assert proven["status"] in ("supported", "unsupported")
