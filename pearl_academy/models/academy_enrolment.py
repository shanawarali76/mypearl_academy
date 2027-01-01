from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class AcademyEnrolment(models.Model):
    _name = "academy.enrolment"
    _description = "Enrolment"

    student_id = fields.Many2one("res.partner", required=True)
    student_cnic = fields.Char(
        related="student_id.cnic",
        string="CNIC",
        readonly=False,
    )
    batch_id = fields.Many2one("academy.batch", required=True)
    enrol_date = fields.Date(default=fields.Date.today)
    state = fields.Selection([
        ("draft", "Draft"), ("confirmed", "Confirmed"),
        ("paid", "Paid"), ("cancelled", "Cancelled"),
    ], default="draft")

    @api.constrains("batch_id", "state")
    def _check_batch_capacity(self):
        for enrolment in self:
            if (
                enrolment.state in ("confirmed", "paid")
                and enrolment.batch_id.available_seats < 0
            ):
                raise ValidationError(_("This batch is full."))