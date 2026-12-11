# Copyright 2026 Innosynch
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0).
from odoo import fields, models


class InnosynchAiLog(models.Model):
    _inherit = "innosynch.ai.log"

    purpose = fields.Selection(
        selection_add=[("invoice", "Invoice Capture")],
        ondelete={"invoice": "set null"},
    )
