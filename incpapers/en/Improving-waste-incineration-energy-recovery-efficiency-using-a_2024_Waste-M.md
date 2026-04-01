## Page 1

Improving waste-incineration energy recovery efficiency using a reverse calculation algorithm to estimate waste composition and heating value

Minseob Lim, Youngjae Lee, Yongwoon Lee, Won Yang, Seongil Kim

Low-Carbon Emission Control R&D Department, Research Institute of Sustainable Development Technology, Korea Institute of Industrial Technology, Cheonan-si, Chungcheongnam-do, Republic of Korea

ABSTRACT

The heating value and composition of waste are crucial operational variables for understanding waste incinerators behavior and optimizing their operation. However, because the heating value and composition of waste are highly variable, their prediction in waste incineration plants is difficult. To overcome this issue, this study developed a novel method to derive heating value and composition waste via a reverse calculation algorithm using opacities of gas-phase-based model. In addition, a process simulation model was developed to predict the performance of waste incinerator systems. We derived heating values and compositions of waste in the target incinerator using the supposed method and proposed an operating strategy to improve the energy recovery efficiency of the waste incinerator through the process simulation model. The energy recovery efficiency increased by approximately 10% relative to that of the existing incinerator operation. The methodology developed in this study can be applied to various incinerator systems. Our study findings contribute to establishing an optimal operation of a waste incinerator by calculating the heating value and composition of waste.

1. Introduction

Waste generation is increasing with global population growth. Approximately 2.24 billion tonnes of waste were generated worldwide in 2020 and is expected to increase to 3.88 billion tonnes by 2050 (The World Bank, 2021). Accordingly, the importance of waste disposal methods is increasing. Among waste disposal methods, waste incineration is a technology that utilizes heat energy from waste. To effectively utilize energy from waste, various policy changes are underway, and interest in material recycling and energy recovery has grown in the waste management market (Park, 2014, 2017a, 2017b, 2017c). Currently, waste incinerator facilities utilize heat energy generated during incineration to produce steam, thereby reducing the consumption of fossil fuels used for steam production and decreasing carbon emissions. Waste incinerator companies operate not only through revenue from waste disposal fees but also by selling the produced steam.

The traditional focus of waste incinerator operations has been primarily on the development of incineration technology for waste, but the energy efficiency and management of environmental substances in waste incinerator systems are becoming increasingly important. Therefore, it is essential to ensure optimal operational management to achieve energy recovery efficiency and reduce pollutant emissions in waste incinerator systems. To solve these challenges, predicting the heating value and composition of the waste is crucial. The heating value of waste is a critical factor in understanding the combustion performance and characteristics of incineration facilities (Cho et al., 2009; Korea Energy Agency, 2015; National Institute of Environmental Research, 2015). However, the heating value and composition of waste highly fluctuate. Since the composition and heating value of waste can vary significantly depending on the region, weather, season, and origin type, predicting the waste composition and heating value is very challenging. Currently, waste incinerator facilities typically lack real-time information regarding the waste being fed into their systems, making real-time determination of waste characteristics difficult. Consequently, waste incineration facilities determine the waste input based on the expertise of the operators, aligning steam production, combustion chamber exit temperatures, and other factors with the design data. However, this operation method efficiently is difficult.

The existing methods for predicting the heating value of waste are as follows: The conventional methods for measuring lower heating value (LHV) involve taking partial samples and measuring them using a calorimeter or via elemental and three-component analysis methods. However, these methods cannot accurately reflect the heterogeneity of

* Corresponding author.
E-mail address: ksungil85@kitech.re.kr (S. Kim).

https://doi.org/10.1016/j.wasman.2024.10.014
Received 29 May 2024; Received in revised form 9 August 2024; Accepted 13 October 2024
Available online 19 October 2024
0956-053X/© 2024 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

Nomenclature

| C_p | Specific heat [kJ/kg °C] |
|----|-----------------------|
| h  | Enthalpy [kJ/kg]       |
| L  | Loss ratio [%]         |
| M  | Molar mass [kg/kmol]   |
| m  | Mass flow rate [kg/h]   |
| n  | Volume flow rate [Nm3/h] |
| Q  | Heat flow rate [MW]     |
| Q_L | Heat transfer rate [MW] |
| Q_loss | Heat loss [MW]        |
| T  | Temperature [°C]       |
| X  | Concentration [% or ppm] |
| η  | Efficiency [%]         |

Key to subscripts

| g  | Flue gas side |
|k  | Types of gases in the flue gas (CO₂, H₂O, O₂, and N₂) |
|o  | Outlet |
|s  | Steam |
|ws | waste |
|w-s | Water-steam side |

waste, as they are based on only a sample of it. Therefore, the representation of waste samples cannot be ensured, and the results display significant variation and lack objectivity because of their inability to reflect regional and seasonal characteristics (Kang et al., 2016; Kim et al., 2001). To address these problems, the European Union (EU) has derived a net calorific value (NCV) formula to estimate the heating value of waste via multiple regression analysis of data from incineration facilities (Benácková et al., 2012; Environmental Protection Agency, 2008; Reimann, 2006, 2012). Formula coefficients represent correction factors for heat losses of incinerator facilities. For South Korea, this formula has been modified and applied based on data from 53 domestic waste facilities (Ko et al., 2018; Kwon et al., 2017). However, the existing EU method for calculating the LHV of waste adjusts various variables using correction factors, which vary depending on the characteristics of the input waste, resulting in low accuracy. In addition, because the formula was derived from the results of general and high-temperature incinerator facilities, ensuring objectivity and representation is difficult when applying it to other incinerator facilities with different processing methods. Energy recovery efficiency calculation based on heating values is typically conducted using existing formulas and operational data of incinerators, owing to these limitations (Ko et al., 2017; Ministry of Government Legislation, 2016). To accurately calculate energy recovery efficiency, advanced techniques such as genetic programming and machine learning have been proposed to predict the composition of waste (Boumanchar et al., 2019; Dashti et al., 2019; Xing et al., 2019). However, these methods also have limitations as they require sufficient training data to accurately derive waste composition.

Therefore, to overcome the disadvantages of the existing method on the calculation of LHV of waste, this study proposed a novel method to link waste composition and heating values based on operating data, using an integrated reverse calculation algorithm. To achieve this, additional measurement instruments were installed in the target waste incineration system to collect operational data required by the algorithm, and a physics-based algorithm was developed to predict the heating value and composition of the waste by considering the relationship between the two. Additionally, a process simulation model for the incinerator system was developed to evaluate the energy recovery efficiency of the waste incineration system. In this study, the proposed method, based on real operational data and a physical model, can predict not only the heating value of waste but also its composition, reflecting the characteristics of the target incinerator system. By combining the derived waste composition and heating value with the process analysis model of the waste incinerator system, an optimal operation strategy was suggested by optimizing energy recovery efficiency. This methodology can contribute to improving energy efficiency and environmental performance by addressing the limitations of the existing heating value calculation and reflecting specific characteristics of each waste system, considering the unique features of waste incinerator facilities. By addressing the limitations in the existing heating value estimation, this methodology can reflect the characteristics of each waste incinerator system, thereby contributing to improved energy efficiency and environmental performance.

2. Target waste incinerator and operational data

Fig. 1 presents a schematic of the target waste incinerator and post-treatment systems including existing and new measurement points. The target system was a general stoker-type waste incinerator system, a waste-management and energy-generation system designed to combat approximately 95 tonnes of waste per day. This is a stepped counter-flow system in which the flow of waste and flue gas occur in opposite directions.

In the incinerator, waste is loaded onto a stoker, where it is mixed and transported by the reciprocating motion of the moving grate. Combustion air is introduced through the lower part of the stoker and inlet side of the secondary furnace, allowing the combustion to proceed sequentially. The system consists of primary and secondary furnaces to ensure efficient waste decomposition and combustion. In the primary furnace, approximately 80% of the total combustion air is preheated and injected to initiate thermal decomposition and combustion of the waste. In the secondary furnace, approximately 20% of the total combustion air mixes with flue gas, fully combusting the incompletely combusted materials and generating high-temperature flue gases. These hot flue gases pass through a waste heat recovery boiler, where the sensible heat of the flue gas generates steam at 28,000 kg/h.

Waste combustion can generate various environmental pollutants, such as nitrogen oxides (NO_x), sulfur oxides (SO_x), hydrogen chloride (HCl), and dust. To address environmental concerns, a flue gas post-treatment system was installed downstream of the waste heat recovery boiler. This system comprises selective non-catalytic reactors (SNCR) for NO_x reduction, semi-dry reactor (SDR), dry reactor (DR), and packed tower (PT) for SO_x and HCl reduction, and bag filters (BF) for dust capturing. In this system, the SNCR installed in the secondary furnace sprays an aqueous urea solution into the flue gas and removes NO_x via a reduction reaction (Muzio et al., 2002). Because the optimal reaction temperature for the NO_x reduction reaction is 900–1000 °C, the SNCR is generally placed in the furnace. Thereafter, the flue gas is discharged from the boiler and passes through the SDR and DR to remove SO_x and HCl. The SDR injects a slurry of calcium hydroxide (Ca(OH)_2) into the flue gas to neutralize and reduce SO_x and HCl, and the solid products fall to the bottom and are removed (Henzel et al., 1982). Similarly, the DR utilizes powdered Ca(OH)_2 to reduce SO_x and HCl via neutralization. The BFs remove dust and particulate matter as the flue gas passes through several filters (Löffler et al., 1988). In the PTs, spray water is used to reduce residual SO_x and HCl in the flue gas, utilizing the enlarged surface area resulting from packing (Billet, 1995). The post-treatment system removes pollutants from the flue gas resulting in emissions with pollutant levels that are below the air pollution emission standards.

Hourly operational data for the target waste incinerator system were systematically measured and collected. Measured parameters included waste input flow rate, boiler exit temperature, and feed water and boiler-generated steam flow rate, temperature, and pressure. A Tele-Monitoring System (TMS) installed in the stack collected data on the composition of CO_2 in the flue gas. For this study, it was necessary to determine the composition of the flue gas at the exit of the boiler;

## Page 3

however, in the target system, only the TMS measures flue gas concentration. Therefore, additional sensors were installed to collect data from the system facilities. A \(NO_x\) and wet and dry \(O_2\) concentration analyzers were installed at the boiler outlet. Flowmeters were installed to measure spray water flow rate in the flue gas post-treatment system, and spray water temperature was measured. Measurement and used design data for the calculation of waste composition and heating value are shown in the Supplementary material (Table S1).

3. Model description

A reverse calculation algorithm was proposed to determine municipal solid waste (MSW) composition and heating value. First, the waste composition was calculated using the measured composition of the flue gas. Then, the heating value was calculated using the measured composition of the flue gas. Finally, the waste composition was calculated using the measured composition of the flue gas.

## Page 4

gas and the mass balance of flue gas generation. For the target waste incinerator system, the LHV of the waste was then reverse calculated based on the energy balance method. Additionally, the LHV of the waste was calculated using the reverse-calculated waste composition. The LHVs derived using these two reverse calculations were then compared to obtain more accurate waste composition values and LHV. The results of these calculations were applied in a process simulation model for the target waste incinerator system to optimize its operational strategy.

3.1. Reverse calculation of waste composition

Waste is typically composed of C, H, O, N, S, Cl, ash, and moisture, while flue gas generated during combustion typically includes CO₂, O₂, H₂O, N₂, SO₂, HCl, NOₓ, and dust. As shown in Fig. 2, the waste composition was reverse-calculated based on the measured composition and flow rate of the flue gas at the furnace outlet. We accounted for the variation in flue-gas flow rate and composition caused by the injection of spray water into the flue-gas post-treatment reactors (SNCR and SDR) and the PT.

We calculated waste composition based on the mass balance of flue gas generation and waste input flow rate (m_w). CO₂ levels were calculated using the CO₂ concentration at TMS (XCO₂) and flue gas volume flow rate (n₈) obtained via the TMS. The C composition was then calculated based on the mass balance of CO₂ generation using Equation (1).

\[
\text{Composition}(\%) = \frac{X_{CO_2} \times n_g}{m_{ws} \times 22.4 / M_{CO_2}}
\]

(1)

Moisture and H composition were calculated using Eqs. (2) and (3). The quantity of H₂O (mH₂O) at the boiler exit was determined using wet and dry O₂ concentrations measured at the boiler outlet; mH₂O refers to the moisture generated via the combustion of H within the waste, as well as the moisture already present in the waste. The ratio of the amount of H₂O generated based on the H composition of the waste and the moisture composition of the waste (hereafter, rateH) was obtained. Because the weight ratio of H composition to moisture composition was approximately 1:4 (according to the design data), rateH was assumed to be 0.2. Thereafter, the H composition was calculated using the moisture composition (Mois.) and quantity of H₂O, using the mass balance of H₂O generation.

\[
\text{Moisture composition}(\%) = \frac{m_{H_2O} \times (1 - \text{rate}_H)}{m_{ws}}
\]

(2)

\[
\text{H composition}(\%) = \frac{\frac{m_{H_2O}}{m_{ws}} - 22.4 / M_{H_2O} \times \text{Mois.}}{22.4 / M_H \times 2}
\]

(3)

To determine the O composition, the quantity of O₂ was calculated using the wet O₂ concentration at the boiler exit (XO₂) and flue gas flow rate at the boiler outlet (m₈); the mass balance of O₂ generation was used for reverse calculation. The calculation formula was as illustrated in Eq. (4), and an excess air ratio (EAR) of 2 was used in the mass balance, based on the design data. Using Eq. (5), N concentration was derived via reverse calculation using a first-order correlation equation with the NOₓ composition at the primary furnace exit (XNOₓ).

\[
\text{Composition}(\%) = \frac{\left[\frac{22.4}{M_C} \times \frac{100}{21} \times C + \frac{22.4}{M_H} \times \frac{100}{21} \times H + \frac{22.4}{M_{SO_2}} \times \frac{100}{21} \times S - \frac{X_{O_2} \times m_g}{m_{ws} \times 0.21 / (EAH - 1)}\right]}{3.336}
\]

(4)

For S and Cl composition, owing to the difficulty in measuring SOₓ and HCl concentration, design values of 0.21 % and 0.77 %, respectively, were used. Ash composition was reverse-calculated by subtracting the other compositions from 100 %.

3.2. Reverse calculation of waste LHV

Waste composition and heating value are difficult to predict in waste incinerator systems, owing to differences in the types and amounts of waste incinerated. Therefore, the heating value of MSW is commonly calculated based on the energy balance of the waste incinerator. Here, LHV was calculated using Eqs. (6)–(8), which describe the energy balance between the incinerator and waste-heat recovery boiler. To solve this, the input and output energy terms were calculated based on operational data, excluding the waste LHV. Thereafter, by solving the energy balance equation, the LHV was reverse calculated, as follows:

\[
Q_1 + Q_2 + Q_3 + Q_4 + Q_5 = Q_6 + Q_7 + Q_8 + Q_9 + Q_{10} + Q_{11} + Q_{12}
\]

(6)

\[
Q_4 = \left( \frac{m_{ws} \times LHV_{ws}}{m_{ws}} \right)
\]

\[
= Q_6 + Q_7 + Q_8 + Q_9 + Q_{10} + Q_{11} + Q_{12} - Q_1 - Q_2 - Q_3 - Q_5
\]

(7)

\[
LHV_{ws} = \frac{Q_6 + Q_7 + Q_8 + Q_9 + Q_{10} + Q_{11} + Q_{12} - Q_1 - Q_2 - Q_3 - Q_5}{m_{ws}}
\]

(8)

where the energy terms include the sensible heat of the waste (Q₁), sensible heat of the auxiliary fuel (Q₂), sensible heat of combustion air (Q₃), LHV of the waste (Q₄), and LHV of the auxiliary fuel (Q₅). The output energy terms are the heat required to ignite the waste (Q₆), heat loss due to incomplete combustion (Q₇), heat loss of the bottom ash (Q₈), heat loss of the incinerator (Q₉), heat loss of the boiler (Q₁₀), steam absorption heat (Q₁₁), and sensible heat of the flue gas at the exit of the boiler (Q₁₂). Details of the energy terms (Q₁ – Q₁₂) are shown in the Supplementary material (Fig. S1).

The input and output energy terms were calculated based on operational data from the target waste incinerator system. Design data were used for the operational variables that were difficult to measure directly. To calculate the input energy terms, we used the measured flow rates and temperatures of the waste, auxiliary fuel, and combustion air. Design data were used for specific heat of the waste, auxiliary fuel, and combustion air. Design data were further used to calculate the heat required to ignite the waste for the output energy terms, waste ignition temperature, specific heat of the waste and water, and waste moisture composition. Heat loss from the incinerator and boiler owing to incomplete combustion was calculated by multiplying the total heat input by a certain ratio. To determine bottom-ash heat loss, the design data for its specific heat and temperature were used. Steam absorption heat was calculated using the mass flow rate of water and the enthalpy difference between water and steam. The mass flow rate was obtained from the measurement data and enthalpy was calculated using water and steam temperature and pressure measurement data. The sensible

## Page 5

heat of flue gas at the boiler outlet varies with the specific heat of the flue gas, which is influenced by its composition. Therefore, the flue-gas composition, in terms of \(CO_2\), \(H_2O\), \(O_2\), and \(N_2\) content, must be determined. We developed methods to determine the composition of flue gas as illustrated in Fig. 2. The calculation of \(CO_2\) composition considered variation in flue-gas composition based on the spray-water flow rates in the SDR and PT, and utilized TMS-derived measurements of the flue-gas flow rate and \(CO_2\) concentration. To calculate the \(H_2O\) composition, the wet and dry \(O_2\) concentrations at the boiler outlet were used, and \(O_2\) was determined from the wet \(O_2\) concentration. Finally, the \(N_2\) content was calculated by subtracting the values for \(CO_2\), \(H_2O\), and \(O_2\) from 100%. Using the calculated flue gas composition, the sensible and specific heats of the boiler outlet flue gas were calculated, ultimately enabling the reverse calculation of the LHV of the waste.

3.3. Integrated algorithm for reverse calculation of waste composition and LHV

Considering the correlation between the composition and LHV of waste, this study developed an integrated algorithm for their reverse calculation. Fig. 3 presents a schematic of the integrated algorithm. First, operational data required for the reverse calculation of waste composition and heating value is collected, and waste composition is reverse calculated. Waste LHV is then calculated using Eqs. (9) and (10) of Channiwala and Parikh (2002), based on the reverse-calculated composition \((LHV_1)\).

\[
\begin{align*}
LHV(\text{kcal/kg}) &= 8351.6 \times C + 28189 \times H + 2404.3 \times S - 2473.7 \times O \\
& - 361.2 \times N - 504.8 \times Ash
\end{align*}
\tag{9}
\]

\[
LHV(\text{kcal/kg}) = \frac{LHV}{600} \times (9 \times H + \text{Mois.})
\tag{10}
\]

The higher heating value (HHV) is defined as the amount of heat generated per unit mass of fuel once completely combusted and the products cooled to 25°C. LHV excludes the latent heat of steam from HHV. The equations were selected because they can be used to predict the heating values of solid, liquid, and gaseous fuels, thereby enabling the prediction of the heating values across a wide range of fuels (Channiwala et al., 2002). This approach ensures a more comprehensive and accurate assessment of waste composition and LHV.

Subsequently, the waste LHV was reversely calculated via the energy balance, to obtain \(LHV_2\). An initial heating value of the waste was assumed and the gas flow rate was calculated via the mass balance based on the reverse-calculated composition. The input and output heat within the incinerator system were determined, and the reverse calculation of the heating value was conducted via the energy balance. Iterative calculations were performed, comparing the assumed and reverse-calculated values, until the difference between the two values was less than the convergence criterion, ultimately resulting in the \(LHV_2\). Finally, \(LHV_1\) and \(LHV_2\) were compared.

According to the correlation of waste heating value, when \(LHV_1\) is greater than \(LHV_2\), C, H, and S composition must be decreased and O, N, ash, and moisture composition increased. When \(LHV_1\) is less than \(LHV_2\), C, H, and S composition must be increased and O, N, ash, and moisture composition decreased. These composition variations are adjusted by changing the previous values by 0.1% each time.

The above steps are iteratively performed until the error rate between \(LHV_1\) and \(LHV_2\) reaches 10\(^{-5}\), finally yielding the waste composition and heating value.

4. Process simulation model

Fig. 4 presents a schematic of the process simulation model for the target waste incinerator system. The process simulation model was developed by treating each component of the target system as a well-mixed zero-dimensional model; the simulation was based on the design data of the target incinerator. Using this model, we can provide a solution for the mass and energy balances of each facility of the target system.

The mass balance was calculated following Eq. (11):

\[
m_{ok} = m_{ik} + \Delta m_{H2O}
\tag{11}
\]

Fig. 3. Schematic of the integrated algorithm for reverse calculation of waste composition and lower heating value (LHV).

## Page 6

where \( k \) represents the type of gas in the flue gas (\( \text{CO}_2, \text{H}_2\text{O}, \text{O}_2, \text{and } \text{N}_2 \)); \( o \) and \( i \) represent the outlet and inlet values of the facilities, respectively; and \( \Delta m_{H2O} \) is the flow rate of the spray water, which is injected for pollutant reduction at the post-treatment system. For the primary furnace, the theoretical airflow rate required for complete combustion was calculated based on the quantity and composition of the waste. Thereafter, according to the chemical equations for flue-gas generation, the flue-gas flow rate was determined based on complete combustion. For the secondary furnace and post-treatment system, the outlet-gas flow rate from the previous facility was used as the inlet-gas flow rate for the subsequent facility. Solutions to the mass balance equation were obtained for each facility based on the flue-gas flow rate and composition.

Eqs. (12) and (13) represent energy balance equations for the flue-gas and water-steam sides, respectively, for each facility in the target system:

\[
(mC_pT)_o = (mC_pT)_i - Q_t - Q_{loss} \tag{12}
\]

\[
(mh)_{w-s,o} = (mh)_{w-s,i} + \dot{Q}_t \tag{13}
\]

where \( w-s \) refers to the water-steam side and \( \dot{Q}_{loss} \) represents the heat loss of the facility. The heat transfer rate (\( \dot{Q}_t \)) from the gas side to the water-steam side was calculated using the difference in enthalpy between the water-steam side at the inlet and outlet of the boiler. For each facility, the appropriate coefficients determined by the type and ratio of flue gas at each outlet were calculated, and the sensible heat was calculated by assuming the specific heat as a first-order function of temperature. In addition, the outlet heat from the previous facility was considered as the inlet heat for the subsequent facility. In the case of the post-treatment system, the additional heat due to the injection of chemicals and spray water was calculated.

To validate the model, design data and process simulation model were compared. The design flue gas temperatures of each component, based on the heating value and composition of the waste from the design data, were compared with the process simulation model. The validation results confirmed the reliability of the process simulation model, achieving an error rate of ±3% for the exit temperatures of all components of the target incinerator system. Additionally, to verify the inverse algorithm for the heating value and composition of waste, three cases (high, medium, and low calorific values) were selected and compared with operational data. By comparing the operational data flue gas temperatures with the results from the process simulation model, a maximum error rate of 3.58% was achieved, ensuring the reliability of both the waste inversion algorithm and the process simulation model. Details of the validation results are presented in Supplementary material Tables S2-S4.

5. Simulation results and discussion

5.1. Waste composition and LHV

Operational data for the incinerator was collected once every minute, but the waste input amount was irregularly added 2-3 times per hour. Accordingly, the waste input amount was calculated as the amount added per hour, and the operational data was organized into hourly averages. These data were used as the basis for the reverse calculations of the composition and LHV of the waste. Fig. 5 presents the operational data required for the reverse calculation for five days. As expected, the waste input quantity was highly variable, while steam production remained relatively constant. This indicates that operators are adjusting the waste input quantity to match the steam conditions. Consequently, the boiler outlet temperature remained relatively stable. The environmental equipment was operating consistently, which implies that due to the high variability in waste input, it was being operated somewhat excessively. Although the initial air input was somewhat irregular, it was consistently maintained, and the intake temperature varied between day and night because ambient air was used directly. Since the waste input quantity and properties were irregular, but the air input remained constant, the \( \text{O}_2 \) concentration at the boiler downstream showed some variability.

Measurement data for the composition of the sample waste in the incinerator system are listed in the Supplementary material (Table S5). This comprised 11 waste samples from seven waste incinerators and the

## Page 7

target incinerator. We aimed to identify suitable waste fuels for the target waste incinerator system by analyzing various types of waste samples. To achieve this, we visited seven waste incinerators selected based on our own criteria and collected waste fuel samples directly. Thereafter, we analyzed the composition of sample waste to verify the reliability of the reverse-calculated waste composition results. Fig. 6a presents the simulated waste composition results and Fig. 6b compares the measured and simulated values. These derived values of waste composition and heating value represent the characteristics of the waste input for one hour. Fig. 6b demonstrates the variability of the waste composition. Due to this variability, direct comparison of the measured values of the samples with the derived waste composition is difficult. Therefore, we compared the range and average values of the waste composition. The simulated results were lower than the measured value.

## Page 8

for C and moisture composition, but higher for ash composition. These results may be attributed to the dry conditions during winter data collection, leading to a lower moisture content and higher ash content in the waste. To confirm the overall waste information for the target incinerator, operational data collected in the other seasons should be validated additionally.

Fig. 7 presents the simulated results for the heating value of the waste, heat input rate, heat transfer rate, and energy recovery efficiency over five days. Because the heating value of the input waste for the target waste incinerator system is not measured, we calculated it using two methods: one based on the integrated algorithm using actual operational data (LHV), and the other utilizing the conventional calculation formula (LHV<sub>NCV</sub>). The calculation formula is summarized in the Supplementary material (Appendix B). The LHV derived from our algorithm was higher than the LHV<sub>NCV</sub>. LHV and LHV<sub>NCV</sub> were approximately 13.47 and 8.64 MJ/kg, respectively, over 5 days, owing to differences in the criteria and calculation methods used to derive LHV. The existing formula fixes the boiler efficiency at 80% as a standard and accounts for various impacts of heat losses using coefficients. The proposed algorithm, in contrast, calculates the LHV based on the energy balance of the target system without fixing the boiler efficiency. Therefore, it can be applied to various incinerator systems, overcoming the limitations of the existing formulas and generating more accurate results. The simulated heat flow rate and energy recovery efficiency were calculated based on the process simulation model. The heat input of the waste was calculated by multiplying the waste input flow rate by the LHV of the waste. Therefore, because LHV was greater than LHV<sub>NCV</sub>, Q<sub>in</sub> was greater than Q<sub>in,NCV</sub> based on the same waste input flow rate. Additionally, heat transfer was calculated using the difference in enthalpy between the water and steam sides at the inlet and outlet of the boiler. Based on the calculated heat input of the waste and heat transfer, we calculated the energy recovery efficiency using the equation in the Supplementary material (Appendix C). Energy recovery efficiency was

## Page 9

simulation model, which can predict the performance of total waste incinerator system. This study aims to derive heating value and composition of waste, which are difficult to predict due to significant fluctuation of waste properties, and to build a database of these values to contribute to optimal operation of waste incineration systems. This approach addresses the issue of disregarding the characteristics of different waste systems in the estimation of the heating value of waste. Deriving the heating value in connection with the composition of the waste ensures reliability in the estimation process. The methodology proposed in this study can be applied to various incinerator systems. However, as an inverse calculation algorithm, it has limitations in predicting the future and in terms of pollutant emissions (SOx, HCl). These limitations can be addressed by integrating imaging process technology that predicts waste properties and enhancing the algorithm with additional measurements for pollutants.

**CRediT authorship contribution statement**

**Minseob Lim:** Writing – review & editing, Writing – original draft, Visualization, Validation, Software. **Youngjae Lee:** Project administration, Conceptualization. **Yongwoon Lee:** Resources, Investigation, Formal analysis. **Won Yang:** Supervision, Methodology. **Seongil Kim:** Writing – review & editing, Software, Methodology.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Acknowledgements**

This work was supported by the Korea Institute of Energy Technology Evaluation and Planning (KETEP) and the Ministry of Trade, Industry, and Energy (MOTIE) of the Republic of Korea (Grant no. 20193410100050).

**Appendix A. Supplementary material**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2024.10.014.

**Data availability**

Data will be made available on request.

**References**

Korea Energy Agency, 2015. A study on the energy source calorie conversion and carbon emission factor. Benácková, J., Fryba, L., Pavlas, M., Hejl, M., 2012. Determination of lower heating value of municipal solid waste by mathematical analysis of a plant production data from a real waste-to-energy plant. Chem. Eng. Trans. 29, 721–726. https://doi.org/10.3303/CET1229121. Billet, R., 1995. Packed towers: In processing and environmental technology. VCH Verlagsgesellschaft mbH, Weinheim. https://doi.org/10.1002/3527605983. Boumanchar, I., Chhiti, Y., M'hamdi Alaoui, F.E., Sahibed-Dine, A., Bentiss, F., Jama, C., Bensitel, M., 2019. Municipal solid waste higher heating value prediction from ultimate analysis using multiple regression and genetic programming techniques. Waste Manag. Res. 37, 578–589. https://doi.org/10.1177/0734242X18816797. Channiwala, S.A., Parikh, P.P., 2002. A unified correlation for estimating HHV of solid, liquid and gaseous fuels. Fuel. 81, 1051–1063. https://doi.org/10.1016/S0016-2361(01)00131-4. Cho, B.Y., Yeon, L.J., Lee, B.C., 2009. A comparative analysis on physico-chemical characteristics of MSW (Municipal Solid Waste) from dwelling site and landfill site. J. Korean Geo-Environ. Soc. 10, 47–52. Dashti, A., Noushabadi, A.S., Raji, M., Razmi, A., Ceylan, S., Mohammadi, A.H., 2019. Estimation of biomass higher heating value (HHV) based on the proximate analysis: Smart modeling and correlation. Fuel. 257, 115931. https://doi.org/10.1016/j.fuel.2019.115931.

## Page 10

Environmental Protection Agency, 2008. BAT Guidance note on best available techniques for the disposal or recycling of animal carcasses and animal waste, 1st Edition. Environmental Protection Agency, Ireland.Henzel, D.S., Laseke, B.A., Smith, E.O., 1982. Handbook for flue gas desulfurization scrubbing with limestone. Noyes Data Co.Kang, J.G., Son, J.I., Kwon, Y.H., Yoo, H.N., Ko, Y.J., Kwon, J.H., Jang, M.J., Cho, S.Y., Jeon, T.W., Shin, S.K., 2016. A study on standard of incineration heat energy recover for introducing advanced system. Natl. Inst. Environ. Res.Kim, H.M., Son, Y.M., Lee, D.J., 2001. An experimental study on the development of bomb calorimeter. Korean Soc. Mech. Eng. 1, 60–65.Ko, Y.J., Kang, J.G., Yoo, H.N., Kwon, Y.H., Son, J.H., Jeon, T.W., Shin, S.K., 2017. A study on the evaluation of incineration heat energy recovery rate in waste incineration facilities -Focused on MSW pyrolysis-melting facilities. J. Korea Soc. Waste Manag. 34, 826–834. https://doi.org/10.9786/kswm.2017.34.8.826.Ko, Y.J., Kang, J.G., Kwon, Y.H., Yoo, H.N., Jeon, T.W., 2018. A study on the method to calculate lower heating value in MSW pyrolysis-melting incineration facilities. J. Korea Soc. Waste Manag. 35, 95–102. https://doi.org/10.9786/kswm.2018.35.2.95.Kwon, Y.H., Son, J.I., Kim, K.H., Shin, S.K., 2017. A method to calculate lower heating value of municipal solid waste incinerator. J. Korea Soc. Waste Manag. 34, 259–266. https://doi.org/10.9786/kswm.2017.34.3.259.Löffler, F., Dietrich, H., Flatt, W., 1988. In: Dust collection with bag filters and envelope filters. Springer. https://doi.org/10.1007/978-3-663-07900-2.Ministry of Government Legislation, 2016. Notification on calculation method and procedure of energy recovery rate. Ministry of Environment, Notification No. 2015-251.Muzio, L.J., Quartucy, G.C., Cichanowiczy, J.E., 2002. Overview and status of post-combustion NOx control: SNCR, SCR and hybrid technologies. Int. J. Environ. Pollut. 17, 4-30. https://doi.org/10.1504/IJEP.2002.000655.National Institute of Environmental Research, 2015. EU of waste policy and incineration energy recovery rate method.Park, S.W., 2014. Energy recovery of municipal solid waste: High-efficiency incineration technology. J. Korea Soc. Waste Manag. 31, 125–133. https://doi.org/10.9786/kswm.2014.31.2.125.Park, S.W., 2017a. Enforcement of the fundamental law of resource circulation and waste management: the EU's resource efficiency policy trend. J. Korea Soc. Waste Manag. 34, 215–223. https://doi.org/10.9786/kswm.2017.34.3.215.Park, S.W., 2017b. Disposal of municipal solid waste and energy recovery from incinerated waste: Focus on OECD countries. J. Korea Soc. Waste Manag. 34, 1–12. https://doi.org/10.9786/kswm.2017.34.1.1.Park, S.W., 2017c. Status of disposal and incineration facilities for municipal waste: Focusing on metropolitan cities and Provinces in Korea. J. Korea Soc. Waste Manag. 34, 107–116. https://doi.org/10.9786/kswm.2017.34.2.107.Reimann, D.O., 2006. Results of specific data for energy, efficiency rates and coefficients, plant efficiency factors and NCV of 97 European W-t-E plants and determination of the main energy results. Scientific and Technical Advisor to CEWEP.Reimann, D.O., 2012. Results of specific data for energy, R1 plant efficiency factor and NCV of 314 European Waste-to-Energy (WtE) plants. Scientific and Technical Advisor to CEWEP.The World Bank, 2021. More growth, less garbage. https://www.worldbank.org/en/topic/urbandevelopment/publication/more-growth-less-garbage (accessed 04 2024).Xing, J., Luo, K., Wang, H., Gao, Z., Fan, J., 2019. A comprehensive study on estimating higher heating value of biomass from proximate and ultimate analysis with machine learning approaches. Energy. 188, 116077. https://doi.org/10.1016/j.energy.2019.116077.

