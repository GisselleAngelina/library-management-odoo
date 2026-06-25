# Library Management — Odoo Module

A library borrowing system built as a custom Odoo 19 module. Manages book inventory, borrowing transactions, and provides a real-time dashboard for library staff.
---

## Features

- **Book management** — add books with title, author, ISBN, and stock; automatic status update based on available stock
- **Borrowing workflow** — draft → borrowed → returned state machine with auto-set borrow date and 7-day due date
- **Overdue detection** — computed field flags late returns with a warning
- **Real-time dashboard** — shows total books, available stock, active borrowings, overdue count, and returns today with drill-down links
- **Data integrity** — unique constraint on (title, author, ISBN) at both ORM and database level

## Tech Stack

- [Odoo 19](https://www.odoo.com/) — ERP framework
- Python 3.12
- PostgreSQL 15

## Project Structure
```
library_management/
├── models/
│   ├── book.py          # library.book model
│   ├── borrowing.py     # library.borrowing model
│   └── dashboard.py     # library.dashboard model (computed stats)
├── views/
│   ├── book_views.xml
│   ├── borrowing_views.xml
│   └── dashboard_views.xml
├── security/
│   └── ir.model.access.csv
└── __manifest__.py
```

## Installation

### Option A — Docker (recommended)

Requirements: [Docker](https://docs.docker.com/get-docker/) and [Docker Compose](https://docs.docker.com/compose/)

```bash
git clone https://github.com/GisselleAngelina/library-management-odoo.git
cd library-management-odoo
docker compose up -d
```

Then open [http://localhost:8069](http://localhost:8069), create a database, and install the **Library Management** module from Apps.

### Option B — Manual

Requirements: Odoo 19, Python 3.12, PostgreSQL 15

1. Clone this repo into your Odoo addons path:
   ```bash
   git clone https://github.com/GisselleAngelina/library-management-odoo.git /path/to/odoo/addons/library_management
   ```
2. Restart Odoo and update the module list
3. Install **Library Management** from Apps

## Usage

1. Go to **Perpustakaan → Buku** to add books
2. Go to **Perpustakaan → Peminjaman** to create a borrowing record, then click **Pinjam**
3. Click **Kembalikan** when the book is returned
4. Go to **Perpustakaan → Dashboard** for a live summary

## Author

**Gisselle Angelina Tanuwidjaja**  
[GitHub](https://github.com/GisselleAngelina) · [LinkedIn](https://www.linkedin.com/in/gisselle-angelina/)