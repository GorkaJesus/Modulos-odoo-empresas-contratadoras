from odoo import models, fields, api

class EmpresaContratadora(models.Model):
    _name = 'proyecto.empresa'
    _description = 'Empresa Contratadora'
    _order = 'name asc'
    
    name = fields.Char(string='Nombre', required=True)
    cif = fields.Char(string='CIF/NIF')
    telefono = fields.Char(string='Teléfono')
    email = fields.Char(string='Email')
    contacto = fields.Char(string='Persona de Contacto')
    
    proyecto_ids = fields.One2many(
        comodel_name='project.project',
        inverse_name='empresa_id',
        string='Proyectos'
    )
    
    total_proyectos = fields.Integer(
        string='Total Proyectos',
        compute='_compute_total_proyectos',
        store=False
    )
    
    @api.depends('proyecto_ids')
    def _compute_total_proyectos(self):
        for empresa in self:
            empresa.total_proyectos = len(empresa.proyecto_ids)