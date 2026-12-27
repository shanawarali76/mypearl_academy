from odoo import fields, models

class AcademyBatch(models.Model):
    _name = "academy.batch"
    _description = "Training Batch"
    _order = "start_date desc"

    name = fields.Char(required=True)
    start_date = fields.Date(required=True)
    seats = fields.Integer(default=20)
    fee = fields.Monetary(currency_field="currency_id")
    currency_id = fields.Many2one("res.currency",
        default=lambda self: self.env.company.currency_id)
    state = fields.Selection([
        ("draft", "Draft"), ("confirmed", "Confirmed"),
        ("done", "Done")], default="draft")