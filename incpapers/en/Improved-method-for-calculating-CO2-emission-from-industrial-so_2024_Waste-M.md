## Page 1

Improved method for calculating CO\(_2\) emission from industrial solid wastes combustion system based on fossil and biogenic carbon fraction

Gefei Liu\(^a\), Qunxing Huang\(^a,^b\), Kun Song\(^a\), Yu Pan\(^a\), Hong Zhang\(^b\)

\(^a\) State Key Laboratory of Clean Energy Utilization, Institute for Thermal Power Engineering, Zhejiang University, Hangzhou 310027, China
\(^b\) Zhejiang Hetai Thermal Power Corporation, Hangzhou, China

ABSTRACT

Waste-to-Energy (WtE) technology is the most effective solution for managing non-recyclable wastes through mass burning and energy recovery. Owing to the significant volumes of plastics in China’s industrial solid wastes (ISW), a large amount of greenhouse gases (GHG) is generated during the incineration process. Therefore, monitoring GHG emissions from WtE facilities is essential. Owing to the lack of suitable accounting models and characterized fossil carbon fraction (FCF) data, current studies use default values provided by the Intergovernmental Panel on Climate Change’s (IPCC), which increases calculation inaccuracies. Therefore, this study established an improved method to accurately account for carbon emissions during solid waste incineration by firstly using radiocarbon dating by accelerator mass spectrometry (AMS) technique to determine the FCF of the solid waste components in China. Monte Carlo analysis was employed to perform the sensitivity analysis, and the results indicated that there was a significant deviation between the measured value and IPCC’s default values of FCF, 3.2, 32.48, 93.39, 93.76, 90.49, and 93.8% for paper, cotton, synthetic textiles, artificial rubber, artificial leather, and plastics, respectively. By replacing coal with ISW in a \(2 \times 110 \, \text{t/h}\) circulating fluidized bed boilers, 9.251 \(\times 10^4 \, \text{t CO}_2\text{-eq}\) emissions were reduced, and the carbon emission factor reached 0.56 \(\text{t CO}_2\text{-eq/t waste}\). This study complements the research gap fossil carbon data of wastes in the IPCC guidelines and provides a more accurate and effective way to calculate carbon emissions during ISW incineration treatment.

1. Introduction

Solid waste utilization is one of the most promising ways to reduce CO\(_2\) emissions (Khan et al., 2022; Rajaeifar et al., 2017; Zhou et al., 2017). A total of 3.97 billion tons of industrial solid waste (ISW) was generated and 890 million tons disposed of in China by 2021 (China MEE, 2021). In China, waste disposal methods are mainly classified as landfill, incineration, and recycling, and so on (Duan and Li, 2016). Compared with direct landfills, incineration can effectively reduce greenhouse gases (GHG) emissions (Ji et al., 2016; Lee et al., 2019) without turning extensive lands into dump sites filled with waste, and has gradually become the main method of waste disposal method (Li et al., 2015). On the premise of comprehensive use of the existing coal-fired power plants, coal-fired power units coupled with solid wastes incineration technology have become one of the technical routes to achieve low-carbon operated coal-fired units in China. Circulating fluidized bed (CFB) is a feasible way to achieve significant solid waste mixed combustion owing to its excellent fuel applicability and wide range of fuel particle size distribution (Huang et al., 2020). Therefore, ISW co-combustion with coal in high-parameter CFB boilers does not only can achieve energy efficiency and energy recycling of wastes which provide a fuel alternative to coal, but also reduces CO\(_2\) emissions significantly.

The evaluation of GHG emissions from solid wastes treatment, particularly incineration has received increasing attention from scholars worldwide. Calculation methods for carbon emissions from solid waste incineration include the international accounting method developed by the Intergovernmental Panel on Climate Change (IPCC), life cycle evaluation method (LCA), clean development mechanism (CDM) methodology and the balance method (BM) (Pandey et al., 2011). Recent studies have primarily focused on the first two methods. The relevant studies are listed in Table 1. Furthermore, multi-criteria

Abbreviations: ISW, industrial solid wastes; WtE, waste-to-energy; MSW, municipal solid wastes; GHG, greenhouse gas; FCF, fossil fuel fraction; IPCC, Intergovernmental Panel on Climate Change; SWDS, solid waste disposal site; CC, carbon content; CO\(_2\)-eq, CO\(_2\) equivalent.

* Corresponding author.
E-mail address: hqx@zju.edu.cn (Q. Huang).

https://doi.org/10.1016/j.wasman.2023.12.001
Received 21 August 2023; Received in revised form 16 November 2023; Accepted 1 December 2023
Available online 5 December 2023
0956-053X/© 2023 Elsevier Ltd. All rights reserved.

## Page 2

Table 1A study of literature related to the calculation of GHG emissions of municipal solid waste (MSW) treatment (incineration).| Authors | Approach | Research Area | Found |
|----------|----------|--------------|-------|
| Yang et al. (2012) | IPCC | China | The fractions of food wastes and plastics in ISW were the most crucial factors affecting GHG emissions |
| Jeswani et al. (2013) | LCA | England | Incineration of wastes (−0.179 t CO₂-eq/t MSW) had greater GHG emission reduction potential than landfilling (0.395 t CO₂-eq/t MSW) |
| Arena et al. (2015) | LCA | Italy | Both MSW combustion and gasification had sustainable environmental performances, and developing technologies including recovery of metals from bottom ash and utilization of renewable biomass coke were beneficial to further GHG emission reduction. |
| Liu et al. (2017) | LCA | China | The incinerator had the best GHG reduction potential (−124 kg CO₂-eq/t MSW) among the typical waste treatment scenarios because of its highest energy recovery efficiency. |
| Nabavi-Pelesaraei et al. (2017) | LCA | Tehran, Iran | Daily GHG emissions from landfill and incineration were reckoned 4.499 × 10³ and 9.217 × 10⁴ kg CO₂-eq |
| Chen (2018) | IPCC | Taipei | The incineration of plastics and rubber produced the highest potential potential (1.142 × 10⁴ t CO₂-eq/yr) for GHG emissions. According to the LCA results, the carbon footprint of MSW treatment could be reduced dramatically by improving the process of energy recovery and material separation. |
| Pérez et al. (2018) | LCA | Madrid, Spain | Incineration and a material recovery facility with composting of MSW generated the least GHG emissions of −2.879 × 10⁵ t CO₂-eq/yr and −2.143 × 10⁵ t CO₂-eq/yr |
| Yaman et al. (2020) | IPCC | Dammam, KSA | GHG emissions from MSW were reduced by 0.21–1.08 t CO₂-eq/t MSW due to improvements in waste collection, treatment and material recovery and waste prevention. |
| Wang et al. (2020) | LCA | Nottingham, England | 6.89 Mt CO₂-eq were released by solid waste disposal site (SWDS) and an integrated approach involving recycling could provide obvious advantages in reducing GHG emissions from MSW treatment. |
| Michel Devados et al. (2021) | IPCC | Malaysia | Landfilling contributed to 81.88 % of the total GHG emissions in Shanghai from 2005 to 2015, while incineration had lower emission intensity than it. |
| Liu et al. (2021) | IPCC | Shanghai, China | GHG emissions from the waste sector increased just from 7.8 % in 2006 to 22.4 % in 2019 in China |
| Bian et al. (2022) | IPCC | China | GHG emissions of MSW in each month ranged from 11.2 to 622.4 kg CO₂-eq/t MSW. High plastics fraction contributed to high GHG emissions, for every 1 % increase in the proportion of plastic, the GHG emissions would increase by nearly 12.1 kg CO₂-eq/t MSW |
| Han et al. (2023) | LCA | Shanghai, China | |

decision support tools (Khoshevisan et al., 2020) are used to assess waste management systems from environmental aspects, energy and economic perspectives. Recent studies (Amid et al., 2021; Soltanian et al., 2022) have also applied exergetic methods to evaluate the environmental impacts of waste treatment systems, along with thermodynamic efficiency and cost reduction analysis. As one of the main methods to achieve sustainable development, the solid waste treatment will continue to enhance resource utilization efficiency and focus on developing more efficient and low-carbon energy disposal technologies in the future.

As solid wastes are generally composed of fossil and biogenic materials, only CO₂ emissions from fossil parts which are defined as fossil carbon fractions (FCF), are accounted for in greenhouse gas inventories (Fellner et al., 2007), IPCC has proposed default values for different categories of solid wastes (Edenhofer et al., 2011). Similarly, emissions from different ISW sources and the proportion of fossil carbon and biochar carbon in different ISW components are not considered for classification in the current IPCC models. The characteristics of ISW in China vary with composition at different periods, and the waste composition percentage varies spatially and temporally (Ding et al., 2021), leading to inaccurate results when directly applying the proposed parameters. For the analysis of fossil carbon, the \(^{14}C\), selective dissolution, and balance methods are commonly used (Staber et al., 2008, Kim et al., 2016) found that the FCF of solid wastes in Korea showed differences of over 10 % compared with the IPCC default value using \(^{14}C\) analysis. Jones et al. (2013) determined that the average FCF of solid waste samples in Sweden ranged between 23 % and 53 %. Fellner et al. (2007) proposed the BM to calculate real-time carbon emissions and waste components in waste incineration, which also focuses on the FCF of the wastes.

Gaps in the current literature remain. Firstly, large uncertainties and differences in the calculation of carbon emissions from solid wastes exist, due to lack of research on key parameters and specific emission factors for the actual situation of the accounted area. Second, studies on carbon emission reduction do not have an onset perspective (Li et al., 2022) and usually disregard relevant influencing emission factors. Moreover, studies on GHG emissions characteristics from annual ISW incineration and the impact of waste characteristics on GHG emission reductions in China are lacking. Therefore, this study established a method to accurately calculate carbon emissions during solid waste incineration process by firstly using radiocarbon dating to determine the FCF of solid waste components in China. After that, the Monte Carlo sensitivity analysis were used to determine the key parameters which significantly influenced the emission reduction potential.

2. Materials and methods

Data from the National Bureau of Statistics of China shows that the total annual ISW production increased by 64.8 % over the past ten years (NBS, 2021). Five industries papermaking, textiles, electric power, steel, and chemicals accounted for 76 % of ISW sources (Zhejiang Provincial Department of Ecology and Environment, 2022). The high calorific value properties of ISW makes it well-suited for co-processing with fossil fuels. To improve the use of ISW and reduce pollution and carbon emission, many coal-fired power plants have started using combustible ISW as a substitute fuel. An overall flowchart of the estimation process and methods used in this study is shown in Figure. S1.

2.1. Selection of facilities and fuels

To evaluate CO₂ emission reductions accurately, a typical ISW incineration thermal power plant in Zhejiang Province was selected by considering the fossil carbon ratio. Two 110 t/h circulating fluidized bed boilers were used for the co-combustion of waste and coal for heat and power cogeneration in this plant. The primary operating data of the plant are listed in Table S1.

## Page 3

2.2. Sampling and graphitization for \(^{14}C\) method

The ISW samples were classified into five categories according to the IPCC classification criteria. The results of the proximate and ultimate analyses are listed in Table S2. Proportion of each ISW type are listed in Table S3. To determine the fossil carbon content of the wastes, a multifunctional graphitization system was built in laboratory (Figure S2) and the sealed tube zinc reduction method for converting \(CO_2\) to graphite for subsequent accelerator mass spectrometry (AMS) \(^{14}C\) measurements was used (Xu et al., 2007).

First, the organic samples were combusted with CuO and Ag at 850 \(^\circ C\) for 12 h. \(CO_2\) was released using a combustion tube cracker. A liquid nitrogen cold trap was placed to freeze the water and a liquid nitrogen alcohol cold trap was used to freeze the \(CO_2\). The purified \(CO_2\) was transferred to a reaction tube that was sealed using a torch. For the graphitization reduction reaction, the tubes were placed inside a muffle furnace which was set to 500 \(^\circ C\) for 3 h and 550 \(^\circ C\) for 4 h.

For solid waste samples, the analysis began with the conversion of the carbon in the sample to gaseous \(CO_2\). The samples were combusted under pure oxygen and the flue gas was absorbed by 2.5 mol \(^{-1}/1\) NaOH solution. Subsequently, the \(NH_4Cl\) solution was dropped into the \(CO_2\)-absorbed solution to adjust the pH to about 10 to prevent precipitation of Sr (OH)\(_2 \cdot 8H_2O\) due to the strong alkalinity of the solution. A slightly excessive SrCl\(_2\) solution, preheated to 70 \(^\circ C\), was added to the \(CO_2\)-absorbed solution. The precipitated SrCO\(_3\) was filtered and dried at 105 \(^\circ C\) for 10 h (Tang et al., 2019). Finally, the \(SrCO_3\) sample was crushed and sealed to react with HCl and release \(CO_2\) for subsequent graphitization and sample preparation experiments.

2.3. Fossil carbon fraction analysis

Theoretically, modern biomass has 100 % radiocarbon content, whereas fossil fuels contain no radiocarbons. The \(^{14}C\) method can distinguish between fossil and biogenic (modern) carbon (Simpson et al., 2009). Therefore, the biogenic fraction is proportional to \(^{14}C\) content and can be determined (Mohn et al., 2008). The American Society for Testing and Materials (ASTM) D6866 is the standard for testing the carbon content of bio-based sources in solid, liquid and gaseous samples using radiocarbon techniques, including liquid scintillation counter (LSC), accelerator mass spectrometry (AMS), and isotope ratio mass spectrometry (IRMS). (American Society for Testing and Materials, 2016).

Compared to the other two methods, AMS has smaller statistical errors, more accurate measurement results, requires a small amount of sample, and can use approximately 1 mg of carbon for radiocarbon dating (Staber et al., 2008). By performing ionization acceleration of the sample atoms and analyzing their energy, momentum, and electric charge states, AMS can precisely measure the content of carbon isotopes 12C, which are stable isotopes, as well as 14C which is unstable and radioactive, and quantitatively analyze 14C. The modern reference standard used in radiocarbon dating is a known radiocarbon content equivalent to approximately the year CE 1950 and the biomass fraction was calculated by comparing the ratios of radioactive carbon isotopes \(^{14}C/^{12}C\) present in the standards and analysis samples (Kang et al., 2019) (Eq. (1), Eq. (2)).

\[
f_{M, sample} = \frac{\left(\frac{14C}{12C}\right)}{\left(\frac{14C}{12C}\right)_{AD1950}}
\]

(1)

\[
FCF = 100\% - \left(\frac{f_{M, sample}}{f_{M, bio}}\right) \times 100\%
\]

(2)

where \(f_{M, sample}\) is the promptly measured biogenic contribution; \(^{14}C/^{12}C\) sample represents the measured \(^{14}C\) abundance in the sample to be characterized, and \(^{14}C/^{12}C_{AD1950}\) represents the \(^{14}C\) activity of the atmosphere in 1950 (Palstra and Meijer, 2010).

2.4. \(CO_2\) emission reduction calculation

Co-combustion of wastes has three main sections: storage and pretreatment, combustion, and flue gas treatment systems. Sampling and analysis of the waste entering the incineration plant are essential to obtain waste chemical characteristics (Han et al., 2023).

Reduction of \(CO_2\) emissions is mainly achieved in two ways: disposal of waste at a SWDS instead of landfill, which avoids GHG emissions mainly \(CH_4\) from landfill processes and ISW incineration to generate heat and power which replaces most of the coal combustion, hence reducing \(CO_2\) emissions. Therefore, the \(CO_2\) emission reduction (ER) are related to two parts: the base scenario carbon emissions from landfill and fossil fuel combustion (BE), and the alternative scenario carbon emissions from using ISW as the main fuel source for the power plant (AE), which can be calculated using Eq. (3):

\[
ER = BE - AE
\]

(3)

2.4.1. Definition of boundary

The boundaries for the calculation of carbon emissions are shown in Fig. 1. The operation of a thermal power plant requires imported power and the input of solid waste transported from outside the plant site. The accounting boundaries around a plant refer to the types of sources covered by the inventory (Izumi et al., 2021). Direct \(CO_2\) emissions result from fuel combustion (including coal and solid wastes). Additionally, \(CO_2\) emissions from transportation fuel consumption by vehicles owned or controlled by the organization were included. The \(CO_2\) emissions from the purchased electricity consumed by the operation of the plant and transportation of the input fuel were also calculated as part of the inventory.

Emissions in the baseline scenario generally included the \(CO_2\) emissions from the combustion of fossil fuels for heating and supplying electricity to the grid. In addition, decays in discarded waste under aerobic/anaerobic conditions and their uncontrolled combustion of them for non-energy use were considered.

2.4.2. Baseline scenario carbon emissions

Using Eq. (4)-(22) to calculate the baseline scenario \(CO_2\) emissions:

\[
BE = BE_{HG,FC} + BE_{EL,FC} + BE_{ISW}
\]

(4)

\[
BE \text{ represents the carbon emissions under the base scenario (t } CO_2\text{-eq), } CO_2 \text{ released from fossil fuels for heating (BE}_{HG,FC} \text{ t } CO_2\text{-eq) (Eq. (5), Eq. (6)) and electricity (BE}_{EL,FC} \text{ t } CO_2\text{-eq) (Eq. (7)-(10)), and from natural stacking, decay or man-made burning of solid wastes (BE}_{ISW}, \text{ t } CO_2\text{-eq) (Eq. (11)-(13)) were also included.}
\]

\[
BE_{HG,FC} = \frac{HG_{P,ISW} \times EF_{CO_2,BLHG}}{\eta_{HG,BL}}
\]

(5)

\[
HG_{P,ISW} = HG_{P,total} \times \frac{\sum_i iSW_i \times NCV_{iSW,i}}{\sum_i iSW_i \times NCV_{iSW,i} + \sum_j FC_j \times NCV_{FC_j}}
\]

(6)

Where \(HG_{P,total}\) and \(HG_{P,ISW}\) are the total heat supply and the increased heat generated by solid wastes; \(EF_{CO_2,BLHG}\) is \(CO_2\) emission factor for baseline boilers using fossil fuels for heating and \(\eta_{HG,BL}\) is the efficiency of the boiler or air heater; \(i, j\) mean the types of solid wastes and fossil fuels; \(iSW_i, NCV_{iSW,i}, FC_j, NCV_{FC_j}\) denote the amount (dry basis, t), average low calorific value (kJ/t) for solid wastes and fossil fuels, respectively.

\[
BE_{EL} = EG_{PJ} \times EF_{BL,EL}
\]

(7)

\[
EF_{BL,EL} = \min\{EF_{grid,BM}, EF_{grid,CM}, EF_{BL,EG}\}
\]

(8)

## Page 4

Fig. 1. Boundary for carbon emissions calculation.

\[
EF_{grid,CM} = w_{BM} \times EF_{grid,BM} + w_{OM} \times EF_{grid,OM} \tag{9}
\]

\[
EF_{BL,EG} = \frac{EF_{FC,CO_2}}{NCV_{FC} \times \eta_{BL,EG}} \times \frac{44}{12} \times \frac{3.6}{1000} \tag{10}
\]

In terms of the principle of the method which follows conservative calculation for the carbon emission reduction, \( EF_{BL,EG} \) is determined by capacity marginal emission factor (\( EF_{grid,BM} \) t CO\(_2\)-eq/MWh), combined emission factor (\( EF_{grid,CM} \) t CO\(_2\)-eq/MWh) which is the weighted average of \( EF_{grid,BM} \) and \( EF_{grid,OM} \) (electricity marginal emission factor, t CO\(_2\)-eq/MWh), and the emission factor for fossil fuel power plant (\( EF_{BL,EG} \) t CO\(_2\)-eq/MWh); \( EF_{FC,CO_2} \) means the CO\(_2\) emission factor for fossil fuel (t CO\(_2\)-eq/t); \( \eta_{BL,EG} \) is the power generation efficiency of the plant (%).

A first-order decay method (FOD) was proposed to determine the carbon emissions from solid waste in the SWDS.

\[
BE_{ISW} = GWP_{CH_4} \times E_{CH_4} \tag{11}
\]

\[
E_{CH_4} = \varphi_y \times (1 - f_y) \times \left[ \left( \sum_{x=1}^{y} \sum_{i=1}^{D} i_{SW_i} \times e^{-k_i \times (y-x)} \times (1 - e^{-k_i}) \times DOC_i \right) \times DOC_F \times F \times \frac{16}{12} \right] \times DOC_F \times F \times \frac{16}{12} \tag{12}
\]

\[
L_0 = MCF \times \sum_{x=1}^{y} DOC_i \times e^{-k_i \times (y-x)} \times (1 - e^{-k_i}) \times DOC_F \times F \times \frac{16}{12} \tag{13}
\]

Where \( GWP_{CH_4} \) is the 100-year global warming potential of CH\(_4\); \( E_{CH_4} \) means CH\(_4\) emission (t CH\(_4\)), \( y \) is the year of landfill, \( \varphi_y \) is the model uncertainty correction factor; \( f_y \) is the percentage of methane collected from landfill gas that is flared, incinerated, or used otherwise; \( DOC_i \) and \( DOC_F \) present the degradable organic carbon content (t C/t DS) and proportion of dissimilated degradable organic carbon presents the degradable organic carbon content (t C/t DS); \( F \) is the proportion of methane in landfill gas (%); \( L_0 \) is methane generation potential (t CH\(_4\)/t wastes); \( R \) is methane recovery (t); \( OX \) is the oxidation factor (%); \( MCF \) is methane correction factor (%).

2.4.3. Alternative scenario carbon emissions

To ensure the accuracy of the calculation, the carbon emissions under the alternative scenario were composed of the following five sections (Eq. (14))

\[
AE = AE_{FC,CO_2} + AE_{ISW,CO_2} + AE_{TR,CO_2} + AE_{EC,CO_2} + GWP_{CH_4} \times AE_{WW,CH_4} \tag{14}
\]

\[
AE \text{ is the carbon emission under the alternative scenario (t CO}_2\text{-eq), and can be divided into (1) CO}_2\text{ from coal (AE}_{FC,CO_2}\text{ t CO}_2\text{-eq) (Eq. (15)-(17)); (2) CO}_2\text{ from ISW (AE}_{ISW,CO_2}\text{ t CO}_2\text{-eq) (Eq. (18)); and (3) CO}_2\text{ from transportation of input materials (AE}_{TR,CO_2}\text{ t CO}_2\text{-eq) (Eq. (19)); (4) CO}_2\text{ from electricity consumption (AE}_{EC,CO_2}\text{ t CO}_2\text{-eq) (Eq. (20), Eq. (21)); (5) CH}_4\text{ from wastewater degradation (AE}_{WW,CO_2}\text{ t CO}_2\text{-eq) (Eq. (22)).}
\]

\[
AE_{FC,CO_2} = \sum_j FC_j \times EF_{FC,CO_2,j} + \sum_j FC_j \times EF_{FC,CH_4,j} \times GWP_{CH_4} + \sum_j FC_j \times EF_{FC,N_2O,j} \times GWP_{N_2O} \tag{15}
\]

Where

\[
EF_{FC,CO_2,j} = CC_j \times OF_{FC,j} \times \frac{44}{12} \tag{16}
\]

and then,

\[
OF_{FC,j} = 1 - \frac{\left( G_{slag} \times C_{slag} + G_{ash} \times \frac{C_{ash}}{C_{ash}} \right) \times 10^6}{\sum_j FC_j \times NCV_{FC,j} \times CC_j} \tag{17}
\]

Where \( j \) represents the type of fossil fuel; \( EF_{FC,CO_2,j}, EF_{FC,CH_4,j}, EF_{FC,N_2O,j} \) denote the CO\(_2\), CH\(_4\) and N\(_2\)O emission factors for fossil fuel under the context of alternative activities (t CO\(_2\)-eq/t), respectively; \( GWP_{N_2O} \) is the 100-year global warming potential of N\(_2\)O; \( OF_{FC,j} \) is the oxidation factor of fossil fuel (%); \( G_{slag} \) and \( G_{ash} \) mean the production of slag and fly ash of boiler (t), and \( C_{slag} \) and \( C_{ash} \) are the average carbon content (%); \( \hat{i}_{CE} \) means the average efficiency of dust removal system (%); \( CC_j \) is carbon content per unit calorific value of fossil fuel (t C/kJ).

\[
AE_{ISW,CO_2} = \eta_c \times \frac{44}{12} \times \sum_i i_{SW_i} \times FCC_i \times FCF_i + \sum_i i_{SW_i} \times EF_{ISW,CH_4,i} \times GWP_{CH_4} + \sum_i i_{SW_i} \times EF_{ISW,N_2O,i} \times GWP_{N_2O} \tag{18}
\]

## Page 5

Where \( \eta_c \) is the boiler efficiency (\%), \( FCC_i \) and \( FCF_i \) express the total carbon ratio (\%) and fraction of fossil carbon in total carbon content of each type of wastes (\%), respectively; \( EF_{ISW,CH_4,i} \) and \( EF_{ISW,N_2O,i} \) are CH\(_4\) and the \( N_2O \) emission factors for ISW (t \( CO_2 \)-eq/t), respectively.

\[
AE_{EC,CO_2} = EC_{PJ} \times EF_{grid,CM} \tag{19}
\]

\[
EF_{grid,CM} = \frac{EG_{PJ,Y} \times PPR}{1 - PPR} \tag{20}
\]

Where \( EC_{PJ} \) is the electricity consumed at the plant site owing to the implementation of the activities (MWh) and \( EF_{grid,CM} \) is the grid \( CO_2 \) emission factor (t \( CO_2 \)-eq/MWh).

\[
AE_{TR,CO_2} = \sum_k n_k \times DIST_k \times e_k \times EF_{km,CO_2,k} \tag{21}
\]

Where \( k \) is the type of vehicle; \( n_k \), \( k_k \), \( e_k \) are the numbers of vehicles, transportation distance per vehicle (km) and average intensity consumed per mile, respectively; \( EF_{km,CO_2,k} \) are the \( CO_2 \) emission factors for vehicle driving (t \( CO_2 \)-eq/ km).

When the sewage from operation of the plant is treated under anaerobic conditions and methane generated during the sewage treatment process is not captured and completely incinerated, methane emissions are generated. The formula for this calculation is as follows:

\[
AE_{ww,CH_4} = Q_{ww} \times P_{COD} \times B_0 \times MCF_{ww} \tag{22}
\]

Where \( Q_{ww} \) represents the amount of wastewater discharged after anaerobic treatment or directly discharged without treatment (m\(^3\)); \( P_{COD} \) is the chemical oxygen demand concentration of the wastewater (t COD/m\(^3\)); \( B_0 \) is CH\(_4\) production of the wastewater treatment system (t CH\(_4\)/t COD); \( MCF_{ww} \) means methane correction factor (\%).

2.5. Uncertainty and sensitivity analysis

Parameters selected for the analysis is listed in Table 2. The variable ranges of some parameters followed the historical and measured data of the facility; otherwise, if a range for a parameter was unavailable, a relative variance of 10% was assumed. Parameters with maximum and minimum values were considered uniformly distributed, and those with relative variance were considered normally distributed (Liao et al., 2022). Monte Carlo analysis randomly selects variable values from a given range of 10,000 operations to obtain simulations in different scenarios. The lowest and highest Monte Carlo analysis results represent the “best” and “worst” circumstances of \( CO_2 \) emissions. However, because of the lack of detailed information, Monte Carlo analysis results cannot provide probability distributions for \( CO_2 \) emissions (Pfadt-Trilling et al., 2021).

3. Results and discussion

Fossil carbon content of ISW showed characteristic variances from the IPCC default values, and ISW exhibited great potential for GHG emission reduction through estimations.

3.1. Comparison of fossil carbon fraction

According to the IPCC classification system (Edenhofer et al., 2011) and the characteristics of solid waste, the incinerated industrial wastes were reclassified into six categories, including printed paper, textiles, synthetic textiles, synthetic rubber, synthetic leather and plastics. The FCF analysis was conducted through AMS and the weighted average value were calculated for the final FCF results in this study. The FCF result of the ISW samples in this study are listed in Table S4. The comparison between the fossil carbon content in this study and the IPCC default values is shown in Table 3.

The results indicated that the FCF of the printed paper was 3.2%, which was similar to the IPCC results of 0-5% (IPCC, 2006). Most fossil carbon emissions from incinerating waste mainly consist of synthetic textiles, rubber, leather and plastics (ISW) in this study (Chen, 2018). In the case of textiles, the difference was significant between cotton and synthetic textiles, 32.48% and 93.39% respectively, affected by whether the textile was manufactured or not, the IPCC provided a wide range of 0-50% and an average value of 20% based on previous surveys or experts opinions instead of experiments (Kim et al., 2016) which has a significant difference in synthetic textiles. In the case of rubber and leather, artificial and synthetic materials were generally much higher, at 93.76% and 90.49%, respectively. However, the IPCC default values showed a wide difference of only 20%, which can be attributed to the characteristics and manufacturing processes of rubber and leather products in different regions. For plastics, the IPCC and this study showed similar numerical values, both higher than 90%.

3.2. Emission calculation

Baseline scenario \( CO_2 \) emissions were calculated including emissions from energy production and SWDS in the absence of an alternative scenario. The total \( CO_2 \) emissions for the five months were 1.939 × 10\(^5\) t \( CO_2 \)-eq when all fuel was coal (Fig. 2). The disposal at the SWDS and natural burning of waste accounted for a large part of the total baseline emissions (6.882 × 10\(^4\) t \( CO_2 \)-eq). \( CO_2 \) emissions from combustion of fossil fuel required to provide the same amount of electricity and heat as an alternative scenario under baseline scenario were additional \( CO_2 \) sources, with 1.508 × 10\(^4\) t \( CO_2 \)-eq and 1.099 × 10\(^5\) t \( CO_2 \)-eq.

Table 3
Comparison of fossil carbon fraction between this study and IPCC default.

| IPCC category | FCF category in this study | FCF (%) | Average value in this study | IPCC default value |
|----------------|-----------------------------|---------|-----------------------------|---------------------|
| Paper and cardboard | Printed paper | 3.20 ± 0.45 | 1(0–5) | 1(0–5) |
| Textiles         | Textiles           | 32.48 ± 0.23 | 20(0–50) | 20(0–50) |
| Rubber and leather | Synthetic textiles | 93.39 ± 0.47 | 20 | 20 |
| Plastics         | Synthetic rubber     | 93.76 ± 0.46 | 20 | 20 |
| Plastics         | Synthetic leather    | 90.49 ± 0.47 | 20 | 20 |
| Plastics         | Plastics           | 93.8 ± 0.47 | 100(95–100) | 100(95–100) |

Table 2
Variable parameters for uncertainly and sensitivity analysis.

| Abbreviation | Variable parameters | Units | Default | Distribution | Min mean | SD |
|---------------|----------------------|-------|---------|--------------|----------|----|
| DIST          | Distance ISW transported from collection to facility | km   | 65      | Uniform       | 28       | 83  |
| R_ISW         | Ration of mixed ISW | %     | 91.3    | Normal        | 91.3     | 9.13|
| P_SWDS        | Proportion of solid waste sent to SWDS | %     | 97      | Normal        | 97       | 9.7 |
| L_0           | Methane generation potential | t C/t DS | 0.05 | Uniform       | 0.023    | 0.086|
| OF_FC         | Oxidation factor of fossil fuel | %     | 100     | Normal        | 100      | 10  |
| CC_ISW        | Carbon content of mixed ISW | %     | 55.09   | Normal        | 55.09    | 5.51|
| FCF_ISW       | Fossil carbon fraction of mixed ISW | %     | 47      | Normal        | 47       | 4.7 |
| CC_FC         | Carbon content of fossil fuel | %     | 61.97   | Normal        | 61.97    | 6.197|
| ELEC_grid     | Electricity grid emission factor | t \( CO_2 \)-eq/MWh | 0.5896 | Uniform       | 0.3870   | 0.7921|

## Page 6

respectively.

The alternative scenario consisted of four processes, resulting in a total emission of \(1.013 \times 10^5 \text{ t CO}_2\text{-eq}\) when 92% of the fuels were ISW (Fig. 2). The largest CO\(_2\) source in this scenario was waste combustion at \(7.068 \times 10^4 \text{ t CO}_2\text{-eq}\). Nevertheless, it remained far below the fossil fuel combustion emissions under the baseline scenario, which was attributed to the high calorific value and relatively low fossil carbon content of the ISW. Owing to the significant reduction in coal consumption, emissions from incinerated coal decreased to only \(1.478 \times 10^4 \text{ t CO}_2\text{-eq}\), which is 10% of that under the baseline scenario. Additionally, the transportation process resulted in \(1.119 \times 10^4 \text{ t CO}_2\text{-eq}\), and electricity consumption at the plant site resulted in the lowest CO\(_2\) emissions, accounting for \(4.727 \times 10^3 \text{ t CO}_2\text{-eq}\).

The comparative results are shown in Table 4. CO\(_2\) emission reduction factor based on the FCF in this study was 0.56 t CO\(_2\text{-eq/t}\) waste. Previous researchers (Zhao et al., (2010); Yang et al. (2012)) used the LCA method to address the environmental aspects and potential impacts throughout a product's life cycle; from raw material acquisition through production, use, end-of-life treatment, recycling and final disposal (Liao et al., 2022), which resulted in relatively high carbon emission reductions. It is worth noting that in this study, measured values were creatively applied into the calculation process, while IPCC default parameters were adopted in previous studies. None of the existing studies have determined an FCF suitable for the characteristics of China's solid waste and used it in the calculation; therefore, the results of this study can provide a reference.

3.3. Uncertainty and sensitivity analysis

The results of 10,000 iteration Monte Carlo analysis are shown in Fig. 3. and Table S5. This indicates that the CO\(_2\) emissions in the baseline scenario ranged between \(1.466 \times 10^5 - 3.041 \times 10^5 \text{ t CO}_2\text{-eq}\), whereas the CO\(_2\) emissions in the alternative scenario ranged between \(8.278 \times 10^4 - 1.306 \times 10^5 \text{ t CO}_2\text{-eq}\). The sensitivity analysis also revealed that both the baseline and alternative scenarios of CO\(_2\) emissions were much more sensitive to the ratio of ISW (R_ISW). The CO\(_2\) emissions were also sensitive to the other three parameters: carbon content of fossil fuels (CC_FC), oxidation factor of fossil fuels (OF_FC) and electricity grid emission factor (ELEC_grid) under these two scenarios. In addition, some variable parameters affect the results in their respective scenarios. Methane generation potential (L\(_0\)) had a higher sensitivity to baseline CO\(_2\) emissions, while the proportion of solid waste sent to the SWDS (P_SWDS) had a relatively lower sensitivity. The CO\(_2\) emissions for the alternative scenario were also sensitive to the other three parameters: carbon content of ISW (CC_ISW), fossil carbon fraction of ISW (FCF_ISW), and distance of transportation of incinerated materials (DIST).

Fig. 4 revealed that for CO\(_2\) emission reduction, the sensitivity analysis showed that the CO\(_2\) emission reduction was notably sensitive to five of nine parameters, the sensitivity analysis results demonstrated that the carbon emissions were also notably sensitive to the same five of

## Page 7

the nine parameters, which could be classified into two aspects: the composition of the coal and waste, including fossil carbon fraction of ISW, carbon content of ISW, carbon content of fossil fuel, and the parameters in the calculation of emissions from the SWDS disposal, including methane generation potential and proportion of solid waste sent to the SWDS. For the most sensitive parameter, the carbon content of fossil fuels (CC_FC), which had a minimum value of 44%, decreased the emission reduction by nearly 30% to 7.028 × 10^4 t CO₂-eq. By adjusting this parameter to its maximum value of 82%, the emission reduction increased by 32% to 1.305 × 10^5 t CO₂-eq. The methane generation potential and the proportion of solid waste sent to the SWDS were also noteworthy variables that influenced on CH₄ emission of waste disposal under the baseline scenario, increasing the impact by 24% and 2.3% at their maximum and decreasing it by 23% and 21%, respectively. Additionally, the other four parameters also contributed to the variance in CO₂ emission reduction to a certain degree.

Fig. 4 also showed that the reduction in emissions was notably sensitive to the composition of the waste. Using a composition of 47.0% as the measured fossil carbon fraction and 71% as the carbon content, the range varied by 10%. Increasing the FCF and CC of waste to 64% and 20% respectively, the emission reduction increased by 32% and 24%, respectively. The other three parameters also contributed to the variance in CO₂ emission reduction to a certain degree.

Fig. 3. Sensitivity analysis results for baseline and alternative scenario CO₂ emissions. (Error bar represents one standard error. The mean values in this figure differentiate from the results in Fig. 2. due to the default value and mean value of parameters are different).

## Page 8

Fig. 4. Changes from the CO₂ emission reduction values resulting from the sensitivity analyses.

71 %, reduced emissions by approximately 19 % and 16 %, to 8.013 × 10⁴ t CO₂-eq and 8.297 × 10⁴ t CO₂-eq, respectively. Conversely, decreasing the FCF of wastes to 33 % and the CC of wastes 39 % increased reduction of emissions by 23 % to 1.209 × 10⁵ t CO₂-eq and 16 % to 1.170 × 10⁵ t CO₂-eq, respectively. Therefore, the results further confirmed necessity of measuring FCF content and other factors in the estimation of CO₂ emissions. However, because of the uncertain distribution of some variable parameters, these results may not necessarily reflect the distribution of CO₂ emission reduction values in this scenario.

4. Conclusions and prospects

Accurate accounting of the GHG emissions has become one of the most important issues in the world. A comprehensive carbon-reduction calculation methodology was developed, and a case study was conducted in a typical ISW cogeneration plant. In this study, because the IPCC's FCF default values may not reflect the characteristics of ISW in China, which led to much uncertainty in the estimation, a multifunctional graphitization system was built in the laboratory and 14C methods were applied to determine the fossil carbon content of different types of wastes based on the IPCC classification criteria. The main factors influencing the CO₂ emission reduction were also obtained by the sensitivity analysis, leading to the following conclusions.

The results of 14C analysis showed a significant deviation between the measured value and IPCC default values for FCF. The most evident differences occurred in synthetic rubber and leather at 73.76 % and 70.49 %, respectively. For textiles, natural fabric showed a relatively small difference of 20.48 % in the FCF, whereas synthetic textiles had a significant deviation. In the case of paper and plastics, the deviations were within the range of the IPCC default values or were negligible. The ISW treatment in thermal power plants has a great potential for CO₂ emission reduction and reduced carbon emissions by approximately 9.251 × 10⁴ t CO₂-eq in the operating months; the CO₂ emission reduction factor based on FCF in this study was 0.56 t CO₂-eq/t waste.

## Page 9

The sensitivity analysis results emphasized the importance of parameters such as FCF, CC, methane generation potential, and electricity grid emission factor, and showed their varying degrees of impact on carbon emission reduction with a range of \(-20\%\) to \(40\%\). Additionally, determining the FCF had a significant impact on the calculation results. Therefore, determining the fossil carbon content of solid wastes samples in China is essential in future studies. This study provides a more accurate and effective method for calculating carbon emission reductions in China. For a more specific estimation of \(\text{CO}_2\) emission factors from a country's solid waste incineration facilities, further research is needed to determine the basic values that reflect the characteristics of solid wastes in that particular country.

The findings of this study will contribute to accurate accounting of ISW incineration. The method established in this study can provide a basis for carbon emission estimations during energy utilization of domestic, industrial, and other organic solid waste streams. By consistently conducting such studies, the background database and national GHG inventories of waste could be significantly improved. However, the present study was limited to the determination of the GHG emissions from ISW plants based on real-time operational data. Quantitative analysis and testing of fossil carbon were conducted only for ISW in a specific area. To further improve the reliability of the calculation results and expand the scope of accurate accounting, additional operational data of typical ISW plants should be collected and additional sampling and FCF analysis of ISW in different areas should be completed (Han et al., 2023). Moreover, a Chinese solid waste database should be established, involving precise composition data of different types of nationwide waste. Additionally, environmental impact analyses and advanced sustainability assessment tools (Aghbashlo et al., 2022) especially exergetic and exergoenvironmental analyses (Amid et al., 2021) should be applied to comprehensively evaluate waste treatment systems and provide guidance for the sustainable transformation of ISW disposal facilities.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

Acknowledgments

The authors would like to gratefully acknowledge the Fundamental Research Funds for the Central Universities (2022ZFH04), and Zhejiang Hetai Thermal Power Corporation.

Appendix A. Supplementary material

Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2023.12.001.

References

Aghbashlo, M., Hosseinzadeh-Bandbafha, H., Shahbeik, H., Tabatabaei, M., 2022. The role of sustainability assessment tools in realizing bioenergy and bioproduct systems. Biofuel Res. J. 9, 1697–1706. https://doi.org/10.18331/BRJ2022.9.3.5. Amid, S., Aghbashlo, M., Tabatabaei, M., Karimi, K., Nizami, A.-S., Rehan, M., Hosseinzadeh-Bandbafha, H., Mojarab Soufyian, M., Peng, W., Lam, S.S., 2021. Exergetic, exergoeconomic, and exergoenvironmental aspects of an industrial-scale molasses-based ethanol production plant. Energy Convers. Manag. 227, 113637 https://doi.org/10.1016/j.enconman.2020.113637. Arena, U., Ardolino, F., Di Gregorio, F., 2015. A life cycle assessment of environmental performances of two combustion- and gasification-based waste-to-energy technologies. Waste Manag. 41, 60–74. https://doi.org/10.1016/j.wasman.2015.03.041. ASTM, 2006. D6866-06a Standard Test Method for Determining the Biobased Content of Natural Range Materials Using Radiocarbon and Isotope Ratio Mass Spectrometry Analysis. American Society for Testing and Materials ASTM: 725-738. Bian, R., Zhang, T., Zhao, F., Chen, J., Liang, C., Li, W., Sun, Y., Chai, X., Fang, X., Yuan, L., 2022. Greenhouse gas emissions from waste sectors in China during 2006–2019: Implications for carbon mitigation. Process Saf. Environ. Prot. 161, 488–497. https://doi.org/10.1016/j.psep.2022.03.050. Chen, Y.-C., 2018. Evaluating greenhouse gas emissions and energy recovery from municipal and industrial solid waste using waste-to-energy technology. J. Clean. Prod. 192, 262–269. https://doi.org/10.1016/j.jclepro.2018.04.260. Cherubini, F., Bargigli, S., Ulgiati, S., 2009. Life cycle assessment (LCA) of waste management strategies: Landfilling, sorting plant and incineration. Energy 34, 2116–2123. https://doi.org/10.1016/j.energy.2008.08.023. Department of Ecology and Environment of Zhejiang Province, Industrial Solid Waste Pollution Prevention and Control Plan of Zhejiang province (2022-2025). 2023243997. Ding, Y., Zhao, J., Liu, J.-W., Zhou, J., Cheng, L., Zhao, J., Shao, Z., Iris, C., Pan, B., Li, X., Hu, Z.-T., 2021. A review of China's municipal solid waste (MSW) and comparison with international regions: Management and technologies in treatment and resource utilization. J. Clean. Prod. 293, 126144 https://doi.org/10.1016/j.jclepro.2021.126144. Duan, H., Li, J., 2016. Construction and demolition waste management: China's lessons. Waste Manag. Res. J. Sustain. Circ. Econ. 34, 397–398. https://doi.org/10.1177/0734242X16647603. Denbohler, O., Pichs-Madruga, R., Sokona, Y., Seyboth, K., Kadner, S., Zwickel, T., Eickemeier, P., Hansen, G., Schlomer, S., von Stechow, C., Matschoss, P., 2011. Renewable Energy Sources and Climate Change Mitigation: Special Report of the Intergovernmental Panel on Climate Change. Cambridge University Press. Fellner, J., Cencic, O., Rechberger, H., 2007. A New Method to Determine the Ratio of Electricity Production from Fossil and Biogenic Sources in Waste-to-Energy Plants. Environ. Sci. Technol. 41, 2579–2586. https://doi.org/10.1021/es0617587. Han, X., Chang, H., Wang, C., Tai, J., Karellas, S., Yan, J., Song, L., Bi, Z., 2023. Tracking the life-cycle greenhouse gas emissions of municipal solid waste incineration power plant: A case study in Shanghai. J. Clean. Prod. 398, 136635 https://doi.org/10.1016/j.jclepro.2023.136635. Huang, Z., Deng, L., Che, D., 2020. Development and technical progress in large-scale circulating fluidized bed boiler in China. Front. Energy 14, 699–714. https://doi.org/10.1007/s11708-020-0666-3. Intergovernmental Panel on Climate Change (IPCC), 2006. IPCC Guidelines for National Greenhouse Gas Inventories, Volume 5, Waste. IPCC, France. Available at: https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol5.html. (Accessed 24 January 2018). Izumi, Y., Iizuka, A., Ho, H.-J., 2021. Calculation of greenhouse gas emissions for a carbon recycling system using mineral carbon capture and utilization technology in the cement industry. J. Clean. Prod. 312, 127618 https://doi.org/10.1016/j.jclepro.2021.127618. Jeswani, H.K., Smith, R.W., Azapagic, A., 2013. Energy from waste: carbon footprint of incineration and landfill biogas in the UK. Int. J. Life Cycle Assess. 18, 218–229. https://doi.org/10.1007/s11367-012-0441-8. Ji, L., Lu, S., Yang, J., Du, C., Chen, Z., Buekens, A., Yan, J., 2016. Municipal solid waste incineration in China and the issue of acidification: A review. Waste Manag. Res. J. Sustain. Circ. Econ. 34, 280–297. https://doi.org/10.1177/0734242X16633776. Jones, F.C., Blomqvist, E.W., Bisaillon, M., Lindberg, D.K., Hupa, M., 2013. Determination of fossil carbon content in Swedish waste fuel by four different methods. Waste Manag. Res. 31 (10), 1052–1061. https://doi.org/10.1177/0734242X13490985. Kang, S., Kim, S., Song, G., Kim, K.-H., Jeon, E.-C., 201

## Page 10

different municipal solid waste management technologies: A comparative review. Renew. Sustain. Energy Rev. 79, 414-439. https://doi.org/10.1016/j.rser.2017.04.109.

