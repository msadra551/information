import tkinter
from tkinter import messagebox

class Program(tkinter.Tk):
    
    def __init__(self):
        super().__init__()
        self.title("Information")
        w, h = 430, 755
        x = (self.winfo_screenwidth() - w) // 2
        y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")
        self.font = ("Arial", 16)

        self.create()  
        self.locate()
        self.bind_events()  
    
    def create(self):
        # Labels
        self.la_f_name = tkinter.Label(self, padx=5, pady=5, font=self.font, text="First Name:")
        self.la_l_name = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Last Name:")
        self.la_year_b = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Year of birth:")
        self.la_age = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Age:")
        self.la_weig = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Weight(kg):")
        self.la_heig = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Height(m):")
        self.la_bmi = tkinter.Label(self, padx=5, pady=5, font=self.font, text="BMI:")
        self.la_g_salary = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Gross Salary:")
        self.la_tax = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Tax:")
        self.la_insurance = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Insurance:")
        self.la_n_salary = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Net Salary:")
        self.la_ph_number = tkinter.Label(self, padx=5, pady=5, font=self.font, text="Phone Number:")

        # Entry fields
        self.en_f_name = tkinter.Entry(self, font=self.font)
        self.en_l_name = tkinter.Entry(self, font=self.font)
        self.en_year_b = tkinter.Entry(self, font=self.font)
        self.en_age = tkinter.Entry(self, font=self.font, state="disabled", disabledbackground="#aaa", disabledforeground="#fff")
        self.en_weig = tkinter.Entry(self, font=self.font)
        self.en_heig = tkinter.Entry(self, font=self.font)
        self.en_bmi = tkinter.Entry(self, font=self.font, state="disabled", disabledbackground="#aaa", disabledforeground="#fff")
        self.en_g_salary = tkinter.Entry(self, font=self.font)
        self.en_tax = tkinter.Entry(self, font=self.font)
        self.en_insurance = tkinter.Entry(self, font=self.font)
        self.en_n_salary = tkinter.Entry(self, font=self.font, state="disabled", disabledbackground="#aaa", disabledforeground="#fff")
        self.en_ph_number = tkinter.Entry(self, font=self.font)
    
        # Buttons
        self.btn_save = tkinter.Button(self, padx=5, pady=5, font=self.font, text="Save", state="disabled", bg="#aaa", disabledforeground="#fff", command=self.save_data)
        self.btn_close = tkinter.Button(self, padx=5, pady=5, font=self.font, text="Close", bg="#F00", fg="#FFF", command=self.close_app)
        self.btn_clear = tkinter.Button(self, padx=5, pady=5, font=self.font, text="Clear", bg="#00F", fg="#FFF", command=self.clear_all)
        self.btn_calc = tkinter.Button(self, padx=5, pady=5, font=self.font, text="Calculation", bg="#000", fg="#FFF", command=self.calculate_all)
        self.btn_edit = tkinter.Button(self, padx=5, pady=5, font=self.font, text="Edit", state="disabled", bg="#aaa", disabledforeground="#fff", command=self.enable_edit)

    def locate(self):
        # Labels placement
        self.la_f_name.grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.la_l_name.grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.la_year_b.grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.la_age.grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.la_weig.grid(row=4, column=0, padx=5, pady=5, sticky="w")
        self.la_heig.grid(row=5, column=0, padx=5, pady=5, sticky="w")
        self.la_bmi.grid(row=6, column=0, padx=5, pady=5, sticky="w")
        self.la_g_salary.grid(row=7, column=0, padx=5, pady=5, sticky="w")
        self.la_tax.grid(row=8, column=0, padx=5, pady=5, sticky="w")
        self.la_insurance.grid(row=9, column=0, padx=5, pady=5, sticky="w")
        self.la_n_salary.grid(row=10, column=0, padx=5, pady=5, sticky="w")
        self.la_ph_number.grid(row=11, column=0, padx=5, pady=5, sticky="w")

        # Entry fields placement
        self.en_f_name.grid(row=0, column=1, padx=5, pady=5)
        self.en_l_name.grid(row=1, column=1, padx=5, pady=5)
        self.en_year_b.grid(row=2, column=1, padx=5, pady=5)
        self.en_age.grid(row=3, column=1, padx=5, pady=5)
        self.en_weig.grid(row=4, column=1, padx=5, pady=5)
        self.en_heig.grid(row=5, column=1, padx=5, pady=5)
        self.en_bmi.grid(row=6, column=1, padx=5, pady=5)
        self.en_g_salary.grid(row=7, column=1, padx=5, pady=5)
        self.en_tax.grid(row=8, column=1, padx=5, pady=5)
        self.en_insurance.grid(row=9, column=1, padx=5, pady=5)
        self.en_n_salary.grid(row=10, column=1, padx=5, pady=5)
        self.en_ph_number.grid(row=11, column=1, padx=5, pady=5)
        
        # Buttons placement
        self.btn_save.grid(row=12, column=0, padx=5, pady=5, sticky="news")
        self.btn_close.grid(row=12, column=1, padx=5, pady=5, sticky="news")
        self.btn_clear.grid(row=13, column=0, padx=5, pady=5, sticky="news")
        self.btn_calc.grid(row=13, column=1, padx=5, pady=5, sticky="news")
        self.btn_edit.grid(row=14, column=0, padx=5, pady=5, columnspan=2, sticky="news")

    def bind_events(self):
        self.en_f_name.focus_set()

    def valid_name(self):
        f_name = self.en_f_name.get().strip()
        l_name = self.en_l_name.get().strip()
        
        if f_name == "":
            messagebox.showerror("Error", "First name shouldn't be empty")
            self.en_f_name.focus_set()
            return False
        elif not f_name.isalpha():
            messagebox.showerror("Error", "First name should contain only letters A-Z, a-z")
            self.en_f_name.focus_set()
            return False
        
        if l_name == "":
            messagebox.showerror("Error", "Last name shouldn't be empty")
            self.en_l_name.focus_set()
            return False
        elif not l_name.isalpha():
            messagebox.showerror("Error", "Last name should contain only letters A-Z, a-z")
            self.en_l_name.focus_set()
            return False
        
        self.f_name = f_name
        self.l_name = l_name
        return True

    def valid_year_b(self):
        year_str = self.en_year_b.get().strip()

        if year_str == "":
            messagebox.showerror("Error", "Year of Birth shouldn't be empty")
            self.en_year_b.focus_set()
            return False
        elif not year_str.isnumeric():
            messagebox.showerror("Error", "Year of Birth should contain only numbers 0-9")
            self.en_year_b.focus_set()
            return False
        
        self.year_b = int(year_str)
        if not (1300 <= self.year_b <= 1404 or 1900 <= self.year_b <= 2025):
            messagebox.showerror("Error", "Year of birth should be between 1300-1404 or 1900-2025")
            self.en_year_b.focus_set()
            return False

        return True
    
    def valid_weight(self):
        weight_str = self.en_weig.get().strip()

        if weight_str == "":
            messagebox.showerror("Error", "Weight shouldn't be empty")
            self.en_weig.focus_set()
            return False
        
        try:
            self.weight = float(weight_str)
            if self.weight <= 0:
                messagebox.showerror("Error", "Weight should be greater than 0")
                self.en_weig.focus_set()
                return False
        except ValueError:
            messagebox.showerror("Error", "Weight should be a valid number")
            self.en_weig.focus_set()
            return False
        
        return True
    
    def valid_height(self):
        height_str = self.en_heig.get().strip()

        if height_str == "":
            messagebox.showerror("Error", "Height shouldn't be empty")
            self.en_heig.focus_set()
            return False
        
        try:
            self.height = float(height_str)
            if not (0.4 <= self.height <= 2.72):
                messagebox.showerror("Error", "Height should be between 0.4 and 2.72 meters")
                self.en_heig.focus_set()
                return False
        except ValueError:
            messagebox.showerror("Error", "Height should be a decimal number")
            self.en_heig.focus_set()
            return False
        
        return True

    def valid_salary(self):
        salary_str = self.en_g_salary.get().strip()

        if salary_str == "":
            messagebox.showerror("Error", "Gross salary shouldn't be empty")
            self.en_g_salary.focus_set()
            return False

        try:
            self.salary = int(salary_str)
            if self.salary <= 0:
                messagebox.showerror("Error", "Gross salary should be greater than 0")
                self.en_g_salary.focus_set()
                return False
        except ValueError:
            messagebox.showerror("Error", "Gross salary should be a valid number")
            self.en_g_salary.focus_set()
            return False
        
        return True

    def valid_tax_insurance(self):
        tax_str = self.en_tax.get().strip()
        insurance_str = self.en_insurance.get().strip()

        if tax_str == "":
            messagebox.showerror("Error", "Tax shouldn't be empty")
            self.en_tax.focus_set()
            return False
        
        if insurance_str == "":
            messagebox.showerror("Error", "Insurance shouldn't be empty")
            self.en_insurance.focus_set()
            return False
        
        try:
            self.tax = int(tax_str)
        except ValueError:
            messagebox.showerror("Error", "Tax should be an integer")
            self.en_tax.focus_set()
            return False
        
        try:
            self.insurance = int(insurance_str)
        except ValueError:
            messagebox.showerror("Error", "Insurance should be an integer")
            self.en_insurance.focus_set()
            return False

        if not (1 <= self.tax <= 99):
            messagebox.showerror("Error", "Tax should be between 1 and 99 percent")
            self.en_tax.focus_set()
            return False
        
        if not (1 <= self.insurance <= 99):
            messagebox.showerror("Error", "Insurance should be between 1 and 99 percent")
            self.en_insurance.focus_set()
            return False
        
        if (self.tax + self.insurance) >= 100:
            messagebox.showerror("Error", "Sum of tax and insurance shouldn't be 100 or more")
            return False
        
        return True

    def valid_phone(self):
        phone_str = self.en_ph_number.get().strip()

        if phone_str == "":
            messagebox.showerror("Error", "Phone number shouldn't be empty")
            self.en_ph_number.focus_set()
            return False
        
        if not phone_str.isnumeric():
            messagebox.showerror("Error", "Phone number should contain only numbers")
            self.en_ph_number.focus_set()
            return False

        if not phone_str.startswith("0"):
            messagebox.showerror("Error", "Phone number should start with 0")
            self.en_ph_number.focus_set()
            return False
        
        if len(phone_str) != 11:
            messagebox.showerror("Error", "Phone number should be exactly 11 digits")
            self.en_ph_number.focus_set()
            return False
        
        self.phone = phone_str
        return True

    def calc_age(self):
        self.en_age.config(state="normal")
        self.en_age.delete(0, tkinter.END)

        if 1300 <= self.year_b <= 1404:
            self.age = 1404 - self.year_b
        else:
            self.age = 2025 - self.year_b

        self.en_age.insert(0, str(self.age))
        self.en_age.config(state="disabled")

    def calc_bmi(self):
        self.bmi = round(self.weight / (self.height ** 2), 2)

        self.en_bmi.config(state="normal")
        self.en_bmi.delete(0, tkinter.END)
        self.en_bmi.insert(0, str(self.bmi))
        self.en_bmi.config(state="disabled")
        
    def calc_net_salary(self):
        tax_amount = (self.salary * self.tax) / 100
        insurance_amount = (self.salary * self.insurance) / 100
        self.net_salary = round(self.salary - tax_amount - insurance_amount, 2)

        self.en_n_salary.config(state="normal")
        self.en_n_salary.delete(0, tkinter.END)
        self.en_n_salary.insert(0, str(self.net_salary))
        self.en_n_salary.config(state="disabled")

    def calculate_all(self):
        if not self.valid_name():
            return
        if not self.valid_year_b():
            return
        if not self.valid_weight():
            return
        if not self.valid_height():
            return
        if not self.valid_salary():
            return
        if not self.valid_tax_insurance():
            return
        if not self.valid_phone():
            return
        
        self.calc_age()
        self.calc_bmi()
        self.calc_net_salary()

        self.disable_all()
        self.btn_save.config(state="normal", bg="#0F0")
        self.btn_edit.config(state="normal", bg="#FF0")
        self.btn_calc.config(state="disabled", bg="#AAA")

    def disable_all(self):
        self.entry = [self.en_f_name, self.en_l_name, self.en_year_b, self.en_weig, 
                     self.en_heig, self.en_g_salary, self.en_tax, self.en_insurance, 
                     self.en_ph_number]

        for entry in self.entry:
            entry.config(state="disabled", disabledbackground="#AAA", disabledforeground="#FFF")
    
    def enable_all(self):
        for entry in self.entry:
            entry.config(state="normal")

    def save_data(self):
        try:
            with open("information.txt", "a", encoding="utf-8") as file:
                file.write(f"""Information
-------------------
First Name: {self.f_name}
Last Name: {self.l_name}
Year of birth: {self.year_b}
Age: {self.age}
Weight: {self.weight} kg
Height: {self.height} m
BMI: {self.bmi}
Gross salary: {self.salary}
Tax: {self.tax}%
Insurance: {self.insurance}%
Net salary: {self.net_salary}
Phone number: {self.phone}
-------------------

""")
            messagebox.showinfo("Success", "Data saved successfully!")
            self.clear_all()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save data: {str(e)}")

    def clear_all(self):
        all_entries = [self.en_f_name, self.en_l_name, self.en_year_b, self.en_age,
                      self.en_weig, self.en_heig, self.en_bmi, self.en_g_salary,
                      self.en_tax, self.en_insurance, self.en_n_salary, self.en_ph_number]
        
        for entry in all_entries:
            entry.config(state="normal")
            entry.delete(0, tkinter.END)
        
        self.en_age.config(state="disabled", disabledbackground="#AAA", disabledforeground="#FFF")
        self.en_bmi.config(state="disabled", disabledbackground="#AAA", disabledforeground="#FFF")
        self.en_n_salary.config(state="disabled", disabledbackground="#AAA", disabledforeground="#FFF")
        
        self.btn_save.config(state="disabled", bg="#AAA")
        self.btn_edit.config(state="disabled", bg="#AAA")
        self.btn_calc.config(state="normal", bg="#000")

        self.bind_events()

    def enable_edit(self):
        self.enable_all()
        self.btn_save.config(state="disabled", bg="#AAA")
        self.btn_edit.config(state="disabled", bg="#AAA")
        self.btn_calc.config(state="normal", bg="#000")

    def close_app(self):
        if messagebox.askquestion("Exit", "Are you sure you want to exit?") == "yes":
            self.destroy()

    def show(self):
        self.mainloop()
test = Program()
test.show()