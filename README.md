1. Data Preprocessing Project

2. Overview
This project demonstrates the essential steps of preprocessing a tabular dataset using Python, Pandas, and Scikit-learn before applying Machine Learning algorithms.

3. Technologies Used
- Python
- Pandas
- Scikit-learn

4. Features
- Load CSV datasets using Pandas
- Explore data using `head()`, `shape()`, and `info()`
- Detect and handle missing values using Median and Mode
- Detect outliers using the IQR method
- Handle outliers using clipping
- Perform Label Encoding
- Perform One-Hot Encoding
- Split dataset into training and testing sets
- Validate input data with error handling

5. Project Structure
```text
level2-preprocessing/
├── data.csv
├── preprocess.py
├── README.md
```

6. How to Run
1. Install Python.
2. Install required libraries:
   ```bash
   pip install pandas scikit-learn
   ```
3. Keep `data.csv` and `preprocess.py` in the same folder.
4. Run:
   ```bash
   python preprocess.py
   ```

7. Learning Outcome
Learned the fundamentals of preparing tabular data for Machine Learning through cleaning, transformation, validation, and dataset splitting.
