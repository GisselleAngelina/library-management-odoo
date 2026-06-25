from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta

BORROW_DURATION_DAYS = 7


class LibraryBorrowing(models.Model):
    _name = 'library.borrowing'
    _description = 'Peminjaman Buku'
    _rec_name = 'book_id'

    book_id = fields.Many2one(
        'library.book',
        string='Buku',
        required=True
    )

    borrower_id = fields.Many2one(
        'res.partner',
        string='Peminjam',
        required=True
    )

    borrow_date = fields.Date(string='Tanggal Pinjam')
    due_date = fields.Date(string='Batas Pengembalian')
    return_date = fields.Date(string='Tanggal Kembali')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('borrowed', 'Dipinjam'),
        ('returned', 'Dikembalikan'),
    ], string='Status', default='draft')

    is_overdue = fields.Boolean(
        string='Telat',
        compute='_compute_is_overdue'
    )

    overdue_warning = fields.Char(
        string='',
        compute='_compute_is_overdue'
    )

    @api.depends('due_date', 'state')
    def _compute_is_overdue(self):
        today = fields.Date.today()
        for rec in self:
            if rec.due_date and rec.state == 'borrowed' and rec.due_date < today:
                rec.is_overdue = True
                rec.overdue_warning = 'Buku ini telat dikembalikan!'
            else:
                rec.is_overdue = False
                rec.overdue_warning = ''

    def action_borrow(self):
        for rec in self:
            if rec.state != 'draft':
                raise ValidationError('Hanya record dengan status Draft yang bisa dipinjam.')

            if rec.book_id.stock <= 0:
                raise ValidationError(
                    'Stok buku "%s" habis, tidak bisa dipinjam!' % rec.book_id.name
                )

            rec.book_id.stock -= 1
            rec.borrow_date = fields.Date.today()
            rec.due_date = fields.Date.today() + timedelta(days=BORROW_DURATION_DAYS)
            rec.state = 'borrowed'

    def action_return(self):
        for rec in self:
            if rec.state != 'borrowed':
                raise ValidationError('Hanya record dengan status Dipinjam yang bisa dikembalikan.')

            rec.book_id.stock += 1
            rec.return_date = fields.Date.today()
            rec.state = 'returned'