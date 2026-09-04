# Global Sales Operations & Financial Data Modernization Platform

## 1. Project Objective

This project simulates an enterprise data modernization and migration initiative for a multinational retail organization.

The organization currently relies on siloed legacy data extracts for sales and financial reporting. The objective is to migrate these source datasets into a centralized, structured MySQL analytical platform and provide a trusted reporting layer through Power BI.

The project demonstrates:

- Legacy data assessment
- Data profiling and quality validation
- ETL development using Python and Pandas
- Numerical and anomaly analysis using NumPy
- Relational database modernization using MySQL
- Star-schema dimensional modeling
- Source-to-target data migration
- Data lineage and traceability
- Source-to-target reconciliation
- Advanced SQL analytics
- Power BI semantic modeling and executive reporting

## 2. Business Scenario

The simulated client, GlobalMart International, is a multinational retail organization operating across multiple countries and markets.

Historically, sales and financial information has been maintained across separate source-system extracts. Reporting teams perform manual data preparation and consolidation before producing management reports.

This creates challenges including:

- Repeated customer and product information
- Limited integration between sales and finance data
- Manual reporting processes
- Inconsistent source data structures
- Difficulty performing enterprise-level analysis
- Limited auditability and data lineage
- Lack of a centralized analytical data model

The modernization initiative aims to establish a single analytical source of truth for sales and financial reporting.

## 3. Current-State Architecture

The current environment is represented as a collection of legacy data extracts.

```text
                 LEGACY ENVIRONMENT

        ┌─────────────────────────────┐
        │       Legacy Sales System   │
        └──────────────┬──────────────┘
                       │
                       ▼
                 superstore.csv


        ┌─────────────────────────────┐
        │      Legacy Finance System  │
        └──────────────┬──────────────┘
                       │
                       ▼
                  Finance extracts


        ┌─────────────────────────────┐
        │      Reference Data Sources │
        └──────────────┬──────────────┘
                       │
                       ▼
                Reference extracts
```

For this portfolio project, CSV files represent extracted legacy-system data.

The Kaggle Superstore dataset is treated as a simulated legacy sales-system extract rather than as a real enterprise legacy database.

## 4. Modernization Objectives

The target platform will address the limitations of the legacy environment by:

1. Establishing a standardized staging layer.
2. Separating raw source data from transformed data.
3. Standardizing column names and data types.
4. Applying business-rule validation.
5. Introducing surrogate keys.
6. Separating transactional facts from descriptive dimensions.
7. Establishing primary-key and foreign-key relationships.
8. Adding database constraints and indexes.
9. Maintaining source-system identifiers for traceability.
10. Implementing source-to-target reconciliation.
11. Integrating sales and financial data.
12. Providing a centralized reporting model for Power BI.

## 5. Target Architecture

The modernized architecture will follow a layered approach.

```text
                    SOURCE SYSTEMS
                          │
             ┌────────────┼────────────┐
             │            │            │
             ▼            ▼            ▼
          Sales        Finance      Reference
          Extracts     Extracts       Data
             │            │            │
             └────────────┼────────────┘
                          ▼
                    RAW DATA LAYER
                          │
                          ▼
                 PYTHON / PANDAS ETL
                          │
                 ┌────────┴────────┐
                 │                 │
            Validation       Transformation
                 │                 │
                 └────────┬────────┘
                          ▼
                    MYSQL STAGING
                          │
                          ▼
                 MYSQL DATA WAREHOUSE
                          │
             ┌────────────┼────────────┐
             │            │            │
             ▼            ▼            ▼
        Dimensions      Facts      Reference
             │            │            │
             └────────────┼────────────┘
                          ▼
                    SQL ANALYTICS
                          │
                          ▼
                      POWER BI
                          │
              ┌───────────┼───────────┐
              ▼           ▼           ▼
             CFO        Sales       Finance
          Dashboard    Analysis      Audit
```

## 6. Data Layers

### 6.1 Raw Layer

The raw layer stores the original source extracts without modification.

Example:

```text
data/raw/
    superstore.csv
    budget.csv
    opex.csv
    exchange_rates.csv
```

The raw layer provides:

- Source preservation
- Reproducibility
- Auditability
- Migration traceability

Raw source files will not be modified during ETL processing.

### 6.2 Staging Layer

The staging layer contains standardized source data.

Typical transformations include:

- Column-name standardization
- Data-type conversion
- Date parsing
- Whitespace removal
- Category standardization
- Business-rule validation
- Derived attributes
- Source-system identifier preservation

Example:

```text
Legacy Source          Staging

Customer.ID       →    customer_id
Customer.Name     →    customer_name
Order.Date        →    order_date
Shipping.Cost     →    shipping_cost
Product.ID        →    product_id
```

### 6.3 Core Warehouse Layer

The core layer contains the modernized analytical model.

It will use a star-schema design consisting of:

**Dimensions**

```text
dim_customer
dim_product
dim_date
dim_geography
dim_market
```

**Facts**

```text
fact_sales
fact_opex
fact_budget
```

Additional dimensions may be introduced where required by the final source data and business requirements.

## 7. Sales Fact Table Grain

The grain of `fact_sales` is:

> One row represents one product line within one customer order.

The source profiling identified:

- 51,290 source rows
- 25,035 unique orders
- 51,290 unique Row.ID values

This indicates that an order can contain multiple product-line records.

Therefore, `Order.ID` cannot independently serve as the primary key of the sales fact table.

## 8. Surrogate Keys and Source Identifiers

The modernized warehouse will use surrogate keys for dimensional relationships.

Example:

```text
dim_customer

customer_key
customer_id
customer_name
segment
```

`customer_key` will be the warehouse-generated surrogate key.

`customer_id` will retain the source-system business identifier.

Similarly, the sales fact will retain:

```text
sales_key
source_row_id
```

where:

- `sales_key` = warehouse surrogate key
- `source_row_id` = source-system Row.ID

This enables data lineage and migration auditing.

## 9. Source-to-Target Mapping

Initial sales mapping:

| Source Column | Target Attribute | Transformation |
|---|---|---|
| Category | dim_product.category | Standardize text |
| City | dim_geography.city | Standardize text |
| Country | dim_geography.country | Standardize text |
| Customer.ID | dim_customer.customer_id | Rename and standardize |
| Customer.Name | dim_customer.customer_name | Trim and standardize |
| Discount | fact_sales.discount | Numeric validation |
| Market | dim_market.market | Standardize |
| Order.Date | dim_date.full_date | Convert string to date |
| Order.ID | fact_sales.order_id | Preserve source identifier |
| Order.Priority | fact_sales.order_priority | Standardize |
| Product.ID | dim_product.product_id | Preserve source identifier |
| Product.Name | dim_product.product_name | Standardize |
| Profit | fact_sales.profit | Financial validation |
| Quantity | fact_sales.quantity | Positive-value validation |
| Region | dim_geography.region | Standardize |
| Row.ID | fact_sales.source_row_id | Preserve for lineage |
| Sales | fact_sales.sales | Financial validation |
| Segment | dim_customer.segment | Standardize |
| Ship.Date | fact_sales.ship_date | Convert string to date |
| Ship.Mode | fact_sales.ship_mode | Standardize |
| Shipping.Cost | fact_sales.shipping_cost | Financial validation |
| State | dim_geography.state | Standardize |
| Sub.Category | dim_product.sub_category | Standardize |
| Year | dim_date.year | Derive/validate from date |
| Market2 | dim_market.market_group | Standardize |
| weeknum | dim_date.week_number | Derive/validate from date |

## 10. Data Quality Strategy

The migration will use two levels of data-quality validation.

### Structural Validation

The source profiling stage checks:

- Row count
- Column count
- Data types
- Missing values
- Duplicate rows
- Unique-value counts
- Numerical distributions

Initial profiling results:

```text
Rows:              51,290
Columns:           27
Missing values:    0
Duplicate rows:    0
Unique orders:     25,035
Unique customers:  4,873
Unique products:   10,292
```

### Business-Rule Validation

The ETL pipeline will validate:

```text
Sales >= 0
Quantity > 0
0 <= Discount <= 1
Shipping Cost >= 0
Order Date <= Ship Date
```

Negative profit is considered valid because it represents a loss-making transaction rather than necessarily invalid data.

Master-data consistency will also be checked:

```text
Customer ID → Customer Name
Product ID → Product Name
Customer ID → Segment
```

## 11. Data Transformation Strategy

The Python ETL pipeline will perform:

1. Source ingestion
2. Schema inspection
3. Data-type conversion
4. Column standardization
5. Data-quality validation
6. Duplicate/business-key analysis
7. Master-data consistency checks
8. Derived date attributes
9. Dimension extraction
10. Fact-table preparation
11. Financial calculations
12. Loading into MySQL staging

## 12. Financial Data Integration

The sales source does not contain all required finance information.

Therefore, additional source extracts will be incorporated to simulate separate finance and reference systems.

Potential sources include:

```text
budget.csv
opex.csv
exchange_rates.csv
```

These will enable:

- Budget vs actual analysis
- Operating expense analysis
- Regional financial comparison
- Currency normalization
- Variance analysis
- Financial anomaly detection

## 13. NumPy Analytics

NumPy will be used for vectorized numerical calculations rather than row-by-row Python loops.

Planned applications include:

- Financial ratio calculations
- Margin calculations
- Statistical analysis
- Expense anomaly detection
- Standard deviation analysis
- Threshold-based risk flagging

Anomaly detection will include identifying expense observations significantly above the normal distribution, such as observations exceeding a defined standard-deviation threshold.

## 14. SQL Analytics

The modernized MySQL warehouse will support analytical queries using:

- INNER JOIN
- LEFT JOIN
- GROUP BY
- CASE
- CTEs
- Subqueries
- Window functions
- LAG
- LEAD
- ROW_NUMBER
- RANK
- Aggregate functions
- Date functions

Planned analyses include:

- Revenue by region
- Profitability by product
- Year-over-year growth
- Regional growth
- Customer concentration
- Product performance
- Budget vs actual variance
- Operating expense trends
- Margin analysis

## 15. Database Modernization

The target MySQL database will implement:

### Primary Keys

Every core table will have an appropriate primary key.

### Foreign Keys

Fact tables will reference dimension tables through surrogate keys.

### Constraints

The database will enforce appropriate business and structural constraints.

### Indexes

Indexes will be created on commonly joined and filtered columns.

### Data Types

Financial values will use appropriate fixed-precision numeric types such as:

```text
DECIMAL(15,2)
```

Dates will use:

```text
DATE
```

and identifiers will use appropriate string/integer types.

## 16. Migration Validation and Reconciliation

Migration success will be demonstrated through source-to-target reconciliation.

### Record Count

```text
Source record count
        =
Target fact record count
```

### Sales Reconciliation

```text
SUM(Source Sales)
        =
SUM(Target Sales)
```

### Profit Reconciliation

```text
SUM(Source Profit)
        =
SUM(Target Profit)
```

### Quantity Reconciliation

```text
SUM(Source Quantity)
        =
SUM(Target Quantity)
```

### Referential Integrity

Every foreign key in fact tables must resolve to an existing dimension record.

The migration validation process will produce PASS/FAIL results for these checks.

## 17. Power BI Reporting Layer

Power BI will connect to the modernized MySQL warehouse.

The semantic model will use the star schema created in the warehouse.

### Page 1 — CFO Command Center

Planned KPIs:

- Revenue
- Profit
- Profit Margin
- Operating Expenses
- EBITDA proxy
- Budget Variance
- Year-over-Year Growth

### Page 2 — Sales Performance

Planned analysis:

- Regional revenue
- Market performance
- Product performance
- Customer segments
- Top customers
- Customer concentration
- Profitability

### Page 3 — Financial Variance Audit

Planned analysis:

- Budget vs Actual
- Department expenses
- Regional expenses
- Variance amount
- Variance percentage
- Expense anomaly flags

## 18. Technology Responsibilities

| Technology | Responsibility |
|---|---|
| Python | ETL orchestration and automation |
| Pandas | Data ingestion, profiling, cleansing and transformation |
| NumPy | Vectorized numerical and statistical calculations |
| MySQL | Staging, storage and dimensional warehouse |
| SQL | Data transformation, validation and analytics |
| Power BI | Semantic modeling and executive reporting |
| DAX | Business measures and time intelligence |
| Git/GitHub | Version control and project documentation |

## 19. Migration Success Criteria

The migration will be considered successful when:

- Source data has been profiled.
- Data-quality rules have been implemented.
- Source data has been transformed into standardized staging data.
- Target MySQL tables have been created.
- Dimension and fact tables have been populated.
- Primary and foreign-key relationships are valid.
- Source-to-target record counts reconcile.
- Key financial measures reconcile.
- SQL analytical queries execute successfully.
- Power BI can consume the modernized model.
- Executive dashboards provide actionable business insights.

## 20. Key Consulting and Data Modernization Skills Demonstrated

This project demonstrates the ability to:

- Assess legacy data sources
- Define migration requirements
- Design source-to-target mappings
- Identify data-quality risks
- Develop ETL pipelines
- Modernize flat-file structures
- Design dimensional data models
- Implement relational database constraints
- Perform migration reconciliation
- Maintain source-system traceability
- Develop analytical SQL
- Build executive BI reporting
- Translate technical data into business insights
