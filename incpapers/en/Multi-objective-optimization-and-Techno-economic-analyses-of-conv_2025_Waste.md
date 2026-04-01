## Page 1

Multi-objective optimization and Techno-economic analyses of conventional combustion and chemical looping combustion for a Municipal solid waste incineration plant in China

Huimin Liu<sup>a, *</sup>, Zhehao Jin<sup>b</sup>, Ruijuan Mei<sup>a</sup>, Min Li<sup>a</sup>

<sup>a</sup> School of Chemistry and Chemical Engineering, Southwest Petroleum University, Chengdu 610500, PR China  
<sup>b</sup> School of Chemical Engineering, Sichuan University, Chengdu 610065, PR China

ABSTRACT

Keywords:  
MSW management  
Carbon capture  
Conventional combustion  
Chemical looping combustion  
Multi-objective optimization

Municipal solid waste (MSW) incineration for power generation is an alternative to landfill treatment, adhering to WtE principles and circular economy. It generates significant pollutants. For instance, in conventional combustion (CC), the flue gas contains approximately 21.34 % carbon dioxide (CO₂), contributing to environmental pollution. With the push for carbon neutrality in China, CO₂ emissions play a vital role in electricity price determination. This study compares two MSW incineration methods: CC and chemical looping combustion (CLC) for CO₂ capture. Using the Non-dominated Sorting Genetic Algorithms (NSGA-II), multi-objective optimization is carried out with total capital investment (TCI) and energy efficiency (EE) as objectives. Comprehensive economic, financial, carbon footprint, and energy analyses are also conducted. The results show that CLC MSW incineration has a 23.41 % higher TCI than CC MSW incineration. However, it shortens the payback period by 5.91 years and captures 1,073,200 tonnes of CO₂ annually. The energy efficiency of CC MSW incineration is 23.64 %, while that of CLC MSW incineration is 14.36 %. The power generation rate of CC MSW incineration reaches 44,094 kW, compared to 29,562 kW for CLC MSW incineration. These results offer valuable references for local governments and investors when choosing the optimal construction method for MSW incineration facilities.

1. Introduction

Driven by urbanization, industrialization, and population growth, municipal solid waste (MSW) has become a global concern (Drall et al., 2025). Predictions indicate that the worldwide generation of MSW is expected to reach 3.4 × 10³ million tonnes in 2050. China, a developing country experiencing rapid urbanization and GDP growth, had 224.45 million tonnes of MSW by the end of 2022 (China, 2019). At present, the country mainly relies on sanitary landfills and incineration to treat MSW harmlessly (Teng et al., 2024). However, landfills have significant environmental drawbacks: large footprint, dust and leachate production, and noxious gas emissions (Paulillo et al., 2024). Additionally, landfills, unlike incineration, overlook MSW’s potential as a resource for energy conversion (Ge et al., 2023), material utilization, fuel production, and higher-value byproducts (Liu et al., 2022). Incineration, a direct MSW treatment method, generates electricity by converting waste heat while offering benefits like 90 % waste volume reduction and land conservation (Li, 2024). Incineration produces bottom ash and fly ash. Bottom ash has significant potential for use as low-strength aggregates in construction applications (Dou et al., 2017) and fly ash can function effectively as a mineral CO₂ sequestrator and supplementary cementitious material in concrete production (Bui Viet et al., 2020). However, owing to the potential presence of heavy metals, landfill disposal may still be necessary for these ashes in certain cases (Chan et al., 2018). Thus, over 65 % of MSW treatment employed incineration by 2025 and even 100 % in specific provinces, such as Zhejiang, Fujian and Chongqing by 2030 (Tang et al., 2023).

Despite its advantages, switching from landfill to incineration for power generation faces challenges. Effective waste management and classification are critical for MSW incineration power generation, since heating value significantly impacts the design of energy recovery systems (Rahman et al., 2024). Waste classification is challenging that it demands active public involvement and environmental advocacy to alter people’s disposal habits (Li et al., 2018). A review of MSW in eight eastern coastal Chinese provinces focused on its generation,

## Page 2

composition, and related methods. It shows these cities' MSW sorting measures set the stage for WtE incineration (Ding et al., 2021).

Low exergy efficiency poses another challenge for MSW combustion power plants. It leads to exergy destruction, reduces power-generation profitability, and deters investors. To address this issue, some studies conduct energy, exergy, and basic economic analyses to optimize the process. To boost carbon utilization, a SNG production system integrating MSW gasification, SOEC technology, and a methanation unit was proposed and analyzed which achieved the carbon conversion ratio of 98% and an efficiency of 67% (Pan et al., 2019). Optimizing heat recovery systems by using natural gas in combustion improve energy efficiency of 0.32%, exergy efficiency of 0.3% and net power generation of 2.87 MW (Aghapour Sabagh et al., 2023). A novel model of MSW incinerator combined nature gas, is to improve the heat efficiency of 36% (Carneiro and Gomes, 2019). A MSW-based IGCC poly-generation system that incorporates the co-production process of DME and MeOH, boosting net energy efficiency by 71.6% compared to the former system (Wu et al., 2021). Optimizing syngas purification reduces exergy loss. Novel alumina-supported nanostructured nickel catalysts and honeycomb-loaded regenerable Ni-Zn desulfurization sorbents were synthesized for the removal of impurities under high-temperature conditions which increased total syngas yield of 14% and improved cold gas efficiency of 12% (Chan et al., 2019). These studies have demonstrated the innovation of process and optimization of single factors, posing challenges for decision-makers in discerning viable comparative alternatives. The utilization of multi-objective optimization can effectively tackle several of the challenge. The application of exergo-economic optimization for a 30 tonnes/h MSW plant leads to an enhanced power generation efficiency by 0.65% and reduced payback period by 0.2 years (Haddadzade Hendo and Sanaye, 2024). Multi-objective optimization doesn't give a single best solution. Instead, it produces a set of non-dominated solutions called the Pareto front. This set shows the trade-offs between objectives and is used in this study's algorithmic multi-objective optimization for economic and environmental evaluation.

Moreover, the Chinese government implemented more stringent emission standards by integrating air pollutant emissions regulations in 2021 (Tang et al., 2023). The NEPS of China have issued guidelines on accounting and reporting GHG emissions from power generation facilities. These guidelines set specific carbon-emission requirements. Amid the drive for carbon neutrality, CO₂ emissions will significantly impact future electricity price setting (Fan et al., 2023). The carbon emission rights and voluntary carbon markets will be developed which will drive carbon prices up, influencing electricity pricing (Qiu et al., 2024). Power-generation combustion emits substantial CO₂ and other pollutants, causing environmental pollution despite some economic benefits. Facing stricter environmental regulations, an environmentally-friendly and cost-effective MSW incineration process is needed. Chemical Looping Combustion (CLC) can potentially become a cost-effective and efficient technology, greatly helping to lower atmospheric CO₂ levels. In CLC process, a metal oxide acts as an oxygen carrier (OC) in a dual fluidized bed system, enabling the eco-friendly production of CO₂ during fuel combustion (Sedighpour, 2024). Even ferric sludge has been explored as an OC for CLC of MSW syngas (Koh Yang et al., 2023). Therefore, combining CLC with the MSW incineration process makes CO₂ a valuable resource, and greatly reduces hazardous gas emissions. Knowing the carbon footprint of industrial products is crucial for managing GHG emissions wisely, which aids in taking effective steps to reduce such emissions (Yang et al., 2020).

The existing literature on waste incineration power plants modeling and optimization has covered MSW incineration plant process optimization, in-depth exergy analysis. This study focuses on designing MSW incineration plants for different regions, factoring in local CO₂ emission requirements. Specifically, a comprehensive assessment of the exergy efficiency and economic viability of both the CC process and CLC process is conducted. The findings will offer valuable references for government authorities and potential investors when choosing the construction mode of MSW incineration plants. Moreover, the study incorporates multi-objective optimization of total capital investment (TCI) and exergy efficiency (EE). Therefore, this study is grounded in the MSW conditions of Huizhou, Guangdong Province (Niu et al., 2013). It focuses on assessing the economic and exergy-efficiency feasibility of two MSW incineration plant schemes, offering several advantages detailed below: (1) ASPEN PLUS simulates combustion reactions of MSW's chemical constituents, reporting flue gas species and mass flow rates. This study thereby provides comprehensive insights into MSW composition, exhaust gas production, and heat capacity; (2) The NSGA-II algorithm conducts multi-objective optimization to find optimal parameters of

## Page 3

steam flow rate, pressure, high-pressure steam turbine outlet pressure, and split fraction. The result is then validated and compared with other published papers; (3) Given varying regional emission requirements, this study proposes two MSW incineration plant schemes: a conventional one and an integrated one using CLC. It compares the two on investment, payback period, power generation rate, and \(CO_2\) capture rate.

2. Methodology

2.1. Section modeling

2.1.1. Dry section

The dryer section consists of a dryer and a separator. In this study, the MSW consisted of 11.55% paper, 10.71% plastic, 23.95% leather products, 11.09% clothing, 0.75% wood products, 38% kitchen waste, 0.10% metal, and 3.85% sand, with a water content of 51.87% by mass (Niu et al., 2013). MSW at 25°C and 1 bar is fed into the dryer. Its moisture content drops from 51.87% to 31.87% as heated nitrogen dries it. Exhaust gases with volatilized moisture are separated. Then, the dried MSW enters the combustion section for decomposition and combustion.

The Peng-Robinson equation of state (PR-EOS) serves as a reliable approach to calculate thermodynamic and transfer properties (Smith et al., 2013). The NC Solid module (Haddadzade Hendo and Sanaye, 2024) is utilized for solid fuel feeding. The RStoic module is employed to simulate the dryer. To ensure mass conservation, the stoichiometric coefficient of water is determined as 0.0555084 due to the default molecular weight of nonconventional solid being set to 1 in Aspen.

2.1.2. Conventional combustion (CC) section

The combustion section is composed of a pyrolysis chamber and a combustion chamber. Dried MSW enters the pyrolysis chamber at 230°C and 1 bar. Substances are converted following the Calculator module's predetermined formula. Air, heated by the air heater (AH), mixes with pyrolysis products and enters the combustion chamber at 1350°C and 1 bar (Alobaid et al., 2018). After ash removal, combustion products exchange heat with the Rankine cycle's working fluid for power generation.

The RYield module simulates the pyrolysis chamber, and the Calculator module determines product selectivity (details in S1. of the supplement). The RGibbs module, based on phase and chemical equilibrium principles, simulates the combustion chamber by minimizing Gibbs free energy.

2.1.3. Chemical looping combustion (CLC) section

The conventional combustion process of MSW incineration involves a series of intricate flue gas purification modules, including an HCl absorber, an HF absorber, a sulfur absorber section, a \(CO_2\) absorber and stripper sections, as well as a meno-ethanolamine absorber and SCR reactor section (Haddadzade Hendo and Sanaye, 2024). This study proposes the CLC MSW incineration for the purpose of simplification. The CLC characterized by a two-stage combustion chamber is used for \(CO_2\) capture. The MSW as feedstock enters the fuel reactor (FR), the stream is further oxide by the OC and the outlet gas of FR mainly comprises 23.96% water and 71.52% \(CO_2\) which can be easily separated through heat recovery at a relatively high temperature. The reduced OC is immediately fed into the air reactor (AR) to complete the regeneration of OC and release enough heat to supply the required heat of FR. \(Fe_2O_3\) is used as the OC and the main reactions occurring in reactors are presented in S2. of supplement. The RGibbs module is used for FR and AR simulation.

2.1.4. Rankine cycle section

The Rankine cycle section, using water as the working fluid, recovers heat and generates power. To improve exergy efficiency, researchers often integrate an economizer, evaporator, and superheater into a single-stage cycle (Agbleze et al., 2024; Chen et al., 2024; Haddadzade Hendo and Sanaye, 2024). However, too many heat exchangers can prolong temperature stabilization during start-up, so the economizer and evaporator are combined. Water vaporizes in the high-pressure boiler (HPB), then is heated to 450°C in the high-pressure superheater (HPS). The high-pressure superheated steam enters the high-pressure steam turbine (HPT), with inlet and outlet pressures as optimization variables. After cooling in the high-pressure condenser (HPC) and repressurization to 41 bars, it's heated to 390°C in the low-pressure boiler (LPB) and superheater (LPS). The low-pressure superheated steam expands isentropically and exits at 7 bars. After cooling in the low-pressure condenser (LPC), water is added in the decanter (DEA), and it's repressurized by a high-pressure pump (HPP) for circulation.

The IDEAL property method is adopted to estimate the stream properties, while the HeatX module is utilized for simulating HPB, HPS, LPB, and LPS. Additionally, the Heater module is employed for simulating HPC and LPC processes, whereas pumps are used in conjunction with these modules. Lastly, the Expander module is applied to simulate HPT and LPT processes.

2.2. Process description

2.2.1. CC MSW incineration process

The conventional combustion process for MSW incineration, as illustrated in Fig. 1 (a), mainly includes three sections: the dryer section, the conventional combustion section and the Rankine cycle section. MSW is initially introduced into the incinerator, which comprises five hoppers positioned below the grate for ash collection. Within the first and second hoppers, moisture removal and pyrolysis take place, while volatile components are combusted above the third hopper. The char and residual solids are subsequently burned in conjunction with the fourth and fifth hoppers (Alobaid et al., 2018). The flue gas exchanges heat with the working fluid in the Rankine cycle section. Through heat exchangers, the temperature of water is progressively elevated. Eventually, the water reaches a state of superheated steam. After that, the superheated steam enters the HPT and LPT to generate electricity. Subsequently, the cooled flue gas is directed towards the flue gas cleaning system for treatment. The PFD of simulation is shown in S3. of the supplement.

2.2.2. CLC MSW incineration process

Compared with the CC process, the CLC process, as depicted in Fig. 1 (b), is utilized to reduce \(CO_2\) emissions. To enable a comprehensive comparative analysis, the feeding conditions for both the CC and CLC processes are kept consistent. The CLC process comprises three distinct sections: dryer section, CLC section and Rankine cycle section. The combustion of MSW is carried out in FR. The metal oxides based on nickel, copper, and iron have demonstrated remarkable reactivity and feasibility in CLC systems (Cho et al., 2006). For this study, an iron-based oxide with the highest reduction rate of fuel and minimal agglomeration was chosen as the most economical carrier. In the FR, the fuel gas derived from MSW undergoes reaction with \(Fe_2O_3\), resulting in oxidation to \(CO_2\) and water vapor while reducing \(Fe_2O_3\) to \(FeO\). Pure \(CO_2\) can be readily obtained through gas-liquid separation. The CLC process employs solid intermediates (a pair of \(Fe_2O_3/FeO\)) to physically separate the combustion process into two sub-reactions. Additionally, boiler components utilized in CLC processes are similar with CC processes. The PFD of simulation is shown in S4. of the supplement.

2.3. Economic evaluation

The cost of MSW incineration process consists of TCI and total operation cost (TOC). The TCI is categorized into equipment costs and a series of contributing factors. The initial investment cost for the processes is estimated using cost functions to facilitate economic calculations. The Cost Index Method (Eq. (1)) is used to update equipment cost.

## Page 4

Fig. 1. The schematic diagrams of (a) CC MSW incineration process, and (b) CLC MSW incineration.

\[
C_E = \frac{\text{CEPCl}_{2024}}{\text{CEPCl}_{\text{Ref}}} C_{\text{Ref}} \left( \frac{S}{S_{\text{Ref}}} \right)^x
\]

(1)

Where \( C_E \) and \( C_{\text{Ref}} \) are the cost of the new and reference equipment respectively; \( \text{CEPCl}_{2024} \) and \( \text{CEPCl}_{\text{Ref}} \) are the chemical engineering plant cost index in 2024 (\( \text{CEPCl} = 800.3 \)) and reference year respectively; \( S \) and \( S_{\text{Ref}} \) are the capacities of the new and reference equipment respectively; \( x \) is the scaling exponent for the equipment.

Table 1 presents the cost functions for the dryer, incinerator, gasifier, SR unit, boiler, HPT and LPT, pumps, cooling system, AR and FR units. The investment costs of mixers, valves and separators are deemed negligible due to their relatively smaller value (Zhang et al., 2018). After obtaining the cost of new equipment, diverse installation factors have been allocated to different equipment in S5. of supplement.

Contributions of 25%, 20%, 90%, and 10% are allocated to account for costs beyond the battery limit, site development and piping, total indirect expenses, as well as land and working capital. The total cost of equipment and associated factors constitutes the TCI, which can be converted into an annual cost by multiplying it with the capital recovery factor (CRF). Table 2.

\[
\text{CRF} = \frac{r(1 + r)^T}{(1 + r)^T - 1}
\]

(2)

\( r \) is the interest rate and \( T \) is the total operation years of the plant.

TOC primarily pertains to the expenditure on utility, for specific utility cost is shown in S6. of supplement.

The recovery of heat from furnaces enables steam turbines to

## Page 5

Table 1
Equipment cost functions.

| Equipment                  | Cost Function                                                                 | CECPI/Year | Footnote |
|----------------------------|-----------------------------------------------------------------------------|-------------|----------|
| Dryer (Garrett, 2012)     | 15960.15 × \(A_{Dryer,pe}^{0.45}\)                                 | 355.4/1989  | a        |
| Incinerator (Garrett, 2012)| 122.51 × \(Q_{in}^{0.48}\)                                 | 355.4/1989  | b        |
| Gasifier (Zhang et al., 2019)| 1600(m\(_{MSW}\))<sup>0.67</sup>                                 | 607.5/2019  | c        |
| SR (Sadeghi et al., 2015)| 16500 × \(\left(\frac{A}{100}\right)^{0.6}\)                             | 394.1/2000  | d        |
| Boiler (Sadeghi et al., 2015)| 16000 × \(\left(\frac{A}{100}\right)^{0.6}\)                             | 394.1/2000  | e        |
| HPT (Carneiro and Gomes, 2019)| 6.191 × \(10^6.5573 \times m_v - 115600 \times P_{in} - 3.743 \times 10^{-6} \times m_v^2 + 351.5 \times m_v \times P_{in} + 594.8 \times P_{in}^2\) | 567.3/2013  | f        |
| LPT (Carneiro and Gomes, 2019)| 3.165 × \(10^6 - 104800 \times m_v + 0.01636 \times P_{in}\) | 567.3/2013  | g        |
| Pump (Carneiro and Gomes, 2019)| 652893.28 × \(W^{0.48}\)                                 | 444.2/2004  | h        |
| Cooling (Garrett, 2012)| 2200.57 × \(Q_{cooling}^{0.69} \times F_{ref}\)                     | 355.4/1989  | i        |

a \(A_{Dryer,pe}\) is the peripheral area of the dryer \([m^2]\).
b \(Q_{in}\) is the heat duty to the incinerator.
c \(m_{MSW}\) is the mass flowrate of MSW \([kg/h]\).
d \(A\) is the area of the superheater \([m^2]\).
e \(A\) is the area of the boiler \([m^2]\).
f \(m_v\) is the mass flow rate of steam \([kg/s]\) and \(P\) in is the pressure of the steam into the turbine \([bar]\).
g \(m_v\) is the mass flow rate of steam \([kg/s]\) and \(P\) in is the pressure of the steam into the turbine \([bar]\).
h \(W\) is the net work of the pump \([kW]\).
i \(Q_{cooling}\) is the heat duty of the heater, \(F_{ref}\) is the refrigeration factor set as 1 in this study.

Table 2
Parameters of reference equipment (Li et al., 2020).

| Equipment | Size basis | \(S_{Ref}\) | x | \(C_{ref}\) (MUSD) | CEPCI/Year |
|-----------|------------|----------|----|-----------------|-------------|
| AR        | Air mass flow | 59.4 kg/s | 0.67 | 0.63            | 541.7/2016  |
| FR        | \(Fe_2O_3\) flow | 280.5 kg/s | 0.67 | 2.15            | 541.7/2016  |

generate a substantial amount of electricity, priced at \(113.2/MWh\) (Haddadzade Hendo and Sanaye, 2024). The income from power generation is expressed by Eq. (3).

\[
\text{Income}_{electricity} = W \times \text{workinghour} \times 113.2 \tag{3}
\]

\(W\) is the total power generation of the steam turbines, and \(workinghour\) is set as 8000 h in this study.

The commercialization of \(CO_2\) capture from flue gas can yield marketable products at a rate of \(\)51/tonne\(\) (Rennert et al., 2022). The income generated from the capture of carbon dioxide is expressed in Eq. (4).

\[
\text{Income}_{carbondioxide} = m \times \text{workinghour} \times 51 \tag{4}
\]

\(m\) is the mass flow rate of the carbon dioxide \([ton/h]\), and \(working-hour\) is set as 8000 h in this study.

2.4. Exergy evaluation

Exergy is the maximum useful work that can be obtained when a system comes into equilibrium with its environment through a process involving only heat transfer with the environment. It measures the system's potential to do useful work based on its deviation from the environmental state, taking into account both the system's properties and those of its surroundings. The measurement assesses the system's deviation from the environmental state and establishes the energy quality rather than quantity. Hence, the property of both the system and its surrounding environment is encompassed (Fan et al., 2016; Lazzaretto and Tsatsaronis, 2006). In a broader sense, exergy for a given system can be defined as follows:

\[
\text{Ex} = \text{Ex}_{stream} + \text{Ex}_{heat} + \text{Ex}_{ele} \tag{5}
\]

\(
\text{Ex}_{stream}, \text{Ex}_{heat}, \text{and} \text{Ex}_{ele} \text{ denote the stream, heat, and electricity exergy.}
\)
\[
\text{Ex}_{stream} = \text{Ex}_{physical} + \text{Ex}_{chemical} \tag{6}
\]

\(
\text{Ex}_{physical} \text{ and} \text{Ex}_{chemical} \text{ represent the physical and chemical exergy.}
\)
\[
\text{Ex}_{physical} = (H-H_0) - T_0(S-S_0) \tag{7}
\]

\(H\) and \(H_0\) represent the enthalpy flow in the feed state and standard state respectively; \(S\) and \(S_0\) denote the entropy flow in the feed state and standard state respectively; \(T_0\) denote the standard temperature.

\[
\text{Ex}_{chemical} = F(X_{0,L} \sum_{i=1}^{n} x_{0,i} \text{Ex}_{ch,i}^{0L} + X_{0,V} \sum_{i=1}^{n} y_{0,i} \text{Ex}_{ch,i}^{0V}) \tag{8}
\]

where \(F\) represents the molar flow rate of the feed stream, \(x_{0,L}\) and \(x_{0,V}\) denotes the liquid and vapor mole fractions, respectively; the mole fraction of component \(i\) in vapor and liquid phases are indicated by \(y_{0,i}\) and \(x_{0,i}\) respectively; the standard chemical exergy of component \(i\) in liquid and vapor phases are represented as \(ExOL\) ch, and \(ExOV\) ch, respectively.

\[
\text{Ex}_{heat} = Q(1 - \frac{T_0}{T}) \tag{9}
\]

where \(Q\) represents the heat duty of the heat exchanger. \(T\) and \(T_0\) represents the working and standard temperature.

\[
\text{Ex}_{ele} = \frac{W}{0.75} \tag{10}
\]

where \(W\) represents the network of the pump.

\[
\eta = \frac{\text{Ex}_{product}}{\text{Ex}_{in}} \tag{11}
\]

\(
\text{Ex}_{product} \text{ and} \text{Ex}_{in} \text{ represent the total exergy of the product and the total exergy of the exergy input to the system.}
\)

2.5. Optimization

2.5.1. Decision variables

MSW incineration has a long process and limited optimization scope. Therefore, when selecting decision variables, the focus is on the Rankine cycle section. The aforementioned processes comprise a two-stage Rankine cycle section that involves optimizing several parameters. However, prioritizing the optimization of parameters for the first-stage Rankine cycle section is crucial due to its superior energy recovery compared to the second stage. Therefore, we focus on optimizing the parameters of the first-stage Rankine cycle section. The integration of MSW incineration with CLC process requires significantly less air volume than CC MSW incineration, resulting in a narrower range for decision parameters. The CC MSW incineration and CLC MSW incineration consider four design variables, as presented in Table 3.

2.5.2. Objective functions

The optimization consider both the TCI and EE as objectives. The calculation equations are shown in Eqs. (13-14).

\[
\text{TCI} = \text{total equipment cost} + \text{outside battery limit} + \text{total indirect costs} +
\]

## Page 6

Table 3Range of decision variables.

| Decision variables | CC MSW incineration | CLC MSW incineration |
|---------------------|---------------------|---------------------|
| Mass flow rate of the circulating water [kg/h] | [325,000-375,000] | [160,000-240,000] |
| Water inlet pressure [bar] | [40-70] | [40-70] |
| HPT outlet pressure [bar] | [5-15] | [5-15] |
| Split fraction | [32,500-93,750] | [100,000-150,000] |

landing and working capital

\[\eta = \frac{\text{EX}_{\text{product}}}{\text{EX}_{\text{in}}}\] (12)

2.5.3. Optimization algorithms and platform

The nondominated sorting genetic algorithm (NSGA-II) is utilized for parameter optimization in this study. An interface is established between Python and Aspen Plus to facilitate the integration of these two platforms shown in S7. of supplement. Establishing interface between Python and Aspen Plus shows detailed implementation steps.

2.5.4. Noncomposable constrain

The temperature differential between the outlet of the hot stream and the inlet of the cold stream exceeds 20 K (Jin et al., 2024) and the purity of \( \text{CO}_2 \) in CLC MSW incineration more than 95 % set as the noncomposable constrains. To facilitate modeling, we set the high-pressure superheated stream at 450 °C and the low-pressure superheated stream at 390 °C.

3. Case study

3.1. Feed composition

The present study adopts CC and CLC as the reference for MSW incineration power plants, assessing their exergy efficiency, power generation capacity, investment cost, payback period, and \( \text{CO}_2 \) capture rate accordingly. The relevant data on MSW composition in China is acquired from reputable sources (Niu et al., 2013). The proximate analysis, ultimate analysis and high heating value (HHV) are shown in S8. of supplement.

The primary focus of this study lies in contrasting the disparities between CC MSW incineration and CLC MSW incineration. Consequently, the simulation of the flue gas purification unit in CC MSW incineration is excluded from consideration. Subsequently, the discussion centers on the property method and modules pertaining to key sections within the simulation.

3.2. Optimal parameters of CC MSW incineration process

Fig. 1 (a) illustrates the schematic diagram of the CC MSW incineration process. The process is optimized based on the selected targets of TCI and EE. The process description and optimization parameters are presented as follows. Additionally, the optimal results of decision variables are displayed in S9. of supplement, while the original and optimal parameters can be found in S10. and S11. of supplement.

Prior to entering the combustion chamber, the air undergoes heating to reach a temperature of 231.70°C. Subsequently, the combustion products pass through various boiler components including HPT and LPT, namely: HPS, HPB, HPC, LPP, LPB, LPS, DEA and HPP. MSW with a flow rate of 55.56 kg/s is combusted with 3 % excess oxygen to produce 90.28 kg/s of super-heated steam with the temperature of 450°C and the pressure of 43 bar. This superheated steam is then introduced into the HPT, and then approximately 19 % of steam from HPT enters into the HPC for condensation with the temperature of 166°C. The resulting condensate is pumped to the pressure of 41 bar before being directed towards the LPT where it generates the flow rate of 18.00 kg/s super-heated steam with the temperature of 390°C and pressure of 41 bar. Following, the superheated steam enters into the LPT and the steam from outlet of LPT mixes with the remaining 81 % of steam outlet from the HPT. The mixed steam flows into the LPC for condensation with the temperature of 165°C before being transferred to the DEA. After mixing with the supplying water in the deaerator, the water is introduced to the HPB under a pressure of 43 bar by HPP. Thus, the Rankine cycle is completed.

3.3. Optimal parameters of CLC MSW incineration process

The schematic diagram of the CC MSW incineration process is depicted in Fig. 1 (b). The process description and optimization parameters are presented in S9 of supplement, while the original parameters can be found in S8 of supplement.

Prior to entering the combustion chamber, the air undergoes pre-heating to achieve a temperature of 116.16°C. Subsequently, the resulting combustion products traverse through various boiler components including HPT and LPT, namely: HPS1, HPB1, HPS2, HPB2, HPC, LPP, LPB1, LPS1, LPB2, LPS2, DEA and HPP. The MSW, with a flow rate of 55.56 kg/s, undergoes combustion within the FR and the outlet stream of the AR to generate 44.44 kg/s of superheated steam at a temperature of 450°C and pressure of 70 bar. Subsequently, this superheated steam is introduced into the HPT, where approximately 43 % of it enters the HPC for condensation at a temperature of 166°C and is then pumped to a pressure of 41 bar. Following this, after exchanging heat with LPB1, LPB2, LPS1, and LPS2, the remaining superheated steam at a temperature of 390 °C enters the LPT while its outlet mixes with the remaining 57 % from the HPT. The mixed steam is directed into the LPC for condensation at a temperature of 165°C, prior to its transfer to the DEA. Subsequently, upon mixing with the supplied water in the deaerator, the resulting water is introduced into the HPB under a pressure of 70 bar by means of HPP.

4. Results and discussion

4.1. Model validation and results

To validate the reliability of the MSW incineration process, previous studies have been examined. The rationality of the proposed approach in terms of MSW composition, power generation rate, and exergy efficiency, as shown in Table 4, has been demonstrated. Conventional steam power plants in current WtE facilities are typically characterized by low exergy efficiency, with most cases ranging from 18 % to 25 % (Bianchi et al., 2014). The disparities in power generation rate and exergy efficiency arise from the diverse composition of MSW and variations in process parameters. As far as we are aware, the particular composition of MSW used in this study has not been documented before as the feedstock for MSW incineration plants. Nevertheless, the MSW composition utilized herein closely resembles that of Hendo and Sanaye (Haddadzade Hendo and Sanaye, 2024). The key difference lies in the temperature of the combustion chamber. The initial model of the combustion chamber (CC) MSW, as depicted in S12. of supplement, was established with a temperature of 1595°C. The resultant CC MSW power generation was 66,688 kW, exhibiting a variance of 1.23 % compared to their work. After conducting multi-objective optimization to balance TCI and EE, with consideration of more pollutants and high price of equipment by high combusting temperature, the combustion chamber temperature is decreased to 1350°C. Also, based on the optimizing results, the power generation rate reaches between 44,094 kW and 55,341 kW and the exergy efficiency range is from 23.64 % to 24.47 %.

4.2. Economic assessment

Fig. 2 showcases the multi-objectives optimization outcomes for the

## Page 7

Table 4 Model validation of this study with previous reported studies.

| Literature                  | Location | MSW composition | Mass flow rate (t/h) | Heat value | Power generation rate (kW) | Exergy efficiency (%) |
|-----------------------------|----------|-----------------|-------------------|------------|-------------------------|----------------------|
| Hendo and Sanave (2024)     | Tehran   | C, 42.70%v; H, 5.80%v; N, 1.90%v; S, 0.30%v; Cl, 12.60%v; O, 36.70%v | 30 | LHV, 5.38 MJ/kg | 10,128.2 | 26.36 |
| Jannelli and Minutillo (2007) | Italy   | C, 50.23%v; H, 4.37%v; N, 1.22%v; S, 0.76%v; Cl, 1.13%v; O, 28.48%v; Ash, 13.81 % | 12.53 | LHV, 10,480 | / |
| Chen et al. (2020)         | Eastern China | C, 21.97%v; H, 1.91%v; N, 0.50%v; S, 0.20%v; Cl, 0.30%v; O, 12.78%v; Ash, 41.75 % | 20.84 | LHV, 7 MJ/kg | 8,300 | 20.49 |
| Nawaz et al. (2020)       | Lahore   | C, 65.00%v; H, 22.00%v; N, 4.00%v; S, 1.00%v; Cl, 0.00%v; O, 6.00%v; Ash, 2.00 % | 0.083 | LHV, 350 | / |
| This study                 | Huizhou, Guangdong | C, 40.44%v; H, 4.75%v; N, 0.94%v; S, 1.72%v; Cl, 0.21%v; O, 21.13%v; Ash, 30.81 % | 200 | LHV, 44,094 | CC, 23.64 | CL, 14.36 |

CC and CLC methods in MSW incineration processes. Each data point on the graph represents a non-dominated solution within the Pareto front, highlighting the trade-off between TCI and EE.

In Fig. 2 (a), which pertains to the CC process, the y-axis depicts the TCI, with values spanning from \( \text{$\overline{3.04}$} \times 10^8 \) to \( \text{$\overline{3.15}$} \times 10^8 \). In contrast, Fig. 2 (b) for the CLC process shows a TCI range of \( \text{$\overline{3.75}$} \times 10^8 \) to \( \text{$\overline{4.09}$} \times 10^8 \). Evidently, the CLC process exhibits a significantly higher TCI range. The lowest TCI for \( \text{$\overline{3.75}$} \times 10^8 \) exceeds the highest TCI for \( \text{$\overline{3.15}$} \times 10^8 \). This disparity is mainly due to the additional equipment required in the CLC process. Equipment like the FR and AR for carbon capture, along with supplementary heat exchangers for enhanced heat recovery, contribute to the elevated capital costs.

Regarding the EE, the range for CC is \( 23.64\% - 24.47\% \), while that for CLC is \( 14.36\% - 18.80\% \). The CC process thus has a higher EE range. In the CLC process, the reactions occurring in both the FR and AR lead to substantial exergy destruction. Moreover, when CLC is integrated with MSW incineration, the air demand decreases. This reduction in air demand results in less heat input to the Rankine cycle section, causing a decline in power generation and ultimately lowering the exergy efficiency.

When observing the trends, as the TCI increases in the CC process, the EE also shows an upward trend, albeit a relatively minor one. This suggests that in the CC process, achieving a higher exergy efficiency typically necessitates more capital investment. For instance, the extra investment could be channeled into improving the heat recovery system or upgrading equipment, which would then enhance the exergy efficiency. Notably, compared to the CC process, for an equivalent increase in TCI, the CLC process experiences a more significant increase in EE. This implies that in the CLC process, additional investment can bring about relatively larger improvements in exergy efficiency. Although the CLC process starts with a lower base exergy efficiency, it has a greater potential for improvement with increased investment.

In this study's economic assessment, several basic assumptions are considered. The MSW incineration plant has a 2-year construction period and a 20-year concession period. Bank loans, which are 70% of total capital costs, have a 15-year term at an annual interest rate of 6.15%. Revenue is from power generation and high-purity \( \text{CO}_2 \) sales. Based on these assumptions, when comparing the CC and CLC incineration plant schemes, the solutions with the lowest TCI and lowest EE from Fig. 2 's optimal one as the baseline values for economic comparison.

The bottom ash and metal recycling has been omitted. A study conducted by Zhao et al. (Zhao et al., 2016) shows that for grate-based WtE plants, imported equipment costs range from \( \text{$\overline{3.73}$} \), \( \text{$\overline{3.50}$} \) – \( \text{$\overline{3.51}$} \), 500 per tonne, and domestic ones from \( \text{$\overline{4.89}$} \), \( \text{$\overline{4.90}$} \) – \( \text{$\overline{5.07}$} \), 500 per tonne. With a daily treatment capacity of 4,800 tonnes and imported equipment, the estimated total equipment cost is between \( \text{$\overline{3.21}$} \times 10^8 \) and \( \text{$\overline{3.57}$} \times 10^8 \). The calculated TCIs for CC and CLC MSW incineration are \( \text{$\overline{3.04}$} \times 10^8 \) and \( \text{$\overline{3.75}$} \times 10^8 \) respectively, which indirectly validates the cost functions.

Table 5's economic analysis covers multiple aspects, including the total equipment cost, outside battery limit expenses, site development and piping costs, total indirect costs, land and working capital needs, total capital investment, power generation rate, \( \text{CO}_2 \) capture rate, income generation potential, payback period estimation, and exergy efficiency.

Based on the economic parameters and simulated models described earlier, the operating cash flow statement and the profit and loss statement for both CC and CLC incineration are presented in S13. of the supplement.

Table 5 shows that the CLC incineration has a 23.41% higher total capital investment than CC incineration. Meanwhile, its exergy

![Fig. 2. The multi-objectives optimization of (a) CC MSW incineration process, and (b) CLC MSW incineration.](image-url)

## Page 8

Table 5 Summary of two schemes.

|          | Conventional | MSW incineration plant | MSW incineration plant integrated with CLC |
|----------|---------------|------------------------|-----------------------------------------------|
|          |               |                        |                                           |
| Total equipment cost ($) | 124,166,172 | 153,239,326          |                                           |
| Outside battery limit ($) | 31,041,543 | 38,309,831          |                                           |
| Site development and piping ($) | 24,833,234 | 30,647,865          |                                           |
| Total indirect costs ($) | 111,749,555 | 137,915,393          |                                           |
| Land and working capital ($) | 12,416,617 | 15,323,932          |                                           |
| Total capital investment ($) | 304,207,122 | 375,436,349          |                                           |
| Power generation rate (kW) | 44,094 | 29,562              |                                           |
| CO₂ capture rate (t/y) | / | 1,073,200 | 1,073,200 |                                           |
| Income ($/y) | 37,016,762 | 80,532,470          |                                           |
| Payback period (years) | 10.27 | 4.36               |                                           |
| Exergy efficiency (%) | 23.64 | 14.36              |                                           |

Assumptions for the economy assessment: loan ratio: 70%; loan annual interest rate: 6.15%; loan term: 15 years; concession period: 20 years; construction period: 2 years; income tax rate: 0% for 3 years, 50% for 5 years, 28% thereafter.

efficiency is 9.28% lower. However, CLC incineration excels in carbon capture. With a CO₂ capture rate of 1,073,200 t/y, it significantly reduces CO₂ emissions compared to CC incineration, which has no such capability. Despite the higher investment, CLC incineration has a much shorter payback period. The CC incineration's payback period is 10.27 years, while CLC incineration's is only 4.36 years, meaning it can generate returns faster in the long-run.

In regions with strict environmental regulations, CLC incineration provides a more sustainable and efficient waste-management option. It cuts CO₂ emissions and can earn extra revenue from selling captured CO₂. Its annual income of $8.05 × 10⁷ is higher than CC incineration's $3.70 × 10⁷. Overall, CLC incineration is a favorable approach considering both environmental and economic factors.

4.3. Carbon footprint and exergy analysis

MSW incineration is an energy-intensive process. Although it offers benefits like waste volume reduction and power generation, it also has implications for the environment, especially in terms of carbon emissions. This makes it essential to analyze its carbon footprint to assess its environmental impact comprehensively. Fig. 3 (a) and (c) illustrate the carbon footprint of CC MSW incineration and CLC MSW incineration processes respectively. In Fig. 3 (a), MSW is the primary sources of carbon elements. During the combustion process, the carbon in MSW reacts with oxygen (O₂) from the air. Ash, carbon dioxide (CO₂), and carbon monoxide (CO) are the main components of the emissions. However, the key drawbacks of the CC process is the lack of dedicated CO₂ capture technology. As a result, the flue gas contains a relatively high mass fraction of CO₂, specifically 21.34% in this case. This not only contributes to GHG emissions but also represents a missed opportunity for carbon utilization or sequestration.

In contrast, the CLC MSW incineration process depicted in Fig. 3 (c) offers a more sustainable approach to carbon management. In this process, the conversion of carbon elements in MSW to CO₂ and CO begins in the combustion section. Subsequently, in the FR, further oxidation occurs. The unique design of the CLC process, with the use of an OC, enables the separation of the combustion process into two sub-reactions. This reaction pathway allows for the efficient capture of CO₂. After the heat from the outlet stream of the FR is recovered through the Rankine cycle section, a high-purity CO₂ stream of 98.01 w% can be obtained through separation. This high-purity CO₂ can potentially be used for various applications, such as enhanced oil recovery or carbon sequestration, thereby reducing the overall carbon footprint of the MSW incineration process.

Fig. 3 (b) depicts the exergy flowchart of the CC MSW incineration process. In this process, the total exergy input to the system is composed of different components. Heat exergy contributes 6.8% to the total input of 119,067 kW, stream exergy including MSW and air makes up 93.12%, and electricity contributes a mere 0.08%. The MSW exergy mainly contains chemical exergy, which significantly influenced the multiple chemical reactions taking place during the incineration process. These reactions add complexity to the system, and the chemical exergy, has a much higher value compared to heat and electricity exergy. The exergy of the outlet stream is measured at 237,404 kW, while the electricity generated has an exergy of 44,094 kW. When considering the overall process, it achieves a total exergy efficiency of 23.64%. This efficiency value reflects how effectively the system converts the available exergy in the input streams into useful work and products.

Turning to the CLC MSW incineration process, its exergy flowchart is shown in Fig. 3 (d). Here, the total exergy input has a different distribution: 4.88% is heat exergy, 95.07% is MSW exergy, and 0.05% is electricity. The outlet stream's exergy is 119,642 kW, and the electricity output has an exergy of 29,562 kW. The overall exergy efficiency of this process is 14.36%, which is lower than that of the CC process.

Fig. 3. Carbon footprint of (a) CC MSW incineration process, (c) CLC MSW incineration process; exergy flowchart of (b) CC MSW incineration process, (d) CLC MSW incineration process.

## Page 9

The introduction of the OC in the CLC process has an impact on the exergy distribution and efficiency. The OC participates in additional reactions with the process stream. These extra reactions increase the complexity of the reaction network in CLC MSW incineration. As a consequence, the chemical exergy of the final product is reduced. Moreover, more exergy is destroyed within the reactor due to these reactions. Another factor affecting the performance is that the integration of CLC with MSW incineration reduces the amount of air required for combustion. This leads to a lower heat input to the Rankine cycle section. Since the Rankine cycle's power generation is closely related to the heat input, the reduction in heat input ultimately results in a decrease in power generation. This chain of events contributes to the lower exergy efficiency observed in the CLC MSW incineration process compared to the CC process.

4.4. Limitations

This study is based on several assumptions concerning cost estimates, interest rates, construction times, and other factors, which inherently impose certain limitations on the research.

When calculating TCI, cost functions rely on CEPCI. Although CEPCI aids in equipment cost estimation, it may not fully capture China's regional cost disparities, especially in labor, raw materials, and construction between coastal and inland areas. Moreover, the fixed scaling exponents (x) in these functions are simplistic, as they are affected by technological progress, economies of scale, and equipment-specific features in reality.

In this study, a fixed 6.15% annual interest rate for bank loans is assumed. In reality, though, interest rates fluctuate because of economic conditions, bank policies, and market dynamics. These fluctuations can alter borrowing costs and influence the economic viability of MSW incineration projects.

For modeling simplicity, the construction and concession periods are set at 2 and 20 years, respectively. In practice, MSW incineration plant construction may face delays from regulatory approvals, unforeseen geological issues, and supply-chain disruptions. A longer construction period raises pre-operation costs and can harm cash flow. Also, the concession period can change due to government policies, technological progress, and plant performance. If it's shorter than expected, the revenue may not cover the initial investment.

The economic analysis in this study assumes that profits stem only from electricity generation and \(CO_2\) sales, overlooking potential revenues from bottom ash utilization and metal recycling. As these recycling activities can be substantial income sources, their omission may lead to an underestimation of MSW incineration plants' economic performance. However, these assumptions are necessary to simplify intricate practical scenarios and facilitate a comparative analysis.

To analyze the impacts of the annual income tax rate, loan interest rate, electricity price and \(CO_2\) price on the financial evaluation, a sensitivity analysis is carried out in S14. of the supplement.

4.5. Pollutant generation potential analysis

Beyond the economic and environmental aspects, assessing the pollutant generation potential of the CC and CLC processes in MSW incineration is vital. In CC MSW incineration, besides \(CO_2\), pollutants such as \(SO_2\), \(NO_x\), and PM are produced. Sulfur in MSW forms \(SO_2\), and high-temperature combustion generates \(NO_x\). PM consists of unburned particles and ash. For CLC MSW incineration, its two-stage combustion and use of OC may reduce some pollutants. Lower air volume could decrease \(NO_x\) formation. However, the OC might release trace elements, creating new pollutants. OC regeneration in the AR may also produce emissions. In summary, while CLC excels in \(CO_2\) capture, its overall pollutant situation is complex. In areas with strict air quality rules, choosing between the two processes needs to consider all pollutants.

5. Conclusions

This study undertakes an in-depth exploration of two technical approaches for MSW incineration plants: the CC MSW incineration process and the CLC MSW incineration process. In the context of diverse regional emission requirements, the research findings serve as a valuable reference for government agencies and potential investors.

Multi-objective optimization for both schemes is carried out by the NSGA-II algorithm, with TCI and EE designated as the objective functions, aiming to obtain the Pareto-optimized solutions. From a minimum-investment perspective, the set of solutions featuring the lowest TCI and EE values is selected. It determines the optimal operating parameters, including the flowrate of circulating water (steam), the water inlet pressure, the HPT outlet pressure, and the split fraction.

A comprehensive economic and exergy analysis is performed. In the CC MSW incineration process, the heat generated from MSW combustion is mainly used for power generation. Conversely, the CLC MSW incineration process not only exploits the heat from the FR for power production but also captures the high-purity \(CO_2\) released at the exit of the FR.

The results of the economic and exergy analyses indicate notable differences between the two processes. The TCI for CC MSW incineration amounts to \(304,207,122\), while that for CLC MSW incineration reaches \(375,436,349\), representing a 23.41% increase in the latter. The exergy efficiency of CC MSW incineration stands at 23.64%, whereas for CLC MSW incineration, it drops to 14.36%, a decrease of 9.28%. In terms of power generation rate, CC MSW incineration can achieve 44,094 kW, compared to 29,562 kW for CLC MSW incineration. Nevertheless, the CLC process demonstrates superiority in carbon capture, with a \(CO_2\) capture rate of 1,073,200 t/y, which is non-existent in the CC process. Additionally, the payback period for CC MSW incineration is 10.27 years, while for CLC MSW incineration, it is shortened to 4.36 years, a reduction of 5.91 years.

The reliability of this study was corroborated by other studies in the section 4.1 Model Validation and Results. The CLC MSW incineration process provides an environmentally sustainable and economically viable solution for MSW treatment under strict environmental regulations. This solution can potentially be extended to the management of biomass and mixed plastic waste, offering new perspectives for waste management in related fields.

**CRediT authorship contribution statement**

**Huimin Liu:** Writing – original draft, Methodology, Conceptualization. **Zhehao Jin:** Validation, Methodology, Investigation, Data curation. **Ruijuan Mei:** Writing – review & editing, Investigation, Data curation. **Min Li:** Project administration.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Appendix A. Supplementary material**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2025.114834.

**Data availability**

Data will be made available on request.

## Page 10

References:

