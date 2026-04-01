## Page 1

Review

Feasibility analysis of energy system optimization for a typical manufacturing factory with environmental and economic assessments

Wen Chen<sup>a, *</sup>, Minoru Fujii<sup>a, b</sup>, Lu Sun<sup>c, **</sup>

<sup>a</sup> Department of Environment Systems, Graduate School of Frontier Sciences, The University of Tokyo, Kashiwanoha, 277-8563, Japan  
<sup>b</sup> National Institute for Environmental Studies, Tsukuba, 305-8506, Japan  
<sup>c</sup> School of Human Settlements and Civil Engineering, Xi'an Jiaotong University, Xi'an, 710049, China

ABSTRACT

To reduce fossil-fuel consumption and improve the efficiency of renewable energy usage in the manufacturing industry, several studies have investigated the environmental and economic impacts of integrated energy systems under various optimization scenarios. To analyze the cost-effectiveness of heat supply scenarios for a typical manufacturing industry using the photovoltaic (PV) technology and municipal solid waste incineration, herein, a metal-assembly paint factory was selected as the research target. The \(CO_2\) emission and energy-consumption cost of a paint factory in 24 h are estimated as 31,229 kg and 12,314 CNY, respectively. Solar-to-Energy (StE (a-d)) and Waste-to-Energy (WtE) correspond to the nonenergy-storage, heat-storage, PV power-storage, PV technology's green power-procurement, and waste-incineration district heating scenarios, respectively. The results show that (1) under the nonenergy storage (StE(a)) scenario, the emissions of the paint factory can be reduced by 288 kg/24 h; however, the operation cost is increased by 1142 CNY/24 h (2) StE(b) has a better economic performance (cost reduction by 2472 CNY/24 h) than StE(c) (cost increased by 1546 CNY/24 h). Additionally, the reduction in the \(CO_2\) emissions in StE(b) (12,057 kg/24 h) is considerably higher than that of StE(c) (7644 kg/24 h). (3) In the case of sufficient energy supply, StE(d) (24,361 kg/24 h) reduces \(CO_2\) emissions more effectively, followed by WtE (\(CO_2\)-emission reduction = 17,994 kg/24 h), than the other scenarios (for a paint factory). However, from the perspective of cost reduction, WtE showed to have a more outstanding performance (cost reduction 1428 CNY/24 h).

1. Introduction

China has set a clear and definite carbon reduction goal to reach peak emissions before 2030 and carbon neutrality by 2060. To achieve the carbon reduction goal and reduce the risks of the serious impacts of global warming, industrial enterprises must be assisted for decreasing their energy consumption and greenhouse gas (GHG) emissions while expanding their manufacturing scale and enhancing their technology level. Renewable energy, such as the energy obtained using the photovoltaic (PV) technology, is expected to be a leading technology for solving the energy demand issues of manufacturing industries and the global warming challenges. Currently, there are two methods for using PV power in manufacturing industries. One is green energy procurement, which entails purchasing green power, such as PV power, from power grids. Owing to the lack of development of the green-energy procurement market, there are few studies on the improvement effect of carbon emissions and operating costs by purchasing green electricity into factories. The other one is installing onsite PV power-generation facilities in factories. Improving the onsite PV power utilization rate of factories has become a methodological problem, and supporting energy-storage facilities can be an effective solution. Zhang et al. (2017) proposed a methodology that can be used to optimize PV power generation and energy storage in hybrid flow shops. Moreover, Bartolucci et al. (2022) performed a multi-objective optimization process aiming to optimally exploit the battery capacity for realizing a net-zero energy factory. Furthermore, a collaborative factory network was developed and an increased energy flexibility potential was achieved for manufacturing systems (Siemon et al., 2022). In addition, several studies have focused on the economic and environmental evaluations of PV power-generation systems. Al-Ghussain et al. (2018) developed a hybrid PV system for a cement factory and showed that the systems with

* Corresponding author.  
** Corresponding author.  
E-mail addresses: chenwen@envsys.k.u-tokyo.ac.jp (W. Chen), sun.lu@xjtu.edu.cn (L. Sun).

https://doi.org/10.1016/j.jclepro.2022.132887  
Received 8 January 2022; Received in revised form 9 June 2022; Accepted 24 June 2022  
Available online 28 June 2022  
0959-6526/© 2022 Elsevier Ltd. All rights reserved.

## Page 2

<table>AbbreviationsBaUBusiness as usualem1SECOPCoefficient of performanceem1TWPCbaUTotal cost of the BaU scenarioem1WECstTotal cost of the StE scenarioem1MSWCstTotal cost of the WtE scenarioem1WTPCO2Cost of energy consumption in the BaU scenarioex1PCO2Cost of energy consumption in the StE scenarioex2PCO2Cost of energy consumption in the WtE scenarioex1PCO2Energy consumption in the BaU scenarioex2PEBAUTotal carbon emissions in the BaU scenarioGHGEBAUTotal carbon emissions in the StE scenarioin1WTPEBAUTotal carbon emissions in the WtE scenarioin1WTPEBAUTotal carbon emissions of regional steam supply by a waste incineration thermodynamic plantin1WTPEBAUTotal carbon emissions of regional steam supply by a thermodynamic plantin1WTPEC1Economic performance of regional steam supply by a thermodynamic plantin1WTPEC1Economic performance of regional steam supply by a waste-incineration thermodynamic plantin1WTPem1BAUCarbon emission of energy consumption in the BaU scenarioWtE</table>  

lithium- ion bank batteries are economically more feasible than the systems without energy storage. Moreover, Jones et al. (2017) showed that PV and battery systems can reduce the \(\mathrm{CO_2}\) emissions of buildings by \(17\%\) compared with the grid- only references over a 30- yr of procurement cycle time. Sangwan et al. (2018) analyzed the carbon footprint of a solar energy system for running a learning factory, and the GHG payback time of the designed PV system was estimated as 4.8 yr. Indeed, the solar energy systems equipped with batteries can considerably improve the utilization efficiency of PV power. Among the aforementioned works, there are few studies on the quantitative evaluation of carbon and operating costs reduction from the addition of batteries to the PV power- generation systems.  

Generally, in addition to electricity requirement, heat demand is another major part of a factory's energy consumption. Fossil- fuel incineration, such as coal incineration, is the main method for realizing district heating. Using renewable energy to replace fossil energy for heat supply is another issue faced by the manufacturing industry (Kim et al., 2022). As efficient heating equipment, heat pumps are used in several heating scenarios. The PV power derived from heat pumps has become a clean method for realizing district heating. Battaglia et al. (2017) developed smart heat- pump systems that are used in single- family homes in combination with PV and local thermal and electrical energy- storage systems. Riva et al. (2021) quantified and assessed the environmental benefits of employing different conventional heating equipment and PV- driven heat pumps for supplying heat to an average \(100 - m^2\) residential building in Milan city of Italy and found that \(>57\%\) of the building's emissions were reduced, using PV- driven heat pumps is much better than conventional heating method. There are also few studies that focused on the economic and environmental impact analysis of using onsite PV power to run heat pumps to generate, store, and supply heat in manufacturing industries.  

However, owing to the heating range of heat pumps, the temperature of a PV power- driven heat pump is generally below \(100^{\circ}\mathrm{C}\) in residential applications. To the best of our knowledge, there are only few studies that focus on developing a methodology for supplying high- temperature heat, such as hot water at \(>100^{\circ}\mathrm{C}\) , to factories using PV power- driven heat pumps. Electric heaters are major equipment for providing high- temperature heat ( \(>100^{\circ}\mathrm{C}\) ) in distributed heating applications (Du et al., 2022). Using onsite PV power to run electric heaters is a clean method of generating high- temperature heat. However, the feasibility of this method has not been evaluated before. Nevertheless, municipal solid waste (MSW), a substitute for fossil fuels, can play an important role in district heating. Compared with landfills, MSW incineration for power and steam generation can reduce the MSW's contribution to carbon emissions by avoiding the release of methane from landfills and offsetting the emissions from fossil fuel- based power plants (Cheng and Hu, 2010). Similarly, Domingos et al. (2017) found that extracting renewable fuel from MSW helps reduce carbon emissions because the carbon emissions from fossil fuels used for power generation are more than those via MSW incineration. Yaman et al. (2020) revealed that MSW incineration can generate electricity with a rate of \(\sim 1.91 \times 10^9\) kWh/yr, which could reduce the use of fossil fuels by \(1.12 \times 10^6\) barrels/yr. However, owing to population growth and economic growth, China has become the world's largest MSW producer (Wang et al., 2018). Thus, the use of waste- incineration treatment has increased in China. However, \(52\%\) , \(45\%\) , and \(3\%\) of MSW is disposed via landfills, incineration, and composting technologies, respectively, and its utilization efficiency in China is much lower than that in developed countries (Ding et al., 2021). Therefore, the energy efficiency improvement of Waste- to- Energy (WtE) is a key issue with respect to MSW treatment. With the improvement of the WtE efficiency, some studies have shown that the increased waste incineration can effectively reduce the demand for other fuels for district heat production (Sahlin et al., 2004). Especially, Fujii et al. (2014) provided guidance for improving the energy efficiency of the whole society by upgrading WtE processes. In addition, they proposed efficient MSW management options by integrating MSW management and an urban symbiosis network while considering balanced regional energy demand and supply (Sun et al., 2018). However, there are few studies that evaluated the improvement of factories after introducing steam via waste incineration.  

Overall, from the aforementioned studies, the following conclusions can be obtained. (1) The PV technology in factories mostly focuses on

## Page 3

the application of PV power storage/discharge, while there is less focus on the quantitative evaluation of the economic and environmental benefits before and after the introduction of onsite PV panels in factories. (2) The research objects of the onsite PV power-driven heat pumps are mostly focused on the domestic buildings with low energy consumption, while there is less research on factories with high energy consumption. (3) The research on waste-incineration heat mostly focuses on the macrolevel of cities or regions and pays less attention to the economic and environmental performances of specific factories after the introduction of waste-incineration heat. To fill in the research gaps, the main contributions of this study are as follows.

- A quantitative comparative evaluation analysis of a non-energy-storage system was performed, and an energy storage system of onsite PV power generation was proposed for a metal-assembly paint factory in 24 h.
- A low- and high-temperature heat supply and an energy-storage system was developed, and the cost performance was quantitatively analyzed.
- Under the context of the existing green-energy procurement policy, the cost performance and emission reduction effect of the PV power procurement from the grid of the factory during 24 h were analyzed.
- The cost performance and emission reduction effect of buying waste-incineration heating steam to meet the low- and high-temperature heat demands of the factory within 24 h were estimated.
- A decision-making analysis for the factory owner, regional energy supplier and manufacturing sector was provided.

The rest of this paper is organized as follows. Section 2 presents the energy supply system used in a typical metal-assembly paint factory and the factory’s energy consumption on a standard production day. Furthermore, it considers two improvements for the energy supply chain of the factory based on PV technology and MSW incineration. Section 3 examines the feasibility of improving energy consumption and discusses the cost-effectiveness of the PV technology and the use of MSW incineration in steam production. Section 4 discusses the advantages of using PV power at the factory level and waste incineration (for heating) at the district level. Section 5 provides the conclusions of this study.

2. Materials and methods

This section describes the paint factory’s energy supply and consumption as well as the design and evaluation of several scenarios of PV power application and waste incineration for steam generation. It is primarily used to verify the feasibility of the application of PV power and waste energy recovery.

2.1. System description

As shown in Fig. 1, the heat demand of the paint factory mainly includes a low-temperature heat demand for pretreatment and a high-temperature heat demand for operating an oven. Furthermore, the paint factory’s power demand is primarily for operating its equipment, which is used to maintain the painting process. In terms of data monitoring, the power consumption and components and parts’ production quantity per minute of the entire paint factory are monitored. On the basis of the data obtained during the operation, the measured data of the paint factory are wirelessly uploaded to a database. In this study, the authors used measured 24-h energy data from the paint factory and investigated the feasibility of energy conservation and emission reduction.

2.2. Business-as-Usual (BaU) scenario

The paint factory’s actual energy supply-demand situation defines the BaU scenario. Fig. 2 shows the regional distributed power and steam supply and consumption network of the BaU scenario.

The energy losses from fossil-fuel incineration to end users, such as the generation and transmission losses of power and steam, were analyzed. However, a liquefied natural gas (LNG) incinerator is installed in the paint factory and the heat radiation of LNG combustion keeps the air inside the oven in a high-temperature heat environment. In this study, the market price of energy procurement was mainly used to determine the unit price, which was then combined with the energy consumption to calculate the energy procurement cost. Especially, considering that the LNG incinerator is close to the paint factory’s end consumption, in this study, the heat lost during high-temperature heat transmission was not considered. Table 1 lists the CO₂-emission factors and the key parameters of the supply–consumption network of power and steam for the BaU scenario.

To accelerate the chemical reactions of the pretreatment process, the temperature of the liquid in the reaction tank was maintained at 55 °C via heat exchange using steam obtained from a thermodynamic plant (TP). However, to ensure stable temperature control for the pretreatment process, the temperature of the liquid in the heat–storage tank should be considerably higher than that in the reaction tank (at 70 °C). Furthermore, the temperature and pressure of the steam (inputs of the paint factory) should be maintained at 220 °C and 1.2 MPa, respectively. For the heat supplier, TP, the temperature and pressure of the input water are 26 °C and 0.1 MPa and those of the output steam are 250 °C and 1.3 MPa, respectively. The cost of steam procurement in the pretreatment process of the paint factory was determined on the basis of the steam consumption amount.

## Page 4

Table 1  
Economic and environmental parameters of the paint factory's energy system.

| Parameter    | Value | Unit | Source    |
|---|---|---|---|
| Power-generation efficiency in a thermal power plant (TPP) | 39    | %   | Field survey    |
| Average power loss in transmission    | 6.21  | %   | Field survey    |
| \(CO_2\)-emission factor (LCA) of power generation in a TPP | 1114  | g/kWh | Nie et al. (2020) |
| Steam-generation efficiency in thermodynamic plant (TP) | 86    | %   | Stupar et al. (2019) |
| Average heat loss of a steam pipeline    | 33    | %   | Gao et al. (2018) |
| \(CO_2\)-emission factor (LCA) of steam generation in TP | 130   | g/MJ | Gao et al. (2018) |
| LNG density    | 30.03 | MJ/m³ | Nie et al. (2020) |
| \(CO_2\)-emission factor (LCA) of LNG incineration | 86    | g/MJ | Nie et al. (2020) |
| Market price of grid power    | 0.39-1.07 | CNY/kWh | Field survey    |
| Market price of regional steam    | 187.08 | CNY/ton | Field survey    |
| Market price of LNG    | 3.76  | CNY/m³ | Field survey    |

2.2.1. Economic and environmental evaluation of the BaU scenario  
The life cycle of the \(CO_2\) emissions (\(E_{CO_2}^{BaU}\)) and the paint factory's energy procurement costs (\(C_{cost}^{BaU}\)) were simulated using the following equations [Eqs. (1) and (2)]:

\[
E_{CO_2}^{BaU} = \sum_{i=0}^{k} \sum_{i=1}^{3} em_{BaU}^{i}
\]

(1)

and

\[
C_{cost}^{BaU} = \sum_{i=0}^{k} \sum_{i=1}^{3} c_{BaU}^{i}
\]

(2)

where \(k\) is 24 h, \(t\) is the time point of the paint factory operation, and \(i\) represents the energy consumption type (\(i = 1\), power; \(i = 2\), low-temperature heat; \(i = 3\), high-temperature heat). \(em_{BaU}\) and \(c_{BaU}\) are represented by carbon emissions and cost of energy consumption in the BaU scenario, respectively. The incineration and heat-transfer losses of LNG were not considered in this study because of the actual situation in the paint factory, which has a highly efficient LNG boiler with a short heat-transfer distance.

2.3. System optimization and feasibility analysis  
The energy efficiency of direct fuel combustion can be as high as \(\geq 90\%\) in most cases. Coal-based energy generation systems produce a massive amount of pollutants (e.g., \(SO_2\) and \(NO_x\) emissions) and \(CO_2\). The PV technology can reduce environmental pollution because of its low \(CO_2\) emissions. Therefore, to achieve the energy-saving and emission reduction goals of the paint factory, in this study, the possibility of using the PV technology in the factory was investigated corresponding to the Solar-to-Energy (StE) scenario. Similarly, to investigate the possibility of the flexible use of the energy recovered from waste, the WtE scenario was considered, as shown in this section. In the WtE scenario, the cost-performance index of the paint factory, the effects of the possible regional reduction in carbon emissions, and the economic benefits of the steam supply station were analyzed.

2.3.1. Evaluation of the StE scenario  
An onsite PV plant was connected to the paint factory at a low voltage of 380 V. Table 2 shows the characteristics of the PV plant. According to the actual measurement results, the generation time of the selected day started in the morning at 6:25. Along with an increase in the

Table 2  
Setting conditions of the PV panel on the roof of the paint factory.

| Parameter    | Value    |
|---|---|
| Installed capacity    | 1.3 MWp    |
| Single monocrystalline capacity    | 358 W    |
| Inverter    | 60 kW/70 kW    |
| Average monthly power generation    | 92,000 kWh    |

## Page 5

illumination strength, the power generation increased rapidly. At 7:09, the PV power-generation efficiency was higher than the power consumed during production. The PV power-generation efficiency was the maximum between 12:00 and 13:00 and then tended to be zero after 18:00.

The PV technology was used as a supplementary power source to operate equipment and generate heat to meet the energy demand of the paint factory. Particularly, the heat pump could supply heat with less energy consumption and the resulting energy efficiency of the low-temperature heat supply was considerably improved. Thus, the air-source heat pump was used to generate low-temperature heat and an electric heater driven using PV power was used to generate high-temperature heat, which was used to meet the paint factory's high-temperature heat demand. Therefore, according to the supply and storage methods of PV power, four modes corresponding to the StE(a–d) scenarios were examined. Fig. 3 shows the distributed energy supply network of the StE scenario.

StE(a): As a common scenario for PV power applications in the manufacturing industry, onsite PV power is only used as backup power to support the operation of the factory's equipment. Moreover, there are no storage facilities to store the excess PV power. However, when insufficient light radiation leads to insufficient PV power generation or when the system is operating at night, the main driving power is grid power. Furthermore, the low- and high-temperature demands are met by steam and LNG, as in the BaU scenario. StE(a) was used to verify the non-storage energy facility method, which reduced CO₂ emissions and the power consumption of grid electricity using PV power.

StE(b): The heat-storage mode is considered in StE(b), which was used to investigate the possibility of achieving a greater reduction in CO₂ emissions. The CO₂-emission reduction of the low-temperature heat demand of the pretreatment process is due to the use of onsite PV power and air-source heat pumps. The generated excess PV power during the daytime was used to drive the air-source heat pumps and generate hot water maintained at a temperature of 70 °C. The hot water was stored using a thermal storage tank to improve the energy efficiency of PV power and ensure that the fluctuating heat demand in 24 h is met. Furthermore, the LNG in the BaU scenario maintained a high-temperature demand.

StE(c): To investigate the possibility of achieving net-zero carbon emissions for the paint factory, the high-temperature demand of the oven was also considered in StE(c) and the electric heating equipment were mainly driven by onsite PV power to achieve an oven operating temperature of 170 °C. The driving powers for the paint factory and heat-pump equipment as well as StE(a) and StE(b), were set. Furthermore, a lead-acid battery (LAB) was integrated into the energy system to store excess power during daytime. The cost value and CO₂-emission reduction of the paint factory during 24 h were evaluated using the imported LAB. To distinguish the heat-storage mode of StE(b), the power storage mode was defined in StE(c). Most of the stored power was used to drive the heat pump to generate low-temperature heat for meeting the heat demand of the pretreatment process, and the remaining power was used to drive the electric heater to generate high-temperature heat for the paint factory's oven. This power storage mode was used to verify the maximum energy-saving and emission reduction goals of the paint factory.

StE(d): Because of the limited area for the PV panels installed on the roof of the paint factory, PV power generation was limited. Green-energy procurement is the current trend in the manufacturing industry. Therefore, to investigate the CO₂ emissions and economic performance of factories in the context of purchasing green energy, sufficient PV

Fig. 3. Distributed energy supply network in the StE scenario (priority of the onsite PV power application in the paint factory: ① > ② > ③).

## Page 6

power should be acquired for the paint factory to replace the conventional power from fossil-fuel incineration.

2.3.2. Economic and environmental evaluation of the StE scenario

The PV generation and energy demand of the paint factory determine the environmental and economic performances of the no-energy-storage facility, StE(a). Therefore, the economic and environmental evaluations of StE(a) are divided into the following program and the basic parameters are shown in Table 3.

During the period when the PV power generation is zero, the StE(a) scenario’s performance is exactly the same as BaU scenario [Eq. (3)]:

If \(\sum_{t=0}^{k} g_{power}^{ePV} = 0\) then

\[
E_{CO2}^{StE(a)} = E_{CO2}^{BaU} \text{ and } C_{CO2}^{StE(a)} = C_{CO2}^{BaU}
\]

(3)

During the period when the PV power generation efficiency is at a low level, for example the morning and evening of a day. The StE(a) scenario’s performance, such as the life cycle of the CO\(_2\) emissions (\(E_{CO2}^{StE(a)}\)) and the paint factory’s energy procurement costs (\(C_{CO2}^{StE(a)}\)) were simulated using the following equations [Eqs. (4) and (5)]:

If \(\sum_{t=0}^{k} cs_{BaU}^{i} > \sum_{t=0}^{k} g_{power}^{ePV} > \sum_{t=0}^{k} cs_{BaU}^{i}\) then

\[
E_{CO2}^{StE(a)} = \sum_{t=0}^{k} \left[ em_{StE(a)}^{i} + \sum_{i=2}^{3} em_{BaU}^{i} \right]
\]

(4)

\[
C_{CO2}^{StE(a)} = \sum_{t=0}^{k} \left[ co_{StE(a)}^{i} + \sum_{i=2}^{3} co_{BaU}^{i} \right]
\]

(5)

Similarly, during the period when the PV power generation efficiency is at a high level, the StE(a) scenario’s performances were simulated using the following equations [Eqs. (6) and (7)]:

If \(\sum_{t=0}^{k} g_{power}^{ePV} \geq \sum_{t=0}^{k} cs_{BaU}^{i}\) then

\[
E_{CO2}^{StE(a)} = \sum_{t=0}^{k} \left[ \sum_{i=1}^{2} em_{StE(a)}^{i} + em_{BaU}^{3} \right]
\]

(6)

Table 3

Environmental and economic assessment indices of the StE scenario.

| Parameter                  | Value | Unit | Source and note |
|----------------------------|-------|------|----------------|
| Input/output water temperature of air-source heat pump | 26/70 | °C   | Field survey |
| CO\(_2\)-emission factor of PV power generation | 0.08  | g/kWh | Weng and Chen (2017) |
| Initial investment and operating cost of the PV panel | 0.34  | CNY/kWh | (Association, 2019) |
| Coefficient of performance of the air-source heat pump | 4.1   | –    | Schlosser et al. (2020) |
| CO\(_2\)-emission factor of heat pump during manufacturing and use | 0.25  | kg/kWh | Nansai et al. (2020) |
| CO\(_2\)-emission factor of the heat-storage tank during manufacturing and use | 0.21  | kg/kWh | Nansai et al. (2020) |
| Unit initial cost of the heat pump and heat-storage tank | 0.12  | CNY/kWh | Field survey |
| CO\(_2\)-emission factor of lead-acid battery (LAB) during manufacturing and use | 0.1   | kg/kWh | Liu (2017) |
| Average operating cost of an LAB | 0.50  | CNY/kWh | Liu (2017) |
| CO\(_2\)-emission factor of the electric heater during manufacturing and use | 0.28  | kg/kWh | Nansai et al. (2020) |
| Unit cost of the electric heater | 0.53  | CNY/kWh | Field survey |

\[
C_{CO2}^{StE(a)} = \sum_{t=0}^{k} \left[ \sum_{i=1}^{2} co_{StE(a)}^{i} + co_{BaU}^{3} \right]
\]

(7)

Where \(g_{power}^{ePV}\) is onsite PV power generation; \(cs_{BaU}\) is energy consumption amount in the BaU scenario; \(em_{StE(a)}\) and \(co_{StE(a)}\) are represented by carbon emissions and cost of energy consumption in the StE(a) scenario, respectively.

The economic and environmental evaluations of the thermal storage mode, the StE(b) scenario, are simulated using the following program. At a period of time when PV power meets production power demand but less than heat demand, the life cycle of the CO\(_2\) emissions (\(E_{CO2}^{StE(b)}\)) and the paint factory’s energy procurement costs (\(C_{CO2}^{StE(b)}\)) were simulated using the following equations [Eqs. (8) and (9)]:

If \(\sum_{t=0}^{k} \sum_{i=1}^{2} cs_{BaU}^{i} > \sum_{t=0}^{k} g_{power}^{ePV} > \sum_{t=0}^{k} cs_{BaU}^{i}\) then

\[
E_{CO2}^{StE(b)} = \sum_{t=0}^{k} \left[ em_{StE(b)}^{i} + em_{StE(b)}^{2} + em_{BaU}^{3} \right]
\]

(8)

\[
C_{CO2}^{StE(b)} = \sum_{t=0}^{k} \left[ co_{StE(b)}^{i} + co_{BaU}^{2} + co_{BaU}^{3} \right]
\]

(9)

When the PV power is sufficient to meet all the energy demand of the paint factory, the life cycle of the CO\(_2\) emissions (\(E_{CO2}^{StE(b)}\)) and the paint factory’s energy procurement costs (\(C_{CO2}^{StE(b)}\)) were simulated using the following equations [Eqs. (10) and (11)]:

If \(\sum_{t=0}^{k} g_{power}^{ePV} \geq \sum_{t=0}^{k} \sum_{i=1}^{2} cs_{BaU}^{i}\) then

\[
E_{CO2}^{StE(b)} = \sum_{t=0}^{k} \left[ \sum_{i=1}^{2} em_{StE(b)}^{i} + em_{BaU}^{3} \right]
\]

(10)

\[
C_{CO2}^{StE(b)} = \sum_{t=0}^{k} \left[ \sum_{i=1}^{2} co_{StE(b)}^{i} + co_{BaU}^{3} \right]
\]

(11)

Where \(em_{StE(b)}\) and \(co_{StE(b)}\) are represented by carbon emissions and cost of energy consumption in the StE(b) scenario, respectively.

The economic and environmental evaluations of the power storage mode, the StE(c) scenario, are simulated using the following program. When the PV power meets the power and low-temperature heat demand of the paint factory, the life cycle of the CO\(_2\) emissions (\(E_{CO2}^{StE(c)}\)) and the paint factory’s energy procurement costs (\(C_{CO2}^{StE(c)}\)) were simulated using the following equations [Eqs. (12) and (13)]:

If \(\sum_{t=0}^{k} g_{power}^{ePV} \geq \sum_{t=0}^{k} \sum_{i=1}^{2} cs_{BaU}^{i}\) then

\[
E_{CO2}^{StE(c)} = \sum_{t=0}^{k} \sum_{i=1}^{3} em_{StE(c)}^{i}
\]

(12)

\[
C_{CO2}^{StE(c)} = \sum_{t=0}^{k} \sum_{i=1}^{3} co_{StE(c)}^{i}
\]

(13)

Where \(em_{StE(c)}\) and \(co_{StE(c)}\) are represented by carbon emissions and cost of energy consumption in the StE(c) scenario, respectively.

The economic and environmental evaluations of the external PV power purchase, the StE(d) scenario, are simulated using the following program. When the PV power is infinitely sufficient, the life cycle of the CO\(_2\) emissions (\(E_{CO2}^{StE(d)}\)) and the paint factory’s energy procurement costs

## Page 7

(\(C_{\text{cost}}^{\text{SE}(d)}\)) were simulated using the following equations [Eqs. (14) and (15)]:

If \(g_{\text{power}}^{PV} = \infty\) then

\[
E_{\text{CO2}}^{\text{SE}(d)} = \sum_{t=0}^{k} \sum_{i=1}^{3} em_{i}^{\text{SE}(d)}
\]  

(14)

and

\[
C_{\text{cost}}^{\text{SE}(d)} = \sum_{t=0}^{k} \sum_{i=1}^{3} cO_{i}^{\text{SE}(d)}.
\]  

(15)

Where \(em_{SE(d)}\) and \(co_{SE(d)}\) are represented by carbon emissions and cost of energy consumption in the STE(d) scenario, respectively.

2.3.3. Economic and environmental evaluations of the WtE scenario

Fig. 4 shows the regional steam supply network of the BaU and WtE scenarios. The TP was located far from the core region of heat consumption, and the measured pipeline distance reached 11.1 km, resulting in steam supply instability and a substantial heat loss. Particularly, in the case of steam heat generation via coal incineration, the target region's CO\(_2\)-emission performance cannot meet the requirements of carbon neutrality by 2060. Therefore, to enhance the regional thermal energy efficiency while improving steam stability and reducing heat loss during steam transmission, the WtE scenario is proposed herein. The two settings differ from the BaU scenario.

The settings of the WtE scenario are as follows.

(1) Changing the location of the TP and reducing the distance between the heat supply and heat end consumption areas to reduce the heat loss during the steam transmission process (Table 4)

(2) Generating and supplying steam to the heat end consumption area using MSW incineration in a waste-incineration thermodynamic plant (WITP) to replace the coal incineration in the TP.

Fig. 5 shows the detailed conditions of the steam supply and end consumption in the WtE scenario. In the WITP, the temperature and pressure of the input water are 26 °C and 0.1 MPa and those of the output steam are 250 °C and 1.3 MPa, respectively, which are the same as those of the TP in the BaU scenario. According to the investigation, the efficiency of steam generation via MSW incineration is 80.30% (Liu et al., 2020). However, because the steam transmission distance was shortened by 9 km, the distance between the paint factory and WITP was maintained at 1.5 km. Thus, for calculation convenience, we assumed a 10% steam loss between the paint factory and WITP. Therefore, the WITP could sufficiently supply high-quality steam of >200 °C to the paint factory. After supplying steam to the oven, the waste heat was recovered and used to supply low-temperature heat for the paint factory's pretreatment process to improve the heat-energy efficiency.

Table 5 shows the fundamental evaluation index. MSW incineration prevents the possible aqueous and gaseous pollution associated with landfills; provides a source of reliable, renewable energy; and has long been accepted as a solid waste management option, complementing landfills and composting (Ayodele et al., 2018). Compared with landfills, MSW incineration for steam generation can reduce the contribution of MSW to carbon emissions by avoiding the release of methane gas from landfills and offsetting the emissions resulting from the use of fossil fuels in the TP (Cheng and Hu, 2010).

2.3.4. Economic and environmental evaluations of the WtE scenario

The CO\(_2\) emissions (\(E_{\text{CO2}}^{\text{WtE}}\)) and cost (\(C_{\text{cost}}^{\text{WtE}}\)) of WtE are based on the consumption of power and heat, which are simulated using the following equations [Eqs. (16) and (17)]:

\[
E_{\text{CO2}}^{\text{WtE}} = \sum_{t=0}^{k} \left[ em_{BaU}^{\text{bt}} + \sum_{i=2}^{3} em_{WtE}^{\text{bt}} \right]
\]  

(16)

Fig. 4. Regional steam supply network (BaU and WtE).

## Page 8

Table 5  
Environmental and economic assessment indices of the WtE scenario.  

| Parameter    | Value    | Unit    | Source and note    |
|---|---|---|---|
| Steam-generation efficiency of the WtTP    | 80.30    | %    | Liu et al. (2020)    |
| Lower heating value of MSW    | 5861    | kJ/kg    | Field study    |
| Lower heating value of coal    | 24.4    | MJ/kg    | –    |
| CO\(_2\)-emission factor (LCA) of MSW    | 374    | kg/ton    | Pin-jing et al. (2011)    |
| Incineration for district heat supply    |    |    | Chen and Christensen (2010)    |
| Unit incineration construction costs    | 402,000    | CNY/ton    | Sun et al. (2020)    |
| Lifetime of the incinerator    | 20    | yr    | Sun et al. (2020)    |
| Unit pipeline construction costs    | 3000    | CNY/m    | Sun et al. (2020)    |
|    |    | (20yr)    |    |
| Unit MSW landfill fee    | 110    | CNY/ton    | Field study    |
| Unit entrust fee for MSW treatment    | 168    | CNY/ton    | Field study    |
| Unit MSW treatment cost    | 160    | CNY/ton    | Xin-gang et al. (2016)    |
| Regional steam consumption in 24 h    | 2660    | ton    | Field study    |

\[C_{\text{cost}}^{\text{WE}} = \sum_{t=0}^{k} \left[ c_0^{t} b_{0t} + \sum_{i=2}^{3} c_0^{i} w_{i} \right]. \tag{17}\]

Where \( e_{mWE} \) and \( c_{0WE} \) are represented by carbon emissions and cost of energy consumption in the WtE scenario, respectively.

2.3.5. Regional economic and environmental evaluations of the BaU and WtE scenarios  
The extent of CO\(_2\) emissions (\( E_{region}^{\text{TP}} \)) and the economic analysis (\( E_{region}^{\text{CT}} \)) of the regional steam suppliers (TPs) in the BaU scenario are calculated using the following equations [Eqs. (18) and (19)]:

\[E_{region}^{\text{TP}} = \sum_{t=0}^{k} e_{mTP}^{t} \tag{18}\]

\[E_{region}^{\text{CT}} = \sum_{t=0}^{k} \left( i_{mTP}^{t} - e_{mTP}^{x_{0}} - e_{mTP}^{x_{0}} \right). \tag{19}\]

Where \( e_{mTP}^{t} \) is coal incineration's carbon emissions of a thermodynamic plant; \( i_{mTP}^{t} \) is operating revenue of thermodynamic plant; \( e_{mTP}^{x_{0}} \) is construction cost of thermodynamic plant; \( e_{mTP}^{x_{0}} \) is operating cost of thermodynamic plant.

Similarly, the performance of CO\(_2\) emissions (\( E_{region}^{\text{WtTP}} \)) and the economic analysis (\( E_{region}^{\text{CWtTP}} \)) of the regional steam suppliers (WtTP) in the substitution are calculated using the following equations [Eqs. (20) and (21)]:

\[E_{region}^{\text{WtTP}} = \sum_{t=0}^{k} e_{mTP}^{\text{MSW}} \tag{20}\]

\[E_{region}^{\text{CWtTP}} = \sum_{t=0}^{k} \left( i_{mWTP}^{t} + i_{mWTP}^{en} + i_{mWTP}^{la} - e_{mWTP}^{x_{0}} - e_{mWTP}^{x_{0}} \right) \tag{21}\]

Where \( e_{mWTP}^{\text{MSW}} \) is MSW incineration's carbon emission of a waste incineration thermodynamic plant; \( i_{mWTP}^{en} \) is operating revenue of a waste incineration thermodynamic plant; \( i_{mWTP}^{la} \) is entrust fee of a waste incineration thermodynamic plant; \( i_{mWTP}^{x_{0}} \) is landfill fee reduction of a waste incineration thermodynamic plant; \( e_{mWTP}^{\text{con}} \) is construction cost of a waste incineration thermodynamic plant; \( e_{mWTP}^{\text{x0}} \) is operating cost of a waste incineration thermodynamic plant.

3. Results

Fig. 6 shows the paint factory's energy consumption, production–quantity fluctuation, and onsite PV power-generation fluctuation in 24 h. The energy consumption of the paint factory is closely related to the production quantity as a whole. Specifically, the low-temperature heat demand accounts for the highest proportion (80.5%) of the paint factory's total energy consumption, followed by the high-temperature heat demand (16.4%) and then the power demand (3.1%). Equipment maintenance was conducted between 8:00 and 9:00 during the measurement period. Therefore, the production capacity in this period was minimum (23 units/h) and the main form of the paint factory's energy consumption was the power demand (38 kWh/h) with a little heat demand (low-temperature heat: 16 kWh/h and high-temperature heat: 3 kWh/h). The production peak (331 units/h) could be observed between 18:00 and 19:00 when the energy demand was considerably higher than those of the other periods (power: 65 kWh/h, low-temperature heat: 2728 kWh/h, and high-temperature heat: 557 kWh/h). In case of the PV power generation, there is a positive correlation between the PV power generation and light intensity, implying that the PV power-generation efficiency increases considerably with an increase in the light intensity. Overall, the PV power-generation efficiency was maximum (725 kWh/h) during 12:00–13:00. Furthermore, 6:00–7:00 and 18:00–19:00 are the starting and ending times of PV power generation, respectively.

3.1. Evaluation of the StE scenarios

In this section, the changes in the cost and CO\(_2\) emissions between the StE and BaU scenarios are discussed. The result analysis was divided into three parts: power, low-temperature heat consumption, and high-temperature heat consumption.

## Page 9

3.1.1. Evaluation of the StE(a) scenario

As shown in Fig. 7, the CO₂ emissions were considerably decreased because of the generation and use of the onsite PV power in the factory. From 12:00 to 13:00, the onsite PV power-generation efficiency was the maximum. However, during the period of maximum PV power-generation efficiency, the low production quantity led to a considerable amount of PV power being wasted. Therefore, the CO₂ emissions of the StE(a) scenario are higher than those of the BaU scenario, exceeding 6 kg in the period of maximum PV power-generation efficiency. In 24 h, the CO₂-emission reduction reached 288 kg. Because the cost of onsite PV power generation is lower than that of purchased thermal power, the power cost reduces with an increase in the efficiency of using onsite PV power. From 8:00 to 16:00, the onsite PV power generation was considerably higher than the plant's power demand, resulting in a low usage efficiency of PV power, leading to higher costs than those of the BaU scenario during this period. During 6:00–7:00 and 16:00–18:00, the onsite PV power generation was lower than the plant's power demand. Thus, onsite PV power was more efficiently used in these periods than in the other periods. Thus, the power costs of the StE(a) scenario are lower than those of the BaU scenario. Therefore, due to the low efficiency of onsite PV power, the power cost of StE(a) was 1142 CNY higher than that of BaU in 24 h.

3.1.2. Evaluation of the StE(b) scenario

With the use of heat pumps and heat-storage facilities, the CO₂ emissions and the costs of the plant's energy systems considerably decreased. The CO₂-emission reduction throughout the day reached 12,057 kg. Moreover, the CO₂-emission reduction of the StE(b) scenario when using a heat-storage facility was 41 times that of the StE(a) scenario without any energy-storage equipment. However, from 8:00 to 9:00, the CO₂ emissions of the energy system exceeded those of the BaU scenario by 55 kg. This is due to the low production quantity and low energy demand during this period. The remaining PV power was stored in the form of hot water. Furthermore, when the onsite PV power generation was close to zero from 18:00 to 19:00, there was a substantial reduction in CO₂ emissions (1477 kg). This is because the stored hot water was continuously used, reducing the consumption of fossil energy and indirectly reducing the CO₂ emissions. The StE(b) scenario achieved good emission reduction results because a substantial amount of PV power was converted into low-temperature heat. Moreover, the energy efficiency was enhanced owing to the use of heat-storage facilities. During 8:00–9:00 and 12:00–13:00, due to the dual impact of the changes in the onsite PV power generation and energy demand, a substantial amount of PV power was stored in the form of hot water and the energy-consumption cost exceeded that of the BaU scenario during these two periods. For an entire day, the cost of StE(b) was 2472 CNY less than that of BaU. Fig. 8 shows the environmental and economic performances of the StE(b) scenario.

3.1.3. Evaluation of the StE(c) scenario

As the shown in Fig. 9, with the use of LAB, the PV power range was further expanded than StE(a and b). However, the analysis of the results shows that the StE(c) scenario exhibits the shortcomings of insufficient onsite PV power for self-use and high battery cost. Because of the use of LABs and electric heating facilities, the efficiency of using onsite PV power was further improved. Thus, in terms of the reduction of CO₂

## Page 10

Fig. 7. (a) Environmental and (b) economic performances of the StE(a) scenario.

Fig. 8. (a) Environmental and (b) economic performances of the StE(b) scenario.

## Page 11

Fig. 9. (a) Environmental and (b) economic performances of the StE(c) scenario.

Fig. 10. (a) Environmental and (b) economic performances of the StE(d) scenario.

## Page 12

emissions, the entire day's CO₂-emission reduction reached 7644 kg. In terms of cost, the large energy-storage equipment usage and energy-consumption equipment directly increased the energy-consumption cost of the entire day. The total energy cost was 1546 CNY higher than the BaU's cost performance. From 14:00 to 17:00, the battery's stored power was extensively used, reducing the fossil-energy consumption to a certain extent and slightly reducing the cost of the entire energy system.

3.1.4. Evaluation of the StE(d) scenario

Without considering the upper limit of the onsite PV power generation, the CO₂ emissions of the entire plant's energy system were reduced to a certain extent due to the use of a substantial amount of PV power. However, the cost of using electrically driven electric heating devices to produce high-temperature heat is substantially higher than that of using natural gas combustion in the BaU scenario. In summary, the cost increased by 864 CNY and the CO₂ emission reduction reached 24,361 kg in the entire day. From 8:00 to 9:00, the production quantity was the minimum and the demand for high-temperature heat was the lowest. In this case, the cost of high-temperature heat was small. Thus, the advantage regarding the cost of the high usage of PV power appears briefly. The environmental and economic performances of the StE(d) scenario are shown in Fig. 10.

3.2. Evaluation of the WtE scenario

In this section, the situation of setting up a WITP around the paint factory and purchasing its steam for meeting the paint factory's heat demand was quantitatively analyzed. The WtE scenario mainly analyzed the differences in the heat consumption cost and CO₂ emissions of the paint factory for the WtE and BaU scenarios. Furthermore, the regional economic and environmental performances of the TP in the BaU scenario and the WITP in the WtE scenario were compared and analyzed.

3.2.1. Environmental and economic evaluation of the paint factory

As shown in Fig. 11, after switching from the TP of BaU to the WITP of WtE for district heating, the CO₂ emissions and energy procurement cost of the factory considerably reduced. During the equipment maintenance period (8:00–9:00), with the reduction of production load, the heat demand (20 kWh/h) was the lowest throughout the day and the CO₂ emissions and energy procurement cost of the paint factory were 51 kg/h and 31 CNY/h, respectively. Compared the performance of the paint factory in BaU scenario and WtE scenario during the equipment maintenance period, the CO₂-emission reduction of WtE scenario reached 9 kg/h and the cost decreased by 1 CNY/h. Similarly, the production peak (331 units/h) was observed during 18:00–19:00 and the heat demand reached 3259 kWh/h. During this period, the CO₂ emissions and energy-consumption cost of the paint factory were 1009 kg/h and 841 CNY/h, respectively. Compared the performance of the paint factory in BaU scenario and WtE scenario during the production peak period, the CO₂-emission reduction of WtE scenario reached 1439 kg/h and the cost decreased by 114 CNY/h. In summary, the CO₂-emission reduction reached 17,994 kg/24 h, and the cost decreased by 1428 CNY/24h.

3.2.2. Evaluation of the regional sites

The amount of regional steam consumption (39 factories) was investigated. The food processing industry in the region has 13 factories and has the largest heat demand, nearly 1389 tons in 24 h. The equipment assembly industry (778 tons in 24 h) and chemical manufacturing industry (414 tons in 24 h) exert steam consumption loads, required for operating 20 and 8 factories, respectively. The regional service industry has the smallest heat demand (79 tons in 24 h) includes only 6 factories.

Environment: Fig. 12 (a) shows the carbon emissions of district heating. Under the condition of meeting the regional steam demand, the CO₂ emissions from coal incineration are substantially higher (1654 kg) than those from MSW incineration (870 kg). In the WtE scenario, coal was replaced by MSW, resulting in a substantial reduction in the

## Page 13

coal-related \( \text{CO}_2 \) emissions. Therefore, in the WtE scenario, the \( \text{CO}_2 \)-emission reduction effect of the district heating supplier was greatly improved.

Economy: Fig. 12 (b) shows the economic performance of district heating. For the TP in the BaU scenario and WITP in the WtE scenario, the steam sales to the surrounding factories were the main revenue source and the sale volume was 497,595 CNY in 24 h. Compared with that of the TP, the profit of the WITP is more than the waste-incineration entrustment fee (390,647 CNY/24 h) and the reduced cost (255,781 CNY/24 h) because of the use of MSW for steam generation, leading to a reduction in landfills. In terms of the cost estimation, the cost performances of the TP and WITP mainly include the average 1-d facility construction and operation costs. Especially for the WITP, the cost of the fixed asset investment is considerably higher than that for the conventional TPs. The incineration construction and operating costs of the WITP are 128,050 and 372,045 CNY, respectively, which are substantially higher than that of the TP (28,720 and 153,014 CNY, respectively) in 24 h. However, because of the substantial shortening of the pipeline distance, the pipeline cost of the WITP (616 CNY) is also considerably lower than that of the TP (4562 CNY) in 24 h.

4. Discussion

Currently, most of the Chinese manufacturing enterprises' decarbonization strategy are limited by the efficiency of PV power generation and application; therefore, few enterprises could ignore the instability of onsite PV power and directly use onsite PV power in their production processes. PV power is typically used in the nonproduction processes, such as for powering air conditioners or lighting. Furthermore, as in the StE(a) scenario, no facilities are used to store the excess PV power. Theoretically, PV power can reduce a part of the \( \text{CO}_2 \) emissions; however, it has low cost-effectiveness for entire energy systems. Although the \( \text{CO}_2 \)-emission reduction of whole day can be 288 kg, the total cost would increase by 1142 CNY in 24 h. This study verifies the correlation between the cost and efficiency of using PV power. That is, the higher the use efficiency, the lower the use cost. Olczak and Komorowska (2021) verified this viewpoint using a private single-family house. Although the electricity generated from renewable energy sources costs less than the electricity produced in fossil-based units, to achieve a greater level of economic efficiency from a small PV installation, Lahnauoi et al. (2017) concluded that the tilt angle and orientation of PV panel are important factors that have an impact on increasing the use efficiency of PV power. Similarly, Al-Ghussain et al. (2018) indicated that the PV hybrid systems with lithium-ion batteries are more feasible and have higher efficiency for PV power application than the onsite PV systems without energy-storage.

As revealed by StE(b), it is effective to use surplus PV power during the day to supply or store heat for promoting the use of renewable power supply. Battaglia et al. (2017) demonstrated that a given civil house's energy system can reach net zero carbon emission using batteries and thermal storage tanks if only thermal storage and heat pumps are employed to meet the heat demand with PV power. In this case, grid electricity purchases can be reduced by 11%. Compared with a civil house's energy consumption, the energy consumption of the paint factory is considerably higher, and the usage of onsite PV power alone is not enough to achieve net zero carbon emission. It is easier to reduce the power and the steam purchased from the regional distributed energy supplier (TPP and TP, respectively) and reduction of fossil fuel by >54% in StE(b). Furthermore, by comparing the environmental and economic benefits of using StE(b) and StE(c), it was concluded that the thermal storage mode is better than the power storage mode. Battaglia et al. (2017) also revealed that although higher reductions can be realized by installing battery systems with high capacity, the advantage of thermal energy storage is more economic.

Only a few manufacturing plants are self-sufficient regarding power requirement owing to their onsite PV power-generation facilities. Expanding the PV power-generation capacity in the manufacturing areas is a top priority for the management department of the area. The StE(d) scenario proved that under the condition of sufficient PV power, the total \( \text{CO}_2 \)-emission reduction of the paint factory during energy consumption is the highest among all scenarios. However, although a PV power-driven electric heater can reduce \( \text{CO}_2 \) emissions, its economic performance is far behind the economic performance achieved by the direct incineration of fossil fuels, especially for the production of high-temperature heat. Efficient production of high-temperature heat using PV power should be investigated in the future.

Waste incineration for power generation is the most common approach to utilize waste. According to Yao et al. (2019), Beijing's GHG emission reduction target can be achieved through MSW incineration for power generation. Yazdani et al. (2020) performed an energy analysis to compare two real power plants: a conventional natural gas steam power plant and a plant that used MSW incineration for power generation. However, for manufacturing plants, Fujii et al. (2019) proposed and verified a more effective than used MSW incineration for power generation method, which involves transporting steam to a nearby factory and substituting it for the steam produced by the onsite boilers. In this case, energy saving is doubled compared with the case in which steam is directly used for power generation. In the analysis of the Tokyo Metropolis as the research target, Sun et al. (2018) demonstrated that MSW incineration for steam generation and supply for meeting regional energy demands is the most profitable option. However, few studies focused on the detailed analysis of waste incineration for steam

## Page 14

generation and supply for independent factories. This research gap was filled by our study. Compared with the conventional BaU scenario, the WtE scenario has a substantial advantage for the paint factory because the \(\text{CO}_2\)-emission reduction reached 17,994 kg and the cost decreased by 1428 CNY in 24 h (Fig. 9). Furthermore, for the district heating method, compared with the TP in the BaU scenario, the WITP performed better in terms of \(\text{CO}_2\) emissions and cost reduction. Although the cost of waste incineration is substantially higher than that of coal incineration, the generated steam can still be sold at normal market prices to replace the steam from coal incineration. Apparently, further promote the region's and the manufacturing plant's low-carbon processes. Based on the aforementioned discussion, this study provides some suggestions and advice on factories and regional energy management. Furthermore, some improvement directions are provided to achieve energy-saving goals and the \(\text{CO}_2\)-emission reduction of the entire manufacturing process.

From the factory perspective, according to the data analysis of the StE scenario via onsite PV power generation and application, the direct introduction of PV power in the factory without any energy-storage equipment could considerably reduce \(\text{CO}_2\) emissions; however, the emission reduction effect was insufficient. This is because the utilization efficiency of onsite PV power is very low. Although the onsite PV power hardly meets the total power demand of the factory at present, if the production load of the plant can be adjusted according to the onsite PV power-generation efficiency in daytime, the utilization efficiency of the onsite PV power can be further improved. However, the difficulty in adjusting the energy demand of a factory based on the PV power-generation efficiency in daytime is a technological limitation. The use of heat pumps is an effective strategy for solving this problem because solar energy can be converted into heat energy, which can be stored by heat pumps and thermal storage tanks. Then, the stored energy can be used at any time throughout the day. Comparing the PV power applications for carbon neutralization (e.g., StE(b) and StE(c)), the economic performance of the heat-storage mode was found to be much higher than that of the simple power storage mode. Additionally, if available, the use of the nearest WITP for district heating can be a good and cost-effective heating supply method.

From the regional perspective, increasing the regional PV power generation or introducing PV power from other regions are effective methods for improving the \(\text{CO}_2\)-emission reduction effect of the factories in the region. Simply increasing the PV power supply in the region cannot improve the utilization efficiency of PV power, which greatly reduces the cost performance. Therefore, cooperating with energy-storage facilities and high efficiency heat electrothermal conversion facilities, such as heat pumps, can directly improve the utilization efficiency of PV power. Thus, the expansion of the proportion of regional energy systems can be further promoted and the PV power scale of the whole society can be expanded. However, the proportion of PV power in the whole society is still exceptionally low and the district heating via waste incineration can only make up for a part of the heat-demand gap in factories. Furthermore, as an efficient method, it is ideal to reduce regional \(\text{CO}_2\) emissions by investing in the construction of WITPs in appropriate areas to supply heat to surrounding factories. According to the current policy support and analysis, the overall advantages of building WITP in industrial parks are considerably more than those of building TPs. However, due to the environmental impact of district heating via MSW incineration, the wishes of nearby residents for built WITPs must be considered.

From the perspective of the manufacturing industry sector, the basic forms of the energy demand in manufacturing industries are electricity and heat demands. The top priority for realizing carbon neutralization in the manufacturing industry is to reduce carbon emissions in the processes of electricity consumption and heat consumption. Renewable energy, such as the power generated using the PV technology, provides an ideal solution for power decarbonization. Although the efficiency of PV power generation is considerably affected by climate, batteries can effectively store PV power and thus improve the PV power–usage efficiency. However, at present, only onsite PV power generation is insufficient to meet the total electricity demand of the manufacturing industry, the green-power procurement network is still immature, and the policy and procurement prices change sharply. Therefore, it is necessary to improve the utilization efficiency of onsite PV power as much as possible. Through high-efficiency heat-generating equipment, such as heat pumps, good economic and environmental performances can be achieved. If combined with heat-storage facilities, onsite PV power system can further upgrade the efficiency of PV power application to further reduce the carbon emissions of the manufacturing industry. In addition, for the factories with a heat demand of \(>100^\circ \text{C}\) and the manufacturing factories that cannot obtain equivalent temperatures through heat pumps, the direct procurement of the surrounding waste-incineration heat can achieve ideal results with respect to the economic and environmental performances.

5. Conclusions

To study the possibility of \(\text{CO}_2\)-emission reduction using the PV technology and MSW incineration for energy generation, the \(\text{CO}_2\) emissions from the energy consumption in the BaU scenario were evaluated in 24 h. The low-temperature heat demand accounted for the highest proportion (80.5%) of the total energy consumption of the paint factory, followed by the high-temperature heat demand (16.4%) and the power demand (3.1%). In the StE scenario, the heat-storage mode of the PV power-driven heat pump exhibited the best cost-effectiveness; the \(\text{CO}_2\) emissions and cost were reduced by 12,057 kg and 2472 CNY per day, respectively. However, because of the capacity of the PV panel, the effect of the \(\text{CO}_2\)-emission reduction was poor during the period of low power-generation efficiency. In the case of sufficient PV power, the \(\text{CO}_2\)-emission reduction corresponding to the daily energy consumption of the factory reached 24,361 kg. However, because of the relatively low cost of fossil energy, especially when compared with the production of high-temperature LNG, the total cost of energy procurement in the case of the large-scale use of PV power was higher than that in the BaU scenario, such as the cost of grid-PV power procurement in StE(d) was \(>864 \text{ CNY}/24 \text{ h}\) higher than that with BaU. Finally, this study provides some suggestions for factory and regional energy management, including the use of PV power and waste-incineration heat. Particularly, from the perspective of the regional heat supply, waste-incineration heating has good economic and environmental performances both in the entire region and in the factories with heat demands. A win-win situation between the factory and WITP in the target region can be achieved through a rational construction of a regional energy network.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgment

This work was supported by the Environment Research and Technology Development Fund of Japan [grant number 3-1905, 1-1801] and the Environment Research and Technology Development Fund [grant number JPMEERF20193005] of the Environmental Restoration and Conservation Agency of Japan.

References

Al-Ghussain, L., Ahmed, H., Haneef, F., 2018. Optimization of hybrid PV-wind system: case study Al-Taifiah cement factory, Jordan. Sustain. Energy Technol. Assessments 30, 24-36. https://doi.org/10.1016/j.seta.2018.08.008. Association, China photovoltaic industry, 2019. China PV Industry Development Roadmap.

## Page 15

Table 1: Summary of the study's findings on the impact of COVID-19 on the global economy.

