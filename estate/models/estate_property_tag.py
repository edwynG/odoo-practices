from odoo import models, fields


class EstatePropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Estate Property Tag"
    _sql_constraints = [
        ("unique_tag_name", "UNIQUE(name)", "The tag name must be unique."),
    ]
    _order = "name asc"
    name = fields.Char(string="Tag Name", required=True)
    # color = fields.Integer(string='Color Index')  # Optional field for color coding
