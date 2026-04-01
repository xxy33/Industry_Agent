## Page 1

Journal of Cleaner Production

Biowaste-to-biomethane or biowaste-to-energy? An LCA study on anaerobic digestion of organic waste

Filomena Ardolino, Francesco Parrillo, Umberto Arena*

Department of Environmental, Biological, Pharmaceutical Sciences and Technologies, University of Campania “Luigi Vanvitelli”, Via Vivaldi, 43, 81100, Caserta, Italy

A B S T R A C T

The study aims to demonstrate the overall environmental sustainability of biomethane production by anaerobic digestion of the separately collected organic fraction of municipal solid waste. There is a great interest in the utilisation of biofuels produced from biowaste in the transport sector, due to the benefits of reduced pollutant emissions and diversified transport fuel supplies. An attributional, process-based life cycle assessment study quantifies and compares the potential environmental impacts of an anaerobic digestion plant, where the produced biogas is upgraded to biomethane for the transport sector instead that directly burned in a combined heat and power unit. The avoided impacts related to the utilisation of biomethane instead of diesel, petrol or natural gas have been evaluated with reference to a vehicle fleet made of passenger cars and small rigid trucks. They appear large enough to make the biomethane production the cleanest option for the management of biowaste. The global warming and non-renewable energy potentials of the Biowaste-to-Biomethane scenario improve of 79% and 36%, respectively, with reference to the Biowaste-to-Energy scenario. A sensitivity analysis evaluates the effect of several key parameters. Some of them are peculiar for the analysed application, such as the composition of the vehicle fleet, specific biomethane consumptions of these vehicles, and methane slip in the biogas upgrading unit. Some other parameters are more general, such as the final destination of solid digestate, gas engine efficiency, national electric energy mix. The results of the analysis provide data and information to policy-makers, planners and operators that would like or have to approach the management of the separately collected organic fraction of municipal solid waste. They also inform on the environmental advantages connected with the utilisation for road transportation of biomethane produced from this waste fraction.

© 2017 Elsevier Ltd. All rights reserved.

1. Introduction

Biowaste typically includes food and kitchen waste from households and restaurants, waste from food processing plants, and biodegradable garden and park waste (ISWA, 2015). It is an important fraction of total solid waste, and a crucial part of municipal solid waste (MSW). In the 35 OECD countries, which generate 44% of the total MSW of the world, this fraction varies significantly, from 14% to 56% of total MSW in 2013, with an average of 27% and a yearly generation rate of about 177 million tonnes (OECD, 2015). Only a limited part of this amount (37% in OECD countries, i.e. 66 million tonnes) is currently sent to biological treatments (ISWA, 2015). This indicates a huge potential of resource recovery from this biowaste: assuming an overall capture rate of 70%, it can be estimated that an additional amount of about 58 million tonnes/year could be sent to resource recovery, generating

List of acronyms: AD, Anaerobic Digestion; CHP, Combined Heat and Power; EWC, European Waste Catalogue; GHG, Greenhouse Gas; GWP, Global Warming Potential; ISO, International Organisation for Standardisation; LCA, Life Cycle Assessment; LCI, Life Cycle Inventory; LCIA, Life Cycle Impact Assessment; LOP, Land Occupation Potential; MFA, Material Flow Analysis; MSW, Municipal Solid Waste; NCP, Non Carcinogens Potential; NREP, Non-Renewable Energy Potential; OECD, Organisation for Economic Cooperation and Development; OFMSW, Organic Fraction of Municipal Solid Waste; PSA, Pressure Swing Adsorption; RINP, Respiratory Inorganics Potential; SFA, Substance Flow Analysis; SR, Sensitivity Ratio; TECP, Terrestrial Ecotoxicity Potential; VF, Variation Factor; WWTP, Waste Water Treatment Process.

* Corresponding author.
E-mail address: umberto.arena@unicampania.it (U. Arena).

https://doi.org/10.1016/j.jclepro.2017.10.320
0959-6526/© 2017 Elsevier Ltd. All rights reserved.

## Page 2

added value products with various levels of appealing. Essential taxonomy incudes (ISWA, 2015):

- Bio-based fine and specialty chemicals, generally used in limited quantities for high-technology applications, which can be classified as high value (and low volume) products (Fava et al., 2015).
- Biofuels (such as biogas and biomethane), bioplastics, cellulose, and commodity chemicals, which can be classified as medium value (and medium volume) products (Tuck et al., 2012).
- Compost and solid digestate, produced through aerobic and anaerobic digestion processes, respectively, which are considered as low value (and high volume) products (IEA-Bioenergy, 2010).

These simple observations give an idea of the importance of the global market for these products, when obtained by a clean and economically feasible production process (Tock, 2017). The techno-scientific literature indicates that anaerobic digestion (AD) has the best environmental and economic performances among the biological treatments of the organic fraction of MSW (Mata-Alvarez, 2003; Hermann et al., 2011; Lombardi et al., 2015; Tock, 2017). It allows a minimisation of greenhouse gas (GHG) generation (Møller et al., 2009; Yoshida et al., 2012), absence of emissions of bio-aerosols and bad odours (Mata-Alvarez et al., 2000), a reduced land surface use (Zhang et al., 2007), and recovery of energy (Khalid et al., 2011; Evangelisti et al., 2014) or fuels (Pertl et al., 2010; Bauer et al., 2013) from a low cost biogas. There are more than 17,000 biogas plants in Europe, mainly in Germany (with more than 50% of the total production), and in UK and Italy (with 14% each). About 1000 of these plants are fed with biowaste from MSW (Torrijos, 2016). The produced biogas is often cleaned to be used as gaseous fuel in generators and combined heat and power (CHP) systems, producing heat and electricity for internal consumptions of the AD plant and injecting the excess of electricity in the national grid. Alternatively, it is treated to remove the non-methane components and to be upgraded to biomethane for different applications, mainly for cooking, domestic heating and fuel for shipping and road transport sectors (Patterson et al., 2011; Ricardo-AEA, 2016). There is a great interest in the utilisation of biomethane in the transport sector, due to the potential benefits related to the diversification of transport fuel supplies and the reduced emissions of GHGs and other pollutants into the atmosphere (Ricardo-AEA, 2015, 2016).

This study aims to compare the environmental sustainability of an anaerobic treatment of separately collected organic fractions of municipal solid waste, where the produced biogas is upgraded to biomethane for the road transport sector instead that directly burned in a combined heat and power unit. The analysis quantifies the related avoided burdens and potential environmental impacts from a life cycle perspective. Some studies recently investigated this kind of biogas utilisation. Pertl et al. (2010) focused their analysis on the quantification of the global warming potential (GWP), assuming the substitution of natural gas with the produced biomethane, without any indication about its specific utilisation. They took into account four upgrading technologies, and data for membrane separation units derive from the available literature, and appear only partially in agreement with recent data (Chen et al., 2017; Munoz et al., 2015). The study carried out by Adelt et al. (2011) made a quantification of GWP and cumulative energy demand, with reference to biomethane production starting from energetic crops and upgrading the biogas by amine absorption. Patterson et al. (2011) developed an analysis on a regional scale by taking into account the utilisation of biomethane for domestic use and transport sector, with inventory data almost completely derived from Ecoinvent databases. The study by Starr et al. (2014) developed an LCA to compare and identify possible improvements of two carbon mineralization technologies for biogas upgrading (alkaline with regeneration and bottom ash upgrading), which so far have a limited utilisation on the market. The study carried out by Ravina and Genon (2015) and that by Xu et al. (2015) did not utilise an LCA approach. The first adopted a dispersion model to estimate on a local scale the emissions of particulates and NOx in a biomethane plant equipped with a water scrubbing technology for biogas upgrading, and estimated the related carbon footprint. Xu et al. (2015) analysed the energetic aspects and the environmental impacts of a biomethane plants equipped with three different upgrading technologies: pressured water scrubbing, monethanolamine aqueous scrubbing and ionic liquid scrubbing. Leonzio (2016) utilised an LCA to compare upgrading units fed with different chemical solvents. The LCA developed by Di Maria et al. (2016) compared three biological treatments of organic fraction of MSW: composting; AD with a final composting of digestate; and AD with final composting of digestate and upgrading of biogas by pressure swing adsorption (PSA), with data derived from Ecoinvent databank.

A comparative analysis of the studies mentioned above suggests that most of them utilise the Ecoinvent databases to assess the performances of the biogas conditioning section. They often refer to PSA upgrading technology (Sircar, 2002) and do not provide indications about the specific utilisation of biomethane. Moreover, they generally adopt simple allocation procedures or substitution factors. At the authors' knowledge, the scientific literature does not report any detailed LCA study comparing anaerobic digestion plants for organic fraction of MSW, aimed at producing energy or a transportation fuel. A further peculiarity of the study presented here is that most of input data have been collected from existing plants (Piancatelli, 2017; Barbato, 2017), so obtaining a reliable and exhaustive inventory table. The study estimates the avoided environmental burdens by following a new approach (Vadenbo et al., 2017) and using the results of a recent research project focused on biomethane utilisation in transport sector (Ricardo-AEA, 2016). The structure of the paper differs from that of a conventional scientific paper in order to provide an appropriate description of the case study and to follow the different phases of a standardised life cycle assessment (ISO, 2006). The next paragraph reports all the information necessary to define the goal and scope of the study. The successive two paragraphs report the life cycle inventory and impact assessment of each of the alternative configurations of the anaerobic digestion plant under analysis, by identifying and quantifying the environmental burdens and potential impact categories of each of them. The final paragraph describes a sensitivity analysis involving a number of crucial parameters and assumptions that could affect the results of the study.

2. Goal and scope definition

This process-based LCA follows the guidelines of the ISO standards (ISO, 2006) and utilises an attributional approach, which focuses on describing the environmentally relevant physical flows to/from a life cycle system under analysis and its subunits. It is mainly used for estimating environmental impacts of different systems and comparing alternative scenarios (Royal Academy of Engineering, 2017). The intended application of the analysis is a reliable assessment of the environmental sustainability of an AD plant, equipped with a membrane separation unit able to upgrade the raw syngas to biomethane for injection into the national grid and utilisation as transport fuel. The plant performances have been compared in a life cycle perspective with those of some alternative configurations, able to satisfy the same functional unit. The main

## Page 3

reason for carrying out the study is to demonstrate the overall environmental sustainability of the biomethane production by anaerobic digestion of separately collected MSW organic fraction, and to quantify the related potential environmental impacts, with the support of an exhaustive and objective tool. In defining the scope of the study, the following aspects have been pointed out, with reference to the base case scenario. The analysed system is a biomethane plant that includes: a wet anaerobic digester operating continuously under mesophilic regime at 37–39 °C, and producing 583 m³N/h of raw biogas from 100 t/d of organic waste; a CHP unit, providing the energy for most of internal consumptions from the combustion of a limited part of the produced biogas; and a membrane separation unit (Scholz et al., 2015), upgrading the remaining flow rate of raw biogas (400 m³N/h) and injecting 207 m³N/h of biomethane into the natural gas grid. The study estimates mass and energy flows for the base case and some alternative plant configurations, and identifies and quantifies all the direct, indirect and avoided burdens. Fig. 1 reports the quantified flow sheet related to the base case configuration, together with the codes of the Euro-pean Waste Catalogue (EWC) for the different waste streams. The functional unit coincides with the service provided by the plant, i.e. the treatment of 100 t/d of waste organic fraction obtained by MSW separate collection. It has the composition (Table 1) specifically adopted for the waste management planning in the area of interest (Arena and Di Gregorio, 2014), which is in the range of those generally utilised for biowaste-to-biomethane production (Campuzano and Gonzalez-Martinez, 2016). The system bound-aries, sketched in Fig. 2 highlighting the foreground and background systems (Clift et al., 2000), include all the activities from the delivery of the biowaste at the plant entry gate until to the man-agement of all process products (e.g., biomethane as transportation fuel) and residues. The analysis excludes the capital goods, since no reliable data are available and they do not affect the comparative analysis. The allocation problem of the analysed systems has been avoided by utilising the system expansion methodology (known as “avoided burden method”), by identifying which products are replaced on the markets by the obtained co-products and including their replacement in the model (Clift et al., 2000). The avoided impacts related to the utilisation of biomethane instead of diesel have been evaluated based on data of a recent report about the role of biomethane in the transport sector (Ricardo-AEA, 2016). The adopted procedure is that proposed by Vadenso et al. (2017), which quantifies the substitution potential of an available market product (diesel) with a secondary resource (biomethane), as the product of four parameters. These are the potential physical amount of the secondary resource (ηbiomethane); the related recovery efficiency of this resource (ηbiomethane), which depends on the upgrading unit and raw biogas composition; the substitutability (ηbiomethane: diesel); and the market response (ηdiesel). The substitutability represents

## Page 4

the functionality provided by biomethane compared to that of diesel per automotive use, i.e. the biomethane and diesel amount necessary to cover the same distance, together with the related emissions into the atmosphere. The market response parameter is the share of secondary resource that can effectively displace the available product on the market. It has been assumed that the produced biomethane fed a vehicle fleet including 50% of passenger cars and 50% of small rigid trucks moving on urban roads. The analysis does not consider the heavy, long-distance trucks that rarely utilise methane as transportation fuel, since the distribution grid has still a limited extension (Ricardo-AEA, 2015). The quality of data is high since all those related to the processes affected directly by decisions based on the study (i.e., the foreground system) derive from official information or measurements related to an existing AD plant, located in Italy and equipped with a CHP engine (Piancatelli, 2017), and to a biogas upgrading unit, utilising a membrane separation technology (Barbato, 2017). Data related to the remaining, mainly indirect and avoided, burdens derive from the Ecoinvent 3.2 databank and technical reports and studies recently published on scientific literature (Ricardo-AEA, 2016; Anderson, 2015). Data related to the avoided electricity production have been based on the Italian electric energy mix, provided by International Energy Agency statistics (IEA, 2017). The study assesses the life cycle environmental impacts by means of the methodology Impact 2002+, v2.11 (Jolliet et al., 2003), specifically developed to enable comparative assessments (JRC-EC, 2010). Accordingly to the ISO standard (ISO, 2006), the study normalises the obtained results with the aim of identifying the significant impact categories to compare the environmental performances of different AD plant configurations. These include that of the described AD plant for biomethane production (base case), and those of three alternatives, described by the quantitative flow sheets of Fig. 3. These alternative scenarios refer to configurations of the same anaerobic digestion process, characterised by a different fate of the flow rate of produced biogas. In the scenario 1, “only energy”, the total flow rate is sent to the CHP unit for energy generation, while in the scenario 2, “only biomethane”, this total flow rate is sent to the upgrading unit for biomethane production (with the internal consumptions satisfied by external sources, that is the electricity grid and a boiler fed with methane). Finally, in the scenario 3, “no energy from grid”, the amount of biogas sent to upgrading is just that in excess to the flow rate necessary to satisfy the internal consumptions. The software package utilised for the study is SimaPro® 8.2.

3. Life cycle inventory

The study collected all the data, whether measured, calculated or estimated, necessary to quantify the inputs and outputs of each unit process included within the system boundaries. Table 2 summarises specific values of the main parameters utilised, together with those of flowsheets reported in Figs. 1 and 3, to estimate the environmental burdens of all the analysed plant configurations. An essential but exhaustive description of the unit processes included

## Page 5

Fig. 3. Quantified flow sheets of the alternative AD plant configurations: scenario 1, "only energy" (top), scenario 2, "only biomethane" (middle), and scenario 3, "no energy from grid" (bottom), together with the EWC codes. Data are expressed in t/d and refer to the functional unit. I = import flow; E = export flow.

## Page 6

in the base case is reported in the following, with reference to the flow sheet of Fig. 1. The biowaste-to-biomethane plant is made-up of three main process units: pre-treatment, wet anaerobic digestion (with a Continuous-flow Stirred-Tank Reactor), and raw biogas upgrading unit. The pre-treatment is a mechanical sorting process that removes the out-of-target material, making the organic fraction of MSW (OFMSW) a substrate suitable for the anaerobic digestion process. The generated solid residues, which are 15.3% of the total waste inlet flow rate, are mainly made of dirty plastics (EWC 19.12.12), and are disposed in a close landfill. The wet anaerobic digester, which operates under mesophilic regime at 37–39 °C, produces a digestate and a biogas. The raw digestate is sent to a dehydration and dewatering process that separates the liquid fraction from the solid residues. The liquid digestate (EWC 19.06.03) is treated on-site by using 0.5 t/d of sulfuric acid, and then discharged: the treated water mass flow rate is 13,000 tonnes/y with the average pollutant concentrations reported in Table 2. All these values are below the limits imposed by Italian legislation (D. Lgs 152, 2006). The dried solid digestate (EWC 19.06.04) is not suitable for agronomic utilisation, according to the Italian legislation (DM 5046, 2016), and it is disposed in a close landfill as stabilised material (DM 27-09-10, 2010; Cavinato et al., 2013). The produced raw biogas, composed of 50.8% of methane and 44.6% of carbon dioxide (Table 3), amounts to 140 m³N/twaste, i.e. 513 m³N/tVs with a degradation rate of the volatile solids of 62%, in agreement with data from scientific literature (Evangelisti et al., 2014; Møller et al., 2009). In the biowaste-to-biomethane base case scenario, a flow rate of 400 m³N/h of raw biogas is sent to the membrane upgrading unit. A combined heat and power (CHP) system burns the remaining part of raw biogas, 183 m³N/h, with an electric energy conversion efficiency of 38% and a production of 80.3 kWh/twaste. Self-consumptions of the plant are about 129 kWh/twaste, which are used for the operations of pre-treatment, anaerobic digestion and wastewater treatment (101 kWh/twaste), and for the operations of raw biogas upgrading (0.29 kWh for each normal cubic meter of raw biogas sent to upgrading, i.e. 28 kWh/twaste). The electricity from the Italian grid satisfies the remaining energy consumption. The recovered heat is completely utilised for the internal necessities of the plant. The biogas upgrading unit includes preliminary stages of biogas drying and compression, which is responsible of most of electrical consumptions, and hydrogen sulphide removal, which requires 3.4 t/y of activated carbon (i.e., about 1 g for each normal cubic meter of treated raw biogas). The upgrading unit (Fig. 4) is equipped with a high-efficiency three-stage membrane separation system made of polyimide hollow fibres (Chen et al., 2017), which provides a CO₂ removal of 98.0% and a methane slip limited to 0.69% (Barbato, 2017). The base case configuration has three sources of emissions into atmosphere (Table 4): CHP system, biofilter, and upgrading unit. Air emissions from CHP system have been quantified based on the measured flow rate and average pollutant concentrations of the flue gas at the engine stack, also reported in Table 2. The biofilter receives the gas stream coming from the areas of biowaste stock and pre-treatment, and digestate processing, which is preliminary treated in a water scrubber, designed to operate in an environment with a low level of acidity, and able to remove dust, limit the picks of pollutant load, and moisturize the gas stream. Air emissions from the biofilter source derive from the values reported in the BREF document of European Union (JRC_EC, 2015). The emissions from biogas

## Page 7

upgrading unit (Fig. 4) are the off-gases, composed mainly of the carbon neutral biogenic \(CO_2\) (98.9%), and only for a small part (0.79%) of \(CH_4\). Table 4 summarises all the data reported above in terms of direct and avoided burdens, and it is the main part of the life cycle inventory Table. As mentioned, the impacts related to the utilisation of biomethane instead of diesel have been quantified on the basis of fuel consumptions and specific air emissions of the assumed vehicle fleet (Table 5). For the analysed biowaste-to-biomethane plant, the \(U_{biomethane}\) is equal to 96.0 \(m^3/N_{waste}\) in the base case scenario, considering the specific biogas production (140 \(m^3/N_{waste}\)) and the fraction of raw biogas (0.686) sent to upgrading. The recovery efficiency \(\eta_{biomethane}\) has been set equal to 0.518, taking into account the slip of methane and the removal of carbon dioxide and other impurities, during upgrading stage. The substitutability \(\alpha_{biomethane}\) diesel has been evaluated based on data of Table 5, which includes 50% of passenger cars (having a consumption of 4.56 \(m^3/N\) of biomethane or 2.62 kg of diesel for 100 km) and 50% of small rigid trucks (having a consumption of 22.2 \(m^3/N\) of biomethane or 13.1 kg of diesel 100 km). The obtained biomethane can be assumed all marketable (\(\pi_{diesel}\) equal to 1) since the Italian legislation will provide economic incentives only for a demonstrated utilisation as transportation fuel of the produced biomethane. Then, the product (\(U_{biomethane} \cdot \eta_{biomethane}\)) becomes diesel \(\pi_{diesel}\)) provides the distances (in km) covered by the assumed vehicle fleet by using biomethane, and not more by diesel. In the base scenario, these distances are 54,500 km for passenger cars and 11,200 km for small trucks (with reference to the functional unit), as it is reported in Table 4. In other words, a tonne of separately collected organic fraction of MSW leads to 49.7 \(m^3/N\) of biomethane, which in turn allow covering 112 km by small truck/bus and 545 km by passenger cars. The influence of the composition of vehicle fleet has been investigated in the sensitivity analysis included in the interpretation stage of the LCA.

4. Life cycle impact assessment

The normalised results of LCIA reported in Fig. 5 indicate that the impact categories that play a key role in the environmental performance of the system under analysis are those of GWP, NREP (non-renewable energy potential), RINP (respiratory inorganics potential), and, to a lesser extent, TECP (terrestrial ecotoxicity potential). All the total values for each impact category are negative (for GWP and NREP) or about zero, highlighting that the examined biowaste-to-biomethane plant implies a substantial reduction of the overall environmental impact. In other words, the avoided burdens related to the biomethane production and utilisation are larger than the direct and indirect burdens. The same figure quantifies the specific contributions of the different stages of the life cycle. Large part of the avoided impacts derives from the missed production of diesel (“from crude oil to diesel”) and avoided “tank-to-wheels” emissions for its utilisation in passenger cars and small rigid trucks (E4Tech, 2014; Ricardo-AEA, 2016). On the other hand, the corresponding contributions for the biowaste-to-biomethane production and biomethane utilisation in the same types of vehicles appear comparatively limited. The first are mainly related to the electricity consumptions (for the AD process and biogas upgrading) and to air emissions from the CHP. The contributions related to the utilisation of biomethane as transportation fuel are limited, and mainly related to the emissions of particulates and nitrous oxide, as shown for the main impact categories by the contribution analyses reported in the Appendix.

Fig. 6 shows the result of the comparative analyses between the four scenarios described in the Goal and Scope Definition, which are synthetically identified by the data listed in the first rows of Table 4. The plant configurations aimed to biomethane production (base scenario and scenarios 2 and 3) have the best environmental performances. GWP and NREP values in the base scenario are better than they are in scenario 1 (“only energy”), with an improvement up to 79% and 36%, respectively. The results related to the impact category of Respiratory inorganics are enough close to each other, even though the specific contributions have a different origin, as shown in Fig. 7. Therefore, they answer differently to the variation of some parameters, such as the composition of the national electric energy mix and that of vehicle fleet of interest, as discussed in the Interpretation stage. The scenario 1, “only energy”, shows a crucial role of exported electricity, for the avoided impacts related to the specific national mix, and of gas engine emissions, for the direct impacts related to the overall efficiency of the CHP unit. The scenario 2, “only biomethane”, has an environmental behaviour slightly worse than that of base case, with the avoided impacts reduced of 2.41% for GWP and 20.6% for NREP, as shown in Fig. 6. This means that the higher avoided impacts related to a larger biomethane production are partially balanced by direct and indirect impacts related to the internal energy consumptions satisfied by external energy sources (Fig. 7).

## Page 8

Table 4Direct and avoided burdens for the scenarios under analysis. All the data refer to the functional unit.

| Direct burdens | Base Scenario | Scenario 1 | Scenario 2 | Scenario 3 |
|----------------|--------------|------------|------------|------------|
|                | Case study   | Only energy| Only biomethane| No energy from grid|
| Biogas sent to CHP, \(m^3/h\) (%) | 183 (31) | 583 (100) | - | 283 (49) |
| Biogas sent to upgrading, \(m^3/h\) (%) | 400 (69) | - | 583 (100) | 300 (51) |

| Direct burdens | Base Scenario | Scenario 1 | Scenario 2 | Scenario 3 |
|----------------|--------------|------------|------------|------------|
|                | Case study   | Only energy| Only biomethane| No energy from grid|
| Pre-treatment and anaerobic digestion phases | 1 | 1 | 1 | 1 |
| Water (t) | 30 | 30 | 30 | 30 |
| Diesel (L) | 2,157 | - | 10,100 | - |
| Electric energy from the grid (kWh) | - | - | 33,760 | - |
| Thermal energy from natural gas boiler (MJ) | - | - | 15,31 | - |
| Solid residues to landfill, EWC 19.12.12 (t) | 15.31 | 15.31 | 15.31 | 15.31 |
| Solid digestate to landfill, EWC 19.06.04 (t) | 15.60 | 15.60 | 15.60 | 15.60 |
| CHP air emissions, \(t_{biogas}/d\) | 5.6 | 17.9 | - | 8.7 |
| NO\(_x\) (kg) | 10.6 | 33.6 | - | 16.3 |
| CO (kg) | 8.7 | 27.8 | - | 13.5 |
| TOC (kg) | 1.2 | 3.8 | - | 1.8 |
| PM (kg) | 0.1 | 0.3 | - | 0.2 |
| SO\(_2\) (kg) | 1.3 | 4.1 | - | 2.0 |
| HCl (kg) | 0.20 | 0.6 | - | 0.3 |
| Hg (kg) | 0.0003 | 0.001 | - | 0.0005 |
| HF (kg) | 0.02 | 0.06 | - | 0.03 |
| NH\(_3\) (kg) | 0.08 | 0.25 | - | 0.12 |
| Cd (g) | 0.8267 | 2.6 | - | 1.28 |
| PCDD (mg) | 0.0001 | 0.0004 | - | 0.0002 |
| PAH (g) | 2.9 | 9.1 | - | 4.4 |
| Sb (g) | 1.4 | 4.4 | - | 2.1 |
| As (g) | 1.4 | 4.4 | - | 2.1 |
| Co (g) | 1.4 | 4.4 | - | 2.1 |
| Cr (g) | 1.3 | 4.2 | - | 2.0 |
| Mn (g) | 2.1 | 6.8 | - | 3.3 |
| Ni (g) | 2.3 | 7.5 | - | 3.6 |
| Pb (g) | 1.4 | 4.4 | - | 2.1 |
| Cu (g) | 1.4 | 4.4 | - | 2.1 |
| Vn (g) | 1.4 | 4.4 | - | 2.1 |
| CO\(_2\) biogenic (t) | 8.2 | 26.2 | - | 12.7 |

| Biofilter air emissions | Base Scenario | Scenario 1 | Scenario 2 | Scenario 3 |
|----------------------|--------------|------------|------------|------------|
| NH\(_3\) (g) | 607.2 | 607.2 | 607.2 | 607.2 |

| Water emissions from liquid digestate treatment | Base Scenario | Scenario 1 | Scenario 2 | Scenario 3 |
|----------------------------------------|--------------|------------|------------|------------|
| CODM\(_{max}\) (kg) | 4.7 | 4.7 | 4.7 | 4.7 |
| BOD\(_5\) (kg) | 1.5 | 1.5 | 1.5 | 1.5 |
| Suspended solids (kg) | 0.30 | 0.30 | 0.30 | 0.30 |
| NH\(_4\) (kg) | 0.18 | 0.18 | 0.18 | 0.18 |
| Biogas upgrading unit, \(t_{treated\ biogas}/d\) | 12.3 | - | 17.9 | 9.2 |
| Activated carbon consumption (kg) | 9.71 | - | 14.2 | 7.29 |
| Activated carbon disposal (kg) | 11.43 | - | 16.7 | 8.57 |
| Electric energy from the grid (kWh) | 2,784 | - | 4,060 | - |

| Air emissions (off-gas) | Base Scenario | Scenario 1 | Scenario 2 | Scenario 3 |
|----------------------|--------------|------------|------------|------------|
| CH\(_4\) biogenic (kg) | 24 | - | 35 | 18 |
| CO\(_2\) biogenic (kg) | 8,235 | - | 12,009 | 6,176 |

| Biomethane utilisation | Base Scenario | Scenario 1 | Scenario 2 | Scenario 3 |
|----------------------|--------------|------------|------------|------------|
| Biomethane utilisation in passenger car (km) | 54,500 | - | 79,500 | 40,900 |
| Biomethane utilisation in small rigid truck (km) | 11,200 | - | 16,330 | 8,400 |

| Avoided burdens | Base Scenario | Scenario 1 | Scenario 2 | Scenario 3 |
|------------------|--------------|------------|------------|------------|
| Electric energy exported to the grid (kWh) | - | 15,400 | - | - |
| Diesel production and utilisation in passenger car (km) | 54,500 | - | 79,500 | 40,900 |
| Diesel production and utilisation in small rigid truck (km) | 11,200 | - | 16,330 | 8,400 |

5. Interpretation

In this stage, a sensitivity analysis investigates how the variation of some key parameters affects the results of the LCIA. Some of the parameters taken into account are peculiar for the analysed application, such as the composition of the vehicle fleet (percentage of passenger cars and small rigid trucks), utilisation of another transportation fuel instead of diesel as reference fuel in the comparative analysis, specific biomethane consumptions, and methane slip in the upgrading unit. The other considered parameters are more general, such as final destination of solid digestate, gas engine efficiency, and national electric energy mix.

Fig. 8 shows the normalised results for the three main impact categories as a function of different compositions of the vehicle fleet (from “100% passenger cars and 0% small trucks” to “0% passenger cars and 100% small trucks”). The examined variation of this parameter confirms that the scenarios with biomethane production are always better than that of “only energy” production, mainly in terms of GWP and NREP. The parameter affects to a limited extent the Non-renewable energy but remarkably more the categories of Global warming and Respiratory inorganics. In particular, the RINP remains in a range of low values, even though it improves (i.e. its value decreases) when more passenger cars compose the vehicle fleet, reaching the minimum value when no small trucks are in the fleet. This indicates that RINP is affected by the longer distances (and related avoided emissions) covered by biomethane cars,

## Page 9

Table 5Fuel consumptions of passenger cars and small rigid trucks with the specific air emissions utilised for the life cycle assessment. (Sources: Ricardo-AEA, 2016 Anderson, 2015; Ecoinvent, 2016).

| Biomethane | Diesel | Small car | Small truck |
|------------|--------|-----------|-------------|
| Passenger car | Small truck | Passenger car | Small truck |
| \( \text{m}^3/\text{N} \text{100 km} \) | \( \text{kg}/100 \text{km} \) | | |
| Fuel consumption\(^a\) | 4.56 | 22.2 | 2.62 | 13.1 |
| Air emissions from fuel utilisation | | | | |
| \( \text{CO}_2 \text{ fossil}^b \) | - | - | 1.07E+05 | 6.00E+05 |
| \( \text{CO} \text{ biogenic}^c \) | 1,290 | 350 | - | - |
| \( \text{CH}_4 \text{ fossil}^d \) | - | - | 0.60 | 3.0 |
| \( \text{CH}_4 \text{ biogenic}^d \) | 27.6 | 1,250 | - | - |
| \( \text{N}_2\text{O}^a \) | 0.64 | 109 | 4.0 | 4.0 |
| \( \text{NMVOC}^c \) | 50 | - | 13.2 | 17.5 |
| Hydrocarbons\(^c\) | 440 | 4,840 | 1.34 | 1.66 |
| \( \text{NOx}^a \) | 59 | 291 | 210 | 291 |
| \( \text{SO}_2^a \) | 0 | 0 | 0.46 | 1.91 |
| \( \text{PM}_{2.5}^a \) | 0.3 | 1.6 | 1.5 | 16.1 |
| Heavy metals\(^d\) | - | - | 0.16 | 0.20 |
| Aldehydes and ketones\(^d\) | - | - | 6.83 | 8.95 |

\(^a\) Ricardo-AEA, 2016. \(^b\) Anderson, 2015. \(^c\) Anderson, 2015; Ecoinvent, 2016. \(^d\) Ecoinvent, 2016.

which are 1091 km/t\(_{\text{waste}}\) in the case of 100% passenger cars, instead of 657 km/t\(_{\text{waste}}\) in the base case (545 km/t\(_{\text{waste}}\) by cars and 112 km/t\(_{\text{waste}}\) by trucks). On the other hand, GWP improves when more small trucks are present in the vehicle fleet, due to the avoided greenhouse gas emissions (Table 5), which in the diesel small trucks are strongly higher than in diesel passenger cars (600 g/km vs 107 g/km).

Table 6 lists the values of all the other parameters of the sensitivity analysis and reports the characterisation values for RINP, GWP and NREP. The results that determined a larger sensitivity on these three impact categories are also shown in Fig. 9, but in terms of a variation factor VF. The latter has been defined as the ratio between the result for the specific scenario investigated by the sensitivity analysis and that for the base case. There are limited effects for some parameters, such as the variation of distances covered by passenger cars and small trucks (±10%), methane slip from the upgrading unit (varied from 0.69% to 1%, with the related lower biomethane production), lower electric energy conversion efficiency of the CHP unit (varied from 38% to 30%), and the fate of solid digestate (sent to composting instead of landfilling). The latter considers an on-site treatment in bio cells, producing a compost that substitutes peat in horticulture and/or hobby gardening, but requires about 69 kWh for each tonne of treated solid digestate (JRC_EC, 2014; 2015). A lower efficiency of the CHP unit implies higher energy requirements from external sources for biomethane scenarios and a lower amount of exported electricity for the scenario “only energy”: these variations negatively affect all the results and particularly those of RINP for scenario 1. The utilisation of a fuel different from diesel in the comparative analysis shows various effects. When biomethane replaces fossil natural gas as transportation fuel for cars and trucks, the biomethane scenarios show no variation of GWP, an improvement of NREP, and a worsening of

Fig. 5. Normalised results of impact assessment for the biowaste-to-biomethane plant under analysis (base case scenario). The shaded rhombus indicates the total value for each impact category.

## Page 10

RINP (the latter being anyway small in terms of person*year). On the contrary, when biomethane replaces petrol, the biomethane scenarios greatly improve their performances, thanks to the higher avoided impacts related to the petrol production and utilisation, with VF in the range 1.5–3.3 for GWP and NREP (Fig. 9).

The variation of the national electric energy mix strongly affects all the scenarios with the exclusion of scenario 3 “no energy from grid”. The base case refers to the Italian electricity production, which is made of a rather balanced mix of 61% of non-renewable sources (oil 5%, coal 16%, and natural gas 40%) and 39% of renewable sources (hydroelectric 16%, biofuels and waste 8%, solar, wind and geothermal 15%), as reported by the International Energy Agency (IEA, 2017). The analysis considers two completely different mixes, those of Sweden and France (Table 7), which imply a lower utilisation of non-renewable sources and a predominant role of nuclear source, respectively. Anyway, both have a lower utilisation of fossil energy sources (1% for Sweden and 6% for France, against 61% for Italy); this implies lower avoided burdens related to the exported electric energy. Scenario 1 (“only energy”) is negatively affected by this variation, with results particularly worse for RINP (from 0.18 kg PM2.5 to more than 4 kg PM2.5, with VF up to 24). For the same scenario, NREP improves up to a VF = 2 with the French energy mix (from −9.72E+04 MJ primary to −18.2E+04 MJ primary), due to larger avoided burdens, and worsens with the Swedish mix (from −9.72E+04 MJ primary to −7.75E+04 MJ primary), due to smaller avoided burdens. The two scenarios of biomethane that utilise electricity from grid show improved RINP (for instance, in the base case, from 0.11 to about −1.20 kg PM2.5, with a VF of about −11) and GWP (for instance, in the base case, from −1.1E+04 kg CO₂ eq. to about −1.3E+04 kg CO₂ eq., with a VF of 1.2), as a direct consequence of the lower utilisation of fossil fuels. NREP varies slightly but differently for the two alternatives, showing an improvement with the Swedish mix (due to the larger utilisation of renewable sources) and a worsening with the French mix (due to the huge utilisation of nuclear source).

6. Conclusions

The study assesses the environmental sustainability of an anaerobic digestion process of a separately collected organic fraction of municipal solid waste, where the produced biogas is upgraded to biomethane for the road transport sector by means of a membrane separation unit instead that directly burned in a combined heat and power unit for energy generation.

An attributional, process-based life cycle assessment compares in detail some alternative configurations of the plant, based on data almost completely collected on the field or from official reports. The results indicate that the production of biomethane for road transport is always cleaner than the production of energy. The quantification of the (generally large) avoided impacts related to the utilisation of biomethane instead of diesel, petrol or fossil natural gas has been referred to a vehicle fleet, made of passenger cars and small rigid trucks, in different percentages.

Large part of the avoided impacts derives from the missed production of diesel and avoided “tank-to-wheels” emissions for its utilisation, while the corresponding contributions for the biowaste-to-biomethane production and biomethane utilisation in the same types of vehicles are rather limited. In particular, the biomethane scenarios largely improve the impact categories of global warming and non-renewable energy, with reference to the scenario with only energy production from the biogas, with variation in the ranges 58–79% and 8–36%, respectively.

Some parameters could affect the results of the life cycle impact assessment. A different composition of the vehicle fleet does not change the assessed better sustainability of the configurations with biomethane production. The utilisation of a fuel different from diesel in the comparative analysis shows various effects. When the substituted fuel is the fossil natural gas, the biomethane scenarios

## Page 11

Fig. 7. Comparison between the normalised results of life cycle impact assessment for the base scenario, scenario 1 ("only energy") and scenario 2 ("only biomethane"). The shaded rhombus indicates the total normalised value for each impact category.

## Page 12

show an improvement in the impact category of non-renewable energy, and a worsening in the (anyway low) values of respiratory inorganics. On the contrary, when biomethane replaces petrol, the biomethane scenarios have better performances, with large improvement of global warming and non-renewable energy potentials (up to 170%), thanks to the higher avoided impacts related to the petrol production and utilisation.

The analysis provides a detailed inventory of useful information and data, which can help policy-makers, planners and operators for a correct definition of a sustainable management of the separately

### Table 6
Sensitivity analysis for all the considered scenarios as a function of some parameters.

| Reference Value | RINP, kg PM2.5 | GWP, kg CO₂ eq. | NREP, MJ primary |
|------------------|----------------|----------------|----------------|
|                  | Base case 1 | Scen. 1 | Scen. 2 | Base case | Scen. 1 | Scen. 2 | Scen. 3 | Base case | Scen. 1 | Scen. 2 | Scen. 3 |
|                  | 0.11 | 0.18 | 0.66 | 0.32 | -1.08E+04 | -6.03E+03 | -1.05E+04 | -9.51E+03 | -1.32E+05 | -9.72E+04 | -1.05E+05 | -1.23E+05 |
| Specific sensitivity parameters | | | | | | | | | | | | | |
| +10% travelled km by pass. cars with biomethane as fuel | 0.003 | - | 0.36 | 0.17 | -1.12E+04 | - | -1.15E+04 | -1.00E+04 | -1.38E+05 | - | -1.17E+05 | -1.29E+05 |
| -10% travelled km by pass. cars with biomethane as fuel | 0.41 | - | 0.96 | 0.47 | -9.93E+03 | - | -9.55E+03 | -9.02E+03 | -1.22E+05 | - | -9.33E+04 | -1.16E+05 |
| +10% travelled km by small trucks with biomethane as fuel | 0.10 | - | 0.50 | 0.24 | -1.13E+04 | - | -1.15E+04 | -1.00E+04 | -1.38E+05 | - | -1.17E+05 | -1.29E+05 |
| -10% travelled km by small trucks with biomethane as fuel | 0.32 | - | 0.82 | 0.40 | -9.86E+03 | - | -9.46E+03 | -8.98E+03 | -1.21E+05 | - | -9.30E+04 | -1.16E+05 |
| Higher methane slip in the upgrading (1%) | 0.12 | - | 0.53 | 0.33 | -1.07E+04 | - | -1.06E+04 | -9.44E+03 | -1.32E+05 | - | -1.08E+05 | -1.22E+05 |
| Biomethane replaces fossil methane as transportation fuel | 0.97 | - | 1.77 | 0.89 | -1.02E+04 | - | -9.95E+03 | -9.23E+03 | -1.92E+05 | - | -1.96E+05 | -1.69E+05 |
| Biomethane replaces petrol as pass. car fuel | -0.51 | - | -0.38 | -0.21 | -1.83E+04 | - | -2.18E+04 | -1.53E+04 | -2.92E+05 | - | -3.42E+05 | -2.45E+05 |
| General sensitivity parameters | | | | | | | | | | | | | |
| Solid digestate to post-composting | 0.86 | 0.93 | 1.32 | 1.02 | -1.01E+04 | -5.57E+03 | -1.00E+04 | -8.98E+03 | -1.24E+05 | -9.12E+04 | -9.90E+04 | -1.15E+05 |
| Lower CHP electric energy conversion efficiency (30%) | 0.75 | 1.91 | - | 1.15 | -9.84E+03 | -1.52E+02 | - | -8.34E+03 | -1.19E+05 | -1.82E+05 | - | -1.06E+05 |
| Swedish electric energy mix | -1.26 | 4.46 | -3.42 | - | -1.28E+04 | 4.03E+02 | -1.67E+04 | - | -1.39E+05 | -7.75E+04 | -1.27E+05 | - |
| French electric energy mix | -1.20 | 4.29 | -3.26 | - | -1.26E+04 | -1.52E+02 | -1.62E+04 | - | -1.05E+05 | -1.82E+05 | -3.07E+04 | - |

show an improvement in the impact category of non-renewable energy, and a worsening in the (anyway low) values of respiratory inorganics. On the contrary, when biomethane replaces petrol, the biomethane scenarios have better performances, with large improvement of global warming and non-renewable energy potentials (up to 170%), thanks to the higher avoided impacts related to the petrol production and utilisation.

The analysis provides a detailed inventory of useful information and data, which can help policy-makers, planners and operators for a correct definition of a sustainable management of the separately

## Page 13

Fig. 9. Sensitivity analysis for all the considered scenarios, in terms of a variation factor \(\text{VF}\), which transforms the base case value in that related to the modified parameter: \(\text{VF} = 1\) indicates no variation; some variations occur when \(\text{VF} = <1\) or \(\text{VF} > 1\); and a negative value of \(\text{VF}\) changes the potential impact from positive to negative or viceversa.

## Page 14

Table 7  
National electricity production mixes utilised in the sensitivity analysis (Source: IEA, 2017).  

|    | Italy | Sweden | France |
|---|---|---|---|
| Non-renewable sources; % | 61    | 36    | 84    |
| Oil    | 5    | —    | —    |
| Coal    | 16    | 1    | 2    |
| Natural gas    | 40    | —    | 4    |
| Nuclear    | 0    | 35    | 78    |
| Renewable sources, % | 39    | 64    | 16    |
| Hydroelectric    | 16    | 47    | 10    |
| Biofuel and waste    | 8    | 7    | 1    |
| Solar, wind and geothermal | 15 | 10 | 5 |

collected organic fraction of municipal solid waste. The quantification of potential impacts in a life cycle perspective emphasises the environmental advantages connected to the utilisation of bio- methane as road transport fuel in substitution of fossil fuels.

Acknowledgments

The authors gratefully acknowledge Foglia Umberto s.r.l. and, in particular, Marco Piancatelli, which supported the study by providing the official measurements related to the anaerobic digestion plant and the technical information of all the components of the facility.

Appendix A. Supplementary data

Supplementary data related to this article can be found at https://doi.org/10.1016/j.jclepro.2017.10.320.

References

Adelt, M., Wolf, D., Vogel, A., 2011. LCA of biomethane. J. Nat. Gas. Sci. Eng. 3, 646–650.  
Anderson, L.G., 2015. Effects of using renewable fuels on vehicle emissions. Renew. Sust. Energy Rev. 47, 162–172.  
Arena, U., Di Gregorio, F., 2014. A waste management planning based on substance flow analysis. Res. Cons. Rec. 85, 54–66.  
Barbato, L., 2017. Personal Communication. Prodeval, Italia.  
Bauer, F., Hultenberg, C., Persson, T., Tamm, D., 2013. Biogas upgrading – review of commercial technologies. SGC Rapp. 270. http://vaw.griffel.net/filer/C_SGC2013-270.pdf. (Accessed 11 September 2017).  
Campuzano, R., Gonzalez-Martinez, S., 2016. Characteristics of the organic fraction of municipal solid waste and methane production: a review. Waste Manag. 54, 3–12.  
Cavinato, C., Bolzonella, D., Pavan, P., Fatone, F., Cecchi, I.F., 2013. Mesophilic and thermophilic anaerobic co-digestion of waste activated sludge and source sorted biowaste in pilot- and full-scale reactors. Renew. Energy 55, 260–265.  
Chen, X.Y., Kaliaguine, S., Rodrigue, D., 2017. A comparison between several commercial polymer hollow fiber membranes for gas separation. J. Memb. Separ. Tech. 6, 1–15.  
Clift, R., Doig, A., Finnveden, G., 2000. The application of life cycle assessment to integrated waste management. Part 1. Methodology. Trans. IchemE 78/B, 279–287.  
D. Lgs 152, 2006. Norme in Materia Ambientale (in Italian). Italian Official Gazette n. 88–14 Avril 2006–SO n. 96, annex 5, table III.  
Di Maria, F., Micale, C., Contini, S., Morettini, E., 2016. Impact of biological treatments of bio-waste for nutrients, energy and bio-methane recovery in a life cycle perspective. Waste Manag. 52, 86–95.  
DM 27-09-10, 2010. Definizione dei criteri di ammissibilità dei rifiuti in discarica, in sostituzione di quelli contenuti nel decreto del Ministro dell'ambiente e della tutela del territorio 3 agosto 2005 (in Italian). Italian Official Gazette n. 281-1 December 2010.  
DM 5046, 2016. Criteri e norme tecniche generali per la disciplina regionale dell'utilizzazione agronomica degli effluenti di allevamento e delle acque reflue, nonché per la produzione e l'utilizzazione agronomica del digestato (in Italian). Italian Official Gazette n. 90–25 February 2016, Clause: 21-26.  
E4Tech, 2014. Advanced Biofuel Feedstocks – an Assessment of Sustainability. Framework for Transport-related Technical and Engineering Advice and Research (PPRO 04/45/12). http://www.gov.uk/government/uploads/system/uploads/attachment_data/file/277436/feedstock-sustainability.pdf. (Accessed 11 September 2017).  
Ecoinvent, 2016. The Life Cycle Inventory Data Version 3.2. Swiss Centre for Life Cycle Inventories.  
Evangelisti, S., Lettieri, P., Borello, D., Clift, R., 2014. Life cycle assessment of energy from waste via anaerobic digestion: a UK case study. Waste Manag. 34, 226–237.  
Fava, F., Totaro, G., Diels, L., Reis, M., Duarte, J., Beserra Carioca, O., Poggialardo, H.M., Sommer Ferreira, B., 2015. Biowaste biorefinery in Europe: opportunities and research & development needs. New Biotechnol. 32/1, 100–108. https://doi.org/10.1016/j.nbt.2013.11.003.  
Hermann, B.G., Debeer, L., De Wilde, B., Blok, K., Patel, M.K., 2011. To compost or not to compost: carbon and energy footprints of biodegradable materials' waste treatment. Polym. Degrad. Stabil. 96, 1159–1171.  
IEA, 2017. International Energy Agency. Energy Statistics. https://www.iea.org/media/countries/Italy.pdf. (Accessed 11 September 2017). https://www.iea.org/media/countries/france.pdf. https://www.iea.org/media/countries/sweden.pdf.  
IEA-Bioenergy, 2010. Utilisation of Digestate from Biogas Plants as Biofertiliser. Report IEA Bioenergy Task 37. http://americanbiogasouncil.org/adCoProductsResources/IEA_digestate_Use_manual.pdf. (Accessed 11 September 2017).  
ISO, 2006. Environmental Management-life Cycle Assessment-requirements and Guidelines, frst ed. ISO; Geneva, 2006. ISO 14044; 2006–2007-01.  
ISWA, 2015. Circular Economy. Carbon, Nutrients and Soil. Report 4. https://www.iswa.org/fileadmin/galleries/Task_Forces/Task_Force_Report_4.pdf. (Accessed 11 September 2017).  
Jolliet, O., Margni, M., Charles, R., Humbert, S., Payet, J., Rebitzer, G., Rosenbaum, R., 2003. IMPACT 2002+: a new life cycle impact assessment methodology. Int. J. LCA 8 (6), 324–330.  
JRC-EC, 2010. ILCD Handbook: Analysis of existing Environmental Impact Assessment methodologies for use in Life Cycle Assessment. Joint Research Centre of the European Commission. http://eplca.jrc.ec.europa.eu/uploads/ILCD-Handbook-LCIA-Background-analysis-online-12March2010.pdf (Accessed 11 September 2017).  
JRC_EC, 2014. End-of-waste Criteria for Biodegradable Waste Subjected to Biological Treatment (Compost & Digestate): Technical Proposals. Joint Research Centre of the European Commission. http://ftp.jrc.es/EURdoc/JRC87124.pdf. (Accessed 11 September 2017).  
JRC_EC, 2015. Best Available Techniques (BAT) Reference Document for Waste Treatment. Joint Research Centre of the European Commission-Institute for Prospective Technological Studies Sustainable Production and Consumption Unit European IPPC Bureau. Draft 1, December 2015.  
Khalid, A., Muhammad, M., Anjum, M., Mahmood, T., Dawson, L., 2011. The anaerobic digestion of solid organic waste: review. Waste Manag. 31, 1737–1744.  
Leonzio, G., 2016. Upgrading of biogas to bio-methane with chemical absorption process: simulation and environmental impact. J. Clean. Prod. 131, 364–375.  
Lombardi, L., Carnevale, E.A., Corti, A., 2015. Comparison of different biological treatment scenarios for the organic fraction of municipal solid waste. Int. J. Env. Sci. Tech. 12/1, 1–14.  
Mata-Alvarez, J. (Ed.), 2003. Biomethanization of the Organic Fraction of Municipal Solid Wastes. IWA Publishing, London (UK). ISBN: 1 900

## Page 15

Environ.I Sci. 35, 881–889. Tuck, C.O., Perez, E., Horvath, I.T., Sheldon, R.A., Poliakoff, M., 2012. Valorization of biomass: deriving more value from waste. Science 337, 695–699. Vadenso, C., Hellweg, S., Astrup, F.T., 2017. Let's Be clear(er) about substitution. J. Ind. Ecol. 21 (5), 1078–1089. Xu, Y., Huang, Y., Wu, B., Zhang, Z., Zhang, S., 2015. Biogas upgrading technologies: energetic analysis and environmental impact assessment. Chin. J. Chem. Eng. 23, 247–254. Yoshida, H., Gable, J.J., Park, J.K., 2012. Evaluation of organic waste diversion alternatives for greenhouse gas reduction. Res. Cons. Rec. 60, 1–9. Zhang, R., El-Mashad, H.M., Hartman, K., Wang, F., Liu, G., Choate, C., Gamble, P., 2007. Characterization of food waste as feedstock for anaerobic digestion. Biores. Techn 98, 929–935.

