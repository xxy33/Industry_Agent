## Page 1

Life cycle greenhouse gas emission assessment of pyrolysis-based chemical recycling of post-consumer waste: focus on feedstock composition, oil processing and balancing consistency

Katina Krell a, Florian Keller a,*, Martin Gräbner a,b,c

a Institute of Energy Process Engineering and Chemical Engineering (IEC), TU Bergakademie Freiberg (TUBAF), Fuchsmuhelenweg 9D, 09599 Freiberg, Germany
b Fraunhofer Institute for Ceramic Technologies and Systems IKT, Energy and Process Engineering – Circular Carbon Technologies, Fuchsmuhelenweg 9D, 09599 Freiberg, Germany
c Center for Efficient High Temperature Processes and Materials Conversion (ZeHS), TU Bergakademie Freiberg (TUBAF), Winklerstraße 5, 09599 Freiberg, Germany

ABSTRACT

Pyrolysis-based chemical recycling (P-CR) of non-recyclable plastic containing waste to generate chemical feedstock is a developing alternative to conventional treatment options. Currently, polyolefin-rich waste fractions (MPO) are primarily targeted, which represent only a fraction of plastics in post-consumer waste and possibly compete with direct mechanical recycling. In this investigation, treatment options of residual fractions from mechanical sorting of lightweight packaging waste (LWP) in mixed polyolefins, mixed plastics and sorting residues are assessed in terms of greenhouse gas (GHG) emissions. The focus is placed on the varying composition depending on sorting plant configuration and the subsequent impact on the pyrolysis and oil processing steps, while maintaining consistency in mass, element and enthalpy balances. Applied methods include the component-specific material flow balancing of the mechanical recycling process using EASETECH and thermodynamic modelling of pyrolysis oil treatment using Aspen Plus. Results show that the application of P-CR instead of incineration with energy recovery of sorting residual fractions can potentially enable GHG reductions up to 435 kg CO\(_2\)eq ton\(^{-1}\) LWP processed. The specific GHG reduction potential by CR application of different fractions varies between 0.74 and 1.33 kg CO\(_2\)eq kg\(^{-1}\) fraction, while the respective sorting yield determines the total reduction potential. Mechanical recycling is shown to be superior to chemical recycling under all circumstances if applicable, including for recovered MPO fractions. Sensitivity analysis reveals critical process balancing parameters, including the electricity mix, substitution factors for mechanical recycling, energy efficiency of waste incineration and oil treatment hydrogen demand.

1. Introduction

Chemical recycling describes a group of processes and process pathways to convert carbonaceous waste via chemical or thermochemical processes into precursors or feedstock for chemical production. Its objective is to increase the sustainability of waste treatment systems by integration of waste fractions that are beyond the limitations of conventional mechanical recycling, either in form of not mechanically treatable primary waste types or residual fractions from the mechanical recycling process. The limits of mechanical recycling on a systemic level are well assessed (Brouwer et al., 2020; Klotz et al., 2022), as well as the potentially significant impact of the complementary application of chemical recycling (Keller et al., 2022c; Klotz et al., 2024; Lase et al., 2023).

Chemical recycling processes and technologies can be differentiated by the type of (thermo-) chemical conversion, the addressed primary product and its integration, as well as the applicable waste fraction and their associated process characteristics. Main process types include depolymerization, liquefaction/pyrolysis and gasification (Keller et al., 2022b; Maisels et al., 2022).

Pyrolysis-based chemical recycling refers to the thermochemical conversion without a reaction agent primarily into a liquid product,

Abbreviations: BC, Beverage cartons; CHP, Combined heat and power; CR, Chemical recycling; DSD, Germany’s dual waste management system (Duales System Deutschland); ER, Energy recovery; F, Feedstock fraction; GHG, Greenhouse gas; GWP, Global warming potential; LCA, Life cycle assessment; LDPE, Low-Density Polyethylene; LPG, Liquified Petroleum Gas; LWP, Lightweight packaging waste; MPO, Mixed polyolefins; MPW, Mixed plastic waste; MR, Mechanical recycling; NIR, Near-infrared; P, Product fraction; PC, Polycarbonate; PE, Polyethylene; PET, Polyethylene terephthalate; PLA, Polylactic acid; PMix, Mixed plastics; PP, Polypropylene; PS, Polystyrene; PUR, Polyurethane; PVC, Polyvinyl chloride; RDF, Refuse-derived fuel; SF, Substitution factor; SM, Supplementary material; SR, Sorting residues; TRL, Technology Readiness Level; WE, Waste-to-energy.

* This article is part of a special issue entitled: ‘WtR in solid WM’ published in Waste Management.

* Corresponding author.

E-mail address: florian.keller@iec.tu-freiberg.de (F. Keller).

https://doi.org/10.1016/j.wasman.2025.115090

Received 17 December 2024; Received in revised form 16 June 2025; Accepted 19 August 2025

Available online 26 August 2025

0956-053X/© 2025 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

which can be applied as a chemical feedstock, especially for steam cracking. Quality and yield of the pyrolysis oil (as well as side products in pyrolysis gas and solid residue/char) are determined by the composition of the feedstock, the reaction conditions (temperature, pressure, heating rate), the reactor type and presence of catalyst (Abbas-Abadi et al., 2023; Eschenbacher et al., 2022). Waste pyrolysis is currently in the stage of industrial implementation, with a multitude of projects in planning and construction with waste treatment capacities up to 90,000 tonnes per year, albeit few facilities over 5000 t/y in actual operation (Helf and Gräbner, 2023). Nearly all demonstrated pyrolysis technologies are focused on the conversion of primarily polyolefin mixed plastic waste fractions (mixed polyolefins, MPO) with only minor applicable contents of other polymers (specific restrictions on PVC and PET) or non-polymers. While the restriction on MPO application leads to a strong pyrolysis process performance (liquid product yield and quality, low corrosion/clogging tendency) compared to other feedstock, it comes with economic and legislative issues.

Conventional sorting facilities for post-consumer plastic-rich packaging waste produce various residual fractions containing non-recoverable plastics depending on the plant equipment and configuration. Besides MPO, these can include mixed plastic waste (MPW) and sorting residues, which are conventionally applied as fuel in waste-to-energy (WtE) or cement plants (Picuno et al., 2021). This limits the applicable feedstock pool (Shell, 2024) or demands significant additional efforts to recover polyolefin-rich fractions, leading to increasing involvement of chemical companies in waste treatment (LyondellBasell, 2024; OMV, 2023), but also increasing feedstock costs. Further, MPO have value for direct mechanical recycling applications (Demets et al., 2021; Huysveld et al., 2022), meaning its application for chemical recycling might be in conflict with the waste hierarchy (European Commission, 2018) and environmentally disadvantageous.

Alternatively, mixed plastic-containing waste fractions can be applied directly in pyrolysis. Only few commercial technology providers have documented efforts of mixed waste application (Biessey et al., 2023; Qureshi et al., 2020); technology examples include Carbolig, Shell IH2 and APChemi (C. S. Laxminarasimhan, 2018; Haupts, 2020; Nova Institute, 2020). Potential issues include feeding difficulties, corrosion and fouling in the pyrolysis reactor especially from PVC and PET contents and significantly lower product oil quality in terms of hydrocarbon saturation and impurity contents, which require higher oil treatment demands to achieve product oil qualities suitable for application as steam cracker feedstock (Kusenberg et al., 2023; Kusenberg et al., 2022b).

For practical applications, functional dependencies can be expected between various aspects of the mechanical and pyrolysis-based chemical recycling value chain, including (1) the composition of plastic-containing waste, (2) the mechanical sorting and recycling process configuration and depth, (3) the resulting yields and compositions of the mechanical recycling residues that can be subject of pyrolysis, (4) the resulting yield and composition of pyrolysis oil and (5) the required treatment effort to supply a suitable steam cracking feedstock.

The environmental impact of the application of pyrolysis-based chemical recycling was frequently addressed in scientific investigations, overviews are given in (Davidson et al., 2021; Keller et al., 2022b; Laura Pires Costa et al.). While the applicable assessment framework and policy instruments are an ongoing focus of discussion (Larrain et al., 2024; Lee et al., 2023; Tonini et al., 2021), common findings include the environmental advantage of the application of pyrolysis compared to incineration and landfilling (García-Gutiérrez et al., 2025; Hermanns et al., 2023; Jeswani et al., 2021; Keller et al., 2022d; Keller et al., 2022b). Several investigations consider mechanical recycling and pretreatment steps before pyrolysis (Civancik-Uslu et al., 2021; Volk et al., 2021) and post-pyrolysis hydrocoprocessing steps to generate a naphtha equivalent (Gracida-Alvarez et al., 2023; Jeswani et al., 2021). In most studies including mechanical and chemical recycling, mechanical recycling is shown to be preferential to chemical recycling from a global warming perspective, albeit this outcome can vary with applied assessment framework, especially the considered polymer type and the virgin plastic substitution ratio of recyclates from mechanical recycling (Civancik-Uslu et al., 2021; García-Gutiérrez et al., 2025; Jeswani et al., 2021; Volk et al., 2021).

Previous investigations primarily apply fixed input–output balances for inventory modelling for the individual process steps. Despite the high possible data reliability depending the balance source (industrial plant, experimental etc.), static process balances fail to capture the impact of the previously described functional dependencies on the environmental impact of mechanical and chemical recycling. This understanding might be necessary to identify environmentally preferential process and utilization pathways and to incentivize the industrial implementation of these.

Therefore, the presented investigations focus on the generation and application of consistent material, elementary and energy/enthalpy balances during life cycle inventory generation for main process steps of the mechanical and chemical recycling process pathway in mechanical sorting, residue fraction pyrolysis and pyrolysis oil processing, and to maintain consistency during the comparison of various process variations. As these process balances are not available from industrial/commercial data sources, variable inventories are generated via materialspecific mass flow balancing, integration and combination of available experimental balances and thermodynamic modelling.

The investigation aims to demonstrate the effect of the depth of mechanical waste sorting on the subsequent chemical or thermal utilization of residual sorting fractions and to identify preferential waste processing configurations from a greenhouse gas reduction perspective.

2. Materials & methods

2.1. Goal and scope definition

The objective of the investigation is the evaluation of the environmental impact of various treatment options for post-consumer light-weight plastic (LWP) waste, using a life cycle assessment (LCA) with focus on the global warming impact. Considered waste treatment options include mechanical recycling, pyrolysis-based chemical recycling (CR) and waste incineration with energy recovery (ER). Inventory system boundaries and the considered process elements of the foreground system are shown in Fig. 1. Principal process steps include:

2.1.1. Sorting

The sorting process separates LWP waste into target fractions for further processing. Packaging polymers and non-plastic components are recovered for mechanical recycling. Residual plastic-containing fractions (mixed plastics and sorting residues) are considered for secondary treatment by chemical recycling or thermal treatment.

2.1.2. Pyrolysis-based chemical recycling (pyrolysis & oil treatment)

Pyrolysis-based chemical recycling primarily targets to generate a liquid steam cracker feedstock (naphtha equivalent) from residual sorting fractions. The pyrolysis process yields gas, oil and solid residue. The pyrolysis gas is combusted to generate the required process heat of the pyrolysis process; solid residue is considered a waste stream for thermal treatment. Oil treatment is considered to process pyrolysis oil to meet steam cracker specifications, including hydrotreating for hydrogenation of unsaturated hydrocarbons heteroatoms and removal of heteroatoms as well as hydrocracking to achieve a suitable boiling range.

2.1.3. Waste incineration

Thermal waste treatment serves as an alternative treatment option to chemical recycling for residual fractions from LWP sorting and for the treatment of solid residue from the pyrolysis process. Incineration is applied for energy recovery in form of electricity.

## Page 3

The functional unit is defined as the treatment of 1 tonne of light-weight packaging (LWP) waste under case study conditions of Germany. Three possible mixed residual fractions from material sorting with varying composition are considered for chemical recycling: Sorting residues (SR), Mixed plastics (PMix), and Mixed polyolefins (MPO). The aim of this investigation is to investigate the impact of scenario-based variations within the described system on GWP of LWP treatment: (1) the impact of the sorting depth, (2) the impact of utilizing the mixed fractions (MPO, PMix, SR) by mechanical, chemical, or thermal processes.

Therefore, different assessment cases are defined which vary in initial LWP sorting and the utilization of sorting residual fractions. An overview is given in Table 1. C0–C2 indicate three sorting plant configurations which vary in terms of the recovery of materials for mechanical recycling and the differentiation of residual fractions. The configurations are further explained in chapter 2.2.1. ER and CR indicate energy recovery and chemical recycling, respectively. Unless indicated otherwise, all residual fractions are uniformly treated by ER or CR. For one configuration (C2), material utilization options for individual residual fractions are compared (chemical recycling for PMix and SR; chemical and material recycling for MPO) to an ER benchmark.

The presented investigation addresses specific conceptual questions in the mechanical and chemical recycling process balancing and assessment, with a focus on closing material, elemental, and energy/enthalpy balances and demonstrating the impact of differences in waste composition. Several aspects related to process development and realization of chemical recycling processes are neglected, which can be essential for a holistic assessment, but are beyond the scope of this investigation. Some missing aspects are addressed in the following. The inventory source type (modelling, experimental, plant data) or the development and process implementation status and its associated impact on the process balance (prospective LCA) are not considered. Pyrolysis-specific aspects of process scaling are only sporadically assessed in previous investigations (Gracida-Alvarez et al., 2023; Keller et al., 2022b), but may include product yield changes, plant energy efficiency and integration (heat loss and gas utilization) and auxiliary energy demands. The type and scale of the pyrolysis process are not taken into account due to the lack of process data for various pyrolysis feedstock; the focus for pyrolysis balances generation lies on sources with comparable temperature and pressure conditions for the considered experimental data. All process balances are scaled linearly. The potential impairment or damage to pyrolysis processes caused by waste components, including minerals, metals, PVC and PET is not considered. Only quantitatively major elemental oil impurities, such as oxygen (O),

## Page 4

nitrogen (N), and sulfur (S), are considered; other potentially significant impurities, especially metals, are neglected due to data limitations, but may be critical for the technological viability of the concepts (Kusenberg et al., 2023). No constraints are imposed on the feasibility or achievable degree of removal of heteroatoms or the saturation of hydrocarbons during oil hydrotreating, which is a key subject for industrial pyrolysis oil upgrading units (Snow et al., 2024). Also, potential catalyst poisoning effects in hydrotreating units due to high and unusual contaminant contents, as well as mitigation steps e.g. by filtration or adsorption (Kusenberg et al., 2022a), are not considered. Chemical recycling feedstock transportation is neglected, but was shown previously to have minor environmental impact (Gracida-Alvarez et al., 2023; Voss et al., 2023). Direct fugitive emissions are not considered for any of the balanced processes. Lastly, thermal waste treatment with energy recovery is considered as a conventional treatment reference in form of waste-to-electricity to limit the assessment boundaries to relevant aspects; while other waste-to-energy configurations in form of a heat or combined heat and power (CHP) plant may be environmentally preferential depending on the reference energy supply sources and heat offtake options in a specific case.

2.2. Life cycle inventory

Life cycle inventory generation requires balancing of the considered LWP treatment process steps, including sorting and mechanical recycling, pyrolysis-based chemical recycling and incineration-based thermal treatment. Associated with the study outline, various configurations of the initial LWP sorting process are assessed, which lead to differing yields and compositions of the residual fractions (MPO, PMix and SR). Consequently, yield and composition impact the process balances of subsequent chemical or thermal processing of these fractions. To ensure mass, elementary and energy/enthalpy consistency during life cycle inventory generation, a combination of modelling tools and approaches is applied, which are discussed in the following.

2.2.1. Sorting & recyclate recovery

The sorting models of light-weight packaging (LWP) sorting plants are generated with EASETECH, an LCA modeling tool developed and maintained by the Technical University of Denmark (Clavreul et al., 2014; Lodato et al., 2020), to determine the material composition of product fractions (recyclables to material recycling) and residual fractions (MPO, PMix and SR). Waste streams are modeled as heterogeneous material flows consisting of different waste components. Characteristics of individual waste components (including elementary compositions and heating value) are applied from the included database or added individually.

An exemplary LWP composition is assumed as the feedstock, which remains constant across all examined cases. The share of the individual target fractions in the LWP feedstock (F) and in product fractions after sorting (P) for one exemplary balance is illustrated in Fig. 2. The detailed composition is given in S8 of the SM (supplementary material).

The LWP sorting model is based on a reference investigation (Cimpan et al., 2016), which examined sorting plants of varying complexity. The defined “advanced configuration” represents the state of the art and therefore serves as a basis for the sorting model. The structure of the model consists of various conditioning and sorting steps, including size and density-based separation, metal separation and near infrared sensor-based separation (NIR) of plastic types. The sorting of individual fractions at each sorting stage is simulated using separation factors derived from literature sources (Bilitewski et al., 2010; Ip et al., 2018; Kleinhans et al., 2021; Lase et al., 2022; Raymond, 2017; Tanguay-Rioux et al., 2021; Tanguay-Rioux et al., 2022). Individual modelling assumptions and separation factors are given in S1 of the SM.

In order to evaluate the impact of the sorting depth, three different sorting configurations are set up. All block diagrams of the three sorting configurations can be found in S1 of the SM.

• CO (minimal sorting):

This configuration resembles waste pretreatment facilities that are applied for the production of refuse-derived fuel for energy recovery in industrial or coal power plants (Sarc et al., 2016). No plastics are recovered for mechanical recycling; after shredding only ferrous and non-ferrous metals are removed. It is considered to produce a possible feedstock for thermal or thermochemical conversion as the single product with minimal sorting effort and maximum mass yield.

• C1 (without MPP sorting):

This configuration resembles a state-of-the-art process configuration (Cimpan et al., 2016) capable of recovering plastics in PE, PP, PS and PET, in addition to non-plastic value fractions. Residual plastics are primarily collected as mixed plastics, while sorting residue contains all non-recoverable contents. The LWP feed undergoes several conditioning and sorting stages, including screening, ballistic separation, air classifiers, ferrous and non-ferrous metal removal and NIR-based plastic sorting. In total, eleven NIR scanners are employed.

• C2 (with MPP sorting):

Configuration C2 is based on C1 in terms of the individual conditioning and sorting steps, but adds the recovery of a mixed

Fig. 2. Composition of LWP waste and sorting fractions (F – fraction, P – product, Fe – ferrous metals, NFe – non-ferrous metals).

## Page 5

polyolefins (MPO) fraction from mixed plastics by application of two additional NIR scanners.

The sorting process yields different separated fractions with specific yields and purities that meet the requirements of the DSD (The Green Dot, 2024)). Among the target fractions are the main packaging polymers PE, PP, PS and PET, which undergo mechanical recycling. The residual mixed fractions PMix, MPO and SR consist of plastic components that cannot be separated or contain contents of non-plastic impurities. The composition and calorific value of these fractions depend on several factors, including the separation efficiency of the applied sorting technologies and the composition of the input material. In accordance with reference values (Christiani, 2017; Lobbe, 2017; MEILO, 2019), the reference configuration C1 displays yields of SR and PMix of 40.0 wt% and 9.0 wt% of the input mass, respectively. The yields and compositions of all product fractions for the considered sorting configurations can be found in S2 of the SM.

For the recovered target fractions, a drying step is considered using a natural gas burner. It is assumed that plastic foils (LDPE), PE, PP, PS and PET are further granulated by shredding, extrusion and pelletizing with a material loss of 3 wt%. The energy requirement is documented in S3 of the SM. In addition, S3 includes assumptions for subsequent processes of other target fractions such as paper recycling and beverage carton recycling. The functional quality of each recycled fraction is considered based on the substitution factor (SF), which refers to the ratio at which recycled material can replace virgin material in a given application without loss of performance. Recycled materials often exhibit quality differences due to degradation and contamination, which can affect their physical and chemical properties. Impurities, additives and residues may lead to color inconsistencies, haziness or inclusions, limiting their applicability in high-end consumer products (Demets et al., 2021). A distinction can be made between technical and market substitution. Technical substitution is focused on feasibility and performance in terms of their physical and chemical properties. It states whether recycled plastics can technically perform the same functions as the materials they replace (Rigamonti et al., 2020). Market substitution is focused on acceptance and economic viability, assessing whether recycled plastics can gain traction in the market given economic, regulatory and social factors (Huysveld et al., 2022). S3 in the SM presents SF ranges for each relevant fraction and the applied values.

2.2.2. Pyrolysis-based chemical recycling

Pyrolysis-based chemical recycling includes process steps required to generate a naphtha equivalent meeting steam cracker specifications from residual fractions of the sorting process. The methodology of life cycle inventory generation in this scope visualized in Fig. 3 and described in detail in the following.

2.2.3. Pyrolysis

Pyrolysis balances of mixed residual fractions are calculated based on fractional combination of pyrolysis balances of the considered individual fractions of the LWP waste. Material data are compiled by reviewing and adapting experimental pyrolysis balances. The review focuses on pyrolysis experiments in the temperature range of 400–500 °C and atmospheric pressure. Reviewed data include yields and compositions (elementary and heating value) of product oil and gas. Further, specific information is reviewed for the compositional reconstruction of pyrolysis oils, including heating value, PIONA analyses, data

![Fig. 3. Visualization pf the methodology of inventory generation for pyrolysis-based chemical recycling.](image)

## Page 6

on carbon chain length distribution and boiling curves. Missing thermodynamic data (including heating value and heat capacity) on pyrolysis oil and gas is estimated via component modelling in Aspen Plus. Due to missing or unreliable data and to enable the generation of consistent pyrolysis balances, solid residues are considered as balancing results, with generated compositions and heating values being validated to fall in a reasonable range. Based on the conducted review, suitable datasets for the pyrolysis balances of the individual waste fractions are derived. Process conditions outside of temperature and pressure are not considered (such as reactor type or holding time). A summary of the considered literature sources is provided in S4 of the SM.

Assumptions are made for the mixed fractions regarding representative compositions (see S4). The fractions Beverage cartons (BC) and the Sorting residue (SR) are not considered materially separable but comprise combinations of other pure fractions. Hence, BC is considered to be a mixture of Mixed plastic (27 wt%), Cardboard/paper (70 wt%) and Aluminum (3 wt%). SR consists of mixed plastic (25 wt%), cardboard/paper (15 wt%), food waste (55 wt%) and ash (5 wt%). The PMix fraction is not composed of individual fractions, as it contains multiple other components such as other polymer types and multilayers; therefore, it is described as a pure fraction based on literature data. For the MPO fraction, a 50:50 mixture of the polymers PE and PP is assumed.

To generate a consistent pyrolysis balance for the individual waste fractions, a step-wise balancing approach is applied. Initially, the elementary balance is solved for a given oil and gas yield and composition, with the solid residue being calculated. Further, the enthalpy balance is solved based on reviewed or modelled heating value of oil and gas, and the residue heating value being approximated from the elementary composition by the Dulong correlation, allowing the calculation of the reaction enthalpy. Finally, the thermal heat demand is calculated based on the energy balance considering the determined heat capacities. A pyrolysis process reaction temperature of 500 °C is assumed. The total energy demand of the pyrolysis process consists of the reaction enthalpy plus the thermal energy for feed heating, met by combustion of the generated pyrolysis gas. Specific process heat requirements of 4 %–9 % of the pyrolysis feedstock heating value depending in the waste fraction are calculated, with 4 %–6 % for plastic types, consistent with previous investigations (Netsch et al., 2024). Under the defined framework, the available pyrolysis gas enthalpy was sufficient to realize both the pre-drying of the pyrolysis feed and to cover the pyrolysis heating requirement for all individual waste fractions.

2.2.4. Oil reconstruction

Pyrolysis oils are a complex mixture of a large number of different hydrocarbons. To model the oil treatment process of a pyrolysis oil in Aspen Plus, oil compositions are modelled by using individual representative components of relevant compound groups to approximate critical oil properties. Property information of the pyrolysis oils of various fractions are collected from literature, including PIONA analyses, elemental compositions (C, H, O, N, S, Cl), chain length distributions and boiling curves. The composition format compatible with Aspen Plus implementation consists of a set of 183 representative components of the substance groups paraffins, iso-paraffins, naphthenes, olefins, dienes, mono-aromatics and poly-aromatics in a carbon chain range from C5 to C48. In addition, oxygenates such as alcohols, aldehydes, esters, ketones, acids, furans, phenols, sugars and representative compounds with other heteroatoms (N, S, Cl) are included. An overview of the applied representative components is given in S6 of the SM. In a manual and iterative fitting procedure involving thermodynamic property calculation in Aspen Plus (including boiling curve and heating value), the component distribution is adjusted to approximate relevant properties of the pyrolysis oil, which were identified in the review. The fitting procedure is conducted for each pyrolysis oil type to achieve a reasonable fit between the elementary composition of the reconstructed oil and the elementary composition of the oil from the respective pyrolysis balance. The applied manual fitting approach limits the accuracy of the generated results. Future work can implement a more sophisticated automated procedure, but this remains beyond the current framework.

2.2.5. Oil treatment

The objective for the oil treatment step is the conversion of pyrolysis oil with varying composition to a naphtha equivalent with a uniform composition suitable as a steam cracker feedstock. The considered target naphtha composition is given in S6. For practical pyrolysis oil applications, varying cracker feedstock compositions can be acceptable to a certain extend considering impacts on the steam cracking process, including altered product yields and higher coking tendency (Kusenberg et al., 2022c), but this aspect is beyond the scope of this work. On a chemical level, oil treatment includes the removal of the considered heteroatoms (O, N, S, Cl), hydrocarbon saturation and aromatic ring opening to the required level as well as shortening of carbon chains to achieve a suitable boiling range. The considered process includes staged hydrotreating, gas-liquid separation, product oil fractionation, hydrocracking of heavy oil fractions, acid gas removal from the gas fraction and adsorption-based hydrogen recovery. Lighter petroleum gas fractions (LPG) are generated as a side product, residual fuel gas is thermally applied to raise steam. Excess steam is harnessed for electricity generation via a steam turbine. The applied process model in Aspen Plus is described in previous work (Keller, 2023; Keller et al., 2022a).

2.2.6. Thermal treatment

The considered incineration system for thermal treatment of residual sorting fractions and solid pyrolysis residue consists of a grate-firing combustor, a three-stage heat recovery (economizer, evaporator, and superheater), and a two-stage steam turbine system (back-pressure and condensing turbine) for electricity production. It also incorporates flue gas treatment with dust removal, dry sorbent-based acid gas removal and a DeNOx system. The process model applies a thermodynamic model in Aspen Plus for combustion and energy recovery and semi-empirical indicators for gas treatment and auxiliaries, further documented in previous work (Keller, 2023).

2.2.7. Background datasets

Background datasets are primarily taken from the Sphera MLC database (former GaBi database), the applied datasets are listed in S10. These include electricity footprints and incoming/outgoing material flows, a specific electricity footprint is calculated on the basis of a reference electricity mix for Germany in 2023.

2.3. Impact assessment

For calculation of the global warming potential (GWP), characterization factors of the Environmental Footprint 3.1 were applied in accordance with the IPCC Sixth Assessment Report (AR6).

3. Results and discussion

3.1. Inventory balancing

Table 2 shows an overview of key performance indicators of the balancing of individual process steps based on the three different sorting configurations under the introduced methodology. Significant differences are demonstrated in terms of residual sorting fraction yield and composition and the subsequent impacts on pyrolysis oil quality, treatment demands and product yields. Detailed inventory data is shown in S8.

Comparing the considered sorting configurations, application of the basic configuration C0 causes an output of 87 % of SR which is nearly twice as high as the cumulated output of residual fractions in the sorting configurations C1 and C2, due to the missing recovery of recyclable plastics. C0 also leads to the lowest sorting energy demand at 12 kWh t⁻¹ LWP. C1 and C2 show similar recyclable recovery (18 wt%) and specific

## Page 7

Table 2Overview of key balancing results for sorting, pyrolysis and oil treatment for various sorting configurations.

| Sorting                  | CO-CR | C1-CR | C2-CR |
|--------------------------|-------|-------|-------|
| Yield Recyclables (plastic) | 0.00  | 0.18  | 0.18  |
| kg/kg LWP                |       |       |       |
| Yield Recyclables (non-plastic) | 0.13  | 0.33  | 0.33  |
| Energy demand kWh/t LWP   | 11.7  | 91.12 | 92.78 |
| Residual fractions        | SR    | SR    | PMix  |
| Residual yield kg/kg LWP  | 0.87  | 0.40  | 0.09  |
| Residual LHV MJ/kg        | 24.82 | 20.23 | 29.84 |
| Plastic content wt%       | 0.62  | 0.55  | 0.95  |

Pyrolysis
| Oil yield kg oil/kg fraction | 0.59  | 0.56  | 0.65  | 0.49  | 0.61  | 0.81  |
| Oil LHV MJ/kg               | 32.95 | 30.57 | 36.74 | 29.44 | 35.89 | 42.42 |
| Heteroatom content (N/O/Cl/S) wt% | 14.96 | 17.61 | 7.19  | 21.11 | 7.73  | 1.68  |

Oil treatment
| Naphtha yield kg | 0.85  | 0.86  | 0.93  | 0.75  | 0.86  | 0.81  |
| Naphtha/kg oil      |       |       |       |       |       |       |
| LPG yield kg LPG/kg oil | 0.03  | 0.03  | 0.04  | 0.05  | 0.09  | 0.12  |
| H₂ demand kg H₂/t oil   | 80.1  | 80.3  | 92.2  | 79.5  | 95.9  | 48.1  |

Pyrolysis + oil treatment
| Naphtha yield kg | 0.50  | 0.48  | 0.60  | 0.37  | 0.52  | 0.65  |
| Naphtha/kg fraction |       |       |       |       |       |       |
| LPG yield kg LPG/kg fraction | 0.02  | 0.02  | 0.02  | 0.03  | 0.05  | 0.10  |

energy demand (around 90 kWh t⁻¹), with the additional energy demand compared to CO being primarily generated by various conditioning steps (screening, air classification) and the use of different NIR scanners for sorting. The difference between C1 and C2 lies primarily in the application of additional sorting steps for a differentiation between the generated residual sorting fractions and the generation of an additional MPO fraction. In C1, 19.3 wt% and 37.5 wt% of introduced plastic contents are recovered into PMix and SR fractions, respectively. The recovery of plastics to MPO, PMix and SR in C2 is 23.0 wt%, 15.6 wt% and 18.1 wt%, respectively. The yield and plastic content of SR and PMix fractions decreases from C1 to C2. The additionally recovered MPO fraction in C2 consists primarily of PE and PP plastics, resulting in its high heating value of 37 MJ kg⁻¹.

During residual fraction pyrolysis, oil yield and quality correlate with the feedstock composition, primarily with the plastic content and plastic type. The lowest oil yield is shown for SR in the C2 configuration (0.49 kg kg⁻¹ SR) and highest for MPO (0.81 kg kg⁻¹ MPO). Despite high plastic content in PMix (95% in C1, 93% in C2), PMix pyrolysis leads to significantly lower oil yield and higher heteroatom contents compared to MPO, associated with contents of non-polyolefin plastics in PMix (see Table S2).

The yield of naphtha as the targeted product from pyrolysis oil treatment varies between 0.75 and 0.93 kg kg⁻¹ pyrolysis oil, depending on the heteroatom contents and the boiling range. SR pyrolysis oil shows the lowest naphtha yield, primarily due to its oxygen content, which is converted into water during oil hydrotreating. For MPO, the specific oil treatment naphtha yield of 0.81 kg kg⁻¹ oil feed is lower compared to naphtha yields of PMix (0.93 kg kg⁻¹ in C1 and 0.86 kg kg⁻¹ in C2), and the oil treatment LPG yield is higher. This aspect is caused by the content of heavy hydrocarbon components (wax) in MPO pyrolysis oil, which necessitates hydrocracking for processing into naphtha boiling range. Hydrocracking results in a range of product hydrocarbons with up to 20% of gas products below naphtha boiling range, which consequently leads to a naphtha product loss to gas product fractions. Despite this, due to the high initial pyrolysis oil yield from MPO, MPO leads to the highest waste-specific naphtha yield at 0.65 kg kg⁻¹ MPO. The specific hydrocarbon processing dhenom demand varies in a range between 48 kg t⁻¹ pyrolysis oil (for MPO) and 96 kg t⁻¹ (for PMix C2); driven primarily by the heteroatom content in pyrolysis oil (hydrotreating demand), but also the boiling range (hydrocracking demand).

3.2. Impact of LWP sorting and chemical recycling of residual fractions

GWP results for all considered cases (case overview in Table 1) are shown in Fig. 4, more detailed results are given in S9. Total GWP comprises burdens for direct foreground process emissions (compare Fig. 1) and utility consumption from background processes. Credits (in terms of avoided emissions) are applied for material substitution by recyclable materials from mechanical recycling, for product naphtha and LPG from chemical recycling and for electricity produced from energy recovery.

Over all examined cases, chemical recycling of all residual fractions from LWP sorting results in a GWP in comparison to energy recovery, with the reduction ranging from 408 to 784 kg CO₂eq t⁻¹ LWP. The difference between ER and CR is highest in case C0, associated with the high plastic content in the residue in this case. The main driver for GWP reduction via chemical recycling is the avoidance of direct process emissions from incineration, while total product credits are lower in the CR cases (electricity credits from ER exceed product credits for CR).

In C1 and C2 configurations, chemical recycling of residual fractions leads to GWP reductions compared to energy recovery of 408 and 435 kg CO₂eq t⁻¹ LWP, respectively. The lowest case GWP is shown for C2-CR at 198 kg CO₂eq t⁻¹ LWP, which is lower than in cases C0-CR and C1-CR by 444 and 31 kg CO₂eq t⁻¹ LWP, respectively. This indicates that GWP can primarily be reduced by recovering plastics for mechanical recycling, but further the generation of higher-quality feedstock for chemical recycling. Credits from mechanical recycling products are shown to be the key driver of GWP reduction at 436 kg CO₂eq t⁻¹ LWP in cases C1 and C2, while credits from chemical recycling products show a lesser impact.

3.3. Impact of individual sorting residual fractions

The impact of utilization options of the sorting residual fractions is further discussed individually. Based on the sorting configuration C2, chemical recycling of only MPO (case CR-MPO), PMix (CR-PMix) and SR (CR-SR) plus mechanical recycling of MPO (MR-MPO) is considered individually, while the other two fractions are incinerated in the respective case. Case results are shown in Fig. 4, further calculated total and specific GWP reduction compared respective incineration case (C2-ER) are shown in in Table 3. Among chemical recycling cases, significant differences in specific GWP reduction are observed between residual fractions MPO (1.33 kg CO₂eq kg⁻¹ MPO) and SR (0.74 kg CO₂eq kg⁻¹ SR), correlating with the fraction-specific product yields shown in Table 2. For the total GWP reduction, the mass yield of the respective fraction during LWP sorting is taken into account. SR shows the highest impact in this regard with a total GWP reduction of 231.8 kg CO₂eq t⁻¹ LWP, associated with its high sorting process yield of 31%.

Outside of chemical recycling, mechanical recycling of MPO (MR-MPO) demonstrates the highest specific and total GWP reduction among individual utilization options at 3.29 kg CO₂eq kg⁻¹ MPO and 339.4 kg CO₂eq t⁻¹ LWP, respectively. These values are calculated based on an assumed substitution factor of recycled MPO of 0.7 (compare S3). Considering uncertainty in technical and market value of MPO recyclates, varying the substitution factor between 0 and 1 shows a range of

## Page 8

Table 3  
Overview of LCIA results of total and specific GWP reduction in relation to the ER reference case.

| Case       | SR (CR) | PMix (CR) | MPO (CR) | MPO (MR) | All (CR) |
|------------|---------|----------|---------|---------|----------|
|            | C2-CR- SR | C2-CR- PMix | C2-CR- MPO | C2-MR- MPO | C2-CR- |
| Specific GWP reduction* | 0.74 | 0.88 | 1.33 | 3.29 | |
| kg CO₂eq./kg fraction | | | | | |
| Sorting mass yield kg fraction/kg LWP | 0.31 | 0.07 | 0.10 | 0.10 | |
| Total GWP reduction* | 231.8 | 65.5 | 137.7 | 339.4 | 443.6 |
| kg CO₂eq./t LWP Relative reduction* | 37 % | 10 % | 22 % | 54 % | 70 % |

*In relation to Energy Recovery C2-ER.

3.4. Sensitivity analysis

Sensitivity analyses are carried out for key life cycle inventory assumptions to assess the robustness of generated results. Considered key assumptions include the substitution factors of major target fractions for mechanical recycling (packaging polymers PE, PP, PS, PET; plastic foil; cardboard/paper; see S3 in the SM), the footprint of the considered electricity mix (0.356 kg CO₂eq kWh\(^{-1}\)), the electric efficiency of waste energy recovery (see S8) and the calculated specific hydrogen demand (see Table 2). All parameters are varied by ±10 % based on the default values in configuration C2. Results for all parameters are shown in Fig. 5 for both ER and CR cases.

The GWP in C2-ER is most significantly impacted by variations of energy recovery efficiency, substitution factors and electricity footprint in this order; chemical recycling shows the highest sensitivity towards substitution factors and hydrogen demand.

The diagrams for C2-ER and C2-CR illustrate the effect of the 10 % variation compared to the initial GWP. The substitution factor has no net impact as mechanical recycling is uniform in both cases, resulting in a change of ±29 kg CO₂eq t\(^{-1}\) LWP for ER and CR cases. An increased SF, reflecting higher-quality recyclates from mechanical recycling, leads to a lower GWP. This parameter has the greatest influence on GWP in CR cases, causing a 14.8 % change in the total impact. The electricity footprint shows opposite effects for ER and CR. For ER, a greener electricity mix (lower electricity footprint) increases the GWP, due to reduced credits for electricity produced. In contrast, for CR, a greener electricity mix is beneficial due to the lowered impact of electricity consumption. The 10 % variation in the electricity footprint results in a change of ±21 kg CO₂eq eq t\(^{-1}\) LWP (3.4 % of total GWP) for ER and ±3 kg CO₂eq t\(^{-1}\) LWP (1.7 % of total GWP) for CR. Variation in the specific hydrogen demand for oil treatment, which only affects CR, has an absolute impact of ±18 kg CO₂eq t\(^{-1}\) LWP, representing 9 % of the total GWP. The electrical energy recovery efficiency has the greatest influence on ER, with a change of ±32 kg CO₂eq t\(^{-1}\) LWP (5.1 % of total GWP), while for CR, the effect is minor (±4 CO₂eq t\(^{-1}\) LWP, 2.3 % of total GWP). None of the assessed parameters impact the GWP by more than 32 kg CO₂eq t\(^{-1}\) LWP or more than 14.8 % of the total footprint within the 10 % variation.

The lower bar chart in Fig. 5 shows the potential reduction when comparing ER with CR. The trends suggest that GWP reduction by CR application is positively affected by a lower electricity footprint and a decreased electrical efficiency.

4. Conclusions

The presented study investigates the global warming potential of different pathways for the treatment of an exemplary post-consumer LWP waste for an assessment framework of Germany, including process steps of material sorting in configurations with varying degree of

## Page 9

recyclate recovery and residual fraction differentiation, chemical recycling by residual fraction pyrolysis and oil treatment to chemical feedstock, as well as residual fraction thermal treatment with energy recovery.

In accordance with previous investigations, pyrolysis-based chemical recycling is shown to be the preferential option for the treatment of residual sorting fractions compared to energy recovery. This result is demonstrated in all considered cases and remains robust regarding variations of major assessment parameters, including the considered electricity footprint, the energy recovery efficiency and the hydrogen demand for pyrolysis oil treatment. Regarding possible competition of mechanical and chemical recycling, prior studies indicated that mechanical recycling of mixed polyolefin fractions is preferential to chemical recycling if a significant substitution factor of mechanically recycled MPO is assumed. In the presented study, mechanical recycling of MPO is preferential to chemical recycling independently of the substitution factor, associated with direct and indirect emissions from pyrolysis and oil treatment and the limited chemical product yield.

Further, the specific GWP reduction through chemical recycling compared to energy recovery is shown to correlate with the waste quality (plastic content and composition). For example, the pyrolysis of 1 kg of MPO saves nearly double the amount of greenhouse gas emissions compared to the pyrolysis of 1 kg of sorting residue. However, the total GWP of LWP treatment is primarily determined by the treatment of low-quality residues given their high yield during waste sorting. Consequently, improvements in LWP waste sorting by the application of more sophisticated sorting configurations lead to GWP reduction of LWP treatment, primarily by the recovery of material for mechanical recycling, secondarily by generation of high-quality feedstock for chemical recycling.

The study demonstrates the importance of differentiation of waste fractions based on their composition and its implication on utilization priorities. This is particularly relevant for MPO as a potential feedstock fraction for both mechanical and chemical recycling. The initial industrial implementation of waste pyrolysis based on MPO may be valuable in order to demonstrate and scale pyrolysis technologies and establish associated process and value chains. However, a long-term lock-in on MPO as a pyrolysis feedstock should be avoided. To minimize the climate impacts of plastic-containing waste treatment, priority should be placed on the development and implementation of chemical recycling technologies capable of converting heterogeneous waste fractions beyond the application limitations of mechanical recycling. Technology challenges in this context include the robustness of pyrolysis processes against non-polyolefin and non-plastic contents in the feedstock, as well as the effectiveness of pyrolysis oil treatment processes to generate suitable chemical feedstock despite high oil contaminant yields.

The presented study is considered conceptual, as it relies primarily on experimental and modelling-based data and excludes several critical practical aspects of waste pyrolysis and oil treatment processes. Despite these limitations, the study provides a consistent basis for waste-specific inventory generation on pyrolysis-based chemical recycling, which can be valuable for prospective LCA studies.

**CRediT authorship contribution statement**

Katina Krell: Writing – original draft, Visualization, Investigation, Formal analysis, Conceptualization. Florian Keller: Writing – review & editing, Methodology, Formal analysis, Conceptualization. Martin Gräbner: Writing – review & editing, Supervision, Conceptualization.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2025.115090.

## Page 10

Data availabilityData will be made available on request.ReferencesAbbas-Abadi, M.S., Kusenberg, M., Zayoud, A., Roosen, M., Vermeire, F., Madanikashani, S., Kuzmanović, M., Parvizi, B., Kresovic, U., de Meester, S., van Geem, K.M., 2023. Thermal pyrolysis of waste versus virgin polyolefin feedstocks: the role of pressure, temperature and waste composition. Waste Manage. (New York, N.Y.) 165, 108-118. https://doi.org/10.1016/j.wasman.2023.04.029.Biessey, P., Vogel, J., Seitz, M., Quicker, P., 2023. Plastic waste utilization via chemical recycling: approaches, limitations, and the challenges ahead. Chem. Ing. Tech. 95, 1199-1214. https://doi.org/10.1002/cite.202300042.Bilitewski, B., Oros, C., Christensen, T.H., 2010. Mechanical biological treatment. In: Christensen, T.H. (Ed.), Solid Waste Technology & Management. John Wiley & Sons Ltd, Chichester, UK, pp. 628-638. Brouwer, M.T., van Thoden Velzen, E.U., Raqaret, K., ten Klooster, R., 2020. Technical limits in circularity for plastic packages. Sustainability 12, 10021. https://doi.org/10.3390/su122310021. C. S. Laxminarasimhan, 2018. An Introduction to Shell New Energies, and HI2 Technology. https://energy.ec.europa.eu/system/files/2018-03/29_laxmi_narasimhan-in-hi2_advocacy_lead_0.pdf. Christiani, J., 2017. Recycling und Recyclingfähigkeit bei Verpackungen – Das neue VerpackG in der Praxis: Stand der Technik und Herausforderungen für einzelne Verpackungsmaterialen. HTP GmbH & Co. KG, 6 December 2017, Berlin. Cimpan, C., Maul, A., Wenzel, H., Pretz, T., 2016. Techno-economic assessment of central sorting at material recovery facilities – the case of lightweight packaging waste. J. Clean. Prod. 112, 4387-4397. https://doi.org/10.1016/j.jclepro.2015.09.011. Civanick-Uslu, D., Nhu, T.T., van Gorp, B., Kresovic, U., Larrain, M., Billen, P., Ragaert, K., de Meester, S., Dewulf, J., Huysveld, S., 2021. Moving from linear to circular household plastic packaging in Belgium: prospective life cycle assessment of mechanical and thermochemical recycling. Resour. Conserv. Recycl. 171, 105633. https://doi.org/10.1016/j.resconrec.2021.105633. Clavreul, J., Baumeister, H., Christensen, T.H., Damgaard, A., 2014. An environmental assessment system for environmental technologies. Environ. Model. Software 60, 18-30. https://doi.org/10.1016/j.envsoft.2014.06.007. Davidson, M.G., Furlong, R.A., McManus, M.C., 2021. Developments in the life cycle assessment of chemical recycling of plastic waste – a review. J. Clean. Prod. 293, 126163. https://doi.org/10.1016/j.jclepro.2021.126163. Demets, R., van Kets, K., Huysveld, S., Dewulf, J., de Meester, S., Ragaert, K., 2021. Addressing the complex challenge of understanding and quantifying substitutability for recycled plastics. Resour. Conserv. Recycl. 174, 105826. https://doi.org/10.1016/j.resconrec.2021.105826. Eschenbacher, A., Varghese, R.J., Abbas-Abadi, M.S., van Geem, K.M., 2022. Maximizing light olefins and aromatics as high value base chemicals via single step catalytic conversion of plastic waste. Chem. Eng. J. 428, 132087. https://doi.org/10.1016/j.cej.2021.132087. European Commission, 2018. Directive 2008/98/EC of the European Parliament and of the Council of 19 November 2008 on waste and repealing certain Directives: Waste Framework Directive. García-Gutiérrez, P., Amadei, A.M., Klenert, D., Nessi, S., Tonini, D., Tosches, D., Ardente, F., Saveny, H.G., 2025. Environmental and economic assessment of plastic waste recycling and energy recovery pathways in the EU. Resour. Conserv. Recycl. 215, 108099. https://doi.org/10.1016/j.resconrec.2024.108099. Gracida-Alvarez, U.R., Benavides, P.T., Lee, U., Wang, M., 2023. Life-cycle analysis of recycling of post-use plastic to plastic via pyrolysis. J. Clean. Prod. 425, 138867. https://doi.org/10.1016/j.jclepro.2023.138867. Haupts, C., 2020. Wertschöpfung durch CTC-Technologie – nachhaltig, wirtschaftlich, dezentral umsetzbar. In: Thome-Kozmiansky, E., Holm, O., Friedrich, B., Goldmann, D. (Eds.), Recycling Und Sekundärrohstoffe, Band 13. Thome-Kozmiansky Verlag GmbH, Nietwerder. Helf, A., Gräbner, M., 2023. Chemical Recycling - Trends, developments & recent advances. NK2 Workshop, 18 April 2023, Leipzig. Hermanns, R., Kraft, A., Hartmann, P., Meys, R., 2023. Comparative life cycle assessment of pyrolysis – recycling germany's sorted mixed plastic waste. Chem. Ing. Tech. 95, 1259-1267. https://doi.org/10.1002/cite.202300041. Huysveld, S., Ragaert, K., Demets, R., Nhu, T.T., Civanick-Uslu, D., Kusenberg, M., van Geem, K.M., de Meester, S., Dewulf, J., 2022. Technical and market substitutability of recycled materials: calculating the environmental benefits of mechanical and chemical recycling of plastic packaging waste. Waste Manage. (New York, N.Y.) 152, 69-79. https://doi.org/10.1016/j.wasman.2022.08.006. Ip, K., Testa, M., Raymond, A., Graves, S.C., Gutowski, T., 2018. Performance evaluation of material separation in a material recovery facility using a network flow model. Resour. Conserv. Recycl. 131, 192-205. https://doi.org/10.1016/j.resconrec.2017.11.021. Jeswani, H., Krüger, C., Russ, M., Horlacher, M., Antony, F., Hann, S., Azapagic, A., 2021. Life cycle environmental impacts of chemical recycling via pyrolysis of mixed plastic waste in comparison with mechanical recycling and energy recovery. Sci. Total Environ. 769, 144483. https://doi.org/10.1016/j.scitotenv.2020.144483. Keller, F., 2023. Life cycle assessment of feedstock recycling processes. Dissertation. Freiberg, 186 pp. Keller, F., Mamani Soliz, P., Seidl, L.G., Lee, R.P., Meyer, B., 2022a. Life cycle inventory data generation by process simulation for conventional, feedstock recycling and power-to-X technologies for base chemical production. Data Brief 41, 107848. https://doi.org/10.1016/j.dib.2022.107848. Keller, F., Voss, R., Lee, R.P., 2022b. Overcoming Challenges of Life Cycle Assessment (LCA) & Techno-Economic Assessment (TEA) for Chemical Recycling, 138 pp. Keller, F., Voss, R.L., Lee, R.P., Meyer, B., 2022. Life cycle assessment of global warming potential of feedstock recycling technologies: case study of waste gasification and pyrolysis in an integrated inventory model for waste treatment and chemical production in Germany. Resour. Conserv. Recycl. 179, 106106. https://doi.org/10.1016/j.resconrec.2021.106106. Kleinhans, K., Hallemans, M., Huysveld, S., Thomassen, G., Ragaert, K., van Geem, K.M., Roosen, M., Mys, N., Dewulf, J., de Meester, S., 2021. Development and application of a predictive modelling approach for household packaging waste flows in sorting facilities. Waste Manag. 120, 290-302. https://doi.org/10.1016/j.wasman.

## Page 11

Krell et al.

