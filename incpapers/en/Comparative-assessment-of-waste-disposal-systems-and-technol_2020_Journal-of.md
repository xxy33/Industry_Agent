## Page 1

Comparative assessment of waste disposal systems and technologies with regard to greenhouse gas emissions: A case study of municipal solid waste treatment options in China

Kehua Wang a, Toyohiko Nakakubo b, *

a Cooperative Major in Human Centered Engineering, Graduate School of Humanities and Sciences, Ochanomizu University, 2-1-1 Otsuka, Bunkyo-ku, Tokyo, 112-8610, Japan
b Faculty of Core Research, Natural Science Division, Ochanomizu University, 2-1-1 Otsuka, Bunkyo-ku, Tokyo, 112-8610, Japan

ARTICLE INFO

Article history:
Received 30 May 2019
Received in revised form
6 February 2020
Accepted 28 February 2020
Available online 7 March 2020

Handling editor: Jin-Kuk Kim

Keywords:
Waste to energy
Landfill
Incineration
Heat balance analysis
Greenhouse gas (GHG)

ABSTRACT

Municipal solid waste (MSW) management has shifted to include multiple functions, especially energy recovery and reduction of greenhouse gas emissions, other than sanitary treatment of waste. In China, two main MSW treatment options exist: landfill and incineration. The objective of this study was to evaluate the landfill and incineration methods in terms of two important indicators, energy balance and greenhouse gas (GHG) emissions, and to discuss the advantages as they relate to decarbonization policy. We set up two landfill cases: LF-Anaero, which adopted an anaerobic landfill structure, and LF-SAero, which adopted a semi-aerobic landfill structure. Two incineration cases were also established: INC-Non, where the MSW was not subjected to separated collection of non-burnable waste, and INC-Sep, where separated collection was conducted. Two conditions were also established. In the one-year condition, waste was assumed to entirely decompose in one year, whereas in the variable decomposition condition, the rate varied. Under the one-year condition, INC-Sep gave the best results for both energy balance and GHG emission reduction. When the decomposition rate of landfilled waste was considered, LF-SAero and INC-Sep had very similar cumulative amounts of GHG emissions after 50 years. However, in INC-Sep, the emissions all occurred in the first 20 years. In LF-SAero, about one-third of the emissions were accounted for in the last 30 years (after the landfill was out of service). Thus, this landfill method must be considered as a GHG emission source for a longer period when considering the total global warming impact. We concluded that INC-Sep is the superior technological option.

© 2020 Elsevier Ltd. All rights reserved.

1. Introduction

Municipal solid waste (MSW) generation has increased sharply in China with its rapid economic development, improving standard of living, and increasing urban population. The national amount of MSW generated increased from 35,651 kt/year in 2005 to 191,419 kt/year in 2015 (NBS, 2006, 2016). To cope with the increasing amount of MSW, China is transitioning to using better MSW treatment systems, and in many provinces, the proportion of treated garbage exceeded 90% in 2015 (NBS, 2016). The breakdown of MSW disposal methods at the provincial level is shown in Fig. 1 (NBS, 2016). Treatment methods are roughly classified into three types: landfill (direct landfilling of MSW), incineration (MSW incineration and landfill of incinerated ash), and others (composting, etc.). In the eastern, central, and southwestern areas, MSW incineration is more common, whereas landfills are mainly used in the northwestern area.

According to statistics on greenhouse gas (GHG) emissions issued by the World Bank (2018), per capita GHG emissions in China have increased sharply from 2.5 t-CO₂eq/year in 2000 to 7.5 t-CO₂eq/year in 2014. Under the Paris Agreement, passed during the 21st Session of UNFCCC's Conference of the Parties, the Chinese government agreed to reduce carbon dioxide emissions per gross domestic product by 60%–65% in 2030 as compared to 2005 levels. MSW is a main source of GHG emissions, and CH₄, a major contributor to global warming, is discharged from landfill sites.

## Page 2

There, there is an urgent need to reduce GHG emissions in landfills and to recover landfill gas (LFG) in anaerobic landfills to generate electricity. One option to reduce \(\text{CH}_4\) emissions is to use semi-aerobic landfills, which suppress \(\text{CH}_4\) emissions. Energy consumption has also steadily been increasing in China, and power generation linked with MSW incineration is an important option from the viewpoint of energy supply and reducing emissions from MSW treatment.

Many studies have been undertaken to evaluate the benefits and costs of landfill and incineration MSW treatment methods worldwide. Thanh et al. (2012) conducted a comparative evaluation of waste landfill, incineration, composting, and other processing methods in Vietnam based on aspects such as GHG emissions, energy use, cost, land use, and other related factors and found that incineration was the most efficient alternative. However, they did not consider the supplementary fuel consumption in the MSW incinerator even though the MSW was composed of more than 84% food waste. Liu et al. (2017) conducted a comparative evaluation of waste disposal methods targeting typical medium-sized cities in China, which have a high food waste content in MSW. Based on the MSW composition, they evaluated five cases that included landfill, incineration, and \(\text{CH}_4\) fermentation to evaluate GHG emissions from the MSW disposal system. They found that from the perspective of GHG emissions reduction, the optimum technical route of MSW treatment in China would be anaerobic digestion of the source-separated organic fractions and incineration of the fractions with a high energy value, followed by residue landfilling. However, the ratio of food waste and incombustible material was high in the studied MSW, and the influence of different MSW compositions on incineration and waste heat power generation was not sufficiently considered. Similarly, any differences between anaerobic and semi-aerobic landfill techniques were also not considered.

Jeswani et al. (2013) used life cycle assessment to conduct a comparative analysis of annual GHG emissions from two waste disposal systems (landfill and incineration) based on MSW composition in the United Kingdom. The results indicated that waste incineration offers significant savings of GHG emissions as compared to landfilling. In the evaluation boundaries, they did consider the consumption of supplementary fuel but did not calculate the amount of consumption based on validations of the lower heating value (LHV) of waste.

Calabrò (2009) set different combinations of different collection and treatment (landfill/incineration) methods for the average composition of undifferentiated MSW in Italy and evaluated the impact of MSW collection on GHG emissions. They found that separated collection of MSW had a large influence on the emission of GHGs and that the system for recovering energy from waste could not only greatly reduce GHG emissions, but could also actually be a carbon sink in some cases. In 2010, a pilot program focusing on source-separated collection of waste began in Hangzhou, China. Dong et al. (2013) evaluated potential environmental improvements related to GHG emissions from MSW management in Hangzhou and found that the source-separated collection of MSW had the potential for reducing GHG emissions as compared with standard mixed waste collection.

In those studies, GHG emissions from waste disposal were evaluated under the assumption that waste input to the landfill site decomposed entirely in one year. In Wang et al. (2017), GHG emissions were analyzed over the 40-year period from 2020 to 2060 under different climatic conditions, and the effect of climate change on GHG emissions was examined for two cases: MSW incineration with waste heat power generation and MSW landfill with LFG used for energy. The results showed that the LFG power generation system is more effective in the Tropical Moist Zone, whereas incineration with energy recovery is a better choice in the Temperate Dry Zone. When biodegradable waste such as food waste, paper waste, textile waste, and wood waste are landfilled, it takes time for LFG to be produced. Therefore, it is important to incorporate the decomposition rate (half-life) of different types of biodegradable waste into the analysis.

Although several studies have analyzed GHG emissions for various MSW treatment methods, none has compared GHG emissions for anaerobic and semi-aerobic landfills. In addition, the existing studies have generally not considered supplementary fuel consumption in the incineration method.

The aim of this study was to conduct a comparative evaluation of the landfill and incineration methods from the viewpoint of energy use and GHG emission reduction measures. Three specific objectives were to 1) study both semi-aerobic and anaerobic landfills, 2) include the use of supplementary fuel consumption in the incineration method, and 3) include an analysis of changes in GHG emissions over time. To include the use of supplementary fuel, we established an energy balance analysis model for an MSW

## Page 3

incineration plant (MSW-IP) that could estimate supplementary fuel consumption based on waste quality fluctuations in fluidized-bed incinerators. In addition, we evaluated the effect of improving the energy balance based on changes in the MSW composition by implementing separated collection of non-burnable waste. To include changes in GHG emissions over time, we compared the landfill method and the incineration method under two conditions: 1) waste input to a landfill site was assumed to decompose entirely in one year, and 2) the decomposition rate of biodegradable waste was allowed to vary over a longer time period.

In this study, we focused on Xi'an city, Shaanxi province. In China, the majority of landfill sites in major cities were built in the early 1990s and are approaching the end of their service life. In addition, many landfill sites are already overloaded, well before their expected end of service. In Xi'an, MSW had been disposed of at the Jiangcungou Landfill Site, but that site was filled to capacity at the end of 2019, so there is an urgent need for up-to-date information on MSW treatment methods.

2. Methodology

2.1. Waste disposal cases

Table 1 shows the four cases covered in this study. Landfill structures are generally classified into three types, depending on the presence of air in the landfill layer: improved anaerobic, semi-aerobic, and aerobic. In this study, we evaluated an anaerobic landfill structure (Fig. S1), which is the mainstream method of waste disposal worldwide, and a semi-aerobic landfill structure, which requires no special air-movement equipment and is easy to maintain (Fig. S2). The studied semi-aerobic landfill structure is a Japanese standard system that was first put into practical use in Fukuoka in 1975. The system continuously eliminates water from a collection drain pipe and allows air flow by natural convection caused by heat emitted by biodegradable waste. Because of this aeration effect, the CH₄ concentration in LFG can be lower than that of an anaerobic structure. Generally, the composition ratio of LFG generated from an anaerobic landfill is 60% CH₄ and 40% CO₂, and the ratio in a semi-aerobic landfill is 20% CH₄ and 80% CO₂ (GEC, 1999).

We set two landfill cases: LF-Anaero, which adopted an anaerobic landfill structure, and LF-SAero, which adopted a semi-aerobic landfill structure. Fig. 2 shows the process flows of the methods and the evaluation boundaries. The analysis process flow was set in consideration of the difference in the CH₄ gas ratio among LFG generated in the two landfill structures. LF-Anaero adopted an LHV of 21.44 (MJ/Nm³) based on a 60% CH₄ ratio in LFG, and the recovered LFG was used for power generation. In the LF-SAero case, the LHV was set at 7.15 (MJ/Nm³) based on a 20% CH₄ ratio in LFG, an amount assumed to be too low for power generation. In this case, the recovered LFG was burned (i.e., LFG flaring in Fig. 2) to convert CH₄ to CO₂ to reduce GHG emissions.

Two cases were also evaluated for the incineration method. Currently, the mainstream methods of processing combustible waste in China use either a stoker incinerator or a fluidized-bed incinerator (Mian et al., 2017). Fluidized-bed incinerators are advantageous for incineration of various types of waste materials that have low heating values because of their high water content (e.g., food waste). Because the MSW composition in China is characterized by both a high moisture content and a large amount of non-burnable waste, a fluidized-bed incinerator was used as the target in this study. A schematic diagram of a fluidized-bed incinerator is shown in Fig. S3. Waste is burned with high-temperature fluidized sand, which is fluidized by blowing pressurized air up from the bottom of the incinerator. Most fly ash accompanying the combustion gas is collected by a dust collector, and bottom ash is discharged in the lower part of the furnace. A combustion gas temperature of 850 °C or more (900 °C or more for operation control) is needed to control dioxin emissions. The introduction of non-burnable waste lowers the combustion gas temperature, so it would be desirable to collect non-burnable waste separately and not input it into the incinerator. In China, mixed collection of MSW is still being adopted. Waste separation and recycling are also generally not yet being conducted, but waste separation is thought

Table 1 Summary of waste disposal cases.

| Case                  | Disposal system                                                                 | Waste-to-energy plan                                                                 |
|-----------------------|-----------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| LF-Anaero             | Landfill                                                               | LFG recovery and power generation with a gas engine. LFG recovery and flaring. Power generation with a boiler and steam turbine system. Mixed collection of MSW. Power generation with a boiler and steam turbine system. Separate collection of non-burnable waste to improve energy efficiency in a fluidized-bed incinerator. |
| LF-SAero              | Incineration                                                          | LFG recovery and power generation with a gas engine. LFG recovery and flaring. Power generation with a boiler and steam turbine system. Mixed collection of MSW. Power generation with a boiler and steam turbine system. Separate collection of non-burnable waste to improve energy efficiency in a fluidized-bed incinerator. |
| INC-Sep              |                                                                    |                                                                             |

Fig. 2. Process flow for the landfill methods.

## Page 4

to be possible in the future. Therefore, we set two incineration cases: INC-Non in which there was no separated collection of non-burnable waste and INC-Sep in which there was.

Fig. 3 shows the process flows of the incineration methods and evaluation boundaries. In INC-Non, all MSW is assumed to be burned and the incinerator ash (fly ash and bottom ash) is land-filled. In INC-Sep, separated collection of non-burnable waste is conducted and the sorting rate of non-burnable waste was set at 90%. Separated non-burnable waste is directly landfilled and the waste heat generated in the incinerator is used to generate electricity in a waste heat boiler and steam turbine system.

2.2. MSW disposal amount and MSW composition as a functional unit

MSW in Xi'an city was the target, and the functional unit was MSW disposal services for 2,650 kt of MSW per year (Xi'an MBS, 2016). The MSW composition was input as 43.9% food waste, 8.7% paper waste, 3.2% textile waste, 3.4% wood waste 10.8% plastic waste, and 29.9% non-burnable waste; these values were observed in Xi'an city in 2011 by Zhang (2013). The proportion of non-burnable waste has declined since 2008 (40%) (Zhang, 2013), most likely because household consumption of coal decreased in that period and there was a corresponding decrease in the amount of coal ash contained in MSW. Here, non-burnable waste refers to glass, ceramics, metal products (e.g., cans), ash, and other non-combustible materials. The amount of MSW input in each case was set as shown in Table 2, and Table S1 shows the basic characteristics of each type of waste used in this study.

2.3. Setting GHG emission boundaries and accounting items

Based on the flow processes shown in Figs. 2 and 3, the GHG emissions boundaries and accounting items for the landfill methods were set as shown in Table 3, and those for the incineration methods were set as shown in Table 4. Each accounting item in the landfill methods (Table 3) was calculated from the average daily amount of waste shown in Table 2. In the incineration method, accounting items other than "CO₂ emission derived from supplemental fuel (kerosene) consumption in incinerator" and "Avoided CO₂ emission derived from electricity generation by power supply operation" (Table 4) were calculated from the average daily amount of waste shown in Table 2. In an MSW-IP, however, the MSW composition varies constantly even if MSW homogenization is conducted in the waste holding pits before the waste is input into the incinerator, and supplementary fuel is needed during periods when low LHV waste is input into the incinerator. To more accurately calculate the consumption of supplementary fuel (kerosene), we used a Monte Carlo simulation to simulate various waste compositions in the MSW-IP.

The main source of GHG emissions in the landfill methods is CH₄ emission accompanying decomposition of biomass-based wastes: food, paper, textiles made from natural materials, and wood. With this method, fossil-fuel-based wastes, synthetic textile waste, and plastic waste were set to not decompose within the evaluation period. In the incineration method, however, the main sources of GHG emissions are CO₂ emissions derived from burning fossil-fuel-based wastes. CO₂ emissions associated with decomposition of biomass in the landfill method and CO₂ emissions due to incineration of biomass in the incineration method were not counted.

| Case | LF-Anaero & LF-SAero | INC-Non | INC-Sep |
|------|---------------------|---------|--------|
| Input to: | Landfill | Incinerator | Landfill | Incinerator | Landfill |
| Total MSW (t-wet/day) | 7,260.3 | 7,260.3 | 5,306.5 | 1,953.7 |
| Food waste | 3,187.3 | 3,187.3 | 3,187.3 | 3,187.3 |
| Paper waste | 638.9 | 638.9 | 638.9 | 638.9 |
| Textile waste | 232.3 | 232.3 | 232.3 | 232.3 |
| Wood waste | 246.8 | 246.8 | 246.8 | 246.8 |
| Plastic waste | 784.1 | 784.1 | 784.1 | 784.1 |
| Non-burnable waste | 2,170.8 | 2,170.8 | 2,292.9 | 2,292.9 |
| Incinerator ash (t-dry/day) | | | | 436.9 |

## Page 5

Table 3
Boundaries and accounting items of GHG emissions in the landfill methods.

| Process                  | Item                                                                 | LF-Anaero | LF-SAero |
|--------------------------|------------------------------------------------------------------------|-----------|----------|
| Landfill                 | CH4 emission derived from organic waste degradation                | ✓         | ✓        |
|                          | CO2 emission derived from organic waste degradation                | CN        | CN       |
|                          | CO2 emission derived from diesel consumption by heavy equipment  | ✓         | ✓        |
| LFG power generation      | CO2 emission derived from LFG use                                    | CN        |          |
|                          | Avoided CO2 emission derived from electricity generated through power supply operation | ✓         |          |
| LFG flaring             | CO2 emission derived from LFG flaring                                 | CN        |          |
| Leachate treatment       | CO2 emission derived from electricity consumption in wastewater treatment processes | ✓         | ✓        |
|                          | CH4 emission derived from leachate treatment                          | ✓         | ✓        |
|                          | N2O emission derived from leachate treatment                            | ✓         | ✓        |

CN: Carbon neutral. CO2 emissions derived from biomass are not accounted for.

Table 4
Boundaries and accounting items of GHG emissions in the incineration methods.

| Process                  | Item                                                                 | INC-Non | INC-Sep |
|--------------------------|------------------------------------------------------------------------|-----------|----------|
| Incineration              | CO2 emission derived from burning of fossil fuel-based wastes<sup>a</sup> | ✓         | ✓        |
|                          | CO2 emission derived from burning of biomass-based wastes<sup>b</sup> | CN        | CN       |
|                          | CH4 and N2O emission derived from burning of waste at 900 °C | ✓         | ✓        |
|                          | CO2 emission derived from supplemental fuel (kerosene) consumption in incinerator | ✓         | ✓        |
| Boiler and steam turbine system | Avoided CO2 emission derived from electricity generation by power supply operation | ✓         | ✓        |
| Ash landfill             | CO2 emission derived from diesel consumption by heavy equipment | ✓         | ✓        |
|                          | CO2 emission derived from electricity consumption in wastewater treatment processes | ✓         | ✓        |

CN: Carbon neutral. CO2 emissions derived from biomass are not accounted for.
<sup>a</sup> Fossil fuel-based wastes included textile waste (synthetic) and plastic waste.
<sup>b</sup> Biomass-based wastes included food waste, paper waste, textile waste (natural), and wood waste.

because they were considered to be carbon neutral. Therefore, we focused on the comparison between CH4 emissions contained in LFG that accompanies the decomposition of biomass and the management of LFG under the landfill methods, and CO2 emissions and waste heat energy utilization accompanying the combustion of fossil-fuel-based wastes under the incineration methods.

Consideration of the decomposition rate is necessary because it applies to the discharge of LFG in the landfill methods and is described in detail in section 2.4. Table S2 summarizes the emission rates used for direct GHG emissions associated with MSW management and CO2 emissions associated with energy consumption.

The ratio of synthetic textile waste to total textile waste was set at 50% referring to a Japanese waste composition survey (MOE, 2017). The CO2 emission rate (0.8696 k-CO2eq/kWh) related to substitution of electricity consumption was taken from data for Shaanxi province issued by the Department of Climate Change (NDRC, 2013). The global warming potential of CH4 and N2O was set at 25 t-CO2eq/t-CH4 and 298 t-CO2eq/t-N2O, respectively.

2.4. Estimation of LFG generation amount in a landfill site

There are two ways to calculate the amount of LFG generated in a landfill site. In this study, the condition in which landfill waste is assumed to decompose entirely in one year is referred to as the one-year condition, and the condition in which the amounts of decomposed waste and stock of waste are estimated on an organic matter basis each year is called the variable decomposition condition.

Under the one-year condition, the amount of CH4 generated from a landfill site (Nm3-CH4), \( G_{CH4} \), is estimated by Eq. (1):

\[
G_{CH4} = \sum MSW_i \times b_i \times DOC_i \times \frac{\alpha}{100} \times \frac{22.4}{12} \times \frac{\theta}{100}
\]  

(1)

where \( MSW_i \) is the annual landfill disposal amount (kg-wet), \( b_i \) is the burnable (organic) matter of the i-th component in the waste (kg-VS [volatile solids]/kg-wet), \( DOC_i \) is the carbon content of each waste (kg-C/kg-VS), \( \alpha \) is the gasification rate of carbon (%), and \( \theta \) is the ratio of CH4 to LFG (%). For LFG, 1 - \( \theta \) is the ratio of CO2; in the term 22.4/12, 12 refers to the atomic weight of carbon (kg-C/kmol) and 22.4 refers to the gas amount per 1 kmol (Nm3/kmol).

CH4 emissions (kg-CH4) based on LFG recovery rate, \( r \) (%), are obtained from Eq. (2), where the term 16/22.4 refers to the mass of CH4 (16 kg-CH4/kmol) divided by 22.4 (Nm3/kmol):

\[
E_{CH4} = \frac{(100 - r)}{100} \times G_{CH4} \times \frac{16}{22.4}
\]  

(2)

In LF-Anaero, the recovered LFG is used for power generation by using gas engines. In LF-SAero, the recovered LFG is burned off with combustion equipment, and CH4 contained in recovered LFG is discharged as CO2. For LF-Anaero, the reduction in GHG emission by power generation, \( PG \) (kg-CO2eq), is estimated by Eq. (3):

\[
PG = -r \times G_{CH4} \times LHV_{CH4} \times \frac{PE}{100} \times \frac{1}{3.6} \times EF_{Electricity}
\]  

(3)

where \( LHV_{CH4} \) is the LHV of CH4 (35.74 MJ/Nm3), \( PE \) is generating efficiency with a gas engine (%), 1/3.6 is a secondary energy conversion rate (kWh/MJ), and \( EF_{Electricity} \) is CO2 emission rate in electric power generation (kg-CO2eq/kWh).

Under the variable decomposition condition, the amount of CH4 generated from the landfill site, \( G_{CH4} \) (Nm3-CH4), is obtained from Eqs. (4) and (5):

\[
G_{CH4} = \sum_{ij} EF_{ij} \times R_{ij}(T)
\]  

(4)

## Page 6

accordingly. The INC-Non landfill area was 115,000 m² and the INC-Sep was 120,000 m², representing 58% and 61% of the area of the landfill method, respectively.

The calculated total area of a landfill site is divided into four sub-areas. After the landfill operation in one sub-area is completed, the landfill site in that sub-area is covered to prevent rainwater inflow, and waste coming to the site is landfilled in the next sub-area. A diagram of the process of setting the landfill area is shown in Fig. S4.

The calculation of the electricity consumption related to annual leachate treatment at the landfill site, UE (kWh/year), is obtained from Eq. (13) based on Oh (1998):

\[
UE = Q \times \frac{WWR}{100} \times b \tag{13}
\]

where \( WWR \) is the ratio of treated leachate in a landfill site (%) and \( b \) is the rate of electricity consumption for leachate treatment (kWh/m³). In the case of treating the total MSW amount in the landfill method, \( b \) was set at 2.53 (kWh/m³), assuming that leachate treatment consists of four processes: a denitrification-type biological treatment, coagulation sedimentation, sand filtration and activated carbon adsorption, and a dechlorination treatment (Oh, 1998).

The emissions of CH₄ from leachate treatment at the landfill site can be calculated by multiplying \( L_{BOD} \) (kg-BOD/year) by the CH₄ emission rate (Table S2). \( L_{BOD} \), the organic matter load transferred from organic waste into leachate in the future, can be estimated by Eq. (14):

\[
L_{BOD} = W \times \frac{WWR}{100} \times F_{BOD} \tag{14}
\]

where \( W \) is the amount of organic waste landfilled (t-wet/year) and \( F_{BOD} \) is the rate of transfer of organic matter into leachate per unit of organic waste (kg-BOD/t-wet).

In a similar way, \( N_2O \) emission can be calculated by multiplying \( L_{TNI} \) (kg-N/year) by the \( N_2O \) emission rate (Table S2). \( L_{TNI} \), the nitrogen load transferred from organic waste into leachate in the future, is based on Eq. (15):

\[
L_{TNI} = W \times \frac{WWR}{100} \times F_{TN} \tag{15}
\]

where \( F_{TN} \) is the rate of transfer of nitrogen into leachate per unit organic waste (kg-N/t-wet).

Parameters used for the design of the landfill site are listed in Table S4.

### 2.6. Energy balance in an MSW-IP

Fig. 4 shows the process flow of an MSW-IP with a boiler and turbine system and a fluidized-bed incinerator. In this study, we improved the energy balance analysis model created for a stoker incinerator developed by Nakakubo et al. (2017) and constructed a model applied to a fluidized-bed incinerator. In the MSW-IP, the combustion gas temperature is controlled to 900 °C or higher to reduce the generation of dioxins. Technical parameter values (fluidized sand input temperature, combustion gas temperature, fly ash temperature, bottom ash temperature, fluidized sand output temperature, and furnace radiation loss) were set on the basis of data provided in an interview survey by Ebara Environmental Plant Co (http://www.eep.ebara.com/en/). In a stoker incinerator, combustion air is preheated by heat exchange with superheated steam and then supplied to the furnace. In a fluidized-bed incinerator, however, fluidized sand (input: 300 °C, output: 550 °C) is

## Page 7

circulated, and the sensible heat possessed by the fluidized sand contributes to the stabilization of the furnace temperature, and waste heat energy is converted to superheated steam energy (4 MPa, 400 °C), all of which is supplied to the turbine and not to provide superheated steam to the pollution prevention equipment. To make the facility broadly applicable regardless of specific location characteristics, we adopted an air-cooled condenser that does not require cooling water (e.g., seawater). The temperature of the turbine exhaust (moist steam) was set at 55 °C, and the power generation amount was estimated based on the enthalpy difference between the superheated steam (h = 3,214 kJ/kg) and moist steam (h = 2,127 kJ/kg). The methods used to calculate heating value, volume of required air, and volume of combustion gas in an incinerator are shown in Table S5, and the methods for calculating energy balances are shown in Table S6.

To determine the electricity balance at the MSW-IP, we estimated the electric power supply amount by deducting the on-site electric power demand from the amount of total electricity generated annually. On-site electricity demand was estimated by multiplying the amount of waste input into the incinerator (t-wet/year) by the electricity demand rate (kWh/t-wet). The rate of electric power demand was set at 150 kWh/t-wet based on the actual value at the Hiratsuka City Environmental Project Center (which uses a latest generation fluidized-bed incinerator) completed in 2013 in the Ebara Environmental Plant (Okamoto, 2015).

Because the MSW-IP is an intermediate treatment facility, incinerator ash (fly ash and bottom ash) generated at the facility is subject to final disposal. We used the same method described in section 2.5 to estimate the amount of leachate generated in a landfill for this ash. Because only inorganic matter is landfilled with this incineration method, leachate treatment consists of four processes (Ca pretreatment, coagulation sedimentation, sand filtration and activated carbon adsorption, and dechlorination treatment), and the electricity consumption rate was set at 2.25 (kWh/m\(^3\)) (Oh, 1998).

3. Monte Carlo simulation based on the validation of MSW composition

3.1. Validation settings

The energy balance analysis model of the MSW-IP developed in this study was used to estimate the heat balance per hour and thereby obtain the annual total electricity output and supplementary fuel consumption (8,760 times = 365 days × 24 hours). Fig. S5 shows the estimated energy balance results for the average composition of MSW in INC-Non. Under this condition, the heat balance (heat input = heat output) in the incinerator is satisfied, which means there is no need to supply supplementary fuel. If the estimated heat amount of the water-cooled boiler wall becomes negative, the combustion gas temperature cannot be maintained at 900 °C (the temperature required to control dioxin emissions) and input of supplementary fuel is required during the period.

Previous studies have not conducted validations for the composition of MSW input into incinerators, so the need for supplementary fuel consumption has not been sufficiently considered. However, in an MSW-IP, the MSW composition varies constantly even though homogenization of MSW is conducted in the garbage holding pits before the waste is loaded into the incinerator. Therefore, supplementary fuel is necessary during periods when large amounts of non-burnable waste and food waste are input. We conducted a validation for each input type to estimate the consumption of supplementary fuel (kerosene).

The amount of waste input into the incinerator per hour, \( \text{INPUT}_h \) (kg-wet/h), is adjusted with food waste so that the input amount of waste per hour, \( \text{INPUT} \) (kg-wet/h), becomes constant according to Eq. (16):

\[
\text{INPUT}_h = \sum_i \text{NORM.INV}(\alpha, \mu_i, \sigma_i) + \text{INPUT}_{\text{food waste}},
\]

## Page 8

deviation ( \(\sigma_i\) ) from the normal distribution was obtained by multiplying \(\mu_i\) by CV. In the verification process, which applied the standard waste composition of Japan in which \(\text{LHV} = 8,868 \text{ kJ/kg}\) wet, the observed deviation in \(\text{LHV}\) conformed to the estimated deviation under the condition \(CV = 0.23\). Table S7 shows the amounts of waste adjusted by the Monte Carlo simulation and the annual average amounts of \(\text{MSW}\). The probability distribution follows a normal distribution and does not differ greatly from the actual annual average amounts of \(\text{MSW}\), so the errors are considered to be negligibly small.

As noted above, we analyzed the energy balance 8,760 times per year for one year (365 days).

3.2. Results of energy balance simulation based on the validation of \(\text{MSW}\) composition

Fig. 5 shows the Monte Carlo simulation heat balance (heat

## Page 9

input = heat output) results. The average LHV value was 5,093 kJ/kg-wet in INC-Non and 6,972 kJ/kg-wet in INC-Sep. The heat environment in an incinerator for maintaining a combustion gas temperature at 900 °C was improved under INC-Sep. Under the condition that supplementary fuel was not input, the water-cooled boiler wall heat absorption (Fig. 5c and d) was negative 2,822 times in INC-Non and 1,252 times in INC-Sep during periods when waste with a low LHV value was input. Fig. 5e and f show the combustion gas temperature when the water-cooled boiler wall heat absorption is set to 0 under the same conditions. The results show that, without the addition of supplementary fuel, the combustion gas temperature falls to below 900 °C in many instances. We then estimated the required supplementary fuel input amount for these periods so that the heat absorption (MJ/h) by the water-cooled wall (item B in in Table S6) was raised to 0 to prevent the combustion gas temperature from falling below 900 °C, and thereby estimated the annual amount of supplementary fuel consumption.

4. Results and discussion

4.1. Evaluation results under the one-year condition

The results of the energy balance analysis are shown in Fig. 6. In LF-Anaero, where electricity can be supplied to the outside through the LFG power generation project, the annual energy balance was 544 TJ. Because electricity is not generated in LF-SAero, the energy balance was negative. The amount of electricity generated is higher in the incineration methods, so the annual energy balance was 1,384 TJ in INC-Non and 2,006 TJ in INC-Sep. It is clear that, even when a high ratio of non-burnable waste is input (INC-Non), the energy balance was still better than that of LF-Anaero. The difference in energy balance between INC-Non and INC-Sep was largely due to the difference in power supply amount because the amount of MSW input decreased in INC-Sep due to the separated collection of non-burnable waste, which led to a decrease in on-site electricity demand. The estimated annual consumption of kerosene as supplementary fuel was 201 TJ in INC-Non and 66 TJ in INC-Sep, which indicates a 135 TJ reduction in fuel could be achieved by introducing separated collection of non-burnable waste.

The estimated GHG emission results are shown in Fig. 7. For the landfill methods, the annual net GHG emissions were 749 kt-CO₂eq in LF-Anaero and 298 kt-CO₂eq in LF-SAero. LF-SAero, which does not have an energy-supply function, was able to lower GHG emissions by increasing the CO₂ ratio in LFG. The annual GHG balances for the incineration methods were 416 kt-CO₂eq in INC-Non and 277 kt-CO₂eq in INC-Sep, which clearly reflects the improvement in energy balance. Although the main contributor to GHG emissions in the landfill method is CH₄, CO₂ emission from incineration of fossil-fuel-based wastes is the main factor in the incineration method. LF-SAero and INC-Sep had very similar GHG emissions. Separated collection of non-burnable waste is therefore deemed necessary for an MSW incineration system to achieve the net GHG emission level of LF-SAero.

4.2. Comparative evaluation under the one-year condition

Fig. 8 shows a summary of the results for energy balance and GHG emissions under the one-year condition. Because the incineration method is controlled by the heat engineering process, variation caused by technical performance is small, and the important input variable is the composition of the MSW put into the incinerator. On the other hand, the landfill method introduces the decomposition of organic matter and the production of LFG through biotechnological processes. In addition, we need to consider that the LFG recovery rate is subject to outdoor management, so several of the relevant technical parameters can vary. Therefore, for the landfill method, we analyzed sensitivity ratios for LFG recovery rate (r), power generation efficiency (PE), and CH₄ ratios (θ) (Fig. S6). LFG recovery rate (r) clearly had the highest sensitivity, so we set a potential range of technical performance values (30%, 50%, and 70%). LF-SAero lowered net GHG emissions to lower than that of INC-Sep under a LFG recovery rate of 70%, but INC-Sep was most advantageous in terms of the two indicators regardless of LFG recovery rate.

4.3. Comparison of GHG emissions under the variable decomposition condition

Under the variable decomposition condition, the same amount of MSW was input for 20 years, the usual service life of this type of facility, and the period of estimating GHG emissions was 50 years. Fig. 9 shows the estimated GHG emissions for 50 years. In INC-Sep, both MSW incineration and GHG emissions are completed in the

## Page 10

initial 20-year period. On the other hand, in LF-SAero, GHG emissions will continue for approximately 50 years, taking into account the decomposition rate of organic waste accumulated in the landfill site. The cumulative value for both cases was very similar after 50 years, 5,650 kt-CO₂eq for LF-SAero and 5,542 kt-CO₂eq for INC-Sep. However, the distribution of the emissions over time was quite different because LF-SAero discharges 3,688 kt-CO₂eq in years 1–20 and 1,962 kt-CO₂eq in years 21–50. Therefore, this landfill method must still be considered as a GHG emission source for a much longer period when considering its impact on global warming.

4.4. Evaluation results of different MSW components

To clarify the impact of different waste compositions on the evaluation results of the four cases, we compared the waste compositions of Xi'an and those of three other cities (Lanzhou, Urumqi, and Shenzhen). Table S8 shows the MSW compositions in each city. Lanzhou has a high percentage of non-burnable waste in the unseparated waste, and the overall composition is relatively similar to that of Xi'an. Urumqi has a relatively higher food waste content, and Shenzhen has the highest percentage of plastic waste.

The results of the comparative evaluation of energy balance and GHG emissions for all four cities are shown in Fig. S7. Because the MSW compositions under separated collection of non-burnable waste in Lanzhou and Xi'an are very similar, similar results were obtained, and the ranking of the four cases was the same (Figs. S7a and b). The waste composition of Urumqi is not suitable for the incineration method because of the high proportion of food waste. Even though GHG emissions are low in the incineration cases, energy consumption is high (Fig. S7c). Because of its high plastic waste content and low non-burnable waste content, Shenzhen's energy supply is high and the incineration method is more advantageous (Fig. S7d). No significant differences were found between LF-SAero and INC-Sep GHG emissions among any of the four cities.

5. Conclusion

In this study, two landfill methods (LF-Anaero and LF-SAero) and two incineration methods (INC-Non and INC-Sep) were evaluated with two indicators: energy balance and GHG balance. Under the one-year condition, INC-Sep yielded the best result in terms of both indicators. Under the variable decomposition condition, the cumulative amounts of GHG emissions in a 50-year period were very similar in LF-SAero and INC-Sep. However, LF-SAero will discharge 3,688 kt-CO₂eq in years 1–20 (during the landfill's period of inputting waste) and 1,962 kt-CO₂eq in years 21–50 (when it is no longer operating). This means that the landfill method, as a GHG emissions source, must be regarded as a global warming problem for a longer period. In addition, the LFG recovery rate (r) in the landfill method introduces a large amount of uncertainty, which causes the GHG emissions to fluctuate widely. In particular, when the LFG recovery rate is less than 50%, GHG emissions will increase. Based on the above three points, we conclude that INC-Sep is a superior technical option against global warming.

We did not compare the costs of any of the methods, but we expect that the landfill method would be cheaper than the incineration method. Developing a comparative analysis of the cost-effectiveness of global warming countermeasures as they relate to MSW treatment methods remains as a topic for future study.

In the second half of 2019, the Chinese government began to establish separated MSW collection systems in some major cities (e.g., Beijing, Shanghai, and Xi'an). MSW in these systems is

## Page 11

K. Wang, T. Nakakubo / Journal of Cleaner Production 260 (2020) 120827

generally separated into four categories: food waste, recyclable waste, hazardous waste, and other waste. This change provides the possibility to explore other treatment methods, such as anaerobic digestion of food waste in the future. Liu et al. (2017) found that anaerobic digestion of source-separated organic waste reduces GHG emissions. In addition, anaerobic digestion residues can be used for composting. Studying scenarios that include these new categories of separated MSW collection also remains as a future research topic.

**CRediT authorship contribution statement**

Kehua Wang: Conceptualization, Methodology, Formal analysis, Investigation, Writing - original draft. Toyohiko Nakakubo: Conceptualization, Methodology, Writing - review & editing.

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2020.120827.

**References**

Calabrò, P.S., 2009. Greenhouse gases emission from municipal waste management: the role of separate collection. Waste Manag. 29, 2178–2187.
Dong, J., Ni, M., Chi, Y., Zou, D., Fu, C., 2013. Life cycle and economic assessment of source-separated MSW collection with regard to greenhouse gas emissions: a case study in China. Environ. Sci. Pollut. Res. 20, 5512–5524.
Global Environment Center (GEC), 1999. CDM/II Business survey results database. http://gec.jp/jp-cdm/1999cdmfs01-8/. Accessed 13 January 2019; in Japanese.
Jeswani, H.K., Smith, R.W., Azapagic, A., 2013. Energy from waste: carbon footprint of incineration and landfill biogas in the UK. Int. J. Life Cycle Assess. 18, 218–229.
Liu, Y., Ni, Z., Kong, X., Liu, J., 2017. Greenhouse gas emissions from municipal solid waste with a high organic fraction under different management scenarios. J. Clean. Prod. 147, 451–457.
Mian, M.M., Zeng, X., Nasry, A.N.B., Al-Hamadani, S.M.Z.F., 2017. Municipal solid waste management in China: a comparative analysis. J. Mater. Cycles Waste Manag. 19, 1127–1135.
Ministry of the Environment Government of Japan (MOE), 2017. National Greenhouse Gas Inventory Report of Japan in Japanese.
Nakakubo, T., Yoshida, N., Hattori, Y., 2017. Analysis of greenhouse gas emission reductions by collaboratively updating equipment in sewage treatment and municipal solid waste incineration plants. J. Clean. Prod. 168, 803–813.
National Bureau of Statistics (NBS), 2006. Ministry of Environmental Protection, China Statistical Yearbook on Environment 2006. China Statistics Press.
National Bureau of Statistics (NBS), 2016. Ministry of Environmental Protection, China Statistical Yearbook on Environment 2016. China Statistics Press.
Department of Climate Change, National Development and Reform Commission (NDRC) People's Republic of China, 2013. FY2010 Baseline Emission Factor for Regional Power Grids in China (in Chinese).
Oh, G., 1998. Study on the Development of the Evaluation Calculation System to Support the Overall Management of Municipal Solid Waste. Hokkaido University Doctoral Thesis in Japanese.
Okamoto, A., 2015. Technologies used for the high-efficiency waste power generation plant with advanced fluidized-bed incinerators – operating status of the Hiratsuka city, Kankyoujigyou center (Environment management center). Ebara Times 249, 3–7 in Japanese.
Thanh, P.T., Matsui, Y., 2012. An evaluation of alternative household solid waste treatment practices using life cycle inventory assessment mode. Environ. Monit. Assess. 184, 3515–3527.
Wang, Y., et al., 2017. Effectiveness of waste-to-energy approaches in China: from the perspective of greenhouse gas emission reduction. J. Clean. Prod. 163, 99–105.
World Bank, 2018. CO₂ emissions. https://data.worldbank.org.cn/indicator/EN.ATM.CO2E.PC?locations=CN. Accessed 9 January 2019.
Xi'an Municipal Bureau of Statistics (Xi'an MBS), 2016. NBS Survey Office in Xi'an, Xi'an Statistical Yearbook. China Statistics Press.
Zhang, Y., 2013. Analysis on garbage disposal direction of xi'an. Value Eng. 313–314 in Chinese).

