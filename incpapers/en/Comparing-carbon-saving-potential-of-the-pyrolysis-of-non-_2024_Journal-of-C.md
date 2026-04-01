## Page 1

Journal of Cleaner Production

Contents lists available at ScienceDirect

Journal of Cleaner Production

journal homepage: www.elsevier.com/locate/jclepro

Comparing carbon-saving potential of the pyrolysis of non-recycled municipal plastic waste: Influences of system scales and end products

Bauyrzhan Biakhmetov<sup>a,d</sup>, Yue Li<sup>b</sup>, Qunshan Zhao<sup>b</sup>, Yong Sik Ok<sup>c</sup>, Abay Dostiyarov<sup>d</sup>, Young-Kwon Park<sup>e</sup>, David Flynn<sup>a</sup>, Siming You<sup>a,*</sup>

<sup>a</sup> James Watt School of Engineering, University of Glasgow, Glasgow, G12 8QQ, United Kingdom
<sup>b</sup> Urban Big Data Centre, School of Social & Political Sciences, University of Glasgow, Glasgow, G12 8RZ, United Kingdom
<sup>c</sup> Korea Biotech Research Centre, APRU Sustainable Waste Management Program & Division of Environmental Science and Ecological Engineering, Korea University, Seoul, 02841, South Korea
<sup>d</sup> Saken Seifullin Kazakh Agrotechnical University, Astana, 010011, Kazakhstan
<sup>e</sup> School of Environmental Engineering, University of Seoul, Seoul, 02504, South Korea

A R T I C L E I N F O

Handling Editor: Jing Meng

Keywords:
Catalysts
Climate change
Sustainable waste management
Hydrogen
Diesel
Net zero
Carbon neutrality

A B S T R A C T

Pyrolysis of non-recycled municipal plastic waste has the potential to mitigate the plastic waste crisis and to produce transport fuels (diesel or hydrogen), as compared with the conventional methods such as incineration or landfilling that have potential adverse environmental consequences. Transport fuel production from non-recycled municipal plastic waste contributes to the transition to more sustainable waste management. However, little is known about the influences of system scales and end product selection on the carbon footprints of the plastic waste treatment. Here, we applied the approach of life cycle assessment to compare the carbon-saving potential of centralized, large-scale and decentralized, small-scale pyrolysis systems producing diesel and hydrogen in the United Kingdom. It is shown that centralized systems had a lower global warming potential results than decentralized systems despite their greater transportation distances. The global warming potentials of diesel production for centralized and decentralized systems were 801 and 1345 kg CO₂-eq. per tonne of non-recycled municipal plastic waste, respectively, whilst hydrogen production had much higher global warming potentials which are 7110 and 7990 kg CO₂-eq per tonne of non-recycled municipal plastic waste, respectively. In hydrogen-producing systems, crude carbon nanotubes are also produced, and the purification process of carbon nanotubes requires significant material resource (hydrochloric acid and deionized water) inputs, resulting in high Scope 2 and 3 emissions. Also, it is worth noting that the global warming potential related to the Scope 1 emissions for the diesel-producing systems exceeds 80%, whereas the hydrogen-producing systems yield opposite results. The end use of diesel produced has a greater carbon footprint than the end use of hydrogen. The carbon saving from the displacement of fossil hydrogen was two times higher than that from diesel displacement. Decentralized, small-scale hydrogen production from plastic waste had the highest global warming potential among all as the conversion process of municipal plastic waste to hydrogen and carbon nanotubes for small-scale systems is more energy and resource intensive. Sensitivity analysis showed that various factors, such as feedstock composition and the heating energy consumption in the conversion process, had less influence on the global warming potential of centralized systems as compared to decentralized systems.

1. Introduction

1.1. Two birds with one stone: sustainable post-use of non-recycled MPW and decarbonization of the transport sector

One of the biggest global environmental challenges humankind faces is plastic pollution. To promote the transition from a linear economy to a circular economy and minimize plastic pollution, municipal plastic waste (MPW) needs to be recycled (Biakhmetov et al., 2022; Praveenkumar et al., 2024). Various initiatives and programs have been developed worldwide to improve plastics circularity. For example, 1000 organizations producing more than 20% of global packaging plastic worked together to boost recycling rate (Biakhmetov et al., 2023; Ellen

* Corresponding author.
E-mail address: Siming.You@glasgow.ac.uk (S. You).

https://doi.org/10.1016/j.jclepro.2024.143140
Received 14 November 2023; Received in revised form 22 March 2024; Accepted 11 July 2024
Available online 14 July 2024
0959-6526/© 2024 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

List of abbreviations

| List of abbreviations | Description |
|------------------------|-------------|
| EU European Union | Greenhouse gases |
| GHG Greenhouse gases | Global Warming Potential |
| GWP Global Warming Potential | Functional Unit |
| FU Functional Unit | Life Cycle Assessment |
| LCA Life Cycle Assessment | Municipal Plastic Waste |
| MPW Municipal Plastic Waste | Municipal Solid Waste |
| MSW Municipal Solid Waste | Polyethylene Terephthalate |
| PtD Plastic-to-Diesel | Plastic-to-Energy |
| PtE Plastic-to-Energy | Plastic-to-Hydrogen |
| PtH Plastic-to-Hydrogen | Pressure Swing Adsorption |
| PSA Pressure Swing Adsorption | Polyvinyl Chloride |

MacArthur Foundation, 2020, 2023). EU has an ambition to achieve 55% plastic packaging recycling by 2030, while significant changes in MPW collection and sorting practices, plastic product design, and market-level interventions are necessary to achieve this goal (Antonopoulos et al., 2021).

Mechanical recycling dominates in MPW management in the EU (Lase et al., 2023). However, mechanical recycling is not applicable to all kinds of MPW and there are still significant amounts of MPW that cannot be mechanically recycled or, indeed, do not even undergo recycling at all. For example, in the UK, Municipal Solid Waste (MSW) is typically transported to Material Recovery Facilities to be sorted by waste fraction types. PET and HDPE bottles are easily separated and mechanically recycled. However, other MPW containing recyclable plastics is mainly sorted to make plastic bales, as it cannot be further separated to the required purity for mechanical recycling (Burgess et al., 2021). Non-recycled plastic waste is usually dumped in landfill or incinerated, both of which generate a high carbon footprint (Eriksson and Finnveden, 2009). Hence, we need to explore the use of alternative technologies to lower the carbon footprint of non-recycled MPW management.

One of the waste management methods that is considered more sustainable than landfill or incineration is the production of diesel from non-recycled MPW. To explore alternative pathways for non-recycled MPW management, it is important to adopt a case study approach to assess its real-world relevance and conduct in-depth analysis. For example, it allows to frame the context to scope 1–3 emissions pathways to obtain more accurate and inclusive results. For this study, Glasgow, one of the largest cities in UK and the largest city in Scotland, is chosen as the case study city.

Diesel shortages and soaring prices are amongst the major challenges experienced by many countries due to unstable geopolitical situations worldwide (Millard, 2022). In 2019, 3,216,360 tonnes of oil equivalent energy were consumed by the transport sector (Department for Business, 2021), with around 60% in the form of diesel in Scotland (Haig et al., 2018). INEOS in Grangemouth is the only crude oil refinery plant in Scotland, and it only serves a quarter of Scotland’s road transport fuel demands (Haig et al., 2018); with the majority of fuel used in the transport sector being imported. It is worth noting that the majority of north-western Europe’s oil refineries are configured to produce petrol rather than diesel, which further negatively affects Scotland’s transport fuel security. Diesel production from non-recycled MPW could have a positive influence on Scotland’s overall energy security and relieve its dependence on the import of diesel, whilst at the same time allowing a shift towards more sustainable MPW management.

Hydrogen can also be recovered from non-recycled MPW, which has the potential to contribute to Scotland’s ambitious plan for a future hydrogen economy. The transport sector was the biggest emitter of greenhouse gases (GHG) in Scotland, with a net emission of 9.5 MtCO₂eq in 2018 (Scottish Government, 2022). As an overall strategy to reach the zero-emission target in the transport sector, the UK and Scottish Governments have decided to ban fossil fuel car sales by 2030 and 2032, respectively (Agency, 2019; UK, 2020). This means that non-fossil fuel vehicles working on electricity and hydrogen will play a greater role (Haugen et al., 2022; Manigandan et al., 2023). While electric vehicles are poised to continue dominating the market over hydrogen fuel cell vehicles, it is beneficial to broaden consumer choice in the proliferation of low GHG emission vehicles (Kim et al., 2020). Additionally, despite one of the main advantages of electric vehicles being their relatively higher energy efficiency in fuelling or a more established charging infrastructure, hydrogen fuel cell technologies applied in heavy-duty vehicles such as buses and trucks have the potential to compete with heavy-duty electric vehicles due to specific economic and mileage advantages. For instance, it was reported that a hydrogen fuel cell truck costed around $135,503–249,900, whereas an electric truck costed $164,641–585,000 (Cunanan et al., 2021). A full electric battery is enough for driving 62–500 miles, while 660–1104 miles can be fulfilled by a hydrogen fuel cell truck. Moreover, a hydrogen fuel cell truck has a lighter energy storage system than an electric truck, and thus potentially has a larger cargo weight.

Glasgow has already taken action to increase the number of low emissions vehicles, particularly those powered by hydrogen fuel cells. Twenty waste collection and transportation lorries fuelled by hydrogen are planned to be delivered to the Glasgow City Council (Glasgow City Council, 2021). Transport Scotland has provided funding of £805,000 to convert 23 winter gritters working on diesel to dual fuel hydrogen (Glasgow City Council, 2019). The Glasgow City Council has an ambitious plan to make all of its cars emission-free by the end of 2029 (Glasgow City Council, 2019). It is expected that the demand for hydrogen fuel in the transport sector in Glasgow, and Scotland and UK in general, will increase significantly, so that any shortage in hydrogen supply should be prevented so as not to affect the operational costs of hydrogen fuel cell vehicles. Hydrogen is typically produced from natural gas, which is characterised by a greater carbon footprint (Williams, 2020). The UK government has aimed to produce 10 GW of hydrogen annually from fossil fuel-free sources for the transportation and industrial sectors by 2030 (Department for Energy Security and Net Zero and Department for Business, 2022). The use of MPW to produce hydrogen could reduce the UK’s and Scotland’s dependence on fossil fuel resources and reduce the carbon footprint of hydrogen production and application.

1.2. Pyrolysis to generate diesel and hydrogen

There are various technologies that can be applied to treat MPW, namely pyrolysis, gasification, hydrogenation, etc. Pyrolysis has various advantages over the other technologies, one of the most important of which is its higher technology readiness level (Lee et al., 2021; Pires Costa et al., 2022; Spreafico et al., 2021; Thiounn and Smith, 2020; Vollmer et al., 2020). In a report by the United Nations Environmental Programme (2009), pyrolysis was stated to be one of the commercially available technologies enabling the conversion of plastic to energy. Moreover, catalytic pyrolysis is more tolerant to higher levels of MPW contamination than mechanical recycling (Ragaert et al., 2017). It is challenging for mechanical recycling to process mixed MPW which is less of an issue for the technology (Burgess et al., 2021). However, MPW typically contains PET and PVC, which could lead to corrosion issues and negatively impact the thermochemical conversion process, product quality, and even lead to secondary contamination if present at high levels. PET can be easily separated from other MPW fractions and then mechanically recycled, while MPW with a high PVC content can be directed to a dechlorination reactor operating at a low temperature (around 300 °C) to remove chlorine (Biakhmetov et al., 2023). MPW pyrolysis produces oil that can act as a substitute for crude oil in the

## Page 3

Table 1: Scenario description in terms of waste transportation, PTE technologies, product distribution and annual capacity.

| Scenarios | C1 | D1 | C2 | D2 |
|-----------|----|----|----|----|
| Waste transportation | MPW is collected and transported to the pyrolysis plant through the transfer station. | MPW is collected and directly transported to the local pyrolysis plant. | MPW is collected and transported to the pyrolysis plant through the transfer station. | MPW is collected and directly transported to the local pyrolysis plant. |
| PTE technologies | Pyrolysis + oil distillation | Pyrolysis + oil distillation | Two-step pyrolysis-catalytic reforming + pressure swing adsorption/oil distillation | Two-step pyrolysis-catalytic reforming + pressure swing adsorption/oil distillation |
| Products | Diesel | Diesel | Hydrogen/Carbon nanotubes/Diesel | Hydrogen/Carbon nanotubes/Diesel |
| Annual capacity | 15,500 tonnes | 3300 tonnes | 15,500 tonnes | 3300 tonnes |

* The capacity of the decentralized plants is set to be 3300 tonnes per year, which corresponds to the capacity of typical small commercial-scale pyrolysis plants, as reported by (Haig et al., 2018).

production of polymers and diesel (Biakhmetov et al., 2023; Haig et al., 2018). Further, MPW can be treated by two-stage pyrolysis-catalytic reforming process at higher temperatures (500–800°C) in the presence of metal-based catalysts to produce hydrogen-rich gas with carbon nanotubes (Acomb et al., 2016; Cai et al., 2021; Li et al., 2023). Consequently, hydrogen can be separated and used as a fuel for fuel cell electric vehicles.

In general, MPW management systems can be deployed in either centralized or decentralized modes. The main difference between the two is regarding the scale and efficiency, which affect their environmental and economic performance. Recently, the number of comparative LCA (Life Cycle Assessment) studies of centralized and decentralized systems have been increased to define their relative environmental footprints (Gupta et al., 2022; Quinteiro et al., 2020). In many cases, centralized systems are preferable due to their better economic benefits, but they can nevertheless have a worse or better environmental performance than decentralized systems depending on several factors. To the best of our knowledge, there have been limited studies on the influences of system scales and end product selection on the carbon footprints of diesel and hydrogen production from pyrolysis-based MPW treatment. The existing LCA of MPW pyrolysis and other waste management technologies focuses on large or centralized MPW. However, Pires Costa et al. (2022) mentioned in their study that large-scale centralized pyrolysis facilities should be compared with small-scale pyrolysis facilities built locally as there was still an argument as to how GHG emissions from transportation could affect the overall results. A large-scale waste pyrolysis facility is usually located some distance away from the city, and the density of plastic waste is low. In this case, the transportation of waste, pyrolysis products, and by-products for large-scale facilities may have a significant carbon footprint, as compared to small-scale facilities that can be located nearer to waste collection points.

The majority of existing studies have not considered the environmental burden of the end-of-life use of products resulting from plastic waste pyrolysis (Bora et al., 2020; Khoo, 2019). It is important to assess the quantity of products derived from plastic waste and the extent of the environmental burden/benefit that comes from using such products. Moreover, Pires Costa et al. (2022) highlighted that there were plenty of LCA studies where plastic waste pyrolysis was compared with incineration and landfill. It is well known that plastic waste pyrolysis can achieve better environmental performance than these waste management methods (Krüger et al., 2020). For instance, in the study by Haig et al. (2018), GWP of incineration of one tonne of MPW to produce electricity is around 2 tonnes of CO₂, whereas GWP of diesel production via MPW pyrolysis is less than 0.3 tonne CO₂ per tonne of MPW. However, there is a knowledge gap in comparing the various types of plastic waste pyrolysis technologies with each other (Pires Costa et al., 2022).

To address the above-mentioned knowledge gaps, the global warming potential (GWP) of centralized and decentralized MPW pyrolysis plants for producing diesel and hydrogen was compared based on their development in Glasgow, UK using the approach of LCA. In this study, the scenarios for hydrogen and diesel production from MPW were illustrated in Section 2.1. Section 2.2 primarily describes the main phases of the LCA study, following which the results are provided in Section 3.1. The results are compared with those of existing studies in Section 3.2. Finally, a sensitivity analysis was conducted to assess the influences of various factors (feedstock composition, contamination, Plastic-to-Energy (PTE) conversion factor, transportation distance, pyrolysis, ratios of pyrolysis diesel in blended fuel, etc.) on GWP in Section 3.3.

2. Methodology

2.1. Scenario description

Glasgow is the fourth largest in the UK with a population of 614,520 in 2021 (Population UK, 2023). It is also the largest city in terms of waste generation: 258,941 tonnes of MSW or 408 kg/capita/year were generated in 2021 (Scottish Environment Protection Agency, 2023). Overall, 8% of all MSW generated in Scotland is plastics, 5672 tonnes of which were recycled in Glasgow in 2021 (Scottish Environment Protection Agency, 2023). MPW that is not suitable for mechanical recycling usually ends up in landfill or is sent to other countries, amounting around 15,000 tonnes. In this study, plastics that are non-recycled or rejected by recycling processes are defined as a feedstock for pyrolysis systems.

Four scenarios are defined as illustrated in Table 1: C1, D1, C2, and D2. Scenarios C1 and C2 denote centralized plants, whilst scenarios D1 and D2 denote decentralized plants. The annual capacity of the centralized pyrolysis plant is \(\sim\)15,500 tonnes of MPW, that is all non-recycled MPW generated in Glasgow is transported to this site for treatment. The capacity of the decentralized plants is set to be 3300 tonnes per year, which corresponds to the capacity of typical small commercial-scale pyrolysis plants, as reported by (Haig et al., 2018). In scenarios C1 and D1, MPW transported to the plant is treated by pyrolysis to produce crude oil substitute, which is then distilled to produce oil containing diesel-range hydrocarbons. The main products in the C2 and D2 scenarios are hydrogen, carbon nanotubes and diesel, which are recovered by two-step pyrolysis-catalytic reforming in the presence of metal-based catalysts. Diesel and hydrogen produced from all scenarios are used as fuel for buses in Glasgow.

2.2. Life cycle assessment

2.2.1. Goal and scope definition

LCA was conducted based on the ISO 14040 and 14044 standards, and proceeds in four sequential stages: goal and scope definition; inventory analysis; impact assessment; and interpretation (ISO, 2006a; ISO, 2006b). The goal of the LCA study is to ascertain and compare the environmental footprints of large-scale centralized and small-scale decentralized MPW pyrolysis systems. The scope of this study is illustrated in the Graphical Abstract, and it considers six stages, namely (a)

## Page 4

Table 2 Summary for various inputs and outputs based on FU, 1 metric tonne of MPW for all four scenarios considered.

| Process stage | Scenarios |
|--------------|-----------|
|              | C1 | D1 | C2 | D2 |
| MPW collection and transportation | Inputs |
| Diesel, kg | 3.7 | 1.2 | 3.7 | 1.2 |
| Electricity, MJ | 279.8 | 248 | 279.8 | 248 |
| Outputs |
| Greenhouse gases from vehicles, kg | 11 | 3.7 | 11 | 3.7 |
| CO₂-eq |
| Plastic-to-Energy conversion | Inputs |
| Electricity, MJ | 180 | 180 | 502.2 | 502.2 |
| Catalyst, kg | - | - | 2551 | 2551 |
| Hydrogen, kg | 6.8 | 6.8 | - | - |
| Natural gas, kg | - | 203.2 | 157 | 481.2 |
| Deionized water, kg | - | - | 36,991 | 36,991 |
| Hydrochloric acid (HCl), kg | - | - | 4567 | 4567 |
| Outputs |
| Carbon nanotubes, kg | - | - | 291.5 | 291.5 |
| Wastewater, kg | - | - | 44,140 | 44,140 |
| Distilled pyrolysis diesel, kg | 612 | 612 | 153.3 | 153.3 |
| Hydrogen, kg | - | - | 81.7 | 81.7 |
| Heating energy, MJ | 2884 | 1215 | 1215 | 1215 |
| Electricity, MJ | 414 | 414 | 414 | 414 |
| Ash, kg | 93.5 | 93.5 | 10.4 | 10.4 |
| Greenhouse gases from the combustion and incineration processes, kg CO₂-eq | - | - | 1199.8 | 735.5 | 1626.8 |
| Products and byproducts transportation | Inputs |
| Diesel, kg | 2.44 | 1.2 | 0.89 | 0.28 |
| Electricity, MJ | 646.8 | 646.8 | 2264.3 | 2264.3 |
| Outputs |
| Greenhouse gases from vehicles, kg CO₂-eq | 7.6 | 3.7 | 2.8 | 0.9 |

collection and transportation of MSW containing MPW, (b) feedstock pre-treatment, (c) pyrolysis, (d) product upgrading processes, (e) fuel supply, and (f) end-of-life use. Global Warming Potential (GWP), as one of the main environmental impact categories, was considered in terms of global impact within a timeframe of 100 years and the Centrum voor Milieukunde Leiden (CML) 2001 method was applied to calculate GWP. In this LCA study, two different functional units (FU) were considered, namely, the treatment of 1 tonne of non-recycled MPW from a waste management perspective, and 100 km travelled by bus.

2.2.2. Life cycle inventory analysis

Life cycle inventory analysis defines the inputs and outputs (materials, energy, products, by-products, and emissions) of each stage involved in the systems, and a summary of them can be seen in Table 2. Data for foreground processes such as MPW sorting, pyrolysis, product purification, etc., were obtained from research papers and documents, whilst data for background processes, such as electricity and diesel generation and distribution, were obtained from GaBi software databases. The system boundary and mass and energy flows were simulated in the GaBi software and their balance for all four scenarios is shown in Fig. 1.

2.2.2.1. MPW collection, transportation and sorting systems. MSW waste is collected every eight days (Glasgow City Council, 2023). It was assumed that a lorry working with diesel collects 10–15 tonnes of MSW per trip and the maximum mass capacity of such lorries is 14–16 tonnes or 30.6 m³ (PE International, 2015). The density of MSW is 408.5 kg/m³, which is within the range of MSW densities stated in other studies related to waste collection and transportation (Jaunich et al., 2016). Overall, 25% and 75% of the diesel used for MPW collection is consumed in the idling and driving of automated side loader trucks, respectively (Jaunich et al., 2016). Approximately 17.7 million MSW bins are collected per year in Glasgow (Glasgow City Council, 2015). It can thus be calculated that the average weight of MSW collected per stop is around 10.57 kg, 8.3% of which is plastics.

The influence of distance between collection points, as per the study by Liljenström and Finnveden (2015) has a significant impact on scope 1 emissions. This data was not automatically collated for the Glasgow vehicles. Instead, we estimated the average distance between waste collection points by using the Distance tool in the ArcGIS Pro program. First, four different datasets for Glasgow were taken from the Digimap, namely neighbourhood areal classification, topography with road network data for Glasgow, OS Open UPRN that contains property and address information, and UK buildings (EDINA Society Digimap Service, 2011; 2022a; 2022b; 2022c). Second, all four datasets were integrated into ArcGIS Pro, as illustrated in Fig. 2. The map resulting from the integration of the four datasets contains all dwellings and road networks for Glasgow. There are no data regarding waste collection points for Glasgow, and it was assumed that waste collection points for each dwelling are located along the closest road. The 'Generate Near Table (Analysis)' tool was used to locate the waste collection points on the closest road, and then 1000 collection points were randomly selected. The road distances between the randomly selected point and the closest collection point were received to calculate the mean value of these distances, which is 17.3 m. It is worth noting that selecting more than 1000 collection points does not significantly impact the mean value result. Also, there are some issues with property locations as some of them are located outside the building footprints in the ArcGIS pro map. Collection points selected for the analysis were visually assessed to address these issues.

PtE plants in the UK are usually located beyond the outskirts of cities (on average around 100 km away) (PE International, 2015); it is considered that the pyrolysis plant for the C scenarios is located 100 km away from Glasgow. For the C scenarios, prior to transportation to the pyrolysis facility, the MPW is bailed, with each bale's weight being around 400 kg (Haig et al., 2018). Overall, 48 MPW bales are fit into a lorry for transportation.

First, MSW collected is transported to the sorting facility, where MPW is separated from other waste fractions. The MPW composition was defined based on the dataset obtained from Zero Waste Scotland (2010) and Foster (2008), and is shown in Table 1A in the Appendix. Sorted MPW mainly contains PE (28.5 wt%), PP (22.2 wt%), and PS (4 wt%), which is favourable for the pyrolysis process; MSW also contains impurities (16.5 wt%) and undesirable plastics such as PET (15.3 wt%) and PVC (3.5 wt%) for the pyrolysis process (Krüger et al., 2020). The MPW composition, featured by the particularly high content of PE and PP plastics, medium content of PET, and low content of PS and PVC, aligns with other studies defining MPW composition for developed countries (Bodzay and Bánhegyi, 2016; Edjabou et al., 2021; López et al., 2010). Extra sorting is applied to separate polyolefin MPW from them. The efficiency of the sorting process and the composition of sorted non-recycled MPW were assumed based on the data for the Meilo sorting plant in Germany, as it is one of the widely applied sorting setups (Krüger et al., 2020). Sorted non-recycled MPW mainly contains PE, PS, PP, and a small amount of PVC (<0.5 wt%) and PET (<3 wt%). The pyrolysis technology vendors reported that pyrolysis is tolerant of MPW containing up to 10% wt. PVC and 15% wt. PET (Haig et al., 2018). In this study, the PVC and PET content in MPW is much lower than the recommended limits for pyrolysis.

The presence of unwanted materials in plastic feedstock can affect the quality of resultant products and the pyrolysis process itself (Borsodi et al., 2011; Jeswani et al., 2021). The impurities received after the extra sorting have lower calorific value compared to non-recycled MPW sent...

## Page 5

to the PtE facilities. However, they contain a relatively high carbon content and can thus be sent to an incineration plant to recover electricity and heating energy. For D scenarios, it was assumed that the extra sorting facilities are near to waste incineration facilities around Glasgow (hence, transportation is minimum and not considered), whilst the impurities obtained from the extra sorting are transported to the incineration plant located 50 km away from the extra sorting facilities for C scenarios. The outputs and inputs of incineration are described in detail in the next subsection. The GWP burden allocation of the MSW sorting process was performed with regard to the mass of sorted waste streams (Civancik-Uslu et al., 2021).

Fig. 1. Detailed process flows for four scenarios: C1, D1, C2, and D2.

## Page 6

2.2.2.2. MPW-to-energy production. For all scenarios, the impurities obtained after the extra sorting are incinerated to produce electricity fed into the grid systems and heating energy used for local businesses or district heating. Incinerating one tonne of impurities produces 4.1 MJ of electricity and 12.15 MJ of heating energy (Jeswani et al., 2021). It is worth noting that heating energy and electricity generated from the impurities have carbon saving by displacing the heating energy generation from natural gas and electricity in the UK grids.

Before the plastics are fed into the pyrolysis reactor, they need to be dried as a high content of moisture could cause various issues such as temperature reduction in the reactor, prolonging the pyrolysis process, and increasing the production of unwanted gas and oil (C. Chen et al., 2014). The heating energy consumed by the large (C1 and C2 scenarios) and small dryers (D1 and D2 scenarios) is 0.45 and 1.36 MJ/kg feedstock, respectively, with 5.3% of the feedstock mass being evaporated as moisture (Haig et al., 2018).

Dried MPW is fed into the pyrolysis reactor, where the feedstock in the pyrolysis reactor is broken down into lighter molecules in the absence of air (D. D. Chen et al., 2014). The main difference between scenarios C1/D1 (diesel production) and C2/D2 (hydrogen production) is that for the former scenarios, an oil distillation process is applied after pyrolysis, while for the latter, a catalytic reforming process is applied.

## Page 7

For scenarios C1 and D1, dried MPW is degraded into less complex hydrocarbon chains in the form of vapor in the pyrolysis reactor. The condensable hydrocarbon molecules are then condensed and separated from gas and solid products. The liquid obtained after the condensation process is considered as crude oil substitute, which is subsequently pumped into the oil distillation system to produce diesel-like oil that can be mixed with diesel. The oil obtained after the distillation process is called diesel-like pyrolysis oil, as it contains hydrocarbon molecules within the conventional diesel range (C₅–C₁₈) (Haig et al., 2018). The yields of diesel-like oil, gas, and solid products and residues are 71.81 wt%, 10.03 wt%, and 18.16 wt%, respectively. Overall, 5.7 MJ of heating energy is consumed per kg of dried feedstock for the pyrolysis process in scenario C1, while for scenario D1, three times more heating energy is consumed (Haig et al., 2018). Also, the gas and char produced from the pyrolysis process and residue from the oil distillation process are combusted to produce the necessary heat for the pyrolysis plants, and thus

## Page 8

have a carbon footprint. In scenarios C1 and D1, approximately 90 kg of pyrolysis char are produced per FU, 1 tonne of non-recycled MPW, and their combustion emits approximately 300 kg CO\(_2\)-eq (Ahamed et al., 2020). It is worth noting that the pyrolysis process consumes more than 90% of the heating energy used in the plants, and the rest is consumed by the processes such as dryer, oil distillation, etc.

Two-stage pyrolysis-catalytic reforming of MPW in the presence of a metal-based catalyst is applied to produce hydrogen-rich gas and carbon nanotubes (Acomb et al., 2016; Prabu and Chiang, 2022). In the first stage, in the pyrolysis reactor, plastic feedstock is broken down into mixture of shorter hydrocarbon volatiles at 500°C. In the second stage, hydrocarbon molecules volatiles are pumped into another catalytic reforming reactor, where they are decomposed and diffused on the nickel-based catalyst in an oxygen-free environment at a temperature of 700–800°C (Biakhmetov et al., 2023; Li et al., 2023; Yao and Wang, 2020). Overall, around 2.5 tonnes of Ni-based catalyst is used per FU (1 tonne of non-recycled MPW) in the C2 and D2 scenarios, and GWP associated with it was assumed based on the study by Ahamed et al. (2020). The GWP of producing 1 kg of nickel-based catalyst is 1.54 kg CO\(_2\)-eq, with half of them associated with direct emissions occurring during catalyst preparation. The main products of catalytic reforming process are hydrogen-rich gas (42 wt%) and carbon nanotubes (38 wt%). Additionally, a small amount of liquid product containing hydrocarbon molecules C\(_6\)-C\(_{22}\) is produced which is then distilled to achieve diesel-like oil quality (Cai et al., 2021).

The carbon nanotubes obtained from the process can be used in various ways, from serving as a fuel for heating and electricity generation, attributed to their high carbon content, to becoming value-added materials due to their unique characteristics such as extraordinary strength and stiffness, relatively high electrical and thermal conductivity, and chemical stability (Inshakova et al., 2020). To comply with circular economy practices and maximize resource recovery (Biakhmetov et al., 2022), carbon nanotubes are used as value-added materials instead of being employed as fuel for heating energy and electricity generation in this study. A number of studies indicate that simple carbon nanotubes produced from waste can be utilized as reinforcement to LDPE, resulting in improved tensile and Charpy impact properties (Borsodi et al., 2016), in the automotive and construction

Fig. 1. (continued).

## Page 9

industries, as well as in the production of lithium-ion batteries (Dagle et al., 2017). However, carbon nanotubes obtained from MPW termed crude carbon nanotubes as they contain undesired amorphous carbons or can be polluted with metal-based catalysts (Guo et al., 2007). Thus, they can be purified and then modified to acquire properties close to required property depending on the application purpose (Wang et al., 2022).

Carbon nanotubes obtained from the catalytic reforming process are deposited on the nickel-based catalysts and need to be separated. An acid washing process is applied for this purpose, using hydrochloric acid (HCl) and deionized water as input materials (Griffiths et al., 2013). The main waste output of this process, wastewater, is sent to the wastewater treatment plant where Ni metals are easily recovered by adding calcium oxide (Ahamed et al., 2020). The acid washing process does not have any direct GHG emissions, but it is highly a material intensive process due to the HCl and deionized water inputs. Consequently, there are indirect GHG emissions associated with preparation of these input materials. Also, it is believed that the combustion of carbon nanotubes is less environmentally and economically friendly, because of significant resource inputs into the acid washing process for their production. If carbon nanotubes are used as value-added materials, there will be carbon saving by displacing fossil fuel-based carbon nanotubes production, positively affecting the overall GWP of non-recycled MPW management systems producing hydrogen and carbon nanotubes.

There is lack of data about the amount of energy used in two-stage pyrolysis-catalytic reforming process. This study considered data from other thermo-chemical technologies that are similar to the two-step pyrolysis-catalytic reforming considered in this study. Hydrogen-rich gas is the main product of two-stage pyrolysis-catalytic reforming, containing more than 30 wt% hydrogen, 20 wt% methane, and other hydrocarbon gases (C₂–C₄). Hydrogen-rich gas is pumped to be treated by the polybed pressure swing adsorption (PSA) technology, where hydrogen is separated from other gases, which is used due to the following advantages: (a) it is the most commercially available technology to produce ultrapure hydrogen (99.99+%) (Luberti and Ahn, 2022; Meyers, 2016; Ruthven and Pressure, 1994; Voss, 2005; Yang, 1997), and (b) it has relatively high hydrogen recoveries (60–90%) (Ronald Long, 2011). Since not all hydrogen is recovered after the PSA process, the remaining gas still contains a proportion of hydrogen and methane, which is combusted to recover heating energy for auxiliary demands of the systems. Overall, 322.17 MJ of electricity is consumed by the PSA process to process 357.97 kg of hydrogen-rich gas produced from the pyrolysis-catalytic reforming process for scenarios C2 and D2 (Lui et al., 2022; Valente et al., 2019). The crude oil substitute produced from the two-stage pyrolysis-catalytic reforming process is distilled to produce pyrolysis diesel.

2.2.2.3. Distribution and end-of-life use of products. In Scotland, a large share of fuel (petrol and diesel) for transport is sourced through INEOS’s oil refinery located on the Firth of Forth in Grangemouth, Scotland, and it is assumed for the purpose of this study that distilled pyrolysis diesel, with a density of 850 kg/m³, is transported to this plant (Haig et al., 2018). The shortest and most optimal route to this oil refinery from Glasgow is via the M80 motorway, the distance for which is around 45 km. Mixed diesel from oil refinery plant is transported back to the fuel station in Glasgow, where buses are fuelled.

The pyrolysis oil obtained after the distillation process has properties very close to those of conventional diesel (Faisal et al., 2023). The diesel engine does not require considerable modification to use a mixture of conventional diesel and pyrolysis diesel produced from MPW. The most

## Page 10

important factor is the effect of pyrolysis diesel on engine performance and emissions characteristics (Biakhmetov et al., 2023; Erdogan et al., 2019; Ramalingam et al., 2018; Sekar et al., 2022). The negative effects of pyrolysis diesel, such as poor combustion, knocking, or combustion noise, can be mitigated by modifying the blending ratio of conventional and MPW diesel. It should be stated that pyrolysis diesel produced from a mixture of plastics cannot fully substitute conventional diesel or be blended with conventional diesel at a high ratio (Biakhmetov et al., 2023). Also, the pyrolysis diesel obtained and then transported to the oil refinery plant could still contain some impurities and undesired hydrocarbon chains. However, this issue can be sorted out, as the oil refinery plant has the capability to adjust the composition of pyrolysis diesel or remove all undesired components through the purification or other processes it has (Haig et al., 2018).

The blending ratio of pyrolysis diesel in a blended fuel mainly depends on the composition of pyrolysis diesel. Pyrolysis diesel contains a higher amount of unsaturated hydrocarbons than conventional diesel (Biakhmetov et al., 2023). Combustion of diesel containing more double-bond hydrocarbons results in a higher heat release rate due to the higher dissociation energy required for breaking bonds (Mangesh et al., 2020). Thus, it could cause issues like lowering brake thermal efficiency, incomplete combustion, etc. The applicable mixing ratio of pyrolysis diesel and conventional diesel depends on the contents of saturated and unsaturated hydrocarbons, and blended diesel must meet the requirements for automotive diesel fuel standards, for example, in the EU, EN 590:2014+A1:201 (Biakhmetov et al., 2023). There are existing studies assessing the optimal ratio for applicable mixed diesel. Some found that pyrolysis diesel could substitute 40-60 wt% of conventional diesel (Januszewicz et al., 2023; Kalargaris et al., 2017). However, most existing studies recommended blending pyrolysis diesel with conventional diesel in a ratio of up to 15-20 wt% which does not significantly affect combustion characteristics in diesel engines (Das et al., 2020; Januszewicz et al., 2023; Mangesh et al., 2020; Rajak et al., 2022).

The hydrogen produced in scenarios C2 and D2 is used to support local hydrogen fuel cell electric buses in Glasgow. Additional energy is required to store and transfer hydrogen. Overall, 11.34 MJ of electricity was required per kilogram of hydrogen, with 4.14 MJ for compression and the remaining energy used for storage (Lui et al., 2022). The hydrogen produced, usually at around 10-20 bar pressure, is compressed to 200 bar for storing and transportation purposes (Lozanovski et al., 2011). The pyrolysis diesel produced in scenarios C2 and D2 is transported to the oil refinery located outside of Glasgow which is the same as scenarios C1 and D1. The fuel consumption part of the comparison study by Ally and Pryor (2016) is used to assess the carbon footprint of bus operations powered by fuel from MPW pyrolysis.

The main by-product in all scenarios is ash received from the combustion process to produce heating energy. Ultimate and proximate analyses of MPW in many studies show that MPW contains a small amount of ash (Abouklas and El Bouadili, 2010; Park et al., 2012; Rajendran et al., 2020; Sharuddin et al., 2017), which can typically deposit with carbon and other inert solid products at the bottom of the reactor during the pyrolysis process, which is considered a solid product. In this study, the overall solid product was combusted due to the high carbon content, and the ash was left as a by-product. Based on data released by the Scottish Environment Protection Agency (2015), the ash produced is defined as a non-hazardous inert material, and transported to landfill without any pretreatment (50 km road transport).

2.2.3. Interpretation and sensitivity analysis

This LCA phase includes a description of the final results and checks the completeness of the study as a whole. Also, breakdowns of GWP results based on the stages involved in the production of hydrogen and diesel, as well as scope 1-3 emissions, are described to provide a more inclusive and accurate results. Finally, sensitivity analysis is conducted to understand how some of the uncertainties affect the final results. Various uncertainties could affect the final GWP results, and some such that have profound impact were chosen. These are described below.

## Page 11

- The distance from the transfer station to the MPW pyrolysis plant for centralized scenarios was assumed based on the distance reported in other studies (PE International, 2015). In the study by Haig et al. (2018), a few options for the locations of centralized MPW pyrolysis plants in Scotland were suggested, one of which was on the outskirts of Glasgow. This means there is no need for the transfer station, as any MPW collected can be transported directly to the pyrolysis facility. In another option, the MPW pyrolysis facility was located 230 km away from Glasgow.

- The distance between MPW collection points. During the data collection about MPW collection and transportation, it was found that the average distances between collection points could vary.

- MPW feedstock composition. Contamination of feedstocks with other materials such as glue, paint, dirt, food, and other inert materials reduces the proportion of useable plastic, which is the main source of any oil or gas produced. Inert materials are usually deposited onto the char produced (Williams et al., 2023). Also, polymer composition (some polymers such as PET or PVC) has negative effects on the conversion efficiencies of systems from feedstock to diesel or hydrogen fuel, whilst rigid plastics can be more suitable for the pyrolysis process than film plastics as the latter lead to the production of increased amounts of residue (Haig et al., 2018). In the sensitivity analysis, the upper and lower bounds for contamination and the content of undesired polymers (PET and PVC) for all scenarios are ±20%. This variation impacts the useable MPW content for the thermochemical conversion process, as well as the energy usage for removing contamination and the content of undesired polymers.

- The efficiency of hydrogen recovery from the gas produced. In this study, the maximum hydrogen recovery from PSA (90%) was considered. However, the efficiency of hydrogen recovery from PSA can vary from 60% to 90% (Ronald Long, 2011), and affects the overall GWP.

- Heating energy used for the conversion process. There are many factors affecting the amount of heating energy required for the conversion process such as the scale of reactors, conversion efficiency, etc. In Haig et al. (2018), it is noted that the heating energy can vary depending on the scale of the facility. The variations of the input heating energy are ±10%.

After defining the upper and lower bounds of the various uncertainties, Monte Carlo simulations were used to assess their impacts on the GWP results. Triangular distributions were used for the analysis (Doubilet et al., 1985). Overall, 1000 iterations were run for each uncertainty factor. Thereafter, the percentage change in GWP for each uncertainty factor was calculated for all four scenarios using Eq. (1).

\[
\text{Change} (\%) = \frac{\text{GWP}_{\text{mont. car.}} - \text{GWP}_{\text{main}}}{\text{GWP}_{\text{main}}} \times 100\%
\]

where \(\text{GWP}_{\text{main}}\) is the main result of the scenarios, and \(\text{GWP}_{\text{mont. car.}}\) is the maximum or minimum values of the results from the Monte Carlo simulation for each uncertainty factor.

## Page 12

Table 3
The carbon (GWP) saving by the displacements of heating energy, electricity, diesel, hydrogen and carbon nanotubes per FU (1 tonne of non-recycled MPW) for all scenarios.

| Heating energy | Electricity | Diesel | Hydrogen | Carbon nanotubes |
|---------------|-------------|-------|---------|----------------|
| MJ           | CO₂-eq.    | MJ    | CO₂-eq. | kg          | CO₂-eq. | kg | CO₂-eq. | kg | CO₂-eq. |
| C1            | 2884       | 185.34 | 414     | 30.64      | 612.01  | 385.87 | - | - | - |
| D1            | 1215       | 78.09  | 414     | 30.64      | 612.01  | 385.87 | - | - | - |
| C2            | 1215       | 78.09  | 414     | 30.64      | 153.33  | 96.67  | 81.67 | 690.95 | 291.49 | 4197 |
| D2            | 1215       | 78.09  | 414     | 30.64      | 153.33  | 96.67  | 81.67 | 690.95 | 291.49 | 4197 |

Despite pyrolysis diesel having properties close to fossil fuel-based conventional diesel, it cannot fully substitute conventional diesel (Biakhmetov et al., 2023). However, it can be blended with conventional diesel in ratios of up to 20 wt% without compromising the combustion efficiency, as described in the previous subsection. In the sensitivity analysis, the impact of the blending ratio of pyrolysis diesel produced from the C1 and D1 scenarios on the GWP of producing 1 tonne of applicable diesel fuel was assessed.

3. Results and discussion

3.1. Environmental impacts of four scenarios

The results of GWP calculations for all scenarios are illustrated in Fig. 3a (FU = 1 tonne of feedstock) and Fig. 3b (FU = 100 km travelled by bus). Each scenario includes four parts: (a) MPW collection, transportation, and sorting systems, (b) MPW-to-energy production, (c) distribution and end-of-life-use of products and byproducts; and (d) displacement of fossil fuel-based diesel, hydrogen, heating energy and electricity.

The GWP of MPW collection, transportation, and sorting systems for the D scenarios is 22.51 kg CO₂-eq. per tonne of MPW, whilst the GWP for the centralized systems is 1.5 times higher than for the decentralized systems. For scenario C1 and C2 systems, a higher carbon footprint can be explained by the fact that the MPW feedstock is transported to MPW pyrolysis facilities that are located 100 km away from the city. Also, MPW sorted from other waste fractions needs to be bailed before transportation. Fig. 4 (a) shows that the carbon footprint associated with MPW collection, transportation, and sorting systems is 4.13% overall for scenario C1 and around 1.67% for scenarios D1 and followed by 0.46% and 0.28% for scenarios C2 and D2, respectively. In Fig. 4b, scope 1 emissions for centralized MPW collection, transportation, and sorting systems are 33.22%, while they are 16.41% for decentralized MPW collection, transportation, and sorting systems. This difference can be explained by direct GHG emissions from driving truck from the transfer station to the pyrolysis facility.

The MPW-to-energy production stage in Fig. 3 includes incineration of impurities from the extra sorting process, feedstock pretreatment, pyrolysis, and oil distillation for scenarios C1 and D1, whilst for scenarios C2 and D2 it includes incineration of impurities, feedstock pretreatment, two-stage pyrolysis-catalytic reforming, oil distillation, PSA and acid washing. Hydrogen production is more energy intensive than diesel production and, consequently, its environmental footprint is much higher. The pie charts displayed in Fig. 4 (a) indicate the share of each stage involved to produce hydrogen and diesel with respect to the overall carbon footprints. In Fig. 4 (a), the GWP proportion of MPW-to-energy production is also much higher than other parts, namely (a) MPW collection, transportation, and sorting, and (b) product and byproduct distribution. It is worth noting that GHG emissions from MPW-to-energy production are ordered from low to high as C1, D1, C2, and D2. The share of scope 1 emissions from MPW-to-energy production is over 90% for the C1 and D1 scenarios, while the C2 and D2 scenarios have much lower scope 1 emissions, with indirect GHG emissions being dominant. The plastic-to-hydrogen and carbon nanotubes conversion process is not only highly energy-intensive but also demands other resources (catalyst, deionized water, HCl, etc.) in large quantities, resulting in high indirect GHG emissions.

The GWP of the distribution of products stage is less than that of the MPW-to-energy production stage and higher than that of the MPW collection, transportation, and sorting stage. Also, it is worth noting that the GWP of distribution of products and byproducts for scenarios C2 and D2 is almost 7 times higher than scenarios C1 and D1 as storage and transportation of hydrogen is more energy and resource intensive as compared to diesel. Moreover, wastewater sent to the wastewater treatment plant is processed by adding quicklime to recover metals, resulting in high shares of scope 1 and 2 emissions for the C2 and D2 scenarios.

The end-of-life-use and displacement stages are significant as they change the overall results of this study. The end-of-life-use of hydrogen and diesel produced for all scenarios are fuels for public transport - and diesel produced for all scenarios are fuels for public transport -

## Page 13

Table 4  
Comparison between the results of this study and those of other existing ones.

| Reference | Feedstock and annual capacity | Pyrolysis mode | Products and co-products | Findings of comparison |
|-----------|---------------------------------|---------------|-----------------------------|-------------------------|
| C1        | 15,000 tonnes of non-recycled MPW (PS, PP, and PE) | Non-catalytic pyrolysis at 500°C | 612 kg diesel, 93.5 kg ash | – |
| D1        | 3300 tonnes of non-recycled MPW (PS, PP, and PE) | Non-catalytic pyrolysis at 500°C | 612 kg diesel, 93.5 kg ash | – |
| Haig et al. (2018) | 8000 tonnes of MPW (PS, PP PVC, PET, PE) | Non-catalytic pyrolysis at 400°C | 659.6 kg diesel, 97 kg char, and ash | The GWP was 265.8 kg CO2-eq. per tonne MPW which is higher than that reported in this study: where the difference can be explained by transportation and feedstock properties. The MPW collected was transported 900 km to the pyrolysis plant; polymer feedstock contained more contamination and undesired polymers such as PET and PVC, which affected the transportation and conversion efficiency of feedstock into fuel. |
| Li et al. (2022) | Non-recycled pharmaceutical surgical plastic masks | Non-catalytic pyrolysis | 798 kg pyrolysis oil, 168 kg gas and 27 kg char | The experimental data regarding pyrolysis process was used. The transportation of feedstock, products, and by-products were excluded, and natural gas was used to produce the heating energy for pyrolysis conversion process. There were no processes run to purify the oil produced by pyrolysis. |
| Khoo (2019) | 30,000 tonnes of MPW (40% PE, 17% PVC, 12% PP, 4% PS, 4.8% PET, and 22.2% other mixed fractions) | Undefined | 650 kg diesel | The diesel production from a tonne of MPW had around a 667 kg CO2-eq. carbon footprint, 150 kg CO2-eq. of which came from the pyrolysis process. However, the provenance of other GHG was not accounted for. It is not possible to fully compare the systems. The MPW feedstock contained around 20% PET and PVC, which would nominally increase the associated carbon footprint. Further upgrading processes of oil produced were excluded, and it was defined as a substitution for crude oil. |
| Faraca et al. (2019) | 53% PP, 19% PE, 2% PET, 1% PS, 6% PVC, 10% other polymers and 9% impurities | Catalytic pyrolysis | Yield of crude oil is 80% | Further upgrading processes of oil produced were excluded, and it was defined as a substitution for crude oil. |
| Jeswani et al. (2021) | 5000 tonnes of MPW | Undefined | 1.28 kg of oil produced from 1.82 kg of sorted MPW | Pyrolysis oil was used to produce ethylene which was polymerised to receive LDPE plastic. |
| Krüger et al. (2020) | MPW (PS, PP, and PE) | Undefined | 680 kg purified oil and 80 kg char | Char was used to substitute lignite and purified oil was used to produce virgin plastic pellets. |

buses. Scenarios C1 and D1 produce diesel to drive 1107.71 km each of them and their GWP is 1915.6 kg CO2-eq. per tonne of MPW. Diesel and hydrogen produced in scenarios C2 and D2 are enough to drive 1094 km, their GWP is 479.92 kg CO2-eq. per tonne of MPW. It is worth noting that the results are slightly changed (by 1.2%) when the FU of 100 km driven by bus is applied. These results highlight the fact that it is meaningful to assess the environmental footprint based on the consideration of different types of FUs for these kinds of studies.

The carbon saving associated with the displacement of fossil fuel-based diesel, hydrogen, carbon nanotubes, and energy production further improve the environmental performance of the systems, as detailed in Table 3. The GaBi database for the UK was used to calculate the carbon saving for diesel, electricity, and heating energy displacement. However, since there was a lack of specific data on the hydrogen production from fossil fuels for the UK, the hydrogen production from natural gas was simulated in the GaBi software. The carbon saving by the production of carbon nanotubes to displace fossil fuel-based carbon nanotubes was calculated based on the study by Temizel-Sekeryan et al. (2021). The carbon saving obtained from the heating energy displacement for the C1 scenario is the highest compared to other scenarios. Overall, in the C1 scenario, 7329 MJ of heating energy is produced per FU (1 tonne of non-recycled MPW) from the waste product on the pyrolysis site, which is much higher than the consumed heating energy for the thermochemical conversion process (5660 MJ). In other scenarios (D1, C2 and D2), the combustion of waste products (pyrolysis char, pyrolysis gas, and oil distillation residue) does not produce enough heating energy for the whole systems, and as a result, natural gas is combusted to fill the deficiency. For all the scenarios, there is carbon saving from displacing grid heat with the heating energy obtained from the incineration of sorting process residues as shown in Table 3. The carbon savings by displacements for C2 and D2 scenarios are 10 times of those for C1 and D1 scenarios, mainly attributed to significant emissions from the production of hydrogen and carbon nanotubes from fossil fuels that are displaced.

Overall, centralized systems show better environmental performance than decentralized systems. Notably, D2 shows the worst net environmental performance (3376 kg CO2-eq. per tonne of MPW), whilst C1 indicates the best net environmental performance (2114 kg CO2-eq. per tonne of MPW). Despite that the hydrogen and diesel production stage for scenarios C2 and D2 has higher GWP than the diesel production stage for scenarios C1 and D1, the former scenarios outperformed the latter scenarios in terms of carbon saving by displacements overall. It can be explained that diesel buses emit GHG while hydrogen fuel cell buses do not. Also, the carbon saving by the displacement of fossil fuel-based hydrogen using the hydrogen from the pyrolysis is greater than that from the GWP reduction by the displacement of fossil fuel-based diesel using the diesel from the pyrolysis, and the carbon saving from carbon nanotubes significantly improve the environmental performance of C2 and D2 scenarios.

The GWP results for all scenarios are positive, but they could turn to negative values if changes are applied. For example, centralized systems can be located as close as possible to the transfer station, which reduced the GHG emission associated with the non-recycled MPW transportation. Alternatively, the carbon dioxide emitted from thermochemical processes can be captured and stored in geologic formations, which can further reduce the overall GWP. These possibilities could be addressed by future studies. This LCA study exclusively focuses on comparing the GWP of hydrogen and diesel production from MPW as pyrolysis-catalytic reforming is an energy-intensive technology that can have a profound impact on GWP. However, GWP abatement is not the only environmental impacts that are relevant to the deployment of the technology. It is recommended future research can explore other impact categories, such as acidification, eutrophication, PM2.5, water depletion, etc., based on similar system boundaries defined in this study.

## Page 14

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)  

h)  

i)  

j)  

k)  

l)  

m)  

n)  

o)  

p)  

q)  

r)  

s)  

t)  

u)  

v)  

w)  

x)  

y)  

z)  

a)  

b)  

c)  

d)  

e)  

f)  

g)

## Page 15

fig. 7. Impact of the blending ratio of pyrolysis diesel produced from C1 and D1 scenarios on GWP of producing 1 tonne of blended fuel.

3.2. Comparison with existing studies

A number of LCA studies that considered similar systems and configurations are chosen for comparison, as shown in Fig. 5, with the main findings of this comparison summarized in Table 4. It is worth noting that, despite similarities, the selected studies have different system boundaries, data sources, etc. in general. An attempt is made to identify the factors responsible for the differences between the various results and findings that would be interesting for future studies.

The GWP results for scenarios C1 and D1 are compared to similar existing studies that consider where plastic feedstock goes through the pyrolysis process to produce pyrolysis diesel or oil that can be blended with conventional diesel. The existing studies' results are adapted for comparison with this study: the FU applied for the purposes of the comparison is kg CO\(_2\)-eq. per tonne plastics. For scenarios C2 and D2, a two-stage pyrolysis-catalytic reforming system is considered, and its main products were hydrogen, carbon nanotubes and diesel. To the best of our knowledge, there are no existing LCA studies that consider the systems and configurations similar to scenarios C2 and D2. There is only one study assessing the environmental footprint of two-stage pyrolysis-catalytic reforming of flexible packaging plastic waste, where the main products are oil, hydrogen-rich gas, and multi-walled carbon nanotubes (Ahamed et al., 2020). In this study, oil is produced, and oil purification processes are not included; the hydrogen-rich gas is considered as a fuel for heat recovery, and hydrogen separation and cleaning processes are excluded as well. Hence, the results of C2 and D2 are not comparable with that of Ahmed et al. (2020), and they are not included in the comparison.

Overall, most of the other studies did not explore the influences of pyrolysis configuration and parameters towards GWP. Also, the scale of pyrolysis plants has a profound impact on the environmental performance and conversion efficiency of plastic feedstock to products, and most of existing studies described in this sub-section did not have information about pyrolysis plants' scales. Only a few studies accounted for feedstock collection and transportation stages. This study shows that it is important to include MPW collection and transportation in the assessment as it can account for up to 4-5% of overall GWP for large-scale pyrolysis systems producing diesel.

3.3. Sensitivity analysis

The impacts of various factors/parameters on GWP for all four scenarios are assessed as shown in Fig. 6. It is shown that the uncertainty factors have a greater influence on decentralized systems rather than centralized ones. For example, the upper and lower bounds from the influence of heating energy for the C1 scenario are around ±4% whilst they are around ±10% for D1 scenario. Also, it is worth noting that uncertainty factors related to the transportation have a greater impact on C1 and D1 scenarios compared to C2 and D2 scenarios.

The influence of the ratio between pyrolysis diesel and conventional diesel in the blended fuel towards GWP was further assessed, and its results are illustrated in Fig. 7. The GWP of producing 1 tonne of diesel from fossil fuel is 645.2 kg CO\(_2\)-eq., while the GWP of producing 1 tonne of pyrolysis diesel for C1 and D1 scenarios are 431.6 and 1471.8 kg CO\(_2\)-eq., respectively. Thus, the GWP of the blended fuel that contains pyrolysis diesel from the large-scale system is lower than the GWP of fossil diesel, while the fuel containing pyrolysis diesel from the D1 scenario shows the opposite. Specifically, the GWP of producing 1 tonne of the fuel that contains 20% pyrolysis diesel from the C1 system and 80% conventional diesel is 602.4 kg CO\(_2\)-eq., which is about 75% of the GWP of producing 1 tonne of fuel containing 20% pyrolysis fuel from the D1 system. It means that the blended fuel containing the pyrolysis diesel produced from the large-scale system has a lower carbon footprint than the fuel containing the pyrolysis diesel from the small-scale system.

3.4. Limitations and future studies

A number of gaps in the current knowledge are identified that shall be addressed by future research.

- There is a lack of data about the hydrogen production from industrial scale pyrolysis-catalytic reforming of MPW (Lui et al., 2022). Most of the studies are lab-scale, and there are only a few pilot-scale studies (Sharma and Batra, 2020). Accordingly, lab-scale data was used for the C2 and D2 scenarios in this study due to the lack of pilot and industrial-scale data. Pilot-scale studies of hydrogen production from MPW pyrolysis-catalytic reforming are needed for more accurate and comprehensive environmental assessment of the development.

- There are a number of LCA studies on diesel production from MPW that used data provided by the commercial and industrial waste management sector (Haig et al., 2018; Krüger et al., 2020). To the best of our knowledge, there were no LCA studies of two-stage pyrolysis of MPW producing hydrogen. A widely used MPW pyrolysis configuration, i.e. two-stage pyrolysis-catalytic reforming in the presence of a nickel-based catalyst) was considered in this study. There are many other MPW pyrolysis configurations or designs that can be used to produce hydrogen. For example, steam can be introduced at the second stage of the process (Yao et al., 2018; Zhang et al., 2017), and there are alternative catalysts can be used to increase gas yield and its hydrogen content (Yao et al., 2021). Indeed, there is little information about the environmental footprints of the other pyrolysis designs. Further LCA studies are necessary to explore the influences of pyrolysis configurations on hydrogen production and ultimate environmental impacts.

- This study considered the average available volume and feedstock composition (non-recycled MPW). However, these parameters can vary on a daily, and even seasonal basis (Lui et al., 2022). More studies are needed to define feedstock volume and composition variations and their impacts on the environmental footprints. For example, MPW feedstock could contain multilayered and composite plastics, and it is difficult to identify and separate them (Bassey et al., 2023). Composite plastics usually have residues, paper, metals, and halogens, which can negatively affect the efficiency of the pyrolysis process and its products (Kusenberg et al., 2022).

- This LCA study compared the GWP of centralized and decentralized hydrogen and diesel production from non-recycled MPW. The transportation part has a relatively small GWP impact compared to thermochemical conversion or product upgrading processes. However, there is little information about the techno-economic feasibility

## Page 16

of centralized and decentralized systems. Optimisation can be done for both centralized and decentralized systems that achieve a balance between environmental and economic benefits. In such optimisation studies, social impacts could be considered, contributing to a more comprehensive understanding of the socio-economic and environmental impacts of the development.

4. Conclusions

This study investigated the GWP of centralized and decentralized pyrolysis systems that convert non-recycled MPW to diesel and/or hydrogen. Centralized, large-scale systems producing hydrogen and diesel show better environmental performance than decentralized, small-scale systems. The GWP of hydrogen production is much higher than that for diesel production but the compensation from the end-of-life use of fuels, and the displacement of their production from fossil fuels, as well as heating energy, electricity, and carbon nanotubes, significantly affect the overall GWP results. Decentralized hydrogen production shows the highest GHG emissions (7989.6 kg CO₂-eq. per tonne of feedstock). Sensitivity analysis shows that centralized systems are less influenced by uncertainty factors compared to the decentralized ones.

CRediT authorship contribution statement

Bauyrzhan Biakhmetov: Writing – original draft, Software, Funding acquisition, Formal analysis, Data curation. Yue Li: Software, Funding acquisition. Qunshan Zhao: Writing – review & editing, Software, Funding acquisition. Yong Sik Ok: Writing – review & editing. Abay Dostiyarov: Writing – review & editing. Young-Kwon Park: Writing – review & editing. David Flynn: Writing – review & editing, Supervision, Funding acquisition. Siming You: Writing – review & editing, Supervision, Software, Funding acquisition, Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

All data supporting this study are provided in full in the paper.

Acknowledgement

The authors would like to appreciate the financial support from Bolashak International Scholarship programme of the Republic of Kazakhstan for providing the financial support. Siming You acknowledges the financial support from the Engineering and Physical Sciences Research Council (EPSRC) Programme Grant (EP/V030515/1) and Royal Society International Exchange Scheme (EC\NSFC\211175). David Flynn acknowledges the financial support from EPSRC (EP/X038823/1). Qunshan Zhao has received ESRC’s on-going support for the Urban Big Data Centre (UBDC) [ES/L011921/1 and ES/S007105/1] and Royal Society International Exchange Scheme (IEC\NSFC\223042). Yue Li is funded by the China Scholarship Council (CSC) from the Ministry of Education of P.R. China. All data supporting this study are provided in full in the paper.

Appendix

Table 1A
Detailed MPW composition.

| MPW generation, tonnes | MSW excluding MPW, tonnes | 264,637 | 21,273 | Non-recyclable plastic wastes, tonnes | 15,528 | 5745 (Scottish Environment Protection Agency, 2023) |
|-------------------------|-----------------------------|---------|--------|-----------------------------------|--------|---------------------------------------------|
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Non-recyclable plastic wastes, tonnes |         |                                         |
|                         |                             |         |        | Recycled plastic wastes, tonnes |         |                                         |
|                         |                             |

## Page 17

Table 2A Various inputs and outputs for all four scenarios considered in detail.

| No. (corresponding to the processes illustrated in Fig. 1) | Process stage | Scenarios | Comments | References |
|----------------------------------------------------------|---------------|------------|----------|------------|
| 1                                                       | MSW collection and transportation to sorting and bailing facility | Inputs<br/>MSW, kg<br/>Diesel, kg<br/>Outputs<br/>MSW, kg<br/>GHG from vehicles, kg CO2-eq<br/>Inputs<br/>MSW, kg<br/>Electricity, MJ<br/>Outputs<br/>MPW with impurities, kg<br/>Other waste fractions, kg | 12,000<br/>1.24<br/>12,000<br/>3.7<br/>12,000<br/>3.7<br/>12,000<br/>190<br/>1000<br/>11,000<br/>1000<br/>58<br/>900<br/>100<br/>900<br/>31.8<br/>900<br/>900<br/>2.2<br/>900<br/>8.5<br/>900<br/>408.2<br/>180<br/>852.3<br/>47.7<br/>852.3<br/>14,580<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>–<br/>

## Page 18

Table 2A (continued)

| No. (corresponding to the processes illustrated in Fig. 1) | Process stage | Scenarios | Comments | References |
|---------------------------------------------------------------|----------------|------------|---------|-----------|
|                                                               |                | C1         | D1      | C2         | D2         |           |
| 10                                                       | oil refinery plant, and back to Glasgow | Diesel, kg | 2.3       | 1          | 0.6        | 0.3        | Lucas et al. (2012) |
|                                                               |                | Outputs     |            |            |            |           |
|                                                               |                | Distilled diesel, kg | 612 | 612 | 153.3 | 153.3 |           |
|                                                               |                | GHG from vehicles, kg CO2-eq | 7.1 | 3.2 | 1.8 | 0.8 |           |
| 11                                                       | Fuel station       | Inputs         |            |            |            |           |
|                                                               |                | Distilled diesel, kg | 612 | 612 | 153.3 | 153.3 |           |
|                                                               |                | Electricity, MJ | 646.8 | 646.8 | 162 | 162 |           |
|                                                               |                | Inputs         |            |            |            |           |
|                                                               |                | Gas, kg       | 85.5   | 85.5 | – | – | GaBi database, Haiq et al. (2018) and (Ahamed et al., 2020) |
|                                                               |                | Solid product, kg | 86.4 | 86.4 | – | – |           |
|                                                               |                | Residue, kg   | 68.4   | 68.4 | 17.1 | 17.1 |           |
|                                                               |                | Natural gas, kg | – | 233.1 | 157 | 481.2 |           |
|                                                               |                | Outputs         |            |            |            |           |
|                                                               |                | Heating energy, MJ | 7329.1 | 16,980.8 | 8189.3 | 23,585.8 |           |
|                                                               |                | GHG from the combustion process, kg CO2-eq | 342 | 900.8 | 436.5 | 1327.8 |           |
| 12                                                       | Ash transportation to landfill | Ash, kg | 93.5 | 93.5 | 10.4 | 10.4 | GaBi database |
|                                                               |                | Inputs         |            |            |            |           |
|                                                               |                | Ash, kg       | 93.5   | 93.5 | 10.4 | 10.4 |           |
|                                                               |                | Diesel, kg   | 0.2    | 0.2  | 0.02 | 0.02 |           |
|                                                               |                | Outputs         |            |            |            |           |
|                                                               |                | GHG from vehicles, kg CO2-eq | 0.5 | 0.5 | 0.02 | 0.02 |           |
| 13                                                       | Pressure swing adsorption | Inputs | – | – | 358 | 358 | Cai et al. (2021), Valente et al. (2019), and Lui et al. (2022) |
|                                                               |                | Hydrogen-rich gas, kg | – | – | 322.2 | 322.2 |           |
|                                                               |                | Electricity, MJ | – | – | 83.4 | 83.4 |           |
|                                                               |                | Outputs         |            |            |            |           |
|                                                               |                | Hydrogen, kg   | – | – | 274.6 | 274.6 |           |
| 14                                                       | Hydrogen compression and storage | Inputs | – | – | 81.7 | 81.7 | Cai et al. (2021), GaBi database, Lui et al. (2022) |
|                                                               |                | Hydrogen, kg   | – | – | 926.2 | 926.2 |           |
|                                                               |                | Electricity, MJ | – | – | 0.1 | 0.1 |           |
|                                                               |                | Hydrolic oil, kg | – | – | 81.7 | 81.7 |           |
|                                                               |                | Outputs         |            |            |            |           |
|                                                               |                | Compressed         | – | – | 81.7 | 81.7 |           |
|                                                               |                | Hydrogen, kg   | – | – | 0.1 | 0.1 |           |
|                                                               |                | Used Hydrolic Oil, kg | – | – | 0.1 | 0.1 |           |
| 15                                                       | Compressed hydrogen transportation | Waste Heat, MJ | – | – | 1 | 1 | GaBi database, Lui et al. (2022) |
|                                                               |                | Inputs         |            |            |            |           |
|                                                               |                | Compressed         | – | – | 81.7 | – |           |
|                                                               |                | Hydrogen, kg   | – | – | 0.3 | – |           |
|                                                               |                | Outputs         |            |            |            |           |
|                                                               |                | Compressed         | – | – | 81.7 | – |           |
|                                                               |                | Hydrogen, kg   | – | – | 1 | – |           |
|                                                               |                | GHG from vehicles, kg CO2-eq | – | – | 1 | – |           |
| 16                                                       | Refuelling hydrogen fuel vehicles | Inputs | – | – | 81.7 | 81.7 | Pi et al. (2016), Lui et al. (2022) |
|                                                               |                | Compressed         | – | – | 81.7 | – |           |
|                                                               |                | Hydrogen, kg   | – | – | 0.3 | – |           |
|                                                               |                | Electricity, MJ | – | – | 1176.1 | 1176.1 |           |
| 17                                                       | Impurities transportation to incineration plant | Inputs | 100 | – | 100 | – | GaBi database |
|                                                               |                | Impurities, kg | 100 | – | 100 | – |           |
|                                                               |                | Diesel, kg   | 0.25 | – | 0.25 | – |           |
|                                                               |                | Outputs         |            |            |            |           |
|                                                               |                | GHG from vehicles, kg CO2-eq | 0.74 | – | 0.74 | – |           |
| 18                                                       | Impurities incineration | Inputs | 100 | 100 | 100 | 100 | (Jeswani et al., 2021) |
|                                                               |                | Impurities, kg | 100 | 100 | 100 | 100 |           |
|                                                               |                | Outputs         |            |            |            |           |
|                                                               |                | Electricity, MJ | 414 | 414 | 414 | 414 |           |

## Page 19

Table 2A (continued)  

<table><td rowspan="2">No. (corresponding to the processes illustrated in Fig. 1)<td rowspan="2">Process stage<td colspan="3">Scenarios<td colspan="2">Comments<td rowspan="2">ReferencesC1D1C2D2<td rowspan="6">19<td rowspan="6">Acid washingHeating energy, MJ1215121512151215Greenhouse gases from the incineration, kg CO2-eq299299299299InputsCarbon nanotubes + catalyst, kg--2874.42874.4HCI is produced by chlorination and halogen exchange reactions, which are widely used methods in the industry. Carbon nanotubes recovery efficiency is 90%.Deionized water, kg--36,990.736,990.7HCI, kg--4566.84566.8<td rowspan="6">20<td rowspan="6">Wastewater treatmentOutputsCarbon nanotubes, kg--291.5291.5Wastewater, kg--44,140.444,140.4InputsWastewater, kg--44,140.444,140.4Quicklime (CaO), kg--1015.21015.2</table>  

## References  

Aboulkas, A., El Bouadili, A., 2010. Thermal degradation behaviors of polyethylene and polypropylene. Part I: pyrolysis kinetics and mechanisms. Energy Convers. Manag. 51 (7), 1363- 1369. https://doi.org/10.1016/j.enconman.2009.12.017.  
Acomb, J.C., Wu, C., Williams, P.T., 2016. The use of different metal catalysts for the simultaneous production of carbon nanotubes and hydrogen from pyrolysis of plastic feedstocks. Appl. Catal. B Environ. 180, 497- 510. https://doi.org/10.1016/j.apcatb.2015.06.054.  
Agency, S.E.P., 2019. Climate Change Plan: Third Report on Proposals and Policies 2018- 2032 (RPP3).  
Ahamed, A., Veksha, A., Yin, K., Weerachanchai, P., Giannis, A., Lisak, G., 2020. Environmental impact assessment of converting flexible packaging plastic waste to pyrolysis oil and multi- walled carbon nanotubes. J. Hazard Mater. 390, 121449 https://doi.org/10.1016/j.jhazmat.2019.121449.  
Ally, J., Pryor, T., 2016. Life cycle costing of diesel, natural gas, hybrid and hydrogen fuel cell bus systems: an Australian case study. Energy Pol. 94, 285- 294. https://doi.org/10.1016/j.enpol.2016.03.039.  
Antonopoulos, I., Faraca, G., Tonini, D., 2021. Recycling of post- consumer plastic packaging waste in the EU: recovery rates, material flows, and barriers. Waste Manag. 126, 694- 705. https://doi.org/10.1016/j.wasman.2021.04.002.  
Bassey, U., Sarquah, K., Hartmann, M., Tom, A.- o., Beck, G., Antwi, E., Narra, S., Nelles, M., 2023. Thermal treatment options for single- use, multilayered and composite waste plastics in Africa. Energy 270, 126872. https://doi.org/10.1016/j.energy.2023.126872.  
Biakhmetov, B., Dostiyarov, A., Ok, Y.S., You, S., 2023. A review on catalytic pyrolysis of municipal plastic waste. Wiley Interdisciplinary Reviews: Energy Environ. 4- 95.  
Biakhmetov, B., You, S., Dostiyarov, A., 2022. Sustainable waste management and circular economy. In: Low Carbon Stabilization and Solidification of Hazardous Wastes. Elsevier, pp. 545- 554. https://doi.org/10.1016/B978- 0- 12- 824004- 5.00032- 3.  
Bodzay, B., Bánhegyi, G., 2016. Polymer waste: controlled breakdown or recycling? Int. J. Des. Sci. Technol. 22 (2).  
Bora, R.R., Wang, R., You, F., 2020. Waste polypropylene plastic recycling toward climate change mitigation and circular economy: energy, environmental, and technoeconomic perspectives. ACS Sustain. Chem. Eng. 8 (43), 16350- 16363. https://doi.org/10.1021/acssuschemeng.0c06311.  
Borsodi, N., Miskolczi, N., Angyal, A., Bartha, L., Kohán, J., Lengyel, A., 2011. Hydrocarbons Obtained by Pyrolysis of Contaminated Waste Plastics. 45th International Petroleum Conference, Bratislava, Slovak Republic.  
Borsodi, N., Szentes, A., Miskolczi, N., Wu, C., Liu, X., 2016. Carbon nanotubes synthetized from gaseous products of waste polymer pyrolysis and their application. J. Anal. Appl. Pyrol. 120, 304- 313. https://doi.org/10.1016/j.jaap.2016.05.018.  
Burgess, M., Holmes, H., Sharmina, M., Shaver, M.P., 2021. The future of UK plastics recycling: one bin to rule them all. Resour. Conserv. Recycl. 164, 105191 https://doi.org/10.1016/j.resconrec.2020.105191.  
Cai, N., Li, X., Xia, S., Sun, L., Hu, J., Bartocci, P., Fantozzi, F., Williams, P.T., Yang, H., Chen, H., 2021. Pyrolysis- catalysis of different waste plastics over Fe/Al2O3 catalyst: high- value hydrogen, liquid fuels, carbon nanotubes and possible reaction mechanisms. Energy Convers. Manag. 229, 113794 https://doi.org/10.1016/j.enconman.2020.113794.  

Chen, C., Jin, Y., Chi, Y., 2014. Effects of moisture content and CaO on municipal solid waste pyrolysis in a fixed bed reactor. J. Anal. Appl. Pyrol. 110, 108- 112. https://doi.org/10.1016/j.jaap.2014.08.009.  
Chen, D., Yin, L., Wang, H., He, P., 2014. Pyrolysis technologies for municipal solid waste: a review. Waste Manag. 34 (12), 2466- 2486. https://doi.org/10.1016/j.wasman.2014.08.004.  
Civancik- Uslu, D., Nhu, T.T., Van Gorp, B., Kresovic, U., Larrain, M., Billen, P., Ragaert, K., De Meester, S., Dewulf, J., Huysveld, S., 2021. Moving from linear to circular household plastic packaging in Belgium: prospective life cycle assessment of mechanical and thermochemical recycling. Resour. Conserv. Recycl. 171, 105633 https://doi.org/10.1016/j.resconrec.2021.105633.  
Cunanan, C., Tran, M.- K., Lee, Y., Kwok, S., Leung, V., Fowler, M., 2021. A review of heavy- duty vehicle powertrain technologies: diesel engine vehicles, battery electric vehicles, and hydrogen fuel cell electric vehicles. Cleanroom Technol. 3 (2), 474- 489. https://doi.org/10.3390/cleantech01302028.  
Dagle, R.A., Dalgle, V., Bearden, M.D., Holladay, J.D., Krause, T.R., Ahmed, S., 2017. An Overview of Natural Gas Conversion Technologies for Co- production of Hydrogen and Value- Added Solid Carbon Products. https://doi.org/10.2172/1411934.  
Das, A.K., Hansdah, D., Mohapatra, A.K., Panda,

## Page 20

Ellen MacArthur Foundation, 2023. The global commitment 2023 progress report. http://www.ellenmacarthurfoundation.org/global-commitment-2023/overview. Erdogan, S., Balki, M.K., Sayin, C., 2019. The effect on the knock intensity of high viscosity biodiesel use in a DI diesel engine. Fuel 253, 1162-1167. https://doi.org/10.1016/j.fuel.2019.05.114. Eriksson, O., Finnveden, G., 2009. Plastic waste as a fuel-CO 2-neutral or not? Energy Environ. Sci. 2 (9), 907-914. Faisal, F., Rasul, M., Jahirul, M., Chowdhury, A.A., 2023. Waste plastics pyrolytic oil is a source of diesel fuel: a recent review on diesel engine performance, emissions, and combustion characteristics. Sci. Total Environ., 163756 https://doi.org/10.1016/j.scitotenv.2023.163756. Faraca, G., Martinez- Sanchez, V., Astrup, T.F., 2019. Environmental life cycle cost assessment: recycling of hard plastic waste collected at Danish recycling centres. Resour. Conserv. Recycl. 143, 299-309. https://doi.org/10.1016/j.resconrec.2019.01.014. Foster, S., 2008. Domestic Mixed Plastics Packaging Waste Management Options. Waste and Resources Action Programme (WRAP), Oxford, UK, pp. 1-77. Glasgow City Council, 2015. Tackling Glasgow's Waste Cleansing and Waste Strategy and Action Plan 2015 to 2020. Glasgow City Council, 2019. Glasgow City Council on Road to Zero Emissions Vehicle Fleet. https://www.glasgow.gov.uk/article/25007/Glasgow-City-Council-On-Road-To-Zero-Emissions-Vehicle-Fleet. Glasgow City Council, 2021. Fully electric bin lorry sees Glasgow driving ahead on zero emissions. https://www.glasgow.gov.uk/index.aspx?articleid=27592. Glasgow City Council, 2023. Bin replacement programme: frequently asked questions. https://www.glasgow.gov.uk/CHttpHandler.ashx?id=44792&p=0. Griffiths, O.G., O Byrne, J.P., Torrente-Murciano, L., Jones, M.D., Mattia, D., McManus, M.C., 2013. Identifying the largest environmental life cycle impacts during carbon nanotube synthesis via chemical vapour deposition. J. Clean. Prod. 42, 180-189. https://doi.org/10.1016/j.jclepro.2012.10.040. Guo, P., Chen, X., Gao, X., Song, H., Shen, H., 2007. Fabrication and mechanical properties of well- dispersed multiwalled carbon nanotubes/epoxy composites. Compos. Sci. Technol. 67 (15-16), 3331-3337. https://doi.org/10.1016/j.compscitech.2007.03.026. Gupta, R., McRoberts, R., Yu, Z., Smith, C., Sloan, W., You, S., 2022. Life cycle assessment of biodiesel production from rapeseed oil: influence of process parameters and scale. Bioresour. Technol. 360, 127532 https://doi.org/10.1016/j.biortech.2022.127532. Haig, S., Morrish, L., Morton, R., Onwuamaegbu, U., Speller, P., Wilkinson, S., 2018. Plastics to Oil Products: Final Report. Zero Waste Scotland. Haugen, M.J., Flynn, D., Greening, P., Tichler, J., Blythe, P., Boies, A.M., 2022. Electrification versus hydrogen for UK road freight: conclusions from a systems analysis of transport energy transitions. Energy for Sustainable Development 68, 203-210. https://doi.org/10.1016/j.esd.2022.03.011. Inshakova, E., Inshakova, A., Goncharov, A., 2020. Engineered nanomaterials for energy sector: market trends, modern applications and future prospects. In: IOP Conference Series: Materials Science and Engineering. Isaacs, J.A., Tanwani, A., Healy, M., Dahlben, L., 2010. Economic assessment of single-walled carbon nanotube processes. J. Nanoparticle Res. 12, 551-562. ISO, 2006a. ISO 14040:2006 Environmental management — life cycle assessment — principles and framework. https://www.iso.org/standard/37456.html. ISO, 2006b. ISO 14044:2006 Environmental management — life cycle assessment — requirements and guidelines. https://www.iso.org/standard/38498.html. Januszewicz, K., Hunicz, J., Kazimierski, P., Rybak, A., Suchocki, T., Duda, K., Mikulski, M., 2023. An experimental assessment on a diesel engine powered by blends of waste-plastic-derived pyrolysis oil with diesel. Energy 281, 128330. https://doi.org/10.1016/j.energy.2023.128330. Jaunich, M.K., Levis, J.W., DeCarolis, J.F., Gaston, E.V., Barlaz, M.A., Bartlett-Hunt, S.L., Jones, E.G., Hauser, L., Jaikumar, R., 2016. Characterization of municipal solid waste collection operations. Resour. Conserv. Recycl. 114, 92-102. Jeswani, H., Krüger, C., Russ, M., Horlacher, M., Antony, F., Hann, S., Azapagic, A., 2021. Life cycle environmental impacts of chemical recycling via pyrolysis of mixed plastic waste in comparison with mechanical recycling and energy recovery. Sci. Total Environ. 769, 144483 https://doi.org/10.1016/j.scitotenv.2020.144483. Kalargaris, I., Tian, G., Gu, S., 2017. Combustion, performance and emission analysis of a DI diesel engine using plastic pyrolysis oil. Fuel Process. Technol. 157, 108-115. https://doi.org/10.1016/j.fuproc.2016.11.016. Khoo, H.H., 2009. Life cycle impact assessment of various waste conversion technologies. Waste Manag. 29 (6), 1892-1900. https://doi.org/10.1016/j.wasman.2008.12.020. Khoo, H.H., 2019. LCA of plastic waste recovery into recycled materials, energy and fuels in Singapore. Resour. Conserv. Recycl. 145, 67-77. https://doi.org/10.1016/j.resconrec.2019.02.010. Kim, I., Kim, J., Lee, J., 2020. Dynamic analysis of well-to-wheel electric and hydrogen vehicles greenhouse gas emissions: focusing on consumer preferences and power mix changes in South Korea. Appl. Energy 260, 114281. https://doi.org/10.1016/j.apenergy.2019.114281. Krüger, C., Russ, M., Gonzalez, M., Horlacher, M., 2020. Evaluation of Pyrolysis with LCA-3 Case Studies. BASF. no. July. Kusenberg, M., Zayoud, A., Roosen, M., Thi, H.D., Abbas-Abadi, M.S., Eschenbacher, A., Kresovic, U., De Meester, S., Van Geem, K.M., 2022. A comprehensive experimental investigation of plastic waste pyrolysis oil quality and its dependence on the plastic waste composition. Fuel Process. Technol. 227, 107090 https://doi.org/10.1016/j.fuproc.2021.107090. Lase, I.S., Tonini, D., Caro, D., Albizzati, P.F., Cristóbal, J., Roosen, M., Kusenberg, M., Ragaert, K., Van Geem, K.M., Dewulf, J., 2023. How much can chemical recycling contribute to plastic waste recycling in Europe? An assessment using material flow analysis modeling. Resour. Conserv. Recycl. 192, 106916 https://doi.org/10.1016/j.resconrec.2023.106916. Lee, J., Kwon, E.E., Lam, S.S., Chen, W.-H., Rinklebe, J., Park, Y.-K., 2021. Chemical recycling of plastic waste via thermocatalytic routes. J. Clean. Prod. 321, 128989 https://doi.org/10.1016/j.jclepro.2021.128989. Li, C., Yuan, X., Sun, Z., Suvarna, M., Hu, X., Wang, X., Ok, Y.S., 2022. Pyrolysis of waste surgical masks into liquid fuel and its life-cycle assessment. Bioresour. Technol. 346, 126582 https://doi.org/10.1016/j.biortech.2021.126582. Li, Q.-L., Shan,

## Page 21

municipal mixed plastic waste (MMPW). Mater. Today Commun. 24, 100982 https://doi.org/10.1016/j.mtcomm.2020.100982. Ramalingam, S., Rajendran, S., Ganesan, P., Govindasamy, M., 2018. Effect of operating parameters and antioxidant additives with biodiesel to improve the performance and reducing the emissions in a compression ignition engine–A review. Renew. Sustain. Energy Rev. 81, 775–788. https://doi.org/10.1016/j.rser.2017.08.026. Ronald Long, K.P.a.A.Z., 2011. Optimising Hydrogen Production and Use. https://www.honeywell-uop.cn/wp-content/uploads/2011/08/PTQ_Q311_Hydrogen_Optimizat ion_Paper.pdf. Ruthven, D.M., Pressure, F., 1994. Swing adsorption. New york. VCH Publishers 1 (994), 235. Scottish Environment Protection Agency, 2015. Waste Classification. https://www.sepa.org.uk/media/162490/waste-classification-technical-guidance-wm3.pdf. Scottish Environment Protection Agency, 2023. Scottish Household Waste Generation and Management (Tonnes). https://informatics.sepa.org.uk/HouseholdWaste/. Scottish Government, 2022. Scottish greenhouse gas statistics 2020. https://www.gov. scot/publications/scottish-greenhouse-gas-statistics-2020/documents/. Sekar, M., Ponnusamy, V.K., Pugazhendhi, A., Nizetic, S., Praveenkumar, T., 2022. Production and utilization of pyrolysis oil from solidplastic wastes: a review on pyrolysis process and influence of reactors design. J. Environ. Manag. 302, 114046 https://doi.org/10.1016/j.jenvman.2021.114046. Sharma, S.S., Batra, V.S., 2020. Production of hydrogen and carbon nanotubes via catalytic thermo-chemical conversion of plastic waste. J. Appl. Chem. Biotechnol. 95 (1), 11–19. https://doi.org/10.1002/jctb.6193. Sharuddin, S.D.A., Abnisa, F., Daud, W.M.A.W., Aroua, M.K., 2017. Energy recovery from pyrolysis of plastic waste: study on non-recycled plastics (NRP) data as the real measure of plastic waste. Energy Convers. Manag. 148, 925–934. https://doi.org/ 10.1016/j.enconman.2017.06.046. Spreafico, C., Russo, D., Spreafico, M., 2021. Investigating the evolution of pyrolysis technologies through bibliometric analysis of patents and papers. J. Anal. Appl. Pyrol. 159, 105021 https://doi.org/10.1016/j.jaap.2021.105021. Temizel-Sekeryan, S., Wu, F., Hicks, A.L., 2021. Global scale life cycle environmental impacts of single- and multi-walled carbon nanotube synthesis processes. Int. J. Life Cycle Assess. 26, 656–672. Thiounn, T., Smith, R.C., 2020. Advances and approaches for chemical recycling of plastic waste. J. Polym. Sci. 58 (10), 1347–1364. https://doi.org/10.1002/ pol.20190261.

