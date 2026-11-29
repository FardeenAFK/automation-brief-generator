"""Open this automation on a local screen:  python3 app.py"""
from ui import serve

serve('Brief generator', 'A prospect fills in a short form, gets a requirements brief back, and is saved as a lead.', ['Read the form', 'Write the brief', 'Save the lead and draft the email'])
