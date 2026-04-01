## Page 1

A geospatial approach for addressing long-term solid waste management issues: Extracting value from waste

Jay R.S. Doorga<sup>a, *</sup>, Soonil D.D.V. Rughooputh<sup>b</sup>, Sum Yue Chung<sup>c</sup>, Alexis McGivern<sup>c</sup>

<sup>a</sup> Faculty of Sustainable Development and Engineering, Université des Mascareignes, Rose Hill, Mauritius
<sup>b</sup> Department of Physics, Faculty of Science, University of Mauritius, Reduit, Mauritius
<sup>c</sup> School of Geography and the Environment, University of Oxford, Oxford, United Kingdom

A B S T R A C T

Mauritius faces significant solid waste management challenges owing to its growing population, limited waste management infrastructures, and increasingly limited land space. Selection of new solid waste management sites is currently limited by a siloed approach, where previous geospatial studies have focused on identifying new suitable landfill sites rather than taking a holistic approach to identify different solid waste management options. Recognising the limitations of space and resources on Mauritius as a closed-loop system, a multi-criteria model incorporating socio-technical, economic, environmental, legal, and climatological factors is implemented to identify propitious sites for the construction of a combined landfill and composting facility equipped with an LFG recovery system at Melrose, and an incineration plant near Seizieme Mille. About 128.0 GWh, representing 4% of the electricity requirement of the country may be met from the incineration facility while the landfill gas recovery system has a technical potential of 67 GWh, representing 2% of the national electricity requirement, using equivalent solid waste streams. The profitability of generating electricity from waste-to-energy facilities, attributed to the lower marginal costs of incineration ($70/MWh) and landfill gas ($119/MWh) as compared to fossil fuels has the potential to spawn long-term environmental benefits, which stems from the avoided emissions due to the reduction in fossil fuel combustion for electricity generation. Emphasis laid on material recovery through the composting of organic wastes to dampen synthetic fertilizer use, and the recycling of certain solid waste categories would ensure a more sustainable and liveable society based on the principle of extracting value from wastes.

1. Introduction

Rapid population growth and urbanization, worldwide, are contributing to increased solid waste generation rates. Annual waste generation is expected to increase by 70% from 2016 levels, reaching a global estimate of 3.40 billion tonnes in 2050 (World Bank, 2019). Proper solid waste management is a key endeavour to ensure sustainable and liveable communities, but remain a challenge for several developing countries and small island states (Khatib, 2011).

In the 1980s, the Mauritian economy diversified from a monocrop sugar-based economy to one whose main pillars are now the manufacturing, sugar and tourism sectors, giving rise to rapid economic development on the island (Statistics Mauritius, 2018a). The sustained growth since then, achieved through industrialization, urbanization, and higher standard of living, have changed the patterns of production and consumption, altering the volumetric flow of solid wastes across residential, commercial and industrial sectors. The total amount of solid waste landfilled at the sole disposal facility on the island, Mare Chicose, was approximately 543,197 tonnes in 2018, representing an increase of 29.8% as compared to 2009 levels, for a decadal population growth of 1.6%, and resulting in near-saturation of the landfill (Defimedia, 2019; Worldometer, 2021).

In Mauritius, the waste sector has the highest contribution to methane emission by source, with a value of 40 kilo tonnes of emissions in 2015 (Statistics Mauritius, 2017). Consequently, a strategy to review the solid waste management system of the island would necessitate the limitation of methane emissions from landfills in order to contribute to the overarching objective of the Paris Agreement to keep global warming well below 2 °C, aiming for no more than 1.5 °C. Besides strategies to curtail methane emissions, the solid waste sector presents

* Corresponding author.
E-mail address: jdoorga@udm.ac.mu (J.R.S. Doorga).

https://doi.org/10.1016/j.jclepro.2021.130282
Received 15 September 2021; Received in revised form 23 December 2021; Accepted 24 December 2021
Available online 29 December 2021
0959-6526/© 2021 Elsevier Ltd. All rights reserved.

## Page 2

an opportunity to contribute sustainably to the renewable energy generation of the island while dampening reliance on the combustion of polluting and costly imported fossil fuels for electricity generation. Only a share of 0.7% of the national electricity production originated from a 3.3 MW installed capacity landfill gas (LFG) recovery system at Mare Chicose (EEMO, 2018; Neehau et al., 2020). The urge to expand the waste-to-energy sector is further compounded by the fact that Mauritius is an island and closed-loop environment has more limited options where it comes to solid waste management.

While recycling is still in its early stages in several small island developing states owing to low economic viability (UNEP, 1998) and closed-loop conditions, the reuse of organic wastes through composting holds much promise, especially for agrarian communities. The agricultural sector of Mauritius which is heavily dependent on synthetic chemical fertilizers (mostly nitrogen-based), contributes to a national share of 2% of the greenhouse gas emission (Ramborun et al., 2020). Fertilizer consumption on the island has increased from 33.1 tons to 35.2 tons in the period 2013–2017 (Statistics Mauritius, 2018b). The switch from organic farming to overreliance on synthetic fertilizers since the 1950s resulted initially in high crop yields. However, the recurrent use of chemical fertilizers reduced soil fertility, decreased soil organic carbon levels and disrupted the soil chemical equilibrium over time (Ramborun et al., 2020). Composting of organic wastes has the potential to dampen the need for chemical fertilizers, while sustainably promoting higher yields for agricultural crops.

Implementation of robust solid waste management strategies for small island developing states that face significant land constraint issues necessitate careful geospatial planning. Yet most of the studies dealing with the geospatial management of solid wastes tend to be focused only on the identification of suitable landfill sites. In that topic, GIS-based Multi-Criteria Decision Analysis (MCDA) has gained considerable traction in recent years for the optimization of landfill potential sites due to its ability to factor in environmental, legal, geological, and economic factors while taking into account the stigma of living in close proximity to the landfill site, as residents do not want to live near landfills (Sumathi et al., 2008; Krishna et al., 2017; Gbanie et al., 2013; Ajibade et al., 2019; Alkaradaghi et al., 2019; Aksoy and San, 2019; Sisay et al., 2021). Fewer studies have concentrated on providing geospatial solutions to the management of solid wastes through the implementation of optimally located incineration facilities (Tavares et al., 2011), LFG recovery system (Ighravwe and Babatunde, 2019), or suitable composting sites (Akhter et al., 2016). However, a holistic approach to solid waste management at national and sub-national scales necessitates the consideration of multiple solid waste management strategies, including landfilling, composting, recycling and waste-to-energy processes. The novelty of the current research presented is that it integrates multiple and diversified solid waste management options in order to formulate robust and holistic geospatial solid waste management strategies relevant to a small island developing state.

This study uses GIS-based MCDA to provide a comprehensive geospatial solid waste management strategy to deal with the long-term solid waste accumulation problem in Mauritius through the optimum siting of a landfill equipped with LFG recovery system, an incineration facility, and a composting facility. Possible avenues for the recycling of certain solid waste categories are also discussed. Social, environmental, technical, economic and legal dimensions are explored while proposing ideal sites for dealing with various solid waste streams. Proposed strategies are discussed in relation to economic viability and conforming to Circular Economy principles aimed at extracting value from waste.

It is hypothesized that improved solid waste management would enable the production of clean energy source and the efficient use of raw materials for industrial processes in Mauritius, contributing significantly to sustainable development on the island.

2. Study area and current solid waste management system

Located to the East of Madagascar in the South-West Indian Ocean (Fig. 1a), Mauritius is an island state with around 1.27 million inhabitants and is classified as a Small Island Developing State (SIDS). The solid waste management system of Mauritius consists of three main stages: (1) Solid waste collection by 9 local authorities; (2) Solid waste compaction in 5 transfer stations around the island; (3) and landfilling at Mare Chicose (Fig. 1b). Solid waste collection is performed by rear loaded trucks (open or compactor truck) and are either compacted into different sizes at the transfer stations or loaded uncompacted to be disposed at Mare Chicose. Operational since 1997, the Mare Chicose landfill (Fig. 1c) accommodates roughly 420,000 tonnes solid wastes annually, cumulating 6 million tonnes of solid wastes over its lifespan (GoM, 2020).

The municipal solid waste composition in Mauritius is as follows: Food and garden waste (54%); paper (15%); plastic (14%); textile (5%); glass (3%); metal (3%); others (6%) (Jhingut, 2016). A small fraction of solid wastes is recycled in Mauritius: 9% paper; 3% plastic; and 31% textile (Mohee et al., 2010). About 410 tonnes of plastic waste are recycled annually, while 1966 tonnes are exported, of which, a portion is processed into PET flakes prior to being exported to South Africa (GoM, 2019). Metals are reprocessed into metal bars, while glass is crushed and recycled into new products. A large-scale composting facility at La Chaumiere processes about 180,000 tonnes of municipal solid wastes per annum (Kowleser, 2020). However, the absence of solid waste segregation at source is a major inconvenience to ensuring a constant and homogeneous feed in recycling and composting stations on the island, lowering the overall quality of the final product and resulting in cross-contamination of waste fractions (Kowleser, 2020).

3. Materials and methods

3.1. Framework overview

The methodology adopted to address the solid waste management issue of Mauritius is shown in Fig. 2. The framework is grounded in positivism, as the optimal sites for solid waste management facilities are treated as facts that can be modelled with a geospatial approach (Sui, 1994). Currently, the solid waste management strategy of the country is mainly focused on landfilling and LFG recovery for waste-to-energy conversion, with the current landfill reaching near-saturation. Composting and recycling of solid wastes are not yet fully exploited on the island. The current work therefore seeks to explore three possible scenarios for dealing with the solid waste problem: (1) Geolocation of an optimum site for a combined landfill and LFG facility under the Business as Usual (BAU) scenario wherein the current landfill may become redundant in the future; (2) Geolocation of an ideally-located incineration facility, should relevant authorities push for its implementation in Mauritius; (3) Geolocation of a composting facility to extract value of organic wastes for food security reasons while dampening synthetic fertilizer use.

While the three scenarios proposed may be looked at independently, the current analysis explores the possibility for simultaneous implementation whereby part of the organic waste stream may be composted, while the remaining waste streams may be considered for waste-to-energy processes. Site optimization analyses for the proposed scenarios are performed by first identifying spatial constraints to restrict construction of landfill & LFG/composting/incineration plants in regions protected under strict legal frameworks. Influential factors which include social, environmental, technical and economic criteria and which dictate the placements of landfill & LFG/composting/incineration facilities are thereafter identified, weighted using Analytical Hierarchy Process (AHP), and combined to generate suitability maps. The final stage involves the evaluation and discussion of optimum sites identified for landfill with LFG recovery system, composting plant, and

## Page 3

Fig. 1. (a) Geographical location of Mauritius in the Indian Ocean. (b) Map of Mauritius delineating the proximity of transfer stations and Mare Chicose landfill to settlement areas. (c) Mare Chicose landfill reaching saturation (Lexpress, 2019).

Fig. 2. Methodological framework to address the solid waste management issue of Mauritius.

## Page 4

incineration facility. The long-term economic and environmental benefits of waste-to-energy facilities are explored and discussed. Suggested avenues for recycling and industrial symbiosis are provided.

3.2. Model formulation

3.2.1. Selected constraint factors
Some regions that are protected by strict legal frameworks which prohibit the construction of a solid waste dumping site, are delineated in Fig. 3. Spatial constraints include water bodies, settlement areas, and the national airport. Nature reserves data was acquired from UNEP-WCMC and IUCN (2021). The UNESCO World Heritage sites, Le Morne and Aapravasi Ghat, are also secured by strict laws. These spatial constraints are identified and removed from the surface investigated to determine propitious sites for the proposed scenarios: landfilling & LFG recovery, incineration and composting.

3.2.2. Identification of influential factors
The identification of optimum sites for landfill & LFG recovery/composting/incineration plants for Municipal Solid Wastes (MSW) require the integration of relevant factors which dictate their placements. Table 1 synthesizes the main factors used in landfill & LFG/composting/incineration plant site identifications in literature. This will guide selection of factors used in the current study.

It can be observed from Table 1 that certain factors are repeatedly used across various landfill/incineration plant potential siting studies. In addition to using the factors that are generally employed in solid waste management studies, other relevant criteria such as proximity to agricultural areas (for composting) and proximity to construction industry (for fly ash disposal) are used.

3.2.3. Datasets
The datasets (Figs. 3-5) used in the formulation of the models investigated, are presented in Table 2.

3.2.4. Description of selected factors used
A description of the factors used for the three different scenarios described in Table 1 for future solid waste management in Mauritius, is presented below. The set of evaluation and proximity criteria used in analysing future solid waste management scenarios for Mauritius is shown in Figs. 4 and 5.

3.2.4.1. Distance to water bodies. In order to reduce the risk of water contamination, landfill & LFG/composting/incineration facilities need to be constructed at some distance from water bodies. Yang et al. (2008) use a minimum distance of 150m for the construction of landfills in the Jiangsu province of China. Feasible regions away from water bodies are explored in view of identifying suitable sites in Mauritius that would minimize the risk of contamination.

3.2.4.2. Geology. The geology influences the infiltration of rainwater to the subsurface. Relatively impervious soil types help prevent the percolation of leachates further down to the groundwater table and are preferred sites for the construction of landfill/composting/incineration plants. The permeability classification of soil type according to FAO (1973) is as follows: Lithosols (very poorly drained); Dark Magnesium Clay and Low Humic Gleys (Imperfectly/Poorly drained); Mountain Slope Complexes (Imperfectly drained with runoff rapid); Humic Ferruginous Latosols and Latosolic Brown Forest Soils (Moderately well to imperfectly drained); Low Humic Latosols (Moderately well drained); Humic Latosols (Moderately well drained to well drained); Latosolic Red Prairie Soils (Well drained); Regosols (Excessively drained).

3.2.4.3. Slope. The slope parameter is an important economic consideration in the current analysis owing to the substantial costs involved in land-levelling works on steep terrains (Wang et al., 2009). Additionally, landfills constructed on relatively flat terrains are essential for municipal solid waste slope stability. Regions with gentler slopes are prioritized in the current study for identifying potential landfill & LFG/composting/incineration potential sites.

3.2.4.4. Land use. In order to avoid the siting of a landfill & LFG/composting/incineration facilities in a region of high productivity or extensive development, the land use criterion is taken into consideration. In the current study, regions of sparse vegetation are prioritized owing to the economic benefits of clearing lands with light vegetation coupled with the environmental benefit of minimizing deforestation (Moeinaddini et al., 2010). Regions of dense vegetation and built-up areas are graded as unsuitable for landfill & LFG/composting/incineration plant construction.

3.2.4.5. Aspect. Propagation of methane from the landfill to neighbouring areas due to the prevailing wind direction may be a cause of concern to inhabitants situated at some distance from the landfill. Consequently, to cater for the air pollution transported by wind flow, the land orientation is taken into consideration and higher weightage are attributed to regions that are partially shielded from winds.

3.2.4.6. Distance to population density. Numerous landfill projects have been abandoned due to strong opposition of the landfills' locations near residential areas (Sebastien, 2017). In the current study, a buffer of 0.8 km was used around settlement areas to limit construction near residential places. However, regions with the highest population densities, indicative of the regions with the highest volumetric flow of solid wastes, are also taken into consideration. While siting of the facility near regions of highest population density would imply an overall reduction in transportation costs from transfer stations to the landfill, it also can create unintended impacts on human health or an increase in political resistance to the siting (Johnson, 2013).

## Page 5

Table 1
Synthesis of influential factors used in GIS-based MCDA waste management studies.

| Selected Relevant Factors | Pondicherry, India | Bo, Sierra Leone | Akure, Nigeria | Antalya, Turkey | Santiago Island, Cape Verde | Mauritius (Scenarios) | |
|----------------------------|-------------------|-----------------|---------------|-----------------|----------------------------|----------------------|-----------------|
|                            |                   |                 |               |                 |                            | Business as Usual (Landfill & LFG) | Composting facility | Incineration plant |
|                            | Sumathi et al. (2008) | Gbanie et al. (2013) | Ajibade et al. (2019) | Aksoy and San (2019) | Tavares et al. (2011) |                      |                      |                      |
| Distance to water bodies |                   |                 |               |                 |                            |                      |                      |                      |
| Geology                    |                   |                 |               |                 |                            |                      |                      |                      |
| Slope                     |                   |                 |               |                 |                            |                      |                      |                      |
| Elevation                 |                   |                 |               |                 |                            |                      |                      |                      |
| Land use                  |                   |                 |               |                 |                            |                      |                      |                      |
| Aspect                    |                   |                 |               |                 |                            |                      |                      |                      |
| Distance to built-up     |                   |                 |               |                 |                            |                      |                      |                      |
| Distance to grid network |                   |                 |               |                 |                            |                      |                      |                      |
| Distance to road network |                   |                 |               |                 |                            |                      |                      |                      |
| Infiltration rate         |                   |                 |               |                 |                            |                      |                      |                      |
| Drainage                  |                   |                 |               |                 |                            |                      |                      |                      |
| Precipitation             |                   |                 |               |                 |                            |                      |                      |                      |
| Distance to generation point/transfer stations |                   |                 |               |                 |                            |                      |                      |                      |
| Distance to coast         |                   |                 |               |                 |                            |                      |                      |                      |
| Potable water demand      |                   |                 |               |                 |                            |                      |                      |                      |
| Temperature               |                   |                 |               |                 |                            |                      |                      |                      |
| Proximity to agricultural areas |                   |                 |               |                 |                            |                      |                      |                      |
| Proximity to construction industry |                   |                 |               |                 |                            |                      |                      |                      |

3.2.4.7. Distance to grid network. Implementation of an effective waste-to-energy facility in Mauritius would help solve the problem of solid waste accumulation while reducing fossil fuel energy dependence. In that optic, regions located near electricity transmission networks are prioritized so as to facilitate the injection of electricity generated from wastes into the grid network. As mentioned by Azevedo et al. (2017), using existing power infrastructures cuts down on project costs and diminishes transmission losses.

3.2.4.8. Distance to road network. The distance of the landfill & LFG/composting/incineration facility to existing roads is another economic factor considered in literature owing to the depreciation of the value of

## Page 6

Soil Type

Dark Magnesium Clay
Latosolic Brown Forest Soils
Mountain Slope Complexes
Lithosols
Low Humic Latosols
Humic Latosols
Low Humic Gleys
Latosolic Red Prairie Soils
Regosols
Low Humic Latosols
Humic Ferruginous Latosols
Unclassified

Land Use

Reserve
Built-up area
Road network
Waste land
Other crops
Sugar cane
Unclassified

Aspect

North
East
South
West
North

Elevation

816m
0m

Slope

80.7%
0%

Precipitation

4000 mm
800 mm

Temperature

24.8°C
19.8°C

Fig. 4. Evaluation criteria used in analysing future solid waste management scenarios for Mauritius.

## Page 7

lands located in close proximity to landfill & LFG/composting/incineration plants. As mentioned by Gbanie et al. (2013), landfills located near main roads are regarded as a hindrance to the economic development of the site and act as repellent to tourist influx.

3.2.4.9. Drainage density. Besides the distance to water bodies, another important factor is the distance of the landfill & LFG/composting/incineration site to flow accumulation paths. Geomorphological depressions channel rainwater to nearby rivers and wetlands. Obstructions

Fig. 5. Proximity criteria used in analysing future solid waste management scenarios for Mauritius.

## Page 8

Table 2
Specifications of the data employed in the current study.

| Data type       | Temporal coverage | Spatial resolution | Data source                  |
|-----------------|-------------------|---------------------|-----------------------------|
| Build up areas  | 2008              | 10 m                | Ministry of Housing & Lands |
| Rivers and Water Bodies | 2021 | 15 cm–5 m | Digitized from Google Earth |
| Airport          | 2021              | 15 cm–5 m | Digitized from Google Earth |
| Nature reserve  | 2021              | –                 | UNEP-WCMC and IUCN |
| UNESCO site      | 2021              | 15 cm–5 m | Digitized from Google Earth |
| Elevation (DEM) | 2008              | 10 m                | Ministry of Housing & Lands |
| Land use        | 2021              | 15 cm–5 m | Reclassified from Google Earth image |
| Slope           | 2008              | 10 m                | Derived from DEM |
| Geology          | 1962              | –                 | ESDAC |
| Aspect          | 2008              | 10 m                | Derived from DEM |
| Road network    | 2021              | –                 | Digitized from Google Earth |
| Grid network    | 2021              | –                 | Central Electricity Board |
| Drainage density | 2008 | 10 m | Derived from DEM |
| Precipitation   | 1981–2019         | Downscaled from 5.5 km to 30 m | Climate Hazards Group |
|                  |                   |                     | InfraRed Precipitation with Station (CHIRPS) data archive |
| Transfer stations | 2021 | 15 cm–5 m | Digitized from Google Earth |
| Temperature      | 1961–1990         | –                 | Mauritius Meteorological Services |
| Agricultural areas | 2021 | – | Derived from land use |
| Construction industries | 2021 | 15 cm–5 m | Digitized from Google Earth |

to these rainwater flow pathways through the construction of a landfill & LFG/composting/incineration plant may result in flooding or contaminate water bodies during rainfall events. The identified potential site is located strategically so as not to obstruct flow accumulation paths.

3.2.4.10. Precipitation. The leachate generation rates in regions of higher precipitation increases the risk of ground and surface water contamination (Demesouka et al., 2014). Consequently, for safety reasons to minimize the risk of water contamination, the landfill & LFG/composting/incineration facility needs to be located in regions with lower precipitation levels. Moreover, regions receiving the lowest precipitation values would prevent the compost from becoming water-logged, thereby facilitating the composting process. Precipitation data was acquired from CHIRPS (Funk et al., 2014).

3.2.4.11. Distance to transfer stations. The proximity of the landfill/composting/incineration site to transfer stations is another important factor to facilitate transportation of solid wastes to the facility and reduce carbon-dioxide emissions and transportation costs arising from solid waste transportation over long distances.

3.2.4.12. Elevation. Mountainous terrains, not easy to negotiate, may be a problem for trucks transporting solid wastes to landfills. Consequently, lower and flatter elevations are favoured in the current study to identify optimum landfill & LFG/composting/incineration sites.

3.2.4.13. Temperature. Microbial growth and activities within compost piles are influenced by temperature, thereby affecting the rate of decomposition (Chen et al., 2011). Higher temperatures are favourable as they lead to faster breakdown of organic waste and are essential in the production of compost.

3.2.4.14. Proximity to agricultural areas. Production of compost for the agricultural sector may dampen the necessity for using chemical fertilizer to increase crop yield, as well as improve the soil condition in the face of climate change. Consequently, the composting facility needs to be located in close proximity to agricultural areas in order to minimize cost of transportation and reduce CO₂ emissions.

3.2.4.15. Proximity to construction industry. Fly ash produced from incineration may be used in the construction industry. As mentioned by Huang and Chuieh (2015), fly ash may be used in the cement production, brick manufacturing, and steelmaking industries. Consequently, higher weightage is given to areas near construction industries in Mauritius to identify a propitious region for the placement of an incineration facility.

3.3. GIS-based MCDA

As stated by Malczewski (2006), GIS and MCDA are two individual areas that complement each other to produce a synergistic effect, useful in geospatial analysis. While GIS enables decision making on spatial scales, MCDA provides a structure to integrate multiple, conflicting and interactive criteria on a geospatial platform in order to prioritize decisions.

3.3.1. Analytical Hierarchy Process (AHP)

Landfill potential siting is a relatively complex and multidimensional process that involves uncertain factors. Formulated by Saaty (1977), the AHP technique seeks to dampen complexity through the implementation of a hierarchical representation of a decision-making problem achieved through pairwise comparisons. The scenarios for solid waste management are decomposed into component factors and compared against each other using a pairwise comparison scale (Table 3) in order to acquire factor weights. The weights of comparison factors are derived through pairwise assessments based on assigned intensities of importance which are dictated by the Saaty scale (Belton, 1986; Triantaphyllou and Mann, 1995).

The evaluation matrix A shown in Eq. (1), denotes the pairwise comparisons of n criteria where element \(a_{ij}\) (i,j = 1,2,3,...,n) indicates the quotient of weight.

\[
A = \begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{n1} & a_{n2} & \cdots & a_{nn} \end{bmatrix}, \quad a_{ii} = 1, \quad a_{ij} = \frac{1}{a_{ji}} \neq 0 \tag{1}
\]

In order to ensure the reliability of the weighting scheme adopted, a consistency check, CR, is performed using the ratio of consistency index, CI, to the consistency of a randomly generated pairwise comparison matrix, RI. It is calculated using Eq. (2) as follows:

Table 3
Fundamental scale for pair-wise comparisons.

| Intensity of Importance | Definition | Explanation |
|-------------------------|-----------|------------|
| 1                      | Equally significant | Two elements contributing equally to the objective |
| 3                      | Moderate significance | Experience and judgement slightly favour one element over another |
| 5                      | Strong significance | Experience and judgement strongly favour one element over another |
| 7                      | Very strong significance | Activity is strongly favoured and its dominance is demonstrated in practice |
| 9                      | Extreme significance | The evidence favoring one parameter over another is of the highest possible order |
| 2,4,6,8               | Intermediate values | Used to represent compromise between priorities listed above |

## Page 9

where \( CI \) is derived as follows:  

\[CI = \frac{\lambda_{max} - n}{n - 1} \quad (3)\]  

If \( CR \leq 10\% \), the pairwise comparisons are regarded as acceptable. However, if \( CR > 10\% \), the process is iterated until consistency is attained.  

#### 3.3.2. Weighted linear combination (WLC)  

The suitability maps for the three scenarios investigated in the current paper: (1) Landfill & LFG; (2) Composting; (3) Incineration, are derived using the WLC technique. The WLC method aims to combine factors by assigning respective weights acquired from AHP prior to performing an addition, as shown below:  

\[Suitability Index = \sum_{j=1}^{n} w_j r_{ij} \quad (4)\]  

where \( w_j \) is the weightage given to factor \( j \), \( r_{ij} \) is the area standardized value \( i \) under factor \( j \), and \( n \) is the number of criteria used in the individual solid waste management scenarios.  

### 3.4. Energy and cost estimations  

The calorific value of waste is used to generate energy in the incineration process. The energy generated can be derived from the Lower Calorific Value (LCV) as follows (da Silva et al., 2020; Escamilla-García et al., 2020):  

\[LCV_i = LCV.F_i.k_1 \quad (5)\]  

\[LCV_T = \sum_{i=1}^{n} LCV_i \quad (6)\]  

\[P = LCV_T.\eta .W.k_2 \quad (7)\]  

\[E = P.C_F.24 \quad (8)\]  

where \( LCV \) is the Lower calorific value (kcal/kg); \( LCV_i \) denotes the Calorific value of waste fraction (kJ/kg); \( k_1 \) represents the conversion constant from kcal/kg to kJ/kg equivalent to 4.184; \( LCV_T \) is the total calorific value of all solid waste types (kJ/kg); \( P \) denotes the electric power in kW; \( \eta \) is the electric recovery of energy generation systems (22% (FEAM, 2012)); \( W \) is the annual solid waste generated (kg); \( k_2 \) is the unit adjustment constant (0.01157); \( E \) is the annual energy generated (MWh/year); \( C_F \) is the capacity factor (80% (FEAM, 2012), 24 is the number of hours in a day.  

In the study, we assume a calorific value (wet basis) of 758 kcal/kg for organic waste (Ozyuguran et al., 2018); 3192 kcal/kg for plastic (Escamilla-García et al., 2019); 2729 kcal/kg for paper (da Silva et al., 2020); and 2450 kcal/kg for textile (JICA, 2015).  

The Levelized Cost of Electricity, \( LCOE \), (\( \$ /MWh \)) is then derived as follows:  

\[LCOE = \frac{K_c.K_{RF} + O_f}{E} \quad (9)\]  

where \( K_c \) is the capital cost (\( \$ \), \( K_{RF} \) represents the capital recovery factor, \( O_f \) indicates the fixed operation and maintenance costs (\( \$ \), and \( E \) represents the annual electricity generation (MWh).  

The capital recovery factor, \( K_{RF} \), may be estimated as follows (Dhunny et al., 2020):  

\[K_{RF} = \frac{i(1 + i)^t}{(1 + i)^t - 1} \quad (10)\]  

where \( i \) is the discount rate (\%) and \( t \) is the economic life (years) of the waste-to-energy technology.  

The assumptions for deriving the \( LCOE \) include a project lifetime of 20 years and a discount rate of 10% (RoM, 2019).  

### 4. Results  

#### 4.1. Landfill & LFG recovery system  

The identification of an additional landfill to support the business-as-usual solid waste management system necessitates the integration of relevant factors. Regions located at some distance from settlement areas, water bodies, flow accumulation paths and roads are identified, while catering for the closeness of the site to regions of highest population densities (indicative of highest volumetric flow of wastes), transfer stations and grid networks. Land factors including permeability, slope, elevation and dispersion of air pollution are also taken into consideration.  

The MCDA analysis begins with the rescaling of factors to bring them on a common scale prior to combining them using the weights in Table 4a and derived from the decision matrix presented in Table 4b. The AHP method involved 55 pairwise comparisons, yielding a consistency ratio of 4.5%, which is deemed acceptable due to being lower than the 10% threshold value. The derived weights presented in Table 4a are based on the principal eigenvalue of 11.68, with an eigenvector solution comprising of 6 iterations and a Kronecker delta, \( \delta \), value of \( 4.0 \times 10^{-8} \). The resulting map in Fig. 6 shows the suitability of sites for the construction of a landfill with LFG system.  

The identified regions regarded as suitable for landfill construction and primarily influenced by the nearness to regions of high population densities and transfer stations, are shown in Fig. 6. Of particular interest are regions concentrated in the southern plains of the western region of Albion and in the vicinity of the eastern site of Eroignard. Other suitable sites around the island include the central upland regions of Melrose and in the vicinity of the southern plains of Henrietta. These sites are ideally located away from settlement areas (>2 km) and are suitably positioned on crop/barren lands with relatively low productivity levels and adequate geomorphological and soil characteristics. Additionally, the proximity of these sites to the transmission grid network would facilitate the injection of electricity generated from landfill gas to help decarbonize the current carbon-intensive grid. The nearness of the identified sites to transfer stations around the island would ease the transportation of solid wastes to the landfill.  

### 4.2. Composting facility  

Identification of an optimal location for the construction of a composting facility requires that the site be placed at some distance from settlement areas, water bodies, flow accumulation paths and roads to ensure the social needs of the inhabitants residing near the facility. Climatic parameters including ideal temperature range to improve decomposition of organic wastes and low precipitation values which would facilitate the composting process are favoured. Regions falling in the vicinities of the highest population densities are considered so as to reduce the overall transportation costs from transfer stations to the composting facility. Land suitability factors, including slope, elevation, land use, aspect and geology are also considered in the model implementation.  

Rescaling of factors is first performed in order to bring them on a common scale before applying the WLC combinatorial technique using the weights derived in Table 5a as acquired from the decision matrix presented in Table 5b. The AHP method involved 78 pairwise comparisons, yielding a consistency ratio of 6.0%, which is deemed acceptable due to being lower than the 10% threshold value. The derived weights presented in Table 5a are based on the principal eigenvalue of 14.11,

## Page 10

Table 4
AHP results showing the (a) factor weights and (b) decision matrix for the business as Usual (Landfilling with LFG system) model.

| (a) Factor weights | Criteria | Weight | Rank |
|---------------------|----------|--------|------|
| \( Z_1 \)         | Distance to population density | 24.5% | 1    |
| \( Z_2 \)         | Distance to transfer stations | 21.6% | 2    |
| \( Z_3 \)         | Distance to water bodies | 16.1% | 3    |
| \( Z_4 \)         | Distance to flow accumulation paths | 11.5% | 4    |
| \( Z_5 \)         | Land use | 8.2%  | 5    |
| \( Z_6 \)         | Distance to grid network | 5.9%  | 6    |
| \( Z_7 \)         | Geology | 4.2%  | 7    |
| \( Z_8 \)         | Slope | 3.0%  | 8    |
| \( Z_9 \)         | Aspect | 2.2%  | 9    |
| \( Z_{10} \)       | Distance to road network | 1.6% | 10   |
| \( Z_{11} \)       | Elevation | 1.3% | 11   |

| (b) Decision matrix | \( Z_1 \) | \( Z_2 \) | \( Z_3 \) | \( Z_4 \) | \( Z_5 \) | \( Z_6 \) | \( Z_7 \) | \( Z_8 \) | \( Z_9 \) | \( Z_{10} \) | \( Z_{11} \) |
|---------------------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|
| \( Z_1 \)         | 1        | 2.00     | 2.00     | 3.00     | 4.00     | 5.00     | 6.00     | 7.00     | 8.00     | 9.00     | 9.00     |
| \( Z_2 \)         | 0.50     | 1        | 2.00     | 3.00     | 4.00     | 5.00     | 6.00     | 7.00     | 8.00     | 9.00     | 9.00     |
| \( Z_3 \)         | 0.50     | 0.50     | 1        | 2.00     | 3.00     | 4.00     | 5.00     | 6.00     | 7.00     | 8.00     | 9.00     |
| \( Z_4 \)         | 0.33     | 0.33     | 0.50     | 1        | 2.00     | 3.00     | 4.00     | 5.00     | 6.00     | 7.00     | 8.00     |
| \( Z_5 \)         | 0.25     | 0.25     | 0.33     | 0.50     | 1        | 2.00     | 3.00     | 4.00     | 5.00     | 6.00     | 7.00     |
| \( Z_6 \)         | 0.20     | 0.20     | 0.25     | 0.33     | 0.50     | 1        | 2.00     | 3.00     | 4.00     | 5.00     | 6.00     |
| \( Z_7 \)         | 0.17     | 0.17     | 0.20     | 0.25     | 0.33     | 0.50     | 1        | 2.00     | 3.00     | 4.00     | 5.00     |
| \( Z_8 \)         | 0.14     | 0.14     | 0.17     | 0.20     | 0.25     | 0.33     | 0.50     | 1        | 2.00     | 3.00     | 4.00     |
| \( Z_9 \)         | 0.12     | 0.12     | 0.14     | 0.17     | 0.20     | 0.25     | 0.33     | 0.50     | 1        | 2.00     | 3.00     |
| \( Z_{10} \)       | 0.11     | 0.11     | 0.12     | 0.14     | 0.17     | 0.20     | 0.25     | 0.33     | 0.50     | 1        | 2.00     |
| \( Z_{11} \)       | 0.11     | 0.11     | 0.11     | 0.12     | 0.14     | 0.17     | 0.20     | 0.25     | 0.33     | 0.50     | 1        |

**Fig. 6.** Map of Mauritius showing suitability of sites for the construction of a landfill with LFG system (BAU Scenario).

with an eigenvector solution comprising of 7 iterations and a Kronecker delta, \( \delta \), value of \( 7.9 \times 10^{-9} \). Fig. 7 delineates regions ranked as highly to lowly suitable for the placement of a composting facility in Mauritius and is principally influenced by nearness to agricultural lands.

Owing to the large expanse of agricultural lands in the northern region of Mauritius where the composts produced may be applied to reduce the necessity on chemical fertilizers while boosting crop yield, the regions in the vicinity of Piton and Poudre d'Or may be regarded as suitable for the placement of a composting facility. Favourable sites are also revealed in the eastern regions near Ecroignard and Clemencia, as well as in the vicinity of the central plateau region of Melrose. These regions have the benefit of being located in close proximity to lands having high agricultural productivity levels where the composts produced by the optimally located facility may be applied.

4.3. Incineration plant

The implemented model for identifying an optimum site for the placement of an incineration plant necessitates the consideration of multiple factors, including the distance of the facility to settlement areas, water bodies, flow accumulation paths and roads. In addition to land specifications, the proximity to grid transmission lines is taken into consideration in the model to facilitate the injection of clean electricity into the grid for power sector decarbonization. The nearness of the site to construction industries are favoured so as to encourage fly ash recovery, thereby encouraging industrial symbiosis for circular economy.

After the factors are normalized to bring them on a common scale, WLC technique is applied to combine them using the weights derived in Table 6a and acquired from the decision matrix presented in Table 6b. The AHP method involved 66 pairwise comparisons, yielding a consistency ratio of 6.1%, which is deemed acceptable due to being lower than the 10% threshold value. The derived weights presented in Table 6a are based on the principal eigenvalue of 13.03, with an eigenvector solution comprising of 7 iterations and a Kronecker delta, \( \delta \), value of \( 6.4 \times 10^{-9} \). Fig. 8 shows regions ranked as highly to lowly suitable for the placement of an incineration plant and is influenced by the proximity to settlement areas and transfer stations.

From Fig. 8, it can be observed that there are less favourable sites on spatial scales, especially in the South and East, for the placement of an incineration plant as compared to the landfill & LFG and composting scenarios. The highly suitable sites tend to be concentrated mostly in the western region of the island near Tamarin, the central region near Seizieme Mille, and the northern region near Fond du Sac. These sites have the advantage of being located near steelmaking, cement and

## Page 11

Table 5
AHP results showing the (a) factor weights and (b) decision matrix for the composting model.

| (a) Factor weights | Criteria | Weight | Rank |
|---------------------|----------|--------|------|
| \( Z_1 \)         | Distance to population density | 20.6%  | 1    |
| \( Z_2 \)         | Distance to agricultural areas | 17.3%  | 2    |
| \( Z_3 \)         | Distance to transfer stations | 14.9%  | 3    |
| \( Z_4 \)         | Distance to water bodies | 12.8%  | 4    |
| \( Z_5 \)         | Distance to flow accumulation paths | 9.5%   | 5    |
| \( Z_6 \)         | Land use | 7.1%   | 6    |
| \( Z_7 \)         | Precipitation | 5.2%   | 7    |
| \( Z_8 \)         | Temperature | 3.9%   | 8    |
| \( Z_9 \)         | Geology | 2.9%   | 9    |
| \( Z_{10} \)       | Slope | 2.1%   | 10   |
| \( Z_{11} \)       | Aspect | 1.6%   | 11   |
| \( Z_{12} \)       | Distance to road network | 1.2%   | 12   |
| \( Z_{13} \)       | Elevation | 1.0%   | 13   |

| (b) Decision matrix | \( Z_1 \) | \( Z_2 \) | \( Z_3 \) | \( Z_4 \) | \( Z_5 \) | \( Z_6 \) | \( Z_7 \) | \( Z_8 \) | \( Z_9 \) | \( Z_{10} \) | \( Z_{11} \) | \( Z_{12} \) | \( Z_{13} \) |
|---------------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| \( Z_1 \)         | 1       | 2.00    | 2.00    | 3.00    | 4.00    | 4.00    | 5.00    | 5.00    | 5.00    | 6.00    | 7.00    | 8.00    | 9.00    |
| \( Z_2 \)         | 0.50    | 1       | 1.00    | 2.00    | 3.00    | 3.00    | 4.00    | 4.00    | 5.00    | 6.00    | 7.00    | 8.00    | 9.00    |
| \( Z_3 \)         | 0.50    | 1.00    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    | 8.00    | 9.00    | 9.00    | 9.00    |
| \( Z_4 \)         | 0.33    | 0.50    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    | 8.00    | 9.00    | 9.00    |
| \( Z_5 \)         | 0.25    | 0.33    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    | 8.00    | 9.00    |
| \( Z_6 \)         | 0.20    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    | 8.00    |
| \( Z_7 \)         | 0.20    | 0.25    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    |
| \( Z_8 \)         | 0.20    | 0.25    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    |
| \( Z_9 \)         | 0.20    | 0.20    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    |
| \( Z_{10} \)       | 0.11    | 0.11    | 0.12    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    |
| \( Z_{11} \)       | 0.14    | 0.14    | 0.11    | 0.12    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    |
| \( Z_{12} \)       | 0.12    | 0.12    | 0.11    | 0.11    | 0.12    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    |
| \( Z_{13} \)       | 0.11    | 0.11    | 0.11    | 0.11    | 0.12    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    |

**Fig. 7.** Map of Mauritius showing suitability of sites for the construction of a composting plant.

concrete industries (Fig. 5), where the fly ash generated by the incineration process may be used to foster industrial symbiosis. The relative proximity of these sites to regions of highest population densities which results in the highest tonnage of solid waste produced, would imply significant cost reductions in solid waste transportations from Roche Bois, La Chaumiere and La Brasserie transfer stations to the incineration plant.

4.4. Long-term environmental and cost benefits

Using estimated lower calorific values of organic waste (1712.59 kJ/kg), paper waste (1712.72 kJ/kg), plastic waste (1869.75 kJ/kg), and textile waste (512.54 kJ/kg), a total lower calorific value of 5807.60 kJ/kg is derived for Mauritius. The annual energy yield corresponding to the incineration of solid waste streams in the country is equivalent to 128.0 GWh, corresponding to an installed waste incinerator capacity of 18.2 MW. Estimation of the landfill gas potential for Mauritius, on the other hand, using the same solid waste stream resulted in a peak value of 67 GWh (Purmessur and Surroop, 2019). Consequently, the energy generated by the incinerator is roughly 2 times higher than that generated by landfill gas for the same solid waste stream. This result concurs with the findings of da Silva et al. (2020) who reported an incinerator to landfill gas energy generation potential ratio of 2.8.

The marginal cost of implementing an incineration facility in Mauritius assuming a capital cost of $3300/kW and a maintenance cost of $105/kW (RoM, 2019) approximates to $70/MWh, while the LCOE of a landfill gas facility assuming a capital cost of $2500/kW and a maintenance cost of $500/kW (RoM, 2019) approaches $113/MWh. The LCOE derived for landfill gas plant concurs with the $119/MWh value reported by Shea and Ramgolam (2019). Since the marginal costs of heavy fuel oil and coal are about $218/MWh and $126/MWh, respectively, waste-to-energy facilities including incineration

## Page 12

Table 6
AHP results showing the (a) factor weights and (b) decision matrix for the incineration model.

| (a) Factor weights | Criteria | Weight | Rank |
|---------------------|----------|--------|------|
| \( Z_1 \)         | Distance to population density | 25.8%  | 1    |
| \( Z_2 \)         | Distance to transfer stations | 19.9%  | 2    |
| \( Z_3 \)         | Distance to water bodies | 15.1%  | 3    |
| \( Z_4 \)         | Distance to flow accumulation paths | 11.2%  | 4    |
| \( Z_5 \)         | Proximity to construction industry | 7.4%   | 5    |
| \( Z_6 \)         | Land use | 6.0%   | 6    |
| \( Z_7 \)         | Distance to grid network | 4.4%   | 7    |
| \( Z_8 \)         | Geology | 3.2%   | 8    |
| \( Z_9 \)         | Slope | 2.3%   | 9    |
| \( Z_{10} \)       | Aspect | 2.2%   | 10   |
| \( Z_{11} \)       | Distance to road network | 1.3%   | 11   |
| \( Z_{12} \)       | Elevation | 1.1%   | 12   |

| (b) Decision matrix | \( Z_1 \) | \( Z_2 \) | \( Z_3 \) | \( Z_4 \) | \( Z_5 \) | \( Z_6 \) | \( Z_7 \) | \( Z_8 \) | \( Z_9 \) | \( Z_{10} \) | \( Z_{11} \) | \( Z_{12} \) |
|---------------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| \( Z_1 \)         | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    | 7.00    | 8.00    | 8.00    | 9.00    | 9.00    |
| \( Z_2 \)         | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    | 8.00    | 8.00    | 9.00    | 9.00    |
| \( Z_3 \)         | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    | 8.00    | 9.00    | 9.00    |
| \( Z_4 \)         | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    | 8.00    | 9.00    |
| \( Z_5 \)         | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    | 8.00    |
| \( Z_6 \)         | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    | 7.00    |
| \( Z_7 \)         | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    | 6.00    |
| \( Z_8 \)         | 0.14    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    | 5.00    |
| \( Z_9 \)         | 0.12    | 0.12    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    | 4.00    |
| \( Z_{10} \)       | 0.12    | 0.12    | 0.12    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    | 3.00    |
| \( Z_{11} \)       | 0.11    | 0.11    | 0.11    | 0.12    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       | 2.00    |
| \( Z_{12} \)       | 0.11    | 0.11    | 0.11    | 0.11    | 0.12    | 0.14    | 0.17    | 0.20    | 0.25    | 0.33    | 0.50    | 1       |

**Fig. 8.** Map of Mauritius showing suitability of sites for the construction of an incineration plant.

the electricity requirement of the country from waste incineration and about 2% from landfill gas using equivalent solid waste streams.

Given the lower marginal cost of generating electricity via the incineration process as compared to landfill gas, in addition to the higher technical potential of the former, implementation of an incineration facility holds the promise of long-term economic and environmental benefits, stemming from the reduction in imported heavy fuel oil and coal combustion for electricity generation.

5. Discussions

The handling and disposal of municipal solid wastes is a growing concern in Mauritius, with the increasing volume of solid waste generated and the saturation of the sole landfill facility on the island, Mare Chicose. Numerous gaps exist in the current solid waste management system of the country which is outdated and goes against the precepts of sustainable solid waste management whereby more thrust is laid on material and energy recovery (Beerachee, 2020). A geospatial multi-criterial analysis comprising of three main scenarios: landfill & LFG, incineration and composting, have been proposed to address the long-term solid waste management problem of the island.

Within this analysis, it is also important to recognize many limitations and trade-offs when it comes to solid waste management. While minimization of solid waste and improved recycling capacity are the preferred options for Mauritius, there is a necessity to deal with the current growing problem of solid waste generation. Though the proposed combined facility helps to manage present solid waste management and reduce methane emissions from landfill, it is vital to integrate circular economy principles into Mauritius' waste in order to avoid "creep" of solid waste generation where solid waste reduction and recycling are no longer prioritized.

A solid waste management framework is proposed where solid waste segregation into organic, recyclable, and combustible scrap waste (e.g. vehicle tires, woody and textile materials) streams is performed at respective transfer stations or at designated Civic Amenity Centres (Recycling stations) identified by the local Government. To facilitate solid waste segregation, the promulgation of a regulation to encourage people to sort out their solid wastes at home into respective solid waste categories is recommended. Organic food, garden, and paper wastes would be directed to a combined landfill and composting facility which is optimally located on the island and equipped with a waste-to-energy

## Page 13

system to convert LFG from waste into electricity. A fraction of the organic waste may be utilized in compost production for subsequent use in nearby agricultural fields to boost crop yield while dampening the country's dependence on chemical fertilizers. To circumvent the problem of Mare Chicose becoming redundant in the future under this framework, the landfill could be converted into a permanent transfer station for the southern region. Recyclable textile, plastic and paper wastes would be, on the other hand, channeled to respective recycling stations on the island to foster material recovery. A higher share of the solid waste stream, which are inherently combustible materials with high calorific values, and include primarily organic products, non-recyclable plastics, rubber tires, woody and textile materials would be directed to an incineration plant, optimally located on the island, to reduce the volume of solid wastes while contributing to energy recovery using the thermal capacity inherent in MSW. Due to the inherently higher generation potential and lower costs incurred in the electricity production from incineration, the latter should be the preferred option over LFG recovery process for dealing with the higher share of the solid waste stream.

The landfill (with LFG system) and composting scenarios proposed in this paper consider rigorous criteria, as laid down in Table 1. Currently, Mare Chicose is situated in a region which can be rated as fair since it is located relatively far from all transfer stations (average distance of 24.94 km) and some 1.9 km from settlements, where residents do complain of bad smells originating from the landfill (Goorah et al., 2009). The analyses conducted (Figs. 6 and 7) reveal propitious regions around the island for the construction of a landfill and a composting facility, of which, only about 10 of them fulfil the key requirements. Among the sites considered, the western regions of Albion and Tamarin will undergo significant regional developments in the future, while the region near Henrietta contains dense river networks which may result in the transportation of landfill leachate. Potential sites retained for landfill constructions include the surroundings of Ecroignard and Melrose (Table 7). Of these two sites, the central upland region of Melrose (Fig. 9a) is favoured due to its nearness to all transfer stations, and hence savings in transportation costs and carbon dioxide emissions, (average distance of 16.35 km), more particularly to those near Plaines Wilhems and Port Louis which receive the highest volumes of municipal solid waste around the island. The site near Melrose is situated at a distance of 2.52 km from the nearest settlement area, lies far from water bodies and river density networks, and is close to the transmission line (2.34 km) to facilitate the injection of electricity derived from LFG into the grid network. Additionally, Melrose is a region with significant agricultural productivity and favourable climate regime to optimize on the composting process and improve crop yield.

The suitability analysis for the incineration scenario to deal with combustible solid wastes in Mauritius has shown the western, central plateau, and northern regions of the island to be favourable sites (Fig. 8). Owing to future development prospects in the western region of Mauritius, only the central plateau region near Seizieme Mille and northern region near Fond du Sac are considered, as shown in Table 7. The region near Seizieme Mille (Fig. 9b) is favoured for the placement of an incineration facility owing to its relative remoteness from settlement areas (2.10 km) while still being located in proximity to the region of highest population density where the influx of solid wastes to transfer stations is greatest. Moreover, the average distance to transfer stations is lower than Fond du Sac (about 4.75 km less) which will result in long term savings in transportation costs and carbon dioxide emissions. The region of Seizieme Mille is favorably located near the transmission line (3.81 km) to facilitate the injection of electricity from the incineration facility to the grid network, and benefits from adequate soil and appropriate slope characteristics. The nearness of the site to both steelmaking and concrete/cement industries would foster industrial symbiosis of fly ash generated during the incineration process, facilitating circular economy.

5.1. Recycling and industrial symbiosis

There is considerable potential for industrial symbiosis on the island to reduce the amount of landfill solid wastes and encourage material recovery. As stated by Mauthoor (2017), industrial solid wastes from the major polluting industries on the island, namely slaughterhouse, edible

### Table 7

Specifications of sites identified for the placement of a combined landfill and composting facility and for an incineration plant.

| Combined Landfill and Composting Facility | Incineration Plant | Combined Landfill and Composting Facility | Incineration Plant |
|--------------------------------------------|-------------------|--------------------------------------------|-------------------|
| **Melrose**                                | **Ecroignard**    | **Seizieme Mille**                            | **Fond du Sac**    |
| GPS Locations                              | -20.276°; 57.612°   | -20.246°; 57.728°                          | -20.358°; 57.529°    |
| Minimum distance to settlement areas       | 2.52 km            | 2.21 km                                  | 2.10 km            |
| Minimum distance to region of highest population density | 8.58 km | 22.24 km | 2.47 km | 13.65 km |
| Average distance to transfer stations       | 16.35 km          | 19.59 km                                  | 18.97 km          |
| Minimum distance to grid lines              | 2.34 km            | 0.69 km                                   | 3.81 km           |
| Minimum distance to water bodies            | 4.38 km            | 14.18 km                                  | 2.54 km           |
| Minimum distance to main road                | 2.08 km            | 2.31 km                                  | 2.19 km           |
| River density network                        | Low High           | Low High                                  | Low (Not applicable) |
| Agricultural productivity level of nearby regions | | | | |
| Soil type                                  | Very Rocky Laosocial Brown Forest Soils (Moderately/imperfectly drained) | Rocky Laosocial Brown Forest Soils (Moderately/imperfectly drained) | Very Rocky Laosocial Brown Forest Soils (Moderately/imperfectly drained) |
| Slope                                      | 0.534%            | 0.478%                                  | 0.698%           |
| Elevation                                   | 376 m              | 98 m                                   | 633 m            |
| Propagation of air pollution              | Low due to being shielded by Grand Port Range | High due to being exposed to prevailing trade winds | Fair due to being exposed to upper plain winds |
| Annual Precipitation                        | 2055 mm            | 1891 mm                                  | (Not applicable) |
| Annual Temperature                          | 21.7 °C            | 22.9 °C                                  | (Not applicable) |
| Distance to nearest construction industry | (Not applicable) | (Not applicable) | 10.5 km |

### Table 8

Specifications of sites identified for the placement of a combined landfill and composting facility and for an incineration plant.

| Incineration Plant | Combined Landfill and Composting Facility | Incineration Plant |
|-------------------|--------------------------------------------|-------------------|
| **Melrose**        | **Ecroignard**                            | **Seizieme Mille** |
| GOS Locations     | -20.276°; 57.612°                           | -20.246°; 57.728° |
| Minimum distance to settlement areas | 2.52 km | 2.21 km | 2.10 km |
| Minimum distance to region of highest population density | 8.58 km | 22.24 km | 2.47 km |
| Average distance to transfer stations | 16.35 km | 19.59 km | 18.97 km |
| Minimum distance to grid lines | 2.34 km | 0.69 km | 3.81 km |
| Minimum distance to water bodies | 4.38 km | 14.18 km | 2.54 km |
| Minimum distance to main road | 2.08 km | 2.31 km | 2.19 km |
| River density network | Low High           | Low High                                  | Low (Not applicable) |
| Agricultural productivity level of nearby regions | | | | |
| Soil type          | Very Rocky Laosocial Brown Forest Soils (Moderately/imperfectly drained) | Rocky Laosocial Brown Forest Soils (Moderately/imperfectly drained) | Very Rocky Laosocial Brown Forest Soils (Moderately/imperfectly drained) |
| Slope             | 0.534%            | 0.478%                                  | 0.698%           |
| Elevation         | 376 m              | 98 m                                   | 633 m            |
| Propagation of air pollution | Low due to being shielded by Grand Port Range | High due to being exposed to prevailing trade winds | Fair due to being exposed to upper plain winds |
| Annual Precipitation | 2055 mm            | 1891 mm                                  | (Not applicable) |
| Annual Temperature | 21.7 °C            | 22.9 °C                                  | (Not applicable) |
| Distance to nearest construction industry | (Not applicable) | (Not applicable) | 10.5 km |

## Page 14

oil refinery and scrap metal, can be used in the construction, agro-industry, animal feed, composting, wastewater treatment, and waste-to-energy industries. However, ideally, based on Circular Economy principles, waste-to-energy should be resorted when opportunities for material recovery are exhausted. There is scope for the recycling of textile materials, wooden pallets, paper/carton, and tires. Waste tires could be used as coastal defenses to attenuate the impact of wave action on the shoreline, thereby reducing coastal erosion (Karlsson and Hovelsrud, 2015). Wooden pallets may be used in artisanal product manufacturing with the potential to constitute an emerging local market. Recycled paper/carton, on the other hand, could be used in food and product packaging.

6. Conclusions

A GIS-based multi-criteria model was implemented to identify optimal locations for the constructions of an incineration plant and a combined landfill and composting facility equipped with an LFG recovery system. The identified site of Melrose was preferred for the placement of a combined landfill and composting facility since it benefits from a range of climatological, socio-economic and agro-suitability conditions. The site of Seizieme Mille, on the other hand, was favoured for the construction of an incineration plant based on a set of sociotechnical, climatic, environmental and economic factors. The proposed facilities are expected to address the long-term solid waste management issue of Mauritius as solid waste streams would be primarily used to foster material and energy recoveries.

There are a few key contributions of this work. Firstly, this work breaks precedent from other studies in that it considers multiple solid waste management options together, rather than presenting a singular analysis of landfill sites. Furthermore, by embedding the parameters of legal and social constraints, as well as technical site suitability, it helps to foster integrated decision-making.

Aligning with the research hypothesis, data collected illustrates opportunities that solid waste management opens up for the cleaner production of electricity and raw material for industrial processes through symbiosis. Technical potentials for the generation of electricity from wastes through incineration and landfill gas, were estimated at 128.0 GWh and 67 GWh, respectively, representing 4% and 2% of the national annual share of electricity generation, respectively. Long-term environmental and economic benefits would be derived from the implementation of waste-to-energy facilities at the expense of fossil fuel electricity generation, mainly attributed to the lower marginal costs of generating electricity from landfill gas ( \(119/MWh\) ) and incineration ( \(70/MWh\) ) as compared to fuel oil ( \(218/MWh\) ) and coal ( \(126/MWh\) ). Avenues for the recycling of vehicle tires, wooden pallets, textile, and paper/cartons wastes are discussed, alongside suggestions to foster industrial symbiosis and other material recovery techniques.

**CRediT authorship contribution statement**

Jay R.S. Doorga: Involved in the conception and design of the study, acquisition of data, analysis and interpretation of data, and drafting of the manuscript. Soonil D.D.V. Rughooputh: Assisted the corresponding author with technical knowledge and support. Sum Yue Chung: Revised the paper for important intellectual content. Alexis McGivern: Revised the paper for important intellectual content.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Page 15

The materials presented in this study was supported by the Université des Mascareignes and the University of Mauritius. We thank the four anonymous reviewers who provided highly insightful comments to help improve the work presented in this paper. The authors are thankful for the data from the Cartographic Section of the Ministry of Housing and Lands, European Soil Data Centre, Mauritius Meteorological Services, Central Electricity Board, UNEP-WCMC and IUCN, and the Climate Hazards Group. Google Earth images (© 2021 Maxar Technologies) were sourced and analyzed from Google Earth 3D. The authors acknowledge the use of ESRI ArcMap - version 10.3 for geospatial analysis, and BPMSG for AHP weight computations.  

Appendix A. Supplementary dataSupplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2021.130282.  

## References

Ajibade, F.O., Olajire, O.O., Ajibade, T.F., Nwogwu, N.A., Lasisi, K.H., Alo, A.B., Owolabi, T.A., Adewumi, J.R., 2019. Combining multicriteria decision analysis with GIS for suitably siting landfills in a Nigerian state. Environ. Sustain. Indicat. 3, 100010. Akther, A., Ahamed, T., Takigawa, T., Noguchi, R., 2016. GIS-based multi-criteria analysis for urban waste management. J. Jpn. Inst. Energy 95 (5), 457-467. Aksoy, E., San, B.T., 2019. Geographical information systems (GIS) and multi-criteria decision analysis (MCDA) integration for sustainable landfill site selection considering dynamic data source. Bull. Eng. Geol. Environ. 78 (2), 779-791. Alkaradaghi, K., Ali, S.S., Al-Ansari, N., Laue, J., Chabuk, A., 2019. Landfill site selection using MCDM methods and GIS in the Sulaimaniyah Governorate, Iraq. Sustainability 11 (17), 4530. Azevedo, V.W.B., Candeias, A.L.B., Tiba, C., 2017. Location study of solar thermal power plant in the state of Pernambuco using geoprocessing technologies and multiple-criteria analysis. Energies 10 (7), 1042. Beerache, B., 2020. Theme: Solid Waste Management. Available online at: https://e environment.govmu.org/Documents/human%20development%20report/Presentatio n_post%20assises.16.12.20. pdf?cfs=1&e=01ORWS, 11th August 2021. Belton, V., 1986. A comparison of the analytic hierarchy process and a simple multi-attribute value function. Eur. J. Oper. Res. 26 (1), 7-21. Chen, L., de Haro Marti, M., Moore, A., Falen, C., 2011. The composting process. Dairy Manure Compost Production Use Idaho 2, 513-532. da Silva, L.J.D.V.B., dos Santos, I.F.S., Mensah, J.H.R., Gonçalves, A.T.T., Barros, R.M., 2020. Incineration of municipal solid waste in Brazil: an analysis of the economically viable energy potential. Renew. Energy 149, 1386-1394. Dhunny, A.Z., Timmons, D.S., Allam, Z., Lollchund, M.R., Cunden, T.S.M., 2020. An economic assessment of near-shore wind farm development using a weather research forecast-based genetic algorithm model. Energy 201, 117541. Defimedia, 2019. Statistics: 61,000 tonnes de déchets de plus enfouies à Mare-Chicose entre 2017 et 2018. Available online at: https://defimedia.info/statistiques-61-000-t onnes-de-dechets-de-plus-enfouies-mare-chicose-entre-2017-et-2018?fbclid I=wAR0qUfIT5cJwNZLv0uBiyqBqu8nwLPkdqFmGFrTlirajmJlyg-QOSOdAkA, 15th July 2021. Demesouka, O.E., Vavatsikos, A.P., Anagnostopoulos, K.P., 2014. GIS-based multicriteria municipal solid waste landfill suitability analysis: a review of the methodologies performed and criteria implemented. Waste Manag. Res. 32 (4), 270-296. Escamilla-García, P.E., Tavera-Cortés, M.E., Pérez-Soto, F., 2019. Characterisation and calorific potential of waste generated in Mexico City for energy production. Int. J. Environ. Waste Manag. 23 (2), 123-140. Escamilla-García, P.E., Camarillo-López, R.H., Carrasco-Hernández, R., Fernández- Rodríguez, E., Legal-Hernández, J.M., 2020. Technical and economic analysis of energy generation from waste incineration in Mexico. Energy Strategy Reviews 31, 100542. EEMO, 2018. Energy observatory report 2018. Available online at: https://eemo.govmu. org/Documents/Reports/2018/Obx-Report2018-100720.pdf, 18th July 2021. FAO, 1973. Land resources and agricultural suitability map of Mauritius. Available online at: https://edepot.wur.nl/481794, 1st August 2021. FEAM, 2012. State foundation of the environment. Energy use of urban waste: orientation for Minas Gerais municipalities. Available online at: http://www.feam. br/images/stories/Publicacoes/aproveitamento%20energetico%20de%20rsu_guia% 20de%20orientaes_versao_publicacao_on_line.pdf, 10th November 2021. Funk, C.C., Peterson, P.J., Landsfeld, M.F., Pedreros, D.H., Verdin, J.P., Rowland, J.D., Romero, B.E., Husak, G.J., Michaelsen, J.C., Verdin, A.P., 2014. A quasi-global precipitation time series for drought monitoring. US Geological Survey data series 832 (4), 1-12. Gbanie, S.P., Tengbe, P.B., Momoh, J.S., Medo, J., Kabba, V.T.S., 2013. Modelling Landfill Location Using Geographic Information Systems (GIS) and Multi-Criteria Decision Analysis (MCDA): Case Study Bo, Southern Sierra Leone, vol. 36. Applied Geography, pp. 3-12.  

GoM, 2019. Controle des déchets plastiques. Available online at: https://environment.go vmu.org/Documents/Assises/Final%20PLASTIC%20AMENDED%20VERSION.% 201012.pdf, 20th July 2021. GoM, 2020. The Solid Waste Management Division. Available online at: https://envir nment.govmu.org/Pages/swmd/SWMD-Waste-Disposal-Sites.aspx, 20th July 2021. Goorah, S.S.D., Esmyot, M.L.I., Boojahwon, R., 2009. The health impact of nonhazardous solid waste disposal in a community: the case of the Mare Chicose landfill in Mauritius. J. Environ. Health 72 (1), 48-55. Huang, T.Y., Chuieh, P.T., 2015. Life cycle assessment of reusing fly ash from municipal solid waste incineration. Procedia Eng. 118, 984-991. Ighrawve, D.E., Babatunde, D.E., 2019. Evaluation of landfill gas plant siting problem: a multi-criteria approach. 1-10, (1) 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6

## Page 16

UNEP, 1998. Management of wastes in small island developing States. Available online at: http://islands.unep.ch/dd98-7a2.htm, 12th November 2021.UNEP-WCMC and IUCN, 2021. Protected Planet: the World Database on Protected Areas (WDPA) [Online]. November 2021, Cambridge, UK: UNEP-WCMC and IUCN. Available at: www.protectedplanet.net.Wang, G., Qin, L., Li, G., Chen, L., 2009. Landfill site selection using spatial information technologies and AHP: a case study in Beijing, China. J. Environ. Manag. 90 (8), 2414-2421.

