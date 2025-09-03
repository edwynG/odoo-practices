from odoo import api, models, fields
from datetime import timedelta
from odoo.exceptions import UserError


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Estate Property Offer"
    _order = "price desc"
    _sql_constraints = [
        ("positive_price", "CHECK(price > 0)", "The offer price must be positive."),
    ]
    
    price = fields.Float(string="Offer Price")
    status = fields.Selection(
        selection=[
            ("pending", "Pending"),
            ("accepted", "Accepted"),
            ("refused", "Refused"),
        ],  # pyright: ignore[reportArgumentType]
        string="Status",
        default="pending",
        copy=False,
        required=True,
    )
    partner_id = fields.Many2one("res.partner", string="Partner", required=True)
    property_id = fields.Many2one("estate.property", string="Property", required=True)
    validity = fields.Integer(string="Validity (days)", default=7)
    date_deadline = fields.Date(
        string="Deadline",
        default=fields.Date.today() + timedelta(days=7),
        compute="_compute_date_deadline",
        inverse="_inverse_date_deadline",
    )

    def _calculate_validity(self, record):
        if record.date_deadline and record.create_date:
            return (record.date_deadline - record.create_date.date()).days
        elif record.date_deadline:
            return (record.date_deadline - fields.Date.today()).days
        else:
            return 7

    @api.depends("validity")
    def _compute_date_deadline(self):
        for record in self:
            if record.validity and record.create_date:  # type: ignore[attr-defined]
                record.date_deadline = record.create_date + timedelta(days=record.validity)  # type: ignore[attr-defined]
            else:
                record.date_deadline = fields.Date.today() + timedelta(days=record.validity)  # type: ignore[attr-defined]

    def _inverse_date_deadline(self):
        for record in self:
            record.validity = self._calculate_validity(record)

    @api.onchange("date_deadline", "create_date")
    def _onchange_date_deadline(self):
        for record in self:
            record.validity = self._calculate_validity(record)

    def handler_accepted(self):
        for record in self:
            property_id = record.property_id
            # Ahora sí puedes filtrar las ofertas relacionadas
            accepted_offers = property_id.offer_ids.filtered(  # type: ignore
                lambda o: o.status == "accepted" and o.id != record.id
            )

            if accepted_offers:
                raise UserError(f"Ya hay una oferta aceptada para la propiedad {property_id.name}.")  # type: ignore

            record.status = "accepted"
            record.property_id.selling_price = record.price  # type: ignore
            record.property_id.buyer_id = record.partner_id  # type: ignore
            record.property_id.state = "offer_accepted"  # type: ignore
        return True

    def handler_refused(self):
        for record in self:
            if record.status == "accepted":
                record.property_id.selling_price = 0.0  # type: ignore
                record.property_id.buyer_id = None  # type: ignore
                record.property_id.state = "new"  # type: ignore
            record.status = "refused"

        return True
