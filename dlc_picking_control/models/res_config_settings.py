from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    dlc_block_expired_lots = fields.Boolean(
        string='Bloquer les prélèvements de lots périmés',
        config_parameter='dlc_picking_control.enabled',
        default=True,
        help='Contrôle global des lots dont la DLC est atteinte. Chaque type d’opération peut être exclu individuellement.',
    )


    def set_values(self):
        params = self.env['ir.config_parameter'].sudo()
        previous = params.get_param('dlc_picking_control.enabled', 'True')
        previous_enabled = str(previous).lower() in ('true', '1', 'yes')
        current_enabled = bool(self.dlc_block_expired_lots)

        res = super().set_values()

        if previous_enabled != current_enabled:
            self.env['stock.picking.type'].sudo().search([]).write({
                'dlc_block_expired_lots': current_enabled,
            })

        return res
