## Page 1

# Waste Management

Journal homepage: www.elsevier.com/locate/wasman

Research Paper

Unveiling and interpreting the relationships among multi-pollutant emission factors in municipal solid waste incineration by machine learning

Xingyu Feng \(^a\), Longshun Liu \(^b\), Mingshun Ye \(^c\), Ondrej Mašek \(^d\), Shaban Gouda \(^e\), Kenlin Chang \(^f\), Xu Wang \(^a\), Qing Huang \(^a,^b\)

\(^a\) Key Laboratory of Agro-Forestry Environmental Processes and Ecological Regulation of Hainan Province/Hainan Provincial Academician Team Innovation Center/ International Joint Research Center for the Control and Prevention of Environmental Pollution on Tropical Islands of Hainan Province/School of Environment Science and Engineering/School of Computer Science and Technology, Hainan University, Haikou 570228, China \(^b\) Everbright Environmental Energy (Danzhou) Co., Ltd, No. 1 Guangda Environmental Protection Avenue, Nada Town Danzhou 571754, China \(^c\) School of Information Engineering, Shanghai Maritime University, Shanghai 201306, China \(^d\) UK Biochar Research Centre, School of GeoSciences, University of Edinburgh, Alexander Crum Brown Road, Edinburgh EH9 3FF, UK \(^e\) Agricultural and Biosystems Engineering Department, Faculty of Agriculture, Benha University, Benha, Egypt \(^f\) Institute of Environmental Engineering, National Sun Yat-Sen University, Taiwan 80424, China

**A R T I C L E I N F O**

**A B S T R A C T**

**Keywords:**
- Municipal solid waste incineration (MSWI)
- Nitrogen oxides (NO\(_x\))
- Carbon monoxide (CO)
- Hydrogen chloride (HCl)
- Machine learning

**Abstract**

Effective control of key parameters is critical for regulating pollutant emissions in municipal solid waste incineration (MSWI), but existing research on these parameters remains limited and lacks comprehensiveness. This study used over 600,000 industrial data records (June 9–15, 2024) from 140 sensors—covering the emission concentrations of four pollutants (HCl, SO\(_2\), NO\(_x\), CO)—employed the AntDE-DTFS algorithm for feature selection, and constructed eight machine learning models; among these, XGBoost achieved the best predictive performance, with R\(^2\) values of 0.92 (HCl), 0.87 (SO\(_2\)), 0.89 (NO\(_x\)), and 0.75 (CO). Results showed that temperature is the predominant factor for HCl and CO emissions: maintaining the furnace flue gas treatment outlet temperature below 140 °C effectively reduces HCl output, while optimizing the economizer inlet temperature control valve position feedback to exceed 11 % significantly mitigates CO emissions. In contrast, SO\(_2\) emissions are primarily governed by pressure, with steam drum pressure maintained below 6.8 MPa minimizing SO\(_2\) emissions, and NO\(_x\) emissions are affected by both temperature and pressure—with the temperature at the upper-left of the second flue gas duct as the key factor, and elevating this temperature above 780 °C contributing to lower NO\(_x\) concentrations. These findings provide valuable insights for emission control strategies, offering a scientific basis to optimize incineration processes and enhance environmental management.

**1. Introduction**

With the acceleration of urbanization, global municipal solid waste (MSW) production has shown a rapid growth trend. Data indicates that the global annual MSW production has reached 1.3 billion tons, is expected to rise to 2.2 billion tons by 2025, and will exceed 3.4 billion tons by 2050 (Islam, 2018; Luo et al., 2024). In China, MSW production surpassed that of the United States in 2004, reaching 215 million tons in 2017, and is projected to grow to 480 million tons by 2030 (Cudjoe et al., 2022). Faced with increasingly severe waste disposal pressures, traditional landfill methods are becoming unsustainable due to limited land resources, prompting the urgent need for more efficient disposal solutions. Municipal solid waste incineration (MSWI) has gradually become a mainstream treatment technology due to its significant advantages in waste reduction (Gómez-Sanabria et al., 2022), environmental safety, and resource recovery (Zhao et al., 2024b). Incineration technology can reduce waste volume by over 85 %, effectively suppressing odor emissions and leachate generation while enabling energy recovery (Wang et al., 2025). However, the Selective Non-Catalytic Reduction (SNCR) incineration process inevitably generates various pollutants such as nitrogen oxides (NO\(_x\)), carbon monoxide (CO), hydrogen chloride (HCl), and sulfur dioxide (SO\(_2\)), which not only harm the ecological environment but also pose serious threats to human health (Rillig et al., 2024). Among these, NO\(_x\) is a major contributor to acid rain and ozone layer depletion.

To address the challenges of pollutant emissions from incineration,

\(^*\) Corresponding author.
\(E\)-mail address: huangqing@hainan.edu.cn (Q. Huang).

https://doi.org/10.1016/j.wasman.2025.115256

Received 15 August 2025; Received in revised form 2 November 2025; Accepted 15 November 2025

Available online 25 November 2025

0956-053X/© 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

researchers have developed various process control technologies. Among these, reduction technologies such as selective non-catalytic reduction (SNCR) and selective catalytic reduction (SCR) are commonly used for NOx emission control (Dong et al., 2020; Zhang et al., 2024b). SNCR technology reduces NOx to nitrogen and water by injecting ammonia or urea as a reducing agent within a high-temperature range of 850–1100 °C (Hu et al., 2019). However, due to its narrow optimal temperature range and incomplete mixing of reactants, its reduction efficiency is limited to 30 %–70 %. SCR technology, on the other hand, uses specially designed catalysts to achieve a higher reduction efficiency of 70 %–90 % at 200–450 °C but is hindered by high catalyst costs and susceptibility to poisoning and failure (Shi et al., 2023; Zhang et al., 2024a). Recent advances in SCR catalysis have focused on optimizing catalyst design and understanding reaction mechanisms at the molecular level. For instance, Cu-exchanged zeolites (such as Cu-ZSM-5) have shown enhanced NH₃-SCR activity, with textural properties and co-cation effects playing critical roles in catalytic performance (Jesić et al., 2021). Beyond single-pollutant control, multi-functional catalytic systems have emerged as promising approaches for simultaneous removal of multiple pollutants. Studies have demonstrated that bifunctional catalysts can integrate NH₃-SCR and CO oxidation reactions through spatiotemporal decoupling of acid and oxidation sites, achieving synergistic removal of NOx and CO across wide operating temperature windows (Tang et al., 2025). Furthermore, bimetallic transition metal catalysts (such as Cu-Fe and Cu-Zn) supported on various materials have exhibited excellent catalytic activity for NOx reduction, with reaction mechanisms elucidated through advanced spectroscopic techniques and computational modeling (Dasireddy and Likozar, 2017). Understanding the catalytic mechanisms, including reaction pathways, active site structures, and kinetic parameters, has been facilitated by integrating experimental characterization with computational approaches such as density functional theory (DFT), ab initio molecular dynamics (AIMD), and kinetic modeling (Dasireddy et al., 2021). For acidic gases, flue gas purification technologies based on alkaline absorbents have been developed, though the efficiency, cost, and corrosiveness of different absorbents vary significantly.

With advancements in computer technology, researchers have begun using modeling methods to better understand and predict pollutant generation patterns. Early studies relied on mechanism-based modeling, which uses fundamental principles of fluid dynamics, heat, and mass transfer, and chemical kinetics to construct mathematical models (Jesić et al., 2021; Minoglou and Komilis, 2013). These models provide valuable theoretical insights into pollutant generation mechanisms and process optimization (Huang et al., 2024). However, the high complexity and uncertainty of industrial processes make it challenging to accurately obtain the numerous parameters required by these models, limiting their practical application. In recent years, data-driven modeling methods enabled by artificial intelligence have shown great potential. Initial studies primarily employed the least squares support vector machines (LSSVM) model and its enhanced variants (Lv et al., 2013), such as ensemble learning paradigms, adaptive LSSVM, and online LSSVM with forgetting factors, achieving promising results in NOx emission prediction. With the development of deep learning technologies, neural network models like multilayer perceptrons (Duan et al., 2024), deep belief networks (Yang et al., 2020), and long short-term memory (LSTM) networks have demonstrated outstanding capabilities in processing highly nonlinear data such as CO emissions (Ishii et al., 2022; Meng et al., 2021). To overcome the limitations of individual models, hybrid approaches combining mechanism-driven and data-driven methods have emerged (Tsai et al., 2020). These approaches leverage the strengths of both types of models in cascade, parallel, or cascade-parallel configurations and have achieved significant progress in areas like heating network fluid dynamics modeling and scroll expander performance prediction (Sun et al., 2023; Zhong et al., 2024). Additionally, integrating computational fluid dynamics (CFD) with artificial intelligence models has introduced new research possibilities (Hoang et al., 2022; Yetkin et al., 2024), showing promising applications in reactor optimization and engine emission prediction.

Given the high-dimensional nature of MSWI process data, feature selection has become a critical step in developing effective predictive models. Irrelevant and redundant features not only increase computational costs but also degrade model generalization performance (Rudin, 2019). Various feature selection methods have been developed, including filter methods, wrapper methods, and embedded methods. Metaheuristic optimization algorithms, such as ant colony optimization (ACO) (Ebert et al., 2021; Qi et al., 2022) and differential evolution (DE) (Chen et al., 2024a; Tang et al., 2022), have demonstrated superior performance in exploring optimal feature subsets by balancing exploration and exploitation capabilities. These intelligent optimization algorithms have been successfully applied to diverse domains, including intrusion detection, path planning, and catalyst design (Karimi et al., 2023), highlighting their potential for pollutant emission modeling. Despite the strong predictive accuracy of mainstream deep learning models, their “black-box” nature limits interpretability and transparency, making it difficult to uncover the key factors and mechanisms influencing pollutant emissions (Han and Yu, 2025; Zhao et al., 2024a). This shortcoming hinders decision-makers from developing rational regulatory strategies based on model outputs, restricting their application in environmental management and pollution control (Wang et al., 2024). To address this critical challenge, explainable artificial intelligence (XAI) has emerged as a promising paradigm that seeks to make AI models more transparent and interpretable while maintaining high predictive performance. Recent studies have demonstrated the successful application of XAI techniques in various environmental domains, including ion transport prediction (Jeong et al., 2023), water demand forecasting (Mauhner et al., 2025), and wind turbine power prediction (Cakiroglu et al., 2024), where model interpretability has proven essential for gaining domain insights and building trust in AI-driven decisions.

In the context of MSWI processes, interpretable models can provide valuable insights into the complex relationships between operational parameters and pollutant emissions. Machine learning approaches have been successfully applied to various aspects of waste management, including prediction of heavy metal immobilization in fly ash stabilization (Guo et al., 2024) and leachate quality prediction in landfill sites (Ishii et al., 2022). However, most existing studies have focused primarily on prediction accuracy, with limited attention to model interpretability and feature importance analysis. Decision tree-based models, such as random forests and gradient boosting machines, offer a balance between prediction performance and interpretability, as they can naturally provide feature importance rankings and capture nonlinear interactions (Karimi et al., 2023; Park et al., 2025). Furthermore, post-hoc interpretation methods, such as SHAP (SHapley Additive exPlanations) analysis, have been increasingly adopted to elucidate the contribution of individual features to model predictions (Cakiroglu et al., 2024; Jianyao et al., 2025), enabling practitioners to understand the underlying mechanisms driving pollutant formation. This study uses machine learning and interpretability techniques to develop a model capable of accurately predicting pollutant emissions during the MSWI process. The emission concentrations of HCl, SO₂, NOₓ, and CO are set as target output variables, and multi-dimensional data covering incineration operation parameters are used as input variables with the help of more than 600,000 high-frequency sensor records from an incineration plant in Hainan. The AntDE-DTFS feature selection method is innovatively proposed, which can efficiently filter out the key features affecting pollutant emissions from the massive amount of data and reduce the data dimensionality while retaining the key information. To improve the accuracy and interpretability of the model prediction, various machine learning algorithms are investigated, and the SHAP framework is introduced. The study quantitatively assesses the impact of different factors on pollutant emissions, significantly improving the interpretability and transparency of the prediction process and providing strong

## Page 3

Table 1
Nomenclature of abbreviations.

| Abbreviation | Full Name |
|--------------|----------|
| MSWI         | Municipal Solid Waste Incineration |
| HCl          | Hydrogen Chloride |
| SO₂          | Sulfur Dioxide |
| NOₓ         | Nitrogen Oxides |
| CO           | Carbon Monoxide |
| ML           | Machine Learning |
| XGBoost      | Extreme Gradient Boosting |
| LightGBM     | Light Gradient Boosting Machine |
| CatBoost      | Categorical Boosting |
| KNN          | K-Nearest Neighbors |
| SVR          | Support Vector Regression |
| ANN          | Artificial Neural Network |
| DE           | Differential Evolution |
| AntDE-DTFS   | ACO-DE-Decision Tree Feature Selection |
| SHAP         | Shapley Additive Explanations |
| MI           | Mutual Information |
| SNCR         | Selective Non-Catalytic Reduction |
| SCR          | Selective Catalytic Reduction |
| CEMS         | Continuous Emission Monitoring System |
| ACO          | Ant Colony Optimization |
| PDP          | Partial Dependence Plot |
| MAE          | Mean Absolute Error |
| RMSE         | Root Mean Square Error |
| R²           | Coefficient of Determination |

technical support for pollution emission control in waste-to-energy plants. All the acronyms of samples are given in Table 1.

2. Methodology

2.1. Data collection

The experimental data utilized in this study were obtained from the operational records of a municipal solid waste incineration power plant located in Hainan Province, China. The dataset encompassed a comprehensive set of parameters recorded from June 9, 2024, to June 15, 2024, one week. The data were sampled at one-second intervals, resulting in over 600,000 individual records. These records include measurements from 140 distinct sensors and emission concentrations of four pollutants: HCl, SO₂, NOₓ, and CO. Fig. S2 shows the sensor number locations during data collection. Table S4 shows sensor feature variables and their corresponding descriptions. Table S5 provides descriptive statistical information of the data. To facilitate analysis, the 140 sensor features were categorized into four primary types based on their physical and operational characteristics: Temperature (e.g., boiler and flue gas temperatures), Pressure (e.g., boiler drum and flue gas pressure), Flow (e.g., air and steam flow rates), and Control Valve (e.g., valve position and frequency feedback). Emission data for HCl, SO₂, NOₓ, and CO were recorded simultaneously using certified continuous emission monitoring systems.

The operational parameters and pollutant characteristics of the municipal solid waste incineration (MSWI) system, as presented in Fig. 2, offer valuable insights into its performance and environmental impact. The time-series data in Fig. 2(a) depict the dynamic fluctuations of key operational variables—furnace temperature, drum pressure, furnace pressure, and main steam temperature—over the period from June 9 to June 15. Furnace temperature varies between approximately 900 °C and 1000 °C, with periodic spikes reflecting operational load fluctuations, while the MSWI process remained stable throughout the data collection period, as evidenced by the consistent operation within designed parameters. Drum and furnace pressures range from 150 kPa to 300 kPa, indicating system adjustments, and main steam temperature stabilizes between 440 °C and 480 °C, suggesting effective heat recovery despite these variations.

The pollutant concentration profiles and their interrelationships, illustrated in Figs. 2(b) and 2(c), further clarify the MSWI system’s emission behavior. Fig. 2(b) presents box plots of HCl, SO₂, NOₓ, and CO concentrations, with median values ranging from 5 mg/m³ to 40 mg/m³ across the monitored period. HCl and CO exhibit greater variability, as evidenced by their wider interquartile ranges, indicating potential dependence on operational conditions or waste heterogeneity. The Pearson correlation matrix in Fig. 2c reveals the linear relationships among the four pollutants. HCl and SO₂ exhibit a weak positive correlation (0.31), indicating shared influencing factors such as the coexistence of chlorine and sulfur in waste components and the promoting effect of incineration temperature on the decomposition of chlorine and

## Page 4

sulfur-containing compounds, though their association is limited due to differences in generation and removal mechanisms (HCl primarily neutralized by alkaline absorbents versus \(\text{SO}_2\) dependent on desulfurization reactions). HCl shows a weak positive correlation with \(\text{NO}_x\) (0.11), reflecting low coupling in their generation processes, as \(\text{NO}_x\) mainly originates from high-temperature nitrogen oxidation reactions with little connection to HCl's chlorine-based reaction pathways, while denitrification and deacidification processes operate relatively independently.

HCl and CO display almost no linear correlation (0.01) due to their distinct generation and control logics—CO production is closely linked to combustion conditions, whereas HCl is strongly associated with waste chlorine content and deacidification processes. \(\text{SO}_2\) and \(\text{NO}_x\) show a negligible weak negative correlation (−0.08), potentially arising from indirect effects under complex operating conditions such as desulfurization reactions altering furnace atmosphere. \(\text{SO}_2\) and CO exhibit a weak positive correlation (0.11), possibly due to insufficient oxidation of sulfur compounds to \(\text{SO}_2\) during incomplete combustion (elevated CO), though this association is insignificant due to interference from other factors. \(\text{NO}_x\) and CO demonstrate a moderate negative correlation (−0.25), reflecting complex interactions between combustion conditions and pollutant generation: elevated CO (a product of incomplete combustion) enhances reducing atmospheres that inhibit \(\text{NO}_x\) formation, while high \(\text{NO}_x\) levels may trigger denitrification operations that indirectly affect combustion environments and CO generation pathways. The process flow diagram in Fig. 2(d), linking operational parameters to pollutant generation and treatment stages, such as the selective non-catalytic reduction (SNCR) system and activated carbon injection, which are critical for mitigating emissions in the waste incineration cycle through nitrogen oxide reduction and particulate adsorption.

The first step involved data collection, which formed the foundation of the entire process. Before model development, data preprocessing was conducted to ensure data quality and consistency. Subsequently, hyperparameter optimization was performed using grid search to enhance the model's performance and predictive accuracy. The optimized model was then employed for feature exploration, providing insights into the influence of input features on the target outputs. Finally, the impact of various sensor features on pollutant emission concentrations was summarized, offering a basis for further research and optimization (Fig. 1).

2.2. Data preprocessing and input feature selection

2.2.1. Data preprocessing

Data preprocessing involves several critical steps to prepare the dataset for model development and analysis. (i) The data transformation process included aligning and merging the time-series data from various sensors based on a consistent temporal scale. (ii) For missing sensor features, gaps were filled using the mean values of the preceding and succeeding 50 data points, ensuring the continuity and completeness of the dataset. To ensure comparability, input and output parameters were standardized using Z-score normalization (Jianyao et al., 2025). The standardized values were calculated as follows:

\[
X_i^* = \frac{x_i - \mu}{\sigma}
\]  

(1)

Here, \(X_i^*\) and \(x_i\) represent the standardized and original values, respectively, while \(\mu\) and \(\sigma\) denote the mean and standard deviation of the dataset. This transformation achieved a uniform scale for all variables and approximated a normal distribution, facilitating effective model training. Due to the large number of data features and their relatively long names, in this paper, based on the data numbers at the time of data collection, the names of the collected sensor features are named using “X” plus the number (for example X1, marking the first data

## Page 5

feature collected). For a detailed explanation of each feature, please refer to Table S4.

2.2.2. Delay time determination

Based on practical experience, there is a time delay between the sensor data from various nodes and the emission concentrations of different pollutants. Estimating the delay time solely through mechanistic analysis could lead to uncertainty in the results (Chen et al., 2024a; Ebert et al., 2021). The mutual information (MI) method has become a reliable method for calculating delay times and is widely used. In this study, the MI method was used to evaluate the correlation scores between the sensor features and each of the four pollutants (HCl, SO₂, NOx, and CO) to find out the optimal delay time in the range of 0 to 20 min.

To analyze the delay relationships, the dataset \( D = \{x(k), y(k)\} \) was constructed, where \( x(k) = [x_1(k), x_2(k), \ldots, x_n(k)] \) represents all sensor features, and \( y(k) \) represents one of the four pollutant concentrations. Since each feature has a different time delay relative to the pollutant concentrations, the delay time \( d_i \) affects the relationship between \( x_i(k) \) and \( y(k) \). Therefore, for each feature, the input matrix can be reconstructed as:

\[
X(k) = [x_1(k), x_2(k), \ldots, x_n(k)] \tag{2}
\]

\[
\tilde{X}(k) = [x_1(k - d_1), x_2(k - d_2), \ldots, x_n(k - d_n)] \tag{3}
\]

After calculating the mutual information scores at different delay times, the sensor feature with the highest mutual information score for each pollutant and its corresponding delay time (in seconds) was determined.

2.2.3. Input feature selection method

Applying less important input features to predict the output target may weaken the model's generalization ability, leading to a high prediction error variance. While numerous feature selection methods exist—including filter methods (e.g., Pearson correlation, Mutual Information), wrapper methods (e.g., Recursive Feature Elimination) (Al-Yaseen et al., 2022; Cui et al., 2024), embedded methods (e.g., Lasso, Ridge), and hybrid approaches—each faces specific limitations in the context of MSWI emission prediction (Rudin, 2019). Filter methods often fail to capture complex non-linear interactions among sensors; wrapper methods suffer from high computational costs with 140 features; embedded methods may overlook synergistic effects by focusing on individual feature contributions. To address these challenges, we propose a novel method, AntDE-DTFS, which integrates Ant Colony Optimization (ACO) (Karimi et al., 2023; Zhao et al., 2024a) and Differential Evolution (DE) (Han and Yu, 2025; Wang et al., 2024) for optimal feature subset selection, followed by evaluation using a Decision Tree Regression (DTR) model (Park et al., 2025). The DTR was chosen as the evaluation model due to its inherent capability to quantify feature importance through node-splitting criteria, providing interpretability consistent with the objective of retaining key pollutant-related information. Moreover, its single-tree structure offers a favorable trade-off between evaluation accuracy and computational efficiency—a critical consideration for processing over 600,000 industrial records, where the use of ensemble methods (e.g., Random Forest or Gradient Boosting) would substantially increase computational burden and delay subsequent model development. This method leverages the global search capability of ACO and the local optimization power of DE to avoid local optima, ensuring the identification of the best feature subsets and ultimately improving model performance (Algorithm 1).

The process commences with an initial feature selection using ACO, which simulates the collective foraging behavior of ants. Ants communicate and coordinate via pheromone signals, which guide the feature selection process. At this stage, ants select features based on pheromone intensity and heuristic information, with each ant representing a candidate solution (i.e., a feature subset) and each gene indicating whether a feature is included. Ants update pheromones after each selection, gradually enhancing the quality of the feature subsets identified. The fitness of each feature subset is evaluated based on the MAE, which is calculated as:

\[
\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |y_i - \hat{y}_i| \tag{4}
\]

where \( y_i \) represents the true value of the target variable, \( \hat{y}_i \) is the predicted value from the model, and \( n \) is the number of samples.

The pheromone update rule in ACO is given by:

\[
\tau_i^{(t+1)} = (1 - \rho) \tau_i^{(t)} + \sum_{k=1}^{n} \Delta \tau_i^k \tag{5}
\]

where \( \tau_i^{(t)} \) represents the pheromone concentration between features \( i \) and \( j \) at iteration \( t \), \( \rho \) is the pheromone evaporation rate, and \( \Delta \tau_{ij} \) is the amount of pheromone deposited during the iteration. Through multiple iterations, ACO identifies a promising feature subset.

where \( \tau_i^{(t)} \) represents the pheromone concentration associated with feature \( i \) at iteration \( t \), \( \rho \in [0, 1] \) is the pheromone evaporation rate controlling information decay, \( m \) is the number of ants, and \( \Delta \tau_i^k \) denotes the pheromone deposited by ant \( k \) on feature \( i \), calculated as:

\[
\Delta \tau_i^k = \begin{cases} \frac{\theta}{\text{MAE}^k}, & \text{if } \frac{\Delta \tau_i^k}{f} = 1 \\ 0, & \text{otherwise} \end{cases} \tag{6}
\]

where \( Q \) is a constant and \( \text{MAE}^k \) is the fitness of ant \( k \)'s solution; lower MAE leads to higher pheromone reinforcement. Through iterative construction and pheromone updating over \( T_{ACO} \) iterations, ACO effectively identifies promising feature subsets that balance exploration and exploitation. Once the initial feature subset is selected by ACO, DE is applied to further optimize the selected feature subset. DE is a population-based global optimization algorithm that iteratively improves solutions using mutation, crossover, and selection operations. DE generates multiple individuals, each representing a feature subset. The mutation operation is performed by selecting three random individuals and creating a new individual according to the following formula:

\[
v_i = x_{r1} + F \cdot (x_{r2} - x_{r3}) \tag{7}
\]

where \( x_{r1}, x_{r2}, x_{r3} \) are randomly chosen individuals, and \( F \) is the mutation factor. The mutated solution undergoes a crossover operation with the current solution, generating a new candidate solution. The crossover operation is given by:

\[
u_{ij} = \begin{cases} v_{ij}, & \text{if } \text{rand}(< CR \text{ or } j = j_{\text{rand}}) \\ x_{ij}, & \text{otherwise} \end{cases} \tag{8}
\]

Where \( CR \) is the crossover probability, and \( j_{\text{rand}} \) is the randomly selected gene position. Finally, a selection operation is performed based on the fitness of each solution, where the best solution is retained for the next generation. The selection rule is as follows:

\[
x_i^{(\text{new})} = \begin{cases} u_i, & \text{if } f(u_i) \leq f(x_i) \\ x_i, & \text{otherwise} \end{cases} \tag{9}
\]

where \( f(u_i) \) and \( f(x_i) \) represent the fitness values of the candidate and current solutions, respectively. Through multiple generations, DE refines the feature subset selected by ACO, minimizing the prediction error.

The optimized feature subset is evaluated using a DTR model. The DTR model is trained on the selected features, and the MAE is calculated to assess its prediction performance. The method ultimately returns the best feature subset, achieving efficient feature selection.

This approach combines the global search capability of ACO and the local optimization ability of DE, ensuring the identification of the most predictive feature subset while avoiding local optima. By selecting the most relevant features, the method improves model accuracy and

## Page 6

Algorithm 1 AntDE - DTFS method

Input: Dataset D, Number of ants N, Max iterations T; ACO parameters: \(\rho, \Delta \tau_{ij}\), DE parameters: \(\mathrm{F}, \mathrm{CR}, \mathrm{DT}\) parameters;

Output: Optimal feature subset \(X_{\text{opt}}\);

1: Initialize: Pheromone matrix \(\tau_{ij}\), Population \(P = \{X_1, \ldots, X_M\}\);

2: for \(t = 1\) to \(T\) do

3: ACO Phase:

4: for each ant \(k\) do

5: Select \(X_k\) based on pheromone and heuristic information;

6: Train Decision Tree DT on \(X_k\), evaluate performance (e.g., MAE);

7: Update pheromone: \(\tau_{ij} = (1 - \rho) \cdot \tau_{ij} + \Delta \tau_{ij}\);

8: end for

9: DE Phase:

10: for each individual \(X_i\) in \(P\) do

11: Select \(X_{r1}, X_{r2}, X_{r3}\), perform mutation and crossover;

12: Train Decision Tree DT on \(u_i\), evaluate performance;

13: if performance of \(u_i\) is better than \(X_i\) then

14: \(X_i \leftarrow u_i\);

15: end if

16: end for

17: end for

18: Output: Select \(X_{\text{opt}}\) with the best performance;

generalization ability. Furthermore, it effectively reduces redundant features and computational complexity, providing a more efficient feature set for subsequent data analysis and model development.

2.3. ML model development

ML techniques simulate human learning behavior to address complex prediction tasks. In this study, ML models were developed and evaluated to predict pollutant emission concentrations in an MSWI system. The selected models included two linear models—Bayesian Ridge regression (BayesianRidge)(Bianco et al., 2023) and Elastic Net regression (ElasticNet)(Lu et al., 2025)—and six nonlinear models—Extreme Gradient Boosting (XGBoost)(Bi et al., 2022), Light Gradient Boosting Machine (LightGBM)(Jianyao et al., 2025), k-Nearest Neighbors (KNN)(Ho and Yu, 2021), and CatBoost (Chen et al., 2023), Support Vector Regression with RBF kernel (SVR) and Artificial Neural Network (ANN)(Maußner et al., 2025). These models have demonstrated strong applicability in pollutant prediction scenarios.

The dataset was randomly split into training and testing sets, with 70% allocated for training and 30% reserved for testing. To enhance prediction reliability, five-fold cross-validation was applied during the training process (Meng et al., 2021). Specifically, the original dataset was partitioned into five subsets; each subset served as the validation set once, while the remaining subsets were used for training. This process was repeated five times, and the average performance across iterations was used as the final evaluation metric. All model development was implemented in the Python 3.9.1 environment using open-source libraries, such as Scikit-learn.

Model performance was assessed using three key statistical metrics: Root Mean Square Error (RMSE), Mean Absolute Error (MAE), and the coefficient of determination (R2). RMSE measures the overall deviation between predicted and true values, reflecting the model’s prediction accuracy (Guo et al., 2024). MAE provides an intuitive evaluation of the average absolute difference between predictions and actual observations, indicating the magnitude of prediction error. \(R^2\) quantifies the goodness-of-fit between predicted and observed values, with values closer to 1 signifying superior performance.

The calculation formulas for these metrics are as follows:

\[
\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} \left| y_i - \hat{y}_i \right| \quad (9)
\]

\[
\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} \left( y_i - \hat{y}_i \right)^2} \quad (10)
\]

## Page 7

2.4. Model optimization and interpretation

To optimize the model performance, the optimal hyperparameters for the XGBoost model were determined using the grid search method. The model was then retrained using 80% of the training dataset, with 20% of the testing dataset used for evaluation. To analyze the contribution of sensor features to the prediction of pollutant emission concentrations, the feature importance ranking function in XGBoost was applied, highlighting the features with the most significant impact on the model output. Subsequently, the Shapley Additive Explanation (SHAP) method was employed to quantify the marginal contribution of each feature (Cakiroglu et al., 2024), providing further insight into the model's predictions (Jeong et al., 2023; Maulner et al., 2025). Finally, partial dependence plots (PDPs) were used to illustrate the relationships between individual features and pollutant emission concentrations, revealing both positive and negative influences on the model's predictions. This comprehensive analysis not only improved model accuracy but also deepened the understanding of the complex relationships between sensor features and pollutant emission concentrations.

3. Results and discussion

3.1. Comparison of feature selection methods

The Pearson correlation coefficient was used to explore the relationships among features (Fig. 3). The results showed that some features showed high correlation, and the dark red area in the figure indicates these strong correlations. High correlation means that there is a lot of overlapping information between features, which leads to data redundancy (Zhong et al., 2024). This redundancy not only increases the dimension of the data set but also introduces noise. This situation easily causes overfitting problems, reduces the interpretability of the model, and ultimately has a negative impact on model performance (MauBner

![Fig. 3. Pearson correlation matrix between any two features.](image)

\[
R^2 = 1 - \frac{\sum_{i=1}^{n} (y_i' - y_i)^2}{\sum_{i=1}^{n} (y_i' - y_m)^2}
\]  

(11)

Here, \(y_i'\) represents the predicted value, \(y_i'\) denotes the actual value, \(y_m\) is the mean of the observed values, and \(n\) is the number of samples. These metrics collectively provide a comprehensive evaluation of prediction accuracy and model fitting performance.

![Fig. 4. Performance comparison of different machine learning models and prediction regression diagrams of the optimal XGBoost model for the emission concentrations of four pollutants. Among them, (a) – (d) display the detailed performance comparison of eight machine learning models; (e) – (l) present the regression diagrams of the true values and predicted values of the optimal XGBoost model for the four pollutant concentrations on the training set and the test set respectively. The blue dotted line in the figure represents the perfect regression line (y = x).](image)

## Page 8

et al., 2025).

To effectively solve the above problems, this study proposed the AntDE-DTFS algorithm, the core purpose of which is to screen out the optimal feature subset. This research selected two representative models, XGBoost and LightGBM, and conducted experiments on four pollutants: HCl, SO₂, NOₓ, and CO. The AntDE-DTFS algorithm was compared with the case without feature selection as well as common feature selection algorithms such as MIC, Pearson, and Lasso (Table S3).

The experimental results show that the AntDE-DTFS algorithm has significant advantages in improving model performance. When dealing with the pollutant HCl, under the XGBoost model, the test root mean square error (RMSE) of the AntDE-DTFS algorithm is 0.2535. This value is lower than 0.26 (without feature selection), 0.2599 (of MIC), 0.2615 (of Pearson), and 0.4289 (of Lasso). Under the LightGBM model, the test RMSE of AntDE-DTFS is 0.3213, which is also better than other cases. For SO₂, NOₓ, and CO, in both models, AntDE-DTFS is also the best in terms of key indicators on the test set. Compared with no feature selection and other common feature selection algorithms, AntDE-DTFS can effectively reduce redundancy, retain key information, and improve prediction accuracy and robustness.

### 3.2. Pollutant prediction

Different algorithms work better on different datasets, and no algorithm can perform well on all datasets, so many algorithms were tried when developing the model. The AntDE-DTFS algorithm was used to select the best feature subset before model training. Using the selected features, eight machine learning models were developed and evaluated for their prediction performance on four pollutants (HCl, SO₂, NOₓ, and CO). These models included two linear models (Bayesian Ridge and ElasticNet), four ensemble tree-based models (XGBoost, LightGBM, CatBoost, and KNN), and two additional non-linear models (SVR and ANN) to enhance the diversity of model architectures. The model hyperparameters are listed in Table S1. The results show that XGBoost consistently outperforms other models in terms of prediction accuracy, with lower error rates and higher R² values (Fig. 4(a)-(d), Table S2).

A more detailed comparison of model performance further indicates that ensemble tree-based methods (XGBoost, LightGBM, CatBoost) generally outperform linear regression models (Bayesian Ridge, ElasticNet), SVR, KNN, and ANN across all pollutants. In particular, XGBoost attains the highest Test R² values for HCl, SO₂, NOₓ, and CO (0.9268, 0.8567, 0.8817, and 0.7521, respectively), alongside the lowest Test MAE and RMSE, demonstrating its superior predictive accuracy and generalization capability. CatBoost also shows stable performance,

## Page 9

especially for HCl and SO\(_2\) (Test R\(^2\) of 0.9248 and 0.8519, respectively). In contrast, KNN and SVR perform relatively poorly for certain pollutants; for example, KNN’s Test R\(^2\) for CO is only 0.2217, reflecting limited capacity to capture complex nonlinear relationships. Linear models exhibit minimal discrepancy between training and testing errors, indicating stability, yet their overall R\(^2\) values remain low for NOx and CO, suggesting inadequate fit for highly nonlinear patterns. ANN achieves moderate performance, performing well for HCl but generally lagging behind ensemble tree-based models. Collectively, these results underscore the superior effectiveness of ensemble tree-based models in capturing complex pollutant dynamics, whereas linear models and KNN may be more suitable for simpler or predominantly linear relationships. The superior performance of XGBoost across all pollutants highlights its ability to handle complex relationships within the data. As shown in Fig. 4(e)-(h), XGBoost exhibited excellent fitting on the training datasets, while Fig. 4(i)-(l) illustrates its stable and accurate predictions on the testing datasets. Furthermore, XGBoost’s capacity to reduce errors and maintain consistent performance stems from its advanced tree-boosting algorithm, which iteratively reduces residual errors and ensures robustness.

The success of XGBoost underscores the critical role of feature selection through AntDE-DTFS in enhancing model performance (Table S3). By eliminating redundant and irrelevant features, the dataset’s predictive capacity was improved, leading to significant gains in model accuracy and reliability. These findings confirm that XGBoost, supported by effective feature selection, is the most suitable model for predicting pollutant concentrations. Its robust performance provides a reliable foundation for future applications in environmental monitoring and pollutant control.

3.3. Interpretation methods for the predictive model

3.3.1. Feature importance analysis

The identification of key factors influencing pollutant levels is critical for understanding and mitigating environmental impacts. Using the XGBoost model, Fig. 5 highlights the top 20 most important features for various pollutants. For a comprehensive view of all feature importances, refer to Fig. S1. This study focuses on a detailed analysis of the top five features of each pollutant to uncover their specific roles and contributions.

The effect on the HCl pollutant factors order importance as follows: temperature (75.9%) > pressure (8.8%) > flow (16.6%) > control value (5.3%) (Fig. 5(a)). This indicates that temperature plays a dominant role in influencing HCl emission levels, making it the most critical factor in determining the HCl concentration. Specifically, X122 (furnace flue gas treatment outlet temperature) was identified as the most important feature. Higher flue gas temperatures enhance the volatility of HCl, thereby resulting in higher HCl emissions during combustion (Aravind and de Jong, 2012). Conversely, at lower temperatures, the reaction rate of certain reactions, such as the absorption of HCl by lye, is faster, and the treatment effect is more favorable (Shuangchen et al., 2017). Other key features include X113 (reactor tower outlet temperature 1) and X120 (reactor tower internal temperature 3), both of which significantly affect HCl production and release (Hasan et al., 2021). Elevated reactor temperatures accelerate chemical reactions, promoting the formation of HCl, while excessively high temperatures may result in excessive HCl emissions (Jahirul et al., 2022). Additionally, X36 (furnace first flue gas duct temperature deviation) reflects temperature fluctuations within the furnace, where larger temperature variations can lead to unstable combustion, preventing the complete decomposition of HCl and affecting its emission levels (Lin et al., 2022). Lastly, X135 (furnace secondary cooling water flow compensation) indirectly affects HCl generation by regulating furnace temperature, further highlighting the critical role of temperature in HCl emissions (Meynendonckx et al., 2025).

The effect on the SO\(_2\) pollutant factors order importance as follows: pressure (42.4%) > temperature (34.1%) > flow (6.4%) > control value (6.9%) (Fig. 5(b)). This indicates that pressure within the furnace plays the most significant role in SO\(_2\) emissions. Specifically, X57 (stream drum pressure 2) was identified as the most important feature.

Fig. 6. This figure shows the number and percentage of elements in the intersection of the key factor sets for controlling each pollutant.

## Page 10

(a) Distribution of key parameters for controlling HCl pollutant concentrations in the MSWI process.

(b) Distribution of key parameters for controlling \(SO_2\) pollutant concentrations in the MSWI process.

Fig. 7. Distribution of key parameters for controlling different pollutants in the MSWI process. Each plot in (I)-(V) shows a partial dependence plot, where the Y-axis represents the predicted values of pollutant concentrations. (VI)-(IX) show partial dependence interactions. The bivariate PDP illustrates the interactions between various features, with the values in the figure representing the predicted pollutant concentrations.

## Page 11

(d) Distribution of key parameters for controlling CO pollutant concentration in the MSWI process.

Furnace pressure influences the availability of oxygen during combustion, which in turn affects \(SO_2\) formation. Higher pressures may lead to more complete combustion of fuel, altering the amount of \(SO_2\) generated and thereby affecting its emission levels (Xia et al., 2024). Another important feature is X39 (first flue gas duct lower right temperature), where the temperature is directly related to \(SO_2\) formation; elevated

## Page 12

temperatures generally result in increased \(\text{SO}_2\) generation (Meynendonckx et al., 2025). X115 (reactor tower outlet temperature 3) also plays a key role, as the temperature within the reactor tower directly influences the rate at which \(\text{SO}_2\) is formed. High temperatures in the reactor tower may lead to increased \(\text{SO}_2\) emissions (Zhu et al., 2023). X137 (furnace primary cooling water flow compensation) helps control furnace temperature, influencing \(\text{SO}_2\) formation. Variations in cooling water flow can cause temperature fluctuations that affect \(\text{SO}_2\) emissions (Hasan et al., 2021). Finally, X89 (furnace low-temperature superheater flue gas outlet pressure) is also important as it relates to furnace airflow control, where higher outlet pressures may impact temperature regulation and, consequently, \(\text{SO}_2\) emissions.

The effect on the \(\text{NO}_x\) pollutant factors order importance as follows: temperature (43.2%) > pressure (33.3%) > flow (15%) > control value (8.4%) (Fig. 5(c)). As with HCl emissions, temperature plays a significant role in \(\text{NO}_x\) generation. X63 (second furnace flue gas duct upper left temperature) was identified as the most important feature. The formation of \(\text{NO}_x\) is closely associated with high temperatures, as elevated temperatures facilitate the reaction between nitrogen and oxygen to form \(\text{NO}_x\). Thus, the temperature of the flue gas duct directly influences \(\text{NO}_x\) emissions (Liu et al., 2020). Other important features include X34 (chute temperature 2), where higher temperatures in the chute lead to more intense combustion, resulting in higher \(\text{NO}_x\) emissions. X88 (low-temperature superheater flue gas outlet pressure) is also critical, as increased outlet pressure can lead to higher temperatures, further promoting \(\text{NO}_x\) formation (Hu et al., 2019). X127 (economizer inlet temperature control valve position feedback) regulates the temperature of the economizer, allowing fine control of furnace temperatures and influencing \(\text{NO}_x\) emissions (Grieco and Poggio, 2009). Finally, X45 (furnace temperature 5-minute average) reflects the stability of furnace temperature, where more stable temperatures help prevent excessive \(\text{NO}_x\) formation. Thus, furnace temperature control plays a crucial role in managing \(\text{NO}_x\) emissions (Lu et al., 2023).

The effect on the CO pollutant factors order importance as follows: temperature (43.7%) > pressure (29.5%) > flow (21%) > control value (5.8%) (Fig. 5(d)). Similar to the generation mechanisms of other pollutants, temperature emerges as the most pivotal factor in the production of CO. X127 (economizer inlet temperature control valve position feedback) was identified as the most critical feature. By regulating the economizer inlet temperature, furnace temperatures can be controlled, which in turn affects CO formation. High temperatures generally lead to increased CO generation, making temperature regulation vital for CO emissions (Le Forestier and Libourel, 1998). X26 (right-side 27 throw furnace brick temperature detection) also appears as a key feature, as furnace wall temperature influences combustion efficiency. High wall temperatures can lead to increased CO production. X46 (first flue gas duct upper left temperature) and X39 (first flue gas duct lower right temperature) further demonstrate the importance of temperature in CO emissions. Elevated temperatures in the flue gas ducts contribute to greater CO formation, underlining the need for temperature control in managing CO emissions. Finally, X16 (right-side unit 2 wind chamber pressure) affects furnace airflow, which influences combustion efficiency and CO generation. Greater wind chamber pressure helps regulate airflow and reduce CO emissions (Chen et al., 2024b).

Through Venn diagram intersection analysis (Fig. 6), several key features were identified as playing a crucial role in the emission of multiple pollutants. Firstly, X89 (furnace low-temperature superheater flue gas outlet pressure) appears in the intersections for HCl, \(\text{SO}_2\), and \(\text{NO}_x\), indicating its significant influence on the emissions of these pollutants. The low-temperature superheater flue gas outlet pressure is closely related to the boiler's thermal efficiency and the characteristics of flue gas emissions. Excessive or insufficient gas pressure can reduce the heat exchange efficiency, thereby impacting pollutant formation and emission. Due to its critical role in the heat exchange process, X89 is a pivotal factor across multiple pollutant emissions. Additionally, X34 (chute temperature 2) appears in the intersections for both HCl and CO, as well as HCl and \(\text{NO}_x\), reflecting its substantial impact on these pollutants. Chute temperature directly affects the fuel–air mixing efficiency within the boiler, which in turn influences combustion completeness and pollutant generation. Improper temperature control may lead to incomplete combustion, increasing the production of harmful pollutants.

Further analysis reveals that X127 (economizer inlet temperature control valve position feedback) plays an important role in the intersections for HCl, CO, and \(\text{NO}_x\), highlighting its significance in controlling pollutant emissions (Lu et al., 2023). The economizer's temperature regulation directly impacts boiler efficiency and influences the stability of the combustion process and pollutant formation. Optimizing the position of the economizer inlet temperature control valve can effectively control the emission levels of pollutants during combustion. Moreover, X7 (furnace first duct lower left temperature) appears in the intersections for \(\text{SO}_2\), \(\text{NO}_x\), and CO, indicating its key role in the generation of these pollutants. Duct temperature is a direct reflection of the internal temperature distribution within the boiler, affecting combustion efficiency and pollutant formation. By precisely adjusting the duct temperature, \(\text{SO}_2\), \(\text{NO}_x\), and CO emissions can be effectively reduced.

3.3.2. Synergistic effects of the important features

A comprehensive diagram of the real boiler system at the factory is presented, with detailed markings indicating the distribution of the top 20 most important features (Fig. 7). This visualization provides a clear and intuitive view of the spatial distribution of the important features within the system. The one-dimensional PDP plots in Fig. 7(I)-(V) demonstrate the impact of individual features on model prediction outcomes, while the two-dimensional PDP plots in (VI)-(IX) illustrate how two features jointly influence the model's pollutant emission results, analyzing feature interactions and synergistic effects.

In controlling the HCl pollutant, the emission concentration is lowest when X122 is 136 °C; as this value continues to increase, pollutant concentration rises steadily. Controlling this parameter near 136 °C can reduce pollutant emissions. Regarding parameter X120, when the value reaches 144 °C, the pollutant concentration drops dramatically, but when it reaches 153 °C, it rises sharply again. Therefore, maintaining this parameter between 153 °C and 166 °C can reduce pollutant emission concentrations. Rational control of other key parameters can similarly control pollutant emission concentrations (Tang et al., 2022). For \(\text{SO}_2\), increasing values of the first four key parameters result in higher pollutant concentrations, while increasing X89 values can moderately reduce \(\text{SO}_2\) concentration. For \(\text{NO}_x\) pollutants, increasing X34 and X63 values gradually reduce \(\text{NO}_x\) concentrations; X88 experience a mutation at 8 Pa, and above 8 Pa, the pollutant concentration significantly decreases. Regarding the CO pollutant, increasing values of X127, X39, and X16 lead to decreasing CO concentrations, with mutations occurring during the change process; however, increasing values of X26 and X46 result in rising CO concentrations. This demonstrates that controlling these key parameters within reasonable ranges is crucial for controlling pollutant emission concentrations (Liu et al., 2022).

Fig. 7 (VI)-(IX) shows the two-dimensional PDP plots. These plots demonstrate the synergistic effects of parameter X122 and four other sensor characteristics on HCl pollutant emission concentrations. Redder colors indicate greater influence, while bluer colors indicate lesser influence. When X122 is below 140 °C, changes in the other four parameters have minimal impact on pollutant concentration; above 140 °C, increases in other parameter values elevate pollutant concentrations. For example, when X135 increases to approximately 2.55 t/h, the pollutant concentration reaches its maximum value of 4.11 mg/m³. When controlling X122 below 140 °C, variations in X135 values have virtually no effect on pollutant concentrations, with parameter X122 dominating the synergistic control. For \(\text{SO}_2\), when X57 is below 6.8 MPa, changes in other parameters minimally affect pollutant concentrations; above 6.8 MPa, changes in other parameters significantly influence \(\text{SO}_2\).

## Page 13

Fig. 8. Model interpretation based on the XGBoost algorithm. (a) Feature density scatter plot for HCl concentration: Each line stands for a feature, and the x-axis shows SHAP values. Each point represents a sample, and color codes feature values (red = high, blue = low). (b) Feature density scatter plot for SO₂ concentration. (c) Feature density scatter plot for NOₓ concentration. (d) Feature density scatter plot for CO concentration.

## Page 14

pollutant concentrations. For \(\text{NO}_x\), as X63 continuously increases, pollutant concentrations gradually decrease, while changes in other parameters' synergistic control have relatively minor effects on pollutant concentrations. X63 is crucial in controlling \(\text{NO}_x\) concentrations, and appropriately increasing this parameter can reduce pollutant concentrations. For the CO pollutant, CO concentrations gradually decrease with increasing X127 and decreasing X46 and X26 values; simultaneously, CO concentrations decrease with rising values of X127, X39, and X16. Controlling X127 below 10% can reduce the CO concentration.

3.4. Model interpretation

The model developed with the XGBoost algorithm showed the best performance, and the following discussion is based on this model. Interpretation is the process through which we can determine whether the model has truly learned the correct knowledge or simply achieved a high prediction accuracy for accidental reasons. Fig. 8 shows the summary of the SHAP plot of the XGBoost algorithm.

The SHAP analysis identifies the key features influencing HCl emissions as X122, X113, X79, X135, and X42. X122 (flue gas treatment outlet temperature) is the most critical feature, consistent with model-based findings that highlight the dominant role of temperature. Higher flue gas temperatures increase the volatility of HCl, leading to greater emissions during combustion (Grieco and Poggio, 2009). Similarly, X113 (reactor tower outlet temperature 1) and X135 (secondary cooling water flow compensation) are important temperature-related features that influence HCl formation and release, corroborating the model-based conclusion that temperature adjustments indirectly impact emissions (Lin et al., 2022).

For \(\text{SO}_2\) emissions, SHAP analysis ranks the key features as X79, X57, X82, X39, and X103. X57 (stream drum pressure 2) is significant, consistent with model findings that pressure affects oxygen supply and combustion efficiency, which influence \(\text{SO}_2\) generation. X39 (temperature at the bottom right of the first flue) and other temperature-related variables also play critical roles, as higher temperatures typically promote \(\text{SO}_2\) formation (Zhu et al., 2023).

SHAP analysis ranks the key features for \(\text{NO}_x\) emissions as X63, X54, X45, and X112. X63 (temperature at the top left of the second flue gas duct) and X45 (5-minute average furnace temperature) highlight the dominant role of temperature in \(\text{NO}_x\) formation, as elevated temperatures promote nitrogen-oxygen reactions (Liu et al., 2020). Temperature stability, as reflected in X45, is also critical for regulating \(\text{NO}_x\) emissions.

Key features influencing CO emissions, as ranked by SHAP, include X64, X46, X32, X70, and X127. X127 (economizer inlet temperature control valve position feedback) underscores the critical role of temperature regulation in CO formation (Lu et al., 2023). Features such as X46 (temperature at the top left of the first flue gas duct) and X32 (temperature at the bottom right of the first flue gas duct) further emphasize the importance of flue gas duct temperatures.

By comparing SHAP analysis with model-based feature importance analysis for HCl, \(\text{SO}_2\), \(\text{NO}_x\), and CO emissions, it is evident that the key features identified by SHAP align closely with those from model-based approaches. Both methods emphasize the dominant roles of temperature and pressure in determining pollutant emissions. While minor differences exist in the ranking and weighting of specific features, the overall consistency between the two approaches strengthens confidence in the results. This alignment provides a robust, multi-dimensional perspective for understanding the factors influencing pollutant emissions and enhances the interpretability of the model's decision-making process.

4. Conclusion

This study establishes an interpretable machine learning framework to disentangle the key factors governing pollutant emissions (HCl, \(\text{SO}_2\), \(\text{NO}_x\), CO) in municipal solid waste incineration (MSWI) processes, addressing the limitations of traditional "black-box" models in environmental management applications. A novel feature selection algorithm, AntDE-DTFS, was proposed to filter optimal input variables from 140 sensor-derived features, effectively reducing data redundancy while preserving critical information. Eight machine learning models—Bayesian Ridge, ElasticNet, XGBoost, LightGBM, KNN, CatBoost, SVR, and ANN—were systematically evaluated, with XGBoost demonstrating superior predictive performance across all pollutants: the \(\text{R}^2\) reached 0.92 for HCl, 0.87 for \(\text{SO}_2\), 0.89 for \(\text{NO}_x\), and 0.75 for CO, with corresponding RMSE of 0.2696, 2.0294, 7.0457, and 3.5596, respectively.

Feature importance analysis and SHAP interpretation collectively identified the dominant drivers of each pollutant and quantified their optimal operational thresholds for emission mitigation. For HCl, temperature was the primary influencing factor; maintaining the furnace flue gas treatment outlet temperature (X122) below 140 °C reduced HCl emissions by approximately 30% compared to values above 150 °C. For CO, the economizer inlet temperature control valve position feedback (X127) was critical—adjusting this parameter to exceed 11% decreased CO concentrations by up to 25% relative to settings below 8%. \(\text{SO}_2\) emissions were predominantly regulated by pressure: controlling the steam drum pressure (X57) below 6.8 MPa minimized \(\text{SO}_2\) output, with emissions at 6.0 MPa being 40% lower than those at 7.5 MPa. \(\text{NO}_x\) emissions were jointly affected by temperature and pressure, with the temperature at the upper-left of the second flue gas duct (X63) as the key factor—elevating this temperature above 780 °C reduced \(\text{NO}_x\) concentrations by 35% compared to temperatures below 750 °C. Partial dependence plots further revealed nonlinear synergies between these parameters, confirming that multi-factor coordinated control outperforms single-variable adjustment in emission reduction efficiency.

While this study successfully revealed the intrinsic relationships among multi-pollutant emission factors in MSWI processes, it has limitations: the one-week operational dataset may not capture long-term variations from waste composition, ambient conditions, or seasons. Regarding universality, the framework's core (AntDE-DTFS feature selection and XGBoost model) is transferable across MSWI plants-given consistent pollutant generation mechanisms (e.g., temperature-dependent HCl decomposition)-but quantitative thresholds are plant-specific, as furnace type (mechanical grate vs. fluidized bed), waste composition, and scale alter optimal ranges, requiring local data recalibration for application. Future work will address these gaps by extending datasets to long-term (6–12 months) and cross-regional samples, integrating real-time feedback for dynamic threshold updates, and exploring integration with MSWI control systems for automatic parameter adjustment and real-time emission reduction.

**CRediT authorship contribution statement**

**Xingyu Feng:** Writing – original draft, Visualization, Validation, Supervision, Software, Resources, Methodology, Formal analysis, Data curation. **Longshun Liu:** Investigation, Formal analysis, Data curation. **Mingshun Ye:** Methodology, Investigation. **Ondrej Mašek:** Methodology, Investigation, Formal analysis, Data curation. **Shaban Gouda:** Methodology, Investigation. **Kenlin Chang:** Investigation, Formal analysis, Data curation. **Xu Wang:** Investigation, Data curation. **Qing Huang:** Writing – review & editing, Validation, Supervision, Software, Resources, Funding acquisition, Data curation, Conceptualization.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Page 15

This study was supported by the Hainan Provincial Natural Science Foundation of China (423RC430, 422RC601, 23HNZX-08, 24HNZX-04), Hainan Province Science and Technology Special Fund (ZDYF2022SHFZ322), The Education Department of Hainan Province (Hnjgzc2022-3), National Natural Science Foundation of China (U24A20519), Haikou Key Science and Technology Program (2023-14), and supported by the specific research fund of The Academic Innovation Platform for Academicians of Hainan Province (YSPTZX202205, YSPTZX202512).  

Appendix A. Supplementary dataSupplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2025.115256.  

Data availabilityThe authors are unable or have chosen not to specify which data has been used. The data and code supporting the findings of this study will be publicly available at the following repository upon completion of organization: https://github.com/MrFENGXINGYU/MultiPollutant-MSWI-ML-Study.  

ReferencesAl-Yaseen, W.L., Idrees, A.K., Almasoudy, F.H., 2022. Wrapper feature selection method based differential evolution and extreme learning machine for intrusion detection system. Pattern Recogn. 132, 108912. https://doi.org/10.1016/j.patcog.2022.108912. Aravind, P. and de Jong, W. 2012. Evaluation of high temperature gas cleaning options for biomass gasification product gas for solid oxide fuel cells. Prog. Energy Combust. Sci. 38, 737–764.737–764. https://doi.org/10.1016/j.pecs.2012.03.006. Bi, J., Knowland, K.E., Keller, C.A. and Liu, Y. 2022. Combining machine learning and numerical simulation for high-resolution PM2.5 concentration forecast. Environ. Sci. Technol. 56, 1544–1556.1544–1556. https://doi.org/10.1021/acs.est.1c05578. Bianco, S.D., Parca, L., Petrizelli, F., Biagini, T., Giovannetti, A., Liorni, N., Napoli, A., Carella, M., Procaccio, V., Lott, M.T., et al., 2023. APOGEE 2: multi-layer machine-learning model for the interpretable prediction of mitochondrial missense variants. Nat. Commun. 14, 5058. https://doi.org/10.1038/s41467-023-40797-7. Cakiroglu, C., Demir, S., Hakan Ozdemir, M., Latif Aylak, B., Sariisik, G., Abualigah, L., 2024. Data-driven interpretable ensemble learning methods for the prediction of wind turbine power incorporating SHAP analysis. Expert Syst. Appl. 237, 121464. https://doi.org/10.1016/j.eswa.2023.121464. Chen, B., Perumal, P., Aghabeyk, F., Adediran, A., Illikainen, M., Ye, G., 2024a. Advances in using municipal solid waste incineration (MSWI) bottom ash as precursor for alkali-activated materials: a critical review. Resour. Conserv. Recycl. 204, 107516. https://doi.org/10.1016/j.resconrec.2024.107516. Chen, X., Ying-Yu, J., Wang, Y., Jing-Feng, C., Zhang, S., Zhi-Ding, B., Tang, L., Xiao-Wu, N., Jun-Hu, L., 2024b. Mutual disposal of municipal solid waste and flue gas on isolated islands. Appl. Energy 353, 122057. https://doi.org/10.1016/j.apenergy.2023.122057. Chen, Y., Cheng, X., Liu, A., Chen, Q., Wang, C., 2023. Tracking lake drainage events and drained lake basin vegetation dynamics across the Arctic. Nat. Commun. 14, 7359. https://doi.org/10.1038/s41467-023-43207-0. Cudjoe, D., Nketiah, E., Obuobi, B., Adjei, M., Zhu, B., Adu-Gyamfi, G., 2022. Predicting waste sorting intention of residents of Jiangsu Province, China. J. Clean. Prod. 366, 132838. https://doi.org/10.1016/j.jclepro.2022.132838. Cui, J., Wu, L., Huang, X., Xu, D., Liu, C., Xiao, W., 2024. Multi-strategy adaptable ant colony optimization algorithm and its application in robot path planning. Knowl.- Based Syst. 288, 111459. https://doi.org/10.1016/j.knosys.2024.111459. Dasireddy, V.D.B.C., Hajduk, S., Ruiz-Zepeda, F., Kovač, J., Likozar, B., Crnjak Orel, Z., 2021. CeO2 and TiO2 support material effects on NH3 decomposition pathway mechanism over Cu-Zn catalysts. Fuel Process. Technol. 215, 106752. https://doi.org/10.1016/j.fuproc.2021.106752. Dasireddy, V.D.B.C. and Likozar, B. 2017. Selective catalytic reduction of NOx by CO over bimetallic transition metals supported by multi-walled carbon nanotubes (MWCNT). Chem. Eng. J. 326, 886–900.886–900. https://doi.org/10.1016/j.cej.2017.06.019. Dong, J., Jeswani, H.K., Nzihou, A., Azapagic, A., 2020. The environmental cost of recovering energy from municipal solid waste. Appl. Energy 267, 114792. https://doi.org/10.1016/j.apenergy.2020.114792. Duan, H., Meng, X., Tang, J., Qiao, J., 2024. NOx emissions prediction for MSWI process based on dynamic modular neural network. Expert Syst. Appl. 238, 122015. https://doi.org/10.1016/j.eswa.2023.122015. Ebert, B.A.R., Geiker, M.R., Kunther, W., Kirkelund, G.M., 2021. Impact of electrodilatry remediation of MSWI fly ash on hydration and mechanical properties of blends with Portland cement. Constr. Build. Mater. 309, 125193. https://doi.org/10.1016/j.conbuildmat.2021.125193. Gómez-Sanabria, A., Kiesewetter, G., Klimont, Z., Schoepp, W., Haberl, H., 2022. Potential for future reductions of global GHG and air pollutants from circular waste management systems. Nat. Commun. 13, 106. https://doi.org/10.1038/s41467-021-27624-7. Grieco, E. and Poggio, A. 2009. Simulation of the influence of flue gas cleaning system on the energetic efficiency of a waste-to-energy plant. Appl. Energy 86, 1517–1523. 1517–1523. https://doi.org/10.1016/j.apenergy.2008.12.035. Guo, L., Xu, X., Wang, Q., Park, J., Lei, H., Zhou, L., Wang, X., 2024. Machine learning- based prediction of heavy metal immobilization rate in the solidification/ stabilization of municipal solid waste incineration fly ash (MSWIFA) by geopolymers. J. Hazard. Mater. 467, 133682. https://doi.org/10.1016/j.jhazmat.2024.133682. Han, B., Yu, K., 2025. Refining potential energy surface through dynamical properties via differentiable molecular simulation. Nat. Commun. 16, 816. https://doi.org/10.1038/s41467-025-56061-z. Hasan, M.M., Rasul, M.G., Khan, M.M.K., Ashwath, N., Jahirul, M.I., 2021. Energy recovery from municipal solid waste using pyrolysis technology: a review on current status and developments. Renew. Sustain. Energy Rev. 145, 111073. https://doi.org/10.1016/j.rser.2021.111073. Ho, W.T., Yu, F.W., 2021. Chiller system optimization using k nearest neighbour regression. J. Clean. Prod. 303, 127050. https://doi.org/10.1016/j.jclepro.2021.127050. Hoang, Q.N., Van Caneghem, J., Cryomans, T., Pittoors, R., Vanierschot, M., 2022. A novel comprehensive CFD-based model for municipal solid waste incinerators based on the porous medium approach. Fuel 326, 124963. https://doi.org/10.1016/j.fuel.2022.124963

## Page 16

X. Feng et al.

