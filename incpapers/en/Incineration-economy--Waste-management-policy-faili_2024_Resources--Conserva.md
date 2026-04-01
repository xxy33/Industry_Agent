## Page 1

Contents lists available at ScienceDirect

Resources, Conservation & Recycling

journal homepage: www.sciencedirect.com/journal/resources-conservation-and-recycling

Incineration economy: Waste management policy failing the circular economy transition in Norway

Kim Rainer Mattson*, Johan Berg Pettersen, Helge Brattebø

Program for Industrial Ecology, Department of Energy and Process Engineering, Norwegian University of Science and Technology (NTNU), Norway

A R T I C L E I N F O

A B S T R A C T

Keywords:
Circular economy
Waste management
Material flow analysis
Life cycle assessment
MSW recycling
MSW incineration

Policy aimed at transitioning from a linear to a circular economy by recycling has gained importance the last decade, with the waste management system being critical for this transition. This study provides a detailed model of resource use and environmental impacts, combining material flow analysis and life cycle assessment of the full waste management chain for household municipal solid waste in Norway, constructing 18 circular economy indicators. Results show system improvements in terms of emissions due to an increase of recyclable material, residual waste diverted from landfills, and anaerobic digestion treatment of food waste. However, sustained waste generation with high shares of residual waste require incineration treatment. In 2009, 49% of generated MSW was incinerated, in 2019 the incineration rate increased to 65% when accounting for sorting and recycling loss in the waste treatment chain. The potential for increased recycling rates is considerable, however, there are also constraints within the waste management system that needs attention if circularity policies are to become more effective. The issue of low transparency is specifically highlighted in this study, as well as the importance of formulating and adopting meaningful circular economy indicators for the waste management system.

1. Introduction

Waste generation has been recognized as a significant issue, especially for urban environments, since the introduction of the cloaca maxima of ancient Rome around 6th century BC (Barles, 2014). Accumulation of solid waste has detrimental effects on human health and local environments if not treated with sufficient care, and it is therefore often the responsibility of local government (Environment, U. N. 2015). Municipal solid waste (MSW) generation is one of the main cost drivers of these local governments (Hoornweg et al., 2013). At the same time, MSW also contribute to greenhouse gases (GHGs) (ed. Intergovernmental Panel on Climate Change (IPCC)) 2023). Collection and recycling of MSW should not only mitigate these, but also provide secondary raw materials (SRMs) for the circular economy (CE) transition. (EC. COMMUNICATION FROM THE COMMISSION TO THE EUROPEAN PARLIAMENT, THE COUNCIL 2020; Khatiwada et al., 2021; Pires and Martinho, 2019; Tisserant et al., 2017).

Global annual MSW generation is estimated at 2.01 billion tonnes, where, although only representing 16% of global population, industrialized regions are responsible for 34% (Kaza and Yao, 2018). In the EU, MSW waste generation is estimated at 505 kg/cap in 2020, and in Norway as much as 726 kg/cap (Municipal waste statistics 2024), of which 449 kg/cap was household MSW in 2020. Transitioning towards a CE where waste is minimized and valorized into SRMs has gained considerable policy attention in the EU (Pires and Martinho, 2019; Calisto Friant et al., 2021; Moreau et al., 2017). As member of the European Economic Area (EEA) Norway is obliged to follow this policy shift (Sutcliffe and Ortega Alvarado, 2021).

The household MSW management system (MSWMS) in Norway follows organizational principles common in most of Europe, characterized by a public-private interplay for collecting and treating waste (Antonioli and Massarutto, 2012). This follows the well-established ‘polluter pays principle’ (Aragao, 2020), and is regulated by national, or supranational waste legislation like the ‘Regulation on recycling and treatment of waste’ introduced in Norway in 2004 (Waste Norway, 2015), and the Waste Framework Directive, implemented in 2008 across the EU and the EEA (EC 2018). At the end of the 20th century, waste regulations mainly focused on diverting waste away from landfilling and on pollution control requirements for landfills and waste incineration plants (Karim and Corazzini, 2019; Scarlat et al., 2019; van Ewijk and Stegemann, 2020). This has gradually been replaced by calls for more complex treatment chains, that also include recycling, in line with Extended

* Corresponding author.
E-mail address: Kim.r.mattson@ntnu.no (K.R. Mattson).

https://doi.org/10.1016/j.resconrec.2024.107838
Received 19 April 2024; Received in revised form 4 July 2024; Accepted 24 July 2024
Available online 31 July 2024
0921-3449/© 2024 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

Producer Responsibility (EPR) agreements, increasing the amount of source separated fractions of MSW (Antonioli and Massarutto, 2012; Compagnoni, 2022).

To assess the environmental implications of policy interventions like these aforementioned, Environmental System Analysis (ESA) has been applied, investigating resource use (Brogaard and Christensen, 2016), recycling rates (Baeyens et al., 2010; Krook and Eklund, 2010; Laurent et al., 2014), or how environmental impacts are influenced by the use of different treatment technologies (Cherubini et al., 2009; Di Maria et al., 2021; Duan et al., 2021; Fruegaard et al., 2010; Lee et al., 2017). Life Cycle Assessment (LCA) and Material Flow Analysis (MFA) are useful methods for analyzing the environmental performance of defined production-consumption systems at different scales, suitable for a national WMS (Wiprächtiger et al., 2023). Multiple review papers have summarized the literature of LCA (Laurent et al., 2014; Dastjerdi et al., 2021; Mulya et al., 2022; Zhang et al., 2021) and MFA (Allesch and Brunner, 2015; Neskovic Markic et al., 2018) studies on waste specific topics, focusing on energy and resource recovery, or the flow of specific substances. Multiple studies also combine MFA and LCA to provide detailed environmental analysis of waste management at the regional (Turner et al., 2016; Wang et al., 2022) or country level (Salemdeeb et al., 2022; Haupt et al., 2018; Arushanyan et al., 2017).

The growing literature on ESA of MSW has not led to the adoption of LCA and MFA methods as input to decision-making by authorities and waste management companies in a consistent way (Christensen et al., 2020; De Meester et al., 2019; Habib et al., 2022). The waste accounting by European authorities has been criticized for being too aggregated or simplified as a tool for analyzing the WMS of a given country or region (Habib et al., 2022; Antonopoulos et al., 2021; Haupt et al., 2017; Horta Arduin et al., 2019). Although the Joint Research Center of the European Commission has advocated the use of life cycle thinking and life cycle assessment to support decision making on waste policy (JRC 2011), the adoption of LCA by public and private organizations is not widely observed (Christensen et al., 2020; Khandelwal et al., 2019), and guidance on practical application is lacking (De Laurentiis et al., 2024). In terms of CE specific indicators, the use of MFA also lacks considerable uptake (Pauliuk, 2018; Islam and Huda, 2019).

The Norwegian MSWMS has in the years since 2001 implemented several policy changes, aimed at minimizing landfilling, increasing recycling rates, and lowering the environmental impacts of waste management. However, no consistent assessment approach or environmental indicator benchmarking has been developed or adopted (Miljødirektoratet 2019). Several research papers have investigated various aspects of the MSW management in Norway, such as the environmental performance of food waste policy (de Sadeleer et al., 2020), anaerobic digestion treatment (Jordan et al., 2016), waste incineration (Lausselet et al., 2016; Lausselet et al., 2017), and plastic waste generation and treatment (Abbasi et al., 2023; Callewaert et al., 2023). However, these studies often deal with one specific geographical region, treatment plant, or waste fraction, or they analyze the introduction of potential new technologies. The lack of meaningful indicators at the national level, restricts the ability to draw useful conclusions about the development and current state of the MSWMS.

This study investigates the household MSW generation and treatment trend in Norway over the last two decades. The success of policy implementation in terms of resource and environmental impacts is assessed using a country-wide hybrid MFA-LCA model, estimating mass and energy balanced waste flows, and evaluating the life cycle environmental impacts of managing and valorizing MSW. We explicitly model the development in year 2009, when the Norwegian Landfill Ban was introduced, and year 2019, the most recent year for which consistent data could be obtained. 18 indicators are constructed to provide a thorough and meaningful assessment of the resource and environmental aspects of the current system.

2. Method

This section describes the WMS for Norway, delimiting our assessment scope and system boundary. WMS indicators are presented, and a hybrid MFA-LCA model is constructed. Lastly, a description of the collection of waste treatment and waste composition data critical to the model development is presented. Supplementary information has been provided in a text document and an excel. We will refer to the supplementary information in the text file as "SI1", and the supplementary information in the excel as "SI2".

2.1. System description and trend data

Waste data is gathered by accessing the Statistics Norway (SSB) database for waste statistics, which provides an overview of waste generation, treatment and MSW fractions, as well as cost incurred by municipalities (61). Trend data covering the period 2001 to 2021 are the most reliable in terms of data quality and is therefore used as our temporal cut-off.

The scope of the in-depth analysis is the treatment of household MSW in Norway. We only include household MSW in this analysis due to data on treatments of non-household MSW (MSW occurring at public and private businesses) and industry waste is highly aggregated and lacks transparency. The system model assesses the MSWMS flows in 2009, and the subsequent change of flows and waste treatments in 2019. The hybrid MFA-LCA system model is illustrated in Fig. 1, and traces the MSW from generation, source separation of waste, collection, sorting, treatment, and to final disposal.

The MSWMS covers 10 main fractions of MSW, further sub-categorized into 50 waste fractions, 35 waste treatment chains spanning the incineration, landfill, biological and recycling treatment processes, resulting in 28 end-of-life biproducts. The MSW categories textiles, car tires, construction waste and plaster were excluded due to being underreported for the case of textiles (Mora-Sojo et al., 2022), or for use of inconsistent definitions between 2009 and 2019. Together, these excluded fractions account for 3% of reported household MSW. See section 1.1 of SI1 for more detail.

2.2. Resource and environmental indicators for the WMS

18 indicators that reflect the generation and management of waste, the recycling system, and the environmental impacts and potential benefits of changes to the WMS were constructed. The aim of the indicators is to provide information on the overall system performance, and its contribution to meet CE targets and policy goals. Supplementary Table 2 in SI1 offers a further breakdown of each indicator, including extended definitions, calculation principles and equations.

Indicators are divided into four indicator categories. These are (1) General indicators; Indicators that are based on available official statistics and provide an aggregate understanding of trends within the WMS. (2) Aggregate Material Flow Indicators; This is mass balanced indicators calculated using the MFA model for the final, end-of-life (EOL) fate of MSW. The indicators express a mass-balanced waste flow as a share of the total waste generated for the given year. (3) System Specific Material Flow Indicators; MFA based indicators more specific to the technical functioning of the MSWMS. (4) Life Cycle Impact Indicators; Environmental indicators are estimated using LCA results. The indicators are separated into a group of life cycle emissions, potential ecosystem impacts, and potential human health impacts. Table 1 provides an overview of the indicators.

Adding up the values of RR, IR, bio-DR, and the LR in Table 1 constitutes 100% of the generated waste, providing a full accounting of all the mass treated in the system. The indicators HHI and ECO aggregates environmental emissions from the LCA into potential global impacts from the sum of all the estimated environmental emissions.

## Page 3

Fig. 1. Illustration of system model of the MSWMS for Norway, demarcating the system boundary for the LCA system in green, the MFA system in orange, and the substitution module in blue dotted lines. The flows cover the fate of the generated MSW at the household, to final treatment, including the potential emission credit of substituting primary energy or material production via the substitution module.

2.3. Software and modelling approach

Material flows and the environmental impacts of life cycle emissions are calculated using the “Environmental Assessment System for Environmental Technologies” (EASETECH) software (Clavreul et al., 2014). The software is a mass balance-based process flow system with a detailed database for physiochemical characterization of specific waste fractions (Clavreul et al., 2014; Lodato et al., 2020). We adapted EASETECH to represent the Norwegian WMS, SI2 contains the full life cycle inventory, providing a list of all model parameters, covering the collection, infrastructure, transport, sorting, and final treatment of MSW.

2.3.1. System boundaries, functional unit, and substitution approach

The system boundary follows the waste from generation to final disposal and potential valorization in energy or material markets. Methodologically speaking we are operating with three different system boundaries, as shown in Fig. 1; the MFA follows the waste from generation to final output, only focusing on the flows in the system, while the LCA expands the system boundary to include reference flows from processes outside the WMS, accounting for the resource requirements needed for the WMS to function, such as transport and process energy. The LCA boundary can include or exclude effects of waste valorization, constituting three different boundaries.

The functional unit represents the collection and treatment of the described waste fractions generated in the system, for both 2009 and 2019, we define the functional unit as the collection and treatment of all household MSW generated within a given year. The functional unit is consistent between the years, since the role of the WMS is to treat all the waste that is present in the system. This approach makes it possible to further subdivide the results on a per tonne MSW basis, making it possible to estimate the changes due to changing flows and their volume, and changing technologies. For comparison of different environmental impact categories between the cases, standard normalization of results into EU Person Equivalents (PE) is performed (Hélias et al., 2020). Life Cycle Impact Assessment is performed using the ReCiPe2016 Hierarchical method for both midpoint and endpoint calculations (Huijbregts et al., 2017).

The model provides both a mass and energy consistent MFA framework, and an attributional LCA of an empirically deduced system of waste treatments. We estimate environmental benefits of waste valorization via material and energy substitution, assuming that EOL material and energy outputs of the model has economic value, replacing the demand for primary resources, commonly performed in the LCA literature (Rigamonti et al., 2020; Vadengo et al., 2017; Viau et al., 2020). Section 1.3 and 1.5 of SI1 provides further information, providing a table of key process and substitution assumptions for the model (Table 4, SI1).

2.3.2. Sensitivity and uncertainty

Sensitivity analysis of the results was performed by using the perturbation analysis tool available in EASETECH. This performs a one-at-a-time (OAT) perturbation of each parameter that has been specified in the model, adjusting the parameter with 10%. This gives an estimate of each parameter’s effect on the impact assessment result and the mass flows, showing the sensitivity of defined parameters. Table 6 in SI1 provides a full description of each sensitivity parameter included in the model.

Uncertainty analysis is also provided by assigning probability distributions for specific model parameters. Uncertainty can follow normal, uniform, lognormal or triangular distributions (Clavreul et al., 2014). Uncertainty estimates are given in SI2. EASETECH offers a Monte Carlo simulation tool, which we set for 5 000 runs, providing values from a distribution of likely outcomes.

2.4. Waste treatments and waste fraction composition

2.4.1. Waste treatment

To provide a thorough representation of the Norwegian WMS, we first assessed the main treatment options for each main fraction of waste collected, and specific waste treatments related to specific sub-fractions, i.e., plastic waste recycling options for specific plastic wastes (PET, HDPE, PP etc.). The resolution of the model was constrained by 1) the detail and availability of waste composition data, and 2) available data in literature, public information, or communication with industry. Section 1.5 of SI1 provides an overview of the treatment options included in the model, and the WMS processes connected to collection, sorting, and general infrastructure required to operate the system. Table 4 of SI1 also provide an overview of all model assumptions, biproducts, and substituted products from the MSWMS.

## Page 4

Table 1

Overview of the indicators used for assessing the MSWMS for Norway, with description and data sources.

| Indicator category | Indicator | Abbreviation | Description | Data source |
|----------------------|------------|---------------|-------------|-------------|
| General indicator    | Waste generation/cap | Wgen | MSW generation /cap. Provides waste intensity of Norwegian households. | Official statistics (SSB) |
|                      | Waste management cost | Wcost | Waste fee rate per household (adjusted for inflation) of municipal waste management services. | Official statistics (SSB) |
| Aggregate Material Flow Indicators | Recycling Rate | RR | The calculation framework of Haupt et al. (2017) is used to define real recycling as the amount of material that is potentially available for reintroduction as secondary raw materials to the market (Haupt et al., 2017), adjusting for material loss through the treatment chain. | Model result, based on waste treatment chain mapping (S11) and official waste accounts (SSB) |
|                      | Incineration Rate | IR | Includes all inputs to incineration, both direct and indirect from recycling process loss. Only the mass of waste that is combusted is included in the indicator, subtracting the ash and non-combusted materials that need further treatment. | Ibid |
|                      | Bio-Degradation Rate | Bio-DR | Indicates the material loss due to aerobic digestion of biodegradable waste in composting, landfills, or anaerobic digestion plants for the given year. | Ibid |
|                      | Landfilling Rate | LR | Accounts for the waste sent directly to landfill and landfill treatment of ash from incineration and waste with no heating value from recycling process loss. | Ibid |
| System Specific Material Flow Indicators | Material Collection Rate | MCR | Representing the collection of waste fractions that are collected within source separation schemes, as a percentage of the total generation of waste fractions. MCR is the successful collection of high-quality waste materials accounting for the misplacement of source separable fraction in the residual waste | Waste composition analysis data (observational) |
|                      | Downstream Recycling Rate | dsRR | Estimates the effectiveness of the downstream recycling, dsRR is the recycling rate specific to recycling processes in the system, looking at the recycling system in isolation, not including loss due to misplacement of waste or sorting activity prior to the recycling process. | Company and literature data on recycling technology (S11) |
|                      | Recycling Effectiveness | RE | Defined as the product of MCR and dsRR, indicating how effective the WMS is at collecting and recycling materials. MCR, dsRR and RE in combination give a more precise overview of the resource management of the WMS, offering the possibility of assessing parts of the whole system, or individual waste fractions recycling performance. | Model result |
|                      | Energy Recovery | E-REC | Following the method by Istrate et al. (2021) we include an indicator for recovered energy, an important aspect of resource efficient waste management (Istrate et al., 2021). | Model result, based on composition data and energy efficiency model input (S11) |
|                      | Phosphorus Recovery | P-REC | Estimates the amount of phosphorus recovered from food and garden waste treatments in terms of recovered bioavailable P per ton MSW generated. | Model result, based on composition data and literature on biological treatment technology for food and garden waste. |
| Life Cycle Impact Indicators | Climate change, Particulate matter, Acidification potential, Eutrophication potential, Toxicity | CC, PM, TAP, FEP, TOX | Due lacking data on the composition of organic waste in the contamination flows, we provide estimates on the P flow resulting from the actual treatments of specific source separated waste fractions. | Model result, based on Life Cycle Inventory data (S12) and waste treatment chain mapping (S11) |
|                      | Human Health Indicator | HHI | To assess the environmental impacts of the WMS, we construct five life cycle emission indicators to estimate multiple environmental stressors. One of the most investigated environmental stressors is greenhouse gas emissions (GHG), assessing the climate change impact of systems. Other important emissions from WMSs highlighted in literature are local air pollution in the form of particulate matter formation, acidification, nutrient enrichment in the form of eutrophication, and toxic emissions (Laurent et al., 2014; Christensen et al., 2020). These emissions are provided as kg-equivalents per ton MSW generated in the WMS. | Model result, based on ReCiPe2016 endpoint characterization |
|                      | Ecosystem Impacts Indicator | ECO | Assesses the potential human health impacts of the life cycle emissions, estimating the emissions' impacts according to the daily adjusted life years (DALYs) per ton MSW, following the ReCiPe2016 approach (Huijbregts et al., 2017). | Model result, based on ReCiPe2016 endpoint characterization |
|                      | | | Assesses the potential of ecosystem damage in terms of species lost per year due to MSWMS environmental emissions, following the ReCiPe2016 hierarchical approach (Huijbregts et al., 2017). | Model result, based on ReCiPe2016 endpoint characterization |

2.4.2. Waste composition data and contamination

Multiple studies highlight the importance of the physiochemical composition of waste when performing LCA of different waste treatment options (Astrup et al., 2018), especially for waste incineration (Lausselet et al., 2016; Bisinella et al., 2017; Slagstad and Brattlebø, 2013). The same is true for Material and Substance Flow Analysis (MFA/SFA) of WMS (Allesch and Brunner, 2015; Arena and Di Gregorio, 2014).

The MSW sub-fraction composition was estimated by compiling waste analysis studies of household MSW from multiple municipalities and public waste management companies all over Norway. These

## Page 5

analyses are usually performed with standardized methods (Dahlén and Lagerkvist, 2008; Hanssen et al., 2016). If no analysis was found, previous findings in literature, or composition data from waste treatment inventories in ecoinvent was used (Supplementary Table 3 in S11). To assess the physiochemical characteristics of the different sub-fractions of waste, we either used the composition database integrated in EASETECH (Clavreul et al., 2014; Götze et al., 2016), or literature on Nordic waste systems where physiochemical data was available.

Waste composition results were used to estimate the contamination level of waste categories that are source separated. Multiple studies highlight these issues, pointing to potential harmful effects of contaminated food waste (Božym et al., 2015), issues regarding reduced recycling quality of plastic waste (Antonopoulos et al., 2021; Faraca and Astrup, 2019) and paper waste (Sharma et al., 2019), or the risks of flammable products creating challenges at treatment facilities (Ibrahim, 2020). Including these estimates in the model accounts for the first order sorting loss from treatment facilities.

Using composition analysis constitutes a bottom-up approach for assessing the level of misplaced waste occurring in the residual waste category. This has often been calculated using 'put on market' (POM) estimates of different products, using lifetime estimates to calculate the availability of specific waste fractions (Callewaert et al., 2023). The benefit of using waste composition data instead, is that we do not have to rely on assuming lifetimes of different waste products to estimate misplacement rates. Waste characterization can instead be estimated and specified using observational data (Edjabou et al., 2015; Edjabou et al., 2021).

3. Results

3.1. Household MSW trends

Fig. 2 shows the official statistics of Norwegian MSWMS, in conjunction with waste polices in the form of regulations or official strategic goals at the national level. Section 1.1 of SI1 provide an expanded overview of each waste policy implementation covered in the study.

From Fig. 2 some trends can be inferred. Household waste generation has increased over the period, due to increasing and sustained MSW generation per capita rates and population growth. After the implementation of the Norwegian Landfill Ban in 2009 (point 3 in Fig. 2), landfilling rates quickly decreased, with subsequent increase in the incineration rate. We can also observe that material recycling and biological treatment remain stable from 2007, and only marginally increase towards the end of the timeseries. It is important to note that treatment estimates are according to the official definition of recycling provided by SSB, i.e. reporting the quantities sorted for recycling (Avfallsregnskapet 2024). At the same time, the cost, after adjusting for inflation, has steadily increased.

Although the official waste data provides some useful information on the overall trends of the WMS, the level of detail necessary to evaluate the effect of the WMS in terms of resource flows and environmental emissions is still lacking.

3.2. Changes in waste flows

Reviewing the waste composition analysis data, the largest fraction of MSW, residual waste, i.e., mixed waste with no apparent source separation scheme, contains 64–70 % waste fractions that have specific source separation schemes associated with them, i.e., plastic packaging, paper, glass and metal packaging. This indicates a substantial potential for increased source separation. Results also show that in most source separated waste, approximately 10 % (±2 %) of the fraction is polluted or contaminated with unwanted waste. For the food waste fraction, approximately 45 % is avoidable food waste, i.e. food that could have been eaten, was instead thrown away (see SI1 and SI2 for a full overview).

The changes in MSWMS flows are shown in Fig. 3 for year 2009 (a) and 2019 (b).

Comparing the years 2009 and 2019 in Fig. 3, we can more clearly understand the actual waste flows of the MSWMS. We observe the residual waste flow being diverted away from landfilling, reducing landfill demand, while increasing incineration and consequently ash generation. We also observe a substantial increase in wood and hazardous waste incineration, along with a substantial increase in the generation of these specific MSW fractions.

Fig. 2. (a) Total household MSW generation and treatment trend from 2001 to 2021, with waste treatment represented in stacked line plots on the first y-axis (Waste from households 2024), and waste management cost development in inflation adjusted MEUR on the second y-axis. Horizontal striped lines represent the year of a specific waste policy or strategy implementation. (b) Household MSW generation per capita and its respective treatment is represented stacked line graph for the first y-axis, second y-axis shows cost development per capita in EUR over the same period.

## Page 6

In terms of biological and material recycling treatments, the source separated food waste changed from composting to treatment via anaerobic digestion by 70% between 2009 and 2019, leading to reduced organic loss and increased energy recovery through biogas production. We also see that the collection facilities received more MSW, leading to more diversity within the source separation flow, with a reduction in paper waste, and subsequent increase in plastic, glass, and scrap metal. Approximately 22% and 21% of source separated waste is lost due to contamination or lost during recycling in 2009 and 2019 respectively, being disposed of either via incineration or landfilling. The full mass-balanced accounting is provided in S12.

3.3. Environmental impacts of WMS

The environmental impacts from the MSWMS are presented in Fig. 4. The results include the avoided impacts from alternative production of energy, materials, or soil amendments.

The results in Fig. 4a) show that for most categories, except for

Fig. 4. (a) Normalized emissions (person equivalent) for the collection and treatment of all household MSW generated in its respective year, for the characterization factors Climate Change (CC), Freshwater Eutrophication (FEP), Particulate Matter (PM), and Acidification (ADP). Each bar shows the contribution from each waste fraction. (b) Total CO2-eq emissions per MSW fraction, and per WMS process included in the study.

## Page 7

freshwater eutrophication (FEP), environmental impacts have decreased between the modelled years. In Fig. 4b) we observe the importance of avoiding landfilling residual waste. We also see that the main driver of CO2-eq emissions is the incineration of residual waste, followed by hazardous waste. Incineration was responsible for 37% of total CO2-eq emissions in 2009, increasing to 48% in 2019. There are also high contributions from the incineration of plastic both from plastic recycling and WEEE recycling chain.

In terms of reducing CO2-eq emissions, the shift towards biogas treatment of food waste, increased recycling of glass and scrap metal, and increased incineration of wood waste, all contribute significantly when accounting for substitution effects. Glass, paper, and metal treatment show similar results to previous studies (Turner et al., 2016; Salemdeeb et al., 2022; Haupt et al., 2018). For one average ton of MSW generated in 2009, the total CO2-eq emissions increase by 2% when only calculating the direct emissions from the MSWMS. When including emissions credits from substitution effects, CO2-eq emissions are reduced by 26% between the cases.

Human health impacts are dominated by emissions of CO2, PM2.5, and toxicity equivalents. System changes such as an increase in recycling of metals and the substitution of natural gas for heat, contributes significantly to lower human health impacts in 2019 compared to 2009. In terms of potential global ecosystem damage the contribution from CO2-eq emissions is the highest, which consequently drives the reduction in total impacts in 2019 due to lower emissions. Section 2.3 of SI1 provide further visualization of the LCA results for the remaining emission categories.

A full contribution analysis for each emission category is available in SI2. Section 2.5 in SI1 contains a sensitivity analysis of the model, highlighting that the most sensitive parameters for the LCA results are related to the recycling efficiency of steel and paper waste, and the energy efficiency of different waste incineration processes.

3.4. Indicator assessment

Following the MFA and LCA results, Table 2 summarizes the MSWMS indicators estimates for 2009 and 2019.

The total per capita generation of MSW fractions included in the study, had a 0.6% relative increase between 2009 and 2019, with no apparent waste reduction over the period. We also observe an increase in public WMS cost when adjusting for inflation, indicating that operation and treatment of waste in the WMS has become more costly.

The material collection (MCR) and downstream recycling rate (dsRR) indicators provide some insights into the aggregated Recycling Rate (RR) estimate of 28 and 29%. The marginal change in MCR indicates significant issues connected to the collection and sorting of recyclable materials. The dsRR however, has improved with 5 percentage points due to an increase in source separated fractions with lower recycling loss (less paper, more metals and glass), and less food waste to composting, leading to improvements in Recycling Effectiveness (RE). Although national statistics show increased source separation, the high level of residual waste generation counteracts the effectiveness of recovery.

In absolute terms, the recycled material flow increased by 1% over the period, while the increase in energy recovery and the recovery of phosphorus increased substantially, recovering 1457 MJ energy and 0.04 kg phosphorus more per tonne of MSW generated. Further subdividing the RR into biowaste material for soil amendment and materials recycled into SRM, the material recycling rate was 16.7% in 2009 and 17% in 2019 of the total RR. The 1% improvement in the RR was mainly due to the soil amendment flow, with less food waste subjected to aerobic degradation in windrow composting plants.

The environmental indicators show the environmental improvements due to changing MSW treatment flows and shifts in treatment technology. While aggregated impacts scores are lower for 2019, toxicity generation increased, highlighting trade-offs between different treatment options for MSW. The main toxicity contributions are from residual waste incineration and the construction of incineration plants, the steel recycling processes, and increased biofertilizer applied to soil (see SI2 contribution analysis). Although MSW generation was higher in 2019, the MSWMS organization lead to reductions in environmental impacts compared to 2009. However, it is important to highlight that the effect is due to assumptions on substitution effects of the MSWMS bioproducts, which are both sensitive and occasionally highly uncertain.

4. Discussion

4.1. Data and transparency

The overview in Section 1.4 of SI1, shows that multiple assumptions had to be made due to a lack of transparency in specific downstream treatment chains. Although data on main fraction generation and treatment is reliable, the composition and specificity of MSW fractions varies substantially (Provost-Savard et al., 2023). Previous studies have highlighted the lack of transparency in European WMSs (De Meester et al., 2019; Baxter et al., 2016; Blengini et al., 2012; Haraldsson, 2016; Mattson et al., 2023). The largest uncertainties are observed for WEEE, wood recycling, plastic recycling, hazardous waste, carton recycling, and biofertilizer use. The transparency issue has gained some attention at the EU organizational level (Investigating Europe's 2024), however, there seems to be little willingness to address this at the regulatory level (Riksrevisjon 2022).

The issue of substitution of materials and energy has been widely discussed in the LCA literature (Rigamonti et al., 2020; Vadenso et al., 2017), but seems to avoid considerations at the policy level, as pointed out by Corvellec et al. (Corvellec et al., 2022). Actual valorization of materials is an important point to consider and understand when using CE indicators. The sensitivity of the model (Section 2.5, SI1) shows that the recovery of energy and material, and the subsequent avoidance of primary production influences the results substantially. Here the individual modelers choices can influence results dramatically, and subsequently influence the conclusions drawn. Another aspect, also highlight by other studies, is that mass-based indicators are not as useful compared to those that focus on the retention of product value and

## Page 8

function (van Ewijk and Stegemann, 2020; Haupt and Hellweg, 2019; Moraga et al., 2019; Mellquist et al., 2022). However, value-based indicators require transparent information with respect to the types of products that are produced from waste, their price fluctuations, and how the products themselves influence market dynamics (Vadenbo et al., 2017; Weidema et al., 2018). These modelling challenges and uncertainties are all contingent on the transparency of the waste treatment chain.

4.2. WMS resource and environmental performance

Our results indicate the necessity of adjusting official WMS recycling rates, as they are often found to be systematically overestimated and unprecise. For instance, the recycling rates for household MSW reported by Statistics Norway was 44% in 2009 and 41% in 2019 (Vi har ikkje kasta så lite søppel sidan 2009). Compared to the 28 and 29% result from the model. Unprecise statistics and data on recycling could provide unreliable measures of policy success. Table 5 in SI1 shows resource indicators per waste fraction, pinpointing waste fractions with substantial challenges in terms of collection, recycling, and generating environmental impacts. For instance, plastic and paper waste fractions both have challenges with contamination, low collection, and poor recycling yield. Contamination is often associated with increased difficulty of processing waste in recycling facilities (Faraca and Astrup, 2019; Bigum et al., 2017; Blum et al., 2020). The downstream recycling rate encompasses both issues of waste quality and processing loss, which constrains recycling as a resource efficiency measure and circularity strategy (Jabbour et al., 2023; Klotz et al., 2023; Tonini et al., 2022; van Ewijk et al., 2021). This has especially been highlighted in terms of open-loop recycling systems (Haupt et al., 2017).

The phosphorus (P) recovery indicator highlights the importance of tracking specific strategic substances. A limited resource, P recovery has been the subject of multiple studies (Herrera et al., 2022; Li et al., 2020; Tonini et al., 2019). Although the uncertainty of valorization can be substantial for the application of biofertilizer and compost (Tonini et al., 2019), increased nutrient recovery provides benefits that are not captured or communicated in the official statistics. Small substances embedded in bulk waste, can have significant contributions that are hard to assess without expanding the system resolution. This point is further exemplified by the lack of information on critical and strategic raw materials embedded in WEEE and their subsequent treatment (De Meester et al., 2019; Habib et al., 2022; Mattson et al., 2023).

Incineration of waste is a main cause of environmental burdens, being the main driver of CO2-eq emissions in both 2009 and 2019. The observed reduction of emissions is due to less residual waste landfilling and source separation and recycling of paper, scrap metal and glass packaging, with increased contributions from anaerobic digestion in 2019, showing a clear benefit of waste differentiation and material recovery. Model results are also highly sensitive to plastic packaging incineration, showing the importance of avoiding plastic waste incineration, as pointed out by recent studies (Stegmann et al., 2022; Vidal et al., 2024; Bachmann et al., 2023). The stated Norwegian and EU policy of prioritizing solutions higher up in the waste hierarchy should consequently reduce the use of incineration (Scarlat et al., 2019). With a progressively cleaner electricity and district heating mix in the future (Turconi et al., 2014), the present environmental benefit of energy recovery will diminish (Bisinella et al., 2024), further increasing the net emissions of incineration. Although the short-term benefit of moving away from landfilling is clear (Fig. 4b), incineration is far from a sustainable and circular solution to MSW generation. In addition, the increased accumulation of ash is problematic, due to limited landfill capacity leading to potential issues in the future (Blasenbauer et al., 2020; Bruno et al., 2021).

4.3. Circularity up in smoke

In the decades since the landfill ban, national policy narratives have changed markedly. However, the goal of moving towards a CE, with efficient recycling loops, and a high yielding recycling system, has been limited in Norway. We see from the indicators (Table 2) that costs have increased, along with a slight increase in recycling effectiveness (RE). Although we are gathering and recycling slightly more material, the total cost of the WMS is generally increasing year by year. Although recycling has been on the policy agenda since 2002–2004, the overarching policy of implementing the waste hierarchy in Norway was established in 2008. One could argue that implementing the changes necessary to transition will take time, and that the goals are still attainable. Much can indeed happen over the next decade, but due to several challenges from the perspective of the MSWMS, there are reasons for concern.

The implemented policies have largely channeled household MSW flows away from landfilling, mainly into the incinerator. Official statistics report an incineration rate of 54% in 2019, however, our model shows that approximately 65% of all household MSW was treated by incineration in 2019, when adjusting for contamination and recycling loss, with 55% of mass transferred to air and 10% to landfill as ash. Changing landfilling for incineration is not just an observable trend for Norway, but all Nordic countries (Sweden, Denmark, and Finland) exhibit the same trend (Figure 5 in SI1). Although there is significant value in avoiding landfilling, strict landfilling bans will likely push waste towards incineration, which represents a well-known and proven technology compared to a complex recycling infrastructure with unreliable markets for recycled materials.

One consistent challenge highlighted by multiple studies is the downcycling of waste fractions, such as scrap metal (Charpentier Poncelet et al., 2022; Panasiuk et al., 2022), WEEE (Andersson et al., 2019; Bigum et al., 2012), paper (Provost-Savard et al., 2023), and plastic waste (Klotz et al., 2023; Klotz et al., 2022; Schmidt and Laner, 2023). However, our collection rate estimates (MCR) show that inefficient source separation is still a pressing issue. This is consistent with studies suggesting that market dysfunction and cultural aspects could be more important barriers to a CE transition than technical challenges (Kirchherr et al., 2018). Human behavioral studies on household recycling practice show that knowledge of the benefits of source separation correlate with increased sorting behavior (Wang et al., 2020; Schill and Shaw, 2016; Thomas and Sharp, 2013). Despite the policy focus on source separation, the residual waste fraction consistently contains 60 to 70% recyclables in Norway. Current policy frameworks fail to address these aspects, indicating a need for a better understanding of the both the collection infrastructure, and how both people and organizations engage with the implemented solutions.

The overall environmental performance of the WMSMS has improved, and some of the waste materials are collected and valorized in greater quantity than previously. But CE policy goals are still far from being realized. Previous studies have criticized a lacking regulatory framework (Calisto Friant et al., 2021; Kirchherr et al., 2018), accepting an idealization of market dynamics (Corvellec et al., 2022; Villalba-Eguiluz et al., 2023), or for not acknowledging social and institutional aspects of waste generation (Moreau et al., 2017; Savini, 2023). One could add to this the possibility of lock-in effects of existing incineration infrastructure (Aminoff and Sundqvist-Andberg, 2021). The policy narrative often emphasizes holistic perspectives but lacks specific targets to support systemic change (Calisto Friant et al., 2021; Morseletto, 2020).

5. Conclusion

The circular success of a WMS is determined by the quantity of treated waste that becomes recycled, as well as its economic and environmental system performance. This is only partially controllable by

## Page 9

actors in the WMS. Hence, several apparent dilemmas need to be considered when setting policy goals for the WMS:

(1) Material efficiency and environmental impact indicators should be considered to measure and guide CE success. At the same time, an optimal WMS cannot close all resource loops. Reducing the throughput of the system through reduced demand, increased product lifetimes, and incentivized product reuse measures should therefore hold priority compared to general recycling rates.

(2) Policies should support transparency with respect to costs and actual final output. Transitioning from mass-based to value-based indicators are contingent on waste sector transparency. Diverting recyclables away from residual waste should hold priority, however, at the same time, transparency in the treatment chain of these recyclables also need regulatory attention.

(3) Bans on landfilling are effective, but not likely to lead to increased recycling rates if there is no functional recycling infrastructure to utilize or scale up, and existing or future incineration capacity can induce infrastructure lock-in effects. Incentives should not support material destruction.

(4) Improved output of SRMs is achievable, however, there are obvious limits in terms of cost, product quality, acceptance, and demand. This represents a critical area for future research, to better understand how policy measures could be developed and applied in a different way than today.

**CRediT authorship contribution statement**

Kim Rainer Mattson: Writing – original draft, Visualization, Validation, Software, Methodology, Investigation, Formal analysis, Data curation, Conceptualization. Johan Berg Pettersen: Writing – review & editing, Supervision, Resources, Funding acquisition, Conceptualization. Helge Brattebø: Writing – review & editing, Supervision, Conceptualization.

**Declaration of competing interest**

The authors declare the following financial interests/personal relationships which may be considered as potential competing interests: Kim Rainer Mattson reports financial support was provided by SINTEF Energy Research. If there are other authors, they declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

All data provided as Supplementary information.

**Acknowledgements**

This work is part of the CircWtE project co-funded by industry and public partners and the Research Council of Norway under the SIRKULÆRØKONOMI program (CircWtE - 319795).

**Supplementary materials**

Supplementary material associated with this article can be found, in the online version, at doi:10.1016/j.resconrec.2024.107838.

**References**

Barles, S., 2014. History of waste management and the social and cultural representations of waste. The Basic Environmental History. Springer International Publishing, Cham, pp. 199-226. https://doi.org/10.1007/978-3-319-09180-8_7 (eds. Agnoletti, M. & Neri Serneri, S.).

Environment, U. N. Global Waste Management Outlook. UNEP - UNEnvironmentProgramme http://www.unep.org/resources/report/global-waste - management-outlook (2015).

Hoornweg, D., Bhada-Tata, P., Kennedy, C., 2013. Environment: waste production must peak this century. Nature 502, 615-617.

Short-lived Climate Forcers, ed. Intergovernmental Panel on Climate Change (IPCC), 2023. Climate Change 2021 – The Physical Science Basis: Working Group I Contribution to the Sixth Assessment Report of the Intergovernmental Panel On Climate Change. Cambridge University Press, Cambridge, pp. 817-922. https://doi.org/10.1017/9781009157896.008.

EC. COMMUNICATION FROM THE COMMISSION TO THE EUROPEAN PARLIAMENT, THE COUNCIL, the European economic and social committee and the committee of the regions. (2020).

Khatiwada, D., Golzar, F., Mainali, B., Devendran, A.A., 2021. Circularity in the management of municipal solid waste – a systematic review. Environ. Clim. Technol. 25, 491-507.

Pires, A., Martinho, G., 2019. Waste hierarchy index for circular economy in waste management. Waste Manag 95, 298-305.

Tisserant, A., et al., 2017. Solid waste and the circular economy: a global analysis of waste treatment and waste footprints. J. Ind. Ecol. 21, 628-640.

Kaza, S., Yao, L., 2018. At a glance: a global picture of solid waste management. What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050 17-38. https://doi.org/10.1596/978-1-4648-1329-0.ch2.

Municipal waste statistics. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Municipal_waste_statistics. 2024.

Waste from households. SSB https://www.ssb.no/en/natur-og-miljo/avfall/statistikk/a/vall-fra-hushalda. 2024.

Calisto Friant, M., Vermeulen, W.J.V., Salomone, R, 2021. Analysing European Union circular economy policies: words versus actions. Sustain. Prod. Consum. 27, 337-353.

Moreau, V., Sahakian, M., van Griethuysen, P., Vuille, F., 2017. Coming full circle: why social and institutional dimensions matter for the circular economy. J. Ind. Ecol. 21, 497-506.

Sutcliffe, T.E., Ortega Alvarado, I.A., 2021. Domesticating circular economy? An enquiry into Norwegian subnational authorities' process of implementing circularity. J. Environ. Policy Plan. 23, 752-765.

Antonioli, B., Massarutto, A., 2012. The municipal waste management sector in Europe: shifting boundaries between public service and the market. Ann. Public Coop. Econ. 83, 505-532.

Aragao, A., 2020. Polluter-pays principle. Encyclopedia of Contemporary Constitutioalism. Springer International Publishing, Cham, pp. 1-24. https://doi.org/10.1007/978-3-319-31739-7_163-1 (eds. Cremades, J. & Hermida, C.).

Waste Norway. Norsk avfallspolitikk - Veien fra deponi til ressurs. (2015).

EC. Directive (EU) 2018/851 of the European Parliament and of the Council of 30 May 2018 amending Directive 2008/98/EC on waste (Text with EEA relevance. (2018).

Karim, M., Corazzini, B., 2019. The current status of MSW disposal and energy production: a brief review of waste incineration. MOJ Ecol. Environ. Sci. 4.

Scarlat, N., Fahl, F., Dallemand, J.F., 2019. Status and opportunities for energy recovery from municipal solid waste in Europe. Waste Biomass Valorization 10, 2425-2444.

van Ewijk, S., Stegemann, J.A., 2020. Recognising waste use potential to achieve a circular economy. Waste Manag 105, 1-7.

Compagnoni, M., 2022. Is Extended Producer Responsibility living up to expectations? A systematic literature review focusing on electronic waste. J. Clean. Prod. 367, 133101.

Brogaard, L.K., Christensen, T.H., 2016. Life cycle assessment of capital goods in waste management systems. Waste Manag 56, 561-574.

Baeyens, J., Brems, A., Dewil, R., 2010. Recovery and recycling of post-consumer waste materials. Part 2. Target wastes (glass beverage bottles, plastics, scrap metal and steel cans, end-of-life tyres, batteries and household hazardous waste). Int. J. Sustain. Eng. 3, 232-245.

Krook, J., Eklund, M., 2010. The strategic role of recycling centres for environmental performance of waste management systems. Appl. Ergon. 41, 362-367.

Laurent, A., et al., 2014. Review of LCA studies of solid waste management systems – Part II: methodological guidance for a better practice. Waste Manag 34, 589-606.

Cherubini, F., Bargigli, S., Ulgiati, S., 2009. Life cycle assessment (LCA) of waste management strategies: landfilling, sorting plant and incineration. Energy 34, 2116-2123.

Di Maria, F., Mastrantonio, M., Uccelli, R., 2021. The life cycle approach for assessing the impact of municipal solid waste incineration on the environment and on human health. Sci. Total Environ. 776, 145785.

Duan, Z., Scheutz, C., Kjeldsen, P., 2021. Trace gas emissions from municipal solid waste landfills: a review. Waste Manag 119, 39-62.

Fruegarad, T., Christensen, T.H., Astrup, T., 2010. Energy recovery from waste incineration: assessing the importance of district heating networks. Waste Manag 30, 1264-1272.

Lee, U., Han, J., Wang, M., 2017. Evaluation of landfill gas

## Page 10

Table 1: Summary of the study's findings on the impact of various factors on the success of the project.

## Page 11

K.R. Mattson et al.Resources, Conservation & Recycling 210 (2024) 107838

Blum, N.U., Haupt, M., Bening, C.R., 2020. Why “Circular” doesn’t always mean “Sustainable. Resour. Conserv. Recycl. 162, 105042.

Jabbour, C.J.C., Colasante, A., D’Adamo, I., Rosa, P., Sassanelli, C, 2023. Comprehending e-waste limited collection and recycling issues in Europe: a comparison of causes. J. Clean. Prod. 427, 139257.

Klotz, M., Haupt, M., Hellweg, S., 2023. Potentials and limits of mechanical plastic recycling. J. Ind. Ecol. 27, 1043-1059.

Tonini, D., et al., 2022. Quality of recycling: urgent and undefined. Waste Manag 146, 11-19.

van Ewijk, S., Stegemann, J.A., Ekins, P., 2021. Limited climate benefits of global recycling of pulp and paper. Nat. Sustain. 4, 180-187.

Herrera, A., et al., 2022. Environmental performance in the production and use of recovered fertilizers from organic wastes treated by anaerobic digestion vs synthetic mineral fertilizers. ACS Sustain. Chem. Eng. 10, 986-997.

Li, B., et al., 2020. Food waste and the embedded phosphorus footprint in China. J. Clean. Prod. 252, 119909.

Tonini, D., Saveny, H.G.M., Huygens, D., 2019. Environmental and health co-benefits for advanced phosphorus recovery. Nat. Sustain. 2, 1051-1061.

Stegmann, P., Daioglou, V., Londo, M., van Vuuren, D.P., Junginger, M., 2022. Plastic futures and their CO2 emissions. Nature 612, 272-276.

Vidal, F., et al., 2024. Designing a circular carbon and plastics economy for a sustainable future. Nature 626, 45-57.

Bachmann, M., et al., 2023. Towards circular plastics within planetary boundaries. Nat. Sustain. 6, 599-610.

Turconi, R., Tonini, D., Nielsen, C.F.B., Simonsen, C.G., Astrup, T., 2014. Environmental impacts of future low-carbon electricity systems: detailed life cycle assessment of a Danish case study. Appl. Energy 132, 66-73.

Bisinella, V., Schmidt, S., Varling, A.S., Laner, D., Christensen, T.H., 2024. Waste LCA and the future. Waste Manag 174, 53-75.

Blasenbauer, D., et al., 2020. Legal situation and current practice of waste incineration bottom ash utilisation in Europe. Waste Manag. 102, 868-883.

Bruno, M., et al., 2021. Material flow, economic and environmental assessment of municipal solid waste incineration bottom ash recycling potential in Europe. J. Clean. Prod. 317, 128511.

Charpentier Poncelet, A., et al., 2022. Losses and lifetimes of metals in the economy. Nat. Sustain. 5, 717-726.

Panaszuk, D., et al., 2022. International comparison of impurities mixing and accumulation in steel scrap. J. Ind. Ecol. 26, 1040-1050.

Andersson, M., Ljunggren Söderman, M., Sandén, B.A., 2019. Challenges of recycling multiple scarce metals: the case of Swedish ELV and WEEE recycling. Resour. Policy 63, 101403.

Bigum, M., Brogaard, L., Christensen, T.H., 2012. Metal recovery from high-grade WEEE: a life cycle assessment. J. Hazard. Mater. 207-208, 8-14.

Klotz, M., Haupt, M., Hellweg, S., 2022. Limited utilization options for secondary plastics may restrict their circularity. Waste Manag 141, 251-270.

Schmidt, S., Laner, D., 2023. The environmental performance of plastic packaging waste management in Germany: current and future key factors. J. Ind. Ecol. 27, 1447-1460.

Kirchherr, J., et al., 2018. Barriers to the Circular Economy: evidence From the European Union (EU). Ecol. Econ. 150, 264-272.

Wang, S., Wang, J., Yang, S., Li, J., Zhou, K., 2020. From intention to behavior: comprehending residents’ waste sorting intention and behavior formation process. Waste Manag 113, 41-50.

Schill, M., Shaw, D., 2016. Recycling today, sustainability tomorrow: effects of psychological distance on behavioural practice. Eur. Manag. J. 34, 349-362.

Thomas, C., Sharp, V., 2013. Understanding the normalisation of recycling behaviour and its implications for other pro-environmental behaviours: a review of social norms and recycling. Resour. Conserv. Recycl. 79, 11-20.

Villalba-Eguiluz, U., Sahakian, M., González-Jamet, C., Etxezarreta, E., 2023. Social and solidarity economy insights for the circular economy: limited-profit and sufficiency. J. Clean. Prod. 418, 138056.

Savini, F., 2023. Futures of the social metabolism: degrowth, circular economy and the value of waste. Futures 150, 103180.

Aminoff, A., Sundqvist-Andberg, H., 2021. Constraints leading to system-level lock-ins—the case of electronic waste management in the circular economy. J. Clean. Prod. 322, 129029.

Morseletto, P., 2020. Targets for a circular economy. Resour. Conserv. Recycl. 153, 104553.

