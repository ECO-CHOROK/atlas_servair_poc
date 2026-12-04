from odoo import fields, models


class StockPickingType(models.Model):
    _inherit = 'stock.picking.type'

    dlc_block_expired_lots = fields.Boolean(
        string='Bloquer les lots dont la DLC est atteinte',
        default=True,
        help='Décochez pour exclure ce type d’opération du contrôle DLC, même si le contrôle global est activé.',
    )
