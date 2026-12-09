# NOTES (Backend track)
1. **Broke:** `min_years` took the LAST number ("0-2 yrs" -> 2, so freshers vanished); `normalize_city` looked up aliases case-sensitively ("Bangalore"); `dedupe` compared raw case/spacing/city aliases.
2. **Changed:** `min_years` uses the first number; city alias lookup is lowercased + whitespace-collapsed; `dedupe` keys on lowercased company/title + normalized city (first post wins).
3. **Added:** `search(jobs, city, role_contains, fresher_only=True)` in `jobfeed/feed.py` (cleans, filters, newest first) and Flask `GET /jobs?city=Pune&q=analyst` in `app.py` (`&fresher_only=false` optional). Extra tests in `tests/test_search_api.py`; original tests untouched.
4. **Threw away:** a regex-based dedupe of utm params in URLs (the spec's key is company+title+city, so URL is irrelevant); a SQLite/DB layer (overkill for 325 rows).
5. **Limits:** dedupe runs before the fresher filter (as in the starter), so if a senior post with the same company+title+city comes first, the fresher one is dropped; 51 such groups exist in the data. Not deployed from my sandbox, see README for 1-click deploy.
