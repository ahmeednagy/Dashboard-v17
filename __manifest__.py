{
    'name': 'Odoo Project Dashboard',
    'version': '17.0.1.0.0',
    'category': 'Project',
    'summary': 'Get a Detailed View Dashboard for Project',
    'description': """
    In this dashboard user can get the Detailed Information about Project, Task, Employee, Hours recorded,
     Total Margin and Total Sale Orders.
     """,
    'author': 'Ahmed Nagy',
    'depends': ['sale_management', 'project', 'sale_timesheet'],
    'data': [
        'views/dashboard_view.xml'
    ],
    'assets': {
        'web.assets_backend': [
            'https://cdn.jsdelivr.net/npm/chart.js@4.5.1/dist/chart.umd.min.js',
            'project-dashboard-v17/static/src/css/dashboard.css',
            'project-dashboard-v17/static/src/xml/dashboard.xml',
            'project-dashboard-v17/static/src/js/helper.js',
            'project-dashboard-v17/static/src/js/dashboard.js',



        ],
    },
    'images': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
