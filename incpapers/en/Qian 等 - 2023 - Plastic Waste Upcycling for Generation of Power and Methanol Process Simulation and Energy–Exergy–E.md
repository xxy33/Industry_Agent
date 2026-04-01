## Page 1

Plastic Waste Upcycling for Generation of Power and Methanol: Process Simulation and Energy–Energy–Economic (3E) Analysis

Qiming Qian, Jingzheng Ren, and Chang He

Cite This: Ind. Eng. Chem. Res. 2023, 62, 17857–17870

ACCESS | Metrics & More | Article Recommendations | Supporting Information

ABSTRACT: To address the global issue of plastic waste, the waste to wealth technique is under investigation. Four processes, known as INP-CC (incineration with carbon capture and power generation), GFP-CC (gasification with carbon capture and power generation), INP-ME (incineration with methanol and power cogeneration), and GFP-ME (gasification with methanol and power cogeneration), which include both traditional and innovative methods, have undergone development, simulation, and comprehensive comparison through techno-economic analysis. GFP-CC and GFP-ME are particularly favored for their energy efficiencies of 43.47 and 34.91%, respectively, in comparison to INP-CC (17.6%) and INP-ME (6.89%). Exergy flow diagrams reveal that the incinerator, gasifier, and combustion chamber account for over 50% of the energy loss, highlighting their potential for intensification. However, from an economic standpoint, without a larger subsidy fee ($84 per ton) or higher methanol selling price ($550 per ton), processes GFP-ME and INP-ME are not economically attractive due to a negative net present value over 20 years. A sensitivity analysis of key economic parameters demonstrates that the price of methanol and hydrogen has the greatest impact on process economic performance. It appears that process INP-ME is more resilient in terms of economic performance when subjected to the same level of fluctuations in methanol and hydrogen prices, in comparison to GFP-ME.

1. INTRODUCTION

Plastic pollution has been recognized as an urgent environmental challenge of this century, inflicting serious damage to human health and the planet. Global plastic production reached an estimated 390.7 million metric tons in 2021, with an annual growth rate of 4%. The Hong Kong Environmental Protection Department reported that, in 2021, an average of 2331 tons of plastic waste was disposed of daily in landfills, accounting for 20.5% of municipal solid waste and marking a 0.8% increase from 2020. Despite this growth in waste disposal, the overall amount of plastic waste recovery increased from 94,700 tons to 103,600 tons. The Hong Kong government is working at full steam to implement a range of measures for plastic waste reduction and recycling in the Waste Blueprint for Hong Kong 2035, with the aim of achieving the ambitious goal of “Waste Reduction Resource Circulation Zero Landfill”.

A recent report by the Organization for Economic Cooperation and Development (OECD) highlights the concerning statistics on plastic waste management. Only 9% of plastic waste is recycled, 19% is incinerated, 50% is dumped into landfills, and 22% goes into uncontrolled dumpsites. Although landfill is still the predominant method of plastic waste disposal, it poses significant environmental risks, including the emission of greenhouse gases like methane and carbon dioxide, as well as threats to limited land resources and soil and water quality. Consequently, alternative, sustainable recycling techniques are imperative. To address the issue of plastic waste reduction, several techniques have been proposed, which can be classified into two categories: mechanical recycling and chemical recycling. Mechanical recycling requires uncontaminated waste streams and stringent sorting processes. However, most end products of mechanical recycling are down-cycled and are more expensive compared to virgin plastics. On the other hand, chemical recycling provides an opportunity to transform plastic waste into more valuable resources, offering both sustainability and economic benefits. Moreover, compared to the traditional fuels such as biomass and coal, plastic waste exhibits higher lower heating values and carbon content, indicating greater potential for energy conversion and chemical applications. The comparison of commonly used fuels and plastics is listed in Table 1.

Received: July 31, 2023
Revised: September 27, 2023
Accepted: October 2, 2023
Published: October 16, 2023

## Page 2

Table 1. Proximate and Ultimate Analyses of Plastic Waste

| items                  | straw | coal² | MPW² | HDPE³ | LDPE⁴ |
|-----------------------|-------|------|------|-------|-------|
| proximate analysis (wt %) | moisture | 7.3  | 2.8  | 0.8   | 0.0   |
|                       | volatiles | 75.9 | 9.0  | 83.6  | 99.8  | 99.8  |
|                       | fixed carbon | 13.4 | 65.7 | 15.7  | 0.3   |
|                       | ash | 10.7 | 25.3 | 0.7   | 1.4   | 0.0   |
| ultimate analysis (wt %) | C | 48.2 | 57.8 | 69.9 | 78    | 86.8  |
|                       | H | 6.6  | 2.1  | 14.5  | 13    | 12.9  |
|                       | O | 33.0 | 12.05| 10.6  | 4     | 0.2   |
|                       | N | 1.1  | 0.8  | 0     | 0.06  | 0.1   |
|                       | S | 0.3  | 1.0  | 0     | 0.08  |       |
| HHV                   | MJ/kg | 18.56| 29.88| 42.33| 62.9⁵ | 64.50⁵ |
| LHV                   | MJ/kg | 16.0 | 25.5 | 22.9 | 43.6⁵ | 43.5⁵ |

*MPW: mixed plastic waste; HDPE: high-density polyethylene; LDPE: low-density polyethylene; HHV: higher heating value; LHV: lower heating value.

In terms of the final products resulting from plastic waste chemical recycling techniques, some preliminary possibilities have been suggested, including the conversion of plastics into energy, fuels, and chemicals. Particularly, industrial techniques such as incineration⁹,¹⁰ with energy recovery, gasification with syngas production,¹¹,¹² pyrolysis with oil generation,¹³–¹⁵ and hydrogenation for raw oil further refinery¹⁶,¹⁷ have been proposed. The current literature reports on waste plastic gasification routes mainly consisting of experimental studies and conceptual simulation and process design. When it comes to experimental research of gasification, the production of syngas, which primarily consists of CO, H₂, CO₂, and other light hydrocarbons, is considered crucial for gasification. Moreover, the temperature, equivalent ratio (ER), steam/feed ratio (S/F), and tar reduction are the main operational concerns. Kim et al.¹⁸ studied the air gasification of mixed plastic waste using a two-stage gasifier to produce gas with lower tar and a higher caloric value. A very clean producer gas was obtained with a lower heating value of 13.44 MJ/Nm³ at an equivalent ratio of 0.21. One of the main challenges of air gasification is the decreased heating value of the producer gas due to the dilution effect of nitrogen. Oxygen gasification otherwise can solve this problem but requires higher equipment investment.¹⁹,²⁰ In terms of pyrolysis, liquid oil, gas, and wax are the primary products.²¹–²³ By further employment of hydrogenation, plastic waste can be conventionally converted into gasoline, diesel, and kerosene products. Based on these laboratorial advancements in the mechanism of plastics chemical upcycling techniques, process design and integration are essential for investigating social, economic, and environmental performance at an industrial level.

Regarding the progress made in conceptual design for plastic waste valorization, various integration strategies involving different feedstocks have been comprehensively studied. These strategies include cogasification with biomass,²⁴,²⁵,²⁶,²⁷,²⁸,²⁹,³⁰,³¹,³²,³³,³⁴,³⁵,³⁶,³⁷,³⁸,³⁹,⁴⁰,⁴¹,⁴²,⁴³,⁴⁴,⁴⁵,⁴⁶,⁴⁷,⁴⁸,⁴⁹,⁵⁰,⁵¹,⁵²,⁵³,⁵⁴,⁵⁵,⁵⁶,⁵⁷,⁵⁸,⁵⁹,⁶⁰,⁶¹,⁶²,⁶³,⁶⁴,⁶⁵,⁶⁶,⁶⁷,⁶⁸,⁶⁹,⁷⁰,⁷¹,⁷²,⁷³,⁷⁴,⁷⁵,⁷⁶,⁷⁷,⁷⁸,⁷⁹,⁸⁰,⁸¹,⁸²,⁸³,⁸⁴,⁸⁵,⁸⁶,⁸⁷,⁸⁸,⁸⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,⁹⁹,⁹⁰,⁹¹,⁹²,⁹³,⁹⁴,⁹⁵,⁹⁶,⁹⁷,⁹⁸,

## Page 3

carbon capture), INP-ME (direct incineration with power generation, carbon capture, and methanol synthesis), and GFP-ME (air and steam gasification with power generation, carbon capture, and methanol synthesis), are developed, simulated, and compared based on the three assessment criteria.

2. PROCESS DESCRIPTION

To facilitate the efficient upcycling of plastic waste, four distinct processes have been developed for transforming plastics into energy or high-value products. These processes, namely, INP-CC, GFP-CC, INP-ME, and GFP-ME, have specific characteristics and functionalities. INP-CC involves the direct incineration of plastics coupled with multistage heat recovery, power generation units, and a carbon capture process. GFP-CC, on the other hand, consists of power generation units driven by steam and syngas along with acid gas removal from syngas and flue gas. INP-ME serves as a comparative case to INP-CC but with the addition of a methanol synthesis process. Last, GFP-ME represents an extension of the value chain in GFP-CC, incorporating both methanol and power cogeneration.

2.1. Direct Incineration with Power Generation and Carbon Capture (INP-CC). The process of plastic waste incineration is depicted in Figure 1. It should be noted that the pretreatment systems for plastic waste, such as crushing, washing, drying, and pelletizing, are not included in this illustration. As shown in the graph, plastic pieces are initially fed into the incinerator and reacted with air. The exothermic reaction produces a stream of high-temperature flue gas, reaching up to 1000 °C. To efficiently recover the substantial amount of heat contained in the flue gas, a heat exchanger with water as a working fluid is employed. Within the thermodynamic cycle, the heating process of water can be categorized into three stages. The superheated steam is then directed into the steam turbine, where it expands adiabatically with an isentropic efficiency, thereby propelling the impeller to generate power. The wet steam exiting the steam turbine has a low pressure and is subsequently condensed into saturated water in a cooling tower. This saturated water is then pumped back into the boiler to restore it to its initial state. The flue gas primarily consists of \(N_2\), excessive \(O_2\), \(H_2O\), and \(CO_2\). In line with sustainability considerations, \(CO_2\) is captured before being released into the atmosphere.

2.2. Gasification with Power Generation and Heat Recovery (GFP-CC). In contrast to the incineration process, the gasification technique is implemented to deal with plastic waste of the same quantity and type. With the gasifier, the plastics undergo reactions with gasifying agents, such as air, oxygen, and steam, at elevated temperature ranging from 600 to 1000 °C. Gaseous products, composed of nitrogen, carbon monoxide, hydrogen, and carbon dioxide, along with ashes are generally obtained. The direct air gasification technique, commonly used due to its simplicity and lack of external energy requirement for the exothermal reaction, is limited in its

Figure 1. Direct incineration with power generation and carbon capture (INP-CC).

## Page 4

further application due to the dilution effect of \(N_2\) in the air, resulting in a low heating value of the produced gas. On the other hand, steam gasification otherwise promises a high \(H_2/CO\) ratio and heating value, but an external heat supply is required. As illustrated in Figure 2, in this simulation, steam and air are combined as the gasifying agent. The gaseous product outside the reactor has a high temperature and undergoes heat exchange with water to generate power through steam turbines. Then, the acid gas component is removed to obtain clean syngas and purified \(CO_2\). The clean syngas is then combusted in a gas turbine to produce power, while the flue gas emitted from the gas turbine is directed toward heat recovery and \(CO_2\) separation units.

2.3. Direct Incineration with Power Generation and Methanol Synthesis (INP-ME). Based on the process INP-CC developed above, the captured \(CO_2\) is then utilized for methanol synthesis. Methanol is a versatile chemical used in various industries, including the production of MTBE (methyl tert-butyl ether) and acetic acid and as a fuel in vehicles. Methanol synthesis can be achieved through two different pathways: one- or two-step reactions. In the one-step reaction, methanol is produced from the direct hydrogenation of \(CO_2\). In the two-step synthesis process, \(CO_2\) is first converted into \(CO\) through the reverse water gas shift reaction and then hydrogenated to methanol. The two-step conversion of \(CO_2\) is simulated using the kinetic models from the literature. The flue gases from the individual processes developed earlier serve as the source of \(CO_2\) and hydrogen is supposed to be produced from biomass pyrolysis techniques. However, this study does not simulate the process of biomass pyrolysis for \(H_2\) production. Only the price of hydrogen is adapted for further economic analysis. The overall process design is illustrated in Figure 3.

2.4. Gasification with Power Generation and Methanol Synthesis (GFP-ME). Based on the previous development of the GFP-CC process, a new process called GFP-ME has been designed here to transfer captured carbon dioxide into methanol (Figure 4). In GFP-ME, the captured \(CO_2\) is obtained from two sources: one is from the acid gas removal unit of syngas, and the other is from the flue gas of gas turbine. The methanol synthesis reaction used in GFP-ME is the same as that described in INP-ME, with the main difference being the quantity of feedstocks. Subsequently, the raw methanol is sent to the methanol purification process, which involves a two-column separation process for the removal of unreacted gas and the separation of water. The purified methanol, with a molar fraction exceeding 0.999, is then sold and contributes significantly to the process income.

3. PROCESS SIMULATION

In this study, the process simulation is performed via Aspen Plus software, employing rigorous thermodynamic equilibrium models. The PR-BM method is selected as the global thermodynamic model. For the methanol synthesis process, the RK-SOAVE property model is used. The steam class is specified as "MIXCINC", which represents a combination of MIXED steam, pure solid CISOLID, and nonconventional stream NC. The plastic waste feedstock is specified as the nonconventional component, and its properties are provided in terms of ultimate and proximate analysis for the simulation process. Furthermore, HCOALGEN and DCOALIGT are selected to estimate the density and enthalpy of the plastics.

## Page 5

The model incorporates several general assumptions, as outlined below:

1. The process is operating at a steady state and is considered to be isothermal with uniform pressure.
2. Char is represented by the carbon component.
3. All the gas is considered as ideal gas.
4. Higher hydrocarbon and tar components are not considered.
5. The incineration process is divided into pyrolysis and combustion stages. In the pyrolysis stage, the element is estimated to vaporize into gas monomers and ashes, while hazardous components like dioxins, furans, mercury, and polychlorinated biphenyls are not under consideration in the simulation.
6. The nitrogen and sulfur elements present in plastic waste are transformed into \(\text{NH}_3\) and \(\text{H}_2\text{S}\) during the gasification process and into \(\text{NO}_x\) and \(\text{SO}_x\) during combustion.

The plastic feedstock used in this study is HDPE, and the proximate and ultimate analysis results can be found in Table 1 in the previous section. For the low percentage of the moisture component, the drying units for HDPE have been disregarded. Moreover, a feed capacity of 28.38 tons per day was chosen for all the cases analyzed in this study. It is important to note that this capacity represents approximately 10% of the total plastics recovered in Hong Kong in 2021.

3.1. Process Illustration of INP-CC. The process of plastic waste incineration with power generation is shown in Figure 5. The incineration process has been simulated in two steps: first, the decomposition of plastic waste into ashes and gases using the yield reactor; second, the combustion of the gases in an excess air atmosphere based on a Gibbs free energy minimization model. The composition of the product from the yield reactor is calculated by using an integrated calculator in the process, considering the ultimate and proximate analysis of the feedstock. A minimum temperature of \(850^\circ \text{C}\) is suggested by the European Waste Incineration Directive for the flue gas to ensure the degradation of toxic organic materials. Additionally, for streams containing halogenated volatile organic compounds (VOCs), a combustion temperature of \(1100^\circ \text{C}\) is recommended. However, an excessively high temperature can result in high fuel consumption and the production of \(\text{NO}_x\). Therefore, the incinerator is operated at a temperature of \(1000^\circ \text{C}\). To ensure complete conversion of the plastic, an excess air factor of 0.45 is employed in the process.

## Page 6

After the incinerator, the heat recovery and steam generation (HRSG) unit with a second stage reheat steam Rankine cycle is utilized. It has been reported that the modified Rankine cycle brings higher thermal efficiency, ranging from 5 to 6.5%, compared to the general Rankine cycle. Despite the increase in investment and operating costs, the overall advantages of the modified Rankine cycle outweigh the disadvantages. In this study, the saturated water of high pressure at 14 MPa is pumped to exchange heat with the exhaust gas, resulting in superheated water at a temperature of 600 °C. Subsequently, the water expands at each stage, with pressure levels of 2.3, 0.19, and 0.005 MPa, to generate power. Isentropic expansion with an isentropic efficiency of 0.85 and a mechanical efficiency of 0.95 is considered. Finally, the flue gas is cooled down to a temperature of 25 °C for further removal of CO₂, while the recovered heat can be utilized for low-grade heat applications.

3.2. Process Illustration of GFP-CC. In comparison to the incineration process, plastics are treated by the gasification technique for power generation, as illustrated in Figure 6. The plastics are first decomposed by the yield reactor, followed by gasification in the presence of air and steam. HDPE gasification operates at a temperature of 900 °C, with an S/F of 1.6 and an ER of 0.2. The resulting syngas, which mainly consists of 35% H₂, 26% N₂, 17% CO, 16% H₂O, and 6% CO₂, has high temperature and is then directed to a heat exchanger where high temperature and pressure steam are generated for power production. After exchanging energy, the gas at a lower temperature is used to preheat the water entering the gasification before proceeding to the CO₂ separation unit. To reflect industrial conditions, the separation ratio is set to 90%, with the majority of N₂ being separated. The purified syngas is then used for power generation in a gas turbine. In the gas turbine, the compression ratio of the air compressor is 21, and the outlet pressure of the gas turbine is 0.01 MPa. The molar ratio of air to syngas is set at 7.5 to ensure that the outlet temperature of the chamber remains below 1400 °C. In the gas chamber, the clean syngas reacts with oxygen in the air, with the molar fraction of the syngas set at 90%. The resulting flue gas, which is below atmospheric pressure and has a high temperature of 513 °C, is directed to the heat recovery and steam generation unit for power generation. Combustion of syngas happens in the gas turbine, and the generated CO₂ is separated for the further utilization.

3.3. Process Illustration of INP-ME and GFP-ME. Apart from the power generation schemes of plastics incineration and gasification, there are plans to consider cogeneration strategies for power and methanol production for these two processes. The flowsheets are shown in Figures 7 and 8. Here, only the process of methanol synthesis will be described as the power generation process is the same as previously illustrated before in INP-CC and GFP-CC. The synthesis of methanol from purified CO₂ and H₂ is carried out in two steps. The mixed gases are compressed, and the water component is separated. The mixture is then heated to 225 °C by reacted gas outside the reactor. The methanol synthesis process follows the LHHW reaction model in the reactor. The conversion rate of CO₂ per pass is about 31%, and the H₂/CO₂ ratio in the feed stream is 3. Due to the relatively low conversion rate per pass, there is a significant amount of unreacted gas components in the product outside the reactor. Hence, after a flash unit was used for methanol mixture separation, the unreacted gases are recycled back and combined with the fresh CO₂ and H₂ to serve as the feedstock for the reactor. The relax gas ratio in the cycle is 0.01 of the total recycled stream flow rates, and the molar ratio of recycled gas flow rate to the fresh gas is near 2.6. The raw product is a mixture of unreacted gas, water, and methanol. Then, a two-column process is implemented for pure methanol production with a final molar fraction over

## Page 7

0.999. The detailed operation parameters for the incineration, gasification, and methanol synthesis processes are listed in Tables S1–S3 in the Supporting Information, respectively.

4. ASSESSMENT CRITERIA

4.1. Energy and Exergy Analysis. In this study, energy and exergy efficiencies are both under consideration to evaluate the thermodynamic performance of the proposed flowsheets. Energy analysis is based on the first law of thermodynamics and reveals the energy efficiency of the processes or operation units from the quantitative relationship of energy conversion. For the open steady flow system, the general energy balance equation is listed in eq 1:

\[
\Delta H + \frac{1}{2} \Delta u^2 + g \Delta Z = Q + W_s
\]  

(1)

where \(\Delta H, \frac{1}{2} \Delta u^2, g \Delta Z, Q\) and \(W_s\) represent the change of enthalpy, kinetic energy, potential energy, heat exchange with the environment, and the shaft work, respectively. In this study, the kinetic energy and potential energy change are 0. For the power generation schemes, the enthalpy energy change can be calculated from the input and output of the system, as shown in eq 2:

\[
\Delta H = H_{\text{plastic}} + H_{\text{end}} + H_{\text{flue}} + W_s + \sum h_{\text{in}} + \sum h_{\text{out}}
\]  

(2)

where \(H_{\text{plastic}}\) is the enthalpy of plastic waste, which is calculated based on its lower hearing value. \(H_{\text{end}}\) is the heat released into the atmosphere by the condenser in the steam cycle. \(H_{\text{flue}}\) is the enthalpy of flue gas after exchanging heat with the heat recovery and steam generation system. \(h_{\text{in}}\) and \(h_{\text{out}}\) stand for the enthalpies of the input and output streams, respectively. Finally, \(W_s\) is the power generated by the steam cycle.

The total energy efficiency \(\eta_{\text{power}}\) is defined as the net power generated \(W_{\text{net}}\) to the total energy input of the system \(H_{\text{in}}\) as shown in eq 3:

\[
\eta_{\text{power}} = \frac{W_{\text{net}}}{H_{\text{in}}}
\]  

(3)

The total heat efficiency \(\eta_{\text{heat}}\) is defined as the sum of net power generated \(W_{\text{net}}\) net heat generated \(Q_{\text{gen}}\) and the physical and chemical energy of products \(Q_{\text{prod}}\) to the total energy input to the system \(H_{\text{in}}\) as shown in eq 4:

\[
\eta_{\text{heat}} = \frac{W_{\text{net}} + Q_{\text{gen}} + Q_{\text{prod}}}{H_{\text{in}}}
\]  

(4)

However, the energy analysis method cannot reveal the energy loss caused by the irreversibility of the process. According to the second law of thermodynamics, for the isolated system, entropy always increases when it goes through a process. Exergy refers to the maximum useful work generated by the system in the reversible process from its state to equilibrium with the environment. The general calculation formula for exergy \(E_x\) is shown in eq 5:

\[
E_x = T_0 \Delta S - \Delta H
\]  

(5)

where \(\Delta S\) and \(\Delta H\) are the entropy and enthalpy changes from the actual state to the reference state, respectively. The reference state is under \(p_0 = 101.325 \text{kPa}\) and \(T_0 = 298.15 \text{K}\) in this study.

Apart from physical exergy, chemical exergy is also involved in the calculation. For a general stream, the equation used to calculate the chemical exergy \(E_x^{\text{ch}}\) is shown in eq 6:

\[
E_x^{\text{ch}} = \sum \gamma_i E_i^0 + RT_0 \sum \gamma_i \ln \gamma_i
\]  

(6)

where \(\gamma_i\) is the molar fraction of component \(i\), and \(E_i^0\) is the standard chemical exergy of component \(i\). \(R\) is the molar gas constant, which is 8.314 \(\text{kJ}/(\text{kmol} \cdot \text{K})\).

There are also several categories of the regression model used to calculate the chemical exergy of solid waste related to its LHV and element compositions. In this study, the value of chemical exergy of HDPE is adopted as 46.484 \(\text{MJ/kg}\) from the literature. The power generated and the mechanical energy are all exergies. For the heat source with constant temperature and for the isobaric temperature changing process, the calculation methods of exergy are expressed in eqs 7 and 8:

\[
E_x^{\text{Q}} = \left(1 - \frac{T_0}{T}\right)Q
\]  

(7)

\[
E_x^{\text{TQ}} = \int_{T_0}^{T} \left(1 - \frac{T_0}{T}\right) C_p dT
\]  

(8)

where \(E_x^{\text{Q}}\) is the heat exergy of a heat source with constant temperature, while \(E_x^{\text{TQ}}\) is the heat exergy of an isobaric and temperature changing system. \(Q\) is the heat of the heat source, and \(C_p\) is the isobaric molar heat capacity. \(T\) is the actual temperature of the system, and \(T_0\) is the reference temperature.

The net exergy balance equation for the system is expressed in eq 9, and the overall exergy efficiency can be calculated by eq 10. Moreover, the exergy loss can be calculated from the loss work or from the exergy balance of the material and energy inputs or outputs to the system.

\[
\sum E_{\text{si}} = \sum E_{\text{si}} + \sum E_1
\]  

(9)

\[
\eta_{E_x} = \frac{W_s}{\sum E_{\text{si}}}
\]  

(10)

where \(\sum E_{\text{si}}\) is the exergy input system, and \(\sum E_{\text{si}}\) is the exergy output system. \(\sum E_1\) is the exergy loss, and \(\eta_{E_x}\) is the overall power generation exergy efficiency for the system.

4.2. Economic Analysis. Economic analysis is also conducted in this work to evaluate the proposed processes and to identify the possibilities for further industrial amplification. Here, the total annual cost is determined by the fixed/capital costs CAP and the operating expenditures OP, stated as follows in eqs 11 and 12:

\[
\text{CAP} = \text{EPC} + \text{EIC} + \text{ELC}
\]  

(11)

\[
\text{OP} = \text{UC} + \text{FC} + \text{OM} + \text{TX}
\]  

(12)

where the fixed cost is composed of the total equipment purchase cost EPC, the equipment installation cost EIC, and the land cost ELC. EIC and ELC are assumed to be 10 and 6% of EPC, respectively. In addition, the utility cost UC, feed material cost FC, operation and maintenance cost OM, and income tax TX constitute the overall operating expenditure OP.

The income tax is calculated from the literature as shown in eq 13, where TI is the total income. DC denotes the

## Page 8

depreciation cost, which is calculated through the linear depreciation method with an average depreciation of \(1/n\). \(n\) is the operation year, and \(txr\) is the tax rate of \(15\%\) in this study:

\[
TX = txr(TI - DC - OM) \tag{13}
\]

The equipment purchases cost \(EPC^{32,44,46}\) reflects the base case for equipment size and cost year. An exponential scaling expression is used to adjust the bare equipment cost. In addition, all capital investment purchase costs are adjusted with the Chemical Engineering magazine's Plant Cost Index\(^{47}\) to a common basis year, as shown in eq 14:

\[
EPC = EPC^0 \begin{pmatrix} \text{cost index in new year} \\ \text{cost index in base year} \end{pmatrix} \begin{pmatrix} \text{new size} \\ \text{base size} \end{pmatrix}^{fc} \tag{14}
\]

where fc is a characteristic scaling exponent in the range of 0.6 to 0.7. \(EPC^0\) is the base cost of equipment under the base size in the base year.

The total income TIs calculated in eq 15, consisting of the income of electricity EI, the income of material products MP, the income of low/high pressure steam HP, and subsidy fees TF from the government. TF is set as \(59\) per ton.\(^{32}\)

\[
TI = EI + MP + HP + TF \tag{15}
\]

The net annual revenue AR and the net present value NPV for an operational range of \(n\) years are used to evaluate the economic performance, as shown in eqs 16 and 17. In addition to NPV, the internal rate of return (IRR) is also calculated as an economic index. In this paper, IRR is calculated by making the net present value of all cash flows equal to zero, as shown in eq 18:

\[
AR = TI - OP \tag{16}
\]

\[
NPV = \sum_{i=1}^{n} \frac{AR}{(1 + f)^i} - CAP \tag{17}
\]

\[
NPV = \sum_{i=1}^{n} \frac{AR}{(1 + IRR)^i} - CAP = 0 \tag{18}
\]

where \(f\) is the fractional interest rate per year during the operation year \(n\). In this work, the operation year is assumed to be 20 years and \(f\) is equal to \(5\%\) when calculating the NPV.\(^{48}\)

5. RESULTS AND DISCUSSION

5.1. Energy and Exergy Analysis Results. The energy and exergy analysis results of the power generation schemes for plastic waste incineration and gasification are shown in Figures 9 and 10. It should be noted that the data have been translated into a \(100\%\) basis. The total energy efficiency is defined as the ratio of total net power output to total energy input, as described in eq 3. As illustrated in Figure 9, the energy efficiency is \(17.6\%\), and the exergy efficiency is \(16.5\%\) for the incineration process with one HRSG unit. The flow named "release" means the heat released by the equipment and the "loss" flow represents the energy loss caused by the reaction and heat exchanger processes. The energy analysis results reveal that the energy loss of the proposed system is only \(2.6\%\) of input energy, whereas the exergy analysis result identifies a significant exergy loss in the incineration unit. In addition, for the HRSG unit, the energy analysis highlights the condenser as the primary energy loss, accounting for \(60.97\%\) of the energy input to the HRSG. However, in the exergy analysis, the main exergy loss in the HRSG process is attributed to the irreversible heat exchanging process, with the condenser loss only comprising \(4\%\) of the exergy input. These results significantly differ in perspective but exhibit similarities in

## Page 9

the net power generation efficiency. This discrepancy is predominantly caused by the lower energy grade of heat and the higher energy grade of power. Thus, enhancing the exergy efficiency of the incineration process depends on improving the combustion process. Furthermore, in the incineration process, the HRSG with a second-stage reheating cycle has an energy efficiency of 37.1%, which will be compared to the conventional steam cycle in the gasification process.

Figure 10 displays the energy and exergy flow diagrams for the plastic waste gasification process. The exergy flow encompasses the lower heating value of the syngas and physical exergy. Compared to the incineration process, the gasification process is an endothermic process where a heat flow is needed. It is a more intricate process with additional power generation units, resulting in higher energy efficiency at 43.47% and exergy efficiency at 42.53%. The water injected to the gasifier is preheated by HRSG2, which is not displayed explicitly in the diagram but has been calculated within the energy and exergy balance. The exergy analysis reveals significant loss during the irreversible gasification process, heat exchanging process, and combustion reaction in the chamber of the gas turbine, similar to incineration. The majority of power is generated by the gas turbine, while the HRSG3 for power generation from the flue gas out of the gas turbine ranked second, and the remaining power is generated by HRSG1, recovering heat from syngas exiting the gasifier. Unlike the incineration process, the HRSG is designed as a common steam cycle without a reheat cycle in the gasification scheme, resulting in a lower energy efficiency of 28.9% compared to 37.1% in incineration. Finally, the combined cycle gas turbine obtains an energy efficiency of 52.42%, 9.93% higher than the simple gas turbine power generation cycle. Graphic comparison for different power generation techniques is illustrated in Figure S1 in the Supporting Information.

The methanol synthesis process requires power and heat energy. As shown in Figure 11, the methanol synthesis process consumes 1537 kW of electricity to compress the feedstock and achieve the desired pressure. It should be noted that the chemical energy is not depicted in Figure 11. Additionally, the exothermic reaction involved in methanol synthesis releases heat into the atmosphere, which helps to preheat the feedstock. In the raw methanol purification process, the heat duties of reboilers for the two columns are 565 and 1663 kW, respectively, while the cooling duties are 6 and 2106 kW. The low values of the physical energy of the feedstock and product materials are disregarded. The total energy efficiencies of INP-ME and GFP-ME are 6.59 and 34.91%, respectively. However, the total heat efficiencies of INP-ME and GFP-ME are 60.67 and 52.04%, respectively, which are lower than the 70% efficiency of the natural gas-to-methanol industry, but

## Page 10

the methanol synthesis equipment, which accounts for 29.02% of the fixed cost. The incinerator ranks third at 15.78%, and the equipment installation cost contributes 8.62%, which is calculated as 10% of the equipment purchase cost. The land cost and steam cycle contribute 5.17 and 4.15%, respectively, to the fixed investment. The processing capacity of GFP-ME is the same as INP-ME, with a production rate of 1466.13 kg/h MeOH. The composition of fixed cost is similar between INP-ME and GFP-ME, except for the gas turbine (GT) in GFP-ME. The fixed cost for GFP-ME is \(34.80M\), 22% higher than that of INP-ME. This difference is explained by the higher purchase price of the gasifier compared to the incinerator (\(8.71M\) for the gasifier and \(4.48M\) for the incinerator) and the fact that the power is mainly generated through the gas turbine in process GFP-ME, which has a higher purchase cost than the steam turbines. Similar to INP-ME, the methanol synthesis and purification units occupy 22.60 and 2.21%, respectively, of the fixed cost.

The annual operating expenditure for process INP-ME is \(6.22M\), mainly driven by the cost of hydrogen feedstock for the methanol synthesis process, which accounts for 71.01% of the operating expenditure. In this case, the hydrogen is assumed to be produced from the biomass pyrolysis process at a price of \(1.25 \$/kg\). Income tax ranks second at 12.22%, followed by the heating duty of reboilers in the methanol purification process at 9.19%. The other operating expenditure comes from cooling water consumption by condensers, catalyst cost for the methanol synthesis, and operations and maintenance costs. Similarly, for the GFP-ME process, the purchase cost of hydrogen remains the largest share of operating expenditure at 56.25%, with taxes ranking second at 16.66%. Other utility costs arise from the heat input to the gasifier, cooling duty of condensers, the catalyst for gasification and carbon dioxide hydrogenation, and the heat demand of reboilers. The cost breakdown of processes INP-CC and GFP-CC can be found in Figure S2 in the Supporting Information.

For a 20 year operational period, the IRRs of processes INP-CC, GFP-CC, INP-ME, and GFP-ME are presented in Figure 14a. Among these processes, INP-CC has the highest IRR of 7%, while INP-ME obtains the lowest IRR of 4%, assuming a subsidy fee of \(59 per ton\). It also reveals that integration with the methanol synthesis process in INP-CC or GFP-CC reduces the IRR, with a more significant impact observed in INP-CC. Given the inherent uncertainties associated with the economic analysis system, we conducted a sensitivity analysis to determine the minimum subsidy fee and selling prices to achieve a positive NPV of the four systems. As illustrated in Figure 14b, this sensitivity analysis is conducted under the hypothesis that the fractional interest rate \(f\) is 5% and the payback period is 20 years. Process INP-CC reaches a positive NPV when the subsidy fee is reduced to \(35 per ton\), which is lower than the baseline case of \(59 per ton\). However, the situation becomes worse for the other three systems. To obtain a minimum positive NPV in the payback period of 20 years, the minimum subsidy fees required are \(38 per ton for GFP-CC\), \(84 per ton for INP-ME\), and \(75 per ton for GFP-ME\). Furthermore, the minimum selling prices of electricity in INP-CC and GFP-CC are 0.042 and 0.049 \(\$/kWh\), respectively. For methanol, the minimum selling prices in INP-ME and GFP-ME are \(550 per ton and \)545 per ton, respectively.

Then, sensitivity analysis on key cost drivers for INP-ME and GFP-ME has been conducted. As shown in Figure 15, the main process parameters are varied with an increase of 30%.

## Page 11

and a reduction of 30%. The most important variables that have the largest impacts on the NPV are the prices of methanol and hydrogen. In this study, the feedstock CO₂ comes from acid gas removal units of INP-CC and GFP-CC, and the hydrogen is assumed to be supplied by other biomass pyrolysis processes with a price of 1.25 \$/kg. The cost of hydrogen purchase accounts for over 50% of the total operating expenditure. Thus, an increase of 30% in the price of hydrogen results in a decline of 684% in NPV of INP-ME. Similarly, reducing the price of methanol from \$529 to \$370 per ton leads to an 884% decrease in NPV. This is attributed to the large proportion of methanol product income in the total income, which accounts to 77%. Conversely, when the methanol price is increased by 30%, an adverse effect on the NPV is observed. In terms of fractional interest rate, varying \( f \) by positive 30% corresponds to a change in the NPV by

## Page 12

negative 127%. Taking process GFP-ME into comparison, the economic analysis result of INP-ME seems more robust than GFP-GE. INP-ME demonstrates a smaller change in response to the same disturbance in methanol and hydrogen prices. In addition, process GFP-ME exhibits greater sensitivity to fluctuations in electricity and fuel prices. Like the process INP-ME, changes in prices of methanol and electricity affect the economic behavior of the process the most.

6. CONCLUSIONS

In this study, four processes named INP-CC, GFP-CC, INP-ME, and GFP-ME are simulated and compared. INP-CC and GFP-CC are single power generation schemes with carbon dioxide capture, while INP-ME and GFP-ME are schemes with power and methanol cogeneration. The comparative analysis, which encompasses energy, exergy, and economy, is being thoroughly examined. From an energy efficiency standpoint, GFP-CC and GFP-ME are more preferable due to their larger energy efficiencies of 43.47 and 34.91%, respectively. INP-CC and INP-ME achieve energy efficiencies of only 17.6 and 6.89%, respectively. However, the total heat efficiencies of INP-ME and GFP-ME are 60.67 and 52.04%, which are similar to 50–60% efficiency of the coal-to-methanol industry. A detailed comparison of energy and exergy results is conducted to compare different power generation techniques. The combined cycle gas turbine demonstrates the best energy efficiency at 52.42%, while the single steam cycle without the reheat cycle exhibits the poorest efficiency at 28.9%. The exergy analysis uncovers the potential of the incinerator, gasifier, and combustion chamber, which differs from the findings of the energy analysis. However, when the economic performance is considered, the minimum selling price of methanol for INP-ME and GFP-ME approaches \(\)550\( per ton, which is larger than the current market price of methanol produced from virgin petroleum sources at\) \ \(353\) per ton. The sensitivity analysis of key economic parameter indicates that the price of methanol and hydrogen has the most significant impact on the economic performance. According to the cost breakdown analysis, integrating with the hydrogen production process and increasing the total capacity may enhance competitiveness. Additionally, equal price fluctuations in methanol and hydrogen result in a larger change in GFP-ME compared to INP-ME. It appears that process INP-ME demonstrates greater economic robustness than GFP-ME.

ASSOCIATED CONTENT

Supporting Information

The Supporting Information is available free of charge at https://pubs.acs.org/doi/10.1021/acs.icrc.3c02665.

Additional process simulation results, parameters for techno-economic analysis, and supplementary details of energy and economic analysis (PDF)

## Page 13

### AUTHOR INFORMATION

#### Corresponding Author
**Jingzheng Ren** – Department of Industrial and Systems Engineering, The Hong Kong Polytechnic University, Hong Kong SAR 999077, P. R. China; \(\circledcirc\) orcid.org/0000-0002-9690-5183; Email: jzhen@polyu.edu.hk

#### Authors
**Qiming Qian** – Department of Industrial and Systems Engineering, The Hong Kong Polytechnic University, Hong Kong SAR 999077, P. R. China  
**Chang He** – School of Materials Science and Engineering, Guangdong Engineering Centre for Petrochemical Energy Conservation, Sun Yat-sen University, Guangzhou 510275, China; \(\circledcirc\) orcid.org/0000-0002-9024-9269

Complete contact information is available at: https://pubs.acs.org/10.1021/acs.icrc.3c02665

#### Notes
The authors declare no competing financial interest.

### ACKNOWLEDGMENTS

The work described in this paper was supported by a grant from the Research Committee of The Hong Kong Polytechnic University under student account code RKQ6, a grant from Research Grants Council of the Hong Kong Special Administrative Region, China-General Research Fund (project ID: P0042030, Funding Body ref. no: 15304222, project no. B-Q97U), a grant from the PROCORE-France/Hong Kong Joint Research Scheme sponsored by the Research Grants Council of Hong Kong and the Consulate General of France in Hong Kong (ref. no. F-PolyU501/22), and a grant from the Environment and Conservation Fund (ECF) (grant no. ECF 51/2022).

### REFERENCES

(1) Environmental Protection Department, Statistics Unit Monitoring of Solid Waste in Hong Kong - Waste Statistics for 2021; December 2022. https://www.wastereduction.gov.hk/sites/default/files/resources_centre/waste_statistics/msw2021_eng.pdf (accessed 2023-09-21).  
(2) Xu, H.; Shi, B. Design and System Evaluation of Mixed Waste Plastic Gasification Process Based on Integrated Gasification Combined Cycle System. Processes 2022, 10 (3), 499.  
(3) Papari, S.; Bamdad, H.; Berruti, F. Pyrolytic Conversion of Plastic Waste to Value-Added Products and Fuels: A Review. Materials 2021, 14 (10), 2586 DOI: 10.3390/ma14102586.  
(4) Alam, S. S.; Husain Khan, A.; Khan, N. A. Plastic Waste Management via Thermochemical Conversion of Plastics into Fuel: A Review. Energy Sources, Part A 2022, 44 (3), 1-20.  
(5) Chidepatil, A.; Cárdenas, J. F. M.; Sankaran, K. Circular Economy of Plastics: Wishful Thinking or A Way Forward? J. Inst. Eng. (India): Ser. C 2022, 103 (4), 647-653.  
(6) Organisation for Economic Co-operation and Development Global Plastics Outlook: Policy Scenarios to 2060; OECD: Paris, 2022. https://www.oecd-ilibrary.org/environment/global-plastics-outlook_aaledf33-en (accessed 2023-09-21).  
(7) Patrício Silva, A. L.; Prata, J. C.; Duarte, A. C.; Barceló, D.; Rocha-Santos, T. An Urgent Call to Think Globally and Act Locally on Landfill Disposable Plastics under and after Covid-19 Pandemic: Pollution Prevention and Technological (Bio) Remediation Solutions. Chem. Eng. J. 2021, 426, No. 131201.  
(8) Ragaert, K.; Delva, L.; Van Geem, K. Mechanical and Chemical Recycling of Solid Plastic Waste. Waste Manage. 2017, 69, 24-58.  
(9) Shen, M.; Hu, T.; Huang, W.; Song, B.; Qin, M.; Yi, H.; Zeng, G.; Zhang, Y. Can Incineration Completely Eliminate Plastic Wastes? An Investigation of Microplastics and Heavy Metals in the Bottom Ash and Fly Ash from an Incineration Plant. Sci. Total Environ. 2021, 779, No. 146528.  
(10) De Weerdt, L.; Sasao, T.; Compernolle, T.; Van Passel, S.; De Jaeger, S. The Effect of Waste Incineration Taxation on Industrial Plastic Waste Generation: A Panel Analysis. Resour., Conserv. Recycl. 2020, 157, No. 104717.  
(11) Dogu, O.; Pelucchi, M.; Van de Vijver, R.; Van Steenberge, P. H. M.; D'hooge, D. R.; Cuoci, A.; Mehl, M.; Frassoldati, A.; Faravelli, T.; Van Geem, K. M. The Chemistry of Chemical Recycling of Solid Plastic Waste via Pyrolysis and Gasification: State-of-the-Art, Challenges, and Future Directions. Prog. Energy Combust. Sci. 2021, 84, No. 100901.  
(12) Salisu, J.; Gao, N.; Quan, C. Techno-Economic Assessment of Co-Gasification of Rice Husk and Plastic Waste as an Off-Grid Power Source for Small Scale Rice Milling - an Aspen Plus Model. J. Anal. Appl. Pyrolysis 2021, 158, No. 105157.  
(13) Fivga, A.; Dimitriou, I. Pyrolysis of Plastic Waste for Production of Heavy Fuel Substitute: A Techno-Economic Assessment. Energy 2018, 149, 865-874.  
(14) Al-Rumaithi, A.; Shahbaz, M.; Mckay, G.; Al-Ansari, T. Investigation of Co-Pyrolysis Blends of Camel Manure, Date Pits and Plastic Waste into Value Added Products Using Aspen Plus. Fuel 2023, 340, No. 127474.  
(15) Arnold, M.; Boghosian, B.; Li, M. Catalytic Production of Diesel-like Oils from Plastic Wastes. J. Renewable Sustainable Energy 2021, 13, No. 064701.  
(16) Yao, D.; Wang, C. H. Pyrolysis and In-Line Catalytic Decomposition of Polypropylene to Carbon Nanomaterials and Hydrogen over Fe- and Ni-Based Catalysts. Appl. Energy 2020, 265, No. 114819.  
(17) Mangesh, V. L.; Padmanabhan, S.; Tamizhdurai, P.; Ramesh, A. Experimental Investigation to Identify the Type of Waste Plastic Pyrolysis Oil Suitable for Conversion to Diesel Engine Fuel. J. Cleaner Prod. 2020, 246, No. 119066.  
(18) Kim, J. W.; Mun, T. Y.; Kim, J. O.; Kim, J. S. Air Gasification of Mixed Plastic Wastes Using a Two-Stage Gasifier for the Production of Producer Gas with Low Tar and a High Caloric Value. Fuel 2011, 90 (6), 2266-2272.  
(19) Kaydoul, M. N.; El Hassan, N. Thermodynamic Simulation of the Co-Gasification of Biomass and Plastic Waste for Hydrogen-Rich Syngas Production. Results Eng. 2022, 16, No. 100771.  
(20) Azargohar, R.; Nanda, S.; Borugadda, V. B.; Cheng, H.; Bond, T.; Karunakaran, C.; Dalai, A. K. Steam and Supercritical Water Gasification of Densified Canola Meal Fuel Pellets. Int. J. Hydrogen Energy 2022, 47 (100), 42013-42026.  
(21) Miandad, R.; Barakat, M. A.; Aburiazaiza, A. S.; Rehan, M.; Nizami, A. S. Catalytic Pyrolysis of Plastic Waste: A Review. Process Saf. Environ. Prot. 2016, 102, 822-838.  
(22) Supriyanto; Yltervo, P.; Richards, T. Gaseous Products from Primary Reactions of Fast Plastic Pyrolysis. J. Anal. Appl. Pyrolysis 2021, 158, No. 105248.  
(23) Shah, H. H.; Amin, M.; Iqbal, A.; Nadeem, I.; Kalin, M.; Soomar, A. M.; Galal, A. M. A Review on Gasification and Pyrolysis of Waste Plastics. Front. Chem. 2023, 10, No. 960894.  
(24) Ajorloo, M.; Ghodrat, M.; Scott, J.; Strezov, V. Modelling and Statistical Analysis of Plastic Biomass Mixture Co-Gasification. Energy 2022, 256, No. 124638.  
(25) Hlina, M.; Hrabovsky, M.; Kavka, T.; Konrad, M. Production of High Quality Syngas from Argon

## Page 14

Wastes Pyrolysis for Production of Hydrogen Fuel and Other Useful Commodities. Fuel 2023, 334, No. 126409.  
(28) Niu, M.; Huang, Y.; Jin, B.; Wang, X. Simulation of Syngas Production from Municipal Solid Waste Gasification in a Bubbling Fluidized Bed Using Aspen Plus. Ind. Eng. Chem. Res. 2013, 52 (42), 14768–14775.  
(29) Tan, K. Q.; Ahmad, M. A.; Oh, W. Da; Low, S. C. Valorization of Hazardous Plastic Wastes into Value-Added Resources by Catalytic Pyrolysis-Gasification: A Review of Techno-Economic Analysis. Renewable Sustainable Energy Rev. 2023, 182, No. 113346.  
(30) Al-Qadri, A. A.; Ahmed, U.; Jameel, A. G. A.; Ahmad, N.; Zahid, U.; Zein, S. H.; Naqvi, S. R. Process Design and Techno-Economic Analysis of Dual Hydrogen and Methanol Production from Plastics Using Energy Integrated System. Int. J. Hydrogen Energy 2023, 48 (29), 10797–10811.  
(31) Luz, F. C.; Rocha, M. H.; Lora, E. E. S.; Venturini, O. J.; Andrade, R. V.; Leme, M. M. V.; Del Olmo, O. A. Techno-Economic Analysis of Municipal Solid Waste Gasification for Electricity Generation in Brazil. Energy Convers. Manage. 2015, 103, 321–337.  
(32) Afzal, S.; Singh, A.; Nicholson, S. R.; Uekert, T.; DesVeaux, J. S.; Tan, E. C. D.; Dutta, A.; Carpenter, A. C.; Baldwin, R. M.; Beckham, G. T. Techno-Economic Analysis and Life Cycle Assessment of Mixed Plastic Waste Gasification for Production of Methanol and Hydrogen. Green Chem. 2023, 25, 5068–5085.  
(33) Wu, W.; Xu, H.; Shi, B.; Kuo, P. C. Techno-Economic Analysis of Plastic Wastes-Based Polygeneration Processes. Chem. Eng. Process.: Process Intensif. 2023, 184, No. 109297.  
(34) Yadav, G.; Singh, A.; Dutta, A.; Uekert, T.; DesVeaux, J. S.; Nicholson, S. R.; Tan, E. C. D.; Mukarakate, C.; Schaidle, J. A.; Wrasman, C. J.; Carpenter, A. C.; Baldwin, R. M.; Roman-Leshkov, Y.; Beckham, G. T. Techno-Economic Analysis and Life Cycle Assessment for Catalytic Fast Pyrolysis of Mixed Plastic Waste. Energy Environ. Sci. 2023, 16, 3638–3653.  
(35) Van-Dal, E. S.; Bouallou, C. Design and Simulation of a Methanol Production Plant from CO2 Hydrogenation. J. Cleaner Prod. 2013, 57, 38–45.  
(36) Nyári, J.; Izbassarov, D.; Toldy, Á. I.; Vuorinen, V.; Santasalo-Aarnio, A. Choice of the Kinetic Model Significantly Affects the Outcome of Techno-Economic Assessments of CO2-Based Methanol Synthesis. Energy Convers. Manage. 2022, 271, No. 116200.  
(37) Verma, R.; Vinoda, K. S.; Papireddy, M.; Gowda, A. N. S. Toxic Pollutants from Plastic Waste: A Review. Procedia Environ. Sci. 2016, 35, 701–708.  
(38) Heidari, M.; Garnak, P. P.; Dutta, A. The Valorization of Plastic via Thermal Means: Industrial Scale Combustion Methods. In Plastics to Energy: Fuel, Chemicals, and Sustainability Implications; William Andrew, 2019; pp 295–312.  
(39) Youcai, Z. Municipal Solid Waste Incineration Process and Generation of Bottom Ash and Fly Ash. In Pollution Control and Resource Recovery: Municipal Solid Wastes Incineration; Elsevier, 2017; pp 1–59.  
(40) Ohji, A.; Haraguchi, M. Steam Turbine Cycles and Cycle Design Optimization: The Rankine Cycle, Thermal Power Cycles, and IGCC Power Plants. In Advances in Steam Turbines for Modern Power Plants; Elsevier, 2017; pp 11–40.  
(41) Trindade, A. B.; Palacio, J. C. E.; González, A. M.; Rúa Orozco, D. J.; Lora, E. E. S.; Renó, M. L. G.; del Olmo, O. A. Advanced Exergy Analysis and Environmental Assessment of the Steam Cycle of an Incineration System of Municipal Solid Waste with Energy Recovery. Energy Convers. Manage. 2018, 157, 195–214.  
(42) Solheimslid, T.; Harneshaugh, H. K.; Lümmen, N. Calculation of First-Law and Second-Law-Efficiency of a Norwegian Combined Heat and Power Facility Driven by Municipal Waste Incineration-A Case Study. Energy Convers. Manage. 2015, 95, 149–159.  
(43) Huang, Y. W.; Chen, M. Q.; Li, Q. H.; Xing, W. A Critical Evaluation on Chemical Exergy and Its Correlation with High Heating Value for Single and Multi-Component Typical Plastic Wastes. Energy 2018, 156, 548–554.  
(44) Voss, R.; Lee, R. P.; Fröhling, M. Chemical Recycling of Plastic Waste: Comparative Evaluation of Environmental and Economic Performances of Gasification- and Incineration-Based Treatment for Lightweight Packaging Waste. Circ. Econ. Sustainability 2022, 2 (4), 1369–1398.  
(45) Zhao, X.; You, F. Waste Respirator Processing System for Public Health Protection and Climate Change Mitigation under COVID-19 Pandemic: Novel Process Design and Energy, Environmental, and Techno-Economic Perspectives. Appl. Energy 2021, 283, No. 116129.  
(46) Holmgren, K. M. Investment Cost Estimates for Gasification-Based Biofuel Production Systems, IVL-report B2221; IVL Swedish Environmental Research Institute, August 2015. https://www.ivl.se/download/18.694ca06171a1de984f72a45/1628413810159/FULLTEXT01.pdf (accessed 2023–09–18).  
(47) Phillips, S.; Aden, A.; Jechura, J.; Dayton, D.; Eggeman, T. Thermochemical Ethanol via Indirect Gasification and Mixed Alcohol Synthesis of Lignocellulosic Biomass; NREL/TP-510–41168; National Renewable Energy Laboratory, April 2007. https://www.nrel.gov/docs/fy07osti/41168.pdf (accessed 2023–09–21).  
(48) Shi, T.; Abdul Moktadir, M.; Ren, J.; Shen, W. Comparative Economic, Environmental and Exergy Analysis of Power Generation Technologies from the Waste Sludge Treatment. Energy Convers. Manage. 2023, 286, No. 117074.  
(49) International Renewable Energy Agency Innovation Outlook: Renewable Methanol; 2021. https://www.irena.org/publications/2021/Jan/Innovation-Outlook-Renewable-Methanol (accessed 2023–09–21).  
(50) Ahmadi, P. Modeling, Analysis and Optimization of Integrated Energy Systems for Multigeneration Purposes; Ph.D. Thesis, University of Ontario Institute of Technology: Ontario, Canada, 2013. https://ir.library.ontario techu.ca/bitstream/handle/10155/338/Ahmadi_Pouria.pdf?sequence=3&isAllowed=y (accessed 2023–09–21).  
(51) Maxwell, C. Cost Indices; https://toweringskills.com/financial-analysis/cost-indices/ (accessed 2023–09–21).  
(52) Kayfeci, M.; Keçebas, A.; Bayat, M. Hydrogen Production. In Solar Hydrogen Production: Processes; Systems and Technologies; Elsevier, 2019; pp 45–83.

