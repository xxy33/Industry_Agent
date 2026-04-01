## Page 1

Full length article

Assessing the regional and temporal feasibility of urban-industrial symbiosis: meeting the demand for low-carbon construction materials with urban waste incineration ashes

Anastasija Komkova \(^{a, *}\) \(^{a, *}\), Angelica Franzoni \(^{a, b}\), Guillaume Habert \(^{a}\)

\(^{a}\) Chair of Sustainable Construction, Department of Civil, Environmental and Geomatic Engineering, ETH Zurich, Stefano-Franscini Platz 5, 8093 Zurich, Switzerland
\(^{b}\) Aalborg University, A. C. Meyers Vænge 15, 2450 Copenhagen, Denmark

ABSTRACT

While municipal solid waste (MSW) incineration with energy recovery offers advantages over landfilling, it also introduces complexities in aligning with circular economy objectives. As residues of incineration processes, the ashes are currently landfilled in many European countries, while they could potentially be used as supplementary cementitious materials, reducing the demand for carbon-intensive Portland cement. By combining geospatial analysis with linear supply chain optimisation model, this study examines potential urban-industrial symbioses between cities and incinerators in terms of urban waste supply for incineration and distribution of ashes for valorisation in alternative construction materials to meet demand for their urban building stock. Considering circular economy policy recycling targets, population dynamics, and cement demand projections up to 2050, the feasibility of establishing such urban-industrial symbioses over time is assessed in the Netherlands. Examining the 35 biggest cities by population, the results show that under the scenario achieving 75% MSW recycling targets, the capacity of incineration plants becomes excessive in year 2050. However, 16 cities will be able to sustain closed-loop systems both in 2024 and in 2050. This applies to both the supply of MSW for incineration and the fulfilment of urban demand for alternative construction materials with ashes produced from own urban waste, highlighting key areas for fostering urban-industrial symbiosis.

1. Introduction

The global challenges related to reducing greenhouse gas (GHG) emissions and improving waste management require urgent attention (IPCC, 2023). Cement, as the most widely used construction material, presents a major environmental concern due to the substantial CO\(_2\) emissions generated during its production, accounting for approximately 8% of total anthropogenic GHG emissions (Kajaste and Hurme, 2016). To mitigate this impact, various strategies are being explored to decarbonize the cement sector (Barbhuiya et al., 2024; CEMBUREAU, 2020; Habert et al., 2020; UNEP, 2023). Among the most commonly utilized approaches is the incorporation of supplementary cementitious materials (SCMs), with industrial by products such as ground granulated blast furnace slag (GBFS) and coal fly ash (FA) being the most prevalent alternatives (Habert et al., 2020; Ige et al., 2024). GBFS, a byproduct of the iron and steel industry, and FA, derived from coal combustion in power plants, can partially replace Portland cement (PC) in concrete mixtures, thereby reducing its carbon footprint. However, with gradual phase-out of coal power plants (Beyond Fossil Fuels, 2024) and transformation of steel industry towards electric arc furnaces in Europe (Guevara Opinska et al., 2021), the availability of these industrial by-products will be substantially limited in the upcoming years.

To address the challenges of climate change and waste management, global economies aim to transition to a circular economy (CE) framework (Circle Economy, 2024). This approach emphasizes the reduction, reuse, and recycling of materials, thereby promoting resource efficiency and decoupling resource consumption from economic growth (Ellen MacArthur Foundation, 2013). However, the circularity rate of global economy has been declining over the past years, dropping from 9.1% in 2018 to 7.2% in 2023, mainly attributable to increasing total resource consumption (Circle Economy, 2024).

While CE prioritizes waste prevention and material recycling to maintain the value of resources within the economy, the basic need for final waste treatment options such as waste incineration will remain

\(*\) Corresponding author.
E-mail address: komkova@ibi.baug.ethz.ch (A. Komkova).

https://doi.org/10.1016/j.resconrec.2025.108622
Received 1 June 2025; Received in revised form 19 September 2025; Accepted 2 October 2025
Available online 15 October 2025
0921-3449/© 2025 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

feasible even with advancement of CE (Stanislavlevic and Brunner, 2021). Since urban waste streams can not be recycled into infinite loops, waste incineration, besides energy recovery also serves as an effective tool for extracting valuable elements from incineration residues, including critical raw materials, while concentrating highly diluted hazardous substances into a comparatively small volume of residues (Stanislavlevic and Brunner, 2021; Tominic et al., 2023).

Municipal solid waste (MSW) incineration has a longstanding tradition in European countries, where waste incineration primarily aims for energy recovery, and has nearly doubled since 1995 (Eurostat, 2025a; Taus et al., 2023). In 2022, nearly 25% of MSW generated in EU-27 were incinerated (Eurostat, 2025a). In alignment with the European Union's Circular Economy Action Plan, European countries are aiming to recycle at least 65% of municipal solid waste (MSW) by 2035 (European Commission, 2008). Concurrently, the EU Landfill Directive stipulates that by 2035, no more than 10% of municipal waste should be disposed of in landfills (European Commission, 2018). Considering these targets, a portion of residual waste will persist, being available for incineration.

The concepts of industrial symbiosis (IS) and CE are closely connected (Baldassarre et al., 2019, Arsova et al., 2022). Recycling waste through industrial symbiosis contributes to achieving CE goals, and is increasingly being linked to urban metabolism (Boom Carcamo and Peñabaena-Niebles, 2022). While urban metabolism is related to exchanges of energy, water and materials within city boundaries (Kennedy et al., 2011), the urban-industrial symbiosis (U-IS) can bring further benefits by valorizing urban waste streams through industrial processes. Often, the urban-industrial symbiosis focuses on waste-energy exchanges (Fraccascia et al., 2021). There is still a gap in the literature on examining urban-industrial symbiosis that would add construction materials in the nexus (Hossain et al., 2020).

The concept of urban-industrial symbiosis between cities and incineration plants has been evolving to include the utilization of ashes produced from MSW incineration into construction materials (Komkova et al., 2025b; Komkova and Habert, 2023a). The residues of MSW incineration include bottom ashes (BAs) that constitute 15–25% by mass of the input waste, and fly ash, accounting for nearly 1–3% (Al-Ghouti et al., 2021; Brunner and Rechberger, 2015; Phua et al., 2019). Historically regarded as a disposal challenge, these ashes are now being recognized as valuable resources in the construction industry (Chen et al., 2023; Joseph et al., 2018). The MSW bottom ashes can be recycled into alternative construction materials, including use as supplementary cementitious materials (Chen et al., 2025; Cho et al., 2020; Li et al., 2012), as co-precursors in alkali-activated materials (Chen et al., 2024; Wongsa et al., 2017), and as clay replacements in fired clay brick production (Aeddiran et al., 2025; Taurino et al., 2017).

The environmental and economic feasibility of (urban) industrial symbiosis is often evaluated using material flow analysis (MFA), life cycle assessment (LCA) and life cycle costing analysis (LCC) comparing impacts with a business-as-usual scenario without urban industrial symbiosis (Barrau et al., 2024; Dong et al., 2022; Kerdlap et al., 2020; Neves et al., 2020). An increasing number of studies are using geographical information systems (GIS) with optimization models to identify feasible industrial symbiosis networks for urban waste streams management (Demartini et al., 2022; Komkova and Habert, 2023b; Robles et al., 2020). In current study, a combination of geospatial analysis with mathematical linear programming (LP) model has been applied to identify potential symbiotic networks between cities and incinerators in terms of both MSW supply and ash demand for use in alternative construction materials. Often, analyses adopt a territorial (regional) focus, observing dynamics between the actors (Barrau et al., 2024; Dong et al., 2022) while temporal dimension is not considered. In this study, to examine temporal feasibility of U-IS, a environmental policy targets and population dynamics up to year 2050, thus assessing the potential of symbiosis in closing the loops at the regional scale.

Within the framework of circular economy, closed loop systems refer to processes in which resources are reused and recycled, thereby minimizing waste and reducing demand for primary materials (Kirchherr et al., 2023). In this study closing the loop is examined as the capacity of a city to fully recycle residues from its own waste incineration by replacing a share of conventional cement demand. Thus, by investigating closed-loop U-IS this study explores the possibility for cities to establish long-term collaborations with incineration plants, where the ashes generated from the incineration of a city's own waste streams are reintegrated into the local building stock.

The mathematical optimization model is defined to minimize emissions and costs associated with the transportation of resources, such as municipal solid waste and ashes. It identifies the incinerators to which urban waste is distributed and determines the optimal cities for utilizing the ashes generated at incineration plants as construction materials in urban building stock. The model takes into account the annual supply of MSW by cities, capacities of incineration plants and the demand for construction materials in the cities.

This study aims to identify potential urban-industrial symbiosis in the Netherlands, where nearly 41% of generated MSW is currently incinerated, being substantially above European average of 25% (Eurostat, 2025a), leading to substantial quantities of MSW BAs being generated. Furthermore, the Netherlands has been advancing the use of MSW bottom ash as supplementary cementitious materials by introducing pilot-scale pretreatment technologies (Chen et al., 2025). Under CE policy developments, while taking into account the projected population dynamics and conventional cement consumption, potential urban-industrial symbioses for year 2050 are identified. By identifying cities capable of closing the loop in waste recycling over time, specific areas for initiating urban-industrial symbioses are examined.

The rest of the paper is structured as follows. Section 2.1 introduces the parameters for the temporal scenarios, covering the years 2024 and 2050. Section 2.2 describes the optimization model used to identify closed loops between cities and incinerators, considering both waste supply and the demand for ashes as an alternative construction material. The results of the identified feasible urban industrial symbioses at a regional and temporal scale are presented in Section 3. Section 4 discusses the implications of circular economy targets on the construction and energy sectors, as well provides recommendations for fostering the implementation of U-IS and discusses the limitations of the model. Finally, Section 5 concludes the paper.

2. Methods

The following methodology has been applied to identify the temporal and spatial potential for urban-industrial symbiosis in terms of recycling waste incineration ashes in the built environment, with the Netherlands serving as a case study. First, temporal scenarios were defined to assess the impacts of CE policies on the supply of MSW for incineration, and consequently the generation of ash, as well as on the changing demand for construction materials. Next, an optimisation model was applied to evaluate the most feasible U-IS. Building on a hybrid approach that integrates geospatial analysis with LCA and linear optimisation modelling (Komkova and Habert, 2023a, 2023b), geospatial analysis was used to identify the shortest transportation distances between cities and waste incineration plants. The analysis was performed using origin-destination matrices applied on roads layer in QGIS (QGIS Development Team, 2020). Subsequently, the liner optimisation model was set up in GAMS software (Bussieck and Meeraus, 2004), to estimate optimal supply chain networks between cities and incinerators for MSW supply for incineration plants, as well as between incinerators and cities for ash supply to be recycled in construction materials. The aim was to identify cities and incinerators that hold symbiotic relationships in terms of both MSW supply and utilization of ashes in the urban built environment.

## Page 3

2.1. Temporal scenarios

In order to assess the long-term feasibility of such urban–industrial symbiosis, the analysis was performed for two scenarios (Table 1). The baseline scenario (S<sub>B</sub>) considers the current waste incineration practices, along with current demand for traditional construction material, more specifically Portland cement.

Within the alternative scenario (S<sub>A</sub>), population growth, municipal solid waste generation, and cement consumption per capita are projected up to year 2050, using linear extrapolation trends. Stated policy targets for year 2050, related to recycling, incineration, and waste landfilling are also examined to reflect future waste treatment practices and to project the volume of waste to be incinerated.

While population in the Netherlands is expected to grow by 9.3% by year 2050 in comparison to 2024 (CBS, 2023) (Fig. A.1 in Appendix), the MSW generation per capita is expected to decrease by almost 29%, based on the linear projection (Fig. A.2). Furthermore, the alternative scenario assumes that MSW 75% recycling rate is achieved, and with 0% of waste landfilling, 25% of waste will be incinerated. Moreover, based on linear projections, total cement consumption is modeled to decrease by nearly 31% by the year 2050, reflecting the total demand for conventional construction materials (Fig. A.3).

This study examines the application of municipal solid waste bottom ash in cement-based construction materials. Li et al. (2012) reported that at a 50% replacement level, blended cement achieved a compressive strength of 29.2 MPa at 28 days, whereas Yang et al. (2018) found that composite cement with 50 wt% BA reached only around 15 MPa. A recent review by Chen et al. (2025) highlighted that many experimental studies have used no more than 30 wt% as cement replacement, as with increasing replacement levels, the compressive strength has been decreasing. However, Carsana et al. (2016) showed that the pretreatment of MSW BA, for example by wet-grinding can increase its reactivity and improve compressive strength compared to Portland cement concrete. According to the European standard EN 197-5:2021, CEM II/C-M Portland composite cement can contain up to 50% supplementary cementitious materials (CEN, 2021), thus the present study assumes that MSW BAs has the potential to be used as a 50 wt% cement replacement in construction materials.

Incineration 1 tonne of municipal solid waste generates between 150 and 250 kg of bottom ash (Al-Ghouti et al., 2021; Brunner and Rechberger, 2015; Phua et al., 2019). Thus, in this study we assumed that on average bottom ash accounts for 20 wt% of input waste mass.

2.2. Optimization model

A linear optimization model was developed to estimate the optimal distribution of waste from cities to incinerators, and the subsequent distribution of ashes from incineration plants to cities, in order to fulfill the urban demand for alternative construction materials to the best possible extent.

The optimization model was defined in two steps. The first step examined supply of MSW for incineration. The objectives are to minimise emissions E and costs C of transportation of MSW from cities to incinerators (Eq. 1-2), where qw is quantity of waste transported between city i and incinerator j and d are transportation distances. The emission factor f<sub>i</sub> for transportation by truck is equal to 0.188 kg CO<sub>2</sub> eq. per tonne.km (Valsasina, 2024), as obtained from the Ecoinvent v 3.11 database, using the IPCC2021 impact assessment method (Wernet et al., 2016). The cost factor c<sub>i</sub> for transportation is equal to 0.122 EUR per tonne.km (van der Meulen et al., 2023). This study assumes that both MSW and ashes are transported by truck with a gross vehicle weight of 16-32 t and Euro VI emissions class, therefore, identical emission and cost factors are applied to the transportation of both types of materials.

The objective functions are subject to two constraints. The MSW generated by the city is supplied to incinerators, where a<sub>i</sub> is total MSW volume generated by the city per year and d is parameter representing share of waste that is being sent for incineration (Eq. 3). In the absence of detailed waste management data for each individual city, this study assumes that in the baseline scenario, d is fixed for every city at 0.41, reflecting that currently 41% of generated MSW is incinerated in the Netherlands (Table 1). Within the alternative scenario, it is assumed that 25% of waste will be incinerated in year 2050, therefore d is equal to 0.25.

The quantity of distributed waste shall not exceed the annual incineration capacity of waste-to-energy (WtE) plants b<sub>j</sub> (Eq. 4). In this study, the annual incineration capacity of existing plants is assumed to remain stable until the year 2050, with the current capacity of individual plants reported by Rijkswaterstaat (2024).

$$\text{min}E = \sum_i \sum_j d_{ij} * qw_{ij} * f_i$$  \hspace{1cm} (1)

$$\text{min}C = \sum_i \sum_j d_{ij} * qw_{ij} * c_t$$  \hspace{1cm} (2)

$$s.t. \sum_j qw_{ij} = a_i * d$$  \hspace{1cm} (3)

$$\sum_i qw_{ij} \leq b_j$$  \hspace{1cm} (4)

The second step focused on determining the optimal supply chain for distributing generated ashes back to cities for use in alternative construction materials. The objective functions aim to minimise emissions and costs associated with transportation of ashes generated by incinerators back to cities, where qa is quantity of ashes (Eq. 5-6).

$$\text{min}E = \sum_i \sum_j d_{ij} * qa_{ij} * f_i$$  \hspace{1cm} (5)

$$\text{min}C = \sum_i \sum_j d_{ij} * qa_{ij} * c_t$$  \hspace{1cm} (6)

$$s.t. \sum_j qa_{ij} = qw_j * r$$  \hspace{1cm} (7)

$$\sum_j qa_{ij} \leq c_i * n$$  \hspace{1cm} (8)

The constraints presented in Eq. 7-8, regulate the supply of ashes from incinerators and demand for ashes at cities. The ashes generated by incineration plant shall be distributed to the cities, where total amount of ashes depends on the amount of waste incinerated qw<sub>j</sub> and parameter r, which represents weight ratio of ashes relative to input waste. In this model, r is equal to 0.2, meaning that nearly 20% by weight or 200 kg of bottom ashes are produced from incineration of 1 tonne of MSW (Table 1). The ashes supplied from incinerators to city i shall to the best possible extent meet demand for construction materials at this city. The

## Page 4

demand for alternative construction materials depends on cement consumption \(c_i\), where ashes can potentially substitute cement by factor \(n\), with \(n\) is equal to 0.5 in this model (Eq. 8).

3. Results

The Netherlands has 12 incineration plants, with a total maximum incineration capacity of 8.2 Mt; in 2022, nearly 7.4 Mt of waste were incinerated (Rijkswaterstaat, 2024). Overall, nearly 1.5 million tonnes of ashes are generated as a residue of waste incineration in the Netherlands, with 0.7 Mt of bottom ashes produced from the incineration of municipal solid waste.

At the same time, nearly 4 million tonnes of cement are currently consumed in the Netherlands (Fig. 1). Currently, country heavily depends on cement imports and due to the absence of clinker production plants, domestic production primarily focuses on clinker grinding and the production of Portland cement (CEM I), and blast furnace cement (CEM III), and considering net imports nearly 1.7 million tonnes of Portland cement were consumed in the Netherlands in 2019 (Xavier and Oliveira, 2021).

Within this study were examined 35 biggest cities by population in the Netherlands (Fig. A.4. in the Appendix). The cumulative population residing in these cities constitutes 40% of the total population of the Netherlands in 2024. As illustrated in Fig. 1, in total, more than 1.3 Mt of municipal solid waste generated by this urban population has been sent for incineration, with the remaining capacity of incinerators filled by MSW generated by the rest of population (RoP), and other types of waste including industrial waste, imported waste, etc. As result, nearly 0.3 Mt of MSW bottom ashes were generated from MSW supplied from examined 35 cities.

Projected demographic growth in the Netherlands indicates a 9.7% increase in population by 2050 (Fig. A.1). At the same time, estimated per capita waste generation, and cement consumption are anticipated to decline. With a 75% MSW recycling rate achieved, the remaining MSW (1.65 million tonnes) produced in the whole Netherlands are expected to continue being incinerated, generating 0.33 million tonnes of ash. It is estimated that the examined 35 cities will generate nearly 0.66 million tonnes of MSW for incineration, resulting in 0.13 million tonnes of MSW bottom ashes. Thus, the amount of ashes is expected to decrease by 52%, while the total cement demand of the examined cities is projected to decrease by 31% by 2050 compared to 2024, reaching 1 Mt (Fig. 1).

In 2024, the quantities of MSW bottom ashes were sufficient to potentially substitute nearly 38% of total Portland cement demand. Considering the 35 examined cities, with 50% replacement ratio, the generated ashes could potentially fully meet cement demand in these cities. However, under decreasing cement demand and the implementation of circular economy policies, ashes from the 35 cities are projected to meet only 27% of cement demand, and with a 50% replacement ratio, only 53% of the demand for supplementary cementitious materials could be covered. It is therefore crucial to assess the spatial distribution of ashes across cities to effectively implement urban–industrial symbiosis over time.

Within the urban-industrial symbiosis framework, the supply of waste from cities to incinerators and the subsequent distribution of ashes back to these cities for use in alternative construction materials are examined. The optimisation model has been applied to identify optimal supply chain networks, minimising emissions and costs of transportation (Fig. A.5 in the Appendix).

As a first step, LP model has been applied to identify the distribution of waste from individual cities to incinerators. In total, nearly 1.38 Mt of MSW has been supplied by examined cities for incineration in year 2024. As illustrated in Fig. 2 based on model results, only three plants received total MSW for incineration solely from the examined cities, with other WtE plants incinerate higher share from the rest of population (RoP) and other sources of waste. The supply chains of waste to incinerators are illustrated in Fig. 3.

In the next step, the optimization model was used to determine the optimal distribution of ashes to the cities, considering the demand of Portland cement as a construction material, where ashes can replace up to 50 wt%. For year 2024 it has been assumed that all ashes generated from total MSW waste incinerated at each WtE plan (from 35 cities + RoP) are available for use in construction materials and therefore can be distributed to the examined cities. The total supply of ashes exceeds the demand in the examined cities. It has been estimated that in total 0.67 million tonnes of MSW BAS were generated in the Netherlands in year 2024, and with maximum 50 wt% replacement ratio of PC demand, only 54% of generated ashes, or 0.36 Mt could have been consumed by examined cities. This implies that the ashes will fully meet the demand for construction materials in these cities with the remaining MSW BAS can be further used to meet demand for construction materials of RoP, as well as can be imported. However, in order to meet demand for alternative cement, some cities will receive ashes from the WtE plants that they have not supplied waste to, for example, the cities of 's-Hertogenbosch and Eindhoven, as illustrated by the open loops in Fig. 3.

The optimization model has been further applied to identify optimal supply chains between analysed cities and incinerators for waste and ashes in year 2050, with associated emissions and costs are showed in (Fig. A.5 in the Appendix). While city population will grow, the

## Page 5

implementation of CE recycling targets implies that more waste will be recycled and less waste will be sent to incinerators. As a result, the capacity needs of existing incineration plants for MSW are decreasing significantly. Furthermore, considering demand for ashes as cement replacement, where BAs can substitute 50 wt\%, not all cities will be able to meet their demand for alternative construction materials with BAs alone. While 20 cities will receive ashes to meet between 20\% and 100\% of estimated demand for SCMs, 15 cities will have zero ash supply in year 2050 and therefore will continue to consume Portland cement (Fig. 4).

Fig. 5 illustrates waste and ash quantities distributed between cities and incinerators in year 2024 and 2050. Here, only 16 cities are closing the same loop both in year 2024 and in year 2050, in terms of waste supply for incineration and meeting their demand for alternative construction materials with ashes from the same incineration plants, where ashes acting as SCMs can substitute between 25\% and 50\% of Portland cement demand, showing the potential for long-term industrial metabolism. While the biggest cities, Amsterdam and Rotterdam will be able to fully meet demand for alternative SCMs both in 2024 and in 2050, several smaller cities, for example Alkmaar and Leeuwarden will be able to meet only 54\% of the demand for SCMs, which corresponds to 27 wt\% of their Portland cement demand being substituted in year 2050.

4. Discussion

While MSW incineration with energy recovery offers advantages

## Page 6

Fig. 4. Supply of MSW bottom ashes to the cities, meeting demand for conventional CEM I in year 2050.

Fig. 5. Quantities of waste flowing from cities to incinerators and quantities of ashes returning from incinerators to cities, in 2024 and 2050.

## Page 7

over landfilling, it presents a complex relationship with the objectives of a circular economy. Ashes can be considered as one of the co-solutions to decarbonize the cement sector, where they can be used as supplementary cementitious materials. Nevertheless, with increasing MSW reuse and recycling, the availability of waste for incineration may decline, thereby reducing ash generation. However, as examined in this study, even with increasing national recycling targets in the Netherlands, with population growth, residual waste suitable for incineration will still be present in the future, although in reduced quantities. Furthermore, while per capita cement consumption is modelled to decrease, there will still be substantial demand for Portland cement in year 2050, which can be decarbonized through urban-industrial symbiosis.

Furthermore, CE objectives may conflict with energy policies that rely on energy recovery from MSW. Currently, energy generated from all waste sources, including industrial waste, municipal solid waste, and non-renewable waste, accounted for approximately 2.4% of the total energy supply in Europe (IEA, 2025a). It has to be noted that calorific value of MSW is nearly three times lower than calorific value of coal, with MSW energy content of 8–12 MJ/kg (IEA Bioenergy, 2003). In the Netherlands, nearly 36,132 TJ were generated from incineration of renewable fraction of MSW (CBS, 2024b) and 29,839 TJ from the incineration of non-renewable fraction of MSW in year 2020 (Eurostat, 2025c) (Fig. 6.A in Appendix). Together, current energy recovery from MSW constitutes only 6% of the total domestic energy production in the Netherlands.

The estimated energy supply from both renewable and non-renewable parts of MSW will decrease over time, reaching 23,324 TJ and 26,935 TJ, respectively, in the year 2040. These projections are based on a business-as-usual policy scenario, as defined by IEA (IEA, 2023), which includes only government policies that have already been adopted. Fig. 6.A in Appendix further illustrates the comparison of the business-as-usual scenario with the stated policy-based forecast that accounts for planned policy implementations. Under stated policy scenario, the total amount of MSW-based energy generated is expected to reach 60,000 TJ by 2040, which would account only for 4% of total energy production, as the Netherlands aims to reduce use of gas and oil by primarily increasing their wind power, including offshore wind.

Thus, the Netherlands does not rely on MSW-based energy for the future, which might be different case for other countries in Europe, for example Denmark relies on MSW incineration for central heating, and energy from MSW incineration constitutes 24% of the total energy consumption (IEA, 2025b).

While previous increasing research has focused on optimizing networks between actors within eco-industrial parks or at the regional level (Barrau et al., 2024; Dong et al., 2022), this study proposes a methodology that combines geospatial analysis with optimisation model to assess the potential of urban–industrial symbiosis in closing the loop over time. The approach identifies cities that can close their own loops by considering changes in waste production patterns and future building stock demands. The findings show that although the capacity of existing plants may become excessive in the future, waste incineration will still be required. Among the 35 cities examined, 16 are estimated to close such loops, matching waste supply with the consumption of ashes for construction materials, both in 2024 and in 2050. This indicates that feasible urban–industrial symbioses can be established across both time and space.

To promote the implementation of circular economy driven urban-industrial symbiosis at the regional level, governments can employ top-down policy instruments such as subsidies or tax incentives (Arsova et al., 2022). At the same time, as noted by Turken and Geda (2020), successful industrial symbiosis is associated with stakeholder cooperation and coordination of actions along supply chains (Turken and Geda, 2020). However, as highlighted by Callisto Friant et al. (2023), while national authorities stipulate CE transition, the engagement of cities is still rather limited (Calisto Friant et al., 2023). To advance urban-industrial symbiosis, cities should act as policymakers, for instance by using green public procurement tools to foster demand for waste-based construction materials. Previous studies shown that one of the barriers in upscaling urban-industrial symbiosis in waste recycling into construction materials is low public acceptance, of “waste-based” labelled construction materials (Komkova et al., 2025a). Cities can address this barrier by raising public awareness (Bostanci et al., 2024) and educating citizens on how closing their own loops through residual MSW recycling and valorisation can contribute to producing construction materials for their urban environments.

Therefore, the current study proposes methodology to support policymakers at city and regional levels in identifying potentially feasible urban-industrial symbiosis initiatives that can be sustained over time (e.g. in year 2024 and in 2050), where targeted incentives can be further employed to foster collaborations between the actors, including cities and industries. While in this study the optimisation model was applied to assess the utilization of ashes as SCMs, it can also be adapted for alternative construction material mixes, for instance, the application of ash as co-precursor in AAM binders with up to 60 wt% replacement of blast furnace slag (Huang et al., 2018), or with 30% clay replacement in clay bricks production (Adediran et al., 2025). Such application requires further investigation of clay brick demand at the urban scale in the Netherlands. From a CO₂-reduction perspective, the application of ashes as SCMs or in AAMs offers higher potential for decarbonizing the cement and concrete industry, since cement binder replacement avoids emissions associated with clinker production (Habert et al., 2020). While the applied methodology can be used to identify potential urban-industrial symbioses, the optimization model does not account for technical constraints, such as variability in chemical composition of ashes, posing difficulties for standardisation. While previous studies have shown that using ashes as SCMs results in leaching levels below regulatory thresholds in several European countries (Chen et al., 2025), including the Netherlands, they also highlight the need for further research on heavy metal immobilization at replacement levels above 30%.

Another limitation of the model is that waste generation and demand for construction materials has been estimated using linear projections, primarily due to data availability constraints. While this study uses national data, the incorporation of city-specific data would enhance the robustness of the results. Nonetheless, the estimated reduction of 23% in cement demand in Netherlands by 2050 as quantified in the current study is consistent with the estimates reported by cement industry of 23% reduction in cement demand in western Europe under business as usual scenario (World Cement Association, 2024). Future research shall also focus on exploring the multi-sectoral benefits of urban waste recycling. For instance, the significant potential for sharing costs and benefits within urban-industrial symbiosis could extend beyond cities and the energy and construction sectors, including areas such as critical raw material recovery and agriculture. For example, the recovery of phosphorus from urban sewage sludge incineration ashes could reduce dependency on imported fertilizers, particularly in light of the current vulnerabilities in international supply chains.

5. Conclusions

The study proposes a methodology that combines geospatial analysis with an optimisation model to identify potential urban-industrial symbioses that are feasible over time and space. Examining 35 biggest cities in the Netherlands by population, the results show that in year 2024, recycling ashes from incineration of municipal solid waste into construction materials can potentially meet the urban building stock’s demand for alternative low-carbon cement. However, despite of population growth, with projected decline in per capita MSW generation, and the achievement of national CE targets for 75% waste recycling, the current capacity of existing incineration plants will become excessive in year 2050. Nonetheless, 16 cities will be able to close the loop in terms of supply of waste for incineration and consumption of ash-based construction materials. These cities can lead the implementation

## Page 8

of sustainable construction materials, demonstrating to residents how waste generated by urban populations can be reintegrated into the urban built environment in a form of sustainable construction materials. However, stronger engagement from all stakeholders along the urban-industrial symbiosis value chain is needed in order to implement and maintain it in practice. Applied methodology can further be developed in a broader regional context, examining transboundary and multisectoral urban industrial symbioses.

**CRediT authorship contribution statement**

Anastasija Komkova: Writing – review & editing, Writing – original draft, Visualization, Methodology, Investigation, Formal analysis, Conceptualization. Angelica Franzoni: Investigation. Guillaume

**Haber:** Writing – review & editing, Methodology, Conceptualization.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Acknowledgments**

This work was supported by the European Union’s Horizon Europe research and innovation programme under grant agreement No. 101058162 AshCycle.

**Appendix**

Fig. A.1. Population growth in the Netherlands including 95% confidence interval. Data sources: (CBS, 2024a, 2023).

Fig. A.2. Waste generation per capita. Linear projection based on data from Eurostat database (Eurostat, 2025a).

## Page 9

Fig. A.3. Projected domestic consumption of cement in the Netherlands. Imports and exports of Portland cement (PC) are estimated based on data from Eurostat statistics database (Eurostat, 2025b). PC domestic production are estimated from (Idoine et al., 2024). Share of PC and CEM III in domestic production are estimated from (Xavier and Oliveira, 2021).

Fig. A.4. Population distribution in examined cities in 2024 (CBS, 2024c) and in 2050, based on projected population growth from (CBS, 2023).

Fig. A.5. Environmental impacts and costs associated with optimised scenarios in the year 2024 and 2050, for total quantities of waste and ashes distributed between the examined 35 cities and WtE plants in the Netherlands.

## Page 10

### Data availability

Data will be made available on request.

### References

Adediran, A., Kikky, S.M., Adhikary, S.K., Ducman, V., Perumal, P., 2025. Upcycling municipal solid waste incineration bottom ash in clay-bonded bricks. Ceram. Int. 51, 8941–8954. https://doi.org/10.1016/J.CERAMINT.2024.12.324.

Al-Ghouti, M.A., Khan, M., Nasser, M.S., Al-Saad, K., Heng, O.E., 2021. Recent advances and applications of municipal solid wastes bottom and fly ashes: insights into sustainable management and conservation of resources. Environ. Technol. Innov. 21, 101267. https://doi.org/10.1016/J.ETI.2020.101267.

Arsova, S., Genovese, A., Ketikidis, P.H., 2022. Implementing circular economy in a regional context: a systematic literature review and a research agenda. J. Clean. Prod. 368, 133117. https://doi.org/10.1016/J.JCLPRO.2022.133117.

Baldassarre, B., Schepers, M., Bocken, N., Cuppen, E., Korevaar, G., Calabretta, G., 2019. Industrial Symbiosis: towards a design process for eco-industrial clusters by integrating circular Economy and Industrial Ecology perspectives. J. Clean. Prod. 216, 446–460. https://doi.org/10.1016/J.JCLPRO.2019.01.091.

Barbhuiya, S., Kanavaris, F., Das, B.B., Idrees, M., 2024. Decarbonising cement and concrete production: strategies, challenges and pathways for sustainable development. J. Build. Eng. 86, 108861. https://doi.org/10.1016/J.JOBE.2024.108861.

Barrau, E., Tanguy, A., Glaus, M., 2024. Closing the loop: structural, environmental and regional assessments of industrial symbiosis. Sustain. Prod. Consum. 50, 87–97. https://doi.org/10.1016/j.spc.2024.07.015.

Beyond Fossil Fuels, 2024. Europe's coal exit - overview of national coal phase out commitments [WWW Document]. URL. https://beyondfossilfuels.org/europe's-coal-exit/, accessed 4.3.25.

Boom Cárcamo, E.A., Penabaena-Niebles, R., 2022. Opportunities and challenges for the waste management in emerging and frontier countries through industrial symbiosis. J. Clean. Prod. 363, 132607. https://doi.org/10.1016/J.JCLPRO.2022.132607.

Bostanci, H.B., Tanyer, A.M., Habert, G., 2024. A multi-stakeholder engagement framework for material-building-city synergy through circular transformation. Sustain. Cities Soc 116, 105892. https://doi.org/10.1016/J.SCS.2024.105892.

Brunner, P.H., Rechberger, H., 2015. Waste to energy – key element for sustainable waste management. Waste. Manag 37, 3–12. https://doi.org/10.1016/J.WASMAN.2014.02.003.

Bussieck, M.R., Meeraus, A., 2004. General algebraic modeling System (GAMS). pp. 137–157. https://doi.org/10.1007/978-1-4613-0215-5_8.

Calisto Friant, M., Reid, K., Boesler, P., Vermeulen, W.J.V., Salomone, R., 2023. Sustainable circular cities? Analysing urban circular economy policies in Amsterdam, Glasgow, and Copenhagen. Local. Environ 28, 1331–1369. https://doi.org/10.1080/13549839.2023.2206643.

Carsana, M., Gastaldi, M., Lollini, F., Redaelli, E., Bertolini, L., 2016. Improving durability of reinforced concrete structures by recycling wet-ground MSWI bottom ash. Mater. Corros. 67, 573–582. https://doi.org/10.1002/MACO.201608881.

CBS, 2024a. StatLine - population; key figures [WWW Document]. URL. https://opendatac.obs.nl/statline/#/CBS/en/dataset/85496ENG/table?ts=1726669594125, accessed 4.1.25.

CBS, 2024b. StatLine - energy balance sheet; supply, transformation and consumption [WWW Document]. URL. https://opendata.cbs.nl/#/CBS/en/dataset/83140ENG/table?ts=1721908618239, accessed 2.26.25.

CBS, 2024c. StatLine - households; persons by sex, age and region, 1 January [WWW Document]. URL. https://opendata.cbs.nl/statline/#/CBS/nl/dataset/71488ned/table?dl=6DEF2, accessed 4.1.25.

CBS, 2023. Population forecast; key figures, 2023-2070 [WWW Document]. URL. https://www.cbs.nl/nl-nl/cijfers/detail/85742NED, accessed 4.1.25.

CEMBUREAU. From Ambition to Deployment - the Road Travelled, Pathways and Levers To Scale Up Our Net Zero Ambition. https://cembureau.eu/media/ulxj5lyh/cembureau-net-zero-roadmap.pdf.

CEN, 2021. EN 197-5:2021. Cement - Part 5: Portland-composite cement CEM II/C-M and Composite cement CEM VI.

Chen, B., Perumal, P., Aghabeyk, F., Adediran, A., Illikainen, M., Ye, G., 2024. Advances in using municipal solid waste incineration (MSWI) bottom ash as precursor for alkali-activated materials: a critical review. Resour. Conserv. Recycl. 204, 107516. https://doi.org/10.1016/J.RESCONREC.2024.107516.

Chen, B., Perumal, P., Illikainen, M., Ye, G., 2023. A review on the utilization of municipal solid waste incineration (MSWI) bottom ash as a mineral resource for construction materials. J. Build. Eng. 71, 106386. https://doi.org/10.1016/J.JOBE.2023.106386.

Chen, B., Perumal, P., Liu, C., Chen, Y., Chang, C., Pavlin, M., Kvočka, D., Ducman, V., Luukkonen, T., Illikainen, M., Ye, G., 2025. Municipal solid waste incineration (MSWI) bottom ash-blended cementitious materials: performance, challenges, and potential solutions. Crit. Rev. Environ. Sci. Technol. 1–28. https://doi.org/10.1080/10643389.2025.2548287.

Cho, B.H., Nam, B.H., An, J., Youn, H., 2020. Municipal solid waste incineration (MSWI) ashes as construction materials-a review. Materials (Basel) 13, 3143. https://doi.org/10.3390/ma13143143.

Demartini, M., Tonelli, F., Govindan, K., 2022. An investigation into modelling approaches for industrial symbiosis: a literature review and research agenda. Clean. Logist. Supply. Chain 3, 100020. https://doi.org/10.1016/J.CLSCN.2021.100020.

Dong, L., Taka, G.N., Lee, D., Park, Y., Park, H.S., 2022. Tracking industrial symbiosis performance with ecological network approach integrating economic and environmental benefits analysis. Resour. Conserv. Recycl. 185, 106454. https://doi.org/10.1016/J.RESCONREC.2022.106454.

Ellen MacArthur Foundation, 2013. Towards the Circular Economy: Economic and business rationale for an accelerated transition.

European Commission, 2018. Landfill Directive - Directive (EU) 2018/850 | Circular Cities and Regions Initiative [WWW Document]. URL. https://circular-cities-and-regions.ec.europa.eu/support-materials/eu-regulations-legislation/landfill-directive-ecutive-eu-2018850, accessed 2.26.25.

European Commission, 2008. Waste Framework Directive [WWW Document]. URL. https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02008L0098-20240218, accessed 2.26.25.

Eurostat, 2025a. Municipal waste by waste management operations [WWW Document]. Data. Brows. https://doi.org/10.2908/EN

## Page 11

A. Komkova et al.

