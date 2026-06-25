{
    'name': 'Library Management',
    'version': '1.0',
    'summary': 'Sistem Peminjaman Buku Perpustakaan',
    'author': 'Gisselle Angelina Tanuwidjaja',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/book_views.xml',
        'views/borrowing_views.xml',
        'views/dashboard_views.xml', 
    ],
    'installable': True,
    'application': True,
}