from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from datetime import datetime
import os
import sys


def resource_path(relative_path):
    """Resolve a path that works both when running as a plain .py script
    and when bundled into a single .exe by PyInstaller (which extracts
    data files into a temporary folder referenced by sys._MEIPASS)."""
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


# ------------------- Shop Info -------------------
SHOP_NAME = "Aduthurai Ayyangar Bakery"
SHOP_ANNOUNCEMENT = "Now serving fresh bakes daily  •  Ask us about our Loyalty Points program!"
SHOP_PHONE = "7708308425"

# ------------------- Product Data -------------------
# Items sold as a single unit use "price".
# Items sold by weight use "price_per_kg" and "sold_by_weight": True -
# selecting one of these opens a quantity (grams/kg) picker.
products = {
    "Bread":   {"price": 40,  "image": "bread.png",   "emoji": "🍞", "category": "Breads"},
    "Cake":    {"price": 250, "image": "cake.png",    "emoji": "🎂", "category": "Cakes"},
    "Cookies": {"price": 50,  "image": "cookies.png", "emoji": "🍪", "category": "Cookies & Snacks"},
    "Muffin":  {"price": 60,  "image": "muffin.png",  "emoji": "🧁", "category": "Muffins & Pastries"},

    "Milk Kova":       {"price_per_kg": 420, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\Prema-Vilas-Milk-Kova.webp",     "emoji": "🥛", "category": "Sweets"},
    "Kalakand":        {"price_per_kg": 380, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\360_F_1698491128_tGipu7Gv2tAm7zimu1XL3gvyPHDcOFu1.jpg",      "emoji": "🍮", "category": "Sweets"},
    "Gulab Jamun":     {"price_per_kg": 320, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\soft-gulab-jamun-recipe-for-raksha-bandhan-from-dough-to-syrup-all-you-need-to-know.webp",   "emoji": "🍩", "category": "Sweets"},
    "Kaju Katli":      {"price_per_kg": 800, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\delicious-indian-sweet-kaju-katli-white-bowl-183315959.webp",    "emoji": "💎", "category": "Sweets"},
    "Ladoo":           {"price_per_kg": 320, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\images.jpg",         "emoji": "🟡", "category": "Sweets"},
    "Fruit Ladoo":     {"price_per_kg": 360, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\img_1333-scaled.jpeg",   "emoji": "🍇", "category": "Sweets"},
    "Boost Barfi":     {"price_per_kg": 400, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\BOOSTBURFI-IMG_1344_1080x1080.webp",   "emoji": "🍫", "category": "Sweets"},
    "Soan Papdi":      {"price_per_kg": 300, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\360_F_1629229340_OH1wCN8mKC3NQ4l4qHKG15drclxDsCXn.jpg",    "emoji": "🥮", "category": "Sweets"},
    "Carrot Halwa":    {"price_per_kg": 350, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\images (1).jpg",  "emoji": "🥕", "category": "Sweets"},
    "Wheat Halwa":     {"price_per_kg": 320, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\wheat-halwa.jpg",   "emoji": "🌾", "category": "Sweets"},

    # ---- Puffs (unit priced) ----
    "Veg Puff":      {"price": 20, "image": r"C:\Users\adhit\Downloads\Bakery\IMG_20180306_084523_451.jpg",      "emoji": "🥟", "category": "Puffs"},
    "Egg Puff":      {"price": 20, "image": r"C:\Users\adhit\Downloads\Bakery\images (2).jpg",      "emoji": "🥚", "category": "Puffs"},
    "Paneer Puff":   {"price": 25, "image": r"C:\Users\adhit\Downloads\Bakery\zSDltu6mX6opWaHcyh4ZUQpuTkTJgxkVak02uPU2.jpeg",   "emoji": "🧀", "category": "Puffs"},
    "Mushroom Puff": {"price": 25, "image": r"C:\Users\adhit\Downloads\Bakery\tastery-s-mushroom-puff.jpg", "emoji": "🍄", "category": "Puffs"},

    # ---- Extra cake slices/pastries (unit priced) ----
    "Cup Cake":          {"price": 10, "image": "cup_cake.png",          "emoji": "🧁", "category": "Cakes"},
    "Pineapple Cake":    {"price": 20, "image": "pineapple_cake.png",    "emoji": "🍰", "category": "Cakes"},
    "Chocolate Cake":    {"price": 25, "image": "chocolate_cake.png",    "emoji": "🍫", "category": "Cakes"},
    "Black Forest Cake": {"price": 40, "image": "black_forest_cake.png", "emoji": "🎂", "category": "Cakes"},

    # ---- Spicy Snacks / Namkeen (sold by weight, like Sweets) ----
    "Mixture": {"price_per_kg": 280, "sold_by_weight": True, "image": r"C:\Users\adhit\Downloads\Bakery\mixture-main.jpg", "emoji": "🌶️", "category": "Spicy Snacks"},
    
}

# Weight options offered whenever a "sold_by_weight" item is selected.
WEIGHT_OPTIONS = ["50g", "100g", "150g", "200g", "500g", "1kg", "2kg"]

CATEGORY_ICONS = {
    "All Items": "🍽️",
    "Breads": "🍞",
    "Cakes": "🎂",
    "Cookies & Snacks": "🍪",
    "Muffins & Pastries": "🧁",
    "Sweets": "🍬",
    "Puffs": "🥟",
    "Spicy Snacks": "🌶️",
}
CATEGORIES = list(CATEGORY_ICONS.keys())

# cart is keyed by a unique string per line item:
#   - plain products key on their own name, e.g. "Bread"
#   - weight-based sweets key on "Name|Weight", e.g. "Kalakand|500g"
# each value: {"display": str, "qty": int, "unit_price": float}
cart = {}
images = []          # keeps PhotoImage references alive
held_orders = []     # [{"time": datetime, "cart": {...}}]

# ------------------- Palette: jewel-tone plum & gold -------------------
COL_GRAD_TOP    = "#5B2A6E"   # deep plum
COL_GRAD_BOT    = "#2E1440"   # near-black plum
COL_SIDEBAR     = "#231136"
COL_SIDEBAR_TXT = "#C9BCD9"
COL_SIDEBAR_ACT = "#E0A63A"   # gold
COL_PAGE_BG     = "#F7F3FB"
COL_CARD        = "#FFFFFF"
COL_CARD_HOV    = "#FBF1DE"
COL_SHADOW      = "#E4D7EF"
COL_BORDER      = "#EAE1F3"
COL_TEXT        = "#241531"
COL_MUTED       = "#8B7E9B"
COL_ACCENT      = "#E0A63A"   # gold
COL_ACCENT_DK   = "#B9821F"
COL_PLUM        = "#7A3D96"
COL_BLUE        = "#3A6FD8"
COL_SUCCESS     = "#279159"
COL_SUCCESS_DK  = "#1D6F43"
COL_DANGER      = "#D6455B"
COL_DANGER_DK   = "#AC3548"
FONT = "Segoe UI"


# ------------------- Canvas helpers -------------------
def rounded_rect(canvas, x1, y1, x2, y2, radius=14, **kwargs):
    points = [
        x1 + radius, y1, x2 - radius, y1, x2, y1, x2, y1 + radius,
        x2, y2 - radius, x2, y2, x2 - radius, y2, x1 + radius, y2,
        x1, y2, x1, y2 - radius, x1, y1 + radius, x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)


def vertical_gradient(canvas, width, height, color_top, color_bottom):
    def hexrgb(h):
        h = h.lstrip("#")
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

    r1, g1, b1 = hexrgb(color_top)
    r2, g2, b2 = hexrgb(color_bottom)
    steps = max(height, 1)
    for i in range(steps):
        t = i / steps
        r = int(r1 + (r2 - r1) * t)
        g = int(g1 + (g2 - g1) * t)
        b = int(b1 + (b2 - b1) * t)
        canvas.create_line(0, i, width, i, fill=f"#{r:02x}{g:02x}{b:02x}")


def make_pill_button(parent, text, fill, fill_hover, fg, command, width=120, height=38, state=NORMAL):
    bg = parent["bg"] if "bg" in parent.keys() else COL_PAGE_BG
    canvas = Canvas(parent, width=width, height=height, bg=bg, highlightthickness=0, cursor="hand2")
    canvas._enabled = (state == NORMAL)
    canvas._fill = fill
    canvas._fill_hover = fill_hover

    def draw(color):
        canvas.delete("all")
        rounded_rect(canvas, 2, 2, width - 2, height - 2, radius=height // 2,
                     fill=(color if canvas._enabled else "#DCD4E6"), outline="")
        canvas.create_text(width // 2, height // 2, text=text,
                            fill=(fg if canvas._enabled else "#FFFFFF"),
                            font=(FONT, 10, "bold"))

    draw(fill)
    canvas.bind("<Button-1>", lambda _e: command() if canvas._enabled else None)
    canvas.bind("<Enter>", lambda _e: draw(canvas._fill_hover) if canvas._enabled else None)
    canvas.bind("<Leave>", lambda _e: draw(canvas._fill))
    canvas._draw = draw
    return canvas


def set_button_state(canvas_btn, state):
    canvas_btn._enabled = (state == NORMAL)
    canvas_btn.config(cursor="hand2" if canvas_btn._enabled else "arrow")
    canvas_btn._draw(canvas_btn._fill)


_SCROLLABLE_REGISTRY = []   # list of (wrap_frame, canvas) pairs
_WHEEL_INSTALLED = {"done": False}


def _find_scroll_canvas(widget):
    w = widget
    while w is not None:
        for wrap, canvas in _SCROLLABLE_REGISTRY:
            if w == wrap:
                return canvas
        w = w.master
    return None


def _install_global_wheel_handler(root_widget):
    if _WHEEL_INSTALLED["done"]:
        return
    _WHEEL_INSTALLED["done"] = True

    def handler(event):
        try:
            under = event.widget.winfo_containing(event.x_root, event.y_root)
        except Exception:
            under = event.widget
        canvas = _find_scroll_canvas(under)
        if canvas is None:
            return
        if getattr(event, "num", None) == 4:
            delta = -1
        elif getattr(event, "num", None) == 5:
            delta = 1
        else:
            delta = int(-1 * (event.delta / 120))
        canvas.yview_scroll(delta, "units")

    root_widget.bind_all("<MouseWheel>", handler)
    root_widget.bind_all("<Button-4>", handler)
    root_widget.bind_all("<Button-5>", handler)


def make_scrollable(parent, bg=COL_PAGE_BG):
    """Build a vertically-scrollable area. Returns (wrapper_frame, inner_frame) -
    pack/grid content into inner_frame, and pack the wrapper_frame into your layout.
    Mouse-wheel scrolling works anywhere over the area (including over child
    widgets like cards or labels), on Windows, macOS and Linux."""
    wrap = Frame(parent, bg=bg)

    canvas = Canvas(wrap, bg=bg, highlightthickness=0)
    scrollbar = ttk.Scrollbar(wrap, orient=VERTICAL, command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    inner = Frame(canvas, bg=bg)
    inner_id = canvas.create_window((0, 0), window=inner, anchor="nw")

    def _on_inner_configure(_event=None):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def _on_canvas_configure(event):
        canvas.itemconfig(inner_id, width=event.width)

    inner.bind("<Configure>", _on_inner_configure)
    canvas.bind("<Configure>", _on_canvas_configure)

    _SCROLLABLE_REGISTRY.append((wrap, canvas))
    _install_global_wheel_handler(parent.winfo_toplevel())

    return wrap, inner


def load_image(filename, size=(72, 72)):
    path = resource_path(filename)
    if not os.path.exists(path):
        return None
    try:
        img = Image.open(path)
        resample = getattr(Image, "Resampling", Image).LANCZOS
        img = img.resize(size, resample)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"[warning] could not load {filename}: {e} - using emoji icon instead")
        return None


# ------------------- Weight helpers -------------------
def weight_to_grams(label):
    """Convert a label like '500g' or '1kg' into a gram amount (float)."""
    label = label.strip().lower()
    if label.endswith("kg"):
        return float(label[:-2]) * 1000
    if label.endswith("g"):
        return float(label[:-1])
    return 0.0


def price_for_weight(price_per_kg, weight_label):
    grams = weight_to_grams(weight_label)
    return price_per_kg * grams / 1000


# ------------------- Core cart logic -------------------
def calculate_total():
    return sum(entry["qty"] * entry["unit_price"] for entry in cart.values())


def cart_key(name, weight=None):
    return f"{name}|{weight}" if weight else name


def add_product(name, weight=None):
    """Add one unit of a product to the cart. For sold-by-weight items,
    `weight` must be one of WEIGHT_OPTIONS - the unit price is computed
    from price_per_kg for that specific weight."""
    key = cart_key(name, weight)
    if key in cart:
        cart[key]["qty"] += 1
    else:
        info = products[name]
        if weight:
            unit_price = price_for_weight(info["price_per_kg"], weight)
            display = f"{name} ({weight})"
        else:
            unit_price = info["price"]
            display = name
        cart[key] = {"display": display, "qty": 1, "unit_price": unit_price}
    rebuild_order_rows()


def inc_qty(key):
    if key in cart:
        cart[key]["qty"] += 1
    rebuild_order_rows()


def dec_qty(key):
    if key in cart:
        cart[key]["qty"] -= 1
        if cart[key]["qty"] <= 0:
            del cart[key]
    rebuild_order_rows()


def delete_item(key):
    if key in cart:
        del cart[key]
    rebuild_order_rows()


def clear_bill(confirm=True):
    if not cart:
        return
    if (not confirm) or messagebox.askyesno("Clear Order", "Remove all items from the current order?"):
        cart.clear()
        rebuild_order_rows()


# ------------------- Totals -------------------
def compute_totals():
    total = calculate_total()
    try:
        disc_pct = float(discount_var.get() or 0)
        disc_pct = max(0.0, min(100.0, disc_pct))
    except ValueError:
        disc_pct = 0.0
    disc_amt = total * disc_pct / 100
    subtotal = total - disc_amt
    grand = subtotal

    total_label.config(text=f"Rs.{total:,.2f}")
    discount_label.config(text=f"Discount ({disc_pct:g}%)")
    discount_amt_label.config(text=f"- Rs.{disc_amt:,.2f}")
    subtotal_label.config(text=f"Rs.{subtotal:,.2f}")
    grand_label.config(text=f"Grand Total: Rs.{grand:,.2f}")
    return total, disc_pct, disc_amt, subtotal, grand


def on_discount_change(*_args):
    compute_totals()


# ------------------- Order rows (right panel) -------------------
def rebuild_order_rows():
    for w in order_rows_frame.winfo_children():
        w.destroy()

    if not cart:
        Label(order_rows_frame, text="🧺  No items yet\nTap a product to start the order",
              font=(FONT, 10), fg=COL_MUTED, bg=COL_CARD, justify="center").pack(pady=34)
    else:
        for i, (key, entry) in enumerate(cart.items()):
            display = entry["display"]
            qty = entry["qty"]
            price = entry["unit_price"]
            row_total = price * qty
            row_bg = COL_CARD if i % 2 == 0 else "#FBF7EE"
            row = Frame(order_rows_frame, bg=row_bg)
            row.pack(fill=X, pady=1)

            Button(row, text="✕", font=(FONT, 8, "bold"), fg=COL_DANGER, bg=row_bg,
                   relief=FLAT, bd=0, cursor="hand2", activebackground=row_bg,
                   command=lambda k=key: delete_item(k)).grid(row=0, column=0, padx=(4, 6), pady=6)

            Label(row, text=display, font=(FONT, 11, "bold"), fg=COL_TEXT, bg=row_bg,
                  anchor="w", width=14).grid(row=0, column=1, sticky="w")

            qty_box = Frame(row, bg=row_bg)
            qty_box.grid(row=0, column=2, padx=6)
            Button(qty_box, text="−", font=(FONT, 9, "bold"), width=2, relief=FLAT,
                   bg="#F0E7F7", fg=COL_PLUM, activebackground="#E4D2F1",
                   command=lambda k=key: dec_qty(k)).pack(side=LEFT)
            Label(qty_box, text=str(qty), font=(FONT, 10, "bold"), bg=row_bg, fg=COL_TEXT, width=2).pack(side=LEFT)
            Button(qty_box, text="+", font=(FONT, 9, "bold"), width=2, relief=FLAT,
                   bg="#F0E7F7", fg=COL_PLUM, activebackground="#E4D2F1",
                   command=lambda k=key: inc_qty(k)).pack(side=LEFT)

            Label(row, text=f"Rs.{price:.2f}", font=(FONT, 10), fg=COL_BLUE, bg=row_bg,
                  width=8, anchor="e").grid(row=0, column=3, padx=(6, 0))
            Label(row, text=f"Rs.{row_total:.2f}", font=(FONT, 10, "bold"), fg=COL_TEXT, bg=row_bg,
                  width=9, anchor="e").grid(row=0, column=4, padx=(6, 4))

    item_count_label.config(text=f"{sum(e['qty'] for e in cart.values())} item(s)" if cart else "0 items")
    state = NORMAL if cart else DISABLED
    for b in (kot_btn, bill_btn, hold_btn):
        set_button_state(b, state)
    compute_totals()


# ------------------- Catalog (left, filtered by category + search) -------------------
def get_filtered_products():
    cat = selected_category.get()
    query = search_var.get().strip().lower()
    result = []
    for name, info in products.items():
        if cat != "All Items" and info["category"] != cat:
            continue
        if query and query not in name.lower():
            continue
        result.append(name)
    return result


def on_card_click(name):
    info = products[name]
    if info.get("sold_by_weight"):
        open_weight_selector(name)
    else:
        add_product(name)


# ------------------- Weight / quantity selector popup -------------------
def open_weight_selector(name):
    info = products[name]
    win = Toplevel(root)
    win.title(f"Select Quantity - {name}")
    win.configure(bg=COL_PAGE_BG)
    win_w, win_h = 420, 620
    win.geometry(f"{win_w}x{win_h}")
    win.minsize(360, 420)
    win.transient(root)

    def center_window():
        win.update_idletasks()
        root_x = root.winfo_x()
        root_y = root.winfo_y()
        root_w = root.winfo_width()
        root_h = root.winfo_height()
        x = root_x + (root_w // 2) - (win_w // 2)
        y = root_y + (root_h // 2) - (win_h // 2)
        win.geometry(f"{win_w}x{win_h}+{max(x, 0)}+{max(y, 0)}")

    center_window()
    win.grab_set()

    header_frame = Frame(win, bg=COL_PAGE_BG)
    header_frame.pack(fill=X, pady=(24, 8))
    Label(header_frame, text=info["emoji"], font=(FONT, 42), bg=COL_PAGE_BG).pack()
    Label(header_frame, text=name, font=(FONT, 18, "bold"), bg=COL_PAGE_BG, fg=COL_TEXT).pack(pady=(6, 0))
    Label(header_frame, text=f"Rs. {info['price_per_kg']:.2f} / kg", font=(FONT, 11), bg=COL_PAGE_BG, fg=COL_MUTED).pack()

    ttk.Separator(win, orient=HORIZONTAL).pack(fill=X, padx=20, pady=(10, 8))

    Label(win, text="Choose quantity", font=(FONT, 11, "bold"), bg=COL_PAGE_BG, fg=COL_MUTED).pack(anchor="w", padx=24)

    list_wrap, list_frame = make_scrollable(win, bg=COL_PAGE_BG)
    list_wrap.pack(fill=BOTH, expand=True, padx=20, pady=(8, 12))

    def choose(weight_label):
        add_product(name, weight_label)
        win.destroy()

    for weight_label in WEIGHT_OPTIONS:
        price = price_for_weight(info["price_per_kg"], weight_label)
        row = Frame(list_frame, bg=COL_CARD, highlightbackground=COL_BORDER, highlightthickness=1)
        row.pack(fill=X, pady=5, padx=2)
        Label(row, text=weight_label, font=(FONT, 13, "bold"), bg=COL_CARD, fg=COL_TEXT,
              width=7, anchor="w").pack(side=LEFT, padx=(14, 0), pady=14)
        Label(row, text=f"Rs. {price:.2f}", font=(FONT, 12), bg=COL_CARD, fg=COL_PLUM,
              width=10, anchor="e").pack(side=LEFT, pady=14)
        add_btn = make_pill_button(row, "Add", COL_ACCENT, COL_ACCENT_DK, "white",
                                    lambda w=weight_label: choose(w), width=80, height=38)
        add_btn.pack(side=RIGHT, padx=12, pady=8)

    Button(win, text="Cancel", font=(FONT, 11), relief=FLAT, bg="#F0E9F7", fg=COL_PLUM,
           activebackground="#E4D2F1", command=win.destroy).pack(fill=X, padx=20, pady=(0, 18), ipady=6)


def make_product_card(parent, name, col, row):
    info = products[name]
    W, H = 190, 236
    canvas = Canvas(parent, width=W, height=H, bg=COL_PAGE_BG, highlightthickness=0, cursor="hand2")
    canvas.grid(row=row, column=col, padx=9, pady=9)

    photo = load_image(info["image"])
    if photo is not None:
        images.append(photo)

    sold_by_weight = info.get("sold_by_weight", False)
    price_text = f"Rs. {info['price_per_kg']:.0f} /kg" if sold_by_weight else f"Rs. {info['price']}"
    button_text = "Select Quantity" if sold_by_weight else "+ Add to Order"

    def draw(hover=False):
        canvas.delete("all")
        rounded_rect(canvas, 8, 10, W - 4, H - 2, radius=20, fill=COL_SHADOW, outline="")
        card_fill = COL_CARD_HOV if hover else COL_CARD
        rounded_rect(canvas, 4, 4, W - 8, H - 8, radius=20, fill=card_fill, outline="")
        canvas.create_line(24, 8, W - 28, 8, fill=COL_ACCENT, width=3)

        if photo is not None:
            canvas.create_image(W // 2, 74, image=photo)
        else:
            canvas.create_text(W // 2, 74, text=info["emoji"], font=(FONT, 40))

        canvas.create_text(W // 2, 144, text=name, font=(FONT, 13, "bold"), fill=COL_TEXT)
        canvas.create_text(W // 2, 167, text=price_text, font=(FONT, 11, "bold"), fill=COL_PLUM)

        btn_fill = COL_ACCENT_DK if hover else COL_ACCENT
        rounded_rect(canvas, 34, 190, W - 38, 220, radius=15, fill=btn_fill, outline="")
        canvas.create_text(W // 2, 205, text=button_text, font=(FONT, 9, "bold"), fill="white")

    draw()
    canvas.bind("<Button-1>", lambda _e: on_card_click(name))
    canvas.bind("<Enter>", lambda _e: draw(hover=True))
    canvas.bind("<Leave>", lambda _e: draw(hover=False))


def rebuild_catalog():
    for w in catalog_frame.winfo_children():
        w.destroy()
    filtered = get_filtered_products()
    if not filtered:
        Label(catalog_frame, text="No items match your search.", font=(FONT, 11),
              fg=COL_MUTED, bg=COL_PAGE_BG).grid(row=0, column=0, padx=20, pady=40)
        return
    cols = 4
    for i, name in enumerate(filtered):
        make_product_card(catalog_frame, name, col=i % cols, row=i // cols)


def select_category(cat):
    # Real implementation is defined again below once the sidebar widgets
    # exist; this stub prevents NameError if called before that point.
    pass


# ------------------- Bill / KOT / Hold / New Order -------------------
def generate_bill():
    if not cart:
        messagebox.showwarning("Warning", "Please add at least one item to the order.")
        return

    now = datetime.now()
    total, disc_pct, disc_amt, subtotal, grand = compute_totals()

    lines = [
        SHOP_NAME.upper(),
        "-" * 34,
        f"Date : {now.strftime('%d-%m-%Y')}   Time : {now.strftime('%I:%M %p')}",
        f"Order Type : {order_type_var.get()}",
        "-" * 34,
    ]
    for entry in cart.values():
        display = entry["display"]
        qty = entry["qty"]
        price = entry["unit_price"]
        lines.append(f"{display:20}x{qty:<3} Rs.{price * qty:>8.2f}")
    lines.append("-" * 34)
    lines.append(f"{'Total':20}Rs.{total:>8.2f}")
    lines.append(f"{'Discount (' + format(disc_pct, 'g') + '%)':20}-Rs.{disc_amt:>7.2f}")
    lines.append(f"{'GRAND TOTAL':20}Rs.{grand:>8.2f}")
    lines.append(f"Payment Mode : {payment_var.get()}")
    lines.append("-" * 34)
    lines.append("Thank you, visit again!")

    messagebox.showinfo("Bill", "\n".join(lines))

    if messagebox.askyesno("New Order", "Start a new order for the next customer?"):
        cart.clear()
        discount_var.set("0")
        rebuild_order_rows()


def send_kot():
    if not cart:
        messagebox.showwarning("Warning", "Add items before sending a Kitchen Order Ticket.")
        return
    now = datetime.now()
    lines = [f"KOT  ({now.strftime('%I:%M %p')})", "-" * 24]
    for entry in cart.values():
        lines.append(f"{entry['qty']} x {entry['display']}")
    messagebox.showinfo("Kitchen Order Ticket", "\n".join(lines))


def hold_order():
    if not cart:
        messagebox.showwarning("Warning", "Nothing to hold - the order is empty.")
        return
    held_orders.append({"time": datetime.now(), "cart": {k: dict(v) for k, v in cart.items()}})
    cart.clear()
    discount_var.set("0")
    rebuild_order_rows()
    held_btn.config(text=f"Held Orders ({len(held_orders)})")
    messagebox.showinfo("Order Held", "The order has been parked. You can resume it from 'Held Orders'.")


def show_held_orders():
    if not held_orders:
        messagebox.showinfo("Held Orders", "There are no held orders.")
        return
    win = Toplevel(root)
    win.title("Held Orders")
    win.configure(bg=COL_PAGE_BG)
    win_w, win_h = 300, 260
    win.geometry(f"{win_w}x{win_h}")
    win.update_idletasks()
    x = root.winfo_x() + (root.winfo_width() // 2) - (win_w // 2)
    y = root.winfo_y() + (root.winfo_height() // 2) - (win_h // 2)
    win.geometry(f"{win_w}x{win_h}+{max(x, 0)}+{max(y, 0)}")

    def resume(idx):
        entry = held_orders.pop(idx)
        cart.clear()
        cart.update(entry["cart"])
        rebuild_order_rows()
        held_btn.config(text=f"Held Orders ({len(held_orders)})")
        win.destroy()

    for i, entry in enumerate(held_orders):
        summary = ", ".join(f"{e['display']} x{e['qty']}" for e in entry["cart"].values())
        row = Frame(win, bg=COL_CARD, highlightbackground=COL_BORDER, highlightthickness=1)
        row.pack(fill=X, padx=10, pady=6)
        Label(row, text=f"Held at {entry['time'].strftime('%I:%M %p')}",
              font=(FONT, 9, "bold"), bg=COL_CARD, fg=COL_TEXT).pack(anchor="w", padx=8, pady=(6, 0))
        Label(row, text=summary, font=(FONT, 9), bg=COL_CARD, fg=COL_MUTED, wraplength=260, justify="left").pack(
            anchor="w", padx=8, pady=(0, 4))
        Button(row, text="Resume", bg=COL_ACCENT, fg="white", relief=FLAT,
               command=lambda i=i: resume(i)).pack(anchor="e", padx=8, pady=(0, 6))


def new_order():
    if cart and not messagebox.askyesno("New Order", "Discard the current order and start a new one?"):
        return
    cart.clear()
    discount_var.set("0")
    payment_var.set("Cash")
    set_order_type("Dine In")
    search_var.set("")
    select_category("All Items")
    rebuild_order_rows()


# ------------------- Main Window -------------------
root = Tk()
root.title(SHOP_NAME)
root.geometry("1360x720")
root.minsize(1100, 640)
root.configure(bg=COL_PAGE_BG)

selected_category = StringVar(value="All Items")
search_var = StringVar()
order_type_var = StringVar(value="Dine In")
payment_var = StringVar(value="Cash")
discount_var = StringVar(value="0")

style = ttk.Style(root)
try:
    style.theme_use("clam")
except TclError:
    pass
style.configure("TSeparator", background=COL_BORDER)

# ---- Gradient header ----
header_h = 78
header = Canvas(root, height=header_h, highlightthickness=0)
header.pack(fill=X, side=TOP)

clock_text = {"value": ""}


def draw_header(_event=None):
    header.delete("all")
    w = header.winfo_width()
    vertical_gradient(header, w, header_h, COL_GRAD_TOP, COL_GRAD_BOT)
    header.create_text(26, 26, anchor="w", text=f"🥐  {SHOP_NAME}", font=(FONT, 18, "bold"), fill="white")
    header.create_text(26, 52, anchor="w", text=SHOP_ANNOUNCEMENT, font=(FONT, 9, "italic"), fill="#D8BCE8")
    header.create_text(w - 26, 24, anchor="e", text=clock_text["value"], font=(FONT, 11, "bold"), fill=COL_ACCENT)
    header.create_text(w - 26, 44, anchor="e", text=f"📞 {SHOP_PHONE}", font=(FONT, 9), fill="#D8BCE8")


def tick_clock():
    clock_text["value"] = datetime.now().strftime("%d-%m-%Y   %I:%M:%S %p")
    draw_header()
    root.after(1000, tick_clock)


header.bind("<Configure>", draw_header)
tick_clock()

# ---- Content: sidebar / main / order panel ----
content = Frame(root, bg=COL_PAGE_BG)
content.pack(fill=BOTH, expand=True)

# ---- Sidebar ----
sidebar = Frame(content, bg=COL_SIDEBAR, width=210)
sidebar.pack(side=LEFT, fill=Y)
sidebar.pack_propagate(False)

Label(sidebar, text="MENU", font=(FONT, 11, "bold"), bg=COL_SIDEBAR, fg=COL_ACCENT).pack(anchor="w", padx=20, pady=(22, 12))

category_buttons = {}


def make_category_button(cat):
    h = 46
    canv = Canvas(sidebar, height=h, bg=COL_SIDEBAR, highlightthickness=0, cursor="hand2")
    canv.pack(fill=X, padx=10, pady=3)

    def draw():
        canv.delete("all")
        w = canv.winfo_width() or 190
        active = (selected_category.get() == cat)
        if active:
            rounded_rect(canv, 0, 2, w, h - 2, radius=12, fill=COL_SIDEBAR_ACT, outline="")
        canv.create_text(18, h // 2, anchor="w", text=CATEGORY_ICONS[cat], font=(FONT, 13))
        canv.create_text(48, h // 2, anchor="w", text=cat,
                          font=(FONT, 10, "bold" if active else "normal"),
                          fill=(COL_SIDEBAR if active else COL_SIDEBAR_TXT), tags="label")

    canv.bind("<Configure>", lambda _e: draw())
    canv.bind("<Button-1>", lambda _e: select_category(cat))
    category_buttons[cat] = (canv, None)
    canv._redraw = draw


for cat in CATEGORIES:
    make_category_button(cat)


def select_category(cat):
    selected_category.set(cat)
    for c, (canv, _) in category_buttons.items():
        canv._redraw()
    rebuild_catalog()


# ---- Main area ----
main_area = Frame(content, bg=COL_PAGE_BG)
main_area.pack(side=LEFT, fill=BOTH, expand=True)

# search + order type row
top_row = Frame(main_area, bg=COL_PAGE_BG)
top_row.pack(fill=X, padx=18, pady=(16, 8))

search_wrap = Frame(top_row, bg=COL_CARD, highlightbackground=COL_BORDER, highlightthickness=1)
search_wrap.pack(side=LEFT, fill=X, expand=True, ipady=4)
Label(search_wrap, text="🔍", bg=COL_CARD, fg=COL_MUTED).pack(side=LEFT, padx=(10, 4))
search_entry = Entry(search_wrap, textvariable=search_var, font=(FONT, 10), relief=FLAT, bg=COL_CARD)
search_entry.pack(side=LEFT, fill=X, expand=True, ipady=6, padx=(0, 10))
search_var.trace_add("write", lambda *_a: rebuild_catalog())

order_type_buttons = {}
order_type_row = Frame(top_row, bg=COL_PAGE_BG)
order_type_row.pack(side=LEFT, padx=(14, 0))
for mode in ["Dine In", "Pickup", "Delivery"]:
    b = make_pill_button(order_type_row,
                          mode,
                          COL_ACCENT if mode == order_type_var.get() else "#F0E9F7",
                          COL_ACCENT_DK if mode == order_type_var.get() else "#E4D2F1",
                          "white" if mode == order_type_var.get() else COL_PLUM,
                          lambda m=mode: set_order_type(m),
                          width=92, height=38)
    b.pack(side=LEFT, padx=4)
    order_type_buttons[mode] = b


def set_order_type(mode):
    order_type_var.set(mode)
    for m, canv in order_type_buttons.items():
        active = (m == mode)
        canv._fill = COL_ACCENT if active else "#F0E9F7"
        canv._fill_hover = COL_ACCENT_DK if active else "#E4D2F1"
        # redraw text color too by rebuilding
        canv.delete("all")
        w = int(canv["width"])
        h = int(canv["height"])
        rounded_rect(canv, 2, 2, w - 2, h - 2, radius=h // 2, fill=canv._fill, outline="")
        canv.create_text(w // 2, h // 2, text=m, fill=("white" if active else COL_PLUM), font=(FONT, 10, "bold"))

# quick-action icon row (search reset + clear order)
tool_row = Frame(main_area, bg=COL_PAGE_BG)
tool_row.pack(fill=X, padx=18, pady=(0, 12))

Label(tool_row, text="Browse the menu and tap an item to add it to the order",
      font=(FONT, 9, "italic"), fg=COL_MUTED, bg=COL_PAGE_BG).pack(side=LEFT)

icon_bar = Frame(tool_row, bg=COL_PAGE_BG)
icon_bar.pack(side=RIGHT)


def icon_button(parent, symbol, color, command=None):
    lbl = Label(parent, text=symbol, font=(FONT, 11, "bold"), fg=color, bg=COL_CARD,
                highlightbackground=COL_BORDER, highlightthickness=1, width=3, height=1, cursor="hand2")
    lbl.pack(side=LEFT, padx=4)
    if command:
        lbl.bind("<Button-1>", lambda _e: command())
    return lbl


icon_button(icon_bar, "🗑", COL_DANGER, lambda: clear_bill(confirm=True))
icon_button(icon_bar, "🔄", COL_BLUE, lambda: (search_var.set(""), select_category("All Items")))

# catalog grid (scrollable - the Sweets category alone has 10 items)
catalog_scroll_wrap, catalog_frame = make_scrollable(main_area, bg=COL_PAGE_BG)
catalog_scroll_wrap.pack(fill=BOTH, expand=True, padx=10)

# ---- Order panel (right, receipt-style with shadow) ----
order_wrap = Frame(content, bg=COL_PAGE_BG)
order_wrap.pack(side=RIGHT, fill=Y)

order_canvas = Canvas(order_wrap, width=380, highlightthickness=0, bg=COL_PAGE_BG)
order_canvas.pack(fill=BOTH, expand=True, padx=(0, 14), pady=14)


def draw_order_bg(_event=None):
    order_canvas.delete("bg")
    w = order_canvas.winfo_width()
    h = order_canvas.winfo_height()
    rounded_rect(order_canvas, 6, 6, w - 2, h - 2, radius=22, fill=COL_SHADOW, outline="", tags="bg")
    rounded_rect(order_canvas, 2, 2, w - 6, h - 6, radius=22, fill=COL_CARD, outline="", tags="bg")
    order_canvas.tag_lower("bg")


order_canvas.bind("<Configure>", draw_order_bg)

order_panel = Frame(order_canvas, bg=COL_CARD)
order_canvas.create_window(18, 16, anchor="nw", window=order_panel, width=336)

order_header = Frame(order_panel, bg=COL_CARD)
order_header.pack(fill=X, pady=(4, 8))
Label(order_header, text="🧾 Current Order", font=(FONT, 14, "bold"), fg=COL_TEXT, bg=COL_CARD).pack(side=LEFT)
item_count_label = Label(order_header, text="0 items", font=(FONT, 9), fg=COL_MUTED, bg=COL_CARD)
item_count_label.pack(side=RIGHT)

col_header = Frame(order_panel, bg=COL_CARD)
col_header.pack(fill=X, pady=(0, 4))
Label(col_header, text="Item", font=(FONT, 9, "bold"), fg=COL_MUTED, bg=COL_CARD, width=13, anchor="w").pack(side=LEFT)
Label(col_header, text="Qty", font=(FONT, 9, "bold"), fg=COL_MUTED, bg=COL_CARD, width=6, anchor="w").pack(side=LEFT)
Label(col_header, text="Price", font=(FONT, 9, "bold"), fg=COL_MUTED, bg=COL_CARD, width=8, anchor="e").pack(side=LEFT)
Label(col_header, text="Total", font=(FONT, 9, "bold"), fg=COL_MUTED, bg=COL_CARD, width=9, anchor="e").pack(side=LEFT)
ttk.Separator(order_panel, orient=HORIZONTAL).pack(fill=X)

order_rows_wrap, order_rows_frame = make_scrollable(order_panel, bg=COL_CARD)
order_rows_wrap.pack(fill=BOTH, expand=True, pady=6)

ttk.Separator(order_panel, orient=HORIZONTAL).pack(fill=X, pady=(4, 8))
totals_frame = Frame(order_panel, bg=COL_CARD)
totals_frame.pack(fill=X)

row1 = Frame(totals_frame, bg=COL_CARD)
row1.pack(fill=X, pady=2)
Label(row1, text="Total", font=(FONT, 10, "bold"), bg=COL_CARD, fg=COL_TEXT).pack(side=LEFT)
total_label = Label(row1, text="Rs.0.00", font=(FONT, 10, "bold"), bg=COL_CARD, fg=COL_TEXT)
total_label.pack(side=RIGHT)

row2 = Frame(totals_frame, bg=COL_CARD)
row2.pack(fill=X, pady=2)
discount_label = Label(row2, text="Discount (0%)", font=(FONT, 9), bg=COL_CARD, fg=COL_BLUE)
discount_label.pack(side=LEFT)
discount_entry = Entry(row2, textvariable=discount_var, width=4, font=(FONT, 9), justify="center")
discount_entry.pack(side=LEFT, padx=6)
discount_var.trace_add("write", on_discount_change)
discount_amt_label = Label(row2, text="- Rs.0.00", font=(FONT, 9), bg=COL_CARD, fg=COL_DANGER)
discount_amt_label.pack(side=RIGHT)

row3 = Frame(totals_frame, bg=COL_CARD)
row3.pack(fill=X, pady=2)
Label(row3, text="Subtotal After Discount", font=(FONT, 9, "bold"), bg=COL_CARD, fg=COL_TEXT).pack(side=LEFT)
subtotal_label = Label(row3, text="Rs.0.00", font=(FONT, 9, "bold"), bg=COL_CARD, fg=COL_TEXT)
subtotal_label.pack(side=RIGHT)

grand_canvas = Canvas(totals_frame, height=48, bg=COL_CARD, highlightthickness=0)
grand_canvas.pack(fill=X, pady=(8, 10))


def draw_grand_bar(_e=None):
    grand_canvas.delete("bg2")
    w = grand_canvas.winfo_width()
    rounded_rect(grand_canvas, 0, 0, w, 44, radius=14, fill=COL_GRAD_BOT, outline="", tags="bg2")
    grand_canvas.tag_lower("bg2")


grand_canvas.bind("<Configure>", draw_grand_bar)
grand_label = Label(grand_canvas, text="Grand Total: Rs.0.00", font=(FONT, 13, "bold"), bg=COL_GRAD_BOT, fg=COL_ACCENT)
grand_label.place(relx=0.5, rely=0.5, anchor="center")

# payment method bar
payment_wrap = Frame(order_panel, bg=COL_CARD)
payment_wrap.pack(fill=X, pady=(0, 10))
Label(payment_wrap, text="Payment Mode", font=(FONT, 9, "bold"), fg=COL_MUTED, bg=COL_CARD).pack(anchor="w")
payment_row = Frame(payment_wrap, bg=COL_CARD)
payment_row.pack(fill=X, pady=(4, 0))
for mode in ["Cash", "Card", "UPI", "Split"]:
    Radiobutton(
        payment_row, text=mode, variable=payment_var, value=mode,
        bg=COL_CARD, fg=COL_TEXT, selectcolor="#F0E9F7",
        activebackground=COL_CARD, font=(FONT, 9, "bold"),
        highlightthickness=0, bd=0
    ).pack(side=LEFT, padx=(0, 10))

# action buttons
actions_row = Frame(order_panel, bg=COL_CARD)
actions_row.pack(fill=X, pady=(4, 10))

new_order_btn = make_pill_button(actions_row, "New Order", COL_PLUM, "#5F2E77", "white", new_order, width=78, height=38)
new_order_btn.grid(row=0, column=0, padx=3, pady=3)

kot_btn = make_pill_button(actions_row, "KOT", COL_ACCENT, COL_ACCENT_DK, "white", send_kot, width=72, height=38, state=DISABLED)
kot_btn.grid(row=0, column=1, padx=3, pady=3)

hold_btn = make_pill_button(actions_row, "Hold", COL_BLUE, "#2A57AD", "white", hold_order, width=72, height=38, state=DISABLED)
hold_btn.grid(row=0, column=2, padx=3, pady=3)

bill_wrap = Frame(order_panel, bg=COL_CARD)
bill_wrap.pack(fill=X, pady=(0, 8))
bill_btn = make_pill_button(bill_wrap, "Generate Bill", COL_SUCCESS, COL_SUCCESS_DK, "white", generate_bill, width=336, height=46, state=DISABLED)
bill_btn.pack()

held_btn = Button(order_panel, text="Held Orders (0)", font=(FONT, 9), relief=FLAT,
                   bg="#F0E9F7", fg=COL_PLUM, activebackground="#E4D2F1", command=show_held_orders)
held_btn.pack(fill=X, pady=(0, 6))

# ------------------- Initial state -------------------
select_category("All Items")
rebuild_order_rows()

root.mainloop()