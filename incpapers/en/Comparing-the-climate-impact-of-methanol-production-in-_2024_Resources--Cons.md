## Page 1

Comparing the climate impact of methanol production in Europe: Steam methane reforming vs. Plastic waste gasification processesKristiano Prifti<sup>a</sup>, Fabian Lechtenberg<sup>b</sup>, Flavio Manenti<sup>a</sup>, Antonio Espuña<sup>b</sup>, Moisés Graells<sup>b,\*</sup>  
<sup>a</sup> CMIC Department "Giulio Natta", Politecnico di Milano, Piazza Leonardo da Vinci 32, Milano, 20133, Italy  
<sup>b</sup> Chemical Engineering Department, Universitat Politecnica de Catalunya, EEBE, Av Eduard Maristany 16, Barcelona, 08019, Spain

ABSTRACT

This study compares the climate change impacts of three methanol production processes: the conventional method via steam methane reforming, and two alternatives – gasifying and electrifying – which utilize plastic waste as feedstock. A gate-to-gate LCA approach is employed, considering credits and substitution impacts for avoiding traditional end-of-life treatment of plastic waste. Influential local parameters for GWP reduction are identified to include electricity carbon footprint, waste treatment infrastructure, incinerator efficiency, and the utilization of captured CO<sub>2</sub> streams. Regional conditions are found to be crucial, as demonstrated by a case study comparing technology choices among EU27+3 countries. The study concludes that the novel plastic waste treatment and methanol production processes, have the potential to mitigate climate change impact, particularly when diverting plastic waste from incineration. With carbon-neutral electricity and avoided incineration, the specific impact reduction in methanol production can reach 2 kg CO<sub>2</sub>e per kg methanol.

1. Introduction

More sustainable management of plastic waste is at the center of public and legislative debates since China drastically reduced imports of lower quality grade plastic scrap with new legislation in 2017. In the USA, the Chinese Green Fence and National Sword policies resulted in increased landfilling, rising quality of landfilled waste, and lower recycling rates (Vedantam et al., 2022). Without the implementation of new policies, it is unlikely for these trends to revert and move towards a more sustainable system.

In Europe, the current legislative framework for plastic recycling is set by directives 2008/98/EC, 94/62/EC, and 2019/904/EC which define recycling targets for packaging waste, municipal waste, and PET bottles for the years 2025 and 2030. Moreover, the oil and gas crisis that followed the COVID-19 pandemic and the sanctions on Russian natural gas have created further interest in the valorization of plastic waste as a raw material for energy and fuel production. In this context, plastic waste as a source of hydrocarbon has become relevant also in broader future revisions of the Renewable Energy Directive, which targets carbon neutrality by 2050 (Qureshi et al., 2020).

European nations employ a diverse strategy for waste management, incorporating recycling, incineration, and landfilling. The trajectory of European policy, as detailed in the 1999 landfill directive (European Parliament and Council, 1999) and its subsequent amendment in 2018 (European Parliament and Council, 2018), has been firmly aimed at reducing reliance on landfilling. This legislative framework specifically prohibits the disposal of recyclable components of municipal waste in landfills by 2030. The impact of these policy measures in shifting the waste management paradigm towards energy recovery and recycling is demonstrably significant, as observed over recent decades (Plastics Europe, 2022). Mechanical recycling is currently primarily applied to industrial plastic waste, which has higher purity and can be more reliably mechanically recycled in resins with commercially appealing properties (Larrain et al., 2021). For municipal waste, the sorting step is the bottleneck that makes mechanical recycling not yet economically feasible (Roosen et al., 2022). It is also evident how successful this approach can be when mixed and separate collection schemes are compared. In 2020, Plastics Europe reported rates of recycling 13 times higher for waste collected separately. In the packaging sector, the rate of recycling for waste collected separately was 80 times higher than for mixed waste (Plastics Europe, 2022), showing how waste quality is a key parameter in determining EOL treatment.

Plastic demand is rising, and poor EOL management raises health concerns, particularly from microplastics entering the food chain (Hale et al., 2020). The focus is now on thermochemical recycling like pyrolysis and gasification for handling low-quality recycled waste on an industrial scale (Lase et al., 2023; Keller et al., 2022).

## Page 2

The main product of plastic waste pyrolysis is a complex mixture of aromatic and aliphatic hydrocarbons with properties comparable to those of gasoline and diesel (Anuar Sharuddin et al., 2016). This pyrolysis oil is used as a fuel in industrial boilers and furnaces. In order for it to be suitable for combustion in standard engines, refining is necessary. Thus, the oil is typically sold to crude oil refineries rather than distilled on-site. Currently, pyrolysis leads to the indirect combustion of waste as a synthetic fuel, with environmental benefits that derive from offsetting crude oil extraction for subsequent refining and use in diesel and gasoline engines (Pacheco-López et al., 2021).

Gasification can be applied to plastic waste mixtures to produce syngas using technological expertise coming from biomass and coal gasification (Lopez et al., 2018). It is a promising strategy for treating and valorizing lower quality waste. Syngas is used in a variety of chemical production processes including ammonia, methanol, hydrogen, and Fisher-Tropsch fuels. Methanol in particular has been identified as a key molecule for the energy transition and the chemical industry (Olah, 2005), which is already manufactured in gasification plants from coal (Xu et al., 2017) and biomass (Tezer et al., 2022). Moreover, methanol is one of the most important bulk chemicals and a primary consumer of natural gas through SMR (Bisotti et al., 2021). Europe is also a net importer of methanol and consumed 11.16 million tons in 2023 (Expert Market Research, 2023). There is a significant environmental benefit potential in diversifying the production mix of methanol and reducing its dependence from fossil sources.

In this context, alternative synthesis methods are being explored. One approach is the direct hydrogenation of \( \text{CO}_2 \) with sustainable hydrogen, obtained through electrolysis of water using solar or wind power (Ullah et al., 2023). Another approach involves biomass gasification, which converts biomass feedstocks such as agricultural residues, forestry waste, or dedicated energy crops into synthesis gas containing carbon monoxide and hydrogen. The syngas is then converted to methanol through conventional catalytic processes. Both pathways offer potential for carbon emission reduction by recycling and utilizing \( \text{CO}_2 \) derived from industrial sources or from the air. An extensive review on bio-methanol was carried out by Gautam et al. (2020) while Schwiderowski et al. (2022) reviewed the current industrial scenario of direct \( \text{CO}_2 \) hydrogenation.

In this work, the environmental sustainability of plastic waste gasification and subsequent methanol synthesis is assessed and compared with the BAU production of methanol using SMR, accounting for geographical differences in waste management and electrical grid footprint in Europe. The plastic gasification process is evaluated in two different configurations: a traditional solid fuel gasification scheme, and an electrified configuration. The effectiveness of electrification strategies in reducing the GWP of bulk chemicals' production is assessed.

2. Methods

The ISO 14044 standard for LCA (ISO, 2006) is used. In this section, the first two steps, i.e. "Goal and Scope" and "Life Cycle Inventory", are documented. The derived inventories and outcomes from the impact assessment phase are aggregated and presented, highlighting key parameters that allow for regional adaptation and contextual understanding for the identification of thresholds for the best choice of technology. Most importantly, we adopt a consequential approach, quantifying and attributing credits and substitution impacts resulting from the diversion of plastic waste from its conventional EOL scenarios. This diverges from models that consider inputs as burden-free, applicable when assessed technologies address newly generated plastic waste for which additional EOL capacities need to be installed. We assess and compare this approach to the situation where utilizing plastic waste for methanol production reduces the need for incineration and landfilling.

2.1. Goal and scope

The goal of this study is the quantification of the climate change benefits of two novel plastic waste gasification technologies aimed at methanol synthesis. We aim to shed light on the effectiveness of these emerging technologies at an early adoption phase in contributing to environmental sustainability. Specifically, the following question is addressed: "Does the diversion of plastic waste from its original EOL to the considered chemical recycling pathways for methanol production alleviate pressure on climate change?".

One of the two assessed thermochemical recycling pathways uses unit operations with high Technology Readiness Level (TRL) for fast deployment and is referred to as "gasforming". The other process, "electrifying", follows the same process steps but is fully electrified and has no direct \( \text{CO}_2 \) emissions. The processes differ in their design ideology, as gasforming targets fast deployment with conventional and economically appealing solutions, while electrifying targets the lowest possible climate change impact with minimum regard for current economic feasibility (Pritti et al., 2023a).

Fig. 1 shows the system boundaries of the assessment. It is a gate-to-gate approach, starting from the collected plastic waste, ending at the produced methanol. The basis for determining the best choice of technology is the functional unit, which is chosen as the production of 1 kg of methanol. Gasforming and electrifying also perform the function of "treatment of plastic waste", which should be included within the functional unit for a fair comparison. Section 2.3 elaborates how this multi-functionality is resolved via the assignment of credit and substitution impacts for avoiding the original EOL, i.e. landfilling or incineration.

A regionalized assessment is performed, calculating the GWP (IPCC 2013 100a) for each of the three assessed pathways in any of the EU27+3 countries. The European Union (EU) constitutes an excellent geographical region to assess the environmental impact of technologies for multiple reasons. First and foremost, the abundance of agencies that collect data independently guarantees free access to large amounts of reliable and reproducible free data. In this context, the EU region allows having the same information width that characterizes a perspective analysis, but without the burden of an extensive assumption framework of which the practical feasibility is difficult to judge.

Other potential methanol production pathways (e.g. coal, biomass, captured \( \text{CO}_2 \), sludge ...) are not considered as competing technologies, but rather as waste treatment and, thus, meaningful for the specific waste rather than the product. Gasification should target plastic waste of a lower quality that is not suitable for mechanical recycling. For an environmental assessment of mechanical recycling, refer to Davidson et al. (2021).

2.2. Life cycle inventories and process description

Fig. 2 shows the simplified life cycle inventories of the assessed processes. The input process data utilized in this study were sourced from previous research and the currently available databases, as elaborated upon subsequently.

2.2.1. Steam methane reforming

About 55%-65% of worldwide methanol is produced from natural gas via SMR, the remaining 30%-35% is made from coal gasification (National Energy Technology Laboratory (NETL), 2021). Due to the nature of these raw materials, a high environmental impact is unavoidable, with coal being especially carbon intensive. SMR requires an external energy input which, in practice, is usually supplied by a surplus of natural gas that is combusted in a furnace, leading to direct process emissions. In Fig. 2 these emissions are implicit in the "Heat" input of 6.93 MJ. Apart from that, the process of producing methanol from natural gas via SMR has a minor external electricity input and uses auxiliary water for steam generation and natural gas for heat

## Page 3

production. Internal process energy integration allows for electricity generation within the plant itself, which is the reason the plant is rather independent of grid electricity footprint. Here, the inventories were directly taken from ecoinvent (Althaus et al., 2007). Alternative inventories and detailed process descriptions for natural gas to methanol via SMR can be found in Chen et al. (2019) and Li et al. (2018).

2.2.2. Gasforming

The gasforming process is described in detail in Prifti et al. (2023a). It comprises a gasification unit with an oxygen input that comes from an Air Separation Unit (ASU), a subsequent steam reforming unit, and a syngas conditioning part where a 99% pure CO₂ stream is captured. This is followed by the methanol synthesis and distillation steps. Most of the unit operations in this design have a TRL of 9 with large scale applications in the industry. The exception is the gasification chamber, which, for plastic waste, is still under development, starting from design concepts inherited by coal and biomass gasification units with an approximate TRL of 5/6 (Parrillo et al., 2024). It should be noted that it is not sufficient to compare the processes until the syngas conditioning

Fig. 1. Scope of the LCA. The comparison focuses on gasforming and electroforming of waste plastic compared to methanol production from natural gas. Two EOL alternatives for the source of waste plastic are considered: plastic that would otherwise go to incineration or landfill. Diverting waste plastic from incineration leads to credits for avoided emissions and substitution impacts of incurred activities to replace heat and electricity production.

## Page 4

step because they have different energy and material demands, which can be integrated to improve overall process efficiency.

As shown in Fig. 2, gasforming requires 0.8 kg plastic waste per 1 kg of methanol produced. In the designs proposed by Prifti et al. (2023a) multiple plastic mixtures including Polyethylene (PE), Polypropylene (PP), and Polystyrene (PS) are analyzed. These are the most common plastics used in the packaging industry, with the shortest cradle-to-grave time, and largest volumes traded (Plastics Europe, 2022). Gasification tolerates minor contaminants but is sensitive to the feed's CHNO composition and Lower Heating Value (LHV) (Basu, 2013). Contaminants like paints, impacting plastic recyclability, minimally influence gasification efficiency (Arena et al., 2010). The estimated waste composition of 54% PE, 36% PP, and 10% PS, mainly from packaging residues, serves as an educated guess, which may not exactly match all assessed regions. Our evaluation method can approximate LHV variability in GWP calculations (Equation B.1), facilitating future investigations of plant performance with different feedstocks.

Process heat is provided by burning natural gas. The remaining energy input is electricity. Similar to coal- and biomass-based processes, gasforming requires an additional oxygen input. Here, we assume that this oxygen is produced onsite, and the associated impacts are split into two components. Apart from facility construction impacts, we assume a specific electricity consumption of 0.324 kWh per kg of oxygen produced (Ebrahimi et al., 2015).

The captured \(\text{CO}_2\) of the process has commercial purity but no defined use case. The stream is available at 99.5% w/w purity at atmospheric pressure. Impacts of storage and transportation can be computed individually depending on the use case and summed to the GWP. As an example, compression to 20 bar in cylinders would increase the electrical power consumption of the process by roughly 10%. For an extensive discussion on this topic, the reader is referred to Cruz et al. (2021).

2.2.3. Electrforming

Electrforming is described in Prifti et al. (2023b). The process relies only on electrified unit operations. \(\text{H}_2\) for syngas conditioning is provided by water electrolysis. The technological bottleneck of this process design is the high electrical demand of the electrolyzer and reformer. If the demand is linked to renewable sources, their intermittent nature represents a challenge for chemical processes that are conventionally continuous. High temperature unit operations such as steam methane reformers and gasifiers suffer from thermo-mechanical fatigue when frequent start-up and shutdowns occur. However, this process was designed with the purpose of minimizing carbon emissions, which can be achieved when operated with carbon-neutral electricity. With 4.0 kWh electrforming consumes almost triple the amount of electricity compared to gasforming, making the CF of electricity the most important environmental variable of this process.

2.3. Credits and substitution impacts

Special attention should be given to the climate change impact associated with the use of waste material. The gasforming and electrforming processes treat varying quantities of plastic waste per kilogram of methanol produced, resulting in distinct effects. To address this, the proposed evaluation procedure separates the plastic waste treatment from the functional unit by incorporating “credit” and “substitution” impacts, taking into account the avoided EOL impacts of the plastic waste.

Avoiding landfilling is not considered to yield any substitution impacts or credits since landfilling waste plastic does not lead to (short-term) carbon emissions that would be avoided, nor does it result in the production of a valuable substitute product. On the contrary, avoiding the incineration of plastic waste results in credits due to the offset of direct emissions associated with burning plastic. A value of 2.3 kg \(\text{CO}_2\) per kg of plastic incineration avoided has been used, based on the ecoinvent inventories “treatment of waste plastic, mixture, municipal incineration”. These inventories assume a certain waste plastic composition, reflective of Swiss municipal waste, and specific incineration efficiency parameters, with gross electric and thermal efficiency technology mixes of 15.84% and 28.51%, respectively. The valuable by-products from incineration, namely electricity and heat, are thus assumed to be substituted by equivalent market activities. This has been done before by Salah et al. (2023). However, our approach of splitting the “avoided burdens” into credit and substitution components allows to better encompass the regional differences in EOL infrastructure. Figure C.1 illustrates and explains the outcomes that may arise under different scenarios.

2.4. Base case and assumptions

Base case key parameter specifications and their ranges are summarized in Table 1. The CF of electricity is crucial in assessing technology impacts and is tested across its technically relevant range. For prospective insights we consider negative CF values (achievable through technologies like biomass electricity with carbon capture), although no study region currently achieves net-negative CF. The upper range includes Cyprus, which has the highest CF among \(\text{EU}27+3\) countries (Wernet et al., 2016).

The efficiencies of incinerators treating plastic waste affect substitution impacts. A 2019 EU regulation (European Parliament and Council, 2019) sets minimum efficiency standards for municipal solid waste energy recovery. The Waste Framework Directive (European Parliament and Council, 2008) mandates energetic efficiencies using “R1 efficiency” criteria. Despite findings that many incinerators operate below these standards (Equanimator Ltd for Zero Waste Europe, 2023), we assume incinerators achieve 65% R1 efficiency, with 19.2% electrical efficiency. Heat-only incinerators require 49.2% thermal efficiency to meet these thresholds.

In the base case, we assume the concentrated \(\text{CO}_2\) stream produced in the gasforming process (0.724 kg \(\text{CO}_2\) per kg methanol) is utilized and not released. The remaining \(\text{CO}_2\) (0.711 kg \(\text{CO}_2\) per kg methanol) is emitted as untreated flue gases.

Several methodological key assumption should be mentioned. Firstly, impacts associated with the collection and sorting of plastic waste are excluded from the study due to its focus on making optimal decisions between methanol production and various end-of-life (EOL) scenarios for plastics. This gate-to-gate assessment is considered appropriate since all compared alternatives share these initial impacts, thereby allowing a focus on subsequent stages. Secondly, the lifecycle inventories for gasification rely on chemical process simulations that are based on a specific assumed composition of plastic waste, subject to several detailed modeling assumptions as noted in Prifti et al. (2023a,b). Finally, the input data utilized in this study are sourced from existing research, databases, and literature, representing the best available information at the time and are justified in the corresponding sections of our work. This framework is designed to be flexible, facilitating updates as new data becomes available. Calculations can be reproduced and updated with the publicly available spreadsheet (Lechtenberg, 2024).

## Page 5

3. Results

The following sections formalize the “life cycle impact assessment” and the “interpretation” steps of the ISO 14044 standard for LCA (ISO, 2006).

3.1. Base case

3.1.1. Global warming potential of technologies

The GWP of each technology is defined by Equation B.1. Using this equation, the GWP of the BAU production of methanol from SMR can be estimated in the range 0.80 to 0.87 kg CO₂e per kg of methanol, with the minimum corresponding to carbon-neutral electricity and the maximum with a CF of 1000 g CO₂e per kWh. The decision between BAU production and the gasification pathways is expressed in terms of ΔGWP, the difference between gasification and BAU. As can be seen from Fig. 3, these values range from −2.3 to 3.5 kg CO₂e per kg methanol. Negative values in this context do not indicate a carbon sink, since these numerical values are a measure of the relative impact of the process with respect to the current BAU. Consequently, negative values should be interpreted as “better than BAU”.

When considering landfilling as the EOL for plastic waste, no credits are assigned to thermochemical recycling. Using the derived equation, and as can be seen from Fig. 3(a), it can be determined that gasification of plastic waste is preferable only with CF of electricity lower than 204 g CO₂e per kWh. In this scenario, the best solution is always electroforming. Gasforming reduces GWP only if carbon-negative electricity is used, e.g. via processes such as bioenergy with carbon capture and storage (BECCS) (Bui et al., 2021).

When avoiding incineration, already at a carbon intensity lower than 985 g CO₂e per kWh gasforming outperforms the BAU. Gasforming benefits from larger credits than electroforming since it consumes more plastic on a methanol basis (0.80 kg vs. 0.44 kg per kg methanol). This makes it the preferred choice for non carbon-neutral electricity. Electroforming offers the highest GWP reduction when carbon negative electricity is used. This scenario is in line with the intended application of electroforming as a technology targeting long-term decarbonization goals rather than current infrastructure. The analysis shows that, considering GWP as the main indicator, gasforming and electroforming are in line with their intended design objectives.

Gasforming can alleviate GWP in many locations, and several studies show also appealing economics at certain scales (Prifti et al., 2023a; Afzal et al., 2023; Tomic et al., 2024). So, its short-term application seems valid from economic and environmental perspectives. Electroforming on the other hand is unsuited to most of the current infrastructure both in economic and environmental terms, but in a more decarbonized infrastructure it is a suitable strategy to reach carbon neutrality in plastic waste treatment, especially in the long-term.

Finally, the risks of the carbon tunnel vision in environmental assessments are evident: by using only GWP as a sustainability metric, the environmental impact of landfilling is minimal. This makes the solution very appealing in this impact category, to the extent that in many scenarios, it would be beneficial to substitute incineration with landfilling.

The outlook can substantially change when other impact categories are accounted for (see Appendix E). Moreover, using GWP alone does not account for resource depletion and the broader concept of circularity, which LCA can help to assess and implement.

3.1.2. Regionalized assessment and best choice of technologies

By accounting for the carbon intensity of electricity in each EU27+3 country it is possible to identify which countries could benefit from using gasification schemes in treating their plastic waste, and how. The results are summarized in Fig. 4. It should be noted that the fractions of waste management practices shown in the Figure refer to all plastic waste management data obtained from Plastics Europe (2022). Nevertheless, the results and conclusions can be extended to plastic waste streams of similar composition. According to the base case results, only Cyprus currently has no option to improve the GWP of their plastic waste treatment through the assessed pathways. This is caused by the very high carbon intensity of the electric grid (higher than 985 g CO₂e per kWh). Below this threshold the remaining countries can benefit from redirecting plastic waste from incineration to gasforming, unless the CF becomes negative enough (−19 g CO₂e per kWh) for electroforming to become more appealing.

When considering landfilling, only five countries outperform the BAU scenario with a CF below 204 g CO₂e per kWh and, thus, could reduce GWP by diverting plastic waste towards chemical recycling: Belgium (BE), France (FR), Sweden (SE), Switzerland (CH) and Norway (NO). The only country among these with a significant share of landfilling is France (31%), with Switzerland having no landfill at all. Electroforming emerges as the preferred technology in countries where the electricity mix is characterized by low carbon intensity, as gasforming becomes less attractive in the absence of credits.

The results from employing a burden-free approach to plastic waste management coincide with those from diverting waste from landfills, as no credits and substitution effects are assigned to landfill. The key finding is that, in its base case, gasforming as a plastic waste treatment method does not lower the impact on climate change if it merely extends current EOL capacities without modification. Therefore, it is crucial to recognize that the potential climate change benefits of gasforming could have been missed without considering the credits and substitution effects. This consideration becomes crucial when deciding on the decommissioning and replacement of old incineration plants, or when a societal reduction in plastic usage allows us to phase out obsolete treatment capacities.

It can be concluded that diversion of waste treatment from incineration to gasforming is already a viable pathway to reduce GWP of the EOL of plastic waste in the near future. Landfilling is also an option to reduce GWP but, due to the aforementioned European legislation (European Parliament and Council, 2018), expansion of landfilling is not considered as a valid option.

3.2. Scenario assessment

Table D.1 summarizes the thresholds for the calculated scenarios on the key parameters. The remainder of Appendix D provides results and discussion on an additional scenario.

3.2.1. Recovery of thermal energy

Incinerators can be designed for electricity or thermal heat production. When the design prioritizes heat production, a thermal efficiency of 49.2% is achievable, influencing the allocation of credit and substitution impacts accordingly. As evident from Table D.1 with a threshold range of 1993 g CO₂e per kWh to 74 g CO₂e per kWh in the incineration case, this shift makes gasforming much more appealing as the substitution of thermal energy leads to much lower impacts than the substitution of highly carbon intensive electricity. This approach to incinerator design is especially common in northern regions, where the demand for heating is significantly higher. As a consequence, in these regions, it is advisable to take advantage of plastic waste as a source for chemical production and satisfy the heat demand through alternative resources.

As evident from Equation B.1 the plastic waste composition may also affect the substitution impact via the LHV. The higher the energetic content of the raw material, the higher are the substitution impacts and vice versa.

## Page 6

Fig. 3. GWP reduction potential of gasification processes, compared to the BAU of producing methanol from SMR and treating plastic waste through (a) landfill or (b) incineration. The high electrical demand of electroforming favors the process at low electricity CF when landfill is considered. In the case of incineration, the lower amount of plastic treated by electroforming penalizes the process in terms of missed credits for avoiding incineration of the waste, giving the edge to gasforming.

Fig. 4. Base case decision map for best choice of technology in the EU27+3 regions. Horizontal stacked bars represent the CF thresholds for which each of the three assessed alternatives minimizes GWP. Vertical stacked bars indicate the current share of EOL practices. If applicable, the fractions which have the potential to reduce impact via the deployment of a gasification strategy are connected to the corresponding entry at the country's CF on the horizontal bars. The map below is a convenient visual summary of the main results.

## Page 7

Table 2: GWP of methanol production from SMR, Gasforming and Electrforming in the base case for five selected European countries and the EU average. Shown are, apart from the GWP using methanol as a functional unit, adjusted values using plastic treatment as the functional unit (GW P<sub>Electron/Gas</sub>/P<sub>Gas</sub>). The corresponding GWP reduction potential (ΔGWP) from diverting the entire amount of plastic waste from landfill or incineration are calculated from this indicator, the total available plastic waste in each region and the current share of landfill and incineration. Orange highlighted cells indicate the best technology choice in the corresponding category.

| Unit | FR | BE | ES | DE | PL | EU |
|-------|----|----|----|----|----|----|
| CF    | kgCO<sub>2</sub>e/kWh | 74.20 | 203.40 | 259.60 | 476.10 | 935.90 | 346.60 |
| P. Waste | Mt | 3.760 | 0.578 | 2.567 | 5.419 | 2.051 | 29.500 |

**Diversion from Landfill:**

| Landfill | % | 31 | 2 | 36 | 2 | 41 | 23 |
|----------|----|----|----|----|----|----|----|
| GW P<sub>SM</sub>R | gCO<sub>2</sub>e/kg MeOH | 0.80 | 0.81 | 0.82 | 0.83 | 0.87 | 0.82 |
| GW P<sub>Gas</sub> | kgCO<sub>2</sub>e/kg MeOH | 0.84 | 0.93 | 0.97 | 1.11 | 1.43 | 1.03 |
| GW P<sub>Electri</sub> | kgCO<sub>2</sub>e/kg MeOH | 0.30 | 0.81 | 1.04 | 1.90 | 3.73 | 1.38 |
| GW P<sub>Gas</sub> | kgCO<sub>2</sub>e/Plastic | 0.04 | 0.14 | 0.18 | 0.35 | 0.70 | 0.25 |
| GW P<sub>Electri</sub>Plas | kgCO<sub>2</sub>e/Plastic | -1.16 | -0.01 | 0.50 | 2.43 | 6.54 | 1.27 |
| ΔGW P<sub>Gas</sub> | ktCO<sub>2</sub>e | 52 | 2 | 171 | 19 | 586 | 1700 |
| ΔGW P<sub>Electri</sub> | ktCO<sub>2</sub>e | -1354 | -0 | 457 | 132 | 5497 | 8632 |

**Diversion from Incineration:**

| Incineration | % | 44 | 59 | 21 | 57 | 32 | 42 |
|-------------|----|----|----|----|----|----|----|
| GW P<sub>SM</sub>R | kgCO<sub>2</sub>e/kg MeOH | 0.80 | 0.81 | 0.82 | 0.83 | 0.87 | 0.82 |
| GW P<sub>Gas</sub> | kgCO<sub>2</sub>e/kg MeOH | -0.92 | -0.66 | -0.55 | -0.13 | 0.77 | -0.38 |
| GW P<sub>Electri</sub> | kgCO<sub>2</sub>e/kg MeOH | -0.66 | -0.06 | 0.21 | 1.22 | 3.38 | 0.61 |
| GW P<sub>Gas</sub> | kgCO<sub>2</sub>e/Plastic | -2.15 | -1.84 | -1.71 | -1.20 | -0.12 | -1.50 |
| GW P<sub>Electri</sub>Plas | kgCO<sub>2</sub>e/Plastic | -3.35 | -1.99 | -1.40 | 0.88 | 5.72 | -0.48 |
| ΔGW P<sub>Gas</sub> | ktCO<sub>2</sub>e | -3551 | -628 | -922 | -3706 | -77 | -18646 |
| ΔGW P<sub>Electri</sub> | ktCO<sub>2</sub>e | -5547 | -679 | -755 | 2721 | 3757 | -5987 |

3.2.2. Gasforming emissions

The final destination of a pure CO<sub>2</sub> stream plays a pivotal role in determining the GWP performance of gasforming. Directly releasing this CO<sub>2</sub> into the atmosphere significantly undermines the environmental benefits of the technology. In scenarios where gasforming is compared to electroforming and BAU practices, its superiority is notably constrained. This narrow advantage highlights the importance of identifying viable methods for the storage or utilization of CO<sub>2</sub> to fully leverage gasforming's potential. Specifically, gasforming outperforms electroforming and BAU only in the case of diverting plastic waste from incineration within an electricity footprint range of 247 g CO<sub>2</sub>e per kWh to 602 g CO<sub>2</sub>e per kWh, underscoring the conditional effectiveness of the technology based on CO<sub>2</sub> management strategies.

3.3. GWP reduction at scale

Table 2 elucidates the large-scale application potential of the processes within five selected European nations, in addition to the collective EU27+3. As evident from the previous discussion, the suitability of these processes is highly dependent on a multitude of conditions, rendering their application complex. The discussion and the quantitative analysis presented within Table 2 are framed by an attributional approach, albeit incorporating consequential elements. However, it should be noted that the resultant calculations are an optimistic approximation, with the understanding that additional factors, such as renewable energy availability constraints and infrastructural inadequacies, should be taken into account for a comprehensive assessment.

Despite these caveats, Table 2 provides an informative comparison. The table lists the GWP based on the original functional unit of one kilogram of methanol produced, and subsequently rescales these values to one kilogram of plastic waste treated. This rescaling is crucial for appraising the GWP reduction capability at a national scale, necessitating the multiplication of the GWP per kilogram by the amount of available plastic waste from the respective EOL fractions.

The data reiterates the constrained potential of landfill diversion strategies for GWP reduction. Among the listed nations, France stands out with a reduction potential of 1354 kt CO<sub>2</sub>e, thereby affirming the country's conditions for the implementation of electroforming at scale.

The evaluation of the incineration scenario unveils a noteworthy shift when the functional unit is recalibrated from methanol production to the treatment of plastic waste. For instance, within Belgium's context, the GWP for gasforming and electroforming are -0.66 kg CO<sub>2</sub>e and -0.06 kg CO<sub>2</sub>e, respectively, on a methanol functional unit basis. However, when the functional unit is switched to plastic waste treated, electroforming becomes more favorable with a lower impact of -1.99 kg CO<sub>2</sub>e compared to -1.84 kg CO<sub>2</sub>e for gasforming. This inversion can be attributed to the lower plastic waste input requirements of electroforming, which, in scenarios of limited plastic waste availability, yields a larger quantity of methanol per unit of waste processed, thereby enhancing the GWP reduction potential at scale.

Lastly, a superficial assessment based on EU27+3 averages might misleadingly suggest a pessimistic benefit of diverting from landfill and indicate a GWP reduction potential of 5987 kt CO<sub>2</sub>e from incineration diversion. However, this average overlooks the conditions of individual countries. A national-level analysis reveals that Belgium and France alone exceed this average potential, emphasizing the necessity for a regionalized approach to accurately capture the variegated potential of these technologies across different jurisdictions.

4. Conclusion

Waste-to-resource pathways such as the recently presented technologies for methanol production using waste plastic can potentially create a more sustainable chemical industry and global supply chain.

## Page 8

This contribution extends the existing body of literature on chemical recycling technologies by complementing the technological and economic assessment of two gasification variants with a climate change oriented LCA, while also quantifying how electrification strategies could impact on the current sustainability of said process.

Broadly, our research delineates that electrforming stands out as the preferred method for diverting waste from landfill in areas where electricity has a low carbon intensity. Conversely, gasforming emerges as the more appropriate technique for processing waste diverted from incineration in locales where electricity has a moderate carbon intensity. This suitability hinges on moderate substitution impacts related to electricity production and heat supply, coupled with the deployment of an efficacious strategy for managing the captured \(\text{CO}_2\) stream. Looking towards the future, should the energy sector's decarbonization trajectory continue positively, ensuring the availability of ample low-carbon electricity, electrification promises to resolve numerous technical challenges—among them, the issue addressed in this manuscript.

Within Europe, there are countries that exhibit regional conditions which could allow them to exploit plastic waste as a conventional hydrocarbon feedstock, contributing to a more circular economy. Considering the relative ease of trading goods within the Schengen Area, it is not impossible to think of a trade network to manage the waste within the boundaries of the EU and take advantage of the local abundance of resources.

Most of these key parameters are not directly under the control of the stakeholders in this new area at the intersection of the chemical industry and the plastic recycling sector, so the information curated in this work should help these decision-makers to adapt to the current local system and market conditions.

The study highlights the importance of regionalizing comparative LCAs, as the average assessment of \(\text{EU}27+3\) would lead to imprecise conclusions about the best technology choice as well as the GWP reduction at scale. Following our base case, at national level it is found that France has appropriate conditions to potentially reduce GWP by \(1.3 \text{Mt} \text{CO}_2 \text{e}\) by diverting plastic from landfill to electrforming and \(5.5 \text{Mt} \text{CO}_2 \text{e}\) by diverting from incineration to gasforming.

Limitations related to data availability and quality, extrapolation of results from simulation-based work, and limited consideration of consequential effects should be acknowledged when using the presented results. Despite these limitations, the work yields a promising outlook on the deployment of additional solutions for the waste treatment and chemical sectors, powered by the concepts of industrial symbiosis and circular economy. Moreover, a practical mathematical framework is supplied, ready to accommodate follow-up investigation with up-to-date data.

Further studies should expand the scope of this assessment to include resource depletion and other environmental targets and, finally, to consider the impact of these processes on planetary boundaries. Moreover, circular plastic production systems should receive more attention in the assessment of waste-to-resource pathways.

**ASU** Air Separation Unit  
**BAU** Business As Usual  
**CF** Carbon Footprint  
**EOL** End-Of-Life  
**EU** European Union  
**GWP** Global Warming Potential  
**LCA** Life Cycle Assessment  
**LHV** Lower Heating Value  
**PE** Polyethylene  
**PP** Polypropylene  
**PS** Polystyrene  
**SMR** Steam Methane Reforming  
**TRL** Technology Readiness Level  
**CRediT authorship contribution statement**

**Kristiano Prifti:** Writing – original draft, Visualization, Validation, Methodology, Data curation, Conceptualization, Writing – review & editing. **Fabian Lechtenberg:** Writing – original draft, Visualization, Software, Methodology, Formal analysis, Data curation, Writing – review & editing. **Flavio Manenti:** Writing – review & editing, Supervision. **Antonio Espuña:** Writing – review & editing, Supervision. **Moisès Graells:** Writing – review & editing, Supervision, Project administration, Funding acquisition.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

All data has been obtained from literature and simulations. The input data used for obtaining the results is completely contained within the Figures and Tables of the manuscript and appendices, as well as in Zenodo (Lechtenberg, 2024).

**Acknowledgments**

Grant PID2020-116051RB-I00 (CEPI) funded by MCIN/AEI/10.13039/501100011033 and by “ERDF A way of making Europe” is fully acknowledged. Fabian Lechtenberg gratefully acknowledges the “Departament de Recerca i Universitats de la Generalitat de Catalunya” for the financial support of his predoctoral grant FI-2022.

**Appendix A. Supplementary data**

Supplementary material related to this article can be found online at https://doi.org/10.1016/j.resconrec.2024.107653.

**References**

Afzal, S., Singh, A., Nicholson, S.R., Uekert, T., DesVeaux, J.S., Tan, E.C.D., Dutta, A., Carpenter, A.C., Baldwin, R.M., Beckham, G.T., 2023. Techno-economic analysis and life cycle assessment of mixed plastic waste gasification for production of methanol and hydrogen. Green Chem. 25, 5068–5085. http://dx.doi.org/10.1039/D3GC00679D.  
Althaus, H.-J., Hischier, R., Osses, M., Primas, A., Hellweg, S., Jungbluth, N., Chudacoff, M., 2007. Life Cycle Inventories of Chemicals. Technical Report, Swiss Centre for Life Cycle Inventories, p. 957.  
Anuar Sharuddin, S.D., Abnisa, F., Wan Daud, W.M.A., Aroua, M.K., 2016. A review on pyrolysis of plastic wastes. Energy Convers. Manage. 115, 308–326. http://dx.doi.org/10.1016/j.enconman.2016.02.037.  
Arena, U., Zaccariello, L., Mastellone, M.L., 2010. Fluidized bed gasification of waste-derived fuels. Waste Manag. 30, 1212–1219. http://dx.doi.org/10.1016/j.wasman.2010.01.038.  
Basu, P., 2013. Biomass Gasification, Pyrolysis and Torrefaction. Elsevier Science & Technology Books, p. 548.  
Bisotti, F., Fedeli, M., Prifti, K., Galeazzi, A., Dell'Angelo, A., Barbieri, M., Pirola, C., Bozzano, G., Manenti, F., 2021. Century of technology trends in methanol synthesis: Any need for kinetics refitting? Ind. Eng. Chem. Res. 60, 16032–16053. http://dx.doi.org/10.1021/acs.iecr.1c02877.

## Page 9

Table 1: Summary of the study's findings on the impact of various factors on the performance of the model.

