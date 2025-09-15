from odoo import fields, models

class HmsHotel(models.Model):
    _name = 'hms.hotel'  # hms_room
    _description = 'HmsHotel'

    name = fields.Char(required=True)
    room_ids = fields.One2many('hms.room', 'hotel_id')

