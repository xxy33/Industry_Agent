## Page 1

Carbon footprints of incineration, pyrolysis, and gasification for sewage sludge treatment

Huimin Chang<sup>a,b</sup>, Jiayi Yuan<sup>a</sup>, Yan Zhao<sup>a,*</sup>, Valentina Bisinella<sup>c</sup>, Anders Damgaard<sup>c</sup>, Thomas H. Christensen<sup>c</sup>

<sup>a</sup> School of Environment, Beijing Normal University, Beijing 100875, China  
<sup>b</sup> School of Environment, Tsinghua University, Beijing 100084, China  
<sup>c</sup> Department of Environmental and Resource Engineering, Technical University of Denmark, Kongens Lyngby 2800, Denmark

ARTICLE INFO

Keywords:
Sewage sludge  
Thermal technologies  
Life cycle assessment  
Uncertainty analysis  
Global sensitivity analysis

ABSTRACT

Thermal technologies have gained increasing attention in sludge management. This study applied life cycle assessment to assess the impacts to climate change of ten technological configurations (TCs) treating sludge with incineration, gasification, and pyrolysis. We used distributions of process parameters for quantifying the associated uncertainties and considered different energy exchanges. In a 55 %-fossil energy system, the TCs with various thermal processes showed impacts to climate change in a wide range of \(-2000\) to \(2000 \text{ kg CO}_2 \text{ eq/t total solid}\). A probabilistic comparison indicated that with a 10 %-fossil energy system, TCs with gasification and pyrolysis showed a \(> 95 \%\) probability of performing better than TCs with incineration. Energy consumption and dewatering parameters contributed significantly to the uncertainty due to their large variation and sensitivity. This study emphasized the potential of optimizing key parameters and provided evidence from a climate change perspective for better technological selection and development in sludge management.

1. Introduction

Municipal wastewater treatment generates large quantities of sewage sludge, a complex material requiring careful and sustainable handling. Across Europe, more than 20 different technologies have been identified to manage sewage sludge (Eurostat, 2024; Kelessidis and Stasinakis, 2012). The technological choice for sludge management is influenced by many factors including sludge composition (Gandhi et al., 2022), local population density (Thye et al., 2011), environmental impacts (Wen et al., 2019), and economic considerations (Wu et al., 2021). These factors vary considerably across countries and regions, making it challenging to identify a suitable universal approach for managing sewage sludge.

A recent evaluation of alternative sludge technologies by Chang et al. (2023a) highlighted the environmental performance of a technological configuration that combined dewatering, thermal drying, and incineration. The impact of climate change on the studied technological configurations ranged from \(-700\) to \(1500 \text{ kg CO}_2 \text{ eq/t total solid (TS)}\) of sludge, depending on the conditions and assumptions. Incineration is more favorable than other well-established technologies such as landfillting, anaerobic digestion, and composting (Chang et al., 2023a). However, Huang et al. (2022a) investigated the utilization of char and tar produced from pyrolysis and demonstrated their significant benefits in mitigating the impacts to climate change. Gievers et al. (2021) also indicated that the use of biochar in horticulture can provide savings of 78 % of \(\text{CO}_2 \text{ eq}\) compared to incineration of sewage sludge. Significant differences in parameters and performances were found in relevant studies on pyrolysis and gasification technologies especially for sludge treatment, but these technologies are feasible and have been validated at full scale with various waste types (Huang et al., 2022; Luo et al., 2021; Marazza et al., 2019).

For pyrolysis and gasification processes, a suitable modeling method accommodating the high variation of operating parameters is important. The variation of operating parameters is crucial because they can result in significantly different products and emissions (Xia et al., 2024). The energy consumption and recovery related to the pyrolysis and gasification processes also vary significantly and affect the impacts to climate change by indirect emissions and savings. Therefore, it is crucial to pay attention to the development of energy systems with which thermal technologies may interact (Hu et al., 2022; Mukherjee et al., 2020;

## Page 2

Rajaeifar et al., 2017; Shadbahr et al., 2022). The development of the energy system (coal power, natural gas power, wind power, hydro power and so on) over longer timescales can lead to variations of indirect carbon emissions of the waste system due to the energy interactions (Zhao et al., 2022).

Life Cycle Assessment (LCA) is a key method for evaluating the environmental impacts of a product or service and has been increasingly applied in sewage sludge management (Gourdet et al., 2017; Yoshida et al., 2014). The critical component of conducting an LCA of sludge technologies or management systems is establishing reliable inventory data. This highlights the importance of quantifying the mass exchanges between all involved processes, energy exchanges, and environmental emissions (Yoshida et al., 2014). Some recent reviews on the data related to sludge compositions and treatment technologies indicate large variations in inventory data on sludge treatment (Chang et al., 2023b, 2022a), particularly in data on emerging thermal technologies such as pyrolysis and gasification (Chang et al., 2022b). The high uncertainty in the data of compositional and technological parameters suggests that assessing thermal technologies for sludge treatment using single-value parameters would have considerable uncertainty in the results and conclusions. As the energy system simultaneously undergoes a transition from fossil fuels to clean energy sources (Hu et al., 2016; Niermann et al., 2019), the impacts to climate change of thermal sludge treatment will also change. This is because thermal technologies significantly interact with energy systems by consuming or recovering energy, resulting in various loads or savings in impacts to climate change (Chang et al., 2023a; Chiu and Lo, 2018).

Based on existing studies, pyrolysis, gasification, and non-fluidized bed incineration are classified as emerging thermal technologies with market potentials, while fluidized bed incineration of sewage sludge has been widely adopted. These technologies perform differently and show high variation in carbon footprints, probably due to different assumptions in the technological configuration as well as limited representativeness of data, which in many cases originate from pilot-scale. Various utilization strategies of energy and materials recovered from these technologies also cause variation in carbon footprints.

Therefore, this study offers a thorough and transparent evaluation of the implications of climate change associated with different thermal treatment technologies for municipal sewage sludge management using the LCA methodology. We compared ten thermal technological configurations (TCs) under the same modeling conditions and assumptions to maintain consistency in the assessment. Building on the prior literature on relevant processes including residual treatment and by-product utilization, we applied uncertainty analysis by using parameter distributions and probability comparisons to reveal the uncertainty related to climate change impacts that stem from variability in technological parameters and potential changes in the energy system, which the treatment technologies may exchange with. The results of this study will contribute to a more accurate quantification of the climate change impacts of different thermal technologies for sludge treatment in view of the changing energy system. The findings can be used to identify technological parameters for which accurate information is crucial in future studies. This could also be important for the optimization and further development of relevant technologies.

2. Materials and methods

The goal of this LCA study is to evaluate and compare the impacts to climate change of various thermal technologies for sewage sludge management, considering the uncertainties in technological parameters and the development of the energy system. Initially the description of functional unit (Section 2.1) and LCA modeling approach (Section 2.2) are described. The system boundary and technological configurations (Section 2.3) refer to the options of combining technologies for thermal sewage sludge management (Section 2.4). The robustness of the results was analyzed considering the uncertainty of the parameters used in the model and the exchanges with different energy systems (Section 2.5).

2.1. Functional unit

In this study, the functional unit is defined as "the treatment of thickened sewage sludge containing 1 tonne of dry solids". The starting point of all TCs is thickened municipal sewage sludge with an average composition derived from a review by Chang et al. (2022a), referring to 162 studies. The characteristics of the sludge are total solid (TS), 3.3 % of wet weight; volatile solid (VS), 68 % of TS; Ash, 32 % of TS; C, 53 % of VS (45 % biogenic C and 8 % fossil C); and lower heating value (LHV), 22 MJ/kg dry VS. The detailed composition is shown in Supporting Information Table S1.4.

2.2. LCA modeling

The LCA modeling and the quantification of impacts to climate change were performed with the waste-specific LCA model EASETECH V3.4.4 (Clavreul et al., 2014). The Ecoinvent database (substitution, consequential, long term, version 3.8) was used for the data of external processes, such as material and energy consumption and substitution. This study used the consequential LCA principle, and the specific datasets used are listed in the Supporting Information. The impact to climate change of each TC were quantified in terms of the global warming potential (GWP) over a 100-year time horizon, according to the sixth assessment report of the Intergovernmental Panel on Climate Change (IPCC, 2021). We considered the following characterization factors: emission of biogenic-\(CO_2\) was considered neutral with a factor of 0, biogenic carbon being stored (not released) was assigned a negative factor (-3.66 kg \(CO_2\)/kg bio-C stored), emission of fossil-\(CO_2\) was assigned a factor of 1, and stored fossil C was given a factor of 0 (Christensen et al., 2009).

2.3. System boundary and technological configurations (TC)

We considered ten different TCs (TCs 1 – 10) representing various thermal technological configurations. These technologies include dewatering, drying, fluidized bed incineration, fixed-bed incineration, gasification, and pyrolysis. Technological data are also provided for wastewater treatment after dewatering and drying, ash landfilling after incineration, and the use of pyrolysis gas, syngas, tar, and char. The TCs are shown in Fig. 1 and listed below, including the final outputs.

TC1 (INC-F): dewatering (+ wastewater treatment) + incineration (INC-F) + ash landfill (AL): electricity and heat
TC2 (TDR + INC-F): dewatering (+ wastewater treatment) + thermal drying (+ wastewater treatment) + incineration (INC-F) + AL: electricity and heat
TC3 (INC-NF): dewatering (+ wastewater treatment) + incineration (INC-NF) + AL: electricity and heat
TC4 (TDR + INC-NF): dewatering (+ wastewater treatment) + thermal drying (+ wastewater treatment) + incineration (INC-NF) + AL: electricity and heat
TC5 (TDR + Pyr below 600 °C + Char for AC): Dewatering (+ wastewater treatment) + Thermal drying (+ wastewater treatment) + Pyrolysis (Pyr): pyrolysis gas and tar for energy purposes, and char used as activated carbon (AC)
TC6 (TDR + Pyr above 600 °C + Char for AC): Dewatering (+ wastewater treatment) + Thermal drying (+ wastewater treatment) + Pyrolysis (Pyr): pyrolysis gas and tar for energy purposes, and char used as to AC
TC7 (TDR + Pyr below 600 °C + Char for Agri): Dewatering (+ wastewater treatment) + Thermal drying (+ wastewater treatment) + Pyrolysis (Pyr): pyrolysis gas and tar for energy purposes, and char used for agricultural land application
TC8 (TDR + Pyr above 600 °C + Char for Agri): Dewatering (+ wastewater treatment) + Thermal drying (+ wastewater treatment) +

## Page 3

Fig. 1. Diagram of the 10 thermal TCs for thermal treatment of sewage sludge. The orange lines refer to the technological flows with incineration. Green lines refer to those with pyrolysis, and purple lines refer to those with gasification. The boxes stand for treatment processes, and the diamonds stand for recovery and utilization of materials and energy.

Pyrolysis (Pyr): pyrolysis gas and tar for energy purposes, and char used for agricultural land application

TC9 (TDR + Gasi + Char for AC): dewatering (+ wastewater treatment) + thermal drying (+ wastewater treatment) + Gasification (GAS): syngas and tar for energy purposes and char used as AC

TC10 (TDR + Gasi + Char for Agri): dewatering (+ wastewater treatment) + thermal drying (+ wastewater treatment) + gasification (Gasi): syngas and tar for energy purposes, and char used for agricultural land applications

The TCs were established while the mass flows balanced the total mass, VS, Ash, C-biogenic, C-fossil, TS, and water content.

2.4. Technology and key parameters description

The individual thermal technologies used for the sludge treatment are described in the supporting information in terms of inventory data. Below are brief descriptions of the technologies and key data related to mass flows, and the inputs and outputs of materials and of energy. Data on transport, dewatering, thermal drying, and wastewater treatment were obtained from Chang et al. (2023a). A detailed description is provided in the supporting information.

2.4.1. Fluidized bed incineration (INC-F)

In INC-F, air and sewage sludge are injected at the bottom of the incinerator, and the sludge is suspended together with fluidizing materials in an upward-flowing air stream. A small portion of the ash may be retained in the fluidized bed materials. Meanwhile, most of it moves upward to the top of the reactor and is removed using a cyclone separator and a flue gas purification system. The residence time of solid substances is influenced by the airflow rate and equipment scale. The ambient air consumption for INC-F ranges from 4 to 25 m\(^3\)/kg TS, with an average of 15.5 ± 9 m\(^3\)/kg TS.

The electricity and heat consumptions for incinerating dewatered sludge are 0.42 ± 0.37 kWh/kg TS and 7.8 ± 5.8 MJ/kg TS, respectively. Those for dried sludge are 0.36 ± 0.37 kWh/kg TS and 0.9 ± 1.2 MJ/kg TS. The electricity recovery is 10.8 ± 4.5 % and the heat recovery is 49.8 ± 12.1 % in terms of the LHV of the sludge on a dry basis, as shown in Table S12.

2.4.2. Non-fluidized bed incineration (INC-NF)

INC-NF encompasses various processes, including multiple hearth incinerators (MHIs) and Stoker Grate Incinerators (SGIs). MHIs consist of a vertical cylindrical refractory brick shell with a central rotating shaft. Sewage sludge is introduced from the top and transported to the bottom driven by a rotating shaft, while ambient air is supplied from the bottom. SGIs use an inclined step-grate system that moves the sludge from the input side to the exit. Most non-combustibles are removed from the exit as bottom ash. Primary air is supplied beneath the grate. Meanwhile, secondary air is introduced above the furnace through nozzles to ensure complete combustion.

Air pollution control systems include cyclones, bag filters/electrostatic precipitators, wet/dry methods, and activated carbon adsorption. The materials consumed included NaOH, lime, AC, and potable water (Supporting Information). Key data are:

- The ambient air consumption for SGIs is in the range 6.5 to 7.5 m\(^3\)/kg TS, with an average of 7.1 ± 0.52 m\(^3\)/kg TS. Owing to the scarcity of peer-reviewed studies in the literature, there is relatively little information on the air consumption of MHIs. Therefore, we assume that the air consumption for MHIs is the same as that for SGIs.
- Electricity and heat consumptions are 0.26 ± 0.18 kWh/kg TS and 1.4 ± 0.56 MJ/kg TS for dewatered sludge and 0.05 ± 0.03 kWh/kg TS and 1.75 ± 0.7 MJ/kg TS for dried sludge, respectively. Because only one data source was reported for the INC-NF of the dried sludge, we assumed that it had the same level of variability as the INC-NF of the dewatered sludge.
- Electricity recovery is 10.2 ± 2.1 % and heat recovery 51.0 ± 3.8 % in terms of the LHV of sludge.
- The ash is landfilled after stabilization with a chelating agent. The specific landfilling process and material consumption are detailed in the Supporting Information.

2.4.3. Pyrolysis

Pyrolysis is a thermochemical process that occurs in the absence of oxygen, typically within a temperature range of 400 to 900 °C. During pyrolysis, the organic matter in sludge undergoes a series of chemical transformations, resulting in the production of pyrolysis gas, tar, and char. The proportions of these products in terms of VS conversion can be effectively changed by adjusting the heating rate, residence time, and final temperature of the pyrolysis. Pyrolysis at slow heating rates and long residence times predominantly produced char. When pyrolysis conducted at temperatures between 400 and 550 °C with rapid heating rates at >60 °C/min as noted by Haghighat et al. (2020), primarily produces tar. In contrast, the pyrolysis performed at temperatures above 600 °C with rapid heating rates primarily generates pyrolysis gas. External heat or fuel is required to maintain the desired temperature in the pyrolysis reactor.

As temperature is the key determining factor for the products and their yields during sludge pyrolysis, we used two categories in this study, that is, pyrolysis operated at temperatures below 600 °C and pyrolysis

## Page 4

operated at temperatures above 600 °C. These technologies are specified as follows.

- **Mass flow:** According to the data extracted from Chang et al. (2022b), at low temperatures below 600 °C, 32 ± 17 % of the VS and 99 ± 8 % of the ash in the sludge end up as char, 35 ± 17 % of the VS and 1 ± 3 % of the ash enters the tar, and 33 ± 17 % of the VS is converted to pyrolysis gas. This yields 0.5 ± 0.1 kg char/kg TS, 0.3 ± 0.1 kg tar/kg TS, and 0.2 ± 0.1 kg pyrolysis gas/kg TS from the sludge. At high temperatures above 600 °C, 12 ± 11 % of the VS and 99 ± 7 % of ash end up as char, 37 ± 14 % of VS and 1 ± 3 % of ash transfer into the tar, while more VS (51 ± 16 %) forms pyrolysis gas. This yields per kg TS of sludge 0.4 ± 0.03 kg char, 0.2 ± 0.02 kg tar, and 0.3 ± 0.03 kg pyrolysis gas. Owing to the inherent uncertainty, these flows may not correspond exactly to 100 % of the mass.

- **Energy flow:** According to Chang et al. (2022b), the transfer of energy to the outputs is calculated according to the heating value of the sludge and products for the technologies in both temperature ranges. At low temperatures below 600 °C, 42 ± 13 % of the energy remains in char, 42 ± 14 % is transferred into tar and 10 ± 6.5 % into pyrolysis gas. At high temperatures above 600 °C, 25 ± 13 % of the energy remains in char, 42 ± 29 % is transferred into tar and 29 ± 17 % into pyrolysis gas. Approximately 4–6 % of the energy is lost in water.

- **Energy consumption:** According to ten experimental-scale studies (detailed in the Supporting Information) that reported the energy consumption in sludge pyrolysis, the energy consumption is 0.8 ± 1.5 kWh/kg TS at low temperatures below 600 °C and 2.9 ± 3.1 kWh/kg TS at high temperatures above 600 °C. Given that only a few studies have reported heat consumption, we standardized all the energy inputs into electricity equivalents for comparison.

2.4.4. Gasification

Gasification of sewage sludge is a process conducted under oxygen-limited conditions at temperatures ranging from 650 to 950 °C, converting VS into syngas, tar, and char. Two gasification technologies were considered as described below.

Fluidized Bed Gasification (FBG): Upon partial combustion, gas passes through a condenser system to remove impurities and condense long-chain hydrocarbons. Subsequently, the gas is purified to form syngas, which can be combusted or substituted with traditional fuels. FBG uses a low flow rate of carrier gas (0.7 to 3 Nm³/kg TS) with varying content of oxygen. In some laboratory-scale studies (detailed in the Supporting Information), steam was used instead of air as the carrier gas. The air equivalence ratio for all studies was below 0.5, to maintain anaerobic conditions. The char was then removed from the bottom of the reactor.

Non-Fluidized Bed Gasification (NFBG): NFBG encompasses various processes, including, but not limited to, fixed-bed and stoker-rate gasification reactors. Fixed-bed reactors are normally operated in a batch mode using steam or air mixed with steam at a rate of 1.2–3.3 Nm³/kg TS. The design of the stoker grate gasifier is similar to that of an incinerator, but the oxygen content in the carrier gas is reduced.

Key data extracted from Chang et al. (2022b) are:

- **Mass flow:** Studies indicate that the gasification efficiency is not significantly correlated with the reaction temperature. Therefore, we applied the same mass flow to both gasification technologies: 6 ± 5 % of the VS and 82 ± 6 % of the ash in the sludge remained in the char, 4 ± 3 % of the VS entered into the tar, 90 ± 6 % of the VS was converted to syngas, and 18 ± 6 % of the ash was transferred to fly ash for landfill disposal. This yields per kg TS of sludge 0.3 ± 0.04 kg char, 0.02 ± 0.02 kg tar, and 0.6 ± 0.07 kg syngas.

- **Energy flow:** Most relevant studies (de Andrés et al., 2011; Roche et al., 2014; Zhu et al., 2015) focused only on the heating value of syngas but overlooked the heating values of char and tar. To address this gap, we quantified the energy flow into syngas by modeling the transfer coefficients: 54 ± 21 % of the energy was transferred into syngas according to 11 observations (Chang et al., 2022b). In addition, 4–3 % of the energy was transferred into tar and 6–5 % into char. We assumed that the energy transfer was related to the VS transfer. In this instance, approximately 36 % of the energy was lost during the gasification process.

- **Energy consumption:** Only one dataset originating from a laboratory-scale FBG (Gil-Lalaguna et al., 2014) was found reporting an energy consumption of 0.178 kWh/kg TS input for sludge gasification without heat consumption.

2.4.5. Use of char, tar, syngas and pyrolysis gas

Char: Two alternatives for char use were considered. One is the substitution of commercial AC. The substitution rate (as a weighting factor for crediting avoided emissions by accounting for the quality differences between recycled and virgin materials) was 10.7 %, corresponding to a lognormal distribution with parameters \(\mu = 2.2\) and \(\sigma = 0.64\). This was calculated according to the Brunauer–Emmett–Teller (BET) surface area ratio of the char in comparison to the commercial AC (Smith et al., 2009). Another alternative to char use is land application. The persistence of carbon in the char is a major factor influencing carbon emissions. According to Lehmann et al. (2021), 95 % of the tested chars with \(H/C_{org} < 0.5\) showed a carbon persistence of over 50 % after 100 years, with an average of 82 %. Therefore, in this study, 82 % of the carbon in char from sludge pyrolysis was assumed to be sequestrated in soil and 18 % released into air as biogenic CO₂.

Tar: Given its heating value, tar is assumed to be a substitute for fuel oil from an energy perspective. 1 MJ of energy from tar was assumed to substitute 1 MJ of energy from light oil. The details are available in the Supporting Information.

Syngas/pyrolysis gas: Syngas/pyrolysis gas is combusted within the facility or through an external process to generate heat. The heat produced was assumed to be equivalent to the LHV of the syngas/pyrolysis gas.

2.5. Uncertainty and scenario analysis

2.5.1. Uncertainty analysis and parameter sensitivity analysis

The uncertainty of the LCA results due to the uncertainty associated with the input parameters in the model was obtained using a Monte Carlo simulation in EASETECH. A total of 104 model parameters representing the technologies are involved with variations based on datasets from the literatures to present their uncertainties, as summarized in table S3 in Supporting Information. Parameter uncertainty originates from the scales, maturities, operations, and other factors within and among the technologies (see Table S3 in the Supporting Information for details). The Monte Carlo simulation randomly sampled a value from each parameter distribution for 10,000 iterations and calculated 10,000 different LCA results. The sampled values from technological parameters shared among the TCs were the same for each Monte Carlo iteration. The distributions of the LCA results obtained from the Monte Carlo simulation were further analyzed for expected values and interquartile ranges to reflect the uncertainty of the results.

Additionally, we conducted pairwise comparisons of the assessed TCs using discernibility analysis, comparing Monte Carlo simulation results across simulations and calculating the proportion of times each TC is better than the others (Heijungs and Kleijn, 2001). These comparisons can be summarized to determine the statistical significance of differences between TC alternatives.

A global sensitivity analysis was implemented to analyze the fundamental connections between the uncertainty of individual parameters and the result sensitivity. This provides the contribution of each parameter to the uncertainty of the LCA results (Bisnella et al., 2016).

## Page 5

2.5.2. Scenario sensitivity analysis

Scenario variation describes how the results of a scenario vary depending on changes in the boundary conditions or imports/exports over the boundary. We considered different energy exchanges, and changes in the TS and VS contents of the sludge.

Energy exchange scenarios: All the TCs use energy and some also recover it. We accounted for the use and recovery of energy separately, although some plants may use the energy produced internally. As we assigned the same GWP to the use and recovery of energy, the net results were not affected.

We considered four different electricity (kWh) and heat (MJ) exchanges over the system boundaries, ranging from 100%–fossil energy system (0.984 kg CO₂ eq/kWh electricity and 0.111 kg CO₂ eq/MJ heat) over two intermediate exchanges of 55%–fossil energy system (0.56 kg CO₂ eq/kWh electricity and 0.111 kg CO₂ eq/MJ heat) and 10%–fossil energy system (0.13 CO₂ eq/kWh electricity and 0.042 kg CO₂ eq/MJ heat) to fully renewable energy system (0.06 kg CO₂ eq/kWh electricity and 0.042 kg CO₂ eq/MJ heat). The details are provided in Table S1 of the Supporting Information.

TS and VS changing scenarios: Sludge composition is subject to significant variations owing to differences in wastewater properties and treatment processes. The water content of sludge affects its volume and combustibility, whereas the VS content determines the heating value of the sludge. The effects of changes in sludge composition on climate change were studied by altering the water (TS and water) and organic matter (VS and ash) contents of the sludge.

To reflect the variations in TS and VS, the 5th and 95th percentiles were selected based on their distributions identified by Chang et al. (2022b), encompassing over 90% of the variation in sludge composition. The TS values at these percentiles were 1.6% wet basis and 5.0% wet basis, respectively. Meanwhile, VS contents at these percentiles were 84% TS and 42% TS, respectively. Changes in composition parameters were considered independently, with all the other technological parameters remaining constant.

3. Results and discussion

TC modeling is based on consistent mass balances for total mass (wet weight), VS, ash, C-biogenic, C-fossil, N, P, and K. Material and element flows track the TS, water, and carbon in the sludge. Section 3.1 shows the GWP results of each TCs with 55% and 10% fossil energy system exchanges. Section 3.2 shows the distribution and uncertainty of the impact to climate change with 55% and 10% fossil energy system exchanges. Section 3.3 shows the unit process contribution with 55% and 10% fossil energy system exchanges. Section 3.4 shows the global sensitivity of the key parameters for potential optimizations. Section 3.5 shows the effects of variations in TS and VS contents on impact to climate change.

3.1. Distribution and uncertainty of the impacts to climate change

Fig. 2 shows the net GWP results of the 10 TCs with consistent TS and VS contents (TS: 3.3% of wet weight and VS: 68% of TS). This takes into account two energy system exchange scenarios, that is, one with 55

## Page 6

%-fossil energy system and the other with 10 %-fossil energy system. The results of scenarios with other energy exchanges are presented in Figure S1 in the Supporting Information.

Fig. 2 shows that incineration technologies, including INC-F and INC-NF, consistently result in loads on impact to climate change with both the 55 % and 10 % fossil energy system exchanges. In contrast, the impact to climate change of pyrolysis technologies shift from loads to saving as the fossil-based energy proportion decreases in the energy system.

With the 55 %-fossil energy system exchange, two TCs showed negative values in GWP. TC5, that is, pyrolysis at temperatures below 600 °C with the char substituting AC, and TC9, namely, gasification with the char substituting AC show savings of -96 kg CO₂ eq/t TS and -225 kg CO₂ eq/t TS on average, respectively. In terms of average impacts to climate change, these were followed by TC10, that is, gasification with land application of char, and TC2, namely, thermal drying followed by INC-F. Among all the evaluated TCs, TC9 with thermal drying and gasification technologies was the most favorable alternative from the perspective of impacts to climate change. Meanwhile, TC2 with thermal drying and INC-F resulted in the lowest loads among the scenarios with incineration technologies.

When the energy exchange shifts to 10 %-fossil energy system, all the TCs with pyrolysis technology result in savings in the GWP on average. TC6 shows the highest saving of -761 kg CO₂ eq/t TS, followed by TC5 (-681 kg CO₂ eq/t TS) and TC8 (-336 kg CO₂ eq/t TS). This highlights the benefits of pyrolysis technologies for sludge treatment when consumed energy becomes greener. In contrast, the impacts to climate change of the TCs with incineration technologies and 10 %-fossil energy system are higher than those with 55 %-fossil energy system. The average load on the impacts to climate change of TC2 increases from 161 CO₂ eq/t TS to 242 kg CO₂ eq/t TS when the energy exchange becomes greener. These observations are attributed to the fact that pyrolysis technologies generally consume energy and recover materials, leading to reduced impacts to climate change with cleaner energy system exchange. Meanwhile, incineration technologies primarily recover energy, and their benefits in reducing impacts to climate change diminish when exchanging with a cleaner energy system.

The results also showed significant variability in the impacts to climate change of different TCs, indicating uncertainties caused by variations in the parameters. However, these uncertainties are highly dependent on the energy systems in which the technologies operate. With less fossil fuel energy exchange, the parameters related to energy consumption or recovery become less important, resulting in an overall smaller variability in the impacts to climate change. However, the energy system exchanges possess uncertainty themselves in the shares of coal power, natural gas power, wind power, hydro power and so on. This can introduce system-level uncertainty and is not considered in this study allowing us to focus on the uncertainties associated with the

Table 1

The probability of the TCs in rows achieving lower impacts to climate change compared to the TCs in columns. The probability ranges in terms of obtaining lower impacts to climate change indicated by color gradients: Dark green: 100–90 %, Middle green: 89–70 %, Light green: 69–55 %. No color: < 55 %.

| Energy exchange | TC1 (INC-F) | TC2 | TC3 | TC4 | TC5 | TC6 | TC7 | TC8 | TC9 | TC10 |
|----------------|------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|                | TC2 (TDR+INC-F) | 64% | 61% | 54% | 39% | 55% | 54% | 68% | 37% | 45% |
|                | TC3 (INC-NF) | 58% | 39% | 44% | 27% | 45% | 46% | 60% | 30% | 38% |
|                | TC4 (TDR+INC-NF) | 62% | 46% | 56% | 34% | 52% | 50% | 65% | 34% | 42% |
| 55% fossil-based | TC5 (TDR+Pyr below 600+Char for AC) | 76% | 61% | 73% | 66% | 68% | 64% | 79% | 45% | 53% |
|                | TC6 (TDR+ Pyr above 600+Char for AC) | 61% | 45% | 55% | 48% | 32% | 50% | 64% | 33% | 41% |
|                | TC7 (TDR+ Pyr below 600+Char for Agri) | 59% | 46% | 54% | 50% | 36% | 50% | 62% | 35% | 42% |
|                | TC8 (TDR+ Pyr above 600+Char for Agri) | 47% | 32% | 40% | 35% | 21% | 36% | 38% | 25% | 31% |
|                | TC9 (TDR+Gasi+Char for AC) | 73% | 63% | 70% | 66% | 55% | 67% | 65% | 75% | 57% |
|                | TC10 (TDR+Gasi+Char for Agri) | 66% | 55% | 62% | 58% | 47% | 59% | 58% | 69% | 43% |
| 10% fossil-based | TC1 (INC-F) | 30% | 42% | 37% | 1% | 1% | 4% | 2% | 7% | 15% |
|                | TC2 (TDR+INC-F) | 70% | 66% | 59% | 1% | 1% | 8% | 3% | 14% | 28% |
|                | TC3 (INC-NF) | 58% | 34% | 42% | 1% | 1% | 4% | 2% | 8% | 17% |
|                | TC4 (TDR+INC-NF) | 63% | 41% | 58% | 1% | 1% | 6% | 3% | 10% | 22% |
|                | TC5 (TDR+Pyr below 600+Char for AC) | 99% | 99% | 99% | 99% | 39% | 82% | 75% | 88% | 97% |
|                | TC6 (TDR+Pyr above 600+Char for AC) | 99% | 99% | 99% | 99% | 61% | 87% | 82% | 91% | 98% |
|                | TC7 (TDR+Pyr below 600+Char for Agri) | 96% | 92% | 96% | 94% | 18% | 13% | 35% | 61% | 81% |
|                | TC8 (TDR+Pyr above 600+Char for Agri) | 98% | 97% | 98% | 97% | 25% | 18% | 65% | 75% | 91% |
|                | TC9 (TDR+Gasi+Char for AC) | 93% | 86% | 92% | 90% | 12% | 9% | 39% | 25% | 71% |
|                | TC10 (TDR+Gasi+Char for Agri) | 85% | 72% | 83% | 78% | 3% | 2% | 19% | 9% | 29% |

## Page 7

technologies.

Although it is possible to compare the impacts to climate change of TCs using average values, such comparisons are limited by the considerable uncertainties associated with the technologies. TC9 with the lowest average value of impacts to climate change has a substantial variance in the input parameters and also in the output results, with a standard deviation of \(\pm 1171 \text{ kg CO}_2 \text{ eq/t TS}\). Such high levels of uncertainty in impacts to climate change highlight the need for a probabilistic approach to technological comparison and selection. This suggests that using single values may lead to an oversimplification of technology performance.

3.2. Comparison of the 10 TCs based on discernibility analysis

Table 1 presents a comparative analysis of the impacts to climate change of all the TCs under different energy exchanges. The table shows the probability that a given TC in a row will achieve lower impacts to climate change than TCs in the columns. A higher probability value indicates a more favorable pairwise performance of the TC in the row over the TC in the column in terms of climate change impact. Green is used to identify cells with the highest probabilities, with dark green being the best. Cells with a probability of 55% or less are colorless because it cannot be stated that the TC in the row is better than the TC in the column.

With a 55% -fossil energy system exchange, the color pattern was weak because the data in many cases showed small differences between the TCs. No probability exceeded 80%, and most of the values are below 65%. A value of 65% indicates that the TC in the row has a probability of 65% to perform more effectively in terms of climate change impact than the TC in the column. However, this also means that there is a probability of 35% of performing worse. It could also be interpreted as there is a large interval where the two alternative TCs are not very different. The results in Table 1 accommodate all the statistical uncertainties of all the parameter values found in the literature. Therefore, they are suitable for comparison of different TC values for sewage sludge. A specific case with specific data for certain parameters, such as sludge characteristics, is likely to show more distinct differences between relevant technologies. Table 1 shows, when the exchange is with a 55% -fossil energy system, that the emerging technologies can compete with the well-established technology of sewage sludge incineration. The best TC for climate change impact was TC9 with gasification and production of AC, which was followed closely by TC5 with pyrolysis at low temperatures and production of AC. Within the three types of technologies, namely, incineration, pyrolysis, and gasification, the differences between the TCs were relatively small. However, for pyrolysis and gasification, it is important that the char is used as AC, but this technology is kind of uncertain since it is still at an early stage. TC1 (incineration) and TC8, that is, gasification with char used on land, appeared to be worse than the alternatives in all cases (rows are colorless).

With a 10% -fossil energy system exchange, the pyrolysis technologies outcompete the other technologies with respect to impacts to climate change. In the greener energy system, pyrolysis at higher temperatures is more attractive than low-temperature pyrolysis. This is because using electricity for external heating of the reactor now is less costly in terms of impacts to climate change. The benefit of pyrolysis over gasification in the green energy system is that more storable energy is obtained by pyrolysis. A large fraction of C becoming syngas in the gasification is converted to electricity and heat. In the green energy system, this provides little climate change credit. Meanwhile, the large tar fraction obtained in pyrolysis is converted to a fuel product substituting for fossil fuels.

The considerable benefits of pyrolysis in terms of impacts to climate change, as seen in TC5 and TC6, are related to the assumption that tar becomes a fuel substituting fossil fuels and char becomes AC substituting fossil-based traditional AC. This assumption may be reasonable in the case where the TCs exchange with an energy system with a large component of fossil energy as in the case of 55% -fossil energy system exchange (Table 1). This is because the transition away from fossil fuels for heavy transport units and from using fossil carbon in materials is likely a difficult part of the transition to a fossil-free society. However, this assumption is less valid in a less fossil-based energy system, as exemplified by a 10% -fossil energy system exchange. However, it is currently not feasible to estimate which products will substitute in a green energy system whenever this may appear. Thus far, we have no justified alternatives to the assumptions we have made about substitution. Regarding the technical assumptions, the substitution ratio calculated for the sewage-sludge-based AC should be mentioned as a potentially critical parameter. This is because large-scale experience in producing quality AC from sewage sludge is limited. This finding requires further consideration in future studies.

3.3. Process contribution to the impacts to climate change in each TC

Fig. 3 shows the process contribution to the impacts to climate change for each TC. The recovery of heat and electricity is a crucial process in TCs involving incineration for providing savings to reduce impacts to climate change. As energy exchange becomes less fossil-based, the marginal benefits of substituting energy decrease in terms of impacts to climate change. However, the concurrent reduction in the impacts to climate change of on energy consumption offsets this effect,

## Page 8

thereby keeping the net impact of climate change relatively stable. For TC1 (INC-F) and TC3 (INC-NF), the primary differentiating factor was the energy consumption during incineration. Incorporating a thermal drying process before incineration can significantly reduce the energy consumption during the incineration phase (TC2, TDR + INC-F), given that its operational efficiency largely relies on the water content of the sludge. However, for TC3 and TC4 with INC-NF, such as rotary kilns and multiple-hearth furnaces, the reduction in energy consumption is relatively minor because of their different combustion dynamics and heat-transfer mechanisms (Li et al., 2014; Peltola et al., 2023; Rubli et al., 2000; Syed-Hassan et al., 2017). Therefore, in the scenarios without thermal drying (TC1 and TC3), TC3 with INC-NF had a lower net impact on climate change. In contrast, with the addition of thermal drying, TC2 with INC-F exhibited a lower net impact than TC4 with INC-NF.

For the TCs with pyrolysis and gasification, the impacts to climate change decrease and achieve net savings along with the energy exchange transitioning to 10% fossil, as discussed in Section 3.1. According to the process contribution, the impacts to climate change of energy consumption during pyrolysis and gasification decrease owing to less fossil-based energy exchanges. Meanwhile, the benefits of syngas and pyrolysis gas used for heat recovery and the substitution of light oil with tar remain consistent. Using char as an alternative to AC made from hard coal can offer additional savings in terms of climate change.

For char use, climate change savings from replacing coal-based AC were higher than those from using char on land. This is because of the substantial impacts to climate change associated with the production of coal-based AC. Bio-based AC from sludge can avoid these impacts. However, the substitution also relies on the quality of the char produced from sludge. In addition, using the char on land also provides additional environmental benefits, such as enhancing the water retention capacity of soil (Cen et al., 2021) and increasing the uptake of CH4 by plants (Kurniawan et al., 2023). These long-term benefits should also be considered, but quantifying their specific impacts to climate change and other categories is still challenging.

3.4. Global sensitivity analysis

Fig. 4 illustrates the uncertainty contributions of various parameters for each TC. The analysis showed that a limited number of parameters, typically three or four, could account for almost all the uncertainty within each TC. The parameters associated with energy consumption and water transfer coefficients were the main contributors to uncertainty across all TCs.

The transfer coefficient of water during dewatering (W_S_DW, from thickened sludge to dewatered sludge) dominated the uncertainty, contributing up to 68% and 93% in TC1 and TC3 with the incineration of dewatered sludge, respectively, and 3-8% in the other TCs. The prominence of the water transfer coefficient is mainly due to its sensitivity. This is derived from the substantial amount of energy required to evaporate excess water during thermal processes. This is a critical factor determining the overall impacts to climate change of TCs, particularly those without prior drying.

Conversely, in the TCs that incorporated thermal drying, the energy consumption during the thermal drying (Ene_Con_TDR) became the most significant contributor to the uncertainty of net impacts to climate change from 29% in TC9 to 71% in TC5. The water transfer coefficient during thermal drying (W_S_TDR) also has substantial effects on the net impacts to climate change, together with energy consumption. This is because of their high sensitivities (details available in the Supporting Information) and variations. This highlights the importance of optimizing the thermal drying processes to reduce the uncertainty and impacts of climate change.

In the TCs with gasification, the uncertainty is largely attributed to the energy consumption during gasification (Ele_Con_Gasi). The transfer coefficient of energy into syngas (Eny_Syn_Gasi) also plays a role in the energy consumption and efficiency of the thermal drying process. This reflects the sensitivity and variation of the gasification process in terms of energy conversion, especially under a wide range of reaction conditions. The results also suggest that the optimization of these parameters can substantially reduce the uncertainty of the net impacts to climate change and contribute to a more stable process and a more certain evaluation.

Fig. 4 underscores the critical need to improve the precision of key parameters within each TC and accumulate more information on emerging technologies to reduce uncertainty and enhance the predictability of their impacts to climate change. This implies that optimizing the processes in terms of high and stable efficiencies, mainly for energy consumption and water separation, can help distinguish their performance in terms of impacts to climate change. Therefore, better decisions can be made in technology selection.

3.5. Impacts to climate change of the 10 TCs for different TS and VS contents

Fig. 5 presents the impacts to climate change and associated uncertainties of the ten TCs with different TS and VS contents. Detailed results on the uncertainty contributions of the individual parameters for

## Page 9

different TS and VS contents are provided in the Supporting Information.

Along with the increase in TS content in sewage sludge from 1.6% to 5.0%, both the net impacts to climate change and the associated uncertainty decreased for all the TCs. This was attributed to the lower energy demand for processing sludge with a higher TS content. This is most prominent in the results with 55%-fossil energy system exchange. With a greener energy exchange, energy consumption has less impacts on climate change. Increasing the initial TS content through gravity thickening, resulting in less energy consumption, is an effective pretreatment approach for reducing the impacts to climate change of sludge treatment. Sensitivity analysis corroborated this finding with the fact that the uncertainty contribution of the transfer coefficient of water during dewatering (W_S_DW) decreased from 94% in the scenario with a TS content of 1.6% to only 43% in the scenario with a TS content of 5.0%.

The results also show that an increase in VS content generally decreases the net impacts to climate change of all TCs. This is owing to the higher energy content from a higher proportion of organic matter in the sewage sludge. The differences in the same TCs for different VS contents were less significant with 10%-fossil energy system exchange because of the lower importance of energy recovery, particularly for TCS and TC6. The variations in the results at different VS contents remained unchanged, as shown by the interquartile ranges and 5–95% percentiles. Though the changes in VS content do change the energy content of sludge, and consequently change the impacts to climate change, they do not cause significant increase or decrease of the deviations which present the uncertainty of the results. This is because the changes in VS content lead to proportional changes in the impacts to climate change via energy conversion and recovery during thermal treatment. In contrast, the changes in TS content affect the deviations and uncertainties of the results by affecting the technological parameters such as energy consumption during dewatering and drying processes. This is further supported by the global sensitivity analysis showing that a change in VS content does not result in changes in the uncertainty contributions of the parameters. These results have verified the robustness of the assessment of TCs for managing sewage sludge of various compositions.

4. Conclusions

This research has addressed the impacts to climate change of ten TCs with thermal treatment of sewage sludge, evaluating their performance under various scenarios of TS and VS content, and under exchanges with different energy systems. Using the distributed parameters for all the included technologies, the distribution of the results for impacts to climate change was obtained for all TCs. The results showed large variation, particularly when exchanging with an energy system with a high proportion of fossil-based energy sources. TCs with incineration technologies resulted in loads to impacts to climate change. Meanwhile, TCs with pyrolysis and gasification exhibited a potential shift from loads to savings when the energy exchange became less fossil-based. Pyrolysis technologies, especially when the char is used for producing activated carbon, are promising alternatives for reducing the impacts to climate change of treating sewage sludge. Discernibility analysis further measured the pairwise likelihood of one TC performing better than any other. The high variance in the results associated with the TCs underscores the need for a probabilistic comparison of such technologies. The uncertainties in the impacts to climate change of TCs were further influenced by the TS and VS contents of the sewage sludge.

The global sensitivity analysis identified energy consumption and water transfer coefficients as the main contributors to the uncertainties in the impacts to climate change of TCs. This has highlighted the potential of optimizing these parameters and the need to improve the process and data quality to reduce uncertainties. This study has demonstrated a substantial reduction in both net impacts to climate change and associated uncertainties with an increase in the initial TS content of sewage sludge. This finding has emphasized the effectiveness of pretreatment processes such as gravity thickening in removing water from sludge and reducing the impacts to climate change of subsequent processes. The knowledge obtained in this study can be applied to technological selection, optimization, and development, thus contributing significantly to the global endeavor to reduce impacts to climate change through sustainable sludge management.

This study only focused on the carbon footprints of thermal technologies for sludge treatment and described the uncertainties related to their impacts to climate change. Other environmental impact categories such as particle emissions and toxicities were not covered but can be addressed in future research. Fixed values for the energy systems were used in the energy scenarios, and the uncertainties within the various energy systems were not quantified to focus on the technological variability. In addition, some alternative subprocesses like phosphorus recovery from ash utilization and nutrient recovery from wastewater were

## Page 10

not involved given the technological focuses, and the activation of char was not considered either. These processes may affect the carbon footprint results via consumption and recovery of materials and energy. These aspects require further studies in the future to provide a more comprehensive understanding of the environmental impacts of sludge management technologies.  

sub_title[[62, 159, 333, 172]]
## CRediT authorship contribution statement  

text[[60, 186, 483, 265]]
Huimin Chang: Writing – original draft, Investigation, Data curation. Jiayi Yuan: Visualization, Validation. Yan Zhao: Supervision, Funding acquisition, Conceptualization. Valentina Bisinella: Writing – review & editing, Methodology. Anders Damgaard: Software, Methodology. Thomas H. Christensen: Writing – review & editing, Supervision, Conceptualization.  

sub_title[[62, 281, 277, 293]]
## Declaration of competing interest  

text[[60, 307, 483, 346]]
The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.  

sub_title[[60, 360, 168, 372]]
## Data availability  

text[[80, 385, 315, 397]]
Data will be made available on request.  

sub_title[[60, 425, 179, 438]]
## Acknowledgments  

text[[60, 451, 483, 517]]
This work was supported by the National Natural Science Foundation of China (No. 42277368), the Shuumu Tsinghua Scholar Program (No. 2023SM020), the Nationally Funded Postdoctoral Researcher Program, China (No. GZC20231263), the TianGong Initiative, and the Danish water sector development and demonstration program (VUDP, 1.2020).  

sub_title[[60, 531, 222, 544]]
## Supplementary materials  

text[[60, 558, 483, 583]]
Supplementary material associated with this article can be found, in the online version, at doi:10.1016/j.resconrec.2024.107939.  

sub_title[[60, 598, 131, 609]]
## References  

text[[58, 622, 483, 931]]
Cen, R., Feng, W., Yang, F., Wu, W., Liao, H., Qu, Z., 2021. Effect mechanism of biochar application on soil structure and organic matter in semi-arid areas. J. Environ. Manage. 286, 112198. https://doi.org/10.1016/j.jenvman.2021.112198. Chang, H., Zhao, Y., Bisinella, V., Damgaard, A., Christensen, T.H., 2023a. Climate change impacts of conventional sewage sludge treatment and disposal. Water Res. 240, 120109. https://doi.org/10.1016/j.watres.2023.120109. Chang, H., Zhao, Y., Xu, A., Damgaard, A., Christensen, T.H., 2023b. Mini-review of inventory data for the dewatering and drying of sewage sludge. Waste Manag. Res. https://doi.org/10.1177/0734242x221139170, 0734242x221139170. Chang, H., Zhao, Y., Xu, A., Damgaard, A., Christensen, T.H., 2022a. Mini-review of sewage sludge parameters related to system modelling. Waste Manag. Res. https://doi.org/10.1177/0734242x221139171, 0734242x2211391. Chang, H., Zhao, Y., Zhao, S., Damgaard, A., Christensen, T.H., 2022b. Review of inventory data for the thermal treatment of sewage sludge. Waste Manage. 146, 106-118. https://doi.org/10.1016/j.wasman.2022.05.002. Chiu, S.L.H., Lo, I.M.C., 2018. Identifying key process parameters for uncertainty propagation in environmental life cycle assessment for sewage sludge and food waste treatment. J. Clean. Prod. 174, 966-976. https://doi.org/10.1016/j.jclepro.2017.10.164. Christensen, T.H., Gentil, E., Boldrin, A., Larsen, A.W., Weidema, B.P., Hauschild, M., 2009. C balance, carbon dioxide emissions and global warming potentials in LCA- modelling of waste management systems. Waste Manag. Res. 27, 707-715. https://doi.org/10.1177/0734242x08096304. Clavreul, J., Baumeister, H., Christensen, T.H., Damgaard, A., 2014. An environmental assessment system for environmental technologies. Environ. Modell. Softw. 60, 18-30. https://doi.org/10.1016/j.envsoft.2014.06.007. de Andrés, J.M., Narros, A., Rodríguez, M.E., 2011. Behaviour of dolomite, olivine and alumina as primary catalysts in air- steam gasification of sewage sludge. Fuel 90, 521-527. https://doi.org/10.1016/j.fuel.2010.09.043. Eurostat, 2024. Sewage sludge production and disposal. https://doi.org/10.2908/ENV.WW.SPD.  

text[[512, 70, 936, 911]]
Gandhi, T.P., Sampath, P.V., Maliyekkal, S.M., 2022. A critical review of uranium contamination in groundwater: treatment and sludge disposal. Sci. Total Environ. 825, 153947. https://doi.org/10.1016/j.scitotenv.2022.153947. Gievers, F., Loewen, A., Nelles, M., 2021. Life cycle assessment of sewage sludge pyrolysis: environmental impacts of biochar as carbon sequestrator and nutrient recycler. Detritus 94. https://doi.org/10.31025/2611-4135/2021.15111. Gil- Lalaguna, N., Sánchez, J.L., Murillo, M.B., Atienza- Martínez, M., Gea, G., 2014. Energetic assessment of air- steam gasification of sewage sludge and of the integration of sewage sludge pyrolysis and air- steam gasification of char. Energy 76, 652-662. https://doi.org/10.1016/j.energy.2014.08.061. Gourdet, C., Girault, R., Berthault, S., Richard, M., Tosoni, J., Pradel, M., 2017. In quest of environmental hotspots of sewage sludge treatment combining anaerobic digestion and mechanical dewatering: a life cycle assessment approach. J. Clean. Prod. 143, 1123-1136. https://doi.org/10.1016/j.jclepro.2016.12.007. Haghighat, M., Majidian, N., Hallajisani, A., samipourgiri, M., 2020. Production of bio- oil from sewage sludge: a review on the thermal and catalytic conversion by pyrolysis. Sustain. Energy Technol. Assess. 42, 100870. https://doi.org/10.1016/j.seta.2020.100870. Hu, M., Hu, H., Ye, Z., Tan, S., Yin, K., Chen, Z., Guo, D., Rong, H., Wang, J., Pan, Z., Hu, Z.- T., 2022. A review on turning sewage sludge to value- added energy and materials via thermochemical conversion towards carbon neutrality. J. Clean. Prod. 379, 134657. https://doi.org/10.1016/j.jclepro.2022.134657. Hu, W.- C., Lin, J.- C., Fan, C.- T., Lien, C.- A., Chung, S.- M., 2016. A booming green business for Taiwan's climate perspective. Renew. Sustain. Energy Rev. 59, 876-886. https://doi.org/10.1016/j.rser.2016.01.024. Huang, C., Mohamed, B.A., Li, L.Y., 2022a. Comparative life- cycle assessment of pyrolysis processes for producing bio- oil, biochar, and activated carbon from sewage sludge. Resour. Conserv. Recycl. 181, 106273. https://doi.org/10.1016/j.resconrec.2022.106273. Huang, C., Mohamed, B.A., Li, L.Y., 2022b. Comparative life- cycle assessment of pyrolysis processes for producing bio- oil, biochar, and activated carbon from sewage sludge. Resour. Conserv. Recycl. 181, 106273. https://doi.org/10.1016/j.resconrec.2022.106273. IPCC, 2021. IPCC, 2021: Climate Change 2021: The Physical Science Basis. Contribution of Working Group I to the Sixth Assessment Report of

## Page 11

H. Chang et al.

