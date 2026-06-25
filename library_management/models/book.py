from odoo import models, fields, api


class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Buku Perpustakaan'

    name = fields.Char(string='Judul Buku', required=True)
    author = fields.Char(string='Penulis')
    isbn = fields.Char(string='ISBN')
    stock = fields.Integer(string='Stok', default=1)

    state = fields.Selection([
        ('available', 'Tersedia'),
        ('borrowed', 'Dipinjam'),
    ], string='Status', compute='_compute_state', store=True)

    borrowing_ids = fields.One2many(
        'library.borrowing',
        'book_id',
        string='Riwayat Peminjaman'
    )

    _sql_constraints = [
        (
            'unique_library_book',
            'UNIQUE(name, author, isbn)',
            'Buku dengan judul, penulis, dan ISBN yang sama sudah ada!'
        )
    ]

    @api.depends('stock')
    def _compute_state(self):
        for rec in self:
            rec.state = 'available' if rec.stock > 0 else 'borrowed'