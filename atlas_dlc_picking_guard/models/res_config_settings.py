from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    atlas_dlc_block_expired = fields.Boolean(
        string='Bloquer les prélèvements de lots périmés',
        config_parameter='atlas_dlc_picking_guard.enabled',
        default=True,
        help='Empêche la validation des prélèvements depuis des emplacements internes lorsque la DLC du lot est atteinte ou dépassée. Les exceptions de quarantaine et de rebut restent autorisées.',
    )
