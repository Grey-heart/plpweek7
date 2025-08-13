import pandas as pd
import matplotlib.pyplot as plt
from aif360.datasets import CompasDataset
from aif360.metrics import ClassificationMetric
from sklearn.linear_model import LogisticRegression

# Load COMPAS dataset
dataset = CompasDataset()

# Split data
train, test = dataset.split([0.7], shuffle=True)

# Train a simple classifier
X_train = train.features
y_train = train.labels.ravel()
X_test = test.features
y_test = test.labels.ravel()

clf = LogisticRegression(max_iter=1000)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)

# Create AIF360 metric objects
test_pred = test.copy()
test_pred.labels = y_pred

metric = ClassificationMetric(test, test_pred,
                             unprivileged_groups=[{'race': 0}],
                             privileged_groups=[{'race': 1}])

# False positive rates
fpr_unpriv = metric.false_positive_rate(privileged=False)
fpr_priv = metric.false_positive_rate(privileged=True)

# Visualization
plt.bar(['African-American', 'Caucasian'], [fpr_unpriv, fpr_priv])
plt.ylabel('False Positive Rate')
plt.title('COMPAS False Positive Rate by Race')
plt.savefig('compas_fpr.png')
plt.show()