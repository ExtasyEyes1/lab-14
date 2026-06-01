import tkinter as tk
from tkinter import messagebox
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name):
        super().__init__(restaurant_name, "Кафе-мороженое")
        self.flavors = ["Ванильное", "Шоколадное", "Клубничное"]
        self.ice_types = ["На палочке", "Мягкое"]
    def add_flavor(self, flavor):
        if flavor and flavor not in self.flavors:
            self.flavors.append(flavor)
            return True
        return False
    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            return True
        return False
    def has_flavor(self, flavor):
        return flavor in self.flavors
    def add_type(self, t):
        if t and t not in self.ice_types:
            self.ice_types.append(t)
            return True
        return False
    def remove_type(self, t):
        if t in self.ice_types:
            self.ice_types.remove(t)
            return True
        return False
stand = IceCreamStand("Мороженое Радуга")
def refresh_flavors():
    flavor_lb.delete(0, tk.END)
    for f in stand.flavors:
        flavor_lb.insert(tk.END, f)
def refresh_types():
    type_lb.delete(0, tk.END)
    for t in stand.ice_types:
        type_lb.insert(tk.END, t)
def add_flavor():
    val = flavor_entry.get().strip()
    if stand.add_flavor(val):
        refresh_flavors()
        flavor_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Ошибка", "Пустое или уже существующее название")
def remove_flavor():
    sel = flavor_lb.curselection()
    if sel:
        stand.remove_flavor(flavor_lb.get(sel[0]))
        refresh_flavors()
def check_flavor():
    val = flavor_entry.get().strip()
    if val:
        res = "есть" if stand.has_flavor(val) else "нет"
        messagebox.showinfo("Проверка", f"'{val}' — {res}")
def add_type():
    val = type_entry.get().strip()
    if stand.add_type(val):
        refresh_types()
        type_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Ошибка", "Пустое или уже существующее название")
def remove_type():
    sel = type_lb.curselection()
    if sel:
        stand.remove_type(type_lb.get(sel[0]))
        refresh_types()
def show_types():
    messagebox.showinfo("Список типов", "\n".join(stand.ice_types))
def update_info():
    stand.restaurant_name = name_entry.get().strip()
    stand.cuisine_type = cuisine_entry.get().strip()
    messagebox.showinfo("Готово", "Информация обновлена")
root = tk.Tk()
root.title("Управление кафе-мороженым")
root.resizable(False, False)
FONT = ("Arial", 10)
main = tk.Frame(root)
main.pack(padx=10, pady=10)
left = tk.LabelFrame(main, text="Сорта мороженого (вкусы)", font=FONT, padx=6, pady=6)
left.grid(row=0, column=0, sticky="ns", padx=(0, 6))
flavor_lb = tk.Listbox(left, width=20, height=12, font=FONT)
flavor_lb.pack()
flavor_entry = tk.Entry(left, width=20, font=FONT)
flavor_entry.pack(pady=(4, 2))
btn_f = tk.Frame(left)
btn_f.pack()
tk.Button(btn_f, text="Добавить",  command=add_flavor, font=FONT).pack(side=tk.LEFT, padx=2)
tk.Button(btn_f, text="Удалить",   command=remove_flavor, font=FONT).pack(side=tk.LEFT, padx=2)
tk.Button(btn_f, text="Проверить", command=check_flavor, font=FONT).pack(side=tk.LEFT, padx=2)
mid = tk.Frame(main, padx=6)
mid.grid(row=0, column=1, sticky="n")
tk.Label(mid, text="Название:", font=FONT).pack(anchor="w")
name_entry = tk.Entry(mid, width=20, font=FONT)
name_entry.insert(0, stand.restaurant_name)
name_entry.pack(pady=(0, 6))
tk.Label(mid, text="Кухня:", font=FONT).pack(anchor="w")
cuisine_entry = tk.Entry(mid, width=20, font=FONT)
cuisine_entry.insert(0, stand.cuisine_type)
cuisine_entry.pack(pady=(0, 10))
tk.Button(mid, text="Обновить информацию", command=update_info, font=FONT).pack(fill=tk.X)
tk.Button(mid, text="Готово", command=root.destroy, font=FONT).pack(fill=tk.X, pady=(4, 0))
right = tk.LabelFrame(main, text="Типы мороженого", font=FONT, padx=6, pady=6)
right.grid(row=0, column=2, sticky="ns", padx=(6, 0))
type_lb = tk.Listbox(right, width=20, height=12, font=FONT)
type_lb.pack()
type_entry = tk.Entry(right, width=20, font=FONT)
type_entry.pack(pady=(4, 2))
btn_t = tk.Frame(right)
btn_t.pack()
tk.Button(btn_t, text="Добавить тип", command=add_type,   font=FONT).pack(side=tk.LEFT, padx=2)
tk.Button(btn_t, text="Удалить тип",  command=remove_type, font=FONT).pack(side=tk.LEFT, padx=2)
tk.Button(btn_t, text="Список типов", command=show_types,  font=FONT).pack(side=tk.LEFT, padx=2)
refresh_flavors()
refresh_types()
root.mainloop()