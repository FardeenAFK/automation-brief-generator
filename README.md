# Brief generator

A prospect fills in a short form, gets a requirements document back, and is saved as a lead.

## The problem it solves

A small app studio that wrote a requirements document for every prospect and had no free channel bringing in leads.

## Run it

Open it on a screen (the easy way):

```bash
python3 app.py
```

Your browser opens a page with the sample data on the left. Change anything, press **Run the automation**, and the files it makes appear on the right. Nothing leaves your computer.

Or run it in the terminal:

```bash
python3 run.py
```

It needs Python 3.9 or newer and nothing else. It reads the files in `sample/` and writes to `out/`.

## What you get

- `out/brief-<company>.md`: the requirements brief, including the questions to settle before a quote
- `out/leads.csv`: the lead, added as a new row on every run
- `out/brief.eml`: the email to the prospect with their brief

## To use it for real

Put the form on a website and email the brief to the prospect.

## Sending the emails

Emails are saved as drafts (`.eml` files you can open in any mail app). To send them from your own mail account:

```bash
python3 send.py --dry-run
```

That lists what would be sent. Set `SMTP_HOST`, `SMTP_USER`, `SMTP_PASS` and `SMTP_FROM` (see the top of `send.py`), then run `python3 send.py`. Without those, nothing is ever sent.

## Check that it works

```bash
python3 -m unittest discover tests
```

Four end-to-end checks: every output is made, a second run is safe, nothing is sent without a mail account, and the screen runs the tool.

## Where the idea comes from

This is my own demo build of the kind of automation described in a published case study: Sommo (built in-house with Make). [Read their story](https://www.make.com/success-stories/sommo-make-powers-extra-leads).

I did not build their system and have not worked with them. The sample data here is made up.

More automations: [afk-automations](https://github.com/FardeenAFK/afk-automations)
