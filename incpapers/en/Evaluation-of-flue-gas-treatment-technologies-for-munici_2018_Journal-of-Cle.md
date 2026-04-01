## Page 1

Evaluation of flue-gas treatment technologies for municipal waste incineration: A case study in Changzhou, China

Zongguo Wen<sup>a, b, *</sup>, Jinghan Di<sup>a, b</sup>, Shutong Liu<sup>c</sup>, Juan Han<sup>d</sup>, Jason Chi Kin Lee<sup>a</sup>

<sup>a</sup> State Key Joint Laboratory of Environment Simulation and Pollution Control (SKLESPC), School of Environment, Tsinghua University, Beijing, 100084, China  
<sup>b</sup> Key Laboratory for Solid Waste Management and Environment Safety (Tsinghua University), Ministry of Education of China, Tsinghua University, China  
<sup>c</sup> Civil and Environmental Engineering, School of Engineering, Stanford University, CA94305, USA  
<sup>d</sup> Everbright Environment Protection (China) Limited, Shenzhen, 518026 China

ARTICLE INFO

Article history:
Received 3 July 2017
Received in revised form 7 February 2018
Accepted 25 February 2018
Available online 2 March 2018

Keywords:
Life cycle assessment
Flue-gas treatment technologies
Municipal waste incineration

ABSTRACT

With increasing trends in using municipal waste incineration (MWI) technologies, more consideration has been given to the problem of harmful byproducts in its flue. In 2014, a new national standard for pollution control of municipal solid waste incineration was released by the Chinese government, which also gives guidance to local governments to establish their own standards. In order to evaluate whether the treatment technologies for MWI flue gas can both meet the new standard and have overall positive environmental impacts across whole life cycle, a waste life cycle assessment (LCA) was conducted for flue gas to compare treatment technologies employed in MWI plants. Based on a case study of a plant in Changzhou China, a model was established using three combinations of technologies: (a) Spray semi dry reactor + activated carbon + filter bag (Scenario 1); (b) Spray semi dry reactor + dry deacidification reactor + activated carbon + filter bag (Scenario 2); (c) selective non-catalytic reduction (SNCR) + spray semi dry reactor + dry deacidification reactor + activated carbon + filter bag (Scenario 3). The study has wide policy implications on how the industry is, or should be, regulated. Normalized results revealed that technologies used in Scenarios 1 and 2 had less overall impacts on the environment and less direct impact from emissions than those of Scenario 3. Energy-conservation and emission reduction index showed that Scenario 2 best fits current conditions and policy goals about energy consumption and air pollutant emission, despite recent regulations for the requirement of including SNCR in incineration plants. The most significant limiting factor is NOx, which is in alignment with the results of policy analysis. Integrated analysis showed that although Scenario 2 is the best choice under current circumstances, further improvement in technology are likely to meet with new standards. Policy-makers should comprehensively consider the environmental impacts of the entire life cycle instead of the one-size-fits all standard.

© 2018 Elsevier Ltd. All rights reserved.

1. Introduction

After development and renovation during the last century, municipal waste incineration (MWI) technology has now become widely used around the world (Wang et al., 2004; Yan et al., 2014). According to Ministry of Housing and Urban-Rural Development of the PRC, about 258 million tons of municipal waste was cleaned up in 2015, 94.10% of which was treated to remove hazardous portions (MOHURD, 2016). Of the non-hazardous portion of waste, incineration capacity in cities reached 38% nationally, and 51% in the eastern (more developed) region of China by 2015.

Management of MWI is a challenge to every local government (Yan et al., 2014). The Resource Conservation and Recovery Act stated the discussion over regulation of MWI in 1976 (Johnannessen, 1996). At its core, incineration can produce new harmful byproducts in flue gas, which is typically composed of acid gas, fly ash, heavy metals and dioxins that include polychlorinated dibenzo-p-dioxins (PCDDs), polychlorinated dibenzofurans (PCDFs), and dioxin-like polychlorinated biphenyls (dl-PCBs) (Pan et al., 2013). As they are all harmful, further treatment is generally required. Governments have played an important role in setting and

## Page 2

Abbreviations

LCA life cycle assessment
MWI municipal waste incineration
SNCR selective non-catalytic reduction
PED Primary Energy Demand
ECER energy-conservation and emission reduction
PCDDs polychlorinated dibenzo-p-dioxins PCDDs
PCDFs polychlorinated dibenzofurans
dl-PCBs dioxin-like polychlorinated biphenyls
CLCD Chinese Life Cycle Database
AP acidification potential
PED primary energy demand
GWP global warming potential
EP eutrophication potential
ADP abiotic depletion potential
RI respiratory inorganics
DLCs dioxin-like chemicals
NH₃ ammonia
CO(NH₂)₂ urea
[HNCO]₃ cyanatic acid

amending regulations and policies.

In June 2014, China promulgated the new national standard, GB 18,485–2014, to control pollution from municipal solid waste incineration (Ministry of Environmental Protection, 2014). The previous standard, GB 18,485–2001 (Ministry of Environmental Protection, 2001), allowed for much higher concentrations of pollutants in the flue gas compared to European standards EU1992 and EU2000/76/EC. New standards in GB 18,485–2014 narrowed the gap by substantially lowering the limits for pollutant discharges. Furthermore, the new standard expands the scope of its application from solely municipal waste to also include industrial waste.

However, the new standard does have limitations in meeting public expectations. Without special requirements for special areas, the one-size-fits all standard loses its ability to deal with diversity in the Chinese economy, for example in terms of economic affordability, environment carrying capacity and public tolerance (Wang, 2014). Moreover, in terms of controlling the environmental impacts of flue gas, GB 18,485-2014 stipulates hourly and daily mean values together to limit harmful emissions. In response to this, selective non-catalytic reduction (SNCR) was chosen to supplement existing treatment systems to meet the standard without considering its true effectiveness. As standards adopt the role of technological guides, great care is required to understand all aspects of environmental impacts, instead of just the direct output of flue gas to the environment. LCA is one methodology to quantitatively assess potential environmental impacts.

LCA compiles and quantifies the energy and materials used, and the waste discharged into the environment, and makes an integrated evaluation of these environmental burdens (Guinée, 2002). In the past few years, numerous LCA studies about waste incineration have been carried out on the energy production process (Vehlow, 2015), environmental impacts of emissions (Rimaiytė et al., 2007; Zhang et al., 2016), residue management options (Fruergaard et al., 2010) and technology selection (Chen and Christensen, 2010). These LCA studies have focused either on the amount of energy and emissions produced by incineration, or on its residue, and few on the targeted assessment of the flue gas scrubbing process after incineration. Past studies on flue gas scrubbing technologies have focused on evaluating a few technologies by comparing their emissions after treatment to current standards (Wang et al., 2005; Tao et al., 2017). However, none of these studies assessed their life cycle impacts via comprehensive and integrated index. Some researchers also concentrated on studying mechanisms of new methods (Hwang et al., 2014; López-Maya et al., 2014) or improvement of old ones (Liu, 2014). Cui et al. (2009) made a LCA comparison of two incineration flue gas scrubbing technologies, but only two kinds of semi-dry scrubbing technologies were assessed; no combined or complex technologies were included. What's more, studies on the comparison between different processes concentrate more on the technologies (Stasiulaitiene et al., 2016; Pozzo et al., 2017), rather than the policy implications behind how and which technologies are employed.

The focus of this study is the evaluation of the treatment technology for MWI flue gas, and the rationale of industry standard GB 18,485–2014. Specifically, life cycle assessment is used to find out whether adding SNCR, as the new standard requires, will have overall negative or positive environmental impacts. Data were collected from a demonstration project at a MWI plant in Changzhou; it tested three different arrangements of flue-gas scrubbing technologies, designated in this study in three different scenarios. These were all assessed and evaluated using the "cradle-to-grave" life cycle assessment approach. Taking into account China's unique circumstances, we used the nationally-developed integrated assessment index, energy-conservation and emission reduction (ECER), in this study for impact analysis, which includes six factors: Acidification potential, primary energy demand, global warming potential, eutrophication potential, abiotic potential, and respiratory inorganic. Environmental impact factors were also calibrated, and compared to the amount of emissions and consumption factors of China in 2010 to find out the significant ones. Contribution analysis and sensitivity analysis were used to calculate the processes most requiring improvement.

The innovation and novelty mainly focus on three aspects: (1) the combinations of technologies in the three scenarios are based on case studies rather than theoretical designs, the scenarios have been adopted by an MWI plant and are supported by empirical data; (2) this study assesses comprehensive environmental impacts based on China's current and planned environmental and energy policies, as the Energy Conservation and Emission Reduction (ECER) index; (3) the goal of this study is to policy-driven, that is scenarios aim to address policy implications for future improvement of MWI plants and the industry.

2. Method

2.1. Goals and scope

The goal of this study was to compare different technologies for flue gas treatment through life cycle assessment modeling of a MWI plant in Changzhou, China (China Everbright International Limited). Three waste treatment scenarios were evaluated within the same plant using different combinations of five flue-gas scrubbing technologies (Fig. 1). Scenario 1 was the base case that included a spray semi-dry reactor + activated carbon + filter bag. Scenario 2 included the exact same technologies with the addition of a dry deacidification reactor, that is spray semi-dry reactor + activated carbon + filter bag + deacidification reactor; and Scenario 3 added both dry deacidification as well as a Selective Non-Catalytic Reduction (SNCR) process (spray semi-dry reactor + activated carbon + filter bag + deacidification reactor + SNCR). All scenarios employ prevalent flue gas treatment technologies (Vehlow, 2015) commonly employed in China (See Supporting Information, Section 1 for a shortlist of plants in China and the technologies they use). A detailed description of each scenario and treatment processes can be found in Section 3.

## Page 3

Scope of the study included operation of flue gas treatment, taking into account inflows and outflows of materials and energy into the system of study. In order to standardize system inflows across all technologies under consideration, the volume of flue-gas emitted from the incinerator in 1 h (90,000 Nm\(^3\)) was used as the functional unit for all three scenarios. According to the testing results from Jiangsu Province Environmental Monitoring Center in 2012, the concentration of pollutants in the standard flue gas was 2020 mg/Nm\(^3\) of particulate matter, 500 mg/Nm\(^3\) of HCl, 242 mg/Nm\(^3\) of SO\(_2\), 400 mg/Nm\(^3\) of NO\(_x\), and 20 mg/Nm\(^3\) of CO. Other inputs into the model included slaked lime production, activated carbon production, transportation, energy generation, direct emission, industrial water and gas use, ammonia and others. The model did not consider setup of infrastructure for the three scenarios, as data was unavailable to make an accurate assessment.

2.2. Data collection

Primary data were collected for all foreground inputs into the treatment plant in Changzhou. This included flue gas volume and its pollutant concentration, material and energy inputs from the plant in Changzhou. Data were collected as an hourly average while the plant was in operation, which also captured internal recycling (i.e. of calcium neutralizing agents). Emissions data for each scenario were taken from the Changzhou Environmental Monitoring Center, measured as a concentration and applied to the average hourly discharge of waste gas to obtain a mass value for the functional unit. All data collected in the life cycle inventory are provided in the following section (2). For background processes, data inputs were taken from the Chinese Life Cycle Database (CLCD) (IT Knowledge & Education (IKE) and Sichuan University, 2012), and Ecoinvent 3.0 (Ecoinvent Centre, 2013).

## Page 4

Table 1  
Policy goals and reference values for the calculation of ECR.

| Indicator                  | Policy goals (T\(_i\))\(^a\) | 2010 reference value (N\(_i\); in kg) |
|----------------------------|-----------------------------|-------------------------------------|
| Comprehensive Energy Consumption (coal-equivalents) | 16% | 3.02E+12 |
| Industrial Water Use        | 30% | 1.44E+14 |
| CO\(_2\)                    | 17% | 8.30E+08 |
| SO\(_2\)                    | 34% | 2.19E+10 |
| COD                      | 34% | 1.24E+10 |
| NH\(_3\)-N                  | 36% | 1.15E+09 |
| NO\(_x\)                   | 36% | 2.08E+10 |

\(^a\) Policy goals were extrapolated from the 12th 5-year plan on energy savings and emissions reduction (The State Council, 2012); they are listed here in relation to GDP.

2.3. Impact assessment

An attributional life cycle assessment model was constructed in eBalance Professional 4.7 (IT & Knowledge for Environment, Sichuan, China) for each of the scenarios. In conformance with standards for municipal waste treatment plants GB 18,485–2014, six (6) midpoint impact categories were chosen for this study. They include acidification potential (AP; using CML2002 methodology), primary energy demand (PED), global warming potential (GWP; IPCC2007), eutrophication potential (EP; CML2002), abiotic depletion potential (ADP; CML2002) and respiratory inorganics (RI; IMPACT2002+). An inventory of relevant substances that constitute each impact category is provided in Supporting Information, Section 2.

2.4. Normalization

This study used values of relevant pollutant emissions or material consumption in 2010, to represent the current environmental and energy situation, and as denominators to normalize each indicator using the following equations:

\[
K_i = \frac{A_i}{N_{Si}}
\]

\[
I = \sqrt[6]{\prod_{i=1}^{6} K_i}
\]

Where \(K_i\) is the normalized indicator for impact category \(i\); \(A\) represents results from the life cycle impacts assessment; and \(N_{Si}\) represents national pollutant emissions or material consumption in 2010 (Ministry of Environmental Protection, 2010); and \(I\) represents the integrated index of all six normalized indicators.

2.5. ECR index

The Energy Conservation and Emission Reduction (ECER) index is an integrated assessment index based on the “Twelfth Five Year Plan for National Economic and Social Development Outline” (The State Council, 2012). It takes both environmental indices, as well as policy goals into consideration. The ECR can be calculated with the following formula:

\[
S = \frac{7}{I} \sum_{i=1}^{7} \frac{A_i}{N_i}
\]

Where \(S\) represents ECR-adjusted results; \(N_i\) is the reference value for each impact category \(i\) in 2010; \(T_i\) represents policy goals set out in the 12th 5-year plan; and \(A_i\) are the life cycle impacts for each category. Constants in the equation (T\(_i\) and \(N_i\)) are provided in Table 1 below.

3. Life cycle inventory

Inputs into the model consists of flue gas, materials, and energy consumed during the treatment processes. The values of materials and energy entered into the system\(^1\) are averages of randomly selected hourly data from direct online field monitors, operating 24 h per day. Averaged measurements of pollutants in the flue gas are provided in Table 2 below.

Pollutants emitted during flue gas treatment system include atmospheric pollutants as well as solid waste generated from the process such as fly ash. Data regarding the concentration of pollutants emitted into the environment in each scenario comes from Monitoring Reports presented by the Changzhou Environment Monitor Center.

Primary data were collected for each of the three technologies. Results for the life cycle inventory are provided in Table 3 below, including anthropogenic inputs into the treatment processes, and outputs to the environment. Fly ash was produced as a by-product in each of the three scenarios, and was treated as positive impacts, displacing virgin fly ash production. A detailed description of each scenario and its utilized technologies is included subsequently.

Scenario 1. Semi-dry spray reactor + activated carbon + filter bag.

Scenario 1 utilizes a basic semi-dry scrubbing system, consisting of three processes in series. The first process is the semi-dry spray reactor. It involves spraying a concentrated lime solution into a reactor containing acidic gas. The spray condenses acidic pollutants out of the gas and the lime neutralizes it. Large particles sink to and are captured at the bottom of the reactor. Flue gas then moves to the second process, which uses activated carbon to remove pollutants via adsorption. Removal is effective for heavy metals, dioxins and other organic matter. The final process uses filter bags to remove fine particulate matter such as dust and fly ash. At present, most MWI plants in China use this setup to treat emissions caused by waste incineration. Because the lime solution is atomized as a reagent, purification efficiency of the semi dry reaction is better

\(^1\) provided by China Everbright International Ltd., Changzhou.

\(^2\) The functional unit of the model is based on 1-h flue gas flow, it can be assumed that all material entered into the system per hour is equal to the material cost for 1 functional unit of flue gas.

\(^3\) Data Source of Air Pollutants Output Values: Monitoring Report on April 16, 2010, November 21, 2011 and May 24, 2012, by Changzhou Environment Monitor Center.

\(^4\) The indicator values in this table are specified in dry flue gas containing 11% \(O_2\) under the normal temperature-pressure (NTP) as the reference value conversion.

\(^5\) Values of HCl, HF, SOx, NOx and CO represent hour averages in GB18485-2001 yet daily averages in GB18485-2014, EU 1992 and EU2000; Other pollutants are determined by averages.

\(^6\) The duration at highest degree of Lingeman blackness shall not exceed 5 min in 1 h.

## Page 5

Table 3 Material/Resource inputs and outputs for flue-gas scrubbing technology.  

<table>ItemsUnitScenario 1Scenario 2Scenario 3<td rowspan="10">Input<td rowspan="10">EmissionsSlaked limekg1.25E+021.25E+02Activated carbonkg6.67E+006.67E+00Industrial Waterkg1.78E+061.78E+06ElectricitykWh2.00E+013.00E+01Compressed gaskg4.27E+026.40E+02Ammoniakg--Transportationt-km2.00E+022.00E+02Particle matterskg1.46E+008.64E-01HClkg3.73E+009.99E-01SO2kg9.00E-029.00E-02<td rowspan="5">Output3<td rowspan="5">EmissionsNOxkg3.40E+012.95E+01COkg9.00E-039.00E-03Hgkg8.02E-051.15E-04Crkg5.96E-043.40E-03Pbkg2.10E-021.15E-02By-productFly ashkg1.50E+041.50E+04</table>  

than dry treatment, and can reach purity levels of 95- 99%.  

Our data came from the Changzhou MWI plant, the core equipment of which was produced by Seghers Co. Ltd (Belgium). Semidry technologies are widely used in China, primarily due to its affordability. The technology is able to remove dioxin- like chemicals (DLCs), which are the most harmful components of MWI (Wang et al., 2005). Unfortunately, it still has some issues in removing organic pollutants, which have led to the limited use of semidry technologies in developed countries such as Germany, where environmental controls are more stringent.  

Scenario 2. Spray semi dry reactor + dry deacidification reactor + activated carbon + filter bag.  

In addition to the base treatment system, Scenario 2 includes a dry deacidification reactor situated between the semi dry reactor and activated carbon unit. This reflects modifications to the Changzhou MWI plant in 2011. It was officially put into operation to reduce the emission of HCl and \(\mathrm{SO}_2\) to align with EU standards in 2000 (HCl<10mg/Nm \(^3\) , \(\mathrm{SO}_2 < 50 \mathrm{mg / Nm}^3\) ). The optimum reaction temperature of dry deacidification is about 150 \(^\circ \mathrm{C}\) . Effluent temperature of the semi dry reaction tower also has to be set at the same temperature, such that a water spraying cooling device had to be added to the top of the original semi dry reaction tower. \(\mathrm{Ca(OH)}_2\) powder is sprayed into the dry deacidification reactor to remove the remaining acid in the flue gas ( \(\mathrm{SO}_x\) , HCl etc.).  

Scenario 3. SNCR + semi dry reactor + dry deacidification reactor + activated carbon + filter bag.  

To further reduce emissions of nitrogen oxide and meet EU 2000/76/EC pollutant emissions standards (200mg/Nm \(^3\) ), a set of SNCR denitrification systems was installed in 2012 at the Changzhou incinerator.  

The selective non- catalytic reduction of NO, referred to as SNCR and first described by Lyon (1975), is a method to reduce NO in flue gas by injecting a Nitrogen- containing reductive species (Ostberg et al., 1997). The process is positioned upstream of the semi dry reactor, and aims to reduce NO to nitrogen ( \(\mathrm{N}_2\) ). The method can be applied using several different reductive species such as ammonia ( \(\mathrm{NH}_3\) ), urea ( \(\mathrm{CO(NH}_2)_2\) ) and cyanatic acid ([HNO] \(_3\) ) (Vehlow, 2015). The SNCR denitrification system at the Changzhou MWI plant uses a solution with 20% concentration of ammonia as the reducing agent. In accordance to the real- time situation of the combustion incinerator/boiler (including furnace temperature measuring numerical synthesis, the amount of steam, nitrogen oxide in flue gas, oxygen content and CO content), the system computes the jet formula in real time. It then accurately and automatically injects the reduction agent into the boiler flue that enables full reaction between nitrogen oxides and reduction agent and ultimately achieves flue gas denitrification.  

## 4. Life cycle impacts assessment  

### 4.1. Environmental impact  

Table 4 indicates the variable impact of the three technologies upon different environmental aspects. It can be concluded that although the most advanced technology (Scenario 3) did well in reducing AP, EP and RI as air quality indicators, while high values in the other 3 indicators show its shortcoming in energy savings, climate change and resource depletion. As for Scenario 1 and Scenario 2, results are quite opposite. Therefore, further comparison among the three scenarios is needed.  

### 4.2. Normalized assessment  

Fig. 2 shows results for each of the normalized impact categories. A declining trend is presented for impacts related to gaseous pollutants as the technology used in each process improves their removal efficiency. However, when taking other indicators into consideration, the results are different. If all normalized results are set with the same weight, the integrated value shows that the best choice in treatment technologies is in Scenario 1, with a slightly lower (suboptimal) option in Scenario 2. Not coincidentally, similar results are shown for PED, GWP and ADP, as energy consumption contributed significantly to each of those impact categories.  

### 4.3. ECR  

The ECER was calculated for each scenario to assess impacts through the lens of relevant environmental policies. Fig. 3 shows the total ECER for each scenario, broken down to contributing factors: materials/energy consumption, and pollutant discharges (aggregated, and denoted as 'flue gas'). Under this weighting, Scenario 3 has the largest impacts, followed by scenarios 1 and then 2.  

Pollutant emissions weighed heavily in China's 12th Five- Year Plan (Table 1). For this reason, foreground emissions in flue gas were the major contributors to ECER. However, there is a clear decreasing trend as more technologies are added (from Scenario 1 to 3) that remove pollutants prior to discharge. Industrial water use was also a prevalent policy goal. Here, contributions to ECER are a combination of water use and the embedded energy in water

## Page 6

Table 4  
Environmental Indicators for each scenario.

| Impact | Indicator | Scenario 1 | Scenario 2 | Scenario 3 |
|--------|-----------|------------|------------|------------|
| Acidification | AP (kg SO\(_2\)eq) | 2.09E-03 | 1.72E-03 | 1.67E-03 |
| Eutrophication | EP (kg PO\(_4^{3-}\)eq) | 4.15E-04 | 3.77E-04 | 2.86E-04 |
| Respiratory Impacts | RI (kg PM\(_{2.5}\)eq) | 3.81E-04 | 3.50E-04 | 3.01E-04 |
| Primary Energy Demand | PED (kgce) | 8.75E+01 | 1.31E+02 | 1.75E+03 |
| Global Warming | GWP (kg CO\(_2\)eq) | 5.36E-02 | 5.38E-02 | 9.31E-02 |
| Resource Depletion | ADP (kg antimony eq.) | 3.39E-07 | 3.51E-07 | 2.08E-06 |

![Graph](image)

Note: ADP: Abiotic depletion potential; AP: Acidification potential; PED: Primary energy demand; EP: Eutrophication potential; GWP: Global warming potential; RI: Respiratory impacts; ECER: Energy conservation and emissions reduction

treatment and transportation. Similarly, compressed gas also played a major role in ECER calculations, due to the embedded energy in the process. Altogether, it was found that Scenario 2 performs better in meeting ECER goals.

4.4. Contributions analysis

Contributions analysis aims to identify major sources that contribute to lifecycle impacts. Usually, the larger the contribution is, the greater the potential for improvement. Fig. 4 below shows the contribution of each process on impact categories in each scenario.

In all three scenarios, flue gas treatment (or lack of) has a significant influence on environmental indicators: AP, EP and RI and the composite index for ECER. Water use is the primary contributor to ADP, PED and GWP (Scenarios 1 and 2), and a significant contributor to GWP (Scenario 3), EP and ECER. As was explained in the previous section, this is primarily due to embedded energy needed to treat water. Lime consumption contributes moderately to each of the impact categories. It should be noted that the system in

![Graph](image)

Fig. 3. The total ECER (S) with contributions from different processes.

## Page 7

this case study did not include internal recycling of slaked lime. Compressed gas is a significant contributor to impact categories in Scenario 3, but relatively negligible in other scenarios. This is due to the higher use of compressed gas in the SNCR system. Activated carbon, electricity (from foreground processes) and transportation were found to be negligible across all scenarios. Raw data for the contributions analysis can be found in Supporting Information, Section 3. It shows that contributions to environmental impacts from flue gas is primarily from \(\text{NO}_x\) discharge. Other pollutant discharges were found to have relatively low impacts, save for HCl, which contributed minutely (3–10%) to acidification potential (AP).

4.5. Comparison with national standards

We compared emissions data in each scenario with emissions standards in both China (GB 18,485–2014) and Europe (Table 5). In Scenario 3, all testable indicators conformed to GB 18,485–2014. In Scenarios 1 and 2, only \(\text{NO}_x\) exceeded standards. For technical reasons, dioxin-like chemicals were not tested by the monitoring center.

Unlike Germany where certain treatment technologies, such as wet technologies, are required in plants (Hartenstein and Horvay, 1996), China's standard GB18485-2014 does not provide recommended treatment technology for flue gas treatment in MWI plants, but it does play a role in eliminating outdated technologies and facilitating new ones with emission concentration requirements. The output of Scenario 2 can meet all pollutant requirements except \(\text{NO}_x\), which is slightly above the limit. To meet the \(\text{NO}_x\) requirements, SNCR needs to be added to the system, as shown in Scenario 3. But this simple addition (or renovation) ultimately causes more negative impacts on the environment (Section 4.2) and does not align with policy goals (Section 4.3). This is the situation not only in the plant we studied but also exists in many other plants (Supporting Information), and can only be changed if policy makers take the life cycle impact of different technologies together with emission reduction and energy saving goals into consideration, and then make suitable standards or technology guidance accordingly.

5. Discussion

System boundaries for the model included operation of different flue gas treatment technologies without delving into differences in infrastructure; that is, the environmental impacts from producing the technological equipment. While this would have led to a more complete study, it likely would not have significantly changed the major outcome, which was to show that addition of SNCR may not decrease environmental impacts when considering the entire life cycle. If anything, expanding system boundaries to include the additional SNCR would further support that argument.

According to the LCA using the 6 indicators selected for this study, the most advanced treatment technologies (Scenario 3) performs best in reducing direct pollutant emissions, particularly with regards to \(\text{NO}_x\) reduction, as indicated by results for AP, EP and RI. However, the tradeoff was a significantly higher energy consumption, resulting in higher impacts of PED, ADP and GWP.

How this tradeoff is viewed (negatively or positively) depends a lot on how weightings for each impact category are made. In this study, we used two weighting methods to compare impacts. The first normalized each impact category to total yearly impacts in China (2010). The second included Chinese government policy goals (ECER). In both cases, Scenarios 1 and 2 were found to have significantly lower impacts than Scenario 3. Thus, when taking into account total life cycle impacts, implementation of SNCR can have more, not less environmental impacts.

This is because energy production has such a large environmental footprint, especially in China where coal dominates the energy mix. A look at energy/material inputs in each scenario

![Fig. 4. Results of the contributions analysis for the three scenarios (in %).](image-url)

## Page 8

Table 5 Concentration of main pollutants in Scenarios 2 and 3 compared with relevant standards.  

<table>IndicatorUnitScenario 1Scenario 2Scenario 3GB 18,485EU1992EU2000/76/ECPMmg/Nm³16.29.612.7203010HCl⁵mg/Nm³41.111.110.7505010HFmg/Nm³----21SOxmg/Nm³11398030050NOxmg/Nm³378328197300-200TOCmg/Nm³----2010COmg/Nm³0.10.1138010050Hgmg/Nm³8.91 × 10⁻⁴1.28 × 10⁻³9.9 × 10⁻⁵0.050.10.05Crmg/Nm³6.62 × 10⁻³3.78 × 10⁻²0.020.10.10.05Pbmg/Nm³0.2330.1280.041.0-0.5Other Heavy Metalmg/Nm³----60.5DLCngTEQ/Nm³---0.10.10.1Lingeman blackness⁶-&amp;lt;1.0&amp;lt;1.0&amp;lt;1.0---</table>

(Table 3) shows three major differences between scenarios 2 and 3, in ammonia, compressed gas and electricity consumption. Interestingly, it is the increased consumption of compressed gas (1200% higher in Scenario 3) that has the biggest impact on LCA results (Fig. 3), due to its embedded energy consumption.  

When considering ECER, Scenario 2 outperforms Scenario 1 as the optimal scenario. Although its energy consumption is slightly higher (shown by comparison of PED), its focus on reducing pollutant emissions helps it meet cleaner production policy goals as set in the Twelfth Five- Year Plan. This suggests that some mode of balance between energy/materials consumption and pollutant discharge is needed to most effectively reduce life cycle environmental impacts.  

Unfortunately, according to the newly launched Chinese standard GB 18,485- 2014, using the technologies in Scenario 2 may have problems in meeting \(\mathrm{NO_x}\) emissions standards, as the concentration of \(\mathrm{NO_x}\) in flue gas outputs is \(328\mathrm{mg / Nm}^3\) , slightly exceeding the \(300\mathrm{mg / Nm}^3\) standard. Thus, while Scenario 2 is the best choice overall, additional technologies are still needed to meet GB 18,485- 2014. This conundrum between meeting emissions standards and choosing the best available technologies is an issue with policy development. Understandably, policy- makers are trying to reduce emissions, but they do so through the narrow lens of foreground emissions only. Rather, governments and policy makers should perform further investigations to make decisions from the life cycle perspective when making policy and standards.  

## Acknowledgement  

AcknowledgementThe authors gratefully acknowledge the financial support from National Natural Science Fund for Outstanding Young Scholars of China (71522011) & General Programs (71774099), the "Twelfth Five- Year" National Key Research and Development Program of China (2011BAC06B10). The contents of this paper reflect the views of the authors and do not necessarily indicate acceptance by the sponsors.  

## Appendix A. Supplementary data  

Appendix A. Supplementary dataSupplementary data related to this article can be found at https://doi.org/10.1016/j.jclepro.2018.02.282.  

## References  

ReferencesIT Knowledge & Education (IKE) and Sichuan University, 2012. Chinese Life Cycle Database. IT Knowledge & Education (IKE), Shenzhen.Chen, D., Christensen, T.H., 2010. Life- cycle assessment (EASEWASTE) of two municipal solid waste incineration technologies in China. Waste Manag. Res. 28, 6- 519. Cui, F., Shi, M., Chen, D., 2009. Comparison of two kind of semi- dry incineration flue gas scrubbing technologies based on life cycle assessment (in Chinese). Building Energy Saving, Ventilation and Air Conditioning 79- 83. Ecoinvent Centre, 2013. Ecoinvent Data v3.0. Dubendorf: Swiss Centre for Life Cycle Inventories.Fruegaard, T., Hyks, J., Astrup, T., 2010. Life- cycle assessment of selected management options for air pollution control residues from waste incineration. Sci. Total Environ. 408, 4672- 4680. Guinée, J., 2002. Handbook on Life Cycle Assessment: Operational Guide to the ISO Standards. Kluwer Academic Publishers, New York.Hartenstein, H.U., Horvay, M., 1996. Overview of municipal waste incineration industry in west Europe (based on the German experience). J. Hazard Mater. 47 (1- 3), 00124- 00127. https://doi.org/10.1016/0304- 3894(95), 19- 30. Hwang, I.H., Takahashi, S., Matsuo, T., Matsuto, T., 2014. Decomposition of organochlorine compounds in flue gas from municipal solid waste incinerators using natural and activated acid clays. J. Air Waste Manag. Assoc. 64 (9), 1021- 1027. Johannessen, K.M., 1996. The regulation of municipal waste incineration ash: a legal review and update. J. Hazard Mater. 47 (1- 3), 383- 393. Liu, Y., 2014. Improving removal of PM2.5 by electrostatic precipitator with chemical agglomeration. J. Chem. Ind. Eng. 65 (9), 3609- 3616. López- Maya, E., Montoro, C., Colombo, V., Barea, E., Navarro, J.A.R., 2014. Improved \(\mathrm{CO_2}\) capture from flue gas by basic sites, charge gradients, and missing linker defects on nickel face cubic centered MOFs. Adv. Funct. Mater. https://doi.org/10.1002/adfm.201400795. ISSN: 1616301X, E- ISSN: 16163028. Lyon, RK. Method for the reduction of the concentration of NO in combustion effluents using ammonia. 1975. US Pat. 3,900,544. Ministry of Environmental Protection, 2001. Standard for Pollution Control on the Municipal Solid Waste Incineration (GB18485- 2001). http://www.sepa.gov.cn/image20010518/1535.pdf.Ministry of Environmental Protection, 2010. China Environmental Annual Report (in Chinese). 2010. http://zls.mep.gov.cn/hjtj/nb/.Ministry of Environmental Protection, 2014. Standard for Pollution Control on the Municipal Solid Waste Incineration (GB18485- 2014). http://kjs.mep.gov.cn/hjbhbz/bzwb/gtwh/gtfwwrkzbz/201405/W02014053051389708182.pdf.2015 Ministry of Housing and Urban- Rural Development of the PRC (MOHURD), 2016. Urban and Rural Construction Statistics Bulletin. accessed on July 3, 2017. http://www.mohurd.gov.cn/xytj/tzljsxytjgb/tjxxjtgb/201607/t20160713_228085.html.Ostberg, M., Dam- Johansen, K., Johnsson, J.E., 1997. Influence of mixing on the SNCR process. Chem. Eng. Sci. 52 (15), 2511- 2525. Pan, Y., Yang, L., Zhou, J., Liu, J., Qian, G., Ohtsuka, N., et al., 2013. Characteristics of dioxins content in fly ash from municipal solid waste in cinerators in China. Chemosphere 92, 765- 771. Pozzo, A.D., Guglielmi, D., Antonioni, G., et al., 2017. Sustainability analysis of dry treatment technologies for acid gas removal in waste- to- energy plants. J. Clean.

## Page 9

Wang, F., Hou, F., Liu, X., 2005. The disposal effect of gases produced by waste burning with the new cleaning technique (in Chinese). Refrig. Air Cond. 2, 56–59. Yan, M., Xiong, Z.H., Li, X.D., Hu, Y.J., 2014. Development trend and present status of municipal solid waste incineration in China and the US (in Chinese). Environ. Eng. 3, 87–91. https://doi.org/10.13205/j.hjgc.201403021. Zhang, Y., Zheng, X., Zhang, H., et al., 2016. Carbon emission analysis of a residential building in China through life cycle assessment. Front. Environ. Sci. Eng. 10 (1), 150–158.

