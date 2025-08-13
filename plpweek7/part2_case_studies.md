# Part 2: Case Study Analysis (40%)

## Case 1: Biased Hiring Tool

**Scenario:** Amazon’s AI recruiting tool penalized female candidates.

**Source of Bias:**  
- The bias originated from training data that reflected historical hiring patterns favoring men, leading the model to associate male-related terms and experiences with higher suitability.
- Model features may have been correlated with gender (e.g., certain schools, activities, or job titles).
- Lack of fairness constraints during model development.

**Three Fixes to Make the Tool Fairer:**  
1. **Balanced Training Data:** Re-sample or augment the dataset to ensure equal representation of genders.
2. **Feature Selection:** Remove or anonymize features that directly or indirectly encode gender information.
3. **Fairness Constraints:** Integrate fairness-aware algorithms (e.g., adversarial debiasing, reweighing) to penalize biased predictions during training.

**Metrics to Evaluate Fairness Post-Correction:**  
- **Disparate Impact Ratio:** Measures the ratio of favorable outcomes between groups.
- **Equal Opportunity Difference:** Compares true positive rates across groups.
- **Statistical Parity Difference:** Assesses the difference in selection rates between groups.
- **Calibration by Group:** Ensures predicted probabilities are accurate for all groups.

---

## Case 2: Facial Recognition in Policing

**Scenario:** A facial recognition system misidentifies minorities at higher rates.

**Ethical Risks:**  
- **Wrongful Arrests:** Higher misidentification rates can lead to innocent people, especially minorities, being wrongly accused or arrested.
- **Privacy Violations:** Widespread surveillance can infringe on individuals’ privacy rights.
- **Discrimination:** Systematic errors can reinforce existing social biases and inequalities.
- **Loss of Trust:** Public confidence in law enforcement and technology may erode.

**Policies for Responsible Deployment:**  
1. **Mandatory Bias Audits:** Regularly test and report system performance across demographic groups.
2. **Human Oversight:** Require human review and confirmation before acting on AI-generated matches.
3. **Restricted Use:** Limit deployment to serious crimes and prohibit use for minor infractions or mass surveillance.
4. **Transparency:** Publicly disclose system accuracy, limitations, and use cases.
5. **Community Engagement:** Consult affected communities before deployment and address concerns.
6. **Right to Appeal:** Ensure individuals can challenge and appeal AI-driven decisions.