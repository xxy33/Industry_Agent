## Page 1

Research Paper

Strategies for municipal community organic waste management in China under a life cycle thinking approach

Jiatao Chen, Yuqing Ma, Lingxiao Wang, Wenhai Luo, Ruixue Chang, Yanming Li, Guoxue Li, Weifeng Zhang, Yangyang Li

State Key Laboratory of Nutrient Use and Management, Key Laboratory of Low-carbon Green Agriculture, Ministry of Agriculture and Rural Affairs, College of Resources and Environmental Sciences, National Academy of Agriculture Green Development, China Agricultural University, Beijing, China

A R T I C L E I N F O

Keywords:
Municipal organic waste
Centralized treatment
Decentralized treatment
Community engagement
Life cycle assessment

ABSTRACT

This study employs life cycle assessment (LCA) to evaluate centralized and decentralized municipal organic waste (MOW) treatment strategies. Centralized treatment (Scenario 2) uses incineration and anaerobic digestion (AD), while decentralized systems (Scenarios 1, 3–7) integrate black soldier fly (BSF) breeding with composting at varying feedstock ratios. Using the CM; 2016 methodology within GaBi software, we evaluated five categories relative to each scenario: atmospheric impacts, aquatic impacts, soil impacts, human health impacts, and resource depletion. Key findings reveal that decentralized strategies significantly outperform centralized treatment across most impact categories. Particularly notable reductions include Acidification Potential (AP) (80.8–81.2 %), Global Warming Potential 100-year time horizon (GWP<sub>100year</sub>) (96.3–97.3 %), and Human Toxicity Potential (HTP) (90.2–91.9 %). Crucially, optimal waste stream allocation maximizes specific benefits. Scenario 7 (100 % food waste (FW) – yard waste (YW) co-composting) achieved the lowest GWP<sub>100year</sub> (1.3 t CO<sub>2</sub> eq.) by eliminating transport and incineration, while Scenario 4 (25 % FW to BSF larvae + 75 % composting) excelled in fossil resource conservation (Abiotic Depletion Potential-fossil (ADP-fossil), –14,526.6 MJ) and AP reduction (21.6 kg SO<sub>2</sub> eq.) through balanced valorization of larval protein and compost. These results demonstrate that strategically allocating MOW between centralized and decentralized pathways is pivotal for achieving tailored environmental objectives. Successful implementation requires mature decentralized technologies, supportive policy frameworks for hybrid systems, and community engagement to overcome economic and social barriers.

1. Introduction

Rapid urbanization, lifestyle changes, and economic growth have significantly increased municipal organic waste (MOW) generation worldwide. In China, urban domestic waste collection increased from 114 million tons (t) in 2000 to 244 million t in 2020, with projections indicating it will reach 390 million t by 2050 (Yang et al., 2020). Food waste (FW), a rapidly expanding component characterized by high moisture, organic richness, and nutrient density, dominates urban waste streams in high-consumption megacities, constituting over 65 % of municipal solids in Shanghai and Beijing due to dense populations and elevated consumption (Mian et al., 2017). Concurrently, amid China’s rapid urbanization, elevated greening rates in new residential developments have driven a 12.7 % annual growth in yard waste (YW) generation between 2015 and 2022 (Ministry of Housing and Urban-Rural Development, 2023). This trend aligns with global patterns where YW volumes increased by 9.3–15.2 % over the preceding decade, with temperate developed nations exhibiting particularly pronounced growth (EPA, 2024). This substantial volume not only presents challenges to waste management systems but also signifies a vital resource for circular economy initiatives. Only 11 % of global FW and YW are used in waste-to-energy conversions, while the rest is often burned or landfilled due to technological and financial limitations (Anaya-Reza et al., 2022) (Table 1).

Landfilling offers several advantages, including low operational costs, simplicity, and the capacity to manage large volumes of waste. It was once the predominant method for MOW disposal (Teng et al., 2021). Conventional landfilling faces unsustainable long-term pressures from

* Corresponding author.
E-mail addresses: chenjiataogentle@cau.edu.cn (J. Chen), myqing@cau.edu.cn (Y. Ma), wlx8766@cau.edu.cn (L. Wang), luowenhai@cau.edu.cn (W. Luo), changrx@cau.edu.cn (R. Chang), liym@cau.edu.cn (Y. Li), ligx@cau.edu.cn (G. Li), awfzhang@cau.edu.cn (W. Zhang), liyy@cau.edu.cn (Y. Li).

## Page 2

finite capacity and rising tipping fees. Coupled with high land demands, pollution risks, and low resource recovery, this method declines as incineration dominates MOW treatment in Chin (Lamb et al., 2014). However, unsorted landfilling or incineration with mixed waste results in severe environmental burdens, including greenhouse gas (GHG) emissions, leachate pollution, and irreversible loss of valuable nutrients such as nitrogen, phosphorus, and potassium, which are crucial for soil health and the circular economy (Chu et al., 2019). This challenge is being radically transformed by China's 2017 Implementation Plan for Domestic Waste Classification System, which mandates household-level source separation of FW from general refuse, significantly enhancing waste classification ratio from 15% to 82.5% (Mian et al., 2017; Ministry of Housing and Urban-Rural Development, 2023). Such high-purity FW enables biological valorization strategies, like decentralized BSF breeding and composting, that were previously infeasible due to contaminant inhibition. Consequently, post-implementation of this policy, China has gained the policy support to implement community composting and BSF breeding systems. These approaches now provide viable pathways for organic waste valorization—composting reduces emissions while may enhancing soil quality (Cerda et al., 2018), and BSF breeding produces high-value animal feed substitutes (Lin et al., 2019; López et al., 2010; Torrijos et al., 2021), with co-composting of YW further optimizing output quality (Liu et al., 2020; Song et al., 2021).

Decentralized waste treatment is recognized as an effective approach for urban solid waste management, particularly in critical scenarios such as high-density residential zones and resource-constrained areas (Cerda et al., 2018). By processing municipal organic waste (MOW) proximal to waste generation sources (WGS), this strategy significantly reduces collection coverage requirements, transportation distances, and fleet deployment needs while enabling local resource recovery. Furthermore, it alleviates pressure on centralized landfill infrastructure (Kuznetsova et al., 2019), while aligns with community-level waste generation patterns (Zhu et al., 2021). Notably, BSF composting achieves rapid organic waste conversion, significant mass reduction, mitigation of greenhouse gas emissions, and enhanced nutrient cycling. (Liu et al., 2019; Qiao et al., 2024; Suckling et al., 2021). Despite the advantages of proximity and local resource reuse that decentralized composting models often offer, their implementation in densely populated urban environments is fraught with challenges. These hurdles include severe point-source pollution issues, high operational costs, intricate logistics in operation, and limited economies of scale (Zhang et al., 2025; Zhu et al., 2025).

Selecting effective treatments for MOW is critical for waste reduction and GHG mitigation. Life cycle impact assessment (LCIA) enables a comprehensive evaluation of organic waste treatment's environmental

### Table 1

The input and output data used for 7 scenarios based on the treatment of the municipal community organic waste.

| Input | Unit | S1 | S2 | S3 | S4 | S5 | S6 | S7 |
|-------|------|----|----|----|----|----|----|----|
| **Material** |      |    |    |    |    |    |    |    |
| Food waste (BSF breeding) | t/a | 41.8 | - | - | 10.45 | 20.9 | 31.35 | - |
| Food waste (incineration) | t/a | 2.42 | 11.62 | - | - | - | - | - |
| Food waste (AD) | t/a | 8.58 | 41.18 | 8.58 | 8.58 | 8.58 | 8.58 | 8.58 |
| Food waste (composting) | t/a | - | - | 41.8 | 31.35 | 20.9 | 10.45 | 44 |
| Yard trimming (composting) | t/a | - | - | 41.8 | 31.35 | 20.9 | 10.45 | 44 |
| Yard trimming (incineration) | t/a | 33.55 | 44 | 2.2 | 10.04 | 17.88 | 25.71 | - |
| Larvae | g/a | 2090 | - | - | 523 | 1045 | 1568 | - |
| Sawdust | t/a | 6.04 | - | - | 1.51 | 3.02 | 4.53 | - |
| Yard trimming | t/a | 10.45 | - | - | 2.61 | 5.23 | 7.84 | - |
| Mature compost | t/a | 10.45 | - | 8.36 | 8.88 | 9.41 | 9.93 | 8.8 |
| **Water** | m³/a | 5.15 | 24.71 | 5.15 | 5.15 | 5.15 | 5.15 | 5.15 |

| **Transportation** |      |    |    |    |    |    |    |    |
| Trans (inner-tri) | km/a | 792 | - | - | - | - | - | - |
| Trans (outer-YW) | km/a | 30.6 | 3227.4 | 293.4 | 586.8 | 1173.6 | 1760.4 | - |
| **Energy** |      |    |    |    |    |    |    |    |
| Electricity (mixing) | kWh/a | 4296.4 | 3542.1 | 1274.6 | 1980.6 | 2686.5 | 3392.5 | 1320.6 |
| **Output** |      |    |    |    |    |    |    |    |
| **Products** |      |    |    |    |    |    |    |    |
| Water (BSF breeding) | t/a | 29.02 | - | - | 7.25 | 14.51 | 21.76 | - |
| Manure | t/a | 8.78 | - | 12.81 | 11.80 | 10.79 | 9.78 | 13.48 |
| Leachate | t/a | 7.26 | - | 64.55 | 50.23 | 35.91 | 21.59 | 67.95 |
| Digestate | t/a | 3.6 | 17.3 | 3.6 | 3.6 | 3.6 | 3.6 | 3.6 |
| Wastewater | m³/a | 8.01 | 38.45 | 8.01 | 8.01 | 8.01 | 8.01 | 8.01 |

| **Emission** |      |    |    |    |    |    |    |    |
| CO₂ | kg/a | 457.54 | 53784.36 | 612.69 | 683.42 | 843.66 | 1003.88 | 550.74 |
| CH₄ | t/a | 490.13 | 2352.60 | 490.13 | 490.13 | 490.13 | 490.13 | 490.13 |
| CH₄ (leak) | t/a | 10.28 | 49.36 | 10.28 | 10.28 | 10.28 | 10.28 | 10.28 |
| N₂O | g/a | 693.21 | 4.84 | 320.44 | 411.67 | 513.34 | 605.01 | 330.00 |
| NH₃ | g/a | 1165.3 | - | 1490.0 | 1408.8 | 1327.7 | 1246.5 | 1570.0 |
| H₂S | g/a | 20 | - | 50 | 50 | 40 | 30 | 60 |

| **Energy** |      |    |    |    |    |    |    |    |
| Electricity | kWh/a | 2170.7 | 9984.7 | 2080.1 | 2102.8 | 2125.4 | 2148.1 | 2080.1 |
| **Heat** | MJ/a | 3397.7 | 50282.5 | 3397.7 | 3397.7 | 3397.7 | 3397.7 | 3397.7 |

| **Substitution** |      |    |    |    |    |    |    |    |
| Marine transportation | km | 12,000 | - | - | 12,000 | 12,000 | 12,000 | - |
| Peruvian fishmeal | t/a | 6.13 | - | - | 1.53 | 3.07 | 4.60 | - |
| Urea | t/a | - | - | 0.07 | 0.05 | 0.04 | 0.02 | 0.08 |

Note: In this study

## Page 3

impacts, widely used for waste management optimization (Erses Yay, 2015; Batool et al., 2024; Yeo et al., 2019). While numerous studies assess centralized and decentralized MOW treatments, the lack of a reliable database for whole-chain processes hinders organized FW management (De Souza & Drumond, 2022). This study bridges critical knowledge gaps through a gate-to-gate assessment using empirical data from operational community composting and BSF breeding systems. Using Gabi software (Version 10.6) (Gabi, 2019) with the CML 2016 baseline methodology (CML, 2016), we quantify environmental trade-offs between process burdens and credits for centralized (S2) and decentralized (S1, S3-7) waste valorization. This combination was selected because Gabi provides validated databases for waste treatment processes specific to Asian contexts (Ascher et al., 2020; Guven et al., 2019; Xiao et al., 2022), and CML 2016 is the ISO 14044-compliant midpoint method recommended for comparative waste LCAs, minimizing subjective weighting bias (Mayanti, 2024). Its category set (including GWP, AP, EP, ADP-fossil) aligns with our research focus on urban waste policy trade-offs (Khandelwal et al., 2019; Siddiqui et al., 2021). Our work provides valuable applied contributions, including (1) applying an integrated LCA framework to assess the environmental impact of decentralized organic waste valorization at the community scale; (2) evaluating BSF frass composting and exploring the environmental effects of different mass allocation ratios between breeding and composting subsystems; and (3) formulating a Bio-spatial Co-regulation Governance Model that translates our findings into a practical decision-support tool for policymakers in high-density cities.

2. Methods

2.1. Study area and MOW production

The Dameisha community is situated in Yantian District, Shenzhen City, China. This community has an area of \(3.2 \, \text{km}^2\), with 5% designated for residential use and 24% covered by greenery. It has a population of approximately 6,000. The Dameisha community serves as a pilot area for near-zero carbon emissions. As such, it is equipped with insect-based bioconversion facilities (i.e. BSFs) and biomass composting within the community for MOW treatment (Fig. 1). Additionally, there is a waste transfer station, an incineration power plant, and a sewage treatment facility equipped with an aerobic sludge digestion system in Yantian District.

In 2022, the community generated approximately 52.8 and 44.0 t of FW and YW, respectively. Separate collection is carried out directly at the source through waste sorting. Given the eight-year-long promotion of garbage classification in Shenzhen, the FW considered in this study was collected from both community and school restaurants. Based on statistics, industry analyses, and research reports from official documents such as Solid Waste Pollution Prevention and Control Information Bulletins released during the 13th Five-Year Plan period, Shenzhen grappled with the severe challenge of over-reliance on incineration for landscaping waste disposal (Ministry of Ecology and Environment of China, 2021). At present, 5% of FW and 76% of YW in the community are sent for incineration. However, the efficiency of energy recovery from incineration is compromised due to the high moisture content and low calorific value per unit weight of these wastes (Chen and Chen, 2013). The physical and chemical properties of raw materials are presented in Appendix A (Table A.1).

2.2. Scenario descriptions

To explore the environmental effect of FW among various resource allocated utilization methods, seven scenarios for FW and YW treatment strategies were considered to analyze the environmental impacts caused by all factors including materials, energy, and emissions (Fig. 2). The investigated scenarios comprise the current situation in the Dameisha community (Scenario 1, 100% FW treated via decentralized BSF breeding, with two coexisting technologies – direct composting of FW/yard waste (YW) and BSF breeding (using FW) with frass co-composted with YW). The current situation in Shenzhen (Scenario 2), and Scenarios 3 to 7 assume that All community FW/YW treated on-site, with technology ratios set at 0:1 (S3, non-BSF), 1:3 (S4), 1:1 (S5), 3:1 (S6), and YW full composting (S7).. The proportions were designed to align with China’s 14th Five-Year Plan for Domestic Waste Classification and Treatment Facilities (NDRC and MOHURD, 2021), which mandates a 60% urban waste resource utilization rate by 2025. For high-purity FW, composting and BSF bioconversion represent key technologies for achieving this target (Cerda et al., 2018). The details of all these scenarios are as follows:

Scenario 1 (S1): Based on the current operational constraints in Dameisha community, from the total annual FW flux of 52.8 t, 11 t (21%) of swill is transported to a centralized treatment facility for oil–water separation followed by anaerobic digestion (AD) (this allocation principle applies to all subsequent scenarios). The remaining 41.8 t (79%) of food residuals are allocated to BSF breeding. The resultant insect frass is subsequently co-composted with YW and mature compost at a standardized 1:1:1 wet-weight mass ratio per experimental protocols (Xu et al., 2024). The remaining YW (31.8 t) is transported to an incineration plant 255 km away for incineration.

Scenario 2 (S2): This scenario is based on the current FW treatment strategies in Shenzhen, In this case, 100% of FW and YW are transported.

![Fig. 1. Location of Dameisha community and distance of organic waste transportation.](image)

## Page 4

outside the community for centralized treatment (Schmidt Rivera et al., 2020). The FW is transported to a disposal station 9.4 km away for solid-liquid separation. The solid part is then transported by truck over a distance of 255 km for incineration. The liquid part then enters the oil-water separation system, and the liquid after oil-water separation enters the sewage treatment facility. The oil undergoes anaerobic digestion technology for co-generation. YW is transported to an incineration plant 255 km away for incineration.

Scenario 3–7 considers different proportions of FW for BSF breeding to replace the current main management practices (i.e., direct composting, centralized incineration, AD) (Schmidt Rivera et al., 2020). Contextual details supporting this study can be found in the Appendix A.

2.3. Life cycle assessment

2.3.1. System boundary and function unit

The system boundary includes all activities related to the life cycle of FW and YW within the Dameisha community, covering collection, transportation, treatment (composting and BSF breeding), processing of residuals or intermediate products (e.g., using BSF residues as animal feed), and final disposal (e.g., using compost in place of greening fertilizers) (Fig. 2). Efforts and materials from households (e.g., composting equipment) are excluded. As is common in LCA for waste systems, secondary products/services generated during waste management are credited based on the substitution of equivalent market products or services (Viau et al., 2020). These products/services were identified in the market as marginal products/services for the area under assessment. For all processes, electricity provision is modeled as the Electricity grid mix Sphera (CN), from Ecoinvent 3.0, and a marginal diesel mix follows (Arcentales-Bastidas et al. 2022). Urea is assumed to be the marginal N fertilizer, and compost nitrogen has an N use efficiency of 48 % (Evangelisti et al., 2014). The estimated annual generation of FW and YW in Dameisha is quantified at 52.8 t and 44.0 t, respectively. Consistent with ISO 14044:2021, which defines the FU as the quantified performance of a product system for use as a reference unit in a life cycle assessment study, this study establishes the FU as the annual treatment of Dameisha’s combined FW and YW output within designated processing infrastructure. Corresponding material flow analysis is documented in Appendix A (Fig. A.2). In accordance with our gate-to-gate system boundary (transportation, treatment/disposal, avoided burdens from product utilization), recoverable energy from by-products (i.e., biogas from AD, syngas from gasification) is excluded from the LCA calculations.

2.3.2. Life cycle inventory

2.3.2.1. Transportation. Transportation involves internal community electric tricycle operations (1,785 km/yr/FU, 127.5 kWh/yr/FU) and external transport using pure electric garbage trucks (25 kWh/100 km) for FW, alongside medium diesel trucks (15 L/100 km) for YW to off-site treatment/incineration.

2.3.2.2. Black soldier fly breeding. BSF breeding processes 200 kg/day of leached/crushed FW, consuming 73.77 kWh/batch (Table A.2). The 7–8 day cycle adds larvae on Day 1 and daily sawdust for humidity control. Outputs include larvae (animal feed) and frass (compost input), with emissions per t FW treated through BSF breeding include 0.34 g of CH₄, 0.28 g of N₂O, 0.40 g of NH₃, and 0.05 t of CO₂.

2.3.2.3. Frass composting. Frass composting data are based on community composting tests. YW is crushed and composted with frass and matured compost in a 1:1:1 ratio, as recommended by previous research.

## Page 5

(O'Keefe et al., 1993). The composting process requires only human labor and spans 70 days. Energy use is limited to the YW crushing stage, with an 800 kg/h chopping machine rated at 7.5 kW. Key emissions, including CH₄, NH₃, and N₂O. Emission data were obtained from measurements conducted during 1 cubic meter composting trials (Table A.3). Compost yield and N, P, K concentrations were calculated, with final compost showing 41.1% dry matter content (Appendix B).

2.3.2.4. Food waste composting. Data for FW composting are based on community composting tests. Collected food and YW are crushed and composted with matured compost at a 1:1:0.2 ratio, as identified in prior research (Kucbel et al., 2019). The composting process follows the same method as frass composting, with energy consumption coming from the grinders used to crush both FW and YW. FW is processed with a 3 kW grinder (260 kg/h capacity), while YW is processed with a 7.5 kW grinder (800 kg/h capacity). Emission yields of CH₄, NH₃, and N₂O were measured in 1 m³ composting trials, with compost and nitrogen yields calculated based on these trials. The final compost has a dry matter content of 54.0% (Table A.4).

2.3.2.5. Incineration of organic waste. The data for the incineration of FW and YW are derived from a meta-analysis of environmental impact assessments of mixed waste incineration literature. A search for peer-reviewed publications between 1972 and 2024 was conducted via the Web of Science and China National Knowledge Infrastructure (CNKI) using keywords such as “food waste”, “yard waste”, “compost”, “incineration”, etc. A total of 24 relevant articles were selected. The collected literature data were unified and tested for normal distribution. Since the results of different environmental impact assessment categories do not follow a normal distribution, the median is used to represent the overall value (Table A.5).

2.3.2.6. Anaerobic digestion. The data on the AD of FW are derived from literature meta-analysis and the GaBi Databases (Table S6). The data on water and heat input during the AD of food waste were obtained through literature meta-analysis, along with the emissions of CO₂, CH₄, and digestate. Peer-reviewed publications between 1972 and 2024 via the Web of Science and China National Knowledge Infrastructure (CNKI) with keywords such as “food waste”, “anaerobic digestion”, etc. were considered. A total of 21 relevant articles were selected. The data on methane for cogeneration were obtained from the GaBi Databases (Table A.6).

2.3.2.7. Feed substitution. BSF larvae are used as high-protein feed to replace Peruvian fish meal (Takakuwa et al., 2022). The substitution of BSF larvae as an alternative to traditional animal protein feed ingredients is widely documented in the literature (Fréon et al., 2017), though the specific replacement ratio remains unclear. According to FAO data, imported fishmeal constitutes 50% of China's total fishmeal consumption. In 2024, China imported 850,000 t of Peruvian fishmeal. Concurrently, China's annual BSF farming output, valued at RMB 490 million (approximately 200,000 t per year), has the theoretical capacity to fully replace the volume of imported Peruvian fishmeal. Therefore, this study hypothesizes that BSF larvae can substitute for Peruvian fishmeal. (Table A.9). The data on Peruvian fish meal production comes from the environmental impact assessment results of Fréon et al., (2017) (Table A.7).

2.3.2.8. Fertilizer substitution. According to the current maintenance status of green land in the Dameisha community, fertilizer substitution mainly includes two types: insect manure organic fertilizer and FW composting instead of nitrogen fertilizer. In this study, the nutrient data with the lowest nitrogen-phosphorus-potassium content in organic fertilizer are considered for calculating the substitution of compound fertilizer. The production data of compound fertilizer are sourced from the Ecoinvent database. This study mainly considers equal nitrogen substitution, and the nitrogen fertilizer production data are derived from the GaBi Databases (Table A.8).

2.3.2.9. The occupied area. Occupied area estimates account for FW composting, BSF breeding (fixed area), and frass composting. The composting area includes space for material mixing, compost box placement, product storage, and tools. Compost boxes are each 1 m³, and the tool storage area remains at its current community size of 2.80 m². The mixing area, sized at 4x4 meters, covers 16 m², allowing workers to blend materials effectively. Composting operations run 360 days a year. The BSF breeding area was established based on standardized farming model guidelines (40 m²).

2.3.3. Life cycle impact assessment

Life cycle assessment (LCA) was carried out using GaBi software (version 10.6.0.110). The environmental impact assessment method employed is CML2016, which is normalized at the global level. Various environmental factors such as energy consumption, BSF breeding, pile GHG emissions, and resource consumption were evaluated. Based on the correlation of the entire process of community organic waste treatment, ten impact categories across five aspects are selected: Atmosphere: Global Warming Potential 100-year time horizon (GWP₁₀₀year), Ozone Depletion Potential (ODP), and Photochemical Ozone Creation Potential (POCP); Water: Freshwater Aquatic Ecotoxicity Potential (FAETPinf.), Marine Aquatic Ecotoxicity Potential (MAETPinf.), and Eutrophication Potential (EP); Soil: Acidification Potential (AP) and Terrestrial Ecotoxicity Potential (TETP); Human Health: Human Toxicity Potential (HTPinf.); Resource Depletion: Abiotic Depletion Potential of Fossil Fuels (ADP-fossil).

2.4. Methods for land application

Site suitability assessment is the foundation of composting technology designed to meet practical production needs. In actual compost production, there is a continuous need to use newly generated organic waste for composting. The construction of production infrastructure in composting areas should meet the area and demand requirements when the composting area reaches its maximum material capacity during the composting process.

The volume occupied by the maximum material capacity of the composting area (V<sub>composting</sub>) during the composting process can be calculated as Eq. (1):

\[
V_{composting} = \frac{D_{cycle}}{D_{total}} \times V_{total} \quad (1)
\]

where \( D_{cycle} \) represents the volume occupied by the maximum material capacity for one composting cycle (d, 70d for a cycle), \( D_{total} \) represents the total number of days in a year for composting (d), \( V_{total} \) signifies the total volume of composting materials processed throughout the year (m³).

The area occupied by the composting facility (\( S_{composting} \)) is calculated as Eq. (2):

\[
S_{composting} = \frac{V_{composting}}{h} \quad (2)
\]

where \( h \) represents the height of a single composting facility (m), each compost bin has a height of 1 m.

The number of composting facilities (\( N_{composting} \)) is calculated as Eq. (3):

\[
N_{composting} = \frac{S_{composting}}{a \times b} \quad (3)
\]

where \( a \) and \( b \) represent the length and width of a single composting facility, respectively (m), each compost bin has both 1 m in length and

## Page 6

width.

2.5. Normalization

Corresponding weights are assigned to the potential values of different environmental impact categories to obtain the overall environmental impact potential value. The calculation of potential values of different environmental impact categories is based on Eq. (4):

\[
EIL = \sum (\sum Q(j_i) \times EF(j_i) / ER(j))
\]

(4)

The results are expressed in standard person equivalents, reflecting the average contribution of each individual in China to a specific environmental impact category. Where EIL represents the environmental impact load; \( Q(j_i) \) denotes the emission quantity of substance i for environmental impact j; \( EF(j_i) \) signifies the equivalent factor of substance i emissions for environmental impact j; \( ER(j) \) represents the baseline environmental impact potential value.

The Distance-to-Target (DTT) method is one of the most commonly employed methods for establishing weighting factors (WF)(Pizzol et al., 2017). The fundamental principle of the DTT method is that within a specific administrative region, the importance is represented by the ratio between the current level (normalized reference, NR) and the target level for a given impact category. Miao et al., (2021) analyzed national statistical data and recent environmental regulations, selecting 2015 and 2020 as reference years and 2020 and 2030 as target years. Using a policy-based decision tree technique, they developed NR and WF datasets. This study uses these datasets to estimate current total emissions, enabling the identification of optimal environmental application scenarios (Table A.10).

2.6. Sensitivity analysis

The nature of raw materials, emissions from processing equipment, and local policies can vary significantly by geographical location, each with associated default values (such as \( \text{GWP}_{100\text{year}} \), EP, etc.). While geographical impact assessment falls outside this study's system boundaries, analyzing changes in raw materials and equipment properties provides insight into the feasibility of decentralized treatment in communities. Moreover, methane production and nutrient content of digestate are vital for project profitability. Therefore, a sensitivity analysis was performed on key model variables based on environmental impact factors under the best-case scenario, with variables fluctuating within ± 20% of baseline values (Khan et al., 2016). Departments may selectively adjust these influencing factors according to their specific concerns, focusing on the most sensitive aspects to identify optimal waste treatment methods for various locations.

3. Results and discussion

3.1. Life cycle impact assessment

3.1.1. Climate change and air pollution

Centralized treatment (S2) exhibits the highest global warming potential (\( \text{GWP}_{100\text{year}} \)) at 57.9 t \( \text{CO}_2 \) eq./FU, primarily driven by YW transportation (49.7%) and incineration (36.9%) due to diesel energy consumption and \( \text{NO}_x/\text{CO}_2 \) emissions during combustion (Cherubini et al., 2009). Fruergaard and Astrup, (2011) reported that the gaseous emissions into the air from 1 L of diesel fuel for transportation are 2663 g of \( \text{CO}_2 \), 11.95 g of \( \text{CO}_2 \), 2.36 g of \( \text{NO}_x \), and 0.62 g of PM2.5. Incineration of 1t FW is associated with 66 g of \( \text{CO} \) and 1.3 kg of \( \text{NO}_x \) emissions. In comparison with centralized treatment, decentralized treatments (S1, S3-S7) reduce net \( \text{GWP}_{100\text{year}} \) by 52.6-97.3%, with S7 (full composting) achieving the lowest (2.1t \( \text{CO}_2 \) eq./FU) through minimized transport and incineration. However, increasing BSF breeding from 0% to 75% (S3-S6) raises \( \text{GWP}_{100\text{year}} \) due to energy-intensive frass management and associated \( \text{NO}_x \) emissions (Mertenat et al., 2019).

ODP is primarily linked to organic waste incineration, making centralized treatment (S2) less favorable, with a 89.4-93.4% higher ODP than decentralized methods (Fig. 3B). Increasing BSF breeding scale and YW application raises ODP due to transportation burdens. In optimized treatment (S7), minimal ODP responses result from limited environmental impacts. The replacement of fishmeal with BSF larvae feed in FW-BSF scenarios also reduces ODP, as fishmeal production primarily drives ODP (Barr and Landis, 2018), preventing 50-200 mg R11 eq./FU (Mertenat et al., 2019).

Photochemical ozone creation potential (POCP) benefits from organic waste treatment processes are generally minor, with all scenarios except S3 and S7 showing net negative POCP values (-4.04 to -45.71 kg eq./FU), indicating environmental credits (Fig. 3C). Diesel YW transportation contributes to negative POCP by \( \text{NO}_x \) photolysis, which can reduce ozone levels under certain conditions (Wang et al., 2023), thus only S3 and S7 show positive values.

3.1.2. Water and soil pollution

Eutrophication Potential (EP) ranges from 2.64 to 31.71 kg phosphate eq./FU across all scenarios, with centralized treatment (S2) exhibiting approximately tenfold higher EP than decentralized systems due to transportation and composting contributions (0.1-75.8% of total EP). Increased BSF breeding in decentralized treatments elevates EP through additional FW transportation, while S7 achieves the lowest EP by eliminating diesel vehicles and benefiting from avoided incineration offsets. Avoided incineration delivers significant environmental credits, and avoided chemical fertilizer contributes 10-85.6% of EP reduction benefits by offsetting impacts from mineral extraction, fossil fuel use, and biorefining by-products (Egas et al., 2023). Avoided fishmeal production contributes less than 5% EP credit, with its pollution primarily linked to fuel-derived gases during production and maritime transport substitution effects that reduce aquatic impacts (Fréon et al., 2017; Ha et al., 2023).

Similar to EP, S4 is the most favorable option in terms of net AP (21.56 \( \text{SO}_2 \) eq./FU), while centralized treatment has the highest net AP (97.56 \( \text{SO}_2 \) eq./FU) (Fig. 4B). Avoided fertilizer and electricity reduce AP, as does maritime transport substitution, which concurrently enhances soil carbon sequestration (Joseph and Stichnothé, 2023).

Ecotoxicity, stemming from chemical releases that threaten terrestrial, freshwater, and marine ecosystems (Bascietto et al., 1990), exhibits scenario-dependent variations across impact categories. Centralized treatment (S2) yields the highest MAETPinf. (3031 t DCB eq./FU) and TETP (3.22 kg DCB eq./FU), with incineration of food and yard waste (FW/YW) contributing more than 50% to both impacts and environmental credits due to energy recovery benefits despite inherent toxicity (Schmidt Rivera et al., 2020). In contrast, decentralized composting scenarios significantly reduce these impacts: S7 achieves the lowest MAETPinf. (121.67 t DCB eq./FU) and TETP (1.35 kg DCB eq./FU), while S6 and S3 also demonstrate low terrestrial/marine toxicity (e.g., S3 TETP: 1.96 kg DCB eq./FU). Notably, increased BSF breeding reduces net MAETP and TETP by displacing incineration but elevates FAETPinf. through wastewater from frass management (Fan et al., 2023). Paradoxically, S2 ranks optimally for FAETPinf. due to minimized freshwater impacts, while S1, S2, S5, and S6 exhibit net negative FAETPinf. (environmental credits) through three synergistic mechanisms: incineration substitution, BSF larvae feed replacement, and maritime transport avoidance (Mertenat et al., 2019; Mondello et al., 2023). Decentralized composting consistently delivers lower MAETP and TETP values (Zhang et al., 2019), though scaling BSF farming increases MAETPinf. by reducing incineration-derived credits.

3.1.3. Resource depletion and human toxic

The increasing demand for fossil fuels is expected to heighten awareness of the environmental damage linked to resource depletion. In this study, the Abiotic Depletion Potential of fossil resources (ADPfossil)

## Page 7

across various systems ranges from -59,232.55 to 2,607.53 MJ/FU (Fig. 5A). All scenarios except S7 exhibit negative net environmental emissions, primarily due to electricity generation from incineration, making centralized treatment the most favorable option in terms of net ADPfossil. Although centralized treatment involves resource consumption during transportation, the energy produced from incineration sufficiently offsets this consumption. As composting increases, net ADPfossil trends upward; however, the energy generated from incineration remains adequate to compensate for energy use. Notably, the compost produced in S7 partially mitigates the ADPfossil impact of the composting process, but the absence of alternative environmental benefits results in a net negative environmental footprint.

Centralized treatment, where all organic solid waste is transported for processing, leads to the lowest ADPfossil at -59,232.55 MJ/FU. In contrast, S7 shows the highest net depletion of non-renewable resources, albeit with some offset from compost production. This is significant, as chemical fertilizer production typically requires substantial fossil fuel inputs, particularly natural gas (Hasler et al., 2015). The stages with the greatest impact are composting incineration and BSF breeding. Although decentralized treatment exhibits the highest ADPfossil (41,395.41 MJ/FU), mainly due to the electricity consumption in BSF breeding, followed by incineration, the high-protein larvae produced can replace fishmeal in feed, and energy recovery from incineration can effectively offset this depletion (Schmidt Rivera et al., 2020). This results in a net negative impact which denotes a condition where environmental credits derived from avoided burdens exceed the direct burdens generated by waste treatment processes within the system boundary. This results in a net environmental benefit, quantified as negative values in impact categories.

The incineration of organic solid waste is the primary contributor to human toxicity (Le Pera et al., 2022). As a result, centralized treatment and optimal treatment (S7) exhibit the highest and lowest total HTP inf. emissions, at 1632.23 kg DCB eq./FU and 110.23 kg DCB eq./FU, respectively. However, the production of insect larvae feeds from BSF breeding, which substitutes for fishmeal, leads to significant net negative effects. Consequently, the net HTPinf. values for the scenarios involving BSF treatment (S1, S4-S6) are the smallest, ranging from -5272 to -1232 kg DCB eq./FU. This is because chemical fertilizer production often relies heavily on fossil fuels, particularly natural gas for nitrogen fertilizers (Hasler et al., 2015).

3.1.4. Total life cycle impact assessment

In comparison to the current centralized treatment status (S2), other scenarios significantly reduced the environmental impacts of all impact categories to varying degrees (Table A.12). Compared with S2, the current situation (S1) shows the greatest reduction in AP, GWP<sub>100year</sub>, HTPinf, MAETPinf, ODP, and TETP, respectively (Figure A.1.A), with reductions of AP (51.1 %), GWP<sub>100year</sub> (52.6 %), HTPinf (516.9 %), MAETPinf (57.5 %), ODP (81.3 %), and TETP (57.7 %). Moreover, reductions of ADP-fossil (99.6-104.4 %), AP (80.8-81.2 %), EP (91.3-91.7 %), FAETPinf (137.9-144.5 %), GWP<sub>100year</sub> (96.3-97.3 %), HTPinf (90.2-91.9 %), MAETPinf (93.9-96.0 %), ODP (97.4-100.0 %), POCP (100.6-101.2 %), and TETP (93.9-95.8 %) were also found in other scenarios involving organic waste management within the community (S3-S7). These results indicate that community-based local waste treatment may have a smaller environmental footprint compared to centralized treatment under the current hypothetical conditions. This finding is consistent with the research conducted by Pai et al., (2019), which demonstrated that decentralized waste treatment can effectively reduce carbon emissions associated with waste transportation. Additionally, decentralized composting systems require the involvement of residents and regional institutions in the source separation of FW, which has been shown to reduce the generation of FW (Ganglbauer et al., 2013). The translation of environmental exchanges into characterized, normalized, or weighted impacts enables the comparison of the overall environmental performance of waste treatment systems (Kirkeby et al., 2006). The weighting step involves calculating the total environmental impact using weighted factors (Tagliaferri and Lettieri, 2019) to present the overall environmental impacts as a single value. According to the study by Miao et al. (2021), we applied different normalization

## Page 8

coefficients and weights to various environmental factors, as detailed in Table A.12. The results indicate that the highest total score was found in S1, which suggests that the current treatment model also faces significant environmental challenges, with the primary issue being the substantial depletion of abiotic resources. In contrast, S4 and S7 exhibit better environmental effects, benefiting from optimizations in ADPfossil and HTP inf., particularly in resource depletion and human toxicity. This improvement is mainly due to the reduction in emissions from the incineration process, highlighting the environmental advantages of decentralized treatment, especially in minimizing the environmental problems associated with incineration. Therefore, compared to centralized treatment, decentralized composting can shorten the waste treatment chain, reduce the negative environmental impact of transportation (Bovea et al., 2010; Righi et al., 2013), and lower the energy consumption required during the process (ADPfossil) (Lundie and Peters, 2005).

3.2. The total occupied land area and land-use footprint

Constructing municipal community organic waste management facilities in limited urban land may face challenges. Therefore, assessing the total occupied land area and land-use footprint is crucial for scenario selection. Since S2 represents a centralized treatment model, its results are excluded. In S7, where all FW is composted, the land requirement is the highest at 88.26 m\(^3\). Reducing the FW composting ratio from 100% to 25% (S3 to S6) leads to a land area reduction of 10.2% to 33.1% (Table A.11), as FW is redirected for BSF larvae cultivation. The land-use footprint (m\(^2\)yr) for producing 1 t of the final compost product varies from 5.29 to 6.58 m\(^2\)yr. Although producing frass compost requires more raw materials than FW compost, BSF farming offsets some of the FW composting, providing significant benefits in easing community environmental capacity constraints (Poore & Nemecek, 2018).

3.3. Sensitivity analysis

S7 exhibits the lowest overall environmental impact potentials compared to other scenarios (Table A.12). Consequently, a sensitivity analysis was conducted to assess how key influential parameters affect the LCI and determine whether improving the process that mostly contributes to impact categories would lead to an improvement in those categories. The composting of YW and AD are the primary factors influencing GWP\(_{100\text{year}}\), ODP, and POCP. With a ± 20% variation in FW

## Page 9

compositing, the fluctuations in \(\text{GWP}_{100\text{year}}\) and ODP reach 13.2% and 19.2%, respectively. AD has the most significant impact on POCP, with a \(\pm 20\%\) variation in AD resulting in a 16.5% change in POCP. Similar results were observed in the study by Guo et al. (2021). Their sensitivity analysis indicated that the substitution of composited fertilizers and feed are the most sensitive parameters affecting environmental impacts. For water and soil pollution indicators, YW compositing and AD are also key factors. With a \(\pm 20\%\) variation in the FW compositing, the fluctuations in AP, EP, FAETPinf., MAETPinf., and TETP are 17.5%, 17.7%, 12.4%, 10.8%, and 14.5%, respectively. Regarding resource depletion and human toxicity, the fertilizer substitution of FW and YW co-compositing has the greatest impact on ADFPossil. A \(\pm 20\%\) variation in this substitution effect leads to a 58.5% change in ADFPossil. The co-compositing process itself has a close second impact with a 54.4% influence. Additionally, a \(\pm 20\%\) variation in AD has the greatest effect on HTPinf., with a 14.49% change. Thus, this represents an optimistic assumption regarding current technological capabilities, which could be further enhanced through ongoing research and development efforts, such as altering the properties of fillers, adjusting the C/N ratio, and enhancing ventilation intensity (Ebner et al., 2016; Karki et al., 2021; Okoro et al., 2018; Wang et al., 2014). While the LCA results present a compelling case for the environmental benefits of decentralized systems, it is important to note that these findings are contingent upon the specific data sources and assumptions employed, particularly regarding emission factors, the national electricity mix, and substitution factors for fertilizers and fishmeal. The lack of a formal sensitivity analysis on these parameters means the robustness of the quantitative results could be further strengthened in future studies, which could employ Monte Carlo simulations to quantify uncertainty ranges. (Fig. 6).

3.4. Feasibility analysis of decentralized municipal waste treatment

Severe land constraints in Chinese cities necessitate small-scale community food waste (FW) treatment facilities. Establishing compositing stations within communities enables efficient utilization of marginal spaces (e.g., rooftops, underground areas, underutilized land) while minimizing infrastructure requirements – a critical advantage in high land-cost urban environments (Huang et al., 2022; Pai et al., 2019).

These facilities integrate with existing community infrastructure and green spaces, creating multifunctional public areas and reducing land development costs (Marcello et al., 2021). This approach fosters self-sufficient communities and enhances land value. Critically, locally produced compost directly serves community green spaces, eliminating fertilizer transportation (Rathore et al., 2022). In 2023, China’s annual FW output (35 million t, 4% nitrogen content, 44% nitrogen loss during composting) can fully meet the nitrogen requirements for urban green spaces (14.8 m² per capita in 2023, 1 kg N/m² demand). Feasibility is further confirmed by Daskal et al. (2022) using the Decentralized Compositing Analysis Model (DCAM) under robust economic, social, operational, environmental, and regulatory frameworks.

Meanwhile, decentralized treatment technologies are relatively advanced in terms of technological maturity, encompasses compositing, AD, and BSF breeding (Liu et al., 2022), and proven adaptability at community scales (Da Silva & Hesselberg, 2020; Kumar et al., 2018; Sánchez-Muros et al., 2014). The compact scale of decentralized treatment systems inherently accelerates technological innovation by enabling rapid process iterations. This agility facilitates targeted optimization of key operational parameters, including feedstock composition (Qian et al., 2014), carbon-to-nitrogen ratios (Huang et al., 2022; Ogunwande et al., 2008), and ventilation intensity (Li et al., 2023), which enhances processing efficiency and generates cascading emission reductions – suppressing greenhouse gases, volatile organic compounds (VOCs), EP, and POCP synergistically (Zhang et al., 2025b). These environmental benefits are further validated empirically in Shanghai’s FW compositing project, where heavy metal concentrations in compost products measured less than 30% of Chinese agricultural standard NY/T 525-2021 limits, ensuring safe landscaping application with reduced TETP (Yang et al., 2024). Technological maturation now extends to advanced closed-loop systems, exemplified by enclosed BSF bioconservation facilities that eliminate leachate discharge and prevent pest infestations—reducing freshwater aquatic ecotoxicity FAETPinf. 15% through contained wastewater management (Joly and Nikiema, 2019). Similarly, hybrid preprocessing models integrate decentralized biodrying with centralized AD, achieving 48% mass reduction prior to transport and thereby diminishing ADFPossil burdens by 20% compared to direct hauling (Psaltis & Komilis, 2019).

## Page 10

However, decentralized FW treatment implementation – particularly BSF bioconversion – faces severe challenges in high-density megacities. Prohibitive economic costs stem from high capital expenditures for specialized equipment/compliant facilities and operational expenses (labor, energy, compliance), unsustainable without economies of scale (Marcello et al., 2021). Concurrently, inherent point-source pollution risks critically challenge social acceptance. Malodorous emissions during processing, persistent leachate management difficulties with limited on-site treatment, potential pest nuisances (fly escape, secondary infestations), and unresolved logistical/regulatory hurdles for localized frass (residual solids) utilization collectively foster community opposition and Not-In-My-Backyard (NIMBY) resistance (Paes et al., 2019; Zeller et al., 2020; Zurbrügg et al., 2004). Megacity conditions (extreme population density, exorbitant land costs, vast/variable waste streams)

## Page 11

severely amplify these deficiencies. Consequently, sustainable FW management requires transitioning to synergistic hybrid frameworks. The optimal pathway involves implementing decentralized preprocessing technologies (carbon sequestration/utilization, dewatering, accelerated biodrying) at community/district levels to achieve critical source-level mass/volume reduction and partial stabilization (Bajón Fernández et al., 2014; Xin et al., 2021). This mitigates subsequent transport burdens, leachate generation, and odor risks. Preprocessed materials can then be efficiently transported to centralized facilities—such as AD plants or large-scale BSF larvae bioreactors—for optimized final conversion and resource recovery, capitalizing on their economies of scale and advanced pollution control capabilities. Complementary research should focus on developing ultra-compact, automated systems tailored to specific viable contexts (e.g., enclosed campuses) and establishing robust protocols for managing frass (insect excrement byproducts) (Jakimiuk et al., 2023). This systemic paradigm – integrating decentralized nodes for source-level impact reduction with centralized infrastructure for efficient valorization, supported by coherent policies and viable economic models – aligns with the “DE-Centralized hubs” concept (S7), which processes waste proximally at community-level micro-hubs to minimize transportation emissions. Moreover, successful implementation requires scaling such innovations through policy-incentivized frameworks, notably personal carbon accounts, that transform technological advances into measurable sustainability outcomes across urban metabolisms.

We therefore propose the Bio-spatial Co-regulation Governance Model, which integrates top-down (central policy) and bottom-up (local implementation and resident participation) approaches. Under this model, the central government establishes overarching policies, local governments develop tailored regulations, and planners enhance food waste (FW) diversion through community engagement. Urban residents, in turn, select appropriate treatment methods, enabling on-site waste processing and benefit generation. Case studies from eight Chinese communities confirm that effective institutionalization depends on synergistic collaboration among all stakeholders (Xue et al., 2025). Although the conclusions are tailored to China’s policy context—which may limit direct international applicability—the overarching methodological framework could be adapted to inform strategies in other regions with similar goals. The model fosters interconnectivity: central support empowers local initiatives that offer residents convenient options, potentially including personal carbon accounts, while resident participation enhances community value and reduces municipal waste management pressure. Future research should prioritize several key directions. First, the adaptability of decentralized/centralized models across community sizes must be examined, particularly how infrastructure costs and operational efficiency scale with population density. Although beyond the present scope of this study, techno-economic assessments incorporating capital/operational expenditures and revenue streams from products (e.g., compost, larvae) are essential for practical implementation. Integrating cost-benefit analysis and social acceptance surveys into LCA frameworks would also help evaluate environmental-economic trade-offs, especially policy incentive impacts. Longitudinal studies are needed to assess long-term ecological effects of compost use, such as soil nutrient accumulation and agricultural GHG emissions. Exploring emerging technologies—like AI-enhanced sorting and microbial composting optimization—coupled with sensitivity analyses, could significantly improve system performance. Finally, expanding research to international contexts would identify transferable strategies adaptable to varied waste streams and regulations. (Fig. 7).

4. Conclusion

This study evaluated the environmental impacts of seven scenarios for FW and YW treatment strategies, including the current situations in Dameisha community and Shenzhen, and different proportions of FW for BSF breeding to replace current treatment strategies. Under current hypothetical conditions, community-based MOW treatment may have a smaller environmental footprint than centralized treatment. Centralized treatment (S2) demonstrates distinct advantages in resource recovery efficiency and aquatic ecotoxicity mitigation, achieving the highest environmental credit for fossil resource conservation (ADPfossil: −59,232.6 MJ). It further excels in FAETPinf.: −8.2 kg DCB-eq, outperforming all decentralized alternatives. Conversely, decentralized treatments exhibit paramount strengths in climate change mitigation and human health protection: S7 (100 % composting) reduces GWP₁₀₀year by 97.4 % (from 49.3 to 1.3 t CO₂-eq) and TETP by 95.6 % (32.2 to 1.4 kg DCB-eq) relative to S2. Notably, S4 (75 % black soldier fly breeding and 25 % composting) transforms HTPinf. from a significant burden under S2 (1,262.9 kg DCB-eq) to a substantial environmental credit (−1,231.6 kg DCB-eq), representing a 197.5 % net reversal. Decentralized composting in high-density Chinese cities leverages underutilized community spaces (e.g., rooftops, marginal land) to overcome severe land constraints while enabling localized fertilizer reuse that eliminates transport emissions; however, its economic viability and social acceptance require hybrid frameworks integrating optimized community-scale preprocessing (e.g., BSF-enhanced

Fig. 7. Framework for Decentralized Community Composting Development. The term “DCT” refers to “decentralized treatment.” In the blue box, the various indicators are represented by different colored factors, which correspond to the recipients of the same color-coded indicators. (For interpretation of the references to color in this figure legend, the reader is referred to the web version of this article.)

## Page 12

biodrying) with centralized facilities' resource recovery capabilities, supported by bidirectional policy mechanisms like personal carbon accounting. In terms of using LCA in decision-making and policy-making, LCA studies should evaluate the economic and social implications of options to provide comprehensive decision indicators and aid in selecting the most sustainable alternative. The government, community, and residents play crucial roles in initiating decentralized municipal waste treatment.

CRediT authorship contribution statement

Jiatao Chen: Writing – review & editing, Writing – original draft, Visualization, Formal analysis, Data curation. Yuqing Ma: Formal analysis, Data curation. Lingxiao Wang: Data curation. Wenhai Luo: Writing – review & editing. Ruixue Chang: Writing – review & editing. Yanming Li: Writing – review & editing. Guoxue Li: Writing – review & editing. Weifeng Zhang: Writing – review & editing. Yangyang Li: Writing – review & editing, Supervision, Methodology, Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgments

The authors acknowledge the National Science and Technology Support Program of China (No. 2022YFD1900305), the Chinese Academy of Tropical Agricultural Sciences for Science and Technology Innovation Team of the National Tropical Agricultural Science Center (NO. CATASCXTD202412), the major science and technology project of Hainan Province in China (ZDKJ2021009), and the Professor workstation of China Agricultural University (No. 20210505). The authors acknowledge the Key Laboratory of Low-carbon Green Agriculture, Ministry of Agriculture and Rural Affairs of China. The authors are grateful to the Vanke Foundation for Public Welfare for their assistance with interviews and data collection.

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2025.115113.

Data availability

The data that has been used is confidential.

References

Anaya-Reza, O., Altamirano-Corona, M.F., Castelán-Rodríguez, G., García-González, S.A., Durán-Moreno, A., 2022. Techno-economic and environmental assessment for biomethane production and cogeneration scenarios from OFMSW in Mexico. Waste Biomass Valoriz. 13 (2), 1059-1075. https://doi.org/10.1007/s12649-021-01592-x.
Arcentales-Bastidas, D., Silva, C., Ramirez, A., 2022. The environmental profile of ethanol derived from sugarcane in Ecuador: a life cycle assessment including the effect of cogeneration of electricity in a sugar industrial complex. Energies 15 (15), 5421. https://doi.org/10.3390/en15155421.
Ascher, S., Li, W., You, S., 2020. Life cycle assessment and net present worth analysis of a community-based food waste treatment system. Bioresour. Technol. 305, 123076. https://doi.org/10.1016/j.biortech.2020.123076.
Bajón Fernández, Y., Soares, A., Villa, R., Vale, P., Cartmell, E., 2014. Carbon capture and biogas enhancement by carbon dioxide enrichment of anaerobic digesters treating sewage sludge or food waste. Bioresour. Technol. 159, 1-7. https://doi.org/10.1016/j.biortech.2014.02.010.
Barr, W., Landis, A., 2018. Comparative life cycle assessment of a commercial algal multiproduct biorefinery and wild caught fishery for small pelagic fish. The International Journal of Life Cycle Assessment 23 (5), 1141-1150. https://doi.org/10.1007/s11367-017-1395-7.
Bascietto, J., Hinckley, D., Plafkin, J., Slimak, M., 1990. Ecotoxicity and ecological risk assessment. Regulatory applications at EPA. Part 1. Environ. Sci. Technol. 24 (1), 10-15. https://doi.org/10.1021/es00071a001.
Batool, F., Kurniawan, T.A., Mohyuddin, A., Othman, M.H.D., Aziz, F., Al-Hazmi, H.E., Goh, H.H., Anouzla, A., 2024. Environmental impacts of food waste management technologies: a critical review of life cycle assessment (LCA) studies. Trends Food Sci. Technol. 143, 104287. https://doi.org/10.1016/j.tifs.2023.104287.
Bovea, M.D., Ibáñez-Forés, V., Gallardo, A., Colomer-Mendoza, F.J., 2010. Environmental assessment of alternative municipal solid waste management strategies. A Spanish case study. Waste Manag. 30 (11), 2383-2395. https://doi.org/10.1016/j.wasman.2010.03.001.
Cerda, A., Artola, A., Font, X., Barrena, R., Gea, T., Sánchez, A., 2018. Composting of food wastes: status and challenges. Bioresour. Technol. 248, 57-67. https://doi.org/10.1016/j.biortech.2017.06.133.
Chen, C.-C., Chen, Y.-T., 2013. Energy recovery or material recovery for MSW treatments? Resour. Conserv. Recycl. 74, 37-44. https://doi.org/10.1016/j.resconrec.2013.02.003.
Cherubini, F., Bargigli, S., Ulgiati, S., 2009. Life cycle assessment (LCA) of waste management strategies: landfilling, sorting plant and incineration. Energy 34 (12), 2116-2123. https://doi.org/10.1016/j.energy.2008.08.023.
Chu, Z., Fan, X., Wang, W., Huang, W., 2019. Quantitative evaluation of heavy metals' pollution hazards and estimation of heavy metals' environmental costs in leachate during food waste composting. Waste Manag. 84, 119-128. https://doi.org/10.1016/j.wasman.2018.11.031.
CML. (2016). CML-IA characterisation factors - Leiden University. [WWW Document]. Institute of Environmental Sciences. URL. https://www.universiteitleiden.nl/en/research/research-output/science/cml-ia-characterisation-factors.
da Silva, G.D.P., Hesselberg, T., 2020. A review of the use of black soldier fly larvae, hermetia illucens (diptera: stratiomyidae), to compost organic waste in tropical regions. Neotrop. Entomol. 49 (2), 151-162. https://doi.org/10.1007/s13744-019-00719-z.
Daskal, S., Asi, O., Sabbah, I., Ayalon, O., Baransi-Karkaby, K., 2022. Decentralized composting analysis model—benefit/cost decision-making methodology. Sustainability 14 (24), 16397. https://doi.org/10.3390/su14216397.
de Souza, L.C.G., Drumond, M.A., 2022. Decentralized composting as a waste management tool connect with the new global trends: a systematic review. Int. J. Environ. Sci. Technol. 19 (12), 12679-12700. https://doi.org/10.1007/s13762-022-04504-1.
Ebner, J.H., Labatut, R.A., Lodge, J.S., Williamson, A.A., Trabold, T.A., 2016. Anaerobic co-digestion of commercial food waste and dairy manure: characterizing biochemical parameters and synergistic effects. Waste Manag. 52, 286-294. https://doi.org/10.1016/j.wasman.2016.03.046.
Egas, D., Azarkamand, S., Casals, C., Ponsá, S., Llenas, L., Colón, J., 2023. Life cycle assessment of bio-based fertilizers production systems: where are we and where should we be heading? Int. J. Life Cycle Assess. 28 (6), 626-650. https://doi.org/10.1007/s11367-023-02168-8.
EPA. (2024). Advancing Sustainable Materials United States Environmental Protection Agency. Management: Facts and Figures 2021 (Report No. EPA 530-R-24-003). https://www.epa.gov/system/files/documents/2024-04/2021-ff-report.pdf.
Erses Yay, A.S., 2015. Application of life cycle assessment (LCA) for municipal solid waste management: a case study of Sakarya. J. Clean. Prod. 94, 284-293. https://doi.org/10.1016/j.jclepro.2015.01.089.
Evangelisti, S., Lettieri, P., Borello, D., Clift, R., 2014. Life cycle assessment of energy from waste via anaerobic digestion: a UK case study. Waste Manag. 34 (1), 226-237.

## Page 13

The text is a summary of the article "A Novel Approach to the Analysis of the Impact of COVID-19 on the Global Economy" by J. Chen et al. published in the journal "Waste Management" in 2021. The abstract of the article is as follows:

## Page 14

J. Chen et al.

