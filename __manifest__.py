# -*- coding: utf-8 -*-
{
    'name': "Disable Enterprise",
    'summary': """Disable Enterprise 19""",
    'description': """Disable Enterprise 19""",
    'author': "AliReza Nemati",
    'website': "https://pasargaddev.ir/",
    'category': 'Technical',
    'version': '19.0.1.0.1',
    'license': 'LGPL-3',
    'depends': ['base', 'mail', 'web_enterprise'],
    'data': [
        'data/update_notification.xml',
        'data/service_cron.xml',
        
    ],
    'assets': {
            'web.assets_backend': [
                'disable_enterprise/static/src/webclient/**/*.xml',
        ]
    },
    'installable': True,
}
