from odoo import models, fields, api
from odoo.exceptions import UserError
from odoo import fields as odoo_fields  # Import específico para Date

class Subtarea(models.Model):
    _name = 'proyecto.subtarea'
    _description = 'Subtarea'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'sequence, id asc'
    
    name = fields.Char(string='Nombre', required=True, tracking=True)
    description = fields.Html(string='Descripción')
    sequence = fields.Integer(string='Secuencia', default=10)
    
    # Relaciones
    tarea_id = fields.Many2one(
        comodel_name='project.task',
        string='Tarea Principal',
        required=True,
        ondelete='cascade',
        tracking=True
    )
    
    proyecto_id = fields.Many2one(
        comodel_name='project.project',
        related='tarea_id.project_id',
        string='Proyecto',
        store=True,
        readonly=True
    )
    
    empresa_id = fields.Many2one(
        comodel_name='proyecto.empresa',
        related='tarea_id.empresa_id',
        string='Empresa Contratadora',
        store=True,
        readonly=True
    )
    
    # Responsables
    analista_id = fields.Many2one(
        comodel_name='res.users',
        string='Analista Asignado',
        default=lambda self: self.env.user,
        tracking=True
    )
    
    programador_id = fields.Many2one(
        comodel_name='res.users',
        string='Programador Asignado',
        tracking=True
    )
    
    # Estados y fechas
    estado = fields.Selection([
        ('borrador', 'Borrador'),
        ('asignada', 'Asignada'),
        ('en_progreso', 'En Progreso'),
        ('revisar', 'Por Revisar'),
        ('completada', 'Completada'),
        ('cancelada', 'Cancelada')
    ], string='Estado', default='borrador', tracking=True)
    
    fecha_inicio = fields.Date(string='Fecha Inicio')
    fecha_fin = fields.Date(string='Fecha Fin')
    fecha_limite = fields.Date(string='Fecha Límite')
    
    # Prioridad
    prioridad = fields.Selection([
        ('0', 'Baja'),
        ('1', 'Normal'),
        ('2', 'Alta'),
        ('3', 'Muy Alta')
    ], string='Prioridad', default='1')
    
    # Tiempos
    horas_estimadas = fields.Float(string='Horas Estimadas')
    horas_reales = fields.Float(string='Horas Reales')
    
    # Notas
    notas = fields.Text(string='Notas Internas')
    
    # Campos computados
    progreso = fields.Float(
        string='Progreso (%)',
        compute='_compute_progreso',
        store=False
    )
    
    @api.depends('estado')
    def _compute_progreso(self):
        for subtarea in self:
            if subtarea.estado == 'completada':
                subtarea.progreso = 100.0
            elif subtarea.estado == 'en_progreso':
                subtarea.progreso = 50.0
            elif subtarea.estado == 'asignada':
                subtarea.progreso = 25.0
            else:
                subtarea.progreso = 0.0
    
    @api.model
    def create(self, vals):
        # Solo analistas pueden crear subtareas
        if self.env.user.has_group('gestion_proyectos.group_programador'):
            raise UserError("Los programadores no pueden crear subtareas.")
        return super(Subtarea, self).create(vals)
    
    def unlink(self):
        # Solo jefes y analistas que las crearon pueden eliminarlas
        for subtarea in self:
            if self.env.user.has_group('gestion_proyectos.group_programador'):
                raise UserError("Los programadores no pueden eliminar subtareas.")
            if self.env.user.has_group('gestion_proyectos.group_analista') and subtarea.create_uid != self.env.user:
                raise UserError("Solo puedes eliminar las subtareas que hayas creado.")
        return super(Subtarea, self).unlink()
    
    def action_marcar_completada(self):
        self.write({'estado': 'completada', 'fecha_fin': odoo_fields.Date.today()})
    
    def action_marcar_en_progreso(self):
        self.write({'estado': 'en_progreso', 'fecha_inicio': odoo_fields.Date.today()})