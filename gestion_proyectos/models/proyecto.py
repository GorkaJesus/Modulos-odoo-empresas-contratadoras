from odoo import models, fields, api
from odoo.exceptions import ValidationError

class ProjectProject(models.Model):
    _inherit = 'project.project'
    
    empresa_id = fields.Many2one(
        comodel_name='proyecto.empresa',
        string='Empresa Contratadora',
        required=True,
        ondelete='restrict'
    )
    
    @api.constrains('empresa_id')
    def _check_empresa_required(self):
        for proyecto in self:
            if not proyecto.empresa_id:
                raise ValidationError("Todos los proyectos deben tener una empresa contratadora asignada.")