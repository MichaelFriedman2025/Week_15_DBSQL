from typing import List, Dict, Any
from db import get_db_connection

def get_customers_by_credit_limit_range():
    """Return customers with credit limits outside the normal range."""
    connection = get_db_connection()
    cursor = connection.cursor()
    sql = """
    SELECT customerName,creditLimit FROM `customers` WHERE creditLimit < 10000 or creditLimit > 100000;
    """
    cursor.execute(sql)
    res = cursor.fetchall()
    return res

def get_orders_with_null_comments():
    """Return orders that have null comments."""
    connection = get_db_connection()
    cursor = connection.cursor()
    sql = """
        SELECT orderNumber,comments FROM `orders` WHERE comments IS NULL
        """
    cursor.execute(sql)
    res = cursor.fetchall()
    return res

def get_first_5_customers():
    """Return the first 5 customers."""
    connection = get_db_connection()
    cursor = connection.cursor()
    sql = """
    SELECT customerName,contactLastName,contactFirstName FROM `customers` ORDER BY contactLastName LIMIT 5;
    """
    cursor.execute(sql)
    res = cursor.fetchall()
    return res


def get_payments_total_and_average():
    """Return total and average payment amounts."""
    connection = get_db_connection()
    cursor = connection.cursor()
    sql = """
    SELECT SUM(amount) as sum_pyments,AVG(amount) as avg_amount,MIN(amount)as min_amount,MAX(amount)as max_amount FROM `payments`;
    """
    cursor.execute(sql)
    res = cursor.fetchall()
    return res


def get_employees_with_office_phone():
    """Return employees with their office phone numbers."""
    connection = get_db_connection()
    cursor = connection.cursor()
    sql = """
    SELECT employees.firstName,employees.lastName,offices.phone FROM `employees`
    INNER JOIN offices ON(offices.officeCode = employees.officeCode);
    """
    cursor.execute(sql)
    res = cursor.fetchall()
    return res


def get_customers_with_shipping_dates():
    """Return customers with their order shipping dates."""
    connection = get_db_connection()
    cursor = connection.cursor()
    sql = """
    SELECT customers.customerName,orders.shippedDate FROM `customers`
    LEFT JOIN orders ON (customers.customerNumber = orders.customerNumber);
    """
    cursor.execute(sql)
    res = cursor.fetchall()
    return res


def get_customer_quantity_per_order():
    """Return customer name and quantity for each order."""
    connection = get_db_connection()
    cursor = connection.cursor()
    sql = """
    SELECT customers.customerName,orderdetails.quantityOrdered FROM customers
    INNER JOIN orders ON(customers.customerNumber = orders.customerNumber)
    INNER JOIN orderdetails ON (orders.orderNumber = orderdetails.orderNumber)
    ORDER BY customers.customerName;
    """
    cursor.execute(sql)
    res = cursor.fetchall()
    return res


def get_customers_payments_by_lastname_pattern(pattern: str = "son"):
    """Return customers and payments for last names matching pattern."""
    connection = get_db_connection()
    cursor = connection.cursor()
    sql = """
    SELECT customers.customerName,employees.firstName,SUM(payments.amount)as sum_amount FROM `customers`
    INNER JOIN employees ON (customers.salesRepEmployeeNumber = employees.employeeNumber)
    INNER JOIN payments ON (customers.customerNumber = payments.customerNumber)
    WHERE customers.contactFirstName LIKE '%Mu%' or customers.contactFirstName LIKE '%ly%'
    GROUP BY customers.customerName,employees.firstName 
    ORDER BY payments.amount DESC;
    """
    cursor.execute(sql)
    res = cursor.fetchall()
    return res