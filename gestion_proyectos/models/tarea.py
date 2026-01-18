from odoo import models, fields, api

class ProjectTask(models.Model):
    _inherit = 'project.task'
    
    empresa_id = fields.Many2one(
        comodel_name='proyecto.empresa',
        related='project_id.empresa_id',
        string='Empresa Contratadora',
        store=True,
        readonly=True
    )
    
    subtarea_ids = fields.One2many(
        comodel_name='proyecto.subtarea',
        inverse_name='tarea_id',
        string='Subtareas'
    )
    
    total_subtareas = fields.Integer(
        string='Total Subtareas',
        compute='_compute_total_subtareas',
        store=True
    )
    
    subtareas_completadas = fields.Integer(
        string='Subtareas Completadas',
        compute='_compute_subtareas_completadas',
        store=True
    )
    
    @api.depends('subtarea_ids')
    def _compute_total_subtareas(self):
        for tarea in self:
            tarea.total_subtareas = len(tarea.subtarea_ids)
    
    @api.depends('subtarea_ids.estado')
    def _compute_subtareas_completadas(self):
        for tarea in self:
            completadas = tarea.subtarea_ids.filtered(
                lambda s: s.estado == 'completada'
            )
            tarea.subtareas_completadas = len(completadas)