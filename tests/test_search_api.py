import pytest
from jobfeed.feed import load, search, fresher_feed
from app import app

JOBS = load()

def test_search_default_is_fresher_only_and_newest_first():
    r = search(JOBS)
    assert r == [j for j in sorted(fresher_feed(JOBS), key=lambda j: (j["posted_on"], j["id"]), reverse=True)]
    assert [j["posted_on"] for j in r] == sorted((j["posted_on"] for j in r), reverse=True)

def test_search_city_alias_and_case():
    assert search(JOBS, city="bangalore") == search(JOBS, city="BENGALURU")
    assert {j["city"] for j in search(JOBS, city="pune")} == {"Pune"}

def test_search_role_contains_case_insensitive():
    r = search(JOBS, role_contains="ANALYST")
    assert r and all("analyst" in j["title"].lower() for j in r)

def test_search_fresher_only_false_returns_more():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))

def test_search_no_match_is_empty_list():
    assert search(JOBS, city="Atlantis") == []

def test_api():
    c = app.test_client()
    d = c.get("/jobs?city=Pune&q=analyst").get_json()
    assert d["count"] == len(d["jobs"]) > 0
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in d["jobs"])
    assert c.get("/jobs?fresher_only=false").get_json()["count"] > c.get("/jobs").get_json()["count"]
