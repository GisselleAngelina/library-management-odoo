from odoo import models, fields, api


class LibraryDashboard(models.Model):
    _name = 'library.dashboard'
    _description = 'Dashboard Perpustakaan'

    name = fields.Char(default='Dashboard')

    total_books = fields.Integer(
        string='Total Judul Buku',
        compute='_compute_stats'
    )

    total_stock = fields.Integer(
        string='Total Stok Tersedia',
        compute='_compute_stats'
    )

    total_borrowed = fields.Integer(
        string='Sedang Dipinjam',
        compute='_compute_stats'
    )

    total_overdue = fields.Integer(
        string='Telat Dikembalikan',
        compute='_compute_stats'
    )

    total_returned_today = fields.Integer(
        string='Dikembalikan Hari Ini',
        compute='_compute_stats'
    )

    def init(self):
        """Auto-create satu record dashboard saat install modul."""
        if not self.search([], limit=1):
            self.create({'name': 'Dashboard'})

    @api.depends()
    def _compute_stats(self):
        Book = self.env['library.book']
        Borrowing = self.env['library.borrowing']
        today = fields.Date.today()

        total_books = Book.search_count([])
        total_stock = sum(Book.search([]).mapped('stock'))
        total_borrowed = Borrowing.search_count([('state', '=', 'borrowed')])
        total_overdue = Borrowing.search_count([
            ('state', '=', 'borrowed'),
            ('due_date', '<', today),
        ])
        total_returned_today = Borrowing.search_count([
            ('state', '=', 'returned'),
            ('return_date', '=', today),
        ])

        for rec in self:
            rec.total_books = total_books
            rec.total_stock = total_stock
            rec.total_borrowed = total_borrowed
            rec.total_overdue = total_overdue
            rec.total_returned_today = total_returned_today

    def action_view_borrowed(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Sedang Dipinjam',
            'res_model': 'library.borrowing',
            'view_mode': 'list,form',
            'domain': [('state', '=', 'borrowed')],
        }

    def action_view_overdue(self):
        today = fields.Date.today()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Telat Dikembalikan',
            'res_model': 'library.borrowing',
            'view_mode': 'list,form',
            'domain': [
                ('state', '=', 'borrowed'),
                ('due_date', '<', today),
            ],
        }

    def action_view_books(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Semua Buku',
            'res_model': 'library.book',
            'view_mode': 'list,form',
        }