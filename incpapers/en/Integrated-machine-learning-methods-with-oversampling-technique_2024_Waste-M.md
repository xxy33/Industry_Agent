## Page 1

Integrated machine learning methods with oversampling technique for regional suitability prediction of waste-to-energy incineration projects

Yali Hou\textsuperscript{a}, Qunwei Wang\textsuperscript{b}, Kai Zhou\textsuperscript{a}, Ling Zhang\textsuperscript{b,c}, Tao Tan\textsuperscript{d, *}

\textsuperscript{a} College of Information Engineering, Nanjing Xiaozhuang University, Nanjing 211171, China
\textsuperscript{b} College of Economics and Management, Nanjing University of Aeronautics and Astronautics, Nanjing 211106, China
\textsuperscript{c} Research Centre for Soft Energy Science, Nanjing University of Aeronautics and Astronautics, Nanjing 211106, China
\textsuperscript{d} College of Public Administration, Nanjing Agricultural University, Nanjing 210095, China

ABSTRACT

China’s tiered strategy to enhance county-level waste incineration for energy aligns with the sustainable development goals (SDGs), emphasizing the need for comprehensive assessments of waste-to-energy (WtE) plant suitability. Traditional assessment methodologies face challenges, particularly in suggesting innovative site alternatives, adapting to new data sets, and their dependence on strict assumptions. This study introduced enhancements in three pivotal dimensions. Methodologically, it leverages data-driven machine learning (ML) approaches to capture the complex relationships essential for site selection, reducing dependency on strict assumptions. In terms of predictive performance, the integration of oversampling with stacked ensemble models enhances the diversity and generalizability of ML models. The area under curve (AUC) scores from four ML models, enhanced by the oversampled dataset, demonstrated significant improvements compared to the original dataset. The stacking model excelled, achieving a score of 92%. It also led in overall Precision and Recall, reaching 85.2% and 85.08% respectively. Nevertheless, a noticeable discrepancy existed in Precision and Recall for positive classes. The stacking model topped Precision scores at 83.1%, followed by eXtreme Gradient Boosting (XGBoost) (82.61%). In terms of Recall, XGBoost recorded the lowest at 85.07%, while the other three classifiers all marked 88.06%. From an industry applicability standpoint, the stacking model provides innovative location alternatives and demonstrates adaptability in Hunan province, offering a reusable tool for WtE location. In conclusion, this study not only enhances the methodological aspects of WtE site selection but also provides practical and adaptable solutions, contributing positively to sustainable waste management practices.

1. Introduction

Aligned with the sustainable development goals (SDGs), which advocate for reduction, recycling, and reuse, municipal solid waste (MSW) management has emerged as a critical sustainability issue (Soltanian et al., 2022). MSW is composed of food waste, paper, plastic, metal, glass, textiles, wood, rubber, leather, and other materials. With the rapid development of economy and urbanization in recent years, the generation of MSW has been increasing at an alarming rate (Zhou and Zhang, 2022). In 2020, China generated 235.12 million metric tons of MSW, marking a 10% annual growth rate that exceeded the global average of 8.4% (Kurniawan et al., 2022). This has resulted in numerous environmental and public health challenges for China.

MSW utilization for recycling is important for transforming the linear economy model into a circular one (Hoang et al., 2022). One viable solution to address this growing concern is the implementation of waste-to-energy (WtE) technologies (Gafti et al., 2023), including landfill and incineration (Cui et al., 2020; Yazdani et al., 2020). Although landfills harness methane for power generation, they utilize extensive land and potentially contaminate groundwater. On the other hand, incineration plays a crucial role in alleviating the pressure on landfills, reducing greenhouse gas emissions, and generating renewable energy (Istrate et al., 2021; Luo et al., 2020). As a clean and efficient method for waste disposal, incineration not only reduces the volume of waste by up to 90%, but also recovers valuable resources such as metals and energy in the form of electricity and heat (Zhao et al., 2021). WtE incineration projects offer more significant economic, social, and environmental benefits compared to landfill disposal (Pan et al., 2023). Yet, it requires

* Corresponding author.
E-mail address: tantaoo@njau.edu.cn (T. Tan).

https://doi.org/10.1016/j.wasman.2023.12.006
Received 16 September 2023; Received in revised form 12 November 2023; Accepted 4 December 2023
Available online 8 December 2023
0956-053X/© 2023 Elsevier Ltd. All rights reserved.

## Page 2

sophisticated technology and has high upfront construction costs. Consequently, investments in incineration power plants necessitate careful consideration.

With swift economic advancement and the progression of urbanization, land resources are becoming increasingly scarce, while energy shortages are garnering heightened attention. Driven by industrial policies, the waste incineration treatment capacity in China has exhibited an exponential growth since 2002. As of January 7th, 2022, the WtE incineration capacity in China has reached 777,900 tons per day (NBS, 2023). However, in county-level cities, the incineration capacity is only 46,986 tons per day. Although the construction of urban domestic WtE incineration facilities is nearing saturation, there is a significant imbalance in waste disposal capacity distribution across county-level regions (Wang et al., 2019), leaving considerable room for the development of WtE incineration projects in counties. On November 28, 2022, National Development and Reform Commission (NDRC) outlined a shift in MSW management from landfill to incineration, along with its expansion into county-level jurisdictions (NDRC, 2023). However, due to socioeconomic and environmental disparities, as well as the uneven volumes of waste collection (see Fig. 1), NDRC has enacted a tiered strategy for incineration projects. This study recognizes the critical necessity for accuracy in development projects and endeavors to offer a comprehensive evaluation framework for determining the appropriateness of incineration facility locations. It is crucial for harmonizing the public's demand for a clean and healthy environment with the industry's pursuit of sustainable and economically viable waste management strategies.

To assess the regional suitability for WtE plants, mathematical optimization (MO) and multi-criteria decision-making (MCDM) serve as widely-adopted approaches. These models often blend economic to guide decisions. To achieve economically sustainable site selection for WtE plants, key considerations include penalty cost functions (Hrabec et al., 2020), expenditure, and operational income. However, the suitability assessment for WtE plants is additionally shaped by a multifaceted array of factors, encompassing regional economic development, land availability, population density, and air quality considerations. As the number of these variables swells, the model becomes exponentially intricate.

MCDM is a widely applied method for power plant site selection, which involves the evaluation and comparison of various alternative locations based on multiple criteria (Abushammala et al., 2022; Torkayesh et al., 2022). With regard to the suitability assessment for WtE plants, the most widely used MCDM methods include analytic hierarchy process (AHP) (Doorga et al., 2022; Silva et al., 2022), analytic network process (ANP), and technique for order of preference by similarity to ideal solution (TOPSIS). AHP structures complex problems hierarchically, using pairwise comparisons to assign criterion weights (Lu et al., 2019). For instance, the AHP is utilized to pinpoint the most pertinent criteria essential for determining the optimal site for a WtE plant, taking into consideration a variety of factors including social, legal, and environmental aspects (Silva et al., 2022). Its limitations in cognitive consistency are addressed by fuzzy AHP (Thanh, 2022). The stratified fuzzy MCDM approach is suitable for addressing different states of events, uncertain data, and sustainable choice selection (Kang et al., 2023). ANP, unlike AHP, considers interdependent criteria, making it more applicable for complex decisions like power plant siting (Gao et al., 2021). For judicious site selection of the WtE plant, ANP is used to determine the influence grades of criterias and calculate the weights (Meng et al., 2023). TOPSIS complements AHP and ANP by ranking alternatives based on their proximity to ideal and worst-case scenarios (Luo et al., 2020).

Compared with MO and MCDM, machine learning (ML) can automatically identify patterns and relationships within the data, providing advantages in adaptability, scalability, automation, non-linearity, and robustness. Therefore, ML can determine the weights based on data and algorithms, and propose new locations without the need for alternatives. ML techniques have been extensively applied across various sectors, encompassing protein science and engineering (Dixit et al., 2023), biomass energy (Elmaz et al., 2020; Shahsavar et al., 2021), biochar-based carbon dioxide sequestration systems (Cheng et al., 2020), MSW (Magazzino et al., 2020; Wang et al., 2019), and bioprocessing industry (Mondal et al., 2023). Neural networks, Bayesian networks, decision trees, and multivariate regression have been successfully employed for biowaste remediation and valorization (Aniza et al., 2023). ML can also optimize bioprocesses for converting food waste into valuable products and chemicals, bolstering environmental sustainability and food security (Said et al., 2023). In power plant siting, ML was utilized to assess suitability of WtE facilities (Al-Ruzouq et al., 2022) and to refine the placement of solar photovoltaic power plants, substantially improving clean energy site selection (Sun et al., 2023).

The existing literature provides an extensive theoretical foundation and assessment models for WtE suitability analysis. However, MO and MCDM suffer from rigid assumptions and confine decision-making to preset alternatives. They also may lack adaptability to new data, requiring manual fine-tuning. While ML holds potential in the site selection for WtE plants, it has not yet established clear criteria for WtE suitability, nor has it delved into the analysis of false positive and false negative rates. Table 1 encapsulates the progress and gap in WtE plant site selection within the realm of typical studies.

To address the current challenges, this study aims to enhance the

Fig. 1. Provincial waste collection volumes and the top five provinces with the most cumulative power generation from waste incineration by 2022.

## Page 3

Table 1

| Reference | Method | Progress | Gap |
|------------|--------|----------|-----|
| (Hrabec et al., 2020) | MO | -Ensure model's correctness. -Verifiability. | -Limited by assumptions. -Lack adaptability. -Difficult to model complex multi-criteria relationships. |
| (Silva et al., 2022) | AHP | -Handle multiple criteria and factors. -Help in prioritizing the factors based on their importance. | -Rely on expert judgment. -Consistency in pairwise comparisons can be challenging. |
| (Gao et al., 2021) | ANP | -Accommodate complex. Interdependencies. -Offer greater flexibility in modeling various types of relationships. | -Complexity. -Difficulty in Consistency. |
| (Luo et al., 2020) | TOPSIS | -Sorting of alternative solutions. | -Subjective determination of weights. -Prior identification of the best and worst scenarios. |
| (Al-Ruzouq et al., 2022) | ML | -Utilizing ML to unearth patterns within the data. -Avoid the subjectivity in setting weights. | -Lack of well-established criteria for WE site suitability. -Lack of Precision and Recall analysis for specific categories. |

suitability assessment for incineration projects through a threefold approach. Methodologically, it adopts data-driven ML methods, reducing reliance on rigid assumptions and better capturing the complex dynamics of project siting. In terms of predictive performance, a stacked model integrated with oversampling is employed to improve model performance and minimize overfitting, complemented by a detailed analysis of false positives and false negative rates for more precise evaluations. From an industry perspective, these ML models present innovative site selection alternatives and show adaptability for new evaluative contexts. They serve as reusable tools that can significantly streamline the site selection process.

2. Materials and methods

2.1. Data collection

The regional suitability of incineration power generation is examined from the vantage points of socio-economic, environmental, and geography levels. The criteria encompass gross regional product (GRP), local financial revenue (LFR), population size (PS), land area (LA), fine particulate matter (PM2.5) concentrations, and latitude. Economic and social data are procured from the CEInet statistics database (CESD, 2023), while other information is gathered from the National Meteorological Science Data Center (MSDC, 2023).

In 2022, China's waste incineration produced 126.8 billion kWh, mainly in Guangdong, Zhejiang, Shandong, Jiangsu, and Hebei (NBS, 2023), as illustrated in Fig. 1. Therefore, 218 counties in these five provinces with incineration projects are labeled as positive samples.

2.2. Methodology

The research treats incineration suitability as binary classification, using data from successful projects as positives. It presents a new stacking method for county-level assessment, correcting data imbalances with synthetic oversampling and comparing stack performance to other models, illustrated in Fig. 2 (a).

2.2.1. Over sampling technique

In the incineration project suitability model, a minor sample imbalance risks classifier bias. Support vector machine synthetic minority oversampling technique (SVMSMOTE), using SVM to oversample, mitigates this by generating synthetic positives near the SVM-defined classification boundary to ensure maximum class separation, as follows (Aslam et al., 2022).

\[\text{argmax}_{w,b} \left\{ \frac{1}{||w||} \min_{i} [y_i \cdot (w^T \cdot x_i + b)] \right\}\] (1)

Where \( w \) and \( b \) respectively denote the coefficients of the hyperplane and the distance from the hyperplane to the origin, \( x_i \) is feature vector, and the label of the sample, denoted as \( y_i \) can take values of either 1 or -1. Therefore, the objective function can be presented in Eq. (2).

\[\min_{w,b} \frac{1}{2} ||w||^2\] (2)

\[s.t. y_i (w^T x_i + b) \geq 1, i = 1, 2, \ldots m\] (3)

SVMSMOTE improves classifier generalization by generating synthetic samples instead of simple duplication (Wang et al., 2021). Furthermore, SVMSMOTE excels at identifying regions of overlap between minority and majority categories based on the SVM classification boundaries, resulting in a more representative composite sample.

2.2.2. Random forest (RF)

RF is an ensembled learning method based on Bagging, that is, when constructing each tree, a part of samples and features are randomly selected as input (van Engelen and Hoos, 2020). The construction process of each tree is independent from each other, so parallel computation can be carried out. In this study, Gini index is chosen as the splitting criterion and presented as follows (Liu et al., 2021).

\[Gini(t) = 1 - \sum_{i=1}^{N} \frac{|D_i|}{|D|} \] (3)

Where \( D \) represents the sample set, \( N \) represents the number of categories, and in this study, \( N \) is equal to 2. \( D_i \) is the sample subset belonging to class \( i \) in sample set \( D \). \( |D_i| \) represents the number of elements in this subset, and \( |D| \) represents the number of elements in the sample set.

2.2.3. Gradient boosting decision tree (GBDT)

GBDT is an ensemble learning algorithm based on Boosting, which means that they can construct multiple decision trees and gradually optimize loss functions to achieve classification (Zhang et al., 2021). Each tree is the residual fitting of the previous tree, that is, the error of the predicted results of the previous tree is fitted. The loss function of GBDT binary classify is presented as follows (Hancock and Khoshgoftaar, 2020).

\[L(y_i, F(x_i)) = y_i \log \left(1 + e^{-F(x_i)}\right) + (1 - y_i) [F(x_i) + \log \left(1 + e^{-F(x_i)}\right)]\] (4)

Where \( F(x_i) \) represents GBDT classifier, which is composed of multiple decision trees. GBDT classifier is presented in Eq. (5).

\[F(x_i) = \sum_{m} \eta^m f_m(x_i)\] (5)

Where \( f_m(x_i) \) is decision tree, and \( \eta \) is the weight of each decision tree, namely learning rate.

GBDT uses gradient descent method to optimize loss function, so it needs to set learning rate and iteration times and other hyperparameters.

Compared to RF, GBDT generally has stronger generalization ability, but the training speed is slower. GBDT is less robust to outliers and noisy data, but performs better when dealing with low-dimensional data and

## Page 4

data with strong nonlinear relationships.

2.2.4. eXtreme gradient boosting (XGBoost)  
XGBoost is an optimized gradient-boosting ML library designed to enhance computational efficiency and model performance. To counteract overfitting, regularization is incorporated into the loss function. A unique data structure known as a “column block” is employed to expedite the calculation process. Furthermore, XGBoost offers parallel tree boosting, which speeds up the tree building process, and natively handles missing values. It also furnishes a diverse range of built-in loss functions and evaluation criteria for user convenience (Jing et al., 2023). Compared with RF and GBDT, XGBoost’s training speed and generalization ability are improved, and it performs better when dealing with sparse data, missing values and high dimensional data.

2.2.5. Stratified cross-validation (SCV)  
SCV maximizes data use for training and validation, ensuring even class distribution in folds for binary classifications, which boosts generalization and robustness (Ighalo et al., 2020). The study uses 5-fold stratified cross-validation (CV), involving:  
Step 1: Data Preparation. Divide the dataset to balance class labels in each group.  
Step 2: Creating Folds. Split the stratified data into five folds, each reflecting the dataset’s class ratio.

## Page 5

Step 3: Model Training and Evaluation. Train and validate the model on each fold, cycling through the folds, using four for training and one for validation, applying performance metrics. Step 4: Performance Aggregation. Average the metrics from all folds for a comprehensive model performance measure.

2.2.6. Stacking generalization

The section introduces a stacking model with RF, GBDT, and XGBoost as base learners and logistic regression (LR) as the meta-learner, depicted in Fig. 2(b). Utilizing the 5-fold stratified CV, the data is divided into balanced training and validation sets. Base learners are first trained and make predictions on the validation set, which are then used as features in a new stacked dataset. The meta-learner, LR, is subsequently trained on this dataset against true validation labels.

RF, GBDT, and XGBoost are tree-based ensemble methods. RF combines bagging and feature randomness to prevent overfitting; GBDT iteratively boosts to correct errors; XGBoost adds regularization and is parallel-ready for efficiency. Stacked ensembles integrate their strengths, improving prediction while mitigating overfitting. This combination offsets individual weaknesses, yielding a more reliable prediction system.

2.3. Performance metrics

In this study, ML was employed to undertake binary classification, with the objective of discerning the suitability of counties for incineration projects. These counties are classified as either suitable or unsuitable for projects, referred to as positive and negative classes, respectively. The classification outcomes are categorized into four types:

true positive (TP), where counties suitable for incineration projects are accurately identified; false positive (FP), where counties are incorrectly deemed suitable when they are not; true negative (TN), where counties are correctly marked as unsuitable; and false negative (FN), where suitable counties are wrongly labeled as unsuitable.

Utilizing TP, TN, FP, and FN, key performance metrics such as Accuracy, Precision, Recall, and F1 Score are derived to evaluate the model's effectiveness. Accuracy measures the ratio of correct to total predictions, proportion of correctly classified instances (TP + TN) out of the total instances (TP + FP + TN + FN). Precision, the TP over total positives (TP + FP), matters when false positives have high stakes. It avoids false alarms and minimize the risk of constructing incineration projects in an unsuitable county. Recall, also known as true positive rate (TPR), refers to the proportion of TP among actual positives (TP + FN). It is critical in situations where missing true instances can be costly. It identifies the majority of suitable counties for incineration projects and minimize the risk of overlooking potential counties. F1 Score, the harmonic mean of Precision and Recall, provides an overall accuracy assessment, balancing correct identifications against errors.

In assessing regional suitability for incineration projects, instances are tagged as positive or negative based on thresholds. These thresholds cause metric variability, visualized by the receiver operating characteristic (ROC) curve. It plots false positive rate (FPR), defined as the proportion of FP out of the sum of FP and TN, against TPR for varying thresholds. A curve near the top-left corner indicates high performance. To compare models, area under the curve (AUC) is used as a comprehensive performance gauge. AUC ranges from 0 to 1, with values above 0.5 indicating better-than-random predictive capability.

Fig. 3. (a) Sample distribution of feature matrix predicting regional suitability of incineration projects; (b) Scatter plot of the original sample; (c) Scatter plot after SVMSMOTE oversampling.

## Page 6

3. Results and discussions

3.1. Feature engineering

The study uses a six-feature matrix from 553 counties to predict regional suitability of incineration project, with 218 counties identified as suitable. The distribution of these attributes is visualized in a histogram. Fig. 3 (a) illustrates the presence of outliers and substantial skewness in the feature variables. Outliers and skewed distributions may impact model outcomes. Essential strategies encompass data normalization, standardization, and resampling methods. These practices ensure uniform feature scales and balanced sample quantities across categories, thereby facilitating improved model performance. Moreover, tree-based models, which split data rather than relying on distribution, are less affected by skewness, making them suitable estimators. The data contains 218 positive samples and 335 negative samples from Zhejiang, Jiangsu, Shandong, Guangdong, and Hebei provinces. Such an imbalance typically leads to a model bias favoring the majority class, thereby hindering effective generalization to positive instances, escalating the likelihood of false negatives, and yielding unreliable performance assessments. To address this imbalance and improve the classifier’s accuracy, SVMSMOTE oversampling is used to generate synthetic positive samples. This approach helps maintain the original data distribution and avoid overfitting, ensuring the model’s generalizability to new data.

Fig. 3 (b) and (c) show scatter plots of the original and SVMSMOTE oversampled samples, respectively. Fig. 3 (b) exhibits a clear imbalance. Fig. 3 (c) exhibits an increase in the number of positive instances, while the negative instances remain unchanged, resulting in a more balanced distribution. The dataset contains 335 positive and 335 negative samples, potentially enhancing the classification model’s performance.

## Page 7

3.2. Classifier selection

3.2.1. Performance on oversampled data set

The ROC curve depicts the relationship between TPR and FPR at various thresholds, and AUC helps evaluate classifiers. Fig. 4 (a) and (b) compare four classifiers on original and oversampled data sets, indicating that the stacking model performs best. Based on the outcomes observed, oversampling plays a pivotal role in mitigating the complexities associated with imbalanced datasets, markedly enhancing the reliability, precision, and fairness of ML models (Jiang and Li, 2021). This is especially crucial in scenarios where inaccurately categorizing the minority class could lead to significant repercussions (Yi et al., 2021). As demonstrated in Fig. 4 (b), the stacking model achieves the highest AUC value of 92%, followed by RF with 91.5%, GBDT with 91.1%, and XGBoost with 89.5%. Its performance, along with RF, GBDT, and XGBoost, improves on oversampled data. In light of these results, it becomes apparent that ensemble models based on decision trees tend to deliver promising predictive performance on classification tasks (Oruganti et al., 2023), with scores that are closely matched. Stacking these models typically results in a further enhancement of the performance metrics.

3.2.2. Performance on validation set

SVMSMOTE oversampling helps manage imbalanced datasets, resulting in 670 instances for binary classification of incineration projects suitability. Consequently, employing SCV is particularly appropriate for addressing this training. The 5-fold stratified CV approach ensures that each fold maintains the same proportion of class labels as the entire dataset. By preserving the class balance within each fold, SCV ensures a more consistent performance metric score across all five validation sets (Plawiak and Acharya, 2020). Table 2 shows the performance metrics of the four models at a threshold of 0.5. The stacking

## Page 8

Fig. 4. (a) ROC curves from the original data in test set; (b) ROC curves of the oversampled data in test set; (c) Comparative of boxplots in 5-fold stratified CV for ML models.

## Page 9

model scores highest on average, followed by GBDT, RF, and XGBoost, respectively. Its success stems from the diversity of base models used, which prevent overfitting and improve generalization.

Fig. 4 (c) compares the SCV scores of the stacking model, RF, GBDT, and XGBoost. The stacking model outperforms all with a lightly larger score discrepancy in the SCV compared to RF. The lowest score is from XGBoost. Nonetheless, GBDT demonstrates the highest degree of instability in its performance across the SCV, which could be attributed to various factors, such as its sensitivity to the choice of hyperparameters or the specific characteristics of the dataset.

3.2.3. Performance on test set

Table 3 shows ML models' higher test scores, possibly due to the test set's simpler data. The stacking model consistently outperforms others. Given that these scores aggregate performance over positive and negative cases, it's essential to examine the confusion matrix for precise classification of positive instances.

3.2.4. Performance on positive instances

To refine prediction accuracy of ML classifiers for the positive class, four confusion matrices were created with a 0.5 threshold, as shown in Fig. 5(a), for the balanced test set of 134 samples, divided equally into 67 positive and 67 negative instances.

Four ML classifiers, RF, GBDT, XGBoost, and stacking, identified 74, 72, 69, and 71 county sites for incineration projects. XGBoost accurately pinpointed 57, while others hit 59 each. The stacking model and XGBoost falsely flagged 12 counties; GBDT and RF misidentified 13 and 15. The stacking model topped Precision at 0.831, then XGBoost at 0.8261, GBDT at 0.8194, and RF at 0.7973. For negative predictions, XGBoost wrongly labeled 10 counties, others eight, yielding Recall scores of 0.8806 versus XGBoost's 0.8507. The stacking model outperformed in predicting positive instances.

Fig. 5 (b) showcases the predictive prowess of four ML classifiers for positive and negative samples using box plots, where P and N denote predictive scores respectively. The stacking model leads in Recall and Precision across the board. Given the high cost of erroneous selections, Precision is paramount in regional suitability forecasting for incineration projects. The stacking model's superior scores on test sets mark it as the most effective for these predictions. For ML models that demonstrate closely comparable predictive scores, adopting a stacked ensemble approach enables them to unravel intricate patterns within the data (Xia et al., 2021), ensuring dependable forecasts across diverse scenarios.

3.3. Regional suitability of incineration projects in Hunan Province

Central China's Hunan Province, with its warm climate, sixth-largest population, robust GRP, and high electricity costs, presents prime opportunities for incineration projects. However, with only 11 of its 121 counties implementing such projects, a substantial potential for expansion exists.

The stacking model earmarks 31 counties for potential incineration projects, considering socio-economic, environmental, and geographic parameters, comprising 9 existing and 22 prospective sites, detailed in Fig. 5(c). Red circles highlight operational and model-approved sites; green circles denote operational but model-disapproved ones; yellow circles suggest non-operational yet suitable locations; blue circles show

Table 3
Comparison of performance metrics for ML classifiers.

| Train set | Validation set | Test set |
|-----------|---------------|----------|
|           | Precision     | Recall    | Precision | Recall | Precision | Recall |
| RF        | 0.9848       | 0.9831    | 0.7439    | 0.7396  | 0.8320    | 0.8284  |
| GBDT      | 0.9511       | 0.9452    | 0.7459    | 0.7415  | 0.8452    | 0.8433  |
| XGBoost   | 0.9832       | 0.9808    | 0.7276    | 0.7252  | 0.8362    | 0.8358  |
| Stacking   | 0.9852       | 0.9837    | 0.7557    | 0.7508  | 0.8520    | 0.8508  |

## Page 10

Fig. 5. (a) The confusion matrix of ensemble learning models; (b) Performance comparison of ML classifiers on positive and negative instances; (c) The stacking model's prediction results of regional suitability for incineration projects in Hunan Province.

## Page 11

unsuitable counties without facilities. The data-driven ML model facilitates rapid response approximation for other regions (Sharma et al., 2023), providing an efficient and reusable site selection tool for WtE plant planning.

4. Conclusions

This study developed a ML model to identify optimal WtE locations at the county level, unraveling complex site selection criteria using data-driven techniques. The SVMSMOTE algorithm balanced a 670-sample dataset, while stacking techniques integrated various tree-based ensembles. The trained model’s effectiveness was rigorously assessed using key performance metrics.

The AUC scores from four ML models, enhanced by SVMSMOTE on the oversampled dataset, demonstrated significant improvements compared to the original dataset. The stacking model excelled, achieving a score of 92%. It also led in overall Precision and Recall, reaching 85.2% and 85.08% respectively. Nevertheless, a noticeable discrepancy existed in Precision and Recall for positive classes. The stacking model topped Precision scores at 83.1%, followed by XGBoost (82.61%). In terms of Recall, XGBoost recorded the lowest at 85.07%, while the other three classifiers all marked 88.06%. Taking into consideration the practical applications with industrial data, this study demonstrates the feasibility of employing a stacked model to accurately categorize different areas as viable for WtE initiatives (Alabi et al., 2020; Mosavi et al., 2021).

The stacking model excels in recognizing intricate and nonlinear data patterns based on empirical datasets, steering clear from reliance on subjective human judgment for predictions. It can propose new sites, and is applicable for WtE assessment in new regions. Trained with positive samples from counties with substantial WtE capabilities, the siting criteria for power plants remain constrained by the current practices in WtE implementation. While the criteria may not be universally applicable, considering the immediate goal to advance a tiered county-level WtE strategy, this model remains crucial in addressing current challenges. Future studies could enrich WtE siting analysis by integrating other feature variables and exploring robust modeling framework for more accurate predictions. Practical applications, such as decision-support tools, can translate these findings into real-world impact, aiding policymakers and industry professionals.

Ethical Approval.

The authors declare that the work described was original research that has not been published previously, and not under consideration for publication elsewhere, in whole or in part.

Consent to Participate.

There are no individual participants included in the study.

Consent to Publish.

The manuscript is approved by all authors for publication.

Funding.

This study is grateful for financial support provided by the National Natural Science Foundation of China (grant numbers:71603127).

Availability of data and materials.

The datasets used and analyzed during the current study can be provided on reasonable request.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

References

Abushammala, M.F.M., et al., 2022. Site selection of municipal solid waste incineration plant using GIS and multicriteria decision analysis. J. Air Waste Manag. Assoc. 72, 1027-1039. https://doi.org/10.1080/10962427.2022.2064002. Alabi, R.O., et al., 2020. Comparison of supervised machine learning classification techniques in prediction of locoregional recurrences in early oral tongue cancer. Int. J. Med. Inf. 136 https://doi.org/10.1016/j.ijmedinf.2019.104068. Al-Ruzouq, R., et al., 2022. Waste to energy spatial suitability analysis using hybrid multi-criteria machine learning approach. Environ. Sci. Pollut. Res. 29, 2613-2628. https://doi.org/10.1007/s11356-021-15289-0. Aniza, R., et al., 2023. A review of biowaste remediation and valorization for environmental sustainability: Artificial intelligence approach. Environ. Pollut. 324 https://doi.org/10.1016/j.envpol.2023.121363. Aslam, M., et al., 2022. Adaptive Machine Learning Based Distributed Denial-of-Services Attacks Detection and Mitigation System for SDN-Enabled IoT. Sensors 22. https://doi.org/10.3390/s22072697. CESD(CElnet statistics database), 2023. https://db.cei.cn/jsps/Home. Cheng, F.W., et al., 2020. Slow pyrolysis as a platform for negative emissions technology: An integration of machine learning models, life cycle assessment, and economic analysis. Energ. Conver. Manage. 223 https://doi.org/10.1016/j.enconman.2020.113258. Cui, C.Y., et al., 2020. Overview of public-private partnerships in the waste-to-energy incineration industry in China: Status, opportunities, and challenges. Energ. Strat. Rev. 32 https://doi.org/10.1016/j.esr.2020.100584. Dixit, R., et al., 2023. Application of machine learning on understanding biomolecule interactions in cellular machinery. Bioresour. Technol. 370 https://doi.org/10.1016/j.biortech.2022.128522. Doorga, J.R.S., et al., 2022. A geospatial approach for addressing long-term solid waste management issues: Extracting value from waste. J. Clean. Prod. 334 https://doi.org/10.1016/j.jclepro.2021.130282. Elmaz, F., et al., 2020. Predictive modeling of biomass gasification with machine learning-based regression methods. Energy 191. https://doi.org/10.1016/j.energy.2019.116541. Gafti, M., et al., 2023. A multi-period location-routing model for waste-to-energy supply chain: A case study. Appl. Energy 337. https://doi.org/10.1016/j.energy.2023.120802. Gao, J.W., et al., 2021. Site selection decision of waste-to-energy projects based on an extended cloud-TODIM method from the perspective of low-carbon. J. Clean. Prod. 303 https://doi.org/10.1016/j.jclepro.2021.127036. Hancock, J.T., Khoshgoftaar, T.M., 2020. CatBoost for big data: an interdisciplinary review. Journal of Big Data 7. https://doi.org/10.1186/s40537-020-00369-8. Hoang, A.T., et al., 2022. Perspective review on Municipal Solid Waste-to-energy route: Characteristics, management strategy, and role in circular economy. J. Clean. Prod. 359 https://doi.org/10.1016/j.jclepro.2022.131897. Hrabec, D., et al., 2020. Sustainable waste-to-energy facility location: Influence of demand on energy sales. Energy 207. https://doi.org/10.1016/j.energy.2020.118257. Ighalo, J.O., et al., 2020. Application of linear regression algorithm and stochastic gradient descent in a machine-learning environment for predicting biomass higher heating value. Biofuels Bioproducts & Biorefining-Biofpr 14, 1286-1295. https://doi.org/10.1002/bb.2140. Istrate, I.R., et al., 2021. Assessment of the energy recovery potential of municipal solid waste under future scenarios. Appl. Energy 293. https://doi.org/10.1016/j.energy.2021.116915. Jiang, N., Li, N., 2021. A wind turbine frequent principal fault detection and localization approach with imbalanced data using an improved synthetic oversampling technique. Int. J. Electr. Power Energy Syst. 126 https://doi.org/10.1016/j.ijepes.2020.106595. Jing, H., et al., 2023. Comparison and interpretation of data-driven models for simulating site-specific human-impacted groundwater dynamics in the North China Plain. J. Hydrol. 616 https://doi.org/10.1016/j.jhydrol.2022.128751. Kang, D., et al., 2023. An advanced stratified decision-making strategy to explore viable plastic waste-to-energy method: A step towards sustainable dumped wastes management. Appl. Soft Comput. 143 https://doi.org/10.1016/j.asoc.2023.110452. Kurniawan, T.A., et al., 2022. Transformation of Solid Waste Management in China: Moving towards Sustainability through Digitalization-Based Circular Economy. Sustainability 14. https://doi.org/10.3390/su14042374. Liu, K.L., et al., 2021. Feature Analyses and Modeling of Lithium-Ion Battery Manufacturing Based on Random Forest Classification. Ieee-Asme Transactions on Mechatronics 26, 2944-2955. https://doi.org/10.1109/tmech.2020.3049046. Lu, J.W., et al., 2019. From NIMBY to BIMBY: An evaluation of aesthetic appearance and social sustainability of MSW incineration plants in China. Waste Manag. 95, 325-333. https://doi.org/10.1016/j.wasman.2019.06.016. Luo, C., et al., 2020. The

## Page 12

Table 1: Summary of the study's findings.

