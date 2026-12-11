# Copyright 2026 Innosynch
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0).
{
    "name": "Innosynch Invoice Capture: read vendor bills with AI",
    "summary": "Turns vendor invoice PDFs and photos into draft bills. E-invoices (ZUGFeRD, "
               "Factur-X, XRechnung) are read exactly and for free; other PDFs are read by "
               "the AI of your choice.",
    "version": "19.0.1.0.0",
    "category": "Accounting/Accounting",
    "author": "Innosynch",
    "maintainer": "Innosynch",
    "website": "https://innosynch.com",
    "license": "LGPL-3",
    "depends": ["account", "account_edi_ubl_cii", "innosynch_ai"],
    "data": [
        "data/ir_config_parameter.xml",
        "data/ir_cron.xml",
        "views/account_move_views.xml",
        "views/res_config_settings_views.xml",
    ],
    "images": ["static/description/banner.png"],
    "installable": True,
    "application": False,
}
