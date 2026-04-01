## Page 1

Tracking the life-cycle greenhouse gas emissions of municipal solid waste incineration power plant: A case study in Shanghai

Xiaoqu Han\textsuperscript{a}, Hongzhang Chang\textsuperscript{a}, Chuan Wang\textsuperscript{b, *}, Jun Tai\textsuperscript{b}, Sotirios Karellas\textsuperscript{c}, Junjie Yan\textsuperscript{a}, Lijie Song\textsuperscript{b}, Zhujie Bi\textsuperscript{b}

\textsuperscript{a} State Key Laboratory of Multiphase Flow in Power Engineering, Xi'an Jiaotong University, Xi'an, 710049, China
\textsuperscript{b} Shanghai Environmental Sanitation Engineering Design Institute Co. Ltd., Shanghai, 200232, China
\textsuperscript{c} Laboratory of Steam Boilers and Thermal Plants, National Technical University of Athens, 9, Heron Polytechniou Street, Zografou, 15780, Greece

ARTICLE INFO

Handling Editor: Panos Seferlis

Keywords:
Municipal solid waste incineration
Greenhouse gas emissions
Life-cycle assessment
IPCC
Waste separation

ABSTRACT

Municipal solid waste incineration (MSWI) has become the predominant waste-to-energy technology in China. The present work addresses an onsite greenhouse gas (GHG) emissions accounting approach for MSWI plants. A comprehensive life-cycle GHG emissions assessment model was developed and applied to a case study in Shanghai. Different methods (Method 1: CO\textsubscript{2} concentration measurement-based method; Method 2: O\textsubscript{2} concentration measurement-based method; and Method 3: Intergovernmental Panel on Climate Change (IPCC) 2006 guidelines-based method) were compared for calculating the fossil CO\textsubscript{2} emissions (FCO\textsubscript{2}E) originating from waste incineration. The results indicate that the deviations of FCO\textsubscript{2}E among different methods could be effectively reduced by modifying the dry matter (DM) content since the waste in China is commonly featured by high moisture content. Moreover, the life-cycle GHG emissions of MSWI in each month ranged from 11.2 to 622.4 kg CO\textsubscript{2}-eq/t MSW, in which FCO\textsubscript{2}E yielded the most significant impact. The seasonal characteristics of GHG emissions were directly related to variations in the waste components. In particular, a high plastics fraction in the waste streams after source separation contributed to high levels of GHG emissions originating from Chinese MSWI plants. It was demonstrated that GHG emissions increased by approximately 12.1 kg CO\textsubscript{2}-eq/t MSW with a 1% increase in the plastics fraction. Therefore, properly increasing the recycling rate of plastics and improving the power generation efficiency could effectively reduce the GHG emissions associated with MSWI.

1. Introduction

With the rapid population growth and urbanization, municipal solid waste (MSW) generation rates are steadily rising, reaching 0.24 and 2.24 billion tons in China (NBSC, 2021) and worldwide (World Bank, 2022), respectively. In recent decades, excessive reliance on landfilling for MSW management has continuously produced financial, environmental, and health problems (Song et al., 2022). To alleviate the pressure of waste management, incineration, biological treatment, and recycling are promising MSW treatment options (Liao et al., 2022). However, the waste treatment process is one of the major anthropogenic sources of greenhouse gas (GHG) emissions (Liu et al., 2021), contributing to 0.24 Gt CO\textsubscript{2}-eq in 2020 worldwide (IEA, 2022). Global warming attributed to GHG emissions notably impacts society, economy, and ecology (Zhang et al., 2022). The Chinese government is committed to the goal of achieving carbon peak by 2030 and carbon neutrality by 2060. Therefore, it is crucial to evaluate the potential of mitigating the GHG emissions produced in waste management.

Municipal solid waste incineration (MSWI) has become the predominant waste-to-energy technology in China (He and Lin, 2019), which accounting 62% of the total MSW treatment (NBSC, 2021). Evaluation of GHG emissions originating from MSWI has received extensive attention from researchers worldwide. Yang et al. (2012) investigated the GHG emissions associated with MSWI in different cities in China and found that the fractions of plastics and food waste in MSW were the critical factors influencing GHG emissions. Jeswani et al. (2013) noted that waste incineration (−0.179 t CO\textsubscript{2}-eq/t MSW) offered more significant GHG savings than those offered by landfilling (0.395 t CO\textsubscript{2}-eq/t MSW) disposal. Kourkoumpas et al. (2015) examined the GHG emissions originating from MSW direct combustion and refuse-derived fuel combustion, finding that the latter contributed to lower GHG emissions since the recovery of recyclable materials was taken into

## Page 2

consideration. Arena et al. (2015) compared the life-cycle environmental impacts of MSW combustion and gasification waste-to-energy units, disclosing the potential pathways (recovery of metals from bottom ash and the utilization of renewable biomass coke) for further mitigation of GHG emissions. Liu et al. (2017b) observed that incineration provided the best GHG reduction potential (−124 kg CO₂-eq/t MSW) among the typical waste management scenarios due to the highest energy recovery efficiency (19%). Chen (2018) investigated the GHG emissions originating from municipal or industrial solid waste treatment, involving incineration, finding that plastics and rubber exhibited the highest potential (11420 t CO₂-eq/yr) for GHG emissions. Pérez et al. (2018) evaluated the life-cycle carbon footprint of MSW treatment in Madrid, and the results showed that the carbon footprint of MSW treatment could be obviously reduced by improvements in the material separation and recovery processes. Guo et al. (2018) assessed the life-cycle environmental impacts of MSWI in industrial parks and found a significant reduction (32%) in GHG emissions compared with that from coal-fired combined heat and power generation. Yaman et al. (2020) comprehensively analyzed the GHG reduction potential of MSW treatment in Dammam and found that energy recovery from incineration could offset fossil fuel consumption. Wang et al. (2020) assessed the historical reductions in GHG emissions from MSW management in Nottingham due to technical improvements in various stages, such as waste collection, treatment, and material recycling. Michel Devadoss et al. (2021) examined the contribution of MSW management to GHG emissions in Malaysia and pointed out that an integrated approach involving recycling provided remarkable advantages in reducing GHG emissions originating from MSW management. Chen and Liu (2021) evaluated the potential GHG emissions from various waste-to-energy facilities (including landfilling and incineration) using a system dynamics model. One of the findings indicated that GHG emissions were highly sensitive to the recycling rate, dry matter content, and electrical efficiency. Liu et al. (2021) conducted a time-series analysis of historical GHG emissions associated with MSW treatment in Shanghai and the results showed that landfilling contributed to 81.88% of the total GHG emissions from 2005 to 2015. Xiao et al. (2021) found that improving the incineration ratio could reduce GHG emissions by 72.3% compared to those under the business-as-usual scenario in 2050. Bian et al. (2022) studied the GHG emissions from the waste sector of China during 2006–2019 and found that the proportion of GHG emissions from MSWI increased rapidly from 7.8% in 2006 to 22.4% in 2019. The majority of the previous studies on MSWI were performed considering a static process from a technological perspective. However, there is a lack of onsite GHG emissions monitoring of specific incineration facilities.

A comprehensive and accurate estimation of the GHG emissions associated with MSW should constitute a prerequisite for the design of appropriate GHG emissions mitigation policies (Li et al., 2022). To accurately measure the GHG emissions of MSWI facilities, CO₂, CH₄, and N₂O in incineration gases have been monitored. Kim et al. (2016) reported that the default values contained in the Intergovernmental Panel on Climate Change (IPCC) guidelines, as the world average value, could not moderately reflect the characteristics of GHG emissions originating from MSWI in a specific region. Hwang et al. (2017) estimated the GHG emissions at nine incineration facilities in Korea, underlying that the emissions estimated based on the IPCC default values were considerably higher than those estimated based on plant-specific emissions factors. Choi et al. (2018) continuously measured N₂O and CO₂ to evaluate the variability of emissions factors for different types of waste incinerators. Lee et al. (2018) employed different methods to calculate the climate-relevant CO₂ emissions originating from waste incineration and found that the IPCC method yielded a larger difference relative to the direct CO₂ measurement method. To the best of our knowledge and also based on recent reviews (Anshassi et al., 2021), there have been no comprehensive comparative investigations of GHG emissions originating from MSWI in China based on long-term tracking. Additionally, there is a lack of studies on the characteristics of GHG emissions associated with MSWI after waste separation throughout the entire year and the impact of waste characteristic changes in different seasons on GHG emissions. As a result, quantitative onsite analysis of the GHG emissions of MSW incineration power plants could shed light on the sustainable development of waste management in China.

Therefore, the objective of the present work was to track the life-cycle GHG emissions of typical MSWI plants in China, so as to provide an insight into the GHG emissions accounting approach for MSWI. To calculate the waste fossil CO₂ emissions factor (FCO₂EF), different methods are discussed, including a CO₂ concentration measurement-based method (Method 1), an O₂ concentration measurement-based method (Method 2), and IPCC 2006 guidelines-based method (Method 3). The indirect, direct, and avoided emissions associated with MSWI were considered using the life-cycle assessment (LCA) method based on long-term operational data monitoring. The seasonal GHG emissions characteristics under varying waste compositions were analyzed, and the important factors influencing the GHG emissions from MSWI were obtained. The results could help waste management sectors elucidate the GHG emissions characteristics of MSWI and develop reasonable pathways to mitigate GHG emissions.

2. Materials and methods

2.1. Case study

Shanghai is a famous megacity in China, with 8.7 Mt of MSW generation in 2020 due to its large population and rapid economic development (NBSC, 2021). To improve the effectiveness of the MSW management system (Khan et al., 2022), Shanghai pioneered the implementation of mandatory waste separation in July 2019 (Chen et al., 2020). Typically, waste streams are classified into the following categories: Wet waste, mainly comprising food, is collected for anaerobic treatment. Dry waste, consisting of plastics and rubber, food, and paper, is disposed of through incineration. MSWI is playing an important role in waste treatment. Therefore, a typical MSWI plant equipped with a continuous emissions monitoring system (CEMS) in Shanghai was selected as the study case. The main parameters and system specifications are given in Table 1.

2.2. Goal and scope definition

The LCA methodology is a well-recognized decision-supporting tool for evaluating the sustainability of energy systems from an environmental impact perspective (Han et al., 2023). The present work aims to address the onsite GHG emissions accounting approach for MSWI plants by developing a comprehensive life-cycle GHG emissions assessment model. The functional unit was defined as one ton of MSW, which has

Table 1
Technical description of the case incineration plant.

| Item | Technical specifications |
|------|---------------------------|
| Incinerator type | Reciprocating mechanical grate incinerator |
| Capacity, t/d | 2000 |
| Waste design heat value, kJ/kg | 6700 |
| Turbine type | Condensing steam turbine |
| Rated power, MW | 36 |
| Live steam pressure/ | 4.0/400 |
| temperature, MPa/°C |
| Air pollution control | |
| technologies | |
| Nitrogen oxides removal system | Selective non-catalytic reduction |
| Acid gas removal system | Dry de-accification and wet de-accification |
| Dioxins and heavy metal removal | Activated carbon adsorption |
| system | |
| Dust removal system | Bag filter |
| Leachate treatment | Anoxic-oxic membrane bioreactor combined with ultrafiltration |

## Page 3

been widely used in previous studies (Khandelwal et al., 2019). More specifically, MSW herein refers to the solid waste arising from household sources. Furthermore, ISO 14040–14044 standards (ISO, 2006a, 2006b) were followed. A schematic diagram of the life-cycle GHG accounting model boundary is depicted in Fig. 1. The GHG inventory included the most important energy-related greenhouse gases, e.g., \(\text{CO}_2\), \(\text{CH}_4\) and \(\text{N}_2\text{O}\), as listed in the Kyoto Protocol. According to the Standard for Pollution Control on the Municipal Solid Waste Incineration (MEE, 2014), leachate generated by waste is centrally collected and treated in an incineration plant, which can be directly discharged after treatment; while the residues need to be disposed of in a landfill. The GHG emissions linked to the construction and decommission of incineration plants were not considered.

2.3. GHG emissions associated with MSWI

The flowchart of the case incineration plant is illustrated in Fig. 2. The incineration of waste is achieved in three main sections: the combustion system, the boiler, and the flue gas treatment system. A CEMS is installed at the stack outlet to monitor the \(\text{CO}_2\) concentration, \(\text{O}_2\) concentration, and flue gas volume flow rate. Sampling and analysis of the waste entering the incineration plant are essential to obtain waste chemical characteristics. The GHG emissions associated with MSWI (\(\text{GHG}_{\text{MSWI}}\)) include indirect (\(\text{GHG}_{\text{indirect}}\)), direct (\(\text{GHG}_{\text{direct}}\)), and avoided emissions (\(\text{GHG}_{\text{avoided}}\)), which can be calculated as the total GHG emissions (indirect and direct emissions) minus the avoided emissions:

\[\text{GHG}_{\text{MSWI}} = \text{GHG}_{\text{indirect}} + \text{GHG}_{\text{direct}} - \text{GHG}_{\text{avoided}}\] (1)

2.3.1. Indirect emissions

The indirect GHG emissions associated with MSWI are produced at the stages of waste transportation (by diesel trucks), auxiliary fuel and materials consumption, and solid residues treatment. The average transportation distance from the waste transfer station to the plant was 25 km according to the field investigation. The materials consumed at the incineration plant are summarized in Table 2. In the present work, the solid residues (fly ash and bottom ash) generated from air pollution control systems and the combustion chamber were disposed of in a secure landfill. The transportation distance from the incineration plant to the secure landfill site was around 85 km.

2.3.2. Direct emissions

Direct emissions mainly include fossil \(\text{CO}_2\), \(\text{CH}_4\), and \(\text{N}_2\text{O}\) emissions originating from waste incineration, as well as the combustion of natural gas as an auxiliary fuel. \(\text{CH}_4\) and \(\text{N}_2\text{O}\) emissions were obtained by multiplying the relevant emissions factors by the corresponding global warming potentials (GWPs). Natural gas combustion (NGC) emissions were obtained by multiplying the natural gas consumption rate by the corresponding emissions factor. Moreover, \(\text{FCO}_2\text{EF}\) can be calculated via the following three methods.

1) Method 1: \(\text{CO}_2\) concentration measurement-based method

The \(\text{CO}_2\) emissions can be obtained directly by multiplying the \(\text{CO}_2\) concentration and flue gas volume flow rate. Consequently, \(\text{FCO}_2\text{EF}\) can be derived as:

\[
\text{FCO}_2\text{EF} = \left( \sum_{j=1}^{k} Q_j \times \frac{\text{CO}_2}{100} \times \frac{44}{22.4} \times 10^{-3} \times \frac{T_n}{T_j} \times \frac{P_j}{P_n} \right) \times \overline{\text{FCF}} \times \frac{1}{\text{MSW}}
\]

(2)

where \(\text{FCO}_2\text{EF}\) denotes the fossil \(\text{CO}_2\) emissions factor of waste incineration (kg \(\text{CO}_2\)-eq/t MSW), \(Q\) is the volumetric flue gas flow rate at the stack outlet (m\(^3\)/s), \(\text{CO}_2\) is the average carbon dioxide concentration at the stack outlet (volume%), \(k\) is the total number of incinerators, \(j\) is the incinerator number, \(T_n\) and \(T_j\) are the flue gas temperatures at the stack outlet under standard (273.15 K) and actual conditions, respectively, \(P_n\) and \(P_j\) are the flue gas pressures at the stack outlet under standard (101325 Pa) and actual conditions, respectively, \(\overline{\text{FCF}}\) represents the average fossil carbon fraction, and \(\text{MSW}\) is the amount of waste incinerated at the MSWI plant. Since the \(\text{CO}_2\) emissions associated with the NGC are included in the direct \(\text{CO}_2\) concentration measurement, these emissions should be subtracted from the calculation of fossil \(\text{CO}_2\) emissions (\(\text{FCO}_2\text{E}\)) originating from waste incineration.

2) Method 2: \(\text{O}_2\) concentration measurement-based method

As an alternative method to calculate the \(\text{CO}_2\) concentration at the stack outlet, the \(\text{O}_2\) concentration and waste elemental analysis can be measured. \(\text{FCO}_2\text{EF}\) can be obtained by substituting the \(\text{CO}_2\) concentration in Eq. (2) with:

Fig. 1. Schematic diagram of the LCA model to calculate the GHG emissions from MSWI.

## Page 4

Table 2  
Major materials consumed in the case incineration plant.

| Materials                  | Description                                                                 |
|----------------------------|-----------------------------------------------------------------------------|
| Natural gas               | For maintaining stable combustion, the start-up and shut-down of the plant |
| Acetylene                  | For incinerator soot blowing                                                      |
| Activated carbon           | For dioxin and heavy metal control                                                |
| Sodium hydroxide           | For acid gas control                                                              |
| Urea                      | For nitrogen oxides removal                                                      |
| Hydrated lime             | For acid gas control                                                              |
| Tap water                 | For the plant operation and the production of chemical solutions      |

\[CO_2 = 1000 \times \frac{2.0 \times C}{227.2 \times H + 95.5 \times C + 35.6 \times S + 8.7 \times N - 28.7 \times O}\]

\[\times \frac{20.9 - O_2}{20.9}\]

(3)

where \( C, H, O, N, \) and \( S \) are the carbon, hydrogen, oxygen, nitrogen, and sulfur contents (%), respectively, \( O_2 \) is the average oxygen concentration at the stack outlet (%), and 20.9 is the \( O_2 \) concentration in the atmosphere (%).  

3) Method 3: IPCC 2006 guidelines-based method  

The IPCC, 2006 guidelines-based method is adopted as Method 3, which is principally based on mass balance (IPCC, 2006). \( FCO_2EF \) can be calculated with the chemical characteristics of the MSW, which has the form:  

\[FCO_2EF = \sum_i (WF_i \times DM_i \times CF_i \times FCF_i) \times OF \times \frac{44}{12} \times 1000\]

(4)

where \( WF_i \) is the weight fraction of the waste type of component \( i \) in the MSW, \( DM_i \) is the dry matter content by weight in component \( i \) of the incinerated MSW, \( CF_i \) is the weight fraction of carbon in the DM of component \( i \), \( FCF_i \) is the weight fraction of fossil carbon in the total carbon of component \( i \), \( OF \) is the oxidation factor (100%), 44/12 is a conversion factor from \( C \) to \( CO_2 \), and \( i \) is the given component of the incinerated MSW.  

MSW is a mixed fuel of fossil and biogenic origins, in which the \( CO_2 \) emissions originating from the combustion of biomass materials contained in the waste are biogenic emissions that can be excluded from national total emissions estimates (IPCC, 2006). However, the CEMS could not distinguish whether \( CO_2 \) emissions were from biogenic or fossil sources. Therefore, an important indicator, average fossil carbon fraction (\( FCF \)), is defined to calculate the \( CO_2 \) emissions originating from fossil fuel-derived waste combustion in Methods 1 and 2, which can be expressed as:  

\[\frac{\sum (WF_i \times DM_i \times CF_i \times FCF_i)}{\sum (WF_i \times DM_i \times CF_i)}\]

(5)

where the default values of \( DM, CF, \) and \( FCF \) are usually obtained from the IPCC 2006 guidelines for National Greenhouse Inventories (Table 3). However, China is a developing country in which the waste composition and characteristics are different from those in developed regions or countries due to economic level, dietary habits, natural environment, and waste management policy. The proportion of food in waste usually exceeds 50% in China (Liu et al., 2017a). Therefore, such characteristics can lead to increased moisture content (MC) in MSW. A related study

## Page 5

Table 3Dry matter content (DM), carbon fraction (CF), and fossil carbon fraction (FCF).  

<table><td rowspan="2">MSW composition<td colspan="2">DM (% of wet weight)<td colspan="2">CF (%)<td colspan="2">FCF (%)Default (IPCC, 2006)Modified (Yang et al., 2018)Default (IPCC, 2006)Default (IPCC, 2006)Paper9056.8461Plastics10056.575100Rubber8456.56720Wood8552500Textile8056.55020Food4032380Metal10094.600Glass10097.600</table>  

showed that FCO2EF was most sensitive to the waste composition and moisture content (Choi et al., 2018). To improve the calculation accuracy of FCO2EF, modified DM values of individual waste fractions were obtained from Yang et al. (2018), in which the MC values of each component in mixed wastes from different cities in China were measured and evaluated to better represent the characteristics of Chinese waste.  

#### 2.3.3. Avoided emissions  

Avoided emissions refer to the GHG emissions released when electricity was produced by the conventional energy mix instead of waste incineration (Kourkoumpas et al., 2015). Energy recovery at the incineration plant of this case study only entails power generation because of the lack of a district heat supply demand in Shanghai. The power generated at the incineration plant is partly used to maintain the operation of systems (mainly including wastewater treatment and air pollution control system) and partly for the electricity output. Therefore, the electricity output is the primary factor that determines avoided GHG emissions, which is written as:  

\[\mathrm{GHG}_{\mathrm{avoided}} = P_{\mathrm{el}}\times \mathrm{GBEF} \quad (6)\]  

where \(P_{\mathrm{el}}\) is the electricity output intensity (kWh/t MSW), and GBEF is the grid baseline emissions factor (kg \(\mathrm{CO_2}\) - eq/kWh).  

The waste chemical characteristics and onsite monitoring data from the incineration plant were obtained via the methods listed in Table 4. Moreover, the emissions factors and data needed to calculate the GHG emissions associated with MSWI are presented in Table 5. Specifically, the IPCC 2021 method was employed in the SimaPro 9.3 software with Ecoinvent 3.8 database (Ecoinvent, 2021) to obtain the background data of the associated materials.  

Table 4Data sampling and analysis.   

<table>ItemMethodInstrumentInstrument typeSampling and waste compositionCJ/T 313-2009Electronic platform scaleTCS-150 (150 kg/50g)Moisture contentCJ/T 313-2009Electronic scalesYP6001NCJY/T 017-1996Elemental AnalyzerPE2400HJY/T 017-1996Elemental AnalyzerPE2400NJY/T 017-1996Elemental AnalyzerPE2400SJY/T 017-1996Elemental AnalyzerPE2400OJY/T 017-1996Elemental AnalyzerPE2400CO2 concentration-CEMSMCS 100FTO2 concentration-CEMSMCS 100FTFlue gas flow rate-CEMSMCS 100FT</table>  

Table 5Emission factors and data used to calculate the GHG emissions associated with MSWI.   

<table>ItemValueUnitReferenceGBEF (East China)0.5896kg CO2-eq/kWhMEE (2019)Waste collection9.60kg CO2-eq/tYang et al. (2012)Transportation3.09E-01kg CO2-eq/ (t·km)Ecoinvent (2021)Provision of natural gas7.63E-01kg CO2-eq/Nm³Ecoinvent (2021)Provision of tap water1.03E-03kg CO2-eq/kgEcoinvent (2021)Provision of acetylene5.75kg CO2-eq/kgEcoinvent (2021)Provision of phosphoric acid1.34kg CO2-eq/kgEcoinvent (2021)Provision of activated carbon3.06kg CO2-eq/kgEcoinvent (2021)Provision of sodium hydroxide3.91E-01kg CO2-eq/kgEcoinvent (2021)Provision of urea5.79E-01kg CO2-eq/kgEcoinvent (2021)Provision of hydrated lime8.73E-01kg CO2-eq/kgEcoinvent (2021)Combustion of natural gas2.46kg CO2-eq/Nm³Ecoinvent (2021)Fly ash treatment30.0kg CO2-eq/tYang et al. (2012)Bottom ash treatment11.5kg CO2-eq/tIPCC (2006)CH4 emission factor0.2E-06t CO2-eq/t MSWIPCC (2006)N2O emission factor4.7E-05t CO2-eq/t MSWIPCC (2006)GWP of CH428t CO2-eq/t CH4IPCC (2013)GWP of N2O265t CO2-eq/t N2OIPCC (2013)</table>  

## 3. Results and discussion  

### 3.1. Data collection and life-cycle inventory  

The operational data of the case incineration plant in the whole year of 2021 was recorded in the present work. Waste components were obtained by sampling the waste entering the incineration plant several times per month. The monthly average compositions and chemical characteristics of the waste entering the incineration plant were determined before the storage bunker, which are given in Fig. 3 and Table 6, respectively. The \(\mathrm{CO_2 / O_2}\) concentrations and flue gas flow rate were recorded at 10- min intervals at each incinerator stack outlet to calculate FCO2EF (Table S1). The consumption data of auxiliary materials were recorded manually every day. Abnormal data were screened according to the actual operating conditions of the incineration plant. The life- cycle inventory (LCI) for the calculation of the life- cycle GHG emissions associated with MSWI in each month is provided in Table S2.  

### 3.2. Comparison of different methods for FCO2EF  

#### 3.2.1. Moisture content and carbon fraction by different methods  

The IPCC, 2006 guidelines based- method is normally based on the conservation of mass. Therefore, the deviation between the total carbon fraction (CF) of mixed waste calculated by \(\sum \mathrm{WF}_i \cdot \mathrm{DM}_i \cdot \mathrm{CF}_i\) and the measured carbon content can be analyzed to verify the feasibility of the proposed DM modifying method. Likewise, the MC of mixed waste obtained by \(\sum \mathrm{WF}_i \cdot (1 - \mathrm{DM}_i)\) can also be compared with that obtained by measurements. Fig. 4 presents the comparison between the MC and CF values of mixed waste calculated based on different DM values and the actual measured values. The differences between the estimated MC based on the usage of the default DM values and sampling analysis varied between 20.7% and 71.4% (Fig. 4(a)). In contrast,

## Page 6

Table 6
Chemical characteristics of MSW.

| Month | Ultimate analysis (% of wet weight) | MC (%) |
|-------|-------------------------------------|--------|
|       | C | H | O | N | S |
| Jan.  | 22.66 | 3.22 | 10.02 | 0.56 | 0.39 | 54.03 |
| Feb.  | 23.26 | 2.90 | 10.01 | 0.61 | 0.36 | 53.55 |
| Mar.  | 20.98 | 3.07 | 11.25 | 0.46 | 0.43 | 45.59 |
| Apr.  | 21.21 | 3.36 | 8.88 | 0.62 | 0.44 | 49.61 |
| May   | 13.65 | 2.35 | 10.75 | 0.50 | 0.35 | 59.98 |
| Jun.  | 11.04 | 1.79 | 6.37 | 0.42 | 0.24 | 69.98 |
| Jul.  | 13.04 | 2.27 | 8.74 | 0.35 | 0.31 | 65.02 |
| Aug.  | 16.03 | 2.50 | 6.60 | 0.44 | 0.31 | 55.98 |
| Sep.  | 26.95 | 3.80 | 1.12 | 0.59 | 0.51 | 37.03 |
| Oct.  | 26.48 | 3.99 | 9.09 | 0.24 | 1.11 | 50.14 |
| Nov.  | 11.32 | 1.70 | 4.71 | 0.30 | 0.48 | 70.71 |
| Dec.  | 17.12 | 2.75 | 6.71 | 0.56 | 0.64 | 59.76 |

and an overestimation of the carbon fraction in the waste in China due to the difference in MC of waste. One reason is that the high percentage of food leads to the high MC in waste. In addition, vegetable debris and cooking liquids are usually mixed with waste, which is another reason for the high MC in MSW. Such living habit is a common phenomenon in East Asia (Lu et al., 2017). It is hence reasonable to employ the DM modifying method to obtain FCO₂EF.

3.2.2. FCO₂EF and FCO₂E by different methods
The FCO₂EF of waste incineration obtained by the different methods are displayed in Fig. 5. It can be found that FCO₂EF obtained by Method 3 significantly differed from those obtained by the other two methods when the default DM values were used (Fig. 5(a)). The difference in FCO₂EF calculated based on Methods 3 and 1 varied between 2.6% and 91.5%. In contrast, the difference in FCO₂EF between Methods 2 and 1 ranged from 1.1% to 10.0%. The accuracy of FCO₂EF estimated by Method 3 depended on the composition of the waste. When the modified DM values were adopted, the differences in FCO₂EF between Methods 3 and 1 ranged from 4.4% to 50.0% (Fig. 5(b)). The largest difference was reduced from 91.5% to 50.0%. For both Methods 1 and 2, the change in the DM values only affected the calculation of FCF, so the difference between these two methods remained almost constant.

Fig. 6 shows the FCO₂E values associated with waste incineration estimated via different methods throughout the entire year. It can be noted that the usage of the default DM values recommended by the IPCC 2006 guidelines could result in large differences in the FCO₂E values. In contrast, when the modified DM values were applied in the calculation, the FCO₂E values calculated with Method 3 decreased by 1.88 × 10⁵ t CO₂-eq/yr. Alternatively, the FCO₂E values calculated with Methods 1 and 2 only decreased by 3.28 × 10⁴ and 3.09 × 10⁴ t CO₂-eq/yr, respectively. The results indicated that the differences in the DM values had a significant impact on the calculation of FCO₂EF and FCO₂E via Method 3. A study conducted by Lee et al. (2018) showed that the IPCC method (Method 3) had a higher difference of 13% relative to that of the direct CO₂ measurement method (Method 1). Besides, the results by Hwang et al. (2017) also indicated that the GHG emissions estimated by IPCC default values were higher than those by the plant-specific

(a) MC of mixed waste

(b) CF of mixed waste

(c) FCO₂E values calculated with Method 3

(d) FCO₂E values calculated with Method 1

(e) FCO₂E values calculated with Method 2

(f) FCO₂E values calculated with Method 1 and 2

(g) FCO₂E values calculated with Method 3 and 1

(h) FCO₂E values calculated with Method 1 and 2

(i) FCO₂E values calculated with Method 3 and 1

(j) FCO₂E values calculated with Method 1 and 2

(k) FCO₂E values calculated with Method 3 and 1

(l) FCO₂E values calculated with Method 1 and 2

(m) FCO₂E values calculated with Method 3 and 1

(n) FCO₂E values calculated with Method 1 and 2

(o) FCO₂E values calculated with Method 3 and 1

(p) FCO₂E values calculated with Method 1 and 2

(q) FCO₂E values calculated with Method 3 and 1

(r) FCO₂E values calculated with Method 1 and 2

(s) FCO₂E values calculated with Method 3 and 1

(t) FCO₂E values calculated with Method 1 and 2

(u) FCO₂E values calculated with Method 3 and 1

(v) FCO₂E values calculated with Method 1 and 2

(w) FCO₂E values calculated with Method 3 and 1

(x) FCO₂E values calculated with Method 1 and 2

(y) FCO₂E values calculated with Method 3 and 1

(z) FCO₂E values calculated with Method 1 and 2

(a) MC of mixed waste

(b) CF of mixed waste

(c) FCO₂E values calculated with Method 3

(d) FCO₂E values calculated with Method 1

(e) FCO₂E values calculated with Method 2

(f) FCO₂E values calculated with Method 1 and 2

(g) FCO₂E values calculated with Method 3 and 1

(h) FCO₂E values calculated with Method 1 and 2

(i) FCO₂E values calculated with Method 3 and 1

(j) FCO₂E values calculated with Method 1 and 2

(k) FCO₂E values calculated with Method 3 and 1

(l) FCO₂E values calculated with Method 1 and 2

(m) FCO₂E values calculated with Method 3 and 1

(n) FCO₂E values calculated with Method 1 and 2

(o) FCO₂E values calculated with Method 3 and 1

(p) FCO₂E values calculated with Method 1 and 2

(q) FCO₂E values calculated with Method 3 and 1

(r) FCO₂E values calculated with Method 1 and 2

(s) FCO₂E values calculated with Method 3 and 1

(t) FCO₂E values calculated with Method 1 and 2

(u) FCO₂E values calculated with Method 3 and 1

(v) FCO₂E values calculated with Method 1 and 2

(w) FCO₂E values calculated with Method 3 and 1

(x) FCO₂E values calculated with Method 1 and 2

(y) FCO₂E values calculated with Method 3 and 1

(z) FCO₂E values calculated with Method 1 and 2

(a) MC of mixed waste

(b) CF of mixed waste

(c) FCO₂E values calculated with Method 3

(d) FCO₂E values calculated with Method 1

(e) FCO₂E values calculated with Method 2

(f) FCO₂E values calculated with Method 1 and 2

(g) FCO₂E values calculated with Method 3 and 1

(h) FCO₂E values calculated with Method 1 and 2

(i) FCO₂E values calculated with Method 3 and 1

(j) FCO₂E values calculated with Method 1 and 2

(k) FCO₂E values calculated with Method 3 and 1

(l) FCO₂E values calculated with Method 1 and 2

(m) FCO₂E values calculated with Method 3 and 1

(n) FCO₂E values calculated with Method 1

## Page 7

concentration, and flue gas flow rate to estimate FCO₂EF using Methods 1 and 2. However, these data were affected not only by the waste chemical characteristics but also by combustion chamber and operating conditions, including the shut-down, start-up, and maintenance. For example, Shanghai experiences the rainy season with frequent climate changes in August, September, and October. Climate change can indirectly affect the living habits of residents and then lead to changes in waste characteristics. Firstly, the living and dietary habits of residents can directly affect the physical composition of MSW. Secondly, the carbon content of MSW is closely related to the physical composition of MSW, which is an important factor for the CO₂ emission potential of MSW combustion. Similarly, the composition of MSW also affects the lower heating value, which will affect the operating condition of the combustion chamber. Therefore, FCO₂EF was more variable in these three months and relatively stable in the other months. Moreover, the trend of FCO₂EF calculated by Method 2 generally agreed with that by Method 1 due to the strong negative correlation between the CO₂ and O₂ concentrations (Lee et al., 2018). When the modified DM values were adopted, Method 3 could satisfy the need for the convenient calculation of FCO₂EF. However, compared to Method 3, the impact of climate change on FCO₂EF could be quickly reflected in Methods 1 and 2. The employment of Method 1 is essential for the accurate assessment and monitoring of FCO₂EF from waste incineration facilities. Alternatively, the majority of MSWI plants cannot afford to implement direct CO₂ measurement. Hence these results indicated that O₂ measurement can be a sensible alternative. The \(^{12}C\) detection of incineration flue gas can further improve the accuracy of Methods 1 and 2 in the future.

3.3. Life-cycle GHG emissions

3.3.1. Life-cycle GHG emissions in different months

The life-cycle GHG emissions associated with MSWI were analyzed based on FCO₂EF estimated by Method 1, as shown in Fig. 8. The detailed results are listed in Table S3. The total GHG emissions ranged from 179.5 to 820.8 kg CO₂-eq/t MSW, in which direct emissions were the dominant contributor (137.5–777.7 kg CO₂-eq/t MSW). Indirect emissions were only 39.7–43.1 kg CO₂-eq/t MSW. The avoided emissions associated with the substitution of electricity ranged from 164.0 to 221.3 kg CO₂-eq/t MSW. Consequently, GHGMSWI ranged from 11.2 to 622.4 kg CO₂-eq/t MSW. The GHG emissions originating from the MSWI demonstrated a typical seasonal pattern due to changes in plastics and food contents, which were induced by waste separation. After separation, food waste was collected and sent to anaerobic digestion facilities for centralized treatment. However, during the summer months (May, June, and July), the consumption proportion of food, such as vegetables and fruits, significantly increased. Consequently, a portion of food waste was sent to incineration plants for disposal due to the capacity limitations of anaerobic digestion facilities. The same phenomenon occurred in November and December due to the eating habits of the residents. In addition, the rising plastics content of MSW was an important cause of the high GHG emissions levels in August, September, and October due to the impact of waste separation and a decrease in the food waste content. Climate change and waste separation, which affect the physical composition of the MSW, were the main factors contributing to changes in the GHG emissions from MSWI.

Among the indirect emissions (Fig. 9(a)), the GHG emissions could be mainly attributed to waste collection (9.6 kg CO₂-eq/t MSW), waste transportation (7.7 kg CO₂-eq/t MSW), and consumption of hydrated lime (5.9–8.7 kg CO₂-eq/t MSW). Indirect emissions remained relatively stable and marginally affected by variations in the waste fractions. The percentage of indirect emissions in the total emissions ranged from 5.3% to 23.4%. In the solid residues treatment stage, transportation (5.5–8.5 kg CO₂-eq/t MSW) was the main factor causing the GHG emissions, which produced 66.3%–67.5% of the total GHG emissions in the solid residues treatment stage. The use of electric trucks could further reduce the GHG emissions from transportation.

## Page 8

In the direct emissions (Fig. 9(b)), \(FCO_2EF\) (121.2–762.3 kg \(CO_2\)-eq/t MSW) accounted for 88.1%–98.0%. Therefore, due to the incineration of plastics, it was a key factor influencing the level of GHG emissions originating from MSWI. In May, the plastics fraction was only 1.91%. Therefore, \(GHG_{MSWI}\) reached 11.2 kg \(CO_2\)-eq/t MSW. In contrast, MSWI produced the highest GHG emissions in October due to the highest percentage of plastics (52.39%). The percentage of food in waste reached 72.86% and 15.65% in May and October, respectively.

Therefore, accurate measurement of the percentage of plastics and food in waste is significant in determining the GHG emissions associated with MSWI.

3.3.2. Influence of plastics fraction

The GHG emissions associated with MSWI in different months were further analyzed as a function of the percentage of plastics in the waste, as presented in Fig. 10. It can be noted that the obtained results were

## Page 9

work, Malakahmad et al. (2017) and Chen (2018) reported relatively high GHG emissions associated with MSWI (around 250.0 kg CO\(_2\)-eq/t MSW). However, waste separation resulted in GHG emissions, which originated from MSWI exceeding 250.0 kg CO\(_2\)-eq/t MSW in 6 months in the present work. The average percentage of plastics in waste reached 47.89% during those 6 months. With the gradual increase in the number of anaerobic digestion facilities and the improvement in the waste separation awareness of residents, the phenomenon of mass burning of food waste would gradually decrease. Consequently, the level of GHG emissions associated with MSWI would further increase.

3.3.3. Influence of grid baseline emissions factor

The sensitivity of the GHG emissions from the incineration plant in this case study to GBEF was further investigated, as shown in Fig. 11. In the present work, the electricity output ranged from 278.1 to 375.3 kWh/t MSW. Variations in the grid structure could affect the GHG emissions associated with MSWI by influencing the avoided emissions. Typically, the power grid in China can be divided into six regional grids based on geographic location. The latest GBEF values ranged from 0.5089 to 0.7119 kg CO\(_2\)-eq/kWh (MEE, 2019, Table S4). GBEF was assumed by substituting the electricity produced by conventional fossil energy, with 50% generated by stock facilities and 50% generated by newly built facilities (Liao et al., 2022). The amount of waste treated at the incineration plant in this case study was \(6.38 \times 10^5\) t in 2021. The avoided emissions under the scenario of the North China regional grid reached \(1.55 \times 10^5\) t CO\(_2\)-eq/yr because the GBEF value was the highest, while those under the scenario of the South China regional grid were the lowest and reached \(1.11 \times 10^5\) t CO\(_2\)-eq/yr because the GBEF value was the lowest. Compared to those under the scenario of the East China regional grid, the differences in the GHG\(_{MSWI}\) values under the other regional grid scenarios ranged from 1.9% to 13.1%. Moreover, as GBEF further declines in the future, an increased plastics fraction would cause higher GHG emissions. Therefore, properly increasing the recycling rate of plastics waste and improving the power generation efficiency of incineration plants could effectively reduce the GHG emissions associated with MSWI.

4. Conclusions

The mitigation of the GHG emissions associated with waste management has become one of the most challenging issues in the rapid urbanization process globally. The present work constitutes the first attempt in China to track the onsite GHG emissions of MSWI power plants in real operation. A comprehensive life-cycle GHG emissions assessment model was developed, and a case study was conducted in a typical MSWI plant in Shanghai. Different methods for determining FCO\(_2\)E associated with waste incineration were compared toward deviation minimization. The seasonal GHG emissions characteristics with varying waste compositions were analyzed. The principal factors influencing GHG emissions were obtained, leading to the following conclusions.

1) The determination accuracy of FCO\(_2\)EF and FCO\(_2\)E associated with MSW incineration could be effectively improved by the proposed DM content modification method, mainly because waste in China is commonly characterized by high moisture content. Compared to the mean absolute differences in the FCO\(_2\)EF values obtained with Method 1, those obtained with Methods 2 and 3 were 6.3% and 24.6%, respectively. The results indicated that Method 3 was most sensitive to the DM content. The usage of DM default values recommended by the IPCC 2006 guidelines could induce FCO\(_2\)EF and FCO\(_2\)E to be overestimated.

2) Operational data-based life-cycle assessment indicated that direct emissions were the main contributors to the total GHG emissions. The GHG emissions associated with MSWI were within the range of 11.2-622.4 kg CO\(_2\)-eq/t MSW due to the change of the waste

## Page 10

components. The indirect emissions were relatively stable, ranging from 39.7 to 43.1 kg CO₂-eq/t MSW in each month. The avoided GHG emissions were sensitive to the grid electricity offset. Differences in the grid structure could affect the GHG emissions of MSWI by \(1.11 \times 10^5 - 1.55 \times 10^5\) t CO₂-eq/yr.

3) The considerably high GHG emissions after the implementation of waste separation were mainly attributed to the enhanced plastics fraction. It was indicated that the GHG emissions increased by approximately 12.1 kg CO₂-eq/t MSW with a 1% increase in the plastics fraction. MSWI also exhibited seasonal variations in the GHG emissions directly related to variations in the waste components. Therefore, increasing the recycling rate of plastics waste and improving the power generation efficiency of incineration plants exhibited a high potential for GHG emissions reduction, with the GBEF further declining in the future.

The present work was limited to evaluation of the life-cycle GHG emissions from MSWI plants based on real operational data. To further improve the reliability of evaluation results, a Chinese MSW compositions database should be developed to examine the influence of fuel characteristics on the GHG emissions of MSW incineration. More operational data of typical MSWI plants in different areas should be collected to verify the GHG emissions characteristics. The Chinese life-cycle database should be further established, involving all background data, to precisely evaluate the life-cycle GHG emissions of MSWI plants. Furthermore, a life-cycle environmental impact analysis based on the real tested data will be further carried out to explore the environmental sustainability of MSWI and possible improvements.

**CRediT authorship contribution statement**

Xiaoqu Han: Conceptualization, Investigation, Methodology, Data curation, Formal analysis, Writing – original draft. Hongzhang Chang: Investigation, Data curation, Visualization, Writing – review & editing. Chuan Wang: Investigation, Resources, Data curation, Writing – review & editing. Jun Tai: Validation, Writing – review & editing. Sotirios Karellas: Investigation, Writing – review & editing. Junjie Yan: Conceptualization, Writing – review & editing, Project administration. Lijie Song: Data curation. Zhujie Bi: Investigation, Writing – review & editing.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

The data that has been used is confidential.

**Acknowledgments**

This work was supported by the National Key R&D Program [No. 2018YFC1900700]; the Fundamental Research Funds for the Central Universities [No. xtr012019001]; and the Natural Science Basic Research Plan in Shaanxi Province of China [No. 2023-JC-YB-444].

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2023.136635.

**Abbreviations**

| CEMS | continuous emissions monitoring system |
|------|----------------------------------------|
| CF   | carbon fraction                        |
| DM   | dry matter content                       |
| FCF  | fossil carbon fraction                |

## Page 11

Table 1: Summary of the study's findings.  
<table>

## Page 12

X. Han et al.

