











## Multiple Grouping Columns.

In the previous lesson, you learned to group data by a single column—like analyzing order counts by category. That's useful, but it only gives you a one-dimensional view.

Imagine you're managing a user analytics dashboard for your PHP application. You might want to see not just user activity by country, but user activity by country AND device type. Or in your MySQL database, you might need to analyze order patterns across multiple dimensions—like product category combined with payment method—to spot trends that a single grouping would miss entirely.

Multi-column grouping lets you answer questions like "How does X vary across combinations of A and B?" This reveals patterns and insights that neither dimension alone would show.

##### what each metric means:

Order Count: The number of orders placed.

User Count: The number of unique customers who placed orders.

Revenue: The total value of all orders placed.

Average Order Value: The average amount spent per order.

These are the same metrics from the previous lesson—we're just calculating them for each category within each location now instead of just by category alone.


#### Here's what changes:

We need columns for both location and category to identify each group—not just category alone.

We'll have one row for each combination of location and category. Since we have 4 categories and 2 locations, that gives us 8 rows total (4 × 2).

Look at the table here. Notice how:

US Electronics gets its own row
US Fashion gets its own row
UK Electronics gets its own row
And so on for all combinations
The metric columns (revenue, average order value, etc.) stay the same—we're just calculating them for each location-category pair instead of just each category.


#### Example to set table limit using LIMIT keyword

SELECT *
FROM orders
LIMIT 100;


#### Exercise

 what unique combinations of location and category exist in our data.

 SELECT DISTINCT location,
       category
FROM orders;


the query uses SELECT DISTINCT with both columns (location and category). This returns one row for each unique combination across those columns, helping us predict our final summary structure.

#### Exercise

Here's the multiple-group column

SELECT category, location,
       COUNT(order_id)         AS order_count,
       COUNT(DISTINCT user_id) AS user_count,
       SUM(amount)             AS revenue,
       AVG(amount)             AS avg_amount
FROM orders
GROUP BY category, location;


#### Exercise what is the average trip fare and trip count for each city- note the column is city

SELECT city,
AVG(fare) AS trip_fare,
COUNT(trip_id) AS trip_count,
FROM trips
GROUP BY city

Grouped by city to get one row per city
Used AVG(fare) to calculate the average
Used COUNT(trip_id) to count trips




#### Exercise calculate the same metrics broken down by both city AND ride_type.

But first, let's follow best practice—checking what combinations exist before grouping.

Your task: Write a query to see what unique combinations of city and ride_type exist in the data.


SELECT DISTINCT ride_type, city,
FROM trips;


#### Exercise

 calculated metrics for each combination of city and ride type.


 SELECT ride_type, city,
AVG(fare) AS trip_fare,
COUNT(trip_id) AS trip_count,
FROM trips
GROUP BY ride_type, city;



#### shorthand syntax for GROUP BY

SELECT location,
       category,
       COUNT(order_id)         AS order_count,
       COUNT(DISTINCT user_id) AS user_count,
       SUM(amount)             AS revenue,
       AVG(amount)             AS avg_amount
FROM orders
GROUP BY 1, 2;


--------------------------

### Missing or removing data
SELECT location,
       category,
       COUNT(order_id)         AS order_count,
       COUNT(DISTINCT user_id) AS user_count,
       SUM(amount)             AS revenue,
       AVG(amount)             AS avg_amount
FROM orders_no_grocery_uk
GROUP BY location, category;


------------------------------------

#### sorted the results by average fare in descending order.

SELECT city,
       ride_type,
       AVG(fare)      AS avg_fare,
       COUNT(trip_id) AS trip_count
FROM trips
GROUP BY city, ride_type
ORDER BY avg_fare DESC;


----------------------------


###  sorted within each city? For each city, we want to see the ride types sorted by average fare from highest to lowest.

Your task: Modify the code to sort by city first, then by avg_fare in descending order.


SELECT city,
       ride_type,
       AVG(fare)      AS avg_fare,
       COUNT(trip_id) AS trip_count
FROM trips
GROUP BY city, ride_type
ORDER BY city, avg_fare DESC;

-------------------------
Grouping by Multiple Columns

Multi-column aggregation enables cross-dimensional analysis, answering questions like "How does X vary across combinations of A and B?"
To group by multiple columns, list the grouping columns in both the SELECT clause (to identify groups) and the GROUP BY clause (to define groups), separated by commas.
SELECT grouping_col1,
       grouping_col2,
       COUNT(column_1)          AS metric_1,
       COUNT(DISTINCT column_2) AS metric_2,
       SUM(column_3)            AS metric_3,
       AVG(column_3)            AS metric_4
FROM table_name
GROUP BY grouping_col1, grouping_col2;
Copy
All columns in the SELECT clause that are not used in aggregate functions must be included in the GROUP BY clause.


--------------------

Multi-Column Sorting

We can sort by multiple columns with individual directions for each.
SELECT grouping_col1,
       grouping_col2,
       COUNT(column_1) AS metric_1,
       SUM(column_2)   AS metric_2
FROM table_name
GROUP BY grouping_col1, grouping_col2
ORDER BY grouping_col1 ASC, metric_2 DESC;
Copy
SQL clauses must appear in this order: SELECT → FROM → GROUP BY → ORDER BY.