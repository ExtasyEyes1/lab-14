import tkinter as tk
from tkinter import messagebox
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        return f"Название: {self.restaurant_name}\nКухня: {self.cuisine_type}"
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
    def add_type(self, ice_type):
        if ice_type and ice_type not in self.ice_types:
            self.ice_types.append(ice_type)
            return True
        return False
    def remove_type(self, ice_type):
        if ice_type in self.ice_types:
            self.ice_types.remove(ice_type)
            return True
        return False
stand = IceCreamStand("Мороженое Радуга")
def refresh_flavors():
    flavor_listbox.delete(0, tk.END)
    for f in stand.flavors:
        flavor_listbox.insert(tk.END, f)
def refresh_types():
    type_listbox.delete(0, tk.END)
    for t in stand.ice_types:
        type_listbox.insert(tk.END, t)
def add_flavor():
    val = flavor_entry.get().strip()
    if stand.add_flavor(val):
        refresh_flavors()
        flavor_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Ошибка", "Пустое или уже существующее название")
def remove_flavor():
    sel = flavor_listbox.curselection()
    if sel:
        stand.remove_flavor(flavor_listbox.get(sel[0]))
        refresh_flavors()
def check_flavor():
    val = flavor_entry.get().strip()
    if val:
        result = "есть " if stand.has_flavor(val) else "нет"
        messagebox.showinfo("Проверка", f"'{val}' — {result}")
def add_type():
    val = type_entry.get().strip()
    if stand.add_type(val):
        refresh_types()
        type_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Ошибка", "Пустое или уже существующее название")
def remove_type():
    sel = type_listbox.curselection()
    if sel:
        stand.remove_type(type_listbox.get(sel[0]))
        refresh_types()
def show_info():
    info_label.config(text=stand.describe_restaurant())
root = tk.Tk()
root.title("Управление кафе-мороженым")
root.geometry("600x400")
lf_flavors = tk.LabelFrame(root, text="Сорта мороженого (вкусы)", padx=5, pady=5)
lf_flavors.place(x=10, y=10, width=270, height=320)
flavor_listbox = tk.Listbox(lf_flavors, height=10)
flavor_listbox.pack(fill=tk.BOTH, expand=True)
flavor_entry = tk.Entry(lf_flavors)
flavor_entry.pack(fill=tk.X, pady=(4, 0))
btn_frame_l = tk.Frame(lf_flavors)
btn_frame_l.pack(fill=tk.X, pady=4)
tk.Button(btn_frame_l, text="Добавить",  command=add_flavor).pack(side=tk.LEFT, expand=True)
tk.Button(btn_frame_l, text="Удалить",   command=remove_flavor).pack(side=tk.LEFT, expand=True)
tk.Button(btn_frame_l, text="Проверить", command=check_flavor).pack(side=tk.LEFT, expand=True)
lf_types = tk.LabelFrame(root, text="Типы мороженого", padx=5, pady=5)
lf_types.place(x=310, y=10, width=270, height=320)
type_listbox = tk.Listbox(lf_types, height=10)
type_listbox.pack(fill=tk.BOTH, expand=True)
type_entry = tk.Entry(lf_types)
type_entry.pack(fill=tk.X, pady=(4, 0))
btn_frame_r = tk.Frame(lf_types)
btn_frame_r.pack(fill=tk.X, pady=4)
tk.Button(btn_frame_r, text="Добавить тип", command=add_type).pack(side=tk.LEFT, expand=True)
tk.Button(btn_frame_r, text="Удалить тип",  command=remove_type).pack(side=tk.LEFT, expand=True)
info_label = tk.Label(root, text="", justify=tk.LEFT, anchor="w",relief=tk.SUNKEN, padx=4)
info_label.place(x=10, y=340, width=480, height=45)
tk.Button(root, text="Обновить инфо", command=show_info).place(x=500, y=350, width=88, height=28)
refresh_flavors()
refresh_types()
show_info()
root.mainloop()