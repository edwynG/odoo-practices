from odoo import models, fields, api
from odoo.exceptions import UserError


class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Estate Property"
    _sql_constraints = [
        (
            "expected_price_positive",
            "CHECK(expected_price > 0)",
            "The expected price must be positive.",
        ),
        (
            "selling_price_positive",
            "CHECK(selling_price >= 0)",
            "The selling price must be positive or zero.",
        ),
    ]
    _order = "id desc"
    # New field for property type
    property_type_id = fields.Many2one("estate.property.type")
    sales_man_id = fields.Many2one(
        "res.users", string="Salesman", default=lambda self: self.env.user
    )
    buyer_id = fields.Many2one("res.partner", string="buyes", copy=False)
    tag_id = fields.Many2many("estate.property.tag", string="Tags")
    offer_ids = fields.One2many("estate.property.offer", "property_id", string="Offers")
    # Define fields for the estate property model
    name = fields.Char(string="Property Name", required=True)
    description = fields.Text(string="Description")
    postcode = fields.Char(string="Postal Code")
    date_availability = fields.Date(
        string="Availability Date",
        copy=False,
        default=fields.Date.add(fields.Date.today(), months=3),
    )
    expected_price = fields.Float(
        string="Expected Price",
        required=True,
    )
    selling_price = fields.Float(string="Selling Price", copy=False, readonly=True)
    bedrooms = fields.Integer(string="Bedrooms", default=2)
    living_area = fields.Float(string="Living Area (sqm)", default=0.0)
    facades = fields.Integer(string="Number of Facades", default=0)
    garage = fields.Boolean(string="Garage")
    garden = fields.Boolean(string="Garden")
    garden_area = fields.Float(string="Garden Area (sqm)", default=0.0)
    garden_orientation = fields.Selection(
        selection=[
            ("north", "North"),
            ("south", "South"),
            ("east", "East"),
            ("west", "West"),
        ],  # pyright: ignore[reportArgumentType]
        string="Garden Orientation",
        default="north",
    )
    active = fields.Boolean(string="Active", default=True)
    state = fields.Selection(
        selection=[
            ("new", "New"),
            ("offer_received", "Offer Received"),
            ("offer_accepted", "Offer Accepted"),
            ("sold", "Sold"),
            ("cancelled", "Cancelled"),
        ],  # pyright: ignore[reportArgumentType]
        string="State",
        default="new",
        required=True,
        copy=False,
    )

    total_area = fields.Float(string="Total Area (sqm)", compute="_compute_total_area")
    best_price = fields.Float(string="Best Offer", compute="_compute_best_price")

    @api.depends("living_area", "garden_area")
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    @api.depends("offer_ids.price")
    def _compute_best_price(self):
        for record in self:
            if record.offer_ids:
                record.best_price = max(record.offer_ids.mapped("price"))  # type: ignore
            else:
                record.best_price = 0.0

    @api.onchange("garden")
    def _onchange_garden(self):
        for record in self:
            if record.garden:
                record.garden_area = 10.0
                record.garden_orientation = "north"
            else:
                record.garden_area = 0.0
                record.garden_orientation = False
            ## Onchange can also return a warning message
            # Example:
            # return {'warning': {
            #     'title': ("Warning"),
            #     'message': ('This option is not supported for Authorize.net')}}

    def handler_sold(self):
        for record in self:
            if record.state == "cancelled":
                raise UserError(
                    "No se puede marcar como vendida una propiedad cancelada."
                )
            record.state = "sold"
        return True

    def handler_cancel(self):
        for record in self:
            if record.state == "sold":
                raise UserError(
                    "No se puede cancelar una propiedad que ya fue vendida."
                )
            record.state = "cancelled"
        return True

    @api.constrains("selling_price")
    def _check_selling_price(self):
        for record in self:
            if record.selling_price and record.selling_price < (
                record.expected_price * 0.9
            ):
                raise UserError(
                    "The selling price cannot be lower than 90% of the expected price."
                )
            if record.selling_price and record.selling_price > record.expected_price:
                raise UserError(
                    "The selling price cannot be higher than the expected price."
                )
        return True
