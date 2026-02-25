# SparkSQL_arrays.ipynb - PySpark Flight Delays Analysis

This README provides a descriptive overview of a PySpark workflow used in Databricks to explore, clean, and analyze flight delay data. The project demonstrates how PySpark DataFrames and Spark SQL can be combined to process public aviation datasets, prepare them for analysis, and derive meaningful insights about flight delay patterns.

---

## Datasets Used

This workflow uses two public datasets made available through the Databricks sample dataset library:

### **1. Flight Departure Delays**
Contains historical flight delay data including:
- Flight date  
- Origin and destination airports  
- Flight distance  
- Delay duration  

### **2. North American Airport Codes**
Contains airport metadata such as:
- IATA code  
- City  
- State  
- Country  

These datasets enable exploration of how flight delays relate to airport characteristics.

---

## Workflow Summary

### **Loading the Data**
The datasets are loaded into PySpark DataFrames using standard Spark CSV and TSV readers. Schema inference is applied where useful to simplify downstream operations.

### **Creating Temporary Views**
Loaded DataFrames are registered as temporary views. This provides flexibility to query the datasets using Spark SQL or DataFrame operations interchangeably.

### **Selecting Relevant Airports**
A filtered subset of airports is identified by intersecting the airport list with airports present in the delay dataset. This ensures the analysis focuses only on airports participating in recorded trips.

### **Data Cleaning and Type Casting**
To support numerical operations, fields like distance and delay are cast to numeric types. A cleaned version of the dataset is stored as a SQL-accessible view for further analysis.

### **Analyzing Delay Patterns**
A route‑specific analysis explores the delays between selected airports on a given date. Unique delay values are aggregated and sorted, showcasing the use of PySpark functions for array creation and ordering.

### **Result Inspection**
The results, including the route and sorted delay values, are displayed for analysis. This output helps interpret the distribution and severity of delays for specific routes.

---

## Technologies Used

- **PySpark** for distributed data processing  
- **Spark SQL** for declarative analysis  
- **Databricks Runtime** for execution  
- **Spark CSV/TSV readers** for file ingestion  
- **Array transformation functions** for grouped delay analysis  

---

## How to Run

1. Open a Databricks Notebook.
2. Attach a running Spark cluster (Spark 3.x recommended).
3. Paste the workflow steps into cells in order.
4. Execute each cell sequentially.
