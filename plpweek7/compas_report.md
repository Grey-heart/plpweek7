## COMPAS Recidivism Dataset Bias Audit Report

We analyzed the COMPAS dataset using IBM’s AI Fairness 360 toolkit to assess racial bias in risk scores. The focus was on disparity in false positive rates (FPR) between African-American and Caucasian defendants.

**Findings:**  
The audit revealed a significantly higher FPR for African-American defendants compared to Caucasians. This means African-Americans are more likely to be incorrectly predicted as high risk for recidivism, potentially leading to unjust outcomes such as harsher sentencing or denial of parole.

**Visualization:**  
A bar chart (see `compas_fpr.png`) illustrates the disparity, confirming that the COMPAS model exhibits racial bias.

**Remediation Steps:**  
1. **Preprocessing:** Apply reweighing techniques to balance the dataset and reduce bias before model training.
2. **Algorithmic Fairness:** Use fairness-aware algorithms that incorporate constraints to minimize disparate impact.
3. **Continuous Monitoring:** Regularly audit model outcomes using fairness metrics and update the model as needed.
4. **Transparency:** Clearly communicate model limitations and bias risks to stakeholders.

**Conclusion:**  
Bias in risk assessment tools like COMPAS can perpetuate systemic inequalities. By implementing bias mitigation strategies and monitoring fairness metrics, we can work towards more equitable AI systems in criminal justice.