from odoo.http import Controller,route,request



class ProjectDashboardController(Controller):

    @route('/get/project/data', type='json', auth='user')
    def fetch_project_data(self):
        project_object = request.env['project.project']
        project_ids = project_object.search([])
        project_ids_list = project_ids.ids
        # print('project_ids.mapped(id)===>', project_ids.mapped('id'))
        data_dct = {
            'projects_count': len(project_ids),
            'project_ids': project_ids_list,
        }
        print('data_dct===>', data_dct)
        return data_dct