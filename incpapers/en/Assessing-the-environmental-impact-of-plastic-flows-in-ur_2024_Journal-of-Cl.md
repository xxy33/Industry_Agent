## Page 1

Assessing the environmental impact of plastic flows in urban areas: A life cycle assessment and scenario analysis study

Kristijan Brglez a, Lidija Cucek b, Damjan Krajnc b, Rebeka Kovačić Lukman a, c, *

a Faculty of Natural Sciences and Mathematics, University of Maribor, Koroska c. 160, 2000, Maribor, Slovenia
b Faculty of Chemistry and Chemical Engineering, University of Maribor, Smetanova ul. 17, 2000, Maribor, Slovenia
c Faculty of Logistics, University of Maribor, Mariborska c. 7, 3000, Celje, Slovenia

A B S T R A C T

Urban areas have a considerable impact on the environment. Among the sectors contributing to the environmental impacts is plastic product usage, resulting in urban plastic waste accumulation. There exists a need to determine and evaluate plastic flows and their environmental impacts in urban areas. Our research comprehended the modelling of the eight most commonly used plastic polymers in a system of a European city with 10^5 inhabitants for the year 2020. A scenario analysis was conducted, considering the European Union's policy of achieving a 65% recycling rate by 2035. Plastic production contributes to most environmental impacts during the life cycle, where polyurethane, polystyrene and other plastic types are at the forefront. The results per waste management options revealed that recycling is still preferable for plastic waste, followed by incineration and landfill. Recycling potential was further noted during the scenario analysis, where an increased recycling fraction following the EU's policy could decrease the environmental impacts of global warming by a margin of 20%–45% and fossil resource scarcity by a margin of 20%–52% per individual plastic polymer. While the established model indicates potential benefits, improved data collecting, and further research are needed to improve the model and establish a plastic nexus within urban areas.

1. Introduction

Urban areas constitute only a small fraction of habitable land while hosting more than half of the global population (Marvuglia et al., 2020). In European Union (EU) and Europe, up to 75% of Europeans reside in urban areas, with a rising increase of 4% in the last two decades (WorldBank, 2021). The rapid growth of urban populations creates an increased demand for essential resources such as minerals, water, and food, further depleting the world's finite natural resources. Since the 1970s, human society has exceeded the Earth's capacity for resource regeneration, leading to a tenfold increase in resource extraction since 1900 (European Environment Agency, 2020). International Resource Panel (IRP) predictions indicate that this trend will continue, with an expected twofold increase in resource extraction by 2050 (IRP, 2017).

Urban areas represent a significant actor considering their environmental impact-related activities and consumption. One such sector is the plastic industry and the usage of plastic products. The plastic industry can perceive a similar increase in natural resource consumption, visible in the 10% global production increase from 2016 to 2019 (PlasticsEurope, 2021). Unlike other industry sectors, plastic represents a growing challenge when considering sustainable development. By 2016, global plastic production amounted to a staggering 8.3×10^{12} of virgin plastic, estimated to produce around 6.2×10^{12} plastic waste (Geyer et al., 2017). The current consumption of 460 million tonnes (Mt) from 2019 could increase to 1.231 Mt in 2060 (OECD, 2022a). Due to improper waste management mechanisms (Edelson et al., 2021), technology and applications in the development phases (Maitlo et al., 2022), and lack of consumer knowledge (Jacobsen et al., 2022), contributed to the recycling rate of plastic waste being only 9% to date (Geyer et al., 2017), with around 19% incinerated, up to 50% landfilled and 22% mismanaged (illegal dumping, leaked into the environment) (OECD, 2022b).

Plastic production and littering, especially those from the packaging segment and single-use plastic, constitute concern towards human and natural system health, on top of sustainable development and economic capabilities. In response, the EU instigated several directives and action plans to combat the rising issue, among others: i) a directive on single-use plastics (European Commission, 2021), ii) a Directive on plastic

* Corresponding author. Faculty of Natural Sciences and Mathematics, University of Maribor, Koroska c. 160, 2000, Maribor, Slovenia.
E-mail address: rebeka.kovacic@um.si (R. Kovačić Lukman).

https://doi.org/10.1016/j.jclepro.2024.141761
Received 23 March 2023; Received in revised form 4 February 2024; Accepted 11 March 2024
Available online 15 March 2024
0959-6526/© 2024 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

bags (European Council, 2015), iii) a Circular economy action plan Plastics Strategy (European Commission, 2018), and iv) European Green Deal (European Commission, 2019). The main goal of the EU is to slowly diminish the percentage of landfilled waste and increase the rate of recycled waste (European Commission, 2018), in turn decreasing the influx of additional plastic in the system and negating the dependency on the import of natural resources (European Commission, 2022).

In recent years, a multitude of research has focused on plastic production and waste material flows. The studies included an overview of global plastic production flows (Geyer et al., 2017), calculation of global stocks of plastic (Wang et al., 2021) and mismanagement of global plastic waste in the environment (Diggle and Walker, 2022), among others. Although meaningful, global estimations of plastic flows still need to be improved when analysing regional impacts (Lebreton and Andrady, 2019), which has access to a broader range of statistical data. Studies of regional plastic flows were conducted for the EU (European Commission et al., 2022), the United States of America (Heller et al., 2020), and China (Jian et al., 2022). Furthermore, plastic flows for individual EU member countries were detected, among others for Germany (Picuno et al., 2021), Austria (van Eygen et al., 2018), and Denmark (Faraca and Astrup, 2019). While regional studies consider and present a more precise statistical overview of plastic flows, they still need the regional scale of an urban area. Thus to date, only a few studies considered the urban area scale of plastic flow, such as for the city of Jakarta (Putri et al., 2018), the city of Bangkok (Singkran, 2018) and the city of Leiden (Bichler, 2020) among others.

Life Cycle Assessment (LCA) is a widely used method for evaluating the environmental impacts of a product or system, from its extraction of raw materials to its final disposal. When applied to waste management, LCA comprehensively evaluates the environmental impacts of different waste management options. The focus of LCA in waste management studies can vary depending on the study’s objectives, but generally, it aims to identify the most environmentally sound option for managing waste.

Studies have considered different aspects of waste management when applying LCA. For instance, the inclusion of different available management approaches such as chemical management (Davidson et al., 2021; van der Hulst et al., 2022), mechanical recycling (Martin-Lara et al., 2022), and incineration (Joshi et al., 2021) has been a common focus in these studies. These studies provide valuable insights into the environmental impacts of each of these management approaches, allowing decision-makers to make informed decisions about the most environmentally sound option.

Another critical area of focus in LCA studies is the overview of critical factors to consider when approaching waste management options (Anhaschi and Townsend, 2021). These studies provide a comprehensive evaluation of the key factors that must be considered when choosing between waste management options, such as the availability of resources, the cost of implementation, and the environmental impact of each option. This information is crucial for decision-makers, who must consider these factors when selecting the most appropriate waste management strategy for their particular context.

The studies may have different focus when an LCA study focuses on a specific polymer. For example, some studies may only consider a limited number of polymers (Aryan et al., 2019), while others may focus on the product itself (Ahamed et al., 2020; Wei et al., 2022). In contrast, other studies may provide an overview of the general plastic waste flow (Khoo, 2019). These studies evaluate the environmental impacts of using and disposing of specific polymers. This information is useful for understanding the environmental impact of different polymers, which is essential for developing sustainable waste management strategies.

A comprehensive literature review did not identify any research that conducted a Life Cycle Assessment (LCA) of plastic polymers on a regional scale in an urban area (city). Thus, our study focuses on the LCA for the eight most commonly used polymers in an average European city with a population of \(10^5\) inhabitants during the year 2020. LCA for all the polymers considered provides a baseline for scenario design. Furthermore, the study focuses on two impact categories, global warming and fossil resource scarcity, as they represent decision-making focus in the European Union (EU) and its policy directives. The results provide insight and inform policy decisions aimed at mitigating these impacts. The study also analyses scenarios in compliance with the EU’s goal of achieving a 65% recycling rate for plastic waste by 2035 (European Commission, 2018). The study results reveal the current state of plastic’s impact on the environment in an urban area and provide a foundation for developing a plastic nexus. Furthermore, valuable insights into plastic waste management scenarios and their environmental impact contribute to sustainable waste management strategies to reduce the environmental impacts in urban areas.

2. Materials and methods

Our research focuses on establishing a plastic nexus in an average European city with \(10^5\) inhabitants. Such an approach enabled the development of a basic model, which incorporates plastic flows and their various waste management processes. A conceptualisation of the study is represented in Fig. 1.

A logical and comprehensive approach was needed to analyse and validate the potential conceptual model for plastic flows in an urban area. For this reason, the research was appropriately structured and divided into several phases, upon which the paper follows the provided outlines, as visible in Fig. 2.

2.1. Data collection

The research focused on the eight most common plastic polymers and their flows through the city’s system. The aggregation per polymer type and their harmonised classification code (HCC) can be observed in Table 1.

Thus the data gathered comprehend the polymers production in primary form (excluding recyclates), which was either added or subtracted, following the import and export values between EU27 + 3 and the world exchange. The data for production was retrieved from PlasticsEurope reports (PlasticsEurope, 2021), with inventory reports for the year 2020 as the latest obtainable data. Inventory reports for the import and export values for the year 2020 were gathered through the United Nations (UN) Comtrade database (UN Comtrade, 2022). Due to the inclusion of only a residential section in the urban area (without an industrial section), not all plastic production sectors were considered for the study. Thus, only packaging, household, electric and electronic devices, building and construction and other sectors (medical equipment, services, machinery) were considered. These sectors represented 88% of plastic production in EU27 + 3, while the remaining 12% belonged to the automotive and agriculture sectors. Table 2 shows a plastic fraction for the residential-related sectors considered in our study.

As seen in Table 2 and it has been assumed that not all sectors from PlasticsEurope database contribute to residential consumption. Some sectors include production towards industrial purposes, reducing the fractions intended for residential consumption. The produced plastic fraction for residential consumption was thus 72%, calculated excluding sectors such as agriculture and automotive, industrial segment for packaging, building construction and electronic devices. The same assumption was made when considering plastic waste.

For the waste stream and waste management, the data from the PlasticsEurope report was used (PlasticsEurope, 2021). The established stream was divided into three waste management options, such as landfill, incineration and recycling. Additionally, the fraction of each polymer in the waste stream and its waste management option was calculated based on the previous studies, as seen in Table 3.

## Page 3

2.2. Process inventory data

The initially obtained data for EU27+ was further calculated with acquired import and export values. We have calculated the value per European citizen living in an urban area, using data for plastic polymers and their production and waste management options, as seen in Table 4.

We have calculated that, for an average citizen within the EU27 + 3 in 2020, there was a production of 74.89 kg of primary plastic per capita, with the collected plastic waste amounting to 40.21 kg per individual. These figures are derived from assessments grounded in life cycle analysis (LCA) studies on plastics and data extrapolated from analogous scholarly sources, such as (Bodzay and Banhegyi, 2017; Ragaert et al., 2017; van Velzen et al., 2013). It is important to acknowledge, that these estimations may diverge from the actual figures in various European urban contexts due to the inherent variability in environmental conditions (Wang et al., 2020). Enhancing the granularity and scope of data collection in urban environments could contribute to a more comprehensive and nuanced database, thereby facilitating more in-depth subsequent analyses (Sonnier and Grit, 2022; Ali and Titah, 2021). The adoption of more robust databases could potentially obviate the need for generalizations across distinct municipalities (Kissinger and Stossel, 2019; Lei et al., 2018). Nevertheless, the present study adopts a generalized methodology owing to the constraints in available data, aiming to quantify plastic usage (Wang et al., 2020). This methodological framework, despite its limitations, may be applicable to other domains, such as food and glass waste management, as demonstrated in our investigation (Wang et al., 2020).

Fig. 1. A conceptual model of plastic flows in an urban area.

Fig. 2. Visualisation of methodological approach of the paper.

## Page 4

Table 1  
Plastic polymers considered in the study.  

| Aggregated polymer (abbreviation) | Polymers | Polymers' HCC |
|-------------------------------------|-----------|---------------|
| Low density Polyethylene (LD-PE) | LD-PE, Linear LD-PE (LLDPE) | 390,110, 39011010 |
| High density Polyethylene (HD-PE) | HD-PE | 390,120 |
| Polyethylene Terephthalate (PET) | PET | 390,760, 390,761, 390,769 |
| Polypropylene (PP) | PP | 390,210 |
| Polystyrene (PS) | PS, Expandable PS (PS-E) | 390,311, 390,319 |
| Polyvinyl Chloride (PVC) | PVC | 390,410, 390,421, 390,422 |
| Polyurethane (PUR) | PUR | 390,950 |
| Other plastic (OP) | Other thermoplastic and other plastics | 390,940, 390,920, 390,730, 390,910, 390,810, 390,740, 390,320, 390,330, 390,610 |

Table 2  
A plastic production fraction (in %) per sector considered in the study.  

| Sector | Fraction from PlasticsEurope (fraction in %) | Fraction considered in the study (fraction in %) |
|--------|---------------------------------------------|---------------------------------------------|
| Packaging (commercial and industrial) | 40.50 | 38.48 |
| Building and Construction | 20.40 | 10.20 |
| Automotive | 8.80 | 0.00 |
| Electrical and Electronics | 6.20 | 4.96 |
| Household, leisure, sports | 4.30 | 4.30 |
| Agriculture | 3.20 | 0.00 |
| Others | 16.60 | 14.11 |

Table 3  
A fraction (in %) of polymers in plastic waste and their management.  

| Polymer | Landfill (fraction in %) | Incineration (fraction in %) | Recycling (fraction in %) | The assumed rate of waste stream (fraction in %) |
|--------|----------------------------|-------------------------------|-----------------------------|---------------------------------------------|
| LD-PE | 30.00 | 39.00 | 31.00 | 24.00 |
| HD-PE | 25.00 | 34.00 | 41.00 | 18.00 |
| PET | 16.00 | 26.00 | 58.00 | 10.00 |
| PP | 27.00 | 45.00 | 28.00 | 14.00 |
| PS | 37.00 | 47.00 | 16.00 | 9.00 |
| PVC | 25.50 | 46.00 | 28.50 | 8.00 |
| PUR | 50.00 | 40.00 | 10.00 | 6.00 |
| OP | 41.00 | 53.00 | 7.00 | 11.00 |

a Based on (Bodzay and Banhegyi, 2017; Ragaert et al., 2017; van Velzen et al., 2013).

2.3. Life cycle inventory  

After establishing the outlines of our research scope, we continued modelling processes for the life cycle assessment. For this reason, we have utilized the ecoinvent 3.6 database (Ecoinvent, 2022), the source for all the processes listed in our life cycle inventory. Due to the number of different approaches and models, only the life cycle inventory for the initial state of LD-PE in 2020 has been included, as shown in Table 5. For other scenarios and plastic polymers, the same approach as for LD-PE was considered and is available in Appendix A.

2.4. Life cycle assessment  

The life cycle assessment (LCA) model and processes were made using openLCA version 1.11.0, an open-source software for sustainability assessments and LCA analysis, developed by the GreenDelta organisation (GreenDelta, 2022). For each polymer, four processes were established: a sanitary landfill, incineration with the energy and heat generation integration, recycling, including collection, sortation and mechanical recycling, and a circular loop to the primary production process. A “loop” or “credit” scenario was considered for incineration and recycling. In incineration, a fossil fuel substitution for producing heat and electrical energy was considered. In recycling, the substitution of raw materials required for producing plastic in its primary form was included.  

All processes were designed using the Ecoinvent 3.6 database (Ecoinvent, 2022) and considering the ReCiPe 2016 Midpoint method due to its comprehensive regarding impact categories and the continuous update of information and data (Huijbregts et al., 2017). The gained results were normalised using the weighted values outsourced from RVIM Report 2016-0104 (Huijbregts et al., 2016), see Appendix B.  

Additional scenarios were considered, following the EU guidelines for plastic waste treatment. These scenarios suggested at least 55 % recycling for plastic waste till 2025, 60 % recycling till 2030 and 65 % recycling till 2035, with the remaining being incinerated and complying with the zero landfill policy (EC, 2018), see Table 6.

3. Results and discussion  

The Results and Discussion sections were consolidated to present the acquired findings and their significance coherently. The paper’s organization began by examining contemporary plastic flows and their associated environmental ramifications within the context of an average European city accommodating \(10^5\) inhabitants (Section 3.1). Subsequently, the investigation focused on specific environmental impact categories, namely global warming and fossil resource scarcity, aligning with the European Union’s approach to integrating environmental considerations into its policies (Section 3.2). The concluding subsection delved into a scenario comparison, exploring potential enhancements in the global warming and fossil resource scarcity categories through an increased recycling fraction (Section 3.3).

3.1. Current “state-of-the-art” plastic flows and their environmental impacts  

After establishing the model and values input, we carried out a life

## Page 5

Table 5
Life cycle inventory for plastic polymer LD-PE.

| Product          | Component | Material | Dataset                                                                 | Source | Weight per Functional Unit (kg) |
|------------------|-----------|----------|------------------------------------------------------------------------|---------|--------------------------------|
| Production of virgin LD-PE | granulate | LD-PE    | Polyethylene production, low density, granulate | polyethylene, low density, granulate | 1.00 |
|                  |           |          | Polyurethane | 3.6 | 1.00*5.550 MJ |
|                  |           |          | treatment of waste polyethylene, municipal incineration | electricity, for reuse | 3.6 |
|                  |           |          | in municipal waste incineration only | cut-off, U | 1.00*10.690 MJ |
|                  |           |          | treatment of waste polyethylene, municipal incineration | heat, for reuse in | 3.6 |
|                  |           |          | municipal waste incineration only | cut-off, U | 1.00 |
|                  |           |          | treatment of waste polyethylene, municipal incineration | waste polyethylene | 3.6 |
| Landfill of LD-PE | post-consumer | LD-PE | treatment of waste polyethylene, sanitary landfill | waste polyethylene | 1.00 |
|                  |           |          | U                                                                 | 3.6 | 1.00 |
|                  |           |          | Collection of post-consumer plastic bottles or mix plastics at collection point process | 3.6 | 1.00 |
|                  |           |          | Sorting of mixed plastics or plastic bottles CH | 3.6 | 1.00 |
|                  |           |          | Waste preparation facility (CH) CarboTech | 3.6 | 1.00 (item) |
|                  |           |          | Recycling of PE to PE granulate, non-food-grade RER | 3.6 | 1.00 |
|                  |           |          | Recycling process | 3.6 | 1.00 |
|                  |           |          |                                                                 | 3.6 | 1.00 |

a Based on the processes included in the study by Haupt et al. (2018) and Kägi et al. (2017).

Table 6
Plastic fraction waste management per scenario (in %).

| Scenarios | Landfill | Incineration | Recycling |
|-----------|----------|--------------|-----------|
| Scenario 1 (SC1) | 0.00 | 45.00 | 55.00 |
| Scenario 2 (SC2) | 0.00 | 40.00 | 60.00 |
| Scenario 3 (SC3) | 0.00 | 35.00 | 65.00 |

cycle assessment for plastic flows, where environmental impact categories were normalised using normalisation factors (see Appendix B, Table B1). We have considered fifteen impact categories (Hélias et al., 2020), see Fig. 3.

The LCA results indicate that the most significant impacts from the system are fossil resource scarcity, followed by freshwater eutrophication, global warming, and ozone formation (human health and terrestrial ecosystems), see Fig. 3. Considering polymers' contribution to environmental impact categories, the "hot spot" is OP, with the highest environmental impact potentials in 60 % impact categories considered, such as fossil resource scarcity, global warming, ozone formation, see Fig. 3. The high values resulted in the plastic-type composition and its production quantity. The OP group comprehends multiple polymers with different properties and environmental impacts. Studies on individual polymers categorised under the OP group by Zhou et al. (2023), da Silva Müller Teixeira et al. (2021), and Lopes Silva et al. (2015) identified the highest values for impact categories fossil resource depletion, terrestrial and freshwater acidification and eutrophication,

Fig. 3. Impact category contribution per EU27 + 3 city of \(10^5\) inhabitants.

## Page 6

and human non-carcinogenic toxicity which align with results from our LCA study.

Another “hot spot” polymer is PUR. It has the highest contribution to four impact categories, e.g. freshwater eutrophication, marine eutrophication, land use and stratospheric ozone depletion, see Fig. 2. Results for PUR are coherent with Kylili et al. (2018) results, considering global warming, fossil resource scarcity, and freshwater and terrestrial eutrophication, which is related to upstream raw resources required for substances building PUR. It is important to notice that in PUR, two substances, methylene diphenyl diisocyanate and toluene diisocyanate, have significant environmental impacts on human health, water biodiversity and soil (Adetunji et al., 2021).

Results indicated that PUR, PVC and PS have considerable environmental impacts even in low production quantities. While PS has three times lower production quantities than, e.g. LD-PE, its contribution in impact categories such as fossil resource scarcity, global warming, and water consumption is on par with the latter. Such high contribution observed for impact categories in our study and studies by Hwang et al. (2020) and Hidalgo-Crespo et al. (2022) can be attributed to the preliminary PS polymerisation production processes.

Results obtained for PVC were similar to PS. While the PVC production quantities were three times lower than, e.g. HD-PE, its contribution in impact categories freshwater and terrestrial eutrophication were on par with the latter and even higher considering stratospheric ozone depletion and ionizing radiation categories. Similar high contributions in categories of water consumption, stratospheric ozone depletion and terrestrial acidification and eutrophication, as in our study, were noted in a study by Ye et al. (2017). Further analysis concluded that the main contributor was the production of chloride and vinyl substances used to polymerise the PVC (Ye et al., 2017).

Considering the shown results, we can conclude that specific plastic polymers have less preferable environmental impacts (e.g. PUR, PVC, PS) even at twice lower production quantities than those of more widely produced polymers (e.g. LD-PE, HD-PE). Solutions can be two-sided, considering production and consumption. Companies in the plastic industry sector and consumers should strive to decrease their reliance on plastic polymers that accelerate environmental degradation.

3.2. Current “state-of-the-art” per Global warming and Fossil resource scarcity

The EU uses CO₂ emissions and fossil fuel consumption to formulate its environmental goals and climate policy. Thus, we have more in-depth elaborated on global warming and fossil resource scarcity impact categories for polymers and their life-cycle, considering production and waste management processes, presented in Figs. 4 and 5.

The obtained LCA results indicated that all eight plastic polymers have the highest contribution to the global warming and fossil resource scarcity categories from the production of plastic in primary forms. Considering global warming for waste management options, the least favourable performance was detected by incineration, followed by recycling and landfill. While recycling had a better environmental performance in the global warming category, it performed worse in the fossil resource scarcity category, where incineration with fossil fuel substitution showed better results. The results indicate that the focus on lowering environmental impacts should be on improving plastic polymer production.

Considering the contribution per plastic polymer, the LCA results indicated that other plastics is the highest contributor to global warming and fossil resource scarcity categories. Similar findings were observed by Chu et al. (2022), with other plastics being identified as the main contributor to the global warming category. Analysis of other plastics life cycles identified production as the main culprit to high environmental impacts (Chu et al., 2022). The high environmental impacts are due to other plastics being a mixture of plastic polymers with complex production processes (Zhou et al., 2023), including precursor polymerisation that was identified to harm the environment and human health (Oh et al., 2022).

High environmental impacts were also detected by PUR. While its production quantities were three times less than other plastics, it had the second highest values in global warming and fossil fuel scarcity categories. The most significant contribution was identified for the production phase, which mirrors the study by Nessi et al. (2021), where the authors concluded that precursor production was the cause. The two most prominent precursors identified were polyols and isocyanate (von der Assen and Bardow, 2014), which contribute to their high energy consumption during the polymerisation and subsequent transformation.

![Fig. 4. Global warming impact category (kg CO₂ eq.) for polymers and their life-cycle, including production and waste management processes.](image)

## Page 7

into final polymers such as PUR (Marson et al., 2021).

Fossil fuel usage for production further worsens the scarcity and available reserves for other industrial sectors and accelerates global warming (CIEL, 2022). In their research, Mahmud and Farjana (2021) identified the main contributors to the production phase to be the precursor’s polymerisation process and intensive energy usage, while Moretti et al. (2020) identified water usage and final polymerisation into end products such as PET, LD-PE and PP as the main culprit.

Waste management option analysis identified landfill to have the most negligible impact, with primary contributors in powering machines and tools needed for excavation and covering plastic waste, followed by potential leakages into the surrounding areas (Antelava et al., 2019). While landfill could be considered transitional storage, it is not in line with EUs zero landfill policy (European Commission, 2018) due to losing valuable resources and potential hazards to water and soil.

Incineration with credit loop gave positive outcomes in reducing fossil usage, yet had higher emission of greenhouse gases (GHGs) than recycling and landfilling. While conventional incineration is preferable to landfill (Johnke, 2000), there is a push towards advanced incineration models (Turconi et al., 2011). Such options are waste-to-energy processes by transforming plastic waste into high-energy fuels with pyrolysis (Khoo, 2019) or thermal cracking (Gear et al., 2018). While incineration can decrease pressure on the consumption of remaining fossil fuel reserves (Wang et al., 2015), it should be noted that potential resources are lost and removed from circular flows (loops).

Although recycling may not be as efficient as incineration in terms of fossil fuel usage, it is still a better alternative as it helps to prevent the loss of resources (Ganesan et al., 2022) and reduces the need to introduce new resources into the system (Maitlo et al., 2022). Moreover, by substituting the production of new plastic polymers, it can significantly reduce environmental impacts (Huysveld et al., 2022). The reduction of the environmental effects increases with each recycling cycle plastic waste is subjected to, which cannot be reproduced in the case of incineration, where the plastic waste is lost after being burned (Huysveld et al., 2022). Planning waste management in the long term favours recycling as the preferred waste management when considering reducing the environmental effects and increasing circularity and sustainability.

3.3. Comparison between “state-of-the-art” status and scenarios

The second phase of the research focused on the comparative analysis between the current state presented under the 3.2 subchapter and compared with the three proposed scenarios, as described in Table 6 under the 2.4 subchapter. Such an approach enabled a clear overview of potential improvements for each scenario in comparison to current “state-of-the-art” situation. The two main impact categories included in the described approach were global warming and fossil resource scarcity, with the results visible in Figs. 6 and 7.

The LCA results for global warming and fossil fuel scarcity categories show a beneficial improvement compared to the current waste management state. In both categories, the highest identified difference was between the current waste management state and the SC1, which correlates to EUs 55 % plastic waste recycling rate by 2025. While additional recycling rate increases and incineration rates decrease in SC2 and SC3 show minor improvements to SC1, they support the EUs idea of increasing recycling rates by 2035. Further analysis by individual polymers shows an improvement in reducing environmental impacts for polymers LD-PE, HD-PE, PET, PP and PS, while PVC, PUR and OP show lesser improvements. The decreased improvement in the PVC, PUR and OP cases is attributed to poor recycling rates and difficulties with recycling said polymers (Huang et al., 2022). Potential improvements in chemical (Davidson et al., 2021) and mechanical recycling (Martin-Lara et al., 2022) could increase recycling rates for all eight plastic polymers while decreasing potential losses during the recycling process.

The detected decrease in negative impacts, as proposed by the EU’s policy (European Commission, 2018), confirms the conclusions made in previous research studies by Lazarevic et al. (2010), Alhazmi et al. (2021) and Ganesan et al. (2022), supporting increasing recycling rates, diminishing incineration and banning landfill. However, recycling should not be treated as the optimal solution for solving challenges with plastic polymers. Current recycling processes and technologies still consume high-energy and water quantities (Milios et al., 2018), with improvements needed to decrease recycling losses and the quality of recycled plastic (Tonini et al., 2022). Additionally, recycling is regarding the 9R framework (Potting et al., 2017) at least preferable possible strategy for accelerating the transition from a linear to a circular economy. While perceived as better than landfill and incineration, the focus should be instead on the upper R-strategies, such as refusing to

## Page 8

use plastic products (R0) or redesigning products to include renewable materials instead of plastic (R1, R2).

Improvement through introducing eco-friendly options (Moll et al., 2022) or bio-based components (Naik et al., 2022) is the first step towards decreasing environmental impacts. Additional solutions include substituting with bioplastic (Luca Di Paolo et al., 2022) or reusing plastic products if possible (Lamba et al., 2022). While replacing the current eight polymers with substitutions materials can decrease the environmental impacts, further improvement can be achieved by incorporating R2 and R1 strategies, such as source reduction (Asadollahi et al., 2022) or discouraging usage of plastic products (e.g. plastic bags and single-use) (Muposhi et al., 2022). The most practical way to enhance the current state would be to incorporate recycling, source reduction, bio-based alternatives, and a gradual reduction in plastic production quantities since there is currently no plan to halt plastic production altogether.

4. Conclusions

The study aimed to evaluate the environmental impact of the eight most common plastic polymers in an urban area, focusing on the average European city of 10^5 inhabitants for 2020. The study results showed that OP had the highest environmental impacts in all fifteen observed categories. The impact distribution aligned with each polymer's production quantity for all six other polymers, excluding PUR. Although having a three times lower production quantity than other plastic, it exhibited values on par with the latter. Feasibility aside, gradually substituting PUR and other plastic with lower-impact polymers (e.g. LDPE, PET) could decrease environmental and human health strain.

The LCA results show that the highest contribution during the life cycle of polymers is due to the production phase, especially the polymerisation process of precursors and the final form of plastic polymer, followed by energy and water consumption and plastic waste disposal. While many waste management options exist, we included the three most commonly used. The analysis resulted in recycling being considered the best option due to keeping valuable resources in loops and lowering GHG emissions. Meanwhile, incineration can be considered a short-term solution for saving on fossil fuel reserves until reaching projected recycling rates.

We conducted the European Unions scenario analysis per 65% recycling rates by 2035 and compared it to the current state. The results indicated that increasing plastic waste recycling rates by decreasing incineration and discouraging landfills would significantly lower GHG emissions and the need for additional fossil fuels and mineral resources.

## Page 9

This increasing recycling is preferable, but further research needs to include the feasibility of such an approach when considering complex polymers (other plastics, PVC, PS).The established conceptual model provides some insight into the benefits of such an approach for plastic flows, but there are still limitations to what can be achieved. The principal limit of our work and potential future research is from the standpoint of generalization and aggregation, which, while providing some outline results, should only be considered universal for some cities. A further limitation is the availability of data from the cities themselves. Improved collecting and establishing databases with statistical information could provide the basis for an improved model for monitoring plastic flows in urban areas. Future work should focus on further research to explore potential solutions and improve plastic waste management in urban areas. This could include developing more effective waste management systems, promoting environmentally friendly materials, and increasing public awareness about the environmental impact of plastic. Another research focus should also be in finding solutions that could help improve the collecting and measuring of plastic flows by cities themselves, which could in turn be then used in future analysis.

**CRediT authorship contribution statement**

Kristijan Brglez: Data curation, Formal analysis, Investigation, Methodology, Visualization, Writing – original draft. Lidija Cuck: Conceptualization, Data curation, Validation, Writing – original draft, Writing – review & editing. Damjan Krajnc: Data curation, Methodology, Writing – original draft, Writing – review & editing. Rebeka Kovacic Lukman: Conceptualization, Methodology, Supervision, Validation, Writing – original draft, Writing – review & editing.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

Data will be made available on request.

**Acknowledgements**

The authors would like to acknowledge the financial support from the Slovenian Research and Innovation Agency (grant No. 1662/FNM-2021, research core funding No. P1-0403 and P2-0421 and project No. J7-3149).

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2024.141761.

**References**

Adetunji, C.O., Olaniyan, O., Anthony, A., Inobeme, A., Mathew, J.T., 2021. Environmental impact of polyurethane. In: Gupta, R.K., Kahol, P.K. (Eds.), Polyurethane Chemistry: Renewable Polyols And Isocyanates, 391–411. ACS Publication, United States. https://doi.org/10.1021/bk-2021-1380.ch014, 2021. 
Ahamed, A., Vallam, P., Iyer, N.S., Veksha, A., Bobacka, J., Lisak, G., 2020. Life cycle assessment of plastic grocery bags and their alternatives in cities with confined waste management structure: A Singapore case study. J. Clean. Prod. 278, 123956 https://doi.org/10.1016/j.jclepro.2020.123956.
Alhazmi, H., Almansour, F.H., Aldhafeeri, Z., 2021. Plastic waste management: a review of existing life cycle assessment studies. Sustainability 13 (10), 5340. https://doi.org/10.3390/su13105340.
Ali, H., Titah, R., 2021. Is big data used by cities? Understanding the nature and antecedents of big data use by municipalities. Govern. Inf. Q. 38 (4), 101600 https://doi.org/10.1016/j.giq.2021.101600.
Anshassi, M., Townsend, T.G., 2021. Reviewing the underlying assumptions in waste LCA models to identify impacts on waste management decision-making. J. Clean. Prod. 313, 127913 https://doi.org/10.1016/j.jclepro.2021.127913.
Antelava, A., Damilos, S., Hafeez, S., Manos, G., Al-Salem, S.M., Sharma, B.K., Kohli, K., Constantinou, A., 2019. Environ. Manag. 64, 230–244. https://doi.org/10.1007/s00267-019-01178-3.
Aryan, Y., Yadav, P., Samadder, S.R., 2019. Life Cycle Assessment of the existing and proposed plastic waste management options in India: a case study. J. Clean. Prod. 211, 1268–1283. https://doi.org/10.1016/j.jclepro.2018.11.236.
Bichler, T., 2020. Urban Material Flow Analysis of Plastics – A Case Study for Leiden. Universiteit Leiden, Leiden.
Chu, J., Zhou, Y., Cai, Y., Wang, X., Li, C., Liu, Q., 2022. Life-cycle greenhouse gas emissions and the associated carbon-peak strategies for PS, PVC, and ABS plastics in China. Resour. Conserv. Recycl. 182, 106295 https://doi.org/10.1016/j.resconrec.2022.106295.
CIEL, 2022. Fossil fuels & plastic. https://www.ciel.org/issue/fossil-fuels-plastic/. (Accessed 20 April 2022).
da Silva Müller Teixeira, F., de Carvalho Peres, A.C., Gomes, T.S., Visconte, L.L.Y., Vasques Pacheco, E.B.A., 2021. A review on the applicability of life cycle assessment to evaluate the technical and environmental properties of waste electrical and electronic equipment. Journal of Polymers and the Environment 29, 1333–1349. https://doi.org/10.1007/s10924-020-01966-7.
Davidson, M.G., Furlong, R.A., McManus, M.C., 2021. Developments in the life cycle assessment of chemical recycling of plastic waste – a review. J. Clean. Prod. 293, 126163 https://doi.org/10.1016/j.jclepro.2021.126163.
Diggle, A., Walker, T.R., 2022. Environmental and economic impacts of mismanaged plastics and measures for mitigation. Environment 9 (2), 15. https://doi.org/10.3390/environments9020015.
Edelson, M., Häbelsand, D., Traldi, R., 2021. Uncertainties in global estimates of plastic waste highlight the need for monitoring frameworks. Mar. Pollut. Bull. 171, 112720 https://doi.org/10.1016/j.marpolbul.2021.112720.
European Commission, 2018. Communication from the commission to the EUROPEAN parliament, the council, the EUROPEAN economic and social committee and the committee of the regions – a European strategy for plastics in a circular economy. https://ec.europa.eu/environment/circular-economy/pdf/plastics-strategy.pdf. (Accessed 15 December 2022).
European Commission, 2019. The council, the EUROPEAN economic and social committee and the committee of the regions the European green deal. COMMUNICATION FROM THE COMMISSION TO THE EUROPEAN PARLIAMENT. THE EUROPEAN COUNCIL. Available at: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=COM%3A2019%3A640%3AFIN. (Accessed 15 December 2022).
European Commission, 2022. Reducing the EU's dependence on imported fossil fuels. http://commission.europa.eu/news/focus-reducing-eus-dependence-imported-fossil-fuels-2022-04-20_en. (Accessed 15 December 2022).
European Commission, Directorate-General for Environment, 2021. Turning the tide on single-use plastics, Publications Office. https://data.europa.eu/doi/10.2779/80007 4. (Accessed 15 December 2022).
European Commission, Joint Research Centre, Amadei, A., Ardente, F., 2022. Modelling Plastic Flows in the European Union Value Chain: Material Flow Analysis of Plastic Flows at Sector and Polymer Level towards a Circular Plastic Value Chain. Publications Office of the European Union. https://data.europa.eu/doi/10.2760/66163.
European Council, 2015. Directive (EU) 2015/720 of the European Parliament and of the Council of 29 April 2015 amending Directive 94/62/EC as regards reducing the consumption of lightweight plastic carrier bags. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32015L0720.8. (Accessed 15 December 2022).
European Environmental Agency, 2020. Intensified global competition for resources (GMT 7). https://www.eea.europa.eu/soer/2015/global/competition. (Accessed 15 December 2022).
Ganesan, A., Preetha, H., Subathara, S., Bhowmik, S., 2022. Comparative analysis of carbon emission from products of virgin plastics and recycled plastics and their environmental benefits. Int. J. Environ. Sci. Technol. https://doi.org/10.1007/s13762-022-04337-y.
Gear, M., Sadhukhan, J.,

## Page 10

table
<table>

