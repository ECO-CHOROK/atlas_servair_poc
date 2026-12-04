from odoo import fields, models


class StockLocation(models.Model):
    _inherit = 'stock.location'

    dlc_quarantine_location = fields.Boolean(
        string='Emplacement de quarantaine DLC',
        help='Allow expired lots to be transferred into this location for isolation only. '
             'This does not authorize picking them out again for normal use.',
    )
