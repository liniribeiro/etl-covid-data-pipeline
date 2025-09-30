"""
Outlier detection examples
"""

from scipy import stats

def zscore(df, column='values'):
    """
    A classic way to identify outliers is using the Z-score.
    Values with a Z-score greater than 3 or less than -3 are usually considered outliers.
    """
    # Calculate Z-scores
    df['z_score'] = stats.zscore(df[column])

    # Identify outliers
    outliers = df[abs(df['z_score']) > 3]
    print(outliers)

def iqr(df, column='values'):
    """
    The IQR (Interquartile Range) is another popular method to detect outliers.
    It helps us determine the boundaries within which most of the data lies.
    """
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    # Define bounds for outliers
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    # Identify outliers
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    print(outliers)

def boxplot(df, column='values'):
    """
    Box plots are a great way to visualize the distribution of data and identify outliers.
    Points that fall outside the whiskers of the box plot are considered outliers.
    """
    import matplotlib.pyplot as plt

    plt.boxplot(df[column])
    plt.title('Box plot for Outlier Detection')
    plt.ylabel(column)
    plt.show()

def isolation_forest(df, column='values'):
    """
    Isolation Forest is an advanced machine learning algorithm specifically designed for anomaly detection.
    It works by isolating observations in the data, making it effective for identifying outliers.
    """
    from sklearn.ensemble import IsolationForest

    # Reshape data for the model
    X = df[[column]]

    # Create and fit the model
    iso_forest = IsolationForest(contamination=0.05)  # Adjust contamination as needed
    df['anomaly'] = iso_forest.fit_predict(X)

    # Identify outliers
    outliers = df[df['anomaly'] == -1]
    print(outliers)

def dbscan(df, column='values'):
    """
    DBSCAN (Density-Based Spatial Clustering of Applications with Noise) is a clustering algorithm that can also be used for outlier detection.
    Points that do not belong to any cluster are considered outliers.
    """
    from sklearn.cluster import DBSCAN
    import numpy as np

    # Reshape data for the model
    X = df[[column]].values

    # Create and fit the model
    dbscan = DBSCAN(eps=0.5, min_samples=5)  # Adjust parameters as needed
    df['cluster'] = dbscan.fit_predict(X)

    # Identify outliers (points labeled as -1)
    outliers = df[df['cluster'] == -1]
    print(outliers)

def lof(df, column='values'):
    """
    Local Outlier Factor (LOF) is another density-based method for identifying outliers.
    It compares the local density of a point to the local densities of its neighbors.
    Points with a significantly lower density than their neighbors are considered outliers.
    """
    from sklearn.neighbors import LocalOutlierFactor

    # Reshape data for the model
    X = df[[column]]

    # Create and fit the model
    lof = LocalOutlierFactor(n_neighbors=20, contamination=0.05)  # Adjust parameters as needed
    df['lof'] = lof.fit_predict(X)

    # Identify outliers (points labeled as -1)
    outliers = df[df['lof'] == -1]
    print(outliers)