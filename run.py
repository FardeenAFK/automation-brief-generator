"""Brief generator: a prospect fills in a short form, gets a requirements document back, and lands in the leads list.

Run:  python3 run.py                    (uses sample/form.json)
      python3 run.py path/to/form.json
"""
import csv, io, os, sys
from datetime import date
from email.message import EmailMessage

from common import IN, OUT, one_line, read_json, read_rows, slug, stop, write

# what each feature usually needs, so the brief asks the right follow-up questions
HINTS = {"payment": "Which payment provider, and who handles refunds?", "login": "Email and password, or sign in with Google/Apple?",
         "dashboard": "Which three numbers must the owner see first?", "timetable": "Who edits the timetable, and how far ahead?",
         "reminder": "Email, text or push, and how long before?", "waiting": "What happens when a place frees up?"}


def items(value):
    """A list from a list or from 'a, b, c' typed as one line."""
    if isinstance(value, str):
        value = value.split(",")
    return [one_line(v) for v in (value or []) if one_line(v)]


def cap(s):
    first = s.split(" ", 1)[0]
    return s[:1].upper() + s[1:] if first.islower() else s      # "iOS login" stays "iOS login"


def check(f):
    missing = [k for k in ("name", "email", "company", "idea") if not one_line(f.get(k))]
    missing += [k for k in ("users", "must_have", "platforms") if not items(f.get(k))]
    if missing:
        stop("The form is missing: " + ", ".join(missing) + ". Fill those in and run again.")
    return {"name": one_line(f["name"]), "email": one_line(f["email"]), "company": one_line(f["company"]), "idea": one_line(f["idea"]).rstrip(". "),
            "users": items(f["users"]), "must": items(f["must_have"]), "nice": items(f.get("nice_to_have")), "platforms": items(f["platforms"]),
            "deadline": one_line(f.get("deadline")) or "not given", "budget": one_line(f.get("budget")) or "not given"}


def brief(f):
    lines = [f"# Requirements brief: {f['company']}", "", f"Prepared for {f['name']} on {date.today()}", "",
             "## The idea", f["idea"] + ".", "", "## Who uses it"] + [f"- {cap(u)}" for u in f["users"]]
    lines += ["", "## Must have (version one)"]
    questions = []
    for n, feat in enumerate(f["must"], 1):
        lines += [f"{n}. **{cap(feat)}**", f"   - Done when: someone can use it on {f['platforms'][0]} without help."]
        questions += [q for key, q in HINTS.items() if key in feat.lower()]
    if f["nice"]:
        lines += ["", "## Later"] + [f"- {cap(x)}" for x in f["nice"]]
        questions += [q for x in f["nice"] for key, q in HINTS.items() if key in x.lower()]
    lines += ["", "## Platforms", ", ".join(f["platforms"]), "", "## Constraints", f"- Deadline: {f['deadline']}", f"- Budget: {f['budget']}"]
    questions = list(dict.fromkeys(questions))
    if questions:
        lines += ["", "## Questions to settle before a quote"] + [f"- {q}" for q in questions]
    return "\n".join(lines) + "\n"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else os.path.join(IN, "form.json")
    try:
        raw = read_json(path)
    except (OSError, ValueError) as e:
        stop(f"The form could not be read: {e}")
    if not isinstance(raw, dict):
        stop("The form should be one set of answers, not a list.")
    form = check(raw)
    text = brief(form)
    name = f"brief-{slug(form['company'], 'company')}.md"
    write(os.path.join(OUT, name), text)
    mail = EmailMessage()
    mail["To"], mail["From"], mail["Subject"] = form["email"], "hello@example.com", f"Your requirements brief for {form['company']}"
    mail.set_content(f"Hi {form['name'].split()[0]},\n\nHere is the brief from your answers. Reply with anything that looks wrong.\n\n" + text)
    with open(os.path.join(OUT, "brief.eml"), "wb") as f:
        f.write(bytes(mail))
    leads = os.path.join(OUT, "leads.csv")
    head = ["date", "name", "email", "company", "budget", "deadline", "features"]
    old = read_rows(leads) if os.path.exists(leads) else []
    known = any(r.get("email", "").lower() == form["email"].lower() and r.get("company", "").lower() == form["company"].lower() for r in old)
    if not known:
        old.append(dict(zip(head, [str(date.today()), form["name"], form["email"], form["company"], form["budget"], form["deadline"], str(len(form["must"]))])))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows([[r.get(h, "") for h in head] for r in old])
    write(leads, buf.getvalue())
    print(f"Brief written: {name}. " + ("This lead was already in leads.csv." if known else "Lead saved to leads.csv."))


if __name__ == "__main__":
    main()
