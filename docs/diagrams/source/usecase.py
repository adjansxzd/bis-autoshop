# Use-case diagram for BIS AutoShop as SVG (UML notation), then PNG via rsvg-convert.
import subprocess, sys
W, H = 1500, 1060
out = []
def a(s): out.append(s)
FONT = "Inter, DejaVu Sans, Arial, sans-serif"
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">')
a('<defs><marker id="tri" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="14" markerHeight="14" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#fff" stroke="#333" stroke-width="1.2"/></marker>'
  '<marker id="open" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,0 L10,5 L0,10" fill="none" stroke="#666" stroke-width="1.3"/></marker></defs>')
a(f'<rect width="{W}" height="{H}" fill="#fff"/>')
a(f'<text x="{W/2}" y="38" text-anchor="middle" font-size="24" font-weight="700" fill="#111">BIS AutoShop — Use-case diagram</text>')
# system boundary
SX, SY, SW, SH = 300, 70, 900, 965
a(f'<rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="14" fill="#f7f9fc" stroke="#2b4c7e" stroke-width="2"/>')
a(f'<text x="{SX+SW/2}" y="{SY+30}" text-anchor="middle" font-size="17" font-weight="700" fill="#2b4c7e">«system» BIS AutoShop (web shop + admin panel)</text>')

def actor(x, y, name, sub=None):
    a(f'<g stroke="#222" stroke-width="2.2" fill="none"><circle cx="{x}" cy="{y-48}" r="13"/><line x1="{x}" y1="{y-35}" x2="{x}" y2="{y}"/>'
      f'<line x1="{x-22}" y1="{y-22}" x2="{x+22}" y2="{y-22}"/><line x1="{x}" y1="{y}" x2="{x-18}" y2="{y+30}"/><line x1="{x}" y1="{y}" x2="{x+18}" y2="{y+30}"/></g>')
    a(f'<text x="{x}" y="{y+52}" text-anchor="middle" font-size="16" font-weight="700" fill="#111">{name}</text>')
    if sub: a(f'<text x="{x}" y="{y+70}" text-anchor="middle" font-size="12" fill="#555">{sub}</text>')

UC = {}
def uc(key, x, y, text, w=300):
    UC[key] = (x, y, w/2, 27)
    a(f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="27" fill="#fff" stroke="#2b4c7e" stroke-width="1.6"/>')
    lines = text.split("\n")
    for i, t in enumerate(lines):
        dy = (i - (len(lines)-1)/2) * 17 + 5
        a(f'<text x="{x}" y="{y+dy}" text-anchor="middle" font-size="14" fill="#111">{t.replace("&","&amp;")}</text>')

def edge_pt(key, fromx, fromy):
    import math
    x, y, rx, ry = UC[key]
    dx, dy = fromx - x, fromy - y
    t = 1 / math.sqrt((dx/rx)**2 + (dy/ry)**2)
    return x + dx*t, y + dy*t

def link(ax, ay, key):
    x, y, rx, ry = UC[key]
    px, py = (x - rx, y) if ax < x else (x + rx, y)
    a(f'<line x1="{ax}" y1="{ay}" x2="{px:.1f}" y2="{py:.1f}" stroke="#444" stroke-width="1.3"/>')

def cdep(k1, k2, label, side, off):
    x1, y1, rx1, _ = UC[k1]; x2, y2, rx2, _ = UC[k2]
    sx = 1 if side == "r" else -1
    p1 = (x1 + sx*rx1, y1); p2 = (x2 + sx*rx2, y2)
    cx = max(p1[0], p2[0]) + off if sx > 0 else min(p1[0], p2[0]) - off
    a(f'<path d="M{p1[0]},{p1[1]} C{cx},{p1[1]} {cx},{p2[1]} {p2[0]},{p2[1]}" fill="none" stroke="#666" stroke-width="1.3" stroke-dasharray="6 4" marker-end="url(#open)"/>')
    mx = 0.125*p1[0] + 0.75*cx + 0.125*p2[0]; my = (p1[1]+p2[1])/2
    a(f'<text x="{mx+6 if sx>0 else mx-6:.0f}" y="{my+4:.0f}" font-size="12" fill="#555" text-anchor="{"start" if sx>0 else "end"}">{label}</text>')

def dep(k1, k2, label):
    x1, y1, _, _ = UC[k1]; x2, y2, _, _ = UC[k2]
    p1 = edge_pt(k1, x2, y2); p2 = edge_pt(k2, x1, y1)
    a(f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="#666" stroke-width="1.3" stroke-dasharray="6 4" marker-end="url(#open)"/>')
    mx, my = (p1[0]+p2[0])/2, (p1[1]+p2[1])/2
    a(f'<text x="{mx+6:.0f}" y="{my:.0f}" font-size="12" fill="#666">{label}</text>')

L, R = 525, 975   # use-case columns
# customer side (left column)
uc("car",    L, 140, "Pick my car (make / model / year)")
uc("browse", L, 215, "Browse & filter catalog")
uc("search", L, 290, "Search parts, categories, cars")
uc("cart",   L, 365, "Add parts to cart")
uc("reg",    L, 440, "Register / Sign in")
uc("order",  L, 590, "Place order\n(delivery + payment)")
uc("pay",    L, 680, "Pay with Kaspi QR / card (demo)")
uc("track",  L, 755, "Track order status & history")
uc("cancel", L, 830, "Cancel order (stock returns)")
uc("review", L, 905, "Rate & review a bought part")
uc("acct",   L, 980, "Manage account & my cars")
# shop side (right column)
uc("catalog", R, 160, "Manage catalog (CRUD:\nparts, categories, brands, cars)")
uc("process", R, 240, "Process orders\n(change status)")
uc("stock",   R, 320, "Receive stock from supplier")
uc("journal", R, 395, "View stock balances & journal")
uc("analytics", R, 470, "View sales analytics")
uc("moder",   R, 545, "Moderate reviews")
uc("users",   R, 700, "Manage users & roles")
uc("google",  R, 900, "Sign in with Google")

# actors
GX, GY = 120, 300; actor(GX, GY, "Guest")
CX, CY = 120, 800; actor(CX, CY, "Customer", "signed-in driver")
MX, MY = 1380, 360; actor(MX, MY, "Manager", "shop staff")
AX, AY = 1380, 700; actor(AX, AY, "Administrator")
OX, OY = 1380, 920; actor(OX, OY, "Google", "external identity")

# generalization: Customer -> Guest, Administrator -> Manager
a(f'<line x1="{CX}" y1="{CY-62}" x2="{GX}" y2="{GY+78}" stroke="#333" stroke-width="1.6" marker-end="url(#tri)"/>')
a(f'<line x1="{AX}" y1="{AY-62}" x2="{MX}" y2="{MY+78}" stroke="#333" stroke-width="1.6" marker-end="url(#tri)"/>')

for k in ["car", "browse", "search", "cart", "reg"]: link(GX+25, GY-22, k)
for k in ["order", "pay", "track", "cancel", "review", "acct"]: link(CX+25, CY-22, k)
link(OX-25, OY-25, "google")
for k in ["catalog", "process", "stock", "journal", "analytics", "moder"]: link(MX-25, MY-25, k)
link(AX-25, AY-25, "users")

cdep("order", "cart", "«include»", "r", 70)
cdep("order", "reg", "«include»", "r", 30)
gx, gy, grx, _ = UC["google"]; rx_, ry_, rrx, _ = UC["reg"]
a(f'<line x1="{gx-grx}" y1="{gy}" x2="{rx_+rrx}" y2="{ry_+8}" stroke="#666" stroke-width="1.3" stroke-dasharray="6 4" marker-end="url(#open)"/>')
a(f'<text x="{(gx-grx+rx_+rrx)/2+52:.0f}" y="{(gy+ry_)/2+90:.0f}" font-size="12" fill="#555">«extend»</text>')

# legend
a(f'<text x="{W/2}" y="{H-8}" text-anchor="middle" font-size="12" fill="#555">Hollow arrow = generalization (a Customer can do everything a Guest can; an Administrator everything a Manager can). 5 actors · 19 use cases.</text>')
a('</svg>')
svg = sys.argv[1]
open(svg, "w").write("\n".join(out))
subprocess.run(["rsvg-convert", "-z", "1.5", "-o", svg.replace(".svg", ".png"), svg], check=True)
