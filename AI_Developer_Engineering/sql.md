# SQL 

SQLto interact with MySQL databases for your backend applications. That's exactly what SQL excels at—storing, retrieving, and managing data that powers your PHP applications.

## DATABASE

A database is a system for managing data that allows us to store data reliably, retrieve information efficiently, and manipulate data systematically

Databases power web, mobile and other applications, as well as data analysis and reporting.

A database is a system for managing data that allows us to:

Store data reliably—keeping information safe and organized

Retrieve information efficiently—finding exactly what we need quickly

Manipulate data systematically—updating, deleting, or changing data in controlled ways

For your PHP applications, this means you can store user accounts, product details, or any application data in a MySQL database, then use SQL to work with that data whenever you need it.


Databases power nearly all the applications we use daily. They serve as the backbone for websites, mobile apps, and software systems by storing all the data they need to function and making it accessible when needed.

For example, in your PHP backend work, when a user logs into a web application you've built, the database stores their username, password, preferences, and activity history. When they submit a form or make a purchase, that data gets saved to the database and can be retrieved instantly whenever needed.


The most popular kind of database is a relational database. In a relational database, data is organized into tables. Each table represents a specific type of entity or event.

For our e-commerce company, the database typically consists of tables for:

products—holding information about products available for sale

customers—holding information about registered users

orders—holding information about customer purchases

order_items—holding information about individual products in each order

In your PHP backend work, you might have similar tables—perhaps users for account information, sessions for login tracking, or posts for user-generated content.


## TABLE

products table containing information about all the products available for sale in our e-commerce store.

Tables are composed of rows and columns.

Each row represents a single entity or event and contains all the information about that entity. For example, the highlighted row here represents one product—the Wireless Bluetooth Headphones—with all its details like price, brand, and rating.

In your PHP backend work, if you have a users table, each row would represent one user with all their information like username, email, and registration date.

A row is sometimes called a "record" or "observation."


### Column Selection

Each column represents a specific attribute or property of the entity represented by the table and has a descriptive name.


We use SELECT to specify which columns to retrieve and FROM to specify the table to retrieve from.
SELECT column_1: selects one column
SELECT column_1, column_2: selects multiple columns
SELECT *: selects all columns

For example, the highlighted column here is product_name—it shows the name attribute for each product in our table.

In your users table, you might have columns like email, password_hash, or created_at—each representing a specific property of the user.

A column is sometimes called a "field" or "attribute."


SELECT column_1,
       column_2
FROM table_1;


### Data Organization

Data in a database is organized into tables with rows and columns.
Rows represent individual entities or events.
Columns represent specific attributes or properties.


----------------------

SELECT * tells SQL to retrieve all columns from the table. The * is a wildcard meaning "everything."

FROM products specifies which table to get the data from—in this case, the products table.

; is the statement terminator. It tells SQL you're done with your command.

This entire piece of code is called a SQL Query, and the commands SELECT and FROM are called SQL keywords.

----------------------------

### ORDER BY

We use ORDER BY to sort rows by a specific column.
ORDER BY column_1: Ascending order (lowest to highest A-Z, 0-9)
ORDER BY rating DESC: Descending order (highest to lowest Z-A, 9-0)



### ROW LIMITING


We use LIMIT to restrict the number of rows returned by a query.
LIMIT is placed at the end of the query and returns the first N rows produced by the query.
Limiting is an essential practice because it prevents slow, expensive queries and protects against mistakes that might return far more data than expected.


### Temporary Results

The original database remains unchanged when you run SELECT queries.

Query results are temporary snapshots of the data. To keep results for later use, you must save them to your computer or cloud storage.


### Here's how it works: ORDER BY rating sorts the results by the rating column in ascending order (lowest to highest by default).

SELECT id,
       name,
       rating
FROM products
ORDER BY rating DESC;

we add DESC after the column name to sort in descending order (highest to lowest).

So ORDER BY rating DESC tells SQL: "Sort by the rating column, but put the highest values first."

For your PHP work with MySQL, you'd use this same approach to show things like the most recent user logins or highest transaction amounts first.

SELECT order_id,
       total_amount,
       status
FROM orders

ORDER BY total_amount;


--------------------------------


Restrict the number of rows returned to just the first 10.  getting the first 10 rows will give us exactly what we need—the top 10 highest-rated products.

SELECT id,
       name,
       rating
FROM products
ORDER BY rating DESC
LIMIT 10;

LIMIT is so important: If a query returns many rows, it can be slow and expensive (cloud databases charge by data volume). Using LIMIT is good practice even when you expect few results—


--------------------
 retrieves the top 5 highest value orders by sorting total_amount in descending order and limiting to 5 rows. You can see the highest amounts (159.97, 149.99, 129.98...) at the top.

 SELECT order_id,
       total_amount,
       status
FROM orders 
ORDER BY  total_amount DESC
LIMIT 5;


----------------------------------------


 shows the 5 lowest value orders—you can see the smallest amounts (19.99, 22.99, 24.99...) at the top.

Great work! You've successfully completed this task. Here are the key takeaways:

ORDER BY column sorts ascending (lowest to highest)
ORDER BY column DESC sorts descending (highest to lowest)
LIMIT N restricts results to N rows


SELECT order_id,
       total_amount,
       status
FROM orders 
ORDER BY  total_amount 
LIMIT 5;


### DISTINCT KEYWORD

We need a way to see just the unique categories without the repetition.

That's where the DISTINCT keyword comes in

 The DISTINCT keyword is placed immediately after SELECT
• It identifies and returns only the unique values from the category column
• All duplicates are automatically removed from the results

SELECT DISTINCT category
FROM products;

--------------------

### Here's how we rename the column using the AS keyword.

SELECT DISTINCT category AS unique_categories
FROM products;


• The AS keyword assigns a new display name to the column that comes before it
• The alias (unique_categories) appears in your results but doesn't change the actual column name in the database
• You can use this with any column to make your results more readable

So in this query, category AS unique_categories means "select the category column and display it with the name unique_categories."


---------------------------------

when creating aliases, you want to make sure they're effective and professional. Here are the key guidelines:

1. Descriptive: Clearly indicate what the data represents (like unique_categories instead of just uc)

2. Valid: Use only letters, numbers, and underscores—no spaces or special characters

3. Readable: Use lowercase with underscores between words for readability (this is called snake_case convention)

So unique_categories is much better than UniqueCategories or unique-categories or UC.


SELECT DISTINCT city AS customer_cities
FROM customers;

### Client-Server Architecture

Database servers store and manage databases, while database clients connect to servers and send queries.
Multiple users can connect simultaneously to the same database server through various types of clients including web applications and desktop software

Client-server architecture—and it's how you interact with MySQL from your PHP applications.


When you work with MySQL, there are two systems involved:

1. Database Server: The computer that stores and runs your MySQL database

2. Database Client: The software on your computer that lets you connect to the database, write SQL queries, send them to run, and see the results

This diagram shows how multiple clients can connect to the same database server simultaneously. Each sees the same data (unless permissions differ).


#### To write and run SQL queries with MySQL, you need a SQL client. They come in different forms:

Web Applications: Browser-based tools like phpMyAdmin (very popular with MySQL) or cloud-based consoles. Easy to start, nothing to install.

Desktop Applications: Software you install on your computer like MySQL Workbench (the official MySQL client), DBeaver, TablePlus, or DataGrip. These provide powerful interfaces for writing and running queries.

The SQL you write is exactly the same regardless of which client you use!


### different between database server and database client

Key takeaways:

• Database servers store data and process queries—they do the heavy computational work
• Database clients connect to servers, send queries, and display results—they're your interface


#### Understand how databases are organized and how to interact with them
• Write queries to retrieve, filter, sort, and limit data
• Find unique values and create professional column aliases


# Core SQL operations—summarizing, filtering, sorting, and transforming

Analyzing user patterns, generating reports, and optimizing complex queries 


### data aggregation—

your first major data manipulation operation. Instead of looking at individual rows, you'll summarize entire datasets into meaningful insights.

Aggregation lets you answer questions like: How many users signed up this month? What's the average order value? Which features are most used?

 LIMIT is particularly useful when exploring unfamiliar datasets or testing queries on large tables—you avoid waiting for thousands of rows to load.


 ##  SUM() function.
 calculate total revenue using the SUM() function.

 To calculate total revenue, we need to sum all values in the amount column—just like using a SUM formula in Excel.

We'll apply the SUM operation to the amount column, and the output will be a single numerical value: our total revenue.

SELECT SUM(amount)
FROM orders;


### SQL function

In SQL, operations on data are performed using functions. Every function has three key components:

1. Name: Identifies the operation, like SUM
2. Inputs: The data to operate on, placed inside () after the function name—for example, SUM(amount) operates on the amount column
3. Output: The result after performing the operation—SUM(amount) returns the total

A function is like a tool that takes some data as input, performs a specific operation on it, and returns a result.

For example, SUM(amount) takes the amount column as input, adds up all the values, and returns the total.

Just like in PHP where you might use strlen($string) to get the length of a string, SQL functions follow the same pattern: name, input in parentheses, output.


SELECT SUM(amount) AS total_revenue
FROM orders;

AS total_revenue assigns a temporary name (alias) to the output column

--------------------------------------------


When creating aliases, follow these guidelines for effective column names:

Valid: Use only letters, numbers, and underscores
Descriptive: Clearly indicate what the data represents
Readable: Use lowercase with underscores between words (called snake_case)
For example, in your backend work:

total_revenue instead of rev or TotalRevenue
active_users instead of au or ActiveUsers

--------------------------------------------


selected all columns from the trips table and limited the output to 10 rows.

SELECT *
FROM trips
LIMIT 10;


Calculated the total distance and given it a clear, meaningful name: distance_travelled.

SELECT SUM(distance) AS distance_travelled
FROM trips;




--------------------------

 Summary operations transform a column of values into a single representative value. Common operations include sum, average, minimum, maximum, and count.

Back to our e-commerce scenario: In addition to total revenue, we also want to know:

What's the smallest order amount?
What's the largest order amount?
What's the average order amount?


calculated the smallest order amount: 60.01.

SELECT MIN(amount) AS minimum_amount
FROM orders;

SELECT AVG(amount) AS average_amount
FROM orders;
------------------------------------------


### COUNT() function

how to calculate the total number of orders using the COUNT() function.

SELECT COUNT(order_id) AS order_count
FROM orders;


#### COUNT(DISTINCT user_id) will count each user only once, giving us the true number of unique users who placed orders

SELECT COUNT(DISTINCT user_id) AS user_count
FROM orders;


COUNT(DISTINCT user_id) eliminates duplicate values before counting:

DISTINCT identifies all unique user IDs first
Then COUNT returns the number of distinct values


Example - successfully calculated the total number of trips: 1,640.

SELECT COUNT(DISTINCT trip_id) AS trip_total
FROM trips


#### Calculate all four metrics together

SELECT COUNT(order_id)         AS order_count,
       COUNT(DISTINCT user_id) AS user_count,
       SUM(amount)             AS revenue,
       AVG(amount)             AS avg_amount
FROM orders;



SELECT COUNT(DISTINCT trip_id) AS total_trips,
       COUNT(DISTINCT rider_id) AS rider_count,
       COUNT(DISTINCT driver_id) AS unique_drivers,
       AVG(fare) AS avgerage_fare,
       SUM(fare)  AS total_far
FROM trips;


##### SUMMARY

A SQL query retrieves data from a database using the SELECT and FROM keywords.

Summarizing Data in SQL

To apply summary operations in SQL, use aggregate functions within a SELECT statement:


Data Aggregation

Data aggregation is the operation of summarizing data by applying functions (like SUM, AVG, COUNT) to columns to produce single values.
Data aggregation reveals insights and patterns that are difficult to recognize by examining raw data alone.


## grouped aggregation lets you break down those same metrics by category. Instead of just knowing total revenue, you can see revenue per product type, per user segment, or per region.

For your MySQL databases, this means you can analyze user patterns across different groups, generate segment-specific reports, and spot trends that would be invisible in overall totals. It's one of the most powerful techniques for turning raw data into actionable insights.