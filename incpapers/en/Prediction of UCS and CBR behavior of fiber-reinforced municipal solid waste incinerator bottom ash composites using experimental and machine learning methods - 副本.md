## Page 1

Prediction of UCS and CBR behavior of fiber-reinforced municipal solid waste incinerator bottom ash composites using experimental and machine learning methods

Sanjeev Kumar\*, Davinder Singh

Department of Civil Engineering, Dr. B R Ambedkar National Institute of Technology, Jalandhar, Punjab 144011, India

ABSTRACT

The present study deals with the evaluation of municipal solid waste incinerator bottom ash under the various design parameters considering Geotechnical and Geoenvironmental engineering applications of bottom ash. The effect of fiber-reinforced cement stabilized municipal solid waste incinerator bottom ash at varied cement and fiber content is studied. A set of 117 Unconfined compressive strength and 97 California bearing ratio tests were performed for 13 mm and 19 mm polypropylene fibers. The experimental results confirmed that the addition of 1% fiber and 9% cement leads to a maximum advancement of Unconfined compressive strength and California bearing ratio values. The results show the applicability of these materials for constructing roads, embankments, and compacted fills. Selecting a set of variables from the experimental results, the machine learning models-Artificial Neural Networks, Adaptive Neuro-Fuzzy Inference systems, and Multilinear regression models were used to predict these results. Varying the cement percentage, fiber content, fiber length, and curing period, the experimental unconfined compressive strength and California bearing ratio values were calculated, and the same is compared with machine learning models. The results were found to be suitable for predicting unconfined compressive strength and California bearing ratio values. During the study, the results produced from Multilinear regression were observed to be less significant. In addition, SEM analysis of the experimented specimens was conducted to comment on the strength development due to variations in cement content, fiber content, and fiber length, after 28 days of curing. The proposed models resulted in reliable results and thus can be used to avoid time-consuming mechanical lab tests.

1. Introduction

Bottom ash obtained from municipal incinerator plants (MSW-IBA) is reported as non-toxic waste material and has limited concentrations of heavy metals compared to Fly ash from the same source [1-4]. Researchers have reported the possible applications of MSW-IBA for controlling the amount of residue disposal [5]. The use of MSW-IBA as an aggregate is practicable for creating an environmentally responsible and economically viable building material. In addition to its mineral composition, MSW-IBA has several similar physical properties to natural aggregates, making it a desirable alternative to natural aggregates and thus contributing to the environment [6-9]. Several studies have successfully demonstrated the potential use of MSW-IBA in road construction, mortar, concrete, and supplementary cementitious material. Some studies also suggest limiting the amount of MSW-IBA usage since it is found to be responsible for an irreversible alkali-silica reaction [10]. Also, weak MSW-IBA aggregates have resulted in lower-strength final products. Therefore, present stress has been laid on how to use MSW-IBA in construction materials most effectively. To overcome the limitations regarding MSW-IBA reuse, studies suggest that adding supplementary cementitious materials can improve the mechanical properties, enabling more comprehensive geotechnical-based applications [11].

The first incineration plant built in India was at Timarpur, Delhi, in 1987 as a part of the waste-to-energy (WtE) project with 3.75 MW of electricity generation capacity. The Ministry of New and Renewable Energy delivered a proposal to generate 500 MW of energy from WtE projects across the country and has achieved 40% of the goal. In the country, there is a lack of standard codes and guidelines limiting the usage of MSW-IBA. This results in the direct dumping of a potential resource due to a lack of innovations in recycling and reuse studies.

\* Corresponding author.
E-mail addresses: Sanjeevktl1993@gmail.com (S. Kumar), singhdj@nitj.ac.in (D. Singh).

https://doi.org/10.1016/j.conbuildmat.2022.130230
Received 7 November 2022; Received in revised form 14 December 2022; Accepted 24 December 2022
Available online 31 December 2022
0950-0618/© 2022 Elsevier Ltd. All rights reserved.

## Page 2

Proper investigations are required to classify the residue and condense the toxicity due to certain heavy metals (Pb, Cr, Cd, Br, and Ni). Thus, the reduction of the quantity of bottom ash dumped directly and the conservation of conventional natural aggregates for the development projects can be achieved [1,12].

Stabilization achieved using fiber reinforcement is proven more advantageous as it provides better stability than unreinforced ones and is preferred by researchers to achieve the best possible outcomes [13-15]. The impact of fiber content on composite strength characteristics, such as shear strength, compressive strength, and tensile strength, has been studied by researchers. It has been proved that soil-fiber composites perform better with advanced California bearing ratio (CBR) values when compared to virgin soils. The related research suggests that adding 10 percent fly ash to soil specimens gives a fourfold increase in the CBR values when compared to virgin specimens. At the same time, the 18% addition of fly ash results in eight times greater CBR values [16]. The fiber content is suggested not to be increased by more than 1.5% (12 mm) in cement-soil stabilization using pond ash as one of the additives due to economic feasibility [17]. Studies limit fiber inclusion up to 2% for improved CBR values. When exceeded, the values were found to be declined at different curing durations [18,19].

When quantifying a material's strength, Unconfined compressive strength (UCS) and CBR tests are the two most common testing procedures in geotechnical engineering. These tests cannot be replaced by each other because the testing and the failure mechanism are different for both tests. For quality control purposes, UCS tests are preferred, whereas to classify the stabilized subgrade conditions, CBR tests are being used. Related research by the second author confirms the applicability of polypropylene fiber (18 mm) for improving the UCS behavior of MSW-IBA when stabilized using cement [14,20].

Currently, studies are ongoing on the consumption of MSW-IBA as a sub-base. Thus, the inclusions of fiber-reinforced cement stabilized MSW-IBA composites are being studied. When combined with cement, MSW-IBA improves the bottom ash's mechanical properties and prevents environmental risks regarding real-time usage [21-23]. It has been noticed that the direct effect of fiber addition on MSW-IBA has not been studied much in detail as in the case of soils. Only a limited number of studies could comment on the performance of fiber-reinforced MSW-IBA based on strength parameters and CBR values.

Soft computing approaches are advancing and commonly used to describe the complicated behaviors of various geotechnical engineering classifications due to their greater predictive capability than conventional methods [24-27]. Studies comparing traditional statistical analysis and soft computing technologies showed that the latter is a more accurate forecaster than Regression analysis [28]. These approaches include Artificial Neural Networks (ANN), Multivariate adaptive regression splines (MARS), Adaptive Neuro-Fuzzy Inference System (ANFIS), Multi-Expression Programming (MEP), M5 Model Trees, Bayesian Inference, Ensemble Random Forest Regression (RF), Evolutionary Algorithms (EA), Support Vector Machines (SVMs) and many others [29-32]. Giustolisi et al. (2007) proposed categorizing diverse mathematical models according to the colors white, black, and grey. Due to the inability to openly describe the fundamental physical developments and the lack of transparency, ANNs and ANFIS are classified as "Black-box models" [27]. The practical predictive equations between inputs and the outputs can be achieved using the Bayesian inference method, MARS, and Evolutionary Polynomial Regression models, whereas for better visual representations of the solutions Genetic Programming, Decision Tree and RF can be preferred [33]. To precisely predict the final product's performance, an appropriate algorithm, training, and validation of experimental results is required.

The quantity of input and the type of variables in the input data sets influence the model's accuracy and working. Assessing and describing an appropriate link between the selected algorithm and the dataset is crucial. These models have effectively been used to expect the behavior of UCS and CBR values in concrete and soil stabilization-related studies [34-37]. Considering the implications and robustness of the presented models, it can be concluded that the newly created AI-based models, predominantly ANN and ANFIS, can forecast the UCS and CBR values of soils and can be used for other real-time geotechnical engineering problems. The study's authors are yet to see the application of ANN and ANFIS models to optimize the experimental results on MSW-IBA and its stabilized specimens and form one of the primary objectives.

In this study, ANN and ANFIS have been used to develop prediction models for the determination of UCS and CBR values. Four different components were used as input variables, mainly Cement percentage (C), Fiber content (FP), Fiber length (FL), and Curing period (CP). These variables were decided based on the materials used for the laboratory-based experiments. The primary objectives were to find the compressive behavior and the CBR ratios along with the effect of C, FP, FL, and CP on the stabilized composites. A correlation between these factors and the strength development was established and discussed. Based on the ANN and ANFIS model, the predicted values were compared based on statistical performance criteria such as Root mean square error (RMSE), Correlation regression coefficient (R²), and Variance accounted for (VAF). During the study, the cement content was limited to 3-9%, and the specimens were reinforced with 13 and 19-mm fibers varying from 0.5 to 1%, respectively.

2. Materials and methodology

2.1. MSW-IBA and cement

The bottom ash used in the present study was collected from the WtE plant in New Delhi, India. The Chemical composition of the batch is mentioned in Table 1, from which it can be commented that the batch of MSW-IBA used has a high SiO₂ concentration. MSW-IBA stabilization is performed using OPC-43 cement in percentages varying from 3 to 9 for respective specimens. The physical properties of the bottom ash used for the experimentation are mentioned in Table 2.

2.2. Polypropylene fiber

In the study, commercially available "Fibercast 500", a micro-reinforcement material (13 and 19 mm) has been used. Fibercast is a registered trademark of Propex Operating Company. Per specifications, it is 100 percent virgin homopolymer polypropylene fine fibers without any olefin materials. The same is available in different sizes and specifications from different manufacturers. These are primarily used for precast concrete production and soil improvement applications. Table 3 mentions the characteristics of the Propylene fiber used for the study. Different materials used in this study are shown in Fig. 1.

2.3. Preparation of mix specimens

When tested for mechanical properties, MSW-IBA procured from the WtE plant was thoroughly mixed to achieve homogenous behavior. The ash was air-dried to accomplish the natural oxidation of the contaminants. Later the same batch was oven-dried to ensure the precision regarding water addition. The total dry weight (W) of MSW-IBA-fiber-

## Page 3

Table 2Physical properties of MSW-IBA.

| Property                  | Observation |
|---------------------------|-------------|
| Colour                    | Lighter greyish |
| Plasticity                | Non-plastic  |
| Fineness Modulus         | 4.54         |
| C (Pa)                    | 0           |
| LOI (%)                   | 2.34         |
| \( W_{\text{opt}} (\%) \)      | 11.84        |
| MDD (kN/m³)              | 19.5         |
| Coefficient of curvature (C\(_c\)) | 1.47 |
| Specific Gravity (G)     | 2.165        |
| Friction angle (φ)       | 42°18'      |

Table 3Physical properties of polypropylene fibers.

| Physical properties | Values |
|----------------------|---------|
| Length               | 13 mm and 19 mm |
| Specific gravity (G) | 0.91–0.92 |
| Color                | Transparent |
| Diameter (mm)        | 0.02 each |
| Water absorption (in 24 h) | 0.3 % |
| Melting point        | 168 °C    |
| Acid resistance      | Excellent  |
| Tensile strength     | 600 MPa   |

cement is calculated using Eq. (1).

\[ W = W_m + W_f + W_c \]  

where \( W_m, W_f, \) and \( W_c \) are dry weights of MSW-IBA, fiber, and cement, respectively. Hence, the above equation can be justified as:

\[ W = (P_m + P_f + P_c) \times W_{\text{mfc}} \]  

In the equation mentioned above, \( P_m \) stands for the MSW-IBA proportion= \( W_m / W_{\text{mfc}} \), \( P_f \) states the proportion of fiber used= \( W_f / W_{\text{mfc}} \), and \( P_c \) stands for the proportion of the cement= \( W_c / W_{\text{mfc}} \). Here \( W_{\text{mfc}} \) stands for the cumulative weight of MSW-IBA, fibers, and cement. The dry weight \( W \) has been calculated for \( P_m \): 100, 97, 95, 93, and 91. The fiber content \( P_f \) for both 13 and 19 mm fiber lengths was 0, 0.5 %, 0.75 % and 1 %, whereas the values for \( P_c \) were 0, 0.03, 0.05, 0.07 and 0.09. All the specimens for respective tests were prepared at optimum water content (\( W_{\text{opt}} \)) only. First, the cement is mixed thoroughly with over-dried MSW-IBA, and water is added to the required amount. First, ash–cement and fibers were mixed in a dry state, and water was added later to ensure proper mixing of fiber in reinforced specimens. The combinations of the mixed specimens and respective composition is mentioned in Table 4.

2.4. Experimental analysis

The Modified projector compaction tests ASTM (1557-78), were executed to find out the \( W_{\text{opt}} \) and Maximum dry density (MDD) values for the respective mix [38]. The test confirms the cement and fiber addition behavior on stabilized MSW-IBA specimen \( W_{\text{opt}} \) and MDD values. The specimens were later prepared according to their respective \( W_{\text{opt}} \) for UCS testing of the stabilized mixes as per ASTM (2166-98) (2000). Before the final testing, these samples were cured for 0, 7, 14, 28, and 90 days in an Automatic relative humidity chamber. The same proportion was tested for CBR values with and without fiber addition under soaked and unsoaked conditions. The specimens were prepared at respective \( W_{\text{opt}} \) and MDD values for the CBR testing per ASTM D1883-05. These specimens were kept for curing for 4 and 28 days to ensure the soaked conditions and subsequently tested for the CBR values.

Fig. 1. Materials used during the study: (a) MSW-IBA, (b) OPC-43 cement, (c) 13 mm and (d) 19 mm polypropylene fiber.

## Page 4

Table 4Details of cement and fiber concentration for specimens prepared for the study.

| S.No | MSW-IBA (%) | Cement (%) | Fiber length (mm) | Fiber (%) |
|------|-------------|------------|------------------|-----------|
| 1.   | 97          | 3          | 0                | 0         |
|      | 96.5        | 13, 19     | 0.5              | 0.75      |
|      | 96.25       | 13, 19     | 0.75             | 1.0       |
|      | 96.0        | 13, 19     | 1.0              | 0         |
| 2.   | 95          | 5          | 0                | 0         |
|      | 94.5        | 13, 19     | 0.5              | 0.75      |
|      | 94.25       | 13, 19     | 1.0              | 1.0       |
|      | 94.0        | 13, 19     | 1.0              | 0         |
| 3.   | 94          | 7          | 0                | 0         |
|      | 92.5        | 13, 19     | 0.75             | 0.75      |
|      | 92.25       | 13, 19     | 1.0              | 1.0       |
|      | 92.0        | 13, 19     | 1.0              | 0         |
| 4.   | 91          | 9          | 0                | 0         |
|      | 90.5        | 13, 19     | 0.5              | 0.75      |
|      | 90.25       | 13, 19     | 0.75             | 1.0       |
|      | 90.0        | 13, 19     | 1.0              | 1.0       |

2.5. Development of prediction model

2.5.1. ANN model

First established in the 1950s, ANN is a highly parallel computing system that emulates the architecture of the human brain. ANN can internalize an input signal pattern, and the automated processing is performed by constantly adjusting network connection strengths (adaptive weights). In a neural network, a large number of interconnected neurons are presented, similar to the brain. The only difference is that the architecture of an ANN model is more straightforward than the biological brain. A typical ANN model consists of an input neuron layer, a hidden layer (one or more than one), and the final output layer in a desired number of neurons. Fig. 2(a) and 2(b) illustrate the architecture of the considered models.

For different constructed ANN models, 70 percent of the data was used for training, while the rest was used for testing and cross-justification purposes (15% each). These models were constructed based on trial and error, and the Sigmoid transfer function produced the minimum errors for the forecasted UCS and CBR values from the training and testing dataset. Studies related to ANN in geotechnical works were referred to while designing these models in MATLAB R2021a (version 9.10) and further analysis of the obtained results [27,39,40].

2.5.2. ANFIS model

The fuzzy inference approach permits the decision-making process to describe ambiguous conditions as rules, making it a popular method for solving different problems. Neuro-fuzzy systems, a combination of ANN and fuzzy networks, offer the benefits of making things simpler compared to standard neural networks. In an ANFIS architecture, five major layers are involved. These are the fuzzy layer, product layer, controlled layer, de-fuzzy layer, and the final output layer. All these five layers are depicted in Fig. 3(a) and 3(b).

In this study, the ANFIS model for UCS and CBR predictions was prepared using the fuzzy toolbox of MATLAB R2021a (version 9.10). The C, FP, FL and CP (days) (input parameters) were considered for the prediction of UCS and CBR (output parameters). Seventy percent of the dataset was consumed for the training, whereas the remaining 30 percent was used for the testing and authentication of the model. The "gaussmf" type membership function was selected for the input side, whereas the "linear membership function" was opted for the output. The dataset for the testing of the model was randomly selected, and the summary is mentioned in Table 5. Due to an extensive data set, a FIS is first constructed using a "sub-cluster" that was trained using the "triangular membership function" (TMF) [39]. Venkatesh and Bind (2020) suggest using the grid portioning method (GPP) as the size of inputs used in the present case is less than six [41].

The parameters such as RMSE, \( R^2 \) and VAF have been undertaken to compare the experimental and predicted data of both models. The expression for the determination of RMSE, \( R^2 \) and VAF is given in Eqs. (3), (4), and (5), respectively.

\[
R^2 = 1 - \frac{\sum_{i=1}^{N} (y_i' - \bar{y}_i'')^2}{\sum_{i=1}^{N} (y_i' - \bar{y}_i'')^2}
\]

\[
RMSE = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (y_i' - \bar{y}_i'')^2}
\]

\[
VAF = \left[ 1 - \frac{var(y_i' - \bar{y}_i'')}{var(y_i'')} \right] \times 100
\]

\( N, y_i' \) and \( \bar{y}_i' \) represents the number of data points, observed values, and mean output values, respectively. RMSE values confirm the depravity of the model predictions and give better insights when compared to MSE. The value of VAF is one of the standard measures to check the perfection of a model and can be defined as the Variance between the observed and the modeled values. Excessive training to attain the best results from a model also leads to overfitting, affecting the model's practical application. Gandomi and Roke suggest the same can be prevented using the Objective function or OBF (Eq. (6)), where \( T \) and \( V \) represent the training and validation points [30]. The lowest value (near zero) suggests the best predictive model; hence the ones with the highest values were neglected.

\[
OBF = \left( \frac{z_T - z_V}{z} \right) P_{iT} + 2 \left( \frac{z_V}{z} \right) P_{iV}
\]

(6)

Fig. 2. Adopted ANN architectures for the prediction of (a) UCS and (b) CBR values.

## Page 5

Table 5 Summary of input and output parameters in the used dataset.

| Parameters                  | Symbol | Minimum value | Maximum value | Mean | Standard deviation |
|----------------------------|--------|---------------|--------------|------|---------------------|
| Cement percentage (input)   | C      | 0             | 9            | 5.79 | 2.47               |
| Fiber percentage (input)    | F      | 0             | 1            | 0.62 | 0.34               |
| Fiber length (input)        | FL     | 0             | 19           | 13.24| 6.68              |
| Curing period (input)       | CP     | 0             | 28           | 17.5 | 10.59 (for UCS)12.10 (for CBR) |
| UCS (output)               | UCS    | 23            | 1196         | 684.94| 221.15            |
| CBR (output)               | CBR    | 18            | 85           | 40.84| 14.14             |

3. Results and discussion

The UCS and CBR values were calculated after different sets of curing periods. The effect of cement and fiber content, along with the fiber length and curing period, was later studied by analyzing the respective data.

3.1. Effect of cement and fiber content on compaction

The stabilization of MSW-IBA was performed by varying the cement and fiber content at different percentages, and the final values are presented in Table 6. With the increment in cement content from 3 to 9%, the MDD values were reduced from 17.05 to 16.68 kN/m\(^3\). Varying the fibers percentages from 0.5 to 1% for the varying cement content caused decreased MDD values of reinforced MSW-IBA specimens from 16.53 to 16.28 kN/m\(^3\) and 16.73 to 16.18 kN/m\(^3\) for 13 mm and 19 mm fiber lengths respectively. The same trend has been justified in previous works suggesting the formation of clusters like coarse aggregates due to the reaction between MSW-IBA and cement [15,42]. The formation of composites leads to an increased void ratio which further causes decreased density of the final product. Further addition of cement content leads to increased volume due to immense cluster size, leading to a drop in MDD values. It should be noted that OMC values were increased in the case of fiber addition due to water absorption.

Table 6 Results of compaction tests for Unreinforced and Reinforced MSW-IBA-Cement specimens (1% fiber, 19 mm).

| Mix design | OMC (%) | MDD (kN/m\(^3\)) | |
|-----------|---------|-----------------| |
|           | Unreinforced | Reinforced | |
| 100M      | 11.94   | -              | 17.14   |
| 97M3C     | 13.99   | 19.5           | 17.05   |
| 95M5C     | 14.19   | 19.93          | 16.91   |
| 93M7C     | 14.35   | 20.35          | 16.73   |
| 91M9C     | 15.59   | 20.09          | 16.68   |

M = MSW-IBA (%), C = Cement (%). 

3.2. Effect of cement and fiber content on UCS

The effect of the cement addition on UCS values can be studied in Fig. 4. The UCS tests were conducted on reinforced and unreinforced stabilized MSW-IBA specimens for curing 7, 14, 28, and 90 days. The fiber content for both 13 mm and 19 mm specimens varied per the percentage mentioned in the design mix section. The cement content was also varied to compare the results of fiber addition to cement-stabilized specimens. From the results obtained, it was concluded that the increased cement content improves the UCS values of the specimens. The result obtained for 3% cement content for a seven-day curing period was calculated as 341 kPa, which, when considered as the base value, finds significant improvement of 219% and 245% for 13 mm and 19 mm fiber addition, respectively, when tested after 90 days curing. The relative gain compressive strength due to fibers \(F_g\) is defined in Eq. (7) as.

\[
F_g = \frac{q_f - q_c}{q_c}
\]

(7)

where, \(q_f\) and \(q_c\) stands for reinforced and unreinforced UCS values of individual mixes. The results in Table 7 show a gain in UCS observed for 1% fiber addition for 13 mm and 19 mm fiber length for different cement concentrations.

3.3. Effect of cement content and fiber content on CBR

The CBR tests were studied for various mixes where cement content differs from 0 to 9%. The specimens were studied for 0, 4, and 28 days of curing to analyze the effect of cement addition. The CBR values for reinforced MSW-IBA specimens using 19 mm fibers with varying cement and fiber content are depicted in Fig. 5.

For non-treated MSW-IBA, the obtained CBR values for soaked and unsoaked conditions were 16 and 19%, respectively. According to the Indian Road Congress, the same qualifies as the sub-base material for rural roads. The addition of cement amended the soaked CBR values, suggesting the effective use of cement-stabilized MSW-IBA in the sub-base course; thus, natural resources can be protected. The improved CBR values were observed due to the interlocking properties of cement

## Page 6

Table 7

Average UCS values (kPa) of unreinforced and reinforced MSW-IBA specimens with 1% fiber content for a 28-day curing period.

| Mix designation | UCS (kPa) | UCS (kPa) | UCS (kPa) | Fg (%) | Fg (%) |
|----------------|----------|----------|----------|-------|-------|
|                | Unreinforced | Fiber reinforced (13 mm) | Fiber reinforced (19 mm) | Fiber reinforced (13 mm) | Fiber reinforced (19 mm) | mm |
| 97M3C         | 577      | 719      | 798      | 24.6  | 38.3  |
| 95M5C         | 653      | 844      | 909      | 29.2  | 39.2  |
| 93M7C         | 689      | 941      | 1008     | 36.6  | 46.3  |
| 91M9C         | 763      | 1101     | 1196     | 44.3  | 56.7  |

and its cohesive nature. Adding fibers further improved the CBR values, resulting in a continuous rise with increased fiber content at respective cement content.

3.4. Effect of fiber length on UCS and CBR values

The outcome of fiber length on UCS and CBR values was studied for fiber length (13 and 19 mm), and the observations were quantified after 90 and 28 days of controlled curing, respectively. The observed values for UCS and CBR for 13 mm and 19 mm fibers at respective cement and fiber content are graphically represented in Fig. 6 and Fig. 7.

Fig. 6 and Fig. 7 confirms the improvement in the UCS and CBR values corresponding to fiber length. The maximum value for specimens prepared using 19 mm fiber for UCS and CBR tests were 1211 kPa and 85%, respectively (for 28 days of curing). The overall advancement in UCS and CBR values from 13 to 19 mm fiber length at nine percent cement content was found to be 214 kPa and 46.55%. This development may be due to complex anchorage action causing higher resistance against pullout forces and complex mobilization. The results for CBR were increased from 180 to 570% for a cut length of 19 mm fiber for a 28-day curing period.

3.5. Effect of curing age on UCS and CBR values

The curing period played an essential role in strength development for both the reinforced and unreinforced stabilized MSW-IBA specimens. The effect of fiber and cement addition was studied for 7, 14, 28, and 90 days for UCS values and 4 and 28 days for CBR values, respectively.

Fig. 5. CBR values for reinforced MSW-IBA specimens using 19 mm fibers in different concentrations for respective cement content.

## Page 7

Fig. 6. UCS values observed for 13 mm and 19 mm fibers at respective cement and fiber content.

Fig. 7. CBR values observed for 13 mm and 19 mm fibers at respective cement and fiber content.

Fig. 8. UCS values for 9 % cement and 19 mm fibers at the respective fiber content.

## Page 8

Fig. 8 and 9 depict UCS values for 9 % cement and 19 mm fibers at respective fiber content for different curing periods.

As shown in Fig. 8 and Fig. 9, the MSW-IBA mixed with 9 % of cement content having fibers of 19 mm (1 % by weight) resulted in UCS values of 386, 894, 1037, 1196, and 1211 kPa for curing of 0, 7, 14, and 28 days, respectively. Significant CBR values were observed when load penetration curves for a 28-day curing period were plotted by varying the percentage cement from 3 to 9 and the percentage fiber for 19 mm fibers from 0.5 to 1. This development can be explained by the pozzolanic nature of the cement when MSW-IBA/fiber composite reacts under the presence of moisture causing strength development. For UCS specimens, the results confirmed that increasing the fiber content leads to better peak strength up to more significant strains.

3.6. Prediction of UCS and CBR using ANN

The validation-based initial stopping method was implemented to eliminate the chances of overfitting. In this method, data set training is involved leading to updated weights and biases of the network. The training and validation error was monitored, and the value for both errors was found to be less. The overfitting of the network leads to an increase in error on the validation set. According to the obtained results, the ANN was trained for 25 epochs, and for eleven iterations, the validation error suggests the best performance with the lowest validation error from each epoch. \(R^2\), RMSE, and VAF values observed for different architectures are mentioned in Table 8.

The square root of the coefficient of determination for training, validation, testing, and entire UCS data are calculated to be 0.950, 0.941, 0.98, and 0.956, respectively, and for the CBR data, it resulted in 0.978, 0.965, 0.98 and 0.97. A value of one suggests an optimal condition for the square root of the coefficient of determination; however, if it comes to more than 0.80, the results are suitable for final implementations [43]. For the ANN models used for the prediction of UCS and CBR values, the value of the OBF turned out to be 0.21 and 0.29, respectively. Moreover, the test data set suggests that the developed ANN model has a high degree of prediction accuracy; therefore, the model can generalize and make good predictions on unobserved data. Fig. 10 (a) and 10 (b) represent the predicted values for UCS, and the CBR test was calculated using the ANN model.

3.7. Prediction of UCS and CBR using ANFIS

The results obtained for ANFIS after putting the same set of variables (inputs) used for ANN for raw values optimization were different. Fig. 11 advocates the estimation of UCS and CBR values of MSW-IBA using ANFIS models.

As shown in Fig. 11, the overall coefficient \(R^2\) are 0.97 and 0.98 for the training set of UCS and CBR values, respectively. Hence ANFIS is capable of predicting the same easily. For testing data sets for UCS and CBR values, the observed values are 0.983 and 0.981. Based on performance criteria, in contrast to testing and validation results, the findings for training datasets resulted in higher values. This suggests that ANFIS models have performed reasonably better than the ANN models [39]. The \(R^2\), RMSE, and VAF turned out to be higher, while the OBF of the UCS and CBR models are 0.031 and 0.029, respectively, recommending the overfitting of the model is under control.

3.8. Evaluation of results from ANN, ANFIS, and MLR

A model can be considered acceptable if the proportion of datasets to input parameters is 3, preferably larger than 5, as suggested by Frank and Todeschini (1994) [30]. As per the review, no AI technique or model has been implemented to estimate the UCS and CBR values of MSW-IBA and cement mixes. For this study, the ratio of \(R_{Data/Input}\) equals 20.25 (training set) and 8.75 (validation and testing set) for UCS, whereas the \(R_{Data/Input}\) values for CBR are 15 (training set) and 6.5 (validation and testing set), which are higher and follow-up the recommended criteria. Comparing two models only by comparing the \(R^2\) is not sufficient to comment on their performance. Therefore, the robustness of the proposed models was assessed using a number of statistical indicators. Fig. 12 compares the results obtained for the experimental and forecasted values for training, validation, and testing datasets.

The MLR model states the critical relationship between the independent and the dependent variables used in the study. MLR results in a linear function of the forecaster variables for predicting UCS and CBR values. It was discovered that the performance of MLR declined (comparing the statistical indicators) throughout the validation phase, limiting the implementation of regression-based models [44,45]. The value of \(R^2\) for MLR models for UCS and CBR predictions was 0.89 and 0.85, respectively. The relation between the independent and dependent variables for UCS and CBR calculations using MLR is mentioned in Eqs. (8) and (9).

\[
\text{UCS} = 63.31C + 9.55FL + 127.26F + 2.70CP + 61.16 \quad (8)
\]

\[
\text{CBR}(\%) = 3.87C + 0.937FL + 10.62F + 0.62CP - 14.58 \quad (9)
\]

Fig. 9. CBR values for 9 % cement and 19 mm fibers at the respective fiber content.

## Page 9

Table 8
Different ANN architectures for the prediction of UCS and CBR values.

| For UCS | For CBR |
|--------|--------|
| Architecture | R² | RMSE | VAF | Architecture | R² | RMSE | VAF |
| 4-2-1   | 63 % | 0.419 | 85.121 | 4-4-1   | 84 % | 0.125 | 91.113 |
| 4-4-1   | 84 % | 0.70  | 89.761 | 4-7-1   | 83 % | 0.171 | 89.437 |
| 4-4-2-1 | 95 % | 0.088 | 97.641 | 4-2-2-1 | 91 % | 0.109 | 92.445 |
| 4-5-2-1 | 69 % | 0.116 | 80.113 | 4-4-4-1 | 97 % | 0.078 | 98.112 |
| 4-5-8-1 | 92 % | 0.107 | 95.322 | 4-5-5-1 | 95 % | 0.101 | 96.128 |

Fig. 10. Relationship between predicted and measured (a) UCS values and (b) CBR values using ANN.

Fig. 11. Relationship between predicted and measured (a) UCS values and (b) CBR values using ANFIS.

3.9. SEM analysis

The SEM analysis was performed after 28 days of curing to comment on the pozzolanic behavior of MSW-IBA. Bottom ash takes time to react with cement completely. Hence, testing was performed after 28 days. UCS specimens were analyzed at high electron tension of 6 kV using SIGMA 500VP Field Emission Scanning Electron Microscope with EBSD Sensors at the Institute Instrumentation Centre, NIT Jalandhar. Due to the non-conductive nature of the specimens, the gold coating was provided to achieve quality results. In Fig. 13, the morphology of particles and the porosity can be observed in different specimens. The SEM images observed the presence of C—S—H gel, Ettringite, unreacted Ca (OH)₂, and CaO₃. The AFt phase ettringite is quite common in pozzolanic products; thus, it is highly detectable in micrographs [46].

The results of SEM confirm the strong presence of C—S—H gel surrounding the fiber and bottom ash particles (Fig. 13(b)). Specimens with higher cement percentages showed strong voids coverage, leading to enhanced UCS and CBR results with time (Fig. 13(a)). The reinforcement allows the polypropylene fiber to resist further development of cracks during loading hence leading to higher UCS values. Comparing the reinforced and unreinforced SEM images (Fig. 13(a) and Fig. 13(d)), the use of 19 mm polypropylene fibers in cement-stabilized MSW-IBA specimens with higher cement content resulted in advanced results due to its even surface that requires more cohesive particles to support its bond with cemented ash matrix. The narrow and nano-cracks on the MSWI-Cement matrix are visible when more fibers are involved.

4. Conclusions

The results have been studied for strength development in MSW-IBA composites for different cement and fiber content, fiber length, and curing periods. The proposed ANN and ANFIS models in this work aimed to indirectly predict UCS and CBR considering the above-mentioned variations. The developed models assure quality results and avoid delays in obtaining UCS and CBR results due to time restrictions. After analyzing the experimental and forecasted results, the following

## Page 10

Fig. 12. Difference in predicted and measured UCS and CBR values using ANN and ANFIS.

Fig. 13. SEM images of (a) MSWI-IBA with 3% Cement, (b) MSWI-IBA with 9% cement, (c) MSWI-IBA with 7% cement and 0.5% fiber (13 mm), and (d) MSWI-IBA specimen with 9% cement and 1% fiber (19 mm).

## Page 11

conclusions can be made.

1. The study confirms the enhancement in the geo-mechanical properties of MSW-IBA due to the addition of cement. Quality results were achieved when the curing period was increased along with increased cement content. The reinforcement of the same using polypropylene fibers suggests the suitability of MSW-IBA as the base material for pavements and backfilling, despite using conventional resources.

2. The curing period enhanced the UCS values, and the rate of strength gain was noticed to be very high for seven days of curing periods. The results revealed that 78% percent strength gain for fiber-reinforced MSW-IBA UCS samples. Addition of cement content 3, 5, 7, 9% and fiber 1% (19 mm) improved values by 127, 158, 187, and 240% and 133, 168, 208, and 245% after 28 and 90 days curing period, respectively.

3. The addition of fibers enhanced the load-deformation behavior through interlocking, leading to higher surface friction between the bottom ash particles. The results confirm that by increasing the cement content for specimens with 19 mm fiber length from 3 to 9% and 1% fiber, the CBR values progressed to 56.2–187.5% when tested for unsoaked conditions, whereas the 4 and 28 days of curing led to the advancement of 81.2 to 262.5% and 106.2 to 431% respectively.

4. The addition of 19 mm polypropylene fibers has a better reinforcement effect on compressive strength than the 13 mm fibers in stabilized MSW-IBA specimens with high cement contents. The UCS and CBR values of fiber-reinforced MSW-IBA specimens increase as curing time increases, and the influence of fibers is more pronounced at a younger age.

5. The applicability of ANN and ANFIS models was tested using \( R^2 \), RMSE, VAF, and OBF values, and the same is compared with the performance of the MLR model. With \( R^2 \) values of 0.89 and 0.85, the MLR models underperformed, whereas ANN and ANFIS models of different architectures delivered significant results. Thus, from comparing OBF and other parameters, ANN and ANFIS proved to be more effective in the future prediction of UCS and CBR values for MSW-IBA composites.

5. Recommendations

The study on the fiber-reinforced MSW-IBA-Cement specimens covers the experimental investigations for UCS and CBR tests which are later optimized using ANN and ANFIS models using a limited number of inputs. This combination of inputs may vary, and a different model using better AI techniques can be developed depending upon the demand of the practitioner. The research work establishes the methods necessary to continue creating a more significant application with different ANNs operating in parallel and covering all potential combinations of attributes involved. Our ongoing research focuses on the utilization of MSW-IBA for geotechnical and geoenvironmental applications using cement and polypropylene fiber properties. Additionally, the authors of the study recommend validating the above experimental results using Support vector machines, Multi-expression programming, Bayesian method, Gradient boosted trees, Random Forest regression, and other AI methods [47]. Each technique has certain limitations, mainly generalization capacity, project explicit, sparse data processing, slow convergences, overfitting, and computational complexity. Therefore, prior knowledge about the mechanism involved in these techniques must be gained.

Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

References

[1] R. Forteza, M. Far, C. Seguí, V. Cerdá, Characterization of bottom ash in municipal solid waste incinerators for its use in road base, Waste Manag. 24 (2004) 899–909, https://doi.org/10.1016/j.wasman.2004.07.004.
[2] T.P. Huynh, S.H. Ngo, Waste incineration bottom ash as a fine aggregate in mortar: An assessment of engineering properties, durability, and microstructure, J. Build. Eng. 52 (2022), 104446, https://doi.org/10.1016/J.JOBE.2022.104446.
[3] J.E. Aubert, B. Husson, A. Vaquier, Metallic aluminum in MSWI fly ash: quantification and influence on the properties of cement-based products, Waste Manag. 24 (2004) 589–596, https://doi.org/10.1016/J.WASMAN.2004.01.005.
[4] De Brauer, C., Lupsea-Toader, M., Blanc, D., Hammoud, O.: Modélisation géochimique du comportement à la lixiviation des mâchefers d’incinération de déchets non dangereux. Environnement, Ingénierie & Développement. N° 85-EID, 40-49 (2021). 10.46298/EID.2021.7696.
[5] A. Vaitkus, J. Gražulytė, V. Vorobjovas, O. Šernas, R. Kleizienė, Potential of MSWI bottom ash to be used as aggregate in road building materials, Balt. J. Road Bridg. Eng. 13 (2018) 77–86, https://doi.org/10.3846/BJRE.2018.401.
[6] O. Ginés, J.M. Chimenos, A. Vizcarro, J. Formosa, J.R. Rosell, Combined use of MSWI bottom ash and fly ash as aggregate in concrete formulation: environmental and mechanical considerations, J. Hazard. Mater. 169 (2009) 643–650, https://doi.org/10.1016/J.JHZMAT.2009.03.141.
[7] C.J. Lynn, G.S. Ghataora, R.K. Dhir, OBE, Municipal incinerated bottom ash (MIBA) characteristics and potential for use in road pavements, Int. J. Pavement Res. Technol. 10 (2017) 185–201, https://doi.org/10.1016/j.ijprt.2016.12.003.
[8] R.K. Dhir, J. de Brito, C.J. Lynn, R.V. Silva, Case studies and standards, Sustain. Constr. Mater. 331–390 (2018), https://doi.org/10.1016/B978-0-08-100997-0.00009-9.
[9] R.V. Silva, J. de Brito, C.J. Lynn, R.K. Dhir, Environmental impacts of the use of bottom ashes from municipal solid waste incineration: a review, Resour. Conserv. Recycl. 140 (2019) 23–35, https://doi.org/10.1016/j.resconrec.2018.09.011.
[10] N. Saikia, G. Cornelis, G. Mertens, J. Elsen, K. Van Balen, T. Van Gerven, C. Vandecasteele, Assessment of Pb-slag, MSWI bottom ash and boiler and fly ash for using as a fine aggregate in cement mortar, J. Hazard. Mater. 154 (2008) 766–777, https://doi.org/10.1016/J.JHZMAT.2007.10.093.
[11] Y. Liu, D.E.L. Ong, E. Oh, Z. Liu, R. Hughes, Sustainable cementitious blends for strength enhancement of dredged mud in Queensland, Australia. Geotech. Res. 9 (2022) 65–82, https://doi.org/10.1680/JGERE.21.00046/ASSET/IMAGES/SMALL/JGERE9-0065-F10.GIF.
[12] C.H.K. Lam, A.W.M. Ip, J.P. Barford, G. McKay, Use of incineration MSW ash: a review, Sustain. 2 (2010) 1943–1968, https://doi.org/10.3390/SU2071943.
[13] S.R. Kaniraj, V. Gayathri, Geotechnical behavior of fly ash mixed with randomly oriented fiber inclusions, Geotext. Geomembranes. 21 (2003) 123–149, https://doi.org/10.1016/S0266-1144(03)00005-0.
[14] D. Singh, A. Kumar, Performance evaluation and geo-characterization of municipal solid waste incineration ash material amended with cement and fibre, Int. J. Geosynth. Gr. Eng. 3 (2017) 16, https://doi.org/10.1007/s40891-017-0094-6.
[15] D. Singh, A. Kumar, Factors affecting properties of MSWI bottom ash employing cement and fiber for geotechnical applications, Environ. Dev. Sustain. (2019), https://doi.org/10.1007/s10668-019-00519-w.
[16] P. Kumar, S.P. Singh, Fiber-reinforced fly ash subbases in rural roads, J. Transp. Eng. 134 (2008) 171–180, https://doi.org/10.1061

## Page 12

of piles through CPT data, Geotech. Geol. Eng. 364 (36) (2018) 2057-2076, https://doi.org/10.1007/S10706-018-0445-7.  
[26] E. Sadrossadat, B. Ghorbani, R. Oskooei, M. Kaboutari, Use of adaptive neuro-fuzzy inference system and gene expression programming methods for estimation of the bearing capacity of rock foundations, Eng. Comput. (Swansea Wales). 35 (2018) 2078-2106, https://doi.org/10.1108/EC-07-2017-0258/FULL/XML.  
[27] B. Ghorbani, A. Arulrajah, G. Narsilio, S. Horpibulsuk, M.W. Bo, Development of genetic-based models for predicting the resilient modulus of cohesive pavement subgrade soils, Soils Found. 60 (2020) 398-412, https://doi.org/10.1016/J.SANDF.2020.02.010.  
[28] R.K. Umrao, L.K. Sharma, R. Singh, T.N. Singh, Determination of strength and modulus of elasticity of heterogenous sedimentary rocks: an ANFIS predictive technique, Measurement. 126 (2018) 194-201, https://doi.org/10.1016/J.MEASUREMENT.2018.05.064.  
[29] I.O. Alade, A. Bagudu, T.A. Oyehan, M.A.A. Rahman, T.A. Saleh, S.O. Olatunji, Estimating the refractive index of oxygenated and deoxygenated hemoglobin using genetic algorithm – support vector regression model, Comput. Methods Programs Biomed. 163 (2018) 135-142, https://doi.org/10.1016/J.CMPB.2018.05.029.  
[30] A.H. Gandomi, D.A. Roke, Assessment of artificial neural network and genetic programming as predictive tools, Adv. Eng. Softw. 88 (2015) 63-72, https://doi.org/10.1016/J.ADVENGSOFT.2015.05.007.  
[31] M.F. Iqbal, Q.F. Liu, I. Azim, X. Zhu, J. Yang, M.F. Javed, M. Rauf, Prediction of mechanical properties of green concrete incorporating waste foundry sand based on gene expression programming, J. Hazard. Mater. 384 (2020), 121322, https://doi.org/10.1016/J.JHAZMAT.2019.121322.  
[32] A. Ozbek, M. Unsal, A. Dikec, Estimating uniaxial compressive strength of rocks using genetic expression programming, J. Rock Mech. Geotech. Eng. 5 (2013) 325-329, https://doi.org/10.1016/J.JRMGE.2013.05.006.  
[33] S.C. Jong, D.E.L. Ong, E. Oh, State-of-the-art review of geotechnical-driven artificial intelligence techniques in underground soil-structure interaction, Tunn. Undergr. Sp. Technol. 113 (2021), 103946, https://doi.org/10.1016/J.TUST.2021.103946.  
[34] X. Chen, X. Shi, J. Zhou, X. Du, Q. Chen, X. Qiu, Effect of overflow tailings properties on cemented paste backfill, J. Environ. Manage. 235 (2019) 133-144, https://doi.org/10.1016/J.JENVMAN.2019.01.040.  
[35] R.A. Mozumder, A.I. Laskar, Prediction of unconfined compressive strength of geopolymer stabilized clayey soil using Artificial Neural Network, Comput. Geotech. 69 (2015) 291-300, https://doi.org/10.1016/J.COMPGEO.2015.05.021.  
[36] A.B. Salahudeen, J.A. Sadeeq, A. Badamasi, K.C. Onyelowe, Prediction of unconfined compressive strength of treated expansively using back-propagation artificial neural networks, Niger. J. Eng. 27 (2020) 45, https://doi.org/10.1056/nejmj197611042951917.  
[37] B. Ghorbani, A. Arulrajah, G. Narsilio, S. Horpibulsuk, M. Leong, Resilient moduli of demolition wastes in geothermal pavements: Experimental testing and ANFIS modelling, Transp. Geotech. 29 (2021), 100592, https://doi.org/10.1016/J.TRGE0.2021.100592.  
[38] Nicholson, P.G., Nicholson, P.G.: Chapter 5 – Shallow Compaction. (2015).  
[39] F.E. Jalal, Y. Xu, M. Iqbal, M.F. Javed, B. Jamhiri, Predictive modeling of swell-strength of expansive soils using artificial intelligence approaches: ANN, ANFIS and GEP. J. Environ. Manage. 289 (2021), 112420, https://doi.org/10.1016/J.JENVMAN.2021.112420.  
[40] Z.K. Huang, D.M. Zhang, X.C. Xie, A practical ANN model for predicting the excavation-induced tunnel horizontal displacement in soft soils, Undergr. Sp. 7 (2022) 278-293, https://doi.org/10.1016/J.UNDSP.2021.07.009.  
[41] K. Venkatesh, Y.K. Bind, ANN and neuro-fuzzy modeling for shear strength characterization of soils, Proc. Natl. Acad. Sci. India Sect. A - Phys. Sci. 92 (2022) 243-249, https://doi.org/10.1007/S40010-020-00709-6/TABLES/4.  
[42] D. Singh, A. Kumar, Geo-environmental application of municipal solid waste incinerator ash stabilized with cement, J. Rock Mech. Geotech. Eng. 9 (2017) 370-375, https://doi.org/10.1016/J.JRMGE.2016.11.008.  
[43] J.A. Smith, A.F. Karr, Flood frequency analysis using the cox regression model, Water Resour. Res. 22 (1986) 890-896, https://doi.org/10.1029/WR0221006P00890.  
[44] M.F. Javed, M.N. Amin, M.I. Shah, K. Khan, B. Iftikhar, F. Farooq, F. Aslam, R. Alyousef, H. Alabduljabbar, Applications of gene expression programming and regression techniques for estimating compressive strength of bagasse ash based concrete, Cryst. 10 (2020) 737, https://doi.org/10.3390/CRYST10090737.  
[45] S. Kumar, D. Singh, Municipal solid waste incineration bottom ash: a competent raw material with new possibilities, Innov. Infrastruct. Solut. 6 (2021), https://doi.org/10.1007/S41062-021-00567-0.  
[46] P.C. Hewlett, Lea's chemistry of cement and concrete, Lea's Chem. Cem. Concr. (2003) 1-1057, https://doi.org/10.1016/B978-0-7506-6256-7.X5007-3.  
[47] S.C. Jong, D.E.L. Ong, E. Oh, A novel Bayesian inference method for predicting optimum strength gain in sustainable geomaterials for greener construction, Constr. Build. Mater. 344 (2022), 128255, https://doi.org/10.1016/J.CONBUILDMAT.2022.128255.

