Duplicate Listing Finder

1. Project Overview

Duplicate Listing Finder is a Python-based application that identifies and groups product listings that belong to the same product.

 2. Objectives

Read product listings from a CSV file.
mpare product titles to identify similar products.
Group listings that belong to the same product.
Assign a unique group ID to each product group.
Calculate confidence scores for duplicate groups.
Report the total number of distinct products and duplicate groups.

3. Technologies Used

Python,Pandas, RapidFuzz, Streamlit



4. Working Process

1. Upload the product listings CSV file.
2. Select the column containing product titles.
3. Normalize titles by converting them to lowercase
4. Extract important product specifications.
5. Compare product titles using RapidFuzz.
6. Group listings when their similarity scores meet the selected threshold and their extracted specifications do not conflict.
7. Assign a unique group ID to each product group.
8. Calculate confidence scores for groups containing multiple listings.
9. Generate a final report.

5. Output

The application reports:

- **Total Listings:** Number of listings processed.
- **Distinct Products:** Number of product groups identified.
- **Duplicate Groups:** Number of groups containing more than one listing.
- **Average Matching Confidence:** Average similarity score across duplicate groups.

The final CSV report includes the original listing details, group ID, group size, duplicate status, and confidence score.

## 7. Installation and Execution

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Application

```bash
python -m streamlit run app.py
```

### Step 3: Use the Application

- Upload the product listings CSV file.
- Select the product title column.
- Choose a matching threshold.
- Click the Find Duplicate Products button.
- View the results and download the final report.

## 8. Scalability Design Note

To support 20 million listings and 100,000 new listings every day, the matching system can be improved using the following approaches:

1. **Data Normalization:** Standardize product titles and important attributes before comparison.
2. **Blocking:** Divide listings into smaller candidate groups using brand, category, and model information to avoid comparing every listing with every other listing.
3. **Efficient Matching:** Use indexed candidate retrieval and optimized similarity calculations to reduce processing time.
4. **Distributed Processing:** Process large groups of listings across multiple workers.
5. **Incremental Updates:** Compare new listings against relevant existing product groups instead of processing the complete dataset every day.
6. **Accuracy Monitoring:** Test matching results regularly using verified examples and adjust matching thresholds to reduce incorrect groupings.

