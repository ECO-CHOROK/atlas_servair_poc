from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    dlc_block_expired_lots = fields.Boolean(
        string='Bloquer les prélèvements de lots périmés',
        config_parameter='dlc_picking_control.enabled',
        default=True,
        help='Contrôle global des lots dont la DLC est atteinte. Chaque type d’opération peut être exclu individuellement.',
    )
