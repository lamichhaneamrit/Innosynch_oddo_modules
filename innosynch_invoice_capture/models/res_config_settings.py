# Copyright 2026 Innosynch
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0).
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    isy_ai_connection_invoice_id = fields.Many2one(
        "innosynch.ai.connection", string="Vendor Bills", domain="[('active', '=', True)]",
        config_parameter="innosynch_ai.connection_invoice_id",
        help="AI used to read vendor invoices. Gemini, OpenAI and Claude read PDF files "
             "directly, including scans. Mistral and other connections receive the text "
             "of the PDF and can read photos only with a vision model.")
    isy_capture_auto = fields.Boolean(
        string="Read New Vendor Bills Automatically",
        config_parameter="innosynch_invoice_capture.auto",
        help="Bills created from an uploaded file or from an e-mail to the purchase journal "
             "are read in the background. E-invoices are always read by Odoo itself.")
    isy_capture_create_vendors = fields.Boolean(
        string="Create Unknown Vendors",
        config_parameter="innosynch_invoice_capture.create_vendors",
        help="Create a vendor with address, VAT number and bank account when no existing "
             "contact matches. Otherwise the vendor stays empty for you to choose.")
