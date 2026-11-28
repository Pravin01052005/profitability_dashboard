# Power Query ETL Steps

1. **Sales Transactions Table**:
   - Promoted headers, changed data types (Date to Date, Revenue/Cost to Decimal).
   - Removed null rows and filtered out cancelled orders.

2. **Product Master Table**:
   - Merged Category and Sub-Category columns.
   - Cleaned product names (Trim & Clean whitespace).

3. **Regional Targets Table**:
   - Unpivoted monthly target columns into Attribute-Value pairs.
   - Added conditional column for region performance grouping.