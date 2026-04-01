## Page 1

A life cycle-based comparison study of sludge recycling technology incorporating subjective and objective evaluations

Lishan Xiao<sup>a,b,\*</sup>, Su Xu<sup>c,d</sup>, Jiangfu Liao<sup>e</sup>

<sup>a</sup> School of Environmental and Geographical Sciences, Shanghai Normal University, Shanghai, 200234, China  
<sup>b</sup> Yangtze River Delta Urban Wetland Ecosystem National Field Scientific Observation and Research Station, 200234, Shanghai, China  
<sup>c</sup> Key Lab of Urban Environment and Health, Institute of Urban Environment, Chinese Academy of Sciences, Xiamen, 361021, China  
<sup>d</sup> Xiamen Key Lab of Urban Metabolism, Xiamen, 361021, China  
<sup>e</sup> Computer Engineering College, Jimei University, Xiamen, 361021, China

A R T I C L E I N F O

Handling Editor: Jing Meng

Keywords:  
Sludge management  
Life cycle assessment  
Decision making  
Climate change  
Optimization

A B S T R A C T

Inadequate land capacity and low sludge recycling rates have become a major global environmental challenge. Low organic sludge content and inadequate waste management policy mean that there is an urgent need to improve sludge solutions in China, which has the world's largest WWT capacity. Decision-makers face difficulties in selecting sustainable sludge-to-resource technologies given the existence of multiple social, environmental and economic objectives, and also in optimizing the allocation of sludge between different available technologies. In this paper we used a combined analytic hierarchic process (AHP) and entropy weight (EW) method to evaluate four recycling technologies: aerobic composting (AC), dry-incineration (DI), hydrothermal carbonization (HTC) and pyrolysis (PY), in terms of five economic, environmental and land resource indicators. The results showed that human toxicity was viewed as the most important indicator, while economic value of sludge product was the least important. HTC had the best overall performance of the evaluated technologies while PY was the least attractive. However, all four sludge recycling technologies showed greater potential for reducing carbon emissions and human toxicity than landfilling when sludge dewatering was included. Sensitivity analysis showed that adjustments to AHP weights only had a limited impact on the technical ranking. Finally, the result was further verified by a particle swarm optimization algorithm. Considering capacity constraints, the optimal proportion of the four technologies was found to be 44.9%, 42.7%, 0 and 12.4% for HTC, DI, PY and AC respectively. The paper demonstrates the effectiveness of combining subjective and objective methods to evaluate multiple indicators, providing decision-makers with a practical analysis framework for waste technology selection.

1. Introduction

Wastewater treatment (WWT) is responsible for about 3% of global electricity consumption (McCarty et al., 2011) and is an important source of greenhouse gases (GHGs) emissions (IPCC, 2014; Biru et al., 2017). As a by-product of WWT, sludge generation is rapidly increasing in both developing and developed countries. Sludge management accounts for the largest share of operational costs (Arias et al., 2021) and GHG emissions (Huang et al., 2023) in WWT. Consequently, implementing appropriate sludge management in WWT is considered to be a critical paradigm shift towards climate mitigation (Lu et al., 2018). Sludge landfilling remains the most common method globally, but the high concentration of leachate requires further treatment. Land application of sludge is also widely used for agricultural purposes as it contains essential nutrients such as nitrogen, phosphorus and potassium. However, over the past few years land application has declined due to the possibility of contamination from heavy metals, pharmaceuticals and personal care products. In contrast, sludge incineration is currently increasing, but this requires high standards of pollution emission control and high energy inputs for the drying process, which limits its potential application. For these and other reasons, the environmental and economic feasibility of sludge treatment methods varies between regions, making the selection of appropriate treatment methods challenging for policymakers (Liu et al., 2022). Much published research has focused on sludge nutrient recycling, and research on thermal treatment of sludge has also found that this method can successfully address challenges.

* Corresponding author. School of Environmental and Geographical Sciences, Shanghai Normal University, Shanghai, 200234, China.  
E-mail address: lxiao@shnu.edu.cn (L. Xiao).

https://doi.org/10.1016/j.jclepro.2024.143909  
Received 2 June 2023; Received in revised form 25 July 2024; Accepted 6 October 2024  
Available online 9 October 2024  
0959-6526/© 2024 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

associated with sludge management (Bagheri et al., 2023). Thermal treatment and land application (composting) are currently the most widely used recycling routes in China, with engineering practices in more than a dozen cities (Wei et al., 2020).

China has the world’s largest WWT capacity and produced 39 million tons sludge in 2019 (with 80% water content) (Wei et al., 2020), and the annual growth rate of sludge production (15.6%) far surpasses the rate of economic growth and urbanization. Due to the lack of official statistics, estimates regarding sludge disposal methods are often inconsistent and contradictory (Zhou et al., 2017), but the latest estimate indicates that 29.3% of sludge was used in land application and 26.7% was incinerated (Wei et al., 2020). These proportions are much lower than in most developed countries (for example, 53% sludge was reused, including direct agricultural application and composting, and 21% was incinerated in EU-15) (Kelessidis and Stasinakis, 2012; Wei et al., 2020). About 20% of sludge in China is still sent to landfill, but this figure is as high as 90% in some western provinces. The importance of appropriate sludge disposal has long been overlooked in WWT, resulting in approximately 35% of sludge not being appropriately managed, with illegal dumping remaining a common practice (Yang et al., 2015; Zhang et al., 2016; Fang et al., 2019; Qu et al., 2019). The latest version of the National Solid Waste Prevention and Control Law in China has proposed limits on landfill capacity, implying that in future significant amounts of sludge will no longer be sent to landfill, exacerbating the disposal problem. Limited landfill capacity and a low sludge recycling rate significantly counterbalance the positive benefits of increasing China’s WWTP capacity. As the organic content in Chinese sludge is 30–50% (much lower than the typical value of 60–70% in developed countries), anaerobic digestion is less efficient (Lu et al., 2019). The high water content and low heat value of the sludge also pose challenges for both landfill and co-incineration, and increase reluctance from local municipalities to accept additional sludge. As a result, there is an urgent need to improve sludge solutions in China.

Sludge management also poses a significant challenge in terms of reducing carbon emissions. WWT accounts for 1%–2% of China’s total GHG emissions (Zhou et al., 2022) but has a growth rate 6 times higher than all other domestic sectors (UNEP, 2021) as well as being 1.3 times and 3.3 times higher than the growth rate in the United States and EU, respectively (Huang et al., 2023). With economic development and increasing household consumption, sludge generation is expected to rise to between 195% and 241% of the 2017 total by 2060 (Xiao et al., 2020; Zhang et al., 2022). After 2015, due to stricter emission standards, increasing sludge generation became the primary driver for GHG emissions from WWT, accounting for approximately 47% of the total GHG emissions from this sector in 2019 (Huang et al., 2023).

Optimizing sludge management is a complex task that must incorporate multiple criteria, and the focus needs to shift from finding treatment solutions to ensuring socio-economic-environmental sustainability (Peccia and Westerhoff, 2015). Life cycle assessment (LCA) can be used to evaluate environmental emissions from sludge treatment and disposal, and sludge treatment and disposal were included in the system boundary of early WWT LCA research (Corominas et al., 2013). As the sludge problem became increasingly serious and recycling potential was taken into account, the number of sludge LCA studies grew quickly. LCA results have demonstrated that different sludge treatment and disposal technologies have contrasting environmental impacts (Abusoglu et al., 2017), and environmental indicators typically include GHG emissions (the most commonly used indicator) (Lundin et al., 2004; Soda et al., 2010; Lu et al., 2018), nitrogen and phosphorus emissions (Yoshida et al., 2018) and land occupation, especially in emerging economies experiencing rapid urban expansion (Xiao et al., 2018). This complicates the evaluation of different technologies as, for example, higher GHG emissions do not imply higher human toxicity and land occupation (Hong et al., 2009; Abusoglu et al., 2017). As a result, comparative LCA studies have produced diverse recommendations for sludge management, including incineration (Lin, 2011), green fertilizer (Liu et al., 2013), cement plant auxiliary fuel (Pasqualino et al., 2009), integrated incineration of MSW and sludge (Chen et al., 2019) and anaerobic digestion (Alanya et al., 2015). Stabilization treatment has also been recommended as a temporary and emergency measure in developing countries when adequate treatment facilities are not available (Lu et al., 2018), and the use of sludge pyrolysis to produce biochar is another emerging method to achieve carbon capture and utilization (Lu et al., 2018). If reducing toxicity impacts and carbon emissions are given priority, incineration, anaerobic digestion and thermal hydrolysis were preferred to five other possible technologies (Zhou et al., 2022). However, as the environmental burden is not the only priority (Roesch et al., 2020; Tsai et al., 2021), economic factors are usually also taken into account in life-cycle cost or cost-benefit studies (Farago et al., 2022; Orner et al., 2022). As the diversity of LCA results and varying economic performance of different treatment technologies is likely to confuse decision-makers, it would desirable to integrate these indicators into a generally accepted methodology for assessing trade-offs between various impact categories.

Several recent studies have aimed to enhance the comparability of multiple sustainability indicators by the use of an analytic hierarchic process (AHP). Although the AHP method is not new, it has gained increasing attention as a potential solution to the problem of complex real-world and multi-criteria decision-making (Liu et al., 2023) and yields results that can be easily understood by decision makers (Kaur et al., 2020). The AHP method is compatible with and can be used in combination with other methods such as LCA (Campos-Guzman et al., 2019; Zhou et al., 2020), GIS (Jbaithi et al., 2022) and risk assessment (Cheng et al., 2023), and also allows for incorporation of information from different stakeholders involved in sludge management. By incorporating AHP into LCA, it becomes possible to incorporate life-cycle thinking into the decision-making process to find the optimal waste management alternative given multiple criteria and conflicting objectives (Bai et al., 2018; Wei et al., 2022).

Although the realization of environmental benefits is a long-term common goal, various stakeholders do not experience the advantages and disadvantages of alternative sludge management equally and may have different priorities. In cases where multiple stakeholders with conflicting views are involved, a level of subjectivity in decision-making will always remain (Lange et al., 2012; Yang and Wang, 2020). In addition, stakeholder weighting may be biased by expectations, participants’ choices, and averaging of answers (Roesch et al., 2020) leading to different results (Oldield et al., 2018; Pradel and Aissani, 2019). As it is helpful to have an objective assignment method to reduce the influence of subjectivity in AHP, we also introduced an entropy-weight (EW) method to adjust AHP indicator weights. EW was originally a thermodynamic concept which was proposed as a measure of uncertainty in information, formulated in terms of probability theory (Shannon, 1948). The evaluation indicator weights determined by EW are determined objectively according to the relationship between the data (Du et al., 2020). The objectivity of EW makes it suitable for sustainability analysis, and it has been used in landscape ecology (Antrop, 1998), environmental quality assessment (Zou et al., 2006; Xie et al., 2018), material flow analysis (Martinez et al., 2019; Wang et al., 2020), sustainability assessment (Gao et al., 2020) and nitrogen management (Cunha-Zeri et al., 2022).

The aim of this research was to develop a framework to enable decision-makers to select a sustainable sludge recycling technology. Important issues in this study include finding a trade-off between multiple indicators and optimizing the allocation of sludge between different available technologies. To reduce subjectivity and potential bias in assigning weights to multiple indicators, this study adopted a combination of subjective (AHP) and objective (EW) valuation to assign weights to various indicators to conduct comprehensive assessment of sludge treatment technology based on LCA results. Finally, particle swarm optimization (PSO) was used to find the optimal treatment capacity. This study establishes a framework for waste treatment

## Page 3

technology selection based on a combination of subjective and objective evaluation, and can be applied in cities to find optimized sludge disposal capacity given the existence of potentially conflicting social, economic and environmental goals.

2. Method

2.1. Life cycle assessment

2.1.1. Scope, functional unit and system boundary

The scope of the LCA was to compare the environmental emissions of the four sludge recycling strategies. Different functional units will be selected based on specific research aims. Most literature uses mass as the functional unit, and only a small number of studies chose person equivalent (the amount of sludge generated in a specific time period by one individual) (Ding et al., 2021). For example, in order to study the reduction of sludge in wastewater and sludge treatment systems, the functional unit may be \(1 \, \text{m}^3\) of treated wastewater (Liu et al., 2022). According to the scope, the functional unit in this study was defined as 1 ton of dry sludge. Sludge dewatering is generally achieved through pretreatment with an inorganic coagulant or synthetic polyelectrolyte such as polyacrylamide, followed by centrifugation or filter pressing to achieve about 80% water removal (Liang et al., 2015). Deep dewatering of sludge is difficult due to the strong affinity between water and extracellular polymeric substances, and adding a large number of chemical agents to enhance dewatering may have adverse impacts on subsequent sludge incineration and land application (Yuan and Zhu, 2024). The system boundary (Fig. 1) of the study is when sludge with 80% water content enters the sludge treatment plant.

2.1.2. Inventory data

The most widely-used recycling technology routes in China are aerobic composting (AC), together with the three thermal treatments dry-incineration (DI), hydrothermal carbonization (HTC) and pyrolysis (PY). These four technologies were used in the earliest large-scale sludge treatment plants in eastern China, and were therefore selected for evaluation in terms of environmental emissions, resource utilization and economic performance. LCI data was obtained directly from sludge treatment plants that had been operating stably for many years. The inputs included energy and auxiliary materials, while the outputs included pollutant emissions, treated wastes and sludge products (Table 1). All technologies have been implemented at full scale, and real operational data was utilized for the inventory data.

HTC involved five processes including hydrothermal treatment, mechanical separation, granulating and modeling, and pyrolysis carbonization (Fig. 2). More than 30%, 80% and 50% of sludge N, P and K are typically retained in biochar, respectively (Wang et al., 2013). HTC can improve dewatering efficiency while also producing biochar at a pyrolysis temperature of 500 °C, and the biochar can be sold as a commodity or used to solidify heavy metals in the sludge by pyrolysis (Sardar et al., 2013, Li et al., 2017). China's HTC capacity has grown rapidly from 2122 t/d in 2014–8342 t/d at the end of 2019 (Wei et al., 2020). DI first dewarers the sludge and then directly incinerates it to obtain heat energy (Fig. 2). When the incinerator is operating normally, the temperature in the free-burning zone is controlled between 850 °C and 900 °C. The average annual growth rate of DI since 2014 has been 7.5%, and this method now accounts for about 26.7% of total sludge treatment (Wei et al., 2020). More than ten cities in China have adopted this technology, including five with a population over 10 million. The PY treatment route is divided into two parts: first dewatering the sludge by external heating to reduce the water content from 80% to 50%, before the sludge enters the carbonization furnace (Fig. 2). During the pre-heating process, the flue gas generated by the pyrolysis process at \(\geq 300 \, ^\circ \text{C}\) is used as the heat source to reduce the use of natural gas. The temperature control of the pyrolysis carbonization device is set at 600 °C, and the main byproduct is biochar. The water is used as cooling water and can be recycled. AC technology uses aerobic bacteria to absorb, oxidize and decompose sludge which is rich in organic matter, nutrients and trace elements to make raw material for organic fertilizer at temperatures between 50 and 60 °C (Fig. 2). AC is currently the most widely used sludge treatment technology in China, and treatment capacity has increased by a factor of 36 since 2009 (Wei et al., 2020). Large-scale sludge composting projects have been applied in more than 10 cities across the country.

Table 1
Life cycle inventories of for 1 t dry sludge treatment.

| Energy and Resource | DI | PY | HTC | AC |
|----------------------|----|----|----|----|
|                      | Fuel (kg) | 0 | 400 | 643 | 0 |
|                      | Electricity (kwh) | 409 | 299 | 68 | 133 |
|                      | Water (kg) | 12 | 2130 | 0 | 926 | 0 |
|                      | Steam (MJ) | 0 | 0 | 926 | 0 |
|                      | other materials (kg) | 2.4; NaOH: 24; lime: 15.6 | 100 | 0 | 0 |
| Output emission     | CO (kg) | 0 | 0.034 | 0.031 | 0.031 | 0.031 |
|                      | CO\(_2\) (kg) | 1.063 | 0.101 | 326.6 | 320 | 0 |
|                      | CH\(_4\) (kg) | 0 | 0.869 | 0.869 | 0.869 | 0.869 |
|                      | NH\(_3\) (kg) | 0.356 | 0.034 | 0.034 | 0.034 | 0.034 |
|                      | SO\(_2\) (kg) | 2.301 | 0.215 | 523.3 | 523.3 | 523.3 |
|                      | NO\(_X\) (kg) | 1.452 | 1.287 | 1.287 | 1.287 | 1.287 |
|                      | HCl (kg) | 0.301 | 0.301 | 0.301 | 0.301 | 0.301 |
|                      | O\(_2\) (kg) | 0 | 0.301 | 0.301 | 0.301 | 0.301 |
|                      | NO (kg) | 0 | 0.301 | 0.301 | 0.301 | 0.301 |
|                      | H\(_2\)S (kg) | 0.008 | 0.012 | 0.012 | 0.012 | 0.012 |
|                      | COD (kg) | 0.015 | 0.017 | 1968 | 1.67 | 1.67 |
|                      | NH\(_3\)-N (kg) | 0 | 0.002 | 0.002 | 0.002 | 0.002 |

(Sardar et al., 2013, Li et al., 2017). China's HTC capacity has grown rapidly from 2122 t/d in 2014–8342 t/d at the end of 2019 (Wei et al., 2020). DI first dewarers the sludge and then directly incinerates it to obtain heat energy (Fig. 2). When the incinerator is operating normally, the temperature in the free-burning zone is controlled between 850 °C and 900 °C. The average annual growth rate of DI since 2014 has been 7.5%, and this method now accounts for about 26.7% of total sludge treatment (Wei et al., 2020). More than ten cities in China have adopted this technology, including five with a population over 10 million. The PY treatment route is divided into two parts: first dewatering the sludge by external heating to reduce the water content from 80% to 50%, before the sludge enters the carbonization furnace (Fig. 2). During the pre-heating process, the flue gas generated by the pyrolysis process at \(\geq 300 \, ^\circ \text{C}\) is used as the heat source to reduce the use of natural gas. The temperature control of the pyrolysis carbonization device is set at 600 °C, and the main byproduct is biochar. The water is used as cooling water and can be recycled. AC technology uses aerobic bacteria to absorb, oxidize and decompose sludge which is rich in organic matter, nutrients and trace elements to make raw material for organic fertilizer at temperatures between 50 and 60 °C (Fig. 2). AC is currently the most widely used sludge treatment technology in China, and treatment capacity has increased by a factor of 36 since 2009 (Wei et al., 2020). Large-scale sludge composting projects have been applied in more than 10 cities across the country.

## Page 4

2.2. Selected indicators

This study considered five key indicators, which were climate change, human toxicity, economic cost, economic value of sludge product and land occupation. Climate change is the most commonly used indicator in LCA impact categories (Lundin et al., 2004), and the importance of human toxicity assessment is increasingly recognized in waste treatment due to ‘not in my backyard’ (NIMBY) campaigns (Alvarado et al., 2019), especially in the context of rapid urban expansion and high population densities. Each input and output material and/or energy source for each technology was quantified by LCA using Gabi software, a professional LCA tool which is commonly used for computer-based material and energy flow analysis (Bartzas and Komnitsas, 2017; Thinkstep, 2016). In this study, the environmental categories were evaluated and quantified using the ReCiPe 2008 midpoint valuation system. Climate change and human toxicity were measured by \( \text{CO}_2\text{-eq} \) and 1,4-dichlorobenzene (1,4-DB), respectively. As land resources have become an increasingly important constraint on the location of treatment facilities, land occupation was used as a social indicator. Land occupation and economic cost were based on operational data from field investigation in sludge treatment plants. Economic costs and value of product were directly derived from four sludge treatment plants in Shanghai, Zhejiang and Fujian provinces and market prices of the products.

2.3. Multi-objective comprehensive evaluation

2.3.1. Analytical hierarchy process

AHP uses simple mathematical tools combined with an analytical hierarchy to decompose complex problems into various components, and group them into hierarchical structures according to dominance relationships. By considering the interactions between various factors and weighting their roles in the system, the relative importance of each factor can be derived. This method can quantify the empirical judgment of different stakeholders, determine the priority of the factors in each level of measurement through pairwise comparisons, then synthesize the occurrences in the hierarchical structure to obtain the final priority scale in accordance with importance.

A pairwise comparison matrix \( A \) is a \( 5 \times 5 \) matrix used to assess the relative importance of factors by applying a rating scale from 1 to 9. In this matrix, a value of 1 indicates that two factors are equally important.

A value of 5 signifies that factor i is more important than factor j, while a value of 9 denotes that factor i is absolutely more important than factor j. Intermediate values are used to express levels of importance between these judgments. The elements {aij} represent the relative importance of factor i compared to factor j. Conversely, aij reflects the importance of factor j over factor i, with aij = 1/aij.

The AHP weight \( W_{\text{ahp}} = [W_{\text{ahp1}}, W_{\text{ahp2}}, W_{\text{ahp3}}, W_{\text{ahp4}}, W_{\text{ahp5}}]^T \) was calculated by Eq (1):

\[
W_{\text{ahp}} = \lambda_{\text{max}} W_{\text{ahp}}
\]

(1)

Where \( \lambda_{\text{max}} \) is the largest eigenvalue of a pairwise comparison matrix \( A \), and \( W_{\text{ahp}} \) is the eigenvector associated with the largest eigenvalue. The consistency ratio (CR) was then calculated to check judgment consistency when \( n = 5 \), \( \text{RI} = 1.12 \) (Saaty, 1977). If CR is less than 0.1, the values and comparisons can be considered consistent.

Data collected in the AHP involves applying paired questionnaires. We invited 8 stakeholders from environment research institutes, an environmental marketing private firm and government administration, and asked them to score and compare the above indicators. Four stakeholders had majored in environmental engineering dedicated to developing new environmental technologies, two stakeholders majored in environmental management and assessment, one was from the Environmental Sanitary Department of Xiamen city and was responsible for sludge management in the city, and one was from the environmental marketing company. The AHP questionnaires were analyzed using YAAHP software (YAAHP, 2020. http://www.metadecns.com/yaahp/.[2024-7-10]).

2.3.2. Entropy weight method

Entropy weight method, which can be employed to determine the weights of different indicators based on their information content or uncertainty, requires a probability derived from the frequency of occurrence of various values associated with each indicator. In this context, the probability is defined as the proportion \( (p_{ij}) \) of the value of an indicator, and can be calculated as:

\[
p_{ij} = \frac{r_{ij}}{\sum_{i=1}^{n} r_{ij}}
\]

(2)

Where \( r_{ij} \) is the normalized value of the jth indicator in the ith sludge

## Page 5

recycling technology. For economic value, a larger value represents better performance, whereas for the other four negative indicators, a smaller value represents better performance. The information entropy \(e_j\) of the jth indicator can be calculated as:

\[
e_j = -k \sum_{i=1}^{4} p_{ij} \ln p_{ij} \tag{3}
\]

\[
k = \frac{1}{l} \ln m
\]

Where m is the number of technologies under assessment, in this case four. If \(p_{ij} = 0\), then assuming \(\lim p_{ij} \ln p_{ij} = 0\).

The entropy weight \(w_{ewj}\) of the jth indicator can be calculated as:

\[
w_{ewj} = (1 - e_j) / \sum_{j=1}^{5} (1 - e_j) \tag{4}
\]

If and only if all the \(p_{ij}\) but one are zero, and this one has the value unity, then the entropy weight is 0. Any change toward equalization of the probabilities increases entropy weight, and entropy weight reaches a maximum when all the probabilities are equal (Shannon, 1948).

2.3.3. Comprehensive evaluation

AHP comprehensively considers the opinions of stakeholders from different industries. IW combines the subjectivity of expert opinions with the objectivity of the indicator characteristics. Based on Xu et al. (2018), the calculation method is:

\[
IW_j = \frac{w_{ahpj} w_{ewj}}{\sum_{j=1}^{5} w_{ahpj} w_{ewj}} \tag{5}
\]

Where \(IW_j\) is the integrated weight of indicator \(j\), \(w_{ahpj}\) is the AHP weight calculated in 2.3.1 and \(w_{ewj}\) is the entropy weight calculated by EW in 2.3.2.

After calculating the weight, the score value \(Q_i\) of each evaluation can be obtained as:

\[
Q_i = \sum_{j=1}^{5} r_{ij} IW_j \tag{6}
\]

2.3.4. Sensitivity analysis

Although the AHP study included experts in government management, scientific research and market operations to cover the whole process of sludge management, pairwise comparisons indicated that disagreement still existed in terms of environmental impacts. Climate change effect is the most commonly used environmental indicator in LCA research, and China has set specific goals for carbon peak and neutrality goals in 2030 and 2060 respectively. Consequently, the importance of the climate change indicator will increase in future, so uncertainty analysis was conducted by varying the climate change weight. To ensure the sum of the AHP weights was equal to 1, the largest indicator weight was adjusted as the climate change weight was gradually increased (or second largest weight, if the climate change weight was already the largest). The weight of the climate change was increased at a rate of 10% until it reached a 100% increase.

2.4. Particle swarm optimization

In swarm intelligence algorithms, multiple agents search and communicate with each other in a decentralized manner to find the optimal solution (Abbaszadeh et al., 2022). Particle swarm optimization (PSO) is a population intelligence-based evolutionary algorithm proposed by Kennedy and Eberhart (1955), and is a powerful optimization method for both linear and nonlinear functions. The PSO algorithm iterates velocity and position vectors to find local optimal values, in this case the optimal proportion of different types of sludge treatment in a given city. The advantages of this algorithm include high precision, the power of parallelism, fast convergence and high computational efficiency and robustness to control parameters (Abdmouleh et al., 2017), and it has already demonstrated its superiority in solving practical problems in urban and environmental management (Liao et al., 2014; Ye et al., 2020). This study adopts PSO to further verify the effectiveness of the IW method from the perspective of multi-objective optimization and to find the sludge disposal capacity that is suitable for a given city when multiple treatment methods coexist. The algorithm was programmed and calculated in Matlab based on equations (6)–(8).

\[
f(s) = \text{Min} \left( \frac{1}{F(s)} \right) \tag{7}
\]

\[
F(s) = \sum_{j=1}^{5} \sum_{i=1}^{4} r_{ij} s_i \tag{8}
\]

Subject to

\[
\sum_{j=1}^{4} s_i = 1 \tag{9}
\]

The fitness function f(s) is the objective function of the guided particle swarm detection process in the PSO algorithm. \(r_{ij}\) represents the normalized indicator in eq (3), while \(s_i\) denotes the capacity proportion of the ith technology of sludge treatment. The optimum position in the particle space, as determined by the PSO algorithm, corresponds to the minimum fitness value, indicating the best sludge disposal method. In the optimization analysis, we first considered the case without capacity proportion constraints Some eastern cities have already built specialized sludge treatment plants, and it would be a huge waste if these facilities were left idle. Secondly, the actual urban capacity for sludge treatment imposes further PSO constraints. Based on the actual situation of municipal sludge treatment and the processing capacities of different technologies in different cities, we assumed that the sludge recycling situation is not better than in EU cities (Samolada and Zabaniotou, 2014), and therefore imposed a conditional constraint on the four treatment methods so that each technology accounted for less than 45% of total sludge production. The algorithm constructs an initial population of 100 particles by randomly initializing the \(s_i\) vector. The flight velocity was updated based on the historical optimal solutions of individual particles and the global optimal solution detected by all particles. Subsequently, individual particle positions are modified according to the updated flight velocities (the state information of the \(s_i\) vector is altered). Through iterative processes, the algorithm aims to obtain the optimal values of the fitness function.

3. Results and discussion

3.1. Comparison results of five indicators

The material and energy flow are shown by a Sankey diagram (Fig. 3). AC had highest resource and energy efficiency (material and energy input per unit of product), followed by HTC and PY. PY had the largest climate change effect (688 kg CO\(_2\)-eq) (Fig. 4), with electricity consumption contributing 77% to the total due to the high operating temperature. DI had the second largest climate change effect, with electricity consumption contributing 88%. The energy consumption required for AC was minimal, but 71% of the climate change effect was attributed to direct emissions during composting. Compared with the result of landfill(Xiao et al., 2018), the four technologies can reduce carbon emissions by 28%–58%. Additionally, sludge with water content above 60% is not permitted to be sent into landfill sites, and higher dewatering rates require additional material and energy consumption. Therefore, reducing the water content of the sludge from 96% to 80% has an 80% greater impact on climate change compared to dewatering it

## Page 6

to 60% (Xiao et al., 2018). If the dewatered process is included inside the system boundary, the carbon reduction potential of the four technologies can be further improved by 58%–70%. HT directly from landfill sites is minimal, but HT resulting from dewatering sludge to 60% is 660 times higher than if sludge is dewatered to 80%, and 837 times larger than HT from the landfill itself. If the dewatering process is included inside the system boundary, the HT reduction potential of the four technologies (where sludge is only dewatered to 80%) would reach 88%–97%. In addition, the application of biochar plays an important role in reconstructing the cycle of nutrient elements. In general, human influence on nutrients cycling within ecosystems increases spatial segregation as nutrients are exported (e.g. in food) from rural areas to urban areas are not returned to support primary production (Zhu et al., 2017), but are instead discharged into the natural system through wastewater, sludge and food waste. HTC can alleviate this nutrient segregation by applying sludge biochar as a soil amendment, and although there is still high uncertainty related to biochar stability and crop yield increase (Peters et al., 2015), HTC can increase carbon abatement potential if biochar application is included inside the system boundary.

HTC had the smallest toxic effects with electricity contributing 44%. DI has the highest electricity input of the four technologies, and electricity contributes about 80% to human toxicity (Fig. 5). Compared to the other three technologies, DI has the highest electricity input. Similar to the scope 3 in carbon accounting (USEPA, 2024), LCA results includes upstream and downstream activities. Although the destruction of organic pollutants and proper flue gas cleaning may lower the toxicity, the environmental impact caused by the added energy and material, leading to the highest toxicity for DI. Besides, electricity consumption contributed more than 70% to total human toxicity in PY and AC. Other research has also found that compared to sludge incineration, sludge pyrolysis followed by biochar application can minimize environmental risks from potentially toxic substances such as heavy metals or PAHs (Gievers et al., 2021). AC occupies a much larger land area than the

### Fig. 3. Material and energy flow of each technology.

### Fig. 4. Comparison indicators of technologies.

### Fig. 5. Contribution to climate change and human toxicity in LCA.

## Page 7

other technologies, and precautions also need to be taken to avoid complaints from neighboring areas caused by odors from the treatment site. The economic cost of PY was highest (1962 yuan/ton) due to energy consumption being 2 to 3 times greater than in HTC, DI and AC, but also generated co-products (biochar and steam) with the highest economic value. As a result, no technology ranked higher than all the other in all five indicators.

Sludge generation is influenced by economic development, urban morphology and food consumption, and is mainly concentrated in eastern regions (Zhang et al., 2022). The results indicate that economically developed, densely populated urban regions in Eastern China are spatial hotspots for sludge management, and technologies with lower human toxicity and land occupation are more suitable for promotion in these areas. However, DI (which has highest human toxicity) and AC (largest land occupation) are in fact more widely applied in these areas. Therefore, technology promotion and application should be more closely linked to socio-economic conditions and sludge generation patterns.

3.2. Multi-objective evaluation of sludge disposal

3.2.1. Prioritizing the technologies

The AHP consistency test was performed to determine the indicator weights and the process passed this test. Climate change was considered by stakeholders to be of highest importance, followed by cost, human toxicity and land, while economic value had the least importance. Land had the highest importance in EW (Fig. 6), which finally considered the three indicators of land occupation, human toxicity and economic value of sludge products as the main reference factors for determining technology scores, while economic value and climate change provided relatively less information. After combining the subjective and objective weighting results, the IW showed that human toxicity had the highest weight, followed by cost, climate change and economic value of sludge products (Fig. 6). Cost is considered by AHP and IW to be the second most important indicator, but the economic costs of sludge recycling remain relatively high compared to landfilling. Therefore, it is necessary to take the available budget into account during WWT planning. The economic value of sludge products (price of sludge biochar and organic fertilizer) is very low and contributes little to economic performance, and projects mainly depend on government subsidies. In addition, since experts in environmental engineering and environmental management are also included in this AHP, they may pay more attention to the impact of sludge treatment on the environment. This result was different from previous research findings that environmental impacts contribute marginally to stakeholders' final decisions (Roesch et al., 2020), but other research has also found that economic value was of least importance, in line with our findings (Tsai et al., 2021). The differences and similarities in indicator weights across different regions may be related to the regional socio-economic development level and sludge characteristics.

Therefore, the combined scores of HTC, PY, DI and AC were 0.80, 0.32, 0.62 and 0.60, respectively. The ranking was largely determined by the preference for minimum impacts on the environment performance and cost. HTC had the best performance because it minimized land resources and had fewer negative impacts on human health and climate change. This result is consistent with Farago et al. (2022) when sludge pyrolysis generated less carbon emission and toxicity, and showed better net present value compared with dewatered sludge applied to agricultural land and sludge incineration. DI has greater environment impacts compared to HTC, so ranked as the second-best technology. AC did not have a very high economic value and occupied the largest land area, while PY had a much higher cost and climate change effect than other technologies, so its overall performance was lowest.

Research has shown that a "lack of consumer interest and awareness" is a major barrier to implementing a circular bioeconomy (Kirchherr et al., 2018). The market acceptance of biochar products is currently low, with many farmers worldwide still unaware of or skeptical about the benefits of biochar (Nemati et al., 2021). Other studies have indicated that the adoption of biochar technology is closely related to farmers' cost-benefit analyses (Dokoohaki et al., 2019). The biochar market reach can be maximized with prices 46% below that of mineral fertilizer, and revenue maximization is achieved with prices slightly lower than the reference price (Moshkin et al., 2023). At present, insufficient market demand makes cost recovery challenging. Due to the high cost of sludge treatment, the revenue from resource products is not yet sufficient to offset these costs. Currently, the payback period of sludge treatment plants mainly relies on government subsidies instead of biochar value (Xiao et al., 2018). In this study, AHP results also reflect stakeholders' views on the value of resource products from sludge, placing more importance on climate change, cost, and human toxicity, and less importance on economic value of sludge product, thereby affecting the overall weight of the economic value indicator.

China is the world's largest producer of fertilizers while the biochar market is still in its infancy with negligible market transactions (Nemati et al., 2021). As phosphorus resources are expected to be depleted in future, the demand for alternative products such as sludge biochar are likely to increase, and this may significantly enhance the economic returns of resource products and reduce reliance on government subsidies. As a result, the score for HTC technology will increase, the ranking for PY may rise and the ranking for DI will fall.

3.2.2. Sensitivity analysis

When the climate change weight in AHP was increased, the weight of

![Fig. 6. AHP, EW and IW.](image)

![Fig. 7. Sensitivity analysis of climate change weighting.](image)

## Page 8

economic cost decreased accordingly, and the scores of the four technologies changed between \(-7.2\%\) and \(+6.9\%\) (Fig. 7). The highest elasticity coefficient (degree to which a certain factor or variable changes in response to changes in the weight assigned to climate change) was for DI \((-7.2\%)\), followed by HTC \((6.9\%)\), AC \((4.4\%)\) and PY \((0\%)\). Thus increasing the weight of climate change had the greatest impact on the technical score of DI, and decreased it, whereas for HPT and AC the technical score increased. Due to the highest CO\(_2\)-eq and cost of this technology, the standardized values for both indicators are always zero, while other indicators remain unchanged. According to the principle of weight changes described in section 2.3.4, increasing the weight of CC while decreasing the weight of economic cost results in no change to the technology score. Although the score changed, the rankings of HTC and PY technologies did not alter. However, when the AHP climate change weight was increased by \(13\%\), DI overtook AC as the second-best technology. The AC score was slightly higher than the DI score, but the change in score was marginal (between \(-7.2\%\) and \(+4.4\%\)). The sensitivity analysis therefore showed that changing the AHP climate change weight has only a small effect on the technical ranking. As future stakeholders increasingly recognize the importance of climate change mitigation, HTC is likely to solidify its first place in the technical rankings.

Due to the subjective nature of the AHP method, significant changes in the perceived importance of an indicator by stakeholders may have a substantial impact on the results. Specifically, the AHP analysis revealed that climate change and cost were the top two ranking factors, with no significant difference between them, suggesting a potential for future changes to both. Sludge recycling is a crucial measure for carbon capture, utilization, and storage in WWTPs (Lu et al., 2018). Compared to landfilling, the four technologies exhibit significant carbon reduction effects, and research has shown that using biochar derived from organic waste (including sludge) can reduce the Chinese carbon footprint by \(3.8\%\) (Xia et al., 2023). If a low-carbon scenario is adopted for sludge management, it is projected that by 2030, carbon emissions could be \(59\%\) lower than the levels recorded in 2017 despite an increase in sludge generation (Zhang et al., 2022). With greater national investment in dual carbon initiatives, there is an expectation of a heightened emphasis on organic waste management in future. Consequently, economic costs may be less of a constraint on sludge management, and the advantages of reducing sludge carbon (such as through carbon trading) are likely to offset some of the associated costs. This suggests a possible shift in the future weights assigned to these two indicators. As a result of the subjectivity and variability inherent in AHP, it is essential to incorporate sensitivity analysis. This approach extends the decision-making framework for sludge management into the future, offering a more comprehensive understanding of potential changes in weightings over time.

3.3. Optimizing sludge treatment capacity

Using the restricted conditions, the best proportion of the four technologies as calculated by the PSO algorithm approach without capacity proportion constraints was 1:0:0:0, implying that in future planning for sludge treatment, all dewatered sludge in WWTP should be sent to HTC. This finding can serve as a basis for regions lacking sludge treatment facilities. Under the specified capacity proportion constraints for sludge management, the optimization program began to converge at the 72nd iteration, and the global optimal fitness function value was 0.2895 (Fig. 8). According to Eq (7), the convergence of the fitness value implies that the \(s_i\) vectors detected by the particle swarm have obtained the maximum value. In other words, the exploration of the optimal \(s_i\) treatment capacity, coupled with the input of 5 indicators, achieves maximized sludge treatment efficiency. The optimal proportion of the four treatment technologies HTC, DI, PY and AC was finally \(44.9\%\), \(42.7\%\), \(0\) and \(12.4\%\). This aligns with the findings in Section 3.2.1, which indicate that HTC with the highest technical score has the greatest sludge treatment capacity, while the PY, with the lowest score, is unsuitable for sludge management in urban areas. This result is applicable to regions where sludge recycling facilities already exist, and indicates that in future, it would be desirable to expand the treatment capacity of HTC while gradually reducing the amount of PY treatment. The method is therefore able to select the technical route that is compatible with the current characteristics of urban development and sludge generation, while also considering existing regional environmental infrastructure. In addition, as has been discussed in 3.2, future decision-makers need to consider the potential impact of resource depletion and market changes on technology selection, adjusting evaluation frameworks and capacity proportion constraints to better adapt to evolving economic and environmental conditions.

3.4. Limitation and future research

The most important criterion when choosing sludge management routes is to ensure the routes are aligned with the local conditions (Campbell, 2000). Our research sites and stakeholders are in economically developed cities in eastern China, but the generation and treatment methods in other parts of the country vary significantly, due to differing regional socio-economic development levels, lifestyles and urban morphology. As landfill dominates sludge treatment in western regions, there must remain some uncertainty regarding the applicability of the results to these areas. In future research, the selection of stakeholders and the choice of AHP indicators should give more consideration to regional differences. In view of China's geographical heterogeneity, in future it would be desirable to quantitatively study the applicability of different sludge treatment technologies on a region-by-region basis.

Many recent studies have shed light on biochar's potential applications in promoting a circular economy and mitigating climate change towards sustainable development (Wang et al., 2021). Most research found that biochar application has negative impacts on carbon emissions, although some studies have found an increase in emissions (Gievers et al., 2021; Xia et al., 2023). The potential for carbon sequestration through biochar application depends on several factors: the nature of the raw material, amount of biochar added, stability of biochar in soil, and pyrolysis temperature. Additionally, the high energy consumption during the treatment stage may lead to high emissions. Therefore, if biochar application is included within the system boundary in future research, the potential for carbon sequestration could significantly affect the results. For example, sludge biochar can be used as an efficient adsorbent to remove emerging contaminants, heavy metals and textile dyes due to its high mesoporosity, high surface area, polarity and surface reactivity in wastewater (Gopinath et al., 2021). Further

## Page 9

quantitative calculations are needed to determine whether it offers superior emission reduction compared to traditional adsorbents like activated carbon (Singh et al., 2020). Some studies have highlighted the importance of the toxicity effects of biochar applications (e.g. Brookman et al., 2018), and previous research has indicated that bioanalytical toxicity equivalents in hydrochar are higher than in sludge (Liberatori et al., 2022). Nevertheless, biochar has various applications beyond its use as a soil amendment in agriculture and horticulture, such as serving as a catalyst in industrial reactions or replacing lignite in incineration. The importance of biochar toxicity depends on how the biochar will be applied (for example, toxicity is more important in agricultural uses but less important if used as fuel), as well as on pyrolysis conditions. A detailed analysis of this topic is beyond the scope of this paper but deserves future analysis. Moreover, most sludge biochar application and its toxicity effect were conducted in the laboratory, so there is still a need for long-term on-site observations including potential environmental risks and toxicity effect release of contaminants and microbial communications in practical environmental remediation to determine the best utilization methods for future scenarios (Chen et al., 2020). In addition to expanding the system boundary, future research could also consider more indicators, such as the acceptance of sludge biochar for agricultural application by farmers. A broader perspective can provide more comprehensive understanding of the potential benefits and challenges associated with the use of sludge products.

4. Conclusions

This study adopted a combination of subjective and objective methods to trade-off between economic, environmental and social indicators, and proposed an optimal combination of sludge recycling technologies. The LCA result showed that HTC had the lowest climate change and human toxicity effect among the four technologies and reduced carbon emissions by 70% compared to landfill. However, no technology had the best performance in all the social, economic and environmental indicators. By combining the subjective and objective weighting methods, the IW from high to low was human toxicity, climate change, economic cost, land and economic value. HTC producing biochar had a better overall performance while PY had the worst performance. Sensitivity analysis showed that changes in AHP weights had only a limited impact on the technical ranking. This result was further verified by PSO, as HTC occupied the largest proportion in optimized sludge management, both with and without capacity constraints. This study presents an analytical framework for the selection of sludge recycling technologies, offering valuable insights for future selection of waste resource technology solutions. It provides a scientific basis for the sustainable management of urban waste-to-resource recovery technology.

Funding

This work was supported by the National Natural Science Foundation of China [grant numbers 52270185, 41971257, 52070119] and the Natural Science Foundation of Fujian Province (2023J01798).

CRediT authorship contribution statement

Lishan Xiao: Writing – review & editing, Writing – original draft, Methodology, Investigation, Funding acquisition, Formal analysis, Data curation, Conceptualization. Su Xu: Writing – review & editing, Methodology, Funding acquisition, Formal analysis. Jiangfu Liao: Software, Methodology, Funding acquisition.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

References

Abbaszadeh, M., Mohammadi, S., Ahmed, A.N., 2022. Optimization of support vector machine parameters in modeling of Iju deposit mineralization and alteration zones using particle swarm optimization algorithm and grid search method. Comput. Geosci. 165, 105140. 
Abdumoleh, Z., Gastli, A., Ben-Brahim, L., Haouari, M., Al-Emadi, N.A., 2017. Review of optimization techniques applied for the integration of distributed generation from renewable energy sources. Renew. Energy 113, 266–280. 
Abusoglu, A., Ozahi, E., Kullta, A., Al-jaf, H., 2017. Life cycle assessment (LCA) of digested sewage sludge incineration for heat and power production. J. Clean. Prod. 142, 1684–1692. 
Alanya, S., Dewulf, J., Duran, M., 2015. Comparison of overall resource consumption of biosolids management system processes using exergetic life cycle assessment. Environ. Sci. Technol. 49 (16), 9996–10006. 
Alvarado, V.I., Hsu, S.C., Wu, Z.Y., Wu, Z., Lam, C.M., Leng, L., Zhuang, H., Lee, P., 2019. A standardized stoichiometric life-cycle inventory for enhanced specificity in environmental assessment of sewage treatment. Environ. Sci. Technol. 53, 5111–5123. 
Antrop, M., 1998. Landscape change: plan or chaos? Landsc. Urban Plann. 41 (3), 155–161. 
Arias, A., Feijoo, G., Moreira, F.M.T., 2021. Benchmarking environmental and economic indicators of sludge management alternatives aimed at enhanced energy efficiency and nutrient recovery. J. Environ. Manag. 279, 111594. 
Bagheri, M., Bauer, T., Burgman, L.E., Wetterlund, E., 2023. Fifty years of sewage sludge management research: mapping researchers’ motivations and concerns. J. Environ. Manag. 325, 116412, 2023. 
Bai, S., Zhu, X., Wang, X., Ren, N., 2018. Identify stakeholders’ understandings of life cycle assessment results on wastewater related issues. Sci. Total Environ. 622–623, 869–874. 
Bartzas, G., Komnitsas, K., 2017. Life cycle analysis of pistachio production in Greece. Sci. Total Environ 595, 13–24. 
Biru, H., Otto, B., Schleifer, L., 2017. Rethinking Wastewater Can Help Achieve Both Climate and Development Goals. World Resources Institute. https://www.wri.org/technical-perspectives/insider-rethinking-wastewater-can-help-achieve-both-climate-and-development-goals. 
Brookman, H., Gievers, F., Zelinski, V., Ohlert, J., Loewen, A., 2018. Influence of hydrothermal carbonization on composition, formation and elimination of biphenyls, dioxins and furans in sewage sludge. Energies 11 (6), 1582. 
Campbell, H.W., 2000. Sludge management–future issues and trends. Water Sci. Technol. 41 (8), 1–8. 
Campos-Guzman, V., Garcia-Cascales, M.S., Espinosa, N., Urbina, A., 2019. Life cycle analysis with multi-criteria decision making: a review of approaches for the sustainability evaluation of renewable energy technologies. Renew. Sustain. Energy Rev. 104, 343–366. 
Chen, G., Wang, X., Li, J., 2019. Environmental, energy, and economic analysis of integrated treatment of municipal solid waste and sewage sludge: a case study in China. Sci. Total Environ. 647, 1433–1443. 
Chen, Y., Wang, R., Duan, X., Wang, S., Ren, N., Ho, S.H., 2020. Production, properties, and catalytic applications of sludge derived biochar for environmental remediation. Water Res. 187, 116390. 
Cheng, Z., Lu, G., Wu, M., Li, Z., Deng, Y., Wu, J., et al., 2023. Quantification and visualization of groundwater contamination prevention regionalization based on analytic hierarchy process method (AHP) in guangdong-Hong Kong-Macao greater bay area, south China. J. Hydrol., 130521 
Corominas, L., Foley, J., Guest, J.S., Hospido, A., Larsen, H.F., Morera, S., Shaw, A., 2013. Life cycle assessment applied to wastewater treatment: state of the art. Water Res. 47 (15), 5480–5492. 
Cunha-Zeri, G., Guidolini, J.F., Brnco, E.A., Ometto, J.P., 2022. How sustainable is the nitrogen management in Brazil? A sustainability assessment using the Entropy Weight Method. J. Environ. Manag. 316, 115330. 
Ding, A., Zhang, R., Ngo, H.H., He, X., Ma, J., Nan, J., Li, G., 2021. Life cycle assessment of sewage sludge treatment and disposal based on nutrient and energy recovery: a review. Sci. Total Environ. 769, 144451. 
Dokoohaki, H., Miguez, F.E., Laird, D., Dumortier, J., 2019. Where should we apply biochar? Environ. Res. Lett. 14 (4), 044005. 
Du, Y., Zheng, Y., Wu, G., Tang, Y., 2020. Decision-making method of heavy-duty machine tool remanufacturing based on AHP-entropy weight and extension theory. J. Clean. Prod. 252, 119607. 
Fang, Y.R., Li, S., Zhang, Y., Xie, G.H., 2019. Spatio-temporal distribution of sewage sludge, its methane production potential, and a greenhouse gas emissions analysis. J. Clean. Prod. 239, 117

## Page 10

Table 1: Summary of the study's findings on the impact of climate change on various aspects of human health and well-being.

## Page 11

Yuan, H., Zhu, N., 2024. Progress of improving waste activated sludge dewaterability: influence factors, conditioning technologies and implications and perspectives. Sci. Total Environ. 912, 168605. Zhang, O., Gao, L., Li, W., Xiao, L., 2022. Predicting sludge generation patterns and carbon reduction potential under Shared Socioeconomic Pathways. J. Environ. Manag. 322, 116088. Zhang, Q.H., Yang, W.N., Ngo, W.N., Guo, W.S., Jin, P.K., Dzakpasu, M., Yang, S.J., Wang, Q., Wang, X.C., Ao, D., 2016. Current status of urban wastewater treatment plants in China. Environ. Int. 92–93, 11–22. Zhou, G., Gu, Y., Yuan, H., et al., 2020. Selecting sustainable technologies for disposal of municipal sewage sludge using a multi-criterion decision-making method: a case study from China. Resour. Conserv. Recycl. 161, 104881.

