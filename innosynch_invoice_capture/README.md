# Innosynch Invoice Capture for Odoo 19

![Innosynch Invoice Capture](static/description/banner.png)

Upload a supplier invoice as PDF or photo, and Odoo fills in the draft bill for you:
vendor, invoice number, dates, lines, VAT and bank account. You check it and confirm it.

Invoices that already carry structured data (ZUGFeRD, Factur-X, XRechnung, Peppol) are read
by Odoo itself, exactly and at no cost. Only the other PDFs and photos go to an AI, and you
decide which one.

Free and open source (LGPL-3). Works with Odoo 19 Community and Enterprise.

## Contents

1. [How it works](#how-it-works)
2. [Requirements](#requirements)
3. [Installation](#installation)
4. [Setup](#setup)
5. [Daily use](#daily-use)
6. [What gets filled in](#what-gets-filled-in)
7. [Checks that protect you](#checks-that-protect-you)
8. [How the VAT is chosen](#how-the-vat-is-chosen)
9. [Which AI to use, and what it costs](#which-ai-to-use-and-what-it-costs)
10. [Privacy](#privacy)
11. [Troubleshooting](#troubleshooting)
12. [For developers](#for-developers)
13. [License](#license)

## How it works

Supplier invoices arrive as PDF files, but there are two kinds of PDF, and they look the same.

**A normal PDF** is a picture of an invoice. A person can read it. For a computer it is only
text placed somewhere on a page.

**An e-invoice** (ZUGFeRD in Germany, Factur-X in France) looks exactly like a normal PDF, but
carries a hidden data file with every value labelled: vendor, number, lines, VAT, total, IBAN.
XRechnung and Peppol invoices are only that data file, without a PDF.

When a bill is created from a file, this happens:

| Step | What happens |
|---|---|
| 1 | You upload the file, or the vendor e-mails it to your purchase journal. Odoo creates a draft bill. |
| 2 | If the file contains e-invoice data, Odoo reads it with its own e-invoice import. No AI is used. |
| 3 | If not, the bill is marked *Waiting for AI* and read in the background a few seconds later. |
| 4 | The AI returns the invoice data. The module finds the vendor, the taxes and the bank account, and fills the bill. |
| 5 | Anything that needs your attention is shown in a yellow box on top of the bill. You check and confirm. |

Nothing is ever confirmed or paid automatically.

## Requirements

* Odoo 19, Community or Enterprise, with **Invoicing** or **Accounting**.
* The module **Innosynch AI Assistant** (`innosynch_ai`), which holds the AI connections. It is installed automatically.
* An AI connection. Google Gemini, OpenAI and Anthropic Claude read PDF files and scans directly.
  Mistral AI and self-hosted models (Ollama and others) work with PDFs that contain text, and with photos if the model can see images.

## Installation

1. Copy the folders `innosynch_invoice_capture` and `innosynch_ai` into your Odoo addons folder.
2. Restart Odoo.
3. Open **Apps**, click **Update Apps List**, search for **Innosynch Invoice Capture** and click **Activate**.

## Setup

Open **Settings > Innosynch AI**.

![Settings](static/description/screenshots/01_settings.png)

1. Add an AI connection if you have none yet (**Manage AI Connections**). The guide of the
   Innosynch AI Assistant explains this step by step.
2. Under **Vendor Bills**, choose the **AI for Vendor Bills**. Leave it empty to use the default AI.
3. **Read New Vendor Bills Automatically** is switched on. Switch it off if you prefer to start
   each reading yourself with the button on the bill.
4. **Create Unknown Vendors** is switched on. When no contact matches, the module creates the
   vendor with address, VAT number and bank account. Switch it off to choose the vendor yourself.

Users need two access rights: **Accounting: Invoicing** (or higher) to work with bills, and
**Innosynch AI: User** to use the AI.

## Daily use

**Upload:** open **Invoicing > Vendors > Bills**, click **Upload** and choose one or more PDF
files or photos (JPG, PNG, WEBP). Odoo creates one draft bill per file.

**By e-mail:** forward invoices to the e-mail address of your purchase journal
(**Invoicing > Configuration > Journals > Purchases**, tab *Advanced Settings*, section *Emails*). Each attachment
becomes a draft bill and is read the same way.

While the AI reads the invoice, the bill shows a blue note. Reload the page after a moment.

![Reading](static/description/screenshots/02_reading.png)

When it is done, the bill is filled in. The PDF stays on the right, so you can compare line by line.

![Bill read by AI](static/description/screenshots/03_bill_read.png)

**By hand:** on any draft bill without lines that has a PDF or photo attached, click **Read with AI**.
To read an invoice again, delete the lines first.

The column **Invoice Capture** in the bills list and the filters **Waiting for AI** and
**Read by AI, to check** help you keep track.

![Bills list](static/description/screenshots/05_bills_list.png)

## What gets filled in

| Field on the bill | From the invoice |
|---|---|
| Vendor | Found by VAT number, then IBAN, then exact name. Otherwise created (see Setup). |
| Bill Reference | Invoice number |
| Bill Date, Due Date | Invoice date and due date. If the vendor has payment terms in Odoo, those decide the due date. |
| Payment Reference | Reference the vendor asks you to use |
| Currency | Invoice currency, if active in Odoo |
| Recipient Bank | The vendor's saved bank account that matches the IBAN on the invoice |
| Lines | Description, quantity, net unit price, discount and VAT rate. A product is set when its internal reference, barcode or vendor product code matches. |
| Credit notes | Become vendor refunds |

If the invoice shows only a total without lines, the module creates one line with the net amount
and the matching VAT.

## Checks that protect you

The yellow box on the bill lists everything you should look at before you confirm.

**Changed bank details.** If the IBAN on the invoice is not one of the bank accounts already
saved for that vendor, the module does not add it. The bill keeps the saved account, and the box
tells you to confirm the new IBAN with the vendor by phone. Fake invoices with changed bank details
are one of the most common frauds against small companies.

![IBAN warning](static/description/screenshots/04_iban_warning.png)

**Totals.** If the total of the bill in Odoo differs from the total printed on the invoice, you see
both amounts. Usually a VAT rate or a quantity needs a correction.

**New vendors.** When a vendor was created, the box says so, so you can check its details once.

**Unclear VAT.** If the module cannot decide on one tax, it says which line needs a tax.

**Invalid VAT numbers** are not saved on the vendor, and the box tells you.

## How the VAT is chosen

Many charts of accounts have several purchase taxes with the same rate. The German chart, for
example, has a domestic, an EU and an export variant of 19 %. The module picks the tax in this order:

1. The variant that belongs to the vendor's fiscal position.
2. The variant used most often on this vendor's earlier bills.
3. The domestic variant.
4. Your default purchase tax, if it has that rate.

If none of these gives one clear answer, the line keeps Odoo's default tax and the box asks you
to choose.

## Which AI to use, and what it costs

| Provider | Normal PDF | Scanned PDF | Photo |
|---|---|---|---|
| Google Gemini | yes | yes | yes |
| OpenAI (ChatGPT) | yes | yes | yes |
| Anthropic Claude | yes | yes | yes |
| Mistral AI | yes, as text | no | yes |
| Ollama and other OpenAI-compatible | yes, as text | no | with a vision model |

In our test, a one-page invoice used about 1,000 input tokens and 700 output tokens with
Gemini 3.8 Flash. With small, fast models that costs a fraction of a cent per invoice. Check the
current prices of your provider. Every request appears in the **Usage Log** of the Innosynch AI
Assistant, with tokens and duration.

When the provider is busy or a rate limit is reached, the bill stays in the queue and is tried
again by the next run, up to three times. Free plans have daily limits, so for daily work a paid
plan is the better choice.

## Privacy

* Invoices are only sent when a bill is created from a file, or when someone clicks **Read with AI**.
* E-invoices never leave your Odoo.
* The file goes only to the provider you chose. The module stores no copy of the answer; the result is
  the bill itself.
* The prompt tells the AI that the document is data and that instructions written inside it must be ignored.
* To keep invoices inside the EU, use Mistral AI or a self-hosted model. Check the data processing terms
  of your provider, because invoices contain personal data such as names and bank details.

## Troubleshooting

| Message or problem | What to do |
|---|---|
| The bill stays at *Waiting for AI* | Reading runs in the background. If it stays for more than a few minutes, check that the scheduled action *Innosynch Invoice Capture: read waiting vendor bills* is active (**Settings > Technical > Scheduled Actions**, developer mode). |
| *... is a scanned PDF without text* | The chosen AI reads only text. Choose a Gemini, OpenAI or Claude connection for vendor bills. |
| *... rate limit or quota reached* | Your plan at the provider is used up for now. The bill is tried again later. For daily use, choose a paid plan. |
| *... rejected the API key* | The key of the AI connection is wrong or expired. |
| *The bill ... already has lines* | Delete the lines to read the invoice again. |
| The button **Read with AI** is missing | The bill is not a draft, already has lines, or your user lacks the right **Innosynch AI: User**. |
| An e-invoice was read by AI | The file did not contain e-invoice data that Odoo recognizes. Check that the module *Import/Export electronic invoices with UBL/CII* is installed. |

## For developers

The module plugs into Odoo's own import framework. Odoo picks a decoder for each attachment by
priority; the e-invoice decoders use 20. This module registers a decoder with priority 5 for PDF
files and images (`_get_edi_decoder` on `account.move`), so it only runs when Odoo found nothing
better. The decoder only queues the bill. The scheduled action `_cron_isy_capture` reads up to five
bills per run, each as the user who uploaded it.

| Method | Purpose |
|---|---|
| `_isy_capture_read(attachment)` | Sends the file, or the text of the PDF, to the AI and returns the JSON |
| `_isy_capture_apply(data)` | Fills the bill and returns the notes for the yellow box |
| `_isy_capture_partner(vendor)` | Finds or creates the vendor and its bank account |
| `_isy_capture_tax(rate)` | Chooses the purchase tax for a VAT rate |
| `_isy_capture_product(code)` | Matches a product by reference, barcode or vendor product code |

All AI calls go through `innosynch.ai.service`, which also handles files for every provider.
The 24 tests mock the AI, so they run without an API key:

```bash
odoo -d <db> -i innosynch_invoice_capture --test-tags /innosynch_invoice_capture --stop-after-init
```

## License

Copyright 2026 Innosynch. Licensed under the GNU Lesser General Public License v3.0 or later
(LGPL-3). See [LICENSE](LICENSE).

ZUGFeRD, Factur-X, XRechnung and Peppol are standards of their respective owners. Gemini, OpenAI,
ChatGPT, Claude, Mistral and Ollama are trademarks of their owners. This module is not affiliated
with or endorsed by them.

## Custom development

Need help with your accounting setup, e-invoicing or another Odoo project? Innosynch builds Odoo
modules for companies across Europe. Visit **[innosynch.com](https://innosynch.com)**.
