## Page 1

Sustaining regional infrastructure resiliency with externality for plastic waste circularity via geospatially-enhanced P-graph-life cycle optimization framework

Zhen Xin Phuang\textsuperscript{a}, Kun Sang\textsuperscript{b}, Xue-Chao Wang\textsuperscript{c,d}, Fengqi You\textsuperscript{e,f}, Kok Sin Woon\textsuperscript{a,}\textsuperscript{*}

\textsuperscript{a} School of Energy and Chemical Engineering, Xiamen University Malaysia, Jalan Sunsuria, Bandar Sunsuria, 43900, Sepang, Selangor, Malaysia
\textsuperscript{b} School of Humanities and Communication, Xiamen University Malaysia, Jalan Sunsuria, Bandar Sunsuria, 43900, Sepang, Selangor, Malaysia
\textsuperscript{c} State Key Laboratory of Earth Surface Processes and Resource Ecology, Faculty of Geographical Science, Beijing Normal University, Beijing, 100875, China
\textsuperscript{d} College of Resources Science and Technology, Faculty of Geographical Science, Beijing Normal University, Beijing, 100875, China
\textsuperscript{e} Systems Engineering, Cornell University, Ithaca, NY, 14853, United States
\textsuperscript{f} Robert Frederick Smith School of Chemical and Biomolecular Engineering, Cornell University, Ithaca, NY, 14853, United States

ABSTRACT

Global Plastic Treaty to end plastic pollution by 2040 expedites the international prevalence of circular plastic waste (PW) economy. Nevertheless, economic free-ridership (i.e., externality cost negligence) and haphazard infrastructure planning of the plastic PW value chain deteriorate the circular PW economy. P-graph optimization tool has recently gained popularity in solving waste-related dilemmas faced with economic concerns, whereas life cycle assessment (LCA) is reputable in assessing the environmental performance of waste management. A novel two-stage optimization framework integrating geospatial allocation assessment for PW facilities and the P-graph-life cycle optimization (P-graph-LCO) is proposed to improve the feasibility of optimal PW management solutions that consider externalities and geospatial restrictions. This study analyzes 97 local authority areas in Peninsular Malaysia. The proposed locations for mechanical recycling plants are the most among other facilities (i.e., 214) with higher suitability grades. Due to externality cost, PW footprints of landfills and incinerators overturn from positive gains to negative losses (−4.6M US\$2022 y\textsuperscript{−1} at maximum). Geospatial sensitivity analysis reveals that electrical substation accessibility affects the location-allocation outcomes of incinerator siting. The proposed landfills with minimum land size in 11 local authority areas succumb to high capacity vulnerability (i.e., 22,557 t PW y\textsuperscript{−1} ha\textsuperscript{−1}), whereas 100% of the proposed mechanical recycling plants remain below the capacity threshold (194 t PW y\textsuperscript{−1} ha\textsuperscript{−1}). Given the geospatial limitations of the optimal solutions, including incineration in PW management pathways from the P-graph-LCO method have proven unfeasible. This enhanced framework provides geospatially and socio-economically viable optimal solutions for sustainable PW infrastructure development that is highly integrative for municipality governance.

1. Introduction

In response to the Global Plastic Treaty’s collective call to end plastics pollution by 2040, the circular economy trend (EMF, 2020) has recently gained momentum in plastic waste (PW) value chain and business models (UNEP, 2022), underpinning the significance of Extended Producer Responsibility (EPR) scheme as an internationally-renowned and effective policy framework in addressing plastic pollution by incorporating environmental concerns into the PW stakeholders’ physical and financial responsibilities, from the plastic producers to the post-consumer end (OECD, 2016). The EPR scheme possesses superior strengths in formulating policy framework and delegating responsibility for material recovery and decarbonization, but it has drawbacks such as short-lived PW infrastructure symbiosis and economic loopholes (i.e., externality cost negligence) (Franca et al., 2021) obstructing the PW circularity progress and diversification of end-of-life options (Mong et al., 2024). PW heterogeneity demands treatment diversification to increase the upcycling recovery rate and minimize the value loss of PW in the transition from a linear to a circular value chain (Tiwari et al., 2023). The financial free-ridership caused by

\textsuperscript{*} Corresponding author.
\textsuperscript{E-mail address: koksin.woon@xmu.edu.my (K.S. Woon).}

https://doi.org/10.1016/j.jclepro.2024.144413
Received 8 July 2024; Received in revised form 13 November 2024; Accepted 4 December 2024
Available online 5 December 2024
0959-6526/© 2024 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

the externality costs exclusion, and the absence of infrastructure management measures have weakened the viability of the EPR scheme, leading to indirect environmental and economic repercussions, such as the PW accumulation in landfills (around 79% globally) (OECD, 2018), fragmented logistics coordination (Woon et al., 2023), and widespread financial bankruptcy among PW facility operators (Scott, 2024). Consequently, this reduces PW stakeholders' confidence in venturing into the circular PW economy (Si et al., 2024).

Sharing the common conundrums, the Global South countries, especially the Southeast Asian (SEA) region, suffer harder struggles in PW abatement due to the underdeveloped infrastructure and limited access to green investments and treatment technologies (Ng et al., 2023), as well as their position as PW import destinations (Liu et al., 2022). While ecological threats from PW mishandling are worrisome, incorporating externality cost and comprehensive infrastructure planning are equally important to ensure the global sustainability and adaptivity of PW circularity.

P-graph-geographical information system (GIS) studies have proliferated recently in waste management symbiosis to leverage logistic concerns (i.e., transportation routing, facility allocation) in process network optimization for supply-demand matching (Raimbault et al., 2020). GIS is also widely merged with life cycle assessment (LCA) (Cong et al., 2017) and optimization methods such as multi-criteria decision-making (MCDM) (Sambiani et al., 2023) to identify optimal PW management solutions from the compromising characteristics, such as environmental, economic, and geospatial interventions. Externality cost is vital in EPR financing (Google Inc., 2022). While externality cost is included in LCA studies, it is often analyzed separately from conventional life cycle costing (Zhang et al., 2020). Besides, the inclusion of externality cost in optimization processes and GIS assessment is unprecedented because of the sophisticated calculation methods required for this cost component (Hannan et al., 2020).

By compiling 36 past studies on GIS-MCDM, P-graph-GIS, and LCA-GIS assessments for waste management, below are the following research gaps have been identified from the literature review analysis (refer to Table A.1):

1. Externality cost in GIS-based optimization studies is scarce. Certain studies included the externality cost of GHG emissions but dismissed potential externality costs from other polluting emissions (e.g., air particulate matters and chemical leakage). For instance, Riera et al. (2023) applied GIS-MCDM to identify the appropriate choice of agro-industrial waste sinks to produce bioplastics without considering externality costs.
2. The spatio-temporal effect on the vulnerability of waste facility allocation has not been assessed or measured. The majority of the past studies overlooked the spatio-temporal effect in waste infrastructure location-allocation.
3. Environmental assessments in P-graph-GIS studies were limited to evaluating GHG emissions without considering impacts on human health and the natural ecosystem. For example, in investigating the optimization of the biomass supply chain, Kodba et al. (2023) included only one environmental indicator: the impact of GHG emissions resulting from the entire life cycle.
4. Most P-graph-GIS and LCA-GIS assessments focused only on route optimization between PW hotspots and existing treatment facilities, but location-allocation analysis to propose suitable sites was not conducted. Facility location-allocation optimization at the initial stage of infrastructure configuration enables the strategic propositions of other supporting logistics and services (Uddin and Wartinichai, 2020).

To bridge the aforementioned research gaps, a novel two-stage optimization framework to identify PW facility locations with varying suitability grades under externality effects is configured by integrating a geospatial planning assessment (investigating 9 to 10 criteria) with the P-graph-LCO method developed by Phuang et al. (2023) that generates optimal PW management solutions. The previous studies reveal the severe negligence of externality cost and geospatial location allocation for optimized PW management, further limiting the feasibility of the proposed solutions in real-life applications. Like most countries, Malaysia's local authority areas possess central governance for waste handling and processing within their jurisdictions (Ooi et al., 2024). Apart from achieving the primary objective, this is the first study to observe the optimal PW facility allocation at the municipality level throughout a specified region. The PW footprint of the proposed facility locations is computed and mapped for 97 local authorities in Peninsular Malaysia to observe the effect of externality costs on the choice of PW facilities for PW infrastructure planning. Inheriting the existing methodological advantages of P-graph-LCO, this two-stage optimization framework considers the geospatial feasibility of the optimal solutions and the delegation of financial responsibility among PW stakeholders, offering practical policy recommendations on circular PW management and land-system improvement for PW infrastructure resiliency. This study's research outcomes align with SDG 11 (Sustainable cities and communities) and SDG 12 (Responsible consumption and production), bolstered by externality and geospatial considerations in EPR-supported PW handling measures.

2. Methods and modeling formulation

2.1. Research framework

Combining the methodological advantages of geospatial location suitability assessment and P-graph-life cycle optimization (P-graph-LCO), this synergized framework (Fig. 1) utilizes geospatial criteria as the limiting factors to measure the feasibility of the proposed optimal PW management solutions. The key functions of the main components (i.e., location suitability analysis and P-graph-LCO) within the integrated framework are explained in Sections 2.3 and 2.4. The two-stage optimization framework demonstrates the following technical strengths in overcoming the logistic and supply-demand challenges often restricted by geospatial constraints associated with public health, public infrastructure, and natural geography criteria:

- Optimal solutions from environmental and economic benefits trade-off for circular PW management adhering to the EPR scheme;
- Location optimization and spatial planning for PW facilities (i.e., landfill, mechanical recycling plant, incinerator) related to the available optimal solutions and identified geospatial concerns;
- Externality accounting for the optimal solutions from P-graph-LCO and geospatial suitability assessment;
- Spatio-temporal vulnerability assessment for proposed PW facilities.

2.2. Data acquisition and pre-processing

Aligning with the two-stage optimization approach, data acquisition and pre-processing for this study are conducted separately for Phase 1: Geospatial mapping and Phase 2: P-graph-LCO. In Phase 1, geospatial characterization data such as the PW generation by municipality, population distribution, in-land roads, geographical characteristics, and coordinates of PW management infrastructure are sourced from governmental data hubs, academic literature, and credible sources (e.g., UN geodatabase, DIVA-GIS database). Geospatial-related data inventory and mapping are detailed in Supplementary Materials A. The multi-criteria evaluation to determine geospatial criteria weightage mainly endorsed by expert opinions via survey questionnaires. Details of the survey questionnaire, including respondents' background and pairwise comparison questions, are provided in Supplementary Materials A. The criteria scoring tables (Tables A.2-A.4) containing the constraints applied to each sub-criterion are also available in Supplementary Materials A.

## Page 3

Fig. 1. Geospatially-supported P-graph life-cycle optimization framework. Note: Phase 2 (P-graph life-cycle optimization, i.e., P-graph-LCO) of this two-stage optimization framework is explained briefly in this paper as the discussion content in Phase 1 (Geospatial site optimization) is the key merging joint for investigation in this study. The step-by-step procedures to generate optimal PW management pathways via P-graph-LCO (i.e., Phase 2) are instructed in the study by Phuang et al. (2023).

P-graph LCO demands life-cycle input and output data of the important stages (i.e., PW collection, segregation, transportation, and end-of-life options) occurring within the defined system boundary to construct PW footprint optimization. Most of the data for environmental assessment are extracted from the Ecoinvent database and academic literature, while the economic-related data are primarily sourced from governmental reports and websites, which can be readily found in the study by Phuang et al. (2023). The conversion factor to perform externality cost (i.e., environmental impact monetization) calculation is obtained from the Environmental Prices Handbook initiated by CE Delft (de Bruyn et al., 2018).

2.3. Phase 1: Geospatial mapping and location optimization

Geospatial mapping and location optimization are complementary functions of the P-graph-LCO framework proposed by Phuang et al. (2023). Before facility location optimization, the geospatial characterization of the study area, represented through PW generation amount, is mapped out through ArcGIS Pro 3.1 software, establishing PW index mapping at the municipality level within the studied region. Excluding the conflicting environmental and economic influences already optimized in the P-graph-LCO to prevent double-counting, this phase optimizes and identifies the potential locations with varying suitability degrees to be allotted for the PW facilities deemed desired for the optimal solutions.

2.3.1. Multi-criteria evaluation via expert interview

An expert interview encompassing 26 individuals from the academic, governmental, industrial, and non-governmental organization sectors with three to 10 years of professional experience is carried out via a survey questionnaire (refer to Appendix A.3) to determine the geospatial criteria affecting the siting allocation of the PW facilities. The expert interview intends to identify the main geospatial criteria and subcriteria affecting the infrastructure allocation by collecting their professional opinions in PW management, except for concerns already optimized in the P-graph-LCO method. Supported by the study of Ozturk and Karipoglu (2023), the sampling size of two to nine interview candidates with highly matching profiles with the identified issues to be solved in the analytical hierarchy process (AHP) is adequate. The questionnaire design revolves around three primary concerns recommended by expert opinions and past similar studies such as natural geography (i.e., three subcriteria), public infrastructure (i.e., four subcriteria), and public health (two subcriteria) (Silva et al., 2022), in which these criteria are being compared pairwise for the AHP method championed by Saaty (2008). Containing 42 pairwise comparison questions, the multi-criteria evaluation attempts to collect the interviewees’ responses based on the significance of the concerning criteria. A consistency ratio checking (i.e., performing below the 0.10 threshold value) for the significance weightage assignment is subsequently carried out to measure the judgement reliability of the interviewees (refer to Supplementary Materials B). To double-verify the experts’ interview responses, the experts answered the survey questionnaire under the guidance and assistance of the researchers.

2.3.2. Weighted overlaying analysis through fuzzy analytical hierarchy process

By utilizing the geospatial criteria proven essential, multi-criteria evaluation based on the survey questionnaire response from experts and fuzzy analytical hierarchy process (FAHP) for weighted overlaying analysis (WOA) is performed to assign relative significance weight upon the chosen geospatial criteria (Figs. A.1-A.4) determining facility location suitability, as shown in Fig. 1. Emerging significantly in geospatial location-allocation studies, AHP is the most common MCDM method to assign significance weightage upon the investigated criteria in the decision-making process of sustainability engineering (Stojčić et al., 2019). Fuzzy logic is incorporated with the AHP to account for

## Page 4

uncertainties arising from the conventional decision-making process through the membership function (Song et al., 2021). The triangular membership function is chosen as it is the most preferred membership function according to the nature of this study (Coffey and Claudio, 2021). Eqs. (1)–(6) detail the FAHP calculation to determine the geospatial criteria weightage (Shapiro and Koissi, 2017).

\[
\tilde{A}^k = \begin{bmatrix}
\tilde{d}_{11}^k & \tilde{d}_{12}^k & \cdots & \tilde{d}_{1n}^k \\
\tilde{d}_{21}^k & \cdots & \cdots & \tilde{d}_{2n}^k \\
\vdots & \ddots & \ddots & \vdots \\
\tilde{d}_{n1}^k & \tilde{d}_{n2}^k & \cdots & \tilde{d}_{nn}^k
\end{bmatrix} \quad (Eq. 1)
\]

\[
\tilde{d}_{ij} = (l_{ij}, m_{ij}, u_{ij}) = \left( \min \left( \frac{l_{ij}}{n} \right), \text{average} \left( \frac{m_{ij}}{n} \right), \max \left( \frac{u_{ij}}{n} \right) \right) \quad (Eq. 2)
\]

\[
\tilde{A} = \begin{bmatrix}
\tilde{d}_{11} & \cdots & \tilde{d}_{1n} \\
\vdots & \ddots & \vdots \\
\tilde{d}_{n1} & \cdots & \tilde{d}_{nn}
\end{bmatrix} \quad (Eq. 3)
\]

\[
\tilde{r}_i = \left( \prod_{j=1}^{n} \tilde{d}_{ij} \right)^{\frac{1}{n}}, i = 1, 2, \ldots, n \quad (Eq. 4)
\]

\[
\tilde{w}_i = \tilde{r}_i \otimes (\tilde{r}_1 \oplus \tilde{r}_2 \oplus \ldots \oplus \tilde{r}_n)^{-1} = (l_{w_i}, m_{w_i}, u_{w_i}) \quad (Eq. 5)
\]

\[
M^i = \frac{l_{w_i} + m_{w_i} + u_{w_i}}{3}
\]

\[
N_i = \frac{M_i}{\sum_{i=1}^{n} M_i} \quad (Eq. 6)
\]

Where \(\sum_{i=1}^{n} N_i = 1\)

\[
\tilde{A}^k = \text{Pairwise comparison matrix based on triangular membership function}
\]

\[
i = \text{Geospatial sub-criterion}
\]

\[
\tilde{d}_{ij} = \text{Triangular fuzzy numbers}
\]

\[
\tilde{r}_i = \text{Geometric mean of fuzzy comparison values for criterion } d_{ij}
\]

\[
\tilde{w}_i = \text{Aggregated fuzzy weight of each criterion}
\]

\[
M^i = \text{De-fuzzification of fuzzy weight}
\]

\[
N_i = \text{Relative weight for } M^i
\]

Weighted overlaying assessment:

\[
\sum_{i=1}^{n} GC_i = \sum_{a=1}^{n} N_a PH_a + \sum_{b=1}^{n} N_b PH_b + \sum_{c=1}^{n} N_c NG_c \quad (Eq. 7)
\]

Where:

\[
GC_i = \text{Geospatial criteria for } i \text{ facility location}
\]

\[
N_a = \text{Relative weight of significance for public health}
\]

\[
N_b = \text{Relative weight of significance for public infrastructure}
\]

\[
N_c = \text{Relative weight of significance for natural geography}
\]

To identify the suitable locations for PW facilities via WOA, Eq. (7) is computed and processed in ArcGIS Pro 3.1 to classify the suitable locations into five suitability grades, as shown in Table 1. On the other hand, restricted zones (i.e., locations forbidden from analysis) are exempted from the WOA. Classifying suitable locations into five grades is done to show uniformity with interview responses designed based on the 1-3-5-9 Saaty's scale. This scaling method is commonly applied in

Table 1
Definition of the suitability grades.

| Suitability Grade | Definition |
|-------------------|-----------|
| 1                 | Least suitable location |
| 2                 | Less suitable location |
| 3                 | Moderate location |
| 4                 | More suitable location |
| 5                 | Most suitable location |

FAHP studies (Demesouka et al., 2014).

2.4. Phase 2: P-graph-life cycle optimization

Contributing optimal PW management solutions to Phase 1, P-graph-LCO serves as an efficient and enhanced LCA-based optimization tool. It generates numerous PW management pathways via an accelerated branch-and-bound algorithm, demonstrating strengths in finding an environmental-economic balance by (1) monetizing environmental impact, (2) maximizing PW footprint (i.e., summation of externality and budget costs), (3) graphically representing optimal and near-optimal solutions, and (4) delegating stakeholders' financial responsibilities. Unlike the economic assessment in past life cycle costing studies, the P-graph-LCO framework incorporates externality costing in the PW management pathway optimization via PW footprint. PW footprint (Eq. (8)), inspired by Klemes et al. (2020), resulting from the life-cycle environmental and economic assessment, is the primary objective function for P-graph optimization.

\[
PWF_n, (US\$_{2022} / tPW) = \sum_{i=1}^{n} (Rev_n + Ext_n - OPEX_n - CAPEX_n) \quad (Eq. 8)
\]

Where:

\[
Rev = \text{Expected profit from the secondary products}
\]

\[
Ext = \text{Expected gain (+) or loss (-) of economic welfare that occurs when one additional kilo (1 kg) of the pollutant enters the environment. The externality gain represents the economic welfare gain from environmental saving, while the externality loss represents the economic welfare loss from environmental damages.}
\]

\[
OPEX = \text{Expenditure in waste management operation and transportation between the stages within the system boundary}
\]

\[
CAPEX = \text{Fixed assets of waste management facilities and other important components}
\]

\[
n = \text{(landfill pathway, mechanical recycling pathway, incineration pathway)}
\]

Despite the evident advantages of P-graph-LCO by Phuang et al. (2023), the integrated framework requires elaborated improvement to counter real-life technical barriers (e.g., population distribution, PW generation hotspot identification, supply-demand coordination, and geographical challenges). Geospatial characterization and assessment in Phase 1 can compensate for the P-graph-LCO method's stated limitations.

2.5. Post-optimization analysis and interpretation

To validate the adaptability and resiliency of the proposed two-stage optimization framework, an in-depth post-optimization analysis is conducted, centralizing on:

1) Geospatial criteria sensitivity analysis for location suitability
2) PW footprint mapping for potential facility
3) Spatio-temporal vulnerability benchmarking for the potential facility.

Mapping the PW footprint of a potential PW facility at the munic-

## Page 5

Table 2 describes the case scenarios adapted for the geospatial criteria sensitivity analysis. Eq. (9) calculates the relative sensitivity coefficient of the case scenarios (i.e., ECW, ES_R, LU_A, and AQ_C) against the business-as-usual scenario.

\[
SC_{s,g} = \frac{SL_{s,g} - SL_{k,g}}{SL_{k,g}} \times 100\%
\]

Where:

\[
s = \text{Case scenarios (ECW, ES_R, LU_A, and AQ_C)} \\
g = \text{Suitability grade (2, 3, and 4)} \\
SC_{s,g} = \text{Sensitivity coefficient of case scenario } s \text{ at suitability grade } g \\
SL_{s,g} = \text{Number of suitability grade } g \text{ locations produced from case scenario } s \\
SL_{k,g} = \text{Number of suitability grade } g \text{ locations produced from business-as-usual scenario}
\]

Circularity efficacy and logistics planning of PW supply chain ecosystem are largely affected by spatio-temporal variations (Karimi et al., 2022). Under the impetus of the Global Plastics Treaty to end plastics pollution by 2040, a capacity vulnerability assessment at the municipality level for proposed suitable locations within the studied region is designed to harness the capacity tolerance of PW facilities against the increasing PW generation from 2025 to 2050. The capacity vulnerability assessment for the suitable PW facility locations in 2025, 2030, 2040, and 2050 is computed using the following indicator (Eq. (10)):

Table 2

Case study scenario description for geospatial criteria sensitivity analysis.

| Case study scenario | Description |
|----------------------|-------------|
| Business-as-usual (BAU) | Geospatial criteria weightage is determined based on the responses from an expert interview survey. |
| Equal criteria weight (ECW) | All geospatial criteria weightage is assumed identical (i.e., acting as a control study) (Eghetsadifard et al., 2020). |
| Removal of electricity substation (ES_R) | One of the public infrastructure criteria for incinerator placement - distance from electrical substation is removed from FAHP evaluation. This criterion is removed to verify the influence of inaccessibility to electrical substations on incinerator allocation (Rajakal et al., 2024). |
| Addition of land use (LU_A) | Unidentified land in the land use map is presumed to have a suitability grade of 3 (i.e., moderate) instead of being exempted from assessment. |
| Stricter standard for air quality (AQ_C) | The air quality standard applied in this scenario is reclassified into 5 classes based on the study region's average air pollution index (API) without adhering to Malaysia's API standard (DOE, 2024). |

Where:

\[
CV_{n,y} = \frac{\sum_{i=1}^{n} M_y}{\sum_{i=1}^{n} C_n}
\]

(Eq. 10)

According to the interpretation of the post-optimization results, custom-tailored technical and policy recommendations on mandatory EPR scheme implementation in sustainable PW circularity are deduced correspondingly.

2.6. Case study description: Plastic waste facility planning in Peninsular Malaysia

Malaysia, ranked as the top PW importer in SEA, imported 351,000 t of PW primarily from developed countries in 2022 (Ng et al., 2023). This figure represents nearly 70% of the nation's PW generation. It is expected to escalate without restrictive measures on PW import management in response to the aftereffect of the China PW import ban in 2018. Given that PW import to Malaysia is inevitable, the Malaysian government considers the seemingly transboundary waste-handling menace a billion-worth industrial prospect (FMT, 2021). Malaysia domestically generates approximately 101,000 t PW while importing PW from several developed nations such as the United States, Netherlands, Japan, etc. The Malaysian government is urged to configure a nationwide sustainable and influx-adaptive circular PW ecosystem to counteract the continuous large PW inflow. Nevertheless, Malaysia's circular PW ecosystem remains crippling and unsystematically regulated due to techno-economic and logistics challenges (e.g., non-compliant PW facility siting, unplanned logistics arrangement, immature PW economic modelling, and supply-demand incoordination). A strategic and eco-efficient location-allocation of PW facility favoring recommended optimal PW diversification pathways is urgently needed.

Peninsular Malaysia, which generates almost 71% of the nationwide PW, comprises 97 local authority areas as of 2024. Waste management is primarily governed by the local authority areas in the 11 states in Peninsular Malaysia: Perlis, Kedah, Pulau Pinang, Perak, Selangor, Negeri Sembilan, Melaka, Johor, Pahang, Terengganu, and Kelantan. As of 2022, there are 83 operating landfills and 40 mechanical recycling plants in Peninsular Malaysia, respectively (SWCorp Malaysia, 2024). All information about 134 PW facilities and 535 collection centers is sourced from governmental data hubs (SWCorp Malaysia, 2024). Fig. 2 illustrates the PW index of the local authority areas in Peninsular Malaysia, showing that most areas with above-average PW index (i.e., >4774 t PW y⁻¹) are located within state cities and the west coast.

Below are the assumptions made in the context of Peninsular Malaysia for the modeling formulation of the two-stage optimization:

1) As the bottom-top data for PW facilities in Malaysia is scarce, the individual PW footprint calculation for three PW facilities is computed based on the municipality-level annual PW indices and national-level conversion factors in operating, capital, and externality costings (i.e., environmental impact measurement and economic performance).
2) Certain geospatial data in Malaysia is constantly improving and remains undisclosed to the public; therefore, the detailed information regarding hydrography and hypsography mapping are compensated with the mapping of natural water bodies with properly designated buffer areas to prevent the risks of water contamination since

## Page 6

Fig. 2. PW index by local authority areas in Peninsular Malaysia.

Malaysia currently relies mostly on surface water for drinking sources (MalaysiaKini, 2022).

3) The mapping of electrical substations is mainly comprised of the electrical substations listed by the Sustainable Energy Development Authority (SEDA). Malaysia is technically viable for electricity generation from renewable energy technologies (e.g., large-scale solar sites, waste-to-energy plants, biogas energy plants) (SEDA, 2020).

3. Results and discussion

3.1. Geospatial weight variation in location-allocation

Further refining the experts’ viewpoint with FAHP, the relative weights of significance assigned to each sub-criterion classified under natural geography, public health, and public infrastructure are tabulated in Table 3. The ‘Public Infrastructure’ criterion is the most significant geospatial consideration for the location-allocation of landfill (50%) and mechanical recycling plant (52%). However, for incinerators, ‘Public Health’ is prioritized (47%) over the other main geospatial criteria because the public is concerned about toxic emissions (i.e., dioxins, furans) from these facilities (Woon and Lo, 2016). In terms of ‘Public Infrastructure’, the distance from PW hotspots and collection sites accounted for 64-89% of the main criterion’s overall weight in the location-allocation assessment of the three investigated PW facilities. In contrast to the ‘Public Infrastructure’ sub-criterion weight assignment for the other PW facilities, the electrical substation emerges as the second-most prioritized infrastructure (26%) for incineration siting compared to the road network and PW collection centers, which have 3% and 13% lower significance, respectively.

All PW facilities allocation prioritizes ambient air quality over buffer distance from populated areas, but landfill siting emphasizes higher significance (39%) in the buffer distance from populated areas when

Table 3
Weightage allocation for the geospatial criteria of the PW facilities.

| Criteria | Weighting (%) |    |    |
|----------|---------------|-----|-----|
|          | Landfills     | Mechanical Recycling | Incinerator |
| Natural Geography | 15 | 14 | 11 |
| Steep and Elevation | 6 | 6 | 7 |
| Buffer distance from natural water bodies | 36 | 34 | 35 |
| Land type for facility construction | 12 | 14 | 15 |
| Distance from the permanent reserve forest | 45 | 46 | 43 |

| Public Health | 35 | 34 | 47 |
| Buffer distance from populated areas | 37 | 29 | 29 |
| Air quality | 63 | 71 | 71 |

| Public Infrastructure | 50 | 52 | 42 |
| Distance from road network | 13 | 14 | 10 |
| Distance from PW collection site | 28 | 29 | 23 |
| Distance from PW hotspots | 59 | 57 | 41 |
| Distance from electrical substation | N/A | N/A | 26 |

Note: The percentage values bolted in the table represent the global weight of the geospatial criteria (i.e., natural geography, public health, public infrastructure), whereas the non-bolted percentage values are the local weight of the geospatial sub-criteria.

a This signifies non-applicable as the specified sub-criterion does not bear importance for the respective facilities.

compared to the other two PW facilities (29%) due to its notoriety as landscape eyesore and contagious disease breeding ground (Woon and Lo, 2014). The relative significance of natural geography sub-criteria

## Page 7

adheres to the same magnitude order across all investigated PW facilities; the following criteria are arranged in the order of increasing weights: steep and elevation < land type for facility construction < buffer distance from natural water bodies < distance from permanent reserve forest and protected areas. Unlike the criteria weight determination process in past similar studies (Torkayesh et al., 2021; Silva et al., 2022), environmental and economic interventions are excluded from this assessment since these two conflicting interventions are optimized in the P-graph LCO method, where only logistic-based geospatial concerns are filtered for significance weighting.

3.2. Location suitability analysis for plastic waste facilities

By overlaying the individual maps of the considered geospatial criteria (Supplementary Material A) with their designated significance weightage (Table 3), the proposed PW facility locations are mapped in Fig. 3(a)–(c), respectively. Aligned with the research outcomes by Civancik-Uslu et al. (2021), the mechanical recycling plant is the preferred PW facility compared to the remaining facilities, with 214 locations identified as suitable for allocating this facility. Among them, 119 locations are classified under the suitability grade of 3 and 93 locations are classified under the suitability grade of 4. Second to the mechanical recycling plant, the landfill has a moderately high number of suitable sitting locations (i.e., 135), 98% higher than the incinerator. Compared to the existing facilities, excluding the incinerators, the proposed suitable PW facilities resulting from the location-allocation analysis are placed at least 20 km-radius from the nearest similar existing facilities within the bounded municipal, justifying that there are alternative locations which are more geospatially strategic and eco-efficient than the existing facilities. Peculiar to the rest, the proposed locations for incinerators are mostly in-land and own a suitability grade of 4, opposing to 50% of the suggested locations for the existing incinerators (i.e., the only exceptions are the Ladang Tanah Merah incinerator and Cameron Highland incinerator). Primarily dictated by the significance weightage of the geospatial criteria and the criteria’s suitability constraints, the research outcomes are presumably sensitive to the geospatial sub-criteria with strong influence (i.e., 15–71% of relative local significance).

In Fig. 3 (c), the concentration of the suitability locations for landfills across suitability grades 2 to 4 is identical to that of the mechanical recycling plant. The suitable locations determined for the PW facilities are distributed at different suitability grades but condensed specifically at suitability grade 3 (Fig. 4(a) and (b)). Primarily influenced by the geospatial criterion ‘Distance from PW hotspots’, the proposed locations of the PW facilities (except for the incinerators that prioritize Public Health criterion) are dispersed within densely-populated residential areas, positively correlating with the PW index of the municipalities. The WOA reveals that the suitable locations of grades 1 (Least suitable) and 5 (Most suitable) are unavailable, given the constraints from the geospatial criteria. A geospatial criteria sensitivity analysis in Section 3.3 is projected from this assessment by adjusting the variation of sensitive criteria for further investigation.

3.3. Geospatial criteria sensitivity analysis

3.3.1. Equal weight assumption for all criteria (ECW)

Assuming all geospatial criteria bear the same significance weight, the location suitability assessment in this scenario secures a constant number of suitable locations for all PW facilities levelling against the BAU condition. Though remaining constant, the distribution of suitable locations across different scales deviates, as observed in Fig. 5(a)–(c). Equating the significance weight for all criteria, the number of suitable locations under grade 4 reduces drastically by 50–82% across all PW facilities, with landfills experiencing the highest loss of grade 4 suitable locations. Meanwhile, the suitable locations for landfill and mechanical recycling plants in grades 2 and 3 increase to 44–70%. One of the proposed locations for incinerator siting is shifted from the suitability grade 4 to 3. The sensitivity coefficient of the grade 2 proposed locations for mechanical recycling is higher than those of grades 3 and 4. The analysis outcomes in this case scenario emphasize the essentiality of assigning weightage variation among the geospatial criteria to avoid losing potential locations of higher suitability.

3.3.2. Removal of electricity substation (ES_R)

The location of the electricity substation affects the economic viability and transmission efficiency of the electricity generated from plastic waste-to-energy plants (Abushammala et al., 2022). As clarified in Section 2, the electrical substations considered for the location-allocation analysis are limited to those authorized by the Ministry for electricity generation from renewable energy. Upon removing electricity substations as a concerning criterion, the electricity substation presumably has higher accessibility; the suitable incinerator locations demonstrate steep increments, approximating a 20-fold hike. A total of 214 suitable locations for incinerator are determined, of which 101 and 113 locations fall under grade 3 and 4 suitability, respectively. Coincidental with the suitable locations identified for the mechanical

## Page 8

recycling plant, this phenomenon can be explained by the identical siting requirements between these two PW facilities (Tables A.2-A.4). Mechanical recycling plant and landfill remain unaffected by this geospatial criterion, but this case reveals that the availability and accessibility of electrical substations mainly restrict the potentially suitable locations for the incinerator. Fig. 5 (d) illustrates the impact of this criterion's removal, triggering a sensitivity coefficient of 55–101 upon the total number of proposed locations. Echoing the Malaysian government's promotion of incineration technologies for energy generation since 2018, improved accessibility to electrical substations is crucial for the incineration technologies rollout (Malay Mail, 2018). Electricity grid decentralization via microgrids can be introduced to increase the electricity distribution reach to end-users from PW incinerators (Pal and Bhattacharjee, 2020).

3.3.3. Addition of land use availability (LU.A)
Land use categorization and availability significantly impact the number of suitable locations. According to Kaelin et al. (2021), Malaysia's land use types include agriculture, rural, urban, commercial, industrial, and other unclassified arable lands (Supplementary Materials A). Considering unclassified land types under the 'moderately suitable' category for location-allocation analysis, there is an overall surge of 50–94% in the total number of suitable locations for all PW facilities (Fig. 5), in which mechanical recycling plants experiencing the largest growth (an increase of 184 units). Due to the restrictions from electrical substations, the growth in suitable incinerator locations is minimal, increasing from two to five units. Despite the evident growth of the total suitable locations for all PW facilities, most of the proposed suitable locations for mechanical recycling plants and landfills are concentrated at grade 3, whereas the incinerators are outliers (three out of five units are classified under grade 4). Land use planning and utilization are key factors influencing the expedition of circular PW ecosystem development. Thus, the Malaysian government is recommended to clearly outline and recategorize the land use types with no specific usage according to their appropriate purposes.

3.3.4. Stricter requirement for air quality (AQ.S)
In the BAU scenario, air quality classification is referred to the international standard requirement for the air pollution index (API). The average API for each state is collected from DOE (2024), with all the states showing 'Good (Low pollution without any bad effect on health)' and 'Moderate (Moderate pollution that does not pose any bad effect on health)' performance in terms of API. Although the average API is acceptable across all states, rare occasions occur as certain densely populated and economically extensive areas degrade the surrounding air quality to the 'Unhealthy (Worsen the health condition of high-risk people who people with heart and lung complications)' level over a few months. To examine the influence of air quality standard on the

## Page 9

location-allocation assessment, the API performance of all states is reclassified into five grades based on the national average statistics, further narrowing down the air quality requirements for assessment. Around 12–51 suitable locations for mechanical recycling plant and landfill classified under grade 4 descend to grades 2 and 3 after the air quality requirement becomes more stringent. The national emission standard and air pollution control system for waste-to-energy incinerators should be specifically improved to mitigate this issue (Chin et al., 2023). Unexpectedly, the suitable locations for the incinerator remain unchanged despite the stricter air quality standard requirement, further proving that the electrical substation accessibility is a more influential limiting criterion as compared to the air quality requirement.

3.4. Plastic waste footprint externalization influences infrastructure sustainability

PW footprint with and without externality consideration can potentially affect the infrastructure sustainability of a national-scale circular PW ecosystem. Parlato et al. (2020) geospatially characterized the annual PW index (ranging from 976 to 2484 kg ha\(^{-1}\) y\(^{-1}\)) of the agricultural PW (i.e., the crop-shelter coverage applied for the greenhouses system) in southern Italy provinces, emphasizing the importance of compiling PW index for waste management at the provincial level. Nevertheless, the PW index for the agricultural PW did not account for the environmental and economic impacts that might affect the viability of this index for circular waste management.

Closely corresponding with the obtained PW index, Fig. 6(a)–(d) maps the distinct differences of utilizing the PW footprint under the circumstances with and without externality to measure the life-cycle eco-efficiency variation of the proposed suitable locations for PW facilities at the municipality level in Peninsular Malaysia. Besides the proposed locations for the mechanical recycling plant (refer to Fig. A.5), the PW footprint mapping for the proposed incinerator and landfill exhibits a reversed results trend when externality cost is considered. Contrary to the mechanical recycling plants, the PW footprint potential of the proposed incinerators and landfill experiences remarkable overturn, where the national PW footprint of incinerators and landfills across the municipalities dives from 65K to \(-30.7\)M US\$2022 y\(^{-1}\) and 1130 to \(-4.6\)M US\$2022 y\(^{-1}\) when externality cost is included, respectively. The divergence to a negative PW footprint is largely caused by the non-negligible environmental liability induced by the incinerators and landfills. Most LCA-GIS studies on PW management focus on the conventional costing of the infrastructure, which guarantees the return on investment (Cong et al., 2017), but externality cost is oftentimes neglected, thus distorting the circulation of PW value chain financial sustainability.

3.5. Spatio-temporal vulnerability assessment from 2025 to 2050

After identifying the potential locations of varying suitability grades and evaluating the PW footprint of the proposed PW facilities, a spatio-temporal vulnerability assessment for the proposed PW facilities is carried out to measure the accommodability of the facilities until 2050 and the possibility of PW generation exceeding their operating threshold. According to the findings by Zhang et al. (2024), land utilization planning is identified as the key challenge in siting waste facilities, in which this factor varies the number of suitable locations for the intended waste facilities. The land size variation (i.e., minimum, average, maximum) required for each type of PW facility in Peninsular Malaysia is compiled in Supplementary Material B. Utilizing land size requirement as the benchmarking pointer and the speculated population from 2025 to 2050 (refer to Supplementary Materials B for the

## Page 10

extrapolation calculation), the capacity vulnerability of the proposed PW facility locations is computed (Fig. 7(a)–(c)). From 2030 to 2050, the national PW generation is expected to increase by 20%, and the proposed locations are expected to meet the supply. The local authority areas in Johor (29 locations) and Pahang (79 locations) states have the highest number of proposed locations. From the perspective of municipality level, the proposed landfills of minimum land size in 11 out of 50 local authority areas are anticipated to exceed the vulnerability threshold (22,557 t PW \(y^{-1} \text{ ha}^{-1}\)) by 2050, in which eight local authority areas in Johor state have already exceeded the vulnerability threshold since the beginning. This phenomenon requires urgent attention from the authorities of the specified local authority areas to

## Page 11

monitor the PW generation. Only one proposed landfill location in Kulai district begins to exceed the vulnerability threshold when the average land size (14–150 ha) is used for capacity vulnerability computation. Almost 92% of the proposed landfill locations are below the minimum capacity threshold (194 t PW y\(^{-1}\) ha\(^{-1}\)) when the average land size is involved in capacity vulnerability computation. As for the mechanical recycling plant, 100% of the proposed mechanical recycling plants are below the minimum capacity threshold (194 t PW y\(^{-1}\) ha\(^{-1}\)) when the maximum (11 ha) and average land size (2.18 ha) are used for capacity vulnerability assessment. When the minimum land size (0.14 ha) is acquired for capacity vulnerability computation, the proposed mechanical recycling plants in the Kulai district exceed the maximum capacity.

## Page 12

threshold (200,750 t PW y\(^{-1}\) ha\(^{-1}\)) since the beginning, whereas those in Ipoh city are expected to exceed the threshold by 2025 (Fig. 8 (b)). The key findings indicate that the proposed PW facilities can accommodate the increasing PW in most local authority areas, except for several densely populated areas (e.g., Kulai, Ipoh), where even the minimum land size is insufficient.

3.6. Geospatial optimization on externalized optimal solutions

Rendering to the optimal solutions generated from the P-graph-LCO framework in previous study (Phuang et al., 2023), the geospatial assessment in the two-stage optimization further inspects the feasibility of the optimal solutions by considering geographical factors and supply-demand coordination in the PW infrastructure design and planning. Controlled by real-life constraints (e.g., policy targets, marketability of recycled plastics), the optimal PW management pathways recommended for the integrated scenario (i.e., integration of the baseline scenario and preferred scenario) are: (1) 40% mechanical recycling + 60% landfills, and (2) 9.2% mechanical recycling + 30.8% incineration + 60% landfills, both with PW separation as the pre-treatment process. The emphasis on PW recycling as the dominant pathway coincides with the investigation by (Eghbali et al., 2022). Assuming the national PW generation in 2024 is 907,971 t PW y\(^{-1}\) and considering the research outcomes from the geospatial location optimization of the BAU scenario, only the first optimal solution (40% mechanical recycling + 60% landfills) is applicable while the sub-optimal solution is impossible where the available proposed locations cannot fully accommodate the PW flow to incineration. While the optimal

Fig. 9. The proposed locations of the PW facilities are needed to achieve the optimal solutions from the (a) integrated and (b) preferred scenarios recommended by the P-graph-LCO framework. With the assumption of an average operating capacity of 275 t PW d\(^{-1}\) for proposed landfills and 182 t PW d\(^{-1}\) for proposed mechanical recycling plants in 2025, the optimal solutions proposed in P-graph-LCO at the national scale are viable. Presented in a Sankey diagram, the percentage values shown within the flow on the right symbolize the remaining percentage of proposed PW facilities available after meeting the facility demand for optimal solutions. The P-graph diagrams are adapted from the optimal PW management configurations proposed by Phuang et al. (2023).

## Page 13

solutions suggested 60% national PW to landfills, the available locations for landfills can fully meet the demand and be left with the remaining 132 locations (i.e., experiencing a 2.23% reduction, refer to Fig. 9(a)).

In the preferred scenario with more relaxed constraints, the optimal PW management pathways are: (1) 100% mechanical recycling and (2) 23% mechanical recycling + 77% incineration. Unfortunately, only the ‘100% mechanical recycling’ optimal solution is achievable, while the sub-optimal solution cannot be fulfilled due to limited suitable incinerator locations. Nevertheless, 100% mechanical recycling capacity is unrealistic because of the technical and enforcement limitations of this technology (Klotz et al., 2023). Fig. 9 illustrates the mass balance flow of the proposed PW facilities to accommodate the PW flow in the optimal solutions based on a two-stage optimization mechanism.

4. Implications of the Extended Producer Responsibility scheme in Malaysia

Governing by the EPR-guided ‘Malaysian Plastics Sustainability Roadmap 2021–2030’, the nation’s PW prevention and reduction measures have remarkably increased the PW recycling rate to 18% since 2000s. Still, the achievement remains stagnant by far and 22% away from the 40% reduction target by 2025. Actively endorsing a circular plastic economy, the National Circular Economy Council (NCEC) indicates support for legislative transformation via the Circular Economy Bill to implement a circular economy in solid waste management (The Star, 2024), urging the necessity of mandatory EPR. Offering guidelines formulating stakeholders’ physical and financial responsibilities, the EPR implementation in Malaysia is still held back by notable limitations: (a) externality cost exclusion in conventional waste economic modelling (Tejaswini et al., 2022), (b) lack of geospatial-related socio-economic indicators for infrastructure design (Esri Malaysia, 2022), (c) cross-municipality commitment (Moh and Abd Manaf, 2017), and (c) fragmented PW value chain for resource recovery (World Bank, 2021). Numerous measuring indicators (i.e., PW footprint, geospatial sensitivity coefficient, capacity vulnerability) in the two-stage optimization framework are apt for policy progress tracking and optimized policy targets setting of circular PW ecosystem, especially the expected mandatory EPR implementation from 2026 onwards. This two-stage optimization framework is anticipated to be applicable in Malaysia and universally replicable to other countries or regions facing PW infrastructure obstacles and supply-demand matching.

1) Mandatory EPR with externality consideration

Although Malaysia has underscored policy milestones specifically on PW reduction and recycling, like most EPR-implementing countries, the real-life application of PW infrastructure planning and stakeholders’ financial delegation neglects externality costing. This oversight affects the financial sustainability and circulation within the PW circular transition (Phuang et al., 2023). As empirically proven in Section 3.4, the externality cost in financing the PW infrastructure heavily deviates from the PW footprint performance of the proposed PW facilities, potentially leading to losses instead of gains. When combined with the optimal solutions from the P-graph-LCO method (Section 3.5), the significance of externality cost in EPR-financing is highlighted, boosting the overall PW footprint up to 79M US\$2022 y\(^{-1}\).

2) Cross-municipality sharing hubs

Based on the current landfill allocation in Malaysia, almost every municipality is equipped with at least one landfill except for 20 local authority areas in Selangor, Johor, Pahang, and Perak states. However, the location-allocation analysis in Section 3.1 discovers that only 50 out of 96 local authority areas could accommodate potential locations for landfills and mechanical recycling plants. This unexpected finding highlights the need for cross-municipality PW management to coordinate the inter-municipality PW flow to patch up the consequences of PW mismanagement, such as illegal PW dumping and low recovery rate for recycling.

3) Ecosystem services in PW facility planning guidelines

The location of waste management facilities remains one of the most challenging issues in realizing a circular waste economy, and PW is no exception. Despite having waste facility sitting guidelines and regulations (e.g., Act 672, Guidelines for siting and zoning of industry and residential areas), the details suggest the appropriate buffer zone distance and limited guideline information for facilities other than landfills. According to Malaysia’s facility sitting guideline (DOE, 2012), the recommended buffer zone distance of mechanical recycling plants and incinerators from populated places is \(\geq 300\) m. Yet, as discussed in the multi-criteria evaluation, the experts allocated higher importance to the ‘Public Health’ criterion for location-allocation analysis of incinerator compared to mechanical recycling, similar to the research insight from Yong et al. (2019) on incinerator siting. By considering ecosystem services such as environmental impact assessment and social acceptance in infrastructure planning (Wei et al., 2017), the land use guidelines for allocating PW facilities shall enable relevant stakeholders to decide suitable locations for PW facilities via this two-stage optimization framework, balancing environmental, economic, and geospatial benefits.

4) Optimal facility transition towards 100% recovery rate

As evidenced in Section 3.6, the immediate transition to 100% mechanical recycling is ideal but unrealistic. The optimal solution (i.e., 60% landfills + 40% mechanical recycling) is a more viable intermediate solution to ultimately striving for 100% mechanical recycling. However, the current PW recycling rate in Malaysia is still low (i.e., 24%). Mandatory EPR shall catalyze the recycling and recovery rate of PW. Electrical substation accessibility for renewable energy conversion needs to be improved to ensure the viability of advanced PW-to-energy technologies such as pyrolysis (Ismail and Dincer, 2022). Referring to the location-allocation results from ‘ESR’, the sub-optimal solution ‘23% mechanical recycling + 77% incineration’ from P-graph-LCO is achievable. Since it is more economically viable and environmentally acceptable to opt for 60% PW to landfills, the shift to sanitary landfills instead of open landfills for the proposed suitable locations is encouraged for the future transition to recommended pathways.

5. Conclusion

Combining geospatial location optimization assessment with P-graph-LCO, the proposed two-stage optimization framework can assess the geospatial feasibility of the EPR-governed optimal PW management pathways aside from suggesting the suitability variance among the determined suitable locations. In Phase 1, the PW facility location-allocation via WOA deduces that the mechanical recycling plant has the highest number of suitable locations (i.e., 214 locations), followed by the landfill (i.e., 135 locations) and incinerators (i.e., 2 locations). The proposed locations positively correlate to the municipalities’ PW index, with the most suitable locations falling under the suitability grade of 3. Under the adjustments of sensitive parameters, the sensitivity analysis reveals that the ‘ESR’ case scenario yields the highest number of proposed incinerator locations, with a sensitivity coefficient range of 55–101. Meanwhile, the ‘LU.A’ case scenario produces 89% more suitable locations than the BAU scenario. PW footprint potential of the proposed incinerators and landfills across all local authority areas from a national scale experiences a steep loss up to \(-30.7\)M US\$2022 y\(^{-1}\). The capacity vulnerability of the proposed location for PW facilities varies across different municipalities from 2025 to 2050. The proposed landfills with minimum land size in 50 out of 97 local authority areas within

## Page 14

Peninsular Malaysia have greater risks of exceeding the vulnerability threshold (i.e., 22,557 t PW y<sup>-1</sup> ha<sup>-1</sup>). It is revealed that only the “40% mechanical recycling +60% landfills” optimal solution is geospatially feasible.To overcome the current limitations (e.g., the dynamic changes of spatio-temporal variabilities, subjective judgement for geospatial criteria significance) of this study, the research scope can be expanded by considering route optimization and machine learning methods for automated criteria weightage allocation. Enriched with scientific evidence, this geospatially enhanced framework shall contribute optimal solutions for sustainable and resilient infrastructure development for PW circularity. By utilizing the technical advantages of this two-stage optimization framework in circular PW management strategies allocation, the diversification of cleaner PW handling technologies can be retrofitted into the conventional plastics management system without compromising the eco-effectiveness and infrastructure planning of the plastics value chain.  

sub_title[[62, 306, 333, 319]]
## CRediT authorship contribution statement  

text[[60, 333, 484, 423]]
Zhen Xin Phuang: Writing – original draft, Visualization, Software, Methodology, Investigation, Formal analysis, Data curation, Conceptualization. Kun Sang: Writing – review & editing, Validation, Software, Methodology. Xue-Chao Wang: Writing – review & editing, Validation. Fengqi You: Writing – review & editing, Validation. Kok Sin Woon: Writing – review & editing, Validation, Supervision, Resources, Project administration, Funding acquisition, Conceptualization.  

sub_title[[61, 450, 277, 464]]
## Declaration of competing interest  

text[[60, 477, 483, 517]]
The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.  

sub_title[[61, 534, 185, 546]]
## Acknowledgements  

text[[60, 560, 483, 638]]
The authors would like to thank for the financial support from the Ministry of Education Malaysia through the Fundamental Research Grant Scheme (FRGS/1/2020/TK0/XMLU/02/2) and Xiamen University Malaysia through the Xiamen University Malaysia Research Fund (XMUMRF/2019-C4/IENG/0022) and (XMUMRF/2023-C11/IENG/0057).  

sub_title[[61, 656, 278, 670]]
## Appendix A. Supplementary data  

text[[60, 683, 483, 709]]
Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2024.144413.  

sub_title[[60, 723, 168, 736]]
## Data availability  

text[[80, 749, 421, 763]]
All relevant data are provided in the supplementary files.  

sub_title[[60, 779, 131, 791]]
## References  

text[[59, 804, 483, 933]]
Abushammala, M.F.M., Qazi, W.A., Frrag, S., Alazaiza, M.Y.D., Younes, M.K., 2022. Site selection of municipal solid waste incineration plant using GIS and multicriteria decision analysis. J. Air Waste Manage. Assoc. 72, 1027-1039. https://doi.org/10.1080/10962247.2022.2064002. Chin, M.Y., Lee, C.T., Klemes, J.J., Fan, Y. Van, Woon, K.S., 2023. Developing a sustainability solid waste treatment portfolio for 3Ps (planet- prosperity- people) nexus. J. Clean. Prod. 415, 137698. https://doi.org/10.1016/J.JCLPRO.2023.137698. Civancik- Uslu, D., Nhu, T.T., Van Gorp, B., Kresovic, U., Larrain, M., Billen, P., Ragaert, K., De Meester, S., Dewulf, J., Huysveld, S., 2021. Moving from linear to circular household plastic packaging in Belgium: prospective life cycle assessment of mechanical and thermochemical recycling. Resour. Conserv. Recycl. 171, 105633. https://doi.org/10.1016/J.RESCONREC.2021.105633.  

text[[512, 66, 936, 920]]
Coffey, L., Claudio, D., 2021. In defense of group fuzzy AHP: a comparison of group fuzzy AHP and group AHP with confidence intervals. Expert Syst. Appl. 178, 114970. https://doi.org/10.1016/J.ESWA.2021.114970. Cong, R., Matsumoto, T., Li, W., Xu, H., Hayashi, T., Wang, C., 2017. Spatial simulation and LCA evaluation on the plastic waste recycling system in Tianjin. J. Mater. Cycles Waste Manag. 19, 1423-1436. https://doi.org/10.1007/S10163-016-0538-4. de Bruyn, S., Bijleveld, M., Graaff, L. de, Schep, E., Schroten, A., Vergeer, R., Ahdour, S., 2018. Environmental Prices Handbook. Demesouka, O.E., Vavatsikos, A.P., Anagnostopoulos, K.P., 2014. GIS-based multicriteria municipal solid waste landfill suitability analysis: a review of the methodologies performed and criteria implemented. Waste Manag. Res. 32, 270-296. https://doi.org/10.1177/0734242X14526632. DOE, 2024. Air pollutant index of Malaysia [WWW Document]. URL. https://apims.doe.gov.my/aboutapi.html#:~:text=AirPollutantIndex(API)is,wildetermineth eAPlvalue. DOE, 2012. Guidelines for the Siting and Zoning of Industry and Residential Areas, Second. Department of Environment, Putrajaya, Malaysia. Eghbali, H., Arkat, J., Tavakkoli- Moghaddam, R., 2022. Sustainable supply chain network design for municipal solid waste management: a case study. J. Clean. Prod. 381, 135211. https://doi.org/10.1016/J.JCLPRO.2022.135211. Eghtesadifard, M., Afkhami, P., Bazyar, A., 2020. An integrated approach to the selection of municipal solid waste landfills through GIS, K- Means and multi- criteria decision analysis. Environ. Res. 185, 109348. https://doi.org/10.1016/J. ENVRES.2020.109348. EMF, 2020. Towards the Circular Economy. Esri Malaysia, 2022. SWCorp embraces digital transformation to reach 40% recycling target by 2025 [WWW Document]. Esri Malaysia. https://eritmalaysia.com. my/news/swcorp- embraces- digital- transformation- reach - 40- recycling- target- 2025#:~:text=TheSolidWasteandPublic,GIS)technologyinitiative. perations. FMT, 2021. There's money in recycling, don't let it go to waste, govt urged [WWW Document]. Free Malaysia Today. URL. https://www.freemalaysiatoday.com/catego ry/nation/2021/03/11/theres-money-in-recycling-dont-let-it-go-to-waste-govt - urged/. Franca, W.T., Barros, M.V., Salvador, R., de Francisco, A.C., Moreira, M.T., Piekarski, C. M., 2021. Integrating life cycle assessment and life cycle cost: a review of environmental- economic studies. Int. J. Life Cycle Assess. 26, 244-274. https://doi.org/10.1007/S11367-020-01857-Y. Google Inc., 2022. Closing the Plastics Circularity Gap: Full Report. Hannan, M.A., Begum, R.A., Al- Shetwi, A.Q., Ker, P.J., Al Mamun, M.A., Hussain, A., Basri, H., Mahlia, T.M.I., 2020. Waste collection route optimisation model for linking cost saving and emission reduction to achieve sustainable development goals. Sustain. Cities Soc. 62, 102393. https://doi.org/10.1016/J.SCS.2020.102393. Ismail, M.M., Dincer, I., 2022. Development of an integrated waste to energy multigeneration system based on plastic wastes for sustainable cities. Sustain. Cities Soc. 85, 104079. https://doi.org/10.1016/J.SCS.2022.104079. Kaelin, A., Miller, J., Rehan, B., Sayers, P., Stewart, E., Houghton- Carr, H., Hasan- Basri, B., 2021. A land use map of Pen

## Page 15

Z.X. Phuang et al. emissions trading scheme. Clean Technol. Environ. Policy 26, 1383-1397. https://doi.org/10.1007/S10098-023-02494-3. Ozturk, S., Karipoglu, F., 2023. Investigation of the best possible methods for wind turbine blade waste management by using GIS and FAHP: Turkey case. Environ. Sci. Pollut. Res. 30, 15020-15033. https://doi.org/10.1007/S11356-022-23256-6. Pal, A., Bhattacharjee, S., 2020. Effectuation of biogas based hybrid energy system for cost-effective decentralized application in small rural community. Energy 203, 117819. https://doi.org/10.1016/J.ENERGY.2020.117819. Parlato, M.C.M., Valenti, F., Porto, S.M.C., 2020. Covering plastic films in greenhouses system: a GIS-based model to improve post use sustainable management. J. Environ. Manag. 263, 110389. https://doi.org/10.1016/J.JENVMAN.2020.110389. Phuang, Z.X., Mulya, K.S., Hoy, Z.X., Woon, K.S., 2023. Moving towards plastic waste circularity: redefining extended producer responsibility with externality consideration via P-graph-life cycle optimization framework. Resour. Conserv. Recycl. 198, 107187. https://doi.org/10.1016/J.RESCONREC.2023.107187. Raimbault, J., Broere, J., Somveille, M., Serna, J.M., Strombom, E., Moore, C., Zhu, B., Sugar, L., 2020. A spatial agent based model for simulating and optimizing networked eco-industrial systems. Resour. Conserv. Recycl. 155, 104538. https://doi.org/10.1016/J.RESCONREC.2019.104538. Rajakal, J.P., Ng, F.Y., Zulkifli, A., How, B.S., Sunarso, J., Ng, D.K.S., Andiappan, V., 2024. Analysis of current state, gaps, and opportunities for technologies in the Malaysian oil palm estates and palm oil mills towards net-zero emissions. Heliyon 10, e30768. https://doi.org/10.1016/J.HELIYON.2024.E30768. Riera, M.A., Maldonado, S., Palma, R., 2023. Multicriteria analysis and GIS applied to the selection of agroindustrial waste. A case study contextualized to the Ecuadorian reality. J. Clean. Prod. 429, 139505. https://doi.org/10.1016/J.JCLEPRO.2023.139505. Saaty, T.L., 2008. Decision making with the analytic hierarchy process. Int. J. Serv. Sci. 1, 83-98. https://doi.org/10.1504/IJSSCI.2008.017590. Sambiani, K., Lare, Y., Zanguina, A., Narra, S., 2023. Location-allocation combining fuzzy analytical hierarchy process for waste to energy facilities siting in developing urban areas: the case study of Lomé, Togo. Heliyon 9, e19767. https://doi.org/10.1016/j.HELIYON.2023.e19767. Scott, A., 2024. Global plastics glut hurts Europe's recyclers. Chem. Eng. News 102. https://doi.org/10.1021/CEN-10204-BUSCON4, 12-12. SEDA, 2020. TNB nodal points [WWW Document]. URL. https://www.seda.gov.my/download/tnb-nodal-points/. Shapiro, A.F., Koissi, M.C., 2017. Fuzzy logic modifications of the analytic hierarchy process. Insur. Math. Econ. 75, 189-202. https://doi.org/10.1016/J.INSMATHECO.2017.05.003. Si, C., Fan, Y. Van, Woon, K.S., Cücek, L., Dokl, M., Varbanov, P.S., 2024. Environmental footprint allocation in driving plastic avoidance and sustainable recycling: game-theoretic model. Resour. Conserv. Recycl. 203, 107443. https://doi.org/10.1016/J.RESCONREC.2024.107443. Silva, M.G., Przybysz, A.L., Piekarski, C.M., 2022. Location as a key factor for waste to energy plants. J. Clean. Prod. 379, 134386. https://doi.org/10.1016/J.JCLEPRO.2022.134386. Song, Y., Thatcher, D., Li, Q., McHugh, T., Wu, P., 2021. Developing sustainable road infrastructure performance indicators using a model-driven fuzzy spatial multicriteria decision making method. Renew. Sustain. Energy Rev. 138, 110538. https://doi.org/10.1016/J.RSER.2020.110538.

