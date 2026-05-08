from tkinter import *
from tkinter import ttk
from tkinter.ttk import Combobox
import time
from tkcalendar import DateEntry
import pymysql
from tkinter import messagebox
import os


def connect_database():
    try:
        connection = pymysql.connect(host='localhost', user='root', password='Root@123')
        cursor = connection.cursor()
    except:
        messagebox.showerror('Error', 'Database connectivity issue try again')
        return None, None

    return cursor, connection


def create_database_table():
    cursor, connection = connect_database()
    cursor.execute('CREATE DATABASE IF NOT EXISTS inventory_system')
    cursor.execute('USE inventory_system')
    cursor.execute(
        'CREATE TABLE IF NOT EXISTS employee_data(empid INT PRIMARY KEY, name VARCHAR(100),''email VARCHAR(100),gender VARCHAR(30),dob VARCHAR(30),contact VARCHAR(30),employment_type VARCHAR(50),education VARCHAR(50),work_shift VARCHAR(50),address VARCHAR(100),doj VARCHAR(30),salary VARCHAR(50),usertype VARCHAR(50),''password VARCHAR(50))')


def employee_treeview_data():
    cursor, connection = connect_database()
    if not cursor or not connection:
        return

    cursor.execute('use inventory_system')

    try:
        cursor.execute("""
        SELECT empid,name,email,gender,dob,contact,
        employment_type,education,work_shift,address,
        doj,salary,usertype,password
        FROM employee_data
        """)

        employee_records = cursor.fetchall()

        employee_treeview.delete(*employee_treeview.get_children())

        for records in employee_records:
            employee_treeview.insert('', END, values=records)

    except Exception as e:
        messagebox.showerror('Error', f'Error due to {e}')

    finally:
        cursor.close()
        connection.close()


def employee_select_data(event, empid_entry, name_entry, email_entry,
                gender_combobox, dob_date_entry,
                contact_entry,
                employment_type_combobox,
                education_combobox,
                work_shift_combobox, address_text,
                doj_date_entry, salary_entry,
                usertype_combobox,
                password_entry):
    index = employee_treeview.selection()
    content = employee_treeview.item(index)
    row = content['values']
    clear_fields(empid_entry, name_entry, email_entry,
                 gender_combobox, dob_date_entry,
                 contact_entry,
                 employment_type_combobox,
                 education_combobox,
                 work_shift_combobox, address_text,
                 doj_date_entry, salary_entry,
                 usertype_combobox,
                 password_entry, False)

    empid_entry.insert(0, row[0])
    name_entry.insert(0, row[1])
    email_entry.insert(0, row[2])
    gender_combobox.set(row[3])
    dob_date_entry.set_date(row[4])
    contact_entry.insert(0, row[5])
    employment_type_combobox.set(row[6])
    education_combobox.set(row[7])
    work_shift_combobox.set(row[8])
    address_text.insert(1.0, row[9])
    doj_date_entry.set_date(row[10])
    salary_entry.insert(0, row[11])
    usertype_combobox.set(row[12])
    password_entry.insert(0, row[13])


def add_employee(empid, name, email, gender, dob, contact, employment_type, education, work_shift, address, doj, salary,
                 user_type, password):
    if (
            empid == '' or name == '' or email == '' or gender == 'Select Gender' or contact == '' or employment_type == 'Select Type'
            or education == 'Select Education' or work_shift == 'Select Shift' or address == '\n' or salary == ''
            or user_type == 'Select User Type' or password == ''):
        messagebox.showerror('Error', 'All fields are required')
    else:
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        cursor.execute('use inventory_system')
        try:
            cursor.execute('SELECT empid from employee_data WHERE empid=%s', (empid,))
            if cursor.fetchone():
                messagebox.showerror('Error', 'Id already exists')
                return
            address = address.strip()
            cursor.execute('INSERT INTO employee_data VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)',
                           (
                               empid,
                               name,
                               email,
                               gender,
                               dob,
                               contact,
                               employment_type,
                               education,
                               work_shift,
                               address,
                               doj,
                               salary,
                               user_type,
                               password
                           ))
            connection.commit()
            treeview_data()
            messagebox.showinfo('Success', 'Data is inserted sucessfully')
        except Exception as e:
            messagebox.showerror('Error', f'Error due to {e}')
        finally:
            cursor.close()
            connection.close()


def clear_fields(empid_entry, name_entry, email_entry,
                 gender_combobox, dob_date_entry, contact_entry,
                 employment_type_combobox, education_combobox,
                 work_shift_combobox, address_text,
                 doj_date_entry, salary_entry, usertype_combobox,
                 password_entry, check):
    empid_entry.delete(0, END)
    name_entry.delete(0, END)
    email_entry.delete(0, END)
    gender_combobox.set('Select Gender')
    from datetime import date
    dob_date_entry.set_date(date.today())
    contact_entry.delete(0, END)
    employment_type_combobox.set('Select Type')
    education_combobox.set('Select Education')
    work_shift_combobox.set('Select Shift')
    address_text.delete(1.0, END)
    doj_date_entry.set_date(date.today())
    salary_entry.delete(0, END)
    usertype_combobox.set('Select User Type')
    password_entry.delete(0, END)
    if check:
        employee_treeview.selection_remove(employee_treeview.selection())


def update_employee(empid, name, email, gender, dob, contact, employment_type, education, work_shift, address, doj,
                    salary,
                    user_type, password):
    selected = employee_treeview.selection()
    if not selected:
        messagebox.showerror('Error', 'No Row is selected')
    else:
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        try:
            cursor.execute('use inventory_system')
            cursor.execute('SELECT * from employee_data WHERE empid=%s', (empid,))
            current_data = cursor.fetchone()
            current_data = current_data[1:]

            address = address.strip()
            new_data = (empid,
                        name,
                        email,
                        gender,
                        dob,
                        contact,
                        employment_type,
                        education,
                        work_shift,
                        address,
                        doj,
                        salary,
                        user_type,
                        password)


            if current_data == new_data:
                messagebox.showinfo('Information', 'No changes detected')
                return


            cursor.execute('UPDATE employee_data SET name=%s,email=%s,gender=%s,dob=%s,contact=%s,'
                           'employment_type=%s,education=%s,work_shift=%s,address=%s,doj=%s,salary=%s,usertype=%s,password=%s WHERE empid=%s',
                           (name, email, gender, dob, contact, employment_type, education, work_shift, address, doj, salary,
                            user_type, password, empid,))
            connection.commit()
            treeview_data()
            messagebox.showerror('Success', 'Data is updated sucessfully')
        except Exception as e:
            messagebox.showerror('Error', f'Error due to {e}')
        finally:
            cursor.close()
            connection.close()


def delete_employee(empid,):
    selected = employee_treeview.selection()
    if not selected:
        messagebox.showerror('Error', 'No Row is selected')
    else:
        result=messagebox.askyesno('Confirm','Do you really want to delete the record')
        if result:
            cursor, connection = connect_database()
            if not cursor or not connection:
                return
            try:

                cursor.execute('use inventory_system')
                cursor.execute('DELETE FROM employee_data where empid=%s',(empid,))
                connection.commit()
                treeview_data()
                messagebox.showinfo('Success','Record is deleted')
            except Exception as e:
                messagebox.showerror('Error', f'Error due to {e}')
            finally:
                cursor.close()
                connection.close()


def search_employee(search_option,value):
    if search_option=='Search By':
        messagebox.showerror('Error','No option is selected')
    elif value=='':
        messagebox.showerror('Error','Enter the value to search')
    else:
        cursor,connection=connect_database()
        if not cursor or not connection:
            return
        try:
            cursor.execute('use inventory_system')
            cursor.execute(f'SELECT * from employee_data WHERE {search_option} LIKE %s',f'%{value}%')
            records=cursor.fetchall()
            employee_treeview.delete(*employee_treeview.get_children())
            for record in records:
                employee_treeview.insert('',END,value=record)
        except Exception as e:
            messagebox.showerror('Error', f'Error due to {e}')
        finally:
            cursor.close()
            connection.close()

def employee_show_all(search_entry,search_combobox):
    treeview_data()
    search_entry.delete(0,END)
    search_combobox.set('Search By')


def employee_form():
    global back_image, employee_treeview
    create_database_table()

    employee_frame = Frame(window, width=1330, height=700, bg='white')
    employee_frame.place(x=200, y=95)
    heading_label = Label(employee_frame, text='Manage Employee Details', font=('times new roman', 20, 'bold'),
                          bg='#0f4d7d', fg='white')
    heading_label.place(x=0, y=0, relwidth=1)
    back_image = PhotoImage(file='back_button.png')


    top_frame = Frame(employee_frame, bg='white')
    top_frame.place(x=0, y=50, relwidth=1, relheight=1)
    back_button = Button(top_frame, bg='white', image=back_image, bd=0, cursor='hand2',
                         command=lambda: employee_frame.place_forget())
    back_button.place(x=10, y=0)

    search_frame = Frame(top_frame, bg='white')
    search_frame.pack()
    search_combobox = ttk.Combobox(search_frame, values=('EmpId', 'Name', 'Email','Employment_Type','UserType'), font=('times new roman', 12),
                                   state='readonly')
    search_combobox.set('Search By')
    search_combobox.grid(row=0, column=0, padx=20)
    search_entry = Entry(search_frame, font=('times new roman', 12), bg='lightyellow')
    search_entry.grid(row=0, column=1)
    search_button = Button(search_frame, text='Search', font=('times new roman', 12), width=10, cursor='hand2',
                           fg='white', bg='#0f4d7d',command=lambda :search_employee(search_combobox.get(),search_entry.get()))
    search_button.grid(row=0, column=2, padx=20)
    search_button = Button(search_frame, text='Show All', font=('times new roman', 12), width=10, cursor='hand2',
                           fg='white', bg='#0f4d7d',command=lambda :employee_show_all(search_entry,search_combobox))
    search_button.grid(row=0, column=3, )

    horizontal_scrollbar = Scrollbar(top_frame, orient=HORIZONTAL)
    vertical_scrollbar = Scrollbar(top_frame, orient=VERTICAL)
    employee_treeview = ttk.Treeview(top_frame,
                                     column=('empid', 'name', 'email', 'gender', 'dob', 'contact', 'employment_type',
                                             'education', 'work_shift', 'address', 'doj', 'salary', 'usertype'),
                                     show='headings', yscrollcommand=vertical_scrollbar.set,
                                     xscrollcommand=horizontal_scrollbar.set)
    horizontal_scrollbar.pack(side=TOP, fill=X, pady=(20, 0))
    vertical_scrollbar.pack(side=RIGHT, fill=Y, pady=(10, 0))
    horizontal_scrollbar.config(command=employee_treeview.xview)
    vertical_scrollbar.config(command=employee_treeview.yview)
    employee_treeview.pack(pady=(0, 10))

    employee_treeview.heading('empid', text='EmpId')
    employee_treeview.heading('name', text='Name')
    employee_treeview.heading('email', text='Email')
    employee_treeview.heading('gender', text='Gender')
    employee_treeview.heading('dob', text='Date Of Birth')
    employee_treeview.heading('contact', text='Contact')
    employee_treeview.heading('employment_type', text='Employment Type')
    employee_treeview.heading('education', text='Education')
    employee_treeview.heading('work_shift', text='Work Shift')
    employee_treeview.heading('address', text='Address')
    employee_treeview.heading('doj', text='Date Of Joining')
    employee_treeview.heading('salary', text='Salary')
    employee_treeview.heading('usertype', text='User Type')

    employee_treeview.column('empid', width=60)
    employee_treeview.column('name', width=140)
    employee_treeview.column('email', width=180)
    employee_treeview.column('gender', width=80)
    employee_treeview.column('contact', width=100)
    employee_treeview.column('dob', width=100)
    employee_treeview.column('employment_type', width=120)
    employee_treeview.column('education', width=120)
    employee_treeview.column('work_shift', width=100)
    employee_treeview.column('address', width=200)
    employee_treeview.column('doj', width=100)
    employee_treeview.column('salary', width=140)
    employee_treeview.column('usertype', width=120)

    employee_treeview_data()

    detail_frame = Frame(employee_frame, bg='white')
    detail_frame.place(x=110, y=360)

    empid_label = Label(detail_frame, text=' EmpId', font=('times new roman', 12), bg='white')
    empid_label.grid(row=0, column=0, padx=20, pady=10, sticky='w')
    empid_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    empid_entry.grid(row=0, column=1, padx=30, pady=10)
    #
    name_label = Label(detail_frame, text=' Name', font=('times new roman', 12), bg='white')
    name_label.grid(row=0, column=2, padx=20, pady=10, sticky='w')
    name_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    name_entry.grid(row=0, column=3, padx=30, pady=10)

    email_label = Label(detail_frame, text=' Email', font=('times new roman', 12), bg='white')
    email_label.grid(row=0, column=4, padx=20, pady=10, sticky='w')
    email_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    email_entry.grid(row=0, column=5, padx=30, pady=10)

    gender_label = Label(detail_frame, text='Gender', font=('times new roman', 12), bg='white')
    gender_label.grid(row=1, column=0, padx=20, pady=10, sticky='w')

    gender_combobox = ttk.Combobox(detail_frame, values=('Male', 'Female'), font=('times new roman', 12), width=18,
                                   state='readonly')
    gender_combobox.set('Select Gender')
    gender_combobox.grid(row=1, column=1)

    dob_label = Label(detail_frame, text='Date of Birth', font=('times new roman', 12), bg='white')
    dob_label.grid(row=1, column=2, padx=20, pady=10, sticky='w')

    dob_date_entry = DateEntry(detail_frame, width=18, font=('times new roman', 12), state='readonly',
                               date_pattern='dd/mm/yyyy')
    dob_date_entry.grid(row=1, column=3)

    contact_label = Label(detail_frame, text='Contact', font=('times new roman', 12), bg='white')
    contact_label.grid(row=1, column=4, padx=20, pady=10, sticky='w')
    contact_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    contact_entry.grid(row=1, column=5, padx=20, pady=10)

    employment_type_label = Label(detail_frame, text=' Employment Type', font=('times new roman', 12), bg='white')
    employment_type_label.grid(row=2, column=0, padx=20, pady=10, sticky='w')

    employment_type_combobox = ttk.Combobox(detail_frame, values=('Full Time', 'Part Time', 'Casual', 'Intern'),
                                            font=('times new roman', 12), width=18,
                                            state='readonly')
    employment_type_combobox.set('Select Type')
    employment_type_combobox.grid(row=2, column=1)

    education_label = Label(detail_frame, text=' Education', font=('times new roman', 12), bg='white')
    education_label.grid(row=2, column=2, padx=20, pady=10, sticky='w')
    education_options = ["B.Tech", "B.Com", "M.Tech", "BCA", "BBA", "MBA", "B.Sc", "LLM", "LLB"]

    education_combobox = ttk.Combobox(detail_frame, values=(education_options), font=('times new roman', 12), width=18,
                                      state='readonly')
    education_combobox.set('Select Education')
    education_combobox.grid(row=2, column=3)

    work_shift_label = Label(detail_frame, text=' Work Shift', font=('times new roman', 12), bg='white')
    work_shift_label.grid(row=2, column=4, padx=20, pady=10, sticky='w')

    work_shift_combobox = ttk.Combobox(detail_frame, values=('Morning', 'Evening', 'Night'),
                                       font=('times new roman', 12), width=18,
                                       state='readonly')
    work_shift_combobox.set('Select Work Shift')
    work_shift_combobox.grid(row=2, column=5)

    address_label = Label(detail_frame, text='Address', font=('times new roman', 12), bg='white')
    address_label.grid(row=3, column=0, padx=20, pady=10, sticky='w')
    address_text = Text(detail_frame, width=20, height=3, font=('times new roman', 12), bg='lightyellow')
    address_text.grid(row=3, column=1, rowspan=2)

    doj_label = Label(detail_frame, text='Date of Joining', font=('times new roman', 12), bg='white')
    doj_label.grid(row=3, column=2, padx=20, pady=10, sticky='w')

    doj_date_entry = DateEntry(detail_frame, width=18, font=('times new roman', 12), state='readonly',
                               date_pattern='dd/mm/yyyy')
    doj_date_entry.grid(row=3, column=3)

    usertype_label = Label(detail_frame, text=' User Type', font=('times new roman', 12), bg='white')
    usertype_label.grid(row=4, column=2, padx=20, pady=10, sticky='w')

    usertype_combobox = ttk.Combobox(detail_frame, values=('Admin', 'Employee'), font=('times new roman', 12), width=18,
                                     state='readonly')
    usertype_combobox.set('Select User Type')
    usertype_combobox.grid(row=4, column=3)

    salary_label = Label(detail_frame, text='Salary', font=('times new roman', 12), bg='white')
    salary_label.grid(row=3, column=4, padx=20, pady=10, sticky='w')
    salary_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    salary_entry.grid(row=3, column=5, padx=20, pady=10)

    password_label = Label(detail_frame, text='Password', font=('times new roman', 12), bg='white')
    password_label.grid(row=4, column=4, padx=20, pady=10, sticky='w')
    password_entry = Entry(detail_frame, font=('times new roman', 12), bg='lightyellow')
    password_entry.grid(row=4, column=5, padx=20, pady=10)

    button_frame = Frame(employee_frame, bg='white')
    button_frame.place(x=365, y=620)

    add_button = Button(button_frame, text='Add', font=('times new roman', 12), width=10, cursor='hand2',
                        fg='white', bg='#0f4d7d',
                        command=lambda: add_employee(empid_entry.get(), name_entry.get(), email_entry.get(),
                                                     gender_combobox.get(), dob_date_entry.get(), contact_entry.get(),
                                                     employment_type_combobox.get(), education_combobox.get(),
                                                     work_shift_combobox.get(), address_text.get("1.0", "end-1c"),
                                                     doj_date_entry.get(), salary_entry.get(), usertype_combobox.get(),
                                                     password_entry.get()))
    add_button.grid(row=0, column=0, padx=20, )

    update_button = Button(button_frame, text='Update', font=('times new roman', 12), width=10, cursor='hand2',
                           fg='white', bg='#0f4d7d',
                           command=lambda: update_employee(empid_entry.get(), name_entry.get(), email_entry.get(),
                                                           gender_combobox.get(), dob_date_entry.get(),
                                                           contact_entry.get(),
                                                           employment_type_combobox.get(), education_combobox.get(),
                                                           work_shift_combobox.get(),
                                                           address_text.get("1.0", "end-1c"),
                                                           doj_date_entry.get(), salary_entry.get(),
                                                           usertype_combobox.get(),
                                                           password_entry.get()))
    update_button.grid(row=0, column=1, padx=20, )

    delete_button = Button(button_frame, text='Delete', font=('times new roman', 12), width=10, cursor='hand2',
                           fg='white', bg='#0f4d7d',
                           command=lambda: delete_employee(empid_entry.get(),))
    delete_button.grid(row=0, column=2, padx=20, )

    clear_button = Button(button_frame, text='Clear', font=('times new roman', 12), width=10, cursor='hand2',
                          fg='white', bg='#0f4d7d', command=lambda: clear_fields(empid_entry, name_entry, email_entry,
                                                                                 gender_combobox, dob_date_entry,
                                                                                 contact_entry,
                                                                                 employment_type_combobox,
                                                                                 education_combobox,
                                                                                 work_shift_combobox, address_text,
                                                                                 doj_date_entry, salary_entry,
                                                                                 usertype_combobox,
                                                                                 password_entry, True))
    clear_button.grid(row=0, column=3, padx=20, )
    employee_treeview.bind('<ButtonRelease-1>', lambda event: employee_select_data(event, empid_entry, name_entry, email_entry,
                                                                          gender_combobox, dob_date_entry,
                                                                          contact_entry,
                                                                          employment_type_combobox,
                                                                          education_combobox,
                                                                          work_shift_combobox, address_text,
                                                                          doj_date_entry, salary_entry,
                                                                          usertype_combobox,
                                                                          password_entry))
    create_database_table()

#Sales wala part !!!!

def show_bills(invoice_listbox):

    invoice_listbox.delete(0, END)

    if not os.path.exists('bill'):
        os.makedirs('bill')

    for file in os.listdir('bill'):

        if file.endswith('.txt'):

            invoice_listbox.insert(END, file)

def show_bill(event, invoice_listbox, bill_area):

    index = invoice_listbox.curselection()

    if not index:
        return

    file_name = invoice_listbox.get(index)

    file = open(f'bill/{file_name}', 'r')

    data = file.read()

    bill_area.delete(1.0, END)

    bill_area.insert(END, data)

    file.close()

def search_invoice(search_entry, bill_area):

    found = False

    for file in os.listdir('bill'):

        if file.split('.')[0] == search_entry.get().strip():

            file = open(f'bill/{file}', 'r')

            data = file.read()

            bill_area.delete(1.0, END)

            bill_area.insert(END, data)

            file.close()

            found = True

            break

    if not found:

        messagebox.showerror('Error', 'Invoice not found')

def clear_sales(search_entry, bill_area,invoice_listbox):

    search_entry.delete(0, END)

    bill_area.delete(1.0, END)

    invoice_listbox.selection_clear(0, END)

def sales_form():
    global back_image, logo
    sales_frame = Frame(window, width=1330, height=600, bg='white')
    sales_frame.place(x=200, y=95)

    heading_label = Label(sales_frame, text='Customer Bill Reports', font=('times new roman', 20, 'bold'),
                          bg='#0f4d7d', fg='white')
    heading_label.place(x=0, y=0, relwidth=1)

    back_image = PhotoImage(file='back_button.png')

    back_button = Button(sales_frame, bg='white', image=back_image, bd=0, cursor='hand2',
                         command=lambda: sales_frame.place_forget())
    back_button.place(x=10, y=40)

    leftFrame = Frame(sales_frame, bg='white')
    leftFrame.place(x=90, y=100,width=800,height=500)

    search_frame = Frame(leftFrame, bg='white')
    search_frame.pack(pady=(0, 30))

    num_label = Label(search_frame, text='Invoice No.', font=('times new roman', 18, 'bold'), bg='white')
    num_label.grid(row=0, column=0, padx=(0, 15), sticky='w')
    search_entry = Entry(search_frame, font=('times new roman', 14, 'bold'), bg='lightyellow', width=18)
    search_entry.grid(row=0, column=1)

    search_button = Button(search_frame, text='Search', font=('times new roman', 14), width=14, cursor='hand2',
                           fg='white', bg='#0f4d7d',
                           command=lambda: search_invoice(search_entry, bill_area))
    search_button.grid(row=0, column=2, padx=15)

    clear_button = Button(search_frame, text='Clear', font=('times new roman', 15), width=10, cursor='hand2',
                         fg='white', bg='#0f4d7d',
    command=lambda: clear_sales(search_entry, bill_area, invoice_listbox))
    clear_button.grid(row=0, column=3)

    # ===== Invoice Listbox =====

    invoice_listbox = Listbox(leftFrame,
                              font=('times new roman', 12),
                              bg='white',
                              bd=2,
                              relief=RIDGE)

    invoice_listbox.place(x=0, y=60, width=220, height=400)

    scrollbar = Scrollbar(leftFrame, orient=VERTICAL)

    scrollbar.place(x=220, y=60, height=400)

    invoice_listbox.config(yscrollcommand=scrollbar.set)

    scrollbar.config(command=invoice_listbox.yview)


    # ===== Bill Area =====

    bill_frame = Frame(leftFrame, bg='white', bd=3, relief=RIDGE)

    bill_frame.place(x=280, y=60, width=365, height=400)

    bill_label = Label(bill_frame,
                       text='Customer Billing Area',
                       font=('times new roman', 15, 'bold'),
                       bg='#90ee90')

    bill_label.pack(fill=X)

    bill_area = Text(bill_frame,
                     font=('times new roman', 12),
                     bg='white')

    bill_area.pack(fill=BOTH, expand=1)


    # ===== Right Side Image =====

    logo = PhotoImage(file='billing.png')

    image_label = Label(sales_frame, image=logo, bg='white')

    image_label.place(x=830, y=195)


    show_bills(invoice_listbox)

    invoice_listbox.bind(
        '<<ListboxSelect>>',
        lambda event: show_bill(event, invoice_listbox, bill_area)
    )

    search_button.config(
        command=lambda: search_invoice(search_entry, bill_area)
    )

    clear_button.config(
        command=lambda: clear_sales(search_entry, bill_area,invoice_listbox)
    )


#Product wala part !!!!!

def show_all_product(search_entry,search_combobox,treeview):
    product_treeview_data(treeview)
    search_combobox.set('Search By')
    search_entry.delete(0,END)


def search_product(search_combobox,search_entry,treeview):
    if search_combobox.get()=='Search By':
        messagebox.showwarning('warning','please select an option')
    elif search_entry.get()=='':
        messagebox.showwarning('warning', 'please enter the value to search')
    else:

        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        try:
            cursor.execute('use inventory_system')
            cursor.execute(f'SELECT  * from product_data WHERE {search_combobox.get()}=%s',search_entry.get())
            records=cursor.fetchall()
            if len(records)==0:
                messagebox.showerror('Error','No records found')
                return
            treeview.delete(*treeview.get_children())
            for record in records:
                treeview.insert('', END, values=record)

        except Exception as e:
            messagebox.showerror('Error', f'Error due to {e}')

        finally:
            cursor.close()
            connection.close()

def supplier_show_all(treeview,search_entry):
    treeview_data(treeview)
    search_entry.delete(0,END)



def clear_fields_product(category_combobox, supplier_combobox, name_entry, price_entry, quantity_entry, status_combobox, treeview):
    category_combobox.set('Select')
    supplier_combobox.set('Select')
    name_entry.delete(0, END)
    price_entry.delete(0, END)
    quantity_entry.delete(0,END)
    status_combobox.set('Select Status')
    treeview.selection_remove(treeview.selection())


def delete_product(treeview,category_combobox,supplier_combobox,name_entry,price_entry,quantity_entry,status_combobox):

    selected_item = treeview.selection()

    if not selected_item:
        messagebox.showerror('Error', 'No row is selected')
        return

    index = selected_item[0]

    data = treeview.item(index)

    content = data['values']

    id = content[0]

    ans = messagebox.askyesno('Confirm', 'Do you really want to delete ?')

    if ans:

        cursor, connection = connect_database()

        if not cursor or not connection:
            return

        try:
            cursor.execute('use inventory_system')

            cursor.execute('DELETE FROM product_data WHERE id=%s', (id,))

            connection.commit()

            product_treeview_data(treeview)

            messagebox.showinfo('Info', 'Record is deleted')
            clear_fields_product(category_combobox,supplier_combobox,name_entry,price_entry,quantity_entry,status_combobox)

        except Exception as e:

            messagebox.showerror('Error', f'Error due to {e}')

        finally:

            cursor.close()

            connection.close()

def update_product(category, supplier, name, price, quantity, status, treeview):

    selected_item = treeview.selection()

    if not selected_item:
        messagebox.showerror('Error', 'No row is selected')
        return

    index = selected_item[0]

    data = treeview.item(index)
    content = data['values']
    id = content[0]

    cursor, connection = connect_database()

    if not cursor or not connection:
        return

    cursor.execute('use inventory_system')

    cursor.execute('SELECT * from product_data WHERE id=%s', (id,))

    current_data = cursor.fetchone()

    current_data = current_data[1:]

    new_data = (category, supplier, name, price, quantity, status)

    if current_data == new_data:
        messagebox.showinfo('Info', 'No changes detected')
        return

    # UPDATE QUERY YAHAN HOGA
    cursor.execute(
        'UPDATE product_data SET category=%s,supplier=%s,name=%s,price=%s,quantity=%s,status=%s WHERE id=%s',
        (category, supplier, name, price, quantity, status, id)
    )

    connection.commit()

    messagebox.showinfo('Info', 'Data is updated')

    product_treeview_data(treeview)

     # except Exception as e:
     #        messagebox.showerror('Error', 'Error due to {e}')
     #
     # finally:
     #        cursor.close()
     #        connection.close()


def select_data_new(event, category_combobox, supplier_combobox, name_entry, price_entry, quantity_entry, status_combobox, treeview):
    index = treeview.selection()
    content = treeview.item(index)
    row = content['values']

    if not row:
        return

    category_combobox.set(row[1])
    supplier_combobox.set(row[2])

    name_entry.delete(0, END)
    name_entry.insert(0, row[3])

    price_entry.delete(0, END)
    price_entry.insert(0, row[4])

    quantity_entry.delete(0, END)
    quantity_entry.insert(0, row[5])

    status_combobox.set(row[6])

def product_treeview_data(treeview):
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('use inventory_system')
        cursor.execute('Select * from product_data')
        records = cursor.fetchall()
        treeview.delete(*treeview.get_children())
        for record in records:
            treeview.insert('', END, values=record)
    except Exception as e:
        messagebox.showerror('Error', f'Error due to {e}')

    finally:
        cursor.close()
        connection.close()



def fetch_supplier_category(category_combobox,supplier_combobox):
    category_option=[]
    supplier_option=[]
    cursor,connection=connect_database()
    if not cursor or not connection:
        return

    cursor.execute('USE inventory_system')
    cursor.execute('SELECT name from category_data')
    names=cursor.fetchall()
    if len(names)>0:
        category_combobox.set('Select')
        for name in names:
            category_option.append(name[0])
        category_combobox.config(values=category_option)

    cursor.execute('SELECT name from supplier_data')
    names = cursor.fetchall()
    if len(names)>0:
        supplier_combobox.set('Select')
        for name in names:
            supplier_option.append(name[0])
        supplier_combobox.config(values=supplier_option)


def add_product(category,supplier,name,price,quantity,status,treeview):
    if category=='Empty':
        messagebox.showerror('Error','Please add categories')
    elif supplier=='Empty':
        messagebox.showerror('Error','Please add suppliers')
    elif category=='Select' or supplier=='Select' or name=='' or price=='' or quantity=='' or status=='Select Status':
        messagebox.showerror('Error','All fields are required')
    else:
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        cursor.execute('USE inventory_system')
        cursor.execute('CREATE TABLE IF NOT EXISTS product_data(id INT AUTO_INCREMENT PRIMARY KEY,category VARCHAR(100),'
                       'supplier VARCHAR(100),name VARCHAR(100),price DECIMAL(10,2),quantity INT,status VARCHAR(50))')
        cursor.execute('INSERT INTO product_data(category,supplier,name,price,quantity,status) VALUES(%s,%s,%s,%s,%s,%s,%s)',(category,supplier,name,price,quantity,status))

        connection.commit()
        messagebox.showinfo('success','Data is added successfully')
        product_treeview_data(treeview)


def product_form():
    global back_image, logo
    product_frame = Frame(window, width=1330, height=700, bg='white')
    product_frame.place(x=200, y=95)

    back_image = PhotoImage(file='back_button.png')

    back_button = Button(product_frame, bg='white', image=back_image, bd=0, cursor='hand2',
                         command=lambda: product_frame.place_forget())
    back_button.place(x=10, y=10)

    left_frame = Frame(product_frame, bg='white',bd=2,relief=RIDGE)
    left_frame.place(x=30, y=80)

    heading_label = Label(left_frame, text='Manage Product Details', font=('times new roman', 18, 'bold'),
                          bg='#0f4d7d', fg='white')
    heading_label.grid(row=0,columnspan=2,sticky='we')

    category_label = Label(left_frame, text='Category', font=('times new roman', 14, 'bold'), bg='white')
    category_label.grid(row=1, column=0, padx=20, sticky='w')
    category_combobox=ttk.Combobox(left_frame,font=('times new roman', 14, 'bold'),width=15,state='readonly')
    category_combobox.grid(row=1,column=1,pady=20)
    category_combobox.set('Select')

    supplier_label = Label(left_frame, text='Supplier', font=('times new roman', 14, 'bold'), bg='white')
    supplier_label.grid(row=2, column=0, padx=20, sticky='w')
    supplier_combobox = ttk.Combobox(left_frame, font=('times new roman', 14, 'bold'), width=15, state='readonly')
    supplier_combobox.grid(row=2, column=1,pady=20)
    supplier_combobox.set('Select')

    name_label = Label(left_frame, text='Name', font=('times new roman', 14, 'bold'), bg='white')
    name_label.grid(row=3, column=0, padx=20, sticky='w')
    name_entry = Entry(left_frame, font=('times new roman', 14, 'bold'), bg='lightyellow',width=17)
    name_entry.grid(row=3, column=1,pady=20)

    price_label = Label(left_frame, text='Price', font=('times new roman', 14, 'bold'), bg='white')
    price_label.grid(row=4, column=0, padx=20, sticky='w')
    price_entry = Entry(left_frame, font=('times new roman', 14, 'bold'), bg='lightyellow', width=17)
    price_entry.grid(row=4, column=1,pady=20)

    quantity_label = Label(left_frame, text='Quantity', font=('times new roman', 14, 'bold'), bg='white')
    quantity_label.grid(row=5, column=0, padx=20, sticky='w')
    quantity_entry = Entry(left_frame, font=('times new roman', 14, 'bold'), bg='lightyellow', width=17)
    quantity_entry.grid(row=5, column=1,pady=20)

    status_label = Label(left_frame, text='Status', font=('times new roman', 14, 'bold'), bg='white')
    status_label.grid(row=6, column=0, padx=20, sticky='w')
    status_combobox = ttk.Combobox(left_frame, values=('Active','Inactive'),font=('times new roman', 14, 'bold'), width=15, state='readonly')
    status_combobox.grid(row=6, column=1, pady=20)
    status_combobox.set('Select')

    button_frame = Frame(left_frame, bg='white')
    button_frame.grid(row=7,columnspan=2,pady=(20,10))

    add_button = Button(button_frame, text='Add', font=('times new roman', 14), width=8, cursor='hand2',
                        fg='white', bg='#0f4d7d',command=lambda: add_product(category_combobox.get(), supplier_combobox.get(),
                                                     name_entry.get(), price_entry.get(),quantity_entry.get(),status_combobox.get(),treeview))
    add_button.grid(row=0, column=0, padx=10)

    update_button = Button(button_frame, text='Update', font=('times new roman', 14), width=8, cursor='hand2',
                        fg='white', bg='#0f4d7d',command=lambda: update_product(category_combobox.get(), supplier_combobox.get(),
                                                     name_entry.get(), price_entry.get(),quantity_entry.get(),status_combobox.get(),treeview))
    update_button.grid(row=0, column=1, padx=10)

    delete_button = Button(button_frame, text='Delete', font=('times new roman', 14), width=8, cursor='hand2',
                        fg='white', bg='#0f4d7d',command=lambda: delete_product(treeview,category_combobox,supplier_combobox,name_entry,price_entry,quantity_entry,status_combobox))
    delete_button.grid(row=0, column=2, padx=10)

    clear_button = Button(button_frame, text='Clear', font=('times new roman', 14), width=8, cursor='hand2',
                        fg='white', bg='#0f4d7d', command=lambda: clear_fields_product(category_combobox,supplier_combobox,name_entry,price_entry,quantity_entry,status_combobox,treeview,))
    clear_button.grid(row=0, column=3, padx=10)

    search_frame=LabelFrame(product_frame,text='Search Product', font=('times new roman', 14,'bold'),bg='white')
    search_frame.place(x=550,y=75)
    search_combobox=ttk.Combobox(search_frame,values=('Category','Supplier','Name','Price','Quantity','Status'),state='readonly',width=16, font=('times new roman', 14))
    search_combobox.grid(row=0,column=0,padx=10)
    search_combobox.set('Search By')

    search_entry = Entry(search_frame, font=('times new roman', 14, 'bold'), bg='lightyellow', width=17)
    search_entry.grid(row=0, column=1)

    search_button = Button(search_frame, text='Search', font=('times new roman', 14), width=8, cursor='hand2',
                          fg='white', bg='#0f4d7d',command=lambda: search_product(search_combobox,search_entry,treeview))
    search_button.grid(row=0, column=2, padx=(10,0),pady=10)

    show_button = Button(search_frame, text='Show All', font=('times new roman', 14), width=8, cursor='hand2',
                          fg='white', bg='#0f4d7d',command=lambda: show_all_product(search_entry,search_combobox, treeview))
    show_button.grid(row=0, column=3, padx=10)

    treeview_frame = Frame(product_frame, bg='grey')
    treeview_frame.place(x=550,y=160,width=580,height=425)


    scrolly = Scrollbar(treeview_frame, orient=VERTICAL)
    scrollx = Scrollbar(treeview_frame, orient=HORIZONTAL)

    treeview = ttk.Treeview(treeview_frame, columns=('id','category','supplier','name','price','quantity','status'), show='headings',
                            yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
    scrolly.pack(side=RIGHT, fill=Y)
    scrollx.pack(side=BOTTOM, fill=X)
    scrollx.config(command=treeview.xview)
    scrolly.config(command=treeview.yview)
    treeview.pack(fill=BOTH, expand=1)

    treeview.heading('id', text='Id')
    treeview.heading('category',text='Category')
    treeview.heading('supplier', text='Supplier')
    treeview.heading('name', text='Name')
    treeview.heading('price', text='Price')
    treeview.heading('quantity', text='Quantity')
    treeview.heading('status', text='Status')
    fetch_supplier_category(category_combobox,supplier_combobox)
    product_treeview_data(treeview)
    treeview.bind('<ButtonRelease-1>',lambda event: select_data_new(event,category_combobox,supplier_combobox,name_entry,price_entry,quantity_entry,status_combobox,treeview))



#Category wala part !!!!

def delete_category(treeview):
        index = treeview.selection()
        content=treeview.item(index)
        row=content['values']
        id=row[0]
        if not index:
            messagebox.showerror('Error', 'No row is selected')
            return
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        try:
            cursor.execute('use inventory_system')
            cursor.execute('DELETE FROM category_data WHERE id=%s', (id,))
            connection.commit()
            category_treeview_data(treeview)
            messagebox.showinfo('Info', 'Record is deleted')
        except Exception as e:
            messagebox.showerror('Error', f'Error due to {e}')

        finally:
            cursor.close()
            connection.close()


def clear_category(id_entry,category_name_entry,description_text,treeview):
    id_entry.delete(0,END)
    category_name_entry.delete(0,END)
    description_text.delete(1.0,END)

def category_treeview_data(treeview):
    cursor,connection=connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('use inventory_system')
        cursor.execute('Select * from category_data')
        records=cursor.fetchall()
        treeview.delete(*treeview.get_children())
        for record in records:
            treeview.insert('',END,values=record)
    except Exception as e:
        messagebox.showerror('Error', f'Error due to {e}')

    finally:
        cursor.close()
        connection.close()

def add_category(id,name,description,treeview):
    if id=='' or name=='' or description=='':
        messagebox.showerror('Error', 'All fields are required')
    else:
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        try:
            cursor.execute('use inventory_system')
            cursor.execute(
                'CREATE TABLE IF NOT EXISTS category_data (id INT PRIMARY KEY,name VARCHAR(100),description TEXT)')
            cursor.execute('SELECT * from category_data WHERE id=%s', (id,))
            if cursor.fetchone():
                messagebox.showerror('Error', 'Id already exists')
                return
            cursor.execute('INSERT INTO category_data VALUES(%s,%s,%s)', (id, name, description))
            connection.commit()
            messagebox.showinfo('INFO', 'Data is inserted')
            category_treeview_data(treeview)
        except Exception as e:
            messagebox.showerror('Error', 'Error due to {e}')

        finally:
            cursor.close()
            connection.close()


def category_form():
    global back_image,logo
    category_frame = Frame(window, width=1330, height=700, bg='white')
    category_frame.place(x=200, y=95)

    heading_label = Label(category_frame, text='Manage Category Details', font=('times new roman', 20, 'bold'),
                          bg='#0f4d7d', fg='white')
    heading_label.place(x=0, y=0, relwidth=1)

    back_image = PhotoImage(file='back_button.png')

    back_button = Button(category_frame, bg='white', image=back_image, bd=0, cursor='hand2',
                         command=lambda: category_frame.place_forget())
    back_button.place(x=10, y=40)

    logo=PhotoImage(file='category_bag.png')
    label=Label(category_frame,image=logo,bg='white')
    label.place(x=10,y=90)

    details_frame=Frame(category_frame,bg='white')
    details_frame.place(x=700,y=80)

    id_label = Label(details_frame, text='Id', font=('times new roman', 14, 'bold'), bg='white')
    id_label.grid(row=0, column=0, padx=20, sticky='w')
    id_entry = Entry(details_frame, font=('times new roman', 14, 'bold'), bg='lightyellow')
    id_entry.grid(row=0, column=1)

    category_name_label = Label(details_frame, text='Category Name', font=('times new roman', 14, 'bold'), bg='white')
    category_name_label.grid(row=1, column=0, padx=20, sticky='w')
    category_name_entry = Entry(details_frame, font=('times new roman', 14, 'bold'), bg='lightyellow')
    category_name_entry.grid(row=1, column=1,pady=20)

    description_label = Label(details_frame, text='Description', font=('times new roman', 14, 'bold'), bg='white')
    description_label.grid(row=2, column=0, padx=20,pady=10, sticky='nw')
    description_text = Text(details_frame, width=25, height=6, bd=2, bg='lightyellow')
    description_text.grid(row=2, column=1,pady=5)

    button_frame = Frame(category_frame, bg='white')
    button_frame.place(x=780, y=310)

    add_button = Button(button_frame, text='Add', font=('times new roman', 14), width=8, cursor='hand2',
                        fg='white', bg='#0f4d7d',command=lambda: add_category(id_entry.get(),category_name_entry.get(),description_text.get(1.0, END).strip(),treeview))
    add_button.grid(row=0, column=0, padx=20)

    delete_button = Button(button_frame, text='Delete', font=('times new roman', 14), width=8, cursor='hand2',
                        fg='white', bg='#0f4d7d',command=lambda: delete_category(treeview))

    delete_button.grid(row=0, column=1, padx=20)

    clear_button = Button(button_frame, text='Clear', font=('times new roman', 14), width=8, cursor='hand2',
                           fg='white', bg='#0f4d7d',command=lambda: clear_category(id_entry,category_name_entry,description_text,treeview))

    clear_button.grid(row=0, column=2, padx=20)

    treeview_frame = Frame(category_frame, bg='grey')
    treeview_frame.place(x=720, y=370,height=230,width=520)

    scrolly = Scrollbar(treeview_frame, orient=VERTICAL)
    scrollx = Scrollbar(treeview_frame, orient=HORIZONTAL)
    treeview = ttk.Treeview(treeview_frame, column=('id', 'name', 'description'), show='headings',yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
    scrolly.pack(side=RIGHT, fill=Y)
    scrollx.pack(side=BOTTOM, fill=X)
    scrollx.config(command=treeview.xview)
    scrolly.config(command=treeview.yview)
    treeview.pack(fill=BOTH, expand=1)

    treeview.heading('id', text='Id')
    treeview.heading('name', text='Category Name')
    treeview.heading('description', text='Description')

    treeview.column('id', width=80)
    treeview.column('name', width=180)
    treeview.column('description', width=280)
    category_treeview_data(treeview)


#Supplier wala part !!!!

def clear_supplier(invoice_entry,name_entry,contact_entry,description_text,treeview):
    invoice_entry.delete(0,END)
    name_entry.delete(0, END)
    contact_entry.delete(0, END)
    description_text.delete(1.0, END)
    treeview.selection_remove(treeview.selection())

def search_supplier(search_value,treeview):
    if search_value=='':
        messagebox.showerror('error','please enter invoice no.')
    else:
        cursor, connection = connect_database()
        if not cursor or not connection:
            return
        try:
            cursor.execute('use inventory_system')
            cursor.execute('SELECT  * from supplier_data WHERE invoice=%s',search_value)
            record=cursor.fetchone()
            if not record:
                messagebox.showerror('Error',f'No record found')
                return
            treeview.delete(*treeview.get_children())
            treeview.insert('',END,values=record)
        except Exception as e:
            messagebox.showerror('Error', f'Error due to {e}')

        finally:
            cursor.close()
            connection.close()

def supplier_show_all(treeview,search_entry):
    treeview_data(treeview)
    search_entry.delete(0,END)





def delete_supplier(invoice,treeview):
    index = treeview.selection()
    if not index:
        messagebox.showerror('Error', 'No row is selected')
        return
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('use inventory_system')
        cursor.execute('DELETE FROM supplier_data WHERE invoice=%s',(invoice,))
        connection.commit()
        treeview_data(treeview)
        messagebox.showinfo('Info','Record is deleted')
    except Exception as e:
        messagebox.showerror('Error', f'Error due to {e}')

    finally:
        cursor.close()
        connection.close()

def update_supplier(invoice,name,contact,description,treeview):
    index=treeview.selection()
    if not index:
        messagebox.showerror('Error','No row is selected')
        return
    cursor, connection = connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('use inventory_system')
        cursor.execute('SELECT * from supplier_data WHERE invoice=%s',invoice)
        current_data=cursor.fetchone()
        current_data=current_data[1:]

        new_data=(name,contact,description)

        if current_data==new_data:
            messagebox.showinfo('Info','No changes detected')
            return
        cursor.execute('UPDATE supplier_data SET name=%s,contact=%s,description=%s WHERE invoice=%s',(name,contact,description,invoice))
        connection.commit()
        messagebox.showinfo('Info','Data is updated')
        treeview_data(treeview)
    except Exception as e:
        messagebox.showerror('Error', 'Error due to {e}')

    finally:
        cursor.close()
        connection.close()



def select_data(event,invoice_entry,name_entry,contact_entry,description_text,treeview):
    index=treeview.selection()
    content=treeview.item(index)
    actual_content=content['values']
    invoice_entry.delete(0,END)
    name_entry.delete(0, END)
    contact_entry.delete(0, END)
    description_text.delete(1.0, END)

    invoice_entry.insert(0,actual_content[0])
    name_entry.insert(0, actual_content[1])
    contact_entry.insert(0, actual_content[2])
    description_text.insert(1.0, actual_content[3])


def treeview_data(treeview):
    cursor,connection=connect_database()
    if not cursor or not connection:
        return
    try:
        cursor.execute('use inventory_system')
        cursor.execute('Select * from supplier_data')
        records=cursor.fetchall()
        treeview.delete(*treeview.get_children())
        for record in records:
            treeview.insert('',END,values=record)
    except Exception as e:
        messagebox.showerror('Error', 'Error due to {e}')

    finally:
        cursor.close()
        connection.close()


def add_supplier(invoice,name,contact,description,treeview):
    if invoice=='' or name=='' or contact=='' or description=='':
        messagebox.showerror('Error','All fields are required')
    else:
        cursor,connection=connect_database()
        if not cursor or not connection:
            return
        try:

            cursor.execute('use inventory_system')

            cursor.execute('CREATE TABLE IF NOT EXISTS supplier_data (invoice INT PRIMARY KEY,name VARCHAR(100),contact VARCHAR(15),description TEXT)')

            cursor.execute('SELECT * from supplier_data WHERE invoice=%s', invoice)
            if cursor.fetchone():
                messagebox.showerror('Error', 'Invoice No. already exists')
                return

            cursor.execute('INSERT INTO supplier_data VALUES(%s,%s,%s,%s)',(invoice,name,contact,description))
            connection.commit()
            messagebox.showinfo('INFO','Data is inserted')
            treeview_data(treeview)
        except Exception as e:
            messagebox.showerror('Error','Error due to {e}')
        finally:
            cursor.close()
            connection.close()


def supplier_show_all(search_entry, treeview):
    pass


def supplier_form():
    global back_image
    supplier_frame = Frame(window, width=1330, height=700, bg='white')
    supplier_frame.place(x=200, y=95)

    heading_label = Label(supplier_frame, text='Manage Supplier Details', font=('times new roman', 20, 'bold'),
                          bg='#0f4d7d', fg='white')
    heading_label.place(x=0, y=0, relwidth=1)

    back_image = PhotoImage(file='back_button.png')

    back_button = Button(supplier_frame, bg='white', image=back_image, bd=0, cursor='hand2',
                         command=lambda: supplier_frame.place_forget())
    back_button.place(x=10, y=40)

    leftFrame=Frame(supplier_frame,bg='white')
    leftFrame.place(x=10,y=100)

    invoice_label=Label(leftFrame,text='Invoice No.',font=('times new roman',14,'bold'),bg='white')
    invoice_label.grid(row=0,column=0,padx=(20,40),sticky='w')
    invoice_entry=Entry(leftFrame,font=('times new roman',14,'bold'),bg='lightyellow')
    invoice_entry.grid(row=0,column=1)

    name_label = Label(leftFrame, text='Supplier Name', font=('times new roman', 14, 'bold'), bg='white')
    name_label.grid(row=1, column=0, padx=(20,40),pady=25,sticky='w')
    name_entry = Entry(leftFrame, font=('times new roman', 14, 'bold'), bg='lightyellow')
    name_entry.grid(row=1, column=1)

    contact_label = Label(leftFrame, text='Contact', font=('times new roman', 14, 'bold'), bg='white')
    contact_label.grid(row=2, column=0, padx=(20,40),sticky='w')
    contact_entry = Entry(leftFrame, font=('times new roman', 14, 'bold'), bg='lightyellow')
    contact_entry.grid(row=2, column=1)

    description_label = Label(leftFrame, text='Description', font=('times new roman', 14, 'bold'), bg='white')
    description_label.grid(row=3, column=0, padx=(20,40),sticky='nw',pady=25)
    description_text=Text(leftFrame,width=25,height=6,bd=2,bg='lightyellow')
    description_text.grid(row=3,column=1,pady=25)

    button_frame=Frame(leftFrame,bg='white')
    button_frame.grid(row=4,columnspan=2,pady=20)

    add_button = Button(button_frame, text='Add', font=('times new roman', 14), width=8, cursor='hand2',
                           fg='white', bg='#0f4d7d',command=lambda :add_supplier(invoice_entry.get(),name_entry.get(),contact_entry.get(),description_text.get(1.0,END).strip(),treeview))
    add_button.grid(row=0, column=0, padx=20)

    update_button = Button(button_frame, text='Update', font=('times new roman', 14), width=8, cursor='hand2',
                        fg='white', bg='#0f4d7d',command=lambda :update_supplier(invoice_entry.get(),name_entry.get(),contact_entry.get(),description_text.get(1.0,END).strip(),treeview))
    update_button.grid(row=0, column=1)

    delete_button = Button(button_frame, text='Delete', font=('times new roman', 14), width=8, cursor='hand2',
                        fg='white', bg='#0f4d7d',command=lambda : delete_supplier(invoice_entry.get(),treeview))
    delete_button.grid(row=0, column=2,padx=20)

    clear_button = Button(button_frame, text='Clear', font=('times new roman', 14), width=8, cursor='hand2',
                        fg='white', bg='#0f4d7d',command=lambda : clear_supplier(invoice_entry,name_entry,contact_entry,description_text,treeview))
    clear_button.grid(row=0, column=3)

    right_frame = Frame(supplier_frame, bg='white')
    right_frame.place(x=590, y=90,width=580,height=360)

    search_frame=Frame(right_frame,bg='white')
    search_frame.pack(pady=(0,20))

    num_label = Label(search_frame ,text='Invoice No.', font=('times new roman', 14, 'bold'), bg='white')
    num_label.grid(row=0, column=0, padx=(0,15), sticky='w')
    search_entry = Entry(search_frame, font=('times new roman', 14, 'bold'), bg='lightyellow',width=15)
    search_entry.grid(row=0, column=1)

    search_button = Button(search_frame, text='Search', font=('times new roman', 14), width=8, cursor='hand2',
                          fg='white', bg='#0f4d7d',command=lambda: search_supplier(search_entry.get(),treeview))
    search_button.grid(row=0, column=2,padx=15)


    show_button = Button(search_frame, text='Show All', font=('times new roman', 14), width=8, cursor='hand2',
                          fg='white', bg='#0f4d7d',command=lambda: supplier_show_all(search_entry,treeview))
    show_button.grid(row=0, column=3)

    scrolly=Scrollbar(right_frame,orient=VERTICAL)
    scrollx = Scrollbar(right_frame, orient=HORIZONTAL)
    treeview= ttk.Treeview(right_frame, column=('invoice', 'name', 'contact', 'description'),show='headings',yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
    scrolly.pack(side=RIGHT,fill=Y)
    scrollx.pack(side=BOTTOM, fill=X)
    scrollx.config(command=treeview.xview)
    scrolly.config(command=treeview.yview)

    treeview.pack(fill=BOTH,expand=1)

    treeview.heading('invoice',text='Invoice Id')
    treeview.heading('name', text='Supplier Name')
    treeview.heading('contact', text='Contact')
    treeview.heading('description', text='Description')

    treeview.column('invoice',width=60)
    treeview.column('name', width=160)
    treeview.column('contact', width=130)
    treeview.column('description', width=230)

    treeview_data(treeview)
    treeview.bind('<ButtonRelease-1>',lambda event:select_data(event,invoice_entry,name_entry,contact_entry,description_text,treeview))



def update():
    cursor,connection=connect_database()
    if not cursor or not connection:
        return
    cursor.execute('use inventory_system')
    cursor.execute('SELECT * from employee_data')
    emp_records=cursor.fetchall()
    total_emp_count_label.config(text=len(emp_records))

    cursor.execute('SELECT * from supplier_data')
    sup_records = cursor.fetchall()
    total_sup_count_label.config(text=len(sup_records))

    cursor.execute('SELECT * from category_data')
    cat_records = cursor.fetchall()
    total_cat_count_label.config(text=len(cat_records))

    cursor.execute('SELECT * from product_data')
    prod_records = cursor.fetchall()
    total_prod_count_label.config(text=len(prod_records))

    date_time=time.strftime('%I:%M:%S %p on %A, %B %d, %Y')
    subtitleLabel.config(text=f'Welcome Admin\t\t\t\t\t\t\t\t {date_time}')
    subtitleLabel.after(400,update)


def exit_dashboard():

    result = messagebox.askyesno(
        'Confirm',
        'Do you really want to exit?'
    )

    if result:

        window.destroy()

window = Tk()

window.title('Dashboard')
window.geometry('1530x760+0+0')
window.resizable(0, 0)
window.config(bg='white')

bg_image = PhotoImage(file='inventory.png')
titleLabel = Label(window, image=bg_image, compound=LEFT, text='  Inventory Management System',
                   font=('times new roman', 40, 'bold'), bg='#010c48', fg='white', anchor='w', padx=20)
titleLabel.place(x=0, y=0, relwidth=1)

logoutButton = Button(window, text='Logout', font=('times new roman', 20, 'bold'), fg='#010c48')
logoutButton.place(x=1350, y=10)

subtitleLabel = Label(window, text='Welcome Admin\t\t Date: 15-04-2026\t\t Time: 11:11:11 am',
                      font=('times new roman', 13), bg='#4d636d', fg='white')
subtitleLabel.place(x=0, y=70, relwidth=1)

leftFrame = Frame(window)
leftFrame.place(x=0, y=102, width=200, height=655)

logoImage = PhotoImage(file='logo.png')
imageLabel = Label(leftFrame, image=logoImage)
imageLabel.pack()

menuLabel = Label(leftFrame, text='Menu', font=('times new roman', 20), bg='#009688')
menuLabel.pack(fill=X)

employee_icon = PhotoImage(file='employee.png')
employeeButton = Button(leftFrame, image=employee_icon, compound=LEFT, text=' Employees',
                        font=('times new roman', 20, 'bold'), anchor='w', padx=10, command=lambda: employee_form())
employeeButton.pack(fill=X)

supplier_icon = PhotoImage(file='supplier.png')
supplierButton = Button(leftFrame, image=supplier_icon, compound=LEFT, text=' Suppliers',
                        font=('times new roman', 20, 'bold'), anchor='w', padx=10,command=lambda :supplier_form())
supplierButton.pack(fill=X)

category_icon = PhotoImage(file='category.png')
categoryButton = Button(leftFrame, image=category_icon, compound=LEFT, text=' Category',
                        font=('times new roman', 20, 'bold'), anchor='w', padx=10,command=lambda: category_form())
categoryButton.pack(fill=X)

product_icon = PhotoImage(file='product.png')
productButton = Button(leftFrame, image=product_icon, compound=LEFT, text=' Products',
                       font=('times new roman', 20, 'bold'), anchor='w', padx=10,command=lambda : product_form())
productButton.pack(fill=X)

sales_icon = PhotoImage(file='sales.png')
salesButton = Button(leftFrame, image=sales_icon, compound=LEFT, text='  Sales',
                     font=('times new roman', 20, 'bold'),
                     anchor='w', padx=10,command=lambda : sales_form())
salesButton.pack(fill=X)

exit_icon = PhotoImage(file='exit.png')
exitButton = Button(leftFrame,image=exit_icon,compound=LEFT,text=' Exit',font=('times new roman', 20, 'bold'),anchor='w',padx=10,command=exit_dashboard )
exitButton.pack(fill=X)

emp_frame = Frame(window, bg='#2C3E50', bd=3, relief="ridge")
emp_frame.place(x=400, y=125, height=170, width=280)
total_emp_icon = PhotoImage(file='total_emp4.png')
total_emp_icon_label = Label(emp_frame, image=total_emp_icon, bg='#2C3E50')
total_emp_icon_label.pack(pady=10)
#
total_emp_label = Label(emp_frame, text='Total Employees', bg='#2C3E50', fg='white',
                        font=('times new roman', 20, 'bold'))
total_emp_label.pack()

total_emp_count_label = Label(emp_frame, text='10', bg='#2C3E50', fg='white', font=('times new roman', 23, 'bold'))
total_emp_count_label.pack()

sup_frame = Frame(window, bg='#8E44AD', bd=3, relief="ridge")
sup_frame.place(x=800, y=125, height=170, width=280)
total_sup_icon = PhotoImage(file='total_supplier.png')
total_sup_icon_label = Label(sup_frame, image=total_sup_icon, bg='#8E44AD')
total_sup_icon_label.pack(pady=10)
total_sup_label = Label(sup_frame, text='Total Suppliers', bg='#8E44AD', fg='white',
                        font=('times new roman', 20, 'bold'))
total_sup_label.pack()

total_sup_count_label = Label(sup_frame, text='05', bg='#8E44AD', fg='white', font=('times new roman', 23, 'bold'))
total_sup_count_label.pack()

cat_frame = Frame(window, bg='#27AE60', bd=3, relief="ridge")
cat_frame.place(x=400, y=310, height=170, width=280)
total_cat_icon = PhotoImage(file='total_cat.png')
total_cat_icon_label = Label(cat_frame, image=total_cat_icon, bg='#27AE60')
total_cat_icon_label.pack(pady=10)
total_cat_label = Label(cat_frame, text='Total Categories', bg='#27AE60', fg='white',
                        font=('times new roman', 20, 'bold'))
total_cat_label.pack()
total_cat_count_label = Label(cat_frame, text='15', bg='#27AE60', fg='white', font=('times new roman', 23, 'bold'))
total_cat_count_label.pack()
prod_frame = Frame(window, bg='blue', bd=3, relief="ridge")
prod_frame.place(x=800, y=310, height=170, width=280)
total_prod_icon = PhotoImage(file='total_products.png')
total_prod_icon_label = Label(prod_frame, image=total_prod_icon, bg='blue')
total_prod_icon_label.pack(pady=10)
total_prod_label = Label(prod_frame, text='Total Products', bg='blue', fg='white',
                         font=('times new roman', 20, 'bold'))
total_prod_label.pack()
total_prod_count_label = Label(prod_frame, text='20', bg='blue', fg='white', font=('times new roman', 23, 'bold'))
total_prod_count_label.pack()

sales_frame = Frame(window, bg='orange', bd=3, relief="ridge")
sales_frame.place(x=600, y=500, height=170, width=280)
total_sales_icon = PhotoImage(file='total_sales.png')
total_sales_icon_label = Label(sales_frame, image=total_sales_icon, bg='orange')
total_sales_icon_label.pack(pady=10)
total_sales_label = Label(sales_frame, text='Total Sales', bg='orange', fg='white',
                          font=('times new roman', 20, 'bold'))
total_sales_label.pack()

total_sales_count_label = Label(sales_frame, text='25', bg='orange', fg='white',
                                font=('times new roman', 23, 'bold'))
total_sales_count_label.pack()

update()

if __name__ == "__main__":
    window.mainloop()
