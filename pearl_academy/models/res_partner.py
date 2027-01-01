from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    cnic = fields.Char(string="CNIC")
    is_student = fields.Boolean()

    _cnic_unique = models.Constraint(
        "UNIQUE(cnic)",
        "This CNIC is already registered.",)