## Page 1

Towards sustainable practices in pharmaceutical research and development: A life cycle approach

Adam Francis LeBlanc\textsuperscript{a}, Evans Monynocho\textsuperscript{b}, Mathew J. Eckelman\textsuperscript{c}, Azadeh Kermanshahi-pour\textsuperscript{a, *}

\textsuperscript{a} Biofrefining and Remediation Lab, Department of Process Engineering and Applied Science, Dalhousie University, 1360 Barrington Street, Halifax, Nova Scotia B3J 1Z2 Canada
\textsuperscript{b} Solid State Pharma Inc., 1489 Hollis Street Suite 300, Halifax, Nova Scotia B3J 3MS, Canada
\textsuperscript{c} Department of Civil and Environmental Engineering, Northeastern University, Boston, MA, 02115, United States

A R T I C L E I N F O

Keywords:
Life cycle assessment
Pharmaceuticals
Crystallization
Incineration
Solvent recovery

A B S T R A C T

A comprehensive Life Cycle Inventory (LCI) has been compiled for cooling, antisolvent, evaporative, and reactive crystallization processes during the active pharmaceutical ingredients (API) purification, covering aspects from raw material extraction to waste disposal, providing a cradle-to-grave evaluation for the solvents. Relevant environmental impact categories such as global warming potential, fossil fuel potential, and human toxicity potential were considered to quantify environmental burdens across the life cycle stages. A comparison between solvent recycling and incineration scenarios has been made to evaluate environmental impacts.

Environmental impact assessment indicated that solvent production was the primary contributor in the incineration option. However, implementing solvent recovery systems reduced these impacts, making the recovery option more environmentally favorable compared with incineration. Economic analysis showed that operating costs are predominantly associated with solvent procurement. Further, solvent recovery systems showed high returns on investment at larger production scales, suggesting their viability for cost savings and profitability.

1. Introduction

The pharmaceutical industry faces increasing pressure to reduce its environmental footprint (Jiménez-González and Overcash, 2014). Among the many steps in active pharmaceutical ingredient (API) synthesis, crystallization—a key isolation and purification process—remains one of the most solvent-intensive and under-analyzed in environmental life cycle assessment (LCA) (Jiménez-González et al., 2004).

While several LCAs have been performed on pharmaceutical compounds, most focus on the synthesis pathways or entire product life-cycles (Becker et al., 2022; Jiménez-González et al., 2004). To date, no comprehensive study has assessed the environmental or economic impacts of distinct crystallization processes, despite their significant contribution to solvent consumption and waste generation. This lack of data inhibits process design decisions that could reduce environmental burdens during API manufacturing (Curzons et al., 2007).

This study compiles a life cycle inventory (LCI) of 54 crystallization processes across 50 APIs, covering four major types: antisolvent, cooling, evaporative, and reactive crystallization. It presents both environmental life cycle impact assessments (LCIAs) and a technoeconomic analysis of solvent management strategies—comparing the impacts and cost-effectiveness of solvent recovery systems versus solvent incineration. The scope includes raw material extraction, crystallization, transport, and waste treatment—constituting a cradle-to-grave analysis for solvents.

The target audience for this work includes LCA researchers, process engineers, and sustainability professionals in the pharmaceutical sector. The resulting dataset and analysis can support process optimization, solvent selection, and investment decisions related to environmental compliance and cost reduction.

In addition to environmental analysis, this paper incorporates an economic evaluation to assess the practical feasibility of solvent recovery systems at different production scales. Though the existence of economies of scale is well established, this work demonstrates how solvent recovery performance and return on investment vary across

\textsuperscript{*} Corresponding author.
\textsuperscript{E-mail address: azadeh.kermanshahipour@dal.ca (A. Kermanshahi-pour).}

https://doi.org/10.1016/j.resconrec.2025.108624
Received 22 April 2025; Received in revised form 22 July 2025; Accepted 2 October 2025
Available online 10 October 2025
0921-3449/© 2025 The Authors. Published by Elsevier B.V. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

crystallization types and batch sizes—offering insights for both small-scale R&D and commercial-scale operations (Towler and Sinnott, 2022). The objective of this article is to identify environmental and economic hotspots in pharmaceutical crystallization processes, using a comprehensive, real-world dataset to fill a critical gap in LCA literature and inform more sustainable manufacturing practices.

2. Literature review

Although the application of LCA metrics in the pharmaceutical industry is not yet widespread, it has become more common in recent years compared to a decade ago (Jiménez-González and Overcash, 2014). LCA is now used in various applications within the pharmaceutical industry. To address the challenges faced and gain insights within reasonable timelines, streamlined LCA tools have been developed and used in the pharmaceutical industry (Jiménez-González and Overcash, 2014). Limited LCA research is conducted in pharmaceutical research and development. Literature is even more limited in the specific scope of LCA of pharmaceutical crystallization, which is a common method of API and intermediate purification. In general, higher amount of waste is generated per kg of product (pharmaceutical) in pharmaceutical industries compared with fine chemical sector. This is attributed to the high volume of solvents and reagents, used in the overall process (Sheldon et al., 2007). Therefore, this section provides an overview of LCA in the broader context of pharmaceutical research due to the significance of solvent use in the overall pharmaceutical process development (i.e., synthesis and purification) and its contribution to the environmental impact, as well as lack of existing LCA literature on pharmaceutical crystallization, which is the focus of the present study.

2.1. API synthesis case studies in pharmaceutical industry

Initially, companies focused on case studies to understand the environmental impacts of specific activities and identify opportunities for improvement. LCAs have been conducted for specific APIs (de Jonge, 2003; Jiménez-González, 2000; Jiménez-González et al., 2004), but these studies are limited in their applicability to other APIs as they are compound- and synthesis-specific.

The study conducted by de Jonge (2003) examined case studies of two pharmaceutical products (Exelon and Tegretol). These case studies examined the primary energy requirements of various life-cycle components of the drug. LCA results for Exelon showed that the primary energy requirements were 38% distribution and transport, 34% packaging, 12% API synthesis, 5% formulation, and 1% end-of-life treatment. LCA results for Tegretol showed that the primary energy requirements were 62% API synthesis, 20% distribution, 14% packaging, and 4% formulation.

In the study by Jiménez-González (2000), the LCA of Sertraline Hydrochloride (a chiral antidepressant) was evaluated. The goal of the study was to facilitate the evaluation, comparison, and selection of alternative synthesis routes by incorporating the overall environmental impact routes by using a cradle-to-gate approach (i.e., packaging and distribution of the drug was not examined). It was found that there was a strong relationship between the complexity of the system and the environmental aspects in the early stages of Sertraline synthesis. When more steps, intermediate isolation, and solvents were used, more waste was generated. Overall, two main factors showed to have a great influence over environmental performance: solvent utilization and energy usage.

In the 2004 study by Jiménez-González et al., a cradle-to-gate LCI/A was conducted to determine environmental impacts in the synthesis of a typical API. Their results showed that solvent use accounts for the majority of the potential cradle-to-gate impacts associated with the manufacture of the commercial pharmaceutical product. Further, if spent solvent is incinerated instead of recovered, the life-cycle profile and impacts are considerably increased.

2.2. Sub-System case studies in pharmaceutical industry

Subsequently, LCA was used to assess specific sub-systems such as solvents, catalysts, equipment, waste streams, and processing options. The pharmaceutical industry has employed LCAs to evaluate different materials, such as solvents (Jiménez-González and Overcash, 2014). GSK and AstraZeneca have integrated LCA into their solvent selection processes (AstraZeneca, n.d.; Folic et al., 2008). Capello et al. (2007) developed a framework that combined Environment Health and Safety (EHS) assessments with LCA.

Adams et al. (2013) contributed to the development of GSK’s reagent guide, which incorporated LCA into reagent selection. They developed a reagent guide that ranked the commonly used reagents for 15 transformations to reduce the environmental impact of drug discovery and development. The reagents were scored by a combination of health, safety, and environmental risk phases, life cycle analysis, and an assessment of the chemistry including considerations of atom efficiency, stoichiometry, work-up, and other issues. Guides covered alkene reduction, amide formation, C—H bromination, C—H chlorination, deoxychlorination, epoxidation, ester formation, ether formation, fluorination, iodination, ketone reduction, nitro reduction, oxidation of alcohols to aldehydes and ketones, reductive amination, and sulfur oxidation (Adams et al., 2013).

2.3. Alternative chemical route case studies in pharmaceutical industry

The next stage involved comparing different chemical routes or processing alternatives. This included comparing chemical and biological routes or evaluating the impacts of producing different molecules (Jiménez-González and Overcash, 2014). LCAs have explored various chemical routes for different APIs.

For instance, Henderson et al. (2008) conducted an LCA comparing a chemical route to an enzymatic route for producing 7-aminocephalosporic acid. The routes studied were a chemical synthetic process and a two-enzyme catalyzed process. A cradle-to-gate LCI was conducted, and results compared the synthetic efficiency, environment, health, safety, and life cycle metrics for both processes. It was found that the chemical synthetic process had a higher yield, but a much lower reaction mass efficiency and half the mass productivity of the enzymatic process. Further, the chemical process used more hazardous materials and solvents and required about 25% more process energy than the enzymatic process. Overall, the chemical process had a larger environmental impact, mainly due to the production of raw materials.

2.4. Formulation case studies in pharmaceutical industry

As understanding grew, LCA was extended to assess the environmental profiles of formulated products, including dosage forms like devices, tablets, liquids, and creams (Jiménez-González and Overcash, 2014). Some companies conducted full LCAs, while others focused on carbon footprints. Additionally, companies undertook environmental and carbon footprints for their global operations, often as part of corporate responsibility reporting and to identify areas for improvement (Jiménez-González and Overcash, 2014).

2.5. Crystallization specific LCAs in pharmaceutical industry

While no prior studies have focused on the crystallization stage in LCA of pharmaceutical processes, this work builds on subsystem-level LCAs involving solvents, reagents, and separation steps. These indirectly support the need for crystallization-specific data and analysis.

## Page 3

3. Methods

3.1. Crystallization types

There are four main crystallization types: cooling, antisolvent, evaporative, and reactive. At times, some processes contain a mix of these crystallization types. Detailed schemes for each crystallization type can be found in supplemental information.

Cooling crystallization uses temperature differences to crystallize a substance. This is conducted by dissolving a substance to its saturated level at a high temperature and then quickly cooling it so it can crash out.

Evaporative crystallization uses heat crystallize a substance. This is conducted by dissolving a substance to its saturated level and then applying heat to the solution to evaporate some of the solution until the product precipitates.

Antisolvent recrystallization is commonly carried out as part of a standard polymorph screening and are usually carried out at room temperature. Two different regimes can be used for antisolvent recrystallization: direct and reverse. The direct method involves slowly adding the antisolvent to solution. The reverse method directly adds the solution into the antisolvent.

Reactive crystallization uses a reactant that will cause a reaction with the compound dissolved in solution. The product created is not as soluble in solution and then precipitates.

3.2. Solvent recovery systems

Solvent recovery systems are implemented to avoid economic and environmental loss associated with incineration. Distillation columns were used as the main separation unit for solvent recovery systems in this work, given its widespread application in industry. The solvent recovery system for this study (shown in Fig. 1) consists of a set of distillation units to separate the required amount of solvent to their necessary purity levels followed by a filtration unit to collect the remaining solvent and then a vacuum dryer to collect any additional portion of API.

3.3. Residual solvent classes

All organic solvents are toxic to some degree. However, some are more dangerous than others. The International Council for Harmonisation (ICH) has put in place a Guideline for Residual Solvents (2016). They organized solvents into three classes (1, 2, and 3) according to their risk. Class 1 solvents are to be avoided, Class 2 solvents should be limited, and Class 3 solvents have low toxic potential (International Council of Harmonisation, 2016).

3.4. Mass balance

The mass of substances and solvents added to the crystallization processes was determined through the number of volumes in relation to the mass of API added and density (g/mL) of the chemical. All densities of the solutions were calculated at room temperature (i.e., 25 °C).

\[
m_{sol} = \rho V_{sol} m_{api}
\]

(3-1)

where \( m_{sol} \) is the mass of solvent (g), \( \rho \) is the density of the solvent (g/L), \( V_{sol} \) is the volume ratio of solvent to API mass (mL/g), and \( m_{api} \) is the mass of the API (g).

3.5. Energy requirements

To determine the total heat required for heating or cooling, each solvent's heat was calculated from the solution. The API was ignored in

![Fig. 1. Process flow diagram of solvent recovery system.](image)

**Fig. 1.** Process flow diagram of solvent recovery system.

## Page 4

these calculations. The energy required to heat or cool each solvent to its desired temperature was then combined with their masses to determine the total energy required to heat that mass of solution. It was assumed that all solvents added to the processes were added at room temperature (i.e., 25 °C).

According to Parvatker et al. (2019) pumping, filtration, drying, distillation, and stirring, and heating energy requirements could be calculated using equations found in Table 1.

3.6. Economic analysis

There are several aspects that are involved in evaluating the cost of a crystallization process. For this study, the following costs will be considered: the cost of solvent, cost of electricity from the energy requirements of the equipment, cost of incineration of solvent, capital cost of implementing solvent recovery systems, and cost savings from reuse of solvents using solvent recovery systems. A comparison between incineration and recovery options will be made using the economic boundary. The economic boundary for this study includes solvent purchase cost, electricity cost for energy requirements, waste incineration costs, depreciation cost, and labour cost.

3.6.1. Capital cost estimation

A shortcut method was used to determine the capital cost of the solvent recovery system. According to Towler & Sinnott (2022), a step-count method can be used to provide order of magnitude estimates on capital cost. Their research has shown that 80 % of capital cost is associated with distillation and product purification sections (Towler and Sinnott, 2022). The capital cost can be estimated based on the cost of a known process if the separation and recovery system have a similar size and complexity to that of the known process. The Bridgewater method can then be used to correlate plan cost to the number of processing steps (Towler and Sinnott, 2022) and can be described as:

\[
Q \geq 60,000 : C = 4320N \left( \frac{Q}{s} \right)^{0.675} \quad (3-10)
\]

\[
Q < 60,000 : C = 380,000N \left( \frac{Q}{s} \right)^{0.3} \quad (3-11)
\]

where \( C \) is the capital cost in USD, January 2010 basis (CEPCI = 532.9), \( Q \) is the plant capacity in metric tons/year, \( s \) is the recovery rate of the product in the distillate, and \( N \) is the number of functional units. A functional unit includes all equipment and ancillaries needed for a significant process step or function of the separation (Towler and Sinnott, 2022). However, pumping and heat exchangers are not normally considered functional units unless they have substantial cost. For this study, it was assumed that \( N \) is equal to the number of distillation columns in the proposed recovery system and \( s \) was assumed to be 0.995 since the recovery was 99.5 %.

3.6.2. Operating cost estimation

There are five main operating costs that will be considered throughout this project: solvent purchase cost, electricity cost for energy requirements, waste incineration cost, depreciation cost, and labour cost.

3.6.2.1. Solvent purchase cost. A literature review was conducted to determine the cost of various solvents. A baseline of 55 gallons or 200 L of solvent was used as the base unit to determine the cost of solvent per milliliter. The majority of the solvent costs were found at Spectrum Chemical, Lab Alley, or Fisher Scientific (Fisher Scientific, 2024; Lab Alley, 2024; Spectrum Chemical, 2024).

3.6.2.2. Electricity cost for energy requirements. In January 2024, the medium industry electricity tariff in Nova Scotia was \( 0.10711/kWh \) (Nova Scotia Power, 2024). This value aligns well to the \( 0.10/kWh \) that was reported by Savelski et al. (2017). For the purpose of this study, it will be assumed that all energy requirements came from the electrical grid.

3.6.2.3. Waste incineration cost. Waste incineration cost will be assumed to be \( 0.13/kg \) of waste incinerated (Savelski et al., 2017). This cost will be used to calculate initial operating cost of the API crystallization processes but will also be used for calculating the payback period of the implementation of the solvent recovery systems.

3.6.2.4. Depreciation cost. All physical assets such as solvent recovery systems equipment decrease in value with time. For the purpose of this analysis, it will be assumed that a solvent recovery system has a service

## Page 5

life of 25 years and will have a no scrap value (Chea et al., 2020). Annual depreciation can be determined through:

\[
d = \frac{C_i - C_s}{n} \quad (3-12)
\]

where \( d \) is the annual depreciation cost (USD), \( C_i \) is the initial cost of equipment (USD), \( C_s \) is the scrap value of the equipment, and \( n \) is the service life of the equipment (Cooper and Alley, 2011).

3.6.2.5. Labour cost. Labour cost will be taken into consideration when implementing a solvent recovery system to properly determine payback period of the capital investment. For a continuous process, it will be assumed that labour cost of a solvent recovery system is \( \$30/\text{hour} \) for 330 working days annually (Chea et al., 2020). Further, some labour goes into collecting waste to be sent to incineration. Since this does not always require constant attention, it will be assumed that labour cost for waste collection takes up 8 h per working day and cost the same \( \$30/\text{hour} \) for 330 working days annually.

3.6.3. Payback period

Payback period is a simple measure of profitability. It represents the length of time required to recover the depreciable fixed capital investment of a project. It can be defined by the following equation (Cooper and Alley, 2011):

\[
\text{Payback Period} = \frac{\text{fixed capital investment}}{(\text{annual profit} + \text{annual depreciation})_{\text{avg}}} \quad (3-13)
\]

The fixed capital cost would be the total capital cost of each solvent recovery system calculated in Eq. (3-10) or (3-11). The annual profit would consist of the amount of cost savings from recovered solvent and waste incineration minus the additional utilities and labour cost. Annual depreciation is calculated from Eq. (3-13).

3.6.4. Rate of return on investment

Another frequently used measure of profitability of an investment is the rate of return on investment (ROI). It can be defined as:

\[
\text{ROI} = \frac{P}{I} \times 100\% \quad (3-14)
\]

where \( P \) is the annual profit from the investment (income–expenses) in USD and \( I \) is the total investment in USD (Cooper and Alley, 2011).

3.6.5. Process scale up

To scale up the solvent recovery system to industrial scale, a scaling factor had to be determined. A 2022 report by the Canadian Generic Pharmaceutical Associated that 5000 tons of API were produced or imported between 2019 and 2021 (Canadian Generic Pharmaceutical Association, 2022). In terms of production scale, three scales will be examined: 100, 1000, and 10,000 kg of API produced annually. The 100 kg production scale was chosen because it is the typical scale at which clinical trial batches start. Two additional scales were used 10-fold and 100-fold increase from clinical trial batches to assess various payback periods.

3.7. Life cycle impact assessment information

GreenDelta’s OpenLCA software with the addition of Ecoinvent v3.9.1 database were used to conduct the LCI. ReCiPe 2016 Midpoint (H) impact method was used to for the analysis. Fourteen impact categories were examined: terrestrial acidification potential (TAP), global warming potential (GWP100), freshwater ecotoxicity potential (FETP), marine ecotoxicity potential (METP), terrestrial ecotoxicity potential (TETP), fossil fuel potential (FFP), freshwater eutrophication potential (FEP), human toxicity potential –carcinogenic (HTPc), human toxicity potential –non-carcinogenic (HTPnc), ionising radiation potential (IRP), surplus ore potential (SOP), particulate matter formation potential (PMFP), photochemical oxidant formation potential –humans (HOFP), photochemical oxidant formation potential –ecosystems (EOFp). The functional unit used in this study was 1 kg of API final product.

3.8. Assumptions

In the case a particular chemical was missing from LCI information, the closest proxy-chemical was used rather than omitting it from the analysis. It is important that this substitution is done with a good understanding of manufacturing routes of proxy-chemicals being used and the one that is being replaced. In most cases, the closest proxy-chemical used is direct precursors to the chemicals mixing LCI information (Parvatker et al., 2019). In this study, three chemicals required the use of a proxy chemical: 2-methyl tetrahydrofuran (2-MeTHF), N-methylmorpholine (NMM), and 2-Chloro-4,6-dimethoxy-1,3,5-triazine (CMDT).

2-MeTHF synthesis route uses glucose from corn, rice, and sugarcane to create hydroxymethylfurfural (HMF). The HMF then synthesizes to levulinic acid before reacting with formic acid to produce 2-methyl tetrahydrofuran. Both levulinic and furfural (an alternative synthesis route) are not present in Ecoinvent’s database. According to a study conducted by Khoo et al. (2015), 10.46, 8.01, and 10.14 kg of corn stover, sugarcane bagasse, and rice straw, respectively, are required to produce 1 kg of 2-MeTHF. Therefore, these values will be used to create a database entry for 2-MeTHF.

NMM is produced from a reaction of methyl amine and diethylene glycol. Diethylene glycol was used as the proxy-chemical since it contained inventory information from Ecoinvent. CMDT is produced from cyanuric chloride and sodium methoxide. Cyanuric chloride was used as the proxy-chemical since it contained inventory information from Ecoinvent.

Several assumptions were required to scale up the lab scale processes to industrial scale. The transfer of liquids from one unit to another was assumed to represent no mass loss and that all liquid mass is transferred via a pump. For reactions with mixing, heating, or cooling, catalysts were not included in the inventory analysis (Parvatker et al., 2019). In distillation, if not specified in the process, 99% of the light key product was recovered in the distillate. Further, the relative volatility was estimated based on the temperature difference of the mixture components and only reboiler energy and heating requirements were considered for distillation unit operations (Parvatker et al., 2019). It was assumed that 10% of the API was lost as uncrystallized material in the solution post-filtration. After filtration, it was assumed that 20% of the solvent from the crystallization and filtration step reached the dryer and 100% of the solvent in the dryer is evaporated. For the dryer, only the specific heat capacity of the solvent is considered (Parvatker et al., 2019). The sensible heat for heating the product is ignored (Parvatker et al., 2019). Further, the heat lost is incorporated in the dryer efficiency along with heat lost to the environment (Parvatker et al., 2019). The vacuum dryer was operated at –29 inHg and 50 °C. The efficiency of the distillation column and dryer were assumed to be 85% (Parvatker et al., 2019).

For the purposes of this analysis, we assumed a 100% conversion yield of API during synthesis. This assumption was made to isolate the environmental and economic impacts of crystallization steps, independent of upstream synthetic efficiency.

4. Results

There are four main crystallization process types that were examined in this project. Reactive crystallization processes were most common (21 processes –38.9%) and then followed by antisolvent processes (14 processes –25.9%). Evaporative and cooling processes had similar amounts, 10 (18.5%) and 9 (16.7%), respectively.

## Page 6

4.1. Mass of solvents

Total solvent masses from all crystallization processes were collected to determine which solvents were more prevalent. A total of 1250 kg of solvent was used across all 100-kg batches of 54 crystallization processes. Water was the most prevalent solvent used in API crystallization processes (used 23% of the time), account for 279 kg of the total mass. Dichloromethane, a class 2 solvent, accounted for 140 kg (11%) of the total mass. Heptane, a common antisolvent, accounted for 99 kg (8%) of the total mass. Other commonly used solvents included acetone (110 kg), ethyl acetate (92 kg), methanol (88 kg), ethanol (83 kg), isopropyl alcohol (76 kg), and tetrahydrofuran (59 kg). It was found that class 3 solvents were used most of the time (74%), while class 2 solvents were only used 26% of the time.

The total mass of solvent was examined by process ID and crystallization type and is represented in Fig. 2. From the results, class 2 solvents were most used in reactive crystallization processes. Reactive and evaporative crystallization processes tended to contain elevated amounts of solvents when compared to the other two crystallization types. However, some reactive processes (e.g., P06, P29, P38A, P38B, P39, P40, P41, P42, P43, P44, P45, P46, P47, P48, P49, P50, P51, P52, P53, P54, P55, P56, P57, P58, P59, P60, P61, P62, P63, P64, P65, P66, P67, P68, P69, P70, P71, P72, P73, P74, P75, P76, P77, P78, P79, P80, P81, P82, P83, P84, P85, P86, P87, P88, P89, P90, P91, P92, P93, P94, P95, P96, P97, P98, P99, P100, P101, P102, P103, P104, P105, P106, P107, P108, P109, P110, P111, P112, P113, P114, P115, P116, P117, P118, P119, P120, P121, P122, P123, P124, P125, P126, P127, P128, P129, P130, P131, P132, P133, P134, P135, P136, P137, P138, P139, P140, P141, P142, P143, P144, P145, P146, P147, P148, P149, P150, P151, P152, P153, P154, P155, P156, P157, P158, P159, P160, P161, P162, P163, P164, P165, P166, P167, P168, P169, P170, P171, P172, P173, P174, P175, P176, P177, P178, P179, P180, P181, P182, P183, P184, P185, P186, P187, P188, P189, P190, P191, P192, P193, P194, P195, P196, P197, P198, P199, P200, P201, P202, P203, P204, P205, P206, P207, P208, P209, P210, P211, P212, P213, P214, P215, P216, P217, P218, P219, P220, P221, P222, P223, P224, P225, P226, P227, P228, P229, P230, P231, P232, P233, P234, P235, P236, P237, P238, P239, P240, P241, P242, P243, P244, P245, P246, P247, P248, P249, P250, P251, P252, P253, P254, P255, P256, P257, P258, P259, P260, P261, P262, P263, P264, P265, P266, P267, P268, P269, P270, P271, P272, P273, P274, P275, P276, P277, P278, P279, P280, P281, P282, P283, P284, P285, P286, P287, P288, P289, P290, P291, P292, P293, P294, P295, P296, P297, P298, P299, P300, P301, P302, P303, P304, P305, P306, P307, P308, P309, P310, P311, P312, P313, P314, P315, P316, P317, P318, P319, P320, P321, P322, P323, P324, P325, P326, P327, P328, P329, P330, P331, P332, P333, P334, P335, P336, P337, P338, P339, P340, P341, P342, P343, P344, P345, P346, P347, P348, P349, P350, P351, P352, P353, P354, P355, P356, P357, P358, P359, P360, P361, P362, P363, P364, P365, P366, P367, P368, P369, P370, P371, P372, P373, P374, P375, P376, P377, P378, P379, P380, P381, P382, P383, P384, P385, P386, P387, P388, P389, P390, P391, P392, P393, P394, P395, P396, P397, P398, P399, P400, P401, P402, P403, P404, P405, P406, P407, P408, P409, P410, P411, P412, P413, P414, P415, P416, P417, P418, P419, P420, P421, P422, P423, P424, P425, P426, P427, P428, P429, P430, P431, P432, P433, P434, P435, P436, P437, P438, P439, P440, P441, P442, P443, P444, P445, P446, P447, P448, P449, P450, P451, P452, P453, P454, P455, P456, P457, P458, P459, P460, P461, P462, P463, P464, P465, P466, P467, P468, P469, P470, P471, P472, P473, P474, P475, P476, P477, P478, P479, P480, P481, P482, P483, P484, P485, P486, P487, P488, P489, P490, P491, P492, P493, P494, P495, P496, P497, P498, P499, P500, P501, P502, P503, P504, P505, P506, P507, P508, P509, P510, P511, P512, P513, P514, P515, P516, P517, P518, P519, P520, P521, P522, P523, P524, P525, P526, P527, P528, P529, P530, P531, P532, P533, P534, P535, P536, P537, P538, P539, P540, P541, P542, P543, P544, P545, P546, P547, P548, P549, P550, P551, P552, P553, P554, P555, P556, P557, P558, P559, P560, P561, P562, P563, P564, P565, P566, P567, P568, P569, P570, P571, P572, P573, P574, P575, P576, P577, P578, P579, P580, P581, P582, P583, P584, P585, P586, P587, P588, P589, P590, P591, P592, P593, P594, P595, P596, P597, P598, P599, P600, P601, P602, P603, P604, P605, P606, P607, P608, P609, P610, P611, P612, P613, P614, P615, P616, P617, P618, P619, P620, P621, P622, P623, P624, P625, P626, P

## Page 7

P38, and P45) contained lower amounts of solvents, similar to amounts in cooling processes. Cooling showed to have the lowest solvent usage over the other three crystallization types. Antisolvent processes showed to have slightly higher usage of solvents from cooling processes, but lower than evaporative processes. Reactive process P32 contained the highest amount of solvent usage (105 kg). This process also contained elevated amounts of class 2 solvent (dichloromethane). Therefore, P32 encompasses 75% of the total amount of dichloromethane used in all processes.

4.2. Process E-factors

E-factor is an important metric in determining amount of waste associated to final product production and contain all inputs (starting API, reactants, and solvents). Since we are assuming 100% conversion during reactive processes and that all solvents end up in waste streams, the only additional mass from the E-factor equation is the amount of starting API.

E-factors were determined to be highest in evaporative and reactive processes. As mentioned previously, P32 contained very large amounts of dichloromethane, making it the largest E-factor of all 54 processes.

4.3. Environmental impacts by crystallization type

Fourteen different environmental impact categories were investigated in the life cycle assessment. Global Warming Potential (GWP100) has been presented in Fig. 3. All other impact categories results can be found in supplemental information.

The GWP100 impacts were lowest in the cooling and antisolvent processes when compared to the evaporative and reactive processes. All

Fig. 3. Environmental impacts for Global Warming Potential (GWP100) for both incineration and solvent recovery options categorized by crystallization type.

## Page 8

processes containing solvent recovery had lower impacts than those with incineration (except for P26). For the antisolvent processes, the mean global warming potential impacts were 67.9 ± 8.4 and 30.9 ± 12.9 kg CO₂ equivalents for incineration and recovery, respectively. The range of GWP100 impacts for antisolvent processes were from 23.5 to 74.3 and from 0.65 to 98.7 kg CO₂ equivalents for incineration and recovery, respectively. For the cooling processes, the means were 48.9 ± 7.9 and 10.6 ± 1.7 kg CO₂ equivalents for incineration and recovery, respectively. The range of GWP100 impacts for cooling processes were from 10.7 to 59.5 and from 4.2 to 14.7 kg CO₂ equivalents for incineration and recovery, respectively. For the evaporative processes, the means were 142.0 ± 22.4 and 32.9 ± 9.8 kg CO₂ equivalents for incineration and recovery, respectively. The range of GWP100 impacts for evaporative processes were from 53.1 to 180.0 and from -3.8 to 92.5 kg CO₂ equivalents for incineration and recovery, respectively. For the reactive processes, the means were 117.0 ± 26.8 and 17.0 ± 2.4 kg CO₂ equivalents for incineration and recovery, respectively. The range of GWP100 impacts for reactive processes were from 13.34 to 316.3 and from 1.1 to 31.2 kg CO₂ equivalents for incineration and recovery, respectively. Impact ranges excluded outliers that were more than three times the standard deviations of each crystallization type.

4.4. Environmental impacts of solvents

Environmental impacts for all solvents involved in the 54 processes were examined in more detail. Their LCIA results for the Global Warming Potential (GWP100) are found in Fig. 4. Results for all other impact categories can be found in the supplemental information. The analysis was conducted on a basis of 1 kg of solvent produced for a cradle-to-grave perspective.

Overall, there were no major difference between class 2 and class 3 solvents for all impact categories. Water always had the smallest impacts across all impact categories. Methanol and toluene also had relatively small impacts when compared to the remaining solvents. 2-MeTHF had high impacts throughout all categories. Tetrahydrofuran had elevated impacts for most impact categories.

4.5. Major global warming contributors

The major contributors of Global Warming Potential for samples from each crystallization type (antisolvent P16, cooling P33, evaporative P19, and reactive P15) can be found in Fig. 5. The major contributors examined are the production of solvent, market for solvent (i.e., transportation), electricity production (i.e., energy requirement for the process equipment), and treatment of spent solvent mixture (i.e., incineration of solvent waste). Main contributors for all other impact categories were also examined. Results for the other impact categories can be found in the supplemental information.

For all four crystallization types, treatment of spent solvent mixture and solvent production had the highest GWP100 impacts in the

![Fig. 4. Environmental impacts for all Global Warming Potential (GWP100) for 1 kg of solvent categorized by residual solvent class 2 or class 3.](image-url)

## Page 9

Fig. 5. Major contributors for a sample of crystallization process types for Global Warming Potential (GWP100). (a) Antisolvent P16, (b) Cooling P33, (c) Evaporative P19, and (d) Reactive P15.

incineration option. Further, for the recovery option, the impact from treatment of spent solvent mixture was eliminated and the solvent production impact was greatly reduced. However, the electricity production impact was increased due to the additional energy requirement of the solvent recovery system. The major contributor in all the crystallization processes was solvent production for all fourteen impact categories. For some impact categories, treatment of spent solvent mixtures was also a major contributor. In general, electricity production was not a major contributor for the incineration options however it did become a major contributor in the recovery option. Reactant production showed to have minimal impacts when compared to the other contributors for all impact categories.

4.6. Economic analysis

Results have demonstrated that solvent recovery systems show to have significant reductions in total environmental impacts across all impact categories, however it is important to determine if the implantation of such systems is economically feasible. Three different production scales were examined: 100, 1000, and 10,000 kg of API produced annually.

4.6.1. Operating cost of crystallization processes

Operating costs associated to the processes were narrowed down to cost associated to purchasing of solvent, cost of incinerating solvent waste, and electricity cost associated to energy requirement from all equipment. Although labour is an operational cost, it was not included in this figure since it requires the same number of operators for all three production scales. The cost of labour for the process assuming operating 24 h daily for 330 days annually is \(237,600 annually and the labour cost associated to the collection of waste to be sent for incineration (8 h daily for 330 days annually) was \)79,200.

It was found, that on average, 98.5% of the total operating cost was associated to solvent while only 1.3% and 0.2% were associated to incineration and electricity, respectively. Overall, cooling crystallization had the lowest operating costs, excluding P33. This is mainly due to the lower amount of solvent being used in the process. P33 was elevated due to the large volume of methyl tert-butyl ether and purchase price.

4.6.2. Capital cost of solvent recovery systems

The three different scales of API production were assessed to determine capital cost of the solvent recovery system. It is important to note that three processes did not contain any solvent recovery systems (P41, P46, P50) since they only contained a single solvent, and its recovery post-filtration was at high enough purity levels to allow for reuse. Evidently, capital cost increased with the larger quantities of API produced annually. However, this increase was not linear. By increasing scale from 100 kg to 1000 kg (i.e., 10-fold) capital cost of the solvent recovery system only doubled in cost. When increasing scale from 100 kg to 10,000 kg (i.e., 100-fold), the capital cost of was only four times the original cost.

4.6.3. Payback period of solvent recovery systems

The payback periods of the solvent recovery systems were determined by taking the capital cost of each system and using the cost savings of solvent reuse, savings from incineration, and cost savings associated to labour to determine payback period in years. The additional operating cost of electricity from energy requirements of the solvent recovery equipment and additional labour requirement (24 h daily for 330 days annually) were also considered. Three processes reached adequate solvent purity levels without the need of the implementation of solvent recovery systems (P41, P46, P50) and were not included in this analysis. The 100 kg production scale was not profitable and therefore not feasible for all processes.

For the 1000 kg scale, twenty-five processes were not feasible due to the lack of annual profit. Like the 100 kg scale, these processes did not make enough profit to cover the additional labour cost for implementing the solvent recovery systems. The remaining 26 processes showed a payback period range of 0.7 years (P42) to 23.7 years (P47B). The mean payback period for the 1000 kg scale was \(8.7 \pm 7.2\) years. Since the life expectancy of the solvent recovery system was chosen to be 25 years, all 26 processes were feasible within this timeframe.

For the 10,000 kg production scale, only two processes were not feasible due to the lack of profit. These processes did not make enough profit to cover the additional labour cost for implementing the solvent recovery systems. The remaining 49 processes showed a payback period range of 0.13 years (P42) to 8.8 years (P47B). The mean payback period for the 10,000 kg scale was \(2.2 \pm 2.1\) years. Since the life expectancy of the solvent recovery system was chosen to be 25 years, all 49 processes were feasible within this timeframe.

4.6.4. Return on investment of solvent recovery systems

As mentioned in the previous section, none of the 100 kg production scale processes were profitable for the implementation of solvent

## Page 10

recovery systems. Therefore, there were no return on investments. For the 1000 kg scale, only 26 processes were profitable. The range of ROIs were 0.22 % (P05) to 140 % (P43). The mean ROI for the 1000 kg production scale was \(22.4 \pm 29.3 \%\). For the 10,000 kg scale, 49 processes were profitable. The range of ROIs were 7.4 % (P38B) to 783 % (P43). The mean ROI for the 10,000 kg production scale was \(108 \pm 133 \%\).

4.6.5. Cost savings
Most of the savings associated to solvent recovery systems come from solvent reuse and the reduction of cost associated to purchasing new solvent. On average, a cost savings of \(76.4 \pm 11.7 \%\) and \(77.2 \pm 11.8 \%\) of operating costs comes from reuse of solvent for the 1000 and 10,000 kg API annual production scales, respectively.

4.6.6. Economic analysis uncertainties
It is important to acknowledge the uncertainties inherent in this economic analysis. First, the capital cost estimates for the solvent recovery systems were intended as rough approximations. To refine our understanding, a more thorough capital cost estimation could be conducted for processes demonstrating viability. Moreover, the equations utilized to gauge capital costs were derived from data as far back as 2010, suggesting that capital expenses are likely to have escalated by 2025.

Additionally, the labour costs were estimated at a flat rate of \(30 per hour, assuming 330 working days annually. However, these figures may fluctuate depending on the intricacies of the solvent recovery systems, thus warranting a deeper assessment.

5. Discussion

5.1. Environmental assessment
Water was the most prominent solvent across all processes. Several reactive processes contained very low E-factors. This is because these processes tended to use water as one of their main solvents. Evaporative processes had higher E-factors overall because organic solvents tended to be used since they usually have lower boiling points than water. Antisolvent process E-Factors were higher than cooling process because of the addition of an antisolvent (typically heptane) to the process.

Overall, reactive and evaporative crystallization processes had the highest environmental impacts across all categories. Cooling crystallization had the lowest impacts across all impact categories. For all processes, except P26, the recovery option contained lower results than the incineration option.

There was no major difference between class 2 and class 3 solvents for all impact categories. Water always had the lowest impacts across all impact categories. Methanol and toluene also had relatively low impacts when compared to the remaining solvents. 2-MeTHF had high impacts throughout all categories and is likely associated to the amount of agricultural crops (corn, rice, and sugarcane) required to produce the solvent. Tetrahydrofuran had elevated impacts for most impact categories.

Throughout all impact categories, electricity production was much higher in P16, P18, and P26 for the recovery option when compared the incineration option. P18 and P26 electricity production was increased due to the small (<2 °C) temperature difference between boiling solvents (i.e., typically between heptane, 1-propanol, and water) being recovered. This caused elevated high reflux ratios due to the poor separation conditions and in turn higher energy requirements. In these cases, an alternative separation method should be examined (e.g., pervaporation or membrane) so that the energy requirement for the solvent requirement system can be reduced. P16 had high electricity production impacts due to elevated operating temperature for the column (around 102 °C because the two solvents to be separated were water and isopropyl acetate, which contain high boiling points).

The market for dimethylacetamide in P34 had a negative impact result throughout all categories. The market for dimethylacetamide can be associated to the transportation of the solvent. This suggests that there is a positive effect on implementing solvent recovery systems for the transportation of dimethylacetamide. For some impact categories, 2-MeTHF had much larger impacts than other solvents due to the crop production required to produce the solvent. Tetrahydrofuran production, in P40, showed to have a positive effect on all impact categories for the recovery option.

Electricity production impacts increased in all impact categories for the recovery option due to the additional energy requirement required from the implementation of the solvent recovery systems. With the reuse of solvent in the recovery option, solvent production impacts significantly decreased across all impact categories. Since solvent was being reused in processes, the treatment of spent solvent mixture impacts could be eliminated in the recovery option. For all crystallization types examined, solvent production always showed to be the largest contributor for all processes in the incineration option. By implementing the solvent recovery systems, these impacts were able to be significantly reduced and allowed for lower impacts overall for the processes. Treatment of spent solvent mixtures showed to also be a relatively large contributor to most processes for the incineration option. By implementing the solvent recovery systems, these impacts were able to be eliminated and aided in lowering the overall impacts for the processes. Electricity production was not usually the main contributor in the incineration option; however, it became more prominent in the recovery option due to the additional energy requirements needed for implementing the solvent recovery systems. However, these additional electricity production impacts usually did outweigh the decrease of impacts from solvent production and treatment of spent solvent mixtures. Results suggest that the recovery option is capable of significantly lowering overall impacts for all impact categories.

While pharmaceutical development often involves long timelines due to preclinical and clinical testing, life cycle assessment remains relevant during earlier stages of process development. In particular, LCA can support process optimization during pilot-scale production, technology transfer, and in the development of generic formulations where timelines are often compressed. Integrating environmental considerations at these stages can help identify sustainable design choices without delaying product readiness.

5.1.1. Economic analysis
P16, P32, P43, and P49 contained operating costs above \(1000/kg\) API produced. P16 elevated operating cost was due to high purchasing cost of isopropyl acetate and its large volume. P32's high operating cost was due to the extremely large amount of dichloromethane used in the process. P43's high operating cost was associated to large volumes of methyl tert-butyl ether and its purchase price. Finally, P49's high operating cost was associated to the high cost associated to purchasing dimethyl sulfoxide.

When comparing operating cost with the total mass of solvent used per process (Fig. 2), it can be found that, in general, purchase price of the solvent has a larger impact on operating cost than elevated volumes of solvent.

The 100 kg production scale was not profitable and therefore not feasible for all processes. This was largely due to the labour cost of \(237,600\) associated to implementing the solvent recovery systems. Even with the large amount of solvent recovered, it could not make up for the large labour cost. It was found that payback period drastically decreased when increasing annual production scale of API. For a typical 25-year lifespan of the solvent recovery system, 96 % of the 10,000 kg production scale processes were feasible while only 51 % of the 1000 kg production scale processes were feasible. None of the 100 kg production scale processes were feasible due to the high labour cost associated to implementing a solvent recovery system.

For brand name pharmaceutical companies, drug patents typically

## Page 11

last 20 years. The first 10 years of the patents are usually associated to the research and clinical trials stage (i.e., smaller production scales) while the last 10 years contain the full scaled up process. Assuming the full scale up processes produced at least 10,000 kg of API annually, results show that these brand name pharmaceutical companies would be able to implement solvent recovery systems and payback the cost within <10 years for all the processes.

Both the 1000 kg and 10,000 kg production scales showed high returns on investments for the solvent recovery systems. This strongly suggest that pharmaceutical companies should invest in solvent recovery systems as they would be able to save a lot of money and make more profits.

While many chemical manufacturing industries benefit significantly from economies of scale, pharmaceutical production often operates at lower volumes due to the specialized nature of APIs and narrow patient populations. In such contexts, large-scale manufacturing may not be economically feasible or necessary. Nevertheless, even at smaller scales, the environmental burden of solvent use remains considerable, particularly in solvent-intensive crystallization processes. This reinforces the importance of evaluating recovery strategies not only for their economic return, but for their ability to reduce environmental impact under real-world production constraints.

5.1.2. LCIA sensitivity analysis

In conducting our LCIA's it is important to explore the sensitivity of our results to various assumptions and data sources. First, our LCI data collection focused primarily on crystallization processes at the laboratory scale. While we assumed linear scalability when extrapolating to larger industrial scales, it is essential to recognize that real-world industrial processes often involve efforts to optimize solvent usage during scaling up, a factor not explicitly considered in our analysis.

Additionally, we did not include the solvent required for equipment cleaning between batches in our LCIA. This omission may have underestimated the environmental impact by not accounting for the increased solvent waste associated with cleaning procedures.

Estimates of equipment energy usage, based on Parvatker et al. (2019), were validated through simple Aspen HYSYS simulations for select processes. However, conducting a more comprehensive simulation could provide deeper insights into specific energy requirements and further refine our LCIA results.

Moreover, the absence of API inventory data in our study means that the LCIA environmental impacts do not reflect any contributions from the API itself within the process.

Solvent inventory information was predominantly sourced from the Ecoinvent database, with solvents categorized as RoW (Rest of World) to denote data originating outside of Europe. While this approach allowed for broad comparability, it is important to acknowledge that region-specific variations may exist, which could influence LCIA outcomes. Further, some solvents in our inventory encompassed various synthesis routes, potentially impacting LCIA results. For consistency, we opted to use the most common synthesis method.

Last, the inventory data for 2-MeTHF, assumed to originate from agricultural crop production, lacked synthesis steps from agricultural crops to the final product. This gap may have affected the accuracy of LCIA results for processes involving 2-MeTHF.

6. Conclusions

This study analyzed 54 crystallization processes across 50 APIs which is currently the largest consistent dataset around crystallization currently in literature. Reactive crystallization was most common (21 processes, 38.9%), followed by antisolvent (14 processes, 25.9%), evaporative (10 processes, 18.5%), and cooling (9 processes, 16.7%). A total of 1250 kg of solvent was used, with water being the most prevalent (279 kg, 22.6%). Dichloromethane (140 kg, 11.3%) and heptane (99 kg, 8%) were also significant. Class 3 solvents were used 74.1% of the time, while class 2 solvents, primarily in reactive processes, accounted for 25.9%.

Reactive and evaporative processes had higher solvent usage, with cooling using the least. Process P32 had the highest solvent usage (105 kg), mostly dichloromethane, leading to the highest E-factor among the processes. Evaporative and reactive processes generally had the highest E-factors, while water as a solvent contributed to lower E-factors in some reactive processes.

LCIA results indicated that incineration typically had higher impacts than solvent recovery, except for P26, where close boiling points of solvents caused recovery to be less effective. Solvent production was the largest contributor to impacts in the incineration option, but recovery systems significantly reduced these impacts. Electricity impacts became more prominent in the recovery option but were outweighed by the reduction in solvent production and treatment impacts.

Operating costs were dominated by solvent costs (98.5%), with cooling crystallization being the least expensive, except for P33. Solvent recovery systems were more cost-effective at larger production scales, with the payback period decreasing as scale increased. At the 10,000 kg scale, 96% of processes were feasible, while only 61% were feasible at the 1000 kg scale, and none at the 100 kg scale. Implementing solvent recovery systems led to an average cost savings of 76.9 ± 11.7%.

Moving forward, it is recommended to continue the investigation of LCIA's for crystallization processes with a larger sample size. Expanding the sample size is crucial as allows for more reliable conclusions to be drawn from the data. Particularly, a larger sample size is suggested for all processes, with special emphasis on cooling and evaporative processes, which had relatively low numbers of processes, 9 and 10, respectively. Ideally, an equal number of samples should be chosen for all four crystallization types to facilitate better comparison between different methods.

Further, it is essential to explore alternative variables to enhance our understanding of environmental impacts associated with crystallization processes. Variables such as categorizing solvents based on their types (e.g., protic, aprotic) or by ranges in solvent viscosities could offer valuable insights into environmental implications beyond the scope of the current study.

Additionally, obtaining inventory data for all APIs would significantly contribute to a comprehensive cradle-to-gate/grave analysis. This approach will enable a deeper assessment of environmental impacts, leading to more thorough LCIA results and better-informed decision-making processes.

Future work could also involve examining ongoing research to assess the feasibility of modifying solvent choices to reduce environmental impacts while maintaining desired purities and yields. This aligns with the study's objectives and could provide valuable insights for optimizing environmental performance in crystallization processes.

Further, alternative solvent recovery technologies such as pervaporation or membrane units should be explored to address the limitations of traditional distillation methods. Several solvent recovery systems were found to have elevated impacts due to inefficient distillation separations, particularly with close-boiling solvents. Adopting alternative technologies could lead to more sustainable solvent recovery practices and mitigate associated environmental impacts.

Additionally, conducting a more detailed economic analysis to determine better capital cost estimates for each solvent recovery process is recommended. The economic analysis could also be expanded to include the capital cost required for the original crystallization process. Cost of labor could be better estimated once a more in-depth capital cost analysis is conducted to determine the cost associated with labor. An analysis on whether it is more feasible for the API facility to send its waste to an incineration plant or develop its own incineration plant should also be conducted.

Finally, once the important variables have been identified and validated, a comparative assessment method could be created to help researchers choose between various options. This could take the form of a

## Page 12

tool where a researcher inputs criteria (e.g., solvents used, volumes of each solvent, type of crystallization method) for two or more options, and the tool evaluates these options using results from this project. By pursuing these avenues of research, we can further advance our understanding of environmental implications associated with crystallization processes and contribute to the development of more sustainable manufacturing practices in the pharmaceutical industry.

CRediT authorship contribution statement

Adam Francis LeBlanc: Writing – original draft, Methodology, Investigation. Evans Monyoncho: Writing – review & editing, Resources, Data curation. Mathew J. Eckelman: Writing – review & editing, Supervision. Azadeh Kermanshahi-pour: Writing – review & editing, Supervision, Funding acquisition, Conceptualization.

Declaration of competing interest

The authors declare the following financial interests/personal relationships which may be considered as potential competing interests: Azadeh Kermanshahi-pour reports financial support was provided by Solid State Pharma Inc. Adam LeBlanc reports administrative support was provided by Solid State Pharma Inc. If there are other authors, they declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Supplementary materials

Supplementary material associated with this article can be found, in the online version, at doi:10.1016/j.resconrec.2025.108624.

Data availability

Data will be made available on request.

References

Adams, J.P., Alder, C.M., Andrews, I., Bullion, A.M., Campbell-Crawford, M., Darcy, M. G., Hayler, J.D., Henderson, R.K., Oare, C.A., Pendrak, I., Redman, A.M., Shuster, L. E., Sneddon, H.F., Walker, M.D., 2013. Development of GSK's reagent guides – embedding sustainability into reagent selection. Green Chem. 15 (6), 1542. https://doi.org/10.1039/c3gc40225h.

AstraZeneca. (n.d.) 2025. Securing Our future: Our sustainability Journey. http://www.astrazeneca.com/Responsibility/The-environment/Product-environmental-improvement. Becker, J., Manske, C., Randl, S., 2022. Green chemistry and sustainability metrics in the pharmaceutical manufacturing sector. Curr. Opin. Green Sustain. Chem. 33, 100562. https://doi.org/10.1016/j.cogsc.2021.100562.

Canadian Generic Pharmaceutical Association. (2022). Canadian Generic Pharmaceutical Importing/Manufacturing Capacity Study.

Capello, C., Fischer, U., Hungerbühler, K., 2007. What is a green solvent? a comprehensive framework for the environmental assessment of solvents. Green Chem. 9 (9), 927–934. https://doi.org/10.1039/B617536H.

Chea, J.D., Lehr, A.L., Stengel, J.P., Savelski, M.J., Slater, C.S., Venkie, K.M., 2020. Evaluation of solvent recovery options for economic feasibility through a superstructure-based optimization framework. Ind. Eng. Chem. Res. 59 (13), 5931–5944. https://doi.org/10.1021/acs.iecr.9b06725.

Cooper, C.D., Alley, F.C., 2011. What is process design? Air Pollution Control: A Design Approach. WaveLand Press, Inc, pp. 75–110, 4th Ed., pp. Curzons, A.D., Jiménez-González, C., Duncan, A.L., Constable, D.J.C., Cunningham, V.L., 2007. Fast life cycle assessment of synthetic chemistry (FLASC<sup>TM</sup>) tool. Int. J. Life Cycle Assess. 12 (4), 272–280. https://doi.org/10.1065/lca2007.03.315.

de Jonge, A.M., 2003. Limited LCAs of pharmaceutical products: merits and limitations of an environmental management tool. Corp. Soc. Responsib. Environ. Manag. 10 (2), 78–90. https://doi.org/10.1002/csr.36.

Fisher Scientific. (2024). Lab Equipment and Lab Supplies. https://www.fishersci.ca/en/home.html.

Folić, M., Gani, R., Jiménez-González, C., Constable, D.J.C., 2008. Systematic selection of green solvents for organic Reacting systems* supported by PRISM FP6 Marie Curie Research Training Network (MRTN-CT-2004-512233). Chin. J. Chem. Eng. 16 (3), 376–383. https://doi.org/10.1016/S1004-9541(08)60092-0.

Henderson, R.K., Jiménez-González, C., Preston, C., Constable, D.J., Woodley, J., 2008. EHS & LCA assessment for 7-ACA synthesis: a case study for comparing biocatalytic & chemical synthesis. Ind. Biotechnol. 4 (2), 180–192. https://doi.org/10.1089/ind.2008.4180.

International Council of Harmonisation. (2016). Impurities: Guideline for Residual Solvents. https://database.ich.org/sites/default/files/Q3C-R6_Guideline_ErrorCorrection_2019_0410_0.pdf.

Jiménez-González, C. (2000). Life Cycle Assessment in Pharmaceutical Applications. Jiménez-González, C., Curzons, A.D., Constable, D.J.C., Cunningham, V.L., 2004. Cradle-to-gate life cycle inventory and assessment of pharmaceutical compounds. Int. J. Life Cycle Assess. 9 (2), 114–121. https://doi.org/10.1007/BF02978570. Scopus.

Jiménez-González, C., Overcash, M.R., 2014. The evolution of life cycle assessment in pharmaceutical and chemical applications – a perspective. Green. Chem. 16 (7), 3392–3400. https://doi.org/10.1039/C4GC00790E.

Khoo, H.H., Wong, L.L., Tan, J., Isoni, V., Sharratt, P., 2015. Synthesis of 2-methyl tetrahydrofuran from various lignocellulosic feedstocks: sustainability assessment via LCA. Resour. Conserv. Recycl. 95, 174–182. https://doi.org/10.1016/j.resconrec.2014.12.013.

LabAlley, 2024. Lab Alley—Essential Chemicals. Lab Alley. https://www.laballey.com/. Nova Scotia Power, 2024. Medium Industrial Tariff. Default. https://nspower.ca/about-us/producing/rates-tariffs/medium-industrial.

Parvarker, A.G., Tunceroglu, H., Sherman, J.D., Coish, P., Anastas, P., Zimmerman, J.B., Eckelman, M.J., 2019. Cradle-to-gate greenhouse gas emissions for twenty anesthetic active pharmaceutical ingredients based on process scale-up and process design calculations. ACS. Sustain. Chem. Eng. 7 (7), 6580–6591. https://doi.org/10.1021/acssuschemeng.8b05473.

Savelski, M.J., Slater, C.S., Tozzi, P.V., Wisniewski, C.M., 2017. On the simulation, economic analysis, and life cycle assessment of batch-mode organic solvent recovery alternatives for the pharmaceutical industry. Clean Technol. Environ. Policy 19 (10), 2467–2477. https://doi.org/10.1007/s10098-017-1444-8.

Sheldon, R., Arends, I., Hanefield, U., 2007. Green Chemistry and Catalysis. Wiley-VH Verlag GmbH & Co. KGaA, Weinheim, Germany, p. 3.

Spectrum Chemical, 2024. Spectrum Chemical. Spectrum Chemical. https://www.spectrumchemical.com/.

Towler, G., Sinnott, R., 2022. Chapter 7: capital cost estimating. Chemical Engineering Design: Principles, Practice and Economics of Plant and Process Design. Elsevier, pp. 239–278. 3rd Ed., pp.

