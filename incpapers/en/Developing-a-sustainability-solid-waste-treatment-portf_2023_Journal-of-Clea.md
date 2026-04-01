## Page 1

Developing a sustainability solid waste treatment portfolio for 3Ps (planet-prosperity-people) nexus

Min Yee Chin\textsuperscript{a}, Chew Tin Lee\textsuperscript{b}, Jiri Jaromír Klemeš\textsuperscript{c,†}, Yee Van Fan\textsuperscript{c}, Kok Sin Woon\textsuperscript{a,§}

\textsuperscript{a} School of Energy and Chemical Engineering, Xiamen University Malaysia, Jalan Sunsuria, Bandar Sunsuria, 43900, Sepang, Selangor, Malaysia
\textsuperscript{b} Faculty of Chemical and Energy Engineering, Universiti Teknologi Malaysia, 81310, Skudai, Johor Bahru, Johor, Malaysia
\textsuperscript{c} Sustainable Process Integration Laboratory – SPIL, NETME Centre, Faculty of Mechanical Engineering, Brno University of Technology – VUT Brno, Technická 2896/2, 616 69, Brno, Czech Republic

A R T I C L E I N F O

Handling Editor: Cecilia Maria Villas Boas de Almeida

Keywords:
Life cycle sustainability assessment
Social inclusion
Bayesian best-worst method
Graphical assessment
Sustainable integrated facilities
Municipal solid waste

A B S T R A C T

Municipal solid waste requires effective management to avoid adverse environmental impacts, such as pollution emissions and leachate discharge, and to enhance economic feasibility and societal acceptance. The current waste policy lacks the synergistic and integrated effect of the 3Ps dimensions – planet (environment), prosperity (economic), and people (social) – leading to unsustainable municipal solid waste management. This study develops a novel 3Ps nexus graphical portfolio that can be universally adoptable in various regions to quantitatively evaluate the life cycle sustainability of solid waste facilities relative to business-as-usual (i.e., open landfill). The 3Ps assessments, which share the backbone of life cycle analysis, are conducted to form the portfolio. Taking Malaysia as a case study, mechanical material recovery facility is the most sustainable solid waste facility, outperforming open landfill by 7.5 (environmental), 2.7 (economic), and 1.95 (social) times, followed by incineration, anaerobic digestion, tunnel composting, and sanitary landfill. Mechanical material recovery facility (−67.7 Pt) and incineration (−9.26 Pt) are the only solid waste treatment facilities with net environmental benefits due to the 298- and 4.18-times environmental saving effect, respectively, from their generated value-added by-product. Ten scenarios are further analysed, combining existing national municipal solid waste policies and zero-landfill targets. A scenario with 40% recycling is the most sustainable scenario for fulfilling the 3Ps. Recycling is recommended to be coupled with tunnel composting and anaerobic digestion to treat heterogeneous waste, rendering the scenario 1.04–33 times more sustainable than other integrated scenarios. To align with the 2030 Agenda, waste segregation is essential for sustainable waste management and can be supported by technology improvement, financial subsidy, and legislative enforcement.

1. Introduction

Solid waste management accounts for 5% of global greenhouse gas (GHG) emissions (Kaza et al., 2018). Although the percentage seems relatively low, the unmanaged toxic liquid runoff from poor waste management causes water and soil contaminations, threatening human and ecological health (UNEP, 2015). Global leaders have enacted various policies and strategic action plans at the national level to facilitate waste diversions, such as the US’s Solid Waste Program under Resource Conservation and Recovery Act Subtitle D (US EPA, 2022), the Japanese Container and Packaging Recycling Act 1995 (FAO, 2008), and the UK’s 50% waste reduction to landfill or incineration target (DEFRA and Natural England, 2022).

To pledge sustainable development in solid waste management, all countries require a holistic municipal solid waste (MSW) policy that commits to the environmental, economic, and social dimensions. In 2015, the world community devised the 2030 Agenda for Sustainable Development and its 17 Sustainable Development Goals (SDGs), emphasising the indivisible relations of the 3Ps – planet (environmental), prosperity (economic), people (social) dimensions (UNGA, 2015). Solid waste management is a focused topic emphasised in the Agenda. The member states of the Agenda have established solid waste-related targets under the SDGs, such as SDG 8.4 (decouple economic growth from environmental degradation by improving global resource efficiency in consumption and production), SDG 11.6 (paying attention to municipal waste management to reduce the environmental impact adverse per capita), and SDG 12.5 (reduce waste generation

\textsuperscript{*} Corresponding author.
\textsuperscript{†} E-mail address: koksin.woon@xmu.edu.my (K.S. Woon).
\textsuperscript{‡} Deceased.

https://doi.org/10.1016/j.jclepro.2023.137698
Received 28 January 2023; Received in revised form 29 March 2023; Accepted 2 June 2023
Available online 3 June 2023
0959-6526/© 2023 Elsevier Ltd. All rights reserved.

## Page 2

Table 1: Abbreviations

| Abbreviation | Description |
|---------------|-------------|
| AD            | Anaerobic digestion |
| FU            | Functional unit |
| LCA           | Life cycle assessment |
| MRF           | Material recovery facility |
| MSW           | Municipal solid waste |
| OL            | Open landfill |
| SDG           | Sustainable development goal |
| SL            | Sanitary landfill |
| SWF           | Solid waste facility |

through prevention, reduction, recycling, and reuse). These SDGs and targets are tailored to connect the indispensable 3Ps dimensions to shift the world to a resilient MSW management.

Concerning these 3Ps dimensions, the social dimension is often neglected in the past decades, mainly due to the difficulty of quantitatively measuring the social system compared to the environmental and economic dimensions (Santos and Moreira, 2022). Most studies analysed only solid waste facilities' (SWFs) environmental and/or economic impact on establishing sustainable solutions for MSW management. Xiao et al. (2022) evaluated the food waste management alternatives via life cycle assessment and life cycle costing analysis and found that dry anaerobic digestion with incinerated digestate is the most sustainable option from the environmental and economic aspects. Fan et al. (2018) assessed anaerobic digestion's carbon and energy emission footprint, demonstrating that microwave pre-treatment is effective for biogas production. Still, the microwave's energy consumption and carbon emission are relatively high. Colvero et al. (2020) analysed the economic viability of a shared MSW management facility and identified that anaerobic digestion is 11% more expensive than community composting. Woon and Lo (2016) developed a modified eco-efficiency indicator to compare Hong Kong's landfill and advanced incineration facilities. The authors revealed that incineration is more eco-efficient (4 times environmentally better and 15% economically better) than landfill when considering the external cost. Shah et al. (2020) reported that eco-industrial development improves the eco-efficiency of industrial waste generation and energy use by 35% and 21.4%, while industrial park level with technical efficiency equals 1.0. Chin et al. (2022) demonstrated that a 40% recycling rate has the highest eco-efficiency among other policy-targeted scenarios (5.3-33.6 times environmentally better and 10-164% economically more feasible). These studies have mostly focused on solid waste management's environmental and economic aspects and overlooked the community and social welfare, resulting in the sustainability performance of SWFs yet to be holistically analysed.

Waste management is strongly related to social and legal responsibility (Batista et al., 2021), as SWF can significantly impact the surrounding community. These impacts include noise and odour pollution, negatively affecting the communities' living conditions (de Feo et al., 2013), and potential health and safety risks for the employees working at the facility (Giusti, 2009). Adamo et al. (2022) indicated that social change is essential for sustainable development in MSW management. Public acceptance of the MSW treatment method is vital for community engagement and effective waste management (Costa et al., 2022). Knickmeyer (2020) highlighted that public participation in waste management to facilitate the circular economy model is essential for successfully implementing sustainable waste management practices. When conducting a sustainable assessment of SWFs, including social impact and the community and stakeholders' perspective deserves special attention (Taelman et al., 2020).

While the 2030 Agenda underscores the interconnectedness and indivisibility of the 3Ps dimensions when making conscious choices (UNSSC, 2017), the study to investigate the trade-off, synergies, and spin-off effect among the 3Ps on MSW management has not been explicitly studied. From a sustainability perspective, identifying the appropriate MSW treatment options remain challenging when the 3Ps dimensions are evaluated individually. Some studies investigated the impacts incurred from the 3Ps perspectives and identified the optimal MSW management option with the weighting method. Taelman et al. (2020) introduced a 3-layer operational framework for the sustainability assessment of waste management systems that aggregate the impact obtained in five protected areas. The authors highlighted that sustainability assessment has to include multidisciplinary effects (e.g., spatial differentiation) and assess with local impact assessment methods. Firmansyah et al. (2021) found that upflow anaerobic sludge bed with a trickling filter is the most sustainable on average when evaluating various sanitation concepts based on an environmental, economic, social-cultural, and technological normalised score. Prateep Na Talang and Sirivithayapakorn (2022) revealed that the MSW management scheme with a high composting rate is the most preferable under the Analytic Hierarchy Process weighting method. While previous studies have examined the sustainability of MSW performance, there is still a gap in the literature regarding integrating all 3Ps dimensions without involving the weighting method that might introduce bias to authors' preferences. Although some studies have evaluated the combined dimensions, none have provided a quantitative graphical portfolio that comprehensively and explicitly presents the 3Ps dimensions' sustainability performance of solid waste treatment simultaneously. Therefore, there is a need for further research to explore the potential benefits of integrating all 3Ps dimensions simultaneously in evaluating the sustainability of MSW performance.

Considering the abovementioned research gaps, this study aims to develop a novel graphical presentation, i.e., a 3D sustainability portfolio, that integrates the life-cycle environmental, economic, and social impacts. A graphical portfolio presentation is vital to perceive the balancing of 3Ps according to available resources without hiding the three-dimensional information. Given the heterogeneity and complexity of waste characteristics, interpreting the MSW management's sustainability with a graphical portfolio could support local authorities in treating MSW (Chew et al., 2022). Taking Malaysia as a case study, the 3D sustainability portfolio investigates the life cycle sustainability performance of various treatment options by reconciling ecological pollution, economic feasibility, and social acceptance for MSW management. The 3D portfolio, which can be adopted in multiple geographical regions, aims to provide insights into quantitative and qualitative assessments for circular MSW management. The manuscript is organised as follows: Section 2 presents the methodology and data sources, Section 3 discusses the results and analysis of the life cycle sustainability performance of various MSW treatment options in Malaysia using a 3D sustainability portfolio, and Section 4 offers a discussion of the implications of the findings for policymakers. Finally, this study presents the sustainability performance of various solid waste facilities and the sustainable treatment scenarios, which could have significant implications for policymakers in developing sustainable municipal solid waste management.

2. Materials and method

The sustainability portfolio is constructed to investigate the sustainability performance of solid waste facilities (SWFs) from the environmental, economic, and social dimensions. The overall framework is divided into five phases, evaluating the sustainability of single SWFs and integrated scenarios in the 3Ps nexus, with Malaysia as the case study (Fig. 1). Phase 1 sets the scope and boundary to evaluate the sustainability performance of SWFs. Phase 2 assesses the SWFs' 3Ps (environmental, economic, and social) impact of a single SWF. The 3Ps dimensions of a single SWF are integrated for sustainability evaluation in Phase 3, where the 3D sustainability portfolio is developed in this

## Page 3

phase. Based on Malaysia's policy targets, ten integrated SWF scenarios are generated in Phase 4. The sustainability performance of the scenarios is assessed by repeating Phases 2 and 3, visualising the 3Ps dimensions of each scenario in a 3D sustainability portfolio. Managerial implications for achieving the 2030 Agenda for Sustainable Development are recommended in Phase 5.

2.1. Phase 1: Scope and boundary definition

Malaysia, an upper-middle-income country in Southeast Asia, is selected as the case study to investigate the sustainability performance of SWFs. Malaysia has a land area of 328,550 km² and a population of 32.6 M in 2021 (Department of Statistics, 2021). Malaysians generate 1.17 kg/d on average, surpassing the global average of 0.74 kg/capita/d (JPSPN, 2013). Food waste (44.5%) is the highest composition in MSW, followed by plastic waste (Table A1 in Supplementary Information (SI)). Over 70% of the MSW are discarded in open landfills. This waste disposal crisis is faced similarly across South Asia countries, where 79% of MSW is discarded in open landfills (Kaza et al., 2018).

To provide a fair comparison, the functional unit (FU) of this study is 1 t of MSW feedstock on a wet, with the system boundary involving the operating process of SWFs (emissions released, energy consumed, and materials used) and the product substitution activity (value-added by-products generated). The system boundary and the process flow of

### Fig. 1. The overall framework to assess the sustainability of solid waste facilities in the 3Ps nexus.

### Table A1. Functional unit of MSW in South Asia.

| Functional Unit | Description |
|----------------|-------------|
| 1. Life cycle assessment | - Consumption<br>- Emission<br>- Production |
| 2a. Life cycle assessment | - Consumption<br>- Emission<br>- Production |
| 2b. Life cycle costing | - Capital<br>- Operating<br>- Revenue |
| 2c. Social life cycle assessment | - Society<br>- Worker<br>- Consumer<br>- Value-chain actor<br>- Local community |
| 3. Sustainability assessment on single solid waste facility in 3Ps nexus | - Life cycle sustainability assessment<br>- Sustainability comparative study |
| 3D sustainability portfolio | - Relative changeenv/econ/soc = \(\frac{SS_i - SS_{ref}}{SS_{ref}}\) |
| 4. Sustainability assessment on integrated solid waste scenario in 3Ps nexus | - x-axis – relative environmental score (planet)<br>- y-axis – relative economic score (prosperity)<br>- z-axis – relative social score (people) |
| 10 scenarios for assessment | - Business as usual (BAU) scenario<br>- 5 policies-targeted scenarios<br>- 4 integrated scenarios |
| 5. Policy and managerial recommendations towards the 2030 Agenda | - Management actions<br>- Policy enactment |
| 6. Transforming our world: the 2030 Agenda | - Transformative actions<br>- Transformative actions |
| 7. Transforming our world: the 2030 Agenda | - Transformative actions |
| 8. Transforming our world: the 2030 Agenda | - Transformative actions |
| 9. Transforming our world: the 2030 Agenda | - Transformative actions |
| 10. Transforming our world: the 2030 Agenda | - Transformative actions |
| 11. Transforming our world: the 2030 Agenda | - Transformative actions |
| 12. Transforming our world: the 2030 Agenda | - Transformative actions |
| 13. Transforming our world: the 2030 Agenda | - Transformative actions |
| 14. Transforming our world: the 2030 Agenda | - Transformative actions |
| 15. Transforming our world: the 2030 Agenda | - Transformative actions |
| 16. Transforming our world: the 2030 Agenda | - Transformative actions |
| 17. Transforming our world: the 2030 Agenda | - Transformative actions |
| 18. Transforming our world: the 2030 Agenda | - Transformative actions |
| 19. Transforming our world: the 2030 Agenda | - Transformative actions |
| 20. Transforming our world: the 2030 Agenda | - Transformative actions |
| 21. Transforming our world: the 2030 Agenda | - Transformative actions |
| 22. Transforming our world: the 2030 Agenda | - Transformative actions |
| 23. Transforming our world: the 2030 Agenda | - Transformative actions |
| 24. Transforming our world: the 2030 Agenda | - Transformative actions |
| 25. Transforming our world: the 2030 Agenda | - Transformative actions |
| 26. Transforming our world: the 2030 Agenda | - Transformative actions |
| 27. Transforming our world: the 2030 Agenda | - Transformative actions |
| 28. Transforming our world: the 2030 Agenda | - Transformative actions |
| 29. Transforming our world: the 2030 Agenda | - Transformative actions |
| 30. Transforming our world: the 2030 Agenda | - Transformative actions |
| 31. Transforming our world: the 2030 Agenda | - Transformative actions |
| 32. Transforming our world: the 2030 Agenda | - Transformative actions |
| 33. Transforming our world: the 2030 Agenda | - Transformative actions |
| 34. Transforming our world: the 2030 Agenda | - Transformative actions |
| 35. Transforming our world: the 2030 Agenda | - Transformative actions |
| 36. Transforming our world: the 2030 Agenda | - Transformative actions |
| 37. Transforming our world: the 2030 Agenda | - Transformative actions |
| 38. Transforming our world: the 2030 Agenda | - Transformative actions |
| 39. Transforming our world: the 2030 Agenda | - Transformative actions |
| 40. Transforming our world: the 2030 Agenda | - Transformative actions |
| 41. Transforming our world: the 2030 Agenda | - Transformative actions |
| 42. Transforming our world: the 2030 Agenda | - Transformative actions |
| 43. Transforming our world: the 2030 Agenda | - Transformative actions |
| 44. Transforming our world: the 2030 Agenda | - Transformative actions |
| 45. Transforming our world: the 2030 Agenda | - Transformative actions |
| 46. Transforming our world: the 2030 Agenda | - Transformative actions |
| 47. Transforming our world: the 2030 Agenda | - Transformative actions |
| 48. Transforming our world: the 2030 Agenda | - Transformative actions |
| 49. Transforming our world: the 2030 Agenda | - Transformative actions |
| 50. Transforming our world: the 2030 Agenda | - Transformative actions |
| 51. Transforming our world: the 2030 Agenda | - Transformative actions |
| 52. Transforming our world: the 2030 Agenda | - Transformative actions |
| 53. Transforming our world: the 2030 Agenda | - Transformative actions |
| 54. Transforming our world: the 2030 Agenda | - Transformative actions |
| 55. Transforming our world: the 2030 Agenda | - Transformative actions |
| 56. Transforming our world: the 2030 Agenda | - Transformative actions |
| 57. Transforming our world: the 2030 Agenda | - Transformative actions |
| 58. Transforming our world: the 2030 Agenda | - Transformative actions |
| 59. Transforming our world: the 2030 Agenda | - Transformative actions |
| 60. Transforming our world: the 2030 Agenda | - Transformative actions |
| 61. Transforming our world: the 2030 Agenda | - Transformative actions |
| 62. Transforming our world: the 2030 Agenda | - Transformative actions |
| 63. Transforming our world: the 2030 Agenda | - Transformative actions |
| 64. Transforming our world: the 2030 Agenda | - Transformative actions |
| 65. Transforming our world: the 2030 Agenda | - Transformative actions |
| 66. Transforming our world: the 2030 Agenda | - Transformative actions |
| 67. Transforming our world: the 2030 Agenda | - Transformative actions |
| 68. Transforming our world: the 2030 Agenda | - Transformative actions |
| 69. Transforming our world: the 2030 Agenda | - Transformative actions |
| 70. Transforming our world: the 2030 Agenda | - Transformative actions |
| 71. Transforming our world: the 2030 Agenda | - Transformative actions |
| 72. Transforming our world: the 2030 Agenda | - Transformative actions |
| 73. Transforming our world: the 2030 Agenda | - Transformative actions |
| 74. Transforming our world: the 2030 Agenda | - Transformative actions |
| 75. Transforming our world: the 2030 Agenda | - Transformative actions |
| 76. Transforming our world: the 2030 Agenda | - Transformative actions |
| 77. Transforming our world: the 2030 Agenda | - Transformative actions |
| 78. Transforming our world: the 2030 Agenda | - Transformative actions |
| 79. Transforming our world: the 2030 Agenda | - Transformative actions |
| 80. Transforming our

## Page 4

Table 1
Stakeholder categories and the inventory indicators for social impact assessment.

| Stakeholder categories | Inventory indicator | Reference |
|------------------------|----------------------|-----------|
| Workers                | Occupational health and safety | Alidoosti et al. (2021) Costa et al. (2022) Ibáñez-Forés et al. (2019) |
| Local community         | Job opportunities creation | Alidoosti et al. (2021) Costa et al. (2022) |
| Society                | Potential contribution to economic development | Costa et al. (2022) |
| Consumers              | Public acceptance of the waste facility | Alidoosti et al. (2021) Costa et al. (2022) Ibáñez-Forés et al. (2019) |
| Value chain            | Public acceptance of value-added by-product(s) generated from waste facility | Alidoosti et al. (2021) Ibáñez-Forés et al. (2019) |
|                        | Financial/incentive that is worth support | |
|                        | Readiness of strategic action plans toward implementation | Alidoosti et al. (2021) Costa et al. (2022) Ibáñez-Forés et al. (2019) |
|                        | Technology and technical skills availability | Alidoosti et al. (2021) Costa et al. (2022) |

SWFs are referred to Chin et al. (2022). The SWF includes open landfill (OL), sanitary landfill (SL), tunnel composting, anaerobic digestion (AD), incineration, and a single-stream mechanical material recovery facility (MRF). The SWFs' description is summarised in Table A2 in the SI. These SWFs are operated for 30 y. As the government recommends that the SWFs be integrated and centralised, the transportation boundary for different MSW disposal and treatment is assumed to be similar and negligible due to the small geographical area of Malaysia (Lin et al., 2022).

2.2. Phase 2: 3Ps (planet, prosperity, people) impact assessments on single SWF

The impact assessment for the 3Ps, namely planet, prosperity, and people, shares the common trunk of the ISO 14040 – life cycle framework, which is conducted in four stages: goal and scope definition, inventory analysis, impact assessment, and interpretation. The goal and scope definitions for all three dimensions are identical. They aim to determine the impacts incurred by the SWF in their respective dimensions within the scope and boundary set in Section 2.1.

2.2.1. Phase 2a: Assessment on “planet” – life cycle assessment

The environmental impact of the single SWF is evaluated through the LCA methodology – ISO 14040/44. The data inventories are retrieved from the Malaysia Solid Waste Management reports, such as the JPSPN (2013) and PEMANDU (2015), localised data from peer-reviewed journal articles, and Ecoinvent 3.8 database. The data inventories include material and energy consumption, air and water emissions and their composition, and the output quantity of the value-added by-product. Methane generation from OL and SL and CO₂ emissions from incineration are calculated following the 2006 Intergovernmental Panel on Climate Change (IPCC) Guidelines (IPCC, 2006) and its 2019 Refinement (IPCC, 2019). The environmental data per FU are compiled in Table A3 in the SI. The data inventories per FU are assessed by adopting the ReCiPe 2016 method, a widely applied environmental assessment method (Mulya et al., 2022), to characterise the environmental inventories based on respective impact categories using the characterisation factor (Huijbregts et al., 2016). To obtain the environmental score for constructing the 3D sustainability portfolio in Phase 3, the results for each impact category are further normalised and multiplied by the weighting score set in ReCiPe (2016) model. SimaPro 9.2 is used to simulate the environmental life-cycle model. The environmental score is calculated using Eqs. (1)–(5), deduced from the midpoint, endpoint, normalisation, to the single score. Section A.2.2 in the SI shows detailed descriptions regarding the calculation.

Characterise emissions substances to midpoint impact category:

\[
y_m = \sum_x (a_x \times CF_{m,x})
\]  

(1)

Convert the midpoint impact category to endpoint:

| Scenario | Solid waste facility (%) | Policy/target involved |
|----------|----------------------------|----------------------|
|          | OL SL Tunnel Composting AD Incineration MRF | |
| S1 71.5 10 1 | – – 17.5 | – – 80% sanitary landfill under Green Technology Master Plan Malaysia 2017–2030 |
| S2 1.5 80 1 | – – 17.5 | – – 3 WtE thermal plants under Green Technology Master Plan Malaysia 2017–2030 |
| S3 63.8 10 1 | – 7.7 17.5 | – – Zero open landfill (Azman, 2020) |
| S4 – 38 22.25 | 22.25 – 17.5 | – – Zero food waste to landfill (Sri Priya, 2020) |
| S5 – 15.5 22.25 | 22.25 – 40 | – – Zero open landfill |
| S6 – 5 22.25 | 22.25 10.5 | – – 40% recycling rate in 12th Malaysia Plan 2021–2025 |
| S6 – 5 22.25 | 22.25 10.5 | – – Zero open landfill |
| S6 – 5 22.25 | 22.25 10.5 | – – Zero food waste to landfill |
| S6 – 5 22.25 | 22.25 10.5 | – – 40% recycling rate in 12th Malaysia Plan 2021–2025 |
| S6 – 5 22.25 | 22.25 10.5 | – – 95% integrated facilities, 5% sanitary landfill in 12th Malaysia Plan 2021–2025 |
| S7 – 55 5 | – – 40 | – – Zero open landfill |
| S8 – 55 5 | – 22.5 17.5 | – – Zero open landfill |
| S9 – 5 – 44.5 33 | 17.5 – 17.5 | – – Zero open landfill |
| S10 – 2 1 | – 79.5 17.5 | – – 5% sanitary landfill, 95% integrated facilities in 12th Malaysia Plan 2021–2025 |
| S10 – 2 1 | – 79.5 17.5 | – – Zero open landfill |

Note: OL – open landfill, SL – sanitary landfill, AD – anaerobic digestion, MRF – material recovery facility, "–" indicates not applicable.

## Page 5

Table 3  
Environmental, economic, and social impact results for different single solid waste facilities (per tonne of waste feedstock).

| Indicator    | Unit    | Waste treatment facility |    |    |    |    |    |
|----------------|---------|-------------------------|-----|-----|-----|-----|-----|
|                |         | OL                      | SL  | Composting | AD | Incineration | Mechanical MRF |
| Environmental (Planet) |    |                         |     |     |     |     |     |
| Global warming    | kg CO<sub>2</sub>-eq | 601.8 | 353.89 | 63.33 | 84.36 | -134.23 | -1689.19 |
| Fine particulate matter formation | kg PM<sub>2.5</sub>-eq | 0.04 | -0.02 | 0.25 | -0.05 | -0.56 | -2.59 |
| Human carcinogenic toxicity | kg 1,4-DCB | 0.001 | -0.65 | 1.91 | -0.65 | -7.48 | -108.97 |
| Human non-carcinogenic toxicity | kg 1,4-DCB | 1.17 | -5.3 | 9.07 | -7.63 | -87.68 | -590.1 |
| Terrestrial acidification | kg SO<sub>2</sub>-eq | 0.34 | 0.15 | 0.98 | -0.07 | -0.77 | -6.01 |
| Freshwater eutrophication | kg P-eq | 0 | -0.01 | 0.02 | -0.01 | -0.09 | -0.26 |
| Marine ecotoxicity | kg 1,4-DCB | 0.05 | -0.29 | 0.58 | -0.38 | -4.35 | -33.17 |
| Fossil resource scarcity | kg oil-eq | 0 | -6.08 | 21.06 | -6.0 | -68.95 | -798.61 |
| Environmental score |         | 10.85 | 5.80 | 4.09 | 0.85 | -9.26 | -67.70 |
| Economic (Prosperity) |    |     |     |     |     |     |     |
| Capital cost    | MYR    | 0.06 | 12.83 | 20.78 | 38.26 | 87.27 | 41.17 |
| Operating cost    | MYR    | 38.90 | 288.00 | 74.74 | 70.00 | 102.00 | 85.00 |
| Revenue    | MYR    | 0.00 | 6.83 | 0.45 | 25.37 | 81.30 | 343.69 |
| Economic score    |         | 0 | 0.0227 | 0.0047 | 0.2344 | 0.4295 | 2.7240 |
| Social (People)    |    |     |     |     |     |     |     |
| Occupational health and safety | 0.0775 | 0.139 | 0.245 | 0.193 | 0.147 | 0.198 |
| Job opportunities creation | 0.0988 | 0.159 | 0.181 | 0.162 | 0.193 | 0.207 |
| Public acceptance of the waste facility | 0.0881 | 0.139 | 0.202 | 0.181 | 0.142 | 0.249 |
| Public acceptance of value-added by-products(s) | 0.0784 | 0.120 | 0.212 | 0.194 | 0.168 | 0.228 |
| Financial/incentive that is worth support | 0.0795 | 0.141 | 0.186 | 0.205 | 0.180 | 0.208 |
| Readiness of strategic action plans towards | 0.138 | 0.204 | 0.183 | 0.149 | 0.153 | 0.173 |
| Technology and technical skills availability | 0.165 | 0.176 | 0.191 | 0.157 | 0.144 | 0.167 |
| Potential contribution to economic development | 0.0839 | 0.120 | 0.172 | 0.209 | 0.215 | 0.201 |
| Social score    |         | 0.103 | 0.150 | 0.196 | 0.181 | 0.167 | 0.202 |

Note: The colour cells for all single scores indicate the ranking of the SWF in each dimension. The darkest green represents the best, while the darkest red represents the worst. For environmental impact, negative value implies the environmental savings while positive value implies the burdens. OL: open landfill, SL: sanitary landfill, AD: anaerobic digestion, MRF: material recovery facility.

\[y_e = \sum_m (y_m \times F_{M \rightarrow E_m})\]

(2)

Normalise the magnitude of each impact category for single score calculation:

\[z_e = y_e \times N_e\]

(3)

Calculate the environmental single score of each impact category and their total single score:

\[SS_e = z_e \times W_e\]

(4)

\[SS_{env} = \sum_e SS_e\]

(5)

where \( y \) is the extent of the impact, \( m \) is the midpoint impact category, \( e \) is the area of protection in the environmental dimension (i.e., human health, ecosystems, and resources), \( x \) is the emission substance, \( a \) is the amount of emission substance, \( CF_m \) is the midpoint characterisation factor, \( F_{M \rightarrow E} \) is the midpoint-to-endpoint conversion factor, \( z_e \) is the normalised impact value, \( N_e \) is the normalisation factor for respective area of protection, \( SS_e \) is the single score in the respective area of protection, \( W_e \) is the weighting factor for respective area of protection, \( SS_{env} \) is the environmental score obtained for the construction of sustainability portfolio.

2.2.2. Phase 2b: Assessment on “prosperity” – life cycle costing

The economic impact of a single SWF is analysed through the life cycle costing. The costing data inventories are sourced from Malaysia Solid Waste Management’s reports, such as PEMANDU (2015), and localised data from peer-reviewed journal articles. These include the capital cost, operating expenditure, and revenue from SWFs. The capital cost is annualised with a 4% discount rate, discounted to 2021, as displayed in Eq (6).

\[EAC = P \left[ \frac{i(1 + i)^n}{(1 + i)^n - 1} \right]\]

(6)

where \( EAC \) is the equivalent annual cost (MYR/y), \( P \) is the present value for the capital cost (MYR), \( i \) is the discount rate (%), and \( n \) is the life span of SWF (y).

The bioelectricity tariff is assumed to be at the same fare as the industrial electricity from the national grid (i.e., 0.218 MYR/kWh). The incentive for bioelectricity is not considered in this study as it could fluctuate from time to time, depending on the generation capacity. The economic data for this study, referred to as the FU, is tabulated in Table A.8. The economic data is then assessed using the benefit-cost ratio (BCR) to identify the economic potential of each SWF (Eq. (7)). The SWF is cost-effective if the BCR equals or exceeds 1.0.

\[SS_{econ} = \sum Rev_i / \sum (Cap_i + Op_i)\]

(7)

where \( SS_{econ} \) is the economic score obtained for the construction of the sustainability portfolio, \( Rev \) is the revenue gained from the value-added product (MYR), \( Cap \) is the capital cost (MYR), \( Op \) is the operational cost (MYR), \( i \) is the studied SWF.

2.2.3. Phase 2c: Assessment on “people” – social life cycle assessment

The social impact assessment is based on the UNE’s social life cycle assessment guideline (UNEP, 2020). Social indicators are assessed and identified based on five stakeholder categories: workers, consumers, the local community, society, and value chain actors. These social indicators (Table 1) are designed by referring to the relevant peer-reviewed literature and consulting waste experts.

A key important survey is conducted to obtain the social perception of SWFs. The informants are selected based on purposive sampling to maximise the survey’s effectiveness. Only Malaysian waste researchers and industry players are chosen as these informants are experienced and knowledgeable on Malaysia’s MSW condition. A questionnaire with four

## Page 6

parts: 1) personal information, 2) evaluation of waste treatment knowledge, 3) social feedback for different waste facilities under the given indicator, and 4) importance of the social inventory indicator, is distributed to the informants (Section A.4.1). Questionnaires with incorrect answers in Part 2, such as selecting the avoided product that is not generated from the specific SWF, or those that did not choose the specific avoided product that is generated from the respective SWF, are omitted. The qualitative responses are converted to a quantitative matrix by applying a Multi-criteria decision-making (MCDM) tool, i.e., the Bayesian Best-Worst Method (BWM). Thirty responses from academic researchers, government, and industry players (Table A.9) are finalised for the social study. The number of responses is sufficient for a group MCDM study to represent the public's perception, as MCDM does not rely on statistical inference (Munim et al., 2022). By aggregating the multiple preferences using a probabilistic distribution model, the Bayesian BWM applies only the best and worst criteria for pairwise comparison from a group of decision-makers. Bayesian BWM offers a final aggregated weight after the computation, which quantitatively represents the social impact. The overall process for Bayesian BWM is summarised in Fig. 2.

The Bayesian BWM is first applied and repeated to find the aggregated weight of the SWFs in each social indicator. A similar method is used to obtain the aggregated weight of the social indicators, where the sum of their multiplication is the final social score of the particular SWF. The equations to obtain the final social score are shown in Eqs. 8-12. Section A.4.2 provides the detailed processes for conducting the Bayesian BWM.

Compare the informant's decision on the best facility over other facilities:

\[
A_B = (a_{B1}, a_{B2}, \ldots, a_{Bj}) \tag{8}
\]

Compare the other facilities over the informant's decision on the worst facility:

\[
A_W = (a_{1W}, a_{2W}, \ldots, a_{jW})^T \tag{9}
\]

Minimise optimal weights by computing the maximum absolute differences, where the sum of the weights must equal 1 considering non-negative weightings:

\[
\min_{\lambda} \left\{ \left| \frac{w_B^j}{w_j^B} - a_{Bj} \right|, \left| \frac{w_j^B}{w_W^B} - a_{jW} \right| \right\} s.t. \sum_j w_j^B = 1, w_j^B \geq 0, \text{ for all } j \tag{10}
\]

Aggregate optimal weight of all the respondents using the probabilistic distribution model:

\[
A_B^j | w^B \sim \text{multinomial} \left( \frac{1}{w^B} \right), \forall k = 1, 2, \ldots, K
\]

\[
A_W^j | w^B \sim \text{multinomial} (w^B), \forall k = 1, 2, \ldots, K
\]

\[
w^B | w^{agg} \sim \text{Dir}(\gamma \times w^{agg}), \forall k = 1, 2, \ldots, K
\]

\[
\gamma \sim \text{gamma}(0.1, 0.1)
\]

\[
w^{agg} \sim \text{Dir}(1) \tag{11}
\]

Calculate the final social single score by multiplying the weight of the studies SWFs in each social indicator and the weight of the social indicators:

\[
SS_{soc} = \sum (w_i^{agg} \times w_j^{agg}) \tag{12}
\]

where \( a = \text{pairwise comparison}, B = \text{best facility}, W = \text{worst facility}, j = \text{the six studied SWFs}, w^B = \text{optimal weight for } k \text{ respondents}, w^{agg} = \text{average of final aggregated weight}, SS_{soc} = \text{social score obtained for the construction of the sustainability portfolio}, i = \text{investigated social indicator.} \)

After obtaining the final aggregated weighting, a consistency check and credal ranking test are done to verify the consistency of the comparison for each decision-maker and to determine the confidence of the consistency of group weight (Mohammadi and Rezaei, 2020). All the comparison consistency levels are less than the associated threshold (i.e., 0.3044), which is an acceptable value reported by Liang et al. (2020). The visualisation for credal ranking can be found in Figs. A.4 and A.5 in the SI.

2.3. Phase 3: Sustainability assessment on single SWF in 3Ps nexus - life cycle sustainability assessment

A 3D sustainability portfolio is constructed to interlink the SWF's environmental, economic, and social impacts identified in Phase 2 as described in Section 2.2. This portfolio supports adjusting the sustainability dimensions and reconciling the environmental, economic, and social impacts according to national's demands. The sustainability outcomes represented in the portfolio are the relative changes between the SWFs and the business-as-usual (BAU) SWF, i.e., the open landfill (Eqs. 13-15). The x-axis represents the results of the relative change in the environmental dimension, the y-axis represents the relative change in the economic dimension, and the z-axis represents the relative change in the social dimension. The sustainability ranking of SWFs is the trade-off effect among the environmental, economic, and social dimensions.

\[
\text{Relative change}_{x-axis} = \frac{SS_{env,i} - SS_{env,ref}}{SS_{env,ref}} \tag{13}
\]

\[
\text{Relative change}_{y-axis} = \frac{SS_{econ,i} - SS_{econ,ref}}{SS_{econ,ref}} \tag{14}
\]

\[
\text{Relative change}_{z-axis} = \frac{SS_{soc,i} - SS_{soc,ref}}{SS_{soc,ref}} \tag{15}
\]

Fig. 2. Summary diagram of the overall process of performing Bayesian BWM (Best-Worst Method) in this study.

## Page 7

where SS denotes the single score (unit: Pt or point) for the environmental dimension (env), economic dimension (econ), or social dimension (soc), \(i\) represents SWF selection, and \(ref\) represents the BAU (i.e., OL - Open landfill).

2.4. Phase 4: Sustainability assessment on integrated SWF scenario in 3Ps nexus

A resilient MSW treatment involves a combination of different SWFs to treat the heterogenous MSW (Mulya et al., 2022). Scenario analysis is conducted by having the first scenario as the BAU case, while additional nine scenarios are generated based on the national's MSW policy and global zero-landfill targets (Table 2). These targets include the 40% recycling rate target and 95% integrated facility target proposed in the Twelfth Malaysia Plan (2020–2025) (EPU, 2021), the 80% SL target, and three waste-to-energy thermal facility implementation targets introduced in the Green Technology Master Plan (2017–2030) (KeTTHA, 2017), zero open landfill, and zero food waste to landfill. Each scenario involves at least one of the mentioned targets. The detailed calculation of the waste diversion to various SWFs for the scenarios can be found in Section A.5.1.

With a similar functional unit and system boundary, Phases 2: 3Ps impact assessment and Phase 3: Sustainable assessment (Sections 2.2 and 2.3) are repeated to find the sustainability performance of integrated SWF scenarios by replacing the single SWF with the nine proposed waste treatment scenarios and BAU.

2.5. Phase 5: Policy and managerial recommendations toward the 2030 Agenda

Based on the analyses conducted in Phase 4 (Section 2.4), managerial action plans for policy enactment are provided. Recommendations are provided by aligning against the 3Ps dimensions, ensuring all 3Ps dimensions are attended to achieve the 2030 Agenda that highlights the interconnectedness of the 3Ps.

3. Results and discussion

3.1. 3Ps (planet, prosperity, people) assessment for a single solid waste facility

The impact assessment results for the 3Ps assessment are tabulated in Table 3. A negative sign under the environmental dimension indicates environmental benefits, while a positive sign implies environmental burdens. The higher value indicates a more significant effect. For the environmental dimension, mechanical material recovery facility (MRF) ranks the best, followed by incineration, anaerobic digestion (AD), tunnel composting, sanitary landfill (SL), and open landfill (OL). OL has the most adverse environmental score due to the effect of global warming incurred by uncontrolled landfill gas emissions during waste decomposition, which comprises around 45–60% of methane and 40–55% of carbon dioxide (Srivastava and Chakma, 2022). Despite incurring environmental burdens in many impact categories due to high electricity consumption, tunnel composting is 30% more environmentally friendly than sanitary landfill. The extent of environmental burdens for tunnel composting over SL is insignificant (0.03–27.14 kg of emissions-equivalent) in all impact categories compared to the global warming category, which has a greater magnitude of environmental burden (290.56 kg CO₂-eq) for SL over tunnel composting. The high environmental burden of SL is due to the fugitive landfill gas released from the facility during the waste decomposition. Lu et al. (2020) found a similar outcome where tunnel composting has a higher environmental burden in all impact categories besides global warming. The authors justified that the leachate collection system in SL reduces the impacts on eutrophication and acidification potential. The adverse impacts incurred by tunnel composting are due to the extensive electricity consumption (87.5% of global warming impact).

Among the six studied solid waste facilities (SWFs), only MRF and incineration present the environmental benefits outcome across all impact categories. The environmental benefits of both SWFs are due to the value-added by-products generated during the waste treatment process, creating the environmental saving effect. MRF has greater environmental benefits (−67.70 Pt) than incineration (−9.26 Pt), implying that MRF is most preferred for solid waste treatment. According to research conducted by Turner et al. (2015), most recyclables have a negative value of net GHG emissions compared to the positive value of gross GHG emissions. This suggests the existence of an environmentally avoided effect, which results from the substitution of primary material production with recycled by-products. For instance, mixed papers offer 21% higher environmental benefits than their gross emissions, while mixed plastics offer four times the avoided effects. The study demonstrated that the environmental benefits of recycled materials outweigh the environmental burdens incurred by the material recovery process, demonstrating the importance of incorporating recycling into waste management strategies.

Dong et al. (2018) discovered that incineration theoretically causes environmental burdens due to its direct emissions. However, their research indicated that the environmental impacts of commercial incineration were significantly lower than the theoretical environmental burdens, with a decrease in direct emissions resulting in at least a threefold reduction in theoretical burdens. In the present study, the incineration process is commercially operated, and the flue gas emissions from the plant conform to the ambient air quality limits set by the Malaysian government. The well-controlled quality of flue gas emissions minimises the environmental burdens associated with incineration. It is assumed that the MSWs treated in incineration undergo complete combustion, resulting in the use of all the potential energy generated from the waste to operate the boiler and turbine. The electricity generated from incineration is utilised to replace electricity generated from fossil fuels, such as coal and natural gas, which currently account for 83% of the Malaysian electricity generation mix. The environmental benefits contributed by electricity recovery (−13.6 Pt) are 4.18 times higher than the environmental burdens from the flue gas emissions and energy consumption (4.3 Pt), leading to net environmental impacts in which the environmental impacts of the incineration shift to an environmental saving effect.

The best-to-worst ranking of economic impacts for the SWF follows the order of MRF, incineration, AD, SL, tunnel composting, and OL. The ranking differs from Babalola (2020), which found that landfill has the lowest benefit-cost ratio (BCR), followed by incineration, composting, and anaerobic digestion. The difference is caused by the distinctive cost component and location studied in both projects. The costs included in this study are the capital and operational expenses of SWFs operating in Malaysia. At the same time, Babalola (2020) considered the cost of energy, operational and maintenance, environmental constraints, and disamenity for the cost analysis of SWFs operating in Japan. Sharma and Chandel (2021) compared their findings with other literature and claimed that comparing the financial results is inappropriate as several factors, such as labour cost, price of manufacturing materials, and high-cost technology, might affect the cost. In this study, OL has the least economic benefits among all the SWFs, although OL has the lowest expenditure. The low expenditure does not raise the financial advantages as OL does not generate any revenue on waste disposal. MRF has the greatest economic benefits, although the capital and operating costs are +32% and +16.5% higher than tunnel composting and AD. High revenue is the major contributor to the economic benefits of MRF. MRF is the only cost-effective SWF among all with a BCR >1.0. The findings demonstrate that revenue plays a significant role in manifesting the economic advantages of a specific SWF. With increased revenue generation, SWF could reduce their future financial risk potential, ensuring cost-effectiveness throughout its operating period.

## Page 8

The best-to-worst ranking of social impact for the SWF is MRF, composting, AD, incineration, SL, and OL. OL has the least social score. Most social indicators for OL are not accepted except for the availability of technology and technical skills. The low social acceptance is due to the adverse environmental effect which causes air pollution, such as foul odour and smoke emission, affecting the living condition and health of the community (Bermana, 2019). MRF has the highest social acceptance, contributed by the highest social score in most indicators except readiness for strategic action plans and availability of technology and technical skills. The first MRF was introduced to Malaysia in 2012 (Lee, 2012), which is relatively emerging compared to OL and SL. The relevant policies for MSW often propose strategic action plans on community recycling but rarely strategise action plans on technology selection. Tunnel composting has the highest occupational health and safety score, indicating that composting is relatively safer than other SWFs. From the human health perspective, the toxic gases and leachate generated in tunnel composting are controlled (Lu et al., 2020), while from the safety standpoint, composting consists of lesser machinery and combustion elements than other SWFs, such as incineration and MRF.

3.2. Sustainability assessment on single SWF in 3Ps nexus

Fig. 3 presents the sustainability performance of the single SWF, which can be ranked from best to worst as MRF, incineration, AD, tunnel composting, SL, and OL. MRF is the most sustainable facility, with the most significant environmental, economic, and social acceptance. OL, as the BAU for comparison of various SWFs, is not sustainable as it has the least benefit in all 3Ps dimensions among the SWFs. Although tunnel composting (0.0047 Pt/t waste feedstock) has lesser economic benefits than SL (−79%), its environmental and social acceptance are more significant, with 0.62 Pt/t waste feedstock and 0.9 Pt/t waste feedstock, respectively, resulting in a better sustainability performance of tunnel composting than SL. The low economic benefit of tunnel composting is caused by the low compost yield, resulting in less revenue gained (0.45 MYR/t waste feedstock) from the compost. Composting has the second-highest social score, with only 5% different from the highest social score in MRF, improving the overall sustainability performance of composting. The significant social acceptance is due to exceptional occupational health and safety performance (Table 3).

Incineration, which is more sustainable than AD, has a lower social acceptance (−18.4%) but higher benefits on environmental (+106%) and economic (+87%) than AD. The significant environmental and economic benefits of incineration are due to the higher electricity generation than AD in treating 1 t of waste feedstock. The generated electricity is used to displace grid electricity, which relies on 83% of coal and natural gas (Energy Commission, 2021). The environmental and economic benefits of incineration echo Aleisa and Al-Jarallah (2018), but the social acceptance of incineration is contradicted. The literature discussed that incineration is most socially acceptable in terms of odour, mortality, and safety in Kuwait, which score the highest among all the indicators and all the SWFs. The contrasting results could be due to several factors, such as the difference in indicators considered in social assessment and the maturity of incineration implementation in both regions.

Tunnel composting and AD have significant social acceptance but relatively low environmental and economic benefits, resulting in lower sustainability than incineration. Both facilities are readily applicable, the technical skills are available, and the public is willing to accept both waste treatment facilities. The willingness of the public to accept the operation of composting and AD in treating MSW is likely due to the lower health impact for the local community than other SWFs such as open landfill and incineration. Prateep Na Talang and Sirivithayapakorn (2022) supported that the social impact of composting-MSW management schemes is the lowest since this scheme involves fewer landfill sites and incineration constructions, which require repurposing of agriculture and housing development land, affecting food security and economic livelihoods. The Malaysian Solid Waste and Public Cleansing Management Corporation has taken the initiative to set up composters and anaerobic digesters in cafeterias and industrial parks (SWCorp, 2017). The environmental impact of tunnel composting and AD is not guaranteed as the environmental performance is hindered by fugitive gases, extensive electricity consumption, and low by-product yields, such as electricity and compost, which also lead to low economic benefits.

3.3. Sustainability assessment on integrated solid waste facility scenarios in 3Ps nexus

Fig. 4 illustrates the sustainability performance of 10 integrated SWF scenarios in the 3D sustainability portfolio. It should be noted that the positive axes in the sustainability portfolio represent the beneficial impact of the integrated SWF scenarios relative to the business-as-usual (BAU) scenario (i.e., S1), while the negative axes represent inferior performance compared to the BAU scenario. Based on Fig. 4, S5 (15.5% SL, 22.25% Comp, 22.25% AD, 40% Rcy), S6 (5% SL, 22.25% Comp, 22.25% AD, 10.5% Icn, 40% Rcy), and S7 (55% SL, 5% Comp, 40% Rcy) are more sustainable than BAU as shown by the higher indicators (+1.1–33 times) in the environmental, economic, and social impacts. Other scenarios, i.e., S2, S3, S4, S8, S9, and S10, although more environmentally and socially sustainable than S1 BAU, are not cost-effective (−11% to −45%). The cost-ineffective circumstance in these six scenarios is due to lesser MSW diversion to MRF, limiting the cost-effectiveness effect of MRF in treating MSW. Integrated SWM scenarios with higher recycling rates, such as those with 70% recycling and composting, are +17% more economically viable than those with lower recycling rates, such as scenarios with 40% recycling and composting. This finding aligns with Paes et al. (2020), who reported that integrated SWM scenarios with higher recycling rates have a higher economic performance.

Comparing the more acceptable scenarios of S5, S6, and S7, S7 is the least sustainable scenario. Although the economic benefit of S7 is 1.8–3.6 times higher than S5 and S6, its environmental and social impacts are the lowest. The unfavourable performance is due to the high waste volume diverted to SLs in S7. This consequence is similar to the BAU case in Prateep Na Talang and Sirivithayapakorn (2022), which diverted approximately 60% of MSW to landfills, resulting in the highest adverse impacts in the environmental, economic, and social dimensions.

## Page 9

Unlike the previous study, the economic benefit in S7 is higher than in S5 and S6 due to the electricity generated from SL, which cannot receive a similar benefit from composting. Yet, the treatment process of SL, particularly the fugitive landfill gas emissions, incurs high environmental and social burdens (second least sustainable SWF, Fig. 3), leading the overall integrated SWF scenario less sustainable than S5 and S6.

S5 is the most sustainable integrated SWF scenario; although the economic benefit in S5 is one-fold higher than S6, the environmental and social impacts are lower. The difference in the economic impact between S5 and S6 is more significant (+100%) compared to the respective differences in the environmental (−3%) and social dimensions (−4%). S5 and S6 have significantly high social acceptance (+5–50%) among all integrated SWF scenarios as the top 3 social acceptance SWFs, namely MRF, composting, and AD, account for 84.5% in S5 and 74% in S6. These three SWFs have relatively high occupational safety, technology availability, and public acceptance. Tulokhonova and Ulianova (2013) observed that waste management scenarios integrating recycling and biological treatment are the most desirable in social impacts, such as odour and risk perception, compared to the BAU and recycling scenarios.

The significant difference in the economic impact between S5 and S6 is due to the capital expenditure for incineration in S6, which treats 10.5% of MSW. Although incineration performs more environmentally and socially sustainable than SL, diverting only 10.5% of MSW from SL to incineration in S6 increases the total cost of the integrated SWF scenario by 14%. The cost increment is due to more expenditure on constructing incineration to accommodate 10.5% of MSW. Aleisa and Al-Jarallah (2018) found that greater MSW treated in incineration does not always encounter a lower economic impact. The authors reported that increasing 34.6% of MSW diversion to incineration could save 4% of the cost per t of MSW.

4. Policy and managerial implications towards the 2030 Agenda

Fig. 5 depicts the managerial implications and recommendations to achieve the SDGs with the interconnection of the 3Ps (planet, prosperity, people). Implementing MRF, composting, and AD is the most sustainable scenario for MSW treatment (S5 and S6). The scenario analysis in Section 3.2 shows that S5, which proposes the disposal of 15.5% of MSW in SLs with the remaining waste treated in composting, AD, and MRF, is more sustainable than a similar case (S6) where only 5% of MSW disposal at SLs, but 10.5% treats in incineration. The suggested implementation is in line with Hoy et al. (2022), who recommended that the Malaysian government emphasises AD and composting.

Composting and AD require the community to conduct proper waste

Fig. 4. Sustainability performance of the ten studied integrated SWF scenarios in 3D sustainability portfolio relative to the BAU scenario (OL: open landfill, SL: sanitary landfill, Comp: composting, AD: anaerobic digestion, Icn: incineration, Rcy: recycling). The values for 3Ps labelled in the 3D portfolio are indicated as (x, y, z), representing the relative single score for (environmental, economic, social). Note: the positive axes represent the beneficial impact relative to the business-as-usual (BAU) scenario, while the negative axes represent unfavourable performance compared to the BAU scenario.

## Page 10

segregation at the source before sending for treatment, as they can only optimally treat organic wastes. In September 2015, the Malaysian government launched the Separation at Source Initiative under the Solid Waste and Public Cleanliness Management Act (2007) (Act 672). Malaysians still resist practising waste segregation at the source, although most know the importance of the initiative (The Star, 2022). This dilemma is due to the deficiency of civic responsibility to manage MSW on their own, where local authorities are the ones who should be responsible for handling the MSW generated (Razali et al., 2020). Additional stringent legislation enforcement from the government is mandatory to compel the nations to perform waste segregation at source, to enforce further the change of behaviour for waste segregation at source for the country's citizens. The legislation enforcement can be executed by coupling with the implementation of optical sorting bags to facilitate waste segregation, as proposed by Woon et al. (2021). This execution could reduce the municipality's costs on waste management with the introduction of Pay-as-You-Throw (PAYT). The discarded waste could be reduced by requiring the public to dispose of MSW of different characteristics into specified garbage bags sold by the local authorities. 

Connecticut Department of Energy and Environmental Protection (2021) reported that implementing PAYT results in an average of 40-55% waste reduction per person in Connecticut. It has saved USD 7 M in waste management costs since 1992.

Changing the public attitude by promoting community acceptance and engagement in MSW management is essential to developing sustainable MSW management. Empowering consumers and providing the community with earning or cost-saving opportunities would attract the public's interest in supporting the circularity of waste products and the proposed solid waste facilities (SWFs) (Section 3.1). The local authorities could initiate a compost "buy-back mechanism" for the household to enhance participation in community composting. Quality composts produced by the household are bought to replace the chemical fertiliser used for landscape fertilisation. Guidance should be given to the household to make quality compost, and minimum compost quality analyses could be conducted (Fan et al., 2016) by enterprises to enhance confidence in home-based compost. For recycling, business merchants could also launch the "take-back mechanism", giving rebates on service or product purchases by trade-in with recyclables, such as the "Buyback & Resell" program launched by IKEA in the US (Duffy, 2021). In Australia, the "Container Deposit Scheme (CDS)" was first implemented in South Australia in 1977, and over 40,000 tonnes of drinking containers are returned for refund and recycling each year (SA EPA, 2022). Other states and territories in Australia followed suit and introduced various versions of the CDS according to their local situations. According to the National Waste Report 2020 (Pickin et al., 2020), the recycling rate for containers in Australia increased from 35% in 2017 to 56% in 2018 after two states and territories in Australia introduced their CDS. This case study serves as a benchmark for the practicality of implementing a similar mechanism, which has been highly successful in facilitating the recycling rate. The government can issue a green certification and provide subsidies for high-durability and reusability products to encourage producers to produce sustainable products.

Integrated SWF scenarios S1-S4 and S8-S10 have a higher environmental burden (−69% to −97%) than the three sustainable scenarios, i.e., S5, S6, and S7 (Fig. 4). The unfavourable environmental outcomes in S2, S4, and S8 are due to the high diversion of waste to SL (38-80%) and tunnel composting (22.25%). The primary technology issue affecting SL's environmental performance is the landfill gas conversion system, which only converts 3% of landfill gas to electricity. Lin et al. (2022) reported that 40% of electricity generated from landfill gas could outweigh the total environmental burdens incurred by SL. The SL owner should improve the current 3% landfill gas conversion by enhancing the landfill gas collection rate and improving gas turbine efficiency. One potential way to address the technology issue is by implementing the Clean Development Mechanism (CDM) project, which involves technology transfer by introducing advanced technical skills and sophisticated technologies from developed countries and carbon trading in return (Lim and Lam, 2014). Technology improvement for tunnel composting in minimising electricity consumption is recommended to reduce the environmental impact. Some companies claimed that their tunnel composter requires minimal power consumption during operation, such as Eggersmann Anlagenbau GmbH (2022) in Germany and Sutco UK Ltd. (2022). The improvement of the compost yield could also advocate the tunnel composting becoming a cost-effective SWF. As tunnel composting has the highest social acceptance, these related issues should be tackled to enhance economic and environmental feasibility.

Implementing the enhanced technology and skills requires financial aid. The budgetary assets and funding shortfall have prohibited the introduction of the new MSW treatment technology (Mallak et al., 2016). Fig. 4 shows that most integrated SWF scenarios are not cost-effective except for those with 40% MRF (i.e., S5, S6, and S7). Applying enhanced technology and skills could increase revenue, such as high-quality compost production from composting and electricity generation from SL, resulting in a higher economic score. Ooi et al. (2021) suggested that simplifying the regulatory process and providing financial aid could promote collaboration between the government's cooperation with private entities. This study's key informants' survey endorses that the government should harness potential financing instruments and funds for green technology development to private entities and waste treatment stakeholders. The financing support could initiate the private entities to actively collect the desired waste from the public to run their business. The government is urged to incentivise enterprises to produce value-added by-products and simulate the market supply-and-demand chains for the waste-to-wealth ecosystem.

5. Conclusions

A universal methodological framework with a 3D graphical portfolio is proposed to evaluate the life cycle sustainability performance of solid waste facilities (SWFs), considering all three dimensions of sustainability, namely the 3Ps – planet (environmental), prosperity (economic), and people (social). Taking Malaysia as a case study, the findings suggest that MRF is the most sustainable SWF with the highest environmental, economic, and social acceptance among all SWFs. Scenarios S5 (15.5% sanitary landfill, 22.25% composting, 22.25% anaerobic digestion (AD), 40% material recovery facility (MRF) and S6 (5% sanitary landfill, 22.25% composting, 22.25% AD, 10.5% incineration, 40% MRF), with the highest MRF (40%), present the top two sustainable scenarios. Although incineration ranks more sustainable than composting and AD, scenario analysis suggests that 40% MRF with 22.5% composting and 22.5% AD without incineration (S5) is more sustainable than the similar scenario (S6) with 40% MRF and 10.5% incineration. These findings suggest a vital role for MRF, composting, and AD to be implemented concurrently in promoting sustainable MSW management. Proper waste segregation and enhanced technology development are recommended with financial and legislation support to effectively treat the MSW in these SWFs. The 3D sustainability portfolio demonstrates the synergistic 3Ps dimensions of the MSW management scenarios to facilitate decision-making for investment and policy making. Although the sustainability framework is a valuable tool, it is important to acknowledge that, in some cases where trade-offs exist among social, environmental, and economic dimensions, the framework may not be able to provide specific sustainable options. However, this limitation does not detract from the framework's ability to evaluate and compare studied scenarios; rather furnishes a more holistic approach to concurrently scrutinise the performance of the three dimensions. The framework contributes to identifying sustainable alternatives by serving as a guide and a starting point for further analysis. That being said, there is an opportunity to extend the framework by implementing optimisation modelling while considering the trade-offs among the three dimensions, including those scenarios that were not initially considered. The life cycle sustainability

## Page 11

framework can be coupled with the multi-objective optimisation model in future work to determine the optimal 3Ps trade-off solutions for MSW configuration. This would enable the identification of optimal solutions that balance the three dimensions of sustainability and consider a wider range of scenarios.

**CRediT authorship contribution statement**

**Min Yee Chin:** Conceptualization, Methodology, Software, Formal analysis, Investigation, Visualization, Writing – original draft. **Chew Tin Lee:** Supervision, Validation, Writing – review & editing. **Jiri Jaromir Klemes:** Writing – review & editing. **Yee Van Fan:** Writing – review & editing. **Kok Sin Woon:** Supervision, Conceptualization, Resources, Investigation, Validation, Writing – review & editing, Project administration, Funding acquisition.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

I have shared the research data and their references in the Manuscript and the Supplementary Information.

**Acknowledgement**

The research discussed in this publication was supported by the Global Development Network (GDN) and the Ministry of Finance, Government of Japan, through the Japanese Award for Outstanding Research on Development Research Grant, project number (GDN/GRANT/2020-21/041/AMC/XIAMEN UNIVERSITY MALAYSIA) of the Global Development Awards Competition. The views expressed in this article are not necessarily those of GDN or the Ministry of Finance, Government of Japan. The authors would also like to thank the support from Xiamen University Malaysia through the Xiamen University Malaysia Research Fund (XMUMRF/2019-C4/IENG/0022). Two co-authors, Klemes J.J and Fan YV are supported by the GACR (Grant Agency of the Czech Republic) under No. 21-45726L.

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2023.137698.

**References**

Adamo, I.D., Mazzanti, M., Morone, P., Rosa, P., 2022. Assessing the relation between waste management policies and circular economy goals. Waste Manag. 154, 27-35. https://doi.org/10.1016/j.wasman.2022.09.031.
Aleisa, E., Al-Jarallah, R., 2018. A triple bottom line evaluation of solid waste management strategies: a case study for an arid Gulf State, Kuwait. Int. J. Life Cycle Assess. 23, 1460-1475. https://doi.org/10.1007/s11367-017-1410-z.
Alidoosti, Z., Ahmad, sadeheigh, Govindan, K., Pishvaee, M.S., Mostafaepour, A., Hossain, A.K., 2021. Social sustainability of treatment technologies for bioenergy generation from the municipal solid waste using best worst method. J. Clean. Prod. 288, 125592 https://doi.org/10.1016/j.jclepro.2020.125592.
Azman, N.H., 2020. KPKT: Six WTE Plants Planned towards 2025. The Malaysian Reserve.
Babalola, M.A., 2020. A benefit-cost analysis of food and biodegradable waste treatment alternatives: the case of Oita City, Japan. Sustainability 12, 1916. https://doi.org/10.3390/su12051916.
Batista, M., Goyannes Gusmao Caiado, R., Gonçalves Quelhas, O.L., Brito Alves Lima, G., Leal Filho, W., Rocha Yparraguirre, I.T., 2021. A framework for sustainable and integrated municipal solid waste management: barriers and critical factors to developing countries. J. Clean. Prod. 312, 127516 https://doi.org/10.1016/j.jclepro.2021.127516.
Bernama, 2019. Residents Claim Illegal Landfill Causing Air Pollution. The Sun Daily, Chew, Z.T., Hoy, Z.X., Woon, K.S., Liew, P.Y., 2022. Integrating greenhouse gas reduction and waste policy targets to identify optimal waste treatment configurations via Carbon Emission Pinch Analysis. Process Saf. Environ. Protect. 160, 661-675. https://doi.org/10.1016/j.psep.2022.02.060.
Chin, M.Y., Lee, C.T., Woon, K.S., 2022. Policy-driven municipal solid waste management assessment using relative quadrant eco-efficiency: a case study in Malaysia. J. Environ. Manag. 323, 116238 https://doi.org/10.1016/j.jenvman.2022.116238.
Colvero, D.A., Ramalho, J., Gomes, A.P.D., Matos, M.A.A. de, Tarelho, L.A. da C., 2020. Economic analysis of a shared municipal solid waste management facility in a metropolitan region. Waste Manag. 102, 823-837. https://doi.org/10.1016/j.wasman.2019.11.033.
Connecticut Department of Energy and Environmental Protection, 2021. Save Money and Reduce Trash (SMART) [WWW Document]. Connecticut’s Official State Website. https://portal.ct.gov/DEEP/Reduce-Reuse-Recycle/Pa/ty/Save-Money-and-Reduce-Trash (accessed 11.12.22).
Costa, A.M., Mancini, S.D., Paes, M.X., Ugaya, C.M.L., de Medeiros, G.A., de Souza, R.G., 2022. Social evaluation of municipal solid waste management systems from a life cycle perspective: a systematic literature review. Int. J. Life Cycle Assess. 27, 719-739. https://doi.org/10.1007/s11367-022-02057-6.
de Feo, G., de Gisi, S., Williams, I.D., 2013. Public perception of odour and environmental pollution attributed to MSW treatment and disposal facilities: a case study. Waste Manag. 33, 974-987. https://doi.org/10.1016/j.wasman.2012.12.016.
Department for Environment Food and Rural Affairs, Natural England, 2022. Delivering on the Environment Act: New Targets Announced and Ambitious Plans for Nature Recovery [WWW Document]. GOV.UK. URL. https://www.gov.uk/government/news/sdelivering-on-the-environment-act-new-targets-announced-and-ambitious-plans-for-nature-recovery (accessed 10.3.22).
Department of Statistics, 2021. Current Population Estimates. Department of Statistics Malaysia, Putrajaya, Malaysia.
Dong, J., Tang, Y., Nzihou, A., Chi, Y., Weiss-Hortala, E., Ni, M., 2018. Life cycle assessment of pyrolysis, gasification and incineration waste-to-energy technologies: theoretical analysis and case study of commercial plants. Sci. Total Environ. 626, 744-753. https://doi.org/10.1016/j.scitotenv.2018.01.151.
Duffy, K., 2021. Ikea Wants to Buy Your Unwanted Ikea Furniture [WWW Document]. Insider Inc. URL. https://www.businessinsider.com/ikea-buy-back-resell-used-assembled-furniture-us-conshohocken-2021-8 (accessed 11.12.22).
Economic Planning Unit (EPU), 2021. Twelfth Malaysia Plan 2021-2025: A Prosperous, Inclusive, Sustainable Malaysia. Prime Minister’s Department, Putrajaya, Malaysia.
Eggersmann Anlagenbau GmbH, 2022. Tunnel Composting. Eggersmann Anlagenbau GmbH [WWW Document]. https://www.eggersmann-recyclingtechnology.com/en/recycling-plants/biological-treatment/tunnel-composting/ (accessed 10.21.22).
Energy Commission (Suruhanjaya Tenaga), 2021. Malaysia Energy Statistics Handbook 2020. Putrajaya, Malaysia.
Fan, Y.V., Klemes, J.J., Lee, C.T., Perry, S., 2018. Anaerobic digestion of municipal solid waste: energy and carbon emission footprint. J. Environ. Manag. 223, 888-897. https://doi.org/10.1016/j.jenvman.2018.07.005.
Fan, Y.V., Lee, C.T., Klemes, J.J., Bong, C.P.C., Ho, W.S., 2016. Economic assessment system towards sustainable composting quality in the developing countries. Clean Technol. Environ. Policy 18, 2479-2491. https://doi.org/10.1007/s10098-016-1209-9.
Firmansyah, I., Carsjens, G.J., de Ruijter, F.J., Zeeman, G., Spiller, M., 2021. An integrated assessment of environmental, economic, social and technological parameters of source separated and conventional sanitation concepts: a contribution to sustainability analysis. J. Environ. Manag. 295, 113131 https://doi.org/10.1016/j.jenvman.2021.113131.
Food and Agriculture Organization of the United Nations (FAO), 2008. Act on the Promotion of S

## Page 12

Kazza, S., Yao, L.C., Bhada-Tata, P., Van Woerden, F., 2018. What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050. World Bank Group. World Bank, Washington, DC. Knickmeyer, D., 2020. Social factors influencing household waste separation: a literature review on good practices to improve the recycling performance of urban areas. J. Clean. Prod. 245, 118605 https://doi.org/10.1016/j.jclepro.2019.118605. Lee, Y.M., 2012. Malaysia Gets its First Facility to Help Improve Solid Waste Segregation - Nation. Star. Liang, F., Brunelli, M., Rezaei, J., 2020. Consistency issues in the best worst method: measurements and thresholds. Omega (Westport) 96, 102175. https://doi.org/10.1016/j.omega.2019.102175. Lim, X. le, Lam, W.H., 2014. Review on clean development mechanism (CDM) implementation in Malaysia. Renew. Sustain. Energy Rev. 29, 276-285. https://doi.org/10.1016/j.rser.2013.08.106. Lin, Z., Ooi, J.K., Woon, K.S., 2022. An integrated life cycle multi-objective optimization model for health-environment-economic nexus in food waste management sector. Sci. Total Environ. 816, 151541 https://doi.org/10.1016/j.scitotenv.2021.151541. Lu, H.R., Qu, X., el Hanandeh, A., 2020. Towards a better environment - the municipal organic waste management in Brisbane: environmental life cycle and cost perspective. J. Clean. Prod. 258, 120756 https://doi.org/10.1016/j.jclepro.2020.120756. Mallak, S.K., Elfghi, F.M., Rajagopal, P., Vaezzadeh, V., Fallah, M., 2016. Overview of waste management performance of industrial sectors by selected asian countries: current practices and issues. Int Proc Chem Biol Environ Eng 99. https://doi.org/10.7763/IPCBEE. Ministry of Energy Green Technology and Water (KeTTHA), 2017. Green Technology Master Plan Malaysia 2017-2030. Ministry of Energy, Green Technology and Water (KeTTHA). Putrajaya, Malaysia. Mohammadi, M., Rezaei, J., 2020. Bayesian best-worst method: a probabilistic group decision making model. Omega (Westport) 96, 102075. https://doi.org/10.1016/j.omega.2019.06.001. Mulya, K.S., Zhou, J., Phuang, Z.X., Laner, D., Woon, K.S., 2022. A systematic review of life cycle assessment of solid waste management: methodological trends and prospects. Sci. Total Environ. 831, 154903 https://doi.org/10.1016/j.scitotenv.2022.154903. Munim, Z.H., Balasubramaniyan, S., Kouhidzadeh, M., Ullah Ibne Hossain, N., 2022. Assessing blockchain technology adoption in the Norwegian oil and gas industry using Bayesian Best Worst Method. J Ind Inf Integr 28, 100346. https://doi.org/10.1016/j.jii.2022.100346. National Solid Waste Management Department (JPSPN), 2013. Survey on Solid Waste Composition, Characteristics & Existing Practice of Solid Waste Recycling in Malaysia. Ministry of Housing and Local Government (KPKT), Malaysia. Ooi, J.K., Woon, K.S., Hashim, H., 2021. A multi-objective model to optimize country- scale municipal solid waste management with economic and environmental objectives: a case study in Malaysia. J. Clean. Prod. 316, 128366 https://doi.org/10.1016/j.jclepro.2021.128366. Paes, M.X., de Medeiros, G.A., Mancini, S.D., Gasol, C., Pons, J.R., Durany, X.G., 2020. Transition towards eco-efficiency in municipal solid waste management to reduce GHG emissions: the case of Brazil. J. Clean. Prod. 263, 121370 https://doi.org/10.1016/j.jclepro.2020.121370. Performance Management And Delivery Unit (PEMANDU), 2015. Solid Waste Management Lab 2015. Ministry of Housing and Local Government (KPKT), Malaysia. Pickin, J., Wardle, C., Farrell, K.O., Nyunt, P., Donovan, S., Wardle, C., Grant, B., 2020. National Waste Report 2020. Blue Environment Pty Ltd. Prateep Na Talang, R., Sirivithayapakorn, S., 2022. Comparative analysis of environmental costs, economic return and social impact of national-level municipal solid waste management schemes in Thailand. J. Clean. Prod. 343, 131017 https://doi.org/10.1016/j.jclepro.2022.131017. Razali, F., Daud, D., Weng-Wai, C., Anthony Jiran, W.R., 2020. Waste separation at source behaviour among Malaysian households: the Theory of Planned Behaviour with moral norm. J. Clean. Prod. 271, 122025 https://doi.org/10.1016/j.jclepro.2020.122025. Santos, E., Moreira, J., 2022. Social sustainability of water and waste management companies in Portugal. Sustainability 14. https://doi.org/10.3390/su14010221. Shah, I.H., Dong, L., Park, H.S., 2020. Tracking urban sustainability transition: an eco-efficiency analysis on eco-industrial development in Ulsan, Korea. J. Clean. Prod. 262, 121286 https://doi.org/10.1016/j.jclepro.2020.121286. Sharma, B.K., Chandel, M.K., 2021. Life cycle cost analysis of municipal solid waste management scenarios for Mumbai, India. Waste Manag. 124, 293-302. https://doi.org/10.1016/j.wasman.2021.02.002. South Australia Environment Protection Authority (SA EPA), 2022. Container Deposit Scheme Review - Improving South Australia's Recycling Makes Cents: Consultation Summary Report. Environment Protection Authority, Adelaide, South Australia. Sri Priya, S., 2020. Zeroing in on Zero Food Waste. Star. Srivastava, A.N., Chakma, S., 2022. Bioreactor Landfills: Sustainable Solution for Disposal of Municipal Solid Waste, Advanced Organic Waste Management: Sustainable Practices and Approaches. Elsevier Ltd. https://doi.org/10.1016/B978-0-323-85792-5.00009-5. Sutco UK Ltd, 2022. Tunnel composting system [WWW Document]. Sutco UK Ltd. URL. https://www.sutco-uk.com/plant-technology/tunnel-composting-system (accessed 10.21.22). SWCorp, 2017. Kompendium Pengurusan Sisa Pepejal Malaysia 2016 (Malaysia). Taelman, S., Sanjuan-Delmás, D., Tonini, D., Dewulf, J., 2020. An operational framework for sustainability assessment including local to global impacts: focus on waste management systems. Resour. Conserv. Recycl. 162, 104964 https://doi.org/10.1016/j.resconrec.2020.104964. The Star, 2022. Time to Change Our Mindset and Embrace Recycling. Star. Tulokhonova, A., Ulanova, O., 2013. Assessment of municipal solid waste management scenarios in Irkutsk (Russia) using a life cycle assessment-integrated waste management model. Waste Manag. Res. 31, 475-484. https://doi.org/10.1177/0734242X13476745. Turner, D.A., Williams, I.D., Kemp, S., 2015. Greenhouse gas emission factors for recycling of source-segregated waste materials. Resour. Conserv. Recycl. 105, 186-197. https://doi.org/10.1016/j.resconrec.2015.10.026. United Nations Environment Programme (UNEP), 2020. Guidelines for Social Life Cycle Assessment of Products and Organizations 2020. United Nations Environment Programme, Paris, France. United Nations Environment Programme (UNEP), 2015. Global Waste Management Outlook. United Nations Environment Programme, Nairobi, Kenya. https://doi.org/10.18356/765baec0-en. United Nations General Assembly (UNGA), 2015. Transforming Our World: the 2030 Agenda for Sustainable Development. United Nations, New York. United Nations System Staff College (UNSSC), 2017. The 2030 Agenda for Sustainable Development. UNSSC Knowledge Centre for Sustainable Development. United States Environmental Protection Agency (US EPA), 2022. Regulatory and Guidance Information by Topic: Waste [WWW Document]. United States Environmental Protection Agency. URL. https://www.epa.gov/regulatory-information-topic/regulatory-and-guid

