from odoo import models, fields


class EstatePropertyType(models.Model):
    _name = "estate.property.type"
    _description = "Estate property type"
    _sql_constraints = [
        ("unique_type_name", "UNIQUE(name)", "The property type name must be unique."),
    ]
    _order = "sequence, name"
    sequence = fields.Integer("Sequence", default=1)
    name = fields.Char(required=True)
    property_ids = fields.One2many(
        "estate.property", "property_type_id", string="Properties"
    )
