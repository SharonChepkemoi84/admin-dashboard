from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import sqlite3


app = FastAPI()


app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


templates = Jinja2Templates(
    directory="templates"
)


def get_database_connection():

    connection = sqlite3.connect(
        "admin_dashboard.db"
    )

    connection.row_factory = sqlite3.Row

    return connection

@app.get("/")
async def home():
    return RedirectResponse(url="/dashboard")
# =========================
# DASHBOARD
# =========================

@app.get("/dashboard")
async def dashboard(request: Request):

    connection = get_database_connection()

    cursor = connection.cursor()

    products = cursor.execute(
        "SELECT * FROM products"
    ).fetchall()

    customers = cursor.execute(
        "SELECT * FROM customers"
    ).fetchall()

    staff_members = cursor.execute(
        "SELECT * FROM staff"
    ).fetchall()

    orders = cursor.execute(
        "SELECT * FROM orders"
    ).fetchall()

    connection.close()


    return templates.TemplateResponse(

        request=request,

        name="admin_dashboard.html",

        context={

            "admin": {
                "name": "Admin"
            },

            "stats": {

                "revenue_today": 245000,

                "orders_today": 842,

                "customers": len(customers),

                "products": len(products)

            },

            "products": products,

            "orders": orders,

            "customers": customers,

            "staff_members": staff_members

        }

    )


# =========================
# PRODUCTS
# =========================

@app.post("/products/add")
async def add_product(

    name: str = Form(...),

    price: float = Form(...),

    stock: int = Form(...)

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        INSERT INTO products
        (name, price, stock)

        VALUES (?, ?, ?)
        """,

        (

            name,

            price,

            stock

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard",

        status_code=303

    )


@app.get("/products/view/{product_id}")
async def view_product(

    request: Request,

    product_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    product = cursor.execute(

        """
        SELECT *
        FROM products
        WHERE id = ?
        """,

        (

            product_id,

        )

    ).fetchone()


    connection.close()


    return templates.TemplateResponse(

        request=request,

        name="view_product.html",

        context={

            "product": product

        }

    )


@app.get("/products/edit/{product_id}")
async def edit_product_page(

    request: Request,

    product_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    product = cursor.execute(

        """
        SELECT *
        FROM products
        WHERE id = ?
        """,

        (

            product_id,

        )

    ).fetchone()


    connection.close()


    return templates.TemplateResponse(

        request=request,

        name="edit_product.html",

        context={

            "product": product

        }

    )


@app.post("/products/edit/{product_id}")
async def update_product(

    product_id: int,

    name: str = Form(...),

    price: float = Form(...),

    stock: int = Form(...)

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        UPDATE products

        SET name = ?,

            price = ?,

            stock = ?

        WHERE id = ?

        """,

        (

            name,

            price,

            stock,

            product_id

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard",

        status_code=303

    )


@app.post("/products/delete/{product_id}")
async def delete_product(

    product_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        DELETE FROM products

        WHERE id = ?

        """,

        (

            product_id,

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard",

        status_code=303

    )


# =========================
# ORDERS
# =========================

@app.post("/orders/add")
async def add_order(

    customer: str = Form(...),

    total: float = Form(...),

    status: str = Form(...)

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        INSERT INTO orders
        (customer, total, status)

        VALUES (?, ?, ?)

        """,

        (

            customer,

            total,

            status

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard#orders",

        status_code=303

    )


@app.get("/orders/view/{order_id}")
async def view_order(

    request: Request,

    order_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    order = cursor.execute(

        """
        SELECT *
        FROM orders
        WHERE id = ?

        """,

        (

            order_id,

        )

    ).fetchone()


    connection.close()


    return templates.TemplateResponse(

        request=request,

        name="view_order.html",

        context={

            "order": order

        }

    )


@app.get("/orders/edit/{order_id}")
async def edit_order_page(

    request: Request,

    order_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    order = cursor.execute(

        """
        SELECT *
        FROM orders

        WHERE id = ?

        """,

        (

            order_id,

        )

    ).fetchone()


    connection.close()


    return templates.TemplateResponse(

        request=request,

        name="edit_order.html",

        context={

            "order": order

        }

    )


@app.post("/orders/edit/{order_id}")
async def update_order(

    order_id: int,

    customer: str = Form(...),

    total: float = Form(...),

    status: str = Form(...)

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        UPDATE orders

        SET customer = ?,

            total = ?,

            status = ?

        WHERE id = ?

        """,

        (

            customer,

            total,

            status,

            order_id

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard#orders",

        status_code=303

    )


@app.post("/orders/delete/{order_id}")
async def delete_order(

    order_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        DELETE FROM orders

        WHERE id = ?

        """,

        (

            order_id,

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard#orders",

        status_code=303

    )


# =========================
# CUSTOMERS
# =========================

@app.post("/customers/add")
async def add_customer(

    name: str = Form(...),

    phone: str = Form(...)

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        INSERT INTO customers
        (name, phone)

        VALUES (?, ?)

        """,

        (

            name,

            phone

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard#customers",

        status_code=303

    )


@app.get("/customers/view/{customer_id}")
async def view_customer(

    request: Request,

    customer_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    customer = cursor.execute(

        """
        SELECT *
        FROM customers
        WHERE id = ?

        """,

        (

            customer_id,

        )

    ).fetchone()


    connection.close()


    return templates.TemplateResponse(

        request=request,

        name="view_customer.html",

        context={

            "customer": customer

        }

    )


@app.get("/customers/edit/{customer_id}")
async def edit_customer_page(

    request: Request,

    customer_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    customer = cursor.execute(

        """
        SELECT *
        FROM customers
        WHERE id = ?

        """,

        (

            customer_id,

        )

    ).fetchone()


    connection.close()


    return templates.TemplateResponse(

        request=request,

        name="edit_customer.html",

        context={

            "customer": customer

        }

    )


@app.post("/customers/edit/{customer_id}")
async def update_customer(

    customer_id: int,

    name: str = Form(...),

    phone: str = Form(...)

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        UPDATE customers

        SET name = ?,

            phone = ?

        WHERE id = ?

        """,

        (

            name,

            phone,

            customer_id

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard#customers",

        status_code=303

    )


@app.post("/customers/delete/{customer_id}")
async def delete_customer(

    customer_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        DELETE FROM customers

        WHERE id = ?

        """,

        (

            customer_id,

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard#customers",

        status_code=303

    )


# =========================
# STAFF
# =========================

@app.post("/staff/add")
async def add_staff(

    name: str = Form(...),

    role: str = Form(...)

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        INSERT INTO staff
        (name, role)

        VALUES (?, ?)

        """,

        (

            name,

            role

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard#staff",

        status_code=303

    )


@app.get("/staff/view/{staff_id}")
async def view_staff(

    request: Request,

    staff_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    staff = cursor.execute(

        """
        SELECT *
        FROM staff
        WHERE id = ?

        """,

        (

            staff_id,

        )

    ).fetchone()


    connection.close()


    return templates.TemplateResponse(

        request=request,

        name="view_staff.html",

        context={

            "staff": staff

        }

    )


@app.get("/staff/edit/{staff_id}")
async def edit_staff_page(

    request: Request,

    staff_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    staff = cursor.execute(

        """
        SELECT *
        FROM staff
        WHERE id = ?

        """,

        (

            staff_id,

        )

    ).fetchone()


    connection.close()


    return templates.TemplateResponse(

        request=request,

        name="edit_staff.html",

        context={

            "staff": staff

        }

    )


@app.post("/staff/edit/{staff_id}")
async def update_staff(

    staff_id: int,

    name: str = Form(...),

    role: str = Form(...)

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        UPDATE staff

        SET name = ?,

            role = ?

        WHERE id = ?

        """,

        (

            name,

            role,

            staff_id

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard#staff",

        status_code=303

    )


@app.post("/staff/delete/{staff_id}")
async def delete_staff(

    staff_id: int

):

    connection = get_database_connection()

    cursor = connection.cursor()


    cursor.execute(

        """
        DELETE FROM staff

        WHERE id = ?

        """,

        (

            staff_id,

        )

    )


    connection.commit()

    connection.close()


    return RedirectResponse(

        url="/dashboard#staff",

        status_code=303

    )