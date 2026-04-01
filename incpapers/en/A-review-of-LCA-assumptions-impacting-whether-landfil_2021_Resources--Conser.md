## Page 1

A review of LCA assumptions impacting whether landfilling or incineration results in less greenhouse gas emissions

Malak Anshassi\textsuperscript{a}, Hannah Sackles\textsuperscript{a}, Timothy G. Townsend\textsuperscript{a,∗}

\textsuperscript{a} Department of Environmental Engineering Sciences, University of Florida, P. O. Box 116450, Gainesville, FL 32611-6450, USA

ABSTRACT

One common life cycle assessment (LCA) focus is to understand whether landfill or municipal solid waste incineration (MSWI) treatment is more environmentally favorable. Past studies have focused on evaluating which disposal treatment method had the least greenhouse gas (GHG) emissions footprint and in most cases MSWI treatment was more favorable. Surprisingly, several studies reported contrasting results where landfilling was more GHG emissions favorable than MSWI. Here, we compiled numerous peer-reviewed papers and identified which key LCA assumptions resulted in a paper reporting landfill or MSWI treatment to be more favorable. The assumptions related to landfill gas management, specifically, a high gas collection (>75%) and landfill gas-to-energy recovery efficiency (>90%) were reported as crucial for landfilling to be more favorable. The MSWI treatment assumptions of including energy recovery offsets from when energy is produced from incinerated waste and used to replace fossil fuel-based energy sources was key for MSWI to be more favorable. The review findings provided a general insight on key assumptions, however we aimed to understand which specific assumptions had the greatest influence on results. To do so, we used the review findings to tailor an LCA analysis where we assessed whether landfilling or MSWI was more GHG emissions favorable based on changing waste stream composition, landfill gas management, and energy grid. An aggressive gas collection management (collecting gas early and long with gas-to-energy), a waste stream with more plastic (>40%), and a more fossil-based energy grid (>50%) favored landfilling.

1. Introduction

Globally, the most dominant form of controlled waste disposal is through sanitary landfills at 37% (Kaza et al., 2018). However, in Western Europe, Japan, and South Korea, the prominent disposal method is municipal solid waste incineration (MSWI) (Kaza et al., 2018), which aligns with the concept of circular economy since energy is recovered (Lausselet et al., 2017; Malinauskaite et al., 2017; Di Foggia and Beccarello, 2021). The decision to either burn or bury waste is influenced by constraints from resource availability (Scharff, 2014), legislative requirements (Mayer et al., 2020), social attitudes (Baxter et al., 2016), and environmental impacts (AlQattan et al., 2018). Many previous studies have reported MSWI to have more environmental benefits than landfilling (Feo and Malvano, 2009; Brunner and Rechberger, 2015; Pan et al., 2015), however this is not always the case.

One tool to begin understanding and measuring the environmental benefits of whether landfilling or MSWI is better is through life cycle assessment (LCA). Typically, in waste management, LCA is employed to help decision makers and experts select the most sustainable method, which can be measured through various environmental indicators (Behrooznia et al., 2020). The global warming potential or greenhouse gas (GHG) emissions footprint is one of the most widely reported indicators because it is used to quantify climate change impacts (Lausselet et al., 2017). Researchers have expansively used LCA in the last decade as a decision making tool to identify the most environmentally favorable waste treatments (Blengini et al., 2012; Feo and Malvano, 2009; Ripa et al., 2017; Song et al., 2013; Anshassi et al., 2019; Zhang et al., 2020, 2021).

A common previous research focus has been the use of LCA to determine if landfilling or MSWI treatment is more environmentally favorable in terms of GHG emissions (which we refer to in the paper as “more GHG emissions favorable”) (Moberg et al., 2005; Buttol et al., 2007; Lee et al., 2007; Manfredi et al., 2011). Among the studies that focused on landfill versus MSWI treatment, many reported MSWI to be more GHG emissions favorable. Istrate et al. (2020) reviewed 15 LCA studies of waste diverted from landfilling to incineration and found in all

\* Corresponding author.
E-mail address: ttown@ufl.edu (T.G. Townsend).

https://doi.org/10.1016/j.resconrec.2021.105810
Received 12 May 2021; Received in revised form 12 July 2021; Accepted 13 July 2021
Available online 26 July 2021
0921-3449/© 2021 Published by Elsevier B.V.

## Page 2

cases it was GHG emissions favorable because incineration does not produce methane and when energy is recovered it offsets fossil fuel energy sources. However, surprisingly, four studies with the same focus found landfilling to be more GHG emissions favorable than MSWI (Moberg et al., 2005; Lee et al., 2007; Zhao et al., 2009; Assamoi and Lawryshyn, 2012). In Assamoi and Lawryshyn (2012), the assumption that GHG emissions offsets from the energy produced in MSWI were not included contributed greatly to landfilling being more favorable than MSWI. The key assumptions influencing the result that landfilling is more GHG emissions favorable than MSWI, and vice versa, have not been evaluated among the different studies. Identifying the key assumptions are important/useful for policy and decision makers faced with determining whether to allocate their resources toward landfilling or incinerating their waste stream.

Here we first aim to review numerous LCA studies that compared landfill and MSWI treatment and identify the key assumptions resulting in why landfilling or MSWI was more GHG emissions favorable. We do this by collecting several peer-reviewed published papers and identifying the LCA key assumptions that dictate whether landfilling or MSWI treatment was reported as more GHG emissions favorable. However, each study contains varying assumptions corresponding to waste composition, energy grid, and landfill gas management modeled, which makes it challenging to pinpoint what assumptions (e.g., at what gas collection efficiency, plastic composition) are critical. Therefore, the second aim of this study was to use the results of the review in our own LCA analysis where we model the GHG emissions of landfilling and incinerating the same waste stream under varying landfill gas management approaches, waste compositions, and energy grids. The structure of this paper is organized as two parts: first the methods and results of the literature review of the first aim are shown, then the methods and results of the LCA analysis of the second aim are presented. The findings of this study can be used by policy and decision makers to develop a deeper understanding of important LCA assumptions and to help guide their decisions; where, they can begin to understand whether disposing of waste in a landfill is more GHG emissions favorable given what landfill conditions or whether MSWI treatment is better due to what incineration parameters.

2. Literature review methodology

Peer-reviewed papers that utilize LCA to model GHG emissions were collected to identify whether the study reported landfilling or MSWI treatment to be associated with less GHG emissions and to identify which modeling assumptions were critical to their result. We selected papers based on the following criteria: published in English in a peer-reviewed academic journal between 2005 and 2020; included a well-defined functional unit (where the mass (or similar reference unit) and waste composition was described) and system boundary; a detailed waste facility description; and evaluated the GHG emissions resulting from the treatment of a comparable fraction of mixed waste by landfill and MSWI treatment. Fig. 1 summarizes the steps applied to assess whether a paper was included in the review.

A total of 14 studies met the criteria in Fig. 1 and were evaluated for specific input assumptions. The primary input assumptions related to GHG emissions were extracted from each study and included: time horizon, waste material composition, carbon sequestration, landfill gas management, MSWI energy recovery offsets, and electricity grid modeled. The selected assumptions were based on past reviews that reported those to be key factors impacting the LCA results (Istrate et al., 2020; Sauve and Van Acker, 2020). The results are discussed in Section 3.1. During the literature review, we identified among the papers several inconsistencies, which is defined here as either assumptions or data not reported/provided in the paper/study. These results are detailed in Section 3.2. Then, from the previous list of main input assumptions, we identified the key assumptions contributing to landfilling or MSWI being more GHG emissions favorable. These results are discussed in Section 3.3.

3. Landfill and MSWI case studies review results

3.1. Trends in LCA inputs

Table 1 presents the main assumptions (i.e., waste material composition, time horizon carbon sequestration, landfill gas management, MSWI energy recovery offsets, and electricity grid modeled) extracted from each study (or paper). Details related to the study description and type of modeling used are shown in the Supplementary Information (SI), Table S1. Each study described their modeled waste material composition by waste fraction, expect for Lee et al. (2007) (Table 1). For a waste fraction, there are two categories defining the carbon content of a material- biogenic and fossil carbon (Mohn et al., 2012). Among the 14 studies, most of the waste components on average were organic materials (80–90%, Table 1), which contain mostly biogenic carbon fractions. Biogenic waste fractions typically have low degradability in landfills, and while a portion of biogenic waste fractions decompose to generate landfill gas, the decomposition of biogenic waste during landfill treatment is incomplete (Manfredi et al., 2011; Zhao et al., 2011) and often referred to as carbon sequestration. In landfill GHG emissions modeling, some researchers associate an offset with carbon sequestration by assuming a portion of the biogenic carbon remains in the landfill long-term, rather than be emitted to the atmosphere. From the 14 studies, only Finnveden et al. (2005) and Zhao et al. (2011) accounted for carbon sequestration and the remaining did not specify whether it was included or not (Table 1).

The time horizon modeled in the LCA is influential for the GHG emissions offsets provided by biogenic materials decomposition. Eight studies included a time horizon of 100 years, four did not specify, and one each included 30 and 500 years (Table 1). When an infinite time horizon is modeled, such as for Moberg et al. (2005) (which was not included in the 14 studies), the landfilled waste is considered to fully decompose, and carbon sequestration is neglected. As biogenic carbon

## Page 3

Table 1Details on the parameters for each of the 14 studies summarized. More details for each study are shown in the SI, Table S1.

| Paper | ID | Waste Material Composition | Time Horizon | Carbon Sequestration? | Landfill Gas Management | Emissions Offset from Landfill Gas to Energy Included? | Landfill Gas Collection Efficiency | Emissions Offset from MSWI Energy Recovery Included? | Energy Grid |
|-------|----|-----------------------------|--------------|---------------------|-------------------------|-------------------------------------------------|---------------------------------|---------------------|------------|
| Assamoi and Lawryshyn (2012) | A | 21.75% paper; 28.89% food; 2.63% yard; 5.73% wood; 14.57% plastics; 1.73% textiles; 1.73% leather; 1.73% rubber; 1.94% ferrous; 0.97% non-ferrous; 1.60% glass; 16.73% other | 100 years | Not specified and assumed not included | Landfill gas is collected with 75% efficiency and used to generate electricity in gas turbines with 30% energy recovery efficiency. The remaining 25% of landfill gas is directly emitted to the atmosphere. | Yes | 75% | No | Not specified. |
| Finnveden et al. (2005) | B | 14.8% food waste; 41.8% newsprint; 19.8% corrugated cardboard; 11.5% mixed cardboard; 9.03% polyethylene (PE); 1.21% polypropylene (PP); 0.967% polystyrene (PS); 0.371% polyvinyl chloride (PVC); and 0.484% polyethylene terephthalate (PET) | 100 years | Included | Landfill gas is collected with 50% efficiency during the methane phase of the landfill, which corresponds to the 100-year surveyable time horizon. The energy generation efficiency is not specified, but 60% of the generated energy is used for heat production, 30% is used for electricity production, and 10% is lost. | Yes | 50% | Yes | Not specified. |
| Lee et al. (2007) | C | Food waste mixed with other MSW during collection | 100 years | Not specified and assumed not included | Landfill gas is collected with 90% efficiency, before 78% of the collected landfill gas is flared and 12% is used for electricity generation with 29.4% efficiency. | Yes | 90% | Yes | The power sources distribution (coal 37.3%, oil 8.2%, gas 12.1%, nuclear 40.2%, hydro 2.1%) and efficiency (coal 37.4%, oil 35.4%, gas 34.7%, nuclear 27.2%, hydro 76.5%) of the Korean national grid were used. Not specified. |
| Zhao et al. (2009) | D | 56.88% kitchen waste; 16.21% slag and ceramics; 0.42% metals; 1.30% glass; 8.67% paper; 12.12% plastics; 2.47% textiles; and 1.93% wood | 100 years | Not specified and assumed not included | Landfill gas is collected with 50% efficiency for the production of electricity with 30% efficiency in the landfilling with energy recovery scenario. | Yes | 50% | No | |
| Banar et al. (2009) | E | 10.07% paper-cartboard; 1.26% metal (assumed to be aluminum cans); 2.49% glass; 5.62% plastic; 67.04% food; 3.87% ash; 9.65% others (mostly yard waste) | 100 years | Not specified and assumed not included | Landfill gas is collected with 53% efficiency, and it is used for energy generation with an efficiency that recovers 11% of the energy content of all landfill gas produced. | Yes | 53% | Yes | Per the 2006 program of The Transmission System Operator of Turkey (TEIAS), Turkey's electricity mix consists of 2.9% fuel-oil; 7.6% coal; 21.8% lignite; 44.7% natural gas; and 23.0% hydraulic energy. |
| Cherubini et al. (2009) | F | 49.5% kitchen garbage; 12.0% paper; 6.8% cardboard; 22.9% | Not specified | Not specified and assumed not included | 75% of landfill gas is collected, of which 25% is flared and 50% is | Yes | 75% | Yes | The energy offset emissions for electricity generated from (continued on next page) |

## Page 4

Table 1 (continued)

| Paper | ID | Waste Material Composition | Time Horizon | Carbon Sequestration? | Landfill Gas Management | Emissions Offset from Landfill Gas to Energy Included? | Landfill Gas Collection Efficiency | Emissions Offset from MSWI Energy Recovery Included? | Energy Grid |
|--------|----|-----------------------------|--------------|-----------------------|-------------------------|---------------------------------|---------------------------------|-----------------|
|        |    | plastics; 2.4% textiles; 0.3% rubber; 0.3% leather; 1.3% wood; 1.5% glass; 1.9% ferrous metals; 0.9% aluminum; 0.2% other |              |                       | Used to generate electricity with 28% efficiency. |                         |                             | landfilling with energy recovery and MSWI treatment are from the Italian electricity mix (which consists of 14.2% coal; 30.8% oil; 34.8% natural gas; 16.6% hydro; and 3.6% other renewables). Turkey's medium voltage electricity mix (based on national electricity records) was selected from the electricity country mix in SimaPro 8.0.2. The electricity offset region consists of 28.3% coal/lignite; 3.7% liquid fuels; 49.0% natural gas; 17.6% hydro; and 1.4% renewable energy and waste. |
| Erses Yay (2015) | G | 42.4% kitchen waste; 5.2% paper; 5.3% carton; 0.5% bulky carton; 13.4% plastic; 3.6% glass; 0.8% metal; 0.0% bulky metal; 0.3% waste electric and electronic equipment; 0.6% hazardous waste; 2.3% park and yard waste; 0.9% other non-combustibles; 12.1% other combustibles; 0.0% other bulky combustibles; 0.0% other bulky non-combustibles; 1.4% others; 11.3% ash (including dust, sand, and rock) | 100 years | Not specified and assumed not included | The landfill without energy recovery does not include a landfill gas collection system, so landfill gas is directly released to the atmosphere. | No | None | Yes | The Spanish energy mix from the Ecoinvent v2.0 database is used as the energy offset region. The mix consists of 12.0% coal (bituminous coal, anthracite, and lignite); 20.1% hydraulic; 3.0% fuel-gas; 8.0% nuclear; 25.0% combined cycle; 20.0% wind; 3.7% solar, 1.0% other renewables (biomass); and 7.2% non-renewables (waste heat, industrial gas) |
| Fernández-Nava et al. (2014) | H | 38.1% organic matter; 20.6% paper/cardboard; 10.9% textiles; 10.8% plastics; 5.6% glass; 3.6% metals; 10.5% others | 30 years | Not specified and assumed not included | Landfill gas is collected with 82% efficiency and used to generate electricity with a 32% electricity yield, while the remaining 18% of landfill gas is directly released to the atmosphere. For the 30-year time horizon during the landfill post-closure, the landfill gas is collected with 100% efficiency for the first 5 years post-closure, 50% for the next 5 years, and 10% for the next 20 years in the landfilling with energy recovery scenario, landfill gas is collected with 70% efficiency from the 1st to 40th year of landfill operation, including 10 years after landfill post-operation. The landfill gas that is collected is used to | Yes | 64% | Yes | The Spanish energy mix from the Ecoinvent v2.0 database is used as the energy offset region. The mix consists of 12.0% coal (bituminous coal, anthracite, and lignite); 20.1% hydraulic; 3.0% fuel-gas; 8.0% nuclear; 25.0% combined cycle; 20.0% wind; 3.7% solar, 1.0% other renewables (biomass); and 7.2% non-renewables (waste heat, industrial gas) |
| Gunamantha (2012) | I | 14.69% plastic; 60.99% organic biowaste; 2.18% wood; 6.46% paper; 5.32% textile; 2.12% rubber and leather; and 2.74% nappies | 100 years | Not specified and assumed not included | The landfill with energy recovery scenario, landfill gas is collected with 70% efficiency from the 1st to 40th year of landfill operation, including 10 years after landfill post-operation. The landfill gas that is collected is used to | Yes | 27% | Yes | The energy offset emissions from electricity generated from landfilling with energy recovery and MSWI treatment are considered to be from the 2006 JAMALI region of Indonesia (consisting of (continued on next page) |

## Page 5

Table 1 (continued)

| Paper                                                                 | ID  | Waste Material Composition | Time Horizon | Carbon Sequestration? | Landfill Gas Management | Emissions Offset from Landfill Gas to Energy Included? | Landfill Gas Collection Efficiency | Emissions Offset from MSWI Energy Recovery Included? | Energy Grid |
|----------------------------------------------------------------------|-----|-----------------------------|--------------|---------------------|--------------------------|-----------------------------------------------|-----------------------------------------------|---------------------|-----------|
| Hong et al. (2010)                                                | J   | 61.4% food waste; 11.6% paper; 18.0% plastic; 4.2% fibers; 1.3% wood; 0.5% metals; 1.5% glass; and 1.5% ash | 500 years | Not specified and assumed not included | Landfill gas collection efficiency is not specified, but 12.2% of methane emissions were used to generate electricity with an efficiency of 46 kWh/ton | Yes | Not specified | Yes | Java, Madura, and Bali). The region is comprised of 53.7% natural gas, 18.74% coal, and 27.69% oil. Energy offset emissions are considered to be from coal-based electricity generation, since both landfilling with energy recovery and MSWI treatment generate electricity. Energy offset emissions from the generation of energy from waste are not included in net GHG emissions calculations. |
| Mohareb et al. (2008)                                           | K   | 12.01% newspaper; 2.08% old, corrugated cardboard; 0.30% telephone directories; 2.59% boxboard; 9.49% mixed paper; 4.01% glass; 2.04% ferrous metals; 0.55% aluminum; 0.57% PET plastic; 0.51% HDPE plastic; 1.03% LDPE plastic; 0.27% PP plastic; 0.41% PS plastic; 0.07% PVC plastic; 34.37% food waste; 11.77% yard waste; and 17.92% other waste | Not specified | Not specified and assumed not included | 50% of landfill gas is collected and then used to generate energy with 30% efficiency. | Yes | 50% | Yes | | |
| Nabavi-Pelesarei et al. (2017)                                | L   | 73% organic; 8% paper; 5% plastic; 3% glass; 1% metal; and 10% other | Not specified | Not specified and assumed not included | Landfill gas is directly emitted to the atmosphere. | No | None | Yes | The energy offset emissions for electricity generated from MSWI treatment are determined by selecting natural gas electricity production in the EcoInvent 2.2 database, since 92.6% of Iran's electricity is fossil-based, and natural gas accounts for 78% of fossil-based electricity sources in Iran. The electricity generated in landfilling with energy recovery and MSWI treatment is assumed to offset part of the Spanish electricity mix of 2010, which consists of 33% natural gas; 14% hydropower; 22% nuclear; 16% wind power; 9% hard (continued on next page) |

## Page 6

Table 1 (continued)

| Paper | ID | Waste Material Composition | Time Horizon | Carbon Sequestration? | Landfill Gas Management | Emissions Offset from Landfill Gas to Energy Included? | Landfill Gas Collection Efficiency | Emissions Offset from MSWI Energy Recovery Included? | Energy Grid |
|-------|----|-----------------------------|--------------|---------------------|-------------------------|-----------------------------------------------|---------------------------------|---------------------------------|-------------|
| Zhao et al. (2011) | N | 63.4% vegetable food waste; 12.7% plastics; 11.1% paper and cardboard; 6.6% ash and dust; 2.5% textiles; 1.8% yard waste and flowers; 1.6% glass; 0.3% aluminum and other metals | 100 years | Included | Landfill gas is collected with 70% efficiency for electricity generation with 30% efficiency during the first five years of landfill operation. The remaining landfill gas is flared or vented. | Yes | 70% | Yes | coal; and 6% other sources. The energy offset region is coal-based for electricity generated by MSWI treatment and landfilling with energy recovery, and for heat generated by MSWI treatment. |

materials decay, they release landfill gas and depending on the type of gas management, there may or may not be any GHG emissions offsets.

Among the 14 studies the most common gas management was to collect the gas and use it to produce energy (called landfill gas-to-energy) (Table 1). Only Ertes Yay (2015) and Nabavi-Pelesaraei et al. (2017) assumed no gas collection and that gas was directly emitted into the atmosphere. Flaring landfill gas converts potent methane emissions, which comprise an average of \(\sim 50\%\) of landfill gas (Duan et al., 2021), to carbon dioxide (CO\(_2\)); five of the studies that assumed gas-to-energy also included flaring since they assumed all the collected gas was not converted to energy (Lee et al., 2007; Banar et al. (2009); Cherubini et al. (2009); Assamoi and Lawryshyn, 2012; Gnanamtha (2012) (Table 1). The gas collection efficiency assumption varied among studies. For example, Fernandez-Nava et al. (2014) and Gnanamtha (2012) used different landfill gas collection efficiencies throughout the time horizon to account for variations in emissions during landfill operation, while the nine other researchers used one total average gas collection efficiency for the entire time horizon (Table 1). The highest assumed total average gas collection efficiency was reported by Lee et al. (2007) (90%) and the lowest (27%) was associated with Gnanamtha (2012).

When energy is generated (from landfill gas) or recovered (from MSWI) it is normally assumed to offset the local energy grid's use of fossil fuel-based sources. In GHG emissions modeling that process results in a reduction or avoidance of GHG emissions since non-renewable energy sources are displaced with renewable energy sources (Dastjerdi et al., 2021). It is typical practice in LCA GHG emissions modeling to account for the GHG emissions offset from an energy recovery process, such as MSWI. However, of the 14 studies, Assamoi and Lawryshyn (2012) and Zhao et al. (2009) assumed that energy recovery from MSWI was not included in their LCA (Table 1). The energy grid assumption varied among the studies where some defined the energy sources by type, some did not specify any, and others described only one energy type (e.g., coal-based grid) (Table 1). Overall, the studies assumed the majority of the energy grid was non-renewable (50-100% of the total energy grid) (Table 1).

3.2. Common LCA inconsistencies

During the paper collection process, we identified several papers that provided limited data or clarifications on the assumptions used in their LCA. Although we did not include these papers in our review, we discuss here several common inconsistent parameters, which we defined as data not reported/provided in the paper/study. The parameters identified related to assumptions of the modeled functional unit, comparable waste fraction, transportation, time horizon, electricity offset grid, carbon sequestration, MSWI ash management, and landfill gas management. The common inconsistent parameter, whether it impacted our decision to include the paper in our analysis, and example papers are shown in Table 2.

As indicated by Table 2, an ambiguous or undefined functional unit was a common inconsistency which resulted in exclusion of that given paper. Often, researchers did not define either the reference unit (e.g., 1 ton of waste) or the waste composition by components (e.g., 10% newspaper, 5% cardboard) (Zaman, 2009, 2010; Dong et al., 2014; Parkes et al., 2015). The selected paper must have a well-defined functional unit and evaluate the treatment of a comparable mixed waste mass in a landfill and MSWI facility to be included in the analysis. Thus, variations in waste mass and composition, as well as differences in collection methods, transportation distances, or other pretreatment processes (e.g., treatment in a transfer station or materials recovery facility) between the landfill and MSWI treatment caused several papers to be excluded from the review (Hong et al., 2006; Buttol et al., 2007; Feo and Malvano, 2009; Song et al., 2013).

One trend observed among studies was that certain processes, like waste collection and transportation were not included in the LCA. Mainly, these processes were excluded from studies which used comparative LCA or in studies that assumed the associated emissions would be equivalent between treatment methods (Evangelisti et al., 2014; Manfredi et al., 2011). In some papers, the transportation emissions were excluded because the researchers assumed the associated emissions were negligible (Gnanamtha and Sarto, 2011; Lee et al., (2007); Quirós et al., 2015). This was potentially because past studies showed a trend of minimal environmental impacts from transportation (Hong et al., 2010; Evangelisti et al., 2014; Ertes Yay, 2015).

Finnveden et al. (2005) argues that the time horizon affect is insignificant compared to other factors controlling GHG emissions. In fact, the time horizon was not defined by several papers. However, from previous research time horizon can affect the GHG emissions from landfills, which are normally greater the longer the time horizon, thus it should be well defined. Likewise, the electricity offset grid was not always defined. The electricity offset grid is important because it describes the magnitude of fossil versus non-fossil energy sources used. Ultimately, we did not exclude papers that did not define their time horizon or electricity offset grid.

Many of the papers reviewed did not address or include carbon sequestration (Banar et al., 2008; Zhao et al., 2009; Hong et al., 2010; Nabavi-Pelesaraei et al., 2017) or MSWI ash management treatment in their LCA modeling (Lee et al., (2007); Banar et al., 2008; Assamoi and Lawryshyn, 2012). Only Finnveden et al. (2005) and Zhao et al. (2011) explicitly described and included carbon sequestration in their LCA modeling. As for MSWI ash management, only Fernandez-Nava et al.

## Page 7

Table 2Common inconsistency within papers which can affect net GHG emissions calculations and influence the model that determines treatment facility which produces the least GHG emissions.

| Common Inconsistent Parameter | Definition |
|-------------------------------|------------|
| Functional Unit               | Lacked data regarding the waste composition and quantitative (e.g., 1 ton of waste) measurement. |
| Comparable waste fraction     | Not present due to variations in treatment methods included each scenario and composition of waste considered. Studies had two or more waste streams assessed that were not identical. |
| Transportation                 | Emissions were excluded from the LCA system boundary because their contributions were assumed to be negligible in comparison to other waste management processes. |
| Time Horizon                 | Time over which model predicts GHG emissions was unspecified. |
| Electricity Offset Grid         | Sources of electricity and heat generation replaced by energy produced from waste treatment were unspecified. |
| Carbon Sequestration         | Not addressed or included based on the language in the study. |
| MSWI Ash Management          | Two Issues: Ash management is included in the paper but 1) GHG emissions from the ash treatment or disposal method are not included in the net GHG emissions calculation; 2) It is not stated whether emissions from ash treatment or disposal are included in the LCA |
| Landfill Gas Management       | Landfill gas collection efficiency and gas treatment was not clearly stated for either the landfill as a whole or on an annual basis. |

* Characteristics which did not exclude a paper from the study only have included studies as examples.

3.3.1. Impacts of material composition and carbon sequestration

In each of the studies, waste material composition was impactful to the outcome of landfilling or MSWI to be more GHG emissions favorable. Of the two carbon sources (biogenic and fossil), biogenic carbon emissions are typically excluded from the overall calculation of GHG emissions in MSWI, as they are considered to be part of the renewable carbon cycle and therefore the effects are neutral (Evangelisti et al., 2014; Garcia et al., 2020; Rodin et al., 2020). However, Lee et al. (2007) included them in their LCA, and it was a key assumption explaining why landfilling was more GHG emissions favorable as evidenced where in their sensitivity analysis they did not include the biogenic carbon and the outcome shifted to favor MSWI. For Finnveden et al. (2005), landfilling was more favorable because of the assumed carbon sequestration offsets from a 90% biogenic carbon containing waste stream. Although Zhao et al. (2011) included carbon sequestration the key assumption resulting in MSWI to be more GHG emissions favorable was because of the energy offsets (discussed in Section 3.3.2).

Mohareb et al. (2008), Fernandez-Nava et al. (2014), and Quiros et al. (2015) described a high biogenic composition (70-85%) to be one of the main reasons that MSWI had less GHG emissions footprint than landfilling (Table 3). In landfill GHG emissions modeling the biogenic carbon containing materials decay and produce landfill gas which if not collected and transformed (either through a flare or gas-to-energy system) will contribute largely to GHG emissions (Istrate et al., 2020). In contrast, waste with significant fossil carbon (mainly from plastics), will have greater GHG emissions when incinerated than landfilled (Bishop et al., 2021). The incineration process volatilizes and releases the fossil carbon in plastics as \( \text{CO}_2 \), while, in landfilling plastic is modeled as not to decay or release GHG emissions (Manfredi et al., 2011). The plastic composition among the studies were summarized and compared to the delta GHG emissions footprint (of landfill minus MSWI) reported by each study in Fig. 2. Fig. 2 shows five studies modeled a waste stream with a plastic composition ranging from 0 to 10%, eight modeled from 10 to 20%, and one from 20 to 30%. Finnveden et al. (2005), Lee et al. (2007), Zhao et al. (2009) and Assamoi and Lawryshyn (2012) identified landfilling to be more GHG emissions favorable; when compared to the other papers that favored MSWI in Fig. 2 it is unclear the impact of plastic composition on the outcome.

3.3. Input assumption impacts on determination of whether landfill or MSWI is more GHG emissions favorable

Until now the focus of the review was to present the common input assumptions of each paper, here we present the key assumptions that contributed to whether landfill or MSWI treatment had the least GHG emissions footprint for each of the 14 studies. The key assumptions were determined by identifying for each paper the author's justification for which treatment method produced the least GHG emissions footprint. In several papers a sensitivity analysis of one or more specific input assumption was conducted; this was taken into consideration when identifying the key assumption of each paper. The detailed author justification are summarized in the SI, Table S1.

The key assumptions identified that impacted the result that landfilling or MSWI to be more favorable were: (1) the biogenic and fossil content in the material composition; (2) whether carbon sequestration was included; (3) whether the landfill gas-to-energy recovery efficiency and gas collection efficiency were high; (4) whether energy recovery offsets for MSWI were included; and (5) whether biogenic \( \text{CO}_2 \) were included in MSWI. The key assumption(s) impacting the result differed among the studies, this is illustrated in Table 3, in addition, in the notes column (in Table 3) we detail the impact of the sensitivity analysis on the outcome. Overall, four of the 14 studies reported landfill to be more GHG emissions favorable than MSWI treatment (Table 3). The key assumptions varied among the four papers. While, for the 10 papers that reported the outcome MSWI was more favorable the key assumptions were that energy recovery offsets for MSWI were included and the landfill gas collection efficiency was low or neglected. A detailed discussion of these results are provided below specific to each key assumption.

## Page 8

Table 3

Determination of the major factor (indicated as a check) contributing to either landfill or MSWI treatment to have the least GHG emission for each of the 14 studies. Note that the major factor “material composition” is not shown but for all studies it contributed. NA signifies that the study did not include that assumption in their LCA.

| Waste Treatment with Least GHG Emissions | ID | Paper | Paper conducted sensitivity analysis of +1 specific input assumption? | Which Assumption(s) Contributed to the Treatment Producing the Least GHG Emissions: | Landfill Gas Collection Efficiency | MSWI Offset from Energy Recovery | Biogenic CO₂ Emissions | Note |
|--------------------------------------------|----|-------|-------------------------------------------------|-----------------------------------------------------------------|-------------------------------|-------------------------------|---------------------|------|
| Landfilling A Assamoi and Lawryshyn (2012) | Yes | NA | ✓ | ✓ | ✓ | ✓ | ✓ | Landfill has high collection efficiency (75%). In the paper’s sensitivity analysis, when MSWI offset from energy recovery are included the result changed to MSWI to have the least emissions. The collected gas has a high energy recovery efficiency (90%) and the majority of the waste stream is organic materials (90%) so produces a lot of electricity even from a lower gas collection efficiency (50%) and has a large carbon sequestration offset. In the paper’s sensitivity analysis when no gas is collected the result changed to MSWI to have the least emissions. Landfill has high collection efficiency (90%) and energy recovery. In the paper’s sensitivity analysis when biogenic CO₂ emission are excluded the result changed to the MSWI to have the least emissions. |
| B Finnveden et al. (2005) | Yes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | In the paper’s sensitivity analysis when the researchers included the MSWI offset from energy recovery the result changed to MSWI to have the least emissions. |
| C Lee et al. (2007) | Yes | NA | ✓ | ✓ | ✓ | ✓ | ✓ | The collected gas has a low energy recovery efficiency (11%). About 90% of the materials are biogenic carbons so when incinerated in MSWI produce electricity to offset grid which is fossil-based (~80%). |
| D Zhao et al. (2009) | Yes | NA | ✓ | ✓ | ✓ | ✓ | ✓ | About 80% of the materials are biogenic carbons so when incinerated in MSWI produce electricity to offset grid, which is fossil-based (~85%). |
| E Banar et al. (2009) | No | NA | ✓ | ✓ | ✓ | ✓ | ✓ | No gas was collected so the emissions from landfilling were greater, especially since for the MSWI facility offsets from energy recovery were included and the offsets were large since the grid was 83% fossil sources. |
| F Cherubini et al. (2009) | No | NA | ✓ | ✓ | ✓ | ✓ | ✓ | High organic composition (70%) that generates more electricity offset than landfill. |
| G Erses Yay (2015) | No | NA | ✓ | ✓ | ✓ | ✓ | ✓ | Low landfill gas collection efficiency (~27%). |
| H Fernández-Nava et al. (2014) | No | NA | ✓ | ✓ | ✓ | ✓ | ✓ | Exact landfill gas collection efficiency not specified but based on study results assumed to be low. |
| I Gunamantha (2012) | No | NA | ✓ | ✓ | ✓ | ✓ | ✓ | Large landfill emissions relative to MSWI treatment because waste stream mainly |
| J Hong et al. (2010) | No | NA | ✓ | ✓ | ✓ | ✓ | ✓ | (continued on next page) |

## Page 9

Table 3 (continued)

| Waste Treatment with Least GHG Emissions | ID | Paper | Paper conducted sensitivity analysis of +1 specific input assumption? | Which Assumption(s) Emissions: Carbon Sequestration | Landfill Gas to Energy Recovery | Landfill Gas Collection Efficiency | MSWI Offset from Energy Recovery | Biogenic CO₂ Emissions |
|------------------------------------------|----|-------|-------------------------------------------------|-------------------------------------------------|---------------------------------|---------------------------------|-----------------------------|
| L Nabavi-Pelesarei et al. (2017) | No | NA | ✓ | ✓ | ✓ | ✓ | ✓ | organic waste (85%) and lower landfill gas collection efficiency (50%). No gas was collected so the emissions from landfilling were greater. Large landfill emissions relative to MSWI treatment because waste stream mainly organic waste (80%) and lower landfill gas collection efficiency (40%). Although the gas collection efficiency is high (70%) and carbon sequestration is included, since about 85% of the materials are biogenic carbon containing when incinerated in MSWI they produce more electricity to offset a 100% coal-based grid. |
| M Quirós et al. (2015) | No | NA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| N Zhao et al. (2011) | No | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

3.3.2. Energy offsets

Energy offset emissions are the reduction of GHG emissions from when landfill gas is collected for energy recovery or when energy is recovered from MSWI because that recovered energy offsets the use of fossil fuel sources (Zhao et al., 2021). If the energy grid is mostly made up of renewable energy sources, the energy offset benefit is much less than a majority fossil fuel-based energy grid. The percent of non-renewable energy sources in the energy grid modeled in the 14 studies compared to their delta GHG emissions footprint are summarized in Fig. 3. Banar et al. (2009), Cherubini et al. (2009), Erses Yay (2015), and Zhao et al. (2011) all reported MSWI to be more GHG emissions favorable than landfilling (see Table 3), primarily because of the large GHG emissions offset from MSWI treatment since they assumed they would offset primarily (80–100%) fossil fuel-based sources (Fig. 3). Energy offsets were not included for Zhao et al. (2009) and Assamoi and Lawryshyn (2012), as a result both found landfilling to be more GHG emission favorable than MSWI (Table 3). These two papers originally did not include MSWI energy offsets in their LCA, however, when conducting a sensitivity analysis, they did include the offsets, and when doing so the results shifted to favor MSWI over landfilling.

3.3.3. Landfill gas management

Typically, landfill GHG emissions modeling consists of emissions primarily from landfill construction/operation/closure and the decay of landfilled materials; the offsets are from carbon sequestration and the landfill gas-to-energy process. According to the studies, the GHG emissions from landfill construction/operation/closure is negligible compared to the emission from the decay of materials. Instead, the landfill gas collection efficiency assumption, relative to other landfill assumptions, had the greatest influence on the determination of whether landfilling had the least GHG emissions. We summarized the landfill gas collection efficiencies modeled in the 14 studies and compared them to the delta GHG emissions footprint, as shown in Fig. 4.

The studies with high gas collection efficiency, Lee et al. (2007) and Assamoi Lawryshyn (2012), at 90% and 75% (Fig. 4), respectively, reported that landfilling was more GHG emissions favorable than MSWI (Table 3). In cases where no gas was collected (Erses Yay, 2015; Nabavi-Pelesarei et al., 2017), and where gas collection was relatively low (27–50%) (Fig. 4) (Mohareb et al., 2008; Hong et al., 2010; Gumanantha (2012); Quiros et al., 2015), the result was MSWI to be more GHG emissions favorable (Table 3). From a GHG emissions perspective, the results here indicate that a low or zero landfill gas collection assumption is more likely to favor MSWI treatment over landfilling. Likewise, the energy recovery efficiency of the gas-to-energy system is influential. For example, Finnveden et al. (2005) assumed a relatively low gas collection efficiency (50%) but a high (90%) energy recovery efficiency which

Fig. 2. The composition of plastic in the waste stream modeled in each of the 14 studies compared to their delta GHG emissions footprint of landfill minus MSWI treatment per Mg. Negative results indicate that the study reported landfilling to be more GHG emissions favorable. The letters correspond to the paper ID in Table 3. Note results for C are not shown because the plastic composition was not specified and results for L are in units of 10 tCO₂eq./1 Mg.

Fig. 3. The percent of non-renewable energy sources in the energy grid modeled in each of the 14 studies compared to their delta GHG emissions footprint of landfill minus MSWI treatment per Mg. Negative results indicate that the study reported landfilling to be more GHG emissions favorable. The letters correspond to the paper ID in Table 3. Note results for L are in units of 10 tCO₂eq./1 Mg.

## Page 10

resulted in landfilling to be more GHG emissions favorable. When comparing to Banar et al. (2009), which had a similar gas collection efficiency (53%) but a much lower (11%) energy recovery efficiency the result favored MSWI (Table 3).

4. Evaluating impact of key LCA assumptions on emissions

Following the literature review, we conducted an LCA to better assess which of the key assumptions related to waste composition, carbon sequestration, energy offset regions, and landfill gas management impact whether MSWI or landfilling had the least GHG emissions footprint. The influence of waste composition on the results were not clear based on the literature since most of the studies assumed a high organic fraction, therefore we also focused our LCA on identifying the impacts of varying waste compositions.

4.1. General approach, functional unit, and system boundaries

The GHG emissions footprint for treating the same one Mg of mixed waste, with different waste compositions, by landfilling and mass-burn MSWI were estimated using Solid Waste Optimization Framework (SWOLF) (spreadsheet version retrieved April 2019) (Levis et al., 2014). Ten waste compositions were evaluated based on varying plastic compositions to understand the impact of fossil carbon content on GHG emissions. Likewise, the 10 compositions have varying biogenic fossil carbon content which allowed for the carbon sequestration impacts to be investigated. Table 4 shows the composition for each of the 10 varying plastic scenarios.

The impacts of the energy offset region were evaluated by estimating the GHG emissions footprint of each of the scenarios when the electricity region selected followed: (1) a primarily fossil fuel intensive grid (called Fossil Grid) and (2) a renewable energy intensive grid (called Non-Fossil Grid). The grids were selected based on realistic energy sources compositions for the most fossil fuel and renewable energy heavy grids in the US (HICC and NPCC, respectively) out of the 10 main electricity grids reported in SWOLF. The non-renewable and renewable energy sources breakdown for Fossil Grid were 91% and 9%, and for the Non-Fossil Grid they were 53% and 47%, respectively (see Table 5 for more details).

The impacts of landfill gas management were evaluated by applying an aggressive and a conservative gas management approach to the scenarios. The aggressive approach was based on Waste Reduction Model (WARM) defaults for landfill gas modeling (ICF International, 2016), and the conservative approach was based on Municipal Solid Waste Decision Support Tool (MSW-DST) defaults (Thorneloe et al., 2007). The models were selected to show realistic default gas management approaches. The details of the two gas management approaches are shown in Table 6. All other landfill-specific and MSWI-specific assumptions related to modeling using SWOLF are shown in Table 7; note emissions from transportation of hauling to the disposal sites were not included.

4.2. Modeling results and comparison with literature

The GHG emissions footprints for each of the scenarios were plotted as the difference between landfilling and MSWI in Fig. 5 (in units of tCO₂eq./Mg). The figure shows the results for varying fossil carbon (based on % plastic), the two landfill gas management approaches (conservative versus aggressive), and the two energy grids (fossil versus non-fossil grid). In Fig. 2 the impacts of a fossil heavy energy grid resulted in MSWI to be more GHG emissions favorable for all scenarios (or plastic compositions), while for a non-fossil energy grid a waste composition with 40–60% plastic was more landfill GHG emissions favorable. There are more GHG emissions offsets in a fossil heavy grid than a non-fossil grid for MSWI treatment because the energy generated from incinerating waste is assumed to offset only fossil fuel energy sources. These results are similar to Cherubini et al. (2009) and Erses Yay (2015), which cited a mainly fossil-based grid (~80%) as the main reason MSWI resulted in sufficient GHG emissions offsets to be more favorable than landfilling. In Zhao et al. (2009) and Assamoi and Lawryshyn (2012), the main factor resulting in landfilling to have less GHG emissions than MSWI was because of the assumption that MSWI energy recovery offsets were not included in their LCA, but when they did include MSWI energy offsets the result changed to favor MSWI over landfilling.

In Fig. 5, landfilling a waste stream with at least 40% to 54% plastic content resulted in more GHG emissions favor than MSWI, when including carbon sequestration. When not including carbon sequestration the result increased to 46% to 60% (Fig. 5). The major assumption that resulted in landfill GHG emissions favor was the landfill gas management assumptions, specifically the landfill gas collection efficiency assumption. The lower bound (40%) was associated with the aggressive landfill gas approach and the higher bound (60%) with the conservative approach (Fig. 5). The biggest difference between the two approaches was the gas collection efficiency, where in the aggressive approach gas is collected from years 2 to 100 and for the conservative approach gas is only collected from years 3 to 30 (Table 6). At a higher collection efficiency and for a longer collection time, the majority of the methane generated from when biogenic carbon waste components decompose are collected. Then, since the collected gas is used to generate electricity there is a GHG emissions offset because the energy generated offsets local fossil fuel usage.

Our LCA findings are similar to Finnveden et al. (2005) and Lee et al. (2007), where the main assumption resulting in landfilling to be more favorable was because of a high gas collection efficiency (90%) Lee et al., (2007) and energy recovery efficiency (50%) (Finnveden et al., 2005). According to Fig. 5, the waste composition and carbon sequestration inclusion have a relatively minor influence on the outcome relative to the gas management and energy grid assumptions. As per our analysis and reported literature results, the more aggressive the landfill gas collection is and the less fossil-based the MSWI offset grid is the more likely landfilling will be more GHG emissions favorable.

5. Conclusion

Many papers have published on the topic of whether landfilling or MSWI treatment is more GHG emissions favorable. From the published literature, 14 studies were identified that conducted a comparative LCA for treating a mixed waste stream by landfill and MSWI treatment. Surprisingly, of the 14, four reported landfilling to be more GHG emissions favorable than MSWI. To understand why the studies reported landfill or MSWI as more favorable we first identified the main assumptions related to GHG emissions calculations in each study (i.e., time horizon, waste material composition, carbon sequestration, landfill gas management, MSWI energy recovery offsets, and electricity grid modeled). Most studies did not account for carbon sequestration but

## Page 11

Table 4The waste composition for each of the 10 scenarios (i.e., 10% Plastic, 20% Plastic, ..., 100% Plastic) for the LCA of GHG emissions for treatment of 1 Mg of mixed waste landfill versus MSWI treatment.

| Material | Scenarios (referred to as X% Plastic) (all units are in %) |
|----------|---------------------------------------------------------------|
|          | 10% | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% | 100% |
| Misc. Organic | 18 | 16 | 14 | 12 | 10 | 8 | 6 | 4 | 2 | 0 |
| Mixed Paper | 18 | 16 | 14 | 12 | 10 | 8 | 6 | 4 | 2 | 0 |
| Mixed Plastic | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |
| Mixed Glass | 18 | 16 | 14 | 12 | 10 | 8 | 6 | 4 | 2 | 0 |
| Ferrous Cans | 18 | 16 | 14 | 12 | 10 | 8 | 6 | 4 | 2 | 0 |
| Aluminum Cans | 18 | 16 | 14 | 12 | 10 | 8 | 6 | 4 | 2 | 0 |
| Total per column | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |

Table 5The two energy grids considered for each of the 10 scenarios, where one is heavily based on non-renewable energy sources (referred to as Fossil Grid) and the other is based heavily on renewable sources (called Non-Fossil Grid). The unit the values are presented are a percentage.

| Energy Category | Energy Type | Fossil Grid | Non-Fossil Grid |
|------------------|--------------|-------------|----------------|
| Non-renewable   | Oil          | 0.75        | 0.01          |
|                  | Gas          | 0.02        | 0.42          |
|                  | Coal         | 0.14        | 0.10          |
|                  | Total        | 0.91        | 0.53          |
| Renewable       | Hydro        | 0.01        | 0.12          |
|                  | Wind         | 0.02        | 0.01          |
|                  | Nuclear       | 0.00        | 0.30          |
|                  | Solar        | 0.00        | 0.00          |
|                  | Geothermal    | 0.02        | 0.00          |
|                  | Biomass       | 0.04        | 0.04          |
|                  | Total        | 0.09        | 0.47          |

Table 6The two-landfill gas management approaches modeled for each of the 10 scenarios, where one considers a high gas collection efficiency and energy recovery (called Aggressive LFG Approach) and the other has low gas collection efficiency and no energy recovery (called Conservative LFG Approach).

| Parameter | Aggressive LFG Approach | Conservative LFG Approach |
|------------|--------------------------|--------------------------|
| LCA model | WARM                    | MSW-DST                  |
| defaults based on | | |
| Gas collection efficiency | Yrs 0,1: 0%; Yrs 2-4: 50%; Yrs 5-14: 75%; Yrs 15-29: 82.5%; Yrs 30-100: 90% | Yrs 0,1: 0%; Yrs 3: 50%; Yrs 4: 60%; Yrs 5: 70%; Yrs 6-13: 75%; Yrs 14: 78%; Yrs 15: 80%; Yrs 16: 83%; Yrs 17: 85%; Yrs 18-31: 90%; Yrs 31-100: 10% |
| Constant oxidation rate | 35% | 10% |
| Yrs 1-100 | | |
| Landfill gas management | Energy recovery | None |
| Yrs 1-100 | | |
| Decay rate | 0.04 days⁻¹ | 0.04 days⁻¹ |

included a 100-year time horizon; a gas collection and treatment approach; GHG emission offsets from MSWI energy recovery; and had a fossil fuel heavy grid. In our review, we identified several shortcomings or inconsistencies of the papers, such as an unspecified functional unit or a lack of specifying whether emissions from MSWI ash management were included.

Then, the LCA input assumptions were reviewed to identify which key ones contributed to the study determining that landfill or MSWI was associated with the least GHG emissions. Based on the reviewed papers, the key assumptions influencing the result to be landfill GHG emissions favorable were a high landfill gas collection efficiency and gas recovery efficiency (e.g., >75% and >90%, respectively). While the key assumptions influencing the result to be MSWI favorable were the inclusion of offsets from MSWI energy recovery and that the energy recovered offset a high fossil fuel-based energy grid (e.g., 85-100%).

Table 7Assumptions related to the LCA modeling using the SWOLF model.

| Assumptions | Description/Values Used |
|-------------|--------------------------|
| Landfill-Specific System Boundaries | Includes landfill construction, operation, maintenance, leachate treatment, closure, post-closure, ancillary materials/equipment emissions, landfill gas emissions were modeled for 100 years, and any energy offsets from gas-to-energy process. All other default SWOLF assumptions for a traditional MSW landfill were used. |
| Other Landfill Assumptions | MSW-specific System Boundaries | Includes ancillary materials (e.g., lime, ammonia) emissions for a mass-burn facility, emissions from transportation and treatment of ash in an ash landfill, and any energy offsets. Non-ferrous and ferrous metals were recovered from ash and their remanufacture offsets were included. Remaining ash transported to ash landfill. All other default SWOLF assumptions for a mass-burn MSWI were used. |

Since each of the papers had varying input assumptions it was difficult to pinpoint exactly to what degree each assumption impacted the outcome (landfill or MSWI more favorable). To understand better, we conducted an LCA where we investigated the impact of waste composition, carbon sequestration, landfill gas management, and energy grid assumptions to identify which were crucial to the outcome. The LCA results were similar to the literature results, where landfilling was more favorable only with a high landfill gas collection efficiency (85%), a higher fossil carbon waste composition (>40%), and a more non-fossil-based energy grid (50%).

The findings of this study are valuable to policy and decision makers; where, they can formulate a more comprehensive understanding of critical LCA assumptions used in GHG emissions modeling of waste treated in a landfill and a MSWI facility. The exact conditions and parameters shown in this study's analysis can be used as guidance for policy and decision makers to identify, more specifically, at what type of landfill gas management approach, waste composition, and energy grid can be expectant to result in landfill or MSWI to be more GHG emissions favorable. In doing so, policy makers can make more informed decisions regarding their waste management disposal options and help meet sustainability goals, such as decreasing their waste-management based GHG emissions footprint. LCA practitioners can use these findings as a tool to understand the potential results and potential GHG emissions "hotspots" of a similar analysis where they compare landfilling and incineration. When conducting their analysis, LCA practitioners can also use these results to better understand the importance of certain site-specific data (e.g., energy grid, waste composition, landfill gas management) collected during the life cycle inventory phase.

CRediT authorship contribution statement

Malak Anshassi: Conceptualization, Methodology, Validation,

## Page 12

Formal analysis, Visualization, Writing – original draft. Hannah Sackles: Data curation, Validation. Timothy G. Townsend: Conceptualization, Writing – review & editing.

Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgments

Dr. Malak Anshassi received funding from the Hinkley Center for Solid and Hazardous Waste Management. We would like to thank Eleanore Brown of the University of Florida for her help in collecting data.

References

AlQattan, N., Acheampong, M., Jaward, F.M., Ertem, F.C., Vijayakumar, N., Bello, T., 2018. Reviewing the potential of waste-to-energy (WTE) technologies for sustainable development goal (SDG) numbers seven and eleven. Renew. Energy Focus 27, 97–110. https://doi.org/10.1016/j.reef.2018.09.005.

Anshassi, M., Laux, S.J., Townsend, T.G., 2019. Approaches to integrate sustainable materials management into waste management planning and policy. Resour. Conserv. Recycl. 148, 55–66. https://doi.org/10.1016/j.resconrec.2019.04.011.

Assamoi, B., Lawryshyn, Y., 2012. The environmental comparison of landfilling vs. incineration of MSW accounting for waste diversion. Waste Manag. 32, 1019–1030. https://doi.org/10.1016/j.wasman.2011.10.023.

Banar, M., Cokaygil, Z., Ozkan, A., 2009. Life cycle assessment of solid waste management options for Eskisehir, Turkey. Waste Management 9.

Baxter, J., Ho, Y., Rollins, Y., Maclaren, V., 2016. Attitudes toward waste to energy facilities and impacts on diversion in Ontario, Canada. Waste Manag. 50, 75–85. https://doi.org/10.1016/j.wasman.2016.02.017 (Oxford).

Behrooznia, L., Sharifi, M., Hosseinzadeh-Bandbafha, H., 2020. Comparative life cycle environmental impacts of two scenarios for managing an organic fraction of municipal solid waste in Rasht-Iran. J. Clean. Prod. 268, 122217 https://doi.org/10.1016/j.jclepro.2020.122217.

Bishop, G., Styles, D., Lens, P.N.L., 2021. Environmental performance comparison of bioplastics and petrochemical plastics: a review of life cycle assessment (LCA) methodological decisions. Resour. Conserv. Recycl. 168, 105451 https://doi.org/10.1016/j.resconrec.2021.105451.

Blengini, G.A., Fantoni, M., Busto, M., Genon, G., Zanetti, M.C., 2012. Participatory approach, acceptability and transparency of waste management LCAs: case studies of Torino and Cuneo. Waste Manag. 32, 1712–1721. https://doi.org/10.1016/j.wasman.2012.04.010 (Oxford).

Brunner, P.H., Rechberger, H., 2015. Waste to energy – key element for sustainable waste management. Waste Manag. 37, 3–12. https://doi.org/10.1016/j.wasman.2014.02.003. Special Thematic Issue: Waste-to-Energy Processes and Technologies.

Buttol, P., Masoni, P., Bonoli, A., Goldoni, S., Belladonna, V., Cavazzuti, C., 2007. LCA of integrated MSW management systems: case study of the Bologna district. Waste Manag. 27, 1059–1070. https://doi.org/10.1016/j.wasman.2007.02.010 (Oxford).

Cherubini, F., Bargigli, S., Ulgiati, S., 2009. Life cycle assessment (LCA) of waste management strategies: Landfilling, sorting plant and incineration. Energy 34, 2116–2123. https://doi.org/10.1016/j.energy.2008.08.023.

Dastjerdi, B., Strezov, V., Rajaeifar, M.A., Kumar, R., Behnia, M., 2021. A systematic review on life cycle assessment of different waste to energy valorization technologies. J. Clean. Prod. 290, 125747 https://doi.org/10.1016/j.jclepro.2020.125747.

Di Foggia, G., Beccarello, M., 2021. Designing waste management systems to meet circular economy goals: the Italian case. Sustain. Prod. Consum. 26, 1074–1083. https://doi.org/10.1016/j.spc.2021.01.002.

Dong, J., Chi, Y., Zou, D., Fu, C., Huang, Q., Ni, M., 2014. Energy-environment-economy assessment of waste management systems from a life cycle perspective: model development and case study. Appl. Energy 114, 400–408. https://doi.org/10.1016/j.apenergy.2013.09.037.

Duan, Z., Kjeldsen, P., Scheutz, C., 2021. Trace gas composition in landfill gas at Danish landfills receiving low-organic waste. Waste Manag. 122, 113–123. https://doi.org/10.1016/j.wasman.2021.01.001 (Oxford).

Ertes Yay, A.S., 2015. Application of life cycle assessment (LCA) for municipal solid waste management: a case study of Sakarya. J. Clean. Prod. 94, 284–293. https://doi.org/10.1016/j.jclepro.2015.01.089.

Evangelisti, S., Lettieri, P., Borello, D., Clift, R., 2014. Life cycle assessment of energy from waste via anaerobic digestion: a UK case study. Waste Manag. 34, 226–237. https://doi.org/10.1016/j.wasman.2013.09.013 (Oxford).

Feo, G.D., Malvano, C., 2009. The use of LCA in selecting the best MSW management system. Waste Manag. 29, 1901–1915. https://doi.org/10.1016/j.wasman.2008.12.021 (Oxford).

Fernández-Nava, Y., del Río, J., Rodríguez-Iglesias, J., Castrillón, L., Marañón, E., 2014. Life cycle assessment of different municipal solid waste management options: a case study of Asturias (Spain). J. Clean. Prod. 81, 178–189. https://doi.org/10.1016/j.jclepro.2014.06.008.

Finnveden, G., Johansson, J., Lind, P., Moberg, Å., 2005. Life cycle assessment of energy from solid waste—part 1: general methodology and results. Journal of Cleaner Production, Environmental Assessments and Waste Management 13, 213–229. https://doi.org/10.1016/j.jclepro.2004.02.023.

Garcia, R., Alvarenga, R.A.F., Huysveld, S., Dewulf, J., Allacker, K., 2020. Accounting for biogenic carbon and end-of-life allocation in life cycle assessment of multi-output wood cascade systems. J. Clean. Prod. 275, 122795 https://doi.org/10.1016/j.jclepro.2020.122795.

Gunamantha, M., 2012. Life cycle assessment of municipal solid waste treatment to energy options: Case study of KARTAMANTUL region, Yogyakarta. Renewable Energy 8.

Hong, J., Li, X., Zhaojie, C., 2010. Life cycle assessment of four municipal solid waste management scenarios in China. Waste Manag. 30, 2362–2369. https://doi.org/10.1016/j.wasman.2010.03.038. Special Thematic Section: Sanitary Landfilling.

Hong, R.J., Wang, G.F., Guo, R.Z., Cheng, X., Liu, Q., Zhang, P.J., Qian, G.R., 2006. Life cycle assessment of BMT-based integrated municipal solid waste management: Case study in Pudong, China. Resour. Conserv. Recycl. 49, 129–146. https://doi.org/10.1016/j.resconrec.2006.03.007.

## Page 13

IETF International, 2016. Documentation for Greenhouse Gas Emission and Energy Factors Used in the Waste Reduction Model (WARM): Organic Materials Chapters. ICF International. 
Istrate, I.-R., Iribarren, D., Gálvez-Martos, J.-L., Dufour, J., 2020. Review of life-cycle environmental consequences of waste-to-energy solutions on the municipal solid waste management system. Resour. Conserv. Recycl. 157, 104778 https://doi.org/10.1016/j.resconrec.2020.104778. 
Kaza, S., Yao, L.C., Bhada-Tata, P., Van Woerden, F., 2018. What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050, Urban Development. World Bank, Washington, DC. 
Lausselet, C., Cherubini, F., Oreggioni, G.D., del Alamo Serrano, G., Beciidan, M., Hu, X., Rørstad, P.Kr., Strømman, A.H., 2017. Norwegian Waste-to-Energy: Climate change, circular economy and carbon capture and storage. Resour. Conserv. Recycl. 126, 50-61. https://doi.org/10.1016/j.resconrec.2017.07.025. 
Lee, S.-H., Choi, K.-I., Osako, M., Dong, J.-I., 2007. Evaluation of environmental burdens caused by changes of food waste management systems in Seoul, Korea. Science of The Total Environment 387, 42-53. https://doi.org/10.1016/j.scitotenv.2007.06.037. 
Levis, J.W., Barlaz, M.A., DeCarolis, J.F., Ranjithan, S.R., 2014. Systematic exploration of efficient strategies to manage solid waste in U.S. municipalities: perspectives from the solid waste optimization life-cycle framework (SWOLF). Environ. Sci. Technol. 48, 3625-3631. https://doi.org/10.1021/es500052h. 
Malinauskaite, J., Jouhara, H., Czajczyńska, D., Stanchev, P., Katsou, E., Rostkowski, P., Thorne, R.J., Colón, J., Ponsá, S., Al-Mansour, F., Anguiano, L., Krzyżyńska, R., López, I.C., Vlasopoulos, A., Spencer, N., 2017. Municipal solid waste management and waste-to-energy in the context of a circular economy and energy recycling in Europe. Energy 141, 2013-2044. https://doi.org/10.1016/j.energy.2017.11.128. 
Manfredi, S., Tonini, D., Christensen, T.H., 2011. Environmental assessment of different management options for individual waste fractions by means of life-cycle assessment modelling. Resour. Conserv. Recycl. 55, 995-1004. https://doi.org/10.1016/j.resconrec.2011.05.009. 
Mayer, F., Bhandari, R., Gáth, S.A., Himanshu, H., Stobernack, N., 2020. Economic and environmental life cycle assessment of organic waste treatment by means of incineration and biogasification. Is source segregation of biowaste justified in Germany? Sci. Total Environ. 721, 137731 https://doi.org/10.1016/j.scitotenv.2020.137731. 
Moberg, Å., Finnveden, G., Johansson, J., Lind, P., 2005. Life cycle assessment of energy from solid waste—part 2: landfilling compared to other treatment methods. J. Clean. Prod. Environ. Assess. Waste Manag. 13, 231-240. https://doi.org/10.1016/j.jclepro.2004.02.025. 
Mohareb, A.K., Warith, M.A., Diaz, R., 2008. Modelling greenhouse gas emissions for municipal solid waste management strategies in Ottawa, Ontario, Canada. Resour. Conserv. Recycl. 52, 1241-1251. https://doi.org/10.1016/j.resconrec.2008.06.006. 
Mohn, J., Szidat, S., Zeyer, K., Emmenegger, L., 2012. Fossil and biogenic CO₂ from waste incineration based on a yearlong radiocarbon study. Waste Manag. 32, 1516-1520. https://doi.org/10.1016/j.wasman.2012.04.002 (Oxford). 
Nabavi-Pelesaraei, A., Afrasyabi, H., Hosseinzadeh-Bandbafha, H., Chau, K., Bayat, R., 2017. Modeling of energy consumption and environmental life cycle assessment for incineration and landfill systems of municipal solid waste management - a case study in Tehran metropolis of Iran. J. Clean. Prod. 
Pan, S.-Y., Du, M.A., Huang, I.-T., Liu, I.-H., Chang, E.-E., Chiang, P.-C., 2015. Strategies on implementation of waste-to-energy (WTE) supply chain for circular economy system: a review. J. Clean. Prod. 108, 409-421. https://doi.org/10.1016/j.jclepro.2015.06.124. 
Parkes, O., Lettieri, P., Bogle, I.D.L., 2015. Life cycle assessment of integrated waste management systems for alternative legacy scenarios of the London Olympic Park. Waste Manag. 40, 157-166. https://doi.org/10.1016/j.wasman.2015.03.017 (Oxford). 
Quirós, R., Gabarrell, X., Villalba, G., Barrena, R., García, A., Torrente, J., Font, X., 2015. The application of LCA to alternative methods for treating the organic fiber produced from autoclaving unsorted municipal solid waste: case study of Catalonia. J. Clean. Prod. 107, 516-528. https://doi.org/10.1016/j.jclepro.2014.04.018. 
Ripa, M., Fiorentino, G., Vacca, V., Ulgiati, S., 2017. The relevance of site-specific data in Life Cycle Assessment (LCA). The case of the municipal solid waste management in the metropolitan city of Naples (Italy). J. Clean. Prod. Clean. Prod. Towards Sustain. Transit. 142, 445-460. https://doi.org/10.1016/j.jclepro.2016.09.149. 
Rodin, V., Lindorfer, J., Böhm, H., Vieira, L., 2020. Assessing the potential of carbon dioxide valorisation in Europe with focus on biogenic CO₂. J. CO₂ Util. 41, 101219 https://doi.org/10.1016/j.jcou.2020.101219. 
Sauve, G., Van Acker, K., 2020. The environmental impacts of municipal solid waste landfills in Europe: a life cycle assessment of proper reference cases to support decision making. J. Environ. Manag. 261, 110216 https://doi.org/10.1016/j.jenvman.2020.110216. 
Scharff, H., 2014. Landfill reduction experience in The Netherlands. Waste Manag. 34, 2218-2224. https://doi.org/10.1016/j.wasman.2014.05.019 (Oxford). 
Song, Q., Wang, Z., Li, J., 2013. Environmental performance of municipal solid waste strategies based on LCA method: a case study of Macau. J. Clean. Prod. 57, 92-100. https://doi.org/10.1016/j.jclepro.2013.04.042. 
Thorneloe, S.A., Weitz, K., Jambeck, J., 2007. Application of the US decision support tool for materials and waste management. Waste Manag. Life Cycle Assess.Waste Manag. 27, 1006-1020. https://doi.org/10.1016/j.wasman.2007.02.024. 
Zaman, A.U., 2010. Comparative study of municipal solid waste treatment technologies using life cycle assessment method. Int. J. Environ. Sci. Technol. 7, 225-234. https://doi.org/10.1007/BF03326132. 
Zaman, A.U., 2009. Life cycle environmental assessment of municipal solid waste to energy technologies. Glob. J. Environ. Res. 9. 
Zhang, R., Ma, X., Shen, X., Zhai, Y., Zhang, T., Ji, C., Hong, J., 2020. PET bottles recycling in China: an LCA coupled with LCC case study of blanket production made of waste PET bottles. J. Environ. Manag. 260, 110062 https://doi.org/10.1016/j.jenvman.2019.110062. 
Zhang, W., Li, Z., Dong, S., Qian, P., Ye, S.,

