select * from sales;

-- Write a query to calculate the total revenue (total_price) generated across all orders.
select SUM(total_price) AS total_revenue from sales;

-- Find the total revenue generated for each category. Order the results from highest revenue to lowest.
select category, SUM(total_price) as category_revenue from sales group by category order by category_revenue desc;


-- Retrieve all columns for orders where the total_price is greater than $200.
select order_id from sales where total_price > 200;


-- Count how many transactions were made using each payment_method.
select payment_method, count(*) as transaction_count from sales group by payment_method;

-- Calculate the total revenue generated for each month. (Hint: You may need to extract the month from order_date).

select extract(month from order_date) as month, sum(total_price) as monthly_revenue from sales group by extract(month from order_date) order by month;
-- Identify the top 5 customers (customer_id) who have spent the most money in total.

select customer_id, sum(total_price) as total_spend from sales group by customer_id order by total_spend desc limit 5;

-- What is the average total_price for orders in the 'Electronics' category?
select avg(total_price) as average_price
from sales
where category = "Electronics";

-- Find the number of orders where the quantity of items sold was greater than 3.
select count(*) as order_count from sales where quantity > 3;


-- How many unique orders did customer with customer_id = 1005 place?

select count(order_id) as total_orders from sales where customer_id = 1005;

-- List the distinct categories that have at least one item with a unit_price greater than $100.

select DISTINCT category from sales
where unit_price > 100;

-- orders belong to a customer but on different dates

select order_id, order_date
from sales
where customer_id = 1002;

-- month with highest sales

select count(order_id) as order_Count, date_format(order_date , '%Y-%m') as order_month
from sales
group by order_month
order by order_Count desc;

-- customer with highest orders

select count(order_id) as order_count, customer_id
from sales
group by customer_id
order by order_count desc
limit 5;
-- customer id who placed more than 1 order using same payment method

select payment_method, customer_id, count(order_id)
from sales
group by customer_id, payment_method
having count(order_id) > 2
order by count(order_id);
-- Retrieve all columns for orders where the total_price is greater than $200.
select order_id from sales where total_price > 200;

-- month with highest sales
select count(order_id) as order_Count, date_format(order_date , '%Y-%m') as order_month
from sales
group by order_month
order by order_Count desc;

SELECT 
    DATE_FORMAT(order_date, '%Y-%m') AS order_month,
    SUM(total_price) AS total_revenue,
    COUNT(order_id) AS total_orders
FROM sales
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY total_revenue DESC;


