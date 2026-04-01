## Page 1

# Numerical Optimization Study of Combustion and Heat Transfer Characteristics in Municipal Solid Waste Incinerators

Xinwei Guo,\* Jingqi Bai, Jun Liu, Yaoyi Tang, Jisheng Long, Li Bai, Haowen Yan, Weishu Wang, and Meng Wen

**Cite This:** ACS Omega 2024, 9, 16063–16070

**ACCESS** | **Metrics & More**

**Article Recommendations**

**ABSTRACT:** The efficient and clean utilization of urban waste can substitute for partial fossil fuels and reduce total carbon emissions. Fuel combustion is divided into three stages. Before the fire, the fuel is put into the furnace to reach the preparation stage of the fire temperature, the combustion stage takes place after the ignition temperature is reached, and finally, the combustion is completed. This article employs numerical simulation methods to comprehensively study the effects of various factors on the combustion characteristics of waste in a mechanical grate incinerator, including the inclination angle of the front arch, fuel properties, height of the front and rear arches, air distribution methods, and speed of the grate chain rotation. The results indicate that when the rear arch angle is set at \(25^\circ\), the airflow distribution within the furnace is uniform and the high-temperature flue gas exhibits an ideal “L” shaped flow, achieving favorable characteristics of airflow distribution inside the furnace. With this structure, the airflow from the rear arch can adequately penetrate deep into the front arch area, thereby forming an efficient T-shaped combustion flame.

**1. INTRODUCTION**

With the acceleration of urbanization, the issue of “garbage siege” around cities is becoming increasingly prominent. It is estimated that by 2030, the annual production of urban waste in China will reach 409 million tons. In 2021, China’s urban domestic waste harmless treatment volume was 250 million tons, an increase of 5.9% year-on-year, and the harmless treatment rate reached 99.88%, of which the incineration treatment capacity accounted for 68.1%. As one of the most critical equipment in the waste incineration process, the combustion efficiency and environmental performance of waste incinerators directly affect the effectiveness of waste resource utilization.

Sorum et al. conducted a study on the individual and coupled pyrolysis characteristics of 11 components in municipal solid waste, including fibers, plastics, and composite materials. Different kinetic models were used to analyze the kinetic characteristics of each component to better understand their pyrolysis characteristics and process. The research by Liu et al. focused on the pyrolysis combustion characteristics of municipal solid waste under different oxygen-enriched atmospheres. They measured the ignition temperature of municipal solid waste under different oxygen concentrations, the maximum weight loss rate, and its corresponding temperature and studied the effect of oxygen concentration on the activation energy and reaction order of waste through kinetic analysis. Zheng et al. investigated the pyrolysis characteristics of six organic components in municipal solid waste at high heating rates, measured the weight loss rate of these components at different temperatures, the composition and quantity of the products formed, and characterized the pyrolysis products. These research findings help people to understand more comprehensively the pyrolysis and combustion processes of organic components in waste and to have a deeper understanding of the potential pollutants that may be generated, providing an important scientific basis for waste treatment and pollution control.

Regarding the emission characteristics of flue gas pollutants during the waste incineration process, scholars such as Jiang Aipeng et al. explored the emission characteristics of CO, NO, \(SO_2\), and so forth, produced by the combustion of municipal solid waste. The results showed that when the excess air coefficient is less than 1.5, the CO emission concentration is relatively high. According to the research by Tao et al., during the early stages of combustion, the volatiles are rapidly

**Received:** December 4, 2023  
**Revised:** March 6, 2024  
**Accepted:** March 8, 2024  
**Published:** March 28, 2024

## Page 2

Table 1. Main Components Of Waste Fuel

| type of combustion | \(C_{ar}\) (%) | \(H_{ar}\) (%) | \(S_{ar}\) (%) | \(O_{ar}\) (%) | \(N_{ar}\) (%) | \(Cl_{ar}\) (%) | \(A_{ar}\) (%) | \(W_{ar}\) (%) | \(Q_{net,ar}\) (kJ/kg) |
|-------------------|------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|------------------|
| waste no. 1       | 9.9        | 2.23        | 0.34        | 9.12        | 0.5         | 0.3         | 29.95       | 46.66       | 3340             |
| waste no. 2       | 18.6       | 3.28        | 1.09        | 14.6        | 0.77        | 0.51        | 20.13       | 41.1        | 7535             |

Table 2. Numerical Simulation of Operating Condition Boundary Conditions

| structural parameters | condition 1 | condition 2 | condition 3 | condition 4 | condition 5 |
|-----------------------|-------------|-------------|-------------|-------------|-------------|
| grate length/mm        | 18,342      | 18,342      | 18,342      | 18,342      | 18,342      |
| grate width/mm        | 7030        | 7030        | 7030        | 7030        | 7030        |
| fuel type/(kJ/kg)     | fuel 1       | fuel 1       | fuel 1       | fuel 1       | fuel 2       |
| front arch inclination/° | 45          | 45          | 60          | 60          | 45          |
| front arch height H/mm | 6107        | 6107        | 7000        | 7000        | 7000        |
| rear arch tail height h/mm | 2201 | 3000 | 2201 | 3000 | 2201 |
| 1st air supply proportion of air bin/% | 40 | 30 | 40 | 30 | 30 |
| 2nd air supply proportion of air bin/% | 45 | 55 | 45 | 55 | 55 |
| 3rd air supply proportion of air bin/% | 15 | 15 | 15 | 15 | 15 |
| chain speed/(m/h) | 10 | 15 | 15 | 10 | 10 |

Table 3. Relevant Parameters of Waste Incinerator

| serial number | project | parameters |
|----------------|----------|------------|
| 1              | maximum waste volume per incinerator | 27.5 t/h |
| 2              | design heat capacity | 38.7 MW |
| 3              | variation range of low calorific value of incoming waste | 4190–8390 KJ/kg |
| 4              | residence time of flue gas at 850 °C | >2s |
| 5              | burning reduction rate of incineration residue | <3% |
| 6              | length of drying grate | 4010 mm |
| 7              | length of combustion grate | 6410 mm |
| 8              | burnout grate length | 5610 mm |
| 9              | grate width | 7030 mm |
| 10             | grate tilt angle | 15° |
| 11             | grate surface area | 112.69 m² |
| 12             | grate heat load (MCR) | 1553 MJ/(m²·h) |
| 13             | maximum grate heat load (110% MCR) | 500 kW/m² |
| 14             | mechanical load of grate (MCR) | 222 kW/m² |
| 15             | maximum mechanical load of grate (110% MCR) | 261 kW/m²·H |
| 16             | primary air volume (MCR) | 60,790 N m³/h |
| 17             | secondary air volume (MCR) | 23,250 N m³/h |
| 18             | flue gas volume | 117,090 N m³/h |
| 19             | inlet temperature of primary air | 210 °C |
| 20             | secondary air inlet temperature | 35 °C |
| 21             | flue gas volume at incinerator outlet (MCR) | 112,360 m³/h |

released, and the CO concentration also significantly increases, mainly due to the excessive release of volatiles leading to local oxygen deficiency. Therefore, during the waste incineration process, it is necessary to control the release rate of volatiles and strengthen the ventilation and airflow adjustment of the combustion equipment to ensure the completeness and uniformity of combustion. Existing research results show that CO emissions are closely related to the type of waste, combustion temperature, and combustion equipment. In addition, other pollutants, such as sulfur dioxide, particulate matter, and polycyclic aromatic hydrocarbons, are generated during the combustion process, posing potential risks to the environment and health. Therefore, in-depth analysis and control of the flue gas generated during the waste incineration process have significant environmental protection and health implications.

2. EXPERIMENTAL CONDITIONS AND MODEL ESTABLISHMENT

2.1. Analysis of Factors Affecting the Airflow Dynamics in the Incinerator. According to the analysis results of

Table 4. Parameters Related to Simulation

| factors | parameters |
|--------|------------|
| excess air coefficient | 1.3 |
| primary air volume | 71% |
| primary air temperature | 239 °C |
| secondary air temperature | 31 °C |
| outlet flue gas temperature | 850 °C |

waste components (as shown in Table 1), the waste is mainly combusted with high moisture, high ash, and low calorific value; therefore, it is necessary to obtain proper temperature and oxygen distribution in the furnace to meet the requirements of waste drying, ignition, combustion, and combustible burnout.

## Page 3

Figure 1. Grid division diagram of physical model and calculation area of the waste incinerator. The parameters associated with the simulation are shown in Table 4. The excess air coefficient is 1.3, the primary air volume accounts for 71% of the total air volume, the primary air temperature is 512 K, and the secondary air temperature is 304 K. Primary and secondary vents are set as velocity inlets, while the flue outlet is pressure outlet. The burner wall is set to the adiabatic wall and the flue wall to the temperature wall. To ensure adequate decomposition of nitrogen dioxide in the exhaust, the furnace outlet flue gas temperature must be maintained at no less than 850 °C.

Therefore, this paper chooses the full-cover furnace arch structure and the air distribution of independent storehouse distribution as the boundary conditions for numerical simulation calculation and focuses on the design of \(\alpha\), fuel characteristics, front arch height (\(H\)), rear arch height (\(h\)), air distribution mode, chain speed, and the influence of operating parameters on the flue gas temperature field and velocity field in the furnace, so as to determine the appropriate furnace structure design parameters and operating parameters.

2.2. Determination of the Furnace Arch Structure Dimensions and Computational Conditions. Five working conditions are selected for numerical simulation calculation to study the influence of different front arch inclination angle, front arch height, rear arch tail height, chain speed, air supply proportion of air bin, and fuel type on combustion characteristics of garbage in the furnace. The working conditions for numerical simulation calculation are shown in Table 2. For each simulated working condition, the outlet height \(h\) and direction of the rear arch have a significant influence on the working performance of the furnace arch, which determine the velocity and flow direction of the flue gas. Therefore, for the layout position of the rear arch, a variety of factors are considered, and the horizontal layout is selected. When the outlet of the rear arch is high, the velocity of flue gas flowing from the rear arch is low, and the overall momentum flow rate is small, which leads to the weakening of the penetrating force and the force on the updraft and further affects the ignition and mixing of the front arch area, making its effect worse. Conversely, when the rear arch outlet is low, it increases the momentum flow rate of the rear arch outlet and improves the penetration and mixing capacity. However, it will also lead to an increase in resistance, which will easily lead to the blockage of flue gas in the arch area and the occurrence of positive pressure in the arch area. Therefore, in this numerical simulation experiment, two levels (2201 and 3000 mm) were selected for the rear arch outlet end height (\(h\)). In order to consider the influence of the front arch height and inclination angle on the radiation angle and coverage, two different front arch heights and inclination angles were set; the front arch heights were 600 and 800 mm, and the inclination angles were 45° and 60°, respectively.

In addition, according to the characteristics of waste drying and combustion, the air distribution ratios of three air bins were set, and the air distribution ratios of three air bins were set to 30, 55, and 15% and 40, 45, and 15%, respectively, to investigate the influence of different air distribution ratios on the combustion effect. In addition to the above selection factors, we consider \(q_R\) as the main thermodynamic characteristic parameter for the design and operation of the furnace. During the test, \(q_R\) was considered and adjusted to better meet the actual design and operational requirements.

## Page 4

Figure 3. Velocity distribution the middle section of the furnace.

\[
q_R = \frac{B \cdot Q_{\text{net,var}}}{R} \tag{1}
\]

\(R\)—Grate Area, m\(^2\); \(Q_{\text{net,var}}\)—Fuel heating value, kJ/kg.

2.3. Characteristics of the Simulation Object and Physical Model. The simulation object is a 600 t/day garbage incinerator in a garbage incineration power plant. The grate type is an inclined multistage reciprocating grate, and the grate is a stepwise reciprocating type. There is a certain drop between the grate sections. This design can effectively disassemble, roll, and mix the waste, thus improving the combustion effect. Table 3 shows the parameters associated with the waste incinerator.

The combustion furnace is divided into multiple zones by physical modeling and mesh division using Space Claim software. The combustion furnace is divided into fuel heating area, combustion center area, and combustion exhaustion area.

The primary air outlet, secondary air outlet, and combustion exhaust air outlet are designed on the grid and remain unchanged. The best combustion furnace structure is found by changing the angles of the front and rear arch. The total number of calculation area grids is about 1.3 million, and the model grids are divided as shown in Figure 1.

2.4. Volatiles Combustion Model. volatiles need to be mixed with the surrounding air before burning. Therefore, the incineration rate of volatile matter is mainly affected by two limiting factors, namely, reaction kinetics (temperature dependent) and mixing rate of gaseous fuel and air. This means that the combustion rate of volatiles is limited by the rate of combustion reactions and by the degree of mixing of gaseous fuel and air. The gas phase mixing rate is as follows:

## Page 5

\[
R_{\text{mix}} = C_{\text{mix}} \rho_{\text{g}} \left[ \frac{150 \left(1 - \varphi\right)^{2/3}}{d_{\text{p}}^2 \varphi} + 1.75 \frac{V_{\text{g}} \left(1 - \varphi\right)^{1/3}}{d_{\text{p}} \varphi} \right] \times \min \left( \frac{C_{\text{fuel}}}{S_{\text{fuel}}}, \frac{C_{\text{o2}}}{S_{\text{o2}}} \right)
\]

(2)

In the above formula, \(\rho_{\text{g}} = \text{gas density} (\text{kg/m}^3)\), \(d_{\text{p}} = \text{fuel particle diameter} (\text{m})\), \(C = \text{mass fraction of gaseous reactants} (\%)\), and \(S = \text{stoichiometric ratio}\). The actual reaction rate of volatiles is taken as the minimum value of the kinetic rate as a function of temperature and their mixing rate with oxygen, and the relationship satisfies the following formula:

\[
R = \text{Min}(R_{\text{kinetic}}, R_{\text{mix}})
\]

(3)

Combustible gases in volatile matter mainly include \(\text{CH}_4\) and \(\text{CO}\).

The combustion reaction formula and reaction rate are as follows:

\[
\text{CO} + \frac{1}{2} \text{O}_2 \rightarrow \text{CO}_2
\]

(4)

\[
\text{CH}_4 + \frac{3}{2} \text{O}_2 \rightarrow \text{CO} + 2\text{H}_2\text{O}
\]

(5)

\[
R_1 = 1.3 \times 10^{11} \exp(-62,700 / T_{\text{g}}) C_{\text{co}} C_{\text{H}_2\text{O}}^{\text{H}_2\text{O}} C
\]

(6)

\[
R_2 = 1.6 \times 10^{10} \exp(-24157 / T_{\text{g}}) C_{\text{CH}_4}^{\text{O}_2} C_{\text{O}_2}^{\text{O}_2}
\]

(7)

The coke combustion and gasification equations are as follows:

\[
C_s + \alpha \text{O}_2 \rightarrow 2(1 - \alpha) \text{CO} + (2\alpha - 1) \text{CO}_2
\]

(8)

In the above formula, the ratio between \(\text{CO}\) and \(\text{CO}_2\) is

\[
\frac{\text{CO}}{\text{CO}_2} = 2500 \exp\left(\frac{-6420}{T}\right), \quad 730 \text{K} < T < 1170 \text{K}
\]

(9)

3. RESULTS AND ANALYSIS

3.1. Calculation Results and Analysis of the Temperature Field. Figure 2 is the temperature field distribution diagram of the furnace middle section in the first to fifth conditions. Although the gas phase incineration data imported into the incinerator are the same, the temperature distribution above the grate under the five conditions is different. Among them, the area of water evaporation area in condition 4 is the smallest under five conditions, which is mainly because the lower the height of the rear arch, more and more obvious the trend of flame pressure flow from the rear arch to the direction of the arch becomes, resulting in the area of water evaporation being at least.\(^{19}\)

It can be seen from the comparison of the first three operating conditions that the maximum temperature of the incineration area in the second operating condition is reduced by about 27 K compared with the maximum temperature in the third operating condition; the area of high temperature in the second operating condition is larger than that in the first and third operating conditions, and the gas mixture in the second operating condition is more uniform. This is mainly because the smaller the angle of the rear arch, the larger the volume under the rear arch, the lower the unit heat capacity, the lower the furnace temperature, and gradually higher the area of high temperature.\(^{20}\) It can also be seen in the figure that the position of the high temperature area of the furnace center section under the first three working conditions is at the center of the throat, while the positions of the high temperature area of the furnace center section under the working conditions 4 and 5 are different. The positions of the high temperature area of the furnace center section under working conditions 4 and 5 are inclined to the front wall, and the positions of the high temperature area of the furnace center section under working conditions 5 are inclined to the rear wall. This is mainly because the height of the rear arch in case 4 is lower than that in other cases, and the flame is pressed toward the front wall by the lower rear arch. According to the distribution characteristics of the temperature field in the furnace under five working conditions, the height of the rear arch should not be too high or too low, and too high or too low may cause the high temperature corrosion of the water-cooled walls of the front and rear walls and other problems.\(^{21}\)

3.2. Calculation Results and Analysis of Velocity Field. Figure 3 shows the velocity field distribution in the middle section of the furnace under the following five conditions. Figure 3 shows that the injection of high-speed secondary air not only provides the oxygen required for waste incineration but also creates a strong disturbance to the flue gas field in the furnace, increasing the flue gas velocity. At the throat outlet, the flue gas velocity reaches the maximum \((V_{\text{Condition 1}} = 5.3 \text{m/s}, V_{\text{Condition 2}} = 5.1 \text{m/s}, V_{\text{Condition 3}} = 5.5 \text{m/s}, V_{\text{Condition 4}} = 5.4 \text{m/s}, V_{\text{Condition 5}} = 5.0 \text{m/s})\). In a certain range, the velocity of flue gas in the furnace decreases with the decrease in the furnace arch angle and increases with the decrease in the furnace arch height. In the first flue section, the locations of the high velocity zones for the first three conditions were not significantly different, while the high velocity zones for Condition 4 were located near the front wall location and the high velocity zones for Condition 5 were located near the rear wall location. In addition, the velocity of flue gas is greatly affected by the arch angle and the arch height. Case 2 exhibits superior flow field distribution compared to other cases. This is due to the layout with higher front arch coverage and lower rear arch coverage in Condition 2. This arrangement helps prevent smoke from entering the front arch and forming locally high temperature areas, while reducing the combustion of carbon particles in fly ash. In case 2, the outlet of

## Page 6

Figure 5. O₂ concentration cloud diagram of furnace middle section.

Figure 6. Nephogram of CO concentration in the middle section of the furnace.

the rear arch was lower and the cross-sectional area of the throat was larger so that the flue gas velocity was lower and the airflow distribution was more uniform. These characteristics effectively reduce the carrying amount of fly ash and avoid the smoke-clogging phenomenon. In addition, the front arch in Condition 2 has sufficient coverage and required height for the reaction to fully exert the effect of radiation ignition. The 25° inclination angle of the vault increases the flow path of flue gas in the furnace, prolongs the residence time of flue gas when participating in the combustion reaction, and reduces the loss of chemical incomplete combustion and mechanical incomplete combustion. The gas flow in the whole furnace arch area is evenly distributed, and the high-temperature flue gas presents an ideal “L” type flow, which avoids the mixing of low-temperature flue gas from the drying zone into the main combustion zone, thus reducing the overall temperature of the furnace.

3.3. Analysis of the Composition Field Inside the Furnace. According to Figures 4 and 5, the composition distribution of H₂O and O₂ concentration in the middle section of furnace under different working conditions is shown,

## Page 7

Table 5. Concentration of First Flue Outlet Gas Components Under Different Operating Conditions

| example units | rear arch height (%) | rear arch angle (°) | rear arch height (mm) | O<sub>2 concentration</sub> (%) | first flue outlet temperature (K) |
|---------------|---------------------|---------------------|----------------------|---------------------------------|---------------------------------|
| condition 1    | 6.2                 | 30                  | 0                    | 0.00697                       | 1283                            |
| condition 2    | 6.4                 | 25                  | 0                    | 0.00584                       | 1276                            |
| condition 3    | 6.1                 | 35                  | 0                    | 0.00756                       | 1325                            |
| condition 4    | 5.4                 | 30                  | -500                 | 0.00812                       | 1356                            |
| condition 5    | 6.5                 | 30                  | +500                 | 0.00478                       | 1286                            |

Figure 7. Carbon monoxide content in flue gas.

respectively. It can be seen from Figure 4 that the moisture content evaporated in the front section of the grate is relatively high and the water content of garbage in the middle section of the grate is basically completely evaporated. A portion of \( \text{H}_2\text{O} \) above the front of the grate is affected by secondary air, flowing back to the wall, and after entering the second flue, the distribution of water vapor tends to be uniform; case 4: The low \( \text{O}_2 \) concentration area in the middle of the bed is the smallest, and the \( \text{O}_2 \) concentration is very low in the area near the front wall of the first flue. This is mainly due to the lower arch height at the back of case 4, resulting in a sudden decrease in the incinerator volume and a consequent increase in the flue gas temperature, resulting in more \( \text{O}_2 \) consumption of the reaction.

Figure 6 shows a cloud plot of the CO concentration in the middle section of the furnace. According to the cloud diagram, CO gas is mainly generated in the middle section of the grate, in the volatile combustion phase and coke incineration phase. In this region, due to low oxygen levels, there is incomplete combustion of carbon resulting in more CO. As a result, the CO concentration in the middle of the grate is higher, while the CO content in other areas is much lower than that in the middle.

Table 5 shows the gas component concentration data at the outlet of the first flue gas under five conditions. Table 5 shows that the oxygen concentration at the outlet of the first flue increases as the rear arch angle decreases. This is mainly due to the fact that the smaller rear arch angle helps to increase the flow of air in the furnace, providing more oxygen supply. On the other hand, as the height of the back arch decreases, the oxygen concentration gradually decreases. This may be related to the fact that the lower rear arch height causes some obstruction to the flow of air in the furnace, thus reducing the supply of oxygen.

Through the above analysis, it can be seen that reducing the height of the rear arch can effectively promote the ignition process of garbage in the furnace and enhance the combustion effect. However, a very high or very low rear arch will cause the flame high temperature area in the furnace to be close to the furnace wall, which is prone to corrosion of the water-cooled walls of the front and rear walls, so it is necessary to maintain the appropriate height of the rear arch.

In addition, the reduction of the rear arch angle had a significant effect on the incineration performance. By reducing the back arch angle, the oxygen concentration in the second and third ducts can be increased, the secondary combustion zone can be expanded, and the gas can be mixed more evenly. This will help improve combustion efficiency and reduce the generation of harmful gases, further improving the heat transfer process in the furnace.

According to Figure 7, the histogram of the carbon monoxide content in flue gas shows that the content of carbon monoxide in flue gas of the incinerator is directly related to the efficiency of the incinerator. The CO content in the flue gas of condition 2 is the least, which indicates that the incinerator combustion is more sufficient, and the incinerator is also the safest and most environment-friendly after the transformation.

4. CONCLUSIONS

This article utilizes numerical simulation methods to conduct a detailed study on the effects of the front arch inclination angle, fuel characteristics, front arch height, rear arch height, air distribution methods, and grate chain rotation speed on the combustion characteristics of waste in a mechanical grate incinerator. The following main conclusions were drawn:

1. Operating condition 2 is identified as the optimal scenario, where the rear arch height remains unchanged and the rear arch angle is set to 25°. Under this condition, the incinerator exhibits lower flue gas temperatures, higher combustion efficiency, and the least CO content, indicating more complete combustion of waste.

2. With the rear arch angle set at 25°, the airflow distribution within the furnace is uniform. The airflow from the rear arch can adequately penetrate deep into the front arch area, thereby forming an efficient T-shaped combustion flame.

3. Under the same circumstances, the high rear arch angle is conducive to the stability of the combustion center area and increases the heating surface of the furnace.

AUTHOR INFORMATION

Corresponding Author

Xinwei Guo – North China University of Water Resources and Electric Power, Zhengzhou 450045, China; School of Mechanical and Power Engineering, Shanghai Jiaotong University, Shanghai 200240, China; State Key Laboratory of Green and Low-carbon Development of Tar-rich Coal in Western China, Xi'an University of Science and Technology, Xi'an 710054, China; © orcid.org/0000-0002-3626-947X; Email: guoxinwei1991@126.com

Authors

Jingqi Bai – North China University of Water Resources and Electric Power, Zhengzhou 450045, China; China Resources Power Jiaozuo Co., Ltd., Jiaozuo 454450, China

## Page 8

Jun Liu – North China University of Water Resources and Electric Power, Zhengzhou 450045, ChinaYaoyi Tang – North China University of Water Resources and Electric Power, Zhengzhou 450045, China; \(\circledcirc\) orcid.org/0009-0007-3404-6647Jisheng Long – Shanghai Kangheng Environment Co.,Ltd., Shanghai 201703, ChinaLi Bai – Shanghai Kangheng Environment Co.,Ltd., Shanghai 201703, ChinaHaowen Yan – Shanghai Kangheng Environment Co.,Ltd., Shanghai 201703, ChinaWeishu Wang – North China University of Water Resources and Electric Power, Zhengzhou 450045, China; \(\circledcirc\) orcid.org/0000-0001-7623-4047Meng Wen – North China University of Water Resources and Electric Power, Zhengzhou 450045, ChinaComplete contact information is available at: https://pubs.acs.org/10.1021/acsomega.3c09554

NotesThe authors declare no competing financial interest.

ACKNOWLEDGMENTSThe authors gratefully acknowledge the financial support from The National Foreign Experts Program (G2023026002L) Henan Province Key R&D and Promotion Special Project (232102320206); Scientific Research and Development Project of Henan Provincial Department of Housing and Urban-Rural Development (HNS-2022-K55); 2024 Young Talent Support Project under the “Science and Innovation in the Central Plains” Initiative (2024HYTP019); China Energy Research Association Young Talent Support Project Program (CERYSESS202403); Henan Science and Technology Think Tank Research Project (HNKJZK-2024-68B); Humanities and Social Sciences Research Project of Universities in Henan Province (2024-ZDJH-282); and Xi'an University of Science and Technology, State Key Laboratory of Green and Low-carbon Development of Tarrich Coal in Western China (SKLCRKF22-03).

REFERENCES(1) National Bureau of Statistics of the People's Republic of China. National data[EB/OL].(2) Chen, Y.; Wang, R. Analyzing the Current Situation of Coal Energy Consumption and Energy Saving Optimization Path in China. Res. Ind. Innov. 2020, 10, 38-39. (3) Sörum, L.; Grönli, M. G.; Hustad, J. E. Pyrolysis characteristics and kinetics of municipal solid wastes. Fuel 2001, 80 (9), 1217-1227. (4) Liu, G. H.; Ma, X. Q.; Yu, Z. S. Experimental and kinetic modeling of oxygen-enriched air combustion of municipal solid waste. Waste Management 2009, 29 (2), 792-796. (5) Zheng, J.; Jin, Y.; Chi, Y.; et al. Pyrolysis characteristics of organic components of municipalsolidwaste at highheat ingrates. Waste Management 2009, 29 (3), 1089-1094. (6) Jiang, A. Study on Combustion Characteristics and Emission Characteristics of Typical Components of Municipal Solid Waste; Zhejiang University, 2002. (7) Yan, T.; Yu, Z.; Zhang, ZY. Experimental Study on Combustion Characteristics of Domestic Garbage. Combust. Sci. Technol. 2002, 06, 543-547. etc. (8) Zheng, X.; Yun, H.; Zhu, C. Numerical Study on Secondary Air Distribution Optimization of Waste Incinerator. Therm. Power Eng. 2019, 34 (8), 116-121. +181 (9) Xie, H. Digital Simulation of Dynamic Characteristics of Garbage Incinerator Process; Southeast University: Jiangsu, 2017. (10) Jing, H.; Mingrong, H. Discussion on stable combustion of grate garbage incinerator. Technol. Inf. 2017, 15 (34), 77-78. (11) Liu, X. Study on Cold State Test of Layer Burning Garbage Incinerator. Therm. Power Eng. 2012, 27 (4), 468-471 +518. (12) Xie, Z. Analysis and Discussion on Arch Arrangement of Anthracite Chain Boiler. Energy Environ. 2016, 138 (5), 39-40. (13) Chen, X.Hot State Test. for Arch Structure of Waste Incinerator Modern Manufacturing Technology and Equipment. 2015, (2) 39-42. (14) Dong, L.; Zeng, Q.; Liu, Y. Design Method for Determining Arch Structure Parameters of Layer Burning Garbage Incinerator by Numerical Simulation. Energy Saving 2020, 39 (3), 128-131. (15) Liu, X.; Li, R. Hot State Simulation Test of Garbage Incinerator Arch Structure. Ind. Boiler 2014, 5, 1-5. (16) Liu, X.; Li, R. Hot State Test of Arch Structure of Garbage Incinerator[C]Engineering Thermal Physics Committee of China Higher Education Association. In The Proceedings of the 20th National Academic Conference on Engineering Thermal Physics in Colleges and Universities, 2014; pp 357-364. (17) Liu, X.; Yu, W.; Jiang, M.; Hui, S.; Xu, T. Structure Design and Numerical Simulation of Garbage Incinerator Arch. Power Eng. 2002, 04, 1908-1911. (18) Wei, Y.; Chengyuan, W. Application of Furnace Arch Transformation in Boiler Energy Saving Technology. J. Liaoning Univ. Technol. 2013, 33 (5), 320-322. (19) Zeng, S. Study ON BIOMASS COMBUSTION PERFORMANCE IN LAYER COMBUSTION FURNACE; Beijing Jiaotong University, 2011. (20) Youhaihui. Experimental Study on Combustion Optimization of Circulating Fluidized Bed Waste Incinerator; Zhejiang University, 2021. (21) Wu, Y. Analysis on the Problems of Coking and Ash Deposition in Mechanical Grate Incinerator of Domestic Garbage and Study on Control Countermeasures; Tsinghua University, 2013.

