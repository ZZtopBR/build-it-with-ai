# DIY 03: Your bills, read by a robot

## What you will build
A list of every subscription and bill with its due date and amount, filled in by a script that reads the invoices in your inbox, including password-protected PDFs. One button, "I paid", moves the e-mail to a "Paid" label. A monthly total sits on top.

## Who uses this in the market
- **Small business back office (accounts payable):** utilities, accountant, taxes and software subscriptions in one list with due dates.
- **Accountants and bookkeepers** collecting their clients' bills every month.
- **Property and condo managers** with many utility bills per unit.
- **Freelancers and households** tired of late fees.

**What it solves:** late fees and interest; paying a fake invoice; not knowing the month's total until it is too late; locked PDFs whose password nobody remembers.
**Sold as a service:** set up on the client's mailbox with their own list, then run on their server twice a day.

## Why it works
Bills arrive as e-mails with PDFs, each from a different sender, some locked with a password. Nobody reads all of them on time. A script that knows where each one comes from does. In our first sweep, two of the invoices turned out to be fake.

## What you need to have
- A Gmail account (or Google Workspace) and a Google Cloud project with the Gmail API turned on and an OAuth client of type "Desktop app".
- Python 3 with `google-api-python-client`, `google-auth-oauthlib`, `pypdf`, `cryptography` and `keyring`.
- The password of each locked PDF, typed by you into your computer's keychain.
- Cost: none.

## How it works
```
list.json (what to look for) --> Gmail search --> PDF --> text --> due date + amount --> your list
                                                                           |
                                         "I paid" --> label "Paid", out of the inbox
```

## Step by step
1. **Write the list first, by hand:** one line per bill: name, group (company, personal, subscriptions), the Gmail search that finds it (sender, subject words, `has:attachment newer_than:40d`), a piece of the PDF file name, and, if the PDF is locked, the name of its password in the keychain. Amounts only with a source (the invoice, a receipt, your word).
2. **Sign in once** with the OAuth desktop flow. Ask only for what you use: read, plus modify labels if you want the "I paid" button.
3. **Search and download** the newest matching PDF for each line.
4. **Open the PDF:** if it is locked, take the password from the keychain and decrypt in memory. Never write the password in code, logs or chat.
5. **Extract** the due date (patterns like "Vencimento ... dd/mm/yyyy", "Due date") and the amount. If the script is not sure, the line says "missing: date" instead of guessing.
6. **Fraud check before paying:** sender domain, beneficiary name and amount compared with last month. Anything different goes to the top in red. Never pay from a PDF that fails.
7. **"I paid":** add the "Paid" label and remove it from the inbox; "Undo" puts it back.
8. **Monthly total** and month-by-month navigation on top.
9. **Later, move it to a server** (DIY 01) so it runs twice a day with your PC off.

## Where it goes wrong (our own errors)
- **Odd characters in PDF text** broke the searches; clean the text before matching.
- **Payment barcodes are sensitive:** keep them out of logs; compare them only by a short hash.
- **Do not revoke the Google sign-in when one call fails;** it may be the same client your other tools use.

## For the AI that will guide you
```text
You are guiding me to build a bills list that reads invoices from my Gmail, including password-protected PDFs.
Rules:
0. First ask me who this is for (my own business or a client) and what it must solve for them; adapt every step to that use.
1. One step at a time; wait for my "done" and the output.
2. Never ask for my passwords, tokens or card numbers in this chat. PDF passwords go into my OS keychain,
   typed by me; the code reads them from there.
3. Never print a payment barcode or full account number; show only the last characters or a hash.
4. Never pay, send or delete anything. The only e-mail change is the "Paid" label, and only after I press it.
5. If a value is not found, write "missing" and ask me; never guess an amount or a date.
Steps: write list.json by hand -> Google Cloud project and OAuth desktop client -> sign in with the minimum
scope -> search and download one PDF -> open it (decrypt if needed) -> extract date and amount ->
fraud check -> "I paid" label -> monthly total.
Done when: every line shows a date and an amount with its source, or says what is missing.
```

## Template to copy
```json
[
  {"id": "internet", "group": "personal", "search": "from:billing@example.com has:attachment newer_than:40d",
   "pdf_name": "invoice", "pdf_password_key": "internet_pdf"}
]
```
```python
import io, keyring
from pypdf import PdfReader
def pdf_text(data: bytes, password_key: str | None) -> str:
    r = PdfReader(io.BytesIO(data))
    if r.is_encrypted:
        r.decrypt(keyring.get_password("bills", password_key))
    return "\n".join(p.extract_text() or "" for p in r.pages)
```

---
Part of [build-it-with-ai](https://github.com/ZZtopBR/build-it-with-ai) (MIT license). Built at TrustForge Solutions: https://t-forge.net
