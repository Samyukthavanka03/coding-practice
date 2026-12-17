select category, count(order_id) as total_orders, min(amount) as min_amount, max(amount) as max_amount
from orders
where status = 'completed'
group by category
order by category;


select city, sum(amount) as revenue from orders
where status = 'completed'
group by city
having revenue>3000
order by revenue desc;


select status, count(order_id) as total_orders, count(distinct(city)) as unique_cities
from orders
group by status;



update orders
set status = 'completed', amount = 4000
where order_id = 104;