## Page 1

Review

Industrial heat defossilization: A comparative analysis of waste incineration and clean energy scenarios

Wen Chen \(^{a, *}\), Satoshi Ohnishi \(^{b}\), Seiya Maki \(^{c}\), Kosuke Kawai \(^{d}\), Lu Sun \(^{e}\), Huijuan Dong \(^{f}\), Liang Dong \(^{g}\), Yi Dou \(^{h}\), Tana Qian \(^{i}\), Yasuaki Hijioka \(^{a, k}\), Kenichi Nakajima \(^{a, k}\), Minoru Fujii \(^{a, c}\)

\(^{a}\) Graduate School of Frontier Sciences, The University of Tokyo, Japan  
\(^{b}\) Fukushima Regional Collaborative Research Center, National Institute for Environmental Studies Center for Material Cycles and Waste Management Research, National Institute for Environmental Studies, Japan  
\(^{c}\) Social Division, National Institute for Environmental Studies, Japan  
\(^{d}\) Material Cycles Division, National Institute for Environmental Studies, Japan  
\(^{e}\) School of Human Settlement and Civil Engineering, Xi'an Jiao Tong University, Japan  
\(^{f}\) School of Environmental Science and Engineering, Shanghai Jiao Tong University, Japan  
\(^{g}\) School of Energy and Environment, City University of Hong Kong, Japan  
\(^{h}\) Institute for Future Initiatives, The University of Tokyo, 113-8656, Tokyo, Japan  
\(^{i}\) EX Research Institute, Address:2-17-22 Takada, Toshima-Ku, Tokyo, Japan  
\(^{j}\) Center for Climate Change Adaptation, National Institute for Environmental Studies, Japan  
\(^{k}\) Material Cycles Division, National Institute for Environmental Studies, Japan

**ARTICLE INFO**

Handling Editor: Baoshan Huang

Keywords:
Waste incineration  
Carbon neutrality  
Photovoltaic hydrogen production  
Industrial heat sector  
Model construction

**ABSTRACT**

The incineration of waste for power generation, the utilisation of cogeneration, and the application of heating represent promising approaches to the decarbonisation of a future carbon-neutral society. Nevertheless, given the context of global carbon neutrality promotion and growing interest from countries in the potential of waste as a substitute for fossil fuels, the comparative efficacy of the three waste energy recovery mechanisms remains uncertain. In order to address this uncertainty, this study has devised five scenarios, the differential performance of which has been evaluated through the application of a difference-in-difference methodology. The cogeneration scenario, which represent the cogeneration mechanism, evinces superior performance with respect to energy and environmental outcomes in comparison to the power generation scenarios, which represent the power generation mechanism. Concurrently, the theoretical basis for the large-scale heating (medium T&P) scenario, representing the heating mechanism, was validated through the differential performance of the scenarios, which demonstrated that it is superior to the cogeneration scenario. Furthermore, it was demonstrated that the high T&P heating scenario, which transports steam at 15 MPa and 550 °C, resulted in a reduction of fossil fuel consumption by 66 GJ/h in comparison to the 4 MPa and 400 °C scenario. This study presents a comprehensive examination of the obstacles hindering the expansion of green hydrogen production. The findings suggest that self-produced green hydrogen systems remain cost-effective in comparison to externally sourced green hydrogen.

**Abbreviation**

| \(t_w\) | Waste treatment scale in 24 h |
| --- | --- |
| \(n\) | Number of waste incineration plants |
| \(\eta_l\) | Efficiency of waste incinerator |
| \(e_{w,i}^o\) | Steam enthalpy at outlet of waste incinerator |
| \(e_{w,t}^o\) | Steam enthalpy at outlet of turbine in waste incineration plant |

(continued on next column)

**Continued (continued)**

| \(\kappa\) | Steam distribution ratio for power generation |
| --- | --- |
| \(\eta_{w,t}\) | Mechanical and power generation efficiency of steam turbines in waste incineration plant |
| \(\lambda\) | Power generation correction factor |
| \(e_{w,s}^o\) | Steam enthalpy at outlet of superheater in waste incineration plant |
| \(\eta_s\) | Efficiency of superheater |

(continued on next page)

* Corresponding author.  
E-mail address: chenwen@envsys.k.u-tokyo.ac.jp (W. Chen).

https://doi.org/10.1016/j.jclepro.2025.144802  
Received 8 August 2024; Received in revised form 17 December 2024; Accepted 15 January 2025  
Available online 17 January 2025  
0959-6526/© 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

The introduction of CO₂ emissions is now regarded as a global imperative in the context of climate change mitigation. In accordance with the Paris Agreement, Japan has set a target of reducing greenhouse gas (GHG) emissions by 26% from the 2013 baseline by 2030 (Ministry of the Environment of Japan, 2020). It is worthy of note that Japan's industrial sector, which constituted 24.1% of CO₂ emissions in 2020, was the second-largest contributor to emissions after the energy conversion sector. The decarbonisation of industry must prioritise positive economic, social and environmental interactions across a range of geographical areas, including urban industrial parks (Luderer et al., 2019; Lei et al., 2023). This is consistent with the 11th Sustainable Development Goal (SDG), which places an emphasis on the concept of "Sustainable Cities". Moreover, the effective management of municipal solid waste (MSW) is identified as a pivotal approach for the development of a sustainable society (Chabuk et al., 2023; Gómez-Sanabria et al., 2022; Beikmohammadi et al., 2023). The rapid expansion of the global economy has led to a considerable rise in the generation of MSW on a global scale. In 2016, the global generation of MSW reached 0.27 metric tons per capita, with approximately one-third of this waste not treated in an environmentally friendly manner (Sandoval-Reyes et al., 2024).

The principal global methods for the disposal of MSW are landfilling, incineration and composting. Landfills are a widely utilised method of waste disposal in many countries due to their economic efficiency and operational simplicity (Zhang et al., 2022). However, the anaerobic decomposition of waste in landfills results in the generation of methane, contributing to 11% of global anthropogenic methane emissions (Du et al., 2017). In contrast, composting is an ongoing process (Powell et al., 2016). In view of the difficulties inherent in landfill-based MSW treatment, the proportion of incineration-based treatment has risen markedly, from 16.1% in 2011 to 35.9% in 2020 (Liu and Zheng, 2023). Incineration is a widely adopted technology that efficiently converts waste into an energy source, thereby playing a pivotal role in industrial decarbonisation (Ma et al., 2017). The generation of power from waste incineration represent a significant area of research, with numerous studies examining its efficacy in terms of carbon reduction and economic aspects. Zhao et al. (2023) conducted a study to determine the greenhouse gas emission reductions resulting from waste incineration power generation in 297 Chinese cities between the years 2002 and 2017. In order to address the growth of solid waste generation and the imbalance of power supply structure in China's mega cities, Liu et al. (2022) have predicted the municipal solid waste incineration power generation and carbon emissions in Tianjin by 2025. In order to assess the potential for resource recycling and efficient conversion of waste, Sun et al. (2021) conducted an analysis of the technical, environmental, and economic performance of waste-to-energy technology through an energy efficiency evaluation. Amulen et al. (2022) conducted a techno-economic assessment of energy recovery from MSW in Kampala City through incineration, collecting data on the composition of the waste delivered to the landfill. In their analysis of MSW trends, incineration treatment, and electricity generation since 2000, Tsai and Kuo (2010) identified several key aspects that warrant further investigation. However, the calorific value of waste is inferior to that of fossil fuels, such as coal and natural gas. Moreover, the corrosive gases produced during incineration indirectly restrict the steam to a temperature and pressure level that is inadequate for matching that of a coal-fired power station. The presence of chlorine in waste materials undergoing incineration results in corrosion of the boiler piping. In waste incineration plants, the corrosion of piping due to elevated temperatures is further exacerbated by the presence of chlorine emissions, which impede the generation of steam. In the case of industrial waste with elevated chlorine concentrations, the maximum steam temperature is approximately 300 °C. Even at lower chlorine concentrations, the steam temperature does not exceed 450 °C (Wen et al., 2024). Therefore, the efficiency of waste-based power generation is inferior to that of fossil fuel-based plants. Nevertheless, the ascendance of renewable energy sources, including photovoltaic (PV) and wind power, indicates a transition towards a more environmentally sustainable energy production paradigm. From an environmental perspective, waste incineration does not meet the standards set by renewable energy sources. Moreover, in light of the necessity for prompt initial investments, there is a dearth of evidence to substantiate the assertion that waste incineration exhibits superior economic performance in comparison to renewable energy sources. It can therefore be concluded that the carbon reduction efficacy and economic viability of waste incineration power generation technology is not as significant as that of renewable energy sources.

Notwithstanding the inferior energy-conversion efficiency of waste incineration power generation in comparison to that of fossil fuel energy power generation, the thermal efficiency of waste incineration boilers remains competitive. A number of studies have focused on the potential of waste incineration for the provision of clean district heating (Sahlin et al., 2004). For example, one study demonstrated that increased waste incineration could effectively replace other fuels for district heating in Sweden. To gain deeper insight into the potential of heat recovery for European district heating in 2030, Persson and Münster (2016) conducted comprehensive literature and data reviews with the aim of assessing waste generation and management. Holmgren (2006) provided a comprehensive summary and evaluation of waste incineration-based Swedish district heating, while Ham and Lee (2017) proposed improvements by comparing the Swedish situation with that

## Page 3

of the wider European context. Moreover, Thanos Bourtsalas et al. (2019) conducted a review of 35 waste incineration plants in South Korea that are utilised for district heating. It is noteworthy that the provision of steam from waste incineration facilities to nearby plants allows for the efficient utilisation of waste in lieu of fossil fuels, given that chemical and manufacturing industries commonly require heat below 300 °C for the majority of their production processes (Fujii et al., 2019; Parnian Gharamaleki et al., 2024). Moreover, there has been a notable interest in the potential of cogeneration (CHP) systems for waste incineration. In a review of district heating in Denmark, Johansen and Werner (2022) examined the past, present, and future perspectives, revealing that waste incineration-based combined heat and power plants have increased energy recovery efficiency. A study by Wang et al. (2015, 2017) indicates that the energy recovery efficiency achieved through the combination of heat and electricity generation exceeds that of waste incineration power generation. Moreover, the scale of waste incineration is a crucial element to consider. In a study published in 2022, Liu et al. (2022) compared plants processing 600 tons of waste daily to examine the impact of scale reduction. In a study published in 2020, Yazdani et al. (2020) examined the energy dynamics of processing 200 tons per day of MSW to generate 3 MW of electricity. Kajiwara et al. (2017) conducted co-incineration tests at nine industrial waste incineration plants in Japan, with capacities ranging from 70 to 350 tons/day. However, with the rapid advancement of super-large-scale waste incineration facilities, it is imperative to strengthen research on the further efficiency improvement of future waste incineration facilities oriented towards achieving carbon neutrality.

The subject of clean energy recovery based on waste incineration is one that requires continued and sustained attention. The integration of renewable energy and waste incineration technology represents a significant avenue for the reduction of carbon emissions (Wen et al., 2022). In their 2022 study, Khan et al. (2022) proposed an innovative design for a solar-integrated waste-to-energy (WTE) incineration plant. This design integrates a solar thermal system with an incineration plant, thereby enhancing the quality of the steam by further heating it with the solar thermal system as it exits the superheater of the municipal solid waste incineration boiler before entering the steam turbine. Building on this concept, Huang and Marefati (2023) and Sajid Khan et al. (2023) put forth the idea of incorporating solar thermal collectors to elevate the temperature of the inlet steam in the power generation cycle, thereby optimizing power plant performance. Moreover, a hybrid configuration comprising a concentrating solar power plant in conjunction with a waste incineration unit was put forth by Sadi and Arabkoohsar (2019). It can be concluded that the integration of renewable energy into waste incineration processes has the potential to significantly enhance the environmental sustainability of WTE systems. In light of the current global commitment to carbon neutrality, it is imperative to accelerate the development of renewable energy and transition energy production to renewable sources in order to achieve sustainable development of the global energy and economy (Yan et al., 2024). As proposed by Garud et al. (2023) and Shayan et al. (2024), solar hydrogen production represents a viable solution. A substantial body of research has been conducted with the objective of assessing the feasibility of solar hydrogen production. In a comprehensive analysis encompassing energy, energy, economic, and environmental dimensions, Liu et al. (2023a) evaluated a novel solar hydrogen energy supply system. Acar et al. (2023) conducted an investigation into the optimal sizing design of a standalone solar-hydrogen hybrid energy system for a residence in Afyon, Turkey. Similarly, Juárez-Casildo et al. (2022) investigated the monthly and annual solar hydrogen potential in urban areas of Mexico, employing actual sunshine duration measurements to ascertain electrolyser production time. Moreover, future-oriented clean incineration fuels, such as green hydrogen, have the potential to facilitate the attainment of clean heating. Notwithstanding the fact that the majority of studies on heat decarbonisation have not considered hydrogen as a fuel for heating, Staffell et al. (2019) provided a comprehensive state-of-the-art update on hydrogen and fuel cells in the heating field, demonstrating that hydrogen has an important role to play in decarbonising heat. It is notable that hydrogen and fuel cells represent a cost-optimal heating technology portfolio in long-term UK energy system scenarios (Dodds and Hawkes, 2014).

While WTE systems have been extensively studied for power generation and CHP applications, research on the specific performance and feasibility of waste incineration-based heating mechanisms remains limited. Notably, there is a lack of comparative assessments evaluating the energy recovery efficiency and fossil fuel substitution potential across power generation, CHP, and heating mechanisms. Moreover, as the global transition toward carbon neutrality accelerates, integrating clean energy sources—such as green hydrogen—into WTE systems remains an underexplored yet promising pathway to enhance the environmental performance of waste incineration heating. To address these gaps, this study aims to: (1) Compare and analyze the energy, economic, and environmental performance of three waste incineration-based energy recovery mechanisms—power generation, CHP, and heating—under multiple scenarios. (2) Evaluate the feasibility of integrating a green hydrogen-based superheater to enhance both the heating capacity and environmental performance of waste incineration systems, with a particular focus on achieving cleaner production. (3) Assess the viability of a disposal methodology for low-grade waste through theoretical calculations specific to waste incineration-based heating mechanisms.

This study also incorporates the Life Cycle Carbon Neutral (LCCN) concept proposed by Fujii (2023), which serves as a theoretical foundation for cleaner waste incineration heating (Fig. 1). The LCCN theory assumes that waste plastics arriving at sorting plants are classified into three categories based on quality: high, mid, and low grade. High-grade plastics are directed to material reuse factories for recycling, while mid-grade plastics—unsuitable for recycling—are sent to petrochemical complexes, where they undergo chemical recycling and are repurposed as raw materials in plastic manufacturing. Low-grade plastics, unsuitable for any recycling process, are combusted at petrochemical complexes, with the recovered energy being reused in production. Importantly, the energy and raw materials required by petrochemical complexes are sourced from renewable energy, enabling all waste plastics to achieve carbon neutrality across their life cycle. This comprehensive sorting and reuse process significantly mitigates the environmental burden of waste plastics.

This research introduces a novel approach by combining theoretical modeling with detailed inventory analysis, providing a robust quantitative basis for optimizing the performance of waste incineration heating within the framework of carbon neutrality. Additionally, the integration of green hydrogen presents an innovative enhancement that aligns with global efforts to transition toward renewable energy sources and achieve sustainable energy solutions.

The following section provides an overview of the structure of the remainder of this paper. Section 2 outlines the methodology for a comparative analysis of three types of WTE plants utilising waste incineration for a hypothetical CC in five scenarios. Section 3 presents mathematical models to evaluate the energy, economic and environmental performance of the aforementioned plants. Section 4 reports the inventory analysis of energy frameworks in energy, economic and environmental perspectives, and displays the economic performance of integrating green hydrogen with the WTE plant’s high T&P heating system. Section 5 discusses the results and conclusions of this study.

2. Methods

In a hypothetical case study, the Japanese chemical complex (CC) was selected as the subject of research. The CC is situated within a confined space and encompasses a number of different production departments and companies, each with its own product range and manufacturing process. The Japanese CC currently relies on fossil fuel boilers to generate substantial quantities of high temperature and

## Page 4

pressure (T&P) steam, which is used to meet a range of thermal requirements. The steam is produced at pressures and temperatures that are close to, but not exceeding, 15 MPa and 550 °C, respectively. The boilers are fired by a variety of common fossil fuels, including coal and heavy fuel oil. Fig. 2 illustrates a heavy oil-based boiler in a typical CC that produces high T&P steam (15 MPa and 550 °C). This steam is then supplied to the complex in the form of continuous electricity and process heat (3 MPa and 300 °C) through a CHP system. However, in light of the ongoing advancements in carbon neutrality reforms, it is foreseeable that efficient natural gas thermal power generation (e.g., hydrogen mixed combustion) and green electricity sources (such as PV and wind power) will supplant fossil-based electricity. This transition will consequently lead to CC becoming less reliant on fossil fuel-based thermal power generation as they pursue carbon neutrality.

2.1. Scenario

In order to conduct a comprehensive comparative analysis of the similarities and differences in power generation, CHP, and heating mechanisms based on waste incineration, five scenarios were developed for three types, as illustrated in Fig. 3.

The utilisation of waste incineration for power generation offers the dual benefit of ensuring an uninterrupted energy supply and the reduction of carbon emissions. The complete destruction of harmful substances in waste through high-temperature incineration serves to reduce environmental pollution. Moreover, it can achieve the reduction, resource and harmless treatment of waste, effectively alleviating the environmental pressure of a city besieged by waste. It can also convert the chemical energy in garbage into clean electric energy, thereby providing an important energy supplement for the power system and accelerating the replacement of clean energy. The E1 scenario’s WTE plant is illustrative of the majority of existing Japanese waste incineration plants. The data from the Ministry of the Environment of Japan (2020) indicates that the average incineration capacity for a single plant is 314 tons per day, comprising two incinerators with an individual capacity of 157 tons per day. In particular, the development of large incinerators has resulted in a gradual increase in the number of large waste incineration plants with above-average capacities. The WTE plant exemplified in the E2 scenario is a prototypical illustration of this category of facility, with a waste treatment capacity of 1570 ton per day and comprising three identical incinerators (each with a capacity of 523 ton per day). It is important to note, however, that while there are currently fewer Japanese WTE facilities capable of treating 1570 ton of waste per day in the E2 scenario, the number of Japanese WTE facilities capable of reaching this scale will increase with the development of industrial-scale facilities. In the waste incineration power generation mechanism of the E1 and E2 scenarios, all steam (4 MPa and 400 °C) produced in the waste incineration furnaces was directed through a steam turbine generator for electricity generation and subsequently supplied to the power grid. The objective is to maintain the steam at 4 MPa and 400 °C in order to prevent premature pipe corrosion. As evidenced by the findings of a survey conducted by the Ministry of the Environment of Japan in 2024, the annual operational duration is fixed at 280 days. Moreover, in order to maintain the same level of waste treatment capacity, the number of WTE plants in the E1 and E2 scenarios is set at 15 and 3, respectively. It is worthy of note that the incinerator efficiency of the conventional WTE was 85% in the E1 scenario, and this was enhanced to 90% by the introduction of a new low-temperature economizer and low-air ratio combustion (Soltani et al., 2015) in the E2 scenario. Accordingly, in order to meet the rated load of the same

Fig. 1. Conceptual framework of Life Cycle Carbon Neutral in waste plastic treatment (Fujii, 2023).

## Page 5

waste incineration power generation, the deficiency in WTE power generation within the grid must be compensated for by other thermal power plants (TPPs) in the E1 scenario. It is also important to note that in the E2 scenario, WTE is the sole provider of power to the grid, while the CC relies on its own heavy oil CHP system for electricity and heating. As illustrated in Fig. 2, the generation of high T&P steam (15 MPa and 550 °C) by the heavy oil boiler is followed by its entry into the back-pressure turbine, where it generates electricity. Subsequently, steam reduced to 4 MPa and 400 °C is pumped into the production process, thereby meeting the production heat requirements of the CC.

The rapid development of WTE is accompanied by a corresponding increase in the capacity of waste incineration facilities to treat waste. The world's largest waste incineration facility, which was completed in Shenzhen, China in 2022, has an average daily waste treatment capacity of 5000 tons. It is worthy of note that CHP systems for waste incineration have become the primary option for new waste incineration facilities. The C1 scenario represents the existing operational mechanism of waste incineration CHP systems. In scenario C1, a CHP plant with a daily waste incineration capacity of 4000 tons is employed for the dual purpose of providing power to the grid and steam heat to CC. The implementation of periodic inspection and repair procedures, comprising intermediate inspections at 10-day intervals and regular maintenance at 25-day intervals, has resulted in an operating time of 330 days per furnace. In the C1 scenario, the distance of the steam pipeline has been established at 3 km. The steam, which has a pressure of 4 MPa and a temperature of 400 °C, is heated by the waste incinerator and subsequently enters the power turbine and the heating steam pipeline. A proportion of the steam is supplied directly to the CC's production heat requirements, amounting to 50% of the total. The electricity generated by WTE is transmitted to the grid. As the power generated falls below the rated load for waste power generation, the deficit in power load is compensated for by other TPPs. Conversely, the direct delivery of steam from WTE to the production heat demand side of CC results in a reduction in the consumption of heavy oil, which in turn leads to the power generation capacity of the heavy oil CHP system not reaching the rated power generation load. In order to meet the rated power demand of CC, supplementary power must be provided from the grid.

The H1 and H2 scenarios represent the utilisation of waste incineration for the purpose of heating. In the H1 scenario, WTE directly supplies all produced steam (4 MPa and 400 °C) to the CC production heat demand, thereby reducing CC's heavy oil consumption. Given that WTE does not generate any electricity, it is necessary to supplement the rated power generation load by means of other TPPs for power generation. Conversely, the reduction in the consumption of heavy oil has resulted in the CHP system of heavy oil boilers being unable to produce the rated power generation load. Therefore, CC is obliged to procure supplementary electricity from the grid in order to bridge the power deficit. The objective of the H2 scenario is to facilitate the delivery of a higher quality steam to CC in comparison to the H1 scenario. In particular, the steam generated by the waste incinerator, which has reached a temperature of 15 MPa and 450 °C, is subjected to further heating in the gas superheater, reaching a temperature of 15 MPa and 550 °C as a result. Subsequently, the high T&P steam is conveyed directly to the inlet of the chemical complex's cogeneration (CC-CHP) system, where it is blended with the steam generated by the heavy oil boiler prior to entering the CC-CHP system. The CHP system is now supplied with sufficient steam, which has resulted in both the generated electricity and steam reaching the rated energy load. Therefore, there is no longer a requirement for CC.

## Page 6

to purchase electricity from the grid. Conversely, as WTE plants do not generate electricity, it is necessary for other TPPs to supplement their output in order to ensure that the rated load of electricity is met. Similarly, the implementation of periodic inspection and repair procedures, including intermediate inspections every 10 days and regular maintenance every 25 days, has been observed to extend the operational lifespan of a WTE plant to 330 days in one year. Further details regarding the scenarios are provided in Table 1 for reference.

2.2. Further defossilization by green hydrogen

In the H2 scenario, despite WTE offering a radical alternative to the consumption of heavy oil in the CC, a significant quantity of natural gas is still employed in the superheater to attain the desired steam at elevated temperatures and pressure (15 MPa \(^\circ\) 550 \(^\circ\)C). In order to further reduce the reliance on fossil fuels in the superheater, this section proposes the use of green hydrogen as a replacement for natural gas. This proposal is evaluated in terms of its economic viability in the context of a future carbon-neutral society.

Hydrogen has the potential to serve as an energy storage carrier for the conversion of renewable energy, given its status as both a valuable commodity gas and a chemical raw material. The combination of electrolytic water technology with renewable energy power generation enables the storage of surplus electrical energy in the form of chemical energy within hydrogen. The current state of the art in hydrogen production by electrolysis of water comprises four main techniques: alkaline water electrolysis, proton exchange membrane electrolysis, high-temperature solid oxide electrolysis cell and solid polymer anion exchange membrane electrolysis. Alkaline waste electrolysis represents the most advanced technology in the field of water electrolysis. The fundamental principle underlying the production of hydrogen is the application of an electric current, which facilitates the decomposition of water into hydrogen and oxygen through an electrochemical reaction. Subsequently, the hydrogen and oxygen are separated at the cathode and anode of the electrolytic cell, respectively. This process contributes to the stabilisation of renewable energy supplies, improves the efficiency of energy utilisation, and facilitates the integration of clean energy alternatives. The production of green hydrogen from renewable energy sources has the potential to facilitate a variety of decarbonisation initiatives, including its utilisation in industrial processes, transportation systems and building construction. It offers an effective means of achieving substantial reductions in carbon emissions. Currently, the majority of hydrogen production relies on fossil fuels, with less than 4% of global hydrogen generated through electrolytic processes. In order to mitigate CO₂ emissions, it is imperative that the production of 'green hydrogen' from renewable sources be scaled up on a significant and rapid basis. It can thus be concluded that hydrogen derived from renewable energy sources represents a vital energy carrier for sustainable development in the future. It is therefore the objective of this section to provide green hydrogen for the superheater, thereby replacing the natural gas consumption of WTE through self-production and marine transport of green hydrogen in the H2a and b scenarios, respectively (see Fig. 4).

2.2.1. Self-produced green hydrogen

In the H2a scenario, the designated PV power station is intended to provide PV power to the WTE, while the water electrolysis device utilises PV power to produce green hydrogen. In consideration of the significant impact of climate on PV power generation, natural gas is employed as a supplementary fuel to meet the energy demands of the superheater when the production of green hydrogen is insufficient. Table 2 illustrates the typical fluctuations in solar radiation levels within the vicinity of the PV power station. In May, solar radiation reached its maximum value of 16.16 MJ/m² (day), and the PV power station generated a maximum of 2.19 GWh/day. The lowest level of solar radiation recorded in December was 8.06 MJ/m² (day), which corresponded to a reduction in PV power generation from the PV power plant to 1.09 GWh/day.

2.2.2. Shipping for green hydrogen

As the hydrogen energy industry continues to expand, it is becoming increasingly evident that hydrogen storage, distribution and transportation play a significant role within the broader hydrogen supply chain. The current international hydrogen supply network is the result of a number of factors, including differences in renewable energy endowments and utilisation rates among countries and regions, dependence on traditional fossil fuels, the convenience and timeliness of existing infrastructure and construction, and land use restrictions (hazardous chemical control). The aforementioned factors have resulted in a disparity in the costs associated with the provision of hydrogen. Consequently, countries and regions with high hydrogen demand but high hydrogen supply costs (such as Europe, South Korea, Japan, and some parts of China) are compelled to import hydrogen from countries and regions with lower supply costs in order to meet their own needs. In the H2b scenario, the requisite quantities of hydrogen are procured for the purpose of replacing the gas in the superheater. In order to facilitate the calculation of the transportation cost of hydrogen, it is assumed that the transportation distance of hydrogen is 1800 km by ocean shipping.

2.3. Difference-in-difference (DID) method

In order to ascertain whether a specific intervention has an effect on the target population or on a particular target outcome, an econometric approach known as the DID procedure is employed. The DID strategy is a commonly employed approach in the context of natural experiments within the field of policy analysis. A natural experiment is defined as a research design in which some participants are exposed to a policy intervention, while others are not. The group subjected to the intervention is referred to as the treatment group, whereas the group not exposed to the intervention is designated as the control group. The DID methodology, as proposed by Abadie (2005), represents an effective econometric approach for estimating the true impact of an intervention. In the absence of a priori expectations regarding the potential outcomes of an intervention, the DID method involves exposing the treatment group to the intervention while leaving the control group untouched. Subsequently, a comparison can be made between the outcomes observed in both groups following the implementation of the intervention. The intervention is deemed to have the requisite impact if the differences in outcomes between the treatment and control groups are statistically significant. The DID method enables the identification of significant differences in outcomes between the treatment and control groups, which occur between the pre-treatment and post-treatment

## Page 7

Table 2Annual solar radiation and power generation of PV power plants.

| Month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|-------|----|----|----|----|----|----|----|----|----|----|----|----|
| Day   | 31| 28| 31| 30| 31| 30| 31| 31| 30| 31| 30| 31|
| Solar radiation (MJ/m²·day) | 8.82 | 10.91 | 12.49 | 15.30 | 16.16 | 13.86 | 14.54 | 15.12 | 10.98 | 9.61 | 8.06 | 7.70 |
| PV power (GWh/day) | 1.20 | 1.48 | 1.69 | 2.08 | 2.19 | 1.88 | 1.97 | 2.05 | 1.49 | 1.30 | 1.09 | 1.04 |

periods. In the most elementary quasi-experimental design, an outcome variable is observed for one group both before and after it has been subjected to a treatment.

A second group (the control group), which was not exposed to the treatment, yielded the same outcome. The change in the outcome variable in the treatment group in comparison to the change in the outcome in the control group provides a measure of the treatment effect. Accordingly, the DID method is employed to assess the energy, economic and environmental performance of scenarios in order to evaluate the effects of relevant outcome variables. In this context, the E1 scenario of waste incineration power generation was designated as the control group, while the large-scale power generation facilities in the E2 scenario, the CHP facilities in the C1 scenario, and the H1 and H2 scenarios of the heating mechanism were, respectively, designated as the treatment groups. The E1 scenario of the waste incineration power generation mechanism was designated as the control group, while the large-scale power generation facilities in the E2 scenario, the CHP facilities in the C1 scenario, and the H1 and H2 scenarios of the heating mechanism were, in turn, designated as the treatment groups.

2.4. Research boundaries and hypothesis

In order to provide a clear demonstration of the results under various frameworks among the multitude of comparison results, a mathematical calculus was conducted using Excel. This was done in order to simulate the differential effect between the treatment group and the control group using the DID method. Furthermore, comprehensive robustness checks were performed on all mathematical calculations. It is noteworthy that, despite the discrepancy in the rated heat demand and rated power load demand of different CCs, the performance of each scenario remains consistent. Furthermore, the detailed results of the robustness checks are not presented in this paper, as their reiteration would occupy a considerable amount of space. However, in order to reinforce the comparative parameters of the DID method in this study, the following conditions must be assumed.

(1) It is assumed that the electricity demand of the grid is stable and unchanged;
(2) Steam waste heat recovery after power generation is excluded from the boundary of this study;
(3) Energy loss is not taken into account except for processes where efficiency parameters have been indicated;
(4) The carbon emission and emission reduction strategies of waste incineration are not within the boundaries of this study.

3. Model

3.1. Energy framework model for scenarios

The potential power generation capacity of the WTEs in the scenarios was simulated using the following formula (1):

\[
p_{\text{scenario},w} = \frac{t_{w} \cdot \ell_{w} \cdot n \cdot \eta_i}{e_{w,i}^0} \times \kappa \times (e_{w,t}^i - e_{w,t}^0) \times \eta_{w,t} \times \lambda
\]

(1)

In order to simulate the actual impact of waste incineration power generation as closely as possible, the coefficient of power generation based on survey data is calculated using the following formula (2):

\[
\lambda = 0.1564 \times \ln(t_{w} \cdot \ell_{w}) - 0.368
\]

(2)

In order to compensate for the lack of electricity in the WTE, it is necessary to supplement power generation from other TPPs in order to maintain the rated load of the power grid in the scenario. The formula for doing so is as follows (3):

\[
p_{\text{scenario},w,s} = p_{w,\text{load}} - p_{\text{scenario},w}
\]

(3)

The following formula represents the calculation of the quantity of steam supplied to CC by WTE in the specified scenario (4):

\[
h_{\text{scenario},w} = \frac{t_{w} \cdot \ell_{w} \cdot n \cdot \eta_i}{e_{w,i}^0} \times (1 - \kappa)
\]

(4)

The quantity of steam generated by CC's heavy oil CHP system and supplied to the production heating end in the aforementioned scenario is as follows (5):

\[
h_{\text{scenario},o} = h_{\text{c,load}} - h_{\text{scenario},w}
\]

(5)

The following derivation formula (6) represents the consumption of heavy oil by CC in the specified scenario:

\[
c_{\text{scenario},o} = h_{\text{scenario},o} \times e_{c,t}^i \times \eta_i^{-1}
\]

(6)

formula (7) for calculating gas consumption in scenarios involving the use of gas superheaters (such as the H2 scenario) is as follows:

\[
c_{\text{scenario},g} = h_{\text{scenario},w} \times (e_{w,s}^o - e_{w,i}^o) \times \eta_i^{-1}
\]

(7)

The calculation formula (8) for the power generation of the heavy oil

## Page 8

CHP system in CC is as follows:

\[
P_{\text{scenario},o} = h_{\text{scenario},o} \times \left( e_{c,t} - e_{c,t}' \right) \times \eta_{c,t} \times \lambda
\]  

(8)

In order to meet the CC power load, the following formula (9) should be used to supplement the purchased electricity from the grid in the aforementioned scenario:

\[
P_{\text{scenario},c,s} = P_{\text{c.load}} - P_{\text{scenario},o}
\]  

(9)

In order to assess the energy performance of the energy framework for the scenario, it is necessary to consider the impact of WTE on the energy system of the entire society. Consequently, the evaluation of the scenario will encompass \(P_{\text{scenario},w,s}, P_{\text{scenario},o}, P_{\text{scenario},g}\) and \(P_{\text{scenario},c,s}\).

The carbon emissions associated with the energy framework in the scenario encompass those emanating from the purchase of electricity from the grid, the combustion of heavy oil, and the combustion of gas in superheaters. The respective carbon emission factors are presented in Table 3. It should be noted that the supplementary electricity generated by WTE is used to meet the rated grid load and is therefore included in the energy framework of the scenario. Consequently, \(E_{\text{scenario},g,p}, E_{\text{scenario},o}\) and \(E_{\text{scenario},g}\) included in the environmental assessment scope of the scenario in following formula (10), (11), (12), respectively.

\[
E_{\text{scenario},g,p} = (P_{\text{scenario},w,s} + P_{\text{scenario},c,s}) \times \eta_{g,p}^{-1} \times \gamma_{g,p}
\]  

(10)

\[
E_{\text{scenario},o} = C_{\text{scenario},o} \times \gamma_{o}
\]  

(11)

\[
E_{\text{scenario},g} = C_{\text{scenario},g} \times \gamma_{g}
\]  

(12)

1. Japan Electric Power Information Center, The Electric Power Industry in Ministry of the Environment of Japan, 2024 (https://www.jepic.or.jp/en/data/pdf/epijJepic2024.pdf)
2. The Research Institute of Economy, Trade and Industry Discussion Paper Series 14-J-047 (2014) (in Japanese) (https://www.rieti.go.jp/jp/publications/dp/14j047.pdf).
3. Ministry of Environment, Japan, List of carbon dioxide emission factors by company (2017); an average of General Electric power companies in 2016 in Japan.
4. Data from Japan Economic Market Research, the exchange rate between the Japanese yen and the US dollar (\$) is based on the average exchange rate in July 2024 (157:1).
5. Data taken from the parameter data supplied by the Japanese manufacturer.

The operating costs of the energy framework encompass the procurement expense of electricity from the grid for WTE and CC in the scenario by formula (13), the cost of heavy oil by formula (14), and the cost of gas by formula (15) in the WTE superheater. The operating cost coefficient of energy is illustrated in Table 3.

\[
O_{\text{scenario},g,p} = (P_{\text{scenario},w,s} + P_{\text{scenario},c,s}) \times \alpha_{g,p}
\]  

(13)

\[
O_{\text{scenario},o} = C_{\text{scenario},o} \times \alpha_{o}
\]  

(14)

\[
O_{\text{scenario},g} = C_{\text{scenario},g} \times \alpha_{g}
\]  

(15)

The investment cost assessment encompasses the construction cost of WTE and the initial cost of boilers within the specified energy framework. Furthermore, the steam pipelines utilised for heating in WTE are also included (calculated based on a length of 3 km). This study examined 24 waste incineration plant projects from 2017 to 2018 (see Table A1 in Appendix A), with the aim of establishing a correlation between scale and construction costs. It is notable that all cases were urban facilities, that the waste incineration plants are urban buildings, and that the external buildings of the plants must be designed with aesthetic considerations in mind. However, in order to minimise heat loss during steam transmission, the WTE in H2 scenario was situated in close proximity to the CC. As CC are typically situated in locations outside of metropolitan areas, there is minimal need for external construction of CC. Similarly, the construction costs associated with heatification are not a significant concern in the WTE H2 scenario. Therefore, the WTE in this study was situated in close proximity to the CC, thus obviating the necessity for external structures. Additionally, the WTE in the heating mechanism does not necessitate the use of a generator set. The construction cost correlation for WTE is set at half that of general waste incineration plants. Moreover, the WTEs associated with the C1 and H1 scenarios are not situated within the CC, thereby necessitating the consideration of costs associated with the construction of steam pipelines. As illustrated in Table A1, the correlation between WTE's waste disposal capacity and construction costs can be described as follows formula (16):

\[
i_{\text{scenario},w} = 16501 \times (t_w)^{0.77} \times n
\]  

(16)

The following formula (17) represents the relationship between the construction cost of WTE and waste disposal capacity in the H2 scenario:

\[
i_{\text{scenario},w} = 8251 \times (t_w)^{0.77} \times n
\]  

(17)

The following formula (18) demonstrates the correlation between the investment cost of boilers and the scale of fuel input:

\[
i_{\text{scenario},b} = 2.54 \times \left( c_{\text{scenario},g} + c_{\text{scenario},o} \right) + 11573.25
\]  

(18)

3.2. A deossification model of the superheater

The following formula (19) represents the purchasable power generation of the H2a scenario WTE:

\[
P_{\text{H2a},w,p} = r_{m,v} \times r_{a,v}^{-1} \times p_{p,\text{load}}
\]  

(19)

The quantity of green hydrogen generated by PV-powered electrolyzers is as follows formula (20):

\[
C_{\text{H2a},p,h} = P_{\text{H2a},w,p} \times \delta_{e,h}
\]  

(20)

The current deficit in PV power has resulted in an insufficient supply of green hydrogen to the superheater. Accordingly, the requisite supplementary quantity of gas is as follows formula (21):

\[
C_{\text{H2a},g,s} = \left( C_{\text{H2},h,\text{load}} - C_{\text{H2},p,h} \right) \times \ell_{h} \times \ell_{g}^{-1}
\]  

(21)

formula (22) for calculating the rated hydrogen consumption of the superheater is as follows:

\[
C_{\text{H2},h,\text{load}} = C_{\text{H2},g} \times \ell_{g} \times \ell_{h}^{-1}
\]  

(22)

The emission of carbon dioxide in the H2a scenario is found to be significantly correlated with the consumption of gas. The derivation formula (23) is as follows:

## Page 9

The financial outlay required for the manufacture of hydrogen electrolyzers is as follows formula (24):  

\[i_{H2a,p,e} = C_{H2,h,load} \times \alpha_{e,h} \quad (24)\]  

The operating costs associated with the H2a scenario in formulas (27) are primarily comprised of the procurement costs of green electricity and supplementary gas by the following formulas (25) and (26), while the operating cost coefficient for both the H2a and H2b scenarios is presented in Table 3:  

\[O_{H2a,w,p} = P_{H2a,w,p} \times \alpha_{p,p} \quad (25)\]  

\[O_{H2a,g,s} = C_{H2a,g,s} \times \alpha_{g} \quad (26)\]  

\[O_{H2a} = O_{H2a,w,p} + O_{H2a,g,s} \quad (27)\]  

The operating costs of the H2b scenario are primarily comprised of the procurement and transportation costs associated with green hydrogen. This is illustrated by the following formula (28):  

\[O_{H2b} = (\alpha_{h,s} + \alpha_{h,p}) \times C_{H2,h,load} \quad (28)\]  

In light of the variable operational hours of WTEs in the scenario, this study has selected the hourly average as the functional unit in order to ensure consistency in the evaluation results.  

4. Results  

It should be noted that in the comparative results of the energy assessment, only the results of the fossil energy inputs in the energy framework of the scenario are shown, while the outputs of the energy framework are the rated loads. This is done in order to keep the graphs simple and understandable. Consequently, the output data of the energy framework of the scenario are not shown in the results of the DID methodology. The figure illustrates the discrepancy in carbon emissions resulting from the energy frameworks of the scenarios. In the economic assessment of the scenarios, negative values represent revenue items, while positive values represent cost items.  

To ensure the accuracy of all simulation outcomes, this study validated the reliability of the mathematical model through a comprehensive examination of the data from 24 waste incineration facilities outlined in Table A1 of Appendix A. Among the parameters considered, the amount of steam generated represents a crucial factor influencing the energy recovery efficiency of waste incineration across all scenarios. As illustrated in formula (2), the compensation error coefficient was derived by comparing the discrepancy between the simulated power generation based on the steam generation model and the actual power generation in the E1 and E2 scenarios, which represent the waste incineration power generation mechanism. The compensation error coefficient ensures that the evaluation of energy generated by steam from waste incineration in each scenario is accurate and within the confidence interval, as demonstrated in formula (1). In consequence, the consumption of fossil energy that must be supplemented in each scenario is elucidated, thereby indirectly ensuring that the carbon emissions generated by fossil energy in each scenario are within the confidence interval. Furthermore, the coefficient of operating costs in each scenario is derived exclusively from the trust values of Japanese government statistical data, as illustrated in Table 3. This approach ensures that the operating cost simulation results are an accurate reflection of the actual situation. The initial investment cost of waste incineration facilities and related equipment has been subjected to comprehensive comparison with the actual data of 24 cases. The coefficient of compensation error for investment cost has been incorporated into the mathematical model, thereby ensuring the reliability of the economic evaluation for each scenario, as evidenced by formulas (16) and (17).  

and (17).  

As shown in Fig. 5a, the energy framework of the scenarios corresponds to the rated power supply load (148,698 kWh/hour) of the grid, the rated power (68,917 kWh/hour), and heat (1,164,909 kg/h) loads of CC at 3 MPa \* 300 °C. The fossil fuel consumption in the E1 and E2 scenarios of the power generation mechanism is equivalent to the heavy oil consumption of CC (4231 GJ/h). However, the E1 scenario has insufficient WTE generation and requires additional generation from other TPPs to meet the rated power supply load on the grid. As a result, the additional generation increases fossil fuel consumption by 140 GJ/h. The total fossil fuel consumption for the E1 and E2 scenarios is therefore 4371 and 4231 GJ/h respectively. As a consequence of the constant heavy fuel oil consumption of the E1 and E2 scenarios within the specified range, as shown in Fig. 5b, the carbon emissions from heavy fuel oil combustion also remain constant and reach 305 ton per hour. It is worth noting that the process of additional electricity generation in other TPPs also produced carbon emissions of 20 ton per hour. The total carbon emissions for the E1 and E2 scenarios then reach 325 and 305 GJ/h respectively. However, it is clear that there is a significant discrepancy in economic performance between the E1 and E2 scenarios, despite identical waste treatment capacity. In terms of operating costs, the electricity generated by the WTE in the E1 scenario yielded a profit of \$6229 per hour, while the electricity generated by the WTE in the E2 scenario yielded a profit of \$8429 per hour. The heavy oil consumption of the CC remained constant in the scenario, resulting in a heavy oil cost of 36,104 \$/hour for both E1 and E2 scenarios. Therefore, the total operating costs for scenarios E1 and E2 are 29,875 and 27,675 \$/hour respectively (Fig. 5c). In addition, larger waste incineration plants can achieve significant reductions in initial investment costs for the same waste treatment capacity. The construction investment cost of the WTE in the E1 scenario is estimated at \$20,760,764, while the construction investment cost of the WTE in the E2 scenario is estimated at \$14,346,958. It can be seen that even though heavy oil boilers require the same initial investment in equipment, the total cost of the E1 scenario (\$31,506,248) is still higher than that of the E2 scenario (\$25,092,442). Overall, the deployment of low-temperature economisers and low air ratio combustion technology has the potential to significantly enhance the capacity of waste incineration power generation. An increase in the thermal efficiency of waste incineration boilers by 5% has the potential to result in a reduction in the consumption of fossil energy by 140 GJ/h. This resulted in a reduction of \$4400 per hour, respectively. Moreover, the establishment of large-scale waste incineration facilities has the potential to result in a significant reduction in the initial investment costs associated with such infrastructure. When the same waste disposal capacity (4710 ton/day) is considered, it can be observed that E2 resulted in a reduction of the initial investment cost by \$641,381 in comparison to E1.  

The waste-to-energy's cogeneration (WTE-CHP) plant in scenario C1 supplies 207 GJ/h of electricity and 795 GJ/h of steam heat (4 MPa \* 400 °C, 247 ton/hour) to the grid and CC, respectively. Subsequently, after receiving steam from the WTE, the heavy oil consumption of the CC was effectively reduced to 3333 GJ/h. In addition, the CC-CHP plant was forced to reduce its electricity production to 188 GJ/h, requiring the purchase of 101 GJ/h of electricity from the grid to meet the nominal load for electricity production. On the other hand, other TPPs resulting from WTE generation shortfalls require additional generation of 329 GJ/h to the grid to meet the rated load for electricity supply. Therefore, the fossil energy required for the energy framework of the C1 scenario is 3762 GJ/h. The carbon emissions of the C1 scenario energy frame are mainly due to heavy fuel oil (240 ton per hour), grid electricity for CC (15 ton per hour) and WTE (47 ton per hour), resulting in total emissions of 302 ton per hour. In terms of operating costs, the generation of electricity from WTE in the C1 scenario generated revenues of \$3252 per hour, while the consumption of heavy fuel oil, grid electricity for CC is \$28,439 per hour and \$1588 per hour, respectively. As a result, the total operating cost of the energy framework for the whole C1 scenario

## Page 10

was 26,775 $/hour. The construction costs of WTE facilities were further reduced with the expansion of such facilities, reaching $9,829,796 in the C1 scenario. In addition, the cost of WTE pipelines reached $535,032 due to the transport of steam heat. Furthermore, the reduction in heavy oil consumption has led to a reduction in the investment cost of heavy oil boilers, which now stands at $846,652. This brings the total investment cost for the C1 energy framework to $1,883,1350. From an energy consumption perspective, the waste incineration CHP mechanism is demonstrably more efficient than a simple power generation mechanism. Notwithstanding the slight reduction in total waste treatment capacity of CHP plants in comparison to incineration power plants, the utilisation of fossil fuels can still result in a reduction of 469 GJ/h in energy consumption and a corresponding decrease of 3 ton/hour in carbon emissions. In particular, as the cost of renewable energy generation falls, the price of grid electricity is expected to fall in turn, making the CHP mechanism more cost-effective in terms of operating costs. Furthermore, in terms of both initial investments, the CHP mechanism can provide cost-effective energy to energy consumers. Therefore, this study also corroborates the existence of a significant potential of the waste incineration CHP mechanism in comparison to the power generation mechanism from the perspectives of energy, the environment and the economy.

The H1 and H2 scenarios of the heating mechanism both provide steam for the process heat needs of the CC, resulting in a significant reduction in heavy oil consumption. In the H1 scenario, steam with a pressure of 4 MPa and a temperature of 400 °C is supplied directly to the heating end of the CC at a rate of 495 ton/hour, resulting in a reduction of the heavy oil consumption of the CC-CHP system to 2434 GJ/h. As a result, CC-CHP electricity generation decreased to 129 GJ/h, requiring 198 GJ/h of electricity to be purchased from the grid to meet the system's rated power load. In addition, by not generating any electricity at all, the WTE results in other TPPs requiring additional electricity generation of 535 GJ/h from the grid to meet the rated power supply load. Therefore, the energy framework for the H1 scenario requires a total fossil energy consumption of 3167 GJ/h. As a result, the carbon emissions of the H1 scenario consist of heavy fuel oil (175 ton/hour) and electricity purchased from the grid (28 ton/hour), as well as additional electricity generation for WTE (77 ton/hour), resulting in a total emission of 281 ton/hour. In terms of daily operating costs, although the WTE in the H1 scenario did not generate any revenue from grid-generated electricity, the reduction in heavy fuel oil consumption still resulted in a reduction in the operating costs of the overall energy framework ( \(20,773 per hour\)). CC's cost of purchasing electricity from the grid reached 3113 \(/\)hour, resulting in a total operating cost of the energy system of 23,887 \(/\)hour (Fig. 5c). Furthermore, the elimination of the power generation factors associated with the WTE resulted in a reduction of the construction cost to \(491,490\). The investment required for the construction of the pipeline to transport the steam to the CC is estimated at \(535,032\). In addition, the initial investment cost of the boiler has been reduced to \(6,187,560\) due to the reduction in size of the heavy oil boilers, resulting in an initial investment cost of \(11,637,490\) for the H1 scenario energy framework. The waste incineration heating mechanism exhibits superior energy efficiency in comparison to the CHP mechanism, directly reducing fossil energy consumption by 595 GJ/h across the entire social energy system. The considerable reduction in fossil fuel consumption has brought substantial environmental benefits to the heating mechanism in comparison to the CHP mechanism, amounting to 21 tons/h. Furthermore, the waste incineration heating mechanism does not require consideration of power generation, thereby reducing the investment in power generation facilities and resulting in a notable reduction in the initial investment of the entire energy system, which was reduced by \(7,193,860\) compared to the C1 scenario.

In the H2 scenario, where the steam heated to state 15Mpa &550 °C by the superheater is supplied to the CC, the gas consumption in the superheater reaches 164 GJ/h. The supply of high T&P steam to the inlet of the CC-CHP system reduces the heavy oil consumption to 2402 GJ/h, which is a significant reduction. As a result of the supply of sufficient high T&P steam to the CC-CHP system, CC is able to meet its rated power and thermal loads. In addition, by not generating any electricity at all, the WTE results in other TPPs requiring additional electricity generation of 535 GJ/h to the grid to meet the nominal electricity supply load. The total fossil energy input in the H2 scenario is therefore 3101 GJ/h. Consequently, the carbon emissions from the combustion of heavy oil and gas in the energy framework are 173 ton/hour and 8 ton/hour.

## Page 11

respectively, and the additional electricity generation for WTE (77 ton/hour), giving a total of 258 ton/hour. The operating costs of heavy oil and gas in the H2 scenario are 20,499 $/hour and 1634 $/hour respectively, giving a total cost of 22,133 $/hour. Furthermore, although the H2 scenario WTE requires increased investment in the superheater (4,26,907) to achieve external steam transfer at higher pressure and temperature than the H1 scenario, the WTE does not require consideration of capital investment in power generation equipment. In addition, the construction of the WTE within the CC to reduce the high T&P steam losses eliminates the costs associated with the external building and piping. As a result, the significant reduction in heavy oil consumption has led to a significant reduction in the initial investment required for the heavy oil boiler, which was estimated at $6,105,969. Consequently, the total initial investment for the H2 scenario is $11,447,774 (Fig. 5d). In comparison to the H1 scenario, the improvement of the steam quality of the heating mechanism has the potential to result in a further reduction in the overall fossil energy consumption of the system, with an estimated reduction of 66 GJ/h. Although the superheater does result in an increase in natural gas consumption, the generation of high-quality steam significantly reduces the supplementary electricity required from the power grid at the energy-consuming end (CC). It can thus be seen that the economic and environmental benefits of the H2 scenario were achieved, with a reduction of 1754 $/hour and 23 ton/hour, respectively. Moreover, in light of the loss of high T&P steam, it is of paramount importance that the waste incineration facilities in the H2 scenario be situated in close proximity to the energy-consuming end. Therefore, the initial investment cost of steam pipelines can be considered to be insignificant. Therefore, despite the increased investment cost of the superheater, the reduction in the number of pipelines still represents a net benefit to the overall investment in the H2 scenario.

Table 4 illustrates the differences in fossil energy consumption in the different scenarios according to the DID analysis, with the energy system of the whole society as the reference point. The comparative analysis of the five scenarios (E1, E2, C1, H1, and H2) demonstrates notable differences in fossil energy consumption, carbon emissions, and economic costs across WTE mechanisms. Key findings are summarized below: Fossil Energy Consumption: In E1 (small-scale power generation), the fossil energy consumption is 4371 GJ/h, including contributions from additional thermal power plants (TPPs) needed to meet grid demand. In contrast, the E2 scenario (medium-scale power generation) reduces fossil energy consumption to 4231 GJ/h, achieving a 140 GJ/h reduction through enhanced boiler efficiency using low-temperature economizers and low-air ratio combustion technology (Table 4). The C1 (large-scale CHP) reduces total fossil fuel consumption to 3762 GJ/h, reflecting a 608 GJ/h saving compared to E1. This is attributed to the dual production of electricity and steam heat, which reduces the reliance on heavy oil boilers in the CC. The heating mechanisms, H1 (large-scale heating (medium T&P)), and H2 (large-scale heating (high T&P)), show the most substantial reductions. Fossil energy consumption in H1 is 3167 GJ/h, saving 1203 GJ/h, while H2 further reduces this to 3101 GJ/hour—a net saving of 1269 GJ/h despite additional gas consumption in the superheater. Overall, the DID difference analysis shows that the five scenarios' priorities for fossil fuel reduction performance are as follows: H2 (large-scale heating (high T&P)), H1 (large-scale heating (medium T&P)), C1 (large-scale CHP), E2 (medium-scale power generation), E1 (small-scale power generation). (2)

In the scenarios using a superheater, the superheater is responsible for raising the temperature of the steam from 15 MPa at 450 °C to 15 MPa at 550 °C. Carbon emissions and energy costs for H2, H2a and H2b using a superheater scenario are shown in Table 5. In the H2 scenario this is achieved by burning 163 GJ/h of gas, after which the steam is sent to the CC-CHP system, the corresponding superheater carbon emissions and gas costs are 8.0 tonnes per hour and $1634 per hour respectively. The PV power supplied by the PV plant has the potential to provide 112 GJ/h of hydrogen to the superheater via electrolysis in the H2a scenario. This also resulted in a significant reduction in the gas consumption of the superheater, with only 51 GJ/h of back-up gas consumption remaining, the corresponding carbon emissions and gas costs for the superheater are 2.5 tonne/hour and 512 $/hour respectively. The purchase of PV power has become a non-negotiable cost in the operating costs of the H2a scenario, reaching 3355 $/hour. It should be noted that the electrolyser required for hydrogen production has also become a significant investment cost, reaching $94,696,831, resulting in a total investment cost of $106,144,605 for the H2a scenario, as shown in Fig. 6. In the H2b scenario, the gas in the superheater is completely replaced by hydrogen, resulting in the complete elimination of carbon emissions. In addition, transportation and procurement of hydrogen have become the main operating costs for the H2b scenario. In the 1800 km sea transport scenario, the cost of transporting and procuring hydrogen is $13,643 per hour. The analysis highlights that while self-produced green hydrogen offers environmental benefits, its high investment cost remains a barrier. Imported hydrogen eliminates emissions but poses economic challenges due to transportation costs.

5. Discussion

A growing consensus has emerged among researchers that incinerating waste for power generation offers a viable alternative to fossil fuels, especially in light of the increasing global waste production driven by urbanization (World Bank, 2022). The rise in urban populations has resulted in an ever-growing volume of waste, straining existing waste management infrastructure. A key issue facing waste treatment plants is that their average processing capacity is often insufficient to cope with the rapid growth in waste generation. While much attention has been paid to the potential of waste incineration to meet energy needs, most prior research has focused on small-scale waste incineration plants. These plants typically process between tens to hundreds of tons of waste per day (Xiang et al., 2016; Guo et al., 2018). Although these studies have contributed valuable insights into the operation of small-scale facilities, their applicability to large-scale waste incineration plants, which could play a more significant role in future energy systems, remains limited. The lack of large-scale case studies leaves a considerable gap in understanding the broader societal implications of scaling up waste-to-energy technology. It is still unclear how expanding the capacity of a single waste incineration plant might affect energy production, economic outcomes, and environmental impacts on a larger scale. This study seeks to fill this gap by examining the comparative economic and energy performance of different waste incineration power

Table 4
Comparative analysis of scenarios on the whole Society's fossil energy system.

| Scenario | Grid (WTE) | Gas (WTE) | Grid (CC) | Heavy oil (CC) | Total | DID |
|----------|------------|-----------|-----------|---------------|-------|-----|
| E1 (GJ/hour) | 140 | 0 | 0 | 4231 | 4371 | 0 |
| E2 (GJ/hour) | 0 | 0 | 0 | 4231 | 4231 | -140 |
| C1 (GJ/hour) | 329 | 0 | 101 | 3333 | 3762 | -608 |
| H1 (GJ/hour) | 535 | 0 | 198 | 2434 | 3167 | -1716 |
| H2 (GJ/hour) | 535 | 164 | 0 | 2402 | 3101 | -1755 |

## Page 12

place additional stress on the power grid. As a result, the stability of the grid load may be compromised unless supplementary power sources are available to balance the demand for electricity. From a societal perspective, the additional power needed to maintain grid stability increases the overall cost of energy production. The price of electricity, influenced by the mix of power generation sources, plays a crucial role in determining the cost of energy consumption across society. Thus, while cogeneration may provide cost benefits at the operational level, it may lead to higher energy costs in the broader context if other power plants need to compensate for the reduction in electricity generation. The transition to a carbon-neutral society, however, may alter this cost-benefit analysis. As renewable energy technologies become more widespread and the cost of clean energy decreases, the economic advantages of cogeneration could become more pronounced. In particular, cogeneration mechanisms might become more favorable in a society where the price of electricity from renewable sources is lower than that of conventional fossil-fuel-based power. This shift would make the integrated production of electricity and heat more viable, as the need to rely on fossil fuels or backup power plants to stabilize the grid would be reduced. The availability of inexpensive, low-carbon electricity could make the operation of cogeneration plants more sustainable from both an economic and environmental standpoint. Moreover, the integration of cogeneration systems with renewable energy sources could help reduce the overall carbon footprint of waste incineration facilities, making them more attractive in the context of global efforts to mitigate climate change. Despite the promise of both large-scale waste incineration plants and cogeneration systems, there are significant challenges associated with their implementation. The high capital costs of building new infrastructure, the need for skilled labor to operate advanced systems, and the complexity of integrating waste incineration with existing energy grids all pose barriers to the widespread adoption of these technologies. Furthermore, there are ongoing concerns about the environmental impacts of waste incineration, particularly with regard to air quality and the management of emissions. Although modern incineration technologies have made significant strides in reducing harmful emissions, public opposition to waste-to-energy facilities remains a significant hurdle in some regions. In conclusion, this study highlights the potential of large-scale waste incineration power plants as a more efficient and cost-effective solution for meeting urban energy demands while reducing reliance on fossil fuels. The comparative analysis of the E1 and E2 scenarios demonstrates the clear advantages of large-scale plants in terms of both energy recovery and economic viability. Additionally, while cogeneration mechanisms offer some benefits, their limitations in terms of energy efficiency and their potential impact on societal energy costs must be carefully considered. As the world moves toward a carbon-neutral future, the relative advantages of cogeneration could increase, particularly in combination with renewable energy sources. Ultimately, the transition to large-scale waste-to-energy facilities and the integration of cogeneration systems must be part of a broader, multifaceted strategy for sustainable urban energy development. Prior research (Holmgren and Gebremedhin, 2004; Holmgren, 2006; Wang et al., 2015a,b) has demonstrated that waste incineration heating has significant environmental and economic potential for regional heating applications. Moreover, a substantial body of research has provided evidence to support the viability of utilising the thermal energy produced by waste incineration to meet industrial heat demands (Faisal et al., 2023; Liu et al., 2023c; Fujii et al., 2019). Conversely, however, Guo et al. (2018) have demonstrated that the cogeneration mechanism based on waste incineration also possesses considerable economic and environmental potential with regard to the industrial sector. As a result, research gaps have emerged in relation to the performance differences between waste incineration heating and cogeneration. This study provides further confirmation of the superiority of the waste incineration heating mechanism, offering theoretical support for the expansion of waste incineration. Particularly, this study addresses the research gap concerning the feasibility comparison between the CHP

## Page 13

and heating mechanisms based on waste incineration. Furthermore, some studies (Fruergaard et al., 2010) have concentrated on assessing the heating efficiency with regard to waste incineration. However, research aimed at enhancing the energy recovery efficiency of waste incineration remains limited. This study assesses the potential for improving the energy efficiency of waste incineration through the use of superheaters to enhance steam quality and evaluates the impact of this improvement on fossil fuel consumption. Furthermore, solar energy has been identified as a potential solution for enhancing the sustainability of waste incineration (Sajid Khan et al., 2023; Huang and Marefati, 2023; Sadi and Arabkoohsar, 2019). However, due to the inherent instability of solar energy, a significant initial investment is required to ensure the stability of energy output. A number of case studies (Garud et al., 2023; Liu et al., 2023a; Acar et al., 2023) have been conducted on the production of green hydrogen based on solar energy, which have provided comprehensive analysis of energy, energy release, economy, and environment. However, there is still a paucity of research on the utilisation of green hydrogen for regional heating, particularly in the integration of green hydrogen with waste incineration facilities to enhance system cleanliness and energy efficiency of waste incineration facilities. The deployment of green hydrogen has the potential to markedly reduce the superheater's reliance on fossil fuel consumption. However, the generation of hydrogen from renewable energy sources is subject to climatic conditions and cannot guarantee consistent production. Consequently, the incorporation of hydrogen storage facilities becomes a necessity, although this may entail an initial investment cost that is higher than that of other options, which could in turn affect the economic viability of hydrogen production scenarios. Nevertheless, hydrogen represents a viable solution for the decarbonisation of the industrial heat sector, with stable hydrogen production using renewable energy sources offering significant environmental benefits. The exclusive utilisation of solar energy for hydrogen production, in lieu of fossil fuels in the superheater and CC, results in the maximum reduction of carbon emissions. While the environmental advantages of hydrogen are clear, economic feasibility remains a crucial consideration in its applications. As the hydrogen production industry develops, it is anticipated that production costs will decline, resulting in reduced operating costs in the near future. Additionally, it is evident that the procurement of green hydrogen can reduce the initial investment costs associated with the construction of hydrogen production facilities. However, the current costs associated with the procurement and transportation of green hydrogen are a significant barrier to its widespread adoption, as they result in excessive expenses. It is thus evident that future research must prioritise the identification of strategies to reduce the costs associated with the transportation and manufacturing of green hydrogen.

This study seeks to make a significant contribution to the evaluation of the performance of waste incineration heating, the improvement of energy recovery efficiency in WTE systems, and the promotion of clean production processes. In particular, the research aims to enhance the environmental sustainability of waste incineration by assessing various aspects of energy efficiency and emission reduction strategies. However, despite the potential benefits of WTE systems, this study faces several challenges that complicate the achievement of a truly sustainable, carbon-neutral process. A primary concern is that, although the goal of this study is to enhance the environmental sustainability of waste incineration, the incineration process itself remains a substantial source of greenhouse gas emissions. Waste incineration, while offering significant energy recovery, inevitably releases carbon dioxide and other greenhouse gases into the atmosphere. These emissions contribute to global warming and climate change, and, as a result, their offset is not fully addressed in the present study. While it is true that incorporating PV-based hydrogen production into WTE processes can help reduce carbon emissions, this approach alone does not achieve carbon neutrality. The use of green hydrogen produced from renewable energy sources offers some reduction in the carbon footprint of WTE plants; however, the complete elimination of carbon emissions from the process remains elusive. As a result, the integration of CCS technology has been suggested as a promising approach to achieving carbon neutrality in WTE processes. CCS technology could capture and store the carbon dioxide emitted during waste incineration, preventing it from entering the atmosphere and mitigating the environmental impact. However, the high capital investment required for CCS technology poses a significant barrier to its widespread adoption in WTE applications (Chandel et al., 2012). Therefore, it is essential to explore more cost-effective methods for integrating clean energy solutions with waste incineration, aiming for more sustainable and economically feasible WTE systems. One potential avenue for advancing carbon-neutral waste-to-energy systems lies in the combination of carbon credit mechanisms with WTE technologies. Lim et al. (2023) suggest that leveraging carbon credit systems could provide the financial incentive needed to support WTE technologies in their quest for carbon neutrality. By enabling the purchase and sale of carbon credits, WTE plants could offset some of their carbon emissions by financing environmental projects that reduce or capture equivalent emissions elsewhere. This combination could play a critical role in achieving carbon neutrality and is an area that warrants further investigation. In the future, WTE plants could become more integrated into carbon markets, providing additional revenue streams to offset the costs of implementing carbon reduction technologies such as CCS. As WTE technology continues to evolve, the development of viable financial and policy mechanisms to support these innovations will be essential to making them more widely adopted. Another significant challenge identified in this study is the expansion of green hydrogen production, which is seen as a crucial component of a sustainable energy system. The production of green hydrogen, especially when generated through renewable energy sources, has the potential to decarbonize sectors such as industrial heating, transportation, and power generation. However, several obstacles hinder the large-scale adoption of green hydrogen production. One of the most significant challenges is the impact of climatic conditions and the high initial investment costs associated with self-produced green hydrogen systems. These systems depend on local renewable energy sources, which may not always be consistently available due to variability in weather patterns or geographical limitations. Furthermore, the upfront costs of building the infrastructure necessary for green hydrogen production and storage can be prohibitively high, particularly in regions without an established renewable energy infrastructure. In contrast, externally sourced green hydrogen, which involves procuring hydrogen from large-scale production facilities, faces challenges related to procurement and transportation costs. The transportation of hydrogen is particularly costly due to its low energy density and the need for high-pressure storage systems, which range from 35 to 70 MPa. To address these challenges, ammonia has emerged as a potential solution for hydrogen storage and transportation. Ammonia, when used as a hydrogen carrier, offers several advantages over traditional high-pressure hydrogen storage systems. Unlike hydrogen, which requires high-pressure storage systems, ammonia can be stored and transported as a liquid at much lower pressures, typically around 1.0 MPa. This significantly reduces the cost of ammonia storage and transportation, making it a more economically viable option for long-distance hydrogen transport. Additionally, ammonia's relatively high energy density compared to hydrogen makes it an attractive alternative for large-scale storage. It can be synthesized using existing industrial processes, and its transport infrastructure is already well-established, particularly in regions where ammonia is produced for use as a fertilizer. Thus, ammonia has the potential to facilitate the integration of renewable energy and hydrogen into traditional industries, creating a "hydrogen-ammonia" green circular economy pathway. This pathway aligns with the principles of a carbon-neutral energy structure and promises to drive sustainable social and economic advancement. The development of ammonia as a hydrogen storage medium could address the significant economic challenges associated with the high-cost infrastructure required for the storage and transportation of green hydrogen. As ammonia can be stored and

## Page 14

transported in liquid form under moderate pressures, its use could lower the overall costs of hydrogen distribution and improve the economics of green hydrogen production. This could, in turn, promote the wider adoption of hydrogen energy, facilitating the transition to a carbon-neutral energy system. Moreover, the use of ammonia as a hydrogen carrier could open up new opportunities for the seasonal and long-distance storage of energy, enabling more flexible and efficient energy systems. The ongoing development of ammonia-based hydrogen storage solutions is, therefore, an important area of research for ensuring the economic viability and scalability of green hydrogen technologies. This study also aims to evaluate the cost-effectiveness of incinerating low-quality plastic waste for energy production, particularly in chemical plants. Low-quality plastics, which are typically non-recyclable, present a significant challenge for waste management systems worldwide. However, they can also serve as a valuable energy source when processed through incineration. According to Fujii's (2023) LCCN theory, incinerating low-quality plastic waste can contribute to carbon neutrality by offsetting the need for fossil fuels in industrial processes. In contrast, higher-quality plastics can be recycled to produce raw materials, while medium-quality plastics may be processed through chemical recycling methods. While some research has been conducted on the recycling of high-quality plastics and chemical processes for medium-quality plastics (Kawai et al., 2022), there is a lack of comprehensive case studies that fully verify the integrity of the LCCN framework, particularly concerning the carbon neutrality pathways for low, medium, and high-quality plastic waste. In conclusion, this study provides important insights into the challenges and opportunities associated with waste incineration-based energy recovery, particularly in the context of carbon neutrality and the development of clean energy technologies. While the study makes valuable contributions to the understanding of energy recovery efficiency and the role of green hydrogen, it also highlights the economic and technological barriers to achieving carbon neutrality in WTE systems. Future research should focus on exploring more cost-effective and scalable methods for carbon capture, hydrogen storage, and waste incineration, as well as investigating the feasibility of integrating these technologies into broader energy systems. Additionally, further case studies are needed to verify the economic and environmental impact of incinerating low-quality plastics and to assess the long-term viability of carbon neutrality pathways for various waste streams. Ultimately, overcoming these challenges will be key to achieving a sustainable and carbon-neutral energy future.

6. Conclusion

As a consequence of the rapid advancement of a carbon neutral society, the generation of power, cogeneration and heating based upon waste incineration have attracted widespread attention, as they have the capacity to substitute fossil fuels in the social energy system. This study devised five scenarios for the generation of electricity, cogeneration, and heating from waste incineration, with the objective of supplying energy to the Japanese chemical complex within the same boundary. The performance of three waste incineration-based energy recovery mechanisms was then evaluated in terms of energy, economy, and environment. The control group, according to the DID methodology, was established as the E1 scenario. The treatment groups, on the other hand, were designated as the E2 scenario's large-scale power generation facilities, the C1 scenario's CHP facilities, and the H1 and H2 scenarios of the heating mechanism, respectively. It is notable that in the E1 scenario, the greatest amount of fossil fuel input reached 4371 GJ/h. In contrast, in the E2 scenario, the extensive utilisation of new technologies, including low-temperature economisers and low air ratio combustion technology, in large-scale waste-to-energy facilities enables the generation of increased electricity to the grid, thereby resulting in a reduction of fossil fuel consumption within the specified range by 140 GJ/h. Despite the limitations of the C1 scenario, in which the cogeneration mechanism is constrained by a reduction in waste-to-energy (WTE) power generation and necessitates an increase in supplementary grid electricity, the utilisation of steam to supply significantly reduces the consumption of heavy oil in CC, resulting in a 608 GJ/h reduction in fossil fuel consumption across the entire scenario. The medium T&P(4.0 MPa\*400 °C)H1 scenario WTE's steam directly meets the heat demand of CC, thus further reducing the entire scenario by 1203 GJ/h of fossil fuels. In the H2 scenario, the use of a superheater to provide high T&P(15.0 MPa\*450 °C)heating and meeting the heat demand of the CC cogeneration system results in a further reduction in the consumption of heavy oil. While the superheater does consume natural gas and consequently increases the overall fossil fuel consumption by 164 GJ/h, the maximum reduction in fossil fuel consumption across the entire scenario is still 1269 GJ/h. In order to further achieve clean production for WTE using superheaters, the feasibility of green hydrogen gas has been included in the investigation. Nevertheless, the current costs associated with the procurement and transportation of green hydrogen represent a significant obstacle to its widespread adoption, given that they result in excessive expenses. It is therefore evident that future research must prioritise the identification of strategies to reduce the costs associated with the transportation and manufacturing of green hydrogen. When considering solely the daily operating costs, the unit cost of PV hydrogen production is 0.32 \( \text{S/Nm}^3 \), whereas the cost of direct procurement from overseas has reached 0.88 \( \text{S/Nm}^3 \). In order to make the cost-effective procurement of green hydrogen more prominent, it is necessary to reduce the cost by at least 0.56 \( \text{S/Nm}^3 \), which would make it more cost-effective.

While this study did not offer a comprehensive assessment of the influence of variables pertaining to the proximity of waste collection and transportation on the scenario, the examination of the economic impact of waste collection and transportation on the scenario represents a significant area of research with considerable intrinsic value. At this juncture, in the absence of consideration of investment costs, there is a potential for hydrogen to facilitate a reduction in supplementary carbon emissions from waste-to-energy. Nevertheless, the objective of achieving carbon neutrality through waste incineration-based energy conversion remains unfulfilled. It is thus recommended that further research should concentrate on the development of clean and cost-effective energy supply methods based on waste incineration. This study highlights the significant environmental and economic benefits of the waste incineration heating plant, particularly in supplying high T&P steam as a crucial step in carbon recycling for challenging-to-recycle waste. However, Maki et al. (2022) demonstrated that the economic efficiency of waste-to-energy conversion is not a given. The implementation of economic policy measures can effectively incentivise and enhance the cost-effectiveness of WTE in carbon reduction, with a particular focus on waste classification and the construction of waste incineration CHP plants. In order to achieve a complete clean energy supply in waste incineration energy plants, it is essential to integrate additional active decarbonisation technologies. It is recommended that future research concentrate on two principal areas. Firstly, a feasibility study should be conducted to ascertain whether zero carbon emissions in waste incineration can be achieved through carbon capture technology. Secondly, a feasibility study should be conducted to determine whether the costs of producing and transporting green hydrogen can be reduced further.

CRediT authorship contribution statement

Wen Chen: Writing – original draft, Formal analysis, Data curation. Satoshi Ohnishi: Writing – review & editing, Visualization. Seiya Maki: Writing – review & editing, Validation. Kosuke Kawai: Writing – review & editing, Validation. Lu Sun: Writing – review & editing, Methodology. Huijuan Dong: Writing – review & editing, Visualization. Liang Dong: Writing – review & editing, Validation. Yi Dou: Writing – review & editing, Validation. Tana Qian: Writing – review & editing. Yasuaki Hijioka: Writing – review & editing, Supervision,

## Page 15

Methodology, Formal analysis, Conceptualization. Kenichi Nakajima: Writing – review & editing, Supervision, Methodology, Formal analysis, Conceptualization. Minoru Fujii: Writing – review & editing, Supervision, Methodology, Funding acquisition, Formal analysis, Conceptualization.

Funding

This research was performed by the Environment Research and Technology Development Fund (JPMEERF20223C02) of the Environmental Restoration and Conservation Agency provided by Ministry of the Environment of Japan and the Japan Society for the Promotion of Science (Grant No. KAKENHI 21K14276).

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Appendix A

Table A 1 Survey data on the construction cost of waste incineration facilities in Japan

| Year | No. | Scale (t/day) | Construction cost (100 million yen) |
|------|-----|---------------|-------------------------------------|
| 2017 | 1   | 250           | 210                                 |
| 2017 | 2   | 198           | 210                                 |
| 2017 | 3   | 285           | 185                                 |
| 2017 | 4   | 170           | 106                                 |
| 2017 | 5   | 330           | 222                                 |
| 2017 | 6   | 600           | 477                                 |
| 2017 | 7   | 215           | 153                                 |
| 2017 | 8   | 600           | 298                                 |
| 2018 | 9   | 150           | 103                                 |
| 2018 | 10  | 160           | 118                                 |
| 2018 | 11  | 120           | 93                                  |
| 2018 | 12  | 130           | 119                                 |
| 2018 | 13  | 88            | 62                                   |
| 2018 | 14  | 92            | 111                                 |
| 2018 | 15  | 240           | 191                                 |
| 2018 | 16  | 100           | 84                                   |
| 2018 | 17  | 283           | 176                                 |
| 2018 | 18  | 200           | 156                                 |
| 2018 | 19  | 400           | 177                                 |
| 2018 | 20  | 71            | 67                                   |
| 2018 | 21  | 120           | 126                                 |
| 2018 | 22  | 220           | 195                                 |
| 2018 | 23  | 160           | 157                                 |
| 2018 | 24  | 585           | 389                                 |

Data availability

No data was used for the research described in the article.

References

Abadie, A., 2005. Semiparametric difference-in-differences estimators. Rev. Econ. Stud. 72, 1–19. https://doi.org/10.1111/0034-6527.00321.

Acar, C., Erturk, E., Firtina-Ertis, I., 2023. Performance analysis of a stand-alone integrated solar hydrogen energy system for zero energy buildings. Int. J. Hydrogen Energy 48, 1664–1684. https://doi.org/10.1016/j.ijhydene.2022.10.051.

Amulen, J., Kasedde, H., Serugunda, J., Lwanyaga, J.D., 2022. The potential of energy recovery from municipal solid waste in Kampala City, Uganda by incineration. Energy Convers. Manag. X. 14, 100204. https://doi.org/10.1016/j.ecmx.2022.100204.

Beikmohammadi, M., Yaghmaeian, K., Nabizadeh, R., Mahvi, A.H., 2023. Analysis of heavy metal, rare, precious, and metallic element content in bottom ash from municipal solid waste incineration in Tehran based on particle size. Sci. Rep. 13, 16044. https://doi.org/10.1038/s41598-023-43139-1.

Chabuk, A., Jahad, U.A., Majdi, A., Majdi, H.S.H., Isam, M., Al-Ansari, N., Laue, J., 2023. Estimating of gases emission from waste sites to generate electrical energy as a case study at Al-Hillah City in Iraq. Sci. Rep. 13, 15193. https://doi.org/10.1038/s41598-023-42335-3.

Chandel, M.K., Kwok, G., Jackson, R.B., Pratson, L.F., 2012. The potential of WTE in reducing GHG emissions. Carbon Manag. 3 (Issue 2), 133–144. https://doi.org/10.4155/cmt.12.11.

Dodds, P.E., Hawkes, A. (Eds.), 2014. The Role of Hydrogen and Fuel Cells in Providing Affordable, Secure Low-Carbon Heat. H2FC SUPERGEN, London, UK.

Du, M., Peng, M., Wang, X., Chen, H., Wang, M., Zhu, Q., 2017. Quantification of methane emissions from municipal solid waste landfills in China during the past decade. Renew. Sustain. Energy Rev. 78, 272–279. https://doi.org/10.1016/j.rser.2017.04.082.

Eboli, F.C., Andersson, B.A., Richards, T., 2019. Economic evaluation of improvements in a WTE combined heat and power plant. Waste Manag. 100, 75–83. https://doi.org/10.1016/j.wasman.2019.09.008.

Faisal, M., Mundu, M.M., Nnamchi, S.N., 2023. Evaluation of the heating (Calorific) value of municipal wet solid waste from Kabagaraare Dumping site in Bushenyi District, Uganda. IDOSR JSR. 8, 148–160. https://doi.org/10.59298/IDOSR/2023/10.2.6012.

Fruergaard, T., Christensen, T.H., Astrup, T., 2010. Energy recovery from waste incineration: assessing the importance of district heating networks. Waste Manag. 30 (7), 1264–1272. https://doi.org/10.1016/j.wasman.2010.03.026.

Fujii, M., 2023. Efforts and challenges to achieve carbon neutrality in waste treatment and recycling. In: Japanese(374). Japan Waste Management Association, p. 76.

Fujii, M., Dou, Y., Sun, L., Ohnishi, S., Maki, S., Dong, H., Dong, L., Chandran, R., 2019. Contribution to a low-carbon society from improving energy of WTE system by upgrading utilization of waste. Resour. Conserv. Recycl. 149, 586–594. https://doi.org/10.1016/j.resconrec.2019.06.038.

Garud, S.S., Tsang, F., Karimi, I.A., Farooq, S., 2023. Green hydrogen from solar power for decarbonization: what will it cost? Energy Convers. Manag. 286, 117059. https://doi.org/10.1016/j.enconman.2023.117059.

Gómez-Sanabria, A., Kiesewetter, G., Klimont, Z., Schoepp, W., Haberl, H., 2022. Potential for future reductions of global GHG and air pollutants from circular waste management systems. Nat. Commun. 13, 106. https://doi.org/10.1038/s41467-021-27624-7.

Guo, Yang, Glad, Thibaut, Zhong, Zhaozhe, He, Ruonan, Tian, Jinping, Chen, Lujun, 2018. Environmental life-cycle assessment of municipal solid waste incineration stocks in Chinese industrial parks. Resour. Conserv. Recycl. 139, 387–395. https://doi.org/10.1016/j.resconrec.2018.05.018.

## Page 16

Table 1: Summary of the study's findings on the impact of different interventions on various health outcomes.

