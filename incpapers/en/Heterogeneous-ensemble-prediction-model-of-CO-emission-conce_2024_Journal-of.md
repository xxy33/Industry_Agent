## Page 1

Heterogeneous ensemble prediction model of CO emission concentration in municipal solid waste incineration process using virtual data and real data hybrid-driven

Runyu Zhang \(^{a,b}\), Jian Tang \(^{a,b,*}\), Heng Xia \(^{a,b}\), Jiakun Chen \(^{a,b}\), Wen Yu \(^{c}\), Junfei Qiao \(^{a,b}\)

\(^{a}\) Faculty of Information Technology, Beijing University of Technology, Beijing, 100124, China
\(^{b}\) Beijing Laboratory of Smart Environmental Protection, Beijing, 100124, China
\(^{c}\) Departamento de Control Automatico, CINVESTAV-IPN (National Polytechnic Institute), Mexico City, 07360, Mexico

A R T I C L E I N F O

Handling Editor: Maria Teresa Moreira

Keywords:
Municipal solid waste incineration (MSWI)
Carbon monoxide (CO)
Coupled numerical simulation
Virtual mechanism data
Real historical data
Hybrid-drive
Heterogeneous ensemble model

A B S T R A C T

Carbon monoxide (CO) is a hazardous gas discharged during municipal solid waste incineration (MSWI). Its emission concentration serves as a vital indicator for assessing the stability of the MSWI process. Therefore, accurate prediction of CO emissions is crucial. While existing research predominantly relies on historical real data-driven models, it often overlooks the effective utilization of the combustion mechanism. This article introduced a novel approach: a heterogeneous ensemble prediction model that integrates virtual and real data. Firstly, virtual mechanism data was obtained through a multi-condition mechanism model constructed using coupled numerical simulation software of FLIC and Aspen Plus. Secondly, based on this virtual mechanism data, a linear regression decision tree (LRDT) algorithm was employed to establish the mechanism mapping model. Simultaneously, a real historical data-driven model based on a long short-term memory (LSTM) neural network algorithm was developed. In the offline training verification phase, the heterogeneous models were combined using an inequality-constrained random weighted neural network (CIRWNN) after aligning virtual and real samples representing operating conditions based on the k-nearest neighbor (KNN) approach. Subsequently, in the online testing verification stage, CO online prediction was achieved by ensemble the LRDT-based mechanism mapping model and the LSTM-based historical data-driven model. The proposed method's effectiveness and rationality were validated through an industrial case study of MSWI process in Beijing.

1. Introduction

Carbon monoxide (CO) is an atmospheric pollutant that can result from unstable combustion during municipal solid waste incineration (MSWI), contributing to environmental concerns (Xia et al., 2023). Research indicates a direct correlation between CO and dioxin (DXN); the later often referred to as the "poison of the century," which remains challenging to detect in real-time (Tang et al., 2023; Qiao et al., 2020). Given its significance as a key operational indicator in the MSWI process, accurately predicting CO emission concentrations is essential for achieving optimal pollution control.

The advent of industrial big data (Yang and Ge, 2022) has driven the rapid advancement of machine learning and deep learning modelling techniques (Lu and Chai, 2020). As a result, utilizing artificial intelligence (AI) modelling methods to predict CO emission concentrations in MSWI processes based on historical data has become a practical and promising solution (Castelli et al., 2020). These data-driven (DD) models are constructed based on the analysis of existing datasets to establish a mapping relationship between independent variables (input feature) and dependent variables (output). However, challenges such as insufficient samples and incomplete coverage within actual datasets can limit the effectiveness of DD models (Xia et al., 2022). In contrast, mechanical-driven (MD) models, also known as white box models, based on knowledge of the internal mechanisms of industrial processes, incorporating mechanism such as momentum, heat, mass, and reaction kinetics (Wyper et al., 2017; Yang et al., 2023). While MD models offer valuable insights, the complexity and uncertainty of industrial process reaction mechanisms present challenges in building suitable MD models.

* Corresponding author. Faculty of Information Technology, Beijing University of Technology, Beijing, 100124, China.
E-mail address: freeflytang@bjut.edu.cn (J. Tang).

https://doi.org/10.1016/j.jclepro.2024.141313
Received 13 November 2023; Received in revised form 19 January 2024; Accepted 15 February 2024
Available online 16 February 2024
0959-6526/© 2024 Published by Elsevier Ltd.

## Page 2

with high accuracy (Sun and Ge, 2021). To address these limitations, research has explored hybrid methods that combine MD and DD models, aiming to achieve higher performance (Ren et al., 2021). These hybrid methods can be categorized into cascaded, parallel, and cascaded-parallel fusion approaches (Wu et al., 2014). Studies have indicated that the ensemble strategy of MD and DD models yields superior results (Zhang et al., 2021), with parallel structure incorporating a DD model to compensate for potential errors in the MD model due to frequently changing operating environments. However, existing research on parallel models (Guo et al., 2023) has been constrained by the limited coverage of historical data, which hinders reliable output for unknown distributed data, leading to poor generalization. Notably, the effective ensemble strategy of MD and DD models, particularly for the CO prediction model of the MSWI process, has not been extensively explored. This presents an opportunity for further research to improve the prediction accuracy of CO emissions in MSWI process.

In the actual industrial process, Guo et al. (2023) introduced a hydrodynamic model for heat-supply networks using a combination of MD and DD approaches. The results demonstrate its excellent performance in hydraulic and thermodynamic calculations. In another work, Ma et al. (2023a) accurately modeled the scroll expander by integrating MD and DD methods. Comparative analysis revealed that their proposed approach achieves higher accuracy and robustness compared to other methods. Yan et al. (2023) proposed a hybrid MD and DD method for energy consumption prediction in additive manufacturing. Results indicate that the fusion of MD and DD methods significantly enhances prediction accuracy, surpassing individual MD or DD models. Meng et al. (2019) developed a sucrose crystal mixing model using a combination of MD and DD methods, showing high precision and applicability to real-world industrial production processes.

Studies on CO model construction and analysis based on numerical simulation software have been conducted by several researchers. For instance, Richard et al. (2022) used computational fluid dynamics (CFD) software to simulate the airtight rotating cylinder electrode (RCE) reactor and developed a modeling and experimental CO concentration reduction approach, demonstrating the importance of fluid dynamics modeling. Schnapp et al. (2021) utilized 3D CFD and a phenomenological two-zone model to construct a simulation model for predicting original CO emissions from diesel engines, and the simulation results showed high accuracy for engines. In the case of the MSWI process, Manca et al. (Manca and Rovaglio, 2005) developed a numerical simulation model that demonstrated good agreement in online data of steam flow compared to the corresponding simulated values. Yang et al. (2012) used the CFD method to couple simulation and calculate coker flue gas, showing consistency between the excess air coefficient, flue gas outlet temperature, and process-side outlet pressure. However, there has been limited focus on constructing CO emission prediction AI models using virtual mechanism data generated by numerical simulation models. This presents a promising focus for future research and development.

Several studies have explored historical DD models for CO concentration prediction in different environments. Shakerkhatibi et al. (2015) predicted the urban environment using an artificial neural network and an evolutionary polynomial regression (EPR) model. Their findings highlighted the difficulty of overcoming the nonlinearity of input data with the EPR model, while the artificial neural network exhibited higher accuracy. Wang et al. (2020) employed a long short-term memory (LSTM) neural network (Hochreiter and Schmidhuber, 1997) to predict intersections, outperforming other models such as auto-regression and moving average (ARIMA), support vector machines (SVM), vector autoregressive (VAR), gated recurrent unit (GRU), and others. This study demonstrated that LSTM models show strong performance in modeling highly nonlinear data. Therefore, adopting LSTM models for historical DD CO emission modeling in the context of MSWI holds promise for addressing the complex and nonlinear nature of the process.

Research has indicated that ensemble learning achieves superior predictive performance by combining multiple learners, compared to using a single learner (Xu et al., 2022; Ma et al., 2023b). For example, Chuwang et al. (2023) proposed a passenger flow prediction model based on machine learning fusion, which employed the support vector regression (SVR) method as the final estimator. Li et al. (Li and Song, 2022) developed a stack-based ensemble learning model, utilizing the

## Page 3

Table 1  
MSW composition analysis.

| Items                  | Value | Unit |
|-----------------------|-------|------|
| Industrial analysis    |       |      |
| Moisture (ar)          | 38.48 | wt%  |
| Volatile (ar)         | 41.8  | wt%  |
| Fixed carbon (ar)     | 6.56  | wt%  |
| Ash (ar)              | 13.16 | wt%  |
| Elemental analysis     |       |      |
| C(daf)                | 64.31 | wt%  |
| H(daf)                | 9.91  | wt%  |
| N(daf)                | 24.93 | wt%  |
| S(daf)                | 0.51  | wt%  |
| O(daf)                | 0.34  | wt%  |

Table 2  
Equipment information of the incinerator and benchmark operation parameters of the studied MSWI process.

| Parameters                  | Value | Unit |
|-----------------------------|-------|------|
| Rated capacity             | 800   | t/d  |
| Actual capacity             | 624   | t/d  |
| Grate                     | 8     | m    |
| Length × Width             | 11 × 12.9 | m |
| Speed                      | 8     | m/h  |
| Primary airflow            | 65400 | Nm³/h |
| Secondary airflow          | 7500  | Nm³/h |
| Primary airflow temperature | 200   | °C   |
| Primary airflow distribution | 24.31, 43.35, 19.27, 13.07 | % |

linear regression (LR) model as the meta-learner, to predict the compressive strength of rice husk ash concrete. Similarly, Cui et al. (2021) used LR as a meta-learner to predict octane loss of gasoline, which surpasses individual models in terms of accuracy and stability. Zhang et al. (2023) created a fusion model, with least absolute shrinkage and selection operator (LASSO) regression as the meta-learner, to predict the axial loading capacity of steel-reinforced concrete columns. Their findings indicate that the model's accuracy outperforms that of individual models and the voting fusion model. The existing methods highlight the significance of employing ensemble modeling strategies that align with the characteristics of MSWI processes.

The aim of this study was to predict the concentration of CO emission at chimney of the MSWI process. This study introduced a novel heterogeneous ensemble prediction model, proposing a hybrid approach incorporating virtual and real data. Initially, the virtual mechanism data is obtained by utilizing a simulation mechanism model, which is established through a coupled numerical simulation of FLIC (Yang et al., 2003) and Aspen Plus (Atsonios et al., 2015) software. The coupled numerical simulation model combines FLIC for simulating the solid phase combustion process of MSW, and Aspen Plus for simulating the gas phase process of MSWI. Subsequently, the linear regression decision tree (LRDT) algorithm is applied to construct the mechanism mapping model. Following this, the real process DD model is formulated utilizing the LSTM neural network algorithm. Finally, in the offline training verification phase, the heterogeneous models were combined using an inequality-constrained random weighted neural network (CIRWNN) after aligning virtual and real samples representing operating conditions based on the k-nearest neighbor (KNN) approach. In the online testing verification stage, CO online prediction was achieved by ensemble the LRDT-based mechanism mapping model and the LSTM-based historical data-driven model. This approach was validated through an industrial case study of MSWI in Beijing.

The novities of this studies are as follows: 1) Proposal of a heterogeneously ensemble modeling strategy based on MD and DD fusion for CO emission modeling in the MSWI process; 2) Introduction of multi-condition virtual mechanism data generated by coupled numerical simulation software and orthogonal experiment to establish a highly interpretable CO emission MD model; 3) Development of a strategy for balancing MD and DD modeling samples based on the KNN algorithm in the offline training verification phase; 4) Utilization of CIRWNN to fuse MD and DD models with different data generation mechanisms and model construction algorithms.

2. Materials and modelling

2.1. MSWI process description for CO emission

2.1.1. CO production description of MSWI process and its relation to DXN

The MSWI process flow is shown in Fig. 1.

MSWI encompasses several key stages, including solid waste storage and transportation, solid waste incineration, heat recovery boiler, steam electric power, flue gas cleaning, and flue gas emission. The process stages occurring in the MSWI are as follows. 1) The moisture-rich MSW undergoes fermentation in a deposit pool for about one week. After preliminary dehydration, it is fed into the hopper using a grabber and then conveyed to the incinerator via a feeder. 2) Through a series of interrelated processes involving solid, gas (including CO), and liquid elements, as well as the heat flow, the MSW undergoes combustion and is converted into gaseous phase, including CO, and residual ash, occurring during the drying, burning, and burnout phases. 3) The high-temperature flue gas produced by the furnace is cooled as it traverses the water cooling wall. 4) Flue gas purification is achieved through the utilization of a selective non-catalytic reduction (SNCR) system, deacidification process, and the adsorption of activated carbon and bag filters. 5) Following purification, the flue gas, designated as G2, is propelled by the induced draft fan, directed to the chimney, and eventually released into the atmosphere. This emitted flue gas, referred to as G3, contains DXN, CO, HCL, SO₂, NOx, and other substances, which are of current environmental concern (Tang et al., 2023). In this article, the focus is on modeling the CO emission concentration in the chimney.

Studies have shown that CO in G3 is directly related to DXN emission concentration (Qiao et al., 2020). It can be used as a useful indicator to characterize DXN emission concentration. Hasberg et al. (1989) given the mapping relationship between DXN and CO is as follows,

$$\rho_{\text{DXN}} = \left( \frac{\rho_{\text{CO}}}{k_{\text{CO}}} \right)^2$$  (1)

where $\rho_{\text{DXN}}$ represents DXN concentration, $\rho_{\text{CO}}$ denotes CO concentration, and $k_{\text{CO}}$ is a constant.

Chang et al. (Chang and Huang, 1995) showed that when the oxygen content in flue gas is 7%, DXN concentration is linearly mapped with combustion temperature and CO concentration, which can be expressed as:

$$\begin{align*}
\rho_{\text{DXN}} &= -423.6119 + 0.0288\rho_{\text{Flow}} + 2.6141\rho_{\text{CO}} \\
&\quad + 505.6183\rho_{\text{ESP}} - 68.1576\rho_{\text{Dry}} \\
&\quad \rho_{\text{DXN}}^2 = 148.9954 + 2.2666\rho_{\text{CO}} - 0.1565\rho_{\text{HCl}} \\
&\quad + 445.3134\rho_{\text{ESP}} \\
&\quad \rho_{\text{DXN}}^3 = -1.2271 + 0.0101\rho_{\text{Temps}} + 0.0014\rho_{\text{CO}}
\end{align*}$$  (2)

where $\rho_{\text{DXN}}^1$, $\rho_{\text{DXN}}^2$, and $\rho_{\text{DXN}}^3$ are respectively the quality of DXN in water-wall incinerators, modular incinerators, and waste-derived fuel incinerators; $\rho_{\text{Flow}}$ is the flue gas flow rate in the flue; $\rho_{\text{HCl}}$ denotes HCl emission concentration; the boil variables $\rho_{\text{ESP}}$ and $\rho_{\text{Flow}}$ are set to 1 when a bag filter or material recycling is running in the MSWI process; and $\rho_{\text{Temps}}$ is the temperature of the chimney.

The concentration of CO emissions in G3 flue gas serves as an indicator of combustion status and is directly correlated with DXN emissions. Given the strict control of CO emission concentrations at industrial sites, predicting CO emission could optimize control strategy and minimize pollution emissions from the MSWI process.

## Page 4

2.1.2. Material properties and benchmark operating conditions

Table 1 provides information about the composition of the MSW.

Industrial and elemental analyses serve as component parameters input into FLIC and are one of the factors in orthogonal experimental design.

Equipment information of the incinerator and benchmark operation parameters of the studied MSWI process are shown in Table 2.

The four values of the primary airflow distribution respectively refer to the percentage of the primary air volume in the drying section (1st primary airflow), burning-1 section (2nd primary airflow), burning-2 section (3rd primary airflow), and burnout section (4th primary airflow) in the total primary air volume.

The capacity, grate speed, and primary air volume are fundamental operational parameters used in the design of orthogonal experiments.

The historical CO data was collected from an MSWI plant, encompassing 186 process variables and one output variable (CO concentration), with a total sample number of 144. The data, representing a 12-h period, were averaged over 5-min intervals to obtain each sample.

In the studied MSWI plant, assuming that the total amount of MSW treated on that day is 754 tons, the empirical calculation method of lower heat value (LHV) is as follows:

\[
LHV = St \times 812.6 \tag{3}
\]

where \( St \) is steam production per ton of MSW, and the unit of \( LHV \) is MJ/kg.

2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.

## Page 5

to remove abnormal samples within a fixed time window. The MSW LHV, PA, and FC are then utilized as inputs to build the LRDt-based CO emission prediction model. During the online testing verification phase, the prediction \(\hat{y}_{\text{LRDT}}^{\text{CO}}\) was generated using the LRDt model with real LHV, PA, and FC serving as the inputs.

3) Real data driven model module based on LSTM. In the offline training verification phase, LSTM is employed to construct a CO emission prediction model using real historical data. The inputs for this model encompass temperature, pressure, flow, velocity, material consumption, conventional pollutant emission concentrations, and other relevant parameters. During the online testing verification phase, the prediction \(\hat{y}_{\text{LSTM}}^{\text{CO}}\) was derived from the LSTM model using the same dataset as in the offline verification phase.

4) Heterogeneous ensemble module. In the offline training verification phase, this module selects the predicted CO value \(\hat{y}_{\text{LRDT}}^{\text{CO}}\) and the true CO value \(y^{\text{PD}}\) in terms of sample similarity, and the model prediction value \(\hat{y}_{\text{LRDT-KNN}}^{\text{CO}}\) and \(\hat{y}_{\text{LSTM}}^{\text{CO}}\) are fused. During the online testing verification phase, the model prediction value \(\hat{y}_{\text{LRDT}}^{\text{CO}}\) and \(\hat{y}_{\text{LSTM}}^{\text{CO}}\) are fused.

2.3. Algorithm implementation

2.3.1. Multi-condition virtual mechanism data generation module

The fluctuating composition of MSW and the unclear reaction mechanism of the combustion process pose challenges to the establishment of accurate mechanistic models (Chen et al., 2023a). To address this issue, numerical simulation modeling techniques such as the coupling of FLIC and Aspen Plus software have been employed to simulate the combustion status of the MSWI process. FLIC is utilized to simulate the solid phase combustion, representing the reaction mechanism of MSW burning on the grate, while Aspen Plus is employed to simulate the gas phase, which encompasses the chemical reaction process of gaseous substances.

The MSW combustion process model mainly includes two parts: the basic conservation equation and the MSW combustion rate equation. The former includes mass continuity, momentum, and energy, which describes the transmission and transformation of matter and energy in the combustion process. The later is composed of four different processes, namely water evaporation, volatiles release, volatiles combustion, and coke combustion. The modeling process is described below.

In the basic conservation Equation, MSW is assumed to be a porous medium. A reaction occurs between a gas and a solid, accompanied by an exchange of heat and mass. The mass continuity Equation of MSW combustion can be expressed as:

\[\frac{\partial (\rho_g \varphi)}{\partial t} + \nabla \cdot (\rho_g \varphi (V_g - V_B)) = S_{s,g} \quad (4)\]

\[\frac{\partial \rho_{sb}}{\partial t} + \nabla \cdot (\rho_{sb} (V_s - V_B)) = S_s \quad (5)\]

where \(\rho_g\) is the gas density; \(\varphi\) is the bed void rate; \(V_g\) and \(V_s\) are the velocity of gas and solid particles respectively; \(V_B\) denotes the velocity at the moving boundary; \(S_{s,g}\) is the rate of solid converted to gas; \(\rho_{sb}\) is the density of the porous medium; \(S_s\) represents the mass source term.

The density of porous media \(\rho_{sb}\) can be obtained by the following formula:

\[\rho_{sb} = \rho_s (1 - \varphi) \quad (6)\]

where \(\rho_s\) is the MSW density.

The momentum Equation for the combustion of porous media is:

\[\frac{\partial (\rho_g \varphi V_g)}{\partial t} + \nabla \cdot (\rho_g \varphi (V_g - V_B) V_g) = - \nabla p_g + F(v) \quad (7)\]

\[\frac{\partial (\rho_{sb} V_s)}{\partial t} + \nabla \cdot (\rho_{sb} (V_s - V_B) V_s) = - \nabla \cdot \sigma - \nabla \cdot \tau + \rho_{sb} g + A \quad (8)\]

where \(p_g\) is gas pressure; \(F(v)\) denotes the resistance of solid to fluid flow in a porous medium; \(\sigma\) and \(\tau\) are the normal stress tensors and tangential stress tensors in the bed, respectively; and \(A\) is random disturbances.

The energy Equation for the combustion of porous media is:

\[\frac{\partial (\rho_g \varphi H_g)}{\partial t} + \nabla \cdot (\rho_g \varphi (V_g - V_B) H_g) = \nabla \cdot (\lambda_s \nabla T_g) + S_{s} h_s (T_s - T_g) + Q_h \quad (9)\]

\[\frac{\partial (\rho_{sb} H_s)}{\partial t} + \nabla \cdot (\rho_{sb} (V_s - V_B) H_s) = \nabla \cdot (\lambda_s \nabla T_s) - S_{s} h_s (T_s - T_g) + \nabla \cdot q_t + Q_{sh} \quad (10)\]

where \(H_g\) and \(H_s\) are gas enthalpy and solid enthalpy respectively; \(\lambda_g\) is the thermal diffusion coefficient; \(T_g\) and \(T_s\) are gas temperature and solid temperature respectively; \(S_{s}\) denotes the surface area of particles; \(h_s\) is the convective heat transfer coefficient; \(Q_h\) represents heat gain or loss of gas; \(\lambda_s\) is the effective thermal conductivity, which is obtained by \(\lambda_{s0}\) adding the thermal conductivity of the material and the heat transfer mechanism caused by the random movement of particles \(\lambda_{sm}\); \(q_t\) is the radiant heat flux; and \(Q_{sh}\) denotes the solid phase heat source term. The calculation formula \(\lambda_g\) is:

\[\lambda_g = \lambda_0 + 0.5 d_p V_g \rho_g C_{pg} \quad (11)\]

where \(\lambda_0\) is the effective thermal diffusion coefficient, \(d_p\) denotes the particle diameter, \(C_{pg}\) represents the heat capacity of the gas mixture.

In addition, the basic conservation model also includes component transport equations and radiative heat transfer equations. These equations play a crucial role in describing the conservation of matter and energy within the system. For more detailed information, please refer to (Yang et al., 2007) for further details.

The combustion rate of MSW characterizes the state of the grate MSW at four different positions: drying, burning-1, burning-2, and burnout. The evaporation rate of water can be expressed as:

\[
\begin{cases}
R_{evp} = S_h (C_{ws} - C_{wg}), T_s < 100^\circ \text{C} \\
R_{evp} = Q_{cr} / H_{evp}, T_s = 100^\circ \text{C}
\end{cases} \quad (12)
\]

where \(R_{evp}\) is the water evaporation reaction rate; \(h_s\) represents the convection mass transfer coefficient; \(C_{ws}\) and \(C_{ws}\) are the concentration of solid and gas phase water, respectively; \(H_{evp}\) is the heat of solid water evaporation; \(Q_{cr}\) denotes the heat absorbed by the solid by convection and radiation heat transfer, which can be further expressed as:

\[
Q_{cr} = S_h (h_s (T_s - T_r) + \epsilon_s \sigma_s (T_{sw}^4 - T_s^4)) \quad (13)
\]

where \(S_h\) is the particle surface area, \(\epsilon_s\) denotes the solid emissivity, \(\sigma_b\) represents the Boltzmann radiation constant, and \(T_{env}\) is the ambient temperature.

In the furnace, there are two main processes, including the release of volatiles and combustion. First, we assume that the gaseous product released consists of hydrocarbons (\(C_{m}H_n\)), CO, \(CO_2\), \(H_2O\), and carbon, which is as follows:

\[
\text{MSW} \rightarrow \text{Volatile}(C_{m}H_n, CO, CO_2, H_2O) + \text{Char} \quad (14)
\]

The combustion reaction of volatiles in MSW, when they mix with the surrounding air, can be represented by a generalized equation:

\[
\begin{cases}
C_{m}H_n + (m/2 + n/4)O_2 \rightarrow mCO + n/2H_2O \\
CO + 1/2O_2 \rightarrow CO_2
\end{cases} \quad (15)
\]

Coke is formed after the volatilization and release of MSW particles. The main products of coke gasification are CO and \(CO_2\), which can be expressed as follows:

\[
C(s) + \alpha O_2 \rightarrow 2(1 - \alpha)CO + (2\alpha - 1)CO_2 \quad (16)
\]

## Page 6

Fig. 3. Aspen Plus model diagram.

Table 3
Pseudo-code of the off-line training verification phase.

| Model input: | \(X^{\text{MD}}, X^{\text{PD}}\) |
|--------------|---------------------|
| Model output: | \(\tilde{Y}_{\text{CRWNN}}^{\text{CO}}\) |

Step 1: \(X^{\text{MD}}\) is standardized; Step 2: Minimum sample number and regular term coefficient are set; Step 3: Height of the tree is set, splitting feature and splitting position of the tree are initialized, coordinates of the cutting points are set and the best cutting point is selected; Step 4: if Number of data samples > Minimum number of samples Step 5: Minimum number of samples = minimum number of samples for segmentation; Step 6: Initial error is calculated; Step 7: Best position and best value are found; Step 8: if sweet spot \(\neq 0\) Step 9: Dataset is cut into left and right subsets; Step 10: end Step 11: else sweet spot = 0 Step 12: The weight matrix is updated (Eqs. (22)–(26)); Step 13: end Step 14: else only the minimum number of samples Step 15: No more segmentation, the weight matrix is updated (Eqs. (22)–(26)); Step 16: end Step 17: MISO LRTD model \(f_{\text{LRTD}}(\cdot)\) is generated; Step 18: \(X^{\text{MD}}\) is fed into model \(f_{\text{LRTD}}(\cdot)\), and \(\tilde{Y}_{\text{LRTD}}^{\text{CO}}\) is obtained; Step 19: For \(n = 1 \cdot N^{\text{PD}}\) Step 20: Distance from \(\tilde{Y}_{\text{LRTD}}^{\text{CO}}\) to the \(n\)th sample of each center \(y^{\text{CO}}\) is calculated; Step 21: \(k\) points with the smallest distance are selected; Step 22: Mean of the \(k\) points is calculated, and as the new sample; Step 23: \(n = n+1\); Step 24: End Step 25: \(\tilde{Y}_{\text{LRTD}}^{\text{CO}}\) is obtained; Step 26: \(X^{\text{PD}}\) is standardized; Step 27: Training times, learning rate, and dropout rate are set; Step 28: For \(n = 1 \cdot N^{\text{PD}}\) Step 29: \(f_{\text{out}}^{\text{out}}, f_{\text{out}}^{\text{in}}, \theta_{n}, \bar{c}_{n}\), and \(c_{n}\) are calculated (Eqs. (28)–(34)); Step 30: \(h_{n}\) and \(\tilde{Y}_{n}\) are calculated (Eqs. (35) and (36)); Step 31: \(W_{o}\) is updated (Eqs. (38)–(41)), and \(U_{t}, U_{i}, U_{c}, U_{o}, W_{t}, W_{i}, W_{c}, W_{\text{out}}, b_{t}, b_{i}, b_{c}\), and \(b_{o}\) are updated in the same way. End Step 32: Model \(f_{\text{LSTM}}(\cdot)\) is generated; Step 33: \(X^{\text{PD}}\) is fed into model \(f_{\text{LSTM}}(\cdot)\), and \(\tilde{Y}_{\text{LSTM}}^{\text{CO}}\) is obtained; Step 34: Enter \(\tilde{Y}_{\text{LRTD}}^{\text{CO}}\) and \(\tilde{Y}_{\text{LSTM}}^{\text{CO}}\); Step 35: \(\theta_{\text{in}}\) and \(b\) are randomly generated; Step 36: \(\tilde{Y}_{\text{CRWNN}}^{\text{CO}}\) is calculated (Eq. (46)); Step 37: \(\theta_{\text{out}}\) is calculated (Eq. (47)); Step 38: Satisfactory learning accuracy is achieved (Eqs. (48) and (49)); Step 39: Model \(f_{\text{CRWNN}}(\cdot)\) is generated; Step 40: \(\tilde{Y}_{\text{CRWNN}}^{\text{CO}}\) is obtained.

Fig. 4. Structure diagram of MISO LRTD Model.

Fig. 5. LSTM structure diagram.

where \(\alpha\) is the normal number in the range of 0.5–1. Therefore, the solid phase combustion model is obtained. Then, the components of the flue gas above the MSW bed are \(C_{\text{m}}H_{\text{n}}, CO, CO_{2}, O_{2}, H_{2}, H_{2}O\), and \(N_{2}\). In the numerical simulation model based on Aspen Plus, hydrocarbons are assumed to be \(CH_{4}\). In addition, the input concentration of

## Page 7

Table 4
Pseudo-code of the online testing verification phase.

| Model | \(X^{\text{MD}}, X^{\text{PD}}, f_{\text{LRDT}}(\cdot), f_{\text{LSTM}}(\cdot), f_{\text{CRWNN}}(\cdot)\) |
|-------|---------------------------------------------------------------|
| input: |                                                               |
| Model | \(y_{\text{CRWNN}}^{\text{CO}}\)                                 |
| output: |                                                               |
| Step 1: | \(X^{\text{MD}}\) is standardized;                                 |
| Step 2: | \(X^{\text{MD}}\) is fed into off-line verification phase model \(f_{\text{LRDT}}(\cdot)\), and \(y_{\text{LRDT}}^{\text{CO}}\) is obtained; |
| Step 3: | \(X^{\text{PD}}\) is standardized;                                 |
| Step 4: | \(X^{\text{PD}}\) is fed into off-line verification phase model \(f_{\text{LSTM}}(\cdot)\), and \(y_{\text{LSTM}}^{\text{CO}}\) is obtained; |
| Step 5: | \(y_{\text{LRDT}}^{\text{CO}}\) and \(y_{\text{LSTM}}^{\text{CO}}\) are fed into off-line verification phase model \(f_{\text{CRWNN}}(\cdot)\), and \(y_{\text{CRWNN}}^{\text{CO}}\) is obtained; |

Table 5
Parameters of the orthogonal experimental design.

| 10 factor 5 level | 5 factor 5 level |
|-------------------|-----------------|
| Parameter        | Factor Unit Level-1 Level-2 |
| Operation        | Gate speed m/h 7, 7.5, 8, 8.5, 9 -0.1 |
| parameter        | Feed t/h 24.2, 24.7 25.2 25.7 26.2 +0.1 |
|                | capacity 1st primary Nm³/ 16080, 16440, 16800, +1.8 |
|                | airflow h 17160, 17520 +3.2 |
|                | 2nd primary Nm³/ 28620, 29280, 29940, +3.2 |
|                | airflow h 30600, 31260 +1.4 |
|                | 3rd primary Nm³/ 12660, 12960, 13260, +1.4 |
|                | airflow h 13560, 13860 +1 |
|                | 4th primary Nm³/ 8640, 8820, 9000, 9180, +1 |
|                | airflow h 9360 |
| Microscopic parameters | Particle size mm 15, 20, 25, 30, 35 / |
|                | Particle 2e-6, 3e-6, 4e-6, 5e-6, / |
|                | mixing 6e-6 |
|                | factor |
| Component parameter | Moisture % 48, 49.75, 51.5, 53.25, 55 / |
|                | content |
|                | C:H:O rate % (58:7.5:33), (59:7.5:32), / |
|                | (60:7.5:31), (61:7.5:30), (62:7.5:29) |

Aspen Plus is inverted from the \(\text{SO}_2\), \(\text{NO}_x\), and \(\text{HCl}\). For gas phase reactions, the flow chart of the Aspen Plus model is shown in Fig. 3.

The gas (steam 1) generated through the solid-phase combustion of FLIC is mixed with preheated secondary air (steam 3) and introduced into the furnace to initiate the gas-phase combustion reaction. The specific reaction processes are described in detail as follows:

\[
\begin{align*}
\frac{\text{CH}_4 + 2\text{O}_2 = \text{CO}_2 + 2\text{H}_2\text{O}}{\text{2CO} + \text{O}_2 = 2\text{CO}_2} & \quad (17) \\
2\text{H}_2 + \text{O}_2 = 2\text{H}_2\text{O}
\end{align*}
\]

At the furnace outlet, the flue gas is first treated with SNCR. The reaction temperature range is \(850-1150 \, ^\circ\text{C}\). The detail is as follows:

\[
\begin{align*}
\frac{6\text{NO}_2 + 8\text{NH}_3 = 7\text{N}_2 + 12\text{H}_2\text{O}}{\text{4NO} + 4\text{NH}_3 + \text{O}_2 = 4\text{N}_2 + 6\text{H}_2\text{O}} & \quad (18)
\end{align*}
\]

In the heat transfer stage, the flue gas undergoes a series of processes as it passes through the superheater, evaporator, and economizer, resulting in a temperature decrease to \(200 \, ^\circ\text{C}\). Subsequently, the flue gas (referred to as steam 10) is directed into the desulfurization device to eliminate acidic compounds such as \(\text{SO}_x\) and \(\text{HCl}\). The specific reaction process involved in this desulfurization procedure is detailed as follows:

\[
\begin{align*}
x^{\text{AB}} & > x^{\text{UB}} = 2.5\text{Q}_{3/4}(x) - 1.5\text{Q}_{1/4}(x) \\
x^{\text{AB}} & < x^{\text{UB}} = 2.5\text{Q}_{1/4}(x) - 1.5\text{Q}_{3/4}(x)
\end{align*}
\]

a) Temperature of solid phase on the grate bed

b) Temperature of the gas phase in the grate bed

Fig. 6. Combustion results in the grate bed based on r benchmark operator conditions.

\[
\begin{align*}
\text{SO}_2 + \text{Ca(OH)}_2 &= \text{CaSO}_3 + \text{H}_2\text{O} \\
\text{SO}_3 + \text{Ca(OH)}_2 &= \text{CaSO}_4 + \text{H}_2\text{O} \\
2\text{HCl} + \text{Ca(OH)}_2 &= \text{CaCl}_2 + \text{H}_2\text{O}
\end{align*}
\]

Following the desulfurization process, activated carbon (steam 15) is introduced into the flue gas pipe to adsorb heavy metals and DXN. Subsequently, the treated flue gas enters the bag filter for further purification. Ultimately, the purified flue gas is released into the atmosphere through the chimney.

Based on the solid-gas coupling mechanism model, an orthogonal experimental design is employed to acquire multi-condition virtual mechanism data (Chen et al., 2023b). This design encompasses six operating parameters (FC, grate speed, 1st primary airflow, 2nd primary airflow, 3rd primary airflow, and 4th primary airflow), two-component parameters (moisture content, CHO element ratio), and two micro-parameters (particle size, particle mixing coefficient), resulting in a total of 10 factors for orthogonal testing. Each factor is assigned 5 levels, culminating in a 5-level orthogonal test design comprising 10 factors and yielding 49 operating conditions. To expand the coverage of mechanism data across additional operating conditions, a 5-level orthogonal test design involving 6 factors is executed based on the initial 49 operating conditions, leading to a total of 42 operating conditions. Consequently, a comprehensive dataset comprising 2058 samples is obtained, encompassing 2058 operating conditions.

2.3.2. Mechanism mapping model module based on LRDT

The original multi-condition mechanism data are denoted as \(D_{\text{ORIG}}^{\text{MD}} \in \mathbb{R}^{2058 \times (11 \times 13)}\). We select \(\text{LHV}\), \(\text{PA}\), and \(\text{FC}\) as inputs and define \(\text{CO}\) as the output variable. Thus, the multi-conditional virtual mechanism data for modeling \(\text{CO}\) emission can be expressed as \(D^{\text{MD}} \in \mathbb{R}^{2058 \times (3 \times 1)}\).

The moving window QAF method is proposed to remove abnormal samples. The \(D^{\text{MD}}\) length and fixed sampling time window are denoted as \(T_{D^{\text{MD}}}\) and \(t_{\text{Wind}}\). The removal rules are as follows.

\[
\begin{align*}
x^{\text{AB}} & > x^{\text{UB}} = 2.5\text{Q}_{3/4}(x) - 1.5\text{Q}_{1/4}(x) \\
x^{\text{AB}} & < x^{\text{UB}} = 2.5\text{Q}_{1/4}(x) - 1.5\text{Q}_{3/4}(x)
\end{align*}
\]

## Page 8

where \( x^{AB} \) denotes abnormal data points, \( x^{UB} \) and \( x^{DB} \) are upper and lower boundaries respectively, \( Q_{1/4}(\cdot) \) and \( Q_{3/4}(\cdot) \) are the first and third quartiles respectively. Therefore, if the data point in the time window is greater than \( x^{UB} \) or less than \( x^{DB} \), the data point is considered an anomaly and then deleted. After the QAF process, the data are denoted as \( D_{2}^{MD} \in \mathbb{R}^{N_{2}^{MD} \times (3 \times 1)} \).

The multiple input single output (MISO) LRTD algorithm is an improved version of the classic CART method. Its structure is shown in Fig. 4.

Fig. 4 shows that LRTD consists of feature selection and linear regression. In which, \( x_{1}^{\text{nonleaf}}, x_{2}^{\text{nonleaf}}, \) and \( x_{3}^{\text{nonleaf}} \) represent the 1st, 2nd, and 3rd non-leaf nodes, \( t_{1}^{\text{leaf}} \) and \( t_{2}^{\text{leaf}} \) are the 1st and multi-output leaf nodes respectively, and \( \{x_{1}^{\text{nonleaf}}, x_{2}^{\text{nonleaf}}, \ldots, x_{3}^{\text{nonleaf}} \} \) is the feature set of the \((T/2)\) routing nodes.

We re-denoted the virtual mechanism data as \( D_{2}^{MD} = \{x_{1}^{MD}, y_{1}^{MD}\}_{i=1}^{N} \in \mathbb{R}^{N_{2}^{MD} \times (3 \times 1)} \). Among them, \( x_{1}^{MD} = [x_{1}^{MD}; x_{2}^{MD}; x_{3}^{MD}]^T \in \mathbb{R}^{1 \times 3} \). The specific learning process is as follows.

According to the features \( x_{1}^{\text{nonleaf}}, \) each non-leaf node divides the dataset \( D_{2}^{MD} \) into two sub-nodes such as the left node \( D_{2,\text{left}}^{MD} \) and the right node \( D_{2,\text{right}}^{MD} \). It is expressed as follows.

\[\begin{cases} 
D_{2,\text{left}}^{MD} : \{D_{2,\text{left}}^{MD} \in \mathbb{R}^{N_{2,\text{left}}^{LRT} \times (3 \times 1)} \mid x_{i}^{MD} \geq x_{1,\text{nonleaf}}^{MD} \} \\
D_{2,\text{right}}^{MD} : \{D_{2,\text{right}}^{MD} \in \mathbb{R}^{N_{2,\text{right}}^{LRT} \times (3 \times 1)} \mid x_{i}^{MD} < x_{1,\text{nonleaf}}^{MD} \} 
\end{cases} \quad (21)\]

where \( N_{2,\text{left}}^{LRT} \) and \( N_{2,\text{right}}^{LRT} \) represent the number of samples in \( D_{2,\text{left}}^{MD} \) and \( D_{2,\text{right}}^{MD} \), respectively; \( x_{i}^{MD} \) is the \( i \)th eigenvector; and \( x_{1,\text{nonleaf}}^{MD} \) is the value of the vector \( x_{i}^{MD} \).

To search for the best \( x_{1,\text{nonleaf}}^{MD} \), the single output of MSE can be expressed as:

\[
x_{1,\text{nonleaf}}^{MD} = \min L_{u}^{\text{MSE}}(n, i) = \varphi_{\text{MSE}}\left(D_{2,\text{left}}^{MD}\right) + \varphi_{\text{MSE}}\left(D_{2,\text{right}}^{MD}\right) = \left(\left(y_{\text{Left}}^{MD} - \bar{y}_{\text{Left}}^{MD}\right)I\left(x_{i} \in D_{2,\text{left}}^{MD}\right)\right)^2 + \left(\left(y_{\text{Right}}^{MD} - \bar{y}_{\text{Right}}^{MD}\right)I\left(x_{i} \in D_{2,\text{right}}^{MD}\right)\right)^2
\]

(22)

## Page 9

where \( L_u^{\text{MSE}}(n, i) \) represents the loss function value of MSE, and \((n, i)\) denotes the \( i \)th eigenvalue of the \( n \)th sample of the dataset of the \( u \)th iteration.

The inputs of the \( t \)th leaf node of MISO LRTD model are denoted as \( D_{t, \text{left}}^{\text{MD}} = \{ \text{Route}_{t, \text{left}}^{\text{MD}}, y_{t, \text{left}}^{\text{MD}} \} \in \mathbb{R}^{N_{\text{leaf}}^{\text{MD}} \times (M_{\text{leaf}}^{\text{MD}} + 1)} \). Therefore, the linear regression of the \( t \)th leaf node is expressed as,

\[
\hat{y}_{t, \text{leaf}}^{\text{MD}} = x_{t, \text{leaf}}^{\text{MD}} w_{t, \text{leaf}}^{\text{MD}}
\]  

(23)

where

\[
w_{t, \text{leaf}}^{\text{MD}} = \left( \left( x_{t, \text{leaf}}^{\text{MD}} \right)^T x_{t, \text{leaf}}^{\text{MD}} + \lambda I \right)^{-1} \left( x_{t, \text{leaf}}^{\text{MD}} \right)^T y_{t, \text{leaf}}^{\text{MD}}
\]  

(24)

Weights \( w_{t, \text{RDT}} \) is assigned to the LRTD model to improve the model performance. Iterative Tikhonov regularization is applied to obtain the weight solution,

\[
\begin{align*}
w_{t, \text{RDT}} &= w_{t, \text{RDT}}^{\text{p-1}} + \left( f_{t, \text{RDT}} (X^{\text{MD}}) \right)^T f_{t, \text{RDT}} (X^{\text{MD}}) + \lambda I \left( f_{t, \text{RDT}} (X^{\text{MD}}) \right)^T B^{\text{p-1}}, p = 1, 2, \dots \\
B^{\text{p-1}} &= C - f_{t, \text{RDT}} (X^{\text{MD}}) w_{t, \text{RDT}}^{\text{p}}
\end{align*}
\]  

(25)

where \( w_{t, \text{RDT}} \) is the weight vector and \( B \) is the residual vector. They are expressed as follows.

\[
\begin{align*}
w_{t, \text{RDT}}^{\text{p}} &= \theta \in \mathbb{R}^{p \times 1} \\
C &= B^0
\end{align*}
\]  

(26)

Finally, the CO prediction model based on virtual mechanism data using the MISO LRTD algorithm can be expressed as follows.

\[
\hat{y}_{t, \text{RDT}}^{\text{CO}} = f_{t, \text{RDT}} (X^{\text{MD}})
\]  

(27)

2.3.3. Real data driven model module based on LSTM

The high dimensional process data that collected from the distributed control system (DCS) can be expressed as \( X^{\text{PD}} = \{ x_1^{\text{PD}}, x_2^{\text{PD}}, \dots, x_{M^{\text{PD}}}^{\text{PD}} \} \in \mathbb{R}^{N^{\text{PD}} \times M^{\text{PD}}} \). The true value of CO emission concentration \( y^{\text{PD}} \in \mathbb{R}^{N^{\text{PD}} \times 1} \) was obtained by continuous emission monitoring system (CEMS) system. The high-dimensional historical real training data are denoted as \( D^{\text{PD}} = \{ X^{\text{PD}}, y^{\text{PD}} \} \in \mathbb{R}^{N^{\text{PD}} \times (M^{\text{PD}} + 1)} \). The LSTM (Ma et al., 2023b) structure used in this article is shown in Fig. 5.

In Fig. 5, \( X_n^{\text{PD}} \) denotes the \( n \)th sample input; \( h_{n-1} \) and \( c_{n-1} \) respectively indicate the \((n-1)\)th output of LSTM hidden layer and status information, which are also the input of the next sample; \( h_n \) and \( c_n \) represent the \( n \)th sample output of LSTM and status information, respectively.

At the time of the initial sample calculation, we set \( n = 1, h_{n-1} = 0 \). The specific process is shown as follows.

1) The empty set \( c_n \) is set as the memory unit. The forget gate \( f_n \) determines the ratio of the output value of the sample on \( c_n \) to this input. The forget gate output \( f_n^{\text{out}} \) is calculated as follows,

\[
f_n = \sigma (U_t \cdot h_{n-1} + W_t \cdot X_n^{\text{PD}} + b_t)
\]  

(28)

\[
f_n^{\text{out}} = f_n \odot c_n
\]  

(29)

where \( U_t \) and \( W_t \) correspond to the weights of \( h_{n-1} \) and \( X_n^{\text{PD}} \), respectively; \( b_t \) is bias; \( \sigma(\cdot) \) denotes the sigmoid activation function; and \( \odot \) is the Hadamard product.

2) The candidate value for calculating the current input state is \( \tilde{c}_n \), it can be expressed as follows,

\[
\tilde{c}_n = \tanh (U_c \cdot h_{n-1} + W_c \cdot X_n^{\text{PD}} + b_c)
\]  

(30)

where \( U_c \) and \( W_c \) correspond to the weights of \( h_{n-1} \) and \( X_n^{\text{PD}} \), separately; \( b_c \) is the bias; and \( \tanh(\cdot) \) represents the tanh activation function.

Table 6

Comparison results of different modeling methods based on virtual mechanism data.

| Method | Training set | Testing set |
|--------|-------------|-------------|
|        | \( R^2 \) | RMSE | MAE | \( R^2 \) | RMSE | MAE |
| BPNN   | 0.2820   | 4.3560 | 3.2960 | 0.2922   | 4.3177 | 3.2644 |
|        | ± 8.92E-03 | ± 8.19E-03 | ± 6.89E-03 | ± 9.51E-03 | ± 8.86E-03 | ± 7.24E-03 |
| RF      | 0.7115   | 2.7598 | 2.0644 | 0.5777   | 3.3342 | 2.4861 |
|        | ± 1.87E-03 | ± 4.15E-03 | ± 2.44E-03 | ± 3.85E-03 | ± 6.05E-03 | ± 3.09E-03 |
| CNN     | 0.7499   | 2.5721 | 1.9386 | 0.7538   | 2.5486 | 1.9218 |
|        | ± 7.55E-04 | ± 2.04E-04 | ± 1.81E-04 | ± 7.14E-04 | ± 1.95E-04 | ± 1.87E-04 |
| GRU     | 0.8525   | 1.9759 | 1.4108 | 0.8553   | 1.9541 | 1.4440 |
|        | ± 2.03E-04 | ± 9.06E-04 | ± 6.56E-04 | ± 1.96E-04 | ± 8.68E-04 | ± 5.74E-04 |
| BiLSTM | 0.8942   | 1.6749 | 1.1661 | 0.8870   | 1.7283 | 1.2555 |
|        | ± 1.79E-05 | ± 1.11E-05 | ± 7.11E-05 | ± 1.77E-05 | ± 1.03E-05 | ± 7.66E-05 |
| LSTM    | 0.8712   | 1.8481 | 1.2853 | 0.8730   | 1.8323 | 1.3155 |
|        | ± 3.28E-05 | ± 1.69E-05 | ± 9.59E-05 | ± 4.7E-05 | ± 2.36E-05 | ± 1.36E-05 |
| LRTD    | 0.9310   | 1.3529 | 0.7065 | 0.8962   | 1.6571 | 0.890

## Page 10

### Table 7
Comparison results of different modeling methods for real data.

| Method | Training set | Testing set |
|--------|--------------|-------------|
|        | \(R^2\)     | RMSE       | MAE       | \(R^2\) | RMSE       | MAE       |
| BPNN   | 0.9989 ± 1.89E-08 | 1.0403 ± 3.72E-03 | 0.3845 ± 1.09E-02 | -3.9433 ± 2.83E+01 | 49.8018 ± 6.52E+02 | 31.3221 ± 2.07E+02 |
| RF     | 0.7633 ± 1.01E-03 | 15.8181 ± 1.17E+00 | 7.72 ± 1.91E-01 | 0.1462 ± 2.90E-03 | 23.1689 ± 5.38E-01 | 13.5477 ± 4.11E-01 |
| CNN    | 0.7021 ± 1.55E-01 | 13.8636 ± 1.28E+02 | 8.1828 ± 3.41E+01 | 0.1022 ± 1.33E-02 | 23.7234 ± 2.30E+00 | 12.8680 ± 8.79E+00 |
| GRU    | 0.7903 ± 1.37E-03 | 14.8650 ± 1.72E+00 | 8.9406 ± 5.79E-01 | 0.0242 ± 1.01E-02 | 24.7497 ± 1.61E+00 | 14.5776 ± 1.37E+00 |
| BiLSTM | 0.9983 ± 2.20E-07 | 1.3201 ± 3.16E-02 | 0.9647 ± 1.21E-02 | 0.0491 ± 9.16E-04 | 24.4599 ± 1.51E-01 | 12.8484 ± 1.41E-01 |
| LRD     | 0.6611 ± 1.27E-32 | 18.9685 ± 2.08E-28 | 8.6497 ± 2.93E-29 | -0.0983±0E+00 | 26.2926±0E+00 | 14.4143 ± 5.22E-29 |
| LSTM   | 0.9957 ± 3.85E-06 | 2.0803 ± 1.81E-01 | 1.3767 ± 4.34E-02 | 0.1515 ± 2.73E-03 | 23.0979 ± 5.01E-01 | 10.7989 ± 2.92E-01 |

### Fig. 9. Prediction curves of different model based on virtual mechanism data.

## Page 11

### Table 8
Comparison results of different modeling methods for offline training verification phase.

| Method | Training set | Testing set |
|--------|--------------|-------------|
|        | \(R^2\) | RMSE | MAE | \(R^2\) | RMSE | MAE |
| SVR    | 0.9654 ± 5.49E-04 | 5.6627 ± 2.60E+00 | 3.1246 ± 2.69E+00 | 0.5046 ± 1.15E-02 | 19.2535 ± 4.72E+00 | 6.7339 ± 3.48E+00 |
| LASSO  | 0.9539 ± 2.04E-31 | 6.7902 ± 8.16E-31 | 3.4302 ± 1.84E-30 | 0.5588±0E+00 | 18.2808 ± 1.31E-29 | 6.1926 ± 3.26E-30 |
| LR     | 0.6638 ± 3.19E-31 | 18.3446 ± 5.22E-29 | 9.1785 ± 5.22E-29 | 0.7502 ± 3.19E-31 | 13.7549 ± 2.94E-29 | 9.4079 ± 1.31E-29 |
| CIRWNN | 0.7674 ± 1.68E-04 | 15.2526 ± 1.83E-01 | 5.8988 ± 1.40E-02 | 0.7599 ± 3.39E-05 | 13.4851 ± 2.65E-02 | 6.3871 ± 1.78E-02 |

### a) Training set

### b) Testing set

### Fig. 10. Prediction curves of different model based on real data.

## Page 12

Table 9  
Statistical results of the offline training verification phase.

| Method | Training set | Testing set |
|--------|--------------|-------------|
|        | \(R^2\) | RMSE | MAE | \(R^2\) | RMSE | MAE |
| LRTD   | 0.9310 ± 1.15E-31 | 1.3529 ± 4.59E-31 | 0.7065 ± 5.10E-32 | 0.8962 ± 3.19E-31 | 1.6571 ± 2.04E-31 | 0.8908 ± 5.10E-32 |
| LSTM   | 0.9957 ± 3.85E-06 | 2.0803 ± 1.81E-01 | 1.3767 ± 4.34E-02 | 0.1515 ± 2.73E-03 | 23.0979 ± 5.01E-01 | 10.7989 ± 2.92E-01 |
| Fusion model | 0.7674 ± 1.68E-04 | 15.2526 ± 1.83E-01 | 5.8988 ± 1.40E-02 | 0.7599 ± 3.39E-05 | 13.4851 ± 2.65E-02 | 6.3871 ± 1.78E-02 |

3) The input gate \(i_n\) which controls the proportion of the \(n\)th sample input stored to \(c_n\) is calculated. The input gate output \(i_n^{\text{out}}\) can be denoted as follows,

\[
i_n = \sigma(U_i \cdot h_{n-1} + W_i \cdot X_n^{\text{PD}} + b_i)
\]

(31)

\[
i_n^{\text{out}} = i_n \odot \tilde{c}_n
\]

(32)

where \(U_i\) and \(W_i\) correspond to the weights of \(h_{n-1}\) and \(X_n^{\text{PD}}\), respectively; and \(b_i\) is the bias.

4) The resulting value is stored in \(c_n\). It is shown as follows,

\[
c_n = f_n^{\text{out}} + i_n^{\text{out}}
\]

(33)

## Page 13

Table 10  
Comparison results of different modeling methods for online testing verification phase.  

| Method | Testing set | RMSE | MAE |
|--------|-------------|------|-----|
| SVR    | 0.0025±0E+00 | 25.0554±0E+00 | 12.7745±5.22E-29 |
| LASSO  | 0.1083±0E+00 | 23.6894±2.08E-28 | 12.2885±2.93E-29 |
| LR     | 0.1518±1.27E-32 | 23.1036±0E+00 | 18.8320±0E+00 |
| CIRWNN | 0.2585±3.18E-33 | 21.6025±0E+00 | 14.9334±2.94E-29 |

In addition, the first sample output \( c_n \) is \( \hat{r}_n^{\text{out}} \), i.e., \( c_n = \hat{r}_n^{\text{out}} \cdot \hat{r}_n = 0 \).

5) The \( n \)th sample \( h_n \) and the proportion of values stored in the output gate \( o_n \) control \( c_n \) are calculated. It can be denoted as follows,  

\[
o_n = \sigma(U_o \cdot h_{n-1} + W_o \cdot X_n^{\text{PD}} + b_o)
\]

\[
h_n = o_n \odot \tanh(c_n)
\]

where \( U_o \) and \( W_o \) correspond to the weights of \( h_{n-1} \) and \( X_n^{\text{PD}} \), respectively; and \( b_o \) is the bias.

6) The output value of the \( n \)th sample is calculated as \( \hat{y}_n \), it is shown as follows,  

\[
\hat{y}_n = \sigma(W_{\text{out}} \cdot h_n) = \sigma(\hat{y}_n^{\text{out}})
\]

where \( W_{\text{out}} \) is the weight corresponding to the hidden layer. Similarly, for the remaining sample input, the above process is looped.

## Page 14

operating conditions (sample numbers) for ensemble the mechanism mapping model and the real DD model.

At first, we randomly select \( I \) cluster as the initial centroid \(\{C_i\}_{i=1}^I\). Then, according to the weighted Euclidean distance between the sample and the centroid, it is shown as follows:

\[
C_i = C_i \cup \min \{d_n\}_{n=1}^N \\
= C_i \cup \min \left\{ \sqrt{\hat{y}_n^{\text{LRDT}} - C_i} \right\}_n^N
\]  

(42)

where \( C_i \) represents the \( i \)th center of mass, and \( \hat{y}_n^{\text{LRDT}} \) denotes the \( n \)th sample of \( \hat{y}^{\text{LRDT}} \).

The centroid of \( C_i \) is modified using the inter-class sample mean as follows,

\[
C_i = \frac{1}{N_{C_i}} \sum_{y_n^{\text{LRDT}} \in C_i} \hat{y}_n^{\text{LRDT}}
\]  

(43)

where \( N_{C_i} \) represents the number of the \( i \)th sample in the cluster.

Thus, Eq. (42) and (43) is used to reset the centroid cycle.

Finally, all centroids are obtained through the following conditions, which can be expressed as follows.

\[
\{C_i\}_i^I \leftarrow |R_{iter} - R_{iter-1}| \leq \delta^{\text{TS}}
\]  

(44)

where \( \delta^{\text{TS}} \) is the threshold of evaluation index \( R_{iter} \), \( iter \) represents the number of iterations.

We take the nearest neighbor sample \( \hat{y}_{KNN}^{\text{CO}} = [\hat{y}_{1KNN}^{\text{CO}}, \hat{y}_{2KNN}^{\text{CO}}, \dots; \hat{y}_{kKNN}^{\text{CO}}] \) and then take the mean value as the outputs,

\[
\hat{y}_{1KNN}^{\text{CO}} = \frac{\hat{y}_{1KNN}^{\text{CO}} + \hat{y}_{2KNN}^{\text{CO}} + \dots + \hat{y}_{kKNN}^{\text{CO}}}{k}
\]  

(45)

where \( k \) is a hyperparameter to decide the number of nearest neighbor samples.

In fusion sub-module based on CIRWNN, we take the outputs of MD model \( (\hat{y}_{1LDT}^{\text{CO}}, \hat{y}_{2LDT}^{\text{CO}}, \dots) \) and DD model \( (\hat{y}_{1LSTM}^{\text{CO}}(\cdot)) \) as inputs, and the true value of CO emission concentration \( y^{\text{CO}} \) as outputs. Then, the training dataset is denoted as \( D^{\text{FM}} = \{\hat{y}_{1LDT}^{\text{CO}}, \hat{y}_{2LDT}^{\text{CO}}, \dots, \hat{y}_{1LSTM}^{\text{CO}}, y^{\text{CO}}\} \in \mathbb{R}^{M^{\text{CO}} \times (2+1)} \).

CIRWNN is a single hidden layer feedforward neural network algorithm. Input weights \( \omega_{in} \) and offset values \( b \) are randomly generated for uniform distribution (usually set to \([- \mu, \mu]\) and \( \mu > 0 \)). We assume the system inputs as \( D^{\text{FM}} \in \mathbb{R}^{M^{\text{CO}} \times (2+1)} \) and the number of the hidden layer neuron as \( L - 1 \), the predicted output can be expressed as:

\[
\hat{y}_{CIRWNN}^{\text{CO}} = f_{CIRWNN}^{\text{CO}} \left( \left[ \hat{y}_{1LDT}^{\text{CO}}, \hat{y}_{2LDT}^{\text{CO}}, \dots, \hat{y}_{1LSTM}^{\text{CO}} \right] \right) = \sum_{i=1}^{L-1} \psi^i \left( H(\omega_{in}^i)^T + b^i \right) \omega_{out}^i
\]  

(46)

where \( f_{CIRWNN}^{\text{CO}}(\cdot) \) is the basic RWNM model with \( L - 1 \) hidden layer neurons; \( \psi(\cdot) \) represents the activation function; and \( \omega_{out} \) is the weight of \( L - 1 \) hidden layer neurons, which is obtained by using the least squares algorithm, as follows:

\[
\omega_{out} = \arg \min_{\omega_{out}} \frac{1}{2} \| \hat{y}_{CIRWNN}^{\text{CO}} - \Phi_{L-1}(H) \omega_{out} \|_2^2 \\
= (|\Phi_{L-1}(H)|^T \Phi_{L-1}(H))^{-1} |\Phi_{L-1}(H)|^T \hat{y}_{CIRWNN}^{\text{CO}}
\]  

(47)

where \( \Phi_{L-1}(\cdot) \) is the matrix of hidden layer output.

In the process of increment of hidden layer neurons, the constrained inequality is:

\[
\xi = \frac{\langle (e_{L-1}^{\text{CIRWNN}})^T, \Phi_L \rangle^2}{\langle \Phi_L^T, \Phi_L \rangle} = (1 - r - \gamma_L) \times \langle (e_{L-1}^{\text{CIRWNN}})^T, \Phi_L \rangle > 0
\]  

(48)

where \( \langle \cdot, \cdot \rangle \) represents the scalar product, \( r \) and \( \gamma_L \) are normal numbers.

### Table 11
Statistical results of the online testing verification data.

| Method | Testing set |
|--------|-------------|
|        | \( R^2 \) | RMSE | MAE |
| LRTD   | 0.2227 ± 2.86E-32 | 22.1187 ± 0E+00 | 16.9352 ± 5.22E-29 |
| LSTM   | 0.1515 ± 2.73E-03 | 23.0979 ± 5.01E-01 | 10.7989 ± 2.92E-01 |
| Fusion model | 0.2585 ± 3.18E-33 | 21.6025 ± 0E+00 | 14.9334 ± 2.94E-29 |

ped through. Then, the output \( \hat{y}_{LSTM}^{\text{CO}} \) can be denoted as follows,

\[
\hat{y}_{LSTM}^{\text{CO}} = \{\hat{y}_n^-, \hat{y}_{n+1}^-, \dots, \hat{y}_{n+N-1}^-\}
\]  

(37)

In the network parameter learning process, the loss function \( \epsilon \) is calculated as follows,

\[
\epsilon = \frac{1}{2} (y_n - \hat{y}_n^-)^2
\]  

(38)

where \( \epsilon \) represents the error of the feedback between \( \hat{y} \) and \( y \), \( y_n \) is the \( n \)th sample of \( y \), and \( \hat{y}_n^- \) is the predicted value of the \( n \)th sample output based on \( f_{LSTM}(\cdot) \). There are hidden states \( c_n \) and \( h_n \) in the LSTM parameter updating process. We define \( \delta_{c_n} = \frac{\partial \epsilon}{\partial c_n} \) and \( \delta_{h_n} = \frac{\partial \epsilon}{\partial h_n} \), which can be shown as follows,

\[
\delta_{c_n} = \delta_{h_n} \odot \omega_n \odot (1 - \tanh^2(c_n)) + \delta_{c_{n+1}} \odot f_{n+1} \\
\delta_{h_n} = W_{\omega_{out}} \odot \delta_{c_n} + U_1 \delta_{h_{n+1}} + U_1 \odot f_{n+1} + U_1 \odot \delta_{h_{n+1}}
\]  

(39)

Furthermore, the weights and biases of the forget, input, and output gates are computed. To illustrate the weight calculation of the output gate, the weight learning formula is expressed as follows:

\[
\Delta W_o = \theta_{\text{learning}} (\delta_{h_n} \odot \tanh(c_n) \odot \omega_n \odot (1 - \omega_n)) X^{\text{PD}}
\]  

(40)

Finally, the update weights procedure is shown as follows,

\[
W_{n+1}^{o+1} = W_{n}^{o+1} - \Delta W_{o}
\]  

(41)

where \( W_{n+1}^{o+1} \) is the updated output gate weight.

### 2.3.4. Heterogeneous ensemble module

(1) In the offline training verification phase

The sample selection model sub-module based on KNN is exclusively utilized in the offline training verification phase. The virtual mechanical data encompasses a more extensive

## Page 15

Table 12  
Hyperparameters and their setting ranges.

| Hyperparameter    | Radius |
|---------------------|---------|
| Minimum number of samples | 1:1:15  |
| Regularization parameter | 0.1:0.1:0.9 |
| Training times    | 50:5:500 |
| Learning rate    | 0.001:0.001:0.03 |
| dropout rate    | 0.1:0.1:0.9 |
| lambda    | 0.1:0.01:0.9 |
| k    | 1:1:20   |

When \( 0 < r < 1 \) and \( 0 < \gamma_L < 1 - r \) ( \(\lim_{L \to \infty} \gamma_L = 0 \)), \( e_{\text{LRWNN}}^{\text{IRWN}} \) and \( \Phi_L \) are calculated as follows,

\[
e_{\text{LRWNN}}^{\text{IRWN}} = y_{\text{CO}}^{\text{CO}} - f_{\text{LRWNN}}^{\text{L-1}} \left( \left[ y_{\text{LRWNN}}^{\text{CO}} \right]_{\text{STLM}} \right)
\]  

(49)

\[
\Phi_L = \left[ \phi^L \left( h^1 \left( \omega_{L1}^L \right)^T + b^L \right), \ldots, \phi^L \left( h^{\lambda_{\text{MD}}} \left( \omega_{L1}^L \right)^T + b^L \right) \right]^T
\]  

(50)

The new output of the hidden layer is \( \left[ \Phi_{L-1} (\cdot), \Phi_L (\cdot) \right] \), the output weight \( \omega_{\text{out}} \) is calculated using Eq. (47). Based on the above constraints,  

CIRWNN learns increments until the learning accuracy reaches a satisfactory level. Finally, the CIRWNN fusion model is obtained as follows:

\[
\tilde{y}_{\text{IRWNN}}^{\text{CO}} = f_{\text{IRWNN}} \left( \left[ \tilde{y}_{\text{LRDT}}^{\text{CO-KNN}}, \tilde{y}_{\text{LSTM}}^{\text{CO}} \right] \right) \in \mathbb{R}^{1 \times 1}
\]  

(51)

(2) In the online testing verification phase  

In the testing phase, the output of MD model \( f_{\text{LRDT}}^{\text{CO}} (\cdot) \) and DD model \( f_{\text{LSTM}}^{\text{CO}} (\cdot) \) is taken as input, and the final CIRWNN fusion model is as follows:

\[
\tilde{y}_{\text{IRWNN}}^{\text{CO}} = f_{\text{IRWNN}} \left( \left[ \tilde{y}_{\text{LRDT}}^{\text{CO-KNN}}, \tilde{y}_{\text{LSTM}}^{\text{CO}} \right] \right) \in \mathbb{R}^{1 \times 1}
\]  

(52)

2.4. Algorithm pseudo-code  

The pseudo-code of the proposed heterogeneous ensemble prediction model for the CO emission concentration modeling is shown in Tables 3 and 4.

## Page 16

a) Minimum number of samples  
b) Regularization parameter  
c) Training times  
d) Learning rate  
e) dropout rate  
f) lambda  
g) \( k \)  

Fig. 15. The relationship between the hyperparameter and \( R^2 \).

## Page 17

2.5. Evaluation indexes

The performance of the proposed method was evaluated using four estimation indices: the determination coefficient (R²), root mean square error (RMSE), mean absolute error (MAE), and explained variance (EV).

\[
R^2 = 1 - \frac{\sum_{n=1}^{N} (y_n - \hat{y}_n)^2}{\sum_{n=1}^{N} (y_n - \bar{y}_n)^2}
\]

(53)

\[
RMSE = \sqrt{\frac{1}{N-1} \sum_{n=1}^{N} (y_n - \hat{y}_n)^2}
\]

(54)

\[
MAE = \frac{1}{N} \sum_{n=1}^{N} |y_n - \hat{y}_n|
\]

(55)

\[
EV = 1 - \frac{\sum_{n=1}^{N} ((\hat{y} - y_n) - E(\hat{y} - y))^2}{\sum_{n=1}^{N} (y_n - E(y))^2}
\]

(56)

3. Results and discussion

3.1. Modeling results and discussion

3.1.1. Multi-condition virtual mechanism data generation model results

The operational, microstructural, and compositional parameters of the orthogonal experimental design are detailed in Table 5.

The multi-condition orthogonal experimental design consists of two parts. Firstly, it comprises 10 factors and 5 levels (49 cases). Secondly, an additional design involving 5 factors and 5 levels (42 cases) was implemented based on the operating parameters. After manual processing, a total of 1960 multi-condition mechanism data points \( D_{\text{Orig}}^{\text{MD}} \in \mathbb{R}^{1960 \times (11 \times 13)} \) were obtained.

Using the benchmark operating conditions as an example, Fig. 6 shows the solid phase temperature and gas phase temperature on the grate bed.

The initial bed height of the MSW inlet is 592 mm, and the residence time on the grate is 82 min, as depicted in Fig. 6. As the grate moves to the right, the mass and volume of the MSW gradually decrease until it burns into ash. In the center of the grate, the bed temperature reaches an extremely high level, with the maximum attainable temperature of the solid phase and the gas phase being 1122 K and 1332 K respectively. Subsequently, as the combustion process concludes, the temperature gradually decreases.

For the CO emission modeling data, the impact of the inputs (LHV, PA, and FC) on the output (CO) under multi-operating conditions is illustrated in Fig. 7.

Fig. 7 demonstrates that the influence of the inputs on the output is significant. However, outliers were observed among the 1960 samples from the three exit regions of FC and PA. Hence, QAF with a sampling window of 10 was applied to address these outliers, and results are presented in Fig. 8.

Fig. 8 illustrates the curves before and after the removal of CO data points. The significant elimination of outliers demonstrates the effectiveness of the QAF method. Following the removal of outliers, 1846 samples were obtained.

3.1.2. Mechanism mapping model results based on LRDT

The 1846 virtual mechanism data samples were divided into three equal sections, with the first two sections comprising the training set (1231 samples) and the last section serving as the testing set (615 samples). The hyperparameter settings for each method in this section are as follows: back propagation neural network (BPNN), iteration number is 1500, the convergence error is 0.001, the learning rate is 0.01, and the number of hidden layer neurons is \( 2M + 1 \); RF, the number of samples is 3, the selected feature is the number of roots of \( M \), and the number of trees is 40; convolutional neural networks (CNN), input layer is \( (M \times 1 \times 1) \), the convolutional layer is \( (3 \times 1; 1D) \), the pooling layer is \( (2 \times 1) \), the fully connected layer is 16, and the learning rate is 0.005; GRU, the number of hidden layer units is 128, the training times are 300, the learning rate is 0.001, and the learning decline factor is 0.1; Bi-directional LSTM (BiLSTM), the number of hidden layer units is 128, the number of training times is 300, the learning rate is 0.001, the learning drop factor is 0.1, and the dropout rate is 0.5; LRDT, the number of samples is 9, and the regular term is 0.2; LSTM, training times are 300, learning rate is 0.001, and dropout rate is 0.5. Each method was repeated 30 times, and the average value of the 30 repetitions was taken as the statistical result. The CO modeling performance are shown in Table 6, and the prediction curves are shown in Fig. 9.

Based on the findings presented in Tables 6 and 8, it is evident that RF, CNN, GRU, BiLSTM, LSTM, and LRDT outperform BPNN, suggesting that the BPNN model may not be well-suited for this dataset. Specifically, the LRDT method demonstrates superior performance compared to other models when evaluated on the testing set. This indicates that the predicted value can be accurately derived by applying linear regression with the feature information of leaf nodes. Among all the comparison methods, LRDT exhibits the best performance, achieving an \( R^2 \) value of 0.8962 and a variance of 3.19E-31. Furthermore, when considering the RMSE, MAE, and fitting curves, it becomes apparent that the LRDT method also delivers the most accurate fitting performance. As a result, the experiments validate the effectiveness of the proposed LRDT method.

3.1.3. Real data driven model results based on LSTM

The 144 real data samples were divided into three equal sections, with the first two sections comprising the training set (96 samples), and the last section serving as the testing set (48 samples). The hyperparameter settings for each method are as follows: LRDT with 10 samples and a regular term of 0.1; LSTM with 255 training times, a learning rate of 0.029, and a dropout rate of 0.3. Each method was repeated 30 times, and the average value of these 30 repetitions was used to derive the statistical results. The performance indicators for CO modeling are presented in Table 7, while the prediction curves are illustrated in Fig. 10.

Table 7 indicates that the \( R^2 \) values for the BPNN and LRDT methods are negative, suggesting that these models may not be suitable for this dataset. Conversely, analysis of the testing set shows that the LSTM method outperforms the other models. Furthermore, when considering the statistical indexes \( R^2 \), RMSE, MAE, and fitting curves, it becomes apparent that the LSTM method exhibits the strongest fitting performance. Thus, the experiments validate the effectiveness of the proposed method.

3.1.4. Heterogeneous ensemble module results

(1) In the offline training verification phase

The hyperparameter set for this phase is as follows: the sample selection sub-module utilizes KNN with a value of \( k \) is 5; SVR, kernel function is radial basis function (RBF), the iteration limit is 300; LASSO, lambda is 0.0001, the maximum iterations is 300; LR, the confidence interval is 95%; CIRWNN, the maximum number of hidden nodes is 100, the maximum number of candidates is 100, the batch size is 1, and the tolerance error is 0.68.

Each method was repeated 30 times, and the statistical results were obtained by averaging these 30 repetitions. The effectiveness of the fusion model is illustrated in Table 8 and Fig. 11.

Table 8 demonstrates that the training set of SVR and LASSO methods yield a satisfactory \( R^2 \) value, but their performance on the

## Page 18

testing set is poor, indicating their poor generalization performance. Conversely, LR and CIRWNN methods exhibit comparable results on both the training and testing sets. Among these models, CIRWNN method outperforms others. Furthermore, considering statistical indexes such as \(\mathrm{R}^2\), RMSE, MAE, and fitting curves, it is evident that the CIRWNN method exhibits the strongest fitting performance as a fusion model. The experimental results validate the effectiveness of the proposed method.

The effectiveness of the fusion model is illustrated in Table 9 and Fig. 12.

The results indicate that the \(\mathrm{R}^2\) for the training set is 0.7674 with a variance of 1.68E-04, while the \(\mathrm{R}^2\) for the testing set is 0.7599 with a variance of 3.39E-05. These findings suggest that the fusion of virtual mechanism data and real data confers certain advantages in high-accuracy prediction.

(2) In the online testing verification phase

At this stage, the comparison results for the online testing data is shown in Table 10 and Fig. 13.

As depicted in Table 10, the CIRWNN method exhibits an excellent effect as a fusion model, outperforms other models in performance. Additionally, for the fitting results of Fig. 13, it is evident that the CIRWNN method demonstrates the strongest fitting performance as a fusion model. The experimental results further confirm the effectiveness of this method.

In this phase, the effectiveness of the fusion model is demonstrated in Table 11 and Fig. 14.

The results indicate that the \(\mathrm{R}^2\) of the fusion model is 0.2585 with a variance of 3.18E-33, while the RMSE of the fusion model is 21.6025 and the MAE is 14.9334. These findings suggest that the ensemble of MD and DD models confers certain advantages for CO emission prediction.

3.2. Discussion on model hyperparameter

This section examines the sensitivity of the hyperparameters of the proposed method with respect to the \(\mathrm{R}^2\) index. The hyperparameters and their corresponding setting ranges are detailed in Table 12, while the relationship curves between these parameters and the \(\mathrm{R}^2\) index are shown in Fig. 15.

The analysis presented in Fig. 15 shows several key insights.

1) The minimum number of samples demonstrates an initial increase in \(\mathrm{R}^2\) for the training dataset, reaching a peak above 0.9, before gradually decreasing with further increments. The optimal value for this hyperparameter is identified as 9.

2) The model's performance diminishes as the regularization parameters increase, emphasizing the need for appropriate parameter selection. An optimal value of 0.2 is recommended.

3) The predictive performance of the model shows slight deterioration with an increase in the number of training times. The optimal setting for this parameter is identified as 255, resulting in the model achieving its best learning and generalization performance.

4) The model's performance exhibits unsteady changes with an increase in learning rate. A preferable selection is 0.029.

5) Generally, the dropout rate is maintained at values lower than 0.5, with both training and test accuracy fluctuating within a narrow range. The optimal value for this parameter is determined as 0.3.

6) As the lambda value increases, \(\mathrm{R}^2\) gradually decreases for the training dataset, while the testing set initially declines, then rises, and eventually stabilizes. The optimal value is found to be 0.68.

7) The increase in k results in minimal fluctuations in both training and testing accuracy. In this study, the optimal value for k is determined to be 5.

It is evident that different hyperparameters exert varying influences on the model's performance. From the perspective of global optimization selection, the best approach involves simultaneously optimizing the selection of these hyperparameters.

4. Conclusion

This article proposes a novel heterogeneous ensemble prediction model for CO emission concentration in the MSWI process. The model combines virtual mechanism data generated through coupled numerical simulation and orthogonal experimental design, as well as real data. The key contributions of this study include: 1) Introducing a method for generating multi-operating condition virtual mechanism data, specifically for modeling CO emission concentration. This is achieved by coupling numerical simulation model based on FLIC and ASPEN Plus, along with orthogonal experimental design. 2) Developing a CO emission prediction model based on LRDT, which utilizes the multi-operating condition virtual mechanism data. 3) Constructing a CO emission prediction model based on LSTM, driven by real historical data. 4) Proposing an offline heterogeneous ensemble model training strategy that incorporates a sample selection method based on KNN and a fusion model based on CIRWNN. The effectiveness of the proposed method is demonstrated using an industrial dataset. Through offline verification and online verification experiments, this paper shows that the fusion of mechanism data and actual process data has certain advantages for the prediction of actual process data. Future research should focus on detecting samples that can effectively represent concept drift caused by changes in operating conditions and implementing online updates to the prediction model. Thus, higher accuracy and superiority of prediction can be achieved. In terms application, we have constructed a hardware-in-loop laboratory platform of the MSWI process to validate the intelligent modeling, control and optimization algorithm. When the validation is completed, we will consider transplanting the isolation data collection module and the proposed CO heterogeneous ensemble prediction model module of such platform to an industrial site for the application.

CRediT authorship contribution statement

Runyu Zhang: Data curation, Investigation, Software, Visualization, Writing – original draft. Jian Tang: Conceptualization, Funding acquisition, Methodology, Writing – review & editing. Heng Xia: Conceptualization, Resources, Supervision, Visualization. Jiakun Chen: Resources, Software. Wen Yu: Formal analysis, Supervision, Visualization. Junfei Qiao: Funding acquisition, Investigation.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

Acknowledgements

This work was supported by National Natural Science Foundation of China(62073006, 62021003), Beijing Municipal Natural Science Foundation/Natural Science Foundation of Beijing Municipality (4212032), National Key Research and Development Program of China (2021ZD0112301, 2021ZD0112302).

References

Atsonios, K., Zeneli, M., Nikolopoulos, A., Nikolopoulos, N., Grammelis, P., Kakaras, E.K., 2015. Calcium looping process simulation based on an advanced thermodynamic model combined with CFD analysis. Fuel 153, 370–381. https://doi.org/10.1016/J.FUEL.2015.03.014.

## Page 19

Castelli, M., Clemente, F.M., Popović, A., Silva, S., Vanneschi, L., 2020. A machine learning approach to predict air quality in California. Complex. https://doi.org/10.1155/2020/8049504.  
Chang, N., Huang, S., 1995. Statistical modelling for the prediction and control of PCDDs and PCDFs emissions from municipal solid waste incinerators. Waste Manag. Res. 13, 379–400. https://doi.org/10.1177/0734242X9501300408.  
Chen, J., Tang, J., Xia, H., Yu, W., Qiao, J., 2023a. Modelling the furnace temperature field of a municipal solid waste incinerator using the numerical simulation and the deep forest regression algorithm. Fuel 347, 128511. https://doi.org/10.1016/j.fuel.2023.128511.  
Chen, J., Tang, J., Xia, H., Wang, T., Gao, B., 2023b. A non-manipulated variable analysis of solid-phase combustion in the furnace of municipal solid-waste incineration process based on the biorthogonal numerical-simulation experiment. Sustainability. https://doi.org/10.3390/su151914159.  
Chuwang, D.D., Chen, W., Zhong, M., 2023. Short-term urban rail transit passenger flow forecasting based on fusion model methods using univariate time series. Appl. Soft Comput. 147, 110740. https://doi.org/10.1016/j.asoc.2023.110740.  
Cui, S., Qiu, H., Wang, S., Wang, Y., 2021. Two-stage stacking heterogeneous ensemble learning method for gasoline octane number loss prediction. Appl. Soft Comput. 113, 107989. https://doi.org/10.1016/j.asoc.2021.107989.  
Guo, S., Ji, W., Wang, C., Song, T., Wang, J., 2023. Hydraulic-thermal coupling dynamic models based on mechanism and data-driven methods of the heating networks in integrated energy systems. Energy Convers. Manag. https://doi.org/10.1016/j.enconman.2023.117353.  
Hasberg, W., May, H.G., Dorn, I.H., 1989. Description of the residence-time behaviour and burnout of PCDD, PCDF and other higher chlorinated aromatic hydrocarbons in industrial waste incineration plants. Chemosphere 19, 565–571. https://doi.org/10.1016/0045-6535(89)90372-X.  
Hochreiter, S., Schmidhuber, J., 1997. Long short-term memory. Neural Comput. 9, 1735–1780. https://doi.org/10.1162/neco.1997.9.8.1735.  
Li, Q., Song, Z., 2022. Prediction of compressive strength of rice husk ash concrete based on stacking ensemble learning model. J. Clean. Prod. https://doi.org/10.1016/j.jclepro.2022.135279.  
Lu, S., Chai, T., 2020. Mesoscale particle size predictive model for operational optimal control of bauxite ore grinding process. IEEE Trans. Ind. Inf. 16, 7714–7721. https://doi.org/10.1109/TII.2020.2967067.  
Ma, X., Lv, X., Li, C., Li, K., 2023a. Accurate modelling of the scroll expander via a mechanism-incorporated data-driven method. Int. J. Refrig. https://doi.org/10.1016/j.ijrefrig.2023.09.005.  
Ma, H., Qin, P., Cui, Y.Y., Liu, R., Ke, P., Wang, F., Liu, L., 2023b. Prediction of multilayer Cr/CLC coatings degradation in deep-sea environments based on integrated mechanistic and machine learning models. Corrosion Sci. https://doi.org/10.1016/j.corsci.2023.111513.  
Manca, D., Rovaglio, M., 2005. Numerical modeling of a discontinuous incineration process with on-line validation. Ind. Eng. Chem. Res. 44, 3159–3177. https://doi.org/10.1021/IE0495473.  
Meng, Y., Yu, S., Zhang, J., Qin, J., Dong, Z., Lu, G., Pang, H.F., 2019. Hybrid modeling based on mechanistic and data-driven approaches for cane sugar crystallization. J. Food Eng. https://doi.org/10.1016/J.JFOODENG.2019.03.026.  
Qiao, J., Guo, Z., Tang, J., 2020. Dioxin emission concentration measurement approaches for municipal solid wastes in cineration process: a survey. Acta Autom. Sin. 46, 1063–1089. https://doi.org/10.16383/j.aa.cs190005.  
Ren, J., Liu, D., Wan, Y., 2021. Modeling and application of Czochralski silicon single crystal growth process using hybrid model of data-driven and mechanism-based methodologies. J. Process Control. https://doi.org/10.1016/j.jprocont.2021.06.002.  
Richard, D., Tom, M., Jang, J.H., Yun, S., Christofides, P.D., Morales-Guio, C.G., 2022. Quantifying transport and electrocatalytic reaction processes in a gastight rotating cylinder electrode reactor via integration of Computational Fluid Dynamics modeling and experiments. Electrochim. Acta. https://doi.org/10.1016/j.electacta.2022.141698.  
Schnapp, C., Yang, Q., Grill, M.D., Bargende, M., Wenig, M.O., 2021. A phenomenological carbon monoxide model for diesel engines. Engineering, Chemistry. https://doi.org/10.4271/2021-01-0375.  
Shakerkhatibi, M., Mohammadi, N., Benis, K.Z., Sarand, A.B., Fatehifar, E., Hashemi, A., 2015. Using ANN and EPR models to predict carbon monoxide concentrations in urban area of Tabriz. Environmental Health Engineering and Management Journal 2, 117–122.  
Sun, Q., Ge, Z., 2021. A survey on deep learning for data-driven soft sensors. IEEE Trans. Ind. Inf. 17, 5853–5866. https://doi.org/10.1109/TII.2021.3053128.  
Tang, J., Xia, H., Yu, W., Qiao, J., 2023. Research status and prospects of intelligent optimization control for municipal solid waste incineration process. Acta Autom. Sin. 49, 2019–2059. https://doi.org/10.16383/j.aa.cs220810.  
Wang, Y., Liu, P., Xu, C., Peng, C., Wu, J., 2020. A deep learning approach to real-time CO concentration prediction at signalized intersection. Atmos. Pollut. Res. 11, 1370–1378. https://doi.org/10.1016/j.apr.2020.05.007.  
Wu, Z., Chai, T., Wu, Y., 2014. A hybrid prediction model of energy consumption per ton for fused magnesia. Acta Autom. Sin. 39, 2002–2011. https://doi.org/10.3724/sp.j.1004.2013.02002.  
Wyper, P.F., Antiochos, S.K., DeVore, C.R., 2017. A universal model for solar eruptions. Nature 544, 452–455. https://doi.org/10.1038/nature22050.  
Xia, H., Tang, J., Qiao, J., Zhang, J., Yu, W., 2022. DF classification algorithm for constructing a small sample size of data-oriented DF regression model. Neural Comput. Appl. 34, 2785–2810. https://doi.org/10.1007/s00521-021-06809-7.  
Xia, H., Tang, J., Aljerf, L., Wang, T., Gao, B., Xu, Q., Wang, Q., Ukaogo, P.O., 2023. Assessment of PCDD/Fs formation and emission characteristics at a municipal solid waste incinerator for one year. The Science of the total environment, 163705. https://doi.org/10.1016/j.scitotenv.2023.163705.  
Xu, W., Tang, J., Xia, H., Qiao, J., 2022. Soft sensor of dioxin emission concentration based on Bagging semi-supervised deep forest regression. Chin. J. Sci. Instrum. 43, 251–259. https://doi.org/10.19650/j.cnki.cjsi.12209392.  
Yan, Z., Hui, J., Lv, J., Huisingh, D., Huang, J., Ding, K., Zhang, H., Liu, Q., 2023. A hybrid mechanism-based and data-driven approach to forecast energy

