## Page 1

Article

An Overview of Artificial Intelligence Application for Optimal Control of Municipal Solid Waste Incineration Process

Jian Tang \(^{1,2,*}\), Tianzheng Wang \(^{1,2}\), Heng Xia \(^{1,2}\) and Canlin Cui \(^{1,2}\)

\(^{1}\) Faculty of Information Technology, Beijing University of Technology, Beijing 100124, China; wangtz@emails.bjut.edu.cn (T.W.); xiaheng@emails.bjut.edu.cn (H.X.); cuicanlin@emails.bjut.edu.cn (C.C.)

\(^{2}\) Beijing Laboratory of Smart Environmental Protection, Beijing 100124, China

\(*\) Correspondence: freeflytang@bjut.edu.cn or freeflytang@126.com

Abstract: Artificial intelligence (AI) has found widespread application across diverse domains, including residential life and product manufacturing. Municipal solid waste incineration (MSWI) represents a significant avenue for realizing waste-to-energy (WTE) objectives, emphasizing resource reuse and sustainability. Theoretically, AI holds the potential to facilitate optimal control of the MSWI process in terms of achieving minimal pollution emissions and maximal energy efficiency. However, a noticeable shortage exists in the current research of the review literature concerning AI in the field of WTE, particularly MSWI, hindering a focused understanding of future development directions. Consequently, this study conducts an exhaustive survey of AI applications for optimal control, categorizing them into four fundamental aspects: modeling, control, optimization, and maintenance. Timeline diagrams depicting the evolution of AI technologies in the MSWI process are presented to offer an intuitive visual representation. Each category undergoes meticulous classification and description, elucidating the shortcomings and challenges inherent in current research. Furthermore, the study articulates the future development trajectory of AI applications within the four fundamental categories, underscoring the contribution it makes to the field of MSWI and WTE.

Keywords: municipal solid waste incineration; optimal control; artificial intelligence; modeling; control; optimization; maintenance

Citation: Tang, J.; Wang, T.; Xia, H.; Cui, C. An Overview of Artificial Intelligence Application for Optimal Control of Municipal Solid Waste Incineration Process. Sustainability 2024, 16, 2042. https://doi.org/10.3390/su16052042

Academic Editors: Isabella Pecorini and Khamphe Phoungthong

Received: 22 January 2024
Revised: 18 February 2024
Accepted: 26 February 2024
Published: 29 February 2024

Copyright: © 2024 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (https://creativecommons.org/licenses/by/4.0/).

1. Introduction

Artificial intelligence (AI) [1] has become extensively integrated across various industries, including metallurgy, petrochemicals, and energy, emerging as the primary catalyst for intelligent manufacturing [2–4]. This transition from the third industrial revolution, characterized by automation, is advancing into the fourth industrial revolution, commonly referred to as Industry 4.0 [5,6]. This evolution is marked by the seamless integration of AI technologies. In response to the imperatives of industrialization and automation, industrial sites deploy a multitude of sensors to gather diverse process data [7]. Concurrently, advancements in the Internet of things (IoT), cloud computing, and big data analytics significantly augment the capacity and possibility of integrating AI into industrial processes [8,9].

Presently, the global annual growth rate of municipal solid waste (MSW) has surged from 8% to 10% [10]. MSW incineration (MSWI) technology stands as a pivotal waste-to-energy (WTE) method, offering an effective solution to challenges related to environmental sustainability [11]. As a typical industrial process [12,13], MSWI achieves WTE through a sequence of stages, encompassing fermentation, combustion, heat exchange, and gas cleaning [2,14]. In the fermentation stage, numerous uncertain biological reactions take place. The combustion stage is characterized by high-temperature chemical reactions involving solid, gas, and liquid phases, driven by heat flow forces. The heat exchange stage facilitates the conversion of heat energy into mechanical energy and subsequently into electric energy. The flue gas cleaning

## Page 2

stage employs physical and chemical principles to eliminate toxic and harmful substances from the flue gas. In addition to meeting its energy requirements, the MSWI process provides various forms of energy, including electricity and heat [15]. Furthermore, it ensures a reduced risk of environmental pollution emissions. Studies indicate that the MSWI process achieves remarkable rates, with mass reduction reaching 70%, volume reduction at 90%, and energy recovery reaching 19% [16,17]. Developing countries recognize the substantial economic and environmental protection potential of this process [18,19].

After half a century of development, the MSWI control system has undergone a transformative shift towards a large-scale, integrated, and intelligent direction. This evolution is attributed to the integration of automation technology, computer technology, and advancements in incineration equipment and processes [3]. Currently, operational, under-construction, and proposed MSWI plants predominantly employ grate furnace incinerators, high-parameter boiler power generation equipment, and progressive cumulative flue gas cleaning processes. The overarching objective is to facilitate the low-carbon transformation of enterprises, thereby enhancing economic efficiency and competitiveness [20,21]. Nevertheless, the composition and generation of MSW are influenced by various uncertainties and regional factors, encompassing societal, economic, and environmental aspects [22]. The utilization of large-scale operational equipment further complicates the achievement of efficient and stable control of the MSWI process [23,24]. Therefore, the development of intelligent optimal control for the MSWI process, with AI assistance, is currently in progress. Figure 1 illustrates the annual number of studies related to AI applications in the MSWI process within the Web of Science (WoS) database. The data span from 1996 to 2023, and the keywords employed include “modeling”, “control”, “optimization”, and “maintenance”.

**Figure 1.** Number of annual publications of AI application for MSWI in the WoS.

Figure 1 illustrates a notable upswing in studies concentrating on the application of AI in MSWI in recent years. Notably, within this trend, modeling emerges as the predominant research direction, exhibiting a consistently increasing number of studies. The exploration of optimization has witnessed significant growth, particularly post-2021. In contrast, research on control and maintenance has maintained a relatively stable level, with studies on maintenance constituting a smaller proportion. Consequently, the investigation into the intelligent optimal control of the MSWI process, propelled by AI applications, is progressively evolving into a focal point of research.

## Page 3

The existing studies reveals a notable gap in the literature, as a comprehensive review of AI applications for intelligent optimal control of the MSWI process is currently absent. This study aims to systematically review the existing research in MSWI that incorporates AI techniques, intending to fill this gap. The contributions of this study are delineated as follows: (1) The review is undertaken from four key perspectives, namely modeling, control, optimization, and maintenance, with a specific focus on the intelligent control tasks of the MSWI process. The detailed summary of AI applications in these four aspects is crafted to provide valuable insights for researchers and practitioners. (2) A timeline map is incorporated to visually depict the evolution of various AI algorithms in the MSWI process, offering a clear representation of the AI application trends over time. (3) The review is intricately intertwined with the practical aspects of the MSWI process, and the applied AI algorithms are comprehensively discussed. Furthermore, the review identifies current challenges and proposes future directions, thereby contributing to the progression of AI applications in the field of MSWI.

The structure of this study is shown in Figure 2.

Figure 2. Structure of this study.

Section 2 introduces the literature review methodology, provides a detailed description of the MSWI process, and offers a brief overview of AI applications for optimal control. Subsequently, Sections 3–6 delve into the individual fields of AI application research, addressing modeling, control, optimization, and maintenance of the MSWI process. In Section 7, the focus shifts to an in-depth discussion of the prospects and outlook on AI applications within the MSWI process. Finally, Section 8 encapsulates the key findings and conclusions of this study.

2. Related Work

2.1. Methodology about the Literature Review

The literature reviewed in this study was systematically collected and processed from prominent scientific research databases, including WoS, Engineering Village, PubMed, and China National Knowledge Internet (CNKI). The retrieval time range spans from the establishment of each database to December 2023. Subsequently, the collected literature underwent a meticulous filtering process to exclude unrelated works. The refined literature was then categorized into four distinct sections based on AI applications in the MSWI process, namely modeling, control, optimization, and maintenance. Figure 3 illustrates the distribution of the literature across these four categories, providing an overview of the research landscape.

## Page 4

Figure 3 reveals a notable concentration of research in the areas of modeling and control, while comparatively fewer studies focus on the optimization of the MSWI process using AI technology. It is crucial to highlight that optimization plays a pivotal role in achieving the sustainable development of the MSWI process. Despite the current emphasis on modeling and control, future research endeavors should recognize and address the significance of optimization for the overall efficacy and sustainability of MSWI operations.

2.2. Description of MSWI Process in Terms of Optimal Control

Figure 4 depicts the process flow of the grate-type MSWI process in Beijing.

Figure 4. Process flow of an MSWI plant in Beijing. Note: Flue Gas1 denotes the flue gas at the furnace outlet. Flue Gas2 represents the flue gas at the inlet position of the induced draft fan. Flue Gas3 corresponds to the flue gas at the chimney outlet. Within the existing body of research, the predominant focus has been on Flue Gas1 and Flue Gas3.

## Page 5

Figure 4 provides an illustration of the MSWI process, which encompasses six distinct stages: solid waste fermentation, solid waste combustion, heat exchange, steam electric power, flue gas cleaning, and flue gas emission. The primary functions of each stage are outlined as follows:

(1) Solid-waste fermentation stage: Original MSW undergoes a 3–7 day biological fermentation in the MSW deposit pool to reduce water content that hinders combustion [29]. Following dehydration, the MSW achieves incineration readiness and is then transferred to the hopper before being pushed into the incinerator. This progression is facilitated by the feeder, marking the initiation of the solid waste combustion stage. The primary optimal control variable for this stage is the calorific value of the MSW.

(2) Solid waste combustion stage: During the solid waste combustion stage, the MSW transforms into high-temperature flue gas and solid residues through the coupled interaction of multiphases, including solid–gas–liquid, and multiple fields such as heat–flow–force. This stage is intricately divided into three substages: drying, burning, and burnout.

(a) Drying substage: The total moisture content of MSW on the dry grate, comprising both surface and internal moisture, profoundly influences its ignition. Surface moisture gradually evaporates as the furnace temperature increases, reaching complete evaporation at 100 °C. Concurrently, internal moisture precipitates and absorbs mass heat energy with a further rise in furnace temperature. Consequently, the total moisture content of MSW closely correlates with the calorific value, exerting a notable impact on the combustion status and overall working conditions of the entire process.

(b) Burning substage: From the ignition of MSW to intense luminescent heating, culminating in the conclusion of the oxidation reaction, the process involves robust oxidation, pyrolysis, and atomic group collision reactions. The strong oxidation reaction signifies the comprehensive reaction of the combustible components with oxygen. Concurrently, pyrolysis occurs under anaerobic or near anaerobic conditions, where thermal radiation energy disrupts or reorganizes the chemical bonds between the elements of carbon-containing polymer compounds. This leads to the precipitation of volatiles, subsequently oxidized. The atomic group collision reaction signifies the electronic energy transition of the atomic group, coupled with the rotation and vibration of the molecule, generating infrared thermal radiation, visible light, and ultraviolet light. This complex process ultimately shapes the flame. Hence, the reactions involved in the combustion process are intricate and variable, characterized by strong coupling between each other and the attributes of multireaction synchronous operation. Key manipulated variables for maintaining a stable combustion process include air volume and grate speed.

(c) Burnout substage: Following combustion, the residual combustible components in MSW predominantly consist of coke. Subsequently, due to the high temperature and the presence of primary air, the oxidation reaction of coke with \( \text{O}_2 \) takes place, along with the gasification reaction of coke with \( \text{CO}_2 \), water vapor, and other substances. Inert substances, including gaseous \( \text{CO}_2 \), \( \text{H}_2\text{O} \), and ash, gradually accumulate until all MSW on the grate transforms into ash. The combustion weakens until it is completely halted [30]. Consequently, this process is characterized by low flammability, heightened inert substances, a relatively high oxidant content, and a low reaction zone temperature. Extending the burnout substage typically proves effective in enhancing the thermal ignition reduction rate of MSW and improving the reduction level.

To ensure the decomposition and combustion of harmful substances in the flue gas, the “3T+E” principle is frequently employed [31]. This principle dictates that the furnace temperature should surpass 850 °C, the flue gas residence time must exceed 2 s, and the flue gas turbulence intensity and excess air coefficient should be maintained at appropriate

## Page 6

values. Key manipulated variables in this stage include the feed rate, grate speed, and air volume. The primary controlled variables encompass furnace temperature, flue gas oxygen content, steam flow, and combustion line.

(3) Heat exchange stage: The heat exchange stage unfolds in a series of sequential steps. Firstly, the high-temperature flue gas undergoes initial cooling through the water wall. Secondly, heat energy is effectively transferred to the boiler through a combination of radiation and convection, involving key components such as the superheater, evaporator, and economizer. Thirdly, within the boiler, the water undergoes a transformative process, turning into high-pressure superheated steam that enters the steam power generation stage. Finally, the flue gas temperature at the boiler outlet is fast reduced to 200 °C. Rigorous control of the cooling rate at this stage is essential. The primary manipulated variable is the boiler feed water volume, and the main controlled variable is the steam flow.

(4) Flue gas cleaning stage: The flue gas cleaning stage encompasses several crucial steps. Firstly, the selective noncatalytic reduction (SNCR) system initiates the removal of NOx at temperatures ranging from 850 °C to 1100 °C. Secondly, the semidry decaedification process effectively neutralizes acidic gases, including HCl, HF, SO₂, and heavy metals, through the injection of lime and water. Thirdly, activated carbon plays a pivotal role by adsorbing DXN and heavy metals present in the flue gas. Finally, the comprehensive purification process concludes as the particulate matter, neutralizing reactants, and adsorbates of activated carbon in the flue gas are systematically removed by the bag filter. The primary manipulated variables in this stage include the consumption of urea, activated carbon, lime, and other materials.

(5) Flue gas emission stage: In the flue gas emission stage, the discharged flue gas adheres to the national emission standards of diverse countries and is released into the atmosphere through the chimney, facilitated by the induced draft fan. Presently, environmental indicators of significant concern encompass pollutants such as particulate matter, NOx, SO₂, HCl, and CO.

2.3. AI in Modeling, Control, Optimization, and Maintenance of MSWI Process

Figure 5 illustrates the task function description of the MSWI process and its AI applications, covering modeling, control, optimization, and maintenance.

In this study, the application of AI concerning the task functions of the MSWI process is classified into modeling, control, optimization, and maintenance. The structure of the review is outlined as follows:

(1) Modeling: The AI application in the modeling of the MSWI process is subdivided into combustion process modeling and operational indices modeling. Combustion process modeling, elaborated in Section 3.1, focuses on data-driven modeling. Operational indices modeling is detailed in Section 3.2, covering environmental, product, and economic indices modeling.

(2) Control: The AI application in the control of the MSWI process is categorized into on-site control and off-site control. The review of existing research on on-site control is presented in Section 4.1, encompassing topics such as automatic combustion control, fuzzy rule control, and expert rule control. Research on off-site control is discussed in Section 4.2, covering PID parameter tuning and RBF neural network.

(3) Optimization: The AI application in the optimization of the MSWI process, focusing on manipulated and controlled variables, is predominantly discussed in Section 5. Particle swarm optimization (PSO) is highlighted as a significant algorithm in this field.

(4) Maintenance: The AI application in the maintenance of the MSWI process is categorized into three parts: recognition of flame status, qualitative detection of operational faults, and quantitative detection of operational faults. Recognition of flame status, utilizing random forest and deep forest classification, is introduced in Section 6.1. Qualitative detection of operational faults is discussed in Section 6.2, covering applications such as case-based reasoning, backpropagation neural network, and random

## Page 7

weight neural network. Quantitative detection of operational faults is presented in Section 6.3, including the application of principal component analysis (PCA) and partial least squares (PLS).

2.4. Development of AI Applications Research in the MSWI Process

To visually illustrate the relationship among development, method, and application, Figure 6 provides a timeline summarizing the evolution of AI algorithms and their applications in the MSWI field. The timeline includes the proposed years of the methods, the first application in the MSWI field, and subsequent method applications. AI algorithms are cat-

Figure 5. AI application in terms of the task function of the MSWI process.

## Page 8

egorized into four groups: machine learning, fuzzy logic, metaheuristic methods, and deep learning. It is important to note that only classic methods are presented in each category.

Figure 6 shows as follows:

(1) Machine learning stands out as a prominent AI method in the application of the MSWI process. Figure 6 provides a comprehensive summary of machine-learning applications, encompassing neural network (NN), support vector machine (SVM), PCA, and tree-based model (TM). Within this domain, NN methods represent the most popular direction. Firstly, NN exhibits robust learning capabilities, allowing its application in various tasks such as control, modeling, and maintenance. Secondly, the flexible structure of NN permits adaptations based on specific operational requirements and conditions. Despite the earlier proposals of TM and SVM methods, their application in the MSWI process did not realize until 2017. Additionally, PCA is employed for feature extraction in modeling and monitoring, but its practical applications are relatively limited.

(2) Fuzzy logic (FL) is a well-established method renowned for controlling complex process systems. Consequently, FL has found application in the MSWI process since 1989. FL emerged as one of the most popular control methods between 2003 and 2005, extending its application to maintenance and modeling in the MSWI process. However, research on FL has gradually diminished in recent years, likely influenced by the emergence of NN and other methods. In response to this trend, researchers have introduced the fuzzy neural network (FNN) method by seamlessly combining FL and NN.

(3) PSO is a form of evolutionary algorithm categorized under metaheuristic methods. These methods demonstrate proficiency in searching for optimal parameters for models and controllers of the MSWI process. However, the application scope of metaheuristic methods is constrained by factors such as randomness and time cost.

(4) Deep learning (DL) was developed in 2006, rendering it relatively more novel compared to other methods. The applications of the DL method in the MSWI process were concentrated in 2021 and 2022. It is anticipated to undergo rapid development in future studies.

Figure 6. Timeline of AI algorithms and their applications in the MSWI process.

## Page 9

3. AI Application Research in Modelling of MSWI Process

As a typical process industry, the MSWI process displays strong nonlinearity and coupling, involving numerous stages and variables. To precisely depict the AI application in the modeling of the MSWI process, this study categorizes it into two main areas: modeling for the combustion process and operational indices.

3.1. Modeling for Combustion Process

Typically, complex industrial processes use historical data to construct models for controlled objects, validating intelligent control algorithms [75-78]. This subsection is further divided into two parts, namely key controlled variables and auxiliary variables.

3.1.1. Key Controlled Variables

Key controlled variables in the combustion process encompass furnace temperature (FT), flue gas oxygen content (FGOC), steam flow (SF), and combustion line position (CLP), which refers to the position where the end of MSW becomes ash [79], et al.

(1) Multi-input single-output (MISO) modeling

FT is typically measured using a thermocouple, serving as a vital parameter to characterize the stability of the combustion status and directly influencing pollutant emissions [50,80]. The establishment of a controlled FT model is a crucial prerequisite for achieving stable control and validating algorithms [46,81]. Existing studies on data-driven models include multimodel intelligent combination [82], T-S fuzzy neural network [60], and least squares-support vector regression (LS-SVR) [57]. However, these studies mostly focused on a single operating condition within a narrow range, highlighting the need for improvement in their adaptability.

FGOC refers to the coefficient of excess air, which can characterize the combustion status to a certain extent [83]. Measuring points for FGOC are typically installed at the outlet of the waste heat boiler (Flue Gas1) and the chimney (Flue Gas3). Sun et al. [70] proposed a weighted PCA and an improved long short-term memory network (LSTM) strategy for constructing a prediction model at the Flue Gas3 location, but further improvement is needed in modeling accuracy.

SF determines the recovery efficiency of the waste heat boiler and the power generation of the steam turbine [67]. Studies on predicting models for SF include: Gianto-Massi et al. [46] adopted a radial basis function (RBF) neural network based on adaptive Kalman filter parameter updating. Sun et al. [32] used RBF based on the average influence value algorithm for feature selection. Yang et al. [84] employed the LSTM algorithm, among others.

For CLP, Miyamoto et al. [85] proposed a quantitative method based on process data and flame images. However, research on constructing the mapping model between manipulated variables and CLP has not been reported.

Unfortunately, the aforementioned studies all employed data-driven methods to construct MISO soft sensing or prediction models, which are not control-oriented models for controlled objects. Consequently, it is challenging to support the research of optimal control algorithms.

## Page 10

(2) Multi-input multi-output (MIMO) modeling

As a typical MIMO system, the coupling between manipulated and controlled variables in the combustion process is significant. Leskens et al. [86] constructed an ARX model for FGOC and SF. Furthermore, for FT, FGOC, and SF, Chen et al. [36] constructed a cascade transfer function model based on adaptive weight PSO; Ding et al. [34] built a T-S fuzzy neural network model; and Wang et al. [48] built a hybrid ensemble model of random forest (RF) and gradient boosting decision tree (GBDT), whose strategy diagram is shown in Figure 7.

![Figure 7. Strategy diagram of Ref. [48].](image)

The studies mentioned above support research in optimal control; however, they encounter challenges such as poor modeling accuracy and an unresolved issue regarding the model’s adaptability under various operating conditions.

In summary, the combustion process exhibits nonlinear and strong coupling characteristics. Building upon existing studies of other industrial processes [87,88], there is a need for in-depth research on the MIMO-controlled object model of the MSWI process, particularly focusing on its adaptability to complex operating conditions.

3.1.2. Auxiliary Variables

The stability of the combustion process is influenced by numerous auxiliary variables. However, this study specifically focuses on the calorific value of MSW and the thickness of the MSW layer.

(1) Calorific value of MSW (CVMSW)

The CVMSW is a crucial factor in the combustion process. It directly influences the selection of manipulated strategies, including decisions on whether to add auxiliary fuel and in what quantity. Additionally, it impacts the operation, maintenance, management, and economic benefits of enterprises [89,90]. In addressing the challenge of direct detection difficulty, Chen [91] and Zeng et al. [92] employed the heat balance mechanism for estimation. Kessel et al. [93] initially constructed a soft sensing model based on process data. Subsequently, various data-driven models based on back propagation neural network (BPNN) [56,94–97], L-M backpropagation neural network [98], RBF [56], adaptive network-based fuzzy inference system (ANFIS) [56], FNN [69], and others have been successively introduced. Non-neural network soft sensing models encompass SVM [35], LS-SVM [51], and RF [35], among others. Additionally, You et al. [35] conducted a comparison of artificial neural network (ANN), ANFIS, SVM, and RF, with the results indicating that ANFIS

## Page 11

exhibited the best performance, followed by RF, while ANN performed less effectively. Recently, Xie et al. [62] introduced a real-time soft sensing model for calorific value based on deep learning and image recognition. Unfortunately, the truth samples used to construct a soft sensing model for the calorific value of MSW present challenges, including high acquisition costs, sparse samples, and a limited range of operating conditions. Combining the characteristics of modeling data is necessary to enhance generalization performance.

(2) Thickness of the MSW layer (TMSWL)

The TMSWL undergoes dynamic changes throughout the combustion process and is closely related to the calorific value of MSW and SF. Therefore, it can also be considered as a controlled variable. Nuclear instruments are employed for direct detection, but they pose challenges such as high costs, complicated maintenance, and limited practicality. Given the aforementioned challenges in obtaining truth samples, acquiring soft sensing models mainly relies on indirect calculations using data such as air pressure, air volume, negative pressure, and grate area, considering the perspective of physical properties [99,100]. Hence, achieving more accurate and economical real-time detection methods needs further study.

The modeling research studies on the combustion process are summarized in Table 1.

| Category | Object | Technology | Benefit | Year | Literature |
|----------|--------|------------|---------|------|-------------|
| FT       | Multimodel intelligent combination | \(\blacklozenge\) Based on the decision tree C4.5, the algorithm can be selected for different datasets to build an ensemble model to improve the accuracy. | 2019 | [82] |
| FT       | T-S Fuzzy neural network | \(\blacklozenge\) The correlation between FT and input variables is obtained by using the internal weight of the neural network. | 2020 | [60] |
| FT       | Least squares-support vector regression | \(\blacklozenge\) Based on the principle of minimizing structural risk, the generalization ability and robustness are improved, and the over-fitting problem is avoided. | 2023 | [57] |
| FGOC     | Long short-term memory network | \(\blacklozenge\) The PSO algorithm is used to optimize the network hyperparameters to improve the model accuracy. | 2021 | [70] |
| Key controlled variables modeling | Radial basis function networks | \(\blacklozenge\) The minimum resource allocation network technology is combined with the adaptive extended Kalman filter to update all the parameters of the network, so as to serve the MPC. | 2011 | [46] |
| SF       | Radial basis function networks | \(\blacklozenge\) The mean impact value algorithm is used to filter the features, which enhances the robustness and accuracy while reducing the model structure. | 2022 | [32] |
| CLP      | Long short-term memory network | \(\blacklozenge\) The dynamic update of the model based on real-time data improves the prediction accuracy. | 2021 | [84] |
| CLP      | Neural network | \(\blacklozenge\) Based on the waste quality and quantity in different incinerator types and different seasons, an online learning method is proposed, which can select an optimized neural network. | 1996 | [85] |

## Page 12

Table 1. Cont.

| Category | Object | Technology | Benefit | Year | Literature |
|----------|--------|------------|---------|------|------------|
|          | FGOC and SF | System identification | Multiple datasets can be used to improve the model's accuracy to adapt to a variety of working conditions. | 2002 | [86] |
|          | FT, FGOC, and SF | System identification | A cascade structure is designed by simulating the actual industrial process. The optimization algorithm is used to identify the parameters and improve the accuracy of the model. | 2021 | [36] |
|          | FT, FGOC, and SF | T-S Fuzzy neural network | The complementary information between multiple tasks is used to accurately fit multiple controlled variables at the same time, which improves the dynamic adaptability of the model. | 2022 | [34] |
|          | FT, FGOC, and SF | Decision tree algorithm | The integration of RF and GBDT not only simplifies the model dimension but also improves the model accuracy. | 2021 | [48] |
|          | Estimation of waste heat balance | The method is simple and easy to calculate. | 2017 | [91] |
|          | Estimation of waste heat balance | The variables involved are easy to monitor and the estimated values can be calculated in real time. | 2019 | [92] |
|          | Mass balance | It can be directly obtained by online measurement of the gas components \(CO_2\), \(H_2O\), \(O_2\), and the \(H_2O\) in the surrounding air. | 2002 | [93] |
|          | Back propagation neural network, Radical basis function neural network, and Adaptive neural fuzzy inference system | The method is simple, easy to implement, and low-cost. | 2016 | [56] |
|          | Back propagation neural network | Based on the correlation analysis, the partial correlation coefficient is obtained, and then the model is established. Compared with the multiple linear regression model, the accuracy is improved. | 2002 | [94] |
| Auxiliary variables modeling | CVMsw | Back propagation neural network | The accuracy of the model is improved by determining the network hyperparameters upon experiments and analysis. | 2003 | [95] |
|          | Back propagation neural network | For inaccurate, contradictory, and erroneous data, the neural network model has stronger fault tolerance than the physical component model, and then obtains higher accuracy results. | 2010 | [96] |
|          | Back propagation neural network | The genetic algorithm is used to optimize the network parameters, thereby improving the accuracy. | 2012 | [97] |
|          | L-M backpropagation neural network | Based on the element content, the accurate prediction of the high calorific value of waste was realized. | 2010 | [98] |
|          | Fuzzy neural network | Based on MI and PSO, the input features of the model are screened to reduce the computational complexity of the model. | 2021 | [69] |
|          | Back propagation neural network, support vector machine, adaptive neuro-fuzzy inference system, and random forest | Based on expert experience, the calorific value of waste is classified. The PSO algorithm is used to optimize the model parameters, and then a model with high accuracy is established. | 2017 | [35] |

## Page 13

Table 1. Cont.

| Category | Object | Technology | Benefit | Year | Literature |
|----------|--------|-------------|---------|------|-------------|
|          |        | Least-square support vector machine | The genetic algorithm is used to optimize the model parameters. The sensitivity analysis experiment was carried out on the input characteristics. The results show that the percentage of carbon has the deepest influence on HHV prediction. | 2018 | [51] |
|          |        | Deep learning | It is proposed to establish a waste image database to support the combination of image recognition technology and deep learning to achieve calorific value prediction. | 2021 | [62] |
|          |        | Soft sensing model | The parameters such as air pressure, negative pressure, grate area, air volume and temperature are used to estimate. | 2022 | [99] |
|          |        | Soft sensing model | The thickness of the MSW layer is estimated based on the MSW composition and grate movement. | 2022 | [100] |

3.2. Modeling for Operational Indices

3.2.1. Environmental Indices Modeling

The indices related to environmental protection encompass numerous variables, among which particulate matter and emission concentrations of NOx, SO₂, HCl, HF, and CO₂ can be detected online through the continuous emission monitoring system (CEMS). The emission concentration of toxic heavy metals and organic pollutants, such as dioxin (DXN) and volatile organic compounds (VOCs), is primarily determined through offline testing conducted in the laboratory [101]. The subsection is divided into two categories: the prediction model for easily detectable indices and the soft sensing model for difficult-to-detect indices.

(1) Prediction model for easily detectable indices

Considering the reliability of the CEMS system and the requirement for intelligent optimal control, it is essential to construct a prediction model for easily detectable indices.

For NOx, Matsumura et al. [102] initially employed system identification to construct a NOx emission model and utilized its output as a feedback signal to control the amount of NH₃ injected. Additionally, Huselstein et al. [103] used continuous-time system identification [104] to establish a multitransfer model of NOx emissions with FGOC and secondary air volume as inputs. They analyzed the effects of manipulated variables, such as air volume and feed volume, on NOx emissions. Subsequently, many researchers utilized machine-learning algorithms to build NOx emission prediction models, including BPNN [41], RBF [25,63], and LSTM [38]. Nevertheless, practical verification of the aforementioned models on actual MSWI plants remains to be conducted.

As one of the toxic gases produced by the MSWI process, carbon monoxide (CO) must be strictly controlled [105]. Additionally, CO is directly related to DXN [59]. The standard of a half-hour average is generally adopted due to the noticeable spike phenomenon in CO emission concentration [106]. Zhang et al. [107] proposed a CO emission prediction method based on reduced-depth features and a long short-term memory (LSTM) optimization strategy. This method comprises three parts: a particle design for the reduced-depth feature and LSTM optimization, a fitness function design for the reduced-depth feature and LSTM optimization, and optimization based on PSO. The strategy diagram is shown in Figure 8.

## Page 14

The results demonstrate that the machine learning-based prediction models mentioned above can effectively predict environmental indices in specific scenarios. Unfortunately, prediction models for particulate matter and acidic gases such as HCl and HF have not been reported yet [108]. Most of the existing studies have utilized software, such as computational fluid dynamics, for numerical simulation [109,110], and subsequently provided support for optimizing process design and analyzing mechanisms. Notably, studies on carbon emissions from the MSWI process have not been reported.

(2) Soft sensing model for difficulty-to-detect indices

In consideration of environmental indices that cannot be detected online, this study focuses solely on reviewing DXN, which contributes to the “NIMBY effect” of MSWI plants [111]. From the perspective of the generation mechanism, DXN reactions, including formation, decomposition, resynthesis, and adsorption, are distributed throughout the entire process. These related physical and chemical reactions occur within a short timeframe. There is a “memory effect” that has not been adequately explained [112]. Obtaining complete modeling samples is challenging due to the time, labor, and economic costs associated with on-site sampling and laboratory testing.

DXN concentration is primarily determined through laboratory tests. After collecting samples at the site to be detected over an extended period, inspectors transport the samples to the laboratory for testing, ultimately obtaining the DXN concentration at the sampling time. The detection process is illustrated in Figure 9.

## Page 15

Figure 9. The detection process of DXN concentration [113].

Clearly, the aforementioned detection process of DXN concentration lacks real-time capabilities, making it challenging to support the intelligent optimal control of the MSWI process with dynamic changes in operating conditions. Therefore, establishing a soft sensing model for DXN becomes a popular approach to guide the research on optimal control.

Hasberg et al. [114] established the mapping relationship between flue gas temperature, CO, and DXN concentration. Chang et al. [115] developed a multiple linear regression analysis model, indicating a linear mapping relationship between DXN concentration, combustion chamber temperature, and CO concentration when FGOC was 7%. Building upon this, a linear mapping model between DXN concentration and flue gas flow, furnace temperature, and manipulated variables was established. Additionally, Ishikawa et al. [116] constructed a linear model for DXN concentration with FGOC, proportion of primary air volume, and total air volume as inputs through regression analysis of actual data. The aforementioned models face challenges in accurately describing the nonlinear relationship between their inputs and outputs.

Studies utilizing neural network algorithms include BPNN based on genetic programming for parameter identification [117], and BPNN based on the genetic algorithm to optimize parameters [37]. The studies utilizing the SVR algorithm include SVR based on the mechanism for feature selection [47] and selective ensemble SVR based on PCA in terms of subregion extraction and selection of latent features [54]. The studies based on the decision tree algorithm include a hybrid ensemble based on RF and GBDT [42] and RF based on sample transfer learning [45]. The feature learning ability of the aforementioned classical machine-learning model needs further enhancement.

Currently, existing studies primarily concentrate on the DXN concentration model of the G3 flue gas position, and they exhibit the following common problems: (1) Limited performance improvement of the model due to sparse samples; (2) Insufficient studies that integrate MSWI process and DXN mechanism characteristics; (3) Difficulty in fully

## Page 16

supporting DXN emission reduction control based on the generation mechanism with the existing models.

In summary, it is essential to conduct in-depth exploration and research on the environmental indices for the MSWI process.

3.2.2. Product Indices Modeling

The product indices of the MSWI process are significantly different from those of industrial processes such as mineral processing and petrochemical. The reason is that the MSWI process lacks commodity attributes [118]. In this study, the product indices of the MSWI process are determined as fly ash yield, heat reduction rate, and combustion efficiency.

(1) Fly ash yield

The production of fly ash in the MSWI process results from the combustion of MSW, the generation of particles during desulfurization and deacidification, and the presence of activated carbon after adsorption of DXN and heavy metals, among other contributors [119,120]. This fly ash poses a potential threat to the sustainable development of both human societies and the ecological environment [121]. Given the limitations of air pollution control devices (APCDs) technology and the increasingly stringent environmental protection emission policies, coupled with the challenges in effectively controlling the yield of fly ash, the primary focus of research in both industry and academia is predominantly on the harmless treatment [122,123] and resource utilization [124,125], among other considerations [126]. Consequently, addressing the complex issues related to modeling, prediction, and intelligent optimal control remains a significant challenge.

(2) Heat reduction rate (HRR)

The HRR is defined as the percentage reduction in slag quality after burning compared to its original state. This index plays a crucial role in assessing the incineration effectiveness and the reduction rate of MSW capacity [127]. According to relevant national standards, the upper limit for the HRR is set at 5%. Currently, measurement involves an offline testing mode, encompassing on-site sampling, transportation, and sample delivery, as well as weighing, drying, burning, cooling, and subsequent laboratory analysis [128]. To address the challenges of offline testing, Luo et al. [129] developed online detection equipment. However, the harsh working environment posed difficulties in maintaining stable operations over an extended period. Another approach by Sun et al. [130] involved associating the appearance characteristics of slag with its heat reduction rate, although a corresponding mapping model was not constructed. While these studies present initial exploratory ideas for reliable online detection, further research is needed to establish a robust and comprehensive methodology.

As of now, practical industrial applications heavily depend on expert experience to regulate the HRR. Common strategies involve extending the combustion time on the grate and implementing oxygen-enriched combustion [131,132].

(3) Combustion efficiency

Combustion efficiency is defined as the ratio of the heat produced during fuel combustion to the low calorific value released by complete fuel combustion under adiabatic conditions. Unfortunately, there is no existing research on this aspect. The Chinese standard for pollutant control in hazardous waste incineration [(GB 18484-2020)] [133] defines it as the percentage of \( \text{CO}_2 \) concentration in the flue exhaust gas to the sum of \( \text{CO}_2 \) and \( \text{CO} \) concentration. Previous studies on coal combustion and combustion of other fuels [134,135] have demonstrated that combustion efficiency serves as a quantitative measure of combustion status. Generally, higher combustion efficiency is deemed favorable. However, it may conflict with \( \text{CO} \) concentration and carbon reduction, underscoring the necessity for multi-objective optimization research.

## Page 17

In summary, there are currently no relevant reports on product indices, hindering optimal control research in the field of the MSWI process. Theoretically, optimizing control over product indices has the potential to reduce the operating costs of MSWI plants.

3.2.3. Economic Indices Modeling

The economic viability of an MSWI plant is predominantly driven by MSW processing fees and on-site power generation. Given the inherent environmental characteristics of the MSWI process, its rated capacity and turbine power generation exhibit relative inflexibility. Consequently, maintaining these parameters within optimal limits is crucial to ensure maximum returns. Typically, the power generation of an MSWI plant ranges from 0.3 to 0.7 MWh/t [136]. Under normal operating conditions, strategies aimed at maximizing power generation include: (1) Reducing processing capacity when the calorific value of MSW is high; (2) Increasing processing capacity when the calorific value is moderate; (3) Significantly enhancing MSW processing capacity when the calorific value is low. However, due to process constraints, power generation efficiency must decrease as MSW processing capacity increases. Currently, both heat exchange efficiency and combustion efficiency witness an increase. To optimize energy utilization, additional heat energy is directed towards heating primary and secondary air, as well as other stages requiring heat energy. Consequently, the mentioned economic indices necessitate a redefinition in research focusing on optimal control for the MSWI process. Presently, there are no documented studies on modeling and prediction in economic indices.

The modeling research studies on operational indices are summarized in Table 2.

Table 2. Summary of modeling research studies on operational indices.

| Category | Object | Technology | Benefit | Year | Literature |
|----------|--------|------------|---------|------|-------------|
| NOx      |        | System identification | It can not only compensate the delay time of the detection device, but also the whole process. | 1998 | [102] |
|          |        | System identification | A continuous-time MISO reduced-order model is constructed. | 2002 | [103] |
|          |        | Back propagation neural network | The number of hidden layer nodes is determined by dynamic construction method. | 2004 | [41] |
|          |        | Radial basis function neural network | The complex task is decomposed into submodels to obtain a more accurate prediction model. | 2020 | [63] |
| Environmental indices |        | Radial basis function neural network | The self-organizing and competitive integration strategies are used to construct the submodel to enhance the generalization performance and efficiency. | 2021 | [25] |
| CO       |        | Long short-term memory | A cooperative decision strategy is designed to ensure the generalization performance of modular model. | 2023 | [38] |
|          |        | Long short-term memory | The PSO algorithm is used to adaptively reduce depth features and hyperparameters. | 2024 | [107] |
| DXN      |        | Numerical modeling | The flow-and temperature distribution and the residence-time behavior are obtained. | 1989 | [114] |
|          |        | Linear regression | Dummy variables are included to further provide the selective capability of different process. | 1995 | [115] |
|          |        | Linear regression | Based on the static analysis of the model, suggestions for minimizing DXN concentration are given. | 1997 | [116] |
|          |        | Back propagation neural network | The genetic programming model is used to screen out nonlinear models as well as identify the system parameters simultaneously in a highly complex system based on a small set of samples. | 2000 | [117] |

## Page 18

Table 2. Cont.

| Category | Object | Technology | Benefit | Year | Literature |
|----------|--------|-------------|---------|------|-------------|
|          |        | Back propagation neural network | The genetic algorithm is used to optimize the parameters to improve the accuracy of the model. | 2008 | [37] |
|          |        | Support vector regression | The inputs of the model are determined based on the mechanism and the correlation analysis of working conditions and conventional pollutants. | 2017 | [47] |
|          |        | Least squares-support vector machine | The optimal selection algorithm based on branch and bound, and the information entropy weighting algorithm based on prediction error are used to adaptively select and weigh the candidate submodels. | 2022 | [54] |
|          |        | Random forest and gradient boosting decision tree | The RF is used to reduce the model dimension, and then the GBDT algorithm is used to improve the model accuracy. | 2020 | [42] |
|          |        | Random forest | The prediction errors are used to cyclically calculate the weight of the source and target domain samples. | 2020 | [45] |
| Product index | HRR | Equipment | The automatic measurement is realized with less manual intervention, and the analysis efficiency is improved. | 2021 | [129] |
|          |        | Image recognition | Based on the slag image, a reference card of slag color gradient marked with heat reduction rate is generated to guide related operations. | 2022 | [130] |

4. AI Application Research in Control of MSWI Process

Research indicates that the linchpin for ensuring the stable operation of the entire MSWI process resides in the incinerator [137]. The effective control of the combustion process, characterized by multiple variables, strong coupling, and nonlinearity, has perennially posed a central challenge in both industrial application and academic research. The ensuing review is structured around the dual perspectives of on-site and off-site control, to demarcate the boundary more clearly between industrial application and academic research and foster collaboration to address existing gaps [138].

4.1. Control in On-Site

In general, the automatic combustion control (ACC) system can achieve the automatic control of the combustion process under stable calorific value conditions of MSW and normal working circumstances [33]. However, significant manual intervention is required during abnormal conditions, including fluctuations in composition and calorific value due to insufficient mixed fermentation of MSW, steam flow falling below the rated value resulting in furnace temperature decreases, steam flow surpassing the rated value causing furnace temperature increases, and maintenance cycles of incineration equipment. Given these challenges, the industry has undertaken research to enhance the system.

4.1.1. Research of ACC System

Schuler et al. [139] employed an infrared thermal imager to detect furnace temperature and its fluctuation information, enhancing rapid response in the fine-tuning process. Miyamoto et al. [140] used a neural network to construct a combustion status recognition model, utilizing its output as feedback information for the ACC system, resulting in an effective reduction in CO concentration. Zipser et al. [141] detected temperature information of MSW, flue gas, and flame through infrared image analysis to aid combustion control. To address fluctuations in furnace negative pressure caused by grate turnover, Zeng et al. [142] implemented a control scheme based on a filtering algorithm to ensure the stability of furnace temperature. For optimal combustion, Xu et al. [143] designed a closed-loop control strategy for steam flow to adapt to changes in MSW calorific value, achieving prolonged stable operation. Wang et al. [144] introduced denitrification, lime

## Page 19

slurry, emission factors, and other elements to the ACC system, achieving preliminary localization improvement.

4.1.2. Research of Non-ACC System

Concerning furnace temperature, Ono et al. [55] applied fuzzy rule control to an MSWI plant in Japan. Shen et al. [65] summarized expert experience as fuzzy control rules and implemented them in an MSWI plant in Shenzhen. Carrasco et al. [145] developed a combustion control system based on expert rules for an MSWI plant in Spain. However, rule-based control systems face challenges in maintaining stable operation in the presence of frequent fluctuations in operating conditions.

Despite the extended use of the introduced ACC system in developing countries over many years, MSWI plants still operate at a fundamental control level. Particularly in instances of damage to detection instruments and equipment, there is a greater reliance on manual control modes. Clearly, this impedes the achievement of long-term stable and optimal operation.

The research studies on control in on-site are summarized in Table 3.

Table 3. Summary of research studies on control in on-site.

| Category | Object | Technology | Benefit | Year | Literature |
|----------|--------|------------|---------|------|-------------|
| ACC system | FT | Thermography-assisted combustion control system | It can quickly obtain the temperature distribution in the furnace to reduce the response time, thereby reducing the fluctuation of parameters. | 1994 | [139] |
|          | Whole process | Fuzzy system and Neural network | Based on process data and flame images, a combustion state recognition model is established to assist ACC system decision making. | 1998 | [140] |
|          | Whole process | Infrared image analysis instrument | On-line acquisition and analysis of combustion images are realized. | 2006 | [141] |
|          | Negative pressure | Expert experience | While improving the negative pressure monitoring of the furnace to suppress the fluctuation of the negative pressure control system, the ACC scheme of the leachate recirculation flow control system is designed. | 2004 | [142] |
|          | Whole process | Expert experience | The controller performance requirements are low. | 2017 | [143] |
|          | Pollutant | Expert experience | The pollution emission data are added to the ACC system to intervene in advance to reduce emissions. | 2019 | [144] |

## Page 20

Table 3. Cont.

| Category | Object | Technology | Benefit | Year | Literature |
|----------|--------|------------|---------|------|-------------|
|          | Whole process | Fuzzy logic | ❖ The fuzzy logic rules of monitoring and control are developed through expert experience. | 1989 | [55] |
| Non-ACC system | FT | Fuzzy logic | ❖ The adaptability of the incinerator to the calorific value of MSW is improved. | 2003 | [65] |
|          | FT | Fuzzy logic | ❖ Knowledge is modularized in the form of rules and events to deal with different situations. | 2006 | [145] |

4.2. Control in Off-Site

The academic community has conducted numerous studies on key controlled variables from both single-input and single-output (SISO) and multi-input and multi-output (MIMO) perspectives.

4.2.1. SISO Control

(1) Furnace temperature (FT)

Given the challenges faced by the introduced ACC system in China, researchers have undertaken extensive studies to address these issues. In the domain of fuzzy control, Qian et al. [33] compensated feeder control based on fuzzy rules using the MSW water content estimation model. Shen et al. [71] introduced a fuzzy rule controller with a self-tuning factor, demonstrating its capability to control furnace temperature stably. Based on Ref. [65], Chang et al. [146] designed a fuzzy rule controller with an adaptive weighted factor, highlighting its effective control. Considering practical issues such as real-time requirements and computational memory consumption, Wang et al. [68] proposed a hierarchical fuzzy rule control strategy with an optimized quantization factor and self-tuning scaling factor. A notable feature is that the correction factor can be selected based on the operating condition. Employing traditional PID control, Dai et al. [73] introduced a fuzzy adaptive PID controller to enhance the system's anti-interference ability, flexibility, and adaptability. He et al. [147] proposed an RBF-based PID parameter dynamic adjustment strategy to suppress disturbances. Additionally, Ni [148], Xiao [149], and Wu [150] et al. introduced a human-simulated intelligent controller (HSIC), simulating the cognitive mechanism and operational behavior of domain experts. Building on this, Wu et al. [40] proposed a PSO-based HSIC temperature controller.

The studies above have yielded satisfactory results, but the quantity of controlled variables in these studies is typically singular. This poses challenges in addressing the strong coupling characteristics inherent in the MSWI process.

(2) Flue gas oxygen content (FGOC)

Sun et al. [151] introduced an RBF-based model predictive controller. After conducting a stability analysis of the control system, its effectiveness was verified through simulation.

(3) Steam flow (SF)

Chen et al. [152] and Yang et al. [153] employed a fuzzy rule controller with grate speed as the manipulated variable, demonstrating a significant reduction in fluctuations caused by abnormal operating conditions. Watanabe et al. [154] adopted a feedback control strategy with a fixed time window to achieve stability control. Furthermore, Falconi et al. [155]

## Page 21

introduced a stable closed-loop control system based on a linear quadratic regulator, verifying its effectiveness through simulation experiments.

4.2.2. MIMO Control

(1) Double input and double output

For the simultaneous control of steam flow and flue gas oxygen content, Leskens et al. [26] introduced a linear model predictive control (LMPC) strategy, demonstrating that the errors in both the manipulated and controlled variables were superior to those in traditional combustion control systems. However, the LMPC strategy encounters challenges when confronted with strong nonlinear problems. In response, Leskens et al. [156] presented a nonlinear model predictive control (NMPC) strategy aimed at estimating optimal air and material distribution across the rolling time domain. Additionally, they [157] introduced a PID control strategy that integrates components of the two loops, showcasing effective enhancement in tracking characteristics and a noteworthy improvement in the economic benefits of MSWI plants. In a similar vein, Ding et al. [158] proposed a self-organizing fuzzy neural network controller based on multitask learning for simultaneous control of furnace temperature and flue gas oxygen content. Nevertheless, its applicability is constrained to a single operational condition.

(2) Triple input and triple output

For the concurrent regulation of furnace temperature, steam flow, and flue gas oxygen content, Ding et al. [159] introduced a multiloop PID controller utilizing a quasidiagonal recurrent neural network. This controller exhibits the capability to dynamically adjust its parameters in response to error signals. Moreover, Wang et al. [160] presented a multiple input multiple output control method founded on a single neuron adaptive PID. The accuracy and efficacy of this proposed method were validated through the analysis of real industrial data. Figure 10 illustrates the schematic representation of the control strategy.

Figure 10. The diagram of control strategy in Ref. [160].

## Page 22

Nevertheless, the applicability of the aforementioned studies is constrained to specific operational conditions, highlighting the imperative to augment their universality.

These studies underscore the divergence in research focus between industrial applications and academic research. Clearly, employing AI for on-site or closed-loop control of the MSWI process not only addresses the issue of operating condition fluctuations arising from manual control modes and the expertise of domain experts but also contributes to cost reduction, enhanced energy efficiency, and reduced pollution emissions. Consequently, AI-assisted control is poised to become the prevailing trend in future research. However, the current AI algorithms researched face challenges in direct application due to the closure of the DCS system and safety requirements within MSWI enterprises. Therefore, the establishment of a hardware-in-loop simulation experimental platform is deemed necessary for testing and validating AI algorithms in industrial settings [138]. Clearly, the challenge lies in conducting more in-depth academic research in terms of application to enhance its universality and applicability to the actual industry, posing a complex problem that requires further exploration.

Table 4 provides a summary of research findings concerning control in off-site.

| Category | Object | Technology | Benefit | Year | Literature |
|----------|--------|-------------|---------|------|-------------|
| FT       | Fuzzy logic | ❖ The real-time estimation of wastewater content is realized to compensate the controller action error. | 1993 | [33] |
| FT       | Fuzzy logic | ❖ The control rule factor optimized by the correction algorithm improves the ability of the control system to interference responds. | 2005 | [71] |
| FT       | Fuzzy logic | ❖ Based on summarizing the control rules according to the weight variation law of temperature deviation and temperature deviation change rate, the adaptive weighting factor of input variables is introduced to improve the adaptive ability of the control system. | 2004 | [146] |
| FT       | Fuzzy logic | ❖ To deal with the problem of rule explosion, a hierarchical fuzzy controller is proposed, and the online learning and correction of control parameters and control rules are realized. | 2004 | [68] |
| FT       | Fuzzy logic | ❖ The fuzzy logic is used to automatically adjust the PID parameters, thereby improving the adaptability. | 2008 | [73] |
| FT       | Radial basic function, and Event-trigger | ❖ The online adjustment of PID controller parameters is realized based on RBF. The event triggering method is used to reduce the update frequency of the controller. | 2022 | [147] |
| FT       | Human-simulated intelligent controller | ❖ The control strategy is closer to the actual needs of the plant. | 2013 | [148] |
| FT       | Human-simulated intelligent controller | ❖ The overshoot can be effectively suppressed for uncertain disturbances. | 2015 | [149] |
| FT       | Human-simulated intelligent controller | ❖ No need for accurate theoretical model support. | 2016 | [150] |
| FT       | Human-simulated intelligent controller | ❖ PSO is used to tune the controller parameters. | 2018 | [40] |
| FGOC     | Radial basis function, Model predictive control | ❖ The adaptive fuzzy C-means is used to determine the network parameters. The prediction model parameters are adjusted online by an adaptive update strategy. | 2023 | [151] |

## Page 23

Table 4. Cont.

| Category | Object | Technology | Benefit | Year | Literature |
|----------|--------|------------|---------|------|------------|
| SF       | Fuzzy logic | It has the potential of about a 10% increase in the capacity of MSW processing and electricity generation. | 1995 | [152] |
| SF       | Fuzzy logic | The controller can be easily and simply deployed. It can effectively suppress the uncertainty disturbance. | 2000 | [153] |
| SF       | PI Controller | A periodic control strategy is proposed for the feed characteristics of the incinerator. | 2003 | [154] |
| SF       | Linear quadratic regulator | A full-state closed-loop feedback loop with inside loop is designed. | 2020 | [155] |
| SF and FGOC | Linear model predictive control | It can effectively suppress the influence of large disturbance on the control system. | 2005 | [26] |
| SF and FGOC | Nonlinear model predictive control | A moving horizon estimator is used to estimate the states and disturbances. | 2005 | [156] |
| SF and FGOC | PID controller | Add disturbance rejection loops to improve controller performance. | 2010 | [157] |
| FT, and FGOC | Fuzzy neural network | The controller structure is self-organized and adjusted by calculating the similarity of neurons and multitask learning ability. | 2023 | [158] |
| FT, SF, and FGOC | PID controller | A quasidiagonal recurrent neural network is used to adjust the control parameters automatically. | 2022 | [159] |
| FT, SF, and FGOC | Single neuron adaptive PID controller | A multivariable serial control structure is designed based on the process flow. | 2023 | [160] |

5. AI Application Research in Optimization of MSWI Process

The optimization of key controlled variables (FT, FGOC, SF, CLP, etc.) in the MSWI process has received limited attention in the existing literature. Prevailing studies predominantly focus on the setpoints of manipulated variables associated with “air distribution” (AD) and “material distribution” (MD) [161]. Smart optimal control of the MSWI process necessitates the simultaneous minimization of exhaust emissions, material consumption, and combustion efficiency while optimizing other pertinent product indices. This must be achieved within the constraints of various equality and inequality constraints, necessitating the utilization of intelligent optimization algorithms to address multi-objective conflicts.

Within the realm of air distribution, Xia et al. [161] applied case-based reasoning (CBR) informed by domain expert knowledge to intelligently determine setpoints. In a similar vein, Ding et al. [162] intelligently adjusted the secondary air volume, achieving optimal settings. The core concept of CBR-based intelligent setting involves the reuse of expert experience, offering conformity to empirical cognition. However, it is limited in range, posing challenges in finding true optimal setpoints. Recent efforts to optimize primary/secondary air volume setpoints introduced a multi-objective PSO algorithm [43] and a multicondition operational optimization with adaptive knowledge transfer algorithm [27]. The algorithm, validated with industrial field data, demonstrated robust global optimization ability.

Concerning material distribution, Anderson et al. [49] employed a multi-objective evolutionary algorithm to ascertain optimal setpoints for feed rate, effectively achieving the goals of maximizing the feed rate and minimizing ash carbon content.

While these studies yield positive outcomes under single operating conditions, challenges persist, such as adaptability to multiple operating conditions, consideration of multiple objectives, and integration of multimodal data.

## Page 24

Studies addressing the optimization of controlled variables (CV) are limited. Huang et al. [163] utilized the multi-objective competitive swarm optimization algorithm to optimize furnace temperature and flue gas oxygen content, achieving multi-objective conflict optimization for NOx and combustion efficiency. However, this study focused solely on providing setpoints for key controlled variables without considering the controller, necessitating further exploration in this research area.

Optimal research in the MSWI process presents numerous challenging problems, including determining optimal setpoints for multiconflicting objectives, managing multiple controlled variables, and optimizing whole process operational indices using multimodal data-driven approaches.

The optimization research studies are summarized in Table 5.

### Table 5. Summary of optimization research studies.

| Object | Technology | Benefit | Year | Literature |
|--------|------------|---------|------|------------|
| AD     | Case-based reasoning | The effectiveness of the proposed method is verified in the simulation platform. | 2020 | [161] |
|        | Case-based reasoning, random weight neuron network, and radial basis function | The optimal setting of secondary air volume is realized by integrating multiple intelligent algorithms. | 2022 | [162] |
|        | Multi-objective particle swarm optimization | Based on the population state, the corresponding update methods are designed to improve the problem of falling into local optimum. | 2023 | [43] |
|        | Multi-objective particle swarm optimization | An adaptive knowledge transfer strategy is designed to improve optimization efficiency. | 2023 | [27] |
| MD     | Multi-objective genetic algorithm | FLIC is used to generate model training data. It has strong expansibility and portability. | 2005 | [49] |
| CV     | Multi-objective competitive swarm optimization | A comprehensive nondominated evaluation system and improved competitive mechanism are proposed. An adaptive scheme combined with multistrategy learning is proposed. | 2024 | [163] |

### 6. AI Application Research in Maintenance of MSWI Process

Domain experts rely on DCS monitoring of process data, industrial camera observations of furnace flames, and on-site information gathered through regular manual inspections to diagnose faults in MSWI plants. However, several persistent problems hinder this diagnostic process:

1. The information within the DCS system undergoes frequent changes. The alarm function for abnormal operating conditions is solely triggered based on whether the collected data exceed a limit value, resulting in false alarms and complicating issue tracing.
2. The high temperature and intense light during the combustion process, coupled with molten material production, impede the industrial camera's ability to capture a clear flame picture. This poses challenges for operating engineers in making informed decisions, potentially leading to fluctuations in operating conditions.
3. In high-temperature and noisy environments, inspection engineers can only assess the normality of equipment by listening, posing challenges in ensuring optimal operation.

The fault diagnosis mode conducted by domain experts faces challenges such as suboptimality, delay, and subjectivity, making it difficult to ensure the safety, stability, and optimal operation of the MSWI process under these circumstances.

## Page 25

6.1. Recognition of Flame Status

Flame features, encompassing the combustion line position and essential physical attributes such as area, height, and brightness, play a pivotal role in evaluating the flame status within the combustion process [164]. These features directly influence the comprehension of phenomena like partial burning, local burning through, coking, ash deposition, and corrosion occurring in the furnace [165]. Researchers have devised various approaches for recognizing the combustion status based on the combustion line position and other flame characteristics. Duan et al. [39] employed a combustion status recognition model that integrates multiscale color moment features and the RF algorithm. Guo et al. [72] introduced a strategy for combustion status recognition relying on the hybrid enhancement of generative adversarial networks (GANs). Pan et al. [166] proposed an innovative online recognition method using deep forest classification (DFC) based on convolutional multi-layer feature fusion. The strategy diagram for Pan et al.'s method is illustrated in Figure 11.

Figure 11. Strategy diagram of Ref. [166].

Han et al. [167] proposed a recognition model for unknown flame combustion status using a semisupervised approach. Sun et al. [168] aimed to uncover the relationship between combustion flame images and temperature, reconstructing the temperature field in each region of the flame using the acoustic emission temperature detection method. Zheng et al. [169] combined the Newton iteration method and Hottel emissivity model to establish a relationship model between multispectral flame images and temperature. Yan [170] and He [171] et al. employed spectrometers to detect the flame and constructed mapping models between its characteristics and the concentration of alkaline metals emit-

## Page 26

ted. Zhou et al. [172] conducted three-dimensional visualization modeling of flame temperature based on Monte Carlo and multi-imaging angles. Notably, most of these studies relied on additional physical equipment and did not consider the recognition of combustion status based on multimodal data.

In summary, there is a pressing need for further research on detecting combustion status based on multimodal data and performing fusion verification.

6.2. Qualitative Detection of Operational Fault

Since the 1990s, researchers have delved into the application of computer and AI technology in the fault diagnosis of the MSWI process to aid domain experts in decision making. Ono et al. [61] developed a fuzzy expert fault reasoning system for the incineration and boiler system, capable of conducting symptom analysis, early warning, fault alarm, analysis, and recognition within and outside the limits of the DCS system. Subsequently, Chen et al. [173] performed online diagnosis of abnormal exhaust emission and steam flow using cluster analysis, neural networks, and Monte Carlo statistics. Addressing issues like MSW partial burning, through poor slag discharge, and coking in the furnace, Tao et al. [174] constructed a fault tree based on process analysis and historical experience. They employed a rule reasoning expert system for detection, achieving an experimentally validated accuracy rate of 90%. Concurrently, Tao et al. [44] employed a BPNN modeling strategy for diagnosis. For the recognition of combustion status, Zhou et al. [53] established a BPNN-based diagnostic model with a high accuracy rate of 99%. However, challenges such as overfitting and high requirements for training samples were noted. Additionally, Ding et al. [74] built a CBR model based on RWNN similarity retrieval for diagnosing superheater and economizer leakage, ash deposition, slagging in horizontal flues, as well as coking and poor slag discharge in the furnace. Experimental results demonstrated satisfactory performance. However, these studies primarily focus on constructing classifier models capable of determining whether a fault occurs, lacking quantification or localization of the fault.

6.3. Quantitative Detection of Operational Fault

Multivariate statistical process monitoring (MSPM) technology, leveraging industrial data for quantitative fault detection, has garnered extensive attention from both industry and academia [175–177]. The basic strategy involves establishing a latent structure model using normal operating condition data. Subsequently, high-dimensional variables are projected into a low-dimensional space, and statistical indices such as squared prediction and Hotelling’s \(T^2\) are compared to determine whether a fault occurs. Finally, fault location is performed through data reconstruction. Zhao et al. [64] were among the pioneers in employing PCA and rule reasoning for the quantitative detection of incinerator faults, demonstrating a significant reduction in the false positive rate associated with faults. Similarly, Tavares et al. [28] conducted a comparative analysis between PCA-based and PLS-based fault diagnosis approaches. The results not only indicated superior overall performance but also highlighted the effectiveness of various statistical indices in precisely locating faults. It is noteworthy that the existing literature on fault quantitative detection in MSWI processes is limited and predominantly relies on the linear PCA/PLS method. The dynamic, nonlinear, multiscale, and multimodal characteristics inherent in the MSWI process present novel challenges to both theoretical and applied research in MSPM.

The maintenance research studies are summarized in Table 6.

## Page 27

Table 6. Summary of maintenance research studies.

| Object | Technology | Benefit | Year | Literature |
|--------|------------|---------|------|------------|
| Recognition of flame status | Multiscale color moment features and random forest | Certain interpretability. Combining local and global features. | 2019 | [39] |
| | Generative adversarial network | Increasing the number of modeling samples. | 2022 | [72] |
| | DFC based on convolutional multilayer feature fusion | Developing an online combustion status-recognition platform. Integrating deep fusion features with the DFC. | 2023 | [166] |
| Qualitative detection of operational fault | Fuzzy expert system | Good visualization. Strong practicality. | 1994 | [61] |
| | Cluster analysis, artificial neural networks, and Monte Carlo simulation | Accurate state monitoring for steam generation and NOx control. | 2008 | [173] |
| | Fault tree and expert system | Continued updates. | 2008 | [174] |
| | Back propagation neural network | Integrating multiple neural networks. | 2008 | [44] |
| | Back propagation neural network | High accuracy. | 2015 | [53] |
| | Radom weight neuro network and case-based reasoning | Reduction in the detection time complexity. | 2021 | [74] |
| Quantitative detection of operational fault | Principal component analysis | Earlier than human operators. Reducing the misreporting rate. | 2008 | [64] |
| | Principal component analysis and partial least square | Good performance in fault detection and isolation. | 2011 | [28] |

7. Outlook on AI Application for MSWI Process

The integration of AI with a specific industrial domain is referred to as industrial AI technology. At its core, this technology aims to facilitate innovative applications such as high-performance controllers, intelligent operational decision making, and intelligent algorithm updating [3]. Its primary objective is to seamlessly adapt to the intricate and dynamic industrial environment to accomplish diverse operational goals and tasks [178]. Achieving sustainable development in the MSWI process necessitates a profound integration with industrial AI technology, thereby diminishing reliance on domain experts. Urgent attention is required for research in AI technology on modeling operational indices, intelligent control of the combustion process, collaborative optimization of the whole process, and intelligent maintenance of the overall system.

7.1. Operational Indices Modeling

The effective operation of an integrated system facilitating intelligent optimization, decision making, and control for complex industrial processes hinges on the ability to conduct real-time monitoring of key operational indices [179]. Clearly, the online detection of environmental, product, and economic indices plays a pivotal role in ensuring the safe, stable, and optimal operation of the MSWI process. The modeling and prediction of various industrial processes [180] can be accomplished by constructing intelligent models based on easily collectible multimodal data, such as process variables and flame videos. The distinctive characteristics of the MSWI process, including its multiprocess, multistage nature, complexity, and unclear mechanisms, result in different time scales, variations, and uncertainties in modeling samples. It is imperative to analyze the delay characteristics

## Page 28

between process variables and operational indices based on the mechanisms of thermal power transmission and chemical substance conversion, as well as the correlation between multitemporal and spatial scale samples and operational indices. The process variables within the MSWI process are numerous and intricately coupled. The correlation between operational indices and various process stages varies, with an unclear underlying mechanism. Utilizing numerical simulation becomes imperative to elucidate these mechanisms, drawing upon the expertise of domain professionals and extracting knowledge embedded in data to minimize model input. In addressing high-dimensional sparse modeling samples, techniques like virtual sample generation are employed to expand sample numbers, mitigating issues related to imbalanced sample distribution and unknown expected distribution. A study on AI algorithms with strong interpretability is essential for modeling and predicting operational indices. The actual MSWI process exhibits numerous interference factors and frequent fluctuations in operating conditions, necessitating an operational index model capable of adaptive adjustments to dynamic process changes for accurate predictions. Employing methods based on mathematical models [181,182], multivariate statistics [183,184], and AI [185,186] aids in predicting drift time, drift degree, and drift position under new operating conditions specific to MSWI operational indices. Incorporating adaptive update algorithms, continuous learning mechanisms, knowledge transfer, and incremental learning strategies becomes important to enhance the robustness and generalization performance of online modeling.

In recent years, researchers have conducted numerous studies on modeling operational indices in complex industrial processes, such as blast furnace ironmaking, fused magnesium, and petrochemical processes. Addressing the challenge of sparse labeled samples for modeling, various methods have been proposed, including virtual sample generation [187,188], semisupervised [189], weakly supervised [190], and unsupervised [191]. These strategies offer robust support for investigating the sample completion mechanism in the modeling of the MSWI process. To enhance multisource information representation and model interpretability, diverse methods have been introduced, including multifeature information fusion [192], multimodal deep learning [193], visual data depth modeling [194], Bayesian data-driven T-S fuzzy [195], and deep forest regression [66,196]. These serve as the theoretical foundation for exploring intelligent reduction in multisource features and constructing interpretable models in the MSWI process. Confronting the challenge of online dynamic prediction, studies on broad learning systems [197,198], concept drift learning [199], and dynamic self-organization model [200] indirectly demonstrate the promising feasibility of developing intelligent prediction systems for operational indices.

7.2. Intelligent Control of Combustion Process

The combustion process in MSWI faces notable challenges in achieving precise control compared to power generation processes utilizing coal and gas as input materials, primarily due to numerous interference factors and frequent fluctuations in operating conditions [101,159]. Despite the abundance of process data, their distribution is unbalanced. Additionally, the integration of unstructured data, such as images and videos, with process data is hindered by time delays and information asymmetry, presenting challenges in fusion. Furthermore, obtaining, quantifying, and utilizing knowledge related to the incineration mechanism poses difficulties. The MSWI process exhibits significant nonstationary characteristics, including frequent transitions between steady-state conditions and transition conditions, as well as substantial sensor drift in high-temperature and high-pressure environments, among other factors. These factors underscore the importance of effective operating condition perception and fault diagnosis for each process stage as crucial guarantees to ensure the stable operation of the controller. Additionally, the development of models for operating condition perception and fault diagnosis encounters challenges such as a lack of samples, unknown types, difficulty in explanation, uncertain changes/occurrences, and unidentified potential faults. Given the regional and seasonal variations in MSW composition and calorific value, coupled with the diverse experiences of operators and varying

## Page 29

levels of operation and maintenance, the MSWI process exhibits a multitude of operating conditions. Traditional PID controllers prove inadequate in adapting to these different situations. Effective perception of operating conditions necessitates the adoption of diverse intelligent control algorithms tailored to different operating conditions. Research indicates that intermittent operation in the MSWI process results in severe pollution, a significant increase in operating costs, and challenges in processing capacity [201]. Consequently, a controller operating under dynamic disturbance must possess the capability for fault tolerance, robustness, and adaptability.

The rapid advancement of AI technology has spurred numerous studies on intelligent control in various industrial processes. For instance, studies have explored adaptive sliding mode control [202], fuzzy neural control [203], and reinforcement-learning-based tracking control [204] for wastewater treatment processes. Event-triggered control [205], adaptive tracking control [206], and model predictive control [207] have been investigated for continuous stirred-tank reactor systems. Similarly, model-free adaptive predictive control [208], model predictive control [209], and fuzzy control [210] have been applied to blast furnace ironmaking process. These studies not only establish a theoretical foundation but also provide technical support for the controlled object model and basic loop intelligent controller in the MSWI process. Furthermore, research on data-driven operating condition monitoring in coal-fired power generation processes [211] and self-organizing control in wastewater treatment process [202] and blast furnace ironmaking process [212] contributes to the exploration of intelligent condition perception, fault diagnosis, and the self-organizing mechanism of intelligent controllers under dynamic conditions.

7.3. Collaborative Optimization of Whole Process

In the field of collaborative optimization of industrial processes, a category of challenges arises, involving mixed, multi-objective, multiconstraint, and multiscale dynamic conflict optimization problems [213,214]. The intelligent optimal decision making in human-machine collaboration encompasses tasks such as feed selection, operation and maintenance, and on-site decisions. The collaborative optimization of the whole process assumes that each process stage's control system in the MSWI process acts as an independent agent, and setpoints are collaboratively determined with the aim of optimizing multiple conflicting and multiscale operational indices. The selection and configuration of process parameters, as well as the optimal operation of the whole process, primarily depend on domain experts in the actual industrial setting. Nevertheless, the qualitative expression of operational status and decision making information encounters challenges related to inaccuracy, uncertainty, fuzziness, and even nonuniqueness. Optimal operation stands as the core of intelligent control [215,216], involving the resolution of real operational statuses or process planning problems through optimization. Addressing the actual needs of an MSWI plant, achieving the optimal solution for multiconflict objectives holds great significance in realizing smart optimal control [49]. The environmental, product, and economic indices in MSWI processes exhibit characteristics of multiconflict, multiconstraint, dynamic time-varying, and multispatial scales, given the limitations of processes and technologies. Consequently, the optimization problem in the MSWI process can be conceptualized as a multi-objective function extremum problem under multiconstraint conditions, representing a notably challenging issue. The diverse sources and complex components of MSW, coupled with the variability and fluctuations in operating conditions, further intensify the complexity of real-time optimal operation. In the context of intelligent optimization in the process industry, Chai et al. [217,218] highlighted that human-machine collaboration and interactive learning between domain experts and intelligent optimal decision-making systems are pivotal directions for future development. The MSWI process aspires to achieve minimal energy and material consumption, zero emission of pollutants, and environmental greening. This necessitates the capabilities of perception, cognition, decision making, and execution possessed by domain experts. In nature, achieving intelligent decision making

## Page 30

in complex industrial processes relies on the enhanced interactive evolution of domain experts and industrial AI technology.

Collaborative optimization decision making, integrating new AI technology, emerges as a feasible approach to achieve intelligent operation and reduce reliance on domain experts in industrial processes [219]. Numerous studies in this domain have yielded outstanding cases that serve as valuable references. Noteworthy achievements in collaborative optimization include distributed optimization subject to inseparable coupled constraints in the ethylene process [220], multi-objective optimization under the dynamic environment of the iron removal process [221], carbon emission optimization under different time scales in the sintering process [222], blast furnace charge surface optimization with feedback compensation [223], and intelligent optimization of the ironmaking process supported by a mixed model [224,225]. These accomplishments provide valuable guidance and support for the collaborative optimization of the entire process in the MSWI process. In the field of intelligent optimization decision making, studies on the intelligent decision making of the entire process operation in mineral processing [226], scheduling optimization of the ethylene cracking furnace system [227], multifurnace optimal scheduling of silicon single crystal and fused magnesium production processes [228,229], and others have been successfully conducted. These achievements underscore that research on multi-objective real-time optimization algorithms and human-machine collaborative enhanced interactive evolution for intelligent decision making in the MSWI process has a solid theoretical foundation and practical feasibility.

7.4. Intelligent Maintenance of Whole Process

The enhanced automation of the MSWI process brings about a considerable increase in both complexity and uncertainty, subsequently raising the possibility and severity of faults [101]. Failure to detect and address faults promptly may result in substantial losses. However, manual monitoring faces challenges, particularly in identifying minor faults that are difficult to detect. Hence, intelligent maintenance for the MSWI process becomes imperative.

In practice, the MSWI process undergoes transitions between diverse operating conditions based on factors such as waste components, feeding amounts, combustion temperature, and changes in setpoint values, aligning with the requirements of production indicators and safety standards. Consequently, addressing the quantification and evaluation of MSWI process operating conditions is a prominent challenge. Distinct operating conditions exert varying influences on system stability, efficiency, and pollutant emissions. Given the extended duration, multistage structure, and multifaceted nature of the MSWI process, the requirements at each operational stage lack consistency. The characteristics of process data undergo rapid and frequent changes with the shifting operational stages, posing tracking difficulties. Furthermore, the protracted operation cycle of the MSWI process results in extended device runtimes, impacting the current condition due to the influence of previous operational conditions. Therefore, swift and accurate recognition of multistage operational conditions stands as a key aspect of MSWI process monitoring, necessitating consideration of time continuity. In comparison to normal conditions, abnormal occurrences are less frequent and may be singular. Consequently, there exists a substantial difference in the number of process data instances between normal and abnormal operating conditions, giving rise to a class imbalance problem [230,231]. Constructing an accurate and robust fault diagnosis model based on class imbalance data proves challenging, leading to considerable instances of false positives and false negatives.

Process monitoring and fault diagnosis, driven by AI technologies, have found widespread application in complex industrial processes, including petrochemicals, metallurgy, and energy. Notably, to address condition-switching challenges in multimode process monitoring, various techniques have been proposed. Examples include the hybrid cluster variational autoencoder designed for blast furnace ironmaking [232], similarity-preserving dictionary learning applied to the roasting process [233], and dynamic locality-preserving

## Page 31

PCA tailored for power generation processes [234]. These approaches aim to solve diverse condition-switching problems encountered in process monitoring. Existing research on complex industrial processes demonstrates the feasibility of multimode MSWI process monitoring. To address class imbalance problems in fault diagnosis of mechanical equipment, widely practiced techniques include virtual sample generation (VSG) and transfer learning. Illustrative instances encompass the features selection oversampling technique for bearing fault diagnosis [235], SMOTEBoost for rotor-bearing systems [236], and adversarial transfer learning applied to planetary gearboxes [237]. These approaches provide valuable references and support for tackling class imbalance challenges in MSWI fault diagnosis.

8. Conclusions

In conclusion, significant research has been conducted on the application of AI technology to the MSWI process. This study systematically reviews AI research of modeling, control, optimization, and maintenance, addressing the foundational challenges associated with optimal control. AI technology plays an essential role in fostering the ongoing development of the MSWI process. However, there is a discernible widening gap between academic research and industrial application. To effectively bridge this gap, future research should pay attention to the following aspects: (1) establish a dynamic, robust, and interpretable MSWI process model with AI for both controlled variables and operational indices; (2) construct a steady-state AI-based loop controller tailored for diverse operational conditions, along with its self-organizing mechanism under strong dynamic interference; (3) address issues such as the integration of on-site data and off-site knowledge with AI and the implementation of a dynamic multiscale multi-objective optimization algorithm; (4) develop fast and accurate drift monitoring of complex operating conditions, and fault detection technology based on few and zero samples in terms of multimodal data. Therefore, this study addresses the lack of a review on AI application in the field of WTE, especially MSWI, which provides clarity for future research. It is believed that AI will play a more significant role in the optimal control of the MSWI process.

Author Contributions: Methodology, J.T.; Writing—original draft, T.W.; Resources, Data curation, H.X.; Writing—review and editing, C.C. All authors have read and agreed to the published version of the manuscript.

Funding: This research received no external funding.

Institutional Review Board Statement: Not applicable.

Informed Consent Statement: Not applicable.

Data Availability Statement: The data presented in this study are available on request from the corresponding author.

Conflicts of Interest: The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this article.

Abbreviations

| Abbreviations | Meanings |
|----------------|------------|
| AI              | Artificial intelligence |
| IoT             | Internet of things |
| MSW            | Municipal solid waste |
| MSWI           | Municipal solid waste incineration |
| WTE            | Waste-to-energy |
| WoS            | Web of Science |
| CNKI            | China National Knowledge Internet |
| SNCR           | Selective noncatalytic reduction |
| PSO            | Particle swarm optimization |
| PCA            | Principal component analysis |
| PLS            | Partial least squares |

## Page 32

NN Neural network  
RBFNN Radial basis function neural network  
MNN Modular neural network  
LS-SVM Least square-support vector machine  
DBN Deep belief network  
DFR-clfc Deep forest regression based on cross-layer full connection  
IDFR Improved deep forest regression  
SVM Support vector machine  
TM Tree-based model  
FL Fuzzy logic  
FNN Fuzzy neural network  
DL Deep learning  
FT Furnace temperature  
FGOC Flue gas oxygen content  
SF Steam flow  
CLP Combustion line position  
MISO Multi-input single-output  
LS-SVR Least squares-support vector regression  
LSTM Long short-term memory network  
RBF Radial basis function  
MIMO Multi-input multi-output  
RF Random forest  
GBDT Gradient boost decision tree  
CVMSW Calorific value of municipal solid waste  
ANFIS Adaptive network based fuzzy inference system  
ANN Artificial neural network  
TMSWL Thickness of the municipal solid waste layer  
CEMS Continuous emission monitoring system  
DXN Dioxin  
VOCs Volatile organic compounds  
CO Carbon monoxide  
BPNN Back propagation neural network  
SVR Support vector regression  
APCDs Air pollution control devices  
HRR HRR  
ACC Automatic combustion control  
SISO Single-input and single-output  
HSIC Human simulated intelligent controller  
LMPC Linear model predictive control  
NMPC Nonlinear model predictive control  
PID Proportional integral differential  
DCS Distributed control system  
AD Air distribution  
MD Material distribution  
CBR Case-based reasoning  
CV Controlled variables  
GANs Generative adversarial networks  
DFC Deep forest classification  
CBR Case-based reasoning  
RWNRN Random weight neural network  
MSPM Multivariate statistical process monitoring  
VSG Virtual sample generation  

References  
1. Turing, A.M. Computing Machinery and Intelligence. Mind 1950, 49, 433–460. [CrossRef]  
2. Cioffi, R.; Travaglioni, M.; Piscitelli, G.; Petrillo, A.; De Felice, F. Artificial Intelligence and Machine Learning Applications in Smart Production: Progress, Trends, and Directions. Sustainability 2020, 12, 492. [CrossRef]

## Page 33

3. Yang, T.; Yi, X.; Lu, S.; Johansson, K.H.; Chai, T. Intelligent Manufacturing for the Process Industry Driven by Industrial Artificial Intelligence. Engineering 2021, 7, 1224–1230. [CrossRef]
4. Zhao, C. Perspectives on Nonstationary Process Monitoring in the Era of Industrial Artificial Intelligence. J. Process Control 2022, 116, 255–272. [CrossRef]
5. Lee, J.; Davari, H.; Singh, J.; Pandhare, V. Industrial Artificial Intelligence for Industry 4.0-Based Manufacturing Systems. Manuf. Lett. 2018, 18, 20–23. [CrossRef]
6. Ahmed, I.; Jeon, G.; Piccialli, F. From Artificial Intelligence to Explainable Artificial Intelligence in Industry 4.0: A Survey on What, How, and Where. IEEE Trans. Ind. Inform. 2022, 18, 5031–5042. [CrossRef]
7. Yang, Z.; Ge, Z. On Paradigm of Industrial Big Data Analytics: From Evolution to Revolution. IEEE Trans. Ind. Inform. 2022, 18, 8373–8388. [CrossRef]
8. Gill, S.S.; Tuli, S.; Xu, M.; Singh, I.; Singh, K.V.; Lindsay, D.; Tuli, S.; Smirnova, D.; Singh, M.; Jain, U.; et al. Transformative Effects of IoT, Blockchain and Artificial Intelligence on Cloud Computing: Evolution, Vision, Trends and Open Challenges. Internet Things 2019, 8, 100118. [CrossRef]
9. Misra, N.; Dixit, Y.; Al-Mallah, A.; Bhullar, M.S.; Upadhyay, R.; Martynenko, A. IoT, Big Data, and Artificial Intelligence in Agriculture and Food Industry. IEEE Internet Things J. 2020, 9, 6305–6324. [CrossRef]
10. Gómez-Sanabria, A.; Kiesewetter, G.; Klimont, Z.; Schoepp, W.; Haberl, H. Potential for Future Reductions of Global GHG and Air Pollutants from Circular Waste Management Systems. Nat. Commun. 2022, 13, 106. [CrossRef]
11. Naveenkumar, R.; Iyyappan, J.; Pravin, R.; Kadry, S.; Han, J.; Sindhu, R.; Awasthi, M.K.; Rokhum, S.L.; Baskar, G. A Strategic Review on Sustainable Approaches in Municipal Solid Waste Management and Energy Recovery: Role of Artificial Intelligence, Economic Stability and Life Cycle Assessment. Bioresour. Technol. 2023, 379, 129044. [CrossRef]
12. Walser, T.; Limbach, L.K.; Brogioli, R.; Erismann, E.; Flamigni, L.; Hattendorf, B.; Juchli, M.; Krumeich, F.; Ludwig, C.; Prikopsky, K.; et al. Persistence of Engineered Nanoparticles in a Municipal Solid-Waste Incineration Plant. Nat. Nanotechnol. 2012, 7, 520–524. [CrossRef]
13. Xia, H.; Tang, J.; Aljerf, L. Dioxin Emission Prediction Based on Improved Deep Forest Regression for Municipal Solid Waste Incineration Process. Chemosphere 2022, 294, 133716. [CrossRef] [PubMed]
14. Vilardi, G.; Verdone, N. Exergy Analysis of Municipal Solid Waste Incineration Processes: The Use of O₂-Enriched Air and the Oxy-Combustion Process. Energy 2022, 239, 122147. [CrossRef]
15. He, W.; Zheng, Y.; Liu, B.; Zhang, B. Effects of Garbage Classification on Air Pollutant Emissions from Garbage Incineration. China Environ. Sci. 2022, 42, 2433–2441.
16. Kumar, A.; Samadder, S.R. A Review on Technological Options of Waste to Energy for Effective Management of Municipal Solid Waste. Waste Manag. 2017, 69, 407–422. [CrossRef]
17. Liu, Y.; Sun, W.; Liu, J. Greenhouse Gas Emissions from Different Municipal Solid Waste Management Scenarios in China: Based on Carbon and Energy Flow Analysis. Waste Manag. 2017, 68, 653–661. [CrossRef] [PubMed]
18. Bajić, B.Ž.; Dodić, S.N.; Vučurović, D.G.; Dodić, J.M.; Grahovac, J.A. Waste-to-Energy Status in Serbia. Renew. Sustain. Energy Rev. 2015, 50, 1437–1444. [CrossRef]
19. Kalyani, K.A.; Pandey, K.K. Waste to Energy Status in India: A Short Review. Renew. Sustain. Energy Rev. 2014, 31, 113–120. [CrossRef]
20. Ministry of Ecology and Environment. Automatic Monitoring Data Disclosure Platform for Domestic Waste Incineration Power Plants. Available online: https://ljgk.envsc.cn/ (accessed on 30 December 2022).
21. Long, J.; Du, H.; Zou, X.; Huang, J. Systematic Study on Carbon Emission Reduction of Municipal Solid Waste Treatment. Bull. Chin. Acad. Sci. 2022, 37, 1143–1153.
22. Wang, J.; Nketiah, E.; Cai, X.; Obuobi, B.; Adu-Gyamfi, G.; Adjei, M. What establishes citizens' household intention and behavior regarding municipal solid waste separation? A case study in Jiangsu province. J. Clean. Prod. 2023, 423, 138642. [CrossRef]
23. Khandelwal, H.; Dhar, H.; Thalla, A.K.; Kumar, S. Application of Life Cycle Assessment in Municipal Solid Waste Management: A Worldwide Critical Review. J. Clean. Prod. 2019, 209, 630–654. [CrossRef]
24. Kolekar, K.; Hazra, T.; Chakrabarty, S. A Review on Prediction of Municipal Solid Waste Generation Models. Procedia Environ. Sci. 2016, 35, 238–244. [CrossRef]
25. Meng, X.; Tang, J.; Qiao, J. NOx Emissions Prediction with a Brain-Inspired Modular Neural Network in Municipal Solid Waste Incineration Processes. IEEE Trans. Ind. Inform. 2021, 18, 4622–4631. [CrossRef]
26. Leskens, M.; van Kessel, L.; Bosgra, O. Model Predictive Control as a Tool for Improving the Process Operation of MSW Combustion Plants. Waste Manag. 2005, 25, 788–798. [CrossRef] [PubMed]
27. Cui, Y.; Meng, X.; Qiao, J. Multi-Condition Operational Optimization with Adaptive Knowledge Transfer for Municipal Solid Waste Incineration Process. Expert Syst. Appl. 2024, 238, 121783. [CrossRef]
28. Tavares, G.; Zsigraivóá, Z.; Semiao, V.; da Graca Carvalho, M. Monitoring, Fault Detection and Operation Prediction of Msw Incinerators Using Multivariate Statistical Methods. Waste Manag. 2011, 31, 1635–1644. [CrossRef] [PubMed]
29. Liu, M.Y.; Lu, H.J.; Deng, Q.K.; Ji, S.; Qin, L.B.; Wan, Y. Shear strength, water permeability and microstructure of modified municipal sludge based on industrial solid waste containing calcium used as landfill cover materials. Waste Manag. 2022, 145, 20–28. [CrossRef] [PubMed]

## Page 34

30. Yang, Y.; Goh, Y.; Zakaria, R.; Nasserzadeh, V.; Swithenbank, J. Mathematical Modelling of MSW Incineration on a Travelling Bed. Waste Manag. 2002, 22, 369–380. [CrossRef] [PubMed]  
31. Hunsinger, H.; Jay, K.; Vehlow, J. Formation and Destruction of PCDD/F inside a Grate Furnace. Chemosphere 2002, 46, 1263–1272. [CrossRef] [PubMed]  
32. Sun, J.; Meng, X.; Qiao, J. Soft Sensor Method of Main Steam Flow Based on Mean Impact Value and Radial Basis Function Neural Network. Control Eng. China 2022, 29, 1829–1834.  
33. Qian, D.; Sun, Z. A Waste Incineration Intelligent Control System. Inf. Control 1993, 22, 374–377.  
34. Ding, H.; Tang, J.; Xia, H.; Qiao, J. Modeling of MIMO Controlled Object in Municipal Solid Waste Incineration Process Based on TS-FNN. Control Theory Appl. 2022, 39, 1529–1540.  
35. You, H.; Ma, Z.; Tang, Y.; Wang, Y.; Yan, J.; Ni, M.; Cen, K.; Huang, Q. Comparison of ANN (MLP), ANFIS, SVM, and RF Models for the Online Classification of Heating Value of Burning Municipal Solid Waste in Circulating Fluidized Bed Incinerators. Waste Manag. 2017, 68, 186–197. [CrossRef]  
36. Chen, J.; Tang, J.; Xia, H.; Wang, D.; Wang, T.; Xu, W. Cascade Transfer Function Models of MSWI Process Based on Weight Adaptive Particle Swarm Optimization. In Proceedings of the 2021 China Automation Congress (CAC), Beijing, China, 22–24 October 2021; pp. 5553–5558.  
37. Wang, H.; Zhang, Y.; Wang, H. A s Study of GA-BP Based Prediction Model of Dioxin Emission from MSW Incinerator. Microcomput. Inf. 2008, 24, 222–224.  
38. Duan, H.; Meng, X.; Tang, J.; Qiao, J. Prediction of NOx Concentration Using Modular Long Short-Term Memory Neural Network for Municipal Solid Waste Incineration. Chin. J. Chem. Eng. 2023, 56, 46–57. [CrossRef]  
39. Duan, H.; Tang, J.; Qiao, J. Recognition of Combustion Condition in MSWI Process Based on Multi-Scale Color Moment Features and Random Forest. In Proceedings of the 2019 Chinese Automation Congress (CAC), Hangzhou, China, 22–24 November 2019; pp. 2542–2547.  
40. Wu, Q. Application Study of PSO Improving Based Intelligent Algorithm in Incineration Pollution Control. J. Chongqing Univ. Technol. (Nat. Sci.) 2018, 12, 133–138.  
41. Zhang, D.; Yan, J.; Chi, Y.; Cen, K. Prediction of NOx emission in a MSW-fired fluidized bed with nonlinear theory. Power Syst. Eng. 2004, 20, 1–3.  
42. Xia, H.; Tang, J.; Qiao, J.; Yan, A.; Guo, Z. Soft Measuring Method of Dioxin Emission Concentration for MSWI Process Based on RF and GBDT. In Proceedings of the 2020 Chinese Control and Decision Conference (CCDC), Hefei, China, 22–24 August 2020; pp. 2173–2178.  
43. Cui, Y.Y.; Meng, X.; Qiao, J.F. The Intelligent Optimization Setting Method of Air Flow for Municipal Solid Wastes Incineration Process. Control Decis. 2023, 38, 318–326.  
44. Tao, H.; Sun, W.; Zhao, J.; Chen, X.; Yang, Y. Process Control Using BP Neural Networks for Incineration of Municipal Solid Waste. Comput. Appl. Chem. 2008, 7, 859–862.  
45. Xia, H.; Tang, J.; Cong, Q.; Qiao, J.; Xu, Z. Dioxin Emission Concentration Forecasting Model for MSWI Process with Random Forest-Based Transfer Learning. In Proceedings of the 2020 39th Chinese Control Conference (CCC), Shenyang, China, 27–29 July 2020; pp. 5724–5729.  
46. Giantomassi, A.; Ippoliti, G.; Longhi, S.; Bertini, I.; Pizzuti, S. On-Line Steam Production Prediction for a Municipal Solid Waste Incinerator by Fully Tuned Minimal RBF Neural Networks. J. Process Control 2011, 21, 164–172. [CrossRef]  
47. Xiao, X.; Lu, J.; Hai, J.; Liao, L. Prediction of Dioxin Emissions in Flue Gas from Waste Incineration Based on Support Vector Regression. Renew. Energy Resour. 2017, 35, 1107–1114.  
48. Wang, T.; Tang, J.; Xia, H. Key Controlled Variable Model of MSWI Process Based on Ensembled Decision Tree Algorithm. In Proceedings of the 2021 China Automation Congress (CAC), Beijing, China, 22–24 October 2021; pp. 5038–5043.  
49. Anderson, S.R.; Kadirkamanathan, V.; Chipperfield, A.; Sharifi, V.; Swithenbank, J. Multi-Objective Optimization of Operational Variables in a Waste Incineration Plant. Comput. Chem. Eng. 2005, 29, 1121–1130. [CrossRef]  
50. Bunsan, S.; Chen, W.Y.; Chen, H.W.; Chuang, Y.H.; Grisdanurak, N. Modeling the Dioxin Emission of a Municipal Solid Waste Incinerator Using Neural Networks. Chemosphere 2013, 92, 258–264. [CrossRef] [PubMed]  
51. Rostami, A.; Baghban, A. Application of a Supervised Learning Machine for Accurate Prognostication of Higher Heating Values of Solid Wastes. Energy Sources Part A Recovery Util. Environ. Eff. 2018, 40, 558–564. [CrossRef]  
52. Annunziato, M.; Bertini, I.; Pannicelli, A.; Pizzuti, S. A Nature-Inspired-Modeling-Optimization-Control System Applied to a Waste Incinerator Plant. In Proceedings of the 2nd European Symposium NiSIS, Tenerife, Spain, 29 November–2 December 2006; Volume 6, pp. 1–6.  
53. Zhou, Z. Study on Diagnosis of Combustion State in Refuse Incinerator Based on Digital Image Processing and Artificial Intelligence. Master's Thesis, Southeast University, Nanjing, China, 2015.  
54. Tang, J.; Qiao, J.; Guo, Z. Dioxin Emission Concentration Soft Measurement Based on Multi-Source Latent Feature Selective Ensemble Modeling for Municipal Solid Waste Incineration Process. Acta Autom. Sin. 2022, 48, 223–238.  
55. Ono, H.; Ohnishi, T.; Terada, Y. Combustion Control of Refuse Incineration Plant by Fuzzy Logic. Fuzzy Sets Syst. 1989, 32, 193–206. [CrossRef]  
56. Ding, L.; Zhang, W.; Zang, L.; Chen, J. Prediction of Household Waste Combustible Component Calorific Value Based on Artificial Neural Network. Chin. J. Environ. Eng. 2016, 10, 899–905.

## Page 35

57. Yan, A.; Hu, K. Multi-Objective Optimization Setting Method for Temperature Control of Municipal Solid Waste Incinerator. Control Theory Appl. 2023, 40, 693–701.  
58. Onishi, K. Fuzzy Control of Municipal Refuse Incineration Plant. Autom. Meas. Control Soc. 1991, 27, 326–332.  
59. Qiao, J.; Guo, Z.; Tang, J. Dioxin Emission Concentration Measurement Approaches for Municipal Solid Wastes Incineration Process: A Survey. Acta Autom. Sin. 2020, 46, 1063–1089.  
60. He, H.; Meng, X.; Tang, J.; Qiao, J.; Guo, Z. Prediction of MSWI Furnace Temperature Based on TS Fuzzy Neural Network. In Proceedings of the 2020 39th Chinese Control Conference (CCC), Shenyang, China, 27–29 July 2020; pp. 5701–5706.  
61. Ono, H. Diagnosis System of Abnormality in Refuse Incineration Plant Using Fuzzy Logic. JSME Int. J. Ser. C Dyn. Control Robot. Des. Manuf. 1994, 37, 307–314. [CrossRef]  
62. Xie, H.; Huang, Q.; Lin, X.; Li, X.; Yan, J. Study on the Calorific Value Prediction of Municipal Solid Wastes Byimage Deep Learning. CIESC J. 2021, 72, 2773–2782.  
63. Duan, H.; Qiao, J.; Meng, X.; Tang, J. Soft measurement of nitrogen oxides in municipal solid waste incineration process using modular neural network. In Proceedings of the CCDC 2019–31st Chinese Control and Decision Conference, Nanchang, China, 3–5 June 2019.  
64. Zhao, J.; Huang, J.; Sun, W. On-Line Early Fault Detection and Diagnosis of Municipal Solid Waste Incinerators. Waste Manag. 2008, 28, 2406–2414. [CrossRef]  
65. Shen, K.; Lu, J.; Dong, T.; Chang, P. A Fuzzy Control System for Stabilizing Combustion of Destructor. Electr. Power 2003, 36, 47–50.  
66. Tang, J.; Xia, H.; Zhang, J.; Qiao, J.; Yu, W. Deep Forest Regression Based on Cross-Layer Full Connection. Neural Comput. Appl. 2021, 33, 9307–9328. [CrossRef]  
67. Hu, Q.; Long, J.; Wang, S.; He, J.; Bai, L.; Du, H.; Huang, Q. A Novel Time-Span Input Neural Network for Accurate Municipal Solid Waste Incineration Boiler Steam Temperature Prediction. J. Zhejiang Univ.-Sci. A 2021, 22, 777–791. [CrossRef]  
68. Wang, Y.; Ma, X.; Liao, Y. Layered Fuzzy Control System of Destructor. Ind. Furn. 2004, 26, 29–34.  
69. Ding, C.; Yan, A. Characteristic Variable Selection Method and Predictive Modeling for Municipal Solid Waste Heat Value. J. Beijing Univ. Technol. 2021, 47, 874–885.  
70. Sun, J.; Meng, X.; Qiao, J. Prediction of Oxygen Content Using Weighted PCA and Improved LSTM Network in MSWI Process. IEEE Trans. Instrum. Meas. 2021, 70, 2507512. [CrossRef]  
71. Shen, K.; Lu, J.; Li, Z.; Liu, G. An Adaptive Fuzzy Approach for the Incineration Temperature Control Process. Fuel 2005, 84, 1144–1150. [CrossRef]  
72. Guo, H.; Tang, J.; Ding, H.; Qiao, J. Combustion States Recognition Method of Mswi Process Based on Mixed Data Enhancement. Acta Autom. Sin. 2022.  
73. Dai, Q.; Wang, J. Fuzzy-PID Control on Garbage Incineration Temperature. J. Hefei Univ. (Compr. ED) 2008, 3, 39–42.  
74. Ding, C.; Yan, A. Fault Detection in the MSW Incineration Process Using Stochastic Configuration Networks and Case-Based Reasoning. Sensors 2021, 21, 7356. [CrossRef]  
75. Bardi, S.; Astolfi, A. Modeling and Control of a Waste-to-Energy Plant [Applications of Control]. IEEE Control Syst. Mag. 2010, 30, 27–37.  
76. Zhao, C.; Han, H.; Zhou, P.; Liu, Y.; Shang, C. Intelligent Modeling And Control Methods And Applications of Complex Industrial Processes. Control Eng. China 2022, 29, 577–580.  
77. Sun, B.; Zhang, B.; Yang, C.; Gui, W. Discussion on Modeling and Optimal Control of Nonferrous Metallurgical Purification Process. Acta Autom. Sin. 2017, 43, 880–892.  
78. Liu, Q.; Qin, S. Perspectives on Big Data Modeling of Process Industries. Acta Autom. Sin. 2016, 42, 161–171.  
79. Guo, H.T.; Tang, J.; Xia, H.; Qiao, J.F. Combustion Line Extreme Abnormal Flame Image Adversarial Generation for Municipal Solid Waste Incineration Processes. Proc. CSEE 2024, 1–12, to be published.  
80. El Asri, R.; Baxter, D. Process Control in Municipal Solid Waste Incinerators: Survey and Assessment. Waste Manag. Res. 2004, 22, 177–185. [CrossRef] [PubMed]  
81. Hu, L.; Tong, A.; Liu, H.; Lin, X. Modeling and Control of Combustion Temperature System of Circulating Fluidized Bed Boiler. Comput. Simul. 2019, 36, 112–116.  
82. Tang, Z.; Zhang, B.; Cao, S.; Wang, G.; Zhao, B. Furnace Temperature Modeling Based on Multi-Model Intelligent Combination Algorithm. CIESC J. 2019, 70, 301–310.  
83. Rogaume, T.; Jabouille, F.; Torero, J. Identification of Two Combustion Regimes Depending of the Excess Air of Combustion during Waste Incineration. In Proceedings of the Eurotherm Seminar-Reactive Heat Transfer in Porous Media, Albi, France, 4–6 June 2007; pp. 1–8.  
84. Yang, B.; Luo, J.; Yao, X.; Zhang, Y.; Liu, H. Prediction of Main Steam Parameters Based on Incineration MSW Operation Parameters. Nonferrous Metall. Equip. 2021, 35, 15–19.  
85. Miyamoto, Y.; Nishino, K.; Sawai, T.; Nambu, E. Development of “AI-VISION” for Fluidized-Bed Incinerator. In Proceedings of the 1996 IEEE/SICE/RSJ International Conference on Multisensor Fusion and Integration for Intelligent Systems, Washington, DC, USA, 8–11 December 1996; Cat. No. 96TH8242. pp. 72–77.  
86. Leskens, M.; Van Kessel, L.; Van den Hof, P. MIMO Closed-Loop Identification of an MSW Incinerator. Control Eng. Pract. 2002, 10, 315–326. [CrossRef]

## Page 36

87. Qian, F.; Du, W.; Zhong, W.; Tang, Y. Problems and Challenges of Smart Optimization Manufacturing in Petrochemical Industries. Acta Autom. Sin. 2017, 43, 893–901.  
88. Qian, F. Smart and Optimal Manufacturing: The Key for the Transformation and Development of the Process Industry. Engineering 2017, 3, 151. [CrossRef]  
89. Wang, D.; Li, X.; Yang, W. Review of Heating Value Estimating Models for Municipal Solid Waste. Adv. New Renew. Energy 2022, 10, 69–79.  
90. Chang, Y.F.; Lin, C.J.; Chyan, J.; Chen, I.; Chang, J.E. Multiple Regression Models for the Lower Heating Value of Municipal Solid Waste in Taiwan. J. Environ. Manag. 2007, 85, 891–899. [CrossRef]  
91. Chen, L.; Guo, F.; Li, X.; Xu, R.; Liu, J. Design and Application of Waste Incinerator Control Scheme Based on Waste Heat Value Calculation. Instrum. Stand. Metrol. 2017, 26–27, 45.  
92. Zeng, W.; Tian, S.; Yuan, Y.; Chang, W. Design and Implementation of ACC System for Waste Incinerator. Therm. Power Gener. 2019, 48, 109–113.  
93. Van Kessel, L.; Leskens, M.; Brem, G. On-Line Calorific Value Sensor and Validation of Dynamic Models Applied to Municipal Solid Waste Combustion. Process Saf. Environ. Prot. 2002, 80, 245–255. [CrossRef]  
94. Dong, C.; Jin, B. Prediction of the Heating Value of Municipal Solid Waste (MSW) with the Use of a Neural Network Method. J. Eng. Therm. Energy Power 2002, 17, 275–278.  
95. Dong, C.; Jin, B.; Li, D. Predicting the Heating Value of MSW with a Feed Forward Neural Network. Waste Manag. 2003, 23, 103–106. [CrossRef] [PubMed]  
96. Zhang, Y.H.; Zhang, Y.F.; Wang, H. Research and Application of the LHV of MSW Calculation Model Based on Neural Network. Electr. Power Constr./Dianli Jianshe 2010, 31, 94–97.  
97. Ma, X.; Xie, Z. Prediction Models for the Heating Values of Municipal Refuse Based on BP Neural Network. Keji Daobao/Sci.Technol. Rev. 2012, 30, 46–50.  
98. Akkaya, E.; Demir, A. Predicting the Heating Value of Municipal Solid Waste-Based Materials: An Artificial Neural Network Model. Energy Sources Part A Recovery Util. Environ. Eff. 2010, 32, 1777–1783. [CrossRef]  
99. Feng, Y. Research on control method of waste incinerator based on automatic process. China Electr. Equip. Ind. 2022, 63–66.  
100. Zhang, L. Combustion State Monitoring and Modeling of Municipal Solid Waste Incineration Units. Master's Thesis, North China Electric Power University, Beijing, China, 2021.  
101. Ying, Y.; Lin, X.; Wu, A.; Li, X. Review and Outlook on Municipal Solid Waste Smart Incineration. CIESC J. 2021, 72, 886–900.  
102. Matsumura, S.; Iwahara, T.; Ogata, K.; Fujii, S.; Suzuki, M. Improvement of De-NOx Device Control Performance Using a Software Sensor. Control Eng. Pract. 1998, 6, 1267–1276. [CrossRef]  
103. Huselstein, E.; Garnier, H.; Richard, A.; Guernion, P. Experimental Modeling of NOx Emissions in Municipal Solid Waste Incinerator. IFAC Proc. Vol. 2002, 35, 89–94. [CrossRef]  
104. Rao, G.P.; Unbehauen, H. Identification of Continuous-Time Systems. IEE Proc.-Control Theory Appl. 2006, 153, 185–220. [CrossRef]  
105. Wang, B.; Wang, P.; Xie, L.H.; Lin, R.B.; Lv, J.; Li, J.R.; Chen, B. A Stable Zirconium Based Metal-Organic Framework for Specific Recognition of Representative Polychlorinated Dibenzo-p-Dioxin Molecules. Nat. Commun. 2019, 10, 3861. [CrossRef]  
106. Hu, H.; Wen, X.; Luo, Q. Waste Incineration: Best Available Techniques for Integrated Pollution Prevention and Control; Chemical Industry Press Co., Ltd.: Beijing, China, 2009.  
107. Zhang, R.; Tang, J.; Xia, H.; Pan, X.; Yu, W.; Qiao, J. CO Emission Predictions in Municipal Solid Waste Incineration Based on Reduced Depth Features and Long Short-Term Memory Optimization. Neural Comput. Appl. 2024, 1–26. [CrossRef]  
108. Antonioni, G.; Guglielmi, D.; Cozzani, V.; Stramigioli, C.; Corrente, D. Modelling and Simulation of an Existing MSWI Flue Gas Two-Stage Dry Treatment. Process Saf. Environ. Prot. 2014, 92, 242–250. [CrossRef]  
109. Liang, Z.; Ma, X. Mathematical Modeling of MSW Combustion and SNCR in a Full-Scale Municipal Incinerator and Effects of Grate Speed and Oxygen-Enriched Atmospheres on Operating Conditions. Waste Manag. 2010, 30, 2520–2529. [CrossRef] [PubMed]  
110. Ma, W.; Liu, X.; Ma, C.; Gu, T.; Chen, G. Basic: A Comprehensive Model for SO\(_x\) Formation Mechanism and Optimization in Municipal Solid Waste (MSW) Combustion. ACS Omega 2022, 7, 3860–3871. [CrossRef] [PubMed]  
111. Ma, Y.; Wang, P.; Lin, X.; Chen, T.; Li, X. Formation and Inhibition of Polychlorinated-p-Dibenzodioxins and Dibenzofurans from Mechanical Grate Municipal Solid Waste Incineration Systems. J. Hazard. Mater. 2021, 403, 123812. [CrossRef] [PubMed]  
112. Zhang, H.J.; Ni, Y.W.; Chen, J.P.; Zhang, Q. Influence of Variation in the Operating Conditions on PCDD/F Distribution in a Full-Scale MSW Incinerator. Chemosphere 2008, 70, 721–730. [CrossRef]  
113. Xia, H.; Tang, J.; Yu, W.; Qiao, J.F. Online Measurement of Dioxin Emission in Solid Waste Incineration Using Fuzzy Broad Learning. IEEE Trans. Ind. Inform. 2024, 20, 358–368. [CrossRef]  
114. Hasberg, W.; May, H.; Dorn, I. Description of the Residence-Time Behaviour and Burnout of PCDD, PCDF and Other Higher Chlorinated Aromatic Hydrocarbons in Industrial Waste Incineration Plants. Chemosphere 1989, 19, 565–571. [CrossRef]  
115. Chang, N.-B.; Huang, S.-H. Statistical Modelling for the Prediction and Control of PCDDs and PCDFs Emissions from Municipal Solid Waste Incinerators. Waste Manag. Res. 1995, 13, 379–400. [CrossRef]  
116. Ishikawa, R.; Buekens, A.; Huang, H.; Watanabe, K. Influence of Combustion Conditions on Dioxin in an Industrial-Scale Fluidized-Bed Incinerator: Experimental Study and Statistical Modelling. Chemosphere 1997, 35, 465–477. [CrossRef]

## Page 37

117. Chang, N.B.; Chen, W. Prediction of PCDDs/PCDFs Emissions from Municipal Incinerators by Genetic Programming and Neural Network Modeling. Waste Manag. Res. 2000, 18, 341–351. [CrossRef]  
118. Chai, T.; Liu, Q.; Ding, J.; Lu, S.; Song, Y.; Zhang, Y. Perspectives on Industrial-Internet-Driven Intelligent Optimized manufacturing Mode for Process Industries. Sci. Sin. Technol. 2022, 52, 14–25. [CrossRef]  
119. Ghouleh, Z.; Shao, Y. Turning Municipal Solid Waste Incineration into a Cleaner Cement Production. J. Clean. Prod. 2018, 195, 268–279. [CrossRef]  
120. Li, G.; Wu, Q.; Wang, S.; Li, Z.; Liang, H.; Tang, Y.; Zhao, M.; Chen, L.; Liu, K.; Wang, F. The Influence of Flue Gas Components and Activated Carbon Injection on Mercury Capture of Municipal Solid Waste Incineration in China. Chem. Eng. J. 2017, 326, 561–569. [CrossRef]  
121. Li, W.; Sun, Y.; Huang, Y.; Shimaoka, T.; Wang, H.; Wang, Y.; Ma, L.; Zhang, D. Evaluation of Chemical Speciation and Environmental Risk Levels of Heavy Metals during Varied Acid Corrosion Conditions for Raw and Solidified/Stabilized MSWI Fly Ash. Waste Manag. 2019, 87, 407–416. [CrossRef] [PubMed]  
122. Dontriros, S.; Liktilersuang, S.; Janjaroen, D. Mechanisms of Chloride and Sulfate Removal from Municipal-Solid-Waste-Incineration Fly Ash (MSWI FA): Effect of Acid-Base Solutions. Waste Manag. 2020, 101, 44–53. [CrossRef] [PubMed]  
123. Yang, Z.; Tian, S.; Ji, R.; Liu, L.; Wang, X.; Zhang, Z. Effect of Water-Washing on the Co-Removal of Chlorine and Heavy Metals in Air Pollution Control Residue from MSW Incineration. Waste Manag. 2017, 68, 221–231. [CrossRef] [PubMed]  
124. Joseph, A.M.; Snellings, R.; Van den Heede, P.; Matthys, S.; De Belie, N. The Use of Municipal Solid Waste Incineration Ash in Various Building Materials: A Belgian Point of View. Materials 2018, 11, 141. [CrossRef] [PubMed]  
125. Quina, M.J.; Bontempi, E.; Bogush, A.; Schlumberger, S.; Weibel, G.; Braga, R.; Funari, V.; Hyks, J.; Rasmussen, E.; Lederer, J. Technologies for the Management of MSW Incineration Ashes from Gas Cleaning: New Perspectives on Recovery of Secondary Raw Materials and Circular Economy. Sci. Total Environ. 2018, 635, 526–542. [CrossRef]  
126. Zhang, Y.; Wang, L.; Chen, L.; Ma, B.; Zhang, Y.; Ni, W.; Tsang, D.C. Treatment of Municipal Solid Waste Incineration Fly Ash: State-of-the-Art Technologies and Future Perspectives. J. Hazard. Mater. 2021, 411, 125132. [CrossRef]  
127. Margallo, M.; Taddei, M.B.M.; Hernández-Pellón, A.; Aldaco, R.; Irabien, Á. Environmental Sustainability Assessment of the Management of Municipal Solid Waste Incineration Residues: A Review of the Current Situation. Clean Technol. Environ. Policy 2015, 17, 1333–1353. [CrossRef]  
128. Huber, F.; Blasenbauer, D.; Aschenbrenner, P.; Fellner, J. Complete Determination of the Material Composition of Municipal Solid Waste Incineration Bottom Ash. Waste Manag. 2020, 102, 677–685. [CrossRef]  
129. Luo, J.; Zeng, L.; Chen, Y. Development of Automatic Measuring Instrument for The Thermal Reduction Rate of Incineration Residue. China Meas. Test 2021, 47, 169–174.  
130. Sun, F.; Li, W.; Tan, H.; Chen, C.; Shen, D.; Long, Y. Rapid Evaluation Method of Domestic Waste Incineration Effect Based on Slag Image Processing. Acta Sci. Circumstantiae 2022, 42, 285–292.  
131. Huang, J. Analysis And Measures of Two Problems in The Operation of Grate Type Waste Incinerator. Sci. Technol. Innov. Her. 2017, 14, 82–83.  
132. Yang, Q.; Lv, Z. Several Methods for Reducing The Thermal Reduction Rate of The Slag in The Rotary Kiln Incineration. Light Ind. Sci. Technol. 2012, 28, 107–108.  
133. GB 18484-2020; Standard for Pollution Control on Hazardous Waste Incineration. National Standard: Beijing, China, 2020.  
134. Zhang, S.R.; Jiang, X.G.; Lv, G.J.; Liu, B.X.; Jin, Y.Q.; Yan, J.H. SO<sub>2</sub>, NOx, HF, HCl and PCDD/Fs Emissions during Co-combustion of Bituminous Coal and Pickling Sludge in a Drop Tube Furnace. Fuel 2016, 186, 91–99. [CrossRef]  
135. Guo, F.; Zhong, Z. Co-Combustion of Anthracite Coal and Wood Pellets: Thermodynamic Analysis, Combustion Efficiency, Pollutant Emissions and Ash Slagging. Environ. Pollut. 2018, 239, 21–29. [CrossRef]  
136. Johnke, B.; Grover, V.K.; Hogland, W. Current situation of waste incineration and energy recovery in Germany. In Recovering Energy from Waste: Various Aspects; Science Publishers: Plymouth, UK, 2002; pp. 195–200.  
137. Su, X. Optimization of Control System for Municipal Solid Waste Reciprocating Machinery Incinerator. Master's Thesis, Tsinghua University, Beijing, China, 2012.  
138. Samad, T.; Bauer, M.; Bortoff, S.; Di Cairano, S.; Fagiano, L.; Odgaard, P.F.; Rhinehart, R.R.; Sánchez-Peña, R.; Serbezov, A.; Ankersen, F.; et al. Industry Engagement with Control Research: Perspective and Messages. Annu. Rev. Control 2020, 49, 1–14. [CrossRef]  
139. Schuler, F.; Rampp, F.; Martin, J.; Wolfrum, J. Taccos—A Thermography-Assisted Combustion Control System for Waste Incinerators. Combust. Flame 1994, 99, 431–439. [CrossRef]  
140. Miyamoto, Y.; Kurosaki, Y.; Fujiyama, H.; Nanbu, E. Dynamic Characteristic Analysis and Combustion Control for a Fluidized Bed Incinerator. Control Eng. Pract. 1998, 6, 1159–1168. [CrossRef]  
141. Zipser, S.; Gommlich, A.; Matthes, J.; Keller, H. Combustion Plant Monitoring and Control Using Infrared and Video Cameras. IFAC Proc. Vol. 2006, 39, 249–254. [CrossRef]  
142. Zeng, W.; Xue, X.; Xue, J. Features of MSW Incineration Control in Stocker-Fired Boiler. Therm. Power Gener. 2004, 33, 57–58.  
143. Xu, R.; Liu, J. An Automatic Control Strategy for Combustion of Grate-Type Waste Incinerator. Instrum. Stand. Metrol. 2017, 5, 28–30.

## Page 38

144. Wang, H. Research on Extended Application of ACC Automatic Combustion Control System for Waste Incinerator. In Proceedings of the Annual Conference of Science and Technology of the Chinese Society of Environmental Sciences; Chinese Society of Environmental Sciences: Xi'an, China, 2019; Volume IV, pp. 3731–3735.  
145. Carrasco, F.; Llauó, X.; Poch, M. A Methodological Approach to Knowledge-Based Control and Its Application to a Municipal Solid Waste Incineration Plant. Combust. Sci. Technol. 2006, 178, 685–705. [CrossRef]  
146. Chang, P.; Lu, J.; Shen, K.; Li, Z. Research on Weight Factor Adaptive Control System of Incinerator Temperature. Boil. Technol. 2004, 35, 77–81.  
147. He, H.; Meng, X.; Tang, J.; Qiao, J. ET-RBF-PID-Based Control Method for Furnace Temperature of Municipal Waste Incineration Process. Control Theory Appl. 2022, 39, 2262–2273.  
148. Ni, Y.M.; Li, L. Garbage Incineration and Intelligent Fusion Strategy of Secondary Pollution Control. Adv. Mater. Res. 2014, 853, 323–328. [CrossRef]  
149. Xiao, Q.; Xu, H. Algorithm for Human-Simulated Intelligent Temperature Control of Incinerator Combustion Process of Urban Household Garbage. CAAI Trans. Intell. Syst. 2015, 10, 881–885.  
150. Wu, Q.; Xu, H. Intelligent Control Strategy of Incineration Process Pollution in Municipal Solid Waste. In Proceedings of the International Conference on Oriental Thinking and Fuzzy Logic: Celebration of the 50th Anniversary in the Era of Complex Systems and Big Data, Dalian, China, 17–20 August 2015; pp. 311–319.  
151. Sun, J.; Meng, X.; Qiao, J. Adaptive Predictive Control of Oxygen Content in Flue Gas for Municipal Solid Waste Incineration Process. Acta Autom. Sin. 2023, 49, 2338–2349.  
152. Chen, D. Fuzzy Logic Control of Batch-Feeding Refuse Incineration. In Proceedings of the 3rd International Symposium on Uncertainty Modeling and Analysis and Annual Conference of the North American Fuzzy Information Processing Society, College Park, MD, USA, 17–20 September 1995; pp. 58–63.  
153. Yang, X.; Soh, Y. Fuzzy Logic Control of Batch-Feeding Refuse Incineration Process. In Proceedings of the 2000 26th Annual Conference of the IEEE Industrial Electronics Society—IECON 2000—2000 IEEE International Conference on Industrial Electronics, Control and Instrumentation—21st Century Technologies, Nagoya, Japan, 22–28 October 2000; Volume 4, pp. 2684–2689.  
154. Watanabe, N. A Periodic Strategy for Combustion Control of Incinerators. In Proceedings of the SICE 2003 Annual Conference, Fukui, Japan, 4–6 August 2003; Cat. No. 03TH8734. Volume 1, pp. 526–529.  
155. Falconi, F.; Guillard, H.; Capitaneanu, S.; Raissi, T. Control Strategy for the Combustion Optimization for Waste-to-Energy Incineration Plant. IFAC-Pap. 2020, 53, 13167–13172. [CrossRef]  
156. Leskens, M.; Van Kessel, L.; Van den Hof, P.; Bosgra, O. Nonlinear Model Predictive Control with Moving Horizon State and Disturbance Estimation—With Application to MSW Combustion. IFAC Proc. Vol. 2005, 38, 291–296. [CrossRef]  
157. Leskens, M.; Van't Veen, P.; Van Kessel, L.; Bosgra, O.; Van den Hof, P. Improved Economic Operation of Mswc Plants with a New Model Based PID Control Strategy. IFAC Proc. Vol. 2010, 43, 655–660. [CrossRef]  
158. Ding, H.; Tang, J.; Qiao, J. Data-driven modeling and Self-Organizing Control Of Municipal Solid Waste Incineration Process. Acta Autom. Sin. 2023, 49, 550–566.  
159. Ding, H.; Tang, J.; Qiao, J. MIMO Modeling and Multi-Loop Control Based on Neural Network for Municipal Solid Waste Incineration. Control Eng. Pract. 2022, 127, 105280. [CrossRef]  
160. Wang, T.; Tang, J.; Xia, H. Multiple Input Multiple Output Control Method Based on Single Neuron Adaptive PID for Municipal Solid Waste Incineration Process. In Proceedings of the 2023 35th Chinese Control and Decision Conference (CCDC), Yichang, China, 20–22 May 2023; pp. 331–336.  
161. Xia, H. Development of Intelligent Air Volume Setting Method and Simulation Platform for Municipal Solid Waste Incineration. Master's Thesis, Beijing University of Technology, Beijing, China, 2020.  
162. Ding, C.; Yan, A.; Wang, D. Intelligent Optimization Setting Method of Secondary Air Volume in Municipal Solid Waste Incineration Process. Control Decis. 2022, 39, 49–58.  
163. Huang, W.; Ding, H.; Qiao, J. Large-Scale and Knowledge-Based Dynamic Multiobjective Optimization for MSWI Process Using Adaptive Competitive Swarm Optimization. IEEE Trans. Syst. Man Cybern. Syst. 2024, 54, 379–390. [CrossRef]  
164. Li, J. Application research for waste-to-energy plant Automatic Combustion Control system. Master's Thesis, South China University of Technology, Guangzhou, China, 2015.  
165. Ballester, J.; Garcia-Armingol, T. Diagnostic Techniques for the Monitoring and Control of Practical Flames. Prog. Energy Combust. Sci. 2010, 36, 375–411. [CrossRef]  
166. Pan, X.; Tang, J.; Xia, H.; Wang, T. Online Combustion Status Recognition of Municipal Solid Waste Incineration Process Using DFC Based on Convolutional Multi-Layer Feature Fusion. Sustainability 2023, 15, 16473. [CrossRef]  
167. Han, Z.; Li, J.; Zhang, B.; Hossain, M.M.; Xu, C. Prediction of Combustion State through a Semi-Supervised Learning Model and Flame Imaging. Fuel 2021, 289, 119745. [CrossRef]  
168. Sun, C.; Shang, J. Discussion on Furnace Temperature Monitoring Technology in Refuse Incinerator. Environ. Dev. 2019, 31, 138–140.  
169. Zheng, S.; Cai, W.; Sui, R.; Luo, Z.; Lu, Q. In-Situ Measurements of Temperature and Emissivity during MSW Combustion Using Spectral Analysis and Multispectral Imaging Processing. Fuel 2022, 323, 124328. [CrossRef]  
170. Yan, W.; Lou, C.; Cheng, Q.; Zhao, P.; Zhang, X. In Situ Measurement of Alkali Metals in an MSW Incinerator Using a Spontaneous Emission Spectrum. Appl. Sci. 2017, 7, 263. [CrossRef]

## Page 39

171. He, X.; Lou, C.; Qiao, Y.; Lim, M. In-Situ Measurement of Temperature and Alkali Metal Concentration in Municipal Solid Waste Incinerators Using Flame Emission Spectroscopy. Waste Manag. 2020, 102, 486–491. [CrossRef]  
172. Zhou, H.C.; Han, S.D.; Sheng, F.; Zheng, C.-G. Visualization of Three-Dimensional Temperature Distributions in a Large-Scale Furnace via Regularized Reconstruction from Radiative Energy Images: Numerical Studies. J. Quant. Spectrosc. Radiat. Transf. 2002, 72, 361–383. [CrossRef]  
173. Chen, J.C.; Lin, K.Y. Diagnosis for Monitoring System of Municipal Solid Waste Incineration Plant. Expert Syst. Appl. 2008, 34, 247–255. [CrossRef]  
174. Tao, H.; Sun, W.; Zhao, J.; Chen, X.; Yang, Y. Fault Diagnosis Using Expert System for Municipal Solid Waste Incineration. Environ. Sci. Technol. 2008, 31, 65–68.  
175. Qin, S.J. Survey on Data-Driven Industrial Process Monitoring and Diagnosis. Annu. Rev. Control 2012, 36, 220–234. [CrossRef]  
176. Liu, Q.; Chai, T.Y.; Qin, S.J.; Zhao, L.J. Progress of Data-Driven and Knowledge-Driven Process Monitoring and Fault Diagnosis for Industry Process. Control Decis. 2010, 25, 801–807+813.  
177. Fan, J.C.; Wang, Y.Q.; Qin, S.J. Combined Indices for ICA and Their Applications to Multivariate Process Fault Diagnosis. Acta Autom. Sin. 2013, 39, 494–501. [CrossRef]  
178. Industrial Internet Industry Alliance. Industrial Intelligence White Paper. Available online: https://www.miit.gov.cn/ztzl/rdzt/gyhlw/cgzs/art/2020/art_e1842c433fce43e39a45ce96be50213a.html (accessed on 26 April 2020).  
179. Chai, T.Y. Development Directions of Automation Science and Technology. Acta Autom. Sin. 2018, 44, 1923–1930.  
180. Chen, L.; Liu, Q.; Wang, L.; Zhao, J.; Wang, W. Data-Driven Prediction on Performance Indicators in Process Industry: A Survey. Acta Autom. Sin. 2017, 43, 944–954.  
181. Yu, W.; Zhao, C.; Huang, B. Stationary Subspace Analysis-Based Hierarchical Model for Batch Processes Monitoring. IEEE Trans. Control Syst. Technol. 2020, 29, 444–453. [CrossRef]  
182. Ajami, A.; Daneshvar, M. Data Driven Approach for Fault Detection and Diagnosis of Turbine in Thermal Power Plant Using Independent Component Analysis (ICA). Int. J. Electr. Power Energy Syst. 2012, 43, 728–735. [CrossRef]  
183. Zhao, C.; Sun, H. Dynamic Distributed Monitoring Strategy for Large-Scale Nonstationary Processes Subject to Frequently Varying Conditions under Closed-Loop Control. IEEE Trans. Ind. Electron. 2018, 66, 4749–4758. [CrossRef]  
184. Yu, W.; Zhao, C. Recursive Exponential Slow Feature Analysis for Fine-Scale Adaptive Processes Monitoring with Comprehensive Operation Status Identification. IEEE Trans. Ind. Inform. 2018, 15, 3311–3323. [CrossRef]  
185. Wang, X.; Ma, L.; Wang, B.; Wang, T. A Hybrid Optimization-Based Recurrent Neural Network for Real-Time Data Prediction. Neurocomputing 2013, 120, 547–559. [CrossRef]  
186. Ma, L.; Ma, Y.; Lee, K.Y. An Intelligent Power Plant Fault Diagnostics for Varying Degree of Severity and Loading Conditions. IEEE Trans. Energy Convers. 2010, 25, 546–554.  
187. Zhang, X.H.; Xu, Y.; He, Y.L.; Zhu, Q.X. Novel Manifold Learning Based Virtual Sample Generation for Optimizing Soft Sensor with Small Data. ISA Trans. 2021, 109, 229–241. [CrossRef]  
188. Tang, J.; Chai, T.; Yu, W.; Liu, Z.; Zhou, X. A Comparative Study That Measures Ball Mill Load Parameters through Different Single-Scale and Multiscale Frequency Spectra-Based Approaches. IEEE Trans. Ind. Inform. 2016, 12, 2008–2019. [CrossRef]  
189. Yuan, X.; Ge, Z.; Huang, B.; Song, Z.; Wang, Y. Semisupervised JITL Framework for Nonlinear Industrial Soft Sensing Based on Locally Semisupervised Weighted PCR. IEEE Trans. Ind. Inform. 2016, 13, 532–541. [CrossRef]  
190. Li, Y.F.; Guo, L.Z.; Zhou, Z.H. Towards Safe Weakly Supervised Learning. IEEE Trans. Pattern Anal. Mach. Intell. 2019, 43, 334–346. [CrossRef]  
191. Qi, G.J.; Luo, J. Small Data Challenges in Big Data Era: A Survey of Recent Progress on Unsupervised and Semi-Supervised Methods. IEEE Trans. Pattern Anal. Mach. Intell. 2020, 44, 2168–2187. [CrossRef]  
192. Liu, G.; Zhang, X.; Liu, Z. State of Health Estimation of Power Batteries Based on Multi-Feature Fusion Models Using Stacking Algorithm. Energy 2022, 259, 124851. [CrossRef]  
193. Heo, S.; Nam, K.; Loy-Benitez, J.; Yoo, C. Data-Driven Hybrid Model for Forecasting Wastewater Influent Loads Based on Multimodal and Ensemble Deep Learning. IEEE Trans. Ind. Inform. 2020, 17, 6925–6934. [CrossRef]  
194. Qin, L.; Lu, G.; Hossain, M.M.; Morris, A.; Yan, Y. A Flame Imaging-Based Online Deep Learning Model for Predicting NOx Emissions from an Oxy-Biomass Combustion Process. IEEE Trans. Instrum. Meas. 2021, 71, 2501811. [CrossRef]  
195. Li, J.; Hua, C.; Yang, Y.; Guan, X. Data-Driven Bayesian-Based Takagi–Sugeno Fuzzy Modeling for Dynamic Prediction of Hot Metal Silicon Content in Blast Furnace. IEEE Trans. Syst. Man Cybern. Syst. 2020, 52, 1087–1099. [CrossRef]  
196. Zhou, Z.-H.; Feng, J. Deep Forest. Natl. Sci. Rev. 2019, 6, 74–86. [CrossRef]  
197. Chen, C.P.; Liu, Z. Broad Learning System: An Effective and Efficient Incremental Learning System without the Need for Deep Architecture. IEEE Trans. Neural Netw. Learn. Syst. 2017, 29, 10–24. [CrossRef]  
198. Xia, H.; Tang, J.; Yu, W.; Qiao, J. Tree Broad Learning System for Small Data Modeling. IEEE Trans. Neural Netw. Learn. Syst. 2022. [CrossRef]  
199. Shi, Y.; Mi, Y.; Li, J.; Liu, W. Concept-Cognitive Learning Model for Incremental Concept Learning. IEEE Trans. Syst. Man Cybern. Syst. 2018, 51, 809–821. [CrossRef]  
200. Wang, G.; Qiao, J. An Efficient Self-Organizing Deep Fuzzy Neural Network for Nonlinear System Modeling. IEEE Trans. Fuzzy Syst. 2021, 30, 2170–2182. [CrossRef]

## Page 40

201. Xia, H.; Tang, J.; Aljef, L.; Wang, T.; Qiao, J.; Xu, Q.; Wang, Q.; Ukaogo, P. Investigation on Dioxins Emission Characteristic during Complete Maintenance Operating Period of Municipal Solid Waste Incineration. Environ. Pollut. 2023, 318, 120949. [CrossRef]  
202. Han, H.; Qin, C.; Sun, H.; Qiao, J. Adaptive Sliding Mode Control for Municipal Wastewater Treatment Process. Acta Autom. Sin. 2023, 49, 1010-1018.  
203. Han, H.; Liu, Z.; Li, J.; Qiao, J. Design of Syncretic Fuzzy-Neural Control for WWTP. IEEE Trans. Fuzzy Syst. 2021, 30, 2837-2849. [CrossRef]  
204. Yang, Q.; Cao, W.; Meng, W.; Si, J. Reinforcement-Learning-Based Tracking Control of Waste Water Treatment Process under Realistic System Conditions and Control Performance Requirements. IEEE Trans. Syst. Man Cybern. Syst. 2021, 52, 5284-5294. [CrossRef]  
205. Zhou, W.; Yi, J.; Yao, L.; Chen, G. Event-Triggered Optimal Control for the Continuous Stirred Tank Reactor System. IEEE Trans. Artif. Intell. 2021, 3, 228-237. [CrossRef]  
206. Li, D.; Wang, D.; Liu, L.; Gao, Y. Adaptive Finite-Time Tracking Control for Continuous Stirred Tank Reactor with Time-Varying Output Constraint. IEEE Trans. Syst. Man Cybern. Syst. 2019, 51, 5929-5934. [CrossRef]  
207. Wang, G.; Jia, Q.-S.; Qiao, J.; Bi, J.; Zhou, M. Deep Learning-Based Model Predictive Control for Continuous Stirred-Tank Reactor System. IEEE Trans. Neural Netw. Learn. Syst. 2020, 32, 3643-3652. [CrossRef]  
208. Zhou, P.; Zhang, S.; Wen, L.; Fu, J.; Chai, T.; Wang, H. Kalman Filter-Based Data-Driven Robust Model-Free Adaptive Predictive Control of a Complicated Industrial Process. IEEE Trans. Autom. Sci. Eng. 2021, 19, 788-803. [CrossRef]  
209. Zhou, P.; Guo, D.; Wang, H.; Chai, T. Data-Driven Robust M-LS-SVR-Based NARX Modeling for Estimation and Control of Molten Iron Quality Indices in Blast Furnace Ironmaking. IEEE Trans. Neural Netw. Learn. Syst. 2017, 29, 4007-4021. [CrossRef]  
210. Du, S.; Wu, M.; Chen, L.; Zhou, K.; Hu, J.; Cao, W.; Pedrycz, W. A Fuzzy Control Strategy of Burn-through Point Based on the Feature Extraction of Time-Series Trend for Iron Ore Sintering Process. IEEE Trans. Ind. Inform. 2019, 16, 2357-2368. [CrossRef]  
211. Zhao, C.; Hu, Y.; Zheng, J.; Chen, J. Data-Driven Operating Monitoring for Coal-Fired Power Generation Equipment: The State of the Art and Challenge. Acta Autom. Sin. 2022, 48, 2611-2633.  
212. Wen, L.; Zhou, P. Model-Free Adaptive Control of Molten Iron Quality Based on Multi-Parameter Sensitivity Analysis and GA Optimization. Acta Autom. Sin. 2021, 47, 2600-2613.  
213. Chai, T.Y. Industrial Process Control Systems: Research Status and Development Direction. Sci. Sin. Inf. 2016, 46, 1003-1015. [CrossRef]  
214. Gui, W.; Chen, X.; Yang, C.; Xie, Y. Knowledge Automation and Its Industrial Application. Sci. Sin. Inf. 2016, 46, 1016-1034.  
215. Xin, B.; Chen, J.; Peng, Z. Intelligent Optimized Control: Overview and Prospect. Acta Autom. Sin. 2013, 39, 1831-1848. [CrossRef]  
216. Cai, Z. Intelligent Control Principles and Applications; Publishing House of Electronics Industry: Beijing, China, 2007.  
217. Chai, T.Y. Artificial Intelligence Research Challenges in Intelligent Manufacturing Processes. Bull. Natl. Nat. Sci. Found. China 2018, 32, 251-256.  
218. Chai, T.Y.; Ding, J.L. Smart and Optimal Manufacturing for Process Industry. Strateg. Study Chin. Acad. Eng. 2018, 20, 51-58. [CrossRef]  
219. Gui, W.; Yue, W.; Xie, Y.; Zhang, H.; Yang, C. A Review of Intelligent Optimal Manufacturing for Aluminum Reduction Production. Acta Autom. Sin. 2018, 44, 1957-1970.  
220. Liu, W.; Wang, T.; Li, Z.; Ye, Z.; Peng, X.; Du, W. Distributed Optimization Subject to Inseparable Coupled Constraints: A Case Study on Plant-Wide Ethylene Process. IEEE Trans. Ind. Inform. 2022, 19, 5412-5421. [CrossRef]  
221. Xie, S.; Xie, Y.; Huang, T.; Gui, W. Multiobjective-Based Optimization and Control for Iron Removal Process under Dynamic Environment. IEEE Trans. Ind. Inform. 2020, 17, 569-577. [CrossRef]  
222. Zhou, K.; Chen, X.; Wu, M.; Cao, W.; Hu, J. A New Hybrid Modeling and Optimization Algorithm for Improving Carbon Efficiency Based on Different Time Scales in Sintering Process. Control Eng. Pract. 2019, 91, 104104. [CrossRef]  
223. Li, Y.; Zhang, S.; Zhang, J.; Yin, Y.; Xiao, W.; Zhang, Z. Data-Driven Multiobjective Optimization for Burden Surface in Blast Furnace with Feedback Compensation. IEEE Trans. Ind. Inform. 2019, 16, 2233-2244. [CrossRef]  
224. Zhou, H.; Zhang, H.; Yang, C. Hybrid-Model-Based Intelligent Optimization of Ironmaking Process. IEEE Trans. Ind. Electron. 2019, 67, 2469-2479. [CrossRef]  
225. Xie, S.; Xie, Y.; Huang, T.; Gui, W.; Yang, C. Coordinated Optimization for the Descent Gradient of Technical Index in the Iron Removal Process. IEEE Trans. Cybern. 2018, 48, 3313-3322. [CrossRef]  
226. Zheng, N.; Ding, J.; Chai, T. DMGAN: Adversarial Learning-Based Decision Making for Human-Level Plant-Wide Operation of Process Industries under Uncertainties. IEEE Trans. Neural Netw. Learn. Syst. 2020, 32, 985-998. [CrossRef]  
227. Lin, X.; Zhao, L.; Du, W.; Qian, F. Data-Driven Scheduling Optimization of Ethylene Cracking Furnace System. In Proceedings of the 2020 Chinese Control and Decision Conference (CCDC), Hefei, China, 22-24 August 2020; pp. 308-313.  
228. Kang, L.; Liu, D.; Wu, Y.; Zhao, Y.; Ping, G. Multi-Furnace Optimization in Silicon Single Crystal Production Plants by Power Load Scheduling. J. Process Control 2022, 117, 1-13. [CrossRef]  
229. Kong, W.; Chai, T.; Ding, J.; Yang, S. Multifurnace Optimization in Electric Smelting Plants by Load Scheduling and Control. IEEE Trans. Autom. Sci. Eng. 2014, 11, 850-862. [CrossRef]  
230. Han, S.; Choi, H.J.; Choi, S.K.; Oh, J.S. Fault Diagnosis of Planetary Gear Carrier Packs: A Class Imbalance and Multiclass Classification Problem. Int. J. Precis. Eng. Manuf. 2019, 20, 167-179. [CrossRef]

## Page 41

231. Qian, M.; Li, Y.-F. A Weakly Supervised Learning-Based Oversampling Framework for Class-Imbalanced Fault Diagnosis. *IEEE Trans. Reliab.* 2022, 71, 429–442. [CrossRef]  
232. Chen, C.; Cai, J. A Hybrid Cluster Variational Autoencoder Model for Monitoring the Multimode Blast Furnace System. *Processes* 2023, 11, 2580. [CrossRef]  
233. Huang, K.; Tao, Z.; Liu, Y.; Sun, B.; Yang, C.; Gui, W.; Hu, S. Adaptive Multimode Process Monitoring Based on Mode-Matching and Similarity-Preserving Dictionary Learning. *IEEE Trans. Cybern.* 2023, 53, 3974–3987. [CrossRef]  
234. Wang, S.; Wang, Y.; Tong, J.; Chang, Y. Fault Monitoring Based on the VLSW-MADF Test and DLPCPA for Multimodal Processes. *Sensors* 2023, 23, 987. [CrossRef]  
235. Han, Z.; Wang, H.; Shen, C.; Song, X.; Cao, L.; Yu, L. Attention Features Selection Oversampling Technique (AFS-O) for Rolling Bearing Fault Diagnosis with Class Imbalance. *Meas. Sci. Technol.* 2023, 35, 035002. [CrossRef]  
236. Rajagopalan, S.; Singh, J.; Purohit, A. VMD-Based Ensembled SMOTEBoost for Imbalanced Multi-Class Rotor Mass Imbalance Fault Detection and Diagnosis Under Industrial Noise. *J. Vib. Eng. Technol.* 2023, 1–22. [CrossRef]  
237. Kuang, J.; Xu, G.; Tao, T.; Wu, Q. Class-Imbalance Adversarial Transfer Learning Network for Cross-Domain Fault Diagnosis with Imbalanced Data. *IEEE Trans. Instrum. Meas.* 2021, 71, 3501111. [CrossRef]  

**Disclaimer/Publisher’s Note:** The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content.

