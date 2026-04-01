## Page 1

An economic and global warming impact assessment of common sewage sludge treatment processes in North America

Ziyi Zhuang<sup>a</sup>, Badr A. Mohamed<sup>a, b</sup>, Loretta Y. Li<sup>a</sup>, Omar Swei<sup>a, *</sup>

<sup>a</sup> Department of Civil Engineering, The University of British Columbia, CEME-2001, 6250 Applied Science Lane, Vancouver, British Columbia, V6T 1Z4, Canada  
<sup>b</sup> Department of Agricultural Engineering, Cairo University, Giza, 12613, Egypt

A R T I C L E I N F O

Handling Editor: M.T. Moreira

Keywords:
Biosolids  
Global warming potential  
Life cycle assessment  
Life cycle cost analysis  
Sewage sludge treatment

A B S T R A C T

This study details a probabilistic life cycle assessment model to evaluate the environmental (i.e., global warming potential) and economic impact of four common sewage sludge treatment methods (anaerobic digestion, incineration, composting and pyrolysis) coupled with their most common end-of-life scenarios for the North American context. The model is subsequently applied to a realistic case study where each technology is assessed over a 10-year analysis period based on data made available by a Canadian municipality. For the case study, pyrolysis and anaerobic digestion coupled with agricultural land application have an expected global warming impact at least 46% and 60% lower, respectively, than the alternative treatment methods. Conversely, composting and pyrolysis have an expected life cycle cost at least 32% and 27% lower, respectively, than the competing treatment alternatives. Composting is able to achieve its relatively low life-cycle costs through the affordability of the required capital investments; conversely, pyrolysis is able to reduce its life-cycle cost through the recovery of valuable resources such as energy, fertilizer, and fuel. These findings and the resulting tool from this work will aid decision-makers as they seek sustainable sewage sludge treatment strategies.

1. Introduction

Significant quantities of municipal sewage sludge (SS) and biosolids, the by-product of wastewater treatment plants (WWTPs), pose major environmental and economic challenges to municipalities (Lee et al., 2020). The production of SS is expected to rise in the future due to increasingly stringent requirements around wastewater treatment coupled with increasing population growth (Teoh and Li, 2020). In the European Union, the production of sewage sludge has increased by more than 50%, from 6.5 million tonnes (MT) of dried sludge in 1992 to 10.9 MT in 2015 (Werle and Sobek, 2019). The challenges facing municipalities around sewage sludge treatment are further exacerbated by the environmental and human health impacts imposed by its mismanagement (Barry et al., 2019). Relevant environmental concerns include those related to heavy metals (Kelessidis and Stasnikas, 2012), emerging contaminants, compounds found in household products such as polybrominated diphenyl ethers (PBDEs) and perfluoroalkyl substances (PFASs) (Zaker et al., 2019), pharmaceuticals and personal care products (North, 2004), biosolids and sludge-amended soil (Kim et al., 2017) and reactivation of pathogens in some biosolid treatment scenarios, and greenhouse gas emissions (Grobelak et al., 2019).

The rapid increase in sewage sludge production and associated environmental concerns have motivated municipalities and local government agencies to revisit and improve their existing management techniques. Conventional SS treatments include anaerobic digestion (Vasco-Correa et al., 2018), composting (Kelessidis and Stasnikas, 2012) and incineration (Hospido et al., 2005). In addition, thermochemical sludge treatment methods such as pyrolysis have been developed to maximize energy and resource recovery and to produce biochar to be used as a fertilizer (Bora et al., 2020; Syed-hassan et al., 2017). Common disposal methods in North America include agricultural application (Singh and Agrawal, 2008) and landfilling (Tarpani et al., 2020). In the United States more than half of produced sludge is applied to soil for agricultural purposes or land restoration (Shaddel et al., 2019) and approximately half is landfilled (Liu et al., 2021). This reality is despite the fact the application of sewage sludge as a land amendment can cause the migration of contaminants to the surrounding environment (Zaker et al., 2019). For example, while biochar produced from sewage sludge may destroy some organic pollutants, heavy metals cannot be destroyed during the pyrolysis process, potentially leaching into the surrounding environment (Li et al., 2019).

Life cycle assessment (LCA) and life cycle cost analysis (LCCA)

## Page 2

provide two useful frameworks to evaluate the environmental and economic impacts of alternative treatment techniques and end-of-life disposal methods. LCA involves tracking the environmental releases over the life cycle of the product, from the extraction of raw materials to the final disposal or recycling of the product (Lim, 2012). As a technical approach, this method has been applied to WWTPs since the late 1990s (Lim, 2012). Teoh and Li (2020) authored an informative, comprehensive review of 67 sewage sludge treatment LCA studies published between 2000 and 2018. Their review demonstrated that (1) past LCA studies have varied considerably in terms of their system boundary; and (2) no study to date has evaluated anaerobic digestion, incineration, composting, and pyrolysis simultaneously. This reality makes it difficult to discern the relative performance of each treatment method when reviewing the past literature. A more recent study by Tarpani et al. (2020) evaluated all four treatment methods but for the European context only.

LCCA is regarded as a useful tool to assess the economic performance of various sewage sludge treatment processes throughout their life cycles (Xu et al., 2014). This method is similar to LCA but considers costs instead of environmental impacts. LCCA aims to help decision-makers identify potential trade-offs between initial capital investments and long-term operational and maintenance requirements (McNamara, 2018). Hong et al. (2009) conducted environmental and economic assessments of the most commonly used sludge management techniques in Japan: dewatering, composting, drying, incineration, incinerated ash melting and dewatered sludge melting, each with and without digestion. For the economic assessment, their study incorporated costs associated with construction, energy consumption, equipment and labor, maintenance, and final disposal. Xu et al. (2014) performed a similar LCCA for 13 sewage sludge-treatment scenarios in China. Murray et al. (2008) also evaluated the economic performance of sewage sludge handling options in China, which included capital, operational, and transportation costs of different treatments. In general, though, studies related to the economics of sludge treatment methods are scarce. Barry et al. (2019) also conducted an LCCA, but their study only analyzed one sludge treatment method, pyrolysis.

An important consideration for an LCA and LCCA is the explicit incorporation of uncertainty. Uncertainty is unavoidable in making life-cycle decisions due to issues underlying life cycle inventory and impact assessment methods (Alyaseri and Zhou, 2019). Failure to consider these uncertainties may reduce the credibility of outcomes (Alyaseri and Zhou, 2019). Even though life-cycle inventory (LCI) databases, such as ecoinvent (Wernet et al., 2016), include considerable data for relevant life cycle processes, the lack of available LCI data beyond the European context introduces several uncertainties for modeling competing technologies across regions (Lloyd and Ries, 2007).

Three common methods are used to handle LCA-related uncertainties: sensitivity analysis, qualitative assessment, and quantitative assessment (Maurice et al., 2000). Sensitivity analysis is typically conducted via a one-factor-at-a-time approach, meaning that a single factor is shifted and changes in the response variable are recorded (Groen et al., 2014). The qualitative assessment includes the classification of data and sorting them based on factors that may cause variations in LCA outcomes. The quantitative assessment generally includes probabilistic simulation and Bayesian methods (e.g., (Alyaseri and Zhou, 2019; Lloyd and Ries, 2007).

Sensitivity analysis has been widely used to assess uncertainty in LCA and LCCA studies of sewage sludge treatment approaches (e.g., Francini et al., 2019; Piao et al., 2016). A shortcoming of a simple sensitivity analysis is that it does not consider the possible correlation between multiple uncertain factors, which has motivated the utilization of other analytical approaches such as Monte Carlo sampling. LCA studies that probabilistically evaluate available sewage sludge treatment technologies via Monte Carlo methods, despite their noted value, are few and far between. Alyaseri and Zhou (2019) conducted a Monte Carlo simulation to compare two treatment methods: anaerobic digestion and incineration. Monte Carlo analysis was used to simulate various input parameters, which followed distributions such as uniform, lognormal and Gaussian.

1.1. Research aims

Past sewage sludge treatment studies have primarily focused on the environmental effects of various technologies within Europe and Asia. Few studies have considered the life-cycle cost of these technologies, and there have been limited efforts to evaluate these technologies within North America. As noted by Yoshida et al. (2013), life-cycle impacts can vary substantially across geographical boundaries due to differences in regional factors such as electricity production. Furthermore, a limited number of past efforts have utilized probabilistic methods to quantify their uncertainties.

We aim to enhance current practice by evaluating the environmental (specifically global warming potential, GWP) and economic impact of four sewage sludge treatment processes (anaerobic digestion, incineration, composting, and pyrolysis) and three disposal methods (agricultural application, landfilling, and energy recovery) via probabilistic methods for a case study based in North America. For each treatment method, we focus on the most common disposal method(s) for the local context. These sewage sludge management strategies have been selected given that the former three treatment processes are widely used in North America while the latter, pyrolysis, is increasingly used in practice (Tarpani et al., 2020). This paper emphasizes GWP given that decision-makers as well as researchers have focused on this metric in recent years (Teoh and Li, 2020).

2. Methodology

The system boundary for the selected sewage sludge treatment methods is outlined in Fig. 1. The functional unit of the LCA study is the treatment of one tonne of sewage sludge on a dry matter (DM) basis, a common functional unit in LCA studies of SS treatment techniques (Tarpani et al., 2020; Yoshida et al., 2013). GWP is evaluated using characterization factors provided by ReCipe (Huijbregts et al., 2016). The LCCA includes costs associated with capital equipment, maintenance, waste disposal, energy, and possible revenue from the sales of recovered resources. Assuming a nominal discount rate of 3.5%, the net present value over a 10-year analysis period is computed for each scenario.

The closed-loop, end-of-life allocation method is applied to assess the environmental and economic impacts. This approach assumes that recovered product is recirculated back into the economy (Nordelof et al., 2019). We assume that recovered products such as heat and electricity replace an equivalent amount of raw material and/or energy inputs once accounting for relevant system inefficiencies as outlined in the supplementary information (SI) document. The treated sludge from the anaerobic digestion and composting process is assumed to be of high quality, meeting the U.S. EPA's Class A requirements, and it is applied on agricultural land according to local regulations. For the pyrolysis process, since high variability exists in the quality and quantity of pyrolysis products (e.g., biochar and bio-oil), conservative estimates related to the product yield and the unit price of each product are made in this study based on previous studies (Cao et al., 2013; Kim and Parker, 2008; Pawar et al., 2020). Furthermore, construction and decommissioning of a wastewater treatment plant are excluded in the study since their contributions to the outcomes of the LCA and LCCA are assumed to be insignificant based on past studies (e.g., Yoshida et al., 2013).

Energy modeling inputs and values that are unlikely to change over time (e.g., the specific heat capacity of sewage sludge) are based on a mix of older (e.g., Kim and Parker, 2008) and newer published works. On the other hand, factors such as energy recovery and yields for bio-oil, gas, and biochar that have evolved over time are based on more recent studies (e.g., Arazo et al., 2017; Shahbeig and Nosrati, 2020). In all

## Page 3

Treatment method 1 Anaerobic Digestion

Thickened sludge
Power back to plant
Anaerobic digestion
Mechanical Dewatering
Transportation
Landfill
Scenario 1
Scenario 2

Treatment method 2 Incineration

Thickened sludge
Power back to plant
Mechanical Dewatering
Incineration
Transportation
End-use: Ash to landfill
Scenario 3
Scenario 4

Treatment method 3 Composting

Thickened sludge
Power back to plant
Mechanical Dewatering
Composting
Transportation
Agricultural application
Scenario 5
Scenario 6

Treatment method 4 Pyrolisis

Thickened sludge
Power back to plant
Mechanical Dewatering
Thermal drying
Pyrolysis
Transportation
Agricultural application
Scenario 7
Scenario 8

Fig. 1. System boundaries for the five sludge treatment methods considered in the study.

instances, we account for uncertainty in these values as part of our life-cycle inventory analysis discussed in Section 2.3.

2.1. System boundary overview

2.1.1. Anaerobic digestion
As shown in Fig. 1, the thickened sludge is digested in the absence of oxygen and under controlled conditions by the action of microorganisms to generate biogas and digested sludge (Hospido et al., 2005). The temperature in the digester is maintained at 35 °C. The biogas generated in the process is normally used to produce electricity and heat, which can be reused in the sewage sludge treatment process (Tarpani and Azapagic, 2018). The surplus energy can be sold on the market to generate additional revenue (Caposcuitti et al., 2020). The digested sludge, mixed with a polymer, is directed to a mechanical dewatering process using a membrane filter press to reduce the water content. After that, the final product, containing about 40% of dry matter, can be disposed. In British Columbia, the most common ways to dispose of biosolids are landfilling and agricultural application (Ministry of Environment of British Columbia, 2017). These two disposal methods are the most common end-of-life scenarios for anaerobically digested biosolids in North America. For example, Seiple et al. (2017) estimate that 55% of post-anaerobically digested sludge in the United States is land applied, while the remainder of the biosolids are typically landfilled (Vutai et al., 2016).

For landfilling, the sewage sludge is disposed at a municipal solid waste landfill according to local regulations as shown for Scenario 1 in Fig. 1. For agricultural application, biosolids can be used as a substitute for synthetic fertilizers in local farms, which is labelled as Scenario 2 in Fig. 1. The amount of fertilizer that can be produced is estimated based on the phosphorus and nitrogen content in the treated sludge (Tarpani et al., 2020). Table S3 and Table S4 of the supplementary information (SI) document provides further details around our energy modeling assumption with further details around our life-cycle inventory data in Table S9 and Table S10.

2.1.2. Incineration
Before being delivered to the incinerator, the thickened sludge, which is mixed with a polymer, is mechanically dewatered by 70–75% to reduce transport expenditures and augment fuel qualities (Jungbluth and Chudacoff, 2007). Afterwards, the dewatered sludge is transferred to municipal solid waste incinerator plants (MSWI). Because the data for incineration are retrieved from the ecoinvent database (Wernet et al., 2016), this study primarily relies on lifecycle inventory data for MSWI plans in Europe. The typical design for a MSWI plant includes two or three incineration lines in parallel. For each line, a grate-type furnace is equipped (Jungbluth and Chudacoff, 2007). Energy from incineration is used to generate useful heat and electricity. The gross heat and electricity generation efficiencies are assumed to be 25.6% and 13%, respectively (Jungbluth and Chudacoff, 2007). The recovered energy is assumed to be reused in the incineration plant. The solid residues of the incineration process are usually landfilled, as shown as Scenario 3 in Fig. 1. Relevant data around our energy modeling and inventory data for incineration can be found in Table S5 and Table S11 of the SI document.

Generally, the bottom ash is disposed in a sanitary landfill, and fly ash is disposed as hazardous waste (Tarpani et al., 2020). Past studies

## Page 4

have shown that phosphorous recovery (e.g., calcium phosphate, struvite, phosphorous-rich slag) frequently occurs during the treatment of wastewater (Ding et al., 2021). For example, in North America there is a growing number of full-scale, operational recovery units in wastewater treatment plants that primarily produce struvite (Shaddel et al., 2019). As a result, our study does not consider phosphorous recovery from the incinerated ash, as we assume that phosphorous recovery has occurred further upstream in the management of sewage sludge. Similarly, while some research efforts have highlighted the possible economic and environmental benefits of utilizing sewage sludge ash in the construction sector, such practices are uncommon in North America (Bubalo et al., 2021), and so we have excluded this end-of-life scenario from our system boundary. Finally, because this study focuses on the prevalent uses of each treatment method within the local context, we do not consider the possibility to combine anaerobic digestion with incineration, which has been explored as a sustainable management strategy in the academic literature (Chen et al., 2022). These points highlight that the findings of our comparative LCA-LCCA are sensitive to the defined system boundary.

2.2. Composting

For composting, the thickened sewage sludge is first dewatered by the use of centrifuge dewatering, which can achieve about 27% of total solids (TS). Afterwards, the dewatered sludge is mixed with a bulking agent. After mixing, the sludge is then transferred to windrows and composted under controlled conditions to achieve a satisfactory composition. The finished product is transported to agricultural land. The system is credited for an equivalent amount of synthetic fertilizer, which is estimated according to the phosphorus content in the compost (Tarpani and Azapagic, 2018; Sablayrolles et al., 2010). The same range of nutrient recovery rates is used for composting and anaerobic digestion (Tarpani et al., 2020). Table S6 and Table S11 of the SI document provides further details around the modeling inputs for composting.

2.2.1. Pyrolysis

The pyrolysis process is assumed to be a fast pyrolysis process without using any catalyst. It is proposed that the filter press can dewater the raw municipal sewage sludge (1% total solids and 99% moisture content) (Chen et al., 2002). After dewatering, the water content can be reduced to 70%–85% moisture content (Zaker et al., 2019). The dewatered sewage sludge will be thermally dried by electric dryers to make the water content in the sludge below 10%. The sludge is then pyrolyzed to produce three products: solid char, bio-oil, and syngas. The main product of fast pyrolysis is bio-oil. The bio-oil can be sold on the market since it has several potential commercial applications, which include heat and power generation, production of chemicals, and upgrading to high-quality hydrocarbon fuels (Czernik and Bridgwater, 2004). Syngas can be used to generate heat energy that can be reused in the pyrolysis system or in the wastewater treatment plants (Rastegari et al., 2019). Biochar can be used be used as fertilizer/soil amendment (Palansooriya et al., 2019). To date, the majority of LCA studies focused on sewage sludge have not considered the possible combustion of bio-oil and gas (e.g., Lam et al., 2020; Zhou et al., 2020), largely due to the limited data and information. For this reason, we have excluded the possible combustion of bio-oil and gas from our system boundary to be consistent with other recent LCA studies, recognizing the importance of future studies around this topic. Details of the key inventory data and their assumptions for pyrolysis can be found in Table S7 and Table S12 of the SI document.

2.3. Life cycle inventory analysis

Having defined the system boundary for each technology, life cycle inventory data are collected for each unit process. Data for energy consumption, gas emissions and conventional costs (e.g., equipment and operation) of the target scenarios are mainly sourced from the Ecoinvent Version 3 (Wernet et al., 2016), relevant literature papers, and municipalities in Canada. We rely on the Ecoinvent version 3 data to conduct LCA of products and systems. This transparency enables us to assess the quality of the data used as part of our study.

The unit prices of raw materials, waste disposal treatment costs, the selling price of some recovered products (e.g., fertilizer and compost) and transportation costs of the aforementioned scenarios are based on data sourced from Statistics Canada and local municipalities in Canada. The GWP impact of different sewage sludge treatment methods are assessed by using the data from Ecoinvent (Wernet et al., 2016) and relevant sewage sludge treatment studies. These data are tabulated in Tables S13–16 of the SI document.

2.4. Estimation of LCI data uncertainty

The uncertainty analysis of the paper is conducted by using Monte Carlo simulation and other probabilistic approaches considering the variation in data values of all related parameters. Given that multiple data sources are used in this study, it is necessary to develop appropriate mathematical models to describe the distribution of the value of each parameter.

Under the anaerobic digestion and incineration scenario, the exchange values between the studied system and the environment for each unit process are primarily retrieved from the Ecoinvent database (Wernet et al., 2016). The Ecoinvent database is one of the few LCI databases that explicitly characterizes uncertainty underlying inventory data (Muller et al., 2016). A semi-quantitative method based on the use of Ecoinvent’s pedigree matrix approach is applied to quantify uncertainty for all flows. The quality of the data was assessed based on five data quality indicators, which are reliability, completeness, and temporal, geographical, and technological correlations to the target system (Yoshida et al., 2013). The Ecoinvent database assumes a lognormal distribution for all uncertain values. The combination of these two types of uncertainty can be used to evaluate the overall total uncertainty for each parameter (Ciroth et al., 2016).

To account for these uncertainties when computing LCA and LCCA impacts, Monte Carlo simulation is utilized due to its capabilities and simplicity (Huijbregts et al., 2001). In order to evaluate the variation in the values of input parameters, different distributions, such as lognormal and uniform, are assigned for each input parameter in the model. For example, the uncertainty of data values retrieved from the Ecoinvent database follow a lognormal distribution (Jungbluth and Chudacoff, 2007). The maximum and minimum costs of landfilling and agricultural application are provided by local municipalities. Therefore, a uniform distribution was applied to the unit cost of these two disposal methods, assuming that each value between the maximum and minimum is equally likely. After determining the distribution for each parameter, a thousand Monte Carlo simulation iterations were performed using random values for each input parameter based on their probability distribution (Setchi et al., 2016). The simulation results can be used to conduct comparative evaluation among the different processes (Huijbregts et al., 2001). The Monte Carlo simulation was constructed as an EXCEL-based tool to enhance its usability for local decision-makers.

In order to assess the 10-year life cycle costs of the four sewage sludge treatment methods, a price forecast model was built for this study. To forecast the future price of electricity, fuel, and diesel energy sources, multiple time-series models have been constructed. Each model forecasts future prices as either a difference-stationary or trend-stationary process (Swei, 2020). Given that the data sample (e.g., electricity unit prices from Statistics Canada and natural gas unit prices from the Government of Alberta) is limited, each time-series was inspected via the autocorrelation function to test for both serial correlation and stationarity. The resulting outputs have been used to construct a

## Page 5

time-series forecast for each energy source. Each time-series model is estimated in log space to account for possible heteroscedasticity, and the \(p\)-values are inspected to ensure statistical significance. The supplementary information (SI) section provides further details around the uncertainty estimates for each unit process as well as the energy price forecast models, which were estimated via R.

2.5. Case study application

The developed model is applied in a realistic case study based on data from a wastewater treatment plant (WWTP) located in British Columbia, Canada. The WWTP is one of the largest in Western Canada and treats approximately 175 billion liters of wastewater every year and serves over 1 million residents. The sludge is currently treated by secondary treatments and the plant uses anaerobic digestion to produce biosolids and methane gas. The treated wastewater effluent is discharged into the nearby river once the sludge is treated. The case analysis includes a comprehensive life-cycle inventory of four different sewage sludge techniques and three common end-use options. The assessment of different sludge treatment technologies accounts for local conditions such as transportation distance, the unit price for each energy source, and costs of waste disposal methods. Table S1 and Table S2 provides details around the composition of the SS at the WWTP.

3. Results and discussion

3.1. Life cycle assessment (LCA)

Fig. 2 presents the deterministic GWP results. “Technology” in Fig. 2 refers to the impacts specific to the treatment process (i.e., pyrolysis, composting, anaerobic digestion, and incinerations) and not common life-cycle stages (e.g., transportation) across the scenarios. As can be seen in Fig. 2, pyrolysis has the lowest expected GWP impact at 247 Mg CO\(_2\)-e (i.e., 282 kg CO\(_2\)-e/1000 kg DM). An important reason for its relatively low total GWP is the credits received for the production of biochar (fertilizer substitution and soil N\(_2\)O emission reduction), natural gas and crude oil substitution (−270 kg CO\(_2\)-e/1000 kg DM). Anaerobic digestion with agricultural application, which is a commonly used sewage sludge treatment technique in North America, has the second lowest expected GWP at 296 Mg CO\(_2\)-e (338 kg CO\(_2\)-e/1000 kg DM). The major contributor towards its impact is CO\(_2\) released from the biogas combustion process (576 kg CO\(_2\)-e/1,000 kg DM). At the end-of-life, this technology receives a credit for energy recovery and fertilizer substitution (−127 kg and −239 kg CO\(_2\)-e/1000 kg DM, respectively). The next best option is composting with a total impact of 576 Mg CO\(_2\)-e (658 kg CO\(_2\)-e/1000 kg DM), followed by anaerobic digestion with landfilling with an expected impact of 684 Mg CO\(_2\)-e (782 kg CO\(_2\)-e/1000 kg DM). Incineration has the largest expected GWP for our case study, with a total impact of 6842 Mg CO\(_2\)-e (7822 kg CO\(_2\)-e/1000 kg DM). The credits for energy recovery from the incinerator can reduce the expected impact by −147 kg CO\(_2\)-e/1000 kg DM.

Table 1 summarizes the probabilistic results for each scenario. The uncertainty analysis highlights for decision-makers the range of possible outcomes related to the five treatment scenarios, which can otherwise not be gleaned from the deterministic results. As can be seen in Table 1, the application of sludge from anaerobic digestion to agricultural land and pyrolysis outperform other technologies in terms of expected GWP. In fact, the expected GWP for anaerobically digested biosolids that are applied to agricultural lands is in fact lower than pyrolysis. For anaerobic digestion with agricultural application, the 95% prediction interval for GWP ranges between −129 Mg CO\(_2\)-e to 487 Mg CO\(_2\)-e. For pyrolysis, the 95% prediction interval is −24 Mg CO\(_2\)-e to 1082 Mg CO\(_2\)-e. Negative values indicate that, in some simulations, the environmental credit from recovered resources exceeds the impact of required inputs.

The coefficient of variation (CV) measures the relative dispersion of data around their mean. The CV for agricultural application of digested sludge and pyrolysis process is considerably higher than that of the other processes at 0.6 and 0.9, respectively. This outcome is largely due to the considerable uncertainty underlying the recovery and recirculation of resources for these two scenarios. This result highlights the value of the probabilistic approach, as past comparative LCA studies are unable to provide insights around the degree to which the difference between two scenarios is of statistical significance. For example, Fig. 3 presents the cumulative distribution function (CDF) plot for the four treatment scenarios. The incineration scenario is removed from Fig. 3 since it has more than ten times the expected GWP impact relative to the other treatment processes. In spite of the uncertainty underlying our scenarios, it is fairly clear that anaerobic digestion followed by land application likely outperforms composting, incineration, and anaerobic digestion coupled with landfilling from a GWP perspective for our case study. This considerable uncertainty also highlights the importance of future research efforts aimed at improving our understanding of the ability of these treatment methods to recover and recirculate valuable resources.

3.2. Life cycle cost analysis

Fig. 4 presents the LCCA results for each scenario as well as the relative contribution of each lifecycle phase towards total life cycle costs for our case study. As can be noted in Fig. 4, composting has the lowest expected life cycle cost at $14.0 million ($12,200/1000 kg DM) due to its low capital investment costs, which are about half of those for the competing technologies. The second lowest cost option is pyrolysis with anticipated life-cycle expenditures of $14.8 million ($12,900/1000 kg DM), followed by the two AD processes. The life-cycle cost of both AD processes is approximately $20.5 million ($17,900/1,000 kg DM). By selling its by-products (biochar and bio-oil) and recovered energy from the biogas, the pyrolysis process is able to generate revenues of $10.7 million, reducing its total LCC by about 42%. Incineration is the most expensive treatment method with an overall LCC of $20.6 million ($18,000/1,000 kg DM). Although revenue can be generated from the recovered energy from incineration, waste management and transportation costs for incineration are much higher than those of other treatment methods, contributing 22% and 13% to total life-cycle costs, respectively. Waste management costs are insignificant for all other treatment methods. The primary reason for these high costs is the large amount of ash residues produced from incineration and the extended transportation distance between the incineration plant and landfill site (−450 km for the case study). Furthermore, additional expenditures are required for managing toxic material and air pollutant emissions from the incineration process. Having said that, this outcome would have inevitably shifted if, for example, our case study assumed a lower transport distance and/or accounted for phosphorus recovery from the incinerated ash. The main contributor to the total LCC over 10 years is capital costs for all the treatment methods, contributing around 60%–80% of the total expenditures.

## Page 6

Table 1

| Treatment Process | Probabilistic Mean | Standard Deviation | Coefficient of Variation (CV) | 2.5% Percentile | 97.5% Percentile |
|-------------------|------------------|-------------------|----------------------------|-----------------|-----------------|
| AD: Landfilling   | 689              | 48                | 0.1                        | 604            | 792            |
| AD: Agricultural App. | 260            | 156               | 0.6                        | -129           | 487            |
| Incineration       | 6927             | 1141              | 0.2                        | 5051           | 9519           |
| Pyrolysis          | 334              | 288               | 0.9                        | -24            | 1082           |
| Composting         | 584              | 95                | 0.2                        | 419            | 798            |

Fig. 3. Cumulative distribution function (CDF) plot of GWP (Mg CO₂-e) for anaerobic digestion followed by agricultural application, anaerobic digestion followed by landfilling, composting, and pyrolysis.

Fig. 4. Expected life cycle cost of five sewage sludge treatment scenarios over their full life cycle.

Table 2 presents the results generated from the probabilistic analysis for the five treatment processes, with pyrolysis and composting outperforming the other treatment methods. These results are accompanied with Fig. 5, which plots the CDF of the life-cycle cost for each scenario. According to the 95% prediction interval per Table 2, the total LCC of pyrolysis ranges from $9.0 million to $21.8 million, while the cost of composting ranges between $11.8 million and $16.6 million. Although the pyrolysis process has a higher probabilistic mean and 97.5% percentile than composting process, pyrolysis has lower values than composting process at the 2.5% limit. This result implies that it is fully possible that pyrolysis will have a lower life-cycle cost than composting. This overlap in the distributions makes it difficult to conclude with complete certainty which of these two processes is more cost-effective. Similarly, there is considerable overlap in the distributions for the other three treatment methods. Although the incineration process has the highest probabilistic mean ($20.8 million) among these treatment processes, it has a lower LCC than both AD processes at the 97.5% percentile. For some Monte Carlo samples, such as AD with low recovery rates, the incineration process achieves lower LCC than the AD treatment scenarios. In addition, the CV of pyrolysis process is found to be 0.2, which is slightly higher than other treatment processes. This outcome is primarily due to the high variability in the resource recovery rate discussed earlier and potential profits that can be generated from three products (bio-oil, biochar and syngas) from pyrolysis. The dispersion in LCC across these sludge treatment methods is due to a range of uncertain factors, such as the future prices of energy, the recovery potential, and sales of their products.

3.3. Combined economic and environmental results

Fig. 6 integrates the probabilistic findings presented in Tables 1 and

Table 2

Probabilistic life-cycle cost (millions of Canadian dollars) of five sewage sludge treatment scenarios.

| Treatment Process | Probabilistic Mean | Standard Deviation | Coefficient of Variation (CV) | 2.5% Percentile | 97.5% Percentile |
|-------------------|------------------|-------------------|----------------------------|-----------------|-----------------|
| AD: Landfilling   | 20.6             | 2.3               | 0.1                        | 16.4           | 25.3           |
| AD: Agricultural App. | 20.6             | 2.3               | 0.1                        | 16.4           | 25.5           |
| Incineration       | 20.8             | 1.9               | 0.1                        | 17.3           | 24.7           |
| Pyrolysis          | 15.1             | 3.3               | 0.2                        | 9              | 21.8           |
| Composting         | 14              | 1.3               | 0.1                        | 11.8           | 16.6           |

## Page 7

2, providing an overview of the average GWP and life-cycle cost for each scenario and technology. Within the context of our case study, the results suggest that pyrolysis is a highly suitable environmental (in terms of GWP) and economic method to treat sewage sludge, with an expected GWP of 334 Mg CO\(_2\)-e and total LCC of $15.1 million for the case study. The noted environmental and economic benefits are largely derived from the ability to recover valuable products (e.g., biochar and bio-oil) that can replace virgin materials/energy and are of economic value. Although pyrolysis is still under development and limited in commercial applications (Tarpani and Azapagic, 2018), these findings indicate that it is a promising method that can potentially play a greater role in the future. More importantly, these results highlight the importance of resource recovery in designing sustainable sewage sludge treatment processes. Alterations in our assumptions and system boundary for the other treatment scenarios would affect their overall impact. It is again important to also note the high variability in our measured life-cycle outcomes (i.e., GWP and life-cycle cost) for pyrolysis, and so there is a need to refine and improve future estimates of resource recovery.

In terms of life-cycle costs, composting is the most affordable alternative ($14 million) with an expected GWP impact between that of pyrolysis (334 Mg CO\(_2\)-e) and anaerobic digestion with landfilling (689 Mg CO\(_2\)-e) for our case study. Although agricultural application of anaerobically digested sludge is the best option in terms of expected GWP (260 Mg CO\(_2\)-e) across these five scenarios, it has a much higher life cycle costs ($20.6 million) than composting and pyrolysis. This high cost is primarily due to the limited viable markets for the biosolids generated from the sludge treatment process within the local context (i.e., Canada).

3.4. Study limitations

The LCA and LCCA results from the study highly depend on the data and assumptions that are used as well as the local treatment conditions. For example, the GWP impacts and costs generated from the transportation process are determined by local factors such as the mode of transportation, the quantity of solid residue that needs to be disposed, transportation distances, availability of land, etc. If the transportation distance between the landfill site and the incineration plant were to become shorter, for example, the total life cycle cost of the incineration process would decrease significantly given its considerable contribution to the life cycle cost of this process. Furthermore, the consideration of phosphorous recovery from incinerated ash would alter the life-cycle impact associated with the incineration scenario. Therefore, the conclusion of the study may vary across different contexts and conditions.

Another important limitation of the study is that only one impact category (GWP) is considered as part of the LCA. This study has emphasized GWP given its importance to local decision-makers. Having said that, other impact categories should be considered to deliver a more comprehensive and credible assessment when comparing the available sludge treatment processes such as acidification potential, human toxicity potential and eutrophication potential. Different treatment techniques will vary in their performance under various impact categories. For example, if human toxicity potential is included in the environmental assessment, composting would likely have a higher impact compared with other treatment methods due to the environmental release of manganese and arsenic (Tarpani et al., 2020).

3.5. Comparison with past studies

We briefly compare our findings to those of other published studies to contextualize whether they fall within the anticipated range of values. In terms of expected global warming impact, anaerobic digestion followed by agricultural application is within the range of values reported in other studies, which have ranged from -280 to 650 kg CO\(_2\)-e per 1000 kg DM (Gourdet et al., 2017; Hong et al., 2009; Murray et al., 2008; Tarpani et al., 2020). Compared to previous studies, the impact for composting (658 kg CO\(_2\)-e/1000 kg DM) is close to past literature values. For example, Hong et al. (2009) estimate a life-cycle impact for composting of 683 kg CO\(_2\)-e/1000 kg DM. The values for anaerobic digestion with landfilling and pyrolysis (782 kg CO\(_2\)-e/1000 kg DM and 282 kg CO\(_2\)-e/1000 kg DM, respectively) are also similar to values reported in the literature, which are 867 kg CO\(_2\)-e/1000 kg DM and 315 kg CO\(_2\)-e/1000 kg DM, respectively (Hong et al., 2009; Tarpani et al., 2020). For the incineration process, the value found in this study (7822 kg CO\(_2\)-e/1000 kg DM) is much higher than literature values, ranging from 130 to 670 kg CO\(_2\)-e/1000 kg DM (Hong et al., 2009; Houillon and Jolliet, 2005; Lombardi et al., 2017). The large deviation can be attributed to the assumptions (e.g., the composition of raw sewage sludge and the mode of transportation) that are used in these studies, different sludge treatment conditions (i.e., operating temperature and efficiency of major equipment), and the amount of energy (electricity and heat) that can be recovered, highlighting that our results are context specific. Having said that, the results of global warming potential obtained from this study are broadly in agreement with those in the literature.

As mentioned in the previous section, LCCA studies of sludge treatment technologies are scarce, and the cost for each technology varies greatly due to the differences in methodologies, assumptions, and geographical location. Tarpani and Azapagic (2018) conducted an LCCA for several sewage sludge treatment techniques, which included anaerobic digestion, composting, incineration, pyrolysis, and wet air oxidation. They found that pyrolysis has relatively low overall life cycle costs compared to other processes should all recovered products be utilized. Incineration is the least preferred option, and the waste management costs are one of the major contributors to the LCC of this process. Capital costs and maintenance costs are significant for all scenarios. These findings are in line with the results of this study.

4. Conclusions

Among the common sewage sludge treatment methods considered in this study, the application of sludge from anaerobic digestion to agricultural land and pyrolysis outperform the other scenarios in terms of GWP impact. The LCCA results indicate that, among these sludge treatment scenarios, composting and pyrolysis have relatively low life-cycle costs. The relatively low life-cycle costs for composting is due to the limited capital expenditures required, while pyrolysis reduces its life-cycle cost through the recovery and sale of valuable resources (e.g., biochar, syngas, and bio-oil). While the model has been developed for the North American context, our comparison with past literature values (Section 3.5) suggests that our life-cycle impact values are of a similar magnitude to past studies based in Europe and Asia.

There are inevitably several opportunities to further this study. First, as mentioned earlier, only one LCA impact category (i.e., GWP) has been used to evaluate the available sludge handling options. Other important

## Page 8

environmental impact categories worth further consideration may include freshwater ecotoxicity, human toxicity, and eutrophication potential. Second, in order to conduct a more accurate economic assessment of these sludge treatment options, it is necessary to determine the resource recovery rate and the revenue from the recovered resources. Pyrolysis generally exhibited the highest variability in terms of its life-cycle impact, motivating the revisiting of our model once better data are available around resource recovery rates. Furthermore, in contexts such as British Columbia, there is limited interest in the farming industry to use biosolids as fertilizer; frequently, municipalities need to pay local farmers to receive and use the treated biosolids. These economic realities are likely to vary across different geographical contexts. Third, this study has primarily focused on the most common sewage sludge treatment methods within North America. Future research should extend the scope of this study to consider a broader range of alternative treatment scenarios. Finally, future studies may choose to use different end-of-life allocation methods to determine the environmental impacts and economic impacts of different sludge treatment methods. For example, the cut-off allocation would likely increase the global warming potential impact of the pyrolysis process considerably given that recovered resources would not be credited. The LCA results will change dramatically depending on the end-of-life allocation method.

CRediT authorship contribution statement

Ziyi Zhuang: Conceptualization, Methodology, Software, Validation, Formal analysis, Data curation, Writing – original draft, Visualization. Badr A. Mohamed: Methodology, Validation, Formal analysis, Writing – original draft, Writing – Revision. Loretta Li: Conceptualization, Methodology, Validation, Formal analysis, Writing – original draft, Writing – Revision, Supervision. Omar Swei: Conceptualization, Methodology, Validation, Formal analysis, Resources, Writing – original draft, Writing – Revision, Supervision, Project administration, Funding acquisition.

Data availability

Data will be made available on request.

Acknowledgements

Financial support for this research was provided by the Natural Science and Engineering Research Council of Canada (NSERC) Engage grant program (RGPIN-2019-04955), Mitacs (IT19895), and Kerr Wood Leidal. We are grateful for the thoughtful feedback provided by Chris Johnston from Kerr Wood Leidal as well as the the five anonymous reviewers of this article around our methods, data and results.

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2022.135359.

References

Alyaseri, I., Zhou, J., 2019. Handling uncertainties inherited in life cycle inventory and life cycle impact assessment method for improved life cycle assessment of wastewater sludge treatment. Heliyon 5, e02793. https://doi.org/10.1016/j.heliyon.2019.e02793.
Arazo, R.O., Genuino, D.A.D., de Luna, M.D.G., Capareda, S.C., 2017. Bio-oil production from dry sewage sludge by fast pyrolysis in an electrically-heated fluidized bed reactor. Sustain. Environ. Res. 27, 7–14. https://doi.org/10.1016/j.serj.2016.11.010.
Barry, D., Barbiero, C., Briens, C., Berruti, F., 2019. Pyrolysis as an economical and ecological treatment option for municipal sewage sludge. Biomass Bioenergy 122, 472–480. https://doi.org/10.1016/j.biombioe.2019.01.041.
Bora, R.R., Richardson, R.E., You, F., 2020. Resource recovery and waste-to-energy from wastewater sludge via thermochemical conversion technologies in support of circular economy: a comprehensive review. BMC Chem. Eng. 2, 1–16. https://doi.org/10.1186/s42480-020-00031-3.
Bubalo, A., Vouk, D., Stirmer, N., Nad, K., 2021. Use of sewage sludge ash in the production of innovative bricks—an example of a circular economy. Sustain. Times 13, 1–18. https://doi.org/10.3390/su13169330.
Cao, J.P., Li, L.Y., Morishita, K., Xiao, X. Bin, Zhao, X.Y., Wei, X.Y., Takarada, T., 2013. Nitrogen transformations during fast pyrolysis of sewage sludge. Fuel 104, 1–6. https://doi.org/10.1016/j.fuel.2010.08.015.
Caposcuitti, G., Baccioli, A., Ferrari, L., Desideri, U., 2020. Biogas from anaerobic digestion: power generation or biomethane production? Energies 13. https://doi.org/10.3390/en13030743.
Chen, G., Yue, P.L., Mujumdar, A.S., 2002. Sludge dewatering and drying. Dry. Technol. 20, 883–916. https://doi.org/10.1081/DRT-120003768.
Chen, H., Li, J., Liu, J., Li, T., Xu, G., Liu, W., 2022. Thermodynamic and economic evaluation of a novel waste-to-energy design incorporating anaerobic digestion and incineration. Energy Convers. Manag. 252, 115083 https://doi.org/10.1016/j.enconman.2021.115083.
Ciroth, A., Muller, S., Weidema, B., Lesage, P., 2016. Empirically based uncertainty factors for the pedigree matrix in ecoinvent. Int. J. Life Cycle Assess. 21, 1338–1348. https://doi.org/10.1007/s11367-013-0670-5.
Czernik, S., Bridgwater, A.V., 2004. Overview of applications of biomass fast pyrolysis oil. Energy Fuel. 18, 590–598. https://doi.org/10.1021/ef034067u.
Ding, A., Zhang, R., Ngo, H.H., He, X., Ma, J., Nan, J., Li, G., 2021. Life cycle assessment of sewage sludge treatment and disposal based on nutrient and energy recovery: a review. Sci. Total Environ. 769 https://doi.org/10.1016/j.scitotenv.2020.144451.
Francini, G., Lombardi, L., Freire, F., Pecorini, I., Marques, P., 2019. Environmental and cost life cycle analysis of different recovery processes of organic fraction of municipal solid waste and sewage sludge. Waste and Biomass Valorization 10, 3613–3634. https://doi.org/10.1007/s12649-019-00687-w.
Gourdet, C., Girault, R., Berthault, S., Richard, M., Tosoni, J., Pradel, M., 2017. In quest of environmental hotspots of sewage sludge treatment combining anaerobic digestion and mechanical dewatering: a life cycle assessment approach. J. Clean. Prod. 143, 1123–1136. https://doi.org/10.1016/j.jclepro.2016.12.007.
Grobelak, A., Czerwinska, K., Murtas, A., 2019. General considerations on sludge disposal, industrial and municipal sludge. Ind. Munic. Sludge Emerg. Concerns Scope Resour. Recover. 135–153. https://doi.org/10.1016/B978-0-12-815907-1.00007-6.
Groen, E.A., Heijungs, R., Bokkers, E. a M., de Boer, I., 2014. Sensitivity analysis in life cycle assessment. Proc. 9th Int. Conf. LCA Food San Fr. USA 8–10, 482–488. Oct. 2014.
Hong, Jinglan, Hong, Jingmin, Otaki, M., Jolliet, O., 2009. Environmental and economic life cycle assessment for sewage sludge treatment processes in Japan. Waste Manag. 29, 696–703. https://doi.org/10.1016/j.wasman.2008.03.026.
Hospido, A., Moreira, M.T., Martín, M., Rigola, M., Feijoo, G., 2005. Environmental evaluation of different treatment processes for sludge from urban wastewater treatments: anaerobic digestion versus thermal processes. Int. J. Life Cycle Assess. 10, 336–345. https://doi.org/10.1065/lca2005.05.210.
Houillon, G., Jolliet, O., 2005. Life cycle assessment of processes for the treatment of wastewater urban sludge: energy and global warming analysis. J. Clean. Prod. 13, 287–299. https://doi.org/10.1016/j.jclepro.2004.02.022.
Huijbrechts, M.A.J., Norris, G., Bretz, R., Ciroth, A., Maurice, B., Von Bahr, B., Weidema, B., De Beaufort, A.S.H., 2001. Framework for modelling data uncertainty in life cycle inventories. Int. J. Life Cycle Assess. 6, 127–132. https://doi.org/10.1007/BF02978728.
Huijbrechts, M., Steinmann, Z.J.N., Elshout, P.M.F.M., Stam, G

## Page 9

Z. Zhuang et al.  

Lombardi, L., Nocita, C., Bettazzi, E., Fibbi, D., Carnevale, E., 2017. Environmental comparison of alternative treatments for sewage sludge: an Italian case study. Waste Manag. 69, 365–376. https://doi.org/10.1016/j.wasman.2017.08.040.  
Maurice, B., Frischknecht, R., Coelho-Schwirtz, V., Hungerbühler, K., 2000. Uncertainty analysis in life cycle inventory. Application to the production of electricity with French coal power plants. J. Clean. Prod. 8, 95–108. https://doi.org/10.1016/S0959-6526(99)00324-8.  
McNamara, Greg, 2018. Economic and Environmental Cost Assessment of Wastewater Treatment Systems A Life Cycle Perspective.  
Ministry of Environment of British Columbia, 2017. Biosolids in British Columbia 3.  
Muller, S., Lesage, P., Ciroth, A., Mutel, C., Weidema, B.P., Samson, R., 2016. The application of the pedigree approach to the distributions foreseen in ecoinvent v3. Int. J. Life Cycle Assess. 21, 1327–1337. https://doi.org/10.1007/s11367-014-0759-5.  
Murray, A., Horvath, A., Nelson, K.L., 2008. Hybrid life-cycle environmental and cost inventory of sewage sludge treatment and end-use scenarios: a case study from China. Environ. Sci. Technol. 42, 3163–3169. https://doi.org/10.1021/es702256w.  
Nordelöf, A., Poulikidou, S., Chordia, M., de Oliveira, F.B., Tivander, J., Arvidsson, R., 2019. Methodological approaches to end-of-life modelling in life cycle assessments of lithium-ion batteries. Batteries 5. https://doi.org/10.3390/batteries5030051.  
North, K.D., 2004. Tracking polybrominated diphenyl ether releases in a wastewater treatment plant effluent, Palo Alto, California. Environ. Sci. Technol. 38, 4484–4488. https://doi.org/10.1021/es049627y.  
Palansooriya, K.N., Ok, Y.S., Awad, Y.M., Lee, S.S., Sung, J.K., Koutsospyros, A., Moon, D.H., 2019. Impacts of biochar application on upland agriculture: a review. J. Environ. Manag. 234, 52–64. https://doi.org/10.1016/j.jenvman.2018.12.085.  
Pawar, A., Panwar, N.L., Salvi, B.L., 2020. Comprehensive review on pyrolytic oil production, upgrading and its utilization. J. Mater. Cycles Waste Manag. 22, 1712–1722. https://doi.org/10.1007/s10163-020-01063-w.  
Piao, W., Kim, Y., Kim, H., Kim, M., Kim, C., 2016. Life cycle assessment and economic efficiency analysis of integrated management of wastewater treatment plants. J. Clean. Prod. 113, 325–337. https://doi.org/10.1016/j.jclepro.2015.11.012.  
Rastegari, A.A., Kour, D., Rana, K.L., Yadav, N., Yadav, A.N., Rastegari, A.A., Singh, C., Negi, P., Singh, K., Saxena, A.K., 2019. Prospects of Renewable Bioprocessing in Future Energy Systems Technologies for Biofuel Production, vol. 10. https://doi.org/10.1007/978-3-030-14463-0.  
Sablayrolles, C., Gabrielle, B., Montrejaud-Vignoles, M., 2010. Life cycle assessment of biosolids land application and evaluation of the factors impacting human toxicity through plant uptake. J. Ind. Ecol. 14, 231–241. https://doi.org/10.1111/j.1530-9290.2010.00222.x.  
Seiple, T.E., Coleman, A.M., Skaggs, R.L., 2017. Municipal wastewater sludge as a sustainable bioresource in the United States. J. Environ. Manag. 197, 673–680. https://doi.org/10.1016/j.jenvman.2017.04.032.  
Setchi, R., Howlett, R.J., Liu, Y., Theobald, P., 2016. Sustainable Design and Manufacturing 2016, Smart Innovation, Systems and Technologies.  
Shaddel, S., Bakhtiary-Davijany, H., Kabbe, C., Dadgar, F., Österhus, S.W., 2019. Sustainable sewage sludge management: from current practices to emerging nutrient recovery technologies. Sustain. Times 11. https://doi.org/10.3390/su11123435.  
Shahbeig, H., Nosrati, M., 2020. Pyrolysis of municipal sewage sludge for bioenergy production: thermo-kinetic studies, evolved gas analysis, and techno-socio-economic assessment. Renew. Sustain. Energy Rev. 119, 109567. https://doi.org/10.1016/j.rser.2019.109567.  
Singh, R.P., Agrawal, M., 2008. Potential benefits and risks of land application of sewage sludge. Waste Manag. 28, 347–358. https://doi.org/10.1016/j.wasman.2006.12.010.  
Swei, O., 2020. Forecasting infidelity: why current methods for predicting costs miss the mark. J. Construct. Eng. Manag. 146, 04019100. https://doi.org/10.1061/(asce)co.1943-7862.0001756.  
Syed-hassan, S.S.A., Wang, Y., Hu, S., Su, S., Xiang, J., 2017. Thermochemical processing of sewage sludge to energy and fuel: fundamentals, challenges and considerations. Renew. Sustain. Energy Rev. 80, 888–913. https://doi.org/10.1016/j.rser.2017.05.262.  
Tarpani, R.R.Z., Azapagic, A., 2018. Life cycle costs of advanced treatment techniques for wastewater reuse and resource recovery from sewage sludge. J. Clean. Prod. 204, 832–847. https://doi.org/10.1016/j.jclepro.2018.08.300.  
Tarpani, R.R.Z., Alfonsín, C., Hospido, A., Azapagic, A., 2020. Life cycle environmental impacts of sewage sludge treatment methods for resource recovery considering ecotoxicity of heavy metals and pharmaceutical and personal care products. J. Environ. Manag. 260, 109643. https://doi.org/10.1016/j.jenvman.2019.109643.  
Teoh, S.K., Li, L.Y., 2020. Feasibility of alternative sewage sludge treatment methods from a lifecycle assessment (LCA) perspective. J. Clean. Prod. 247, 119495. https://doi.org/10.1016/j.jclepro.2019.119495.  
Vasco-Correa, J., Khanal, S., Manandhar, A., Shah, A., 2018. Anaerobic digestion for bioenergy production: global status, environmental and techno-economic implications, and government policies. Bioresour. Technol. 247, 1015–1026. https://doi.org/10.1016/j.biortech.2017.09.004.  
Vutai, V., Ma, X., Lu, M., 2016. The role of anaerobic digestion in wastewater management. EMedia 12–16, 0.  
Werle, S., Sobek, S., 2019. Gasification of sewage sludge within a circular economy perspective: a Polish case study. Environ. Sci. Pollut. Res. 26, 35422–35432. https://doi.org/10.1007/s11356-019-05897-2.  
Wernet, G., Bauer, C., Steubing, B., Reinhard, J., Moreno-Ruiz, E., Weidema, B., 2016. The ecoinvent database version 3 (part I): overview and methodology. Int. J. Life Cycle Assess. 21, 1218–1230.  
Xu, C., Chen, W., Hong, J., 2014. Life-cycle environmental and economic assessment of sewage sludge treatment in China. J. Clean. Prod. 67, 79–87. https://doi.org/10.1016/j.jclepro.2013.12.002.  
Yoshida, H., Christensen, T.H., Scheutz, C., 2013. Life cycle assessment of sewage sludge management: a review. Waste Manag. Res. 31 (11), 1083–1101. https://doi.org/

