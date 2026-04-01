## Page 1

Machine Learning-Based Prediction of the \( \text{CO}_2 \) Concentration in the Flue Gas and Carbon Emissions from a Waste Incineration Plant

Yifei Ma, Pin-Jing He, Fan Lü, Hua Zhang, Shengjun Yan, Debiao Cao, Hongju Mao, and Dan Jiang

Cite This: ACS EST Engg. 2024, 4, 737–747

ACCESS | Metrics & More | Article Recommendations | Supporting Information

ABSTRACT: Monitoring the \( \text{CO}_2 \) concentration in flue gas (\( \text{CO}_2 \), G) is crucial to accurately calculate the direct carbon emissions associated with waste incineration. In this study, random forest (RF) and extreme gradient boosting (XGBoost) algorithms were used to predict \( \text{CO}_2 \), G, using 21 operating variables from a municipal solid waste (MSW) incineration plant as input variables. The results showed a strong prediction performance for both the RF and XGBoost-based models with \( R^2 \) values of 0.932 and 0.903, respectively. A feature importance analysis identified key variables used for model retraining, resulting in \( R^2 \) values of 0.917 and 0.894, respectively. Based on the predicted and measured values of \( \text{CO}_2 \), G and a balance calculation, the direct carbon emissions from waste incineration were determined. The emissions based on the predicted \( \text{CO}_2 \), G value ranged from 283.38 to 348.39 kg \( \text{CO}_2 \)-eq/t, while the emission based on the measured value was 269.21 kg \( \text{CO}_2 \)-eq/t. To further validate the accuracy of the calculation results, the physical composition of MSW in the incineration plant was analyzed, resulting in a direct carbon emission estimate of 257.59 kg \( \text{CO}_2 \)-eq/t. These findings demonstrate the effective application of machine learning (ML)-based \( \text{CO}_2 \), G predictions and overcome the labor-intensive and data-lagging aspects of carbon emission accounting in waste incineration.

KEYWORDS: random forest, extreme gradient boosting, municipal solid waste incineration, greenhouse gas emission, balance method

1. INTRODUCTION

Since the 20th century, global climate change caused by greenhouse gas (GHG) emissions has had a significant and far-reaching impact. Waste management currently ranks as the fourth-largest contributor of global GHGs, following the energy, agriculture, forestry and land use, and industrial sectors. According to the World Resources Institute, the waste sector contributes 3.3% of global GHG emissions, with municipal solid waste (MSW) contributing 2%. Due to its ability to achieve a significant volume reduction and energy recovery, incineration is considered a promising approach to waste management. As the proportion of MSW disposed of via incineration continues to increase around the world, the ongoing debate regarding whether incineration can effectively reduce GHG emissions has become more pronounced.

When calculating carbon emissions from waste incineration plants, the direct emission of fossil \( \text{CO}_2 \) during the incineration process is the key factors with the highest contribution, influenced by the physical composition of the MSW and its fossil carbon content. It is generally accepted that \( \text{CO}_2 \) emissions from biogenic components (e.g., food waste, paper, and wood) are considered carbon-neutral, while \( \text{CO}_2 \) emissions from fossil sources (e.g., leather and plastics) contribute to carbon emissions.

Various testing methods, including manual sorting, balance method, and radiocarbon dating through a \( ^{14}\text{C} \) analysis, have been used to assess the direct emissions of fossil \( \text{CO}_2 \) during incineration. Manual sorting entails the separation of MSW into several components, such as food waste, paper, and plastic, and then determination of the fossil carbon content of

Received: October 9, 2023
Revised: December 27, 2023
Accepted: December 27, 2023
Published: January 9, 2024

## Page 2

Table 1. Distribution of the Process Variables of the Incineration System

| no. | process variables | abbreviations | unit | data range | variable type |
|-----|------------------|---------------|------|------------|---------------|
| 1   | amount of MSW fed to the incineration plant | F_MSW | t/d | 559–1429 | I |
| 2   | amount of MSW fed to the incinerator | F_MSWI | t/d | 295–927 | I |
| 3   | amount of leachate from both MSW storage pit and food waste pressing | F_LB | t/d | 0–549 | I |
| 4   | amount of leachate from food waste pressing | F_LF | t/d | 0–119 | I |
| 5   | amount of demineralized water fed to boiler | F_D | t/d | 14–183 | II |
| 6   | temperature of the furnace chamber | T_F | °C | 597–1071 | II |
| 7   | temperature of the boiler feedwater | T_W | °C | 28–131 | II |
| 8   | steam output from the boiler | F_S | t/d | 120–638 | II |
| 9   | temperature of the steam | T_S | °C | 212–400 | II |
| 10  | pressure of the steam | P_S | MPa | 3.9–4.0 | II |
| 11  | amount of flue gas fed by the incinerator (chimney outlet monitoring) | F_G | 10³ Nm³/d | 26–207 | III |
| 12  | temperature of the flue gas (chimney outlet monitoring) | T_G | °C | 51–164 | III |
| 13  | pressure of the flue gas (chimney outlet monitoring) | P_G | Pa | −317–448 | III |
| 14  | particulate matter concentration in flue gas emissions | PM_G | mg/Nm³ | 0–18 | III |
| 15  | NO_x concentration in flue gas emissions | NO_x_G | mg/Nm³ | 0–221 | III |
| 16  | NH_3 concentration in flue gas emissions | NH_3_G | mg/Nm³ | 0–177 | III |
| 17  | SO_2 concentration in flue gas emissions | SO_2_G | mg/Nm³ | 0–64 | III |
| 18  | HCl concentration in flue gas emissions | HCl_G | mg/Nm³ | 0–45 | III |
| 19  | CO concentration in flue gas emissions | CO_G | mg/Nm³ | 0–74 | III |
| 20  | O_2 concentration in flue gas emissions | O_2_G | % | 0–20 | III |
| 21  | H_2O concentration in flue gas emissions | H_2O_G | % | 0–25 | III |
| 22  | CO_2 concentration in flue gas emissions | CO_2_G | % | 0–13 | III |

each component to estimate the direct emissions of fossil CO_2 during incineration. The balance method uses daily operating data from incineration plants to determine the proportion of biogenic and fossil carbon in the incineration flue gas using a set of mass and energy balance equations. The main principle is the mass balance of input and output carbon, oxygen, and ash as well as the energy balance of the incineration process (as detailed in Supporting Information). In contrast, a \(^{14}C\) analysis establishes a connection between the biogenic carbon content of waste and the concentration of radioactive isotope \(^{14}C\) in the CO_2 released during incineration, enabling a determination of the proportion of biogenic and fossil carbon. The manual sorting method to ascertain the composition of MSW is labor-intensive and time-consuming. Therefore, researchers have recently been investigating the use of mass balance calculations and a \(^{14}C\) analysis as alternative approaches to determine the direct carbon emissions from incineration flue gas.\(^{15,16}\)

To assess carbon emissions using the balance method and the \(^{14}C\) method, it is necessary to monitor the concentration of CO_2 in flue gas (CO_2_G) and determine the proportion of CO_2 originating from fossil sources. Previous studies have employed various methods for determining CO_2_G in waste incineration plants, including direct measurement methods\(^{17}\) and the Intergovernmental Panel on Climate Change (IPCC) factor method.\(^{18}\) However, some incineration plants do not have the capacity for online CO_2 monitoring or have a limited monitoring frequency. Additionally, in practical incineration operations, obtaining all the parameters necessary for precise modeling using the IPCC factor method is often challenging for most waste incineration plants.\(^{18,19}\)

Compared to traditional modeling approaches, such as direct testing and the IPCC factor calculation, machine learning (ML) algorithms are adept at modeling complex nonlinear processes. In recent years, ML has gained significant attention in the field of MSW management.\(^{20–22}\) In incineration operations, ML models have been used to forecast the performance of a combustion boiler when processing waste plastics\(^{23}\) and to predict the gas composition in medical waste incineration plants.\(^{24,25}\) Zhu et al.\(^{26}\) developed an extreme gradient boosting (XGBoost) model for predicting CO_2 emissions in thermal power plants using a few key observable factors. However, compared to thermal power plants, the fuel composition in waste incineration plants is more diverse and the factors influencing CO_2 emissions can vary based on the incineration process and flue gas purification conditions. Therefore, to develop new predictive models, it is crucial to select appropriate input variables based on the actual operating conditions of the incineration plant.

The prominent ML models commonly used include linear regression (LR), support vector machine (SVM), k-nearest neighbor (KNN), partial least-squares (PLS), and various tree-based models such as decision trees, random forest (RF), gradient boosting decision trees (GBDT), and XGBoost. Among these, the tree-based models have received considerable attention in prediction applications due to their ability to handle small data sets, mitigate overfitting, and resist noisy features.\(^{27}\) Although deep learning algorithms have made remarkable advances in the fields of image processing, natural language processing, and audio analysis in recent years, their performance with tabular data processing has been moderately satisfactory. In contrast, the tree-based models such as RF and XGBoost have exhibited a superior performance in handling tabular data.\(^{28}\) In this study, we evaluated and compared the performance of RF and XGBoost models in predicting CO_2 emissions, establishing a novel approach to predict CO_2_G that is necessary for carbon emission accounting using the balance method or the \(^{14}C\) method. The predicted data were combined with the balance method to determine the emissions of fossil-fuel-derived CO_2_G. This integrated approach enabled the accurate calculation and assessment of carbon emissions resulting from MSW incineration. The aim of this study is to overcome the labor-intensive and data-lagging aspects of carbon emission accounting in waste incineration by leveraging ML techniques. It is expected to achieve real-time

## Page 3

synchronization of carbon emission data with operational data from incineration plants and to identify the pivotal factors influencing the levels of \(\text{CO}_2\) in the flue gas through a feature importance ranking (FIR) analysis, thereby offering both data and theoretical foundations for reducing greenhouse gas emissions from waste incineration.

2. MATERIALS AND METHODS

2.1. Data Collection. 2.1.1. Overview of the Incineration Plant. This study focused on an MSW incineration plant located in East China, with a daily processing capacity of 750 t. In urban areas, MSW is segregated and collected as recyclables, hazardous waste, food waste, and residual waste. The “residual waste” is transported to a waste incineration plant. Food waste that is separately collected goes through a series of processes, including pressing, dehydration, and oil—water separation. The solid residue from this process is mixed with the residual waste in the waste storage pit of the incineration plant. After a period of 3–7 days of biological fermentation and compaction, the mixed waste is fed into the incinerator for combustion. The resulting high-temperature flue gas is fed into a waste heat boiler system to recover heat and drives a steam turbine generator unit to generate electricity. To ensure environmental compliance, the flue gas is purified by selective noncatalytic reduction, semidry neutralization, activated carbon injection, and bag filtration to remove \(\text{NO}_x\) acidic gases, particulate matter, heavy metals, and dioxins. Finally, the purified flue gas is released into the atmosphere through a chimney.

2.1.2. Determining Model Input Variables and Target Variable. The \(\text{CO}_2\text{-G}\) in waste incineration is significantly influenced by the combustion process. This process involves multiple parameters and has nonlinear characteristics. To investigate the relationship, daily operational data from three incineration lines at an incineration plant were collected over the period from January to December 2021. The data consisted of daily average values for a total of 21 characteristic variables, as well as one target variable (\(\text{CO}_2\text{-G}\)). Table 1 presents a summary of the variables, providing an overview of the incineration process and its performance. Based on the actual process characteristics and reasons for variations, these variables were categorized into three groups.

The first group consisted of controlled variables in the incineration plant (type I variables). These variables can be adjusted through technical operations such as the amount of MSW fed to the incinerator. The second group was variables related to heat exchange in the waste heat boiler (type II variables). These variables reflect the energy conversion efficiency and operational status of the incineration boiler, such as the steam output generated by the boiler. The third group was variables associated with the incineration flue gas (type III variables). These variables were primarily the concentrations of various components in the flue gas emitted from the chimney, such as the \(\text{O}_2\) concentration. The variables in the second and third groups cannot be directly controlled but can be influenced indirectly by modifying other adjustable variables.

2.2. Data Correlation Analysis. The Pearson correlation coefficient can be used to analyze the relationship between any two random feature variables or between feature variables and the target variable. However, it is important to note that a single correlation indicates the importance of only a specific input feature in predicting the target variable and may not fully capture how the input feature interacts with other variables to impact the target variable. Furthermore, considering the data set used in this study contained 21 feature variables, attempting to understand the relationships between each variable and all others can lead to redundancy and complexity. Therefore, a principal component analysis (PCA) was conducted to decompose the 21 variables into several uncorrelated principal components, effectively achieving a reduction in dimensionality. Using these principal components and their influential variables, the underlying structure of the variables was uncovered, and the main data features among the 21 input variables could be analyzed. This process provided valuable support for the feature selection process in subsequent ML modeling.

2.2.1. Regression Model Construction and Evaluation. The RF and XGBoost models were used for training and prediction of the relationship between \(\text{CO}_2\text{-G}\) and its influencing factors. The RF method is a highly representative bagging ensemble algorithm and is widely recognized as one of the most powerful ML algorithms. It is well suited for both prediction and feature selection tasks. XGBoost is an improved algorithm based on the traditional GBDT model. The XGBoost tree ensemble model is incrementally trained until the stopping criteria are met, which ensures a high computational efficiency and prediction accuracy. XGBoost utilizes both first- and second-order derivatives and incorporates a regularization term in the loss function to control the model's complexity and prevent overfitting. This makes it a robust and reliable choice for this analysis.

2.2.2. Data Preprocessing. The insulin function was used to identify and locate the missing values in the data. The data that exceed 1.5 times the interquartile range above the upper quartile or below the lower quartile were considered as outliers. The rows containing the missing or outlier values were then deleted. After the data were thoroughly analyzed and missing and outlier values were handled, the input feature variables and output target variables underwent zero-mean normalization (eq 1). This normalization process ensured that the data followed a normal distribution, which is beneficial for modeling. Next, the normalized data were randomly divided into a training set and a test set at a ratio of 70:30. Subsequently, multiple training iterations were conducted on both sets to establish robust models.

\[
x_i^* = \frac{x_i - \mu}{\sigma}
\]  

(1)

where \(x_i\) is the value of input feature variable \(i\), \(x_i^*\) is the corresponding normalized value of \(x_i\), \(\mu\) is the mean of all \(x_i\) values, and \(\sigma\) is the standard deviation of all \(x_i\) values.

2.2.3. Hyperparameter Adjustment. Hyperparameter tuning is a crucial step for finding the optimal set of hyperparameters that leads to the best model performance. The hyperparameters are specific to each algorithm and play a significant role in the model training process. Various methods exist for hyperparameter tuning, including manual search, grid search, and Bayesian optimization. For this study, the grid search method was used for hyperparameter tuning.

2.2.4. Model Performance Evaluation. Regression models are evaluated based on two performance metrics: \(R^2\) (coefficient of determination) and the mean squared error (MSE). Higher \(R^2\) values and lower MSE values theoretically indicate a higher accuracy of the model. The formulas for

## Page 4

calculating the \( R^2 \) and MSE values are shown in eqs 2 and 3, respectively.

\[
R^2 = 1 - \frac{\sum_{n=1}^{N} (\hat{y} - y)^2}{\sum_{n=1}^{N} (\hat{y} - \bar{y})^2} \tag{2}
\]

\[
\text{MSE} = \frac{\sum_{n=1}^{N} (\hat{y} - y)^2}{N} \tag{3}
\]

where \( y, \bar{y}, \) and \( \hat{y} \) are the actual, mean, and predicted values of the target feature variable, respectively; \( n \) is the number of data points at any given instance, and \( N \) is the total number of data points.

To further validate the predictive and generalization ability of the model, a 10-fold cross-validation was employed. The training data was divided into 10 subsets, and during each training iteration, one subset was used as the validation set, while the remaining nine subsets were used as the training set. The \( R^2 \) and MSE values were calculated for each of the 10 experiments, and their averages provided an overall measure of the model's effectiveness. By comparing the results of the 10-fold cross-validation with those of the test data set, we could determine whether the model was overfitting and evaluate its generalization capability.\(^{38}\)

2.2.5. FIR Analysis. Both RF and XGBoost are tree-based models that use the change in the Gini coefficient or average information gain of features before and after node splitting to assess FIR. The feature importance attribute in both the RF and XGBoost models was used to calculate FIR after training with the Scikit-learn library. Subsequently, the features were ranked based on their order of importance.

All data processing and ML methods used in this study were performed using Python programming language (version 3.9.7) together with the open-source Scikit-learn library.

2.3. Determination of Fossil Source \( CO_2 \) Emissions from Waste Incineration Process. Machine learning models were used to determine the \( CO_2 \), encompassing both biogenic \( CO_2 \) (from organic waste components, such as food waste and wood, and fossil \( CO_2 \) originating from fossil-fuel containing waste components, such as plastic). However, for the calculation of carbon emissions from MSW incineration plants, the consideration was limited to fossil \( CO_2 \) alone because \( CO_2 \) produced through the thermal chemical conversion of biomass is neutral and does not contribute to additional carbon emissions.\(^{39}\) Hence, it is essential to determine the proportion of fossil \( CO_2 \) in the flue gas. By combining the predicted \( CO_2 \), \( G \) values with other operational parameters of the incineration plant, along with relevant equilibrium equations based on the balance method,\(^{16}\) the emission of fossil \( CO_2 \), representing the direct carbon emissions from the incineration plant could be determined. The details of the balance method and the equations involved in the calculations are provided in Text S1 and Tables S1 and S2.

3. RESULTS AND DISCUSSION

3.1. Characteristic Variable Description and PCA Analysis. The statistical plant operating data for the MSW incineration plant are presented in Table 1. The overall operation of the incineration plant was relatively stable, with occasional furnace shutdowns for maintenance purposes. During these shutdowns, specific data changes were observed, primarily a decrease in \( F_{MSWI} \), \( T_{S} \), \( T_{G} \), \( T_{F} \), and \( F_{S} \).

Additionally, the levels of the \( O_2 \), \( H_2O \), \( G \), and \( CO_2 \), tended to approach the levels found in ambient air.

In the context of waste-to-energy power plants in China, the prevalent steam parameters were typically medium-temperature and medium-pressure and medium-temperature and high-pressure settings. The incineration plant in this study had typical medium-temperature and medium-pressure parameters, with a steam pressure of 4.0 MPa and a steam temperature of 400 °C. As shown in Table 1, the flue gas discharged from the incineration plant met standard emission requirements after undergoing treatment by the flue gas purification system. The concentrations of various pollutants in the discharged flue gas were primarily dependent on the effectiveness of the incineration process control and the performance of the flue gas purification system in treating the emissions.

The PCA results for the input variables are presented in Figure 1. The variance explained by the first two principal components, PC1 and PC2, accounted for only 42.2% of the total variance across all principal components. To capture 80% of the total variance, the variance of the first ten principal components was required (Figure S1). Therefore, it can be inferred that there was no strong correlation among the original features and that employing PCA for dimensionality reduction may not be viable. However, analyzing the important feature variables of the first two principal components can still be valuable. This analysis enabled the identification of significant variables, such as \( H_2O \), \( G \) and \( P_{S} \), which coincided with the FIR provided by the ML models.

3.2. Model Training and Prediction Results with 21 Input Variables. The \( RF_1 \) and XGBoost_1 models were trained by using all 21 input variables. Figure 2a–2d shows scatter plots of the predicted values versus the measured values for the training and test sets for both models, which were used to compare their prediction performance. Both the \( RF_1 \) and XGBoost_1 models had excellent performance for the training set, achieving high \( R^2 \) values of 0.987 and 0.999, respectively.

The test set comprising 30% of the total samples was used to evaluate the generalization ability of the two models. Compared to their performances for the training set, both models showed a slight decrease in \( R^2 \) values on the test set, with \( R^2 \) values of 0.932 and 0.903, respectively. Despite this reduction, the final results remained within an acceptable

## Page 5

Figure 2. Scatterplot of measured and predicted CO₂ concentrations in the emission flue gas. The red dashed line is the diagonal line (y = x), representing the perfect prediction with an \( R^2 \) value of 1.

Figure 3. Distribution of model training and prediction results.\(^4\)

range. Figure 3a,3b provides an overview of the evaluation results for both models for the training and test sets and a 10-fold cross-validation (CV_10) of the training set. Notably, there was no significant difference in the \( R^2 \) and MSE values between the two models on the test set (t test, \( p < 0.05 \)), indicating that their predictive performances were comparable.

The training \( R^2 \) values for both models surpassed 0.98, but the test \( R^2 \) values were lower, suggesting the possibility of overfitting.\(^4\) Overfitting occurs when the model becomes too focused on the noise and random fluctuations in the training data, thereby compromising its generalization ability.\(^4\) To address this issue, CV_10 was used to comprehensively evaluate the models’ effectiveness. The \( R^2 \) values obtained from the CV_10 closely aligned with those from the test set, successfully alleviating overfitting concerns and improving the models’ generalization ability.

## Page 6

Figure S2a,b provides a visual representation of the models' predictive performance, showing the measured and predicted values of \(\text{CO}_2\text{-G}\) for the test set. The figures show that the predicted values aligned well with the trend of the measured values, indicating that both models could predict \(\text{CO}_2\text{-G}\) accurately.

Figure S3a–h shows the performance on the training and test sets when using four other commonly used ML models (LR, SVM, KNN, and PLS) with the above-preprocessed data. The \(R^2\) values of the four models are 0.63–0.89 on the training set and 0.51–0.84 on the test set. It can be concluded that for the prediction of \(\text{CO}_2\text{-G}\) in a waste incineration plant, RF and XGBoost have better prediction performance.

3.3. FIR Analysis. The impact of input variables on the target variable \(\text{CO}_2\text{-G}\) was assessed using the FIR scores from the RF_1 and XGBoost_1 models. Figure 4a,4c provide a comprehensive overview of the overall impact of each input variable on \(\text{CO}_2\text{-G}\), indicating the percentage of each input variable's importance in the overall set of features. RF_1 evaluates the contribution of each feature by considering the decrease in Gini impurity and the coverage of nodes during the decision tree construction process. For the XGBoost_1, FIR is primarily based on gain, representing the reduction in loss that a feature brings during node splitting. These importance rankings reflect the relative contributions of features to the model's performance.

It was interesting to note that most of the type I variables had low scores in the FIR analysis, while certain type II and III variables scored higher. The five feature variables of F_S, \(\text{H}_2\text{O}\text{-G}\), PM_G, P_S, and \(\text{O}_2\text{-G}\) were identified as crucial parameters influencing the model's prediction. These five variables, which collectively account for more than 85% of the overall FIR, are the most informative and discriminatory in terms of predicting the target, and the model focuses more on exploiting these information-rich features, which improves the accuracy of the model. This finding aligned well with the results obtained from the earlier PCA analysis of input variables, where F_S, \(\text{H}_2\text{O}\text{-G}\), and P_S were identified as important variables in the first principal component (PC1). This consistency between the PCA analysis and the FIR results from the black-box models provided strong evidence of the reliability of the models' prediction outcomes and the successful extraction of essential features.

The high-temperature flue gas generated by MSW incineration exchanged heat with the waste heat boiler, resulting in the production of high-temperature steam. The heat released during MSW incineration originated from burning of the organic matter components present in the waste. These organic components contain C elements, which are converted to stable \(\text{CO}_2\) gas upon incineration and are subsequently released into the atmosphere. Thus, predicting \(\text{CO}_2\text{-G}\) using parameters such as F_S and P_S holds significant physical significance.

Before being sent to the grate furnace for combustion, MSW typically undergoes 2–7 days of pit accumulation and fermentation to reduce its moisture content and increase its \(\text{LVF}^{5,39}\). During the incineration process, water vapor in the waste carries away some heat, leading to a decrease in the final F_S of the boiler. \(\text{H}_2\text{O}\text{-G}\) can reflect the moisture content of the waste entering the incinerator. By affecting F_S, \(\text{H}_2\text{O}\text{-G}\) is indirectly correlated with \(\text{CO}_2\text{-G}\), while a higher moisture content in the waste entering the incinerator leads to a lower carbon content, directly influencing \(\text{CO}_2\text{-G}\). Therefore, \(\text{H}_2\text{O}\text{-G}\) was an important feature variable for predicting

## Page 7

Table 2. Performance of Model Prediction before and after the Input Variable Reduction

| model type | train set | test set | CV_10 |
|-----------|----------|---------|-------|
|           | \(R^2\) | MSE    | \(R^2\) | MSE | number of input variables |
| RF_1      | 0.987   | 0.051   | 0.932  | 0.260 | 0.905 | 0.333 | 21 |
| RF_2      | 0.984   | 0.337   | 0.917  | 0.303 | 0.888 | 0.370 | 5 |
| XGBoost_1 | 0.999   | 1.436 x \(10^{-5}\) | 0.903 | 0.318 | 0.905 | 0.333 | 21 |
| XGBoost_2 | 0.999   | 0.001   | 0.894  | 0.356 | 0.862 | 0.437 | 5 |

\(CO_2\)_G. After the waste undergoes acid removal and activated carbon adsorption processes, \(H_2O\)_G may be affected. Therefore, further studies of its correlation with \(CO_2\)_G are needed by considering the relevant variables involved in the intermediate processes of flue gas treatment such as the number of chemical agents added during the flue gas treatment process.

The MSW incineration plant uses a bag filtering system to remove particulate matter. Therefore, the efficiency of the bag filter significantly affects PM_G. Additionally, some particulate matter originates from excess chemicals (e.g., lime and activated carbon) and the products of reactions with acidic gases during the flue gas treatment process. Hence, the addition of chemicals also impacts PM_G. Furthermore, excessive amounts of alkaline chemicals can react with \(CO_2\), reducing its emission and indirectly correlating with \(CO_2\)_G. To fully understand these relationships, further analysis is required, supplementing the intermediate process data for the flue gas treatment.

Dynamic model development and validation studies for mobile grate waste-to-energy plants have shown that P_S and \(O_2\)_G are two important process outputs that require monitoring and control to ensure stable operation of the facility. By controlling the amount of waste entering the furnace, as well as the primary and secondary air supplies, P_S and \(O_2\)_G can be controlled. Based on the ML FIR scores and an analysis of the incineration process, variables that were susceptible to the influence of flue gas treatment processes were excluded, and P_S and \(O_2\)_G were identified as the two most important variables.

3.4. Model Training and Prediction Results After the Reduction of Input Variables. Based on the FIR analysis, five key feature variables (F_S, \(H_2O\)_G, PM_G, P_S, and \(O_2\)_G) were identified, which accounted for over 85% of the cumulative FIR. Consequently, the other variables were removed, and the models RF_2 and XGBoost_2 were retrained with this reduced input data. The results, illustrated in Figures 2e-2h and 3c,3d, demonstrated that the \(R^2\) values of both the RF_2 and XGBoost_2 models on the training set remained consistent with the previous results before input variable reduction, at 0.984 and 0.999, respectively. However, in the test set, the \(R^2\) values for both models decreased, reaching 0.917 for RF_2 and 0.894 for XGBoost_2. A statistical test (t test) confirmed that the \(R^2\) and MSE values of the two models for the test set after input variable reduction were significantly different (p > 0.05), with the RF_2 model having a better predictive performance.

Figure 2c,d displays the actual and predicted values of \(CO_2\)_G in the test set. Despite a slight reduction in predictive performance after the reduction of input variables, the predicted values still followed the trend of the actual values. This feature selection approach significantly reduced the workload of data collection and improved the speed of the model computation. By focusing on the main input features, the model could be optimized to improve the efficiency.

The new distribution of the FIR is shown in Figure 4b,4d. Although the importance ranking of F_S, PM_G, and \(H_2O\)_G changed slightly after model retraining, the overall impact of these features on the model's prediction was similar and could still be relied upon even with fewer variables.

Table 2 summarizes the changes in the predictive performance of the models before and after reduction of the input variables. It showed a comparable level after reducing the input variables. This result indicates that it is feasible to reselect and reduce the variables by ranking the importance of the feature variables, which can greatly reduce the data collection work.

3.5. Direct Emissions of \(CO_2\) from Fossil Sources During Waste Incineration. According to the measured values and model predictions of \(CO_2\)_G, the fossil \(CO_2\) emissions were calculated using the balance method. The direct carbon emissions from waste incineration were determined, as shown in Figure 5. The results obtained using

![Figure 5. Calculated \(CO_2\) emissions per ton of waste from fossil sources using both the measured and predicted values of \(CO_2\)_G. The blue dotted line represents the fossil \(CO_2\) emissions calculated by manually sorting and analyzing the physical composition of the waste incineration plant's incoming waste. The lower, middle, and upper lines in the box represent the 25th percentile (Q1), median, and 75th percentile (Q3) of the statistical data. The two lines located outside the box are positioned at Q1-1.5(Q3-Q1) and Q3 + 1.5(Q3-Q1).](image-url)

## Page 8

in the physical composition of the waste and the fossil carbon content of each component (Table S3), the fossil \(\text{CO}_2\) emissions from waste incineration were calculated using the manual sorting method. As shown in Figure 5, the fossil \(\text{CO}_2\) emissions calculated using the manual sorting method (257.59 kg \(\text{CO}_2\)-eq/t) closely matched those calculated using the measured values and ML model-predicted values of \(\text{CO}_2\) -G. This provides strong evidence of the effective application of the ML models for predicting \(\text{CO}_2\)-G in the carbon accounting of waste incineration.

In previous research, the assessment of direct carbon emissions stemming from waste incineration predominantly relied on the physical composition of the incinerated waste. However, the physical composition of waste entails significant labor efforts, and most of the studies have a low frequency of physical composition investigation and often use data from previous years or from specific studies conducted within the same year, which may not accurately reflect the current situation. It is worth noting that the physical composition of waste can vary substantially due to changes in waste management policies and seasonal fluctuations. Consequently, relying on outdated waste composition data can lead to delayed accounting results that do not effectively represent the current levels of direct carbon emissions from waste incineration facilities. By employing ML techniques to predict \(\text{CO}_2\) concentrations in conjunction with equilibrium calculations, it becomes possible to acquire real-time data on carbon emissions resulting from waste incineration. This innovative approach circumvents stagnation and labor-intensive challenges, providing a more accurate and up-to-date assessment of the situation.

3.6. Research Significance and Application Value. In waste incineration, the calculation of direct carbon emissions traditionally relies on data regarding the physical composition of the waste. This can be challenging to obtain and may lack real-time accuracy. To overcome this limitation, the balance method and \(^{14}\text{C}\) methods have been increasingly used in carbon emissions accounting, with the \(\text{CO}_2\)-G data being a crucial factor for these calculations. In this study, we addressed this issue by collecting operational variables from an existing waste incineration plant, employing ML models to accurately predict \(\text{CO}_2\)-G, and combining it with the balance method to realize carbon emission accounting for waste incineration. This is the first application of ML prediction combined with balance methods in a waste incineration plant. The ML models' precise prediction of \(\text{CO}_2\)-G offers a reliable approach to estimating fossil \(\text{CO}_2\) emissions from waste incineration. This novel approach provides a fresh perspective for carbon emissions accounting in waste incineration plants and offers valuable recommendations for their practical operation. The majority of waste incineration plants have similar operation modes, and the optional input variables are basically the same. Therefore, the methods for model variable selection, training, and validation in this work have broad prospects in applications to other waste incineration plants.

In previous studies, the composition of flue gas and boiler-related parameters in waste incineration plants and coal-fired power plants were predicted. These predictions encompass variables such as oxygen levels, \(\text{NO}_x\) emissions, and steam volume. The primary goal of these studies has been to establish early warning systems for pollutant concentration and to enhance the control and stability of boiler systems during operation. Remarkably, despite some research in these areas, there has been a noticeable absence of studies addressing the real-time prediction of GHG emissions specifically from waste incineration plants, and this paper takes steps to address this gap to some extent.

To effectively monitor the operating data of waste incineration plants, it is strongly recommended to include additional variables related to the incinerator, waste heat boiler, and flue gas treatment system that were not addressed in this study. These variables include the outlet gas temperature of the furnace, primary and secondary air volumes, and dosage of chemicals added to the flue gas treatment system. These variables had significant impacts on the \(\text{O}_2\)-G, F-S, and \(\text{H}_2\text{O}\)-G, which are the important characteristic variables for predicting \(\text{CO}_2\)-G. Therefore, it is necessary to monitor and retain the data related to these variables to further enhance the accuracy and reliability of the ML models.

Based on an actual investigation of the waste incineration plant, it was observed that these variables were already being monitored daily. However, for data with a high monitoring frequency, such as the primary air volume, only data from the past few days were retained due to the large amount of data generated. Other parameters, such as the dosage of chemicals added to the flue gas treatment system, were only monitored and recorded once a month, which is insufficient for model-building purposes. Therefore, it is necessary to adjust the monitoring and retention frequency of the waste incineration plant operation data. One potential approach is to save hourly averages of data with a high monitoring frequency, such as the primary air volume, to enrich the model input variables. For data with a low monitoring frequency, such as the dosage of chemicals added to the flue gas treatment system, it is crucial to increase the monitoring frequency and record daily dosage data. The model could then better analyze the influencing factors of important characteristic variables, enabling the development and improvement of incineration operating strategies. By monitoring and retaining relevant operational variables with appropriate frequency adjustments, waste incineration plants can enhance their data-driven monitoring and control capabilities, leading to more efficient and environmentally friendly waste management practices.

4. CONCLUSIONS

This study developed a data-driven approach for predicting the \(\text{CO}_2\) concentration in MSW incineration plants using various operating data and analyzed the importance of the model features. A novel method for determining the \(\text{CO}_2\) emissions from waste incineration plants is proposed. Literature research, theoretical analysis, and numerical model calculations were conducted to validate the effectiveness of the predictive model based on an RF model, which achieved a test set \(R^2\) value of 0.932, outperforming the XGBoost model with a test set \(R^2\) value of 0.903.

The key influencing factors in predicting \(\text{CO}_2\)-G from MSW incineration plants were identified as F-S, P-S, P-G, \(\text{H}_2\text{O}\)-G, and PM-G. By selecting the important input feature variables through an FIR analysis and retraining the model, the prediction performance was comparable to that of the original model. The RF model achieved a test set \(R^2\) value of 0.917, while the XGBoost model achieved a test set \(R^2\) value of 0.894.

The predicted \(\text{CO}_2\)-G obtained from the ML models could be integrated with the balance method to calculate the direct carbon emissions from waste incineration. The accounting

## Page 9

results using predicted data from the models (RF_1:291.49 ± 53.78 kgCO₂-eq/t, XGBoost_1:283.38 ± 50.36 kgCO₂-eq/t) were comparable to those obtained using CO₂ monitoring data for mass balance calculations (269.21 ± 40.17 kgCO₂-eq/t) and those based on the physical composition of waste (257.59 kgCO₂-eq/t).

Overall, the study demonstrates that predicting CO₂_G using ML models is a reliable approach for estimating fossil CO₂ emissions from waste incineration, addressing the labor-intensive and data-lagging aspects of carbon emission accounting in waste incineration. The proposed method offers a promising solution for incineration plants to obtain CO₂_G without a gas analyzer or to check the measured data in real time, showing a broad prospect in applications in various waste incineration plants. It can enhance the accuracy and efficiency of carbon emissions accounting in waste incineration processes, offering both data and theoretical foundations for reducing greenhouse gas emissions from waste incineration. The data-driven method provides a reference for promoting intelligent incineration with more efficient monitoring and feedforward and feedback control in the future.

**ASSOCIATED CONTENT**

**Supporting Information**

The Supporting Information is available free of charge at https://pubs.acs.org/doi/10.1021/acsestengg.3c00461.

Including detailed description of the balance method; physical and chemical properties of MSW; principal component variance; performance comparison of RF and XGBoost model on test set; and performance of other ML models except RF and XGBoost models (PDF)

**AUTHOR INFORMATION**

**Corresponding Authors**

**Yifei Ma** – Institute of Waste Treatment & Reclamation, Tongji University, Shanghai 200092, P. R. China; Shanghai Institute of Pollution Control and Ecological Security, Shanghai 200092, P. R. China; © orcid.org/0000-0002-6767-4750; Email: zhanghua_tj@tongji.edu.cn

**Shengjun Yan** – China TIANYING Inc., Hai'an 226602, P. R. China; Email: zgtysyj@cnty.cn

**Authors**

**Yifei Ma** – Institute of Waste Treatment & Reclamation, Tongji University, Shanghai 200092, P. R. China

**Pin-Jing He** – Institute of Waste Treatment & Reclamation, Tongji University, Shanghai 200092, P. R. China; Shanghai Institute of Pollution Control and Ecological Security, Shanghai 200092, P. R. China; © orcid.org/0000-0002-7105-7376

**Fan Lü** – Institute of Waste Treatment & Reclamation, Tongji University, Shanghai 200092, P. R. China; Shanghai Institute of Pollution Control and Ecological Security, Shanghai 200092, P. R. China; © orcid.org/0000-0002-8496-3941

**Debiao Cao** – China TIANYING Inc., Hai'an 226602, P. R. China

**Hongju Mao** – China TIANYING Inc., Hai'an 226602, P. R. China

**Dan Jiang** – China TIANYING Inc., Hai'an 226602, P. R. China

**Author Contributions**

CRediT: Yifei Ma conceptualization, data curation, investigation, methodology, software, visualization, writing-original draft; Pin-Jing He funding acquisition, project administration, resources, supervision; Fan Lü supervision, writing-review & editing; Hua Zhang conceptualization, methodology, supervision, writing-review & editing; Shengjun Yan data curation, resources; Debiao Cao data curation; Hongju Mao data curation; Dan Jiang data curation.

**Notes**

The authors declare no competing financial interest.

**ACKNOWLEDGMENTS**

The authors acknowledge the support from the National Key R&D Program of China (2020YFC1910100) and China TIANYING Inc.

**REFERENCES**

(1) Hwang, K. L.; Choi, S. M.; Kim, M. K.; Heo, J. B.; Zoh, K. D. Emission of greenhouse gases from waste incineration in Korea. J. Environ. Manage. 2017, 196, 710–718.

(2) Sector by Sector: Where do Global Greenhouse Gas Emissions Come from?. https://ourworldindata.org/ghg-emissions-by-sector (accessed Dec 27, 2023).

(3) 4 charts explain greenhouse gas emissions by countries and sectors. https://www.wri.org/insights/4-charts-explain-greenhouse-gas-emissions-countries-and-sectors (accessed Dec 27, 2023).

(4) Xu, P.; Jin, Y.; Cheng, Y. Thermodynamic analysis of the gasification of municipal solid waste. Engineering 2017, 3 (3), 416–422.

(5) Chen, W.; He, C.; Zhuo, X.; Wang, F.; Li, Q. Comprehensive evaluation of dissolved organic matter molecular transformation in municipal solid waste incineration leachate. Chem. Eng. J. 2020, 400, No. 126003.

(6) Municipal waste statistics. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Municipal_waste_statistics (accessed Dec 27, 2023).

(7) Pfadt-Trilling, A. R.; Volk, T. A.; Fortier, M. O. P. Climate change impacts of electricity generated at a waste-to-energy facility. Environ. Sci. Technol. 2021, 55 (3), 1436–1445.

(8) Han, X.; Chang, H.; Wang, C.; Tai, J.; Karellas, S.; Yan, J.; Song, L.; Bi, Z. Tracking the life-cycle greenhouse gas emissions of municipal solid waste incineration power plant: A case study in Shanghai. J. Clean. Prod. 2023, 398, No. 136635.

(9) Bisinella, V.; Hulgaard, T.; Riber, C.; Damgaard, A.; Christensen, T. H. Environmental assessment of carbon capture and storage (CCS) as a post-treatment technology in waste incineration. Waste Manage. 2021, 128, 99–113.

(10) Liao, N.; Bolyard, S. C.; Lü, F.; Yang, N.; Zhang, H.; Shao, L.; He, P. Can waste management system be a greenhouse gas sink? Perspective from Shanghai, China. Resour., Conserv. Recycl. 2022, 180, No. 106170.

(11) Anshassi, M.; Sackles, H.; Townsend, T. G. A review of LCA assumptions impacting whether landfilling or incineration results in less greenhouse gas emissions. Resour., Conserv. Recycl. 2021, 174, No. 105810.

(12) Zhao, Q.; Tang, W.; Han, M.; Cui, W.; Zhu, L.; Xie, H.; Li, W.; Wu, F. Estimation of reduced greenhouse gas emission from municipal solid waste incineration with electricity recovery in prefecture- and county-level cities of China. Sci. Total Environ. 2023, 875, No. 162654.

(13) Fellner, J.; Cencic, O.; Rechberger, H. A new method to determine the ratio of electricity production from fossil and biogenic

## Page 10

sources in waste-to-energy plants. Environ. Sci. Technol. 2007, 41 (7), 2579–2586.  
(14) Jones, F. C.; Blomqvist, E. W.; Bisailon, M.; Lindberg, D. K.; Hupa, M. Determination of fossil carbon content in Swedish waste fuel by four different methods. Waste Manage. Res. 2013, 31 (10), 1052–1061.  
(15) Kang, S.; Cho, S. H.; Cho, C.; Jeon, E. C. Fossil carbon fraction of industrial waste incineration and optimal cycle for measurement. Energy Environ. 2020, 31 (7), 1191–1199.  
(16) Lee, Y. J.; Go, Y. J.; Yoo, H. N.; Choi, G. G.; Park, H. Y.; Kang, J. G.; Lee, W. S.; Shin, S. K. Measurement and analysis of biomass content using gas emissions from solid refuse fuel incineration. Waste Manage. 2021, 120, 392–399.  
(17) de Gouw, J. A.; Parrish, D. D.; Frost, G. J.; Trainer, M. Reduced emissions of CO₂, NOx, and SO₂ from U.S. power plants owing to switch from coal to natural gas with combined cycle technology. Earth's Future 2014, 2 (2), 75–82.  
(18) Yu, S.; Wei, Y. M.; Guo, H.; Ding, L. Carbon emission coefficient measurement of the coal-to-power energy chain in China. Appl. Energy 2014, 114, 290–300.  
(19) Kotowicz, J.; Balicki, A. Enhancing the overall efficiency of a lignite-fired oxyfuel power plant with CFB boiler and membrane-based air separation unit. Energy Convers. Manage. 2014, 80, 20–31.  
(20) Xia, W.; Jiang, Y.; Chen, X.; Zhao, R. Application of machine learning algorithms in municipal solid waste management: A mini review. Waste Manage. Res. 2022, 40 (6), 609–624.  
(21) Lan, D.-Y.; He, P.; Qi, Y.; Wu, T.; Xian, H.; Wang, R.; Lü, F.; Zhang, H.; Long, J. Machine learning and hyperspectral imaging-aided forecast for the share of biogenic and fossil carbon in solid waste. ACS Sustainable Chem. Eng. 2023, 11 (10), 4020–4029.  
(22) Wu, T.-W.; He, P.; Lan, D.; Lü, F.; Long, J.; Zhang, H. Application of XGBoost for fast identification of typical industrial organic waste samples with near-infrared hyperspectral imaging. ACS EST Eng. 2023, 3 (6), 841–850.  
(23) Shaha, A. P.; Singamsetti, M. S.; Tripathy, B. K.; Srivastava, G.; Bilal, M.; Nkenyerere, L. Performance prediction and interpretation of a refuse plastic fuel fired boiler. IEEE Access 2020, 8, 117467–117482.  
(24) Effendy, N.; Kurniawan, E. D.; Dwiantoro, K.; Arif, A.; Muddin, N. The prediction of the oxygen content of the flue gas in a gas-fired boiler system using neural networks and random forest. IAES Int. J. Artif. Intell. IJ-AI 2022, 11 (3), 923–929.  
(25) Norhayati, I.; Rashid, M. Adaptive neuro-fuzzy prediction of carbon monoxide emission from a clinical waste incineration plant. Neural Comput. Appl. 2018, 30 (10), 3049–3061.  
(26) Zhu, C.; Shi, P.; Li, Z.; Li, M.; Zhang, H.; Ding, T. In Carbon Emission Prediction of Thermal Power Plants Based on Machine Learning Techniques, 2022 5th International Conference on Energy, Electrical and Power Engineering (CEEPE); IEEE, 2022; pp 1142–1146.  
(27) Yuan, X.; Suvarna, M.; Low, S.; Dissanayake, P. D.; Lee, K. B.; Li, J.; Wang, X.; Ok, Y. S. Applied machine learning for prediction of CO₂ adsorption on biomass waste-derived porous carbons. Environ. Sci. Technol. 2021, 55 (17), 11925–11936.  
(28) Shwartz-Ziv, R.; Armon, A. Tabular data: Deep learning is not all you need. Inf. Fusion 2022, 81, 84–90.  
(29) Zhao, X.-g.; Jiang, G.; Li, A.; Wang, L. Economic analysis of waste-to-energy industry in China. Waste Manage. 2016, 48, 604–618.  
(30) Zhu, X.; Wang, X.; Ok, Y. S. The application of machine learning methods for prediction of metal sorption onto biochars. J. Hazard. Mater. 2019, 378, No. 120727.  
(31) Liu, C. Risk prediction of digital transformation of manufacturing supply chain based on principal component analysis and backpropagation artificial neural network. Alexandria Eng. J. 2022, 61 (1), 775–784.  
(32) Breiman, L. Random forests. Mach. Learn. 2001, 45 (1), 5–32.  
(33) Nguyen, X. C.; Nguyen, T. T. H.; La, D. D.; Kumar, G.; Rene, E. R.; Nguyen, D. D.; Chang, S. W.; Chung, W. J.; Nguyen, X. H.; Nguyen, V. K. Development of machine learning - based models to forecast solid waste generation in residential areas: A case study from Vietnam. Resour., Conserv. Recycl. 2021, 167, No. 105381.  
(34) Chen, T.; Guestrin, C. In XGBoost: A Scalable Tree Boosting System, Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining; ACM, 2016; pp 785–794.  
(35) Ni, L.; Wang, D.; Wu, J.; Wang, Y.; Tao, Y.; Zhang, J.; Liu, J. Streamflow forecasting using extreme gradient boosting model coupled with Gaussian mixture model. J. Hydrol. 2020, 586, No. 124901.  
(36) Wu, J.; Chen, X.; Zhang, H.; Xiong, L.; Lei, H.; Deng, S. Hyperparameter optimization for machine learning models based on Bayesian optimization. J. Electron. Sci. Technol. 2019, 17 (1), 26–40.  
(37) Belete, D. M.; Huchaiab, M. D. Grid search in hyperparameter optimization of machine learning models for prediction of HIV/AIDS test results. Int. J. Comput. Appl. 2022, 44 (9), 875–886.  
(38) Chou, J. S.; Tsai, C. F.; Pham, A. D.; Lu, Y. H. Machine learning in concrete strength simulations: Multi-nation data analytics. Constr. Build. Mater. 2014, 73, 771–780.  
(39) Shahbaz, M.; AlNous, A.; Ghiat, I.; Mckay, G.; Mackey, H.; Elkhalifa, S.; Al-Ansari, T. A comprehensive review of biomass based thermochemical conversion technologies integrated with CO₂ capture and utilisation within BECCS networks. Resour., Conserv. Recycl. 2021, 173, No. 105734.  
(40) Yu, Q.; Li, H. Life cycle environmental performance of two restaurant food waste management strategies at Shenzhen, China. J. Mater. Cycles Waste Manage. 2021, 23 (2), 826–839.  
(41) Leinweber, D. J. Stupid data miner tricks. J. Invest. 2007, 16 (1), 15–22.  
(42) Kang, M.-C.; Yoo, D.-Y.; Gupta, R. Machine learning-based prediction for compressive and flexural strengths of steel fiber-reinforced concrete. Constr. Build. Mater. 2021, 266, No. 121117.  
(43) Disha, R. A.; Waheed, S. Performance analysis of machine learning models for intrusion detection system using Gini impurity-based weighted random forest (GIWRF) feature selection technique. Cybersecurity 2022, 5 (1), No. 1, DOI: 10.1186/s42400-021-00103-8.  
(44) Ben Jabeur, S.; Stef, N.; Carmona, P. Bankruptcy prediction using the XGBoost algorithm and variable importance feature engineering. Comput. Econ. 2023, 61 (2), 715–741.  
(45) Magnanelli, E.; Tranás, O. L.; Carlsson, P.; Mosby, J.; Becian, M

## Page 11

cancerator by fully tuned minimal RBF neural networks. J. Process Control 2011, 21 (1), 164-172.

CAS BIOFINDER DISCOVERY PLATFORM™

ELIMINATE DATA SILOS. FIND WHAT YOU NEED, WHEN YOU NEED IT.

A single platform for relevant, high-quality biological and toxicology research

Streamline your R&D

