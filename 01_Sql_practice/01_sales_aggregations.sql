create table orders(order_id int primary key, 
                    customer_name varchar(50), 
                    city varchar(50),
                    category varchar(50),
                    amount decimal(10,2), 
                    status varchar(20));
Insert into orders VALUES
(101, 'Rahul', 'Hyd', 'Books', 200, 'completed'),
(102, 'Smrithi', 'Delhi', 'Electronics', 5633, 'completed'),
(103, 'Samatha', 'Chennai', 'Makeup', 2000, 'completed'),
(104, 'Aarav', 'Banglore', 'Clothes', 3839, 'pending'),
(105, 'Samyuktha', 'Hyd', 'Clothes', 4000, 'completed'),
(106, 'Srujan', 'Banglore', 'Electronics', 2334, 'completed'),
(107, 'Raghu', 'Chennai', 'Books', 1000, 'completed'),
(108, 'Varun', 'Delhi', 'clothes', 833, 'pending'),
(109, 'Jaswin', 'Hyd', 'Electronics', 2888, 'completed'),
(110, 'Deepu', 'Delhi', 'Books', 500, 'completed');


select customer_name, city
from orders
where amount>=50 and city = 'Chennai'
order by amount desc;


select city, count(order_id) as total_count, AVG(amount) as total_avg
from orders
where status = 'Completed'
group by city;


select city, count(order_id) as total_count, sum(amount) as total_sum, AVG(amount) as total_avg
from orders
where status = 'completed'
group by city
ORDER by total_sum desc
limit 3;