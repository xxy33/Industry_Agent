## Page 1

CO emission predictions in municipal solid waste incineration based on reduced depth features and long short-term memory optimization

Runyu Zhang<sup>1,2</sup> • Jian Tang<sup>1,2</sup> • Heng Xia<sup>1,2</sup> • Xiaotong Pan<sup>1,2</sup> • Wen Yu<sup>3</sup> • Junfei Qiao<sup>1,2</sup>

Received: 14 April 2023 / Accepted: 26 November 2023 / Published online: 8 January 2024
© The Author(s), under exclusive licence to Springer-Verlag London Ltd., part of Springer Nature 2024

Abstract
Carbon monoxide (CO) is a toxic gas emitted during municipal solid waste incineration (MSWI). Its emission prediction is conducive to pollutant reduction and optimized control of MSWI. The variables of MSWI exhibit redundant and interdependent correlations with CO emissions. Furthermore, the mapping relationship is difficult to characterize. Therefore, the work proposed a CO emission prediction method based on reduced depth features and long short-term memory (LSTM) optimization. The particle design for reduced depth feature and LSTM optimization was initially developed—incorporating an adaptive threshold range for feature selection based on the inherent characteristics of modeling data. Secondly, the nonlinear depth features were extracted using ultra-one-dimensional convolution and subsequently fed into an LSTM model for prediction construction. The hyperparameters of the convolutional layer and LSTM were updated based on the loss function. The generalization performance of the model was used as the fitness function of the optimization. Finally, the particle swarm optimization (PSO) was used to adaptively reduce depth features and model’s hyperparameters. The rationality and effectiveness of the proposed method were validated using the benchmark dataset and CO dataset of MSWI. \(R^2\) of the testing datasets for RB and CO were 0.9097 ± 3.64E-04 and 0.7636 ± 3.19E-03, respectively, by repeating 30 times.

Keywords Municipal solid waste incineration (MSWI) • Emission concentration of carbon monoxide • Reduced depth features • Long short-term memory (LSTM) • Particle swarm optimization (PSO)

1 Introduction
Municipal solid waste (MSW) with an 8% annual growth rate [1] has resulted in increasing cities in China facing the risk of environmental degradation [2, 3]. Reasonably and healthily promoting the “harmless, reduction, and resource utilization” treatment of MSW has become a practical demand [4]. MSW incineration (MSWI) is an important way to implement the aforementioned objective [5, 6]. As one of the toxic gases produced by MSWI, carbon monoxide (CO) must be strictly controlled [7]. Additionally, CO is directly related to dioxin (DXN) that incurs the NIMBY effect of incineration plant construction [8]. At present, real-time, accurate, and low-cost measurement of DXN emission is an urgent problem to be solved for the industry [9]. In contrast, CO can be detected in real time using the continuous emission monitoring system (CEMS). The standard of a half-hour average is generally adopted due to the obvious spike phenomenon in CO emission concentration [10]. Real-time detection of product quality, energy consumption, pollution emission, and other parameters can realize intelligent optimization control and green production of complex industrial processes [11–13]. The CO emission prediction indirectly contributes to the DXN emission prediction, yet it is associated with drawbacks, e.g., long-term implications and high costs for MSWI.

MSWI includes six sub-stages: solid waste storage and transportation, solid waste combustion, heat recovery

## Page 2

boiler, steam electric power, flue gas cleaning, and flue gas emission. CO has a certain correlation with the whole process. What’s more, MSWI input variables are temperature, pressure, flow rate, speed, material consumption, pollutant discharge, etc. Consequently, the high-dimensional characteristic of modeling data becomes a primary problem in CO prediction modeling. Lots of computation is required for processing high-dimensional features [14]. Feature selection can reduce dimensionality, remove irrelevant data, and improve learning accuracy [15]. Only experts with abundant experience can select more relevant input features based on their prior knowledge of complex industrial processes. However, subjectivity and arbitrariness also exist.

Researchers focused on how to obtain effective input features considering correlation for inaccessible prior knowledge extraction [16]. Coelho et al. [17] proposed a method of feature selection based on the univariate Pearson correlation coefficient. However, it is difficult to describe the complex nonlinear mapping relationship between independent variables and dependent variables [18]. Vergara et al. [19] presented that mutual information (MI) has excellent representation for linear and nonlinear correlations. Furthermore, Jain et al. [20] reported a method based on the optimal MI feature selection of individuals. The mapping relationship between independent variables and dependent variables is difficult to characterize with a single linear or nonlinear method [21], which is an open issue for modeling data of complex industrial processes. Fleuret [22] proposed conditional MI feature selection to ensure the information independence of selected features. Xie et al. [23] used MI to determine the nonlinear relationship between variables in industrial evaporation for obtaining a variable weight matrix. High-quality process-production information is obtained. However, the selection threshold of features based on data characteristics is still unclear. Moreover, deep correlations among features are not considered at all.

Studies have shown that convolutional neural networks (CNN) have a good capability of learning and representing deep features [24]. Traditional CNN is mainly used to process image data. Kiranyaz et al. [25] proposed the one-dimensional CNN (1DCNN) used to extract features of process data. Shallow features have rich information, but they are not sufficiently discriminated [26, 27]. The semantics of deep features are more robust [28]. Vinayakumar et al. [29] proposed that deep networks have better effectiveness in the characterization and classification of encrypted traffic. There exists 1DCNN studies oriented to processing data. Zhang et al. [30] used 1DCNN to extract the deep features of original signals by stacking convolution kernels. Abdeljaber et al. [31] integrated the feature extraction and classification of a traditional damage monitoring system into a single learner to maximize detection performance while optimizing features. Yang et al. [32] used 1DCNN for feature extraction in the detection model of oil and gas pipeline leakage. Cao et al. [33] applied the multi-scale kernels 1DCNN (MSK-1DCNN) based on multi-scale kernels to bearing fault diagnosis, indicating it has a better diagnostic effect than the single-layer single-convolutional kernel network under a low signal-to-noise ratio. 1DCNN has great potential in extracting deep features for the complex and intercoupled relationship between process variables of complex industrial processes. However, determining the optimal number of convolutional kernels and layers remains an unresolved issue.

It is pivotal to use appropriate algorithms to build a prediction model of CO emission for MSWI characteristics. Mitbaa et al. [34] proposed an indoor-temperature prediction system of heating, ventilation, air-conditioning, and cooling (HVAC) in intelligent buildings based on long short-term memory (LSTM) [35]. Nonlinearity in the system can be handled. Zhang et al. [36] developed an LSTM-based groundwater-level deep prediction model, which is superior to the traditional feedforward neural networks (FFNN). Kong et al. [37] described LSTM-based short-term residential load prediction on multivariate input features. It is better than a back-propagation neural network (BPNN), \(k\)-nearest neighbor (KNN), and random weighting neural network (RWNN). Chondrodima et al. [38] used LSTM to predict vessel positions. Pisa et al. [39] verified that LSTM can be used to model complex and nonlinear processes. Furthermore, Zha et al. [40] proposed a gas-field yield prediction model based on CNN-LSTM. It is superior to random forest (RF), support vector machines (SVM), CNN, and LSTM. LSTM has marvelous characteristics in modeling nonlinear data. Methods for modeling small sample data [41–43] include SVM, partial least squares (PLS), RF, gradient boosting decision tree (GBTD), etc., for predicting DXN emission concentration [44]. The dataset for the CO emission prediction model is abundant, exhibiting strong coupling and nonlinearity. Hence, employing LSTM is deemed appropriate.

One of the improvement directions of LSTM is to optimize its hyperparameters as a mapping model for nonlinear data. Qiao et al. [45] used particle swarm optimization (PSO) to optimize the parameters in the improved LSTM. Ruma et al. [46] used PSO to adjust the LSTM parameters. The ability to learn the features of data sequences is improved. Yang et al. [47] verified that the runoff prediction performance of PSO-LSTM is better than RF and LSTM. Zhou et al. [48] used PSO to optimize LSTM parameters. Predicted ship-traffic flow shows that it is better than support vector regression (SVR) and LSTM. PSO can maintain population diversity and prevent

## Page 3

premature convergence by updating particles based on the historical best information for all other particles [49, 50]

The optimization of LSTM parameters should not converge to local optimal in advance considering the CO emission modeling of MSWI. Meanwhile, a good convergence speed is needed during feature selection and depth mapping. In summary, PSO can solve these problems. CO emission prediction modeling involves process variables and complex relationships. The work proposed an LSTM modeling strategy based on reduced depth features and hyperparameter optimization. It aimed at the difficulties in modeling feature selection, deep feature extraction, deep model construction, hyperparameter optimization, etc.

The main novelties are as follows: (1) A new architecture that combined feature selection, deep features, LSTM, swarm particle optimization, and hyperparameter optimization was proposed. (2) An adaptive feature reduction method was obtained in terms of selecting the suitable input variables and feature mapping layer for different data. It could determine the feature selection range properly. (3) The outputs of the combined feature selection and feature extraction methods were utilized as inputs for LSTM. The optimal combination of input features and learning parameters was obtained using PSO.

2 MSWI for CO emission

Figure 1 shows the MSWI process.

MSWI includes six stages: solid waste storage and transportation, solid waste combustion, heat recovery boiler, steam electric power, flue gas cleaning, and flue gas emission. Details are as follows:

(1) Solid waste storage and transportation: MSW is transported by sanitation vehicles to MSWI power plants. Then, it is weighed and dumped from the discharge platform into the MSW deposit pool. Finally, MSW is mixed by the MSW bucket and grabbed to the fermentation area. The calorific value of MSWI will be lower after a fermentation of 3–7 days.

(2) Solid waste combustion: The MSW bucket puts fermented MSWs into the hopper. MSWs are conveyed into the incinerator through a feeder system, which comprises four stages: drying, burning 1 and 2, and burnout. Finally, ashes are sent into the slag dump after water cooling.

(3) Heat recovery boiler: The high-temperature flue gas is generated by the furnace. Then, it passes through the superheater, evaporator, and economizer equipment in turn. High-temperature steam is produced after heat exchange with the liquid water of the boiler drum.

(4) Steam electric power: The high-temperature steam pushes the turbinator to convert mechanical energy into electrical energy.

(5) Flue gas cleaning: It is mainly composed of denitrification (NO\(_x\)), desulfurization (e.g., HCl, HF, and SO\(_2\)), heavy metal removal (e.g., Pb, Hg, and Cd), adsorption DXN, dust removal (particulate), etc.

![Fig. 1 MSWI process](image)

## Page 4

(6) Flue gas emission: Incinerated flue gas 2 is sucked by the induced draft fan and discharged into the atmosphere through the chimney [44].

MSWs are converted into gases, tar, and cokes during incineration. The coke oxidation reaction produces CO, CO₂, etc. The substances volatilized by MSWs during the secondary reaction stay in the grate area for a long time. Produced tar is cracked to produce CO, CO₂, and coal cokes again [51].

The main products of the coke oxidation reaction are CO and CO₂

\[
C + xO_2 \rightarrow 2(1 - x)CO + (2x - 1)CO_2. \tag{1}
\]

where \( x \) ranges from 0.5 to 1.

The relative rate of gasification to produce CO and CO₂ is often determined by Arthur’s law when MSW fuel burns normally without inhibition (Eq. (2)) [52].

\[
\frac{CO}{CO_2} = 10^{3.4} \exp \left( -\frac{12400}{RT} \right) \\
= 2512 \exp \left( -\frac{6420}{T} \right).
\]

where temperature \( T \) ranges from 730 to 1170 K; \( R \) is the ideal gas constant; and activation energy is 12,400 cal/mole.

The coke gasification reaction is

\[
C + CO_2 \rightarrow 2CO \tag{3}
\]

\[
C + H_2O(g) \rightarrow H_2 + CO. \tag{4}
\]

where \( g \) is gasification, and \( H_2O(g) \) is the water vapor.

CO in flue gas 3 is directly related to the emission concentration of DXN [8]. Hasberg et al. [53] gave the mapping between DXN and CO

\[
\rho_{\text{DXN}} = \left( \frac{\rho_{\text{CO}}}{k_{\text{CO}}} \right)^2 \tag{5}
\]

where \( \rho_{\text{DXN}} \) is DXN concentration; \( \rho_{\text{CO}} \) is CO concentration; \( k_{\text{CO}} \) is a constant.

Increasing CO concentration indicates a high degree of incomplete burning. It may increase DXN emission concentration. The emission concentration of CO should be strictly controlled in industrial sites considering engineering practice. Therefore, CO emission concentration should be predicted through the optimal control to reduce the pollution emissions in MSWI.

The work predicted CO emission concentration in flue gas 3 in this experiment. CO was related to multiple variables at the multiple stages of MSWI. The feature reduction and modeling algorithm selection were unavoidable.

3 Model strategy

A CO emission prediction model was proposed based on reduced depth features and LSTM optimization. Consequently, it is regarded as an optimization problem.

\[
\max_{X \in S} f(X) : f_{\text{1DCNN-LSTM}} (X^{\text{sel}}) = f_{\text{1DCNN-LSTM}} (f_{\text{MI}} (X_{\text{ori}}^{\text{ori}})) \rightarrow F
\]

\[
s.t. \begin{cases}
X^{\text{ori}} \in \mathbb{R}^{N \times M^{\text{ori}}}, X^{\text{sel}} \in \mathbb{R}^{N \times M^{\text{sel}}}, X_{\text{ext}} \in \mathbb{R}^{N \times M^{\text{ext}}} \\
X^{\text{ori}} > X^{\text{sel}} > X_{\text{ext}} \\
1 \leq n \leq N, 1 \leq m \leq M \\
M^{\text{sel}} \geq \theta_{\text{numFilters}} \geq \theta_{\text{conlayers}}
\end{cases}
\tag{6}
\]

where \( f(X) \) is the performance index in the model as the fitness function of the optimization solution; \( f_{\text{1DCNN-LSTM}}(\cdot) \) is the model based on 1DCNN and LSTM; \( X^{\text{ori}} \in \mathbb{R}^{N \times M^{\text{ori}}} \) is the original sample input dataset; \( X_{\text{ori}}^{\text{ori}} \) is a normalized dataset \( X^{\text{ori}} \); \( X^{\text{sel}} \) is the feature dataset selected by MI features \( f_{\text{MI}}(\cdot) \); \( F \) is the generalization performance of the testing dataset on \( f_{\text{1DCNN-LSTM}}(\cdot) \); \( X_{\text{ext}}^{\text{ext}} \) is the feature dataset after 1DCNN feature extraction; \( n \) is the number of samples; \( N \) is the number of total samples; \( m \) is the number of convolutional layers; \( M \) is the number of total layers; \( M^{\text{ori}} \) is the dimension of \( X^{\text{ori}} \); \( M^{\text{sel}} \) is the dimension of \( X^{\text{sel}} \); \( M_{\text{ext}}^{\text{ext}} \) is the dimension of \( X_{\text{ext}}^{\text{ext}} \); and \( \theta_{\text{numFilters}} \) and \( \theta_{\text{conlayers}} \) are the number of convolution kernels and the number of convolutional layers, respectively.

The proposed strategy consists of three parts, i.e., a particle design for reduced depth feature and LSTM optimization, a fitness function design for reduced depth feature and LSTM optimization, and an optimization based on PSO (Fig. 2).

In Fig. 2, \( \theta^v \) is the particle decision variable and the particle position in the PSO; \( \theta_{\text{MI}} \) is the feature selection threshold based on MI; \( \theta_{\text{MI}}^{\text{max}} \) and \( \theta_{\text{MI}}^{\text{ave}} \) are the maximum and average values of MI, respectively; \( \phi^v \) is the prediction of the LSTM model input after feature extraction by 1DCNN; \( \theta_{\text{Epochs}}, \theta_{\text{learningrate}}, \) and \( \theta_{\text{dropout}} \) are the number of iterations, learning rate, and the dropout rate of the LSTM model, respectively; \( \hat{y} \) is the predicted value of \( f_{\text{1DCNN-LSTM}}(\cdot) \); \( v^p \) is the particle velocity in the PSO; \( d^p \) is the optimal

## Page 5

individual in particles; A is the archive; and \(N_{\text{iter}}\) is the number of iterations in PSO optimization.

The MI threshold range is selected firstly according to the characteristics of modeling data. Then, the characteristics of MI selection are obtained. The features of 1DCNN are optimally extracted. Finally, the LSTM hyperparameters are optimized to realize model construction. The main functions of different modules are as follows:

(1) Particle design for the reduced depth feature and LSTM optimization.

Particle decision variable \(\theta^p\) guides the selection of hyperparameters according to the characteristics of modeling data. The optimization strategy is realized through particle design. The specific process is used to calculate \(\theta_{\text{MI}}^{\text{max}}\) and \(\theta_{\text{MI}}^{\text{ave}}\) as the upper and lower limits of \(\theta_{\text{MI}}\) based on the constructed model data. The feature number of \(M^{\text{sel}}\) is obtained after obtaining \(f_{\text{MI}}(\cdot)\) based on \(\theta_{\text{MI}}\). \(\theta_{\text{numFilters}}\) and \(M^{\text{sel}}\) satisfy \(M^{\text{sel}} \geq \theta_{\text{numFilters}}\) firstly. Then, they satisfy \(\theta_{\text{numFilters}} \geq \theta_{\text{conlayers}}\). Finally, the ranges of \(\theta_{\text{Epochs}}\), \(\theta_{\text{learningrate}}\), and \(\theta_{\text{dropout}}\) are determined.

(2) Fitness function design for the reduced depth feature and LSTM optimization.

The calculation of fitness is divided into four stages, i.e., feature selection based on MI, feature extraction based on 1DCNN, model construction based on LSTM, and 1DCNN-LSTM network parameter learning. Moreover, the evaluation index is prediction performance \(R^2\) of the model on the testing dataset. Firstly, original dataset \(\{\mathbf{X}^{\text{ori}}, \mathbf{y}\}\) is normalized to obtain standard dataset \(\{\mathbf{X}^{\text{ori}}_{\text{num}}, \mathbf{y}_{\text{num}}\}\). Subsequently, \(f_{\text{MI}}(\cdot)\) is processed. The MI values between a single feature and the normalization of CO concentration (\(\mathbf{y}_{\text{num}}\)) in the process variable are calculated. Then, \(\mathbf{X}^{\text{sel}}\) is obtained from \(\mathbf{X}^{\text{ori}}_{\text{num}}\) with number \(M^{\text{sel}}\) based on \(\theta_{\text{MI}}\). Furthermore, features are extracted based on 1DCNN. \(\mathbf{X}^{\text{exa}}\) is obtained using convolution parameters \(\theta_{\text{numFilters}}\) and \(\theta_{\text{conlayers}}\), and it is used as the input of the LSTM model.

## Page 6

Finally, the predictive model is constructed with parameters \(\theta_{\text{Epochs}}, \theta_{\text{learningrate}}, \text{and} \theta_{\text{dropout}}\). Network parameters are updated according to the loss function during the model construction, and \(R^2\) of the testing dataset is \(f(X)\).

(3) Optimization process based on PSO.

Particles that meet \(M^{\text{sel}} \geq \theta_{\text{numFilters}} \geq \theta_{\text{conlayers}}\) are selected by initializing PSO. Then, \(\theta^p\) and \(f(X)\) are calculated. \(\mathbf{d}^p, \mathbf{A}\), and sample pools are updated continuously with increased \(N_{\text{iter}}\). The globally optimum particle of the decision variable is decoded with maximum iterations. Thus, the optimal hyperparameters are obtained and the final CO emission prediction model is constructed.

4 Approach implementation

4.1 Particle design for reduced depth feature and LSTM optimization

\(\theta^p\) is the decision variable corresponding to the design particle. Variable \(\theta^p = \{\theta_{\text{MI}}, \theta_{\text{numFilters}}, \theta_{\text{conlayers}}, \theta_{\text{Epochs}}, \theta_{\text{learningrate}}, \theta_{\text{dropout}}\}\) corresponds to the hyperparameters of the model. \(\mathbf{I}_{\text{MI}}\) is the MI value between each feature and \(\mathbf{y}_{\text{nom}}\).

\[\theta_{\text{MI}}^{\text{ave}} = \frac{\sum_{i=1}^{M^{\text{ori}}} I(\mathbf{x}_{i}^{\text{nom-ori}}; \mathbf{y}_{\text{nom}})}{M^{\text{ori}}} \tag{7}\]

\[\theta_{\text{MI}}^{\text{max}} = \max \{\mathbf{I}_{\text{MI}}\} \tag{8}\]

where \(\mathbf{x}_{i}^{\text{nom-ori}}\) is the \(i\)th feature in \(\mathbf{x}_{\text{nom}}^{\text{ori}}\).

Threshold range \(\theta_{\text{MI}}^{\text{ave}} \leq \theta_{\text{MI}} < \theta_{\text{MI}}^{\text{max}}\) suitable for modeling data is obtained depending on the data characteristics. \(\theta_{\text{MI}}^{\text{ave}}\) is a closed set; \(\theta_{\text{MI}}^{\text{max}}\) is an open set; \(\theta_{\text{MI}}\) is optimized in a half-open space.

Input features with number \(M^{\text{sel}}\) are obtained based on \(\theta_{\text{MI}}\). Then, subsequent 1DCNN feature extraction hyperparameters should satisfy \(M^{\text{sel}} \geq \theta_{\text{numFilters}} \geq \theta_{\text{conlayers}}\). Furthermore, the upper and lower limits of LSTM hyperparameters \(\theta_{\text{Epochs}}, \theta_{\text{learningrate}}, \text{and} \theta_{\text{dropout}}\) are determined according to the empirical evidence.

The properties are inherent in each particle, e.g., \(\theta^p, \mathbf{v}^p, f(X)\), learning examples \(\mathbf{E}^p\), optimal ranking of individuals \(\text{rank}^p\), and learning probability \(P_c^p\). \(\text{rank}^p\) determines \(P_c^p\) and affects the renewal of \(\mathbf{E}^p\); \(\mathbf{E}^p\) is the search direction and step size of \(\mathbf{v}^p\) and determines the updates of \(\theta^p\). \(f(X)\) is calculated according to \(\theta^p\). Then, optimal individuals in particles and \(\text{rank}^p\) are updated.

4.2 Fitness function design for reduced depth feature and LSTM optimization

\(\mathbf{X}^{\text{ori}}\) is normalized to \(\mathbf{X}_{\text{nom}}^{\text{ori}}\), and \(\mathbf{x}_{i}^{\text{nom-ori}}\) is calculated to eliminate the influence of different dimensions of process variables.

\[\mathbf{x}_{i}^{\text{nom-ori}} = \theta_{\text{low}}^{\text{Normal}} + \frac{\mathbf{x}_{i}^{\text{ori}} - x_{i,\text{min}}}{x_{i,\text{max}} - x_{i,\text{min}}} \left( \theta_{\text{high}}^{\text{Normal}} - \theta_{\text{low}}^{\text{Normal}} \right) \tag{9}\]

where \(\mathbf{x}_{i}^{\text{ori}}\) is the \(i\)th feature of \(\mathbf{X}^{\text{ori}}\); \(x_{i,\text{min}}\) and \(x_{i,\text{max}}\) are the minimum and maximum values of the \(i\)th feature, respectively. Data are normalized to \([0, 1]\), i.e., \(\theta_{\text{low}}^{\text{Normal}} = 0\), and \(\theta_{\text{high}}^{\text{Normal}} = 1\). Thus, \(\mathbf{x}_{\text{nom}}^{\text{ori}} = \{\mathbf{x}_{i}^{\text{nom-ori}}\}_{i=1}^{M^{\text{ori}}}\). \(\mathbf{y}\) is normalized to \(\mathbf{y}_{\text{nom}}\) in the same way.

4.2.1 Feature selection based on MI

MI is calculated between each input feature and \(\mathbf{y}_{\text{nom}}\).

First, empty dataset \(\mathbf{X}^{\text{sel}}\) is set. The MI value between \(\mathbf{x}_{i}^{\text{nom-ori}}\) and \(\mathbf{y}_{\text{nom}}\) is calculated as follows:

\[I(\mathbf{x}_{i}^{\text{nom-ori}}; \mathbf{y}_{\text{nom}}) = \sum_{x_{n,l}^{\text{nom-ori}} \text{or} y_{n}^{\text{nom}}} p\left(x_{n,l}^{\text{nom-ori}}, y_{n}^{\text{nom}}\right) \tag{10}\]

\[\log_2 \frac{p\left(x_{n,l}^{\text{nom-ori}}, y_{n}^{\text{nom}}\right)}{p\left(x_{n,l}^{\text{nom-ori}}\right) p\left(y_{n}^{\text{nom}}\right)} \tag{11}\]

where \(x_{n,l}^{\text{nom-ori}}\) is the \(i\)th feature value of the \(n\)th sample; \(y_{n}^{\text{nom}}\) is the value of the \(n\)th sample; \(p\left(x_{n,l}^{\text{nom-ori}}, y_{n}^{\text{nom}}\right)\) is the joint probability distribution; \(p\left(x_{n,l}^{\text{nom-ori}}\right) p\left(y_{n}^{\text{nom}}\right)\) is edge probability distribution.

\(\mathbf{I}_{\text{MI}} = \{I(\mathbf{x}_{i}^{\text{nom-ori}}; \mathbf{y}_{\text{nom}})\}_{i=1}^{M^{\text{ori}}}\) is obtained accordingly. Then, \(\theta_{\text{MI}}^{\text{max}}\) and \(\theta_{\text{MI}}^{\text{ave}}\) are obtained. Finally, feature vectors with number \(M^{\text{sel}}\) are obtained from \(\mathbf{X}_{\text{nom}}^{\text{ori}}\) based on \(\theta_{\text{MI}}\). The reduced dataset is

\[\mathbf{X}^{\text{sel}} = f_{\text{MI}}(\mathbf{X}_{\text{nom}}^{\text{ori}}) \tag{11}\]

4.2.2 Feature extraction based on 1DCNN

Normally, 1DCNN [25] contains \(m\) convolutional layers \((m = 1, \dots, M)\). \(\mathbf{X}_{i}^{\text{sel}}\) is its input. Thus, \(\mathbf{X}_{i}^{\text{sel}} = \mathbf{X}^{\text{sel}}\). Figure 3 shows the calculations for the 1DCNN model.

## Page 7

The convolution of the first layer is as follows:  

First, the convolution kernel size is \(M^{\text{sel}} \times \theta_{\text{numFilters}}\) . \(s\) is the step size. The sample is convolved with the convolution kernel. The feature number is reduced from \(M^{\text{sel}}\) to \(\theta_{\text{numFilters}}\) after each convolution for the \(n\)th sample.  

\[\mathbf{x}_{n,1}^{\text{exa}} = \tanh \left(\mathbf{X}_{n,1}^{\text{sel}} \cdot \mathbf{W}_{k,1} + \mathbf{b}_{k,1}\right) = \frac{1 - e^{-2(\mathbf{X}_{n,1}^{\text{sel}} \cdot \mathbf{W}_{k,1} + \mathbf{b}_{k,1})}}{1 + e^{-2(\mathbf{X}_{n,1}^{\text{sel}} \cdot \mathbf{W}_{k,1} + \mathbf{b}_{k,1})}} \quad (12)\]  

where \(\mathbf{W}_{k,1}\) and \(\mathbf{b}_{k,1}\) are the convolution kernel and bias of the first layer, respectively; \(\mathbf{X}_{n,1}^{\text{sel}}\) is the \(n\)th sample of \(\mathbf{X}^{\text{sel}}\) . \(\mathbf{x}_{n,1}^{\text{exa}}\) is the output of the \(n\)th sample for the first layer convolution. The output of first layer \(\mathbf{X}_{1}^{\text{exa}}\) is defined by  

\[\mathbf{X}_{1}^{\text{exa}} = \left\{\mathbf{x}_{1,1}^{\text{exa}}, \mathbf{x}_{2,1}^{\text{exa}}, \dots , \mathbf{x}_{n,1}^{\text{exa}}, \dots , \mathbf{x}_{N,1}^{\text{exa}}\right\} \quad (13)\]  

\(\mathbf{X}_{m- 1}^{\text{exa}}\) is the input to the \(m\)th layer convolution.  

\[\begin{aligned} \mathbf{x}_{n,m}^{\text{exa}} & = \tanh \left(\mathbf{X}_{n,m- 1}^{\text{exa}} \cdot \mathbf{W}_{k,m} + \mathbf{b}_{k,m}\right) \\ & = \frac{1 - e^{-2(\mathbf{X}_{n,m- 1}^{\text{exa}} \cdot \mathbf{W}_{k,m} + \mathbf{b}_{k,m})}}{1 + e^{-2(\mathbf{X}_{n,m- 1}^{\text{exa}} \cdot \mathbf{W}_{k,m} + \mathbf{b}_{k,m})}} \end{aligned} \quad (14)\]  

where \(\mathbf{X}_{n,m- 1}^{\text{exa}}\) is the \(n\)th input to \(\mathbf{X}^{\text{exa}}\) when the \(m\)th layer is convolved; \(\mathbf{W}_{k,m}\) and \(\mathbf{b}_{k,m}\) are the convolution kernel and bias of the \(m\)th layer, respectively; \(\mathbf{x}_{n,m}^{\text{exa}}\) is the output of the \(n\)th sample for the \(m\)th layer convolution.  

The output after the \(m\)th layer convolution is denoted by  

\[\mathbf{X}_{m}^{\text{exa}} = \left\{\mathbf{x}_{1,m}^{\text{exa}}, \mathbf{x}_{2,m}^{\text{exa}}, \dots , \mathbf{x}_{n,m}^{\text{exa}}, \dots , \mathbf{x}_{N,m}^{\text{exa}}\right\} \quad (15)\]  

Output \(\mathbf{X}^{\text{exa}}\) of the \(m\)th layer is denoted by  

\[\mathbf{X}^{\text{exa}} = \left\{\mathbf{x}_{1,M}^{\text{exa}}, \mathbf{x}_{2,M}^{\text{exa}}, \dots , \mathbf{x}_{n,M}^{\text{exa}}, \dots , \mathbf{x}_{N,M}^{\text{exa}}\right\} \quad (16)\]  

### 4.2.3 Model construction based on LSTM  

Figure 4 shows the LSTM structure.  

\(\mathbf{X}_{n}^{\text{exa}}\) is the \(n\)th sample input; \(\mathbf{h}_{n- 1}\) and \(\mathbf{C}_{n- 1}\) are the \((n- 1)\)th output of the LSTM hidden layer and status information, respectively. Status information is the input of the next sample; \(\mathbf{h}_n\) and \(\mathbf{C}_n\) are the \(n\)th sample output of LSTM and status information, respectively (see appendix for details).  

The process is looped through for the remaining sample input. Output \(\mathbf{y}'\) is denoted by  

\[\mathbf{y}' = \left\{y_{n}', y_{n+1}', \dots , y_{n+N- 1}'\right\} \quad (17)\]  

### 4.2.4 Network parameter learning  

Loss function \(e'\) is calculated as follows:  

\[e' = \frac{1}{2} \left(y_n - y_n'\right)^2 \quad (18)\]  

where \(e'\) is the feedback error between \(\mathbf{y}'\) and \(\mathbf{y}\) ; \(y_n\) is the \(n\)th sample of \(\mathbf{y}\) ; \(y_n'\) is the predicted value of the \(n\)th sample output based on \(f_{\text{IDCNN-LSTM}}(\cdot)\) .  

The convolutional layer parameters are updated as follows:  

\[\mathbf{W}_{k}^{n+1} = \mathbf{W}_{k}^{n} - \theta_{\text{learningrate}} \frac{\partial e'}{\partial \mathbf{W}_{k}^{n}} \quad (19)\]  

\[\mathbf{b}_{k}^{n+1} = \mathbf{b}_{k}^{n} - \theta_{\text{learningrate}} \frac{\partial e'}{\partial \mathbf{b}_{k}^{n}} \quad (20)\]  

where \(\mathbf{W}_{k}^{n+1}\) is the updated convolution kernel, and \(\mathbf{b}_{k}^{n+1}\) is the updated bias.

## Page 8

Fig. 4 LSTM structure

LSTM parameters are updated then. There are hidden states \(C_n\) and \(h_n\). \(\delta_{C_n} = \frac{\partial C'}{\partial C_n}\) and \(\delta_{h_n} = \frac{\partial C'}{\partial h_n}\) are defined by

\[\begin{cases} 
\delta_{C_n} = \delta_{h_n} \odot o_n \odot (1 - \tanh^2(C_n)) + \delta_{C_{n+1}} \odot f_{n+1} \\
\delta_{h_n} = W_{\text{out}} \delta_{y_n} + U_i \delta_{i_{n+1}} + U_f \delta_{f_{n+1}} + U_o \delta_{o_{n+1}} + U_c \delta_{c_{n+1}}
\end{cases}\]

(21)

The weights and biases of the forget, input, and output gates are calculated.

The weight learning law for output gates is denoted by

\[\Delta W_o = \theta_{\text{learningrate}}(\delta_{h_n} \odot \tanh(C_n) \odot o_n \odot (1 - o_n))X_n^{\text{exa}}\]

(22)

The update weights procedure is denoted by

\[W_o^{n+1} = W_o^n - \Delta W_o\]

(23)

where \(W_o^{n+1}\) is updated output gate weight.

4.2.5 Indicator calculations for testing performance

\(R^2\) of the testing dataset is calculated as the fitness of particles.

\[f(X) : X_{\text{norm}}^{\text{ori}} \xrightarrow{\theta_{\text{ori}}} X^{\text{sel}} \xrightarrow{\theta_{\text{numFilters}}, \theta_{\text{conlayers}}} X^{\text{exa}} \xrightarrow{\theta_{\text{exa}}} f_{\text{1DCNN-LSTM}}(X^{\text{sel}}) \to F\]

(24)

Six selected hyperparameters should be optimized simultaneously considering their intercorrelations.

4.3 Optimization based on PSO

The PSO algorithm is used to optimize the modeling process (Fig. 2). It includes population initialization, updating of particle velocity and position, calculating fitness, and updating for particles’ optimal individual, archives, and sample pools. The global optimum and model hyperparameters are obtained upon reaching the specified number of iterations.

4.3.1 Population initialization

Relevant parameters are set, e.g., particle number \(P_{\text{num}}\), iteration number \(N_{\text{iter}}\), update threshold \(N_{\text{refresh}}\), and the upper and lower limits of the parameter-decision variables. Then, a population of \(P_{\text{num}}\) particles is generated. \(\theta^v\) and \(v^p\)

## Page 9

of the particles are randomly initialized, with \(f(X)\) calculated and \(\mathbf{d}^p\) and \(\mathbf{A}\) of particles initialized. Finally, \(P_c^p\) and \(\mathbf{E}^p\) of particles are calculated.

### 4.3.2 Particle velocity updating

The current optimal position of particle \(X_i\) with \(f(X)\) maximization as the objective function is denoted by

\[
P_{\text{best}}(t+1) = \begin{cases} 
X_i(t+1) & \text{if } f(X_i(t+1)) \geq f(P_{\text{best}}(t)) \\
P_{\text{best}}(t) & \text{if } f(X_i(t+1)) < f(P_{\text{best}}(t))
\end{cases}
\]

(25)

The updated formula for \(\mathbf{v}^p\) is denoted by

\[
v_n^p(t+1) = w_{\text{inertia}}(t) \cdot v_n^p(t) + c \cdot r_n^p \cdot (E_n^p(t) - \theta_n^p(t))
\]

(26)

where \(w_{\text{inertia}}\) is inertia weight affecting the particle search step; \(c\) is the learning factor; \(r_n^p\) obeys the uniform distribution in \([0, 1]\); \(E_n^p\) is the learning example of the \(n\)th dimension of particle \(p\).

### 4.3.3 Position updating

\(\theta^p\) is updated as follows:

\[
\theta_n^p(t+1) = \theta_n^p(t) + v_n^p(t+1)
\]

(27)

### 4.3.4 Fitness calculation

Evaluation index \(R^2\) is calculated as \(f(X)\) (Sect. 4.2).

### 4.3.5 Updating for the optimal individual, archives, and sample pools

Particle velocity updating is not affected by the combination of the optimal individual and global optimum. It learns the optimal individual of all particles.

\[
\mathbf{d}^p(t+1) = \begin{cases} 
\theta^p(t+1), & \theta^p(t+1) < \mathbf{d}^p(t) \\
\mathbf{d}^p(t), & \text{other}
\end{cases}
\]

(28)

where \(\mathbf{d}^p = (d_1^p, d_2^p, \ldots, d_n^p)\) is the optimal individual of particle \(p\).

Particle updating should not exceed the original range. There are six decision variables with site \(\in [1, 6]\).

\[
\text{pop} = \begin{cases} 
\max(\text{pop min}(\text{site}), \text{pop}(\text{site})), & \text{site} \in [1, 6] \\
\min(\text{pop max}(\text{site}), \text{pop}(\text{site})), & \text{site} \in [1, 6]
\end{cases}
\]

(29)

where pop is particle information; \(\text{popmin}(\text{site})\) and \(\text{popmax}(\text{site})\) are the minimum and maximum thresholds for the particle range at the site location, respectively.

The learning sample pools will be updated if the individual particle fails to update after optimal iteration \(N_{\text{refresh}}\). The strategy is described as follows: Firstly, two particles in the population are selected arbitrarily during the updating to set the updated probability of the particle learning sample in each dimension to \(P_c^p\). The optimal individuals of the two particles are compared, and the better one is selected as a new learning example.

\[
E_n^p = \{d_n^p | \max(f(\mathbf{d}^p)), p' = p_{\text{rand1}}, p_{\text{rand2}}\}
\]

(30)

Learning probability \(P_c^p\) of particle \(p\) is denoted by

\[
P_c^p = 0.05 + 0.45 \frac{e^{10(\text{rank}^p - 1)}}{e^{10} - 1}
\]

(31)

The learning probability increases with increasing \(\text{rank}^p\). \(P_c^p\) gradually increases within 5–50%.

### 4.3.6 Calculation of the global optimum

The population enters the iterative optimization stage after initialization. \(v^p\) of the particle is updated according to Eq. (26). \(\theta^p\) is then updated to get the hyperparameters (Eq. (27)). Features are reduced, and \(R^2\) is calculated for modeling. \(\mathbf{d}^p\) is updated based on \(f(X)\) (Eq. (28)). The undominated solution searched by the population is stored in \(\mathbf{A}\). Then, \(\mathbf{A}\) is updated. \(\text{rank}^p\) is calculated, with \(\mathbf{P}_c\) updated (Eq. (31)). Particles that have not been updated after iteration \(N_{\text{refresh}}\) is updated to \(\mathbf{E}^p\). Finally, the particle with the largest \(f(X)\) in \(\mathbf{A}\) is the global optimum. The optimal hyperparameters are obtained by decoding.

### 4.4 Pseudocode of the method

The pseudocode of the proposed modeling algorithm based on the PSO optimization is as follows.

## Page 10

Algorithm 1 Pseudocode of MI-1DCNN-LSTM algorithm based on the PSO optimization

Step 1 Algorithm parameters and population initialization.

Particles satisfying \( M^{\text{sol}} \geq \theta_{\text{numFilters}} \geq \theta_{\text{conlayers}} \) are selected. Otherwise, initialization is continued.

Step 2

Step 3 For \( n = 1 - N_{\text{iter}} \)

Step 4 For \( p = 1 - P_{\text{num}} \)

Step 5 \( \theta^p \) is assigned.

Step 6 For \( n = 1 - N \)

Step 7 \( x_{n,m}^{\text{exa}} \) is calculated (Eqs. (12)-(16)).

Step 8 \( F_n, I_n, \theta_n, \tilde{C}_n, \) and \( C_n \) are calculated (Eqs. (35)-(41)).

Step 9 \( h_n \) and \( \tilde{y}_n' \) are calculated (Eqs. (42)-(43)).

Step 10 \( e' \) is calculated (Eq. (18)). The parameters of steps 7-8 are updated.

Step 11 \( W_k \) and \( b_k \) are updated (Eqs. (19)-(20)).

\( W_o \) is updated (Eqs. (21)-(23)), and \( U_t, U_i, U_c, U_o, W_t, W_i, W_c, W_{\text{out}}, b_t, b_i, b_c, \) and \( b_o \) are updated in the same way.

Step 12

Step 13 End

Step 14 Model \( f_{\text{1DCNN-LSTM}} (\cdot) \) is generated, and \( f(X) \) is calculated.

Step 15 Particle dominance is determined, and \( A \) is obtained.

Step 16 Standard entropy \( QE \) is calculated, and \( P_e \) is updated.

The individual optimum of particle \( p \) has not been updated after iteration \( N_{\text{refresh}} \), and two particles are randomly selected to compare the fitness. The particle with better fitness is the local optimum solution in the current dimension.

Step 17 \( v^p \) and \( \theta^p \) are updated.

Step 18 Particles satisfying \( M^{\text{sol}} \geq \theta_{\text{numFilters}} \geq \theta_{\text{conlayers}} \) are selected; otherwise, continue updating.

Step 19 \( \theta^p \) is assigned, and \( f(X) \) is calculated.

Step 20 \( d^p \) is updated.

## Page 11

Step 22: End  
Step 23: \( A \) is updated.  
Step 24: \( rank^p \) is calculated according to \( d^p \).  
Step 25: Particles in \( A \) are calculated, and the global optimum is obtained.  
Step 26: End  
The decision variable for the global-optimum sample selection is decoded in variable dimension to  
Step 27: obtain optimum hyperparameters.  

5 Experiment and application  
The hardware and software of the experiments are set as: Processor 11th Gen Intel(R) Core(TM) i7-11,700 @ 2.50 GHz, RAM 16 GB; Window11 System 64bit, Matlab2022.  

The modeling method is verified based on the benchmark dataset from the UCI platform [54]. The CO emission prediction model of the MSWI process is constructed.  

5.1 Evaluation indicators  
\( R^2 \), RMSE, and MAE are selected for the performance evaluation [55].  

\[
R^2 = 1 - \frac{\sum_{n_{\text{test}}=1}^{N_{\text{test}}} \left( \hat{y}_n^{\text{test}} - y_n^{\text{test}} \right)^2}{\sum_{n_{\text{test}}=1}^{N_{\text{test}}} \left( \hat{y}_n^{\text{test}} - y_n^{\text{test}} \right)^2}
\]  

\[
\text{RMSE} = \sqrt{\frac{1}{N_{\text{test}}} \sum_{n_{\text{test}}=1}^{N_{\text{test}}} \left( \hat{y}_n^{\text{test}} - y_n^{\text{test}} \right)^2}
\]  

\[
\text{MAE} = \frac{1}{N_{\text{test}}} \sum_{n_{\text{test}}=1}^{N_{\text{test}}} \left| \hat{y}_n^{\text{test}} - y_n^{\text{test}} \right|
\]  

where \( n_{\text{test}} \) is the \( n_{\text{test}} \)th sample; \( N_{\text{test}} \) is the total number of testing dataset samples; \( y_n^{\text{test}} \) and \( \hat{y}_n^{\text{test}} \) are the actual value and the predicted value of the \( n_{\text{test}} \)th sample, respectively; \( \hat{y}_n^{\text{test}} \) is the average value of \( y_n^{\text{test}} \).  

5.2 Benchmark dataset validation  
5.2.1 Data description  
The benchmark dataset is a residential building (RB) dataset. It is a multivariate dataset containing construction costs, sale prices, project variables, and economic variables of single-family residential apartments in Tehran, Iran. Sample number is 372, including 103 input variables and one output variable. Samples are divided into four subgroups with equal intervals. The first and second are the training datasets. The third is the validation dataset, and the fourth is the testing dataset.  

5.2.2 Experimental results  
Table 1 shows the setting of the PSO algorithm and the model hyperparameters for the RB dataset.  

Figure 5 presents variations of the hyperparameters during the PSO iteration.  

The optimal solution comes from the 25th particle. Figure 6 demonstrates the relationship between optimal iteration number and the fitness function value for the RB dataset.  

PSO continuously changes the optimization direction to achieve the optimum value. It tends to level off after the 10th iteration, and the \( R^2 \) is 0.9385.  

The parameters of the MI-1DCNN-LSTM model optimized by PSO are set as follows: \( \theta_{\text{MI}} = 0.5352 \), \( s = 1 \), \( \theta_{\text{numFilters}} = 20 \), and \( \theta_{\text{conlayers}} = 6 \) in 1DCNN; \( \theta_{\text{Epochs}} = 313 \), \( \theta_{\text{learningrate}} = 0.0096 \), and \( \theta_{\text{dropout}} = 0.4 \) in LSTM. BPNN, RF, LSTM, CNN, GRU, and BiLSTM are used for comparison. BPNN has 3,000 iterations, a convergence rate of 0.0001, a learning rate of 0.01, and 207 hidden layer neurons (twice the number of features plus 1). The minimum number of leaf nodes is five for RF, with 40 decision trees. LSTM has 313 iterations, a learning rate of 0.0096, and a dropout rate of 0.4. CNN has the input layer \( (103 \times 1 \times 1) \), the convolutional layer \( (3 \times 1; 1D) \), the pooling layer \( (2 \times 1) \), 384 fully connected layers, 440 iterations, and a learning rate of 0.005. GRU has 128 hidden layer units, 300 training times, a learning rate of 0.005, and a learning decline factor of 0.5. BiLSTM has

## Page 12

Table 1 Setting of the PSO algorithm and the model hyperparameters for the RB dataset

| \(P_{\text{num}}\) | \(N_{\text{iter}}\) | \(N_{\text{refresh}}\) | \(\theta_{\text{MI}}\) | \(\theta_{\text{numFilters}}\) | \(\theta_{\text{conlayers}}\) | \(\theta_{\text{Epochs}}\) | \(\theta_{\text{learningrate}}\) | \(\theta_{\text{dropout}}\) |
|-------------|----------------|------------------|---------------|----------------------|----------------------|----------------------|---------------------|---------------------|
| 30          | 15              | 3                | [0.5068, 0.6139] | [1, 86]              | [1, 10]               | [50, 500]            | [0.001, 0.03]        | [0.001, 0.03]        | [0.1, 0.5]         |

![Fig. 5 Relationship between the hyperparameters and iteration number for the RB dataset](image)

128 hidden layer units, 300 training times, a learning rate of 0.005, a learning drop factor of 0.2, and a dropout rate of 0.1. The experiments are repeated 30 times to calculate the mean and variance of the evaluation index. Table 2 shows the results, and Fig. 7 presents the testing curves.

The above results show that:

(1) Training data: \(R^2\) of each model is higher than 0.9, indicating that each model has good fitting to training data.

(2) Validation data: Significant differences exist in prediction performance. The performance of BPNN and CNN decreased, while that of other models is fine.

(3) Testing data: Data distribution is not fitted by RF, while LSTM, GRU, and BiLSTM have better performance.

(4) \(R^2\) of MI-1DCNN-LSTM is the highest (0.9097), while that of RMSE is the lowest (41.5439). LSTM, GRU, and BiLSTM all exhibit good fitting, indicating that they have good responses to testing data. Besides, BPNN, RF, and CNN are less responsive, indicating that the prediction of these methods varies with changing online processes.

![Fig. 6 Relationship between iteration number and \(R^2\) for the RB dataset](image)

## Page 13

Table 2 Comparison of the experimental results of different methods for the RB dataset

| Model | Data | \( R^2 \) | RMSE | MAE |
|-------|------|----------|-------|-----|
| BPNN  | Training data | 0.9063 ± 4.37E-04 | 49.9891 ± 3.02E + 01 | 37.6714 ± 1.42E + 01 |
|       | Validation data | 0.6462 ± 1.95E-02 | 105.7977 ± 4.47E + 02 | 67.9712 ± 9.08E + 01 |
|       | Testing data | 0.3909 ± 5.46E-03 | 108.2889 ± 4.33E + 01 | 87.2698 ± 2.04E + 01 |
| RF    | Training data | 0.9710 ± 2.41E-05 | 27.8855 ± 5.56E + 00 | 14.7399 ± 1.05E + 00 |
|       | Validation data | 0.8985 ± 1.17E-04 | 57.6728 ± 9.43E + 00 | 34.4156 ± 1.74E + 00 |
|       | Testing data | 0.5228 ± 1.81E-04 | 96.0143 ± 1.81E + 00 | 76.8192 ± 6.29E-01 |
| LSTM  | Training data | 0.9887 ± 7.77E-06 | 17.3207 ± 4.51E + 00 | 13.0792 ± 1.97E + 00 |
|       | Validation data | 0.9643 ± 5.90E-05 | 34.0567 ± 1.33E + 01 | 23.6051 ± 4.25E + 00 |
|       | Testing data | 0.9066 ± 3.20E-04 | 42.2795 ± 1.74E + 01 | 24.1795 ± 3.25E + 00 |
| CNN   | Training data | 0.9396 ± 1.85E-03 | 38.6253 ± 1.42E + 02 | 28.7817 ± 1.04E + 02 |
|       | Validation data | 0.6406 ± 3.78E-02 | 104.5968 ± 8.98E + 02 | 40.3351 ± 8.60E + 01 |
|       | Testing data | 0.6165 ± 2.86E-02 | 83.8296 ± 3.94E + 02 | 37.8543 ± 9.57E + 01 |
| GRU   | Training data | 0.9990 ± 1.73E-06 | 4.2178 ± 7.48E + 00 | 3.4106 ± 6.53E + 00 |
|       | Validation data | 0.9345 ± 7.16E-05 | 46.2851 ± 9.25E + 00 | 31.6104 ± 6.95E + 00 |
|       | Testing data | 0.9055 ± 2.09E-04 | 42.6024 ± 1.09E + 01 | 28.5019 ± 5.08E + 00 |
| BiLSTM | Training data | 0.9971 ± 1.05E-06 | 8.7286 ± 2.16E + 00 | 6.8185 ± 1.24E + 00 |
|       | Validation data | 0.9611 ± 7.65E-05 | 35.5259 ± 1.57E + 01 | 26.1535 ± 1.01E + 01 |
|       | Testing data | 0.9081 ± 7.54E-05 | 42.0823 ± 3.91E + 00 | 22.4144 ± 1.39E + 00 |
| MI-1DCNN-LSTM | Training data | 0.9845 ± 7.23E-06 | 20.3546 ± 2.98E + 00 | 15.3377 ± 1.40E + 00 |
|       | Validation data | 0.9411 ± 1.07E-04 | 43.8400 ± 1.39E + 01 | 29.1573 ± 2.77E + 00 |
|       | Testing data | 0.9097 ± 3.64E-04 | 41.5439 ± 1.86E + 01 | 26.6510 ± 2.94E + 00 |

RMSE Root Mean Squared Error, MAE Mean Absolute Error, \( R^2 \) related to the fraction of variance unexplained

In summary, the proposed MI-1DCNN-LSTM model has better generalization performance than BPNN, RF, LSTM, CNN, GRU, and BiLSTM.

5.3 Industrial dataset validation

5.3.1 Data description

The dataset originated from an MSWI power plant in Beijing, China. It contained 185 process variables and one output variable (CO concentration) with a minute-level time scale. The samples were divided into four equal intervals. The first and second were the training dataset; the third was the validation dataset, and the fourth was the testing dataset.

5.3.2 Experimental results

Table 3 describes the setting of the PSO algorithm and model’s hyperparameters.

Figure 8 shows variations of the hyperparameters during the PSO iteration.

The optimal solution comes from the 24th particle. Figure 9 shows the relationship between optimal iteration number and the fitness function for the CO dataset.

PSO tends to plateau after the 17th iteration, and \( R^2 \) is 0.8193.

MI-1DCNN-LSTM parameters optimized by PSO are set as follows: \( \theta_{MI} = 0.6371 \), \( s = 1 \), \( \theta_{numFilters} = 9 \), and \( \theta_{conlayers} = 7 \) in 1DCNN; \( \theta_{Epochs} = 371 \), \( \theta_{learningrate} = 0.0075 \), and \( \theta_{dropout} = 0.1 \) in LSTM. BPNN, RF, LSTM, CNN, GRU, and BiLSTM are used for comparison. BPNN iteration number is 3, 000; the convergence rate is 0.0001; the learning rate is 0.01, and the number of hidden layer neurons is 371. The minimum number of leaf nodes for RF is five, and the number of decision trees is 40. The number of LSTM iterations is 371; the learning rate is 0.0075, and the dropout rate is 0.1. CNN has the input layer (185 × 1 × 1), convolutional layer (3 × 1; 1D), pooling layer (2 × 1), 384 fully connected layers, 440 iterations, and a learning rate of 0.005. GRU has 128 hidden layer units, 300 training times, a learning rate of 0.005, and a learning decline factor of 0.5. BiLSTM has 128 hidden layer units, 300 training times, a learning rate of 0.005, a learning drop factor of 0.2, and a dropout rate of 0.1. The experiments are repeated 30 times to calculate the mean and variance of the evaluation index. Table 4 shows the results, and Fig. 10 presents the testing curves.

The above results show that:

## Page 14

(1) Training data: \(R^2\), RMSE, MAE, EV of RF, LSTM, CNN, GRU, and BiLSTM are better than BPNN. \(R^2\) of the CNN model is slightly lower than that of other models (0.7895), indicating that the effect of the CNN model is slightly worse.

(2) Validation data: There are significant differences in the prediction performance. The performance of RF decreases, while that of LSTM, GRU, and BiLSTM is better.

(3) Testing data: The performance of LSTM, GRU, and BiLSTM is better.

(4) Statistical indicators: \(R^2\) of MI-1DCNN-LSTM is the highest (0.7636), while EV of LSTM is the lowest (1.57E-04). RF, LSTM, GRU, and BiLSTM all have good fitting.

## Page 15

performance, indicating that they have good response to testing data. BPNN and CNN are less responsive. The prediction trend of these methods fluctuates with the changing online process.

The proposed MI-1DCNN-LSTM model has obvious advantages in CO prediction modeling.

5.4 Ablation experiments and discussions

The PSO optimization module, the mutual information (MI) feature selection module, and the one-dimensional convolutional neural networks (1DCNN) feature extraction module are denoted as A, B and C, respectively.

The statistical results of the evaluation indicators for RB dataset are shown in Table 5.

The above results show that:

(1) The training dataset of the (B + LSTM) model has a good effect. The validation dataset \( R^2 \) is lower than the LSTM model. The testing dataset \( R^2 \) (0.9068) is higher than the LSTM model. It indicates that adding MI module is conducive to improving the model performance.

(2) The \( R^2 \) of the training dataset, validation dataset, and testing dataset of the (C + LSTM) model are all higher than that of the LSTM model. It indicates that the addition of 1DCNN module makes the model perform better.

(3) The \( R^2 \) of the training dataset and testing dataset of (B + C + LSTM) model are higher than that of the LSTM model, which indicates that MI-1DCNN-LSTM model has good generalization performance and stability.

(4) The (A + B + C + LSTM) model has the best prediction effect in terms of three evaluation indicators.

The statistical results of the evaluation indicators for CO dataset are shown in Table 6.

The above results show that:

(1) The training dataset \( R^2 \) of the (B + LSTM) model is slightly lower than that of the LSTM model. The validation dataset and testing dataset are higher than that of the LSTM model. The \( R^2 \) of testing dataset is 0.7081. It indicates that

## Page 16

Fig. 8 Relationship between hyperparameters and the iteration number for the CO dataset

adding MI is conducive to improving the model performance.

(2) The \( R^2 \) of the training dataset, validation dataset, and testing dataset of the \( (C + LSTM) \) model are all higher than that of the LSTM model. It indicates that the addition of 1DCNN makes the model perform better.

(3) The \( R^2 \) of the training dataset, validation dataset, and testing dataset of the \( (B + C + LSTM) \) model is higher than that of the LSTM model, which indicates that MI-1DCNN-LSTM model has good generalization performance and stability.

(4) Same as the RB dataset, the \( (A + B + C + LSTM) \) model has the best prediction effect.

In summary, the proposed method can select the optimal features and hyperparameter through PSO. However, it has the high computational cost for obtaining the overall optimization solution in the training process. For RB and CO datasets, the cost times for each training iteration are

## Page 17

20 and 40 min in our experimental environment. Thus, the cheaper optimization method may be studied in the future.

6 Conclusion

A modeling method was proposed for the CO emission prediction in MSWI based on reduced depth features and hyperparameter optimization. It combined feature selection, feature extraction, particle swarm optimization (PSO), etc. The following contributions are made:

(1) MI feature selection and 1DCNN feature extraction were applied to the feature reduction. The MI threshold range was selected based on data characteristics to obtain the MI threshold. Moreover, it was used as the input of 1DCNN to obtain depth features. An LSTM model was built to ensure rationality and superiority of internal feature acquisition.

## Page 18

Fig. 10 continued

Table 4 Comparison of the experimental results of different models for the CO dataset

| Model          | Data       | \(R^2\) | RMSE       | MAE        |
|----------------|------------|---------|------------|------------|
| BPNN           | Training data | 0.2105 ± 3.74E-02 | 31.8123 ± 1.71E + 01 | 17.8316 ± 3.15E + 00 |
|                | Validation data | 0.2798 ± 1.29E-02 | 34.4997 ± 4.59E + 00 | 19.3033 ± 5.90E + 00 |
|                | Testing data | 0.1004 ± 1.87E-02 | 46.4718 ± 1.36E + 01 | 26.6425 ± 1.01E + 01 |
| RF             | Training data | 0.8823 ± 1.35E-04 | 12.3698 ± 0.37E + 00 | 4.2028 ± 2.56E-02 |
|                | Validation data | 0.5980 ± 1.45E-03 | 22.7904 ± 1.23E + 00 | 8.2066 ± 1.12E-01 |
|                | Testing data | 0.7077 ± 8.89E-04 | 26.5333 ± 1.84E + 00 | 12.0161 ± 2.37E-01 |
| LSTM           | Training data | 0.9188 ± 3.80E-04 | 14.3341 ± 3.13E + 00 | 8.3088 ± 5.56E-01 |
|                | Validation data | 0.6321 ± 5.23E-04 | 30.6225 ± 9.14E-01 | 13.6944 ± 3.23E-01 |
|                | Testing data | 0.6208 ± 1.57E-04 | 42.4670 ± 4.97E-01 | 16.6588 ± 2.47E-01 |
| CNN            | Training data | 0.7895 ± 1.04E-02 | 22.6435 ± 2.88E + 01 | 13.9220 ± 2.09E + 01 |
|                | Validation data | 0.5007 ± 1.20E-02 | 35.4962 ± 1.44E + 01 | 18.2432 ± 1.57E + 01 |
|                | Testing data | 0.5681 ± 6.16E-03 | 45.1644 ± 1.57E + 01 | 20.7922 ± 1.57E + 01 |
| GRU             | Training data | 0.9352 ± 1.46E-03 | 12.4388 ± 1.21E + 01 | 9.7229 ± 9.79E + 00 |
|                | Validation data | 0.6118 ± 2.53E-03 | 31.4098 ± 4.03E + 00 | 16.4672 ± 6.90E + 00 |
|                | Testing data | 0.6003 ± 2.35E-03 | 43.5344 ± 6.66E + 00 | 19.8436 ± 6.59E + 00 |
| BiLSTM         | Training data | 0.9351 ± 6.80E-04 | 12.6761 ± 5.97E + 00 | 7.6835 ± 1.47E + 00 |
|                | Validation data | 0.6218 ± 2.99E-03 | 30.9882 ± 4.70E + 00 | 13.9907 ± 4.16E + 00 |
|                | Testing data | 0.6276 ± 2.96E-04 | 42.0842 ± 9.53E-01 | 16.2892 ± 8.59E-01 |
| MI-1DCNN-LSTM  | Training data | 0.9413 ± 4.36E-04 | 8.6211 ± 2.22E + 00 | 5.3015 ± 5.41E-01 |
|                | Validation data | 0.6897 ± 4.90E-03 | 19.9304 ± 4.74E + 00 | 10.0759 ± 6.60E-01 |
|                | Testing data | 0.7636 ± 3.19E-03 | 23.7503 ± 6.94E + 00 | 11.1149 ± 1.29E + 00 |

RMSE Root Mean Squared Error, MAE Mean Absolute Error, \(R^2\) related to the fraction of variance unexplained

## Page 19

Table 5 Results of ablation experiments for the RB dataset

| Model          | Data   | \( R^2 \) | RMSE       | MAE        |
|----------------|--------|-----------|------------|------------|
| LSTM           |        |           |            |            |
| Training data   | 0.9733 | ± 5.28E-05| 26.5328 ± 1.63E + 01 | 19.2971 ± 7.46E + 00 |
| Validation data | 0.9525 | ± 4.57E-05| 39.3773 ± 8.03E + 00 | 28.0531 ± 3.40E + 00 |
| Testing data    | 0.8923 | ± 2.54E-04| 45.4900 ± 1.14E + 01 | 27.7733 ± 3.89E + 00 |
| B + LSTM       |        |           |            |            |
| Training data   | 0.9823 | ± 9.03E-06| 21.7335 ± 3.45E + 00 | 16.5638 ± 1.82E + 00 |
| Validation data | 0.9068 | ± 1.81E-03| 54.2449 ± 1.22E + 02 | 33.0844 ± 7.31E + 00 |
| Testing data    | 0.9009 | ± 2.94E-04| 43.6017 ± 1.33E + 01 | 24.5334 ± 2.89E + 00 |
| C + LSTM       |        |           |            |            |
| Training data   | 0.9910 | ± 4.26E-06| 15.4040 ± 3.24E + 00 | 12.0069 ± 1.67E + 00 |
| Validation data | 0.9609 | ± 6.13E-05| 35.6561 ± 1.31E + 01 | 23.3271 ± 3.88E + 00 |
| Testing data    | 0.8998 | ± 6.02E-04| 43.6800 ± 2.74E + 01 | 25.0463 ± 5.00E + 00 |
| B + C + LSTM   |        |           |            |            |
| Training data   | 0.9853 | ± 6.40E-06| 19.8345 ± 2.94E + 00 | 14.8383 ± 1.68E + 00 |
| Validation data | 0.9278 | ± 4.61E-04| 48.2554 ± 4.57E + 01 | 30.4366 ± 4.95E + 00 |
| Testing data    | 0.9011 | ± 9.68E-05| 43.6483 ± 4.91E + 00 | 26.8472 ± 2.10E + 00 |
| A + B + C + LSTM|        |           |            |            |
| Training data   | 0.9845 | ± 7.23E-06| 20.3546 ± 2.98E + 00 | 15.3377 ± 1.40E + 00 |
| Validation data | 0.9411 | ± 1.07E-04| 43.8400 ± 1.39E + 01 | 29.1573 ± 2.77E + 00 |
| Testing data    | 0.9097 | ± 3.64E-04| 41.5439 ± 1.86E + 01 | 26.6510 ± 2.94E + 00 |

RMSE Root Mean Squared Error, MAE Mean Absolute Error, \( R^2 \) related to the fraction of variance unexplained

Table 6 Comparison of experimental results for the CO dataset

| Model          | Data   | \( R^2 \) | RMSE       | MAE        |
|----------------|--------|-----------|------------|------------|
| LSTM           |        |           |            |            |
| Training data   | 0.9145 | ± 7.07E-04| 14.6413 ± 5.40E + 00 | 8.3184 ± 9.99E-01 |
| Validation data | 0.6342 | ± 9.07E-04| 30.5241 ± 1.60E + 00 | 13.5425 ± 5.82E-01 |
| Testing data    | 0.6179 | ± 1.61E-04| 42.6289 ± 5.00E-01 | 16.4453 ± 4.37E-01 |
| B + LSTM       |        |           |            |            |
| Training data   | 0.9075 | ± 1.12E-04| 10.9604 ± 3.80E-01 | 6.4959 ± 1.06E-01 |
| Validation data | 0.6886 | ± 2.17E-04| 20.0754 ± 2.25E-01 | 9.6175 ± 7.71E-02 |
| Testing data    | 0.7081 | ± 1.32E-04| 26.5439 ± 2.74E-01 | 11.4493 ± 6.03E-02 |
| C + LSTM       |        |           |            |            |
| Training data   | 0.9555 | ± 9.86E-05| 7.5668 ± 7.52E-01 | 4.6204 ± 1.67E-01 |
| Validation data | 0.7279 | ± 6.40E-04| 18.7531 ± 7.55E-01 | 8.4202 ± 1.28E-01 |
| Testing data    | 0.6214 | ± 5.04E-04| 30.2254 ± 7.99E-01 | 11.0134 ± 1.28E-01 |
| B + C + LSTM   |        |           |            |            |
| Training data   | 0.9468 | ± 6.45E-05| 8.3037 ± 3.94E-01 | 4.9340 ± 8.73E-02 |
| Validation data | 0.7244 | ± 1.01E-03| 18.8595 ± 1.18E + 00 | 8.5342 ± 1.44E-01 |
| Testing data    | 0.7096 | ± 5.60E-04| 26.4597 ± 1.18E + 00 | 10.7555 ± 1.50E-01 |
| A + B + C + LSTM|        |           |            |            |
| Training data   | 0.9413 | ± 4.36E-04| 8.6211 ± 2.22E + 00 | 5.3015 ± 5.41E-01 |
| Validation data | 0.6897 | ± 4.90E-03| 19.9304 ± 4.74E + 00 | 10.0759 ± 6.60E-01 |
| Testing data    | 0.7636 | ± 3.19E-03| 23.7503 ± 6.94E + 00 | 11.1149 ± 1.29E + 00 |

RMSE Root Mean Squared Error, MAE Mean Absolute Error, \( R^2 \) related to the fraction of variance unexplained

(2) Network parameter learning using 1DCNN and LSTM could improve deep feature characterization and model generalization.

(3) The PSO optimization strategy was used for feature reduction and hyperparameter selection to ensure rationality and effectiveness. The benchmark dataset and industrial dataset were used to verify the effectiveness of the proposed method.

Further research will focus on how to identify drift samples to update historical models and improve adaptability to dynamic conditions for the actual industrial processes.

**Appendix A**

**Calculation process for the LSTM model**

\( N = 1 \) and \( h_{n-1} = 0 \) at the initial sample calculation. The specific process is shown as follows:

(1) The empty set \( C_n \) is the memory unit. Forget gate \( f_n \) determines the output ratio of the sample on \( C_n \) to the input.

## Page 20

Appendix B

Analysis of model hyperparameters

Univariate sensitivity analysis is performed for hyperparameters such as \(\theta_{\text{MI}}\), \(\theta_{\text{conlayers}}\), \(\theta_{\text{Epochs}}\), \(\theta_{\text{learningrate}}\), and \(\theta_{\text{dropout}}\). That is, each time a single hyperparameter is changed, other values maintain the optimal values in the above model. Table 7 shows the intervals in the hyperparameters.

(1) MI threshold: The higher the \(\theta_{\text{MI}}\), the fewer the selected feature variables. Figure 11 shows its relationship to \(R^2\).

(1) RB dataset: The model performance is improved with gradually increased \(\theta_{\text{MI}}\), and the number of corresponding input features decreases. Stability tends to transpire after reaching a certain value. Consequently, higher \(\theta_{\text{MI}}\) is selected; (2) CO dataset: \(R^2\) increases first and then decreases with increased \(\theta_{\text{MI}}\). Adaptive \(\theta_{\text{MI}}\) should be selected. There are differences in MI thresholds for different datasets.

(2) Convolutional layer number: The network will converge slowly or will not converge if \(\theta_{\text{conlayers}}\) is small. The network will be stronger if \(\theta_{\text{conlayers}}\) is large. Slow training speed and overfitting of the network model are easy to happen and impair the prediction effect. The number of convolutional layers should be selected according to the data characteristics. The upper limit is ten layers based on experience. Figure 12 shows its relationship to \(R^2\).

(1) RB dataset: The model performance increases with increased \(\theta_{\text{conlayers}}\). However, a downward trend is found after reaching a certain value. (2) CO dataset: \(R^2\) first decreases and then increases. Finally, it decreases with increased \(\theta_{\text{conlayers}}\). Therefore, appropriate \(\theta_{\text{conlayers}}\) should be chosen. Different datasets should choose the appropriate number of convolutional layers.

(3) Iteration number: Increasing \(\theta_{\text{Epochs}}\) increases model’s weight updates and prediction accuracy. Figure 13a, b shows the results of setting iteration number in (50, 3000)

| Hyperparameters | Symbol | RB dataset | CO dataset |
|-------------------|--------|------------|------------|
| MI threshold       | \(\theta_{\text{MI}}\) | [0.5068, 0.6139] | [0.511, 0.661] |
| Number of convolutional layer | \(\theta_{\text{conlayers}}\) | [1, 10] | [1, 10] |
| Number of iterations | \(\theta_{\text{Epochs}}\) | [50, 3000] | [50, 500] |
| Learning rate       | \(\theta_{\text{learningrate}}\) | [0.01, 0.1] | [0.001, 0.03] |
| Dropout rate        | \(\theta_{\text{dropout}}\) | [0.1, 0.9] | [0.1, 0.9] |

Table 7 Intervals for the hyperparameters of the MI-1DCNN-LSTM model

| Hyperparameters | Symbol | RB dataset | CO dataset |
|-------------------|--------|------------|------------|
| MI threshold       | \(\theta_{\text{MI}}\) | [0.5068, 0.6139] | [0.511, 0.661] |
| Number of convolutional layer | \(\theta_{\text{conlayers}}\) | [1, 10] | [1, 10] |
| Number of iterations | \(\theta_{\text{Epochs}}\) | [50, 3000] | [50, 500] |
| Learning rate       | \(\theta_{\text{learningrate}}\) | [0.01, 0.1] | [0.001, 0.03] |
| Dropout rate        | \(\theta_{\text{dropout}}\) | [0.1, 0.9] | [0.1, 0.9] |

## Page 21

and successive changes in units of 50. Figure 13c, d presents the results of setting iteration number in (50, 500) and successive changes in units of 5.

(1) RB dataset: Model performance merely improves with increased \(\theta_{\text{Epochs}}\) within (50, 3000). \(R^2\) increases within (50, 500) with performance degradation. Larger \(\theta_{\text{Epochs}}\) should be selected to stabilize model performance. (2) CO dataset: Model performance is better with increased \(\theta_{\text{Epochs}}\) within (50, 3000), and \(R^2\) changes little. \(R^2\) shows an upward trend within (50, 500), but there are some performance degradation points. Thus, appropriate \(\theta_{\text{Epochs}}\) should be selected to stabilize model performance. There are differences in the iteration number requirements of different datasets.

(4) Learning rate: Suitable \(\theta_{\text{learningrate}}\) can converge the objective function to a local minimum at a suitable time. The initial value of the learning rate of most networks should be 0.01 and 0.001. The range of the learning rate is (0.01, 0.1), and the step size is changed successively in 0.01 units. (Fig. 14a, b). The range is (0.001, 0.03), and the step size is changed successively in units of 0.001 (Fig. 14c, d).

(1) RB dataset: Model performance first increases with increased \(\theta_{\text{learningrate}}\) and then decreases sharply within (0.01, 0.1). Stable \(\theta_{\text{learningrate}}\) should be selected. Model performance increases and then decreases with increased \(\theta_{\text{learningrate}}\) within (0.001, 0.03). Therefore, appropriate \(\theta_{\text{learningrate}}\) should be selected. (2) CO dataset: Model

## Page 22

performance decreases significantly with increased \(\theta_{\text{learningrate}}\) within (0.01, 0.1), indicating that smaller \(\theta_{\text{learningrate}}\) is suitable. \(R^2\) fluctuates largely at the early and later stages within (0.001, 0.03); thus, smaller \(\theta_{\text{learningrate}}\) should be selected. Different dataset’s \(\theta_{\text{learningrate}}\) has different influence ranges on model performance. Consequently, suitable \(\theta_{\text{learningrate}}\) should be selected.

(5) Dropout rate: It probably stop the activation values of certain neurons. The model is more generalized. \(\theta_{\text{dropout}}\) is within (0.1,0.9) in the work, and Fig. 15 shows its relationship with \(R^2\).

(1) RB dataset: Model performance first improves and then decreases with increased \(\theta_{\text{dropout}}\). It fluctuates greatly after reaching a certain value, indicating that moderate \(\theta_{\text{dropout}}\) should be selected;

(2) CO dataset: \(R^2\) decreases with increased \(\theta_{\text{dropout}}\); thus, smaller \(\theta_{\text{dropout}}\) should be selected. Different datasets have different requirements for dropout rates.

## Page 23

Fig. 14 Relationship between \(\theta_{\text{learningrate}}\) and \(R^2\) for the MI-IDCNN-LSTM model

## Page 24

In summary, distinct hyperparameters exhibit different performance for varying datasets. It is reasonable to use PSO for the global optimized selection of these hyperparameters.

**Acknowledgements** The work was financially supported by the National Key Research and Development Program of China (Grant Nos. 2021ZD0112301 and 2021ZD0112302).

**Data availability** The data that support the findings of the work are available upon request from the corresponding author, [Jian Tang, freeflytang@bjut.edu.cn], upon reasonable request.

**Declarations**

**Conflict of interest** The authors declare no conflict of interest. The work is considered for publication on the understanding that the article has neither been published nor will be published anywhere else before being published in Neural Computing and Applications.

**References**

1. Gómez-Sanabria A, Kiesewetter G, Klimont Z, Schoepp W, Haberl H (2022) Potential for future reductions of global GHG and air pollutants from circular waste management systems. Nat Commun 13(1):106
2. Chen A, Chen JR, Cui J, Fan C, Han W (2019) Research on risks and countermeasures of “cities besieged by waste” in China-an empirical analysis based on DIIS. Bull Chin Acad Sci 34(7):797-806
3. Tang J, Xia H, Yu W, Qiao JF (2023) Research status and prospects of intelligent optimization control for municipal solid waste incineration process. Acta Autom Sin. https://doi.org/10.16383/j.aus.2028010
4. Vilardi G, Verdone N (2022) Exergy analysis of municipal solid waste incineration processes: the use of O₂-enriched air and the oxy-combustion process. Energy 239:122147
5. Xia H, Tang J, Aljerf L, Wang TZ, Qiao JF, Xu Q, Ukaogo P (2023) Investigation on dioxins emission characteristic during complete maintenance operating period of municipal solid waste incineration. Environ Pollut 318:120949
6. Li WS, Yan DH, Li L, Wen ZY, Liu MJ, Lu SX, Huang QF (2023) Review of thermal treatments for the degradation of dioxins in municipal solid waste incineration fly ash: proposing a suitable method for large-scale processing. Sci Total Environ 875:162565
7. Wang B, Wang P, Xie LH, Lin RB, Lv J, Li JR, Chen B (2019) A stable zirconium based metal-organic framework for specific recognition of representative polychlorinated dibenzo-p-dioxin molecules. Nat Commun 10(1):3861
8. Qiao JF, Guo ZH, Tang J (2020) Dioxin emission concentration measurement approaches for municipal solid wastes in cineratin process: a survey. Acta Autom Sin 46(6):1063-1089
9. Tang J, Qiao JF (2019) Soft sensor of dioxin emission concentration in solid waste incineration process based on selective ensemble kernel learning algorithm. J Chem Eng Technol 70(2):696-706
10. Hu HL, Wen XF, Luo QM (2009) Waste incineration: Best available techniques for integrated pollution prevention and control. Chemical Industry Press, Beijing
11. Chai TY (2016) Industrial process control systems: research status and development direction. Sci Sin Inf 46(8):1003-1015
12. Martínez JH, Romero S, Ramasco JJ, Estrada E (2022) The world-wide waste web. Nat Commun 13(1):1-13
13. Wang T, Leung H, Zhao J, Wang W (2020) Multiseries featural LSTM for partial periodic time-series prediction: a case study for steel industry. IEEE Trans Instrum Meas 69(9):5994-6003
14. Huda RK, Banka H (2019) Efficient feature selection and classification algorithm based on PSO and rough sets. Neural Comput Appl 31:4287-4303
15. Tang J, Qiao JF, Xu Z, Guo ZH (2021) Soft measuring approach of dioxin emission concentration in municipal solid waste incineration process based on feature reduction and selective ensemble algorithm. Control Theory Appl 38(1):110-120
16. Akinola OO, Ezugwu AE, Agushaka JO, Zitar RA, Abualigah L (2022) Multiclass feature selection with metaheuristic optimization algorithms: a review. Neural Comput Appl 34(22):19751-19790

## Page 25

17. Coelho F, Braga AP, Verleysen M (2010) Multi-objective semi-supervised feature selection and model selection based on pearson's correlation coefficient. Springer, Berlin, pp 509–516
18. Battiti R (1994) Using mutual information for selecting features in supervised neural net learning. IEEE Trans Neural Netw 5(4):537–550
19. Vergara JR, Estévez PA (2014) A review of feature selection methods based on mutual information. Neural Comput Appl 24(1):175–186
20. Jain AK, Duin RPW, Mao J (2000) Statistical pattern recognition: A review. IEEE Trans Pattern Anal Mach Intell 22(1):4–37
21. Qiao JF, Guo ZH, Tang J (2021) Soft sensing of dioxin emission concentration in solid waste incineration process based on multilayer feature selection. Inf Control 50(1):75–87
22. Fleuret F (2004) Fast binary feature selection with conditional mutual information. J Mach Learn Res 5:1531–1555
23. Xie S, Hua Y, Lu S, Li X (2023) A novel spatio-temporal adaptive prediction modelling strategy for industrial production process. IEEE Trans Instrum Meas 72:1–11
24. Lin JD, Wu XY, Chai Y, Yin HP (2020) Structure optimization of convolutional neural networks: a survey. Acta Autom Sin 46(1):24–37
25. Kiranyaz S, Ince T, Hamila R, Gabbouj M (2015) Convolutional neural networks for patient-specific ECG classification. In: 2015 37th Annual international conference of the IEEE engineering in medicine and biology society (EMBC), pp 2608–2611
26. Wan B, Zhou X, Zheng B, Yin H, Zhu Z, Wang H, Yan C (2023) LFRNet: localizing, focus, and refinement network for salient object detection of surface defects. IEEE Trans Instrum Meas 72:1–12
27. Bejani MM, Ghatee M (2021) A systematic review on overfitting control in shallow and deep neural networks. Artif Intell Rev 54:1–48
28. He Y, Song K, Meng Q, Yan Y (2019) An end-to-end steel surface defect detection approach via fusing multiple hierarchical features. IEEE Trans Instrum Meas 69(4):1493–1504
29. Vinayakumar R, Soman KP, Poornachandran P (2017) Secure shell (ssh) traffic analysis with flow based features using shallow and deep networks. In: 2017 International conference on advances in computing, communications and informatics (ICACCI), pp 2026–2032
30. Zhang Y, Qin N, Huang D, Du J (2022) Precise diagnosis of unknown fault of high-speed train bogie using novel FBM-net. IEEE Trans Instrum Meas 71:1–11
31. Abdeljaber O, Sassi S, Avci O, Kiranyaz S, Ibrahim AA, Gabbouj M (2018) Fault detection and severity identification of ball bearings by online condition monitoring. IEEE Trans Indust Electron 66(10):8136–8147
32. Yang D, Lu J, Zhou Y, Dong H (2022) Establishment of leakage detection model for oil and gas pipeline based on VMD-MD-1DCNN. Eng Res Express 4(2):025051
33. Cao J, He Z, Wang J, Yu P (2020) An anti-noise fault diagnosis method of bearing based on multi-scale 1DCNN. Preprints.org
34. Mtibaa F, Nguyen KK, Azam M, Papachristou A, Venne JS, Cheriet M (2020) LSTM-based indoor air temperature prediction framework for HVAC systems in smart buildings. Neural Comput Appl 32:17569–17585
35. Hochreiter S, Schmidhuber J (1997) Long short-term memory. Neural Comput 9(8):1735–1780
36. Zhang J, Zhu Y, Zhang X, Ye M, Yang J (2018) Developing a long short-term memory (LSTM) based model for predicting water table depth in agricultural areas. J Hydrol 561:918–929
37. Kong W, Dong ZY, Jia Y, Hill DJ, Xu Y, Zhang Y (2017) Short-term residential load forecasting based on LSTM recurrent neural network. IEEE Trans Smart Grid 10(1):841–851
38. Chondrodima E, Pelekis N, Pikrakis A, Theodoridis Y (2023) An efficient LSTM neural network-based framework for vessel location forecasting. IEEE Trans Intell Trans Syst. https://doi.org/10.1109/TITS.2023.3247993
39. Pisa I, Morell A, Vicario JL, Vilanova R (2020) Denoising autoencoders and LSTM-based artificial neural networks data processing for its application to internal model control in industrial environments—the wastewater treatment plant control case. Sensors 20(13):3743
40. Zha WS, Liu YP, Wan YJ, Luo RL, Li DL, Yang S, Xu Y (2022) Forecasting monthly gas field production based on the CNN-LSTM model. Energy 260:124889
41. Cui CL, Tang J, Xia H, Qiao JF, Yu W (2023) Virtual sample generation method based on generative adversarial fuzzy neural network. Neural Comput Appl 35(9):6979–7001
42. Tang J, Xia H, Zhang J, Qiao JF, Yu W (2021) Deep forest regression based on cross-layer full connection. Neural Neural Comput Appl 33:9307–9328
43. Xia H, Tang J, Qiao JF, Zhang J, Yu W (2022) DF classification algorithm for constructing a small sample size of data-oriented DF regression model. Neural Comput Appl 34:2785–2810
44. Xia H, Tang J, Cui CL, Qiao JF (2023) Soft sensing method of dioxin emission in municipal solid waste incineration process based on broad hybrid forest regression. Acta Autom Sin 49(2):343–365
45. Qiao JF, Sun J, Meng X (2022) Event-triggered adaptive model predictive control of oxygen content for municipal solid waste incineration process. IEEE Trans Autom Sci Eng. https://doi.org/10.1109/TASE.2022.3227918
46. Ruma JF, Adnan MSG, Dewan A, Rahman RM (2023) Particle swarm optimization based LSTM networks for water level forecasting: a case study on Bangladesh river network. Res Eng 17:100951
47. Yang X, Maihemuti B, Simayi Z, Saydi M, Na L (2022) Prediction of glacially derived runoff in the muzati river watershed based on the PSO-LSTM model. Water. https://doi.org/10.3390/w14132018
48. Zhou H, Zuo Y, Li T, Li S (2021) Application of PSO-LSTM for forecasting of ship traffic flow. In: 2021 International conference on security, pattern analysis, and cybernetics (SPAC), pp 298–302
49. Liang JJ, Qin AK, Suganthan PN, Baskar S (2006) Comprehensive learning particle swarm optimizer for global optimization of multimodal functions. IEEE Trans Evol Comput 10(3):281–295
50. Wang DD, Tang J, Xia H, Qiao JF (2022) Virtual sample generation method based on hybrid optimization with multi-objective PSO. Acta Autom Sin 45(x):1–22
51. Zhuang JB, Tang J, Aljerf L (2022) Comprehensive review on mechanism analysis and numerical simulation of municipal solid waste incineration process based on mechanical grate. Fuel 320:123826
52. Arthur JR (1951) Reactions between carbon and oxygen. Trans Faraday Soc 47:164–178
53. Hasberg W, May H, Dorn I (1989) Description of the residence-time behaviour and burnout of PCDD, PCDF and other higher chlorinated aromatic hydrocarbons in industrial waste incineration plants. Chemosphere 19:1–6
54. Blake CL, Merz CJ (1998) UCI repository of machine learning databases, Dept. Inf. Comput. Sci., Univ. California, Irvine, Irvine, CA, USA, vol. 55. [Online], available: http://archive.ics.uci.edu/ml/datasets.html, January 1, 2022
55. Xu W, Tang J, Xia H, Qiao JF (2022) Soft sensor of dioxin emission concentration based on Bagging semi-supervised deep forest regression. Chin J Sci Instrum 43(6):251–259

## Page 26

Publisher's Note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

Springer Nature or its licensor (e.g. a society or other partner) holds exclusive rights to this article under a publishing agreement with the author(s) or other rightholders(s); author self-archiving of the accepted manuscript version of this article is solely governed by the terms of such publishing agreement and applicable law.

