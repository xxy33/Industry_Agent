## Page 1

Accurate capacity factor calculation of waste-to-energy power plants based on availability analysis and design/off-design performance

Author:
Naderi, Shayan; Banifateme, M; Pourali, O; Behbahaninia, A; MacGill, I; Pignatta, G

Publication details:
Journal of Cleaner Production
v. 275
0959-6526 (ISSN); 1879-1786 (ISSN)

Publication Date:
2020-12-01

Publisher DOI:
https://doi.org/10.1016/j.jclepro.2020.123167

License:
https://creativecommons.org/licenses/by-nc-nd/4.0/
Link to license to see what you are allowed to do with this resource.

Downloaded from http://hdl.handle.net/1959.4/unsworks_76200 in https://unsworks.unsw.edu.au on 2024-12-05

## Page 2

Accurate capacity factor calculation of waste-to-energy power plants based on availability analysis and design/off-design performance

Shayan Naderi \(^a\), Mohsen Banifateme \(^a\), Omid Pourali \(^a\), Ali Behbahaninia \(^a\), \(^a\), Iain MacGill \(^b\), Gloria Pignatta \(^c\)

\(^a\) Department of Energy System Engineering, Faculty of Mechanical Engineering, K. N. Toosi University of Technology, Tehran, Iran \(^b\) Centre for Energy and Environmental Markets and School of Electrical Engineering and Telecommunications, The University of New South Wales, Sydney, Australia \(^c\) Faculty of Built Environment, The University of New South Wales, Sydney, Australia

ABSTRACT

Article history:
Received 22 January 2020
Received in revised form
20 June 2020
Accepted 30 June 2020
Available online 22 July 2020

Handling Editor: Bin Chen

Keywords:
Markov analysis
Stodola's cone law
Capacity factor
Failure rate
Municipal solid waste management
Availability

The aim of this study is to obtain more realistic estimations of the achievable capacity factor and availability of waste-to-energy power plants to better understand their economics, and hence facilitate appropriate deployment. Towards this aim, we introduce Markov analysis and off-design considerations into the calculation of plant performance. Parameters such as increasing failure rates as a result of aging, infant mortality failures, and overhauls are all taken into account with our approach. Meanwhile, the effect of failures on such plant's operating mode is evaluated, and Stodola's cone law is applied to calculate the actual power generation in off-design mode. A system divided into three main sub-components, two steam generation blocks and a power generation block, each of which has its own failure and repair rates, is proposed for this study. The state-space diagram of the proposed system is constructed and simplified, and the transient differential equations governing the state-space diagram are solved numerically. Having obtained the availability of the system and off-design performance, the capacity factor is calculated and compared with actual field data. Also, a new availability-based formulation is presented to obtain the net present value of the cash flow. Results show that by using a time-varying failure rate, the availability of the power plant declines about 23% over 20 years, a significant difference to estimated availability if a constant failure rate was assumed. Our findings highlight that the present price of electricity, $0.057 per kWh, for generation from the plant is insufficient to encourage investment in this technology in Iran at present, and greater deployment will require some form of policy intervention.

© 2020 Published by Elsevier Ltd.

1. Introduction

Present growth in solid waste production, and the serious difficulties in managing this waste is threatening sustainable development around the world, yet especially in developing countries. It was estimated that around 2 billion tonnes of municipal solid waste (MSW) are currently generated globally each year, and it is projected that this amount could increase of about 65% to 3.4 billion tonnes by 2050 under a business-as-usual scenario (Kaza and Van Woerden, 2018). This challenge does also hold an opportunity - MSW is abundantly available, especially in consumer-oriented societies, and could in some circumstances be a valuable commodity. In particular, it has considerable energy content as well as a high fraction of biogenic carbon (50–60%), which indicates its high potential as a source of renewable energy (Rada, 2017).

The chemical energy of MSW can be converted into diverse energy forms such as heat and electricity. This process is usually performed using one of two main approaches of thermal and biochemical treatments (Reddy, 2016). In general, thermal and biological treatment methods of MSW have been rapidly developed to convert large volumes of residual MSW into valuable products. Waste-to-Energy (WtE) power plants are a promising thermal conversion technology applied to burn MSW based materials streams, reducing greenhouse gas emissions as well as the land

## Page 3

Nomenclature

|    |    |    |
|---|---|---|
| \(A_{FL}\)    | Availability of full load operation, Dimensionless    | \(PPA\)    | Power Purchase Agreement, $ per kWh    |
| \(A_{PL}\)    | Availability of partial load operation, Dimensionless    | \(Q_b\)    | Energy input from boiler, MW    |
| \(A_{(t)}\)    | Availability of system until time \(t\), Dimensionless    | \(t\)    | Time, year    |
| \(C_f\)    | Capacity factor, Dimensionless    |    |    |
| \(C_{inv}\)    | Investment cost, $ per MW    | \(ACRONYM\)    |    |
| \(C_{O&M}\)    | Operation and maintenance cost, $ per MW    | HRSG    | Heat Recovery Steam Generator    |
| \(d\)    | Discount rate, Dimensionless    | MSW    | Municipal Solid Waste    |
| \(E_{nom}\)    | Nominal plant energy production capacity, MW    | NPV    | Net Present Value    |
| \(ER_{CO_2eq}\) | Emissions of equivalent carbon dioxide, mg/nm\(^3\)    | WtE    | Waste-to-Energy    |
| \(F_{nom}\)    | Nominal capacity of waste incineration, Tonne of waste    |    |    |
| \(GF\)    | Gate Fee, $ per tonne of waste    | \(\eta\)    | Efficiency    |
| \(i\)    | Interest rate, Dimensionless    | \(\Gamma\)    | Ellipse semiaxe highlighted    |
| \(P_{turb}\)    | Generation output of turbine, MW    | \(\lambda\)    | Failure rate    |
| \(P_{(t)}\)    | Probability of working at each state at time \(t\), Dimensionless | \(\mu\)    | Repair rate    |
|    |    | \(\beta\)    | Shape parameter of weibull distribution    |
|    |    | \(\alpha\)    | Scale parameter of weibull distribution    |

requirement for MSW disposal. At the same time, its generated electricity is utilized to address the increasing worldwide demand for electrical energy.

According to the latest United Nations Industrial Development Organization report (Khayambashi, 2016), total waste production in Iran is estimated to be slightly over 20 million tonnes per year. In Tehran, the capital of Iran, the production amount of solid waste has been reported to be roughly 8000 tonnes per day, with more than 97% of this made up of MSW. However, less than 1% of this MSW is currently utilized in WtE power plants across the country.

To date, there have been some investigations regarding WtE power plants' economics (Haraguchi et al., 2019), technology selection (Portugal-Pereira and Lee, 2016), LCA (Ramos et al., 2019), environmental and thermodynamic performance analyses. Haraguchi et al. (2019) presented a decision support tool to study WtE systems and calculated the economic indicators considering uncertainties related to future composition and generation of solid waste. Fetanat et al. (2019) developed an integrated decision making framework to select the best technology in Iran, taking into account energy justice criteria. Tan et al. (2015) evaluated the energy, economic, and environmental impacts of WtE for MSW management in Malaysia. Behbahannia et al. (2019) audited a WtE power plant by dividing the system into three sub-systems and they calculated energy efficiency for the WtE power plant.

Schneider et al. (2010) studied a range of parameters from purely technical to entirely economic ones to present a techno-economic analysis of WtE power plants in the Republic of Croatia. Cucchiella et al. (2017) evaluated two important performance indicators, namely net present value and the emissions of greenhouse gases, to investigate the sustainability of two types of WtE plants, cogenerative and electrical configurations. A comprehensive thermodynamic study on a proposed mass-burn WtE power plant was conducted by Azami et al. (2018), where the sources of energy loss within the entire sections of the studied mass-fired boiler were identified.

Recently, an increasing trend in the hybridization of WtE power plants with other technologies such as gas turbines (Bianchi et al., 2015, 2014a, b) and solar power plants (Habibollahzade et al., 2018a, b) can be seen. Rehman et al. (2020) evaluated the composition of MSW in Peshawar city and investigated the potential of using MSW as a source of energy in the cement industry. Palomar et al. (2019) proposed a waste management plan at the University of the Philippines Los Baños. They suggested collection points to improve the efficiency of waste collection in the university and conducted an end-of-pipe waste analysis to categorize wastes.

Given the varied waste feedstock, handling, and combustion processes in WtE plants, a range of chemical and mechanical damages and failures can be expected over time. In some regards, these plants face even more engineering challenges than fossil fuel plants. It has been reported that chemical-related damages and failures, especially corrosion, can cause many problems such as reductions in availability and efficiency, increased operational risk, and decreased maintenance intervals (Bianchi et al., 2014a; Pourali et al., 2017). As a result, availability calculations and risk analysis received growing attention in recent years as practical methods for assessing the reliability of different energy systems, comprising a large number of sub-components. El-Nashar (2008) utilized a state-space diagram to calculate discrete probabilities of different states in a cogeneration system for power and water desalination. He divided the system into two main components, with failure rates calculated using sub-components in a series arrangement. Hosseini et al. (2011) considered the effect of equipment reliability on the thermo-economic analysis of a hybrid power cycle and a multi-stage desalination plant, using state-space and the continuous Markov method. They found that the production costs of water and power were higher when reliability challenges were taken into account. Arani et al. (Mohammadalizadeharani et al., 2017) proposed an approach for considering the effect of infant mortality defects and degradation based failures in a combined gas turbine power cycle and a desalination plant. The obtained results demonstrated that the variable failure rate associated with early and later failure modes leads to a higher payback period. Sabouhi et al. (2016) presented a method for reliability evaluation of a system comprising of parallel and series components to identify critical components. In another study performed on a biomass trigeneration system (Wang et al., 2018), it was shown that due to the failure of components and subsystems, the working time of the plant reduced. Consequently, the exergy cost of the products increased significantly when including these reliability considerations.

To the best of authors' knowledge, the availability and reliability of WtE plants have not been thoroughly studied to date, and the effect of aging and degradation has not also been considered, a particular omission given the harsh working conditions they must endure. Furthermore, no comprehensive research has been conducted to find an accurate method for calculation of the capacity factor of WtE power plants based on such availability analysis.

## Page 4

Realistic capacity factor estimates for power plants are a key input into operational decision making for existing units including their participation in wider power system operation, and for the economic assessments undertaken by investors considering building such plants. Investors are, of course, interested in more realistic and precise estimates of operational performance, costs, and hence profits. Moreover, the total capacity of an electricity network depends on the capacity factor of each production unit. Hoy generation of each power plant must be known to make technical and economic decisions about the operation and expansion of the current local and national facilities.

The main objective of the study presented in this paper is to calculate the availability of WtE power plants to obtain more accurate estimates of their achievable capacity factor. Moreover, the effects of time-varying failure rates of components are investigated based on the bathtub curve, which takes into account the infant mortality and aging effects as plants are commissioned and then run up to the end of their scheduled life, and sometimes beyond. The effects of failures on off-design operating modes are also modeled, and power generation is accordingly modified. The calculated availability and off-design performance then are used to obtain the capacity factor of a case study power plant in Iran. Finally, a novel availability-based formulation is presented to calculate Net Present Value (NPV) for WtE plant investments.

The rest of this paper is structured as follows. Section 2 begins with a general overview, then describes the case study WtE plant used in our study, the design and off-design calculation method, availability analysis, failure rate assumptions, bathtub curve, capacity factor estimation and economic analysis techniques. Section 3 presents the findings of the study and discusses key insights. The study conclusions are, finally, presented in Section 4.

2. Material and methods

Our study is conducted based on the procedure shown in Fig. 1. Process operational data from the Aradkooh WtE gasification power plant is collected and then used for power cycle simulation in the design and off-design operation modes using Engineering Equation Solver (EES) (F-Chart Software, 1996). To understand more details about the operation of power cycle and the performance of each component, THERMOFLEX software can be used. However, the focus of our study is not on the thermodynamic analysis of the Aradkooh WtE power plant. Additionally, since the required output from availability analysis of the power plant is the probability of different possible working states, Markov analysis can simply give us these results. If more details are needed, for example, identification of critical components, BlockSim (ReliaSoft, 2019) could be used.

The results from this power cycle modeling and Markov analysis are then utilized in an economic model implemented in MATLAB, to evaluate different scenarios based on NPV and payback period. Fig. 2 shows the flowchart of the presented methodology.

2.1. System description

The WtE power plant investigated in this study is the Aradkooh WtE power plant, which is located in the south of Tehran. This WtE gasification power plant is composed of two identical parallel steam generation blocks and one power generation block. The disposal capacity of each steam generation block is 100 tonnes of waste per day. As illustrated in Fig. 3, the collected MSW is transferred from a waste pit into downdraft gasifiers using a pair of rollers. In the gasifiers, the delivered MSW is converted into synthetic gas at the temperature range of 800–900°C. The generated syngas is then routed into the combustion chamber to be burned at the temperature of 1200°C with the delivered fresh air taken from the atmosphere. The delivered excess air amount is around 20% (Azami et al., 2018).

The produced hot flue gas is directed from the combustion chamber into a heat recovery steam generator (HRSG) section, where heat is transferred from the hot flue gas to the steam generator water feed to generate steam at the desired operating conditions of 420.9 °C and 20.56 bar.

As it is shown in Fig. 4, the plant's power generation block is a single-stage regenerative Rankine cycle (3.3 MW). The deaeration process is carried out in the deaerator, and then the deaerated condensate is directed to the feedwater storage tank. The stored deaerated condensate is pressurized using a boiler feedwater pump, and fed to HRSG, where it is heated by energy absorption from the hot flue gas to be transformed into the vapor state. In the next stage, superheated steam exits from HRSG and is fed into the steam turbine. Then, the exhaust dry saturated steam is directed from the turbine into an air cooled condenser.

2.2. WtE power plant design and off-design calculation

The WtE power plant's operation can be classified into two main working conditions. Firstly, there is the design condition in which

## Page 5

both steam generation blocks are working simultaneously, and the steam turbine is delivering the maximum mechanical power. In this case, the steam turbine inlet pressure is equal to the design pressure.

All of the components associated with the power cycle are analyzed by steady-state energy and mass conservation equations (Sonntag et al., 2003). Equations are solved using the design parameters, operating parameters, and variables listed in Table 1. The points are shown in Fig. 4.

The second studied operation mode is off-design operation, in which one of the steam production blocks shown in Fig. 5 is shut down. However, the second steam production block, as well as the power generation block, remain in operation. In this case, the operating pressure of the inlet steam into the turbine is reduced accordingly. As can be seen in Fig. 6, the steam turbine inlet pressure is decreased from the design pressure of \(P_0^*\) to that of off-design condition, \(P_0\).

Fig. 7 depicts the characteristic of a steam turbine operating under the off-design condition. It can be modeled using Equation (1), known as Stodola's cone law (Stodola, 1978). It defines the relationship between the inlet and outlet pressure at the turbine and the mass flow through the turbine according to Equation (1).

## Page 6

Table 1  
Operation conditions for thermodynamic simulation of the studied WtE power plant.  

| Point in the diagram | Parameters | Values |
|---|---|---|
| O    | Temperature and pressure | 425 °C, 21 bar |
| K    | Temperature and pressure | 82 °C, 0.5 bar |
| H    | Temperature and pressure | 152 °C, 2 bar |
| M    | Pressure | 25 bar |
| L, Q    | Quality | 0 |
| Inlet air to condenser | Temperature | 30 °C |
| condenser outlet air | Temperature | 70 °C |

Fig. 3. Schematic of the studied WtE power plant.  

Fig. 4. Power cycle of the studied WtE power plant.  

\[\begin{align*}
&\text{$\dot{m}_{st} \sqrt{p_0 v_0} = \Gamma$} \\
&\left( \frac{\dot{m}_{st} \sqrt{p_0 v_0}}{p_0} \right)^2 + \left( \frac{\frac{p_2}{p_0} - \left( \frac{p_2}{p_0} \right) \frac{2}{cr}}{1 - \left( \frac{p_2}{p_0} \right) \frac{2}{cr}} \right)^2 = 1 \\
&\text{$\frac{p_2}{p_0} \leq \left( \frac{p_2}{p_0} \right) \frac{2}{cr}$} \\
&\text{$\frac{p_2}{p_0} > \left( \frac{p_2}{p_0} \right) \frac{2}{cr}$}
\end{align*}\]

(1)  

Where \(\Gamma\) is the ellipse semiaxe highlighted in Fig. 7. It is worth mentioning that the latter has to be evaluated with reference to the design conditions. In the same figure, \(\left( \frac{p_2}{p_0} \right) \frac{2}{cr}\) is the critical pressure ratio of the steam turbine (the outlet pressure to the inlet pressure).

## Page 7

of the steam turbine) provided by the manufacturer. Performance analysis of the steam turbine using Stodola's cone law determines whether the steam turbine is choked or unchoked under both design and off-design operating conditions. If it is not choked, Stodola's cone law defines the nonlinear relationship between mass flow rate and pressure drop at the turbine. More information about off-design simulation is out of the scope of this work and can be found in (Dongiovanni and Misul, 2014; Stodola, 1978).

2.3. Availability analysis

In a repairable system, availability is a function of time \(A(t)\), which is generally defined as the probability that the system works properly at time \(t\). In general, a mean value of availability is determined and used for a period of time in Equation (2):

\[
\bar{A}(n) = \frac{1}{T_n - T_{n-1}} \int_{T_n}^{T_{n-1}} A(t) \, dt
\]

To assess the availability of a system, several methods, including the upcrossing rate approach (Hu and Du, 2013), Monte Carlo, and Markov (Mohammadalizadeharani et al., 2017) analyses have been developed. In the present research, Markov analysis is conducted to analyze the availability of the studied WtE power plant.

2.3.1. Markov analysis

Markov analysis is performed as four following main steps:

- Specifying boundaries and states of the studied system

Before starting the availability calculation, all possible states for

Fig. 5. Schematic of the WtE power cycle and showing operating point.

Fig. 6. Expansion process within the steam turbine (Dongiovanni and Misul, 2014).

## Page 8

the studied system must be specified. In this study, the investigated WtE power plant is considered as a three-component system according to Fig. 8. Two identical active parallel components (steam generation blocks), and a Rankine cycle in series are considered. In general, the maximum number of possible states for a system comprised of n components is \(2^n\). All possible states in a three-component system are shown in Table 2. The letters F and O denote the failed and operating components, respectively.

After determining all possible combinations of states, the state-space diagram is constructed according to Fig. 9. The states are related together using the failure and repair rates of subsystems, which are the frequency of failures and repairs, respectively. However, the shown state diagram in Fig. 9 is too complicated for straightforward analysis. Therefore, in order to reduce the complexity, an assumption is to consider that states 2 and 3, as well as 5 and 6 are identical. Accordingly, the new combination of states is presented in Table 3, and its corresponding state-space diagram is shown in Fig. 10. Further analyses are conducted using this simplified model.

Based on the state-space diagram, a system of differential equations is obtained according to Equation (3) (Lewis, 1995):

\[\frac{d}{dt} P(t) = D P(t) \quad (3)\]

In which \(P(t)\) is the vector of probability, and \(D\) is the Markov transition matrix. In this research, Equation (3) for the shown simplified state-space diagram in Fig. 10 is described as Equation

Table 2
Real combination of states in the studied three-component system.
- Construction of the state-space diagram

| Component 1 | 0 | F | O | O | F | F | F |
|--------------|----|----|----|----|----|----|----|
| Component 2 | 0 | O | F | O | F | F | F |
| Component 3 | 0 | O | O | F | F | O | F |

(4):

\[\frac{d}{dt} 
\begin{bmatrix}
P_1(t) \\
P_2(t) \\
P_3(t) \\
P_4(t) \\
P_5(t)
\end{bmatrix}
=
\begin{bmatrix}
-(2\lambda_b + \lambda_s) & \mu_b & \mu_s & 0 & 0 \\
2\lambda_b & -(\mu_b + \lambda_b + \lambda_s) & 0 & \mu_s & \mu_b \\
\lambda_s & 0 & -\mu_s & \mu_b & 0 \\
0 & \lambda_s & 0 & -(\mu_s + \mu_b) & 0 \\
0 & \mu_b & 0 & 0 & -\mu_b
\end{bmatrix}
\begin{bmatrix}
P_1(t) \\
P_2(t) \\
P_3(t) \\
P_4(t) \\
P_5(t)
\end{bmatrix}
\times
\begin{bmatrix}
P_1(t) \\
P_2(t) \\
P_3(t) \\
P_4(t) \\
P_5(t)
\end{bmatrix}\]

(4)

In Equation (4), \(\lambda\) and \(\mu\) are the failure and repair rates of each component, respectively. Also, index \(b\) refers to components number 1 and 2 (steam generation blocks), and index \(s\) denotes component number 3 (power generation block). By solving the derived governing equations numerically, using the initial

Fig. 8. Simplified schematic of the studied WtE power plant.

## Page 9

conditions written in Equation (5), the probability of each state at any time is obtained.

\[
P_1(0) = 1, \quad P_2(0) = P_3(0) = \cdots = P_8(0) = 0 \tag{5}
\]

It should be mentioned that the failure and repair rates of each component are the function of their sub-components, and each component is made of a series of sub-components. Therefore, the total failure and repair rates of components are obtained using Equations (6) and (7), respectively (El-Nashar, 2008):

\[
\lambda = \sum_{i=1}^{n} \lambda_i \tag{6}
\]

\[
\mu = \frac{\sum_{i=1}^{n} \lambda_i}{\sum_{i=1}^{n} \mu_i} \tag{7}
\]

Where \( n \) is the number of subcomponents.

- Availability calculation of the studied system

Among the six mentioned states of the investigated system in Table 3, two of them (states 1 and 2) are working situations, while in the other four states (states 3, 4, 5, and 6) no power is generated. State 1 corresponds to a full load condition when the system is operating without any failure. State 2 is generally known as partial load or off-design operation, in which one of the steam generation blocks is either failed or in maintenance. The availability of the system is obtained based on the resolved probability of states and the operational days using Equations (8) and (9), which correspond to the availability of the system in full load, and off-design/partial load conditions, respectively. According to the collected operation and maintenance data, the investigated plant undergoes 20 days maintenance once a year and works for 345 days.

\[
A_{\text{FL}} = \frac{\int_{0}^{345} P_1(t) dt}{365} \tag{8}
\]

\[
A_{\text{PL}} = \frac{\int_{0}^{345} P_2(t) dt}{365} \tag{9}
\]

2.4. Failure rate assumptions

The availability analysis is conducted based on the following assumptions:

- Failure and repair rates of the three main investigated components are calculated using those of their subcomponents based on Equations (6) and (7).
- Two scenarios are investigated to evaluate the availability in the studied system. In the first scenario, a constant failure rate is considered for steam generation blocks while in the second scenario, failure rates follow the bathtub curve.

## Page 10

2.5. The bathtub curve

The failure rate of components is generally variable over the course of a system's lifetime. At initial operating hours, failure rates are high as a result of inherent defects caused by inevitable problems in design, manufacturing, and assembly. Failure rates decline over time, and then remain constant during the second phase of the operation. In this period, failures are least likely, yet still do randomly occur. In the last stage, the system experiences an increasing failure rate resulted from irreversible aging and plant degradation. In this time, the replacement of components is usually recommended to mitigate failures inside the system. Fig. 11 shows a typical time-dependent curve (bathtub curve) of failures inside a system.

To consider the behavior mentioned above in Markov analysis, the failure rates of the studied WtE power plant are modeled based on the bathtub curve. A Weibull distribution (de Souza, 2012) is considered for two steam generation blocks with shape and scale factors illustrated in Table 4. The constant failure and repair rates for both steam and power generation blocks are also shown in this table. Besides, the details of failure and repair rates for each component and its sub-components are mentioned in Table 5.

It should be noted that the mentioned data in both Tables 4 and 5 are mostly obtained based on the operation practice of the studied WtE power plant. According to the obtained Weibull parameters, the variable failure rates were calculated using Equation (10) (de Souza, 2012):

\[
\lambda = \frac{\beta}{\alpha} \left( \frac{t}{\alpha} \right)^{\beta - 1} \tag{10}
\]

Consequently, the bathtub curve is constructed by combining two Weibull distribution parameters according to Equation (11):

\[
\lambda = 0.5 \frac{\beta}{\alpha} \left[ \left( \frac{t}{\alpha} \right)^{1 - \beta} + \left( \frac{345 - t}{\alpha} \right)^{\beta - 1} \right] \tag{11}
\]

This equation is used for the first year, and for the rest of the years, it is modified since no infant mortality failures occur. The modified equation is as follows 12:

Fig. 10. Simplified state-space diagram for the studied WtE power plant.
- Derivation of governing equations

Fig. 11. A typical bathtub failure curve for a process (de Souza, 2012).

## Page 11

Table 4
Failure and repair rates of the components in the WtE power plant.

| Component | Components 1 and 2 | Component 3 |
|-----------|----------------------|--------------|
| Sub-component | Gasifier Boiler Combustion chamber | Flue gas cleaning system | Steam turbine | Air cooled condenser | Pump |
| \(\lambda_i\) | 0.006 0.003 0.004 | 0.002 | 0.008 | 0.002 | 0.00024 |
| \(\mu_i\) | 0.05 0.08 0.08 | 0.12 | 0.19 | 0.26 | 0.8 |
| \(\Lambda\) | 0.015 | | 0.01024 | | |
| M | 0.067 | | 0.2 | | |

\[\lambda = \frac{\beta}{\alpha} \left[ \left( \frac{345 - t}{\alpha} \right)^{\beta - 1} \right] \quad (12)\]

In these equations, t is the number of days which is 1 at the first day of the year. From the third year of operation to the end of plant lifetime, Equation (12) is applied. However, the annual failure rate growth is assumed to be 3% per year, starting from the third year. Fig. 12 demonstrates the time-dependent behavior of the failure rate in this study for the steam generation blocks.

2.6. Capacity factor

In the economic analysis of most renewable power generation systems, the capacity factor (C_f) plays a significant role in determining the economic indices such as NPV and payback period.

According to Equation (13), the capacity factor of a WtE power plant is the ratio of the actual electrical output achieved over a period of time (such as one year of operation) to its nameplate output (i.e. nominal capacity) in the same period of time. The actual electrical output is the amount of electricity delivered to the electricity network. The nameplate output is equivalent to the quantity of energy the system would generate if it operates at its nameplate capacity for 8760 h per year.

\[C_f = \frac{\text{Net Annual Generated Electrical Energy (kWh/yr)}}{\text{System Nominal Capacity (kWh/yr)}} \quad (13)\]

In the current study, a new approach is presented to estimate the "Net Annual Energy" of WtE power plants with improved accuracy. This method is developed by combining the design and off-design output power of the studied system with its Markov availability analysis, as previously illustrated in Fig. 1.

2.7. Economic calculations

One of the most important factors in the economics of WtE power plants is the revenue from the waste disposal fee, the so-called gate fee. However, Iran's municipalities and waste management organizations are not obliged to pay this fee, mainly due to the lack of related regulations and comprehensive MSW disposal rules. Hence, the effects of gate fee payment on the economic aspects of the WtE power plant industry evaluated in this study is intended to show how it could benefit the investors in WtE plants. We assume gate fees in the range of 0–50 USD per tonne of MSW, which is based on an average of the gate fee price in Asian countries (Visvanathan and Trankler, 2004).

A Power Purchase Agreement (PPA) is a long-term contract which is generally signed between an electricity generator and a power consumer, or government. The baseline price of 0.057 USD per kWh is considered for electricity PPA which is in compliance.

Fig. 12. The variable failure rate of gasifier lines based on bathtub curve.

## Page 12

with government legislation.

The total cost of a WtE gasification power plant consists of investment, operation, and maintenance costs (Rezaei et al., 2018). The investment cost (capital cost) includes purchased equipment, land, design, installations, engineering, and construction. In order to calculate the investment cost in this research, the international cost of current technology is applied. The total investment cost in the studied WtE power plant is 22 million USD. The cost of operation and maintenance varies substantially with respect to the waste flow, and its value in the studied WtE power plant with the waste flow of 200 tonnes of MSW per day is approximately 20,000 USD per year.

For economic analysis, in this research, a novel NPV formulation is presented considering the availability of the power plant according to Equation (14).

\[
\text{NPV} = -C_{\text{inv}} - \sum_{j=1}^{\text{year}} \frac{C_{\text{O&M}}(1 + i)^{j-1}}{(1 + d)^j} + \sum_{j=1}^{\text{year}} \frac{C_{\text{f,j}}E_{\text{nom}}PPA(1 + i)^{j-1}}{(1 + d)^j} + \sum_{j=1}^{\text{year}} \frac{(A_{\text{FL,j}} \times F_{\text{nom}} + A_{\text{PL,j}} \times F_{\text{nom}}/2) \times GF(1 + i)^{j-1}}{(1 + d)^j}
\]

(14)

Where i and d are the interest and discount rates, respectively. Also, \(C_{\text{O&M}}\) is the operation and maintenance cost in the first year. \(C_{\text{f,j}}\), GF, \(F_{\text{nom}}\), \(E_{\text{nom}}\) are the capacity factor of the \(j^{th}\) year, the gate fee, the nominal capacity of waste incineration and the nominal capacity of energy production, respectively. \(A_{\text{FL,j}}\) and \(A_{\text{PL,j}}\) are the availability of the system in the \(j^{th}\) year in full load and partial load conditions, respectively.

3. Results and discussion

Simulation of the power cycle is conducted under design and off-design conditions based on the collected data of the studied WtE power plant. The critical pressure ratio \(\left(\frac{P_c}{P_0}\right)_{\text{cr}}\) of the steam turbine means that if the pressure ratio of the turbine is lower than this value, the turbine is working in the choked region. So the first relation in Equation (1) is used to determine the mass flow rate and the power generation subsequently. The diagram in this region is linear. On the other hand, pressure ratios higher than the critical pressure ratio means that the performance of the turbine must be modeled in unchoked region using the nonlinear relationship of the ellipse.

Table 6 presents some of the results of the power cycle thermodynamic analysis. These results indicate that when one of the steam generation blocks is shutdown under the off-design condition, the turbine inlet pressure decreases to 10 bar, which is slightly lower than half of that under design condition. This pressure drop is directly due to the nonlinear behavior of the performance curve in the unchoked region. Additionally, while the steam turbine isentropic efficiency remains almost constant under both design and off-design operating conditions, the thermal efficiency of the cycle reduces from 30.0% to 27.0%.

It is not a valid assumption to assume a linear relationship between the mass flow rate of the steam, power generation, and pressure drop at the turbine. This assumption would mean that the power generation at the off-design operating condition is half of the nominal capacity. However, the simulation results reported in Table 6 shows that the steam turbine gross generated power, is 3.3, and 1.3 MW under design and off-design conditions, respectively. This highlights that working in the off-design condition is not favorable since the amount of input energy is half of the full load condition, yet the generated power falls by 60% due to reduced thermal efficiency.

The governing equations for the availability analysis of the system are solved numerically, and the resolved probability of working states is according to Fig. 13. Full load operation and partial load operation correspond to states 1 and 2, respectively, shown in Fig. 10. The effects of failure rate variation on the availability of the system over 20 years are also shown in Fig. 13. The time-varying failure rates are calculated using Equations (11) and (12) and are depicted in Fig. 12. Since the trend of the time-varying failure rate is upward, the number of failures grows as the system ages. In other words, the probability that the system experiences off-design states or states with no power generation increases. Consequently, the availability of the system declines over time. This decrease can be attributed to the upward trend of failure rate, 3% annually, which results from the aging effect that reduces the chance of working without any defect.

The figure for the availability of full load operation assuming a variable failure rate takes its highest value, 0.62, in the first year of operation, and decreases gradually to reach about 0.43 in the last year. On the other hand, partial load operation follows the same trend with the failure rate. It means that higher failure rates intensify the chance of partial load operation because it is more probable for the system to work in state 2 rather than state 1 (Fig. 10 and Table 3). It can be predicted that this increasing trend will break down in the foreseeable future because higher failure rates can increase the chance of moving to states 3, 4, and 5, and the fact that the sum of probabilities is always equal to 1.

Fig. 14 shows the capacity factor of the studied WtE power plant and its gradual reduction. This is reasonable given that the studied system undergoes a tough operation and the number of failures considerably increases over time as the plant ages. This highlights the limitation of almost all the previous studies that assumed a constant capacity factor. In particular, they not only assume an estimation of the capacity factor for the first year, but also they consider that estimation for the whole lifetime of the power plant. To date, different constant capacity factors have been reported in the literature, such as 80% (Oliveira and Rosa, 2003) and 85% (Haddi and Omer, 2017). In this study, as shown in Fig. 14, the maximum value of the capacity factor is about 72% in the first year, and it declines by about 20% and reaches somewhere about 57% after 20 years.

The calculated \(C_f\) can be used to obtain the net output power, and analyze the profitability of the system. It is evident that the variable failure rate contributes to lower revenue as the system ages. Furthermore, Fig. 14 reveals that in the first five years of the plant operation, when the real capacity factor of the system has been observed, the calculated capacity factors are in good agreement with experimental data. It is interesting to point out that both of them have a similar declining trend.

According to Fig. 15, when the PPA is $0.057 per kWh, in almost all gate fee prices, the cumulative NPV is negative, except when the gate fee is $50 per tonne of waste. At this point, it is slightly higher than zero, which means that the investment is not justified. It is

## Page 13

clear that increasing the PPA to \$0.1 per kWh leads to a significant change in the amount of cumulative NPV. Except for the time when no gate fee is allocated, in all the other scenarios, the cumulative NPV is positive. It grows linearly with respect to gate fee prices and reaches about 15 million USD at a gate fee of \$50 per tonne of waste.

Another important economic indicator in each business is the payback period. Fig. 16 illustrates how the payback period changes with a change in the gate fee price when the PPA is \$0.1 per kWh.

The reason why only this PPA scenario is shown in Fig. 16 is that the other scenario is not economically justified. A change in the value of the gate fee from \$10 to \$20 per tonne of waste results in a sharp decrease in the payback period from 20 years to something between 13 and 14 years. Further increments cause a slighter drop in payback period in a way that paying \$50 per tonne of waste contributes to approximately a payback of 6 years.

## Page 14

4. Conclusions

A comprehensive methodology comprising availability assessment using both Markov analysis and techno-economic evaluation was proposed to obtain more realistic capacity factors for WtE power plants. The novel contributions of this investigation in comparison with previous studies include:

- Markov analysis was applied to assess the capacity factor of WtE power plants instead of using an estimation. In general, a constant capacity factor was assumed in the literature, such as 80% or 85%.

- Time-varying failure rates were assumed based on the bathtub curve to take infant mortality failures, degradation, and aging into account.

- Since the failures and breakdowns cause the system to work on off-design mode rather than full-load, the actual power production while the studied system experiences some failures was calculated using Stodola's cone law.

## Page 15

Two economic indicators were analyzed to evaluate how a public-private partnership can offer more profitability to investment in the WtE power plant industry in Iran. Consequently, the details of the off-design operation and the availability of the studied system were obtained using both constant and time-varying failure rates, which are listed below:  

The output power generated by the power cycle was 3.3 MW in design and 1.3 MW in off- design operation, highlighting that power generation can be impacted by more than the reduction in steam flowrate. The annual constant failure rate led to a constant availability for design \((62\%)\) off- design \((27\%)\) and capacity factor \((73\%)\) over the plant's lifetime. The probability of off- design operation was increased with an increase in failure rate, which resulted in the decrease in the capacity factor (from \(72\%\) to \(55\%\) during the lifetime of the WtE power plant. It is concluded that with the present PPA \((\)0.057 per kWh) investment in WtE power plants in Iran is not profitable. The acceptable scenario from the investor's point of view is a gate fee equal to \(\)50\(per tonne of waste when the PPA is\) \ \(0.1\) per kWh because it leads to a payback period of 6 years. Other scenarios have an excessively long payback period that will deter investment.  

All in all, the proposed methodology presented for the first time in this paper is comprehensive and can be applied to other types of WtE power plants. It should be mentioned that the present research has some limitations that could be addressed in future work. The off- design operation can be simulated using THERMO- FLEX, and its results can be compared with the present study. Furthermore, identification of the bottlenecks in a WtE power plant to increase its availability and reliability is worthy of additional study. Moreover, the effect of other uncertainties in a WtE power plant, such as the type of the waste and ambient temperature can be considered to obtain even greater insights into the operation of WtE power plants.  

## CRediT authorship contribution statement  

Shayan Naderi: Conceptualization, Methodology, Software, Validation, Writing - original draft, Writing - review & editing, Visualization. Mohsen Banifateme: Resources, Visualization, Investigation. Omid Pourali: Resources, Methodology, Investigation, Writing - review & editing, Validation, Supervision. Ali Behbahannia: Conceptualization, Methodology, Resources, Investigation, Validation, Supervision, Project administration. Iain MacGill: Methodology, Writing - review & editing. Gloria Pignatta: Methodology, Writing - review & editing.  

## Declaration of competing interest  

The authors declare the following financial interests/personal relationships which may be considered as potential competing interests:  

## Acknowledgement  

The authors would like to acknowledge Mr. Heshmati and Mr. Abolghasemi from TTS Engineering Group Co. for providing necessary information and their technical support.  

## References  

Azami, S., Taheri, M., Pourali, O., Torabi, F., 2018. Energy and energy analyses of a mass- fired boiler for a proposed waste- to- energy power plant in Tehran. Appl. Therm. Eng. 140, 520-530. https://doi.org/10.1016/j.applthermaleng.2018.05.045.  

Behbahannia, A., Banifateme, M., Azami, S., 2019. Energy audit of waste- to- energy power plant. In: Rymill, J., Cavenagh, T. (Eds.), Auditing an Overview. Business, Technology and Finance. Nova Science Publishers, Incorporated, pp. 77-124. Ch. 3. https://books.google.com/books?id=ZP8owAECAAJ.  

Bianchi, M., Branchini, L., Cesari, S., De Pascale, A., Melino, F., 2015. Repowering existing under- utilized wte power plant with gas turbines. Appl. Energy 160, 902-911. https://doi.org/10.1016/j.apenergy.2015.04.076.  

Bianchi, M., Branchini, L., De Pascale, A., 2014a. Combining waste- to- energy steam cycle with gas turbine units. Appl. Energy 130, 764-773. https://doi.org/10.1016/j.apenergy.2014.03.028.  

Bianchi, M., Branchini, L., De Pascale, A., Falchetti, M., Fiore, P., 2014b. Advanced waste- to- energy steam cycles. Energy Procedia 45, 1205-1214, 0. https://doi:10.1016/j.egypro.2014.01.126.  

Cucchiella, F., D'Adamo, I., Gastaldi, M., 2017. Sustainable waste management: waste to energy plant as an alternative to landfill. Energy Convers. Manag. 131, 18-31. https://doi.org/10.1016/j.enconman.2016.11.012.  

de Souza, G.F.M., 2012. Thermal Power Plant Performance Analysis. Springer. https://doi.org/10.1007/978-1-4471-2309-5.  

Dongiovanni, C., Misil, D., 2014. Exercises on Thermal and Hydraulic Machines. CLUT. https://books.google.com/books?id=Yh4WrgECAAJ.  

El- Nashar, A.M., 2008. Optimal design of a cogeneration plant for power and desalination taking equipment reliability into consideration. Desalination 229 (1), 21-32. https://doi.org/10.1016/j.desal.2007.07.024.  

F- Chart Software, 1996. EES: Engineering Solution Solver: for the Microsoft Windows Operating System. https://books.google.com/books?id=QA3EHAACAAJ.  

Fetanat, A., Mofid, H., Mehramnia, M., Shafipour, G., 2019. Informing energy justice based decision- making framework for waste- to- energy technologies selection in sustainable waste management: a case of Iran. J. Clean. Prod. 228, 1377-1390. https://doi.org/10.1016/j.jclepro.2019.04.215.  

Habibollahzade, A., Houshfar, E., Ahmadi, P., Behzadi, A., Gholamian, E., 2018a. Exergoeconomic assessment and multi- objective optimization of a solar chimney integrated with waste- to- energy. Sol. Energy 176, 30-41. https://doi.org/10.1016/j.solener.2018.10.016.  

Habibollahzade, A., Houshfar, E., Ashjaee, M., Behzadi, A., Gholamian, E., Mehdizadeh, H., 2018b. Enhanced power generation through integrated renewable energy plants: solar chimney and waste- to- energy. Energy Convers. Manag. 166, 48-63. https://doi.org/10.1016/j.enconman.2018.04.010.  

Hadidi, L.A., Omer, M.M., 2017. A financial feasibility model of gasification and anaerobic digestion waste- to- energy (WTE) plants in Saudi Arabia. Waste Manag. 59, 90-101. https://doi.org/10.1016/j.wasman.2016.09.030.  

Haraguchi, M., Siddiqi, A., Narayanamurti, V., 2019. Stochastic cost- benefit analysis of urban waste- to- energy systems. J. Clean. Prod. 224, 751-765. https://doi.org/10.1016/j.jclepro.2019.03.099.  

Hosseini, S.R., Amidpour, M., Behbahannia, A., 2011. Thermoeconomic analysis with reliability consideration of a combined power and multi stage flash desalination plant. Desalination 278 (1), 424-433. https://doi.org/10.1016/j.desal.2011.05.061.  

Hu, Z., Du, X., 2013. Time- dependent reliability analysis with joint upcrossing rates. Struct. Multidiscip. Optim. 48 (5), 893-907. https://doi.org/10.1007/s00158-013-0937-2.  

Kaza, S., Van Woerden, F., 2018. What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050. Urban Development Series. World Bank Publications. https://books.google.com/books?id=9MhuuQECAAJ.  

Khayamabshi, E., 2016. Current Status of Waste Management in Iran and Business Opportunities. Waste Management on Occasion of Smart Engineering, Tokyo.  

Lewis, E., 1995. Introduction to Reliability Engineering. Wiley. https://books.google.com/books?id=SVicQgAACAAJ.  

Mohammadalizadeharnani, A., Zamani, V., Behbahannia, A., 2017. Economic analysis of a combined power and desalination plant considering availability changes due to degradation. Desalination 

## Page 16

socio-economic assessment of cork waste gasification: life cycle and cost analysis. J. Clean. Prod. https://doi.org/10.1016/j.jclepro.2019.119316, 119316. Reddy, P., 2016. Energy Recovery from Municipal Solid Waste by Thermal Conversion Technologies. CRC Press. https://books.google.com/books?id=pcX1CwAAQBAJ. Rehman, A., Khan, K.A., Hamid, T., Nasir, H., Ahmad, I., Alam, M., 2020. Effective utilization of municipal solid waste as substitute for natural resources in cement industry. Civ. Eng. J. 6 (2), 238–257. https://doi.org/10.28991/cej-2020-03091467. ReliaSoft, 2019. Blocksim. https://www.reliasoft.com/products/reliability-analysis/ blocksim. Last accessed on 2020-03-28. Rezaei, M., Ghobadian, B., Samadi, S.H., Karimi, S., 2018. Electric power generation from municipal solid waste: a techno-economical assessment under different scenarios in Iran. Energy 152, 46–56. https://doi.org/10.1016/j.energy.2017.10.109. Sabouhi, H., Abbaspour, A., Fotuhi-Firuzabad, M., Dehghanian, P., 2016. Reliability modeling and availability analysis of combined cycle power plants. Int. J. Electr. Power Energy Syst. 79, 108–119. https://doi.org/10.1016/j.ijepes.2016.01.007. Schneider, D.R., Loncar, D., Bogdan, Z., 2010. Cost analysis of waste-to-energy plant. Strojárstvo: časopis za teoriju i praksu u strojárstvu 52 (3), 369–378. https://hrcak.srce.hr/64432. Sonntag, R., Borgnakke, C., Van Wylen, G., 2003. Fundamentals of Thermodynamics. Wiley. https://books.google.com/books?id=ZfNHPgAACAAJ. Stodola, A., 1978. Steam and Gas Turbines, with a Supplement on the Prospects of the Thermal Prime Mover. University Microfilm International. https://books.google.com/books?id=GDP-swEACAAJ. Tan, S.T., Ho, W.S., Hashim, H., Lee, C.T., Taib, M.R., Ho, C.S., 2015. Energy, economic and environmental (3E) analysis of waste-to-energy (WTE) strategies for municipal solid waste (MSW) management in Malaysia. Energy Convers. Manag. 102, 111–120. https://doi.org/10.1016/j.enconman.2015.02.010. Visvanathan, C., Trankler, J., 2004. Municipal solid waste management in asia: a comparative analysis. In: Asian Regional Research Program on Environmental Technology (ARRPET). Asian Institute of Technology publications. https://doi.org/10.1007/s10163-016-0509-9, 417–258, isbn 974. Wang, J., Li, M., Ren, F., Li, X., Liu, B., 2018. Modified exergeoeconomic analysis method based on energy level with reliability consideration: cost allocations in a biomass trigeneration system. Renew. Energy 123, 104–116. https://doi.org/10.1016/j.renene.2018.02.040.

