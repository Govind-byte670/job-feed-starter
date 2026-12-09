"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

DEFAULT_DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "jobs.json")

def load(path=DEFAULT_DATA):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = " ".join(city.split())
    return CITY_ALIASES.get(c.lower(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def _key(text):
    return " ".join(text.lower().split())

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city, ignoring case,
    extra spaces and city aliases). The first occurrence wins."""
    seen, out = set(), []
    for j in jobs:
        k = (_key(j["company"]), _key(j["title"]), normalize_city(j["city"]).lower())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _clean(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]

def fresher_feed(jobs):
    return [j for j in _clean(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Clean, filter and sort jobs (newest first).

    city: matched case-insensitively and through aliases ("Bangalore" finds Bengaluru).
    role_contains: case-insensitive substring of the job title.
    fresher_only: keep only posts that accept 0-1 years (default True).
    """
    out = _clean(jobs)
    if fresher_only:
        out = [j for j in out if is_fresher(j)]
    if city and city.strip():
        want = normalize_city(city)
        out = [j for j in out if j["city"] == want]
    if role_contains and role_contains.strip():
        needle = _key(role_contains)
        out = [j for j in out if needle in _key(j["title"])]
    return sorted(out, key=lambda j: (j["posted_on"], j["id"]), reverse=True)
