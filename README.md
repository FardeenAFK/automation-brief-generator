# Brief generator

A prospect fills in a short form, gets a requirements document back, and is saved as a lead.

![The tool running on its sample data](docs/demo.gif)

## Why this is useful

**Who it is for.** Agencies, studios and freelancers who quote custom work.

**What goes wrong by hand.** The first call with a prospect is spent collecting basics, and the brief gets written late at night. Prospects who wait days for a reply go to whoever answered first.

**What changes.** The prospect gets a useful document minutes after filling in the form. You get a lead with a budget, a deadline and a list of the exact questions to settle before quoting.

The studio in the original story reported 500 to 800 extra leads a month from a tool like this. That figure is theirs, from what they have published, not a promise about your business.

![Three jobs done by hand become outputs made automatically](docs/how-it-works.svg)

## Try it in one minute

```bash
python3 app.py
```

Your browser opens a page with the sample data on the left. Change anything, press **Run the automation**, and the files it makes appear on the right. Nothing leaves your computer.

Or run it in the terminal with `python3 run.py`. It needs Python 3.9 or newer and nothing else. It reads `sample/` and writes to `out/`.

## What you get

- `out/brief-<company>.md`: the requirements brief, including the questions to settle before a quote
- `out/leads.csv`: the lead, added as a new row on every run
- `out/brief.eml`: the email to the prospect with their brief

## When the data is messy

- A form with gaps gets one plain sentence saying what is missing, not an error dump.
- Lists can be typed as a list or as `a, b, c` on one line.
- Running it twice for the same prospect saves the lead once.
- A company name with odd characters still gets a safe file name.

## Sending the emails

Emails are saved as drafts (`.eml` files you can open in any mail app). `python3 send.py --dry-run` lists what would be sent. To send from your own mail account, set `SMTP_HOST`, `SMTP_USER`, `SMTP_PASS` and `SMTP_FROM` (see the top of `send.py`) and run `python3 send.py`. Without those, nothing is ever sent.

## Check that it works

```bash
python3 -m unittest discover tests
```

## To use it for real

Put the form on a website and email the brief to the prospect.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: Sommo (built in-house with Make). [Read their story](https://www.make.com/success-stories/sommo-make-powers-extra-leads).

I did not build their system and have not worked with them. The sample data here is made up.

More automations: [afk-automations](https://github.com/FardeenAFK/afk-automations)

More automations: [afk-automations](https://github.com/FardeenAFK/afk-automations)

More automations: [afk-automations](https://github.com/FardeenAFK/afk-automations)
