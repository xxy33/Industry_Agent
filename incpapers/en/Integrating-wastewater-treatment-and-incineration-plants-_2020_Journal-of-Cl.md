## Page 1

Integrating wastewater treatment and incineration plants for energy-efficient urban biomass utilization: A life cycle analysis

Noriaki Nakatsuka a, Yusuke Kishita b,*, Tatsuya Kurafuchi a, Fumiteru Akamatsu a

a Department of Mechanical Engineering, Graduate School of Engineering, Osaka University, 2-1, Yamada-oka, Suita, Osaka, 5650871, Japan
b Department of Precision Engineering, School of Engineering, The University of Tokyo, 7-3-1, Hongo, Bunkyo-ku, Tokyo, 1138656, Japan

ABSTRACT

Sewage sludge and municipal solid waste, defined as urban biomass, are promising energy sources with the potential to lower fossil fuel consumption and reduce carbon dioxide emissions. However, the current process of extracting useable energy from urban biomass has two problems that must be addressed in order to achieve greater energy efficiency: (1) significant fossil fuel consumption is currently needed to dry sewage sludge in wastewater treatment plants, and (2) a huge amount of exhaust heat from incineration plants remains unused. One promising solution is to integrate wastewater treatment and incineration plants. In this way, total energy efficiency could be enhanced by utilizing the exhaust heat generated in the incineration plant to dry sewage sludge in the companion wastewater treatment plant. Aiming to clarify sustainable conditions for integrating the two plants, this paper proposes a method for conducting a life cycle analysis for urban biomass utilization. The proposed method combines scenario storylines and quantitative assessment to provide a better understanding of critical factors and their rationales. Each scenario is quantified by process network modeling and then evaluated in terms of their economic profit and carbon dioxide emissions. A case study involving a Japanese waste water treatment plant and a nearby incineration plant is conducted. The results show that the integration scenario reduces total annual costs by 35% and total annual carbon dioxide emissions by 1% relative to the status quo scenario. This is mainly due to the elimination of several system components, including a digestion tank, made possible by the integration.

1. Introduction

The world has increasingly turned to renewable energy in pursuit of a low-carbon society. Among various renewable energy sources available, biomass energy has emerged as an attractive option, having been used to meet approximately 10% of the world's primary energy demand in 2011 (International Energy Agency (IEA), 2013). Biomass resources can be categorized into seven types—agricultural residues, dedicated energy crops, forestry, industry, parks and gardens, waste, and others (Tumuluru et al., 2011). The focus here is on two types of waste (i.e., sewage sludge and municipal solid waste (MSW)), which are defined as urban biomass in this paper, because of their availability in urban areas. Urban biomass offers advantages in both collection and transportation since, at least in industrialized countries, collection systems for sewage sludge and MSW have already been developed. Sewer networks are mostly connected to centralized wastewater treatment plants (Andersson et al., 2016; Strande et al., 2014), while MSW is collected and transported by specialized vehicles (United Nations Environment Programme, 2005).

In Japan, MSW is typically incinerated, whereas sewage sludge is often anaerobically digested and incinerated in order to reduce volume, as Japan is constrained by limited land availability for landfill sites. Although the incineration process makes electricity generation possible using the waste heat from urban biomass, the process emits a large number of toxic substances and greenhouse gases. Because of this, the incineration of urban biomass, in most cases, uses clean exhaust gas technologies and stable combustion technologies in waste water treatment plants (WWTPs) and incineration plants. Over the next few decades, Japan will need to update or replace obsolete WWTPs and incineration plants that were built in the 1980s and 1990s (Ministry of Land, Infrastructure, Transport and Tourism, Japan, 2014; Japan Waste Research Foundation, 2011), since the lifespan of WWTPs is 10–40 years.

## Page 2

(Nakakubo et al., 2012; Lundin et al., 2000) and that of incineration plants is roughly 25–30 years (Jereme et al., 2013). The impending updates and replacements will provide the opportunity to drastically improve the environmental and economic performance of the country's WWTPs and incineration plants.

To efficiently extract useable energy from urban biomass in these plants, two issues arise: (1) in WWTPs, a tremendous amount of heat is required to dry sewage sludge, and (2) in incineration plants, a great deal of exhaust heat from the incineration process remains unused. In fact, the exhaust heat from incineration plants can reach 323,245 TJ/yr (Japan Environment Systems, 2010). To tackle these issues, one promising approach is to integrate WWTPs and incineration plants, based on the premise that the integration would increase the amount of extractable energy from urban biomass. This enables the exhaust heat generated by the incineration plants to be used for drying the sewage sludge in the WWTPs. Some efforts have already been made to evaluate the integration of WWTPs and incineration plants (e.g., Chen et al., 2019; Nakakubo et al., 2017). However, one critical problem is that methodologies for analyzing the impact of integrating WWTPs and incineration plants have not yet been well-formalized. Although much research on the life cycle assessment of WWTPs and incineration plants has been conducted (e.g., Abusoglu et al., 2017), there remain significant challenges arising from (i) the multifaceted nature of sustainability (including economic and environmental aspects), and (ii) the prospect of future uncertainties that may significantly affect the system over the rather long (e.g., 30–40 years) lifespan of the plants involved. As an example of (ii), a decrease in the selling price of electricity generated from urban biomass that is sold to the grid would likely jeopardize the economic sustainability of the system. Additionally, it would appear that no Japanese case studies other than that described in Nakakubo et al. (2017) have been conducted. A further examination of the effect of integrating WWTPs and incineration plants in a Japanese context would, therefore, seem in order.

With the aim of clarifying sustainable conditions for the integration of the two plants, a formalized method to undertake life cycle analysis for urban biomass utilization is proposed, using a procedure that combines scenario storylines and quantitative assessment in complementary roles. The scenario storylines provide the rationale for a better understanding of the system, while quantitative assessment enables detailed analyses of the system from both economic and environmental viewpoints. Through life cycle analysis, critical parameters for the sustainability of the system are investigated. To enable the quantitative assessment, a model that estimates annual economic profit (or loss) and annual carbon dioxide (CO₂) emissions for each plant is formulated. A case study involving the integration of the Harada WWTP and the Toyonaka City-Itami City Clean Land incineration plant is used to demonstrate the proposed method. The integration of these two plants is technologically feasible since the distance between them is only 400 m (see Fig. 1). A variety of data for quantitative assessment is gathered through literature reviews and interviews with experts.

2. Current status of urban biomass utilization

This section describes the current status of urban biomass (i.e., sewage sludge and MSW) utilization and provides a review of the relevant literature.

2.1. Current status of WWTPs and incineration plants

A brief summary of how sewage sludge and MSW are currently processed in WWTPs and incineration plants provides useful background for the discussion that follows.

2.1.1. WWTPs

The management of sewage sludge is an important issue since treatment of sewage sludge leads to various emissions into the atmosphere (Cieslik et al., 2015). The main characteristics of sewage sludge are high moisture content, high organic matter content, degradable and malodorous emissions, finely grained suspended solids, and a colloidal liquid composition (Liu et al., 2015). To remove pollutants from sewage sludge (Cieslik et al., 2015) and improve water quality (e.g., nutrient removal), WWTPs use a number of processes, including thermal processing. Globally, the recycling of sewage sludge has prospered as various technologies for sewage sludge recycling have been developed and implemented. For example, sewage sludge has been used for producing agricultural fertilizers, clinker, cement, and biogas as researchers continue to investigate the environmental effect of such recycling technologies (Liu et al., 2015; Santos et al., 2016). In many cases, the recycling of sewage sludge requires additional cost and energy input relative to conventional processes.

In Japan, the annual amount of sewage sludge processed in WWTPs reached roughly 2.3 million tons in 2012 (Ministry of Land, Infrastructure, Transport and Tourism, Japan, 2015), nearly 1.4 times the amount recorded in 1990. In 2010, CO₂ emissions from WWTPs had risen to a level 1.9 times the 1990 level (Ministry of Land, Infrastructure, Transport and Tourism, Japan, 2014). Since approximately 64% of WWTPs in Japan began operations before 1999, many of them have become outdated and now require updating or replacement. (Ministry of Land, Infrastructure, Transport and Tourism, Japan, 2014). This affords a good opportunity to redesign and reconstruct WWTPs with the aim of reducing energy consumption and CO₂ emissions.

2.1.2. MSW incineration plants

In 2015, the amount of MSW worldwide exceeded 650 million tons (Organization for Economic Co-operation and Development (OECD), 2015), influenced by the levels and patterns of consumption, urbanization, life styles, and national waste management policies. The management of MSW is becoming a major issue in efforts to reduce the associated environmental load.

The amount of MSW produced in OECD countries decreased from 54.8 million tons in 2000 to 44.8 million tons in 2013 (OECD,

## Page 3

2015), largely due to efforts such as recycling. In 2013, 78% of Japan's MSW was disposed of by incineration, a much higher percentage than in other developed countries (OECD, 2015). The remainder of Japan's MSW was recycled (20%), composted (1%), or put directly into landfills (1%). The incineration treatment process produces substantial volume reduction and allows for a certain amount of energy recovery from exhaust heat using steam turbines. However, the process also produces toxic substances and emits greenhouse gases (e.g., CO₂, SO₂, NOₓ, and dioxins). Despite these drawbacks, there appears to be great potential for further energy recovery in incineration plants, as a huge amount of the exhaust heat generated by incineration currently goes unused.

2.2. Literature review

Much renewable energy utilization research has been done from a techno-economic point of view. Esen et al. (2006) presented a detailed cost analysis of a ground source heat pump relative to other fuels such as oil and natural gas. Esen et al. (2007) conducted a techno-economic comparison of a ground-coupled heat pump and an air-coupled heat pump used for space cooling. Esen et al. (2013) experimentally evaluated greenhouse heating methods using renewable energy, comparing a ground source heat pump, biogas, and a solar energy system.

With respect to urban biomass, a number of studies have been conducted to analyze WWTPs and incineration plants from an environmental viewpoint. Focusing on WWTPs, Zang et al. (2015) conducted a life cycle assessment (LCA) for WWTPs that use biological technologies. Xu et al. (2014) showed that a sewage sludge treatment scenario with anaerobic digestion, dewatering, and incineration technologies was the most environmentally and economically suitable method to treat sewage sludge because of its energy recovery capacity. Abuşoğlu et al. (2017) compared a sewage sludge incineration plant and a cement factory, showing that the sewage sludge incineration scenario based on a fluidized bed combustor has better environmental performance in most of the impact categories. Liu et al. (2015) examined the environmental effect when sewage sludge is recycled into an alternative raw material, such as a clinker. Lin et al. (2006) investigated the properties of water permeable bricks produced by water treatment plant sludge and MSW incinerator bottom ash in terms of compressive strength, permeability, and water absorption rate. Tomei et al. (2016) provided an economic and environmental evaluation of alternative sewage sludge treatment processes, including digestion and dehydration. Garrido-Baseras et al. (2015) assessed the global warming potential and the annual cash flow for five alternative configurations for sludge treatment (mesophilic and termophilic anaerobic digestion plus composting, incineration, gasification, and supercritical water oxidation). The effect of integrating multiple WWTPs has also been examined (Morera et al., 2015). For example, Piao et al. (2016) showed that the simple integration of sludge treatment by combining two sludge treatment lines resulted in a 6.1% reduction in the sludge handling cost.

Incineration plants have likewise received a good deal of attention from researchers. For example, Giusti (2009) evaluated the direct and indirect impact of MSW management activities on health. Xin-gang et al. (2016) conducted economic analyses of MSW management strategies for existing incineration plants. Dong et al. (2018) compared four operating plants (i.e., plants using incineration, pyrolysis, gasification, and gasification/melting), through which it was revealed that incineration is superior to pyrolysis and gasification/melting at present due to the effectiveness of modern flue gas cleaning, use of a combined heat and power (CHP) cycle, and ash recycling. Lombardelli et al. (2017) conducted a life cycle assessment of a treatment process separates MSW into refused derived fuel and organic fraction MSW. Existing problems in MSW management has analyzed and improvements in the current systems have been suggested in cases involving China (Zhang et al., 2010) and Malaysia (Fazeli et al., 2016). There are also several studies that have investigated waste-to-energy technology available for MSW (Menikpura et al., 2016). For example, energy recovery from MSW by dedicated waste-to-energy plants generating electricity has been assessed in terms of mass and energy balances (Consonni et al., 2005a) and emissions and costs (Consonni et al., 2005b). Martinez-Sanchez et al. (2016) applied a bottom-up method to determine marginal costs for two existing waste-to-energy facilities—a combined heat and power system and a power generation system. Tabata and Tsai (2016) examined current heat and electricity production in Japanese incineration plants and discussed the challenges of promoting heat utilization.

2.3. Problem statement

The research question in this paper is straightforward: How would the integration of WWTPs and incineration plants contribute to increasing the energy-efficiency of the system as a whole? As described in Section 2.2, much progress has been made in evaluating the environmental and economic impact of sewage sludge processes in WWTPs and MSW processes in incineration plants. To date, however, only limited research has been focused on the effect of integrating WWTPs and incineration plants. For example, Nakakubo et al. (2012) assessed biomass utilization scenarios from both an economic and environmental point of view. In these scenarios, food waste is processed in a WWTP, while pruned branches are used as a heat source to dry the sludge. Bianchini et al. (2015) evaluated the effect of integrating a WWTP and an incineration plant from an environmental perspective, focusing on energy and mass balance.

Despite these pioneering studies, there are still few methods available to answer the research question posed above. The problem has several important elements:

- There has been little research analyzing both environmental and economic impacts (except for such studies as Tomei et al. (2016)); most research involving life cycle assessments for WWTPs and incineration plants is focused on the environmental aspect.
- Given the extended lifespan of plants, future uncertainties can seriously affect environmental and economic sustainability. However, most previous research has focused on the current state of WWTPs and incineration plants, resulting in a lack of understanding of what factors may be most critical to future sustainability.
- A procedure to analyze the above two items has not yet been formalized. Hence, it is not an easy task to conduct a case study or to perform comparative analyses of multiple cases.

To add to the challenge, data on the integration of the two plant types featured here is extremely limited. Although a Japanese case study was conducted by Nakakubo et al. (2017), data availability is still problematic for any researcher attempting to produce an in-depth analysis of the integration of WWTPs and incineration plants.

3. Method for life cycle analysis of WWTPs and incineration plants

A method for undertaking life cycle analysis targeting WWTPs and incineration plants is proposed below. For nomenclature, please refer to Table A1.

## Page 4

3.1. Approach

To address the three problems described in Section 2.3, a method for conducting a life cycle analysis of urban biomass utilization is proposed. The aim is to clarify sustainable conditions by comparing multiple scenarios from both an economic and environmental perspective. To promote a proper scientific understanding among the various stakeholders, the proposed method combines scenario storylines and quantitative assessment, an approach commonly used to address complex sustainability issues (Alcamo, 2001; Kishita et al., 2016a). The scenario storylines provide narrative descriptions of how urban biomass is processed, while the quantitative assessments evaluate the economic and environmental aspects of a particular scenario throughout the system's life cycle, from inputting urban biomass into a plant to end-of-life (e.g., landfill). Each scenario is modeled as a descriptive scenario storyline coupled with a sequence of processes describing how urban biomass (i.e., MSW and sewage sludge) is converted to secondary energy (i.e., electricity and heat). For the economic and environmental assessments, annual economic profit (or loss) and annual \(CO_2\) emissions are used as the evaluation indicators. For a better understanding of potential influences due to future uncertainties, key drivers are extracted as parameters of higher sensitivity when various scenario assumptions or parameters are changed.

Based on the authors' previous work (Kishita et al., 2017) and relevant literature (Yi et al., 2018), the procedure for life cycle analysis is formalized in six steps, as presented in Fig. 2. Details of each step are explained below.

3.2. Evaluating annual economic profit

Following the methodology of cost estimation models that have been previously proposed for biomass utilization (Chen et al., 2019; McPhail et al., 2014; Kishita et al., 2017), total cost can be generally decomposed into fixed cost (e.g., initial investment) and variable cost (e.g., operation cost and utility cost). Based on the ideas of these earlier models, the annual cost of each plant consists of (a) construction cost (Cc), (b) maintenance cost (Cm), (c) electricity cost (Ce), (d) electricity sales (Se) and (e) disposal cost (Cd). Here, Cc and Cm are fixed costs that are independent of the amount of urban biomass, whereas the other three cost components (Ce, Se and Cd) are variable costs or sales that increase in proportion to the amount of urban biomass processed. Note that the plant demolition process was ignored since the \(CO_2\) emissions in the demolition process are minor (approximately 1%–2%) according to previous LCA studies (Cho and Chae, 2016; Gong and Song, 2015)). The annual economic profit of the plants of interest (\(C_{total}\)) is calculated according to the following equation:

\[
C_{total} = \sum_i (C_c + C_m + C_e - S_e + C_d) \tag{1}
\]

where \(i\) indicates whether the plant is a WWTP or an incineration plant.

The terms on the right side of Eq. (1) are defined as follows:

3.2.1. Construction cost

The annual construction cost of plant \(i\) (\(C_{ci}\)) is calculated by summing the annual construction cost of the constituent facilities (Kishita et al., 2017):

\[
C_{ci} = \sum_{j \in i} I_j / t_j \tag{2}
\]

where \(I_j\) [USD] and \(t_j\) [yr] represent the construction cost and the lifespan of facility \(j\), respectively. Note that in Eq. (2), \(j\) is the set of facilities that constitute plant \(i\), and the value of \(I_j\) is based on empirical data obtained through interviews with experts.

3.2.2. Maintenance cost

Maintenance cost stems from maintaining and repairing facilities. Based on empirical studies (Menikpura et al., 2016; Kimuro et al., 2011; Kogita and Masuda, 2010), the annual maintenance cost of plant \(i\) (\(C_{mi}\)) is calculated in proportion to the construction cost as follows:

\[
C_{mi} = \alpha_i \times C_c \tag{3}
\]

where \(\alpha_i\) is a coefficient that is determined on an empirical basis.

3.2.3. Electricity cost

The annual electricity cost to operate plant \(i\) (\(C_{ei}\)) is calculated by

Fig. 2. Six steps in life cycle analysis procedure
(1) Problem setting: The purpose of the life cycle analysis is clearly defined and the spatial and temporal boundaries are firmly set.
(2) Scenario description: Multiple scenario storylines are developed to examine different future situations in a descriptive manner, where both technological and social changes are assumed. In each scenario, a process network of urban biomass utilization is constructed for quantitative assessment in a way that is consistent with the associated storyline.
(3) Data gathering: For quantitative evaluation, data is gathered from various sources, primarily from an extensive literature review and a series of interviews with experts and stakeholders.
(4) Scenario evaluation: The scenarios described in Step (2) are evaluated in terms of economic profit and \(CO_2\) emissions. By drawing on the modeling concept developed by the authors (Kishita et al., 2017), a process network for each scenario is modeled as a combination of several types of facilities (e.g., drying machine and incinerator). The input-output relationship shown in Fig. 3 is applied to each facility. Details of the annual economic profit (or loss) and \(CO_2\) emissions calculations are described in Sections 3.2 and 3.3, respectively. Results are likely to differ depending on the amount of urban biomass processed in the plants. Note that the heat balance throughout the process network must be maintained; that is, the heat budget within the system must be conserved. The Sankey diagrams used for this purpose are described in Appendix 3.
(5) Sensitivity/boundary analysis: To extract key drivers and conditions for sustainable urban biomass utilization by taking into account future uncertainties, a sensitivity analysis and boundary analysis are conducted by changing the parameters in each scenario.
(6) Interpretation: Based on a comparative analysis of the described scenarios, the implications for sustainable biomass utilization are investigated with the aim of supporting decision making. Until the analysis is complete, Steps (2)–(6) are performed iteratively, as depicted in Fig. 2.
(updated from Kishita et al., 2017).

## Page 5

multiplying the annual amount of electricity consumption from power grids \((E_i)\) [kWh/yr] by the price of a unit of electricity purchased by plant \(i\) \((P_{Cei})\) [USD/kWh]:

\[
Ce_i = P_{Cei} \times E_i \tag{4}
\]

3.2.4. Electricity sales

Annual electricity sales \((Se_i)\) are calculated by multiplying the amount of annual electricity sold to power grids from plant \(i\) [kWh/yr] by the selling price of a unit amount of electricity \(P_{Sei}\) [USD/kWh]:

\[
Se_i = P_{Sei} \times u_k^i \times H_{lk} \times \eta_i \times r_i \tag{5}
\]

where \(u_k^i\) is the annual amount of urban biomass \(k\) that is processed in plant \(i\) [kg]; \(H_{lk}\) is the lower heating value of urban biomass \(k\) [kJ/kg]; \(\eta_i\) is the power generation efficiency in plant \(i\); and \(r_i\) is the ratio of the annual amount of electricity sold to the annual amount of electricity generation in plant \(i\). The \(H_{lk}\) value of urban biomass \(k\) is calculated using Dulong's formula (Annamalai and Puri, 2006):

\[
H_{lk} = H_{lk} - 2.44(8.94h + w) = H_{0lk} (1 - w) - 2.44(8.94h + w) \\
= (H_{0lk} - 2.44 \times 8.94h) - (H_{0lk} + 2.44)w \tag{6}
\]

where \(H_{lk}\) is the higher heating value of urban biomass \(k\) [kJ/kg]; \(h\) is the mass fraction of hydrogen [g/g]; \(w\) is the moisture content [g/g]; and \(H_{0lk}\) is the anhydrous higher heating value [kJ/kg]. The lower heating value is proportional to the moisture content since \(H_{0lk}\) and \(h\) are constant in accordance with the chemical composition of urban biomass. In other words, the lower heating value \((H_{lk})\) of urban biomass \(k\) can be expressed as a linear function of moisture content.

3.2.5. Disposal cost

Disposal cost is the cost accrued to landfill ash produced by WWTPs and incineration plants. The assumption here is that the ash is transported from the plant to a final landfill site. The annual disposal cost of ash at plant \(i\) \((Cd_i)\) is calculated by multiplying the annual amount of ash generated by plant \(i\) [ton/yr] by the unit cost to transport and deposit the ash [USD/ton]:

\[
Cd_i = (D + L) \times \left( u_k^i \times a_k \right) \tag{7}
\]

where \(D\) and \(L\) are the transportation cost and landfill cost of ash per unit weight, respectively, and \(a_k\) is the ash content in urban biomass \(k\) [g/g].

3.3. Evaluating \(CO_2\) emissions

As with the cost estimation model in Section 3.2, the total \(CO_2\) emissions are divided into fixed and variable \(CO_2\) emissions according to the amount of urban biomass (Kishita et al., 2017). In addition, the effect of energy recovery from urban biomass can be evaluated by subtracting the amount of \(CO_2\) emissions avoided as a result of using urban biomass to generate electricity (Iqbal et al., 2019). Accordingly, the annual \(CO_2\) emissions of plant \(i\) are calculated based on four items: (a) direct emissions from urban biomass \((Ed_i)\), (b) electricity consumption \((Ep_i)\), (c) electricity generation \((Eg_i)\) and (d) construction \((Ec_i)\). The formula to calculate the annual \(CO_2\) emissions \((E_{total})\) [kt-CO\(_2\)/yr] is given as:

\[
E_{total} = \sum_i (Ec_i + Ed_i + Ep_i - Eg_i) \tag{8}
\]

where \(Ec_i\) is a fixed \(CO_2\) emission that is not affected by the amount of urban biomass. The other three terms \((Ed_i, Ep_i, Eg_i)\) are variable \(CO_2\) emissions that change depending on the amount of urban biomass. The terms on the right side of Eq. (8) are defined as follows:

3.3.1. Direct emissions from urban biomass

It is hypothesized that all carbons included in sewage sludge and MSW become \(CO_2\) through the incineration process. Therefore, the value of annual direct \(CO_2\) emissions from urban biomass in plant \(i\) \((Ed_i)\) is calculated as:

\[
Ed_i = \left( u_k^i \times x_k \right) \times M_{CO_2} / M_c \tag{9}
\]

where \(x_k\) is the carbon content of urban biomass \(k\) [g/g], and \(M_{CO_2}\) and \(M_c\) are, respectively, the molecular weight of carbon (C) and \(CO_2\) (\(M_{CO_2} = 44\) and \(M_c = 12\)).

3.3.2. Electricity supply from power grids

The annual amount of \(CO_2\) emissions due to power purchase in

## Page 6

plant \(i\) (\(Ep_i\)) is calculated by multiplying the amount of electricity supply from power grids to plant \(i\) (\(E_i\) [kWh/yr]) by the CO\(_2\) emissions factor for grid electricity generation (\(EMe\) [kg-CO\(_2\)/kWh]):

\[
Ep_i = EMe \times E_i \tag{10}
\]

3.3.3. Electricity generation

The annual CO\(_2\) reduction due to electricity generation in plant \(i\) (\(Eg_i\)) is calculated by multiplying annual electricity generation (kWh/yr) in plant \(i\) by the CO\(_2\) emissions factor for grid electricity generation (kg-CO\(_2\)/kWh) in the plant:

\[
Eg_i = EMe \times \left( u_k^i \times Hl_k \times \eta_i \right) \tag{11}
\]

3.3.4. Construction

The CO\(_2\) emissions from construction (\(Ec_i\)) refer to the annual amount of CO\(_2\) emissions when a new WWTP or incineration plant is constructed. The annual CO\(_2\) emissions for constructing plant \(i\) is calculated as follows:

\[
Ec_i = \sum_{l \in I} m_l \times n_l / T_i \tag{12}
\]

where \(m_l\) is the amount of material \(l\) for constructing plant \(i\); \(n_l\) is the CO\(_2\) emission factor for manufacturing material \(l\); and \(T_i\) means the lifespan of plant \(i\).

4. Case study: assessment of integrating a WWTP and an incineration plant in Japan

This section presents a life cycle analysis for a WWTP and incineration plant currently operating in the Kansai area of Japan. The results obtained through implementing the formal procedure outlined in Fig. 2 are described below.

4.1. Problem setting

To test the study's primary hypothesis, economic and environmental assessments of the integration of the Harada WWTP and the Toyonaka City-Itami City Clean Land incineration plant were conducted for the two scenarios described above, the status quo or baseline scenario (hereinafter, Scenario (A)), and the integration scenario (hereinafter, Scenario (B)). Details are provided in Section 4.2. The Harada WWTP (Osaka prefecture) and Clean Land (Hyogo prefecture) are located close to one another in adjacent prefectures; the distance between them is approximately 400 m (see Fig. 1). In all, 770,300 residents live in the Harada WWTP service area; Clean Land serves a population of 591,642 residents. Harada WWTP processes an average of 29,500 cubic meters of waste water per day, while Clean Land treats 487 tons of MSW daily. The respective higher heating values for the two plants are equivalent to 39,824 GJ/d (Harada WWTP, 2015) and 5330 GJ/d (Toyonaka City-Itami City Clean Land, 2012).

The period of analysis in this study was set at 30 years, based on the typical 10-to-40-year lifespan of WWTPs (Nakakubo et al., 2012; Lundin et al., 2000) and the 25-to-30-year lifespan of incineration plants (Jereme et al., 2013). It was assumed that each facility is updated or replaced at the end of its lifecycle without prolonging its lifespan. For the sake of simplicity, in both Scenarios (A) and (B), it was assumed that social situations (e.g., population size, the annual amount of sewage sludge, and the annual amount of MSW) remains unchanged over the simulated 30-year period.

4.2. Descriptions of the assumed scenarios

In Scenario (A), the WWTP and the incineration plant dispose of sewage sludge and MSW separately. The current process flows (i.e., material and energy flows) of Harada WWTP and Clean Land are illustrated in Fig. 4 and Fig. 5, respectively. In Fig. 4, the reactor is used for precipitating organic components by adding chemicals. The current process flow of Harada WWTP includes dehydration, drying, digestion, incineration and power generation. On the other hand, Clean Land incinerates MSW to reduce its volume. In the WWTP, electricity is generated using a gas engine fueled by digestion gas. In Clean Land, a good deal of waste heat remains unused, although some of it is used for power generation by means of a steam turbine.

In Scenario (B), it was assumed that exhaust heat from the incineration plant is used to dry sewage sludge in the WWTP. The material and energy flows in Scenario (B) are illustrated in Fig. 6. The WWTP is not equipped with digestion facilities nor incinerators, as shown in Fig. 6, because sewage sludge is incinerated in Clean Land rather than being subjected to a digesting process. The reason for eliminating digestion facilities from the WWTP is that incinerators in Clean Land may play essentially the same volume reduction role as digestion facilities. Electricity is generated by the steam turbine of Clean Land using heat from the co-combustion of sewage sludge and MSW.

It should be noted that incinerating sewage sludge in Clean Land is difficult since, according to an interview with stakeholders, the moisture content of sewage sludge after the dehydration process reaches 80%. In order to burn sewage sludge in incinerators without supplemental fuel, its moisture content must be reduced to 70% or below. Therefore, in Scenario (B), the installation of a drying screw feeder for transporting sewage sludge from the Harada WWTP to Clean Land was assumed. The screw feeder dries the sewage sludge using exhaust heat from the incineration plant, by which the moisture content of the sewage sludge decreases from 80% to 50% (see Fig. 6).

In both scenarios, the processing amounts are fixed: 29,500 m\(^3\)/d in the Harada WWTP and 487 t/d in Clean Land. In Scenario (A), the capacity of the incinerators in Clean Land was assumed to be 525 t/d (= 175 t/d × 3 incinerators). In Scenario (B), in order to deal with both sewage sludge and MSW, an expansion of the capacity of the incinerators in Clean Land to 588 t/d (= 196 t/d × 3 incinerators) was assumed. The capacity is configured in proportion to the disposal amount of urban biomass.

4.3. Collected data

To calculate annual costs and CO\(_2\) emissions in each of the scenarios, a substantial amount of data based on interviews with professionals at the Harada WWTP and Clean Land was collected, in addition to data resulting from an extensive literature review. A portion of the collected data on the Harada WWTP and Clean Land is summarized in Table A2. As mentioned in Section 4.2., the capacity of the incinerators differs between Scenario (A) (525 t/d) and Scenario (B) (588 t/d). Note that the energy flow for Scenarios (A) and (B) are described in Figure A1 and A2, respectively.

4.3.1. Calculating the lower heating value of sewage sludge

Data for the chemical composition of sewage sludge after the digestion process was used to evaluate Scenario (A) and was based on an interview with professionals at the Harada WWTP. On the other hand, since Scenario (B) assumes that the sewage sludge is not digested, data for sewage sludge before the digestion process

## Page 7

was needed. In this case, the data came from a literature review that produced original data from the Netherlands (Energy Research Centre of the Netherlands, 2016). By applying both the average values of anhydrous higher heating value ( \(Hh_{k0}\) ) and the mass fraction of hydrogen ( \(h\) ) from the Netherlands data in Eq. (6), the lower heating value of sewage sludge in a certain water content ( \(w\) ) was obtained as shown in Eq. (13):

\[
H_{1,ss} = -16.24w + 13.05 \tag{13}
\]

4.3.2. Calculating the construction costs of facilities with different capacities

The construction cost of incinerators in Scenario (B) is different from that in Scenario (A) because of the difference in their capacities (i.e., 525 t/d in Scenario (A) and 596 t/d in Scenario (B)). Referring to Ministry of the Environment, Japan (2006) guidelines, the construction cost of Clean Land in Scenario (B) was calculated as follows:

\[
Q_B = Q_A \times (S_B / S_A)^{0.6} \tag{14}
\]

where \(Q_A\) and \(Q_B\) indicate the construction costs of facilities A and B, and \(S_A\) and \(S_B\) are the capacities of facilities A and B. Eq. (14) is an empirical formula based on Ministry of the Environment, Japan (2006).

4.3.3. Calculating the construction \(CO_2\) emissions of the Harada WWTP

According to Tsurumaki et al. (1996), the \(CO_2\) emissions attributable to the construction of a WWTP account for 14% of the plant's total \(CO_2\) emissions. Due to lack of data on construction materials, the amount of \(CO_2\) emissions associated with the construction of the Harada WWTP was calculated based on the figure reported by Tsurumaki et al. (1996). The construction-related \(CO_2\) emissions for the Harada WWTP were allocated to each facility in proportion to the construction cost of the facility.

## Page 8

4.3.4. Calculating the construction \(CO_2\) emissions of Clean Land

\(CO_2\) emissions from the construction of Clean Land were calculated based on the materials used in the construction. The amount of construction material per unit rating feed rate was calculated taking into account the study of Thakur et al. (2014). Table A3 shows the data used for the calculation.

4.4. Evaluation results

4.4.1. Economic profit

Fig. 7 shows the components of annual economic profit (sales and costs) for Scenarios (A) and (B). (Here, (W) indicates the Harada WWTP and (I) indicates Clean Land.) As can be seen in the figure, annual profit (sales minus cost) in both cases is negative. For Scenario (A), the deficit is 41.8 million USD/yr; for Scenario (B), it is -27.2 million USD/yr. In percentage terms, the Scenario (B) deficit is fully 35% lower than the deficit in Scenario (A), due almost entirely to the reduced costs of building and operating the integrated system. In Scenario (A), the total annual cost is 47.2 million USD/yr, with annual electricity sales of 5.4 million USD/yr. By comparison, the annual cost in Scenario (B) is 32.6 million USD, with annual electricity sales of 5.5 million USD. Thus, the cost difference between Scenarios (A) and (B) is approximately 14.6 million USD/yr. Clearly, the integration of the two plants produces a significant cost reduction, which is due mainly to the elimination of the digestion facilities and incinerators in the Harada WWTP.

The Harada WWTP's construction cost accounts for the highest percentage (37%) of total annual costs in Scenario (A); second highest is maintenance cost (30%). In this scenario, the cost of constructing digestion tanks and the associated maintenance cost accounts for 20% of the total annual costs. As for the cost structure in Scenario (B), the construction cost of Clean Land accounts for the highest percentage (29%); second highest is the maintenance cost of Clean Land (18%).

4.4.2. \(CO_2\) emissions

Fig. 8 shows the annual \(CO_2\) emissions in Scenarios (A) and (B) as 186 kt/yr and 184 kt/yr, respectively. The difference between the \(CO_2\) emissions in Scenarios (A) and (B) is minor, i.e., 2 kt/yr or 1% (= 2/186 × 100). This near equivalence results from the fact that the \(CO_2\) reduction due to the elimination of a digestion tank and a fluidized incinerator in the Harada WWTP is almost perfectly offset by the \(CO_2\) increase due to the expanded capacity of incinerators in Clean Land.

Sewage sludge and MSW account for most of the total \(CO_2\) emissions (approximately 80%). In Scenario (A), the annual \(CO_2\) emissions are 237 kt/yr; the annual \(CO_2\) reductions due to electricity sales are 48 kt/yr. In Scenario (B), the annual \(CO_2\) emissions are 234 kt/yr, and annual \(CO_2\) reductions are 50 kt/yr. The \(CO_2\) emissions from incinerating MSW account for 69% of the total \(CO_2\) emissions in Scenario (A) and 70% in Scenario (B). In both scenarios,

## Page 9

amount of sewage sludge. In contrast, the moisture content of sewage sludge and the \( \text{CO}_2 \) emission factor for grid electricity generation are less dominant influences since sales of electricity generated by the heating value of sewage sludge are minor compared with MSW.

4.6. Boundary analysis

Based on the sensitivity analysis results (see Table 1), key drivers both for profit and \( \text{CO}_2 \) emissions include the disposal amount of MSW and power generation efficiency. Focusing on these two key drivers, a boundary analysis was conducted to further investigate the influence of future uncertainties on the economic and environmental aspects of the two scenarios. Figs. 9 and 10 show the economic results when the fractions of disposal amount of MSW and power generation efficiency in the incineration plant for both Scenarios (A) and (B) are varied from 0 to 200%, respectively. Note that, in the figures, a factor of 100% means the original values assumed in Scenarios (A) and (B). The results reveal that, regardless of the values of these two parameters, Scenario (B) is always more profitable (that is, it produces a smaller deficit) than Scenario (A).

Fig. 11 shows the impact on \( \text{CO}_2 \) emissions of future uncertainties regarding power generation efficiency and the disposal amount of MSW. The black solid line indicates the marginal condition of \( \text{CO}_2 \) emissions between Scenario (A) and (B); i.e., the \( \text{CO}_2 \) emissions for the two scenarios are the same. This result denotes that an increase in \( \text{CO}_2 \) emissions responding to an increase in the disposal amount of MSW can be compensated for by an increase in the power generation efficiency of the steam-power generation.

4.5. Sensitivity analysis

A sensitivity analysis of integration Scenario (B) was conducted to identify key drivers that critically affect the environmental and economic assessment. Table 1 shows the sensitivity of nine selected parameters, all of which appear to have a relatively large impact on either annual costs or annual \( \text{CO}_2 \) emissions. Here, sensitivity refers to the difference in annual costs and annual \( \text{CO}_2 \) emissions due to a 5% and 30% increase in each parameter in Scenario (B) divided by the annual costs and annual \( \text{CO}_2 \) emissions in the scenario. Note that parameter No. 10 is influenced by the energy source used for electricity generation.

In terms of annual costs, the most influential parameters are the purchase price of electricity from power grids, the disposal amount of sewage sludge, the power generation efficiency and the selling price of electricity to power grids. The moisture content of sewage sludge and pipeline cost are noticeably less dominant. In terms of \( \text{CO}_2 \) emissions, the most influential parameters are the disposal amount of MSW, the power generation efficiency and the disposal amount of MSW.

Table 1
Sensitivity analysis results for Scenario (B) showing the dominant parameters for profit and \( \text{CO}_2 \) emissions.

| No. | Parameter | Value | Unit | Sensitivity to a 5% increase in the parameter (%) | Sensitivity to a 30% increase in the parameter (%) | Sensitivity to a 5% increase in the parameter (%) |
|-----|-----------|-------|------|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------|
|     |           |       |      | Profit | \( \text{CO}_2 \) emission | Profit | \( \text{CO}_2 \) emission |
| 1. | Disposal amount of sewage sludge (\( u_k \)) | 29,500 | m\(^3\)/d | 0.97 | 0.90 | 5.79 | 5.42 |
| 2. | Disposal amount of MSW: (\( u_k \)) | 487 | t/d | -0.42 | 4.04 | -2.55 | 24.2 |
| 3. | Moisture content of sewage sludge (w) | 50 | % | 0.04 | 0.16 | 0.36 | 1.19 |
| 4. | Ash content of MSW (\( a_i \)) | 14.89 | % | 0.50 | 0.00 | 2.98 | 0.00 |
| 5. | Pipeline cost (\( l_j / t_j \)) | 117,699 | USD/yr | 0.03 | 0.00 | 0.21 | 0.00 |
| 6. | Drying machine cost (\( l_j / t_j \)) | 358,033 | USD/yr | 0.17 | 0.00 | 1.03 | 0.00 |
| 7. | Power generation efficiency (\( \eta_i \)) | 22.4 | % | -1.01 | -1.59 | -6.05 | -9.53 |
| 8. | Price of electricity sold to power grids (\( P_{SEI} \)) | 0.148 | USD/kWh | -1.01 | 0.00 | -6.05 | 0.00 |
| 9. | Price of electricity purchased from power grids (\( P_{CEI} \)) | 0.118 | USD/kWh | 0.99 | 0.00 | 5.92 | 0.00 |
| 10. | \( \text{CO}_2 \) emission factor for grid electricity generation (EMe) | 0.514 | kg-\( \text{CO}_2 \) /kWh | 0.00 | 0.12 | 0.00 | 0.71 |

## Page 10

proposed method has two important and distinctive characteristics: First, through a comparative analysis of scenarios and a sensitivity/boundary analysis of each scenario, analysts are able to effectively assess the impact of future uncertainties on economic and environmental estimates. This enables the extraction of key drivers (e.g., disposal amount of MSW and power generation efficiency in the case study presented here) that can provide early warning signals in an evaluation of which scenario seems more sustainable in the future. Boundary analysis results as shown in Fig. 9 through Fig. 11 are helpful in conducting “stress tests” of the integration scenario due to future uncertainties. With a deeper understanding, analysis, assessment, and revision of urban biomass utilization, the iterative cycles of the procedure can lead to a superior integration scenario, one that is more sustainable and robust against future uncertainties than the baseline scenario.

Second, the proposed method posits a scenario-and-simulation approach (Alcamo, 2001), which differentiates it from most of the existing LCA studies that are essentially quantitative in nature. Scenario storylines such as those described in Section 4.2 provide the rationale for quantitative assessment in a way that allows stakeholders to understand the assumptions of each scenario. For example, the integration scenario in Section 4.2 assumed the use of a drying screw feeder to dry sewage sludge using exhaust heat as one solution to integrating the two plants. An alternative solution would be to use trucks to move the sewage sludge from the WWTP to the incineration plant, as suggested by Nakakubo et al. (2017). In this way, the clarification of key scenario assumptions provided in a narrative format offers the opportunity to generate alternative scenarios based on a mutual understanding among the various stakeholders. Theoretically, it is also possible to incorporate temporal changes (e.g., changes in population size, governmental policies, and the amount of MSW from 2019 to 2050) into scenario storylines. One way to achieve this is to combine the proposed method with a formal scenario analysis method (Kishita et al., 2016b). This would be especially helpful for longer-term decision making and should be addressed in future research.

5.2. Practical implications for sustainable conditions

The case study presented here has significant implications for sustainable urban biomass utilization through the integration of two plants.

5.2.1. Breakdown of the assessment results

The results of the case study revealed that the integration of the Harada WWTP and Clean Land reduced annual costs and CO\(_2\) emissions. Regarding the impact of the integration on each plant, the cost of Clean Land in Scenario (B) was slightly increased from that in Scenario (A) (11% increase, see Fig. 7), whereas the cost of the Harada WWTP was drastically decreased (49% decrease, see Fig. 7). In Scenario (B), it was assumed that the Harada WWTP and Clean Land were integrated by means of a pipeline that allowed the sewage sludge of the Harada WWTP to be dried by the exhaust heat supplied by Clean Land.

Table 2 shows the detailed profit and CO\(_2\) emissions changes for the facilities that were either removed or newly developed in accordance with the integration of the Harada WWTP and Clean Land. These changes include the influences of construction, operation, and maintenance. The removal of the digestion and incineration facilities in Harada WWTP contributed to a large cost reduction and some CO\(_2\) reduction. On the other hand, the cost increase and the increase in CO\(_2\) emissions associated with the development of incinerators in Clean Land and the pipeline connecting Harada WWTP and Clean Land were much smaller than the cost reduction and CO\(_2\) reduction resulting from the eliminated

## Page 11

facilities. It should be noted that the \( \text{CO}_2 \) emissions resulting from the construction of the pipeline were not considered due to data limitations.

5.2.2. Sustainable conditions for integration
In responding to the research question in Section 2.3, sustainable conditions for integrating the two plants were examined. Based on the results described in Sections 4.4 to 4.6, the integration would be beneficial in terms of both economic profit and \( \text{CO}_2 \) emissions. Results show that the key drivers include the disposal amount of MSW and power generation efficiency, whereas moisture content is a relatively minor factor in determining both the economic profit and \( \text{CO}_2 \) emissions associated with urban biomass utilization (see Table 1).

The integration scenario is effective in reducing the economic deficit of the baseline scenario in the Japanese context, even when future uncertainties are considered (see Figs. 9 and 10). However, it should be noted that the estimated cost to install and maintain a pipeline and a drying screw feeder (see Table 2) may not be especially accurate since little data on the corresponding technologies appears to be available. Furthermore, the technological feasibility of integrating the two plants needs to be investigated. In contrast to its substantial effect on economic profit, Fig. 8 shows that integration does not make a significant contribution to energy savings and energy production. Moreover, according to Fig. 11, the \( \text{CO}_2 \) emissions in the integration scenario can be either greater than or less than emissions in the baseline scenario depending on which future uncertainties develop. Uncertainties regarding the amount of MSW that is likely to be processed at incineration plants in the future are especially relevant, including the pace of Japan's population decrease, the possible decrease in the number of incineration plants in a region due to demolition, etc. In the case of an increased amount of MSW, the integration scenario tends to emit more \( \text{CO}_2 \) than the baseline scenario, as illustrated by Fig. 11. Here, to further reduce \( \text{CO}_2 \) emissions in the integration scenario and ensure a lower level than in the baseline scenario, more effort needs to be made to improve power generation efficiency.

5.2.3. Practical barriers to integration
The integration of WWTPs and incineration plants is generally constrained by the distance between the two facilities, which means that the integration of plants becomes a realistic option only in limited situations (for example, when new WWTPs and incineration plants are constructed or when existing plants are relocated). It should be noted that there are several options available to integrate two such plants, including the use of a pipeline and screw feeder (as assumed in the case study presented here) or trucks for transport (Nakakubo et al., 2017).

Based on the case study results, in order to assess the feasibility of integrating the two types of plants, at least two conditions need to be met: It must be possible that heat supply and heat demand be collateral, and the cost of laying pipeline between the two plants is recoverable through the economic advantage resulting from the integration. Developing an appropriate quantitative evaluation procedure should be a part of future work.

To realize a more effective integration of the two plants, it is important to promote the usage of waste heat. In Fig. 6 and Appendix 3, when 6.7% of the exhaust heat from the incineration plant is utilized, it is possible to decrease the moisture content of the sewage sludge in Harada WWTP from 80% to 50%. However, this results in combustion instability due to the uneven heating value of MSW. Therefore, from a technological viewpoint, one challenge to be addressed is to develop a technology that makes it possible to dry sewage sludge by recovering exhaust heat with lower temperatures. For example, some researchers have attempted to apply thermoelectric generators to waste heat since thermoelectric generators are potentially available for recovering energy whose temperatures are relatively low (Kishita et al., 2016b).

5.3. Verification of results
The case study results presented here can be assessed by comparing the results with existing studies. In so doing, measures to improve the accuracy of results can be identified as a target for further study.

5.3.1. Comparative analysis with existing studies
Because there are few case studies available that focus on the integration of plants in urban biomass utilization, the data collected through this case study is useful as reference data for future research. A comparison of the case study results presented in Section 4.4 and those of two relevant case studies in the literature (Chen et al., 2019; Nakakubo et al., 2017) can be used to check the validity of the results reported here.

Chen et al. (2019) carried out a study in China in which four different cases were considered, including the following two: Case (1), involving the separate incineration of MSW and sewage sludge; and Case (2), in which the treatment of MSW and sewage sludge was integrated. When governmental subsidies and revenues from heat sales are ignored in order to allow for a fair comparison, both cases in the Chen study showed a net deficit (186 CNY/d in Case (1) and 15 CNY/d in Case (2), representing a 92% difference). The significance here is that in both the Chen study and the current study, the integrated approach proved to be economically superior to the approach in which MSW and sewage sludge were treated separately. Although the magnitude of the difference in the deficit reported in the Chen study (i.e., 92%) is considerably greater than that found in the current study, this can be explained by differences in the assumptions made. Most critically, Chen et al. (2019) assumed that auxiliary fuel (i.e., coal) is added to enable the stable combustion of MSW in Case (1) (separate incineration), whereas no auxiliary fuel was used in the separate incineration baseline scenario (Scenario A) of the current study.

In the second study, Nakakubo et al. (2017) undertook a

Table 2
Differences in annual profit and \( \text{CO}_2 \) emissions due to eliminated facilities and newly developed facilities in Scenario (B).

| Removed facility | Profit change from Scenario (A) | \( \text{CO}_2 \) emission change from Scenario (A) |
|------------------|----------------------------------|-----------------------------------------------------|
|                  | thousand USD/yr                    | t-\( \text{CO}_2 \)/yr                              |
| Newly developed facility | -8345                          | -1981                                         |
|                  | -467                             | 853                                          |
|                  | -8289                          | -7954                                         |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |                                                     |
|                  |                                  |

## Page 12

comparative assessment of four different Japanese scenarios, including the following two: a Base Case, which involved the separate treatment of MSW and sewage sludge (i.e., incinerating MSW and anaerobically digesting sewage sludge), and Case Z, in which MSW and sewage sludge were co-combusted. The results showed that Case Z reduced \(CO_2\) emissions by 18% compared to the Base Case. The reduction came primarily from the elimination of some of the sludge conversion processes. This result is consistent with the results shown in Fig. 8 of the current study insofar as both studies identify the positive potential of integrating the two types of plants to reduce \(CO_2\) emissions. Although the \(CO_2\) emission reduction reported in the current paper (i.e., emissions were 1% lower in the integration scenario (Scenario B) than in baseline scenario (Scenario A), see Fig. 8) is much smaller than that in Nakakubo et al. (2017), this difference can be at least partially explained by the difference in the means of transporting sewage sludge from one plant to another assumed in the two studies; i.e., pipeline and drying screw feeder in the current study vs. trucks in Nakakubo et al. (2017).

In sum, the general tendencies in the results of the current study and those in the two studies cited are similar, which supports, at least to some extent, the validity of the results of the current study. However, differences in assumptions and contexts (e.g., Japan vs. China) make it difficult to conduct a fair and rigorous comparison. The availability of additional case studies will afford a better opportunity to assess the validity of the proposed method.

5.3.2. Uncertainties in collected data

Lack of data and future uncertainties remain issues limiting the accuracy of case study results. As indicated above, acquiring real data relating to the integration of the two types of plants is both crucial and difficult. On the plus side, there are at least 30 incineration plants in Japan that have used or continue to use co-combustion in processing MSW and sewage sludge (Japan Society of Material Cycles and Waste Management, 2019). Collecting more actual data through an investigation of some or all of these incineration plants should provide useful new insights.

Literature reviews, interviews, and experiments can also be used to generate additional data that might include:

- Japan-specific sewage sludge data such as chemical composition before digestion: Since details will differ depending on country and region, sewage sludge data specific to Japan should be used for the Japanese case study presented here.
- Data on materials used in the construction of WWTPs and incineration plants: In this study, \(CO_2\) emissions during the construction process were estimated based on studies by Tsurumaki et al. (1996) and Thakur et al. (2014). The accuracy of the estimated \(CO_2\) emissions could be improved by collecting more data from reliable sources.
- Data for determining an appropriate discount rate: When making a long-term economic evaluation (e.g., 30 years), it is desirable to take into account the time value of money by introducing the concept of discount rate into the model.

6. Conclusions

This paper proposed a method for conducting a life cycle analysis of urban biomass utilization with the aim of clarifying the conditions necessary for the sustainable integration of wastewater treatment plants (WWTPs) and municipal solid waste (MSW) incineration plants. The method is formalized in six steps (i.e., problem setting, scenario description, data gathering, scenario evaluation, sensitivity analysis/boundary analysis, and interpretation) and takes a story-and-simulation approach (Alcamo, 2001). For quantitative assessment, each scenario is modeled as a descriptive scenario storyline combined with a sequence of processes describing how urban biomass is processed in WWTPs and incineration plants. With this approach, both economic and environmental evaluations can be made from a life cycle perspective (so long as sufficient data is available). The strength of the proposed method is two-fold: First, the proposed method includes an analysis of the impact of future uncertainties and extracts key drivers by changing various scenario assumptions and conducting a what-if analysis; second, the proposed method articulates the rationale for quantitative assessment in a narrative format, thereby facilitating a deeper understanding and promoting enhanced communication among the various stakeholders.

In the case study presented here, the focus was on the Harada WWTP and Toyonaka City-Itami City Clean Land, two facilities located in close proximity in the Kansai region of Japan. Two different scenarios were examined: a baseline scenario in which MSW and sewage sludge are treated separately, and an integration scenario in which MSW and dried sewage sludge are co-combusted. The results revealed that the integration scenario produced a significant savings (35%) relative to the baseline scenario, primarily due to the elimination of some system components, including a digestion tank at the Harada WWTP. The integration scenario also resulted in lower \(CO_2\) emissions, although the difference was slight (1%). Based on a sensitivity analysis, the disposal amount of MSW and power generation efficiency were identified as key drivers for sustainable urban biomass utilization. Notably, possible changes in the amount of MSW being processed could produce a result in which the \(CO_2\) emissions for the integration scenario substantially exceed those in the baseline scenario. Given this possibility, if the integration scenario is to remain the superior alternative, improving power generation efficiency will be crucial. The data collected through the case study presented here should also provide a useful to benchmark for other cases and accelerate further research.

Future work includes analyzing the impact of various social changes (e.g., population decline, changes in disposal amounts) on sustainability assessment, along with making adjustments in the timeline (e.g., from 2019 to 2050). This should be possible by integrating the proposed method with a formal scenario analysis (e.g., Kishita et al., 2016b). Collecting more data to improve the accuracy of model should also be a priority.

Acknowledgement

The authors are grateful to those at the Harada Wastewater Treatment Plant and Toyonaka City-Itami City Clean Land who provided indispensable data for the case study presented here. The contents of this paper are the sole responsibility of the authors. This research was partially supported by a Grant for Environmental Research Projects from the Sumitomo Foundation. The second author, Yusuke Kishita, acknowledges financial support from a Grant-in-Aid for Young Scientists (18K18233) and a Scientific Research B (19KT0008) awarded by the Japan Society for the Promotion of Science (JSPS).

## Page 13

Table A1
Nomenclature.

| a [%] | ash content | j [-] | facility |
|-------|-------------|------|----------|
| Cc [USD/yr] | construction cost | k [-] | urban biomass (sewage sludge or MSW) |
| Cd [USD/yr] | disposal cost | L [USD/t] | landfill cost |
| Ce [USD/yr] | electricity cost | m [kg/(t/d)] | amount of material for plant construction per plant capacity |
| Cm [USD/yr] | maintenance cost | Mc [-] | molecular weight of carbon |
| Ctotal [USD/yr] | annual cost | MCO2 [-] | molecular weight of CO2 |
| D [USD/t] | transportation cost | n [kg-CO2/kg] | amount of CO2 emission for manufacturing material |
| E [kWh/yr] | electricity purchase | Pce [USD/kWh] | unit electricity price for purchase |
| Ec [kt-CO2/yr] | construction CO2 emission | Psc [USD/kWh] | unit electricity price for selling |
| Ed [kt-CO2/yr] | direct CO2 emission from incineration of urban biomass | r [kWh/kWh] | ratio of electricity: sold/generation |
| Eg [kt-CO2/yr] | CO2 reduction by electricity generation | Se [USD/yr] | electricity sale |
| EMc [kg-CO2/ kWh] | CO2 emission factor | T [yr] | lifespan of plant |
| Ep [kt-CO2/yr] | CO2 emission from electricity consumption | t [yr] | lifespan of facility |
| Etotal [kt-CO2/yr] | annual CO2 emission | u [t/yr] | annual amount of urban biomass |
| h [%] | mass fraction of hydrogen | w [%] | moisture content |
| Hh [kJ/kg] | higher heating value | x [%] | carbon mass fraction |
| Hho [kJ/kg] | anhydrous higher heating value | Y [yr] | period of the assumed scenario |
| Hl [kJ/kg] | lower heating value | α [-] | coefficient for calculation of maintenance cost |
| I [USD/yr] | installation cost | η [kWh/kWh] | power generation efficiency |

Appendix 2

Table A2
Data used in the Harada WWTP and Clean Land case study (not exhaustive). The data was collected through literature reviews and interviews.

| Category | Item | Parameter Value | Unit | Reference |
|----------|------|----------------|------|-----------|
| General | Price of electricity purchased from the electricity company | Pce | 0.118 | USD/kWh Obtained from the website of Kansai Electric |
|          | Price of electricity sold to the electricity company | Psc | 0.148 | USD/kWh Power Co., Inc. (2015). |
|          | CO2 emission factor for grid electricity generation | EMc | 0.514 | kg-CO2/kWh |
|          | Transportation cost of ash | D | 23.9 | USD/t |
|          | Disposal cost of ash | L | 88.9 | USD/t |
|          | Coefficient for maintenance cost calculation | α | 0.02 | – | Menikpura et al. (2016); Kimuro et al. (2011); Kogita and Masuda (2010). |
| Harada WWTP | Amount of electricity purchased from the electricity company in Scenario (A) | Ei | 46,978,000 kWh/yr | Obtained from interviews with Harada WWTPs. |
|          | Electricity charge | ECi | 5532 | thousand USD/yr |
|          | Installation cost of egg-shaped digestion tank in the third line (civil I) | Ij | 22.2 | million USD |
|          | engineering, construction cost and machinery costs) | | | |
|          | Amount of dehydrated sewage sludge (80% moisture content) | uk | 110 | t/d |
|          | Installation cost of dehydrator in the third line | Ij | 19.6 | million USD |
|          | Installation cost of drying machine in the third line | Lj | 4.41 | million USD |
|          | Installation cost of electric facility in the third line | Lj | 17.4 | million USD |
| Toyonaka City-Itami City Clean Land | Amount of electricity purchased from the electricity company in Scenario (A) | Ei | 1,745,167 kWh/yr | Authors' estimate based on interviews with Toyonaka City-Itami City Clean Land. |
|          | Disposal amount | uk | 487 | t/d |
|          | Power generation efficiency | ηi | 22.4 | % |
|          | Lower heating value of MSW | Hlk | 9200 | kJ/kg |
|          | Installation cost of main body (Scenario (A)) | Ij | 187 | million USD |
|          | Installation cost of incinerator (Scenario (A)) | Lj | 62.5 | million USD |
|          | Installation cost of steam turbine | Lj | 5.17 | million USD |
|          | Ash mass fraction | α2 | 14.9 | % | Sakai et al. (2011). |

## Page 14

Appendix 3

(a) Harada WWTP

(b) Toyonaka City-Itami City Clean Land

Fig. A1. Energy flow in Scenario (A).

## Page 15

### Appendix 4

The data described in Table A3 was used to calculate the construction CO₂ emissions (E₀) for Clean Land.

#### Table A3

Materials used for constructing coal-fired power plant and associated emission factors. The data was produced through an extensive literature review.

| Item                                                                 | Value | Unit | Remarks |
|----------------------------------------------------------------------|-------|------|---------|
| Lower heating value of coal                                    | 26,171| kJ/kg| Xiong et al. (2011). |
| Power generation efficiency in a coal-fired power plant            | 35    | %    | Thankur et al. (2014). |
| Amount of construction material per unit amount of electricity generation |       |      |         |
| Concrete                                                      | 58,758| kg/kW|         |
| Steel                                                         | 50,721| kg/kW|         |
| Aluminum                                                    | 0,419 | kg/kW|         |
| Iron                                                         | 0,619 | kg/kW|         |
| Emission factor from construction material                    | 0,137 | kg-CO₂/l | Obtained from the website of Ministry of the Environment, Japan (2014). |
| Cement                                                       | 0,758 | kg-CO₂/l |         |
| Steel                                                         | 1.9   | kg    |         |
| Recycle                                                      | 1.49  | kg    |         |
| Aluminum                                                    | 9,218 | kg-CO₂/l | Obtained from Life Cycle Assessment Society of Japan (JLCA), LCA Database (2013). |
| Iron                                                         | 0.887 | kg-CO₂/l |         |
| Amount of construction material per unit rating feed rate (weight basis) |       |      |         |
| Concrete                                                      | 16,831| kg    | kg/(t/d) Estimated based on obtained data. |
| Steel                                                         | 5377  | kg/(t/d) |         |
| Aluminum                                                    | 44    | kg/(t/d) |         |
| Iron                                                         | 66    | kg/(t/d) |         |

### References

Abuşoğlu, A., Özahi, E., Kutlar, A.I., Al-jaf, H., 2017. Life cycle assessment (LCA) of digested sewage sludge incineration for heat and power production. J. Clean. Prod. 142, 1684–1692.

Alcamo, J., 2001. In: Ribeiro, T. (Ed.), Scenarios as Tools for International Environmental Assessments, Environmental Issue Report No. 24. European Environmental Agency, Copenhagen.

Andersson, K., Rosemarin, A., Lamizana, B., Kvarnström, E., McConville, J., Seidu, R., Dickin, S., Trimmer, C., 2016. Sanitation, Wastewater Management and Sustainability: from Waste Disposal to Resource Recovery. United Nations Environment Programme and Stockholm Environment Institute, Nairobi and Stockholm.

Annamalai, K., Puri, I.K., 2006. Combustion Science and Engineering. CRC Press Taylor & Francis Group, Boca Raton.

Bianchini, A., Bonoli, L., Pellegrini, M., Saccani, C., 2015. Sewage sludge drying process integration with a waste-to-energy power plant. Waste Manag. 42, 159–165.

Chen, G., Wang, X., Li, J., Yan, B., Wang, Y., Wu, X., Velichkova, R., Cheng, Z., Ma, W., 2019. Environmental, energy, and economic analysis of integrated treatment of municipal solid waste and sewage sludge: a case study in China. Sci. Total Environ. 647, 1433–1443.

Cho, S.-H., Chae, C.-U., 2016. A study on life cycle CO₂ emissions of low-carbon

## Page 16

The text is a detailed description of the research methodology, including the data collection process, the analysis of the data, and the results of the study. The text is written in a formal, academic style and is intended for an audience of researchers and scholars in the field of linguistics.

## Page 17

http://www.unep.or.jp/ietc/publications/spc/solid_waste_management/Vol_1/Binder1.pdf. (Accessed 29 March 2017).

