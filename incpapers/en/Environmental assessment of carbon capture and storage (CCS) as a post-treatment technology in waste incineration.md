## Page 1

Environmental assessment of carbon capture and storage (CCS) as a post-treatment technology in waste incineration

Bisinella, Valentina; Hulgaard, Tore; Riber, Christian; Damgaard, Anders; Christensen, Thomas Højlund

Published in:
Waste Management

Link to article, DOI:
10.1016/j.wasman.2021.04.046

Publication date:
2021

Document Version
Peer reviewed version

Link back to DTU Orbit

Citation (APA):
Bisinella, V., Hulgaard, T., Riber, C., Damgaard, A., & Christensen, T. H. (2021). Environmental assessment of carbon capture and storage (CCS) as a post-treatment technology in waste incineration. Waste Management, 128, 99-113. https://doi.org/10.1016/j.wasman.2021.04.046

General rights
Copyright and moral rights for the publications made accessible in the public portal are retained by the authors and/or other copyright owners and it is a condition of accessing publications that users recognise and abide by the legal requirements associated with these rights.

• Users may download and print one copy of any publication from the public portal for the purpose of private study or research.
• You may not further distribute the material or use it for any profit-making activity or commercial gain
• You may freely distribute the URL identifying the publication in the public portal

If you believe that this document breaches copyright please contact us providing details, and we will remove access to the work immediately and investigate your claim.

## Page 2

ENVIRONMENTAL ASSESSMENT OF CARBON CAPTURE AND STORAGE (CCS) AS A POST-TREATMENT TECHNOLOGY IN WASTE INCINERATION

Valentina Bisinella<sup>a, *</sup>, Tore Hulgaard<sup>b</sup>, Christian Riber<sup>b</sup>, Anders Damgaard<sup>d</sup>, Thomas H. Christensen<sup>a</sup>

<sup>a</sup> Department of Environmental Engineering, Technical University of Denmark, Bygningstorvet 115, DK-2800 Lyngby, Denmark
<sup>b</sup> Ramboll, Hannemanns Allé 53, DK-2300 Copenhagen S, Denmark

* Corresponding author. valenb@env.dtu.dk

Abstract

The effects of amending municipal solid waste incineration (MSWI) with carbon capture and storage (CCS) via MEA (Monoethanolamine) technology differ according to the air pollution control technologies and energy recovery systems. Electricity output reduces by one-third for power-only plants and halves for combined heat-and-power plants, while variations in heat recovery depend on the presence of flue gas condensation. MSWI with CCS can capture roughly 800 kg of compressed CO₂ per tonne of waste treated. Life cycle assessment (LCA) modelling of MSWI, with and without CCS, illustrates that despite energy penalties, CCS lowers its climate change impact. The difference in climate change impacts as a result of CCS amendment depends on the energy system in which MSWI operates. In a near-future energy system, MSWI with CCS reduces climate change impacts by 700 kg CO₂-eq/tonne wet waste compared to MSWI without CCS. The climate change saving of CCS became increasingly larger as the energy system became “greener”; the climate change saving ultimately approached the capture efficiency (85% of CO₂ in the flue gas) multiplied by the carbon content of the waste converted to CO₂. Sensitivity analysis showed that capture efficiency was the main factor affecting the overall results, with increasing importance in non-fossil fuel-based energy systems. Likely changes in residual waste composition, as source segregation and collection systems improve, had only minor effects on the environmental benefits of CCS. The effects of CCS amendments on 13 other impact categories were marginal compared to the effects of different MSWI configurations.

Keywords

Waste incineration, climate change, carbon capture and storage, LCA, CCS

## Page 3

List of abbreviations

APC air pollution control  
CC carbon capture  
CCS carbon capture and storage  
CO₂-eq CO₂ equivalents  
MEA monoethanolamine  
MSW municipal solid waste  
MSWI municipal solid waste incineration  
PE person equivalent  
SNCR selective non-catalytic reduction  

1. INTRODUCTION

Waste incineration is a major management option for municipal solid waste (MSW) in Europe (96 million tonnes/year; 492 plants, CEWEP, 2020; Stengler, 2019), and it is increasingly used in many other parts of the world, for example in China (85 million tonnes/year; 286 plants, PRC, 2019; Zhao et al., 2016). Municipal solid waste incineration (MSWI) offers a robust technology that can be located close to urban areas, provides hygienic waste treatment and can recover energy and metals. Flue gas emissions are controlled by a range of technologies and must meet strict environmental standards. Damgaard et al. (2010) showed how air pollution control (APC) in waste incineration has improved drastically over the last few decades. MSWI today must clean flue gas of particles, acid gasses, NOx, heavy metals and dioxins, and further cleaning of the flue gas may not be cost-effective.

One exception to this issue, introduced in the last decade (Zeman, 2010; Bringezu, 2014), involves controlling CO₂ emissions emanating from the stack by introducing carbon capture and storage (CCS). This would not only reduce the climate change impact of a specific plant or a municipality, but it can also be seen as a technological option to remove CO₂ from the atmosphere, targeting a high-CO₂-concentration stream (above 100 000 ppm in the incinerator flue gas) rather than atmospheric CO₂ (around 400 ppm).

Carbon capture (CC) technologies have been implemented in several industrial processes over the last decades (e.g. power, fertiliser and cement production, IPCC, 2005). However, full-scale implementation of CC in MSWI is still minimal. A plant in Saga City, Japan, captures CO₂ for use in algal farming for biomass production; the Twence Plant in Hengelo, Netherlands, captures CO₂ as baking powder for its flue gas

## Page 4

cleaning processes and another plant in Duiven, also in Netherlands, captures CO₂ to enhance growth in greenhouses during the summer months. We have not found any MSWI plants employing CCS.

In an incinerator, carbon in the MSW is almost completely combusted (>99%) into CO₂ and yields, depending on the composition of the MSW, an emission close to one tonne of CO₂ per tonne of MSW. Christensen et al. (2009) discussed the principles applied to CO₂-accounting in waste management and argued that releases of biogenic CO₂ into the air should not be counted as contributing to climate change. Recent developments suggest a more elaborate approach to biogenic materials originating from wood, which is a long-term rotational crop and thus involves balancing of CO₂ uptake and release over several decades (Faraca et al., 2019). Nevertheless, the biogenic part of the CO₂ originating from the incineration of non-woody waste fractions, such as kitchen waste, paper, cardboard and some textiles, can be considered neutral with respect to climate change impacts. Conversely, the fossil part of the CO₂ (originating, for example, from plastics, fuels and some textiles of fossil origin) is counted as a load in relation to climate change impacts. This implies that biogenic CO₂ removed from the air (in the case of CCS) constitutes a reduction in climate change impacts. Quantifying the biogenic and fossil content of CO₂ emissions from incineration thus becomes increasingly important and requires detailed information on the waste composition or measurements directly in the flue gas. Larsen et al. (2013) determined biogenic carbon content via different methods and found that typically two-thirds of the CO₂ is biogenic and one-third is fossil in flue gas produced by Danish incinerators.

Potential climate change and other environmental impacts connected to MSWI with different flue gas treatment options can be quantified as early as the design phase through life cycle assessment (LCA; ISO 2006a, ISO 2006b), as shown by a range of earlier studies (e.g. Riber et al. 2008; Fruergaard et al. 2010, Chen and Christensen 2010, Beylot et al. 2018). An LCA systematically assesses direct emissions from the combustion of waste (e.g. CO₂ emissions) and supplementary fuels, burdens from the production of required ancillary materials and energy, the benefits of recovering metals from bottom ashes (and, in some cases, also from fly ashes) and credits the incinerator for the energy produced. MSWI produces energy in the form of electricity, steam and heat, which can be delivered to an external user and thus substitute for the production of an equal amount of energy by other means. Considering climate change impacts, the credit for energy recovery is highest when fossil-based energy is substituted; however, in many cases, it is not a simple task to determine which energy technology is actually substituted (Mathiesen et al., 2009; Fruergaard et al, 2010). Past studies have shown that MSWI characterised by high electricity recovery coupled with the high recovery of heat for district heating, otherwise based on fossil fuels, results in significant savings with respect to climate change, in the order of one tonne of CO₂-eq per tonne of incinerated MSW (e.g. Astrup et al., 2009). However, if an incinerator produces only a modest amount of electricity to substitute for relatively non-fossil-based electricity, the overall CO₂ account will show a load onto climate change (examples in Andreasi Bassi et al., 2017).

## Page 5

Few life cycle assessment (LCA) studies have addressed the environmental benefits of introducing CCS for MSWI, using technological data from simulations, small-scale experiments and full-scale facilities in other industries. Tang and You (2018) assessed three different CC technologies in this regard, specifically addressing the LiKeng MSWI plant in Guangzhou, China: chemical absorption by an alkanolamine solution (MEA), physical adsorption by pressure-vacuum swing adsorption (P-VSA) and oxy-fuel combustion, where N₂ is removed prior to the combustion process. Compared to traditional incineration, all CCS methods improved the environmental climate change impact of the incineration process dramatically, due to CO₂ removal, although the introduction of CCS reduced the net energy output of the incinerator. The oxy-fuel and P-VSA technologies provided the best performance, but these technologies are less mature and their full-scale feasibility for MSW incineration is still not proven (Tang and You, 2018). Lausselet et al. (2017) concluded in an integrated waste management study for Norway that introducing CCS at 17 Norwegian MSWI plants, using the MEA technology, would reduce the climate change impact but increase all other environmental impacts included in the study. This was primarily due to the additional use of fuels for compensating the energy lost because of CCS. Chandel et al. (2012) modelled the climate change benefits of substituting American landfills with waste-to-energy plants with the option of CCS. The waste-to-energy technology would be superior to the current use of landfills, and introducing CCS would additionally save 60 million tonnes of CO₂ annually on a national level.

The few existing LCA studies suggest that CCS would significantly improve the environmental performance of MSWI with respect to climate change, but it may simultaneously worsen other environmental impacts. However, such learnings cannot be generalized, because the results of LCA studies are bound to depend on how the energy consumption of the CCS affects the specific overall MSWI energy outputs and what the recovered energy is substituting. The first issue is related to how much steam and heat are exported from the MSWI plant and how energy used for the CCS unit is integrated into the steam cycle at the MSWI. The second issue is related to the potential substitutional value of the energy output from MSWI, since, at least from a climate change perspective, any substitutional value will diminish as the public electricity grid and district heating systems start to rely less on fossil fuels. Both aspects must be taken into account if considering amending an existing MSWI with CCS.

The purpose of this paper is to provide an early quantification of environmental impacts related to the introduction of CCS as a post-treatment at existing MSWI plants, paying attention to the variations in APC technologies, energy recovery and energy substitution. This study considers several technical configurations with energy-efficient MSWI plants in Northern Europe and assesses how CCS amendments change the energy and environmental performance of these facilities. The modelling considers the ancillary materials and energy requirements, as well as recovered energy, of the different MSWI configurations. An LCA is applied in order to quantify potential environmental impacts and benefits associated with the different MSWI plants. A sensitivity analysis applied to the LCA results identifies controlling factors and environmental hotspots. In particular, we assess the role of CCS in view of potential

## Page 6

developments in the energy system toward using less fossil carbon. Utilisation of the captured CO₂ is beyond the scope of this paper.

2. MATERIALS AND METHODS

The introduction of CCS as a post-treatment technology at existing MSWI plants is under consideration in Europe (e.g. Clerens et al., 2019). With the aim of contributing quantitative information about the environmental aspects of introducing CCS, we focus on technologies that can be used in post-treatment solutions at typical moving-grate incinerators, which are currently the dominant technology in Europe (CEWEP, 2019). This means that CCS technologies involving pre-combustion approaches – where a gasification process or an oxy-fuel approach using pure oxygen for combustion is involved – are not considered in this paper.

In order to represent some of the variation in common APC technologies, as well as in energy recovery and exchange with the energy system, and to uncover insights into the links between incineration technology, energy recovery, energy substitution, CCS and environmental impacts, we have chosen to work with a range of discrete technologies in multiple combinations.

We do not include the environmental aspects of building and constructing the facilities. Tang and You (2018) found in their study using the ReCiPe impact assessment method that, in the case of using MEA technology for CCS, the operational phase clearly dominated the construction phase, although the construction did increase the use of raw materials.

2.1 Municipal solid waste (MSW)

MSW in metropolitan areas is recycled, to a large degree, and its composition when received at the MSWI plant depends on the recycling system and the efficiencies of source segregation. Data on MSW composition as received at an incinerator in Copenhagen, Denmark, have been generated from data on MSW and knowledge about typical recycling schemes. The main material fractions are presented in Table 1 (baseline composition as used in the LCA modelling); see Supplementary Material (SM, Section 1) for details. The estimated lower heating value is 9.9 GJ/tonne wet waste, and total carbon content is 264 kg C/tonne wet waste, 39% of which is fossil and 61% biogenic. We use a fixed waste composition in all of the defined technological combinations, but we assess the significance of potential variation in the results due to variations in waste composition (additional waste compositions presented in SM, Section 1).

2.2 Municipal solid waste incineration (MSWI)

The MSWI plants included in this article represent generic energy-efficient plants with a horizontally moving grate and overbed chamber. Superheaters and economisers provide steam that produces electricity via a turbine and/or heat for external use. Excessive heat is cooled off.

## Page 7

Table 1. Material fraction composition and key physico-chemical characteristics of MSW received at the MSWI plant. Details provided in SM, Section 1.

| Material fraction composition (% wet weight) |  |
|---------------------------------------------|--|
| Kitchen organics                             | 43.4% |
| Garden and yard waste                        | 4.4% |
| Paper and paper products                     | 14.4% |
| Cardboard                                   | 2.8% |
| Milk and juice cartons                       | 1.7% |
| Plastic                                    | 12.3% |
| Glass                                      | 2.3% |
| Metal                                      | 3.0% |
| Wood                                        | 0.6% |
| Other                                       | 15.3% |

| Key physico-chemical characteristics per tonne wet weight |  |
|----------------------------------------------------------|--|
| Lower heating value (GJ/tonne ww)                    | 9.9 |
| Water content (kg/tonne ww)                          | 432 |
| Fossil carbon content (kg C/tonne ww)               | 102 |
| Biogenic carbon content (kg C/tonne ww)             | 162 |

The flue gases are subject to extensive cleaning using a range of APC technologies. We assume that the MSWI plants manage bottom ashes in the same way, and we do not consider any difference in APC residue generation for the different flue gas treatment systems, as such a difference would have a minimal impact on the results when the underground storage of the residues in geologically stable conditions is considered. It is further assumed that the operation of the flue gas treatment systems is not affected by the installation of the tail-end CC systems considered herein. Thus, the environmental impacts of residue management are the same in all technological combinations but are included to maintain a complete picture of the potential impact of incineration, including the recovery of metals from the ashes, the use of bottom ash as aggregate and the disposal of APC residues.

Several APC systems are considered. We model a semi-dry and a wet system as reference systems, in order to quantify the benefits of and downsides to introducing CCS. Flue gas condensation is recommended prior to CC in order to obtain high CO₂ removal efficiency, and if not already present in the incinerator, it must be introduced as part of introducing CC. Application of flue gas condensation benefits the absorption process by reducing the absorber temperature, reducing the flue gas volume thereby increasing the CO₂ vapour pressure, protecting the amine in the CC-process and the quality of the captured CO₂ through pollutant abatement in the flue gas condenser and ensuring heat recovery. The following four APC systems are considered. (i) Semi-dry flue gas cleaning via the injection of lime and activated carbon and the subsequent removal of particles in a bag filter. DeNOₓ with ammonia in a selective-non-catalytic reduction (SNCR) system is installed in the afterburning chamber of the boiler. (ii) Wet flue gas cleaning after particle removal in a precipitator. The flue gas passes an acidic scrubber, an alkaline scrubber and an activated carbon injection in the scrubber system.

## Page 8

DeNO\(_x\) with SNCR system is installed in the afterburning chamber of the boiler. (iii) Semi-dry flue gas cleaning with the injection of lime and activated carbon and subsequent removal of particles in a bag filter, followed by flue gas condensation. DeNO\(_x\) with SNCR system installed in the afterburning chamber of the boiler. (iv) Wet flue gas cleaning system after particle removal. The flue gas passes an acidic scrubber, an alkaline scrubber and activated carbon injection in the scrubber system. After flue gas condensation follows DeNO\(_x\) with SNCR system installed in the afterburning chamber of the boiler.

Energy recovery in MSWI is in terms of electricity and heat. Flue gas condensation is primarily installed for the purpose of heat recovery, and it is associated with a polishing effect with respect to pollutant removal. MSWI facilities located with no access to district heating systems (or other heat offtakes) produce only electricity.

We consider five generic MSWI plants representing different APC systems and different energy recovery approaches, as shown in Table 2 (MSWI plants A-E). Table 2 also shows the material use in the plants and the expected air emissions per tonne of MSWI incinerated. The data shown in Tables 2 and 3 do not represent a specific MSWI plant but are based on Ramboll’s experiences from consultancy projects related to a large number of commercial incinerators, Nielsen et al. (2010), Neuwahl et al. (2019), and Danish Energy Agency and Energinet (2016) and (2020), as well as information from other full-scale plants. The Tables show typical values representing Northern European technologies, assuming that all other factors are identical (waste composition, operational robustness, etc.).

Energy flows in MSWI plants A-E are shown in Table 3. Numbers in the flow diagram in Figure 1, which illustrates the main energy inputs and outputs, link the key energy data in Table 3. Energy uses and energy recoveries are shown for the main technological units, as they differ between plants. We consider energy efficient MSWI plants. The recovery of electricity is 30% (gross) of the LHV for power-only plants and for combined-power-and-heat (CPH) plants the recovery of electricity is 26% of LHV and the recovery of heat is 62-79% of LHV, depending on the use of flue gas condensation (Table 3, Line 5 and Line 7). Generic values for electricity consumption are listed (Table 3, rows 2 and 3), and for MSWI plants with only power production a small amount of electricity consumption is added for the required steam condenser (Table 3, Line 11).

2.3 CO\(_2\) capture and compression

Several technologies for post-combustion CO\(_2\) separation and capture are known: monoethanolamine (MEA), pressure swing operation (PSA), hydrate-based, cryogenic distillation and membrane filtration. A short overview of each technology is presented in the SM, Section 2. As earlier stated, the experiences with these CO\(_2\) capture technologies as post-treatment solutions at MSW incinerators are limited, and we have chosen to include only the MEA process, since this is the best-documented procedure and is often considered in projects in their planning or testing phases in the context of MSWI.

## Page 9

Table 2: Inventory of MSWI plants with different APC technologies and main air emissions, with and without CC.

| Technology | MSWI technologies without CC | MSWI technologies with CC | Note |
|------------|---------------------------------|-------------------------------|------|
|            | A | B | C | D | E | F | G | H | I |
| **Technical features of APC control and energy production** | | | | | | | | | |
| APC system | Semi-dry | Semi-dry | Semi-dry | Wet | Wet | Semi-dry | Semi-dry | Wet | Wet |
| Flue gas condensation | No | No | Yes | No | Yes | Yes | Yes | Yes | yes |
| Power production | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Heat production | No | Yes | Yes | Yes | Yes | No | Yes | Yes | optimal |
| Carbon capture | No | No | No | No | No | Yes | Yes | Yes | |
| **Material use** | | | | | | | | | |
| Diesel (l/tonne ww) | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 |
| Activated carbon (kg/tonne) | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 | 0.4 |
| Ammonia water (24.5%) (kg/tonne) | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 2 |
| CaCO₃ (95%) (kg/tonne) | 0 | 0 | 0 | 7 | 7 | 0 | 0 | 7 | 7 |
| FeCl₃ (40%) (kg/tonne) | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 0 | 0.05 | 0.05 |
| Hydrated lime (91% Ca(OH)₂) (kg/tonne) | 11 | 11 | 10 | 0 | 0 | 10 | 10 | 0 | 0 |
| NaOH (27%) (kg/tonne) | 0 | 0 | 0.5 | 0.5 | 1 | 0.5 | 0.5 | 1 | 1 |
| MEA (kg/tonne) | 0 | 0 | 0 | 0 | 0 | 4 | 4 | 4 | 4 |
| Polymer (100%) (kg/tonne)* | 0 | 0 | 0 | 0.01 | 0.01 | 0 | 0 | 0.01 | 0.01 |
| TMT-15 (15%) (kg/tonne)* | 0 | 0 | 0 | 0.03 | 0.03 | 0 | 0 | 0.03 | 0.03 |
| Water (m³/tonne) | 0.15 | 0.15 | 0 | 0.3 | 0 | 0 | 0 | 0 | 2 |

| **Air emission** | | | | | | | | | |
| SO₂ (g/tonne ww) | 113 | 113 | 6 | 56 | 6 | 6 | 6 | 6 | 6 |
| HCl (g/tonne ww) | 28 | 28 | 3 | 6 | 3 | 3 | 3 | 3 | 3 |
| NOx (g/tonne ww) | 677 | 677 | 677 | 677 | 677 | 677 | 677 | 677 | 677 |
| NH₃ (g/tonne ww) | 45 | 45 | 1 | 3 | 1 | 20 | 20 | 20 | 20 |
| Particles (g/tonne ww) | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 4 |
| Hg (g/tonne ww) | 0.023 | 0.023 | 0.006 | 0.023 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 |
| Pb (g/tonne ww) | 0.056 | 0.056 | 0.006 | 0.056 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 |
| Cd (g/tonne ww) | 0.028 | 0.028 | 0.003 | 0.011 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 |
| As (g/tonne ww) | 0.006 | 0.006 | 0.003 | 0.006 | 0.003 | 0.003 | 0.003 | 0.003 | 0.003 |
| CO₂ fossil (kg/tonne ww) | 374 | 374 | 374 | 374 | 374 | 56 | 56 | 56 | 56 |
| CO₂ bio (kg/tonne ww) | 594 | 594 | 594 | 594 | 594 | 89 | 89 | 89 | 89 |
| Dioxin (µg/tonne ww) | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |

*Not included in the LCA modelling due to lack of production data
1 - Start-up fuel, estimated from 2 annual start-ups.
2 - Typical generic data derived from Ramboll’s internal records originating from more than 100 commercial Waste-to-Energy project Worldwide, including technical proposals, performance tests, inventory overviews in annual reporting, condition surveys, own process calculations etc.
3 - Conservative estimate, and somewhat higher than listed in Danish Energy Agency and Energinet (2020)
4 - Typical generic data derived from Ramboll’s internal records of emissions originating from more than 100 commercial Waste-to-Energy plants Worldwide supplemented by emission factors from Nielsen et al. (2016), and data of tables in annex 8.6 of Neuwahl et al. (2019)
5 - Typical generic data derived from Ramboll’s internal records originating from a range of commercial installations of the BIOMA-system, which determines the proportion between biogenic and fossil CO₂-emission from Waste-to-Energy plants.

## Page 10

Table 3. Energy inputs and outputs at MSWI plants with different APC technologies and energy recovery systems, without (A-E) and with (F-I) carbon capture.

| Technology | A | B | C | D | E | F | G | H | I |
|-------------|----|----|----|----|----|----|----|----|----|
| **Technical features of APC control and energy production** | | | | | | | | | |
| APC system | Semi-dry | Semi-dry | Semi-dry | Wet | Wet | Semi-dry | Semi-dry | Wet | Wet |
| Flue gas condensation | No | No | Yes | No | Yes | Yes | Yes | Yes | Yes |
| Power production | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| **Technical energy flows** | | | | | | | | | |
| 1 Waste input, LHV, GJ /tonne ww | 9.9 GJ /tonne ww | 1 |
| 2 Electricity use, Furnace, kWh/tonne ww | 50 kWh/tonne ww | 1 |
| 3 Electricity use, APC, kWh/tonne ww | 30 | 30 | 30 | 40 | 40 | 30 | 40 | 40 | 40 | 1 |
| 4 Electricity recovery, Gross, % of LHV | 30% | 26% | 26% | 26% | 26% | 24% | 18% | 18% | 24% | 2 |
| 5 Heat recovery, Turbine condensation, Gross, % of LHV | - | 62% | 62% | 62% | 62% | - | 39% | 39% | 35% | 2 |
| 6 Electricity use, Flue gas condensation, kWh/tonne ww | - | - | 15 | - | 10 | 15 | 15 | 10 | 20 | 3 |
| 7 Heat recovered, Flue gas condensation, % of LHV | - | - | 17% | - | 17% | - | 17% | 17% | 23% | 3 |
| 8 Electricity use, CO₂ capture, kWh/tonne ww | - | - | - | - | - | 15 | 15 | 15 | 15 | 3 |
| 9 Steam use, CO₂ capture, GJ/ tonne CO₂ | - | - | - | - | - | - | 3.7 | - | - | 3 |
| 10 Heat recovery, CO₂ capture, GJ/ tonne CO₂ | - | - | - | - | - | 0 | 2.2 | 2.2 | 3.3 | 3 |
| 11 Electricity use, Air cooled condenser, kWh/ tonne ww | 10 | - | - | - | - | 10 | - | - | - | 3 |
| 12 Electricity use, CO₂ compression, kWh/tonne ww | - | - | - | - | - | 65 | 65 | 65 | 65 | 3 |

1 - Typical generic data applicable for mixed MSW and commercial waste derived from Ramboll’s internal records originating from more than 100 commercial incinerator projects worldwide, including technical proposals, performance tests, annual reporting, condition surveys, own process calculations, etc.
2 - Generic data in line with data of Danish Energy Agency and Energinet (2016)
3 - Own process calculations, own experience from commercial flue gas condensation installations and in line with data of Danish Energy Agency and Energinet (2020)

## Page 11

Figure 1. Illustration of energy inputs and outputs of an incinerator equipped with energy recovery and CC. The numbers refer to Table 3, where the inputs and outputs are quantified for a range of combinations of APC and energy recovery systems, without and with CC. Icons R1-R3 refer to the results presented in Table 4.

The MEA technology considered for this study is modelled after Tang and You (2018) and Reiter and Lindorfer (2015), and it is illustrated in Figure 2. After flue gas condensation, the cooled flue gas is fed into a reactor containing a 30% MEA solution, which absorbs around 85-90% of the CO₂, typically at 25°C – 50°C at 1 bar. The process is exothermic. The CO₂-rich solution is heated afterwards to 100-140°C, and in a stripper at 1-2 bars the CO₂ desorbs from the MEA and leaves saturated with water vapour. The water is then condensed from the CO₂ stream, and the CO₂ is compressed to around 150 bar for transporting in pipes or a lower pressure for local tank storage and shipment by truck. The recovered MEA is reused in the plant (Pour et al., 2018). About 4 kg of MEA is used per tonne of CO₂, due to degradation (releasing around 0.1 kg NH₃ per tonne CO₂ captured), the formation of heat-stable salts and losses as vapour and aerosols during stripping (the latter is around 0.01 kg per tonne of CO₂ captured). NaOH is added in the stripping step at an amount of 0.1 kg per tonne CO₂ captured. Around 4 kg of solid waste is generated per tonne of CO₂ captured; this waste is disregarded in this study.

The MEA CC process also reduces the content of other pollutants in the flue gas, the extent of which depends on whether flue gas condensation is already in place or is introduced as part of the CO₂ capture system. SOₓ, HCl, particulate matter and heavy metals are reduced to very low levels by flue gas condensation and subsequent CC. The

## Page 12

level of NH₃ increases in the flue gas after CC because of degradation of MEA. This was also included in the study by Tang and You (2018).

Pumps and fans use around 15 kWh of electricity per tonne CO₂ captured (Table 3, Line 8), whilst the CO₂ release and MEA recovery process demands in the order of 3700 MJ steam per tonne CO₂ captured (Table 3, Line 9). The energy added by the steam input to the stripping system may be recovered through heat exchange with district-heating water when cooling the CO₂/steam output from the stripper, the recirculated amine and the absorber, or a flue gas scrubber downstream the absorber. Heat pumps may also be used depending on the district-heating temperature level and flow. Considering the temperatures and pressures during the CO₂ capture and stripping processes, we estimate that 60% of the used steam will be recovered as heat when CC is an amendment to an existing MSWI plant. If the CC is fully integrated with the MSWI and additional heat pumps are added, heat recovery could be as high as 90% (this is what is applied in the optimal technology, Table 3, line 10, Column I). These assumptions are important for overall energy efficiencies and thus for the overall amount of electricity and heat exported from the MSWI plant.

CO₂ is compressed and cooled into a dense phase, either in liquid or supercritical conditions, in order to optimise the mass/volume ratio prior to temporary storage and/or transport. At -22°C to -28°C and 15 to 18 bars, the CO₂ is a colourless liquid with low viscosity and is easily pumped (Haugen et al., 2017). Tang and You (2018) provide a formula for calculating the energy required to compress the CO₂. Pour et al. (2018) calculated that CO₂ compression at an MSW incinerator amounted to a net climate change load of 60 kg CO₂ per tonne of MSW, albeit the details were not specified. We assume that the compression uses 65 kWh per tonne CO₂ compressed (Table 3, Line 12); this value is slightly lower than the 80 kWh per tonne CO₂ used by Lausselet et al (2017)

Integration of the MEA process with the MSWI plant is illustrated in Figure 1, and the inventories for the MSWI with CC amended as a post-treatment to the various APC systems are shown as MSWI plants F-I in Table 2. The energy flows of the CC-amended MSWI plants (F-I) are shown in Table 3. The use of steam in the CC reduces the amount sent to the turbine and thus introduces a penalty on the net electricity recovered by the incinerator. The heat generated in the CC and associated processes can be partly recovered when coupled to the steam/heat cycle of the incinerator. In Table 3, the penalty appears as a reduction in electricity produced, expressed as a lower percentage of the LHV converted to electricity.

Technology I (Table 3) is introduced as a technology optimised for energy recovery. Each critical parameter has been assigned a very optimistic value, and the outcome of this technology should be considered only as an upper estimate of how an incinerator with CCS technology may perform in the future, if the CC is fully integrated with the MSWI facility from the design phase.

## Page 13

Figure 2. Illustration of the MEA \(CO_2\) capture technology at an 85% capture rate. The “?” shows that the heat recovery usually is not specified. Specific values used in the modelling are shown in Tables 2 and 3.

2.4 \(CO_2\) transport

The transportation of \(CO_2\) may take place in road tankers, railroad tankers, sea carriers (similar to LPG carriers) or by pipeline. The choice of transportation depends on the amount of \(CO_2\), the lifetime of the transportation scheme, the destination, transport logistics (e.g. harbours, railroads, roads) and, ultimately, the costs involved. Pipeline transport is usually possible within the supercritical envelope of \(CO_2\) – the typical range is between 85 and 150 bar, and between 13°C and 44°C, to ensure a stable single-phase flow through the pipeline (Leung et al, 2014). Transport by small vessels may take place at low temperatures (-22°C to -28°C) and moderate pressures (15-18 bar), according to Haugen et al. (2017). Environmental impacts are related to \(CO_2\) escaping during loading/reloading and transport, and to the energy used for transportation. For the pipeline, energy use is linked to the compression stations required to compensate for the pressure drop in long pipelines.

Most of the data available on gas transport relate to large industries or natural gas systems handling millions of tonnes of gas annually. A typical MSWI plant with full \(CO_2\) capture will handle 0.3 to 1 million tonnes \(CO_2\) per year. IPCC (2005) suggests that transportation by pipeline amounts to 1-2% of the transported \(CO_2\) per 1000 km, and approximately 2.5% by ship. Pour et al. (2018) calculated that \(CO_2\) transportation from an MSWI plant, although details were not specified, amounted to a net climate change load of 30 kg \(CO_2\) per tonne of MSW.

It is beyond the scope of the current paper to specify where permanent \(CO_2\) storage takes place, but we assume that transport involves around 1000 km and that the associated climate change impact is 20 kg \(CO_2\) per tonne of \(CO_2\) transported. Moreover,

## Page 14

we assume that the transportation process causes a loss of 1% of the transported CO₂. These assumptions are in accordance with IPCC (2005) and Pour et al. (2018) and are later subjected to an assessment of its sensitivity to the overall results.

2.5 CO₂ storage

CO₂ can be stored in geological formations without any practical use, such as deep saline aquifers, un-mineable coal beds, deep basalt rock formations or in (close to) depleted oil and gas reservoirs (IPCC, 2005; Leung et al, 2018). Deep-ocean storage has also been suggested, but it is often met by skepticism about potential impacts on ocean acidification and eutrophication. A good geological storage site can hold tens of millions of tonnes of CO₂, trapped for hundreds of years by physical and chemical means.

The storage site must be carefully selected, characterised and monitored to ensure long-term storage (> 1,000 years). IPCC (2005) assumes that a good storage site can keep 99% of CO₂ confined for more than 1,000 years. Leakage may take place while injecting and closing off injection wells, while off-site migration is marginal. We assume that at a suitable permanent storage site, 2% of CO₂ will be lost due to injection and off-site migration.

2.6 LCA modelling

The goal of the LCA presented in this study is to provide quantitative information on the potential environmental aspects of introducing CCS at MSWI plants post-treatment. This is done by quantifying the environmental impacts for a range of MSWI configurations, obtained by combining key factors such as APC systems, energy recovery and possible CCS (nine configurations as defined in Tables 2 and 3). The presented technologies are considered to be relevant for Northern European countries, where MSWI plays a role in waste management and is expected to do so for the next 30 years (until 2050). The technologies described represent technologies that are in place in Northern Europe regarding incinerators with APC systems and energy recovery, while the CCS technologies are considered novel to incineration, although they are already used in other industrial sectors.

The LCA considers one configuration at a time. The functional unit is the treatment of residual MSW with incineration in Denmark in 2020-2030. The reference flow is 1 tonne (1000 kg) of wet MSW as received at the incinerator; the composition of the waste is detailed in Table 1. The boundaries of the study are shown in Figure 3. The assessment includes the production and use of ancillary materials and energy required for the incineration process, as well as direct emissions from the treatment of MSW. The CCS configurations (F-I) include emissions related to CO₂ capture, transportation and storage. Residues from incineration, such as fly ash and bottom ash, as well as scrap metals, require further treatment, and such treatment processes are included within the system boundaries. Collection and transportation of waste to the MSWI are excluded, as well as emissions connected to the production of equipment and construction of facilities.

## Page 15

The inventory modelling approach is consequential, and multi-functionality in the system is addressed with system expansion. Multi-functionality occurs because on top of treating the waste (and capturing carbon dioxide when using CCS), waste incineration recovers materials and energy (in terms of power and heat, according to the specific configuration). The system is thus credited for the substituted materials and energy. A specific focus on energy system modelling is provided in section 2.7.

The study was carried out with Microsoft Excel and the LCA model EASETECH (Clavreul et al., 2014). Microsoft Excel was used in order to perform calculations on material and energy balances, and for the interpretation and analysis of the results of the LCA model. EASETECH was used for the LCA model of the waste incineration configurations, with and without CCS. EASETECH allows for the detailed process modelling of waste management technologies and for specifying the composition of waste in terms of materials and physico-chemical properties. Process modelling can thus be tailored to the composition of the waste, for example in terms of emissions, depending on the waste composition. Such a feature was used to link emissions and the capturing of carbon to the waste composition, as well as linking energy recovery with the energy content of the waste. Modelling of the waste treatment technologies was performed using databases included in EASETECH (MSWI configurations) and available in the Ecoinvent database (v3.6) (e.g. for ancillary materials and energy).

The time horizon of the impacts is 100 years. The impact categories for the impact assessment were selected from amongst those recommended by the European Commission (EC-JRC, 2011), with the exception for resource depletion, which follows the method by van Oers et al. (2002). The selected mid-point impact categories were: climate change, ozone depletion, human toxicity cancer and non-cancer effects, photochemical ozone formation, ionising radiation, particulate matter, terrestrial acidification, terrestrial eutrophication, freshwater eutrophication, ecosystem toxicity, resource depletion fossil and abiotic. With respect to the characterisation factors for the contribution of \( \text{CO}_2 \) to climate change, we assume: (i) emission of biogenic \( \text{CO}_2 \) from waste bio-products (e.g. food waste): 0 kg \( \text{CO}_2 \)-eq/kg biogenic \( \text{CO}_2 \); (ii) emission of fossil \( \text{CO}_2 \) from materials based on fossil carbon (e.g. plastic): 1 kg \( \text{CO}_2 \)-eq/kg fossil \( \text{CO}_2 \); (iii) storage of biogenic \( \text{CO}_2 \) permanently (>1000 years): -1 kg \( \text{CO}_2 \)-eq/kg biogenic \( \text{CO}_2 \); (iv) storage of fossil \( \text{CO}_2 \) permanently (>1000 years): 0 kg \( \text{CO}_2 \)-eq/kg fossil \( \text{CO}_2 \).

The results presented in this LCA study are generic potentials and do not predict impacts on category endpoints, threshold levels, safety margins or risk levels, nor impacts associated with any specific MSWI plant. All results for all impact categories are available as characterised and normalised impacts in the SM, Section 6. Normalised results follow the normalisation references for Europe stated in Laurent et al. (2013) (also available in the SM, Section 3) and are expressed as “person-equivalents” (PE), which represent the amount in each impact category that is associated with all activities (food, housing, transport, travelling, etc.) of one average person over one year.

## Page 16

MSWI without carbon capture (A - E)

Flue gas

Waste → MSWI plant → MSWI → Materials → Residues → Electricity → Heat → Materials → Avoided burden

MSWI with carbon capture (F - I)

Flue gas

Waste → MSWI plant → CC → Materials → CO₂ → Electricity → Heat → Materials → Avoided burden

MSWI with CCS → Materials → Residues → Electricity → Heat → Materials → Avoided burden

Figure 3. System boundaries for the LCA modeling of MSWI plants without CCS (A-F) and MSWI plants with CCS (G-I).

The discussion of the results emphasises the climate change impact category, as this is believed to be the main focus when addressing CCS. Impacts such as photochemical ozone formation, particulate matter, terrestrial acidification and eutrophication are also consistently discussed, while the toxicity impacts are included in the discussion only when extreme results are observed, due to the much higher uncertainty associated with the quantification and characterisation of the toxic flows and impacts.

Interpreting the results involved identifying the processes contributing the most to the results, for each configuration assessed and impact category. Values used in the

## Page 17

modelling of the different MSWI configurations in the LCA model were analysed with sensitivity analysis, as described in Bisinella et al. (2016), for each impact assessed, in order to identify potential environmental hotspots. Moreover, the robustness of the results was tested with scenario analysis on the energy system in which the MSWI operated (from fossil-based to non-fossil-based, representing not only different energy system contexts, but also potential future energy systems) and with potential different waste compositions, due to future changes in source segregation and waste collection schemes (increased collection of materials containing biogenic as well as fossil carbon). An analysis of the normalised sensitivity ratios of the LCA model parameters (Bisinella et al., 2017) was performed also for each different energy scenario, in order to identify potential changes in the environmental hotspots.

2.7 Interaction with the energy system

As presented above, we account for the use and the recovery of energy in the individual MSWI configurations. The aim is to quantify the effect on energy balance as a result of introducing CCS technology, amending existing MSWI (configurations F-H) or integrated in the design of MSWI (configuration I), and to identify the potential processes to optimise.

Moreover, the LCA performance of the different MSWI configurations depends on the energy system in which the MSWI operates, both for energy used by the incinerator and for energy recovered from waste incineration. Recovered energy will have effects outside the life cycle system boundaries, and it is assumed it will affect other energy production technologies in the market that are likely to react to changes in demand or supply. However, it is not a simple task to determine which types of electricity and heat are affected by the net energy export from the MSWI plant. Energy systems in Northern Europe are transitioning towards non-fossil and renewable energy with the purpose of reducing climate change. The political targets vary among countries, but fossil-free electricity and heat, at some stage between 2030 and 2050, are within the stated ambitions. This means that the substitutional value of the net energy from the MSWI plant will change over the operative lifetime of a CCS technology, which typically is 30 years. How the electricity systems will change over time will vary among countries and, in the case of large countries, regions. The change in the heating system is determined by local factors, since heat cannot be transported very far from the MSWI plant, but the heat is also expected to move towards non-fossil systems and most likely from the use of fuels to more use of electricity (directly or in combination with heat pumps).

We have chosen to include a near-future energy system scenario for the baseline results, and to test the robustness of the results over a range of energy system scenarios. The energy scenario chosen as the baseline represents a near-future marginal mix for the Nordic energy sector (2020-2030), identified according to the method outlined by Weidema et al. (1999) and based on data from the Nordic Energy Technology Perspectives report from the International Energy Agency (2016). The

## Page 18

climate change impacts in the baseline energy scenario are 0.21 kg CO₂-eq/kWh for electricity and 0.02 kg CO₂-eq/MJ for heat.

A further 11 energy scenarios were formulated to assess the contribution of varying energy scenarios on the potential LCA results for the different MSWI configurations. The energy scenarios were chosen in order to span from fossil-based energy systems (e.g. the highest impacts arise from 1.2 kg CO₂-eq/kWh electricity based on oil; 0.132 kg CO₂-eq/MJ heat based on hard coal), to non-fossil-based energy systems (e.g. the “greenest” scenario presents 0.01 kg CO₂-eq/kWh electricity based on off-shore wind power; 0.009 kg CO₂-eq/MJ heat based on electricity-driven heat pumps). The defined scenarios were based on IEA (2016) with details provided in the SM, Section 4.

2.8 Waste composition scenarios

The LCA results are provided based on a fixed initial waste composition (Table 1), in order to maintain focus on the different technological configurations; this composition reflects residual waste received at MSWI plants in Denmark. In order to assess the robustness of the LCA results with respect to variation and potential changes in the residual MSW composition and its carbon content, we performed LCA modelling with three additional waste compositions representing potential and more efficient segregation and collection schemes for recyclables. The changes in waste compositions included: (i) increased source segregation of organic waste by 40%, increased source segregation of paper and cardboard by 15% and increased source segregation of wood by 10%; (ii) increased source segregation of plastic by 20%; (iii) simultaneous increase in the source segregation of (i) and (ii). In the specific cases, the changes took the collection of organics to 50% of generated organic waste, the collection of paper and cardboard to 60%, the collection of wood to 10% and the collection of plastic to 25%. These additional waste composition scenarios are only hypothetical and were created to show the effects on the results of potential changes in the carbon content of the waste. The reference flow thus changes in composition, but not in terms of amount. Changes in source segregation and collection schemes would also change residual MSW generation rates, which are not included in this study. Analysis of impurities or combined effects across material fractions was not the purpose of this scenario analysis. Details on the waste compositions are reported in the SM, Section 1.

3. RESULTS AND DISCUSSION

3.1 Technical outcome

The estimated net energy outputs from the five MSWI plants without CCS (A-E), and the corresponding MSWI plants with CCS (F-H), are presented in Table 4. The data for MSWI plant I represent an optimised case and are discussed separately later.

## Page 19

With the baseline waste composition shown in Table 1, the MSWI plant without CCS produces 620-740 kWh electricity for the grid per tonne of waste incinerated. The highest net electricity production is for MSWI plant A, which produces only power and no heat. The plants with heat production can deliver 6.2 – 7.9 GJ heat per tonne of waste, while those with flue gas condensation (C and E) produce approximately 20% more heat than those without flue gas condensation (B and D). Introducing CCS imposes a significant penalty on the net electricity production of 260 kWh/tonne for the power-only MSWI plant (compare A and F) and around 325 kWh/tonne for the combined power-and-heat MSWI plants (compare B, C, D and E to G and H). These values are within the range reported in the literature. For example, Tang and You (2018) estimated a penalty of 200 kWh/tonne for an electricity-producing Chinese MSWI plant, and Lausselet et al. (2017) calculated a 34% reduction in energy efficiency for Norwegian MSWI plants. Our results correspond to approximately one-third less electricity from the power-only plant and about a halving of the electricity production from the combined power-and-heat plants.

Introducing CCS also affects net heat production, as the MSWI plants without flue gas condensation see a 20% increase in heat production (compare B and D to G and H), while those already with flue gas condensation can expect a 6% reduction in their net heat production.

The optimised MSWI plant I has only a 23% decrease in net electricity output but an 8% increase in heat output, thereby corresponding, per tonne of waste, to an electricity loss of 145 kWh and a heat gain of 0.65 GJ (or 180 kWh of heat). These favourable operational data can be obtained only if the CC plant is completely integrated into the existing MSWI, including changes in steam flows and the use of additional heat pumps. MSWI plants equipped with CCS also provide roughly 820 kg compressed \(CO_2\) per tonne of waste treated.

3.2 Climate change impacts

Climate change results expressed as kg \(CO_2\)-eq per tonne of wet MSW incinerated are shown in Table 4 and in Figure 4. The results are based on the baseline energy scenario, where climate impacts related to electricity and heat provision correspond to 0.21 kg \(CO_2\)-eq/kWh and 0.02 kg \(CO_2\)-eq/MJ, respectively. The results for the sensitivity analysis for the baseline scenario are provided in the SM, Section 8.

The MSWI plants without CCS (Table 4, Column A-E) make a net contribution to climate change, ranging from 30 to 180 kg \(CO_2\)-eq per tonne of wet waste incinerated, with the lowest values corresponding to plants with heat recovery. The burden on climate change is almost exclusively due to the fossil carbon content in waste emitted into the atmosphere, which amounts to 370 kg \(CO_2\)-eq per tonne.

## Page 20

Table 4. Results in terms of net outputs of energy and compressed \( \text{CO}_2 \) as well as the climate change impact (kg \( \text{CO}_2 \)-eq/tonne MSW) of MSWI plants with different APC technology and energy recovery systems, without (A-E) and with CCS (F-I). R1-R3 refer to Figure 1.

| Technology | MSWI technologies without CC | MSWI technologies with CC |
|-------------|---------------------------------|---------------------------------|
|             | A | B | C | D | E | F | G | H | I |
| Technical features about APC control and energy production | | | | | | | | | |
| APC system | Semi-dry | Semi-dry | Semi-dry | Wet | Wet | Semi-dry | Semi-dry | Wet | Wet |
| Flue gas condensation | No | No | Yes | No | Yes | Yes | Yes | Yes | yes |
| Power production | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Heat production | No | Yes | Yes | Yes | Yes | No | Yes | Yes | Yes |
| Carbon capture | No | No | No | No | No | Yes | Yes | Yes | optimal |
| Net results per tonne wet weight of waste | | | | | | | | | |
| Electricity produced, R1 kWh/tonne ww | 739 | 638 | 623 | 628 | 618 | 478 | 312 | 317 | 473 |
| Heat produced, R2 GJ/tonne ww | - | 6.17 | 7.86 | 6.17 | 7.86 | - | 7.40 | 7.40 | 8.51 |
| Compressed \( \text{CO}_2 \), R3 kg \( \text{CO}_2 \)/tonne ww | - | - | - | - | - | 822 | 822 | 822 | 822 |
| Climate change impacts, kg \( \text{CO}_2 \)-eq./tonne ww | | | | | | | | | |
| MSWI: Material use | 24 | 24 | 23 | 24 | 25 | 23 | 23 | 25 | 25 |
| MSWI: Electricity use | 19 | 17 | 20 | 19 | 21 | 22 | 22 | 21 | 23 |
| MSWI: Stack emission | 372 | 372 | 372 | 372 | 372 | 56 | 56 | 56 | 56 |
| MSWI: Electricity out | -172 | -149 | -149 | -149 | -149 | -138 | -103 | -103 | -138 |
| MSWI: Heat out | 0 | -136 | -173 | -136 | -173 | 0 | -122 | -122 | -127 |
| MSWI: Residues | -63 | -63 | -63 | -63 | -63 | -63 | -63 | -63 | -63 |
| CCS: MEA use | 0 | 0 | 0 | 0 | 0 | 12 | 12 | 12 | 12 |
| CCS: Capture + compres. | 0 | 0 | 0 | 0 | 0 | 17 | 17 | 17 | 17 |
| CCS: Heat out | 0 | 0 | 0 | 0 | 0 | 0 | -80 | -80 | -120 |
| CCS: Transport and storage | 0 | 0 | 0 | 0 | 0 | 29 | 29 | 29 | 29 |
| CCS: C-stored | 0 | 0 | 0 | 0 | 0 | -490 | -490 | -490 | -490 |
| Total | 180 | 65 | 30 | 67 | 33 | -532 | -700 | -700 | -776 |

The savings are mostly connected to energy recovery, which lowers the climate change burden by half in the power-only A configuration (-170 kg \( \text{CO}_2 \)-eq per tonne), and it almost completely counterbalances fossil carbon emissions when heat is recovered as well (-300 kg \( \text{CO}_2 \)-eq per tonne in average). Ancillary materials and energy requirements provide a relatively small contribution to burdens (45 kg \( \text{CO}_2 \)-eq per tonne in average), while incineration residue management provides relatively modest savings due to the recovery of materials such as aggregates and scrap metals (-63 kg \( \text{CO}_2 \)-eq per tonne). The sensitivity analysis performed on the values used for modelling MSWI technologies A-E (SM, Section 8) shows that the most sensitive parameters in the baseline energy scenario are electricity and heat recovery (where present), which can each generate a 20% variation in the climate change result with a 10% variation in the values assigned in the model.

## Page 21

In contrast, all of the MSWI configurations with CCS (F-I) provide a net saving in the climate change impact category, with impacts ranging from -530 to -800 kg CO₂-eq per tonne of wet waste incinerated. Again, MSWI plants with heat recovery perform best with respect to climate change. The majority of the savings in terms of climate change (approximately -490 kg CO₂ per tonne) relate to the capture and storage of biogenic carbon dioxide. Part of the fossil carbon in the waste is still emitted into the atmosphere (around 55 kg CO₂ per tonne), since the MEA capture was assumed to capture 85% of CO₂ in the flue gas. Further fossil carbon emissions occur due to losses in transportation and storage (6 and 3 kg CO₂ per tonne, respectively). The recovery of electricity and heat from the incinerator, as well as the recovery of heat from the CC, contribute significantly to climate change savings achieved through exchange with the defined energy system (-200 kg CO₂-eq per tonne on average). Therefore, across the considered MSWI configurations F-I, for the baseline energy system scenario, a CCS amendment in nearly all cases improves the climate change impacts of waste incineration by 700 kg CO₂-eq/tonne MSW, due to avoided fossil carbon emissions and stored biogenic carbon.

The sensitivity analysis of the modelling of the MSWI configurations shows that the most sensitive parameter is the efficiency of CO₂ capture, which can influence the results by a 13% variation alongside a 10% variation in the assigned value (SM, Section 8). The energy recovery parameters are considerably less sensitive in this model setting, producing only between 1 and 2% variation in the climate change results across the considered configurations with a 10% variation in assigned values. The results obtained are based on assumptions of losses of CO₂ during transportation and storage and on the characterisation factors assigned to fossil and biogenic carbon. If the emissions of CO₂ during transportation and storage were higher, for example a 2% loss of captured CO₂ during transportation and a 2% loss for storage operations, the impacts of the CCS configurations would increase by approximately 33 kg CO₂-eq/tonne MSW. Thus, variations in assumptions regarding emissions associated with transport and storage are not significant in terms of the overall results. For the results presented in this study, we assume that the effect of a different characterisation factor for woody biomass does not influence the results significantly, since woody biomass represents only 0.6% of the MSW and 1.7% of the biogenic carbon in the waste.

## Page 22

Figure 4. Climate change results of the LCA model for MSWI configurations without (A-E) and with (F-I) CCS. The climate change results show the contribution of each process in the model in relation to the net results (black diamond). The results are based on the baseline energy scenario (details in SM) and baseline MSW composition (Table 1).

3.3 Other environmental impacts

The results in terms of PE for all assessed MSWI configurations (A-I) and for all 14 assessed impact categories are provided in Figure 5. Climate change is included as well for comparison. The results are calculated in the baseline energy scenario, where it is assumed that electricity corresponds to 0.21 kg CO₂-eq/kWh and heat to a value of 0.02 kg CO₂-eq/MJ. The impacts in PE for all energy scenarios are provided in the SM, Section 6.

Figure 5 subdivides the PE impacts into two graphs with different y-axis scales, due to the different magnitudes of the results. Impact categories such as human toxicity,

## Page 23

non-cancer effects, freshwater ecotoxicity and resource depletion, fossil and abiotic, show the largest magnitudes (between -0.1 and -0.3 PE/tonne ww). Variations in the results, caused by differences between the MSWI configurations, are in most cases larger than the contribution made by CCS, except for the climate change impact. For the remaining impact categories, the introduction of CCS shows limited to no influence on the average difference in results between the MSWI configurations without CCS (A-E) and with CCS (F-I) in relation to ozone depletion, human toxicity cancer and non-cancer effects, particulate matter, ionising radiation, photochemical ozone formation, freshwater eutrophication and freshwater ecotoxicity. The MSWI configurations without heat recovery (A and F) show the largest impact variations, in particular in human toxicity non-cancer, particulate matter, ionising radiation, photochemical ozone formation, terrestrial acidification, terrestrial, freshwater and marine eutrophication, freshwater ecotoxicity, depletion fossil and abiotic resources. The CCS here contributes additional cleaning of the flue gas, due to the introduction of flue gas condensation.

Overall, for all impact categories apart from climate change, ancillary materials and energy requirements for CCS make a relatively small contribution to the results compared to direct emissions and savings related to energy recovery (see Table 4 and process contribution analysis for each impact category, SM Section 6). Other than climate change, CCS, with its optimal configuration (I), contributes to slightly lowering the burdens connected to MSWI, due an increased heat recovery, in human toxicity non-cancer, particulate matter, ionising radiation, photochemical ozone formation, terrestrial acidification, terrestrial and freshwater eutrophication, freshwater ecotoxicity and depletion abiotic resources. We conclude that the introduction of CCS induces significant climate change impact improvements, without any significant tradeoffs in other impact categories (see Figure 5). This conclusion is consistent with the conclusion of Tang and You (2018), although observing a slight increase in particulate matter in air from the introduction CCS, stating that in terms of total ecosystem quality as well as human health the CCS improved the MSWI significantly. Tang and You (2018) used a different impact assessment methods and a quantitative comparison with our results is not possible. Lausselet et al (2017) found in the Norwegian study that introduction of CCS increased the environmental impacts, except for climate change. This was likely due to the fact that the energy penalty induced by CCS was compensated by combustion of refuse-derived–fuel which added to air emissions.

3.4 Robustness of the results

3.4.1 Energy scenario analysis

When the LCA modelling of the different MSWI configurations utilises different energy systems (and the energy system changes from fossil-based to non-fossil), the climate change results and the relative difference between MSWI, with and without CCS, change considerably. Figure 6 shows in terms of climate change the range of results obtained with MSWI configurations, without and with CCS and in different energy scenarios. The bars represent the range between the minimum and the maximum result between the MSWI without CCS (black, configurations A-E), and between the MSWI

## Page 24

with CCS (white dashed, configurations F-I), for each energy scenario. The energy scenarios (details in the SM) are ordered from left to right according to their contribution to climate change, for both electricity (reduction by factor of 100) and heat (reduction by a factor of 10). From left to right, Figure 6 thus shows the potential climate change impacts of the MSWI configurations in different energy background systems, ideally from fossil-based to non-fossil-based.

Figure 5. LCA results in PE for the baseline energy scenario (details in SM) and baseline MSW composition (Table 1). Black bars represent MSWI configurations without CCS (A-E), and dashed bars represent MSWI configurations with CCS (F-I). Please notice the difference in the y-axis for top and bottom part of the Figure. CLC: climate change, OD: ozone depletion, HTC: human toxicity, cancer effects, HTNC: human toxicity, non-cancer effects, PM: particulate matter, IR: ionising radiation, TA: terrestrial acidification, TE: terrestrial eutrophication, FE: freshwater eutrophication, ME: marine eutrophication, ETF: freshwater ecotoxicity, RDF: resource depletion fossil, RDA: resource depletion abiotic.

## Page 25

The largest savings for climate change are obtained when the energy system is based on fossil fuels. However, as the energy system becomes less fossil-based, the climate change impact increases for all MSWI configurations, while MSWI without CCS becomes a net burden (A-E). The beneficial effect for the climate change impacts of CCS is significant in all energy scenarios, and it tends to grow slightly as the energy system becomes less fossil-based. The effect of CCS approaches an upper limit for the difference between MSWI without CCS and MSWI with CCS when the benefits of energy recovery are negligible (i.e. when the climate change impacts connected to electricity and heat are their lowest). The maximum effect of CCS approaches the efficiency of the CC times the total carbon content converted to carbon dioxide. For the defined waste and an 85% capture efficiency, the maximum difference is approximately 800 kg CO₂-eq per tonne. This tacitly assumes that all of the smaller contributions to climate change from materials, transport and recovery from ashes outbalance one another. This also suggests that in a potential long-term setting, the climate change impact for MSWI with CCS is a saving asymptotically approaching the amount of captured biogenic CO₂ minus the loss of non-captured CO₂ fossil.

The observation on the importance of CC efficiency for the climate change results is supported by the sensitivity analysis results. The sensitivity analysis was carried out for the parameters used for the MSWI technologies in the LCA model in relation to four different energy system scenarios: fossil-based (hard coal for electricity and oil for heat), baseline energy system and two non-fossil-based options (wind for electricity and biomass for heat, and wind for electricity and heat pumps for heat). The results for the sensitivity analysis for the climate change impact are presented in Figure 7, which shows the average normalised sensitivity ratios for the MSWI without CCS and with CCS in the different energy scenarios. For each energy scenario, the sensitivity ratios connected to the model parameters for the climate change impact were normalised with respect to the highest sensitivity ratio. Then, the normalised sensitivity ratios for each parameter were averaged between MSWI without CCS configurations (A-E) and between MSWI with CCS configurations (F-I) for each energy scenario. The model parameters in Figure 7 are represented by the same colour, according to whether they belong to ancillary material requirements, electricity use and recovery, heat use and recovery or CCS parameters, the latter of which are relevant only for the CCS configurations. Sensitivity associated with the model parameters changes in the different energy scenarios, since their relative contribution to the results changes. From a transition between a fossil-based to a non-fossil-based energy system, the energy recovery parameters become less sensitive. This is most evident for electricity recovery in the MSWI configurations without CCS. For MSWI without CCS, heat recovery remains the most sensitive parameter, while in MSWI with CCS the CO₂ captured is the governing model parameter. The relative importance of heat recovery is higher when averaging the sensitivity ratios only across configurations with heat recovery.

Although the sensitivity analysis results only portray the most sensitive parameters for this specific LCA model, and the full importance of the model parameters for its results should be evaluated after a complete uncertainty analysis (e.g. Bisinella et al., 2016), the utmost sensitivity of the CC efficiency parameter already

## Page 26

allows for estimating the potential uncertainty around the results for MSWI with CCS, which basically equals the potential variation in CC efficiency.

The results of the energy system scenarios are provided in the SM (Section 7) for the other 13 impact categories assessed in the study. In all cases, the differences between the average results of MSWI configurations without CCS and with CCS remain ascribable to the average difference observed in the baseline scenario, whilst the differences in performance between the configurations without and with CCS were not as pronounced as the differences observed for the climate change impact. In general, for all assessed impact categories, the results produced in the non-fossil-based energy systems show a slight increase in environmental burdens, due to the lower benefits associated with energy recovery, but the impacts of CCS was smaller than the difference between the two reference MSWIs with different APC technologies and thus is consider marginal, except for climate change impacts.

Figure 6. Climate change impacts in kg CO₂-eq per tonne waste (Table 1) incinerated at MSWI plants without CCS (black bars, configurations A-E) and with CCS (dashed bars, configurations F-I) as a function of the climate change impacts of the energy system defined in terms of electricity and heat. “Max” associated with the black bars represents the upper limit for MSWI without CCS and approximates the fossil carbon content of the waste; here, 326 kg CO₂-eq per tonne wet waste incinerated. “Max” associated with the dashed bars represents the upper limit for MSWI with CCS and approximates the -E times the biogenic carbon content of the waste, plus (1-E) the fossil carbon content of the waste, both converted to CO₂; here, -440 kg CO₂-eq per tonne wet waste incinerated. E is the efficiency of the CC process, and here it is equal to 0.85, which represents an 85% capture rate.

## Page 27

Figure 7. Average normalised sensitivity ratios for each model parameter for the MSWI configurations without CCS (A-E, upper box) and for the MSWI with CCS (F-I, lower box) in four selected energy scenarios (for the baseline MSW composition) (Table 1). Blue lines are assigned to model parameters representing ancillary materials requirements, green (electricity) and yellow (heat) lines represent energy requirements and recovery, while red lines are associated with CCS technology parameters. A sensitivity ratio of 1.0 means that a 10% change in the parameter will cause a 10% change in the overall results.

3.4.2 Waste composition scenario analysis

The scenario analysis on the waste composition aims at targeting potential variations in the climate change LCA results, depending on the potential changes of source segregation and collection schemes, which influence the energy content of the waste,

## Page 28

water content and the content and relative ratio between biogenic and fossil carbon. In particular, the content and relative ratio between biogenic and fossil carbon are directly related to the climate change impact of CCS, as shown above. The detailed results of the waste composition scenario analysis are presented in the SM (Section 1).

The scenario analysis shows that the variation between the maximum results of the MSWI configurations without and with CCS is only marginally affected by changes in waste composition. As previously observed in the energy scenario analysis, the difference in climate change impacts between MSWI configurations without CCS and with CCS is largest when the energy system has the lowest climate impacts. Waste composition changes affect the energy content of the waste more than the content and ratio between biogenic and fossil carbon. The difference in climate change impacts between MSWI without and with CCS varies between 700 and 860 kg CO₂-eq/tonne and tends asymptotically to the reach the carbon content in the incinerated waste converted to carbon dioxide and multiplied by the CC efficiency (for all the waste compositions assessed) when the energy system has the lowest climate change impacts.

4. CONCLUSIONS

Carbon capture and storage (CCS) as an amendment to existing municipal waste incineration plants is very much in its infancy, and full-scale examples have not been identified. However, our LCA modelling clearly shows that CCS can provide major savings in the climate change impacts of waste incineration in spite of the energy penalty that the technology has on the energy recovery of the incinerator. The effect of introducing CCS does not cause significant tradeoffs with respect to the 13 other impact categories.

Several technologies have been suggested for carbon capture, but the MEA technology (Monoethanolamine) is currently the only proven application for capturing CO₂ from flue gases. Removing the CO₂ from the MEA, and then recovering the MEA for recirculation, requires a significant amount of steam, corresponding to a drop in electricity production of 250-325 kWh/tonne of waste. Assuming that 60% can be recovered as heat, subsequent heat production may increase by 20% if the plant is not equipped with flue gas condensation, while plants already with flue gas condensation may expect a drop in heat recovery of 6%.

Assuming a typical composition of residual waste received at the incinerator and an 85% efficiency in carbon capture, the CCS improves the climate change impacts of the incinerator by 700 kg CO₂/tonne waste in a near-future energy scenario where the exchange with the energy system is credited 0.21 kg CO₂-eq/kWh electricity and 0.02 kg CO₂-eq/MJ heat. The effect of the CCS increases as the energy system becomes less fossil-fuel-based and approaches the efficiency of the carbon capture multiplied by the carbon content of the waste converted to CO₂.

Sensitivity analysis showed that carbon capture efficiency was the main factor affecting the overall results and that its importance increased as the energy system became less fossil-fuel-based. Likely changes in residual waste composition, due to

## Page 29

improvements in source segregation and collection schemes, have only minor effects on the environmental benefits of carbon capture.

The LCA results, the range of energy systems considered, the scenario analysis and the sensitivity quantification support the conclusion that amending existing municipal waste incinerators with carbon capture and storage solutions offers significant improvements in climate change impacts, without compromising other environmental impacts.

DISCLAIMER

This research project was funded by internal resources. The authors have no economic interest in carbon capture technology, and no conflict of interest exists regarding the project.

REFERENCES

Andreasi Bassi, S., Christensen, T.H., Damgaard, A. (2017): Environmental performance of household waste management in Europe - An example of 7 countries. Waste Management, 69, 545-557.

Astrup, T., Møller, J., Frergaard, T. (2009): Incineration and co-combustion of waste: accounting of greenhouse gases and climate change contributions. Waste Management & Research, 27, 789-799.

Beylot, A., Muller, S., Descat, M., Ménard, Y., Villeneuve, J. (2018): Life cycle assessment of the French municipal solid waste incineration sector. Waste Management, 80, 144-153.

Bisinella, V., Conradsen, K., Christensen, T.H., Astrup, T.F. (2016): A global approach for sparse representation of uncertainty in Life Cycle Assessments of waste management systems. International Journal of Life Cycle Assessment, Vol. 21, No. 3, p. 378-394

Bisinella, V., Götze, R., Conradsen, K., Damgaard, A., Christensen, T.H., Astrup, T.F. (2017): Importance of waste composition for Life Cycle Assessment of waste management solutions. Journal of Cleaner Production, 164, 1180-1191.

Bringezu, S., 2014. Carbon Recycling for Renewable Materials and Energy Supply. J. Ind. Ecol. 18, 327–340. https://doi.org/10.1111/jiec.12099

Cewep (2020): www.cewep.eu. Accessed September 9th, 2020.

Chandel, M.K., Kwok, G., Jackson, R.B., Pratson, L.F. (2012): The potential of waste-to-energy in reducing GHG emissions. Carbon Management, 3, 133-144.

Chen, D., Christensen, T.H. (2010): Life-cycle assessment (EASEWASTE) of two municipal solid waste incineration technologies in China. Waste Management and Research, 27, 508-519 (DOI: 10.1177/0734242X10361761).

Christensen, T.H., Gentil, E., Boldrin, A., Larsen, A.W., Weidema, B.P., Hauschild, M.Z. (2009): C balance, carbon dioxide emissions and climate change potentials in

## Page 30

LCA-modeling of waste management systems. Waste Management and Research, 27, 707-715.

Clavreul, J., Baumeister, H., Christensen, T.H., Damgaard, A. (2014): An environmental assessment system for environmental technologies. Environmental Modeling and Software, 60, 18–30.

Clerens, P., Thuau, A., Nouvion, P. (2019): A vision for waste-to-energy in 2050: Clean technology for sustainable development. In: Thomé-Kozmiensky, S., Winter, F., Luchelkova, D (Eds.): Waste Management, Vol 9, Page 15 -25. Thomé-Kozmiensky Verlag GmbH, Berlin

Damgaard, A., Riber, C., Fruergaard, T., Hulgaard, T. and Christensen, T.H. (2010): Life-cycle-assessment of the historical development of air pollution control and energy recovery in waste incineration. Waste Management, 30, 1244-1250 (doi:10.1016/j.wasman.2010.03.025).

Danish Energy Agency and Energinet (2016): Technology Data – Generation of Electricity and District Heating. First published August 2016 by the Danish Energy Agency and Energinet, Copenhagen, Denmark. Applied version dated April 2020. http://www.ens.dk/teknologikatalog

Danish Energy Agency and Energinet (2020): Technology Catalogue for Industrial process Heat and Carbon Capture. First published April 2020 by the Danish Energy Agency and Energinet, Copenhagen, Denmark. Applied version dated October 2020. http://www.ens.dk/teknologikatalogEC-JRC (2011): International Reference Life Cycle Data System (ILCD) Handbook - Recommendations for Life Cycle Impact Assessment in the European Context. Publications Office of the European Union, Luxemburg, doi:10.278/33030.

Faraca, G., Tonini, D. Astrup, T.F. (2019): Dynamic accounting of greenhouse gas emissions from cascading utilization of wood waste. Science of the Total Environment, 651, 2689-2700.

Fruergaard, T., Christensen, T.H., Astrup, T. (2010): Energy recovery from waste incineration: Assessing the importance of district heating networks. Waste Management, 30, 1264-1272 (doi:10.1016/j.wasman.2010.03.026).

Haugen, H.A., Eldrup N.H., Fatnes, A.M., Leren, Y. (2017): Commercial capture and transport of CO₂ from production of ammonia. Energy Procedia, 114, 6133 – 6140

IEA, International Energy Agency (2016): Nordic Energy Technology Perspectives 2016. Cities, flexibility and pathways to carbon-neutrality. Available at http://www.nordicenergy.org/project/nordic-energy-technology-perspectives

IPCC (2005): Metz, B., Davidson, O., Coninck, H.de, Loos, M., Meyer, L. (Eds.): IPCC Special Report on Carbon Dioxide Capture and Storage. Cambridge University Press.

ISO (2006a): ISO 14040: Environmental Management – Life Cycle Assessment – Principles and Framework, second ed. ISO, Geneva, Switzerland.

ISO (2006b): ISO 14044: Environmental Management – Life Cycle Assessment – Requirements and Guidelines, first ed., ISO; Geneva, Switzerland.

## Page 31

Larsen, A., Fuglsang, K., Pedersen, N., Fellner, J., Rechberger, H., Astrup, T. F. (2013): Biogenic carbon in combustible waste: Waste composition, variability and measurement uncertainty. Waste Management and Research 31, 56-66. Laurent, A., Hauschild, M.Z., Golsteijn, L., Simas, M., And, J.F., Wood, R., (2013): Deliverable 5.2: Normalisation factors for environmental, economic and socio-economic indicators. PROJECT: Development and application of a standardized methodology for the PROspective SUstAlnability assessment of TEchnologies. Copenhagen, Denmark.Lausselet, C., Cherubini, F., Oregonioni, G. D., Serrano, G. A., Becidan, M., Hu, X., Rørstad, P.K., Strømman, A.H. (2017): Norwegian Waste-to-Energy: Climate change, circular economy and carbon capture and storage. Resources, Conservation and Recycling, 126, 50-61Leung, D. Y. C., Caramanna, G., Maroto-Valer, M.M. (2014): An overview of current status of carbon dioxide capture and storage technologies. Renewal and Sustainable Energy Reviews, 39, 426-439Mathiesen, B.V., Münster, M., Fruergaard, T. (2009): Uncertainties related to the identification of the marginal energy technology in consequential life cycle assessments. Journal of Cleaner Production, 17, 1331-1338. Neuwahl, F., Cusano, G., Benavides. J. G., Holbrook, S. Roudier, S. (2019). Best Available Techniques (BAT), Reference Document for Waste Incineration, BREF. Seville: EU commission. doi:10.2760/761437Nielsen, M., Nielsen, O.-K. & Thomsen, M. (2010): Emissions from decentralized CHP plants 2007 - Energinet.dk Environmental project no. 07/1882. Project report 5 - Emission factors and emission inventory for decentralized CHP production. National Environmental Research Institute, Aarhus University. 113 pp. - NERI Technical Report No. 786.Pour, N., Webley, P.A., Cook, P.J. (2018): Potential for using municipal solid waste as a source for bioenergy with carbon capture and storage (BECCS). International Journal of Greenhouse Gas Control, 68, 1-15. PRC (2019): 2017 Urban Construction Statistical Yearbook. Ministry of Housing and Urban-Rural Development of People's Republic of China.Reiter, G., Lindorfer, J. (2015): Climate change potential of hydrogen and methane production from renewable electricity via power-to-gas technology. International Journal of Life Cycle Assessment, 20, 477-489. Riber,C., Bhander,G.S. and Christensen, T.H. (2008): Environmental assessment of waste incineration in a life-cycle-perspective (EASEWASTE). Waste Management and Research, 26, 96-103. Stengler, E. (2019): Waste-to-Energy Roadmap towards 2035. In: Thomé-Kozmiensky, S., Winter, F., Luchelkova, D (Eds.): Waste Management, Vol 9, Page 3 - 13. Thomé-Kozmiensky Verlag GmbH, BerlinTang, Y., You, F. (2018): Multicriteria environmental and economic analysis of municipal solid waste incineration power plant with carbon capture and separation

## Page 32

from a life-cycle perspective. ACS Sustainable Chemistry & Engineering, 6, 937-956.

van Oers L, de Koning A, Guinee JB, Huppes G (2002). Abiotic Resource Depletion in LCA. Road and Hydraulic Engineering Institute, Ministry of Transport and Water, Amsterdam.

Weidema, B.P., Frees, N., Nielsen, A. (1999). Marginal production technologies for life cycle inventories – International Journal of Life Cycle Assessment, 4 (1), pages 49-56

Zeman, F. (2010) Considering carbon capture and storage for energy generation from municipal solid waste. Journal of Environmental Engineering, 136, Issue 8 (page numbers missing).

Zhao, X.-G., Jiang, G.-W., Li, A., Li, Y. (2016). Technology, cost, a performance of waste-to-energy incineration industry in China. Renewable and Sustainable Energy Reviews, 55, 115-130.

