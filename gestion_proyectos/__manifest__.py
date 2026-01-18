{
    'name': 'Gestión de Proyectos',
    'version': '1.0',
    'category': 'Project',
    'summary': 'Gestión de empresas y proyectos',
    'description': '''
        Módulo completo para gestión de empresas contratadoras, proyectos y tareas.
        Incluye:
        - CRUD completo de empresas contratadoras
        - Proyectos vinculados a empresas
        - Tareas con empresa relacionada
        - 3 roles: Jefe de Proyectos, Analista, Programador
        - Permisos diferenciados por rol
        - Vistas heredadas de proyectos y tareas
    ''',
    'author': 'Gorka Jesús Quesada Vega',
    'depends': ['project'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        # 'security/ir.rules.xml',  # <-- QUITAR ESTA LÍNCA
        'data/grupos_data.xml',
        'views/empresa_views.xml',
        'views/proyecto_views.xml',
        'views/tarea_views.xml',
        'views/acciones_views.xml',
        'views/menu_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}