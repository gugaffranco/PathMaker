import json
from pathlib import Path


# ----------------------------------------- Tool 1 -------------------------------------------



def match_companies(field_of_study: str = "", interests: list[str] = []) -> dict:
    """Find career fair companies that fit the student's field of study and interests."""
    try:
        companies = json.loads((Path(__file__).parent / "companies.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {"error": "Company data is not available right now."}
    wanted = [w.lower() for w in [field_of_study] + interests if w]
    results = []
    for c in companies:
        text = (c["field"] + " " + " ".join(c["roles"]) + " " + " ".join(c["keywords"])).lower()
        score = sum(w in text for w in wanted)
        if score > 0:
            results.append({"name": c["name"], "roles": c["roles"], "score": score})
    if not results:
        return {"error": "No companies match. Ask the student for more details."}
    results.sort(key=lambda r: r["score"], reverse=True)
    return {"matches": results[:3]}



# ----------------------------------------- Tool 2 -------------------------------------------



def get_company_info(name: str) -> dict:
    """Get details about one company: what it does, open roles, LinkedIn page and Open Day date."""
    try:
        companies = json.loads((Path(__file__).parent / "companies.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {"error": "Company data is not available right now."}
    for c in companies:
        if c["name"].lower() == name.lower():
            return c
    return {"error": f"Company '{name}' not found. Use match_companies to see valid names."}



# ----------------------------------------- Tools --------------------------------------------

# TOOLS TO BUILD (priority order)
# 1. match_companies(field_of_study, interests)      -> DONE (read-only)
# 2. get_company_info(name)                          -> DONE , what the company does, roles, expectations, links (read-only)
# 3. save_profile(profile)                           -> stores the student profile in the session (writes)
# 4. build_schedule(companies, hours_available)      -> builds the schedule; asks the user first if it overwrites an existing one (writes)
# 5. generate_questions(company)                     -> questions to ask at the stand, from profile + company data (read-only)
# 6. suggest_next_step(company, feedback)            -> email / LinkedIn / Open Day / apply, as structured output (read-only)
#    save_feedback(company, feedback)                -> stores the student's feedback (writes)
# 7. remove_from_schedule(company)                   -> deletes; MUST ask the user first (writes)
#
# LEFT OUT: sending interest counts to companies (matching stays on the student's side), push notifications.

