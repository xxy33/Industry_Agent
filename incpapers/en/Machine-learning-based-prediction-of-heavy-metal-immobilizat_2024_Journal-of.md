## Page 1

Machine learning-based prediction of heavy metal immobilization rate in the solidification/stabilization of municipal solid waste incineration fly ash (MSWIFA) by geopolymers

Lisheng Guo \(^{a}\), Xin Xu \(^{a,}\) \(^{a}\), Qing Wang \(^{a}\), Junboum Park \(^{b}\), Haomin Lei \(^{a}\), Lu Zhou \(^{a}\), Xinhai Wang \(^{a}\)

\(^{a}\) College of Construction Engineering, Jilin University, Changchun 130026, China  
\(^{b}\) Department of Civil and Environment Engineering, Seoul National University, Seoul 08826, Republic of Korea

H I G H L I G H T S

• Eight machine learning models were used to predict heavy metal immobilization rate.
• GB model demonstrated the best predictive performance.
• ML models provide guidance for experimental design, reducing redundant experiments.
• A software was developed to enable anyone to access the prediction model.

G R A P H I C A L A B S T R A C T

A R T I C L E I N F O

Keywords:  
Machine learning  
Geopolymer  
MSWIFA  
Heavy metal  
Solidification/stabilization

A B S T R A C T

Geopolymer is an environmentally friendly solidification/stabilization (S/S) binder, exhibiting significant potential for immobilizing heavy metals in municipal solid waste incineration fly ash (MSWIFA). However, due to the diversity in geopolymer raw materials and heavy metal properties, predicting the heavy metal immobilization rate proves to be challenging. In order to enhance the application of geopolymers in immobilizing heavy metals in MSWIFA, a universal method is required to predict the heavy metal immobilization rate. Therefore, this study employs machine learning to predict the heavy metal immobilization rate in S/S of MSWIFA by geopolymers. A gradient boosting regression (GB) model with superior performance (R² = 0.9214) was obtained, and a graphical user interface (GUI) software was developed to facilitate the convenient accessibility of researchers. The feature categories influencing heavy metal immobilization rate are ranked in order of importance as heavy metal properties > geopolymer raw material properties > curing conditions > alkali activator properties. This study facilitates the rapid prediction, improvement, and optimization of heavy metal immobilization in S/S of MSWIFA by geopolymers, and also provides a theoretical basis for the resource utilization of industrial solid waste, contributing to the environmental protection.

* Corresponding author.  
E-mail address: xuxinju@jlu.edu.cn (X. Xu).

https://doi.org/10.1016/j.jhazmat.2024.133682  
Received 14 December 2023; Received in revised form 29 January 2024; Accepted 30 January 2024  
Available online 2 February 2024  
0304-3894/© 2024 Elsevier B.V. All rights reserved.

## Page 2

1. Introduction

Annually, the global production of municipal solid waste (MSW) exceeds 2 billion tons, and its disposal issues have attracted significant attention from the international community [1]. The incineration of MSW has proven to be an effective method for achieving a volumetric reduction of up to 90% and a weight reduction of 70%, and the substantial thermal energy generated during the incineration process can be used for electrical energy production [2,3]. Many countries and regions listed incineration as a primary method for MSW disposal, such as Japan (78.5%), UK (38.4%), China (30%), and EU (27.4%) [4]. While incineration technology significantly reduces the volume of MSW, the incineration process generates MSW incineration fly ash (MSWIFA). Particularly, heavy metals present in MSW, instead of degrading during waste recycling or incineration processes, are transferred to the MSWIFA [2]. Heavy metals typically constitute approximately 0.5% of the weight of MSWIFA, and the common heavy metals found in MSWIFA are Cu, Zn, Pb, Cd, Cr, and Ni [5]. If MSWIFA, containing hazardous heavy metals, is directly deposited in landfills, the leaching of heavy metals may occur under the influence of rainwater or waste leachate, which in turn may result in immeasurable environmental impacts in the vicinity of the sites [6]. Hence, the pretreatment of MSWIFA is a necessary environmental protection measure [7].

Thermal treatment, pre-washing, selective leaching, and solidification/stabilization (S/S) are commonly employed technologies for the treatment of MSWIFA [2,8]. However, thermal treatment necessitates a substantial energy consumption; pre-washing consumes significant water resources while generating a considerable volume of wastewater; selective leaching is effective for the removal of individual heavy metal, yet the diversity and complexity of heavy metals in MSWIFA make the cost of complete removal relatively high [8,9]. S/S is a process that mixes pollutants with binders, facilitating the capture or immobilization of contaminants within solid structures through the formation of lattice structures or chemical bonds, thereby reducing the mobility or leachability of hazardous components. Ordinary Portland cement (OPC) as a well-performing S/S binder, has been proven by many studies for its effectively immobile heavy metals in MSWIFA [10,11]. However, the production process of OPC involves substantial energy consumption and simultaneously results in substantial \(CO_2\) emissions, rendering it environmentally friendly. Therefore, many scholars consider the selection of S/S binders in favor of alkali activated-cementitious materials characterized by low carbon footprint, environmental friendliness, and economic viability [8,12].

Geopolymer is a three-dimensional networked alkali-activated cementitious material characterized by a stable physical structure and chemical properties. Due to its low carbon footprint, high early strength, superior resistance to abrasion and corrosion, it is considered by many scholars as a substitute for OPC [6,7,13-16]. Present research findings indicate that geopolymers exhibit commendable S/S effects on heavy metals, such as copper (Cu), lead (Pb), cadmium (Cd), zinc (Zn), chromium (Cr) and nickel (Ni) [6,17-19]. MSWIFA inherently lacks the Si and Al phases required for geopolymer preparation, and is usually synergized with other high pozzolanic materials rich in these elements, such as metakaolin, fly ash, ground granulated blast-furnace slag and zeolites. However, MSWIFA possesses substantial CaO content resulting from the incineration process involving lime, which plays an important role in the formation of C-(A)-S-H in geopolymers, thereby enhancing the immobilization of heavy metals [6,20,21]. Presently, researches on the S/S of MSWIFA using geopolymers primarily focused on heavy metal immobilization rate, microscopic structural analysis, and investigations into the mechanisms of heavy metal immobilization. In order to optimize the utilization of geopolymers for the S/S of MSWIFA, it is necessary to refine the design of mixing ratio of geopolymers and investigate the effect of various parameters on heavy metal immobilization rate [20]. The conventional orthogonal experimental design and response surface methodology are widely adopted and valuable experimental design techniques, facilitating the examination of interrelationships among different parameters and their impacts on response variables [17, 20]. But the models derived from these methodologies are only applicable to specific types of geopolymers, limiting their ability to comprehensively analyze the diversity of geopolymer precursors, the variability of alkali activators, and the diversity of heavy metals. Predicting the heavy metal immobilization rate in the S/S of MSWIFA by geopolymers accurately and reliably through conventional experimental method is unfeasible.

Machine learning (ML), as a branch of artificial intelligence, is a data-driven technology capable of learning non-linear relationships between input values with multidimensional features and their corresponding output values, thereby providing a precise regression prediction model. In recent years, ML has been applied in predicting the adsorption capacity of biochar for heavy metals in water and soil, concrete strength, and the strength of geopolymers [20,22-26]. ML provided the universal solution models for research in these material domains, offering rapid design and prediction methods for practical applications, while also providing insightful perspectives for experimental principle investigations. Given the complex multidimensional features involved in S/S of MSWIFA by geopolymers, ML is highly suitable for predictive research on its heavy metal immobilization rate. However, there is presently lack of relevant research content in the existing literature.

In order to supplement the research domain, this study aims to apply ML technique to predict the heavy metal immobilization rate in the S/S of MSWIFA by geopolymers and provide reference value for the understanding of immobilization mechanisms. Initially, literature mining from publicly accessible research papers was conducted, followed by data computation and processing to establish a dataset. Eight ML models were selected for training on the dataset to derive the optimized regression prediction model with the best performance. Subsequently, an explanation analysis of the optimized model was conducted to investigate the impact of the input features on the heavy metal immobilization rate. A graphical user interface (GUI) software was also developed for the convenient and direct application of the obtained ML model. This study contributes to predicting the heavy metal immobilization rate in the S/S of MSWIFA by geopolymers, offering guidance for the selection of geopolymer raw materials and the design of mix proportions.

2. Materials and methods

2.1. Methodology

Fig. 1 illustrates the detailed methodology employed in this study. The first part is to organize the collected data from literatures into a dataset containing thirteen input features in four categories and the heavy metal immobilization rate as the output feature. The second part is to train and test eight ML models on standardized training and testing sets, followed by hyperparameter tuning to obtain the optimized ML model. The third part is to analyze the optimized ML model to investigate the importance and influence of each input feature on the heavy metal immobilization rate. In addition, this study also develop a GUI software facilitates the application of ML model in engineering practices. All programming in this study was performed by Python 3.11.5.

2.2. Data collection and preprocessing

The research articles selected for this study was retrieved by searching relevant experimental papers on the S/S of MSWIFA by geopolymers from publicly literatures [6-8,21,27]. The heavy metal immobilization rate is the output feature that the ML models aim to predict, and its calculation is defined by Eq. (1) [7,27]:

## Page 3

Table 1Input features and the selection basis.

| Category                  | Input features                                                                 | Selection basis |
|---------------------------|-----------------------------------------------------------------------------|-----------------|
| geopolymer raw material properties | \( n(\text{SiO}_2)/n(\text{Al}_2\text{O}_3) \)                                                | The ratio of Si/Al significantly influences the structure, mechanical properties, and chemical stability of geopolymers [29]. |
|                         | \( n(\text{SiO}_2)/n(\text{CaO}) \)                                                             | Geopolymers with higher calcium content typically exhibit superior performance [20]. |
|                         | \( \text{Fe}_2\text{O}_3 (\%) \)                                                               | Iron oxides have good adsorption capabilities for heavy metal ions [30]. |
|                         | \( \text{Na}_2\text{O} (\%) \)                                                               | The alkalinity of the geopolymer raw materials affects the degree of geopolymerization [31]. |
| curing conditions        | temperature (°C)                                                                   | Temperature plays an important role in the formation rate and structure of geopolymers [8]. |
|                         | curing time (d)                                                                      | Curing time is the crucial factor in the formation process of geopolymers [20]. |
| alkali activator properties | liquid/solid                                                                       | The liquid/solid ratio significantly influences the geopolymerization and the resulting structure [32]. |
|                         | alkali equivalent (%)                                                                  | The alkali equivalent greatly influences the alkali activation of geopolymers [6]. |
|                         | activator modulus                                                                   | It is the crucial parameter in the alkali activators, playing a key role in the alkali activation [33]. |
| heavy metal properties   | heavy metal valence                                                                  | The heavy metal valence is a significant influencing factor in the mechanism of geopolymer S/S of heavy metal metals [18]. |
|                         | initial concentration (mg/L)                                                           | It is an important factor for any binder used for S/S of heavy metals [34]. |
|                         | heavy metal electronegativity                                                         | This plays an important role in the formation of stable chemical bonds for heavy metals in geopolymers [17]. |
|                         | radius of hydrated heavy metal ions (Å)                                            | The radius of hydrated heavy metal ions highly influences the immobilization of heavy metal ions through ion exchange in geopolymers [35]. |

2.3. ML preparation

Table S1 presents the descriptive statistical data for the thirteen input features and one output feature, including mean value (mean), standard deviation (std), minimum value (min), 25th percentile (25%), median value (50%), 75th percentile (75%), and maximum value (max).

| Data collection and preprocessing | Model training and testing | Model explanation and application |
|----------------------------------|-----------------------------|-----------------------------------|
| Input features (13):               |                             |                                   |
| Geopolymer raw material properties |                             |                                   |
| \( n(\text{SiO}_2)/n(\text{Al}_2\text{O}_3) \) |                             |                                   |
| \( \text{Fe}_2\text{O}_3 (\%) \) |                             |                                   |
| \( \text{Na}_2\text{O} (\%) \) |                             |                                   |
| \( \text{SiO}_2)/n(\text{CaO}) \) |                             |                                   |
| \( \text{Fe}_2\text{O}_3 (\%) \) |                             |                                   |
| \( \text{Na}_2\text{O} (\%) \) |                             |                                   |
| curing conditions            |                             |                                   |
| temperature (°C)             |                             |                                   |
| curing time (d)               |                             |                                   |
| alkali activator properties   |                             |                                   |
| liquid/solid                 |                             |                                   |
| activator modulus            |                             |                                   |
| heavy metal properties        |                             |                                   |
| initial concentration (mg/L) |                             |                                   |
| heavy metal electronegativity |                             |                                   |
| radius of hydrated heavy metal ions (Å) |                             |                                   |

## Page 4

It can be observed that there are scale differences among different input features, which may impact the learning of feature weights during the training of machine learning models. To ensure the stability and effectiveness of the machine learning models, data standardization is necessary to balance the impact of all features on the model. Thus, the data of input features were standardized using StandardScaler from scikit-learn 1.3.0, with the calculation equation defined as Eq. (2):

\[
z = \frac{x - \mu}{\sigma}
\]  

where \(z\) is the standardized data; \(x\) is the original data; \(\mu\) is the mean value; \(\sigma\) is the standard deviation.

2.4. ML modeling

In this study, eight ML models (Fig. 2) were employed to predict the heavy metal immobilization rate in S/S of MSWIFA by geopolymers, including K-nearest neighbors regression (KNN), Support vector machine regression (SVM), Decision tree regression (DT), Bootstrap aggregating regression (BA), Random forest regression (RF), Extra trees regression (ET), Gradient boosting regression (GB), and Extreme gradient boosting regression (XGB). The detailed description of ML models can be found in Supplementary Material.

It is necessary to split the dataset into training set and testing set in ML modeling. ML models learn from samples in the training set, capturing the relationships between input and output features, ultimately resulting in the generation of a ML regression model suitable for prediction. Testing set is utilized to assess the performance of the generated model, serving as the assessment of the model's generalization capabilities. It plays a crucial role in determining the effectiveness of the model in handling new data. The dataset in this study was randomly split into training set (80%) and testing set (20%) through the utilization of train_test_split in scikit-learn.

Hyperparameter tuning is a key step in ML, whereby the selection of appropriate hyperparameter combinations serves to enhance model performance and generalization capabilities. To obtain the optimal hyperparameters for the eight ML models employed in this study, the combination of RandomizedSearchCV and GridSearchCV in scikit-learn was used, while 10-fold cross-validation was applied to the search process to avoid overfitting.

In assessing the performance of the obtained ML models, eight commonly employed regression evaluation metrics were utilized: (1) coefficient of determination \((R^2)\), (2) degree of freedom adjusted coefficient of determination \((AR^2)\), (3) root mean squared error (RMSE), (4) root relative squared error (RSR), (5) mean absolute error (MAE), (6) mean absolute percentage error (MAPE), (7) symmetric mean absolute percentage error (SMAPE), (8) explained variance score (EVS). The optimal values for each evaluation metric are presented in Table 2, and their corresponding computational equations are defined by Eqs. (3-10):

\[
R^2 = 1 - \frac{\sum_{i=1}^n (y_i - \hat{y}_p)^2}{\sum_{i=1}^n (y_i - \bar{y})^2}
\]  

Fig. 2. Schematic diagram of ML models.

## Page 5

heavymetals under all conditions. Therefore, precise adjustments of the mix proportions are essential when designing the geopolymers in S/S of MSWIFA. Fig. 4 illustrates the Pearson correlation coefficients for all features. Positive values indicate a positive correlation between features, while negative values represent a negative correlation. The magnitude of the coefficient reflects the strength of the correlation, with larger absolute values indicating a stronger correlation. It can be observed that the absolute values of the Pearson correlation coefficients between all input features and the immobilization rate are below 0.5, indicating a non-linear relationship between the immobilization rate and these input features. It further illustrates the necessity and suitability of employing ML methods for predicting heavy metal immobilization rate in the S/S of MSWIFA by geopolymers.

3.2. Comparison of model performance

Eight ML models were employed to learn and optimize on the same training set, and the optimal hyperparameters for each model are presented in Table 3. Then the optimal hyperparameters were applied to the respective ML models for predicting the heavy metal immobilization rates on the testing set. The comparative results between the predicted values and experimental values for the eight ML models on both training and testing sets are illustrated in Fig. 5. A greater concentration of data points near the 45° diagonal line in the figure indicates a superior performance of the model. It is evident that, with the exception of SVM model, other models exhibited \( R^2 \) values exceeding 0.9 on the training set. However, only GB model demonstrated a \( R^2 \) value exceeding 0.9 on the testing set. Fig. 6 illustrates the residual plots and corresponding distribution charts of the selected models on both training and testing sets. The model is considered reliable when the residual data points exhibit closer proximity to the zero line and conform to a normal distribution. The results show that the residuals of the GB model are notably concentrated around the zero value on both training and testing sets, demonstrating its superior performance. In order to further evaluate the performance of the eight ML models, Table S2 shows the values of eight evaluation metrics for these models and plots them on the radar charts in Fig. 7. As depicted in the figure, the closer proximity of evaluation metrics to the center of the radar charts represents better model performance. ET model demonstrates the highest predictive accuracy on the training set; however, its performance significantly declines on the testing set. This suggests that ET model exhibits a great learning capability on this dataset but relatively weak generalization ability. GB model shows the highest predictive accuracy on the testing set, indicating its superior generalization ability. Despite XGB being an improved algorithm over GB, it does not show better performance on this dataset. This observation may be attributed to the suitability of XGB for applications on large-scale datasets, whereas the GB model appears to be more appropriate for light-weight datasets [36]. After comprehensively considering the predictive comparison plots, residual plots and distribution, and eight evaluation metrics, GB model is selected as the most accurate and reliable ML model for further research due to its superior performance on both training and testing sets.

3.3. Feature importance

GB model algorithm calculates the importance of each input feature during the iterative learning on the training set, which can be employed to understand the contributory magnitude of each input feature in the prediction process. Fig. 8 illustrates the importance of thirteen input features in predicting the heavy metal immobilization rate. Initial concentration (mg/L) is the most important feature, corresponding to the critical issue of heavy metal immobilization in the S/S of MSWIFA [6]. Radius of hydrated heavy metal ions (Å), Fe₂O₃ (%) and n(SiO₂)/n(Al₂O₃) are the subsequently three important features, indicating that these values should be given priority during the design of S/S of MSWIFA by geopolymers. Although a high correlation with the radius of

### Table 2
Optimal values for evaluation metrics.

| Metrics | \( R^2 \) | \( AR^2 \) | RMSE | RSR | MAE | MAPE | SMAPE | EVS |
|----------|---------|-----------|-------|-----|-----|------|------|-----|
| Ideal value | 1       | 1         | 0    | 0   | 0   | 0    | 0     | 1   |

### Table 3
Optimal values for evaluation metrics.

| Metrics | \( R^2 \) | \( AR^2 \) | RMSE | RSR | MAE | MAPE | SMAPE | EVS |
|----------|---------|-----------|-------|-----|-----|------|------|-----|
| Ideal value | 1       | 1         | 0    | 0   | 0   | 0    | 0     | 1   |

## Page 6

hydrated heavy metal ions (Å) is observed for heavy metal electronegativity and heavy metal valence in Fig. 4, their low importance indicates that the mechanism of heavy metal immobilization in S/S of MSWIFA by geopolymers is primarily associated with the radius of heavy metal ions. Curing time (d) and temperature (°C) play an important role in the strength development of geopolymers [8,20]. However, their low importance for the heavy metal immobilization rate suggests that geopolymers can effectively immobilize the heavy metals in MSWIFA under short-term and elevated-temperature conditions. The features \(\text{Na}_2\text{O} (\%)\), \(\text{n}(\text{SiO}_2)/\text{n}(\text{CaO})\), alkali equivalent (\%), and liquid/solid exhibit low importance, indicating that despite playing crucial roles in the strength and structure of geopolymers, they are not important in the heavy metal immobilization. Upon comprehensive consideration of the four feature categories, it is evident that heavy metal properties play the most important role in predicting heavy metal immobilization rate. Therefore, in the design of geopolymers, priority should be given to the investigation of the heavy metal properties in MSWIFA. Geopolymer raw material properties constitute the second most important category, indicating that it is necessary to carefully design the mix proportions of geopolymers. The categories of curing conditions and alkali activator properties exhibit low importance in predicting heavy metal immobilization rate, enabling detailed design considerations when there are strength requirements for geopolymers.

3.4. Feature impact

3.4.1. Partial dependence plot (PDP)

Partial dependence plot (PDP) is a tool utilized in ML to visually interpret the relationship between an individual feature and target variable. It illustrates how the values of a specific feature influence the predictions of the ML model while holding other features constant. Fig. 9 displays the PDPs for the thirteen input features, sorted in descending order of feature importance. Initial concentration (mg/L) is the most important feature influencing the heavy metal immobilization rate. The heavy metal immobilization rate exhibits a trend of initially increasing and subsequently decreasing with the elevation of the initial concentration. At low initial concentrations of heavy metals, a small amount of heavy metals precipitate with the excess alkali in geopolymers [37], resulting in the leaching during the TCLP experiment under acidic conditions. With an increase in the initial concentration, a substantial amount of heavy metals is immobilized within the geopolymer matrix through physical encapsulation, ion exchange, and adsorption, resulting in an increasing immobilization rate [35]. When the concentration of heavy metals become excessively high, the active sites of the geopolymers that react with heavy metals become saturated, leading to a decline in the immobilization rate.

The radius of hydrated heavy metal ions (Å) is the second most

## Page 7

Table 3
Hyperparameters of ML models.

| Models | Hyperparameters |
|--------|------------------|
| KNN    | n_neighbors = 3, weights = 'uniform', algorithm = 'auto', p = 2 |
| SVM    | C = 510, kernel = 'rbf', gamma = 'scale' |
| DT    | max_depth = 11, max_features = 'sqrt', min_samples_split = 4, max_leaf_nodes = None, criterion = 'squared_error' |
| BA    | n_estimators = 1650, max_features = 1.0, max_samples = 1.0 |
| RF    | n_estimators = 109, max_depth = None, max_features = 1.0, max_leaf_nodes = None, criterion = 'squared_error', max_samples = None, min_samples_leaf = 1, min_samples_split = 2 |
| ET    | n_estimators = 100, max_depth = None, max_features = 1.0, max_leaf_nodes = None, criterion = 'squared_error', max_samples = None, min_samples_leaf = 1, min_samples_split = 3 |
| GB    | n_estimators = 100, learning_rate = 0.08, max_depth = 3, max_features = None, min_samples_leaf = 1, min_samples_split = 1, alpha = 0.9, loss = 'squared_error' |
| XGB    | n_estimators = 1000, learning_rate = 0.1, alpha = 5, min_child_weight = 5 |

important input feature. The overall immobilization rate tends to decrease with the increase in the radius of hydrated heavy metal ions. This is primarily attributed to the higher ion activity of ions with smaller hydrated radius, facilitating heavy metal ions easier to bind with active sites on the geopolymers [38]. Smaller hydrated ions are also diffuse more easily into the geopolymer matrix and thereby become physically encapsulated or chemically bonded. In addition, hydrated heavy metal ions with larger radius typically possess greater hydration energies, making them more inclined to remain in the external structure rather forming close association with the geopolymers [39]. Therefore, heavy metals with larger hydrated ion radius require particular attention in the S/S of MSWIFA by geopolymers.

The third most important input feature is Fe₂O₃ (%). With an increase in the content of Fe₂O₃, the heavy metal immobilization rate consistently decreases. Although Fe₂O₃ being generally considered as a commendable adsorbent for heavy metals [30], it exhibits an adverse impact on the S/S of MSWIFA by geopolymers. The dense three-dimensional network structure of geopolymers will be damaged with the increase in Fe₂O₃ content, resulting in an elevation in porosity and a reduction in strength [40]. While Fe₂O₃ can enhance the adsorption capacity of geopolymers for heavy metals, the resulting loose structure renders geopolymers easy to damage in acidic environments, leading to a decrease in heavy metal immobilization rate. Hence, in the selection of geopolymer raw materials, it is advisable to avoid choosing aluminosilicate materials with high Fe₂O₃ content.

The next important feature influencing heavy metal immobilization rate is n(SiO₂)/n(Al₂O₃). The higher the value of n(SiO₂)/n(Al₂O₃), the lower the heavy metal immobilization. The incorporation of Al₂O₃ into geopolymers can result in the formation of C-A-S-H and N-A-S-H with denser structures and higher degree of cementation [41,42]. Geopolymers with a higher n(SiO₂)/n(Al₂O₃) also exhibit increased porosity [43]. This is a significant factor contributing to the decrease in heavy metal immobilization rate with the increase of n(SiO₂)/n(Al₂O₃). Heavy metal ions can also be immobilized by electrostatic interaction with negatively charged [AlO₄]⁻ tetrahedra in geopolymers [17]. Moreover, the Al³⁺ in [AlO₄]⁻ tetrahedra can be replaced by heavy metal ions with similar radius, forming stable covalent bonds and becoming immobilized [35]. When selecting raw materials for geopolymer preparation to ensure a high immobilization rate of heavy metals, it is recommended to choose aluminosilicate materials with a high content of active

## Page 8

Fig. 5. Experimental immobilization rate vs. predicted immobilization rate for eight ML models.

## Page 9

aluminium.

The heavy metal electronegativity ranks as the fifth most important input feature influencing the heavy metal immobilization. For heavy metals with electronegativity greater than Si (1.90), they can attack the \([SiO_4]\) tetrahedra and form covalent bonds with oxygen atoms [17]. Furthermore, heavy metals with typically high electronegativity can form complexes by binding with various functional groups [44]. However, in the PDP interpretation, the increase in electronegativity results in a decrease in the heavy metal immobilization rate. It indicates that the immobilization of heavy metals through these two means is unstable and cannot persist under the acidic conditions of TCLP.

In predicting the heavy metal immobilization rate, curing time (d) is the sixth important input feature. Under the alkali activation, the aluminosilicate components in geopolymer raw materials undergo initial depolymerization, followed by repolymerization to form C-A-S-H and N-A-S-H [45,46]. With the increase in curing time, C-A-S-H and N-A-S-H gradually harden to form the stable geopolymer matrix. As C-A-S-H and N-A-S-H undergo hardening, heavy metals become more stably immobilized within the geopolymer matrix. Consequently, the heavy metal immobilization rate increases with the increasing curing time. To ensure a high immobilization rate in S/S of MSWIFA by geopolymers, it is advisable to prolong the curing time of geopolymers to prevent premature termination of their hydration process.

The \(\text{Na}_2\text{O}\) (%) is also an important feature influencing the heavy metal immobilization rate.

## Page 10

metallic immobilization rate. The immobilization rate exhibits a positive correlation with the alkalinity of geopolymer raw materials represented by \(\text{Na}_2\text{O} (\%)\). A higher alkalinity is more favorable for the progression of geopolymerization. The aluminosilicate materials in geopolymer raw materials fully dissolve in a high alkali concentration environment, resulting in geopolymers with low porosity, dense structure, and high strength [20,32]. Therefore, in environments with high alkali concentrations, heavy metals can be more effectively immobilized within geopolymers.

The heavy metal valence constitutes the eighth input feature influencing the heavy metal immobilization rate. With the increase in the valence of heavy metals, the corresponding immobilization rate decreases. Typically, heavy metal ions in higher valence tend to form larger hydrated ions by associating with a great number of water molecules [47]. This makes it more challenging for heavy metals to bind with active sites on the geopolymers, resulting in a decrease in the heavy metal immobilization rate in geopolymers. Moreover, heavy metal ions in higher valence tend to bind with more negatively charged sites on C-A-S-H and N-A-S-H compared to those in lower valence. Due to the limited quantity of these active sites, the number of heavy metals that can be immobilized decreases. Hence, geopolymers exhibit less effective immobilization of heavy metals in higher valence compared to lower valence.

The five input features with the lowest importance given by GB model are \(\text{n}(\text{SiO}_2)/\text{n}(\text{CaO})\), alkali equivalent (%), liquid/solid, temperature (℃), and activator modulus. These features were found to have impact on the strength and structure of geopolymers in experimental studies. However, they are considered unimportant for predicting the heavy metal immobilization rate. When designing the geopolymers for S/S of MSWIFA, a detailed investigation can be conducted if the geopolymers have high-strength performance requirements.

3.4.2. Shapley additive explanations (SHAP)

SHAP is a cooperative game theory method applicable for explaining the predicted output of any ML model [48]. It employs the concept of Shapley value from cooperative game theory to calculate the relative contributions of each input feature in all samples to the predictions of ML models, thereby providing local and global interpretations and improving the interpretability of the model. Fig. 10 presents the SHAP values for all input features, where redder data points indicating larger feature values and bluer data points indicating smaller values. A positive SHAP value indicates a positive contribution to the heavy metal immobilization rate, while a negative value represents a negative contribution. As depicted in Fig. 10, the overall contribution of the

![Fig. 7. Radar chart of evaluation metrics for eight ML models.](image)

![Feature importance](image)

![Feature importance](image)

## Page 11

Fig. 9. Partial dependence plots of thirteen input features.

## Page 12

features provided by SHAP is relatively consistent with the feature importance given by GB model, while the overall feature impact trend is also aligned with the results obtained from PDP. The initial concentration remains the input feature with the highest contribution level. Subsequently, the following seven input features with significant contribution levels are order as follows: radius of hydrated heavy metal ions (Å) > curing time (d) > Fe₂O₃ (%) > heavy metal electronegativity > heavy metal valence > n(SiO₂)/n(Al₂O₃) > Na₂O (%). When utilizing geopolymers for the S/S of MSWIFA, a thorough investigation into the heavy metal properties in MSWIFA should be conducted before designing other parameters. Alkali equivalent (%), temperature (°C), n (SiO₂)/n(CaO), activator modulus, and liquid/solid continue to be the five input features with lowest contribution levels, having minimal influence on the heavy metal immobilization rate within the data range.

3.5. Graphical user interface (GUI)

In this study, GB model demonstrates the best performance in predicting heavy metal immobilization rate. To provide convenient access for researchers and engineers to the predictive model developed in this study, a GUI software has been developed and released on GitHub (https://github.com/RRRRRAVENNNNN/MSWIFA). The operational interface of GUI software is illustrated in Fig. 11. Users can conduct predictions of the heavy metal immobilization rate by inputting values of thirteen features. Simultaneously, users can also input experimental value for comparison with the predicted results of GB model, and the model's residuals can be observed. To further validate the reliability of the GB model, six entirely new data samples extracted from the literature, not belonging to the dataset used for this study, were subjected to predict the heavy metal immobilization rate using GUI [49]. The comparative results between experimental and predicted values are depicted in Fig. 12, with an average residual of 2.31%. Individual points with large residuals may be attributed to certain feature values in the samples exceeding the thresholds of the training set [50]. Overall, GB model demonstrates a high level of reliability in predicting heavy metal immobilization rate. GUI proves to be an effective tool for predicting ML model for predicting heavy metal immobilization rate in MSWIFA by geopolymers

Fig. 11. Screenshot of GUI software.

## Page 13

heavy metal immobilization rate on given geopolymer parameters. Therefore, before conducting laboratory preparations and engineering applications of geopolymers, GUI offers an intuitive and convenient interface, aiding researchers and engineers in optimizing geopolymers compositions for achieving maximum heavy metal immobilization rate in MSWIFA.

4. Environmental implications

MSWIFA contains a substantial amount of organic and inorganic hazardous substances, among which heavy metals have received significant particular attention due to their elevated leaching and contamination potentials. Heavy metals typically accumulate on the surface of MSWIFA particles in the form of oxides and chlorides, and their exposure to the environment in an untreated state poses a significant risk of contamination [51]. Utilizing S/S technique for the treatment of MSWIFA represents the most economically viable and practical approach to mitigate the leaching potential of heavy metals. OPC is the most commonly used material in S/S, but the significant presence of chloride in MSWIFA can inhibit the hydration reactions of OPC, leading to a reduction in the effectiveness of the S/S [52]. Geopolymer, as an environmentally friendly alternative to OPC, has attracted attention for its application in the S/S of MSWIFA. Additionally, the outstanding chemical stability and durability of geopolymer make it highly suitable in the S/S of MSWIFA. Current studies focus on the influence of curing temperature, alkali equivalent, and MSWIFA content on the strength, porosity, and mineral composition of geopolymers [8,53-55]. Many studies have also been conducted to investigate the leaching of heavy metals from geopolymers under varying curing conditions and mix proportions [6,49,56,57]. However, none of these studies conclusively identified the most important factors or the relative importance of each factor in influencing the heavy metal immobilization rate. Compared to conventional experimental studies, the ML model in this study identified the importance and the influence manner of each input feature on the heavy metal immobilization rate. This facilitates the comprehensive utilization of geopolymers for S/S of MSWIFA, achieving maximum heavy metal immobilization rate under different conditions. Furthermore, a GUI software was developed to ensure accessibility and utilization of the ML model by researchers and engineers. Prior to the practical application of geopolymers in the S/S of MSWIFA, the utilization of the GUI software can assist in optimizing the mix proportions to achieve maximum heavy metal immobilization in MSWIFA.

5. Conclusion

In this study, a dataset comprising experimental geopolymers for the S/S of heavy metals in MSWIFA was extracted from publicly available literature. Regression predictions for heavy metal immobilization rate were performed using eight ML algorithms, including KNN, SVM, DT, BA, RF, ET, GB, and XGB. The optimized GB model exhibited best predictive performance. Analysis of feature importance within the GB model revealed the importance of thirteen input features in predicting heavy metal immobilization rate. Further analysis through PDP and SHAP revealed the impact of each input feature on the heavy metal immobilization rate, uncovering the underlying immobilization mechanisms. An open-source GUI software was developed to facilitate the application of the ML model derived from this study. The main conclusions are as follows:

(1) By comprehensively considering the evaluation metrics and combining the performances of ML models on both training and testing sets, GB model with the best predictive performance and generalization ability was obtained.
(2) The heavy metal properties category was identified as the most important factor in heavy metal immobilization rate, contributing an importance proportion of 70.3%. Geopolymer raw material properties constituted the second most important category, with a significance of 25.4%. Curing conditions and alkali activator properties exhibited lower importance, accounting for only 3.3% and 1.1%, respectively.
(3) The eight most important input features for predicting heavy metal immobilization rate were identified as initial concentration (mg/L), radius of hydrated heavy metal ions (Å), curing time (d), Fe₂O₃ (%), heavy metal electronegativity, heavy metal valence, n (SiO₂)/n(Al₂O₃), and Na₂O (%). In the design of S/S of MSWIFA by geopolymers, careful consideration and detailed design are required for these features.
(4) The optimized GB model developed in this study has been implemented as an open-source GUI software. This tool facilitates users in efficiently predicting heavy metal immobilization rate on new sample data, potentially reducing redundant experiments and providing guidance for the preparation of S/S of MSWIFA by geopolymers.

In the future study, the incorporation of X-ray diffraction and Fourier-transform infrared spectroscopy microstructural data of geopolymer raw materials will be employed to enhance the predictive accuracy of ML model for heavy metal immobilization rate.

Environmental implication

Municipal solid waste incineration fly ash (MSWIFA) contains a significant amount of heavy metals, and if not treated before landfill disposal, it poses a risk of contaminating surrounding water and soil, thereby threatening ecological systems and human health. Geopolymer, as an innovative solidification/stabilization (S/S) material, proves effective in S/S of heavy metals in MSWIFA. Machine learning regression algorithms can effectively predict the heavy metal immobilization rate in S/S of MSWIFA by geopolymers, assisting researchers and engineers in optimizing experimental designs, thereby facilitating the resource utilization of industrial solid waste and environmental protection.

CRediT authorship contribution statement

Xinhai Wang: Data curation, Conceptualization. Lu Zhou: Data curation. Haomin Lei: Investigation, Data curation. Junboum Park: Writing – review & editing, Supervision. Qing Wang: Supervision, Resources, Funding acquisition. Xin Xu: Writing – review & editing, Supervision, Resources, Conceptualization. Lisheng Guo: Writing – original draft, Visualization, Software, Methodology, Investigation, Conceptualization.

## Page 14

Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

Acknowledgements

This research was funded by the National Natural Science Foundation of China (Grant No. 42330708, 42102315) and the Education Department of Jilin Province Science and Technology Research project (Grant No. JJKH20231183KJ).

Appendix A. Supporting information

Supplementary data associated with this article can be found in the online version at doi:10.1016/j.jhazmat.2024.133682.

References

[1] Kaza, S., Yao, L., Bhada-Tata, P., Woerden, F.V., 2018. What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050. World Bank Publications.
[2] Wang, P., Hu, Y., Cheng, H., 2019. Municipal solid waste (MSW) incineration fly ash as an important source of heavy metal pollution in China. Environ Pollut 252, 461-475. https://doi.org/10.1016/j.envpol.2019.04.082.
[3] Lu, J.-W., Zhang, S., Hai, J., Lei, M., 2017. Status and perspectives of municipal solid waste incineration in China: a comparison with developed regions. Waste Manag 69, 170-186. https://doi.org/10.1016/j.wasman.2017.04.014.
[4] Zhang, Y., Wang, L., Chen, L., Ma, B., Zhang, Y., Ni, W., et al., 2021. Treatment of municipal solid waste incineration fly ash: state-of-the-art technologies and future perspectives. J Hazard Mater 411, 125132. https://doi.org/10.1016/j.jhazmat.2021.125132.
[5] Luo, H., Cheng, Y., He, D., Yang, E.-H., 2019. Review of leaching behavior of municipal solid waste incineration (MSWI) ash. Sci Total Environ 668, 90-103. https://doi.org/10.1016/j.scitotenv.2019.03.004.
[6] Liu, J., Xie, G., Wang, Z., Li, Z., Fan, X., Jin, H., et al., 2023. Synthesis of geopolymer using municipal solid waste incineration fly ash and steel slag: hydration properties and immobilization of heavy metals. J Environ Manag 341, 118053. https://doi.org/10.1016/j.jenvman.2023.118053.
[7] Tan, J., De Vlieger, J., Desomer, P., Cai, J., Li, J., 2022. Co-disposal of construction and demolition waste (CDW) and municipal solid waste incineration fly ash (MSWI FA) through geopolymer technology. J Clean Prod 362, 132502. https://doi.org/10.1016/j.jclepro.2022.132502.
[8] Zhang, X., Wang, B., Chang, J., Shen, L., Li, T., Han, X., et al., 2023. Effect of curing temperatures on geopolymerization and heavy metal solidification in alkali-activated zeolite/MSWI fly ash specimens. Constr Build Mater 393, 132152. https://doi.org/10.1016/j.conbuildmat.2023.132152.
[9] Ren, P., Ling, T.-C., 2021. Roles of chlorine and sulphate in MSWIFA in GGBFS binder: hydration, mechanical properties and stabilization considerations. Environ Pollut 284, 117175. https://doi.org/10.1016/j.envpol.2021.117175.
[10] Chen, L., Wang, L., Zhang, Y., Ruan, S., Mechtherine, V., Tsang, D.C.W., 2022. Roles of biochar in cement-based stabilization/solidification of municipal solid waste incineration fly ash. Chem Eng J 430, 132972. https://doi.org/10.1016/j.cej.2021.132972.
[11] Chen, L., Wang, Y.-S., Wang, L., Zhang, Y., Li, J., Tong, L., et al., 2021. Stabilisation/solidification of municipal solid waste incineration fly ash by phosphate-enhanced calcium aluminate cement. J Hazard Mater 408, 124404. https://doi.org/10.1016/j.jhazmat.2020.124404.
[12] Shehata, N., Sayed, E.T., Abdelkareem, M.A., 2021. Recent progress in environmentally friendly geopolymers: a review. Sci Total Environ 762, 143166. https://doi.org/10.1016/j.scitotenv.2020.143166.
[13] Sun, Z., Tang, Q., Xakalashe, B.S., Fan, X., Gan, M., Chen, X., et al., 2022. Mechanical and environmental characteristics of red mud geopolymers. Constr Build Mater 321, 125564. https://doi.org/10.1016/j.conbuildmat.2021.125564.
[14] Hossain, S.S., Roy, P.K., Bae, C.J., 2021. Utilization of waste rice husk ash for sustainable geopolymer: a review. Constr Build Mater 310, 125218. https://doi.org/10.1016/j.conbuildmat.2021.125218.
[15] Bao, S., Qin, L., Zhang, Y., Luo, Y., Huang, X., 2021. A combined calcination method for activating mixed shale residue and red mud for preparation of geopolymer. Constr Build Mater 297, 123789. https://doi.org/10.1016/j.conbuildmat.2021.123789.
[16] Verma, M., Upreti, K., Vats, P., Singh, S., Singh, P., Dev, N., et al., 2022. Experimental analysis of geopolymer concrete: a sustainable and economic concrete using the cost estimation model. Adv Mater Sci Eng 2022, 1-16. https://doi.org/10.1155/2022/7488254.
[17] Zhang, Q., Cao, X., Sun, S., Yang, W., Fang, L., Ma, R., et al., 2022. Lead zinc slag-based geopolymer: demonstration of heavy metal solidification mechanism from the new perspectives of electronegativity and ion potential. Environ Pollut 293, 118509. https://doi.org/10.1016/j.envpol.2021.118509.
[18] Ji, Z., Pei, Y., 2020. Immobilization efficiency and mechanism of metal cations (Cd2+, Pb2+ and Zn2+) and anions (AsO43- and Cr2O72-) in wastes-based geopolymer. J Hazard Mater 384, 121290. https://doi.org/10.1016/j.jhazmat.2019.121290.
[19] Zheng, L., Wang, W., Qiao, W., Shi, Y., Liu, X., 2015. Immobilization of Cu2+, Zn2+, Pb2+, and Cd2+ during geopolymerization. Front Environ Sci Eng 9, 642-648. https://doi.org/10.1007/s11783-014-0707-4.
[20] Huo, W., Zhu, Z., Sun, H., Ma, B., Yang, L., 2022. Development of machine learning models for the prediction of the compressive strength of calcium-based geopolymers. J Clean Prod 380, 135159. https://doi.org/10.1016/j.jclepro.2022.135159.
[21] Zhang, X., Wang, B., Chang, J., Fan, C., Liu, Z., 2022. Effect of zeolite contents on mineral evolution and heavy metal solidification in alkali-activated MSWI fly ash specimens. Constr Build Mater 345, 128309. https://doi.org/10.1016/j.conbuildmat.2022.128309.
[22] Haider Jaffari, Z., Jeong, H., Shin, J., Kwak, J., Son, C., Lee, Y.-G., et al., 2023. Machine-learning-based prediction and optimization of emerging contaminants' adsorption capacity on biochar materials. Chem Eng J 466, 143073. https://doi.org/10.1016/j.cej.2023.143073.
[23] Sun, Y., Zhang, Y., Lu, L., Wu, Y., Zhang, Y., Kamran, M.A., et al., 2022. The application of machine learning methods for prediction of metal immobilization remediation by biochar amendment in soil. Sci Total Environ 829, 154668. https://doi.org/10.1016/j.scitotenv.2022.154668.
[24] Palansooriya, K.N., Li, J., Dissanayake, P.D., Suvarna, M., Li, L., Yuan, X., et al., 2022. Prediction of soil heavy metal immobilization by biochar using machine learning. Environ Sci Technol 56

## Page 15

geopolymers: effect of iron source and alkalinization. Appl Clay Sci 233, 106824. https://doi.org/10.1016/j.clay.2023.106824.  
[41] García Lodeiro, I., Fernández-Jimenez, A., Palomo, A., Macphee, D.E., 2010. Effect on fresh C-S-H gels of the simultaneous addition of alkali and aluminium. Cem Concr Res 40, 27–32. https://doi.org/10.1016/j.cemconres.2009.08.004.  
[42] Noorpour, M., Tarighat, A., 2021. Effects of Si/Al ratio on structure, modulus of elasticity, and density in N-A-S-H geopolymer: a molecular dynamics simulation based on novel macromolecular model. J Mol Model 27, 342. https://doi.org/10.1007/s00894-021-04951-6.  
[43] Zheng, L., Wang, W., Shi, Y., 2010. The effects of alkaline dosage and Si/Al ratio on the immobilization of heavy metals in municipal solid waste incineration fly ash-based geopolymer. Chemosphere 79, 665–671. https://doi.org/10.1016/j.chemosphere.2010.02.018.  
[44] Pan, J., Gao, B., Guo, K., Gao, Y., Xu, X., Yue, Q., 2022. Insights into selective adsorption mechanism of copper and zinc ions onto biogas residue-based adsorbent: theoretical calculation and electronegativity difference. Sci Total Environ 805, 150413. https://doi.org/10.1016/j.scitotenv.2021.150413.  
[45] Fan, J., Yan, J., Zhou, M., Xu, Y., Lu, Y., Duan, P., et al., 2023. Heavy metals immobilization of ternary geopolymer based on nickel slag, lithium slag and metakaolin. J Hazard Mater 453, 131380. https://doi.org/10.1016/j.jhazmat.2023.131380.  
[46] Duxson, P., Fernández-Jiménez, A., Provis, J.L., Lukey, G.C., Palomo, A., Van Deventer, J.S.J., 2007. Geopolymer technology: the current state of the art. J Mater Sci 42, 2917–2933. https://doi.org/10.1007/s10853-006-0637-z.  
[47] Tian, Q., Keiko, S., 2021. Structural characterizations of fly ash-based geopolymer after adsorption of various metal ions. Environ Technol 42, 941–951. https://doi.org/10.1080/09593330.2019.1649469.  
[48] Lundberg, S.M., Erion, G., Chen, H., DeGrave, A., Prutkin, J.M., Nair, B., et al., 2020. From local explanations to global understanding with explainable AI for trees. Nat Mach Intell 2, 56–67. https://doi.org/10.1038/s42256-019-0138-9.  
[49] Liu, J., Xie, G., Wang, Z., Zeng, C., Fan, X., Li, Z., et al., 2023. Manufacture of alkali-activated cementitious materials using municipal solid waste incineration (MSWI) ash: immobilization of heavy metals in MSWI fly ash by MSWI bottom ash. Constr Build Mater 392, 131848. https://doi.org/10.1016/j.conbuildmat.2023.131848.  
[50] Zhang, Y., Feng, Y., Ren, Z., Zuo, R., Zhang, T., Li, Y., et al., 2023. Tree-based machine learning model for visualizing complex relationships between biochar properties and anaerobic digestion. Bioresour Technol 374, 128746. https://doi.org/10.1016/j.biortech.2023.128746.  
[51] Huang, B., Gan, M., Ji, Z., Fan, X., Zhang, D., Chen, X., et al., 2022. Recent progress on the thermal treatment and resource utilization technologies of municipal waste incineration fly ash: a review. Process Saf Environ Prot 159, 547–565. https://doi.org/10.1016/j.psep.2022.01.018.  
[52] Du, B., Li, J., Fang, W., Liu, J., 2019. Comparison of long-term stability under natural ageing between cement solidified and chelator-stabilised MSWI fly ash. Environ Pollut 250, 68–78. https://doi.org/10.1016/j.envpol.2019.03.124.  
[53] Zhang, P., Han, X., Guo, J., Zhang, H., 2022. Fractal characteristics of geopolymer mortar containing municipal solid waste incineration fly ash and its correlations to pore structure and strength. Fractal Fract 6, 676. https://doi.org/10.3390/fractalfract610676.  
[54] Bai, Y., Guo, W., Wang, J., Xu, Z., Wang, S., Zhao, Q., et al., 2022. Geopolymer bricks prepared by MSWI fly ash and other solid wastes: moulding pressure and curing method optimisation. Chemosphere 307, 135987. https://doi.org/10.1016/j.chemosphere.2022.135987.  
[55] Yang, W., Cao, X., Zhang, Q., Ma, R., Fang, L., Liu, S., 2022. Coupled microwave hydrothermal dechlorination and geopolymer preparation for the solidification/stabilization of heavy metals and chlorine in municipal solid waste incineration fly ash. Sci Total Environ 853, 158563. https://doi.org/10.1016/j.scitotenv.2022.158563.  
[56] Cao, L., Zuo, Y., Liang, S., Sun, Y., Ke, Y., Yang, J., et al., 2024. Geopolymerization of MSWI fly ash and coal fly ash for efficient solidification of heavy metals: insights into stabilization mechanisms and long-term leaching behavior. Constr Build Mater 411, 134359. https://doi.org/10.1016/j.conbuildmat.2023.134359.  
[57] Shiota, K., Nakamura, T., Takaoka, M., Aminuddin, S.F., Oshita, K., Fujimori, T., 2017. Stabilization of lead in an alkali-activated municipal solid waste incineration fly ash–Pyrophyllite-based system. J Environ Manag 201, 327–334. https://doi.org/10.1016/j.jenvman.2017.07.002.

