# pylint: skip-file
{
    'name': 'Hotel Management',
    'author': 'Mie Mie Thaw',
    'category': 'Hotel Management',
    'version': '1.0',
    'depends': ['base'],
    'data': [
        'views/hms_room.xml',     # defines hms_room_action
        'views/hms_hotel.xml',    # defines hms_hotel_action
        'views/menus.xml',        # uses both actions
    ],
    'installable': True,
    'application': True,
    'license' : 'LGPL-3'
}
