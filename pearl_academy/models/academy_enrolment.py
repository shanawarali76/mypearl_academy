from odoo import fields, models


class AcademyEnrolment(models.Model):
    _name = "academy.enrolment"
    _description = "Enrolment"

    student_id = fields.Many2one("res.partner", required=True)
    batch_id = fields.Many2one("academy.batch", required=True)
    enrol_date = fields.Date(default=fields.Date.today)
    state = fields.Selection([
        ("draft", "Draft"), ("confirmed", "Confirmed"),
        ("paid", "Paid"), ("cancelled", "Cancelled"),
    ], default="draft")