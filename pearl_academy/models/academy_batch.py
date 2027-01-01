from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class AcademyBatch(models.Model):
    _name = "academy.batch"
    _description = "Training Batch"
    _order = "start_date desc"

    name = fields.Char(required=True)
    start_date = fields.Date(required=True)
    seats = fields.Integer(default=20, required=True)
    room = fields.Char()
    instructor_id = fields.Many2one("res.users")
    fee = fields.Monetary(currency_field="currency_id")
    currency_id = fields.Many2one("res.currency",
        default=lambda self: self.env.company.currency_id)
    state = fields.Selection([
        ("draft", "Draft"), ("confirmed", "Confirmed"),
        ("done", "Done")], default="draft")
    enrolment_ids = fields.One2many("academy.enrolment", "batch_id")
    available_seats = fields.Integer(
        compute="_compute_available_seats",
        store=True,
    )

    @api.depends("seats", "enrolment_ids.state")
    def _compute_available_seats(self):
        for batch in self:
            taken = len(
                batch.enrolment_ids.filtered(
                    lambda e: e.state in ("confirmed", "paid")
                )
            )
            batch.available_seats = batch.seats - taken

    @api.constrains("seats")
    def _check_seats_capacity(self):
        for batch in self:
            if batch.available_seats < 0:
                raise ValidationError(_("This batch is full."))

    def action_confirm(self):
        for batch in self:
            if batch.state == "draft":
                batch.state = "confirmed"

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name"):
                vals["name"] = vals["name"].strip()
        return super().create(vals_list)