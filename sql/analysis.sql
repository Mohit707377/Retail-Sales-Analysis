SELECT COUNT(*) AS orders, SUM("Sales") AS sales, SUM("Profit") AS profit FROM project_data;
SELECT "Region", SUM("Sales") AS sales FROM project_data GROUP BY "Region" ORDER BY sales DESC;
SELECT "Category", SUM("Profit") AS profit FROM project_data GROUP BY "Category" ORDER BY profit DESC;
SELECT "Product", SUM("Quantity") AS units FROM project_data GROUP BY "Product" ORDER BY units DESC;
SELECT DATE_TRUNC('month', "Order_Date"::date) AS month, SUM("Sales") AS sales FROM project_data GROUP BY 1 ORDER BY 1;
