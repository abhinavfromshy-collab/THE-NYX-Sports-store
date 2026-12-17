>>>Nyx Sports Store Inventory Tool<<<

A menu-driven Python program that helps a small sports shop manage its:

products, suppliers and sales. Written for the B100 Introduction to
Computer Programming with Python module at Gisma University of Applied
Sciences.

________
Purpose
________

The purpose of this code is to keep track of waht the NYX sports store sells, how much stock is left for availability and who supplies it.Basically, Nyx Sports Store Inventory Tool replaces a massive amount of scrawled notes and guesswork with a single clear view of what's on the shelf, what's selling and what needs reordering.

____________
Key features
____________

* View all products
* Add a new product
* Search by name, category or brand
* Record a sale (with an optional discount) and reduce the stock
* Restock a product
* Low-stock report that also shows the supplier’s contact details
* Save a sales report to a text file
* Data is loaded from and saved to CSV files

+Files+

Column 1	Column 2
File	What it contains
main.py	The menu and all user input
sportsventory.py	SportsVentory class: manages items, suppliers and sales, and reads/writes the CSV files
sports_items.py	SportsItem class: one product
supplier.py	Supplier class: one supplier
sales.py	Sale class: one sale
data/products.csv	Sample product data
data/suppliers.csv	Sample supplier data
data/sales.csv	Sample sales data
reports/	The sales report is saved here

+Requirements+

* Python 3 (developed and tested on Python 3.14, Windows)
* No extra libraries required. Just the standard library.

+Installation and running+

1. Download the project (green Code button, then Download ZIP) and
unzip it or clone it via git.
2. Open a terminal in the project folder.
3. Make sure the reports folder exists.
4. Run:

python main.py

_____________
Example usage
_____________

=_=_= NYX 🎾SpOrTs🎾 ST0RE =_=_=
1. View all products
2. Add a product
3. Search products
4. Record a sale
5. Restock the sports products
6. Low_stock report
7. save sales report to a file
8. Save and exit
choose an option (1-8): 3

--- Search products ---
Search word (name, category or brand): nyx
P008 | Dumbbell Set 10kg | Fitness | Nyx | EUR 39.00 | Stock: 6
P012 | Nyx Steel Water Bottle 750ml | Accessories | Nyx | EUR 11.90 | Stock: 28
P014 | Nyx Resistance Bands Set | Fitness | Nyx | EUR 12.50 | Stock: 9

+Data files+

The CSV files have a header row. Each product row holds: item_id, name,
category, brand, price, quantity, reorder_level, supplier_id. Choosing
Option 8 saves all the changes back to these files.

==Author==

Abhinav Shylo, B100 Individual Project