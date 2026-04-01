## Page 1

Artificial intelligence prediction and thermodynamic analysis on particle agglomeration/defluidization during waste incineration: Effect of sand bed composition and agglomeration indices

Fangfang Wu\textsuperscript{a}, Yeju Han\textsuperscript{b}, Kunsen Lin\textsuperscript{c}, Chiou-Liang Lin\textsuperscript{d}, Jia-Hong Kuo\textsuperscript{e,}\textsuperscript{*}

\textsuperscript{a} College of Ecology and Resource Engineering, Wuyi University, Wuyishan 354300, China
\textsuperscript{b} Guangdong Avl Low Carbon Technology Co., Ltd, Guangzhou 510000, China
\textsuperscript{c} School of Environmental Science and Engineering, Tongji University, Shanghai 200000, China
\textsuperscript{d} Department of Civil and Environmental Engineering, National University of Kaohsiung, 81148, Taiwan
\textsuperscript{e} Department of Safety, Health and Environmental Engineering, National United University, Miaoli 36063, Taiwan

HIGHLIGHTS

• Sand bed compositions have effect on the agglomeration behavior.
• Agglomeration indices qualitatively evaluate the defluidization time (DFT).
• Machine learning were used to quantitatively predict the DFT.
• Support Vector Regression model was the best model for predicting the DFT.

G R A P H I C A L A B S T R A C T

A R T I C L E I N F O

Keywords:
Defluidization
Agglomeration
Sand composition
Agglomeration index
Machine learning

A B S T R A C T

In the incineration process, agglomeration is caused by the combustion of wastes containing adhesion materials such as alkalis and earth alkalis. Alkali oxides not only have a low melting point but also can react with Si to form low-melting-point eutectics. Most of the researches focused on the inlet materials, however, the properties of sand bed materials are also playing an important role on defluidization process. A comprehensive analysis of sand compositions on the prediction of defluidization tendency is carried out. Variation of sand properties before and after fluidized bed operation is estimated by XRF characterization, and the effect of particle size distribution is also in consideration. Experimental results indicated that defluidization time decreases with the increasing particle size of all sand sources. Higher temperature promotes agglomeration/defluidization. According to the agglomeration indices calculation, indicator Al + Ca + Mg/(Na + K + Fe) can be used to estimate the defluidization tendency before fluidized bed operation for particle sizes below 770 μm. In contrast, for a particle size of 920 μm, Al + Ca + Mg + Fe/(Na + K) can be utilized to qualitatively characterize the defluidization time. On the other hand, the Support Vector Regression (SVR) model was the best model for predicting the defluidization time (R² of 93.40% and MSE of 3470). Causal analysis shows particle size, K₂O, and Na₂O were the top

\textsuperscript{*} Corresponding author.
E-mail address: jhkuo@nwu.edu.tw (J.-H. Kuo).

https://doi.org/10.1016/j.powtec.2023.118926
Received 14 July 2023; Received in revised form 8 August 2023; Accepted 17 August 2023
Available online 19 August 2023
0032-5910/© 2023 Elsevier B.V. All rights reserved.

## Page 2

three most important factors that affect the particle agglomeration. The results are helpful to the evaluation of the agglomeration tendency of sand bed materials before using fluidized bed waste incineration agglomeration in terms of qualitative analysis and quantitative analysis.

1. Introduction

The energy resource conversion applications of fluidized beds, including combustion, gasification, and catalytic reactions, have been extensively studied [1,2]. Fluidized bed technology offers several significant advantages in energy resource conversion [3]. Firstly, the high heat and mass transfer capabilities of fluidized beds result in enhanced conversion efficiency, leading to improved energy utilization [4]. Secondly, fluidized beds exhibit excellent mixing characteristics, ensuring uniform distribution and contact between particles, thereby enhancing reaction uniformity, reducing temperature and composition gradients, and promoting reaction stability and control [5,6]. Additionally, fluidized beds demonstrate good scalability and flexibility, accommodating different scales and types of energy resource conversion processes [7]. However, fluidized bed technology also faces certain drawbacks and challenges, with agglomeration being a critical issue [8].

Agglomeration refers to the aggregation or stacking of particles, leading to the formation of larger clusters or beds within the fluidized bed, which hampers fluidization and reaction processes [9,10]. The primary mechanisms of agglomeration included interparticle forces like van der Waals forces and electrostatic forces [11], surface phenomena that the physical and properties of particle surface [12], and wetting behavior like the presence of liquids [13]. The sources of particle agglomeration can be attributed to several factors like particle properties [14] and operating conditions [15]. To be exactly, the physical and chemical properties of particles play a crucial role in agglomeration. Researchers pointed out that wastes containing adhesion materials such as alkalis and earth alkalis would promote or inhibit the phenomenon of agglomeration/defluidization [16,17]. In addition, \(\text{Na}_2\text{O}\) or \(\text{K}_2\text{O}\) can also react with Si to form low-melting-point eutectics, which would accelerate the formation of particle agglomeration in the combustion or incineration process [18]. In terms of operating conditions, particle size [19,20], operating temperature [8,21], reactor scale [22] and gas velocity [23] would have directly influence on the agglomeration performance. Agglomeration not only destabilizes fluidized beds and decreases reaction efficiency but can also give rise to operational issues and equipment damage [24,25]. Therefore, controlling, preventing and predicting agglomeration is a key challenge that needs to be addressed in fluidized bed technology for energy resource conversion.

One approach involves the introduction of anti-agglomeration additives like \(\text{Al}_2\text{O}_3\) can mitigate agglomeration tendencies [23]. Additionally, adjusting operating conditions, such as gas velocity, temperature, and particle size can help control agglomeration. As for the prediction of agglomeration, significant efforts have been devoted to researching this phenomenon by scholars both domestically and internationally [26]. With in-situ method, it are typically focused on temperature or pressure analysis. For example, Chirone et al. developed diagnostic tool based on the measurement of the dynamic pressure signal inside the bed to predict the bed defluidization onset [22].

Other method is using mathematical correlations or lab-scale testing before using in the incinerator to predict the agglomeration propensity. Numerous empirical agglomeration indices have been proposed over the years by researchers. The value of the Alkali index (AI), \((\text{K}_2\text{O} + \text{Na}_2\text{O})\), is ranged between 0.17 and 0.34, which indicated the likelihood of agglomeration [27]. Bed agglomeration index (BAI), the ratio of \(\text{Fe}_2\text{O}_3\), \(\text{K}_2\text{O}\) and \(\text{Na}_2\text{O}\), were also proposed and when its value below 0.15, indicating the great the possible of agglomeration [28].

In previous studies, predictions of agglomeration have primarily focused on analyzing the composition of the agglomerates, often assessing the correlation with feed composition [29]. However, the sand used in the process also contains components that contribute to agglomeration, such as \(\text{Na}_2\text{O}\) and \(\text{K}_2\text{O}\), as well as components that inhibit agglomeration, such as \(\text{Al}_2\text{O}_3\) [8]. Therefore, when making predictions, it is essential to consider the influence of both the feed material and the sand. Currently, there is limited literature discussing the impact of sand on agglomeration. Furthermore, it is crucial to establish evaluation criteria for agglomeration prediction, which could solve alkali-induced slagging fundamentally. On the other hand, accurately predicting the occurrence of defluidization in incinerator is of importance, which could provide useful guidelines for the selection of co-firing fuel and additives during the fluidized bed. In recent years, machine learning has demonstrated great effectiveness in uncovering underlying patterns within data, attracting widespread attention across various fields [2,30,31]. However, few study reported that using machine learning to quantitatively estimate the defluidization time.

Therefore, this study aims to conduct a comprehensive analysis of sand composition's profound implications on the prediction of defluidization tendencies. The investigation delves into the intricate variations of sand properties, both before and after fluidized bed operation, leveraging the precision of X-ray Fluorescence Spectroscopy (XRF) characterization. Moreover, the pivotal influence of particle size distribution is thoughtfully taken into consideration, recognizing its role in the overall dynamics. To enhance the understanding of the agglomeration phenomenon that occurs within the incinerator, innovative agglomeration indicators are introduced. These indicators provide a qualitative framework for evaluating the extent and impact of agglomeration events. Moving beyond qualitative insights, this work harnesses the power of machine learning methodologies to provide a quantitative assessment of the relationship between input features and defluidization time. Employing Decision Tree (DT), Support Vector Regression (SVR), Random Forest (RF), and K-Nearest Neighbors (KNN) models, the study comprehensively explores the multifaceted connections that influence the defluidization process. Furthermore, the integration of Gaussian Process Minimization (GPM) function and Shapley Additive Explanations (SHAP) not only bolsters the efficiency of model training but also enhances the interpretability of the intricate relationships between variables. This holistic approach not only contributes to predicting defluidization tendencies with greater accuracy but also sheds light on the underlying mechanisms, opening avenues for more informed operational strategies in industrial settings.

2. Experiment and methods

2.1. Apparatus

The experimental setup in this study is illustrated in Fig. S1, which depicts a bubbling fluidized bed incinerator system. The reactor consists of two chambers: a preheated chamber measuring 50 cm in length and a main chamber measuring 105 cm in height with an inner diameter of 10 cm. Constructed from 3 mm thick stainless steel (AISI 310), the reactor is thermally insulated with ceramic fibers. To facilitate gas distribution, a stainless-steel porous plate with a 15% open area is employed. Temperature measurements are taken using three thermocouples placed in the preheated chamber, the sand bed, and the freeboard chamber.

2.2. Materials

2.2.1. Artificial feed waste

The artificial solid waste utilized in the study comprises of sawdust weighing 3.00 g and a polyethylene bag weighing 0.3 g, resulting in a

## Page 3

total mass of 3.30 g. In order to facilitate agglomeration, a nitrates-based agglomeration promoter (NaNO₃) is introduced at a concentration of 1.2 wt%. Prior to the commencement of the experiment, the artificial waste is stored for a duration of one day to allow for complete absorption of the metal solution by the sawdust.

2.2.2. Preparation of sand
Silica sand was obtained from 5 provinces, Shanxi (SX), Guangxi (GX), Guangdong (GD), Shandong (SD), Hubei (HB), in China. Silica sand is used as the bed material in the experiment and the particle size was in the range from 0.5 to 0.59 mm, 0.59–0.7 mm, 0.7–0.84 mm, and 0.84–1 mm by the standard Tyler sieve. The sand samples were subjected to analysis using XRF to determine the concentrations of multiple elements present.

2.3. Experimental procedure
When the sand bed temperature reached 800 °C and has been stabilized, the artificial waste was fed into the chamber at a rate of one bag per 20 s. The air was input at 32 NL/min. There are two pressure detectors were used to detect the difference between the pressure of the sand bed and the freeboard chamber. These probes were connected to different pressure transmitters (Huba control 692) with a range of measurements from 0 to 9800 Pa. The pressure signals were digitized and recorded by a data acquisition system. Atakul et al. indicated that the pressure would significantly drop when the agglomeration condition occurred [32]. Therefore, this phenomenon can be used to measure the agglomeration during fluidization.

The waste feeding was stopped when the system reached defluidization. Then the pressure profiles were monitored to determine the onset of defluidization. When the experiment was finished and the temperature decreased, bed material in the combustion chamber was collected and analyzed the mass balance. The bed materials were separated via the standard Tyler sieve into seven parts of particle size distribution (<0.5 mm, 0.5–0.59 mm, 0.59–0.7 mm, 0.7–0.84 mm, 0.84–1 mm, 1–1.41 mm and > 1.41 mm) after the fluidized bed thermal treatment. Each experiment was repeated more than three times.

2.4. Agglomeration indicators
Agglomeration indicators were proposed to solve alkali-induced slagging fundamentally and provide useful guidelines for the selection of co-firing fuel and additives during the fluidized bed. \(\text{R}_\text{s}\) [29] and BAI [33] were widely used to evaluate the tendency of agglomeration, while these indexes without considering the effect of the composition of sand bed. Thus, new indexes, \(\text{AIC}_\text{L} \sim \text{AIC}_\text{G}\), were proposed, and these indicators can be calculated as following:

\[\text{R}_\text{s} = \frac{\%(\text{Fe}_2\text{O}_3 + \text{CaO} + \text{MgO} + \text{K}_2\text{O} + \text{Na}_2\text{O})}{\%(\text{SiO}_2 + \text{TiO}_2 + \text{Al}_2\text{O}_3)} \tag{2-1}\]

\[\text{BAI} = \frac{\%(\text{Fe}_2\text{O}_3)}{\%(\text{K}_2\text{O} + \text{Na}_2\text{O})} \tag{2-2}\]

\[\text{AIC}_\text{L} = \frac{\%(\text{Al}_2\text{O}_3 + \text{CaO} + \text{MgO})}{\%(\text{Na}_2\text{O} + \text{K}_2\text{O} + \text{Fe}_2\text{O}_3)} \tag{2-3}\]

\[\text{AIC}_\text{G} = \frac{\%(\text{Al}_2\text{O}_3 + \text{CaO} + \text{MgO})}{\%(\text{Na}_2\text{O} + \text{K}_2\text{O})} \tag{2-4}\]

\[\text{AIC}_\text{L} = \frac{\%(\text{Al}_2\text{O}_3 + \text{CaO} + \text{MgO})}{\%(\text{Na}_2\text{O} + \text{K}_2\text{O} + \text{Fe}_2\text{O}_3)} \tag{2-5}\]

\[\text{AIC}_\text{G} = \frac{\%(\text{Al}_2\text{O}_3 + \text{CaO} + \text{MgO})}{\%(\text{Na}_2\text{O} + \text{K}_2\text{O} + \text{Fe}_2\text{O}_3 + \text{CaO} + \text{MgO})} \tag{2-6}\]

2.5. Thermodynamics equilibrium calculation
In order to understand the relationship between sand bed composition and particle agglomeration during waste fluidized bed combustion, thermodynamic calculations were conducted using HSC 9.0 Chemistry® software. The calculations were based on the minimization of the free Gibbs energy. The software could determine chemical equilibriums between pure substances and ideal solutions. The elements selected for this study were those involved in waste fluidized bed combustion. The calculations focused on the temperature range of 500–1000 °C, which includes the incineration temperature of simulated waste at approximately 800 °C. The elements analyzed included Si, O, Al, Ca, Mg, Fe, K, Na, and Ti. These elements represent the contents of the corresponding elements in the sand bed composition analyzed by XRF and the addition of Na in simulated waste during fluidized bed combustion.

2.6. Model fitting
DT, SVR, RF, and KNN were utilized in this study to quantitatively analyze the relationship between input features and defluidization time. The input features consisted of particle size and sand compositions. To evaluate the performance of these models, two metrics were employed: correlation coefficient (R²) and mean square error (MSE) [34,35]. These metrics provide insights into the accuracy and predictive power of the models.

R² measures the strength and direction of the linear relationship between the predicted and actual values. It ranges from 0 to 1, with 1 indicating a perfect correlation. MSE measures the average squared difference between the predicted and actual values. It provides an overall measure of the model's accuracy, with lower values indicating better performance. The R² and MSE value can be calculated using the following formula:

\[\text{R}^2 = 1 - \frac{\sum_{i=1}^{n} (y_i - \hat{y}_i)^2}{\sum_{i=1}^{n} (y_i - \bar{y}_i)^2} \tag{2-9}\]

\[\text{MSE} = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2 \tag{2-10}\]

where \(y_i\), \(\hat{y}_i\), and \(\bar{y}_i\) represent the actual, predicted and average value of defluidization time, respectively.

The GPM function was employed to minimize various models using Gaussian process regression and an acquisition function for iterative optimization [36]. By specifying the objective function, variable bounds, optimization algorithm, and number of iterations, GPM helps identify an approximate global minimum.

For the DT model, the hyperparameters of max depth, min samples split, min samples leaf, and max features were set within the ranges of 2–20, 2–20, 1–20, and 1–15, respectively.

In the SVR model, the following hyperparameters were considered: C (penalty parameter), epsilon-tube, gamma, kernel, degree, coeff0, shrinking, tolerance, and max_iter. The ranges for these hyperparameters were as follows: C ranged from 10⁻³ to 10³, epsilon-tube ranged from 10⁻³ to 10³, gamma ranged from 10⁻⁶ to 10, kernel options were ['linear', 'poly', 'rbf', 'sigmoid'], degree ranged from 1 to 5, coeff₀ ranged from –1–1, shrinking options were [True, False], tolerance ranged from 10⁻⁶ to 10⁻², and max iteration ranged from 10⁻² to 10⁻⁴.

## Page 4

For the RF model, the hyperparameters included n_estimators, max depth, min samples split, min samples leaf, and max features. These hyperparameters were set within the ranges of 10–200, 2–650, 2–10, 1–10, and 0.1–1, respectively.

Lastly, in the KNN model, the hyperparameters consisted of n_neighbors, weights, power parameter (p) for the Minkowski distance metric, leaf size, and algorithm. The ranges for these hyperparameters were set as follows: n_neighbors ranged from 1 to 15, weights options were ['uniform', 'distance'], p could take the values of 1, 2, or 3, leaf size ranged from 10 to 50, and algorithm options were ['ball_tree', 'kd_tree', 'brute']. By exploring different values within these hyperparameter ranges, the GMF function helps optimize and fine-tune the models to achieve better performance and more accurate predictions. In addition, the processor of the data processing platform was an Intel (R) Core (TM) i7-8550U CPU, with a 1.80 GHZ processor and 8.0 GB RAM. Keras library and Python language have been used to develop and compare the DT, SVR, RF, and KNN algorithm.

3. Result and conclusion

3.1. Defluidization time in different regions

Fig. 1 illustrates the defluidization time for different particle sizes (545 μm, 645 μm, 770 μm, and 920 μm) obtained from various regions. It is evident that larger particle sizes correspond to smaller defluidization times. For instance, in the case of GX, the defluidization time was the longest at 2484 s for a particle size of 545 μm, followed by 1751 s for 645 μm particle size, 700 s for 770 μm particle size, and the minimum defluidization time of 552 s for a particle size of 920 μm. This phenomenon can be attributed to the fact that larger particles require more momentum to achieve proper fluidization compared to smaller particles. Under the same operating conditions, larger particles exhibit poorer fluidization quality, leading to longer defluidization times [23].

It is evident from Fig. 1 that the sand from GX exhibits the longest defluidization time compared to other regions. Specifically, when considering particle sizes of 545 μm, 645 μm, 770 μm, and 920 μm, GX showed the maximum defluidization times of 2484 s, 1751 s, 700 s, and 552 s, respectively. On the other hand, the minimum defluidization time was observed in SX, with 576 s at 545 μm particle size, 383 s at 645 μm particle size, and 360 s at 770 μm particle size. However, the minimum defluidization time for the particle size of 920 μm was found in GD, measuring 192 s. To investigate the reason behind this phenomenon, XRF analysis was conducted.

3.2. Chance of particle size after agglomeration

Fig. 2 and Table 1 collectively illustrate the variations in particle size subsequent to the agglomeration process, considering diverse initial particle sizes. It is discernible, as observed in Fig. 2a) through 2d), that a discernible augmentation in particle mass post-agglomeration is apparent. This salient phenomenon can be reasonably ascribed to the intricate interplay between the sodium content present in the waste and the silica sand, alongside potential impurities resident within the sand, during the incineration process. The ensuing chemical reactions lead to the creation of eutectic compounds characterized by notably low melting points. These eutectics, in turn, tend to encapsulate the surfaces of bed particles [12], thereby contributing to the observed mass increment.

Further examination reveals the concurrent occurrence of particle size reduction in select instances. To elaborate, Table 1 offers insights into this matter: for instance, when considering the particle size of 920 μm derived from GX, the compositional breakdown of particle sizes within the respective ranges of 1–1.68 mm, 0.84–1.00 mm, 0.70–0.84 mm, and below 0.70 mm was as follows: 15.51%, 67.16%, 11.94%, and 0.54%. This reduction in particle size within the bed materials is reasonably attributed to the multifaceted processes of abrasion and breakage, which occur as an inherent consequence of fluidized bed operation within the furnace environment [8]. These mechanical actions contribute to the diminution of particle size, imparting an additional layer of complexity to the observed particle size dynamics.

3.3. Agglomerates characteristics

3.3.1. SEM

Fig. 3 illustrates the SEM micrographs capturing the morphological evolution of agglomerates pre and post defluidization within a fluidized bed incinerator. In Fig. 3a), c), e), g), and i), individual particle exteriors exhibit a discernibly coarse and irregular topography, accompanied by

Fig. 1. Defluidization time in different particle size from various regions.

## Page 5

Table 1 Distribution of particles from different regions after agglomeration.

| Regions | <0.5 mm | 0.5–0.59 mm | 0.59–0.70 mm | 0.70–0.84 mm | 0.84–1.0 mm | 1.0–1.68 mm | >1.68 mm |
|---------|---------|--------------|--------------|--------------|--------------|--------------|---------|
| SX      | 0.1%    | 15.25%       | 64.99%       | 11.24%        | 4%           | 1.8%         | 2.14%   |
| SD      | 0.09%   | 21.40%       | 56.21%       | 10.92%        | 4.62%        | 3.13%        | 3.63%   |
| GD      | (545 µm) | 0           | 12.69%       | 65.54%       | 10.21%       | 4.75%        | 3.06%   | 3.6%    |
| HB      | 0.01%   | 4.98%        | 73.29%       | 12.84%        | 4.71%        | 1.78%        | 2.38%   |
| GX      | 0.34%   | 30.94%       | 52.75%       | 7.71%         | 2.92%        | 1.87%        | 3.47%   |
| SX      | 0.66%   | 0.97%        | 52.58%       | 36.55%        | 4.79%        | 2.25%        | 2.20%   |
| SD      | 0.36%   | 0.54%        | 34.53%       | 48.39%        | 6.79%        | 4.11%        | 5.28%   |
| GD      | (645 µm) | 0.48%       | 0.89%        | 57.18%       | 36.06%       | 2.97%        | 0.81%   | 1.59%   |
| HB      | 0.36%   | 0.54%        | 37.68%       | 48.37%        | 5.79%        | 3.07%        | 4.17%   |
| GX      | 0.50%   | 0.64%        | 38.50%       | 43.69%        | 5.1%         | 3.53%        | 8.03%   |
| SX      | 0.09%   | 0.67%        | 0.99%        | 71.70%        | 19.34%       | 4.90%        | 2.29%   |
| SD      | 0.09%   | 0.25%        | 1.40%        | 77.81%        | 12.25%       | 3.97%        | 4.21%   |
| GD      | (770 µm) | 0.18%       | 0.37%        | 1.06%        | 47.32%       | 24.15%       | 8.05%   | 18.87%  |
| HB      | 0.02%   | 0.06%        | 0.74%        | 25.72%        | 51.07%       | 14.13%       | 8.25%   |
| GX      | 0.55%   | 1.09%        | 1.32%        | 75.84%        | 13.67%       | 3.81%        | 3.72%   |
| SX      | 0.31%   | 0.22%        | 0.36%        | 2.85%         | 32.44%       | 34.47%       | 29.34%  |
| SD      | 0.55%   | 0.66%        | 5.75%        | 4.04%         | 57.05%       | 13.27%       | 18.68%  |
| GD      | (920 µm) | 0           | 0.06%        | 0.12%        | 0.58%         | 52.17%       | 23.19%  |
| HB      | 0.09%   | 0.02%        | 0.08%        | 0.76%         | 54.12%       | 18.84%       | 26.09%  |
| GX      | 0.04%   | 0.06%        | 0.44%        | 11.94%        | 67.16%       | 15.51%       | 4.85%   |

an apparent dispersion in inter-particle composition. However, subsequent to the agglomeration event, a discernible transformation is observed, wherein the particle exteriors transition to a notably smoother demeanor, concomitant with a cohesive fusion of particles. This amalgamation is facilitated by the emergence of fluidic bridges, as evidenced in Fig. 3b), d), f), h), and j). Previous studies have suggested that species with relatively low melting points, including Na₂O and K₂O, can effectually engender surface coatings on bed particles [6,8].

3.3.2. XRF

Fig. 4 illustrates the composition of sand obtained from different areas before and after agglomeration. The main constituent of the sand is SiO₂, accounting for over 99% of the composition. A notable difference in the composition of sand obtained from various areas before and after agglomeration is the presence of Na₂O, which can be attributed to the introduction of artificial waste into the fluidized bed incinerator. The percentage of high-melting-point compound Al₂O₃ in the sand obtained from SX, SD, GD, HB, and GX is 0.52%, 5.66%, 1.32%, 11.65%, and 2.12%, respectively. In Fig. 4a), the proportion of low-melting-point compound K₂O in the sand obtained from SX, SD, GD, HB, and GX is 0.35%, 3.1%, 1.55%, 4.23%, and 0.6%, respectively. Additionally, the content of CaO, MgO, Na₂O, Fe₂O₃, and TiO₂ in the sand obtained from these five provinces also varies. As a result, establishing a relationship between the content of a single component and defluidization time proves challenging.

3.4. Thermodynamics equilibrium calculation

The Fig. S2 to Fig. S5 and Fig. 5 show the results of heat balance calculations of various bed masses in the high-temperature agglomeration and de-fluidization process, using different characteristic elements (Al, Ca, Mg, Fe, K, and Na) in the sand before the reaction as a basis, adding Na elements to simulate the actual combustion process of the leading causes of agglomeration of the waste, calculating the main species synthesized under the high-temperature changes, and predicting that may be due to the composition of the bed mass (sand) is different. It is assumed that the changes may be due to the different composition of the bed material (sand), affecting the de-fluidization time.

The Fig. 5 a) shows that in the case of different types of sand, when using low-K sand (GX sand), Al forms Al₂O₃ and Al₂SiO₅ as the main species at high temperatures. When the content of K increases, Al will combine with K to form KAlSi₃O₈ and KAlSi₂O₆, and at the same time, when the content of Na is higher, Al also reacts to form NaAlSi₃O₈ and KAlSi₂O₆, which are the main species. It indicates that Al-Si oxides react with group IA elements K and Na to form high melting point materials at high temperatures, thus inhibiting the occurrence of the de-fluidization phenomenon. As for the Ca element in Fig. 5 b), CaSiO₃ or CaO-Al₂O₃-2SiO₂ is the dominant species at high temperatures, and the change of Ca element content in the sand has less effect on the Ca-related species transformations. Previous studies also indicated that elements such as Al, Ca, and Mg and whether they inhibit agglomeration in a fluidized bed. Al is an effective inhibitor. Skrifvars et al. [37] indicated the addition of the clay mineral containing Al decreased the sintering more effectively than the addition of limestone. Steenari and Lindvist [38] studied the use of kaolin (Al₂Si₂O₅(OH)₄) which contained 35.8% of Al₂O₃ as an additive to reduce the defluidization condition. The results showed that adding kaolin not only

## Page 6

Fig. 3. SEM of agglomerates: a) GX before; b) GX after; c) GD before; d) GD after; e) HB before; f) HB after; g) SD before; h) SD after; i) SX before; j) SX after.

## Page 7

The changes in the content of different characteristic elements (Al, Ca, Mg, Fe, K, Na) in the sand will also determine the speed of the subsequent de-fluidization time.

3.5. Model fitting

3.5.1. Calculation of agglomeration indicators

Fig. 6 depicts a heatmap illustrating the Pearson correlation (r) between various agglomeration indicators and defluidization time. When the particle size is 545 μm, the correlation order between agglomeration indicators and defluidization time is as follows: BAI (−0.83%) < AIC_6 (14.79%) < Rb/a (45.16%) < AIC_4 (51.31%) < AIC_5 (66.02%) < AIC_2 (75.43%) < AIC_3 (81.53%) < AIC_1 (89.05%). For particles of 645 μm and 770 μm, various agglomeration indicators exhibit a similar trend: Rb/a, BAI, and AIC_4 show no significant relationship with defluidization time. However, AIC_1 demonstrates a positive correlation with defluidization time, with r values of 82.47% and 89.26% for particles of 645 μm and 770 μm, respectively. Among the indicators, the highest r value with defluidization time for 920 μm particle size is AIC_5 (81.46%), followed by AIC_2 (79.16%), AIC_3 (74.92%), AIC_1 (73.40%), BAI (65.17%), AIC_4 (50.89%), Rb/a (33.93%), and AIC_6 (4.44%).

In conclusion, for particle sizes below 770 μm, AIC_1 can be used to provide a qualitative description of defluidization time. Conversely, for a particle size of 920 μm, AIC_5 can be utilized to qualitatively characterize defluidization time.

3.5.2. Optimization of machine learning models

GMF is a dynamic mutation procedure utilized in the iterative computation process, enabling avoidance of blind testing and significantly improving training efficiency. Fig. 7 demonstrates the optimization of DT, SVR, RF, and KNN using the GMF method. In Fig. 7 a), the optimized parameters for DT include a maximum depth of 8, minimum samples split of 2, minimum samples leaf of 1, and maximum features of 15. Regarding SVR (Fig. 7b), the optimized values for C, epsilon-tube, gamma, kernel, degree, coef0, shrinking, tolerance, and maximum iteration are 8.38, 0.02, 7.26, poly, 5, −0.24, False, 0.01, and 9086, respectively.

Fig. 7c) presents the optimized parameters for RF, which include 10 estimators, a maximum depth of 650, minimum samples split of 2, minimum samples leaf of 1, and maximum feature of 0.1. Additionally, in Fig. 6d), the optimized parameters for KNN consist of 9 neighbors, ‘distance’ weighting, Euclidean distance metric (p = 2), a leaf size of 13, and the ‘brute’ algorithm.

3.5.3. Performance of various models on predicting the defluidization time

Fig. 8a to d present the performance of different models in predicting defluidization time. It is observed that the DT model (Fig. 8a) and RF...

## Page 8

model (Fig. 8c) achieve perfect \( R^2 \) and MSE values of 1 and 0, respectively, on the training dataset. However, on the testing dataset, the RF model demonstrates an \( R^2 \) value of 13.35% and an MSE of 30,035, indicating overfitting and poor performance. In comparison, although the SVR model exhibits a lower \( R^2 \) value than other models, it achieves a lower MSE on the test dataset (Fig. 8b), indicating better performance in predicting defluidization time with limited data. Therefore, SVR is deemed the appropriate model for defluidization time. Notably, the limited availability of a comprehensive dataset is the primary limitation of this study. To address this limitation, future research will focus on gathering a more extensive dataset to enhance the predictive performance and robustness of the model.

Fig. 8e) illustrates the importance of input features based on SHAP analysis using the SVR model. The top 9 significant factors are particle size, \( K_2O \), \( Na_2O \), \( Fe_2O_3 \), \( SO_3 \), \( CaO \), \( MgO \), \( Al_2O_3 \), and \( P_2O_5 \). Particle size emerges as the most crucial factor, as previous studies have indicated its

## Page 9

impact on the fluidization state of the fluidized bed [19]. The second and third most important features, K₂O and Na₂O, are known to form low-melting-point compounds that contribute to particle agglomeration [17]. On the other hand, Fe₂O₃, SO₃, CaO, MgO, and Al₂O₃ act as inhibitors against particle agglomeration during fluidized bed incineration [29]. The effect of P₂O₅ on agglomeration varies depending on the P/Na ratio, making it potentially function as an inhibitor or promoter [8].

4. Conclusions

This study aims to investigate the impact of sand bed composition on the prediction of defluidization tendency during waste incineration processes. The results indicate that larger particle sizes lead to shorter defluidization times. Sand collected from the GX region exhibits the longest defluidization time compared to other regions. The particle mass tends to increase through agglomeration, while some particles undergo size reduction. AlCl₃ can qualitatively describe the defluidization time for particle sizes below 770 μm, whereas AlCl₅ is suitable for characterizing the defluidization time at a particle size of 920 μm. Furthermore, SVR is considered an appropriate model for predicting defluidization time, exhibiting excellent performance on the testing dataset, with an R² value of 93.35% and MSE of 30,035. According to SHAP analysis, the top 9 influential factors affecting defluidization time are particle size, K₂O, Na₂O, Fe₂O₃, SO₃, CaO, MgO, Al₂O₃, and P₂O₅. A limitation of this study lies in the relatively restricted size of the dataset, which, if expanded, has the potential to significantly enhance the model's robustness. Substantially increased experimental data would undoubtedly contribute to elevating the model's performance. Therefore, future investigations will prioritize the augmentation of the dataset by selecting a more comprehensive array of samples.

## Page 10

Fig. 8. Performance of various models: a) DT; b) SVR; c) RF; d) KNN; e) Importance of input features by the SHAP based on the SVR model;

## Page 11

Fangfang Wu: Writing – original draft. Yeju Han: Conceptualization. Kunsen Lin: Methodology. Chiou-Liang Lin: Data collection. Jia-Hong Kuo: Writing – review & editing, Supervision.  

Declaration of Competing InterestThe authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.  

Data availabilityData will be made available on request.  

AcknowledgmentsThe authors thank the National Science and Technology Council of Taiwan for financially supporting this research under Contract 109- 2221- E- 239- 003- MY2; 111- 2628- E- 239- 003- MY3, and the China Scholarship Council (No. 202206260111).  

Appendix A. Supplementary dataSupplementary data to this article can be found online at https://doi.org/10.1016/j.powtec.2023.118926.  

References[1] J. Lee, S. Kim, S. You, Y.- K. Park, Bioenergy generation from thermochemical conversion of lignocellulosic biomass- based integrated renewable energy systems, Renew. Sust. Energ. Rev. 178 (2023), 113240. [2] K. Lin, Y. Zhao, J.- H. Kuo, H. Deng, F. Cui, Z. Zhang, M. Zhang, C. Zhao, X. Gao, T. Zhou, T. Wang, Toward smarter management and recovery of municipal solid waste: a critical review on deep learning approaches, J. Clean. Prod. 346 (2022), 130943. [3] A.K. Vuppaladadiyam, S.S.V. Vuppaladadiyam, A. Sahoo, S. Murugavelh, E. Anthony, T. Bhaskar, Y. Zheng, M. Zhao, H. Duan, Y. Zhao, E. Antunes, A. K. Sarmah, S.Y. Leu, Bio- oil and biochar from the pyrolytic conversion of biomass: a current and future perspective on the trade- off between economic, environmental, and technical indicators, Sci. Total Environ. 857 (2023), 159155. [4] L. von Berg, A. Anca- Couce, C. Hochenauer, R. Scharler, Multi- scale modelling of a fluidized bed biomass gasifier of industrial size (1 MW) using a detailed particle model coupled to CFD: proof of feasibility and advantages over simplified approaches, Energy Convers. Manag. 286 (2023), 117070. [5] G. Chen, L. Shiyuan, W. Linwei, Current investigation status of oxy- fuel circulating fluidized bed combustion, Fuel 342 (2023), 127699. [6] K. Lin, J.- H. Kuo, C.- L. Lin, Z.- S. Liu, J. Liu, Sequential extraction for heavy metal distribution of bottom ash from fluidized bed co- combusted phosphorus- rich sludge under the agglomeration/dedilization process, Water Manag. Res. 39 (2019) 122- 133. [7] Y. Huang, M. Shi, What are the environmental advantages of circulating fluidized bed technology? A case study in China, Energy 220 (2021), 119711. [8] K. Lin, Y. Zhao, J.H. Kuo, C.L. Lin, Agglomeration- influenced transformation of heavy metals in gas- solid phases during simulated sewage sludge co- incineration: effects of phosphorus and operating temperature, Sci. Total Environ. 858 (2023), 159759. [9] B. Elisabet, O. Marcus, N. Anders, Mechanisms of bed agglomeration during fluidized- bed combustion of biomass fuels, Energy Fuel 19 (2005) 825- 832. [10] D. Tang, C. Briens, J. McMillan, Breaking agglomerates with low- velocity gas jets in a fluidized bed, Powder Technol. 428 (2023), 118833. [11] T. Zhang, D. Chen, Y. Zhang, Y. Wang, H. Zhou, Packing characteristics of sub- micron particles under van der Waals force and electrostatic force via discrete element method, Powder Technol. 407 (2022), 117668. [12] J.- H. Kuo, C.- L. Lin, M.- Y. Wey, Effect of particle agglomeration on heavy metals adsorption by Al- and Ca- based sorbents during fluidized bed incineration, Fuel Process. Technol. 92 (2011) 2089- 2098. [13] A.R. Demko, K.J. Hill, E.K. Ismael, A. Kastengren, Observation of aluminum interaction with the binder melt layer using high- speed synchrotron- based phase contrast imaging, Combust. Flame 241 (2022), 112054.  

[14] D. Blasenbauer, F. Huber, J. Muhl, J. Fellner, J. Lederer, Comparing the quantity and quality of glass, metals, and minerals present in waste incineration bottom ashes from a fluidized bed and a grate incinerator, Waste Manag. 161 (2023) 142- 155. [15] M. Benny, P. Suraj, P. Arun, C. Muraleedharan, Agglomeration behavior of lignocellulosic biomasses in fluidized bed gasification: a comprehensive review, J. Therm. Anal. Calorim. 148 (2023) 9289- 9308. [16] H. Zhu, Q. Liao, L. Hu, L. Xie, B. Qu, R. Gao, Effect of removal of alkali and alkaline earth metals in cornstalk on slagging/fouling and co- combustion characteristics of cornstalk/coal blends for biomass applications, Renew. Energy 207 (2023) 275- 285. [17] C.- L. Lin, J.- H. Kuo, M.- Y. Wey, S.- H. Chang, K.- S. Wang, Inhibition and promotion: the effect of earth alkali metals and operating temperature on particle agglomeration/dedilization during incineration in fluidized bed, Powder Technol. 189 (2009) 57- 63. [18] K. Lin, J.- H. Kuo, K. Xiong, C.- L. Lin, J. Liu, Effect of phosphorus concentration on alkali and heavy metals transformation under agglomeration/Dedilization during fluidized bed simulated sludge co- combustion, Waste Biomass Valoriz. 11 (2019) 6903- 6916. [19] C.L. Lin, T.- H. Peng, W.- J. Wang, Effect of particle size distribution on agglomeration dedilization during fluidized bed combustion, Powder Technol. 207 (2011) 290- 295. [20] Z. Gao, X. Han, H. Mao, J. Liu, X. Jiang, Investigation on self- sustained combustion, NOx emissions, and ash characteristics of coal slime in a lab- scale fluidized bed, J. Environ. Chem. Eng. 10 (2022), 108653. [21] Q. Liu, W. Zhong, A. Yu, C.- H. Wang, Co- firing of coal and biomass under pressurized oxy- fuel combustion mode in a 10 kWh fluidized bed: nitrogen and sulfur pollutants, Chem. Eng. J. 450 (2022), 138401. [22] R. Chirone, F. Miccio, F. Scala, Mechanism and prediction of bed agglomeration during fluidized bed combustion of a biomass fuel: effect of the reactor scale, Chem. Eng. J. 123 (2006) 71- 80. [23] J.- H. Kuo, M.- Y. Wey, C.- L. Lin, H.- M. Chiu, The effect of aluminum inhibition on the dedilization behavior and generation of pollutants in fluidized bed incineration, Fuel Process. Technol. 89 (2008) 1227- 1236. [24] R.T. Symonds, R.W. Hughes, M. De Las Obras Loscertales, Oxy- pressurized fluidized bed combustion: configuration and options analysis, Appl. Energy 262 (2020), 114531. [25] D.Y. Lu, Y. Tan, M.A. Duchesne, D. McCalden, Potassium capture by ilmenite ore as the bed material during fluidized bed conversion, Fuel 335 (2023), 127008. [26] J. Manu, T.G. Kailas, V. Madav, Exploring the synergetic effects of rice husk, cashew shell, and cashew husk biomass blends on fluidized bed gasification for enhanced hydrogen production, J. Clean. Prod. 419 (2023), 137991. [27] D. Vamvuka, D. Zografos, G. Alevizos, Control methods for mitigating biomass ash- related problems in fluidized beds, Bioresour. Technol. 99 (2008) 3534- 3544. [28] D. Vamvuka, D. Zografos, Predicting the behaviour of ash from agricultural wastes during combustion, Fuel 83 (2004) 2051- 2057. [29] Y. N

