## Page 1

Thermodynamic and economic evaluation of a novel waste-to-energy design incorporating anaerobic digestion and incineration

Heng Chen, Juan Li, Jun Liu, Tongyu Li, Gang Xu*, Wenyi Liu

Beijing Key Laboratory of Emission Surveillance and Control for Thermal Power Generation, North China Electric Power University, Beijing 102206, China

ABSTRACT

To synergistically exploit organic waste and municipal solid waste, a novel design combining anaerobic digestion and incineration for waste-to-energy has been developed. In the proposed scheme, organic waste and municipal solid waste are processed by anaerobic digestion and incineration respectively. The biogas harvested from anaerobic digestion is utilized by a gas turbine, and then the hot exhaust of the gas turbine is taken to enhance the steam cycle of the incineration plant via steam superheating, steam reheating, feedwater heating, and air preheating. Thus, high-efficiency waste-to-energy using two kinds of waste can be achieved with fewer costs. A case study was conducted to examine the feasibility of the hybrid system, and its parameters were determined by modeling and simulation. From the aspects of thermodynamics and economics, the performance of the proposed system was evaluated under various conditions and the efficiency-boosting mechanism was investigated as well. Through the system integration, the biogas-to-electricity efficiency can reach up to 48.49% with 29.42 MW net power generated from biogas at the design point, while the net power generated from municipal solid waste remains as 6.22 MW. The dynamic payback period of the biogas-based power project is only 3.49 years, and the net present value attains 125,188.54 k$. Besides, the hybrid system performs well when the biogas feed rate changes. Therefore, the suggested design is extremely suitable and promising.

1. Introduction

Enormous waste production has been triggered by the rapid expansion of urbanism and population, thereby the rational management of increasing amounts of waste has become a crucial social and environmental issue, especially in underdeveloped and developing countries [1]. Concerning environmental sustainability, appropriate measures for waste treatment are indispensable, which has drawn plenty of attention from the public, researchers, and governments [2]. The Waste Hierarchy that is recommended in the European Waste Framework Directive [3] may serve as a guideline for waste management. The optimum steps are (1) waste avoidance and (2) reuse of waste, and the third and fourth options are (3) waste recycling and (4) waste recovery (waste-to-energy, WTE). (5) Waste deposition is undoubtedly the last choice, causing the infiltration of toxic compounds into soil and unfiltered emissions due to the degradation of organic materials [2]. While proper separate collection and effective sorting systems are scarce, WTE is an excellent solution to tackle the producing/existing waste, which is a huge energy carrier.

WTE has the potential to control waste and convert waste into a significant resource for energy production, thereby many countries are spurred towards the extensive implementation of this fast-evolving approach [4]. WTE is the process of producing energy in the form of electricity and/or heat through the available treatment of waste, or the processing of waste into a fuel source. WTE is characterized by different technologies, referring to various types of waste. Several waste conversion methods are available for WTE, among which the three prime manners are thermal conversion (incineration, pyrolysis, gasification, etc.), biological conversion (anaerobic digestion, AD; composting; etc.), and landfilling with gas recovery [5].

As a core and mature WTE technology, incineration is currently exploited widely, which is recognized as a superior option for WTE when dealing with municipal solid waste (MSW), especially non-recyclable waste [6]. WTE incineration can dramatically reduce the quantity and volume of MSW, save land resources, reduce emissions of greenhouse gases, and contribute to power and/or heat [7]. In recent years, incineration has boomed worldwide to provide a valid solution for governments for alleviating the pressure on waste disposal and offering an alternative renewable and sustainable energy supply [8]. WTE incinerators are considered the most favorable substitutes to sanitary landfills, particularly for large and medium-sized cities where space for

* Corresponding author.
E-mail address: xgncepu@163.com (G. Xu).

https://doi.org/10.1016/j.enconman.2021.115083
Received 31 August 2021; Received in revised form 10 November 2021; Accepted 27 November 2021
Available online 9 December 2021
0196-8904/© 2021 Elsevier Ltd. All rights reserved.

## Page 2

landfills may be in shortage [9]. Incineration can recover energy from organic waste, but it cannot recoup the nutrient such as phosphorus and nitrogen involved in waste [10]. Besides, incineration is generally suitable for relatively dry carbonaceous waste, otherwise, a conspicuous amount of energy is lost during the initial feedstock drying or the discharge of flue gas [11].

Regarding the treatment of organic waste, AD is prominent biotechnology for bioenergy recovery, which can convert organic matter into biogas (mainly containing 50-70% \(\text{CH}_4\) and 20-40% \(\text{CO}_2\)) via anaerobic microorganisms under anaerobic conditions [11]. Hence, AD can markedly reduce the related environmental impacts especially global warming by trapping greenhouse gases that are aroused by the uncontrolled dumping of organic waste [12]. As one of the most effective and environment-friendly waste processing techniques, AD can not only treat the organic fraction of waste but also serve as a potential renewable energy source with the production of methane [13]. For completing AD reactions, complex organic substrates normally undergo hydrolysis, acidogenesis, acetogenesis, and methanogenesis [14]. The potentially economical sources for AD include various types of organic waste materials, such as animal waste, food waste, organic MSW, industrial waste, sewage sludge, and agricultural residues [15]. The products resulting from AD include biogas and organic fertilizers derived from digestate. Biogas can be exploited for multiple applications, for instance, generating heat and/or power on-site, using as vehicle fuel, incorporating into natural gas pipeline networks, and upgraded to compressed natural gas or liquefied natural gas for transportation once it is purified to above 97% [16]. At present, biogas-based power generation is the prime utilization method, and the most widely adopted power generation technologies for converting biogas into electricity are internal combustion engines, gas turbines, and fuel cells [17]. As AD is only suitable for the treatment of biodegradable organic waste, a hybrid technology recently has been developed in which AD is integrated with some other WTE processes [18].

It should be noted that incineration-based WTE is characterized by low efficiency in comparison with regular fossil-fueled power plants, which is caused by the coupled effects of economic and technical constraints (for example, small scale, restricted steam parameters, simple cycle configuration, and high stack loss) [19]. Therefore, a volume of work has been conducted on improving the performance of waste incineration power plants. Increasing the steam parameters (temperature and pressure) can directly enhance the power cycle of an incineration plant. To overcome high-temperature corrosion and boost the steam parameters, high-temperature phase change material can be employed to replace the conventional refractory bricks that are installed.

## Page 3

in the incineration chamber [20]. As the corrosivity of the flue gas varies significantly along the grate length, the flue gas from the grate can be divided into two fractions, and the low corrosive part is directed to a separate superheater for promoting the steam temperature [21]. Arranging radiant superheaters in the sections of a WTE boiler where the flue gas temperatures are very high can obtain higher steam temperatures as well [22]. The stack loss of a WTE incineration plant is usually enormous, thereby reducing the flow rate of the exhaust gas [23,24] or harvesting the waste heat of the exhaust gas [25,26] can improve the overall efficiency of the WTE process. In addition, integrating with other thermal systems is an effective approach to advance the performance of a WTE incineration plant. Several scholars have investigated the hybrid design of WTE and combined cycle (CC), where the saturated liquid from the deaerator (DEA) and the steam drum of the CC is taken to the economizer (ECO) and evaporator (EVA) of the WTE unit, subsequently, the saturated steam generated in the EVA of the WTE boiler is sent to the heat recovery steam generator (HRSG) of the CC wherein it is superheated and then fed into a steam turbine serving both the CC and WTE unit [27,28]. Mendecka et al. [29] developed a novel WTE scheme combined with a concentrating solar power system, and the steam parameters are improved by superheating the steam of the WTE boiler through the solar tower. As reported in the previous work [30,31], the integration of a WTE incineration unit and a coal-fired power plant was explored to enhance the energy utilization of MSW. In this scenario, the thermal energy obtained from the waste incineration products is injected into the steam cycle of the coal power plant, and the waste-to-electricity efficiency can be significantly promoted. Whereas, little research has been published on modifying incineration-based power generation by incorporating biogas utilization.

This prospective study was designed to develop a hybrid scheme where WTE is achieved by synergistically exploiting organic waste and normal MSW in the same system. According to the specific properties of organic waste and regular MSW, they are processed by AD and incineration respectively in the proposed design. The biogas yielded from AD is burned to drive a gas turbine, and the hot exhaust gas of the gas turbine is employed to heat the steam, feedwater, and air of the incineration plant. As consequence, the live steam parameters of the incineration plant can be broadly enhanced, meanwhile, steam reheating is realized. The performance of the steam Rankine cycle will be significantly improved and high WTE efficiency could be expected. Compared with a typical MSW incineration plant, the hybrid system was evaluated from the thermodynamic and economic aspects, and the benefits of the new concept were identified. The current work may provide valuable insights into the advancement of waste management and contribute to conducive technical suggestions for WTE incineration and AD-based power generation.

2. System description

2.1. 2.1. Reference MSW Incineration Plant

To introduce the proposed design and assess its performance, an existing MSW incineration plant located in Northern China has been selected for the case study. The basic configuration of the reference incineration plant is depicted in Fig. 1. This incineration plant chiefly consists of a WTE boiler, flue gas cleaning equipment, a steam turbine, and an electric generator (EG). An incinerator and an HRSG construct the WTE boiler that is highly adaptable to MSW with a great fluctuation

## Page 4

Table 1Properties of the MSW used by the reference MSW incineration plant (as received basis).  

<table>ItemValueProximate analysis (weight%)MoistureAshUltimate analysis (weight%)CarbonHydrogenOxygenNitrogenSulphurChlorineNet caloric value (MJ/kg)6.70</table>  

Table 2Main parameters of the reference MSW incineration plant.   

<table>ItemUnitValueMSW feed ratekg/s4.63Main steam (into turbine)Pressure3.83Temperature°CFlow ratekg/sExhaust steam (out of turbine)PressurekPaTemperature°CFlow ratekg/sFeedwater (into boiler)PressurekPaTemperature°CFlow ratekg/sBoiler efficiency%80.90Gross power productionMW7.32Net power productionMW6.22MSW-to-electricity efficiency (determined by Eq. (1))%20.05</table>  

Table 3Parameters of the heat regeneration system in the reference MSW incineration plant.   

<table>ItemDEA (RH1)RH2Extraction steam into RHPressure (MPa)0.26Temperature234.2(°C)Temperature of drain water out of RHFlow rate (kg/s)0.61-83.3Feedwater out of RHPressure (MPa)0.26Temperature129.2(°C)Flow rate (kg/s)10.58</table>  

Table 4Parameters of the air preheating system in the reference MSW incineration plant.   

<table>ItemPAH1PAH2SAH1SAH2Inlet steamPressure (MPa)1.374.851.37Temperature (°C)289.3262.1289.3Flow rate (kg/s)1.180.490.21Outlet condensatePressure (MPa)1.174.571.17Temperature (°C)159.7195.2161.0Flow rate (kg/s)1.670.490.30AirInlet temperature (°C)20.0170.020.0Outlet temperature (°C)170.0220.0170.0Flow rate (kg/s)18.7418.743.32Heat capacity (MW)2.840.960.500.17</table>  

both in composition and calorific value. MSW is fed into the incinerator and burned to form high- temperature flue gas, which afterwards flows through the EVA, superheater (SH), and ECO of the HRSG, meanwhile, thermal energy is transferred from the flue gas to the steam/feedwater. The superheated steam yielded in the WTE boiler is delivered to the steam turbine and expands for electricity generation. Nevertheless, there is no steam reheating and only two regenerative heaters (RHs) in the steam cycle.  

MSW includes everyday items that people use and then throw away, such as product packaging, grass clippings, furniture, clothing, bottles, food scraps, newspapers, appliances, and batteries [32]. Table 1 presents the proximate and ultimate analysis results of the MSW consumed by the reference incineration plant (at the design point). Principally due to the high moisture content, the net caloric value of the MSW is as low as 6.70 MJ/kg. The essential parameters of the reference incineration plant are listed in Tables 2 and 3, which were derived from the design data of this real plant. To prevent high- temperature corrosion in the WTE boiler, the steam parameters are quite limited, thereby the pressure and temperature of the live steam out of the boiler are only 4.00 MPa and 400.0 °C. Once 4.63 kg/s MSW is fed into the WTE boiler, 6.22 MW net power can be produced by this plant, but the MSW- to- electricity efficiency only attains 20.05%.  

\[\eta_{\mathrm{MSW,en}} = \frac{P_{\mathrm{MSW}}}{m_{\mathrm{MSW}}\times\mathrm{LHV}_{\mathrm{MSW}}} \quad (1)\]  

where \(\eta_{\mathrm{MSW,en}}\) is the MSW- to- electricity efficiency, \(\%\) . \(P_{\mathrm{MSW}}\) is the net power generated from MSW, kW; \(m_{\mathrm{MSW}}\) is the feed rate of MSW, kg/s; \(\mathrm{LHV}_{\mathrm{MSW}}\) is the lower heating value of MSW, kJ/kg.  

In addition, the combustion air needs to be preheated before the incinerator for promoting the theoretical combustion temperature of the fuel and maintaining the necessary furnace temperature [33]. The parameters of the air preheating system are presented in Table 4. Both the primary air heater (PAH) and secondary air heater (SAH) are composed of two heat exchangers. Via the heating of the extraction steam from the turbine and the saturated steam from the drum, the temperature of the primary air or secondary air is raised from 20.0 to 220.0 °C. Then the hot air is fed into the WTE boiler.  

### 2.2. Proposed design  

To simultaneously process organic waste and MSW in a cooperative, efficient, and economic manner, a hybrid design combining AD and incineration has been put forward. As depicted in Fig. 2, the AD- based power generation process is highly integrated with the original steam power cycle of the incineration plant. Organic waste is supplied to the digester and converted into biogas, which is then treated by the cleaning equipment for purification. The biogas holder is installed to temporarily store the clean biogas and regulate the consumption rate of the biogas. Once the biogas is utilized for power production, it is compressed into the combustion chamber and burned with the pressurized air. Subsequently, high- temperature flue gas is obtained and drives the gas turbine to yield power.  

The hot exhaust gas of the gas turbine is exploited to improve the steam power cycle of the incineration plant. While the exhaust gas leaves the gas turbine, it is divided into two streams. One stream is conveyed to heat the main steam from the WTE boiler in the Heat Exchanger 1 (HX1), thereby the temperature of the main steam can be markedly boosted. The other stream is delivered into the HX2 and is used to heat the steam out of the high- pressure turbine (HPT). Namely, the steam turbine is separated into two sections, HPT and low- pressure turbine (LPT), and steam reheating is accomplished via the assistant heating of the gas turbine's exhaust gas. Attributed to the promotion of the main steam parameters and the added steam reheating, the steam cycle of the incineration plant could be prominently enhanced. The two flue gas streams are merged when they depart from the HX1 and HX2.

## Page 5

Fig. 2. Diagram of the proposed WTE design incorporating AD and incineration.

## Page 6

Table 5Model validation based on the reference MSW incineration plant.

| Item                  | Design | Simulation | Relative error (%) |
|-----------------------|--------|------------|---------------------|
| MSW feed rate (kg/s)  | 4.63   | 4.63       | 0                  |
| Main steam (into turbine) |        |            |                     |
| Pressure (MPa)        | 3.83   | 3.83       | 0                  |
| Temperature (°C)      | 390.0  | 390.1      | +0.03              |
| Flow rate (kg/s)      | 10.00  | 10.00      | 0                  |
| Exhaust steam (out of turbine) |        |            |                     |
| Pressure (kPa)        | 5.51   | 5.51       | 0                  |
| Temperature (°C)      | 34.6   | 34.6       | 0                  |
| Flow rate (kg/s)      | 7.33   | 7.15       | -2.52              |
| Boiler efficiency (%)  | 80.90  | 80.82      | -0.10              |
| Net power production (MW) | 7.32   | 7.29       | -0.41              |
| MSW-to-electricity efficiency (%) | 20.05  | 19.97      | -0.40              |

Table 6Model validation based on the gas turbine subsystem in Reference [38].

| Item                  | Reference [38] | Simulation | Relative error (%) |
|-----------------------|----------------|------------|---------------------|
| Fuel type             | Natural gas   | Natural gas | /                  |
| Fuel consumption rate (kg/s) | 31.37       | 31.37      | 0.00              |
| Air inlet flow rate (kg/s) | 79.41       | 79.41      | 0.00              |
| Exhaust gas temperature (°C) | 543.00      | 540.77     | -0.41             |
| Exhaust gas flow rate (kg/s) | 81.11       | 80.97      | -0.18             |
| Isentropic efficiency of gas turbine (%) | 95.00      | 95.00      | 0.00              |
| Pressure ratio         | 14.00       | 14.00      | 0.00              |
| Gross power production (MW) | 24.50       | 24.59      | +0.37             |
| Gross efficiency (%)   | 33.60       | 33.72      | +0.36             |

Figure 3. Economic balance of the proposed AD-based power project.

Table 7Properties of the animal waste used for AD (as-received basis, weight%) [35].

| Item                  | Value |
|-----------------------|-------|
| Proximate analysis    | Moisture 45.04 ± 1.50 |
|                   | Total solid 55.04 ± 3.05 |
|                   | Volatile solid (fraction of total solid) 60.30 ± 2.50 |
|                   | Ash 19.15 ± 1.70 |
| Ultimate analysis     | Carbon 40.73 ± 1.20 |
|                   | Hydrogen 5.17 ± 0.75 |
|                   | Oxygen 31.47 ± 1.55 |
|                   | Nitrogen 2.87 ± 0.67 |
|                   | Sulphur 0.61 ± 0.07 |

Table 8Basic parameters of the AD subsystem in the hybrid system.

| Item                  | Value |
|-----------------------|-------|
| Feedstock into digester (mixture of animal waste and water) | Feed rate (kg/s) 115.55 |
|                       | Percentage of animal waste 18.53 |
|                       | (weight%) 10.00 |
|                       | Total solid (weight%) [36] 10.00 |
|                       | Density (kg/m³) 1040 |
|                       | Temperature (°C) [35] 55.0 |
|                       | Total volume (m³) 158,392 |
|                       | Volume of reserve gas (m³) 15,839 |
|                       | Volume for reactions (m³) 143,993 |
|                       | Average retention time (day) [37] 15 |
|                       | Volume of biogas holder (m³) 6,400 |

Table 9Geometrical and thermal parameters of the AD subsystem in the hybrid system.

| Item                  | Value |
|-----------------------|-------|
| Number of tanks        | 30    |
| Diameter of tank (m)  | 19.00 |
| Height of tank (m)  | 19.00 |
| Heat transfer coefficient of wall (W/(m²·°C)) [46] | 10.00 |
| Thermal conductivity of insulation (W/(m²·°C)) [47] | 2.00 |
| Thickness of insulation (mm) [47] | 30 |
| Thermal demand of cold feedstock (kW) | 16,929.25 |
| Heat loss of tanks (kW) | 2,143.48 |
| Heat loss of pipes (kW) | 107.18 |
| Heat obtained by the exhaust steam (kW) | 6,771.70 |
| Total thermal demand of digester (kW) | 19,179.90 |
| Inlet/outlet temperature of feedwater (°C) | 97.4/55.0 |
| Flow rate of feedwater into digester (kg/s) | 69.80 |
| Inlet/outlet temperature of exhaust steam (°C) | 34.6/34.6 |
| Flow rate of exhaust steam into digester (kg/s) | 6.00 |

Table 10Parameters of the biogas obtained from the AD process in the hybrid system (average values).

| Item                  | Raw biogas | After cleaning |
|-----------------------|------------|---------------|
| Temperature (°C)       | 55.0       | 20.0          |
| Flow rate (kg/s)      | 4.09       | 1.87          |
| Composition (volume%)  | Moisture   | 11.12        | 0.94          |
|                       | Methane   | 50.60        | 82.27         |
|                       | CO₂        | 36.17        | 16.11         |
|                       | Hydrogen   | 0.40         | 0.68          |
|                       | Hydrogen sulfide | 0.87 | 0.00 |
|                       | Ammonia    | 0.80         | 0.00          |
| Lower heating value (MJ/kg) | 15.39 | 32.44 |

Table 11Parameters of the gas turbine subsystem in the hybrid system.

| Item                  | Value |
|-----------------------|-------|
| Air into air compressor | Temperature (°C) 20.0 |
|                       | Flow rate (kg/s) 61.18 |
| Biogas into biogas compressor | Temperature (°C) 20.0 |
|                       | Flow rate (kg/s) 1.87 |
| Combustion chamber     | Inlet air temperature (°C) 396.8 |
|                       | Inlet biogas temperature (°C) 266.5 |
|                       | Pressure (MPa) 1.42 |
|                       | Outlet flue gas temperature (°C) 1,168.5 |
|                       | Temperature (°C) 561.0 |
|                       | Flow rate (kg/s) 63.05 |
| Pressure ratio         | 14.2 |
| Gross power production (MW) | 21.57 |

## Page 7

Table 12
Parameters of the HXs for heating the steam and feedwater of the incineration plant in the hybrid system.

| Item                  | HX1 | HX2 | HX3 | HX4 | HX5 | HX6 |
|-----------------------|-----|-----|-----|-----|-----|-----|
| Flue gas              | 561.0 | 561.0 | 405.8 | 355.5 | 266.9 | 246.9 |
|                       | 399.0 | 414.2 | 355.5 | 299.8 | 263.2 | 90.0 |
|                       | 34.74 | 28.31 | 63.05 | 63.05 | 63.05 | 63.05 |
| Inlet steam/feedwater  | 10.02 | 2.83 | 11.52 | 12.22 | 0.59 | 0.60 |
|                       | 391.5 | 394.2 | 270.7 | 160.1 | 97.4 | 34.7 |
|                       | 14.80 | 14.80 | 2.30 | 7.00 | 13.19 | 26.20 |
|                       | 9.82 | 2.63 | 11.52 | 11.52 | 0.59 | 0.59 |
|                       | 550.0 | 536.1 | 325.0 | 280.0 | 102.1 | 130.0 |
| Heat capacity (MW)    | 14.80 | 14.80 | 2.30 | 7.00 | 13.19 | 26.20 |
|                       | 4.74 | 3.53 | 3.86 | 0.26 | 10.50 |      |

Table 13
Parameters of the air preheating system of the incineration plant in the hybrid system.

| Item                  | PAH1 | PAH2 | PAH3 | SAH1 | SAH2 | SAH3 |
|-----------------------|------|------|------|------|------|------|
| Inlet hot fluid        | 0.10 | 1.01 | 0.10 | 0.10 | 1.01 | 0.10 |
|                       | 263.2 | 422.5 | 299.8 | 263.2 | 422.5 | 299.8 |
|                       | 51.05 | 0.82 | 53.05 | 12.00 | 0.07 | 10.00 |
|                       | 0.10 | 0.73 | 0.10 | 0.10 | 0.81 | 0.10 |
|                       | 246.1 | 166.9 | 266.6 | 250.3 | 171.1 | 268.6 |
|                       | 51.05 | 0.82 | 53.05 | 12.00 | 0.07 | 10.00 |
|                       | 20.0 | 70.0 | 120.0 | 20.0 | 70.0 | 120.0 |
|                       | 70.0 | 120.0 | 220.0 | 70.0 | 120.0 | 220.0 |
|                       | 18.74 | 18.74 | 18.74 | 3.32 | 3.32 | 3.32 |
| Heat capacity (MW)    | 0.94 | 0.95 | 1.91 | 0.17 | 0.17 | 0.34 |

Table 14
Parameters of the heating surface in the WTE boiler before and after the system integration.

| Item                  | Reference incineration plant | Hybrid system |
|-----------------------|-------------------------------|----------------|
|                       | EVA | SH | ECO | EVA | SH | ECO |
| Flue gas              | 18.36 | 18.36 | 18.36 | 18.36 | 18.36 | 18.36 |
|                       | 1,330.2/ 576.0 | 576.0/ 395.0 | 395.0/ 190.0 | 1,330.2/ 595.0 | 595.0/ 355.0 | 355.0/ 190.0 |
|                       | 14.80 | 14.80 | 12.50 | 14.80 | 7.80 |      |
|                       | 10.58 | 10.08 | 10.58 | 11.52 | 11.52 | 12.22 |
|                       | 4.85 | 4.85 | 5.88 | 11.52 | 11.52 | 12.22 |
|                       | 226.7/ 262.1 | 262.1/ 400.0 | 130.1/ 226.7 | 270.7/ 321.6 | 321.6/ 391.5 | 160.1/ 262.0 |
| LMTD (°C)            | 153.5 | 104.9 | 565.1 | 94.2 | 55.6 |      |
| Heat capacity (MW)    | 19.25 | 4.19 | 4.49 | 18.80 | 5.54 | 3.60 |

Thereafter, the flue gas passes through the HX3 and HX4, and transfers thermal energy to the feedwater fetched from the WTE boiler. A portion of the feedwater into the ECO is bypassed and sent to the HX4, wherein the feedwater is heated to nearly the saturated temperature. The feedwater leaving the HX3 is fed into the HX4 together with some feedwater drawn from the outlet of the ECO. The feedwater is converted into saturated steam in the HX3 and then brought into the drum and is further heated by the WTE boiler.

After the HX4, the flue gas is employed to warm the combustion air and low-temperature feedwater. While flowing across the PAH3 and SAH3, the flue gas heats the air that is then poured into the boiler furnace. Whereafter, the flue gas undergoes the cooling of the feedwater in the HX5, and the feedwater is preheated before the DEA. Regarding the air preheating system, the cold air is first warmed by the flue gas out of the HX5 in the PAH1 and SAH1. Finally, the flue gas energy is harvested by the feedwater that is bypassed from the RH2 inlet, and the flue gas is discharged through the stack of the incineration plant. Besides, the thermal demand of the digester is satisfied by the steam cycle of the incineration plant. Partial feedwater out of the RH2 and the exhaust steam of the steam turbine are taken to warm the digester and retain the reaction temperature.

By the means of integrating the AD-based power process and the MSW incineration power process, the biogas energy can be utilized progressively and efficiently, meanwhile, the steam cycle of the incineration plans is significantly advanced. As consequence, the favorable coupling relationship between the two WTE approaches is established and high overall efficiency can be achieved.

3. Methodology

3.1. System simulation

The incineration power generation process and biogas-based power generation process were modeled by software EBSILON Professional, which is an advanced modeling and simulation program for thermal systems and contains abundant libraries of material data and components [34]. The mirror model of a thermal system can be obtained by model building and data verification in EBSILON Professional. Based on physical equations, polynomials, and characteristic curves, the algorithm solutions together with the intelligent error analysis are capable of calculating the potential performance behavior and efficiency of a system under possible operating conditions. When establishing a model in EBSILON Professional, only a portion of the boundary parameters are necessary, and then the convergence calculation of the entire model can be implemented.

According to the design data of the reference incineration plant and relative literature, the models of the MSW incineration plant and the proposed hybrid system were constructed, as shown in Fig. A1. The reference incineration plant is real and has been operating since 2019 in Northern China. This incineration plant works stably, and its operational

## Page 8

Table 15 Energy performance of the hybrid system and reference incineration plant.

| Item                                      | Reference incineration plant | Hybrid system | Difference |
|--------------------------------------------|-------------------------------|---------------|-------------|
| MSW feed rate (kg/s)                        | 4.63                          | 4.63          | 0           |
| Biogas feed rate (kg/s)                     | /                             | 1.87          | /           |
| Main steam (into turbine)                   | Pressure (MPa)              | 3.83          | 9.40        | +5.57      |
|                                            | Temperature (°C)           | 390.0         | 540.0       | +150.0     |
|                                            | Flow rate (kg/s)           | 10.00         | 14.80       | +4.80      |
| Reheated steam (into turbine)              | Pressure (MPa)              | /             | 2.63         | /           |
|                                            | Temperature (°C)           | /             | 536.1        | /           |
|                                            | Flow rate (kg/s)           | /             | 14.80        | /           |
| Exhaust steam (out of turbine)            | Pressure (kPa)             | 55.10         | 55.10       | 0           |
|                                            | Temperature (°C)           | 34.6          | 34.6        | 0           |
|                                            | Flow rate (kg/s)           | 7.33          | 8.49        | +1.16      |
| Gross power production of incineration plant (MW) | 7.32 | 16.11 | 8.79 | - |
| Gross power production of gas turbine (MW) | / | 21.57 | / | - |
| Gross total power production (MW)        | 7.32 | 37.68 | +30.36 | - |
| Net total power production (MW)          | 6.22 | 35.64 | +29.42 | - |
| Net power generated from MSW (MW)        | 6.22 | 6.22 | 0 | - |
| Net power generated from biogas (MW)     | / | 29.42 | / | - |
| Total energy efficiency (%)              | 20.05 | 38.87 | +18.82 | - |
| Biogas-to-electricity efficiency (%)   | / | 48.49 | / | - |

Table 16 Energy performance comparison of the proposed system and biogas-based power systems in the literature.

| System                                      | Power cycle | Biogas-to-electricity efficiency |
|-----------------------------------------------|--------------|--------------------------------------|
| Reference [49]                                 | Gas turbine  | About 27–31%                          |
| Reference [50]                                | Internal combustion engine | 33% |
| Reference [47]                                | Internal combustion engine | 35% |
| Reference [51]                                | Gas turbine or internal combustion engine and organic Rankine cycle | 33.10–35.90% |
| Reference [52]                                | Gas turbine and organic Rankine cycle | 39.99%-41.83% |
| Reference [53]                                | Internal combustion engine and steam Rankine cycle | 43.81–44.95% |
| Current scheme                               | Gas turbine and steam Rankine cycle of MSW incineration plant | 48.49% |

data agrees well with the design values. The design data of the reference incineration plant, acquired from the owner of this plant, was adopted for modeling. The design data was originally derived by the related manufacturers, which was also verified by the design institute that was responsible for the project of this plant. Thus, the design data of the reference incineration plant is reliable and appropriate. The AD subsystem was designed according to the AD systems introduced in References [35–37]. Considering the demands of the hybrid system, the parameters of the AD subsystem were determined in the current study. The other parts of the hybrid system were modeled by EBSILON Professional. The basic parameters of the gas turbine subsystem were obtained from Reference [38]. The parameters of the heat exchangers were calculated based on energy and mass balances. The models were validated by comparing the simulation results to the design data of the incineration plant and the parameters of the gas turbine subsystem reported in Reference [38], as displayed in Tables 5 and 6. It is evident that the simulation results are almost identical with the fiducial values, thereby the developed models are accurate and reliable.

3.2. Thermodynamic evaluation method

The performance of the proposed hybrid system was evaluated and compared with that of the reference incineration plant. To identify the benefits resulting from the incorporation of the biogas-based power generation process, two assumptions are set for the incineration plant before and after the system integration: (1) The exhaust gas temperature of the WTE boiler is fixed; (2) The MSW feed rate and the net power generated from MSW are kept constant, thus the MSW-to-electricity efficiency remains identical [39,40]. Besides, the environmental temperature and pressure are assigned as 20.0 °C and 101.325 kPa, and the studied systems operate in a stable state.

In terms of energy measures, the total energy efficiency (η_{tot. en. %}) and biogas-to-electricity efficiency (η_{bg. en. %}) are formulated as follows.

\[
\eta_{tot. en.} = \frac{P_{tot}}{m_{MSW} \times LHV_{MSW} + m_{bg} \times LHV_{bg}}
\]

(2)

\[
\eta_{bg. en.} = \frac{P_{bg}}{m_{bg} \times LHV_{bg}}
\]

(3)

where \( P_{tot} \) is the net total power output, kW; \( m_{bg} \) is the feed rate of biogas, kg/s; \( LHV_{bg} \) is the lower heating value of biogas, kJ/kg; \( P_{bg} \) is the net power generated from biogas, kW, determined by Eq. (4).

\[
P_{bg} = P_{tot} - P_{MSW}
\]

## Page 9

where \( P_{MSW} \) is assumed to be invariable for the reference incineration plant and hybrid system.

As a measure of energy quality, exergy can be employed to evaluate, analyze and optimize thermal processes, which is capable of providing more realistic information than energy [41]. Exergy analysis includes more valuable data than energy analysis in the determination of exergy with particular focuses on the progression of energy conversion [42]. By identifying the sources and magnitude of irreversibility, exergy analysis can facilitate improving the efficiency of a system [43]. Hence, exergy analysis was performed on the studied systems to compensate for the drawbacks of energy analysis.

The exergy of MSW ( \( E_{X_{MSW}} \) , kW) is estimated as follows [30].

### (a) Reference incineration plant

### (b) Hybrid system

**Fig. 5.** Energy flows in the hybrid system and reference incineration plant.

## Page 10

Table 17  
Exergy analysis results of the hybrid system and reference incineration plant.  

| Item    | Reference incineration plant | Hybrid system |  
|---|---|---|  
|    | MW    | Ratio | MW    | Ratio |  
| Exergy input of MSW    | 32.77  | 100% | 32.77  | 100.00% |  
| Exergy input of biogas    | /    | /    | 62.91  | 191.99% |  
| Total exergy input    | 32.77  | 100% | 95.68  | 291.99% |  
| Exergy output of MSW (electricity) | 6.22  | 18.98% | 6.22  | 18.98% |  
| Exergy output of biogas (electricity) | /    | /    | 29.42  | 89.76% |  
| Total exergy output (electricity) | 6.22  | 18.98% | 35.64  | 108.74% |  

| Exergy losses    |    |    |    |    |  
| Incineration plant    | WTE boiler | 20.52 | 62.64% | 16.68 | 50.90% |  
|    | Air preheaters | 1.02 | 3.10% | 1.23 | 3.75% |  
|    | Steam turbine | 1.76 | 5.36% | 3.69 | 11.26% |  
|    | RHs    | 1.99 | 6.09% | 4.76 | 14.53% |  
|    | EG1    | 0.16 | 0.48% | 0.35 | 1.06% |  
|    | Auxiliary power | 1.10 | 3.35% | 1.10 | 3.35% |  
| Biogas-based power process | Gas turbine | /    | /    | 25.34 | 77.32% |  
|    | Digester    | /    | /    | 2.37 | 7.26% |  
|    | HX    | /    | /    | 2.68 | 8.20% |  
|    | EG2    | /    | /    | 0.90 | 2.74% |  
|    | Auxiliary power | /    | /    | 0.94 | 2.88% |  
| Total exergy loss    | 26.55  | 81.02% | 60.04 | 183.25% |  
| Exergy efficiency of biogas-to-electricity | /    | /    | 46.76% | /    |  
| Total exergy efficiency | 18.98% | /    | 37.24% | /    |  

\[
\begin{align*}
E_{X_{MSW}} &= m_{MSW} \times LHV_{MSW} \times (1.0064 + 0.1519 \times \frac{\omega_H}{\omega_C} + 0.0616 \times \frac{\omega_O}{\omega_C} \\
&\quad + 0.0429 \times \frac{\omega_N}{\omega_C})
\end{align*}
\tag{5}
\]

where \(\omega_H, \omega_C, \omega_O, \text{ and } \omega_N\) are the mass contents of hydrogen, carbon, oxygen, and nitrogen in MSW.  

Biogas is a mixture of various gases (such as \(\text{CH}_4, \text{H}_2, \text{etc.}\)), and its exergy \((E_{X_{bg}}, \text{kW})\) can be calculated as follows, irrespective of kinetic exergy and potential exergy [44].  

\[
E_{X_{bg}} = m_{bg} \times \sum \left[ n_i \times \left( \frac{e_{x_{i,ph}} + e_{x_{i,ch}} + RT_0 \times \ln \frac{n_i}{\sum n_i}} \right) \right]
\tag{6}
\]

where \(n_i\) is the molar yield of gas component \(i\), \(\text{kmol/kg}\); \(e_{x_{i,ph}}\) and \(e_{x_{i,ch}}\) are the specific physical exergy and standard-specific chemical exergy of gas component \(i\), \(\text{kJ/kmol}\); \(R\) is the universal gas constant, which is 8.314472 kJ/kmol K; \(T_0\) is the environmental temperature.  

Concerning a regular matter stream (such as gas, water, etc.), its specific physical exergy \((e_{x_{ms,ph}}, \text{kJ/kmol})\) is formulated as follows [44].  

\[
e_{x_{ms,ph}} = h - h_0 - T_0 \times (s - s_0)
\tag{7}
\]

where \(h\) and \(h_0\) are the specific enthalpies of the stream at the current state and environmental state, \(\text{kJ/kmol}\); \(T_0\) is the environmental temperature, \(K\); \(s\) and \(s_0\) are the specific entropies of the stream at the current state and environmental state, \(\text{kJ/kmol K}\).  

In the studied systems, the exergy balance of a component, subsystem, or system can be described as follows.  

\[
\sum E_{X_{in}} + \sum W_{in} = \sum E_{X_{out}} + \sum W_{out} + \sum E_{X_{des}}
\]

where \(\sum E_{X_{in}}\) and \(\sum E_{X_{out}}\) are the total exergy input and total exergy output, \(\text{kW}\); \(\sum W_{in}\) and \(\sum W_{out}\) are the total work input and total work output, \(\text{kW}\); \(\sum E_{X_{des}}\) is the total exergy destruction, \(\text{kW}\).  

The total exergy efficiency \((\eta_{ex, tot})\) and the exergy efficiency of biogas-to-electricity \((\eta_{ex, bg})\) have been defined as indicators for the exergy evaluation.  

\[
\eta_{ex, tot} = \frac{P_{tot}}{E_{X_{MSW}} + E_{X_{bg}}}
\]

\[
\eta_{ex, bg} = \frac{P_{bg}}{E_{X_{bg}}}
\]

where \(E_{X_{MSW}}\) and \(E_{X_{bg}}\) are the exergy inputs of MSW and biogas, \(\text{kW}\).  

### 3.3. Economic evaluation method  

Economic evaluation is a powerful tool to help users make the most of resources, decide between potential program options, and demonstrate the benefits of a program. The costs and rewards of a project can be compared by economic evaluation, providing a measurement of economic efficiency. In contrast with the reference incineration plant, the AD-based power process is added in the hybrid scheme, which brings extra costs and revenues. The costs and earnings of the incineration plant are assumed to keep unvaried after the integration, thereby the financial balance of the AD-based power process can be separately investigated to examine the economic feasibility of the proposed concept. As indicated in Fig. 3, the revenues of the project include not only the income of electricity selling but also the income of animal waste management. Appropriate indexes are necessary for the current economic evaluation.  

The dynamic payback period (DPP, year) and net present value (NPV, \$) have been selected to assess the economic performance of the novel design, which are expressed as Eqs. (11) and (12) [30]. The DPP is the period after which the capital invested can be recovered by the discounted net cash inflows from the project. The NPV is a formula used to determine the present value of an investment by the discounted sum of all net cash flows received from the project. Once the DPP becomes shorter and the NPV gets higher, the project emerges more feasible and profitable.  

\[
\sum_{y=1}^{DPP} \frac{C_{in} - C_{out}}{(1 + i_{dis})^y} = 0
\]

\[
\text{NPV} = \sum_{y=1}^{k} \frac{(C_{in} - C_{out})}{(1 + i_{dis})^y}
\]

where \(y\) is the year number in the project lifetime; \(C_{in}\) and \(C_{out}\) are the cash inflow and cash outflow in year \(y\), \$; \(i_{dis}\) is the discount rate; \(k\) is the project lifetime, year.  

### 4. Results and discussion  

#### 4.1. Parameters of proposed design  

In China, waste from farm animals is rapidly growing with the large increment in animal farming. The increased size of these farm operations and their geographical concentration creates large stock-piles of animal waste that is usually can only be disposed of seasonally. Animal waste, which is abundant in several large-scale farms near the reference MSW incineration plant, has been exploited for AD in the present hybrid scenario. The proposed solution could be conducive to tackling the issues of animal waste management for this region. Table 7 presents the average compositions of the treated animal waste that is acquired from cattle farms. Plentiful water is contained in the animal waste and the moisture content is

## Page 11

(a) Reference incineration plant

(b) Hybrid system

Fig. 6. Energy flows in the hybrid system and reference incineration plant.

## Page 12

changes in temperature. Based on the operating temperature, AD is divided into three different categories: psychophilic (∼20 °C), mesophilic (∼35 °C), and thermophilic (∼55 °C) [45]. To achieve a higher biogas production rate, the operating temperature has been chosen as 55.0 °C in the current research. Biogas is yielded continuously during the AD process, and the average retention time of the feedstock is 15 days. The total volume of the digester is 158,392 m³, 90% of which is used for reactions. Additionally, the biogas holder with a volume of 6400 m³ is assembled for regulating the biogas feed rate of the exploitation process.

As indicated in Table 9, 30 tanks are equipped for the AD subsystem, and the diameter and height of each tank are both 19.00 m. The insulation of 30 mm thickness is mounted around the tanks to reduce heat.

### Table 20
Capital costs of the added apparatuses in the hybrid system.

| Component                                      | Capital cost at present (2021, k$) |
|------------------------------------------------|-----------------------------------|
| Digester                                      | 4,586.11                           |
| Biogas cleaning equipment                        | 181.84                            |
| Storage tank                                    | 2,269.12                           |
| Air compressor                                | 2,154.46                           |
| Biogas compressor                             | 67.06                             |
| Gas turbine                                  | 5,073.70                           |
| Combustion chamber                            | 477.78                            |
| EG2                                         | 949.49                            |
| HX1                                         | 24.96                             |
| HX2                                         | 371.94                            |
| HX3                                         | 78.55                             |
| HX4                                         | 165.64                            |
| HX5                                         | 19.27                             |
| HX6                                         | 289.75                            |
| Sum                                          | 16,709.68                         |

### Table 18
Basic assumptions and data for the economic analysis.

| Item                                      | Value |
|--------------------------------------------|-------|
| Project lifetime (year) [61]                | 25    |
| Construction period (year) [61]            | 2     |
| Annual operating time (h) [61]              | 7200   |
| Operation and maintenance cost ($) [62]   | 10% of total capital cost |
| Discount rate (%) [61]                     | 12%    |
| Feed-in tariff ($/MWh) [63]                | 96.51  |
| Tipping fee ($/t) [61]                      | 10.39  |

### Table 19
Estimation methods for the capital costs of the apparatuses added/substituted in the hybrid system.

| Cost function method | Function ($) | Source |
|------------------------|--------------|--------|
| Digester                | 350000 × (V_DIG / 21000) 0.75 | [69] |
| Biogas cleaning equipment | 141 × e³ × (m_bg / 1956) 0.6 | [70] |
| Storage tank            | 48.904 × V_ta | [46] |
| Compressor              | 39.5 × m_ims × (p_out / p_in) × ln(p_out / p_in) | [71] |
| Gas turbine            | 0.9 × n_ccm / 479.3 × m_bg × p_out / p_in × [1 + e^(0.036 × T_out - 54)] | [72] |
| Combustion chamber      | 0.995 × n_GT / 46.08 × m_a × p_out / p_in × [1 + e^(0.018 × T_out - 26.4)] | [73] |
| EG                        | 60 × (W_ton) 0.95 | [30] |
| Pump                     | 3540 × (W_ton) 0.71 | [73] |
| Steam turbine           | 6000 × (W_ton) 0.71 | [73] |
| RH                        | 4.8306 - 0.8509 × log₁₀(A) + 0.3187 × (log₁₀(A))² | [30] |
| DEA                      | 6014 × (m_hv) 0.7 | [30] |

Scaling up method (formulated as Eq. (14))

| Component | Basic scale (m²) | Basic cost (k$) | Scaling factor | Source |
|----------|----------------|----------------|----------------|--------|
| HX1      | 500            | 45.84          | 0.68           | [30]  |
| HX2      | 500            | 42.36          | 0.68           |        |
| HX3      | 500            | 42.36          | 0.68           | [74]  |
| HX4      | 13,149         | 640            | 0.68           |        |
| HX5      | 13,149         | 640            | 0.68           |        |
| HX6      | 13,149         | 640            | 0.68           |        |
| CON      | 36,000         | 4,275.92       | 1              | [30]  |
| SH       | 500            | 45.84          | 0.68           |        |
| EVA      | 500            | 42.36          | 0.68           | [74]  |
| ECO      | 13,149         | 676.13         | 1              | [74]  |
| PAH      | 8,372          | 783.92         | 1              | [30]  |
| SAH      | 8,372          | 783.92         | 1              |        |
| PAH      | 353,949        | 6,240          | 0.68           | [74]  |
| SAH      | 353,949        | 6,240          | 0.68           |        |
| Stack     | 1,122 (kg/s)   | 10,645.25      | 1              | [30]  |

## Page 13

Table 21

Capital costs of the substituted apparatuses in the hybrid system and reference incineration plant.

| Component | Reference incineration plant (2021, k\\() | Hybrid system (2021, k\\() | Difference (k \) ) |
|-----------|----------------------------------------|-------------------------------|----------------------|
| EVA       | 87.98                                  | 83.97                         | +4.01               |
| SH        | 168.06                                  | 99.72                         | +68.33              |
| ECO       | 143.39                                  | 94.98                         | +48.41              |
| PAH       | 92.79                                  | 193.15                        | -100.35             |
| SAH       | 19.35                                  | 30.94                         | -11.59              |
| DEA       | 47.92                                  | 37.88                         | +10.04              |
| RH        | 5.50                                   | 5.15                          | +0.35               |
| CON       | 110.87                                 | 61.22                         | +49.65              |
| FWP       | 203.34                                  | 93.76                         | +109.58             |
| CP        | 78.49                                   | 8.40                          | +70.09              |
| Steam     | 7,010.72                               | 4,003.30                      | +3,007.42           |
| turbine   |                                        |                               |                      |
| EG1       | 719.44                                  | 339.93                        | +379.50             |
| Stack     | 933.27                                  | 210.45                        | +722.82             |
| Sum       | 9,621.11                                | 5,262.86                      | +4,358.26           |

Table 22

Economic performance of the AD-based power project.

| Item | Value |
|------|-------|
| Total capital cost (k\\() | 21,067.94 |
| Annual operation and maintenance cost (k\\() | 2,106.79 |
| Annual amount of treated animal waste (kt) | 554.84 |
| Net annual electricity supply (GWh) | 169.46 |
| Annual income due to animal waste management (k\\() | 5,764.79 |
| Annual income due to electricity supply (k\\() | 16,354.51 |
| Total annual income (k\\() | 22,119.30 |
| Dynamic payback period (year) | 3.49 |
| Net present value (k\\() | 125,188.54 |

losses. Considering the thermal energy involved in the feedstock and the heat losses of the tanks and pipes, the overall thermal demand of the digester is 19,179.90 kW. In the integrated design, the feedwater and exhaust steam of the incineration plant are fetched to warm the fermentation tanks and guarantee the operating temperature of the AD process. 69.80 kg/s feedwater is acquired from the RH2 outlet and cooled from 97.42 to 55.0 °C in the tanks. Meanwhile, 6.00 kg/s exhaust steam is condensed and releases latent heat in the digester.

The average parameters of the biogas harvested from the AD process are given in Table 10. Through fermentation, the majority of the chemical energy contained within the starting material is released by methanogenic bacteria as methane [48]. A mass of water and \( \text{CO}_2 \) exist in the raw biogas as well. To remove the corrosive and noxious gases and water in the raw biogas, cleaning equipment is implemented to treat the raw biogas. After cleaning, the hydrogen sulfide and ammonia in the biogas are completely eliminated, and the moisture content is dramatically decreased. Regarding the clean biogas, its methane content can reach 82.27% and the lower heating value attains 32.44 MJ/kg.

The clean biogas is first exploited via the gas turbine in the proposed design. Table 11 displays the elementary data of the gas turbine system. After compression, the biogas together with air is sent into the combustion chamber for burning at the pressure of 1.42 MPa. The generated flue gas of 1,168.5 °C drives the gas turbine and leaves at a temperature of 561.0 °C. Consequently, 21.57 MW gross power is yielded by the gas turbine.

The hot exhaust of the gas turbine is used to heat the steam, feedwater, and combustion air of the incineration plant in the integrated scheme, and the parameters of the relative heat exchangers (for heating steam and feedwater) are presented in Table 12. The high-temperature exhaust of 561.0 °C is divided into two fractions, which are delivered to the HX1 and HX2 respectively. The main steam out of the WTE boiler is further heated by the flue gas in the HX1 and its temperature is promoted from 391.49 to 550.00 °C. Besides, steam reheating is achieved in the new configuration, and the steam that left the HPT gains thermal energy from the flue gas in the HX2, thereby its temperature rises from 394.24 to 536.14 °C. After the HX1 and HX2, the two flue gas streams are merged and conveyed to the HX3 for producing saturated steam, while the flue gas temperature declines from 405.83 to 355.47 °C. When flowing across the HX4-6, the flue gas warms the feedwater of the incineration plant, and its temperature is eventually cooled to 90.00 °C. Via these HXs, a large portion of the thermal energy contained in the exhaust of the gas turbine is poured into the steam cycle of the incineration plant, hence, the power capacity of the steam cycle could be significantly enhanced.

The exhaust of the gas turbine is also employed to warm the combustion air of the incineration plant in the hybrid scheme. Table 13 lists the parameters of the air preheating system in the incineration plant after the integration. The air parameters at the inlet and outlet of the preheating system are maintained identical. The PAH1, PAH3, SAH1, and SAH3 utilize the flue gas to heat the air, and a total of 3.36 MW thermal energy is conveyed from the flue gas to the air, which can reduce the amount of steam used for air preheating. In addition, the PAH2 and SAH2 still exploit the fetched steam to warm the air.

Induced by the system integration, the parameters of the heating surface in the WTE boiler could be changed, as illustrated in Table 14. As the MSW consumption rate and inlet air parameters remain fixed, the combustion condition can be kept invariable in the incinerator. Furthermore, the flue gas parameters at the EVA inlet and ECO outlet are unaltered. After the system hybridization, less feedwater is sent into the ECO, but the inlet and outlet temperatures of the feedwater are increased. The inlet and outlet temperatures of the feedwater/steam in the EVA grow as well, and more feedwater needs to gain thermal energy in the EVA. 14.80 kg/s more steam is overheated in the SH, while the steam temperature into the SH gets higher but the steam temperature at the SH outlet dwindles. With the variations in the parameters of the flue gas and cold fluids that pass through the heating surface, the heat capacity of the ECO remarkably declines, meanwhile, the thermal demands of the EVA and SH rise.

4.2. Energy analysis

The energy performance of the integrated system was evaluated compared with that of the reference incineration plant, and the results are presented in Table 15. While the MSW feed rate is unaltered, 1.87 kg/s biogas is consumed by the hybrid system. Attributed to the assistant heating of the hot exhaust from the gas turbine in the new scheme, the pressure and temperature of the main steam are significantly improved, and its flow rate grows as well. Furthermore, steam reheating is realized and the reheated steam temperature attains 536.1 °C. Whereas, the pressure and temperature of the exhaust steam are unchanged. With the waste heat recovery of the gas turbine's exhaust via the steam cycle of the incineration plant, an increment of 8.79 MW is aroused in the gross power output of the incineration plant. 21.57 MW gross power is yielded from the gas turbine, thereby the gross total power production increases by 30.36 MW due to the hybridization. Considering the variation of the auxiliary power consumption, the net total power output is enhanced from 6.22 MW to 35.64 MW. Once the net power generated from MSW is maintained as 6.22 MW, the net power generated from biogas is determined to be 29.42 MW. Induced by the proposed design, the overall energy efficiency is boosted from 20.05% to 38.87%, and the biogas-to-electricity efficiency can achieve up to 48.49%.

For clarifying the advancement of the proposed concept, a comparison was conducted on the performance of the current system and those in literature, as illustrated in Table 16. In the previous research, biogas can be exploited for power production via gas turbines, internal combustion engines, gas turbine-based combined cycles, or internal combustion engine-based combined cycles. When adopting these approaches, the biogas-to-electricity efficiency ranges between approximately 27-45%. Due to the application of the present

## Page 14

configuration, the biogas-to-electricity efficiency is dramatically improved and attains 48.49%, which is well above those reported in the mentioned literature. Therefore, the novel concept emerges to be superior and progressive from the viewpoint of energy performance.

As the hot exhaust of the gas turbine is exploited for superheating and reheating the working steam of the incineration plant in the hybrid scheme, the steam cycle of the incineration plant is distinctly modified. To identify the benefits of the steam cycle reformation, the steam cycles of the reference incineration plant and hybrid system were idealized based on several assumptions: (1) The thermodynamic processes in the steam turbine are considered reversible and adiabatic; (2) The regenerative heating process and pump power consumption are neglected; (3) The working fluid out of the steam turbine is regarded as saturated steam; (4) The cycles operate stably without heat losses to the surroundings; (5) The pressure drops and friction losses in pipes and other components are irrespective [54]. Besides, the efficiency of an ideal Rankine cycle \((\eta_{i,cyc})\), which is the highest efficiency attainable in practice with a straight condensing cycle, can be calculated as follows [54].

\[\eta_{id,cyc} = \frac{W_{id,cyc}}{Q_{id,cyc}} \quad (13)\]

where \(W_{id,cyc}\) is the work output of the ideal Rankine cycle, \(kW\); \(Q_{id,cyc}\) is the energy input of the ideal Rankine cycle, \(kW\).

Fig. 4 illustrates the ideal Rankine cycles of the studied systems. Regarding the reference incineration plant, the steam cycle works following the path 1-2-3-4, and the cycle efficiency is only 36.92%. When adopting the integration, the parameters of the main steam are promoted and steam reheating is implemented. Two heating processes (path 1-4 and path 3'-4') exist in the ideal cycle of the new system, and the temperatures of both the main steam and reheated steam are much higher than that of the original main steam temperature. Accordingly, two expanding processes (path 2'-3' and path 4'-5) are accomplished in the steam turbine, which occur after the two heating processes respectively. Via finishing the path 1-2'-3'-4'-5-4 in the hybrid scheme, a high cycle efficiency of 49.55% can be realized, which is well above that of the reference incineration plant. Additionally, the exhaust steam dryness of the steam turbine is promoted because of the steam reheating, facilitating the working and safety of the steam turbine.

To reveal the mechanism of performance enhancement caused by the proposal, the detailed energy flows in the hybrid system and reference incineration plant were investigated, as displayed in Fig. 5. Attributed to the incorporation of the biogas power process and incineration power process, a lot more energy flows emerge in the integrated scheme. The energy input of MSW (deemed as 100%) remains identical in the two systems, while 60.67 MW energy contained in the biogas is fed into the system after the integration. 22.47 MW energy of the biogas is converted into work through the gas turbine, 20.63 MW of which is eventually exported as net power. Furthermore, 38.59 MW energy is involved in the hot exhaust of the gas turbine and employed for heating the steam, feedwater, and combustion air of the incineration plant. Via the HXs and air preheaters, 32.68 MW energy of the exhaust gas is recovered and poured into the steam cycle of the incineration plant. With the boosting of the extra energy from the gas turbine's exhaust, the net power production of the incineration plant is improved from 6.22 MW to 15.01 MW. As compared to the reference incineration plant, the hybrid system can yield 29.42 MW more net power, which can be categorized as the production from biogas with a conversion efficiency of 48.49%.

4.3. Energy Analysis

Although the magnitudes of the energy rates that occur in the form of heat, mass, and work can be determined by energy analysis, the decreasing direction of the energy quality and the state variation because of entropy production need to be explored by energy analysis [55]. Energy is defined as the maximum amount of useful work that can be obtained in a process bringing the system into equilibrium with the environment [56]. Energy analysis can examine the irreversible generation of entropy, thereby it is qualified to identify both the maximum performance and the inefficiencies of a system and its components [57]. Table 17 details the energy analysis results of the hybrid system and reference incineration plant. The energy flows emerging in the studied systems are also drawn, as displayed in Fig. 6. The energy input of MSW, which is regarded as the basis value (100%), remains invariable in the two systems. Induced by the biogas exploitation, 62.91 MW (191.99%) extra energy is fed into the hybrid system. Furthermore, the energy losses of the incineration plant change a lot after the integration. As less feedwater/steam absorbs heat in the WTE boiler, the energy loss occurred in the boiler declines. While the exhaust of the gas turbine assists in the combustion air preheating, the overall energy loss of the air preheaters grows slightly. More steam is poured into the steam cycle of the incineration plant and contributes to extra power in the integrated scheme, thus, larger energy losses are observed in the steam turbine, RHs, and EG1. Once the auxiliary power is deemed as unaltered, the total energy loss of the incineration plant rises by 1.26 MW (3.84%) after the hybridization. Concerning the added biogas-based power process, most energy loss takes place in the gas turbine (25.34 MW), accounting for 77.32% of the overall energy loss of this process (32.23 MW). Attributed to the new design, the total energy loss of the system is raised by 33.49 MW, meanwhile, an increment of 29.42 MW (89.76%) is aroused in the global energy output (electricity), which is assigned to the biogas-based power production. Consequently, the biogas-to-electricity efficiency can achieve 46.76%, and the total energy efficiency is promoted from 18.98% to 37.24%. From the perspective of the second thermodynamic law, the energy conversion of the whole WTE process has been significantly enhanced and the related energy utilization becomes more rational and substantial.

4.3. Sensitivity analysis

During the operation of the hybrid system, the MSW consumption rate can normally be guaranteed relatively constant, however, the biogas supply may be insufficient sometimes. The biogas production rate of the AD subsystem is usually unstable, which is easily affected by the feedstock properties, reaction temperature, reaction components, surroundings, etc. [58-60] Although the biogas feed rate to the gas turbine subsystem can be stabilized by the biogas holder, the feed rate could be far below the design value. Hence, the performance of the hybrid system was examined when the biogas feed rate changes. As shown in Fig. 7, both the net power generated from biogas and biogas-to-electricity efficiency declines with the drop of the biogas feed rate. While the biogas feed rate dwindles from the design value (1.87 kg/s) to 40% of the design value, the net power production of biogas dramatically decreases from 35.64 MW to 19.09 MW, whereas, the biogas-to-electricity efficiency only falls from 48.49% to 44.83%. It appears that the biogas can be converted into electricity by the hybrid design with relatively high efficiency even when the biogas supply is low.

4.4. Economic analysis

The basic information for the economic study is illustrated in Table 18. The project lifetime is assigned as 25 years, which includes 2 years for construction and 23 years for commercial operation. Capital investments are requisite in plant construction. During the commercial period, the operation and maintenance cost in each year is estimated as 10% of the total capital cost, and earnings can be gained by waste management and electricity production. Concerning the electricity generated from biogas, its price is set as 96.51 $/MWh when selling to the main grid. The AD-based power project is meant to treat the animal waste of the local farms, and the tipping fee is chosen as 10.39 $/t.

Due to the incorporation of the AD-based power process in the new system, a few additional components are assembled, meanwhile, some components of the incineration plant need to be replaced. The overall

## Page 15

capital cost of the incineration plant is assumed to maintain fixed, thereby the costs of the newly added and substituted apparatuses are considered as the capital investments of the AD-based power project using the hybrid design. The capital costs of the added and substituted components can be estimated by the empirical formulas or the scaling up method, as detailed in Table 19. During the economic evaluation of different components, various methods (for instance, scaling up method, cost functions, unit prices, etc.) from many sources could be used to estimate the costs of the components. The estimation results may be very different when using the methods from diverse sources. It is difficult to validate the estimation results, because the real prices usually are not available or accurate. Normally, once the refereed sources are reliable literature, the evaluation methods are unnecessary to be verified and error bars are not provided [64-66]. Besides, the chemical engineering plant cost index (CEPCI) has been applied to consider the variations of each capital cost over time, and each cost was re-estimated by Eq. (15) [67]. The CEPCI was chosen from Reference [68].

\[
CC_{\text{cur}} = CC_{\text{ref}} \times \left(\frac{S_{\text{cur}}}{S_{\text{ref}}}\right)^f
\]  

(14)

where \(CC_{\text{cur}}\) and \(CC_{\text{ref}}\) are the capital cost of the current apparatus and the reference capital cost, \(S_{\text{cur}}\) and \(S_{\text{ref}}\) are the scale parameter of the current apparatus and the reference scale parameter; \(f\) is the scale factor.

\[
CC_2 = CC_1 \times \left(\frac{CEPCI_2}{CEPCI_1}\right)
\]  

(15)

where \(CC_1\) and \(CC_2\) are the capital costs in the past period and at present (2021), \(S_1\) CEPCI\(_1\) and CEPCI\(_2\) are the CEPCI\(_1\)s in the past period and at present (2021).

Using the above methods, the capital costs of the added/substituted apparatuses were derived, as listed in Tables 20 and 21. Among the added components, the digester and gas turbine need the major capital costs (4,586.11 k\$ and 5,073.70 k\$), respectively. Once employing all the new equipment, 16,709.68 k\$ is imperative for the relative purchasing and installation. Several components of the incineration plant (for instance, the heating surface of the WTE boiler, air preheaters, RHs, etc.) are supposed to be replaced for the hybrid design, which leads to extra capital costs of 4,358.26 k\$ . Hence, a total initial investment of 21,067.94 k\$ is required for the AD-based power project.

The economic performance of the AD-based power project was assessed via the method mentioned in Section 3.3, and the results are presented in Table 22. Once the overall capital investment of the project is 21,067.94 k\$, 2,106.79 k\$ is consumed for the operation and maintenance of the plant in one year. During the commercial period of the project, 554.84 kt animal waste can be annually treated by the AD process, which brings an income of 5,764.79 k\$. Furthermore, an annual electricity supply of 169.46 GWh can be contributed by the AD-based power process, and the relative earning attains 16,354.51 k\$. 22,119.30 k\$ can be gained in a commercial year. Considering the cash inflows and outflows of the AD-based power project, the dynamic payback period is only 3.49 years. In a lifespan of 25 years, a net present value of 125,188.54 k\$ could be expected. Hence, the novel concept is extremely suitable from the economic aspect.

5. Conclusions

To synergistically and efficiently convert organic waste and MSW into energy, a novel design combining AD and incineration has been developed. In the hybrid system, the biogas obtained from AD is first exploited by the gas turbine for power production, and then the hot exhaust of the gas turbine is taken to heat the steam, feedwater, and combustion air of the incineration plant. Consequently, the steam cycle of the incineration plant is improved and the overall performance of the WTE process is promoted. The new design was investigated by thermodynamic analysis and economic analysis. Several conclusions emerge from the results.

(1) While the MSW feed rate and the net power generated MSW (6.22 MW) are maintained fixed, the suggested concept can contribute to 29.42 MW additional net power, which is regarded as the biogas-based power production. Thus, the overall energy efficiency is boosted from 20.05% to 38.87%, and the biogas-to-electricity efficiency achievable is as high as 48.49%. Besides, the hybrid system performs well under various biogas consumption rates.

(2) Due to the assistant heating of the exhaust from the gas turbine in the hybrid scheme, the steam cycle of the incineration plant is drastically enhanced. The temperature and pressure of the main steam are remarkably boosted and extra steam reheating is accomplished. The ideal efficiency of the steam cycle in the incineration plant is increased from 36.92% to 49.55%.

(3) The recommended integration leads to 62.91 MW extra energy input and 32.23 MW additional exergy loss in the system, while an increment of 29.42 MW is realized in the overall exergy output. Because of the fuller exploitation of the input energy, the total exergy efficiency grows by 18.26 percentage points and the exergy efficiency of the biogas-based power process attains up to 46.76%.

(4) With the annual animal waste treatment amount of 554.84 kt and the annual power supply of 169.46 GWh, 22,119.30 k\$ can be earned in one year of the commercial period of the biogas-based power project. Once 21,067.94 k\$ initial investment is requested for the biogas-based power project, the dynamic payback period is only 3.49 years and the net present value reaches as high as 125,188.54 k\$. The above findings prove that the proposed concept is extremely advanced and feasible.

**CRediT authorship contribution statement**

**Heng Chen:** Conceptualization, Methodology, Formal analysis, Writing - original draft. **Juan Li:** Methodology, Software, Formal analysis, Writing - original draft. **Jun Liu:** Software, Validation, Formal analysis. **Tongyu Li:** Software, Validation, Formal analysis. **Gang Xu:** Conceptualization, Writing - review & editing, Supervision. **Wenyi Liu:** Validation, Writing - review & editing.

**Declaration of Competing Interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Acknowledgments**

This work was supported by the National Nature Science Fund of China (No. 51806062), National Nature Science Fund of China (No. U1910215), and Fundamental Research Funds for the Central Universities (No. 2021PT010).

**Appendix A. . Simulation models**

The simulation models of the studied systems are presented as follows (See Fig. A1).

## Page 16

Fig. A1. Simulation models of the studied systems.

References

[1] Zhang J, Qin Q, Li G, Tseng C-H. Sustainable municipal waste management strategies through life cycle assessment method: A review. J Environ Manage 2021; 287:112238. https://doi.org/10.1016/j.jenvman.2021.112238.
[2] Mayer F, Bhandari R, Gath S. Critical review on life cycle assessment of conventional and innovative waste-to-energy technologies. Sci Total Environ 2019; 672:708-21.
[3] European Parliament Council of the European. Directive 2008/98/EC of the European Parliament and of the Council of 19 November 2008 on waste and repealing certain Directives. 2008.
[4] AlQattan N, Acheampong M, Jaward FM, Ertem FC, Vijayakumar N, Bello T. Reviewing the potential of Waste-to-Energy (WTE) technologies for Sustainable Development Goal (SDG) numbers seven and eleven. Renew Energy Focus 2018;27:97-110.
[5] Kumar A, Samadder SR. A review on technological options of waste to energy for effective management of municipal solid waste. Waste Manage 2017;69:407-22.
[6] Makarichi L, Jutidamrongphan W, Techato K-A. The evolution of waste-to-energy incineration: A review. Renew Sustain Energy Rev 2018;91:812-21.
[7] Song J, Sun Y, Jin L. PESTEL analysis of the development of the waste-to-energy incineration industry in China. Renew Sustain Energy Rev 2017;80:276-89.
[8] Liu Y, Ge Y, Xia Bo, Cui C, Jiang X, Skitmore M. Enhancing public acceptance towards waste-to-energy incineration projects: Lessons learned from a case study in China. Sustain Cities Soc 2019;48:101582. https://doi.org/10.1016/j.scs.2019.101582.
[9] Cui C, Liu Y, Xia Bo, Jiang X, Skitmore M. Overview of public-private partnerships in the waste-to-energy incineration industry in China: Status, opportunities, and challenges. Energy Strategy Rev 2020;32:100584. https://doi.org/10.1016/j.esr.2020.100584.
[10] Mohammadi A, Sandberg M, Venkatesh G, Eskandari S, Dalgaard T, Joseph S, et al. Environmental performance of end-of-life handling alternatives for paper-and-pulp-mill sludge: Using digestate as a source of energy or for biochar production. Energy 2019;182:594-605.
[11] Zhang J, Kan X, Shen Ye, Loh K-C, Wang C-H, Dai Y, et al. A hybrid biological and thermal waste-to-energy system with heat energy recovery and utilization for solid organic waste treatment. Energy 2018;152:214-22.
[12] Moustakas K, Parmaxidou P, Vakalis S. Anaerobic digestion for energy production from agricultural biomass waste in Greece: Capacity assessment for the region of Thessaly. Energy 2020;191:116556. https://doi.org/10.1016/j.energy.2019.116556.
[13] Kumar A, Samadder SR. Performance evaluation of anaerobic digestion technology for energy recovery from organic fraction of municipal solid waste: A review. Energy 2020;197:117253. https://doi.org/10.1016/j.energy.2020.117253.

## Page 17

[14] Zhang Q, Hu J, Lee D-J. Biogas from anaerobic digestion processes: Research updates. Renew Energy 2016;98:108-19.  
[15] Khalil M, Berawi MA, Heryanto R, Rizalie A. Waste to energy technology: The potential of sustainable biogas production from animal waste in Indonesia. Renew Sustain Energy Rev 2019;105:323-31.  
[16] De Clercq D, Wen Z, Fan F, Caicedo L. Biomethane production potential from restaurant food waste in megacities and project level-bottlenecks: A case study in Beijing. Renew Sustain Energy Rev 2016;59:1676-85.  
[17] Jin C, Sun S, Yang D, Sheng W, Ma Y, He W, et al. Anaerobic digestion: An alternative resource treatment option for food waste in China. Sci Total Environ 2021;779:146397. https://doi.org/10.1016/j.scitotenv.2021.146397.  
[18] Ascher S, Watson I, Wang X, You S. Township-based bioenergy systems for distributed energy supply and efficient household waste re-utilisation: Techno-economic and environmental feasibility. Energy 2019;181:455-67.  
[19] Lombardi L, Carnevale E, Corti A. A review of technologies and performances of thermal treatment systems for energy recovery from waste. Waste Manage 2015;37:26-44.  
[20] Dal Magro F, Xu H, Nardin G, Romagnoli A. Application of high temperature phase change materials for improved efficiency in waste-to-energy plants. Waste Manage 2018;73:322-31.  
[21] Bogale W, Viganò F. A preliminary comparative performance evaluation of highly efficient waste-to-energy plants. Energy Procedia 2014;45:1315-24.  
[22] Martin JJE, Koralewska R, Wohlleben A. Advanced solutions in combustion-based WtE technologies. Waste Manage 2015;37:147-56.  
[23] Liuzzo G, Verdone N, Bravi M. The benefits of flue gas recirculation in waste incineration. Waste Manage 2007;27(1):106-16.  
[24] Strobel R, Waldner MH, Gablinger H. Highly efficient combustion with low excess air in a modern energy-from-waste (EfW) plant. Waste Manage 2018;73:301-6.  
[25] Behzadi A, Gholamian E, Houshfar E, Habibollahzade A. Multi-objective optimization and exergoeconomic analysis of waste heat recovery from Tehran's waste-to-energy plant integrated with an ORC unit. Energy 2018;160:1055-68.  
[26] Eboh FC, Andersson B-Å, Richards T. Economic evaluation of improvements in a waste-to-energy combined heat and power plant. Waste Manage 2019;100:75-83.  
[27] Consonni S, Silva P. Off-design performance of integrated waste-to-energy, combined cycle plants. Appl Therm Eng 2007;27(4):712-21.  
[28] Poma C, Verda V, Consonni S. Design and performance evaluation of a waste-to-energy plant integrated with a combined cycle. Energy 2010;35(2):786-93.  
[29] Mendecka B, Lombardi L, Gladysz P, Stanek W. Exergo-ecological assessment of waste to energy plants supported by solar energy. Energies 2018;11(4):773. https://doi.org/10.3390/en11040773.  
[30] Chen H, Zhang M, Xue K, Xu G, Yang Y, Wang Z, et al. An innovative waste-to-energy system integrated with a coal-fired power plant. Energy 2020;194:116893. https://doi.org/10.1016/j.energy.2019.116893.  
[31] Chen H, Zhang M, Wu Y, Xu G, Liu W, Liu T. Design and performance evaluation of a new waste incineration power system integrated with a supercritical CO₂ power cycle and a coal-fired power plant. Energy Convers Manage 2020;210:112715. https://doi.org/10.1016/j.enconman.2020.112715.  
[32] US Environmental Protection Agency. Municipal solid waste. 2016. https://archiv.epa.gov/epa-ware/onhaz/municipal/web/html/index.html.  
[33] Zeng M, Du LX, Liao D, Chu WX, Wang QW, Luo Y, et al. Investigation on pressure drop and heat transfer performances of plate-fin iron air preheater unit with experimental and Genetic Algorithm methods. Appl Energy 2012;92:725-32.  
[34] STEAG Energy Services GmbH. EBSILON Professional Documentation. 2021.  
[35] Lamidi RO, Jiang L, Wang YD, Pathare PB, Roskilly AP. Techno-economic analysis of a biogas driven poly-generation system for postharvest loss reduction in a Sub-Saharan African rural community. Energy Convers Manage 2019;196:591-604.  
[36] Lamidi RO, Wang YD, Pathare PB, Roskilly AP. Evaluation of CHP for electricity and drying of agricultural products in a Nigerian rural community. Energy Procedia 2017;105:47-54.  
[37] Curry N, Pillay P. Biogas prediction and design of a food waste to energy system for the urban environment. Renew Energy 2012;41:200-9.  
[38] Siemens Energy. We power the world with innovative gas turbines: Siemens gas turbine portfolio. 2019.  
[39] Han Yu, Sun Y, Wu J. An efficient solar/ignite hybrid power generation system based on solar-driven waste heat recovery and energy cascade utilization in lignite pre-drying. Energy Convers Manage 2020;205:112406. https://doi.org/10.1016/j.enconman.2019.112406.  
[40] Shagdar E, Shuai Y, Lougou BG, Mustafa A, Choidorj D, Tan H. New integration mechanism of solar energy into 300 MW coal-fired power plant: Performance and techno-economic analysis. Energy 2022;238:122005.  
[41] BoroumandJazi G, Rismanchi B, Saidur R. A review on exergy analysis of industrial sector. Renew Sustain Energy Rev 2013;27:198-203.  
[42] Ibrahim TK, Mohammed MK, Awad OI, Abdalla AN, Basrawi F, Mohammed MN, et al. A comprehensive review on the exergy analysis of combined cycle power plants. Renew Sustain Energy Rev 2018;90:835-50.  
[43] Saidur R, BoroumandJazi G, Mekhlif S, Jameel M. Exergy analysis of solar energy applications. Renew Sustain Energy Rev 2012;16(1):350-6.  
[44] Zhang Y, Zhao Y, Gao X, Li B, Huang J. Energy and exergy analyses of syngas produced from rice husk gasification in an entrained flow reactor. J Cleaner Prod 2015;95:273-80.  
[45] Raposo F, De la Rubia MA, Fernández-Cegrí V, Borja R. Anaerobic digestion of solid organic substrates in batch mode: An overview relating to methane yields and experimental procedures. Renew Sustain Energy Rev 2012;16(1):861-77.  
[46] Petrollese M, Cocco D. Techno-economic assessment of hybrid CSP-biogas power plants. Renewable Energy 2020;155:420-31.  
[47] Scano EA, Asquer C, Pitis A, Ortu L, Demontis V, Cocco D. Biogas from anaerobic digestion of fruit and vegetable wastes: Experimental results on pilot-scale and preliminary performance evaluation of a full-scale power plant. Energy Convers Manage 2014;77:22-30.  
[48] Ferguson T, Mah R. Methanogenic bacteria in anaerobic digestion of biomass 2006.  
[49] Nikpey Somehsaraei H, Mansouri Majoumerd M, Breuhaus P, Assadi M. Performance analysis of a biogas-fueled micro gas turbine using a validated thermodynamic model. Appl Therm Eng 2014;66(1-2):181-90.  
[50] Ayodele TR, Ogunjuyigbe ASO, Alao MA. Life cycle assessment of waste-to-energy (WtE) technologies for electricity generation using municipal solid waste in Nigeria. Appl Energy 2017;201:200-18.  
[51] Baccioli A, Ferrari L, Vizza F, Desideri U. Potential energy recovery by integrating an ORC in a biogas plant. Appl Energy 2019;256:113960. https://doi.org/10.1016/j.aperenergy.2019.113960.  
[52] Gholizadeh T, Vajdi M, Mohammaddhani F. Thermodynamic and thermoeconomic analysis of basic and modified power generation systems fueled by biogas. Energy Convers Manage 2019;181:463-75.  
[53] Holik M, Živić M, Vira

