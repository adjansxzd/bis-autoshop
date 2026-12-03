import django, os, sys
sys.path.insert(0, os.getcwd())
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()
from django.apps import apps
from django.db import models as m

MODELS = [
    ("accounts", "User"), ("accounts", "GarageCar"),
    ("catalog", "Category"), ("catalog", "Brand"), ("catalog", "CarModel"), ("catalog", "Product"), ("catalog", "Review"),
    ("orders", "Cart"), ("orders", "CartItem"), ("orders", "Order"), ("orders", "OrderItem"), ("orders", "OrderEvent"),
    ("inventory", "Warehouse"), ("inventory", "WarehouseStock"), ("inventory", "Supplier"),
    ("inventory", "StockReceipt"), ("inventory", "StockReceiptItem"), ("inventory", "StockMovement"),
]
KEEP = {  # a few important non-key attributes per table (all keys are always shown)
    "User": ["username", "email", "role", "phone"],
    "GarageCar": ["year", "is_current"],
    "Category": ["slug", "name_en", "name_ru"],
    "Brand": ["name", "country"],
    "CarModel": ["make", "model", "year_from", "year_to"],
    "Product": ["sku", "name_en", "price", "stock", "oem_numbers"],
    "Review": ["rating", "text"],
    "CartItem": ["quantity"],
    "Order": ["number", "status", "delivery_method", "payment_method", "total"],
    "OrderItem": ["quantity", "price"],
    "OrderEvent": ["kind", "status", "created_at"],
    "Warehouse": ["name"],
    "WarehouseStock": ["quantity"],
    "Supplier": ["name", "email"],
    "StockReceipt": ["number", "status"],
    "StockReceiptItem": ["quantity"],
    "StockMovement": ["kind", "quantity"],
}
COLOR = {"accounts": "#e8f0fb", "catalog": "#eaf6ee", "orders": "#fdf3e3", "inventory": "#f3ecfa"}
def typ(f):
    t = f.get_internal_type().replace("Field", "")
    return {"BigAuto": "int", "Auto": "int", "Char": "varchar", "Decimal": "decimal", "PositiveInteger": "int",
            "PositiveSmallInteger": "int", "Integer": "int", "SmallInteger": "int", "DateTime": "datetime", "Text": "text",
            "Boolean": "bool", "Email": "varchar", "Slug": "varchar", "ForeignKey": "int", "OneToOne": "int", "JSON": "json",
            "Image": "file", "File": "file"}.get(t, t.lower())
nodes, edges = [], []
names = {n for _, n in MODELS}
for app, name in MODELS:
    M = apps.get_model(app, name)
    rows = []
    for f in M._meta.concrete_fields:
        if f.primary_key:
            rows.append(("PK", f.column, typ(f)))
        elif isinstance(f, m.ForeignKey):
            target = f.related_model.__name__
            rows.append(("FK", f.column, "→ " + target))
            if target in names:
                one = isinstance(f, m.OneToOneField)
                edges.append((name, target, f.column, one, f.null))
        elif f.name in KEEP.get(name, []):
            u = " (UK)" if f.unique else ""
            rows.append(("", f.column + u, typ(f)))
    for f in M._meta.many_to_many:
        if f.related_model.__name__ in names:
            join = f.remote_field.through._meta.db_table
            nodes.append((join, "#ffffff", [("PK", "id", "int"), ("FK", M.__name__.lower() + "_id", "→ " + name),
                                              ("FK", f.related_model.__name__.lower() + "_id", "→ " + f.related_model.__name__)], join))
            edges.append((join, name, M.__name__.lower() + "_id", False, False))
            edges.append((join, f.related_model.__name__, f.related_model.__name__.lower() + "_id", False, False))
    nodes.append((name, COLOR[app], rows, M._meta.db_table))

def label(name, color, rows, table):
    h = f'<table border="0" cellborder="1" cellspacing="0" cellpadding="4" bgcolor="{color}">'
    h += f'<tr><td colspan="3" bgcolor="#2b4c7e"><font color="white"><b>{name}</b></font></td></tr>'
    for k, col, t in rows:
        kc = {"PK": "#b45309", "FK": "#1d4ed8"}.get(k, "#000")
        kk = f'<font color="{kc}"><b>{k}</b></font>' if k else ""
        port = col.split(" ")[0]
        h += f'<tr><td align="left">{kk}</td><td align="left" port="{port}">{col.replace("&","&amp;")}</td><td align="left"><font color="#555555">{t.replace("→","&rarr;")}</font></td></tr>'
    return "<" + h + "</table>>"
out = ['digraph ER {', 'graph [rankdir=LR, fontname="Inter", fontsize=22, nodesep=0.3, ranksep=1.1, pad=0.3, label="BIS AutoShop — ER diagram (main tables; PK = primary key, FK = foreign key, UK = unique)", labelloc=t];',
       'node [shape=plain, fontname="Inter", fontsize=12];', 'edge [fontname="Inter", fontsize=10, color="#555555", dir=both, arrowsize=0.9];']
for name, color, rows, table in nodes:
    out.append(f'"{name}" [label={label(name, color, rows, table)}];')
for child, parent, col, one, null in edges:
    head = "teeodot" if null else "teetee"
    tail = "teeodot" if one else "crowodot"
    out.append(f'"{child}" -> "{parent}" [arrowtail={tail}, arrowhead={head}];')
out.append("}")
open(sys.argv[1], "w").write("\n".join(out))
print(len(nodes), "entities", len(edges), "relations")
