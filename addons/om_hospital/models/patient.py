from odoo import models, fields

class HospitalPatient(models.Model):
    _name = 'hospital.patient'
    _description = 'Hospital Patient\'s record'

    name = fields.Char(string='Patient Name', required=True)
    age = fields.Integer(string='Age')
    is_child = fields.Boolean(string='Is Child ?')
    notes = fields.Text(string='notes')
    gender = fields.Selection([('masculin', 'masculin'), ('feminin', 'feminin')], string='genre:')