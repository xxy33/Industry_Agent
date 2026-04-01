## Page 1

# Mechanism of Working Fluid Circulation in the Multisource Organic Solid Waste Incinerator

Yifan Bie, Qiang Cheng & Zixue Luo

To cite this article: Yifan Bie, Qiang Cheng & Zixue Luo (22 Aug 2024): Mechanism of Working Fluid Circulation in the Multisource Organic Solid Waste Incinerator, Heat Transfer Engineering, DOI: 10.1080/01457632.2024.2392079

To link to this article: https://doi.org/10.1080/01457632.2024.2392079

© 2024 The Author(s). Published with license by Taylor & Francis Group, LLC

Published online: 22 Aug 2024.

Submit your article to this journal

Article views: 250

View related articles

View Crossref data

## Page 2

Mechanism of Working Fluid Circulation in the Multisource Organic Solid Waste Incinerator

Yifan Bie, Qiang Cheng, and Zixue Luo

National Key Laboratory of Coal Combustion and Low Carbon Utilization, Huazhong University of Science and Technology, Wuhan, P.R. China

ABSTRACT

Garbage incineration power generation is utilized to dispose of multi-source organic solid waste. This work constructed a mathematical model for a 750 t/d garbage incinerator to reveal the coupled response between the boiler and furnace sides. Field experiments validated the model, exploring various operating conditions including different loads, fuel blending ratios, primary air, and internal flue gas recirculation (IGR) air flow rates. Increasing the load by 9.1% raised furnace heat exchange by 4.0% but reduced economizer heat exchange by 19.0%. Introducing waste cloth strips and paper mill waste enhanced furnace water-cooled wall heat transfer but reduced economizer heat exchange. A 10.8% rise in primary air flow increased superheater heat exchange by 7.8%. Similarly, a 21.3% rise in IGR air flow increased economizer heat exchange by 9.0%. The temperature rise and enthalpy rise in the superheater were higher when the low calorific value of the fuel was higher. Increasing primary air velocity enhanced heat transfer, raising the outlet temperature of the medium-temperature superheater, necessitating an increase in secondary water spray to adjust the outlet temperature of the high-temperature superheater. This work provides guidance for the design and practical operation of multi-source solid waste incinerators.

Introduction

Although energy conservation has gained substantial attention from governments worldwide, the industrialization of many developing countries has created significant energy demands [1,2]. The continuous expansion of urban populations in countries, such as China and India have resulted in increasingly severe urban household waste issues, necessitating resource-oriented treatment of urban household waste [3,4]. The use of waste incineration to generate power has become a key development direction in the field of power generation. Some developed countries, such as Germany and Japan, have made profound technological accomplishments in this area, with a high level of waste incineration power generation technologies. They can efficiently handle flue gas during incineration, reduce pollutant emissions, and even achieve zero pollution. In contrast, China and other developing countries have demonstrated limited flue gas treatment technologies for waste incineration power generation, leaving considerable room for improvement [5-7].

Waste incineration can significantly reduce the flow rate and quantity of waste, and the heat generated during incineration can be utilized for production processes and daily use [8]. Incineration and boiler-side heat transfer of multi-source organic solid waste are key factors determining the economic feasibility and safety of waste incineration furnaces [9,10]. The distribution of combustion gas temperature, the heat flux density of heat exchange tubes, and the heat distribution of various components in the boiler have variable impacts on the generation and emission of pollutants, such as nitrogen oxides, the generation of slag, and the fouling of furnace walls [11,12]. Fuel selection significantly impacts combustion and heat transfer processes.

Different types of waste have different elemental compositions, water contents, and lower heating values, which also influence the combustion performance [13,14]. Changes in combustion load, primary air flow rate, and flue gas recirculation flow rate affect the

CONTACT Professor Zixue Luo luozixue@hust.edu.cn National Key Laboratory of Coal Combustion and Low Carbon Utilization, Huazhong University of Science and Technology, Wuhan 430074, P.R. China.

© 2024 The Author(s). Published with license by Taylor & Francis Group, LLC

This is an Open Access article distributed under the terms of the Creative Commons Attribution-NonCommercial License (http://creativecommons.org/licenses/by-nc/4.0/), which permits unrestricted non-commercial use, distribution, and reproduction in any medium, provided the original work is properly cited. The terms on which this article has been published allow the posting of the Accepted Manuscript in a repository by the author(s) or with their consent.

## Page 3

## Nomenclature

| Name                  | Description                                                                 |
|-----------------------|-----------------------------------------------------------------------------|
| \( A_{ar} \)          | as received ash content                                                      |
| \( a_{F} \)           | furnace system blackness                                                      |
| \( a_{fl} \)          | flame blackness                                                              |
| \( a_{g} \)           | flue gas blackness                                                           |
| \( a_{tu} \)          | tube wall blackness                                                          |
| \( a_{w} \)           | water-cooled wall surface blackness                                            |
| \( Bo \)              | Boltzmann criterion number                                                      |
| \( c_{p} \)           | specific heat at constant pressure, kJ/(kg·°C)                                |
| \( c_{ro} \)          | bundle row correction factor                                                      |
| \( c_{s} \)           | bundle structure correction factor                                            |
| \( C \)              | intermediate calculated value                                                      |
| \( C_{ar} \)          | as received carbon content                                                      |
| \( d \)              | tube diameter, m                                                                  |
| \( D \)              | the flow rate of water, t/h                                                       |
| \( e \)              | distance from the tube center to the wall, m                                    |
| \( FC_{ar} \)       | as received fixed carbon                                                         |
| \( H \)              | surface area, m²                                                                  |
| \( H_{ar} \)          | as received hydrogen content                                                      |
| \( H_{e} \)           | effective radiated surface area, m²                                             |
| \( H_{f} \)           | furnace area, m²                                                                    |
| \( IGR \)            | internal flue gas recirculation                                                      |
| \( I_{fa}^{0} \), \( I_{fa}^{1} \) | enthalpies of hot and cold air, kJ/kg                                         |
| \( k \)              | weakening coefficient, 1/(m·MPa)                                                   |
| \( k_{g} \)           | three-atom gas weakening coefficient, 1/(m·MPa)                                   |
| \( k_{a} \)           | ash particle weakening coefficient, 1/(m·MPa)                                     |
| \( k_{co} \)          | coke particle correction coefficient, 1/(m·MPa)                                   |
| \( K \)              | total heat transfer coefficient, kW/(m²·°C)                                        |
| \( m \)              | calculation coefficient                                                             |
| \( M_{ar} \)          | as received moisture                                                              |
| \( N_{ar} \)          | as received nitrogen content                                                       |
| \( Nu \)             | Nusselt number                                                                   |
| \( O_{ar} \)          | as received oxygen content                                                         |
| \( p \)              | pressure, MPa                                                                     |
| \( Pr \)             | Prandtl number                                                                   |
| \( q_{1(2, 3)} \)     | percentage of the heat loss, %                                                      |
| \( q_{r} \)           | heat flux density on the radiation heating surface, kW/m²                        |
| \( Q \)              | heat transfer, kJ/kg                                                                 |
| \( Q_{a} \)           | heat brought into the furnace with air, kJ/kg                                      |
| \( Q_{ab} \)          | convective heat absorption of working fluid, kJ/kg                                |
| \( Q_{e} \)           | effective heat release in the furnace, kJ/kg                                       |
| \( Q_{El} \)          | calculated economizer heat transfer, kJ/kg                                        |
| \( Q_{E2} \)          | measured economizer heat transfer, kJ/kg                                          |
| \( Q_{H1} \)          | calculated horizontal flue heat transfer, kJ/kg                                   |
| \( Q_{H2} \)          | measured horizontal flue heat transfer, kJ/kg                                   |
| \( Q_{l} \)           | the lower heating value of the fuel, kJ/kg                                        |
| \( Q_{re} \)          | convective heat release of flue gas, kJ/kg                                        |
| \( Q_{t} \)           | convective heat transfer, kJ/kg                                                      |
| \( Re \)             | Reynolds number                                                                   |
| \( s \)              | entropy, kJ/(kg·°C)                                                                    |
| \( S \)              | the spacing of water-cooled wall tubes, m                                            |
| \( S_{ar} \)          | as received sulfur content                                                          |
| \( S_{1} \)           | transverse pitch, m                                                                  |
| \( S_{2} \)           | longitudinal pitch, m                                                                 |
| \( t \)              | temperature, °C                                                                   |
| \( t_{F1} \)          | calculated furnace exit gas temperature, °C                                       |
| \( t_{F2} \)          | measured furnace exit gas temperature, °C                                           |
| \( t' \)            | inlet working fluid temperature, °C                                                   |
| \( t'' \)            | outlet working fluid temperature, °C                                                   |
| \( T_{0} \)           | theoretical combustion temperature, °C                                             |
| \( T_{1} \)           | assumed furnace outlet gas temperature, °C                                           |
| \( T_{2} \)           | calculated furnace outlet gas temperature, °C                                           |

| Name                  | Description                                                                 |
|-----------------------|-----------------------------------------------------------------------------|
| \( T_{a} \)          | the ash wall temperature, °C                                                      |
| \( T_{g} \)          | the flue gas temperature, °C                                                      |
| \( T_{st} \)          | the outer surface temperature of the ash layer, °C                             |
| \( V \)              | average heat capacity of flue gas, kJ/(kg·°C)                                     |
| \( V_{ar} \)          | as received volatile matter                                                       |
| \( V_{F} \)          | furnace volume, m³                                                                 |
| \( x \)              | effective view factor                                                               |

### Greek symbols

| Name                  | Description                                                                 |
|-----------------------|-----------------------------------------------------------------------------|
| \( \Delta h \)          | enthalpy change in the superheater, kJ/kg                                               |
| \( \Delta I \)          | enthalpy drop of flue gas and, kJ/kg                                                      |
| \( \Delta i \)          | enthalpy increase of working medium, kJ/kg                                               |
| \( \Delta t \)          | logarithmic temperature difference, °C                                                   |
| \( \Delta x \)          | air leakage coefficient                                                               |
| \( \alpha \)          | excess air coefficient                                                                    |
| \( \alpha_{c} \)       | convective heat transfer coefficient, kW/(m²·°C)                                       |
| \( \alpha_{g} \)       | heat transfer coefficient on the flue gas side, kW/(m²·°C)                                |
| \( \alpha_{r} \)       | radiation heat transfer coefficient, kW/(m²·°C)                                       |
| \( \alpha_{w} \)       | heat transfer coefficient on the water side, kW/(m²·°C)                                     |
| \( \theta \)          | dimensionless furnace outlet gas temperature                                            |
| \( \theta' \)          | inlet flue gas temperatures, °C                                                          |
| \( \theta'' \)          | outlet flue gas temperatures, °C                                                          |
| \( \varphi \)          | thermal insulation coefficient                                                          |
| \( \sigma_{0} \)       | Stefan-Boltzmann constant, W/(m²·K⁴)                                                      |
| \( \gamma \)          | proportion of the water wall covered in the furnace ratio of the bed area to the furnace wall area |
| \( \rho \)          | flow velocity of flue gas, m/s                                                             |
| \( \lambda \)          | thermal conductivity, W/(m·°C)                                                           |
| \( \mu \)          | dynamic viscosity, kg/(m·s)                                                              |
| \( \nu \)          | kinematic viscosity, m²/s                                                                 |
| \( \delta \)          | radiation layer thickness, m                                                                 |
| \( \xi \)          | utilization coefficient                                                                 |
| \( \epsilon \)          | grey pollution coefficient, (m²·°C)/kW                                                      |
| \( \eta \)          | average error                                                                           |

### Subscripts

| Name                  | Description                                                                 |
|-----------------------|-----------------------------------------------------------------------------|
| \( a \)              | ash wall                                                                           |
| \( ab \)              | absorption                                                                      |
| \( ar \)              | as received                                                                    |
| \( c \)              | convection                                                                       |
| \( ca \)              | cold air                                                                         |
| \( cal \)             | calculated                                                                      |
| \( co \)              | coke                                                                             |
| \( e \)              | effective                                                                        |
| \( E \)              | economizer                                                                       |
| \( F \)              | furnace                                                                          |
| \( fl \)              | flame                                                                           |
| \( g \)              | gas                                                                              |
| \( H \)              | horizontal                                                                      |
| \( ha \)              | hot air                                                                          |
| \( l \)              | lower                                                                           |
| \( p \)              | pressure                                                                         |
| \( r \)              | radiation                                                                        |
| \( re \)              | release                                                                         |
| \( ro \)              | row                                                                             |
| \( s \)              | structural                                                                       |
| \( su \)              | surface                                                                          |
| \( t \)              | transfer                                                                         |
| \( tu \)              | tube                                                                             |
| \( w \)              | water                                                                           |

## Page 4

combustion and heat transfer processes. The highest thermal efficiency of the boiler is achieved when its load is between 85% and 100% of its rated evaporation capacity [15,16]. Therefore, this study aims to explore the impact of load on boiler combustion under maximum efficiency and during stable operation by using the collaborative disposal of organic solid waste from domestic sources (including household waste, kitchen waste, and municipal sludge) and industrial sources (including paper mill waste, biopharmaceutical waste residues, and industrial sludge).

The basic principle of internal flue gas recirculation (IGR) involves introducing a portion of low-temperature flue gas (∼250–350°C) from the tail flue of the boiler into the furnace through a recirculation fan to improve the combustion efficiency of the furnace [17,18]. The effects of the IGR extraction point, introduction position, and recirculation rate on component wear, temperature, and pollutant emissions have been discussed in detail. However, further exploration is needed to understand how changing the IGR flow rate affects the heat absorbed by the heating surface and the overall operation of the system [17,19].

China predominantly utilizes the 1973 thermodynamic calculation standard of the Soviet Union [20], which was formulated based on test data from a unit with a boiler evaporation capacity of 300 t/h and remains relatively effective for boilers with capacities of 300 t/h and below [21]. In recent years, with the introduction of larger-capacity units from Europe and the United States, China has also adopted numerous calculation methods from these regions, including the thermodynamic calculation standards of companies, such as Combustion Engineering, Foster Wheeler, and Babcock & Wilcox in the United States [22]. Because steam evaporation in this study was ∼70 t/h, the use of the 1973 standard is deemed appropriate. Many studies have also applied these calculation methods to pulverized coal boilers [23]. This paper aims to extend the application of standard boiler thermodynamic calculation methods to multi-source organic solid waste incinerators and explore their adaptability. Numerous scholars have proposed methods for calculating boiler efficiency and have achieved online boiler efficiency calculations that have been used to improve the boiler's thermal efficiency [24,25]. Some scholars have also discussed the heat transfer mechanisms of individual heating surfaces in boilers, such as superheaters, water walls, and economizers [26–28]. However, limited research has considered and compared each heating surface as a whole.

This study focused on a waste incineration furnace with a daily processing capacity of 750 tons, which processed multi-source organic solid waste. Mechanistic studies were used to obtain expressions for combustion heat transfer in the incineration furnace. A zero-dimensional model was constructed to calculate results, such as flue gas and working fluid temperature and heat exchange amount and percentages for each heat exchange surface. These results were compared with on-site measurements to validate the model. By varying the fuel blending ratio, operating load, primary air flow rate, and IGR flow rate, a thermodynamic chart of the system was developed, which revealed the response mechanisms of the thermal characteristics of the multi-source organic solid waste incineration furnace under different operating conditions.

**Computational model**

Figure 1 illustrates the boiler studied in this paper. The flue gas passed through the vertical flue, where it exchanged heat with the water-cooled wall. It then entered the horizontal flue, where it exchanged heat with the superheater and the water-cooled wall of the horizontal flue. Next, it entered the tail flue, where it exchanged heat with the economizer before finally being discharged. The working fluid cycle was divided into four stages (Figure 1): A1 (economizer stage), A2 (water-cooled wall stage), A3 (superheater stage), and A4 (turbine stage).

The heat transfer in the incineration furnace was divided into two parts: the furnace chamber and the rear flue. The former mainly includes the water-cooled wall of the vertical flue in the furnace chamber, where radiative heat transfer accounts for more than 95% and convective heat transfer is neglected during modeling. The latter includes the water-cooled wall of the horizontal flue, the superheater, and the rear economizer, where both convective heat transfer and radiative heat transfer must be considered [21].

**Selection of heat transfer models**

The water-cooled wall in the vertical flue only considered radiative heat transfer from the high-temperature flue gas and provided the majority of the heat transfer during the entire process. The pressure in the steam drum was ∼6.3 MPa, and the saturation temperature was ∼278°C. The actual temperature of the working fluid at the inlet of the water-cooled wall tubes was slightly lower than the saturation temperature. The water-cooled wall heated saturated water and provided the latent heat of vaporization to become saturated steam. The heated saturated steam returned to the

## Page 5

steam drum. In calculations, the effective radiative surface area, \( H_e \) (the product of the actual radiative surface area \( H \) and the effective view factor \( x \)), must be used. \( H \) is a structural parameter, \(\sim 1326.04 \, \text{m}^2\) in this case. The value of \( x \) depends on the layout of the water-cooled wall and includes parameters, such as the spacing of water-cooled wall tubes (\( S \)), tube diameter (\( d \)), and the distance from the tube centerline to the wall (\( e \)). The structure shown in Figure 2a includes water-cooled wall tubes embedded in the wall, where \( e = 0 \), \( d = 60 \, \text{mm} \), and \( S = 80 \, \text{mm} \). Referring to relevant line charts, the effective view factor was taken as \( x = 0.88 \).

The gas temperatures in the horizontal and tail flues were relatively low, considering the contribution of both convective and radiative heat transfer. The horizontal flue consisted of high-temperature, medium-temperature, and low-temperature superheaters, as well as water-cooled walls on the top, sides, and partition screens. The tail flue included an economizer section. The sum of the heat absorbed by the working fluid in the superheater section and water-cooled wall section of the horizontal flue should equal the total heat released by the flue gas. Similarly, in the tail flue economizer section, the heat released by the flue gas should equal the heat absorbed by the working fluid.

Although the high, medium, and low-temperature superheaters and economizer had different tube diameters, spacing, numbers of tubes, and lengths, their overall structures were similar, making the calculation results comparable. As an example, the structure of the high-temperature superheater is briefly described.

The flue gas and working fluid flowed countercurrently, where the flue gas swept through the tube bundle from the left end to the right end, and the working fluid flowed vertically, entering from the upper part of the pipes on the right end, passing through each pipe sequentially, and finally exiting from the upper part of the pipes on the left end. After releasing heat, the temperature of the flue gas decreased and flowed into the medium-temperature superheater for further heat exchange. After leaving the medium-temperature superheater, the working fluid flowed into the heater, where it absorbed heat, increased its temperature, and was then sent to the heater. The high-temperature and high-pressure main steam were sent to the turbine.

Figure 2b is the main view of the high-temperature superheater, that illustrates the direction of steam flow. Figure 2c shows that the high-temperature superheater has 71 rows and 16 columns of tubes. The partial enlargement in Figure 2d reveals the transversely arranged tube bundle, which is common for high, medium, and low-temperature superheaters and economizers.

The experimental fuels included domestic garbage, sludge, waste cloth strips, and paper mill waste, whose industrial analyses and elemental compositions are presented in Table 1. By using the corresponding lower heating values, the lower heating values of mixed fuels with different blending ratios were calculated. Based on the elemental analysis of the fuel, the flue gas composition under complete combustion was determined. Then, considering the oxygen content at the end of the flue (as measured by an on-site continuous emission monitoring system), the excess air coefficient was calculated to obtain the actual flue gas composition, which included \( \text{CO}_2 \), \( \text{N}_2 \), \( \text{H}_2\text{O} \), and \( \text{O}_2 \).

## Page 6

Interpolation in the gas enthalpy-temperature table was used to calculate the enthalpies of the combined gases at various temperatures, i.e., the enthalpy values of the flue gas [29].

The computational model in this paper was built upon the zero-dimensional model outlined in the 1973 Soviet thermal calculation standards [20]. Excel software was employed for the calculations.

Heat transfer model establishment

Calculation of radiative heat transfer in the furnace

Due to the numerous factors influencing actual heat transfer, it is difficult to describe furnace heat transfer using purely mathematical methods, so a semi-empirical equation simulation calculation was employed [30,31]. The flue gas composition can be determined based on the fuel composition. To determine the furnace temperature, we initially compute the effective heat release \( Q_e \):

\[
Q_e = Q_l \frac{100 - q_1 - q_2 - q_3}{100 - q_3} + Q_a \tag{1}
\]

where \( Q_l \) is the lower heating value of the fuel; \( Q_a \) is the heat introduced into the furnace by air; \( q_1 \) is the proportion of physical heat loss of ash (0-1%); \( q_2 \) is the ratio of heat loss of incomplete combustion of gas.

## Page 7

(0–3%); \(q_3\) is the ratio of heat loss of incomplete combustion of solid (5%–20%).

The term \(Q_a\) in Equation (1) primarily encompasses the heat carried by hot air and cold air. The former comprises the primary air and IGR airflow, while the latter primarily consists of a small quantity of outside air leakage. \(Q_a\) is calculated by the following equation:

\[
Q_a = (\alpha' - \Delta x)I_{ha}^0 + \Delta xI_{ca}^0
\]  

(2)

where \(I_{ha}^0\) and \(I_{ca}^0\) are the enthalpies of hot and cold air; \(\alpha'\) and \(\Delta x\) are the excess air coefficient and air leakage coefficient, respectively.

The flue gas temperature, i.e., the theoretical combustion temperature, was obtained by combining the effective heat release in the furnace with a flue gas enthalpy-temperature table.

By considering the enthalpy of each constituent gas at various temperatures and incorporating the effective heat release \(Q_e\), the theoretical combustion temperature \(T_0\) can be determined from the flue gas enthalpy-temperature table. Determining the outlet gas temperature of the furnace was a process involving assumptions and verification. First, we assumed the furnace outlet gas temperature \(T_1\). Through a series of calculations, we obtained the dimensionless furnace outlet gas temperature \(\theta\) and the furnace outlet gas temperature \(T_2 = \theta T_0\). \(T_2\) was compared with the assumed \(T_1\), and if there was a significant difference, this process was repeated until convergence. Finally, the obtained furnace outlet gas temperature was compared with the temperature measured on-site to verify the calculation accuracy. The dimensionless furnace outlet gas temperature \(\theta\) was calculated as follows. \(\theta\) can be calculated by Equation (3):

\[
C = \frac{\theta^4}{1 - \theta}
\]  

(3)

The relation between \(C\) and \(\theta\) is obtained from Equation (3). To simplify the calculation, \(\theta\) and \(C\) were used to obtain a linear diagram to easily obtain the value of \(\theta\). The intermediate quantity \(C\) is calculated as follows:

\[
C = Bo(1/a_F + m)
\]  

(4)

where \(Bo\) is the Boltzmann criterion number; \(a_F\) is the furnace system blackness; \(m\) is a calculation coefficient. \(Bo\), \(a_F\) and \(m\) in Equation (4) are calculated as follows:

\[
Bo = \frac{\phi B_{cal}V}{\sigma_0 H_e T_0^3}
\]  

(5)

\[
a_F = \frac{1}{\frac{1}{a_w} + \gamma \frac{(1-a_f)(1-\rho)}{1-(1-a_f)(1-\rho)}}
\]  

(6)

\[
m = \sigma_0 T_{su}^4 / q_r
\]  

(7)

where \(\phi\) is the thermal insulation coefficient; \(B_{cal}\) is the calculated coal consumption; \(V\) is the average heat capacity of the flue gas; \(\sigma_0\) is the Stefan-Boltzmann constant; \(a_w\) is the water-cooled wall surface blackness; \(\gamma\) is the proportion of the water wall covered in the furnace; \(\rho\) is the ratio of the bed area to the furnace wall area; \(a_f = 1 - e^{-kp\delta}\) is the flame blackness and is related to gas flow rate fraction \(k\), pressure \(p\), and radiation layer thickness \(\delta\). This calculation of \(k\) and \(p\) is similar to \(a_g\) mentioned later, the radiation layer thickness in the furnace area \(\delta = 3.6 \frac{V_F}{H_F}\), \(V_F\) and \(H_F\) are furnace volume and furnace area, respectively; \(T_{su}\) is the outer surface temperature of the ash layer on the water-cooled wall tube; \(q_r\) is the heat flux density on the radiative heating surface and is obtained from the enthalpies of the inlet and outlet flue gases and the radiative heating surface area.

Heat transfer calculation in the rear flue

The temperature in the rear flue was relatively low, and both convective and radiative heat transfer must be considered [32]. The heat transfer on the flue gas side and the working medium side can be obtained from the enthalpy decrease of the flue gas, the enthalpy increases of the working medium, and the heat transfer obtained by calculating the heat transfer coefficient with the heat transfer temperature difference. The equations for calculating these three properties are as follows:

\[
Q_{re} = \phi (\Delta I + \Delta x \cdot I_{ca}^0)
\]  

(8)

\[
Q_{ab} = \frac{D\Delta i}{B_{cal}}
\]  

(9)

\[
Q_t = \frac{3.6KH\Delta t}{B_{cal}}
\]  

(10)

where \(D\) is the flow rate of water. Theoretically, the results obtained from these three aspects should be consistent, i.e., \(Q_{re} = Q_{ab} = Q_t\), and this can be used to verify agreement between the calculated results and actual data. The first two (the enthalpy drop of the flue gas \(\Delta I\) and the enthalpy increase of the working medium \(\Delta i\)) are relatively easy to obtain. The enthalpies of the flue gas and working medium (water) can be queried or calculated from the corresponding measurement points in the field boiler. The third method utilizes the heat transfer temperature

## Page 8

difference and the heat transfer coefficient to calculate the heat transfer quantity and is briefly introduced.

Each heat transfer component includes temperature measurement points before and after. For example, in the low-temperature superheater, the temperatures \(\theta'\), \(\theta''\) of the flue gas before and after and temperatures \(t'\), \(t''\) of the steam entering and leaving the tube can be measured. The temperature difference \(\Delta t\) was calculated using the logarithmic mean temperature difference equation:

\[
\Delta t = \frac{(\theta' - t'') - (\theta'' - t')}{\ln \frac{\theta' - t''}{\theta'' - t'}} \tag{11}
\]

The flow velocity \(\omega\) and temperature \(t\) of the flue gas are needed to obtain the physical properties of this portion of flue gas, where \(\omega\) is equal to the flue gas flow rate divided by the flow area, and \(t\) is the mean value of the inlet and outlet flue gas temperatures. From a flue gas physical property table, interpolation was performed to obtain the thermal conductivity \(\lambda\), dynamic viscosity \(\mu\), kinematic viscosity \(\nu\), and specific heat at a constant pressure \(c_p\). From these values, Prandtl number \((Pr)\), Reynolds number \((Re)\), and Nusselt number \((Nu)\) were calculated.

\[
Pr = \mu c_p / \lambda \tag{12}
\]

\[
Re = \omega d / \nu \tag{13}
\]

\[
Nu = 0.2c_r c_s Re^{0.65} Pr^{0.33} \tag{14}
\]

For the heat exchangers under investigation in this study, \(Re\) varies within the range of 400 to 4000, while \(Pr\) ranges from 0.6 to 0.8. The Nusselt number in Equation (14) is derived from an extensive series of experiments conducted under various tube arrangements and convective heat transfer conditions. This equation was used when flue gas swept across the tubes in a transverse and parallel manner. In the equation, \(c_r\) is the bundle row correction factor, \(c_s\) is the bundle structural characteristics correction factor, which is related to the tube diameter and the transverse and longitudinal pitches \(S_1\) and \(S_2\). As the high temperature superheater shown in Figure 2b, \(S_1 = 200 \text{ mm}\), \(S_2 = 100 \text{ mm}\), and \(c_r = 1\), \(c_s = 1.097\).

To calculate the convective heat transfer coefficient \(K\), it is necessary to determine the heat transfer coefficient \(\alpha_g\) on the flue gas side. This coefficient comprises both the convective heat transfer coefficient \(\alpha_c\) and the radiation heat transfer coefficient \(\alpha_r\), whose calculation methods are depicted in Equations (15) and (16), respectively:

\[
\alpha_c = Nu \lambda / d \tag{15}
\]

\[
\alpha_r = a_g \frac{a_{tu} + 1}{2} \sigma_0 T_g^3 \frac{1 - (T_a / T_g)^{3.6}}{1 - T_a / T_g} \tag{16}
\]

where \(a_g\) is the flue gas blackness; \(a_{tu}\) represents the blackness of the tube wall, which falls within the range of 0.8 to 0.9; \(\sigma_0 = 5.67 \times 10^{-11} \text{ kW}/(\text{m}^2 \cdot \text{K}^4)\) is the Stefan-Boltzmann constant; \(T_a\) is the ash wall temperature; \(T_g\) is the flue gas temperature. The flue gas blackness \(a_g\) is calculated as follows:

\[
a_g = 1 - e^{-k_p \delta} \tag{17}
\]

where \(p\) is the pressure, \(\delta = 0.9d(4S_1S_2/\pi d^2 - 1)\) is the radiation layer thickness, \(k = k_g + k_a + k_{co}\) is the gas weakening coefficient, including the three-atom gas weakening coefficient \(k_g\), ash particle weakening coefficient \(k_a\), and coke particle correction coefficient \(k_{co}\). \(k_g\) is related to the flow rate fraction of three-atom gases and water molecules, \(k_a\) is related to the diameter and concentration of ash particles, and \(k_{co}\) is related to the type of fuel. In this article, the value of \(k_{co}\) was set to 0.15. Then, we can calculate the heat transfer coefficient of the flue gas \(\alpha_g\):

\[
\alpha_g = \xi(\alpha_c + \alpha_r) \tag{18}
\]

where \(\xi\) is the utilization coefficient. The total heat transfer coefficient \(K\) was obtained:

\[
K = \frac{1}{1/\alpha_g + \epsilon + 1/\alpha_w} \tag{19}
\]

where \(\epsilon\) is the grey correlation coefficient. The heat transfer coefficient on the working fluid side \(\alpha_w\) was much greater than the heat transfer coefficient on the flue gas side if the working fluid was liquid water, which allowed the heat resistance on the working fluid side to be ignored. If the working fluid is water vapor, \(\alpha_w\) can be obtained by looking up the figure. Its value is still significantly larger than the convective heat transfer coefficient \(\alpha_g\) on the flue gas side, so it has little impact on the calculation results. The third method in Equation (10) is now available, in which we calculate the heat transfer \(Q_t\) using the heat transfer temperature difference \(\Delta t\) and heat transfer coefficient \(K\) and compare the result with the first two methods to complete the validation [20,33].

Results and discussion

Experimental conditions and model validation

In this study, we investigated the response characteristics of working fluid circulation in a multi-source organic solid waste incinerator under different operating conditions. Experiments involved adjusting fuel

## Page 9

blending ratios, loads (where an evaporation capacity of 57 t/h was the standard operating condition), primary air flow rates (where 88,600 m\(^3\)/h was the standard operating condition), and IGR air flow rate (where 51,900 m\(^3\)/h was the standard operating condition) under various conditions (Table 2, Case 1–13). The IGR air is extracted from the economizer's tail at a temperature of \(\sim 200^\circ C\). The entry point into the furnace is denoted in Figure 1.

The calculation model was primarily validated using the furnace exit gas temperature, horizontal flue gas heat exchange, and economizer heat exchange. The experimental results and model calculations for eight operating conditions were compared.

**Part 1: Validation of furnace water wall outlet temperature**

As explained in section "Calculation of radiative heat transfer in the furnace," the verification principle involved calculating the furnace exit gas temperature through an iterative process and comparing the result with the measured exit gas temperature. The boiler's actual measurement points included the upper smoke temperature of the third pass and the front smoke temperature of the high-temperature superheater. The measured furnace outlet temperature was the average of these two temperatures. A comparison of the calculated furnace outlet temperatures for eight sets is shown in Table 3, with an average error (absolute value) of \(\left| \frac{t_{E1} - t_{E2}}{t_{E2}} \right|\) as \(\eta_{E}\), which was 1.99%.

**Part 2: Validation of horizontal flue gas heat exchange**

As described in section "Heat transfer calculation in the rear flue," the horizontal flue gas included a high-temperature superheater, medium-temperature superheater, low-temperature superheater, and a small, water-cooled wall. A comparison of the heat transfer and working fluid absorption in the horizontal flue for eight sets is shown in Table 3, in which the average error (absolute value) of \(\left| \frac{Q_{H1} - Q_{H2}}{Q_{H2}} \right|\) as \(\eta_{H}\), which was 4.92%.

**Part 3: Validation of economizer heat exchange**

Using the principles and methods explained in section "Heat transfer calculation in the rear flue," a comparison of the economizer heat transfer and working fluid absorption for eight sets is shown in Table 3, with an average error (absolute value) of \(\left| \frac{Q_{E1} - Q_{E2}}{Q_{E2}} \right|\) as \(\eta_{E}\), which is 7.03%.

The calculated furnace temperature, horizontal flue gas heat exchange, and economizer heat exchange values were compared with the measured values in Figure 3, where circular symbols represent calculated values and triangle symbols represent measured values. The temperature measurement point within the

## Page 10

power plant exhibits an 8% margin of error. Given the direct correlation between the heat transfer value and enthalpy, coupled with its nearly linear relationship with temperature, we incorporated an 8% error margin into the measured data in Figure 3. We separated the validation into three sections using dashed lines, with the upper, middle, and lower parts representing horizontal flue heat exchange, economizer heat exchange, and furnace temperature, respectively [25]. The calculated values generally aligned well with the experimental results, with occasional discrepancies exceeding 10%. Operational fluctuations in industrial boilers and the relatively short duration of experimental runs may contribute to these deviations. Despite this, we believe that the overall consistency indicates the suitability of this calculation model for assessing waste incineration boilers.

Heat transfer and heat absorption percentage under different operating conditions

The heat transfer and its percentage were calculated for different heat-absorbing surfaces, including the furnace water walls, high-temperature superheater, medium-temperature superheater, low-temperature superheater, horizontal flue gas water walls, and a part of the economizer. These results were summed to obtain the total heat transfer of the horizontal flue, which included the sum of the high, medium, and low-temperature superheaters and the water walls of the horizontal flue. Changes in heat transfer and its percentage for different operating conditions were analyzed in terms of different loads with the same fuel, fuel blending ratios with the same load, primary air flow rates, and IGR air flow rates. For conditions with the same fuel but different loads (Cases 1–3), the heat transfer and its percentage for each part are shown in Table 4.

In Figure 4a, as the load increased, the heat transfer in the economizer decreased successively to 1375, 1208, and 1034 kJ/kg, while other parts showed less noticeable changes, and the total heat transfer decreased following the same trend. Figure 4b shows that over 50% of heat exchange of the horizontal flue gas increased at furnace water walls, which increased with the load, while the percentage in the economizer decreased. Increasing the load increased the furnace temperature to ensure heat transfer, and the fluid velocity also increased, which reduced the overall heat exchange time. These combined effects led to relatively constant heat exchange between the furnace water walls and horizontal flue, but the influence of the economizer temperature had a weaker effect, resulting in reduced heat transfer.

The heat transfer and its percentage for each part for conditions with the same load but different fuel blending ratios (Cases 4–7) are shown in Table 5.

Because boiler steam and feedwater flow rates unstably fluctuate, evaporation rates of 64–66 t/h were considered to have the same load. In this range, the results for different blending conditions were compared, and the lower heating values of the fuels are listed in Table 2. The heat transfer in the furnace water walls and the total heat transfer were directly proportional to the lower heating value of the fuel. Comparing the conditions of burning domestic garbage and 8:2:0:0 blend with those of 7:1:2:0 and 6:1:2:1 blend, the latter contains waste cloth strips and paper mill waste. Figure 5 shows when waste cloth strips and paper mill waste were blended, the heat transfer in the furnace water walls increased significantly, while the heat transfer in the rear economizer decreased significantly. Compared with domestic garbage and sludge, waste cloth strips and paper mill waste had a lower water content and higher contents.

Table 4. Comparison of heat transfer and proportion for different loads.

| Case | Total heat (kJ/kg) | Heat (kJ/kg) | Proportion | Horizontal flue | Economizer |
|------|-------------------|--------------|------------|----------------|------------|
|      |                   |              |            | Heat (kJ/kg)   | Proportion |
| 1    | 6885.5            | 3579.9       | 51.99%     | 1929.8         | 28.03%      |
| 2    | 6581.0            | 3485.5       | 52.96%     | 1887.3         | 28.68%      |
| 3    | 6388.4            | 3454.1       | 54.07%     | 1899.4         | 29.73%      |

## Page 11

of carbon, sulfur, and other elements. This resulted in higher heat values, higher furnace temperatures, and larger heat exchange differentials, producing more heat transfer in the furnace water walls. In the horizontal and rear flue, more gas reacted with alkaline substances in the ash hopper, which reduced the amount of flue gas, causing the flow velocity and temperature of the economizer part of the flue gas to decrease accordingly, thus reducing heat transfer in the economizer.

In experiments using different primary air flow rates, the fuel ratio was domestic garbage: sludge = 9:1 (Cases 8–10), and the heat transfer and its percentage for each part are shown in Table 6.

Figure 6 shows that increasing the primary air flow rate had almost no effect on the heat transfer in the furnace water walls, but it increased the heat transfer in the low, medium, and high-temperature superheaters of the horizontal flue. Heat transfer in the economizer showed no significant change, and the overall increase was consistent with increases in the superheaters of the horizontal flue. The percentage of heat transfer in the furnace water walls decreased, while that in the horizontal flue superheaters increased.

## Page 12

Figure 6. Different primary air flow rate. (a) Heat exchange and (b) proportion.

Table 7. Comparison of heat transfer and proportion for different IGR air flow rate.

| Case | Total heat (kJ/kg) | Heat (kJ/kg) | Proportion | Horizontal flue | Heat (kJ/kg) | Proportion | Economizer |
|------|------------------|-------------|------------|----------------|-------------|------------|------------|
| 11   | 6083.4           | 3056.9      | 50.25%     | 1977.8         | 32.51%      | 1048.7     | 17.24%     |
| 12   | 6133.2           | 2995.8      | 48.84%     | 2058.1         | 33.56%      | 1079.3     | 17.60%     |
| 13   | 6294.4           | 3067.0      | 48.73%     | 2040.9         | 32.42%      | 1186.5     | 18.85%     |

Figure 7. Different IGR air flow rate. (a) Heat exchange and (b) proportion.

Figure 8. Four main stages of the water cycle. (a) Economizer section, (b) water wall section, (c) superheater section, and (d) turbine section.

## Page 13

Increasing the primary air flow rate also had little effect on the gas temperature in the furnace, where heat exchange primarily occurred by radiation. In the horizontal flue, significant convective heat exchange occurred in the superheater, and increasing the flue gas velocity increased the convective heat transfer coefficient, leading to a corresponding increase in heat transfer.

For experiments with different IGR air flow rates, the fuel ratio was set as domestic garbage: sludge = 9:1 (Cases 11-13), and the heat transfer and its percentage for each part are shown in Table 7.

Figure 7 shows that increasing the IGR air flow rate increased the total heat transfer. The heat transfer and its percentage in the high-temperature superheater and the economizer also increased, while other parts did not significantly change. A higher IGR air flow rate slightly decreased the gas temperature, increased the flue gas flow in the horizontal and rear flue, and increased the flow velocity. These combined effects increased the heat transfer in the high-temperature superheater of the horizontal flue, while there were no significant changes in heat transfer in the medium and low-temperature superheaters of the horizontal flue. When passing through the horizontal flue, IGR air was less likely to react and form solid deposits, resulting in a smaller reduction in flue gas flow rate.

Figure 9. Temperature-entropy diagram of the water cycle.

Figure 10. Temperature-entropy diagrams for different cofiring ratios. (a) Pure burning of household waste, (b) garbage: sludge = 8:2, and (c) garbage: sludge: cloth: paper = 6:1:2:1.

## Page 14

Consequently, the heat transfer coefficient in the economizer part of the flue gas increased, which increased the heat transfer.

**Temperature-entropy diagram of working fluid cycle**

Figure 8 depicts a schematic diagram of the four main stages of the working fluid cycle. Figure 9 shows the temperature-entropy diagram of the thermodynamic process of the working fluid cycle in this experiment, with entropy (s) on the horizontal axis and temperature (t) on the vertical axis. To the left of the black line is the saturated water line (lower limit line), and to the right is the saturated steam line (upper limit line). Colored lines 1–11 represent the thermodynamic processes of this cycle. Figure 9 corresponds to the four stages of the working fluid cycle in Figure 8.

The amount of water for spray water desuperheating can be adjusted in real-time. Under different operating conditions, the amount of spray water for primary and secondary desuperheating can be increased or decreased to lower or raise the temperature of superheated steam to meet different requirements. Increasing the amount of primary spray water reduced the inlet temperature of the medium-temperature superheater, and increasing the amount of secondary spray water reduced the inlet temperature of the high-temperature superheater.

Figure 10 shows the temperature-entropy diagrams for three different co-firing scenarios: Case 4, Case 5, and Case 7.

Sludge has a lower calorific value than waste cloth strips and paper mill waste. The temperature difference \(\Delta t_{5,6}\) and enthalpy increase \(\Delta h_{5,6}\) in the low-temperature superheater were slightly higher for Case 7 than for Case 4 and Case 5. Similarly, \(\Delta t_{7,8}\) and \(\Delta h_{7,8}\) in the medium-temperature superheater followed the same trend. The heat transfer in the low-temperature and medium-temperature superheaters increased slightly upon increasing the primary air flow rate. The outlet temperature of the medium-temperature superheater increased, which required an increase in the secondary spray water desuperheating to lower the inlet temperature of the high-temperature superheater.

Figure 11. Temperature-entropy diagrams for different primary air flow rate. (a) Standard operating condition, (b) 106.66% primary air flow rate, and (c) 110.84% primary air flow rate.

## Page 15

Figure 11 shows the temperature-entropy diagrams for Cases 8–10 with different primary air flow rates. The temperature difference \(\Delta t_{5,6}\) in the low-temperature superheater slightly increased to 66.1, 69.8, and 71.0°C for Case 8, Case 9, and Case 10, respectively, and the enthalpy increase \(\Delta h_{5,6}\) followed the order Case 8 < Case 9 < Case 10. Similarly, \(\Delta t_{7,8}\) increased in the medium-temperature superheater to 108.3, 114.8, and 122.1°C for Case 8, Case 9, and Case 10, respectively. The enthalpy increased \(\Delta h_{7,8}\) followed the same order. The heat transfer in the low-temperature and medium-temperature superheaters slightly increased with the primary air flow rate. The outlet temperature of the medium-temperature superheater increased, which required an increase in secondary spray water desuperheating to lower the inlet temperature of the high-temperature superheater.

**Conclusions**

This study focused on a waste incinerator processing 750 tons of various organic solid waste per day. A mathematical model was established and validated using field-measured data to examine the effect of changes in the working conditions of the furnace, horizontal and tail flues, including water-cooled walls, superheaters, and economizers. The results calculated using the model showed good agreement with measured values, with an average error of 1.99% for the furnace exit gas temperature, 4.92% for the horizontal flue heat transfer, and 7.03% for the economizer heat transfer. Burning the same fuel at a higher load decreased the economizer heat transfer and total heat transfer, while the heat transfer in the furnace water-cooled walls and horizontal flue remained stable. The co-combustion ratio of fuels affected the heat transfer in the furnace water-cooled walls, total heat transfer, and the low calorific value of the fuel exhibited a proportional relationship. Considering the specific characteristics of different waste materials, sludge possessed a higher moisture content and lower calorific value, resulting in a lower furnace temperature when co-combusted. To ensure stable combustion, it is recommended to control the co-combustion ratio of sludge within 20%, as excessive blending ratios may adversely affect stability. Conversely, waste cloth strips and paper mill waste exhibited higher calorific values, and co-combustion with these materials may elevate the furnace temperature, partially compensating for the impact of sludge co-combustion. Increasing the primary air flow rate led to a nearly constant heat transfer in the furnace water-cooled walls, but heat transfer in the low, medium, and high-temperature superheaters of the horizontal flue increased, while the economizer heat transfer remained unchanged. Increasing the IGR air flow rate increased the total heat transfer, with higher heat transfer and proportions in the high-temperature superheater and economizer and no significant changes in other components. The water cooler between the superheaters adjusted steam temperature, requiring no additional cooling for low-calorific-value fuels but reducing the steam inlet temperature of the high-temperature superheater for high-calorific-value fuels, such as those with a ratio of 6:1:2:1, through secondary water cooling. This systematic investigation of performance variations of an incinerator under different conditions provides theoretical support for optimizing the structure and parameters of internal heat exchangers.

**Disclosure statement**

No potential conflict of interest was reported by the author(s).

**Funding**

This work was supported by the National Key Research and Development Program of China (2019YFC1904003).

**Notes on contributors**

Yifan Bie is a master's student at the School of Energy and Power Engineering, Huazhong University of Science and Technology, China. He obtained his bachelor's degree from Huazhong University of Science and Technology. His master's research focuses on the heat transfer calculations of multi-source solid waste incinerators. His areas of interest include solid waste incineration and heat transfer.

Qiang Cheng is a doctoral supervisor and professor at the State Key Laboratory of Coal Combustion at Huazhong University of Science and Technology, China. He obtained his bachelor's and doctoral degrees from Huazhong University of Science and Technology. He holds the title of "Huazhong Distinguished Scholar" at the university and has been a visiting scholar at the Georgia Institute of Technology in the United States. Additionally, he serves as a scientific council member at the International Center for Heat and Mass Transfer (ICHMT) and acts as an editorial board member for several journals, such as "AIMS Energy," "Coal Conversion," and "Hubei Electric Power."

## Page 16

Zixue Luo is a doctoral supervisor and professor at the State Key Laboratory of Coal Combustion at Huazhong University of Science and Technology, China. He obtained his bachelor's degree from Jiangxi University of Science and Technology, his master's degree from Guizhou Institute of Technology, and his doctoral degree from Huazhong University of Science and Technology. He serves as the Deputy Director of the Engineering Technology Center for National Environmental Protection on Low-Carbon Utilization of Coal and Heavy Metal Pollution Control. Additionally, he has been a visiting scholar at the Department of Mechanical Engineering at the University of Connecticut in the United States. His research primarily focuses on combustion diagnostics and optimization control, modeling of distributed parameters in thermal systems, thermal conversion, and utilization of solid waste, as well as diagnostic and control technologies for enriched oxygen combustion.

References

[1] J.-F. Mercure and P. Salas, "An assessment of global energy resource economic potentials," Energy, vol. 46, no. 1, pp. 322-336, Oct. 2012. DOI: 10.1016/j.energy.2012.08.018.
[2] J. Wu, L. Lv, J. Sun, and X. Ji, "A comprehensive analysis of China's regional energy saving and emission reduction efficiency: from production and treatment perspectives," Energy Policy, vol. 84, pp. 166-176, Sep. 2015. DOI: 10.1016/j.enpol.2015.05.005.
[3] V. Srivastava, S. A. Ismail, P. Singh, and R. P. Singh, "Urban solid waste management in the developing world with emphasis on India: challenges and opportunities," Rev. Environ. Sci. Biotechnol., vol. 14, no. 2, pp. 317-337, Oct. 2015. DOI: 10.1007/s11157-014-9352-4.
[4] P. Stehlik, "Heat transfer engineering in waste to energy systems," Heat Transf. Eng., vol. 28, no. 5, pp. 381-382, 2007. DOI: 10.1080/01457630701224685.
[5] Y. Nie, "Development and prospects of municipal solid waste (MSW) incineration in China," Front. Environ. Sci. Eng. China, vol. 2, no. 1, pp. 1-7, Mar. 2008. DOI: 10.1007/s11783-008-0028-6.
[6] X. Li et al., "Study on the relationship between waste classification, combustion condition and dioxin emission from waste incineration," Waste Dispos. Sustain. Energy, vol. 1, no. 2, pp. 91-98, Sep. 2019. DOI: 10.1007/s42768-019-00009-9.
[7] J. Lu, S. Zhang, J. Hai, and M. Lei, "Status and perspectives of municipal solid waste incineration in China: a comparison with developed regions," Waste Manag, vol. 69, pp. 170-186, Nov. 2017. DOI: 10.1016/j.wasman.2017.04.014.
[8] D. Fino, N. Russo, G. Saracco, and V. Specchia, "Process intensification pathways in the treatment of incinerator flue gases," Heat Transf. Eng., vol. 27, no. 6, pp. 30-37, 2006. DOI: 10.1080/01457630600672307.
[9] S. Grădziel, "Experimental verification of a new method for determining the thermal load of the combustion chamber waterwalls of power boilers," Heat Transf. Eng., vol. 44, no. 11-12, pp. 1039-1052, 2023. DOI: 10.1080/01457632.2022.2113442.
[10] P. Vainikka et al., "Bromine as an ash forming element in a fluidized bed boiler combusting solid recovered fuel," Fuel, vol. 90, no. 3, pp. 1101-1112, Mar. 2011. DOI: 10.1016/j.fuel.2010.11.032.
[11] S. Grădziel, "Analysis of thermal and flow phenomena in natural circulation boiler evaporator," Energy, vol. 172, pp. 881-891, Apr. 2019. DOI: 10.1016/j.energy.2019.02.003.
[12] G. M. Castilla, R. M. Montanés, D. Pallarès, and F. Johnsson, "Comparison of the transient behaviors of bubbling and circulating fluidized bed combustors," Heat Transf. Eng., vol. 44, no. 4, pp. 303-316, 2023. DOI: 10.1080/01457632.2022.2059214.
[13] H.-N. Guo, S.-B. Wu, Y.-J. Tian, J. Zhang, and H.-T. Liu, "Application of machine learning methods for the prediction of organic solid waste treatment and recycling processes: a review," Bioresour. Technol., vol. 319, pp. 124114, Jan. 2021. DOI: 10.1016/j.biotech.2020.124114.
[14] S. Chin, J. Jurng, J.-H. Lee, and J.-H. Hur, "Oxygen-enriched air for co-incineration of organic sludges with municipal solid waste: a pilot plant experiment," Waste Manag., vol. 28, no. 12, pp. 2684-2689, Dec. 2008. DOI: 10.1016/j.wasman.2008.01.004.
[15] F. Mermoud, A. Haroutunian, J. Faessler, and B. Lachal, "Impact of load variations on wood boiler efficiency and emissions: in-situ monitoring of two boilers (2 MW and 0.65 MW) supplying a district heating system," Arch. Ouvert., vol. 68, pp. 27-38, 2015.
[16] S. Zhao et al., "Migration behavior of trace elements at a coal-fired power plant with different boiler loads," Energy Fuels, vol. 31, no. 1, pp. 747-754, 2017. DOI: 10.1021/acs.energyfuels.6b02393.
[17] B. Shi, J. Hu, H. Peng, and S. Ishizuka, "Effects of internal flue gas recirculation rate on the NOx emission in a methane/air premixed flame," Combust. Flame, vol. 188, pp. 199-211, Deb. 2018. DOI: 10.1016/j.combustflame.2017.09.043.
[18] H. K. Kim, Y. Kim, S. M. Lee, and K. Y. Ahn, "NO reduction in 0.03-0.2 MW oxy-fuel combustor using flue gas recirculation technology," Proc. Combust. Inst., vol. 31, no. 2, pp. 3377-3384, Jan. 2007. DOI: 10.1016/j.proci.2006.08.083.
[19] E. Houshfar, R. A. Khalil, T. Lova's, and Ø. Skrebjerg, "Enhanced NOx reduction by combined staged air and flue gas recirculation in biomass grate combustion," Energy Fuels, vol. 26, no. 5, pp. 3003-3011, Apr. 2012. DOI: 10.1021/ef300199g.
[20] N. V. Kuznetsov, V. V. Mitora, I. E. Dubovskiy, and E. S. Karasina, Thermal Calculation of Boiler Units (Normative Method). Moscow: Energia, 1973.
[21] P. K. Chawdhry and B. W. Hogg, "Identification of boiler models," IEE Proc. D Control Theory Appl., vol. 136, no. 5, pp. 261-271, Sep. 1989. DOI: 10.1049/ip-d.1989.0035.
[22] K. Moslehi, M. Khadem, R. Bernal, and G. Hernandez, "Optimization of multiplant cogeneration system operation including electric and steam networks," IEEE

## Page 17

Trans. Power Syst., vol. 6, no. 2, pp. 484–490, May 1991. DOI: 10.1109/59.76690.

[23] G. Sankar, D. S. Kumar, and K. R. Balasubramanian, “Computational modeling of pulverized coal fired boilers—a review on the current position,” Fuel, vol. 236, pp. 643–665, Jan. 2019. DOI: 10.1016/j.fuel.2018.08.154.

[24] Y. Li and H. Gao, “On-line calculation for thermal efficiency of boiler,” 2010 Asia-Pacific Power and Energy Engineering Conference, Chengdu, China, Mar. 28–31, 2010. DOI: 10.1109/APPEEC.2010.5449383.

[25] P. Madejski and P. Żymelka, “Calculation methods of steam boiler operation factors under varying operating conditions with the use of computational thermodynamic modeling,” Energy, vol. 197, pp. 117221, Feb. 2020. DOI: 10.1016/j.energy.2020.117221.

[26] P. Madejski, D. Taler, and J. Taler, “Thermal and flow calculations of platen superheater in large scale CFB boiler,” Energy, vol. 258, pp. 124841, Nov. 2022. DOI: 10.1016/j.energy.2022.124841.

[27] J. Pan, G. Wu, and D. Yang, “Thermal-hydraulic calculation and analysis on water wall system of 600 MW supercritical CFB boiler,” Appl. Therm. Eng., vol. 82, pp. 225–236, May 2015. DOI: 10.1016/j.applthermaleng.2015.03.004.

[28] Y. Wang et al., “A novel thermodynamic method and insight of heat transfer characteristics on economizer for supercritical thermal power plant,” Energy, vol. 191, pp. 116573, Jan. 2020. DOI: 10.1016/j.energy.2019.116573.

[29] Y. A. Cengel, M. A. Boles, and M. Kanoğlu, Thermodynamics: An Engineering Approach, 10th ed. New York, NY: McGraw-Hill, 2019.

[30] K. Kurose, K. Miyata, S. Umezawa, and S. Ohmori, “Numerical simulation of the thermal radiation and convective heat transfer characteristics of the second superheater in a coal-fired thermal power plant boiler,” J. Mech. Eng., vol. 9, no. 4, pp. 22-00040, May 2022. DOI: 10.1299/mej.22-00040.

[31] Z. Zhang et al., “Investigation on the thermodynamic calculation of a 35 MWth oxy-fuel combustion coal-fired boiler,” Int. J. Greenhouse Gas Control, vol. 71, pp. 36–45, Apr. 2018. DOI: 10.1016/j.ijggc.2018.02.004.

[32] D. Taler and J. Taler, “Simplified analysis of radiation heat exchange in boiler superheaters,” Heat Transf. Eng., vol. 30, no. 8, pp. 661–669, 2009. DOI: 10.1080/01457630802659953.

[33] W. L. Wu et al., Boiler and Boiler Room Equipment, 4th ed. Beijing: China Building Industry Press, 2006.

