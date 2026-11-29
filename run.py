"""Brief generator: a prospect fills in a short form, gets a requirements document back, and lands in the leads list.

Run:  python3 run.py                    (uses sample/form.json)
      python3 run.py path/to/form.json
"""
import csv, json, os, sys
from datetime import date

from email.message import EmailMessage
HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.environ.get("AFK_INPUT") or os.path.join(HERE, "sample")      # app.py points this at its own working copy
OUT = (os.environ.get("AFK_OUT") or os.path.join(HERE, "out"))
# what each feature usually needs, so the brief asks the right follow-up questions
HINTS = {"payment": "Which payment provider, and who handles refunds?", "login": "Email and password, or sign in with Google/Apple?",
         "dashboard": "Which three numbers must the owner see first?", "timetable": "Who edits the timetable, and how far ahead?",
         "reminder": "Email, text or push, and how long before?", "waiting": "What happens when a place frees up?"}


def brief(f):
    lines = [f"# Requirements brief: {f['company']}", "", f"Prepared for {f['name']} on {date.today()}", "",
             "## The idea", f["idea"] + ".", "", "## Who uses it"] + [f"- {u.capitalize()}" for u in f["users"]]
    lines += ["", "## Must have (version one)"]
    questions = []
    for n, feat in enumerate(f["must_have"], 1):
        lines.append(f"{n}. **{feat.capitalize()}**")
        lines.append(f"   - Done when: a {f['users'][-1].rstrip('s')} can use {feat} on {f['platforms'][0]} without help.")
        questions += [q for key, q in HINTS.items() if key in feat.lower()]
    lines += ["", "## Later"] + [f"- {x.capitalize()}" for x in f.get("nice_to_have", [])]
    questions += [q for x in f.get("nice_to_have", []) for key, q in HINTS.items() if key in x.lower()]
    lines += ["", "## Platforms", ", ".join(f["platforms"]), "", "## Constraints", f"- Deadline: {f['deadline']}", f"- Budget: {f['budget']}",
              "", "## Questions to settle before a quote"] + [f"- {q}" for q in dict.fromkeys(questions)]
    return "\n".join(lines) + "\n"


def main():
    form = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(IN, "form.json")))
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"brief-{form['company'].lower().replace(' ', '-')}.md")
    open(path, "w", encoding="utf-8").write(brief(form))
    mail = EmailMessage()
    mail["To"], mail["From"], mail["Subject"] = form["email"], "hello@example.com", f"Your requirements brief for {form['company']}"
    mail.set_content(f"Hi {form['name'].split()[0]},\n\nHere is the brief from your answers. Reply with anything that looks wrong.\n\n" + brief(form))
    open(os.path.join(OUT, "brief.eml"), "wb").write(bytes(mail))
    leads = os.path.join(OUT, "leads.csv")
    new = not os.path.exists(leads)
    with open(leads, "a", newline="") as f:
        wr = csv.writer(f)
        if new:
            wr.writerow(["date", "name", "email", "company", "budget", "deadline", "features"])
        wr.writerow([date.today(), form["name"], form["email"], form["company"], form["budget"], form["deadline"], len(form["must_have"])])
    print(f"Brief written to {path}\nLead saved to {leads}")


if __name__ == "__main__":
    main()
