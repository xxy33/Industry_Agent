## Page 1

Closing the Loop between Waste-to-Energy Technologies: A Holistic Assessment Based on Multiple Criteria

Christos Mertzanakis, Christos Vlachokostas \*©, Charalampos Toufexis © and Alexandra V. Michailidou ©

Sustainability Engineering Laboratory, School of Mechanical Engineering, Aristotle University of Thessaloniki (AUTH), P.O. Box 483, 54124 Thessaloniki, Greece; cmertzan@meng.auth.gr (C.M.); cptoufex@meng.auth.gr (C.T.); amicha@meng.auth.gr (A.V.M.)

* Correspondence: vlahoco@auth.gr

Abstract: This paper puts forward a generic methodological framework to holistically assess WtE technologies based on the PROMETHEE approach. In addition to environmental and economic aspects, the method focuses on large-scale applicability and social preference, thus adopting economic, environmental, social, and technological criteria. Three data sources are selected, namely the scientific literature, a public survey, and an experts' opinion survey, which is a novel combination with the aim to cover public consensus, technological applicability, and to provide alternative data sources for the economic and environmental criteria, thus enriching the methodology with the input of location specific data. The demonstration of the applicability of the proposed methodology is realized at a national level for the case of Greece. Anaerobic Digestion is shown to be the most preferable choice, recognized for its cost-effectiveness and lower environmental burden to other WtE technologies (i.e., gasification, pyrolysis, incineration). When all criteria are evaluated with equal weights, anaerobic digestion greatly outperforms incineration (net flow 0.833 versus 0.1667), while incineration only becomes the most preferred choice if the social criterion is in high focus (i.e., over 63% weight).

Keywords: multi-criteria decision analysis; life cycle assessment; waste-to-energy; waste management; anaerobic digestion

Citation: Mertzanakis, C.; Vlachokostas, C.; Toufexis, C.; Michailidou, A.V. Closing the Loop between Waste-to-Energy Technologies: A Holistic Assessment Based on Multiple Criteria. Energies 2024, 17, 2971. https://doi.org/10.3390/en17122971

Academic Editor: Massimo Dentice D'Accadia

Received: 17 May 2024
Revised: 12 June 2024
Accepted: 14 June 2024
Published: 17 June 2024

Copyright: © 2024 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (https://creativecommons.org/licenses/by/4.0/).

1. Introduction

According to the World Bank, waste generation is rapidly increasing worldwide, and it is estimated to reach 3.5 Gt/year by 2050 [1]. In the field of solid waste management, the established scenario until today has been sanitary landfilling. However, this practice remains environmentally harmful due to greenhouse gas emissions (GHG) and polluting agents affecting ground and aerial contamination [2]. Incineration for electricity production and anaerobic digestion with biogas production are two practices dating back to the industrial revolution, but innovative WtE methods such as gasification and pyrolysis have emerged in recent decades, producing solid, gaseous, and liquid fuels [3]. This has created the need for large-scale processing, especially for waste with an increased areal density, such as that of municipal solid waste (MSW). Moreover, the concept of sustainability introduced the participation of various stakeholders in decision making combined with different, often self-conflicting criteria. Multi-criteria decision analysis (MCDA) belongs to the broader scientific field of operational research and allows the synthesis of conflicting views concerning the three pillars of sustainability, namely the financial, the social, and the environmental [4].

Within the scientific literature, many methods of MCDA have been used to date comparatively analyze different WtE technologies, such as Simple Additive Models (SAM) [5], the Analytic Hierarchy Process (AHP) [6], Multi-Objective Programming (MOP) [7], The Technique for the Order of Preference by Similarity to the Ideal Solution (TOPSIS) [8], the Preference Ranking Organization Method for Enrichment Evaluation (PROMETHEE) [9],

## Page 2

among others. According to Vlachokostas et al. (2021) [4], the most widely used are AHP, SAM, and PROMETHEE. Regarding the criteria selection, although various frameworks exist in the scientific literature, such as the 3E model (Energy, Economic, and Environmental) [10], the majority of MCDA studies involve the three established criteria: social, environmental, and economic. In many cases, a fourth criterion is added, namely the technological, forming a framework for integration into an efficient management strategy [11]. As an example, Kheybari et al. 2019 [12] expanded the set of selected criteria for MCDA to include technical aspects like technical maturity, reliability, cleaning systems, energy efficiency, skilled personnel, etc. In addition, Thengane (2019) [13] included volume reduction, safety, user friendliness, and scalability potential among the technical criteria, as well as community acceptance and employment among the socio-political criteria, based on data from the literature and experts. However, in the studies above, public preference was not explored based on a public survey, rather than on experts' input. Furthermore, each criterion drew its data from a single source, being either the scientific literature or a questionnaire.

It should be noted that optimal waste management is based on the combination of a bundle of technologies that are dependent on the characteristics of each case under study and the waste under consideration. Thus, the mixture of thermochemical and biochemical technologies can be found in real life cases, in order to holistically manage a wide spectrum of waste categories. However, although some technologies may apply to different waste types, it is crucial to provide a platform for comparing economic, environmental, technological, and social criteria and parameters of alternative solutions, e.g., [14–17]. In particular, public preference and social consensus remain crucial factors and, oftentimes, a point of dispute when it comes to the implementation of such technologies [18]; thus, it is vital to be embedded in such a holistic approach. Data on public preference and social consensus can be obtained based on a public survey.

In this work, a complete MCDA methodological scheme for the selection of WtE technologies in the context of sustainability is proposed. Four criteria were selected, namely social, economic, environmental, and technological, while the collection of data for each criterion was based on the scientific literature and two types of surveys: an experts' opinion survey, with focus on the large-scale applicability of each WtE technology, and a public survey, with focus on the public preference and social consensus. To the best of the authors' knowledge, this combination of the scientific literature, public preference, and experts' opinions is novel, with the intention to cover both technological and social criteria, while the economic and environmental criteria were evaluated via multiple data sources (experts, the scientific literature), thus enriching the methodology with the input of location-specific data. Regarding the selection of the method, the PROMETHEE method was chosen as one of the most preferred techniques in similar problems also taking into account that it allows sensitivity analysis to be carried out in a tractable and flexible way for the user. Two alternative scenarios were examined, which involved variations in the weighting factors of the selected criteria. In the first alternative, the economic and environmental criteria were evaluated based on the scientific literature, while in the second alternative, they were evaluated by experts. In both scenarios, the social criterion was based on the results of the public survey, while the technological applicability was evaluated by experts. The presented method was subsequently used to comparatively analyze various technology rankings produced by the MCDA method, using alternative scenarios and location-specific data for the case of Greece. The application of the method produced evident data and valuable conclusions that can be used by local authorities in decision-making processes, to avoid "Not In My Back Yard" (NIMBY) syndrome and technical issues of scalability, especially for innovative and newly incorporated technologies.

The structure of this work is as follows. In the second section, the basic structure and components of the developed methodological framework are meticulously described. In the third section, the applicability of the methodology is presented, and the main results are

## Page 3

critically discussed for the case study of Greece. In the final section, important conclusions are summarized and future challenges are considered.

2. Methods

The general methodological scheme developed and demonstrated for the purpose of this study comprises of 6 consecutive steps, as depicted in Figure 1. Firstly, the strategic scope of the MCDA analysis was defined. This is crucial towards the efficient realization of sustainability’s assessment of the technological mixture (i.e., combination of different technologies) under consideration. As a second step, the researcher defined the set of alternatives that would be compared (3rd step) based upon the selected criteria that represent the three pillars of sustainability. The majority of MCDA methods require quantitative data (4th step). With the completion of the data model, application in selected software (5th step) yielded various rankings/solutions according to the number of scenarios. Sensitivity analysis is considered a useful technique in MCDA, especially in the context of sustainability. Alteration of each criterion’s weight often leads to different solutions that must be taken into consideration to have a broader and clearer understanding of various parameters (criteria, alternatives, stakeholders, etc.) and the way that these inter-relate and interact to produce a well-defined result.

Figure 1. Basic structure of the methodological framework.

2.1. PROMETHEE Method

PROMETHEE method for MCDA was originally developed by J.P Brans and Ph. Vincke in 1985 and is based on the outranking approach, using pairwise comparison between alternatives (actions) and utilizing preference functions [19]. Three main steps comprise the PROMETHEE method [20]:

1. Calculation of preference degrees for each pair of alternatives.
2. Calculation of unicriterion flows.
3. Calculation of global flows.

Preference degrees are scores between 0 and 1 that indicate how much an alternative is preferred compared to another. Preference degree of 1 indicates total preference while preference degree of 0 means no preference at all. This is accomplished by using preference functions of various forms (usual, linear, level, u-shape, gaussian, etc.). Preference threshold \( p \) is the difference of two alternatives, beyond which, the decision maker shows clear preference to an alternative over another, while indifference threshold \( q \) is the difference of two alternatives, beneath which, the decision maker shows indifference to either [19]. For each pair of alternatives \((c_i, c_j)\), a unicriterion preference degree \( P_{ij}^m \) is calculated, based on criterion \( g_m \), where \( m \) is the number of criteria. Let \( g_i(c_j) \) be the performance of action \( c_j \) on criterion \( g_i \). Linear function can be shown in Equation (1) [20]

\[
P_{ij}^m = \begin{cases} 
0 & \text{if } g_m(c_i) - g_m(c_j) \leq q \\
\frac{[g_m(c_i) - g_m(c_j) - q]}{|p-q|} & \text{if } q < g_m(c_i) - g_m(c_j) < p \\
1 & \text{if } g_m(c_i) - g_m(c_j) \geq p
\end{cases} \tag{1}
\]

The global preference degree \( \pi_{ij} \) indicates the global preference of action \( c_i \) on action \( c_j \) according to all criteria, where \( w_m \) is the weight of each criterion Equation (2) [20].

## Page 4

\[\pi(c_i, c_j) = \sum_{m=1}^{q} w_j \cdot P_{ij}^m \quad (2)\]

The next step in the PROMETHEE method is the calculation of unicriterion flows, which is the summarization of the total pairwise preference degrees. Unicriterion flows consist of the positive, negative, and net flows. The positive flow indicates how an alternative is preferred over all other alternatives, for a certain criterion, using a score between 0 and 1. The negative flow, on the contrary, indicates how all other alternatives are preferred to this alternative, using a score between 0 and 1. The net flow is produced by the substruction of the negative flow from the positive and it is indicated by a score between \(-1\) and \(1\) [20].

Lastly, for the calculation of global flows, which takes into consideration all the criteria simultaneously, the decision maker must specify the weight of each alternative, i.e., the relative importance of the alternative in comparison to all the others. As in unicriterion flows, positive and negative flows return values between 0 and 1 and net flows between \(-1\) and \(1\). Global net flows produce the final result in the form of ranking. By denoting \(\Phi^+(c_i)\) and \(\Phi^-(c_j)\) as the positive and negative flows of action \(c_i\), respectively, the global flows are produced by Equations (3) and (4) [20].

\[\Phi^+(c_i) = \frac{\sum_{j=1}^{n} \pi_{ij}}{n-1} \quad (3)\]

\[\Phi^-(c_i) = \frac{\sum_{j=1}^{n} \pi_{ij}}{n-1} \quad (4)\]

One of the main advantages of PROMETHEE software (v 1.1.0.0) is the capability for implementing sensitivity analysis. It allows the decision maker to produce dynamic results (rankings) while changing various parameters, e.g., weight. Additionally, this method requires fewer inputs compared to other techniques and it has a clear and easy-to-use structure [21].

2.2. Criteria and Data Collection

For the case of Greece, four criteria were analyzed: economic, environmental, technological, and social. A thorough study of the scientific literature was needed for the economic and environmental criteria, and the design of two surveys, specially customized to assess public preference and experts' opinion, for the social and technological criterion, respectively (Supplementary Materials). Criteria selection was accompanied by the proper selection of the corresponding index for each criterion in order to provide the MCDA model with the necessary quantitative data. Several case studies were studied, concerning either real case scenarios of WtE plants or model applications.

In this work, 2 different scenarios were analyzed. In Scenario 1, the indices for the economic and environmental criteria were extracted by calculating the mean values reported in the literature for the 4 WtE processes with similar technological characteristics and by considering particular type of feedstock (MSW for thermal technologies and biodegradable waste for Anaerobic Digestion) and the same functional unit (1 kg of feedstock). More specifically, mean values for CAPEX in EUR/Mg were calculated for the economic criterion based on [10,22-28], while Global Warming Potential (GWP), in kg CO\(_2\) eq./Mg feedstock, was calculated for the environmental criterion based on [10,26-38]. Regarding social preference, the overall grade of each of the 4 WtE technologies was produced by calculating the normal weighted average for each technology in the 1-5 qualitative scale based on the answers of the public. The same method was used for the technological criterion also, based on the experts' answers for the applicability of each technology in Greece (in 1-5 qualitative scale). In Scenario 2, data concerning the economic and environmental dimension were based on the experts' responses to the respective questionnaire. More specifically, the experts were asked to comparatively rank the 4 WtE technologies (given the same plant capacity) (i) from the least to the most expensive and (ii) from the most to least environmentally friendly, respectively. Both of the above criteria were normalized using

## Page 5

the weighted average method for each technology. The social preference in Scenario 2 is the same as in Scenario 1.

Figure 2 depicts the applied framework used for the scope of this study, in the context of Scenario 1.

**Figure 2.** Detailed MCDA methodological framework for the selection of the optimal WtE technology, using multiple data sources.

### 2.2.1. Economic Criterion

Capital Expenditure (CAPEX) mainly consists of construction costs, equipment and installation, land use and preparation, loan interest, etc. External costs are another factor that is usually taken into consideration in sustainability issues and consists of direct and/or indirect consequences of a plant operation in stakeholders not directly related to the plant owner or operator, e.g., costs related to healthcare from harmful emissions in the area, or social costs related to the mechanization of labor and the concurrent job losses [22]. For the purpose of this study, CAPEX (EUR/Mg of feedstock) for the 4 types of plants (incineration, gasification, pyrolysis, and anaerobic digestion) was chosen as an indicator, mainly due to the greater availability of data in the scientific literature. Especially in the case of incineration and anaerobic digestion plants, data analysis was conducted based on data from the scientific literature, that reveal a strong positive linear correlation between CAPEX (M/EUR) and plant capacity (Gg/year), as it is shown in Figures 3 and 4, with \( R^2 = 0.9133 \) and 0.9216, respectively [22–25,29].

## Page 6

Figure 3. CAPEX as a function of plant capacity for incineration of MSW.

Figure 4. Correlation of CAPEX and plant capacity for anaerobic digestion of organic waste.

2.2.2. Environmental Criterion

According to ISO 14040, LCA (Life Cycle Assessment) is a methodical process of gathering and analyzing material and energy inputs and outputs, as well as the related environmental effects that are directly related to the operation of a system of goods or services over the course of its life cycle, and has been widely used during recent decades as an environmental support system [39]. The assessment covers the entire life cycle of the product or activity, including, for example, extraction and processing of raw materials, manufacturing, distribution, use, maintenance, recycling, and final disposal, as well as transportation between the aforementioned stages. Through the comparison of environmental burdens of various options, it provides a valuable tool in decision making and management [40]. Conducted through dedicated software, LCA provides a plethora of environmental indicators that stem from the defined system. The most widely known Life Cycle Impact Assessment Methodologies currently used, especially in Europe, are IPCC

## Page 7

GWP (carbon print), CML-IA (midpoint), ReCiPe (midpoint and endpoint), and Ecoinformatics 99 (endpoint) [26]. The results of the LCA though are affected by parameters that are up to the researcher’s assumptions such as system boundaries, functional unit, availability and accuracy of data, type of waste, etc. Moreover, geographical and seasonal variability of the composition of waste adds more uncertainty to the expected results. Table 1 highlights the variability of LCA results of selected studies, taking into account also the work of Mayer et al. (2019) [41] and Dastjerdi et al. (2021) [42].

For the scope of the present study, GWP was chosen as an indicator to be gathered and analyzed from various LCA papers, mainly due to the plethora of these types of data in the scientific literature. GWP was used to compare the amount of thermal energy absorbed by a gas without directly measuring its concentration in the atmosphere and it is defined as the ratio of the impact on Earth’s energy balance from 1 kg of a GHG to the impact from 1 kg of \( \text{CO}_2 \) [43]. In recent years, due to heightened efforts to combat climate change, GWP has gained prominence as a quantified metric that aids researchers in understanding the overall environmental impact of human activities.

### Table 1. GWP of various waste feedstock for MSW, according to the scientific literature.

| Study | Feedstock | Functional Unit | Technology | GWP (kg \( \text{CO}_2 \) eq./Functional Unit) |
|--------|-----------|----------------|------------|---------------------------------------------|
| [30]   | MSW      | 1 Mg of waste  | Pyrolysis–Gasification | 1017 |
| [31]   | Mixture of waste | 1 kg of waste | Incineration | 1.91 |
|        |           |                | Gasification | 0.94 |
|        |           |                | Anaerobic digestion | 1.7 |
| [32]   | MSW      | 1 kg of waste  | Incineration | 0.7 |
|        |           |                | Pyrolysis | 0.6 |
|        |           |                | Gasification | 0.55 |
| [44]   | MSW      | 1 Mg of waste  | Incineration | –96 |
| [45]   | MSW      | 1 Mg of waste  | Incineration | 496 |
| [46]   | MSW      | 1 Mg of waste  | Incineration | 593 |
| [27]   | MSW      | 1 Mg of waste  | Incineration | 372 |
|        |           |                | Anaerobic digestion | 324 |
|        |           |                | Gasification | 376 |
| [33]   | MSW Refuse | 1 Mg of waste | Incineration | –725 |
| [34]   | MSW      | 1 Mg of waste  | Incineration | 430 |
|        |           |                | Gasification | 27 |
| [47]   | MSW      | 1 Mg of waste  | Incineration | 271 |
|        |           |                | Anaerobic digestion | –164 |
| [48]   | MSW      | 1 Mg of waste  | Pyrolysis | 250 |
| [49]   | MSW      | 1 Mg of waste  | Gasification | 566 |

### 2.2.3. Social Criterion

For the successful implementation of any waste management system within the framework of sustainability, social consensus is required. This is also evident in the last decade’s literature which indicates an increase in the incorporation of social criteria in the MCDA for WtE technologies [4]. According to Assefa et al. (2007) [50], the factors influencing information collection concern how easily these data can be quantified, as well as temporal or geographical constraints. For the needs of this research, a questionnaire was implemented as a tool and distributed in electronic format through email and social networks. In total, 225 responses were received.

Figure 5 depicts the age distribution among the respondents of the questionnaire to the public. The majority of respondents (47.6%) were in the ages between 40 and 64, while 28.4% were between the ages of 25–39. In addition, 12.4% were in the ages over 65 and, lastly, 11.6% were below the age of 24.

## Page 8

Figure 5. Age distribution among the respondents of the public questionnaire.

Figure 6 depicts the distribution of the education levels of participants in the public questionnaire: 51% of the responders had Master’s or PhD title, 40% had a university degree, while 8.4% had a high school degree, and 0.5% had a primary school degree.

The questionnaire’s structure revolved around three axes. The first focused on public knowledge about the four examined technologies, the second involved the preference for constructing a plant near the respondent’s place of residence, and the third sought public opinion on the advantages/disadvantages of WtE technologies and the degree of trust in auditing and pollution control procedures. An additional objective was to facilitate the quantification of results, primarily regarding public preference. For this reason, five qualitative choices were presented as responses, corresponding to those used in the PROMETHEE model (qualitative 5-point scale). Subsequently, in each technology, a preference grade was assigned in a quantitative 5-point scale. Ultimately, four performance evaluations emerged, using weighted average method, corresponding to the four technologies introduced into the model. It is worth noting that during the last decade, social considerations are being increasingly incorporated in MCDA studies, despite the difficulties of the quantification of public preference. Public consensus is considered crucial in sustainable waste management [4].

2.2.4. Technological Criterion and Alternative Economic and Environmental Indices

The fourth criterion considered was the technological one, which concerned the degree to which these technologies can be realistically applied in Greece, with unit capacity characterized as large (>150 Gg/year). For this purpose, an additional questionnaire was structured, concerning the opinion of experts on these technologies, and distributed via email and social networks. The questionnaire’s structure was as follows: The first axis concerned experts’ opinions on ranking technologies based on economic and environmental criteria. Its purpose was to verify and enrich the literature research and be used on alternative scenarios in this work (Scenario 2). The second axis focused on the primary concern, the realistic application of technologies. The third and final axis revolved around

## Page 9

respondents’ judgment regarding the reasons for hindering the development of such units in Greece. As it was in the questionnaire for the public, the type of responses in this survey were given in a qualitative scale and subsequently converted into a quantitative 1–5 scale, using weighted average method. This questionnaire targeted a specific sample of 17 experts from academia, public, and private sector, whose opinions hold significant weight, particularly due to the interdisciplinary nature required to thoroughly examine the subject. Figure 7 depicts the experts’ opinions for the large-scale applicability of the 4 technologies to Greece. Among those with wide probability of application were anaerobic digestion and, to a lesser degree, incineration. “High probability” was shared among all the 4 technologies and medium probability concerned mostly thermochemical processes. Finally, as the probability of large-scale application lowers, a prevalence of pyrolysis in the experts’ choices can be seen.

Figure 7. Experts’ votes on large-scale applicability of the 4 technologies.

Figure 8 depicts the experts’ ranking of the technologies in relation to the cost of application. As it is shown, the least expensive technology (1st place) was considered to be anaerobic digestion and, to a much lesser degree, incineration and gasification. The votes for the second least expensive technology were shared between all of the 4 technologies, with emphasis on incineration. Finally, the most expensive technologies were considered to be gasification and pyrolysis (3rd and 4th place), as it is shown in the distribution of the experts’ votes.

Figure 8. Experts’ votes on the ranking of the technologies in relation to cost (from high to low).

## Page 10

Figure 9 depicts the experts' ranking of the technologies in relation to the degree of environmental burden. As shown, most environmentally friendly technology appeared to be Anaerobic Digestion, ranking in 1st place. In 2nd and 3rd place (medium environmental burden), the votes, in majority, highlighted gasification and pyrolysis. Finally, in 4th place, as least environmentally friendly, came incineration, according to experts' votes.

**Figure 9.** Experts' votes on the ranking of the technologies in relation to the degree of environmental burden.

**2.3. Current State of MSW Management in Greece**

Greece is an exceptional case study to demonstrate the applicability of the proposed methodological scheme. The need to promote WtE technological options is imperative, not only for MSW, but also for other types of waste (agricultural, industrial, sewage, etc.). Currently, the main MSW management method used in Greece is landfilling, as 80% of MSW ends up in landfills [51]. The legislative framework for waste management in Greece closely follows the corresponding European framework. Over recent years, all relevant EU Directives have been transposed into national law. It should be noted that, in 2021, law 4819/2021 imposed a landfilling fee for the unprocessed MSW and the residues of MSW management facilities. This legislation paves the way for the implementation of the Pay-As-You-Throw (PAYT) system, in compliance with the "polluter pays" principle. The final target of MSW management is the reduction of MSW landfill disposal down to 10% by 2035 [52]. EU Waste Framework Directives are also incorporated in the National Waste Management Plan (NWMP). According to the NWMP, organic waste represents more than 40% of the total generated MSW in Greece, most of which will be separated at source in the near future due to the installation of urban brown bins for biodegradable waste collection exclusively. This provides a great opportunity for the implementation of organic waste treatment facilities, with anaerobic digestion being at the forefront of biowaste valorization technologies. Optimal decision making in bio-WtE can increase the value of biowaste to bioproducts and improve the efficiency of bioenergy production [4].

It should be underlined that in Greece's co-capital, Thessaloniki, the estimation of local MSW production ranges to about 180 Gg/year [53], hence providing a viable application of a potential MSW management facility, as it fits the typical capacity of large-scale WtE units that start in the range of 150 Gg/year [54].

## Page 11

The location of an MSW management facility is of critical importance, especially to the viability of the project, since it influences economic and social factors [55]. No MSW incineration facility exists in Greece so far, and the only operational unit is a medical waste incineration facility in Attica. The unlikelihood of an MSW incineration unit construction in Greece is due to the lack of economic viability as well as social acceptance (NIMBY syndrome), despite the significant energy recovery [56]. A WtE incineration facility can be promoted as a preferable option in contrast to landfilling, but only under specific conditions of minimizing external costs of health impacts [53].

As for implementation of WtE technologies in Greece, only hypothetical case studies exist regarding MSW gasification, such as a MSW plasma gasification plant in Greece by [57] and biomass gasification in the region of Messenia, Greece [58]. Concerning pyrolysis, no MSW pyrolysis units exist in Greece, but up-to-date information presented by [59] shows future plans for an innovative pyrolysis–anaerobic digestion biomass residues processing plant. In any case, there is still effort to be realized towards implementing waste prevention principle, which seeks to reduce the total volume of waste and the harmful effects on health and the environment through re-use and recovering of materials on the basis of circular economy, taking into account economic costs and social predisposition.

2.4. Waste-to-Energy Technologies

2.4.1. Incineration

During the process of incineration, MSW is combusted in a chamber, in a temperature range between 900–950 °C. The process is exothermic and it is used to heat up water for steam generation. Electricity production is usually carried by turbines that use the generated steam for energy production [60]. Volume and mass reduction of MSW may reach up to 90% [61]. Apart from energy production and waste management, incineration of MSW may be useful for other sectors like road construction, recovery of ferrous materials and cement industry, mainly through the utilization of fly and bottom ash [62].

2.4.2. Gasification

Gasification is another example of a technology that belongs to thermal treatment methods. The organic compound is partially oxidized in the presence of a gasifying agent (air, oxygen, or steam). The main product is syngas, a gaseous fuel comprised of CO₂, CH₄, CO, H₂, etc. Typical operating temperatures are 1000–1600 °C when the agent is pure oxygen and 550–900 °C when air is used [35]. Advantages of gasification as WtE technology are reduction in polluting emissions, significant reduction in waste volume and mass, co-generation compatibility, etc. [60], among others.

2.4.3. Pyrolysis

Pyrolysis is a relatively novel thermal treatment WtE technology that usually operates in 3 distinct temperature ranges, always in absence of oxygen. In ranges between 400 and 800 °C, it mainly produces oil, char, and gaseous products that depend upon the process temperature, heating time, and residence time [63]. At ranges close to 500 °C, the main products are tar, wax, and pyrolysis oil, and at higher temperatures (>700 °C), the main product is pyrolysis gas. Usually, the type of waste that is best suited for pyrolysis is plastics, tires, electric waste, etc., [62]. Compared to incineration and gasification, pyrolysis shows the least production of SO₂ and NOₓ [64].

2.4.4. Anaerobic Digestion

Anaerobic digestion belongs to the biochemical processes. It involves several stages of biodegradation of bio-waste by methanogenic bacteria, in absence of oxygen. Initially, simple molecules and organic components are produced. The second stage is the hydrolysis of these products into acetic acid, hydrogen, and volatile fatty acids (VFA). The third stage is the conversion of H₂ and organic acids into CH₄ and CO₂ [65]. Biogas is composed mainly of 25–50% CO₂, 50–75% CH₄, and 1–15% other gaseous products (NH₃, H₂S, water

## Page 12

vapor, etc.) [66]. Eliminating contaminants and especially \( \text{H}_2\text{S} \) are of crucial importance due to the fact that they may produce corrosion problems and negatively influence the process [67].

2.4.5. Other Technologies

Hydrothermal carbonization (HTC) is a novel WtE technology that is performed usually at mild temperatures (up to 524 K), utilizing biomass as feedstock, with reaction times that can hold several hours and produce mainly value-added products, like hydrochar, with content very similar to lignite [68]. HTC carbon materials can be utilized in a variety of applications. Hydrochar with high specific surface area can be used in anti-pollution technologies due to greater contact with pollutants and in adsorption of heavy metals, greenhouse gases, organic pollutants, and soil amendment [69,70].

The methodological framework proposed by the authors is applicable to other technologies as well, such as HTC, but in the application of the method for the use case of Greece, incineration, gasification, anaerobic digestion, and pyrolysis were considered due to data availability. However, examining large-scale applicability and social preference of HTC in a MCDA framework, remains a future challenge in waste management decision making.

3. Results

Results were obtained for two different scenarios. In Scenario 1, the index selected for the economical criterion was CAPEX (EUR/Mg), based on the calculated mean values reported in the literature. Similarly, the index selected for the environmental criterion was GWP (kg \( \text{CO}_2 \) eq./Mg feedstock), also based on the calculated mean values reported in the literature. The index used for the social criterion was social preference, based on the answers of the public survey, while the index used for the technological criterion was the large-scale applicability of each technology in Greece, based on experts’ opinions. In Scenario 2, while the social and technological criteria remained the same, the data concerning the economic and environmental dimensions were based on the experts’ responses to the respected questionnaire. Table 2 summarizes the collected data from the scientific literature and from the data analysis of the survey’s responses, that were used as the input in PROMETHEE.

Table 2. Initial data model from the scientific literature and social and experts’ surveys for the 2 scenarios.

| Scenario 1 | Incineration | Gasification | Pyrolysis | Anaerobic Digestion |
|-----------|-------------|-------------|----------|-------------------|
| CAPEX (EUR/Mg feedstock) | 610 | 705 | 800 | 113 |
| GWP (kg \( \text{CO}_2 \) /Mg feedstock) | 584 | 443 | 482 | 360 |

| Scenario 2 | Economic criterion (1–4 scale) | 2.06 | 2.7 | 3.6 | 1.65 |
|-------------|---------------------------------|------|------|------|------|
| Environmental criterion (1–4 scale) | 3.41 | 2.53 | 2.35 | 1.70 |

| Scenario 1 and 2 | Public preference (1–5 scale) | 4.31 | 4.05 | 4.07 | 4.16 |
|---------------------|---------------------------------|------|------|------|------|
| Large-scale applicability in Greece (1–5 scale) | 3.80 | 3.10 | 2.50 | 4.60 |

In Scenarios 1 and 2, the economic and environmental criteria were set to minimize in PROMETHEE, while the social and technological were set to maximize. Overall, four sub-scenarios were examined for each of the two scenarios by implementing a sensitivity analysis according to various weights of the criteria.

3.1. Scenario 1

The positive, negative, and net flows for Scenario 1 are presented in Table 3, with all weights being equal (25%). Based on the results, it was observed that anaerobic digestion

## Page 13

has the biggest net flow produced, thus gaining the first place in the ranking, while incineration, gasification, and pyrolysis hold the second, third, and fourth places, respectively.

Table 3. Positive, negative, and net flows for Scenario 1.

| Technology                | Phi | Phi+ | Phi- | Ranking |
|--------------------------|-----|------|------|---------|
| Anaerobic digestion      | 0.8333 | 0.9167 | 0.0833 | 1       |
| Incineration              | 0.1667 | 0.5833 | 0.4167 | 2       |
| Gasification             | -0.3333 | 0.3333 | 0.6667 | 3       |
| Pyrolysis                | -0.6667 | 0.1667 | 0.8333 | 4       |

In Figures 10–13, the relative rankings of the four technologies, depicted as dimensionless quantities, are presented when special emphasis, in the form of weight, is given to each of the four criteria. More specifically, in Figure 10, an increased weight was assigned to the economic criterion, i.e., 40%, while the rest of the criteria were adjusted to 20% each. In this example, anaerobic digestion becomes the most preferable technology with quite some difference compared to the other methods, while pyrolysis is ranked as the least preferable. This is expected when emphasis is put on the economic criterion since anaerobic digestion is far less costly, based on the CAPEX data presented in Table 2.

Figure 10. Sensitivity analysis of Scenario 1 by adjusting the weight of the economic criterion to 40%.

Figure 11. Sensitivity analysis of Scenario 1 by adjusting the weight of the environmental criterion to 47%.

## Page 14

Figure 12. Sensitivity analysis of Scenario 1 by adjusting the weight of the social criterion to 63%.

Figure 13. Sensitivity analysis of Scenario 1 by adjusting the weight of the technological criterion to 50%.

In Figure 11, increased weight in the environmental criterion was assigned to 47%, while the rest of the criteria were adjusted to 18% each. In this example, anaerobic digestion remains the most preferable technology, while gasification barely surpasses incineration, and pyrolysis ranks last. This is expected when emphasis is put on the environmental criterion, since gasification is the most environmentally friendly technology compared to incineration.

Public opinion, as reflected in the public survey, favored incineration as a WtE technology. This can be highlighted when increasing the weight of the social criterion. In fact, if the social criterion is increased substantially, e.g., at 63%, then incineration becomes the most preferable technology, outperforming anaerobic digestion, as depicted in Figure 12. It is notable that in this case, gasification was the least preferred, despite outperforming pyrolysis in the collected data for the economic, environmental, and technological criteria, due to the fact that it was less preferred by the public.

Considering the social criterion, it was shown that the public was generally positively inclined towards the energy valorization of waste in Greece, with minimal differences among the selected technologies. From the data analysis on the responses, about 57% of the responders considered WtE implementation as necessary and 39% held a positive stance. As far as the knowledgeableability of the technologies, most of the responders had a clear understanding of incineration and anaerobic digestion (34% and 44%, respectively) compared to gasification and pyrolysis (26% and 30%, respectively). Among the benefits of WtE technologies, a reduction in waste volume, environmental pollution, and decarbonization ranked to the top of the responses (57%, 54%, and 45%, respectively). Considering the disadvantages, 33% replied that there would be none, 30% would argue that they pose a threat to public health due to harmful emissions, and 28% would emphasize the aesthetic degradation of landscape. Finally, 38.3% of the responders showed no, little, or very little

## Page 15

trust in anti-pollution control and auditing procedures, while 40.7% remained neutral and 38.3% were generally positively inclined.

Finally, in the last case of Scenario 1 (Figure 13), the weight of the technological criterion was set to 50% while the rest were adjusted to 17%. As it is shown, anaerobic digestion remains the most preferable option with quite some difference from the rest, as in the first case of Scenario 1. This is expected since the mostly costly technologies are usually less applicable at a large scale.

3.2. Scenario 2

The positive, negative, and net flows for Scenario 2 are depicted in Table 4, with all weights being equal (25%). Based on the results, anaerobic digestion and incineration ranked first and second, respectively, as in Scenario 1 (Table 3), while gasification and pyrolysis shared the last place in the ranking, with equal positive, negative, and net flows.

Table 4. Positive, negative, and net flows for Scenario 2.

| Technology                | Phi | Phi+ | Phi- | Ranking |
|---------------------------|-----|------|------|---------|
| Anaerobic digestion       | 0.8333 | 0.9167 | 0.0833 | 1       |
| Incineration              | 0.1667 | 0.5833 | 0.4167 | 2       |
| Gasification             | -0.5  | 0.25  | 0.75  | 3       |
| Pyrolysis                | -0.5  | 0.25  | 0.75  | 4       |

In Figures 14–17, emphasis was given to the economic, environmental, social, and technological criterion, modifying the weights to 40%, 64%, 64%, and 50%, while the remaining were weighted equally for each case.

Figure 14. Sensitivity analysis of Scenario 2 by adjusting the weight of the economic criterion to 40%.

Figure 15. Sensitivity analysis of Scenario 2 by adjusting the weight of the environmental criterion to 64%.

## Page 16

Figure 16. Sensitivity analysis of Scenario 2 by adjusting the weight of the social criterion to 64%.

Figure 17. Sensitivity analysis of Scenario 2 by adjusting the weight of the technological criterion to 50%.

The results in this scenario differed slightly from Scenario 1. The experts’ ratings on the technologies’ economic performance were generally in accordance with the collected data in Scenario 1. A sensitivity analysis produced the following results. Whether emphasis was given to the economic, environmental, or technological criterion, anaerobic digestion ranked first, as in Scenario 1. However, public preference, as it is shown in Figure 11, favored incineration as the optimum choice over anaerobic digestion. Among thermochemical processes, pyrolysis was preferred in comparison to incineration and gasification, as the weight of the environmental criterion increased. As in Scenario 1, the increase in the weight of the social criterion to 63% favored incineration over anaerobic digestion. Finally, an increase in the weight of the technological criterion to 50%, as shown in Figure 17, ranked incineration as second, gasification as third, and pyrolysis last.

4. Discussion

Anaerobic digestion appeared to be the cheapest and most realistic option compared to the thermochemical processes, while gasification and pyrolysis are more expensive and early in their large-scale implementation for Greece, according to the experts’ opinion. Incineration represents a middle choice in terms of cost and realistic large-scale application, with a significant portion of the cost attributed to anti-pollution technology. Additionally, a strong correlation was noted between the investment cost and the capacity of anaerobic digestion and incineration units, as shown in Figures 3 and 4. Anaerobic digestion and incineration are more widespread, with the former developing in recent years, even in

## Page 17

Greece. Furthermore, in these two technologies, social consensus seems to be achieved. Public predisposition towards incineration and anaerobic digestion was generally positive compared to the other two. An important preference criterion and a key factor in the NIMBY syndrome is the level of trust in pollution control procedures, while at the same time, the general attitude towards energy production from waste is positive. In conclusion, the public perception of the technologies under consideration is characterized as positive [71].

Matters of technological hysteresis in Greece should be addressed in order to implement these technologies in large-scale applications. Most cases of the large-scale application of gasification, pyrolysis, and a combination (Thermoselect method) come from Japan [28] in widely known commercial plants. Italy also utilizes pyrolysis, although not at a large scale, but many plants involve the mass-burning of MSW. With the exception of Finland (Metso Lahti), gasification is not widely used in Europe [28].

Additionally, there is a notable gap in LCA studies related to energy production from MSW on a large scale, as revealed by the literature review carried out by the authors [41,42]. This fact poses a future challenge in the research field. However, the expert responses generally aligned with the ranking derived from the processing of data in PROMETHEE in Scenario 1, indicating incineration with energy recovery as the most polluting process, anaerobic digestion as the most environmentally friendly, and gasification and pyrolysis in the middle.

Multi-criteria analysis identified anaerobic digestion as the optimal choice in most cases. Incineration and gasification differed minimally in the produced rankings, with the former maintaining a slight lead over the latter, except when the weight of the social criterion increased. If greater emphasis were to be placed on environmental protection, Refuse-Derived Fuel (RDF) gasification could be combined with anaerobic digestion, provided the appropriate technology is developed, while if emphasis is placed on social consensus, the combination of incineration and anaerobic digestion becomes preferable. These conclusions are also confirmed by the scenario analysis based on expert opinions. The preference of anaerobic digestion over other alternatives, in an MCDA framework, was highlighted in previous works, as in [17], where it was ranked 1st among five WtE technologies, outranking Landfill Gas Energy (LFG), incineration, TPS Thermiska Gasification, and Columbus Battelle gasification, mainly due to its higher performance in the environmental and economic criteria. In [16], anaerobic digestion was compared with Incineration, gasification, and pyrolysis, using the “Simple Multi Attribute Rating Technique Exploiting Ranks” (SMARTER) methodology, where it was shown to be the preferred option due to greater flexibility in small- and large-scale applicability and the high calorific value of biogas.

The combination of anaerobic digestion with thermochemical processes is reinforced by the fact that biochemical processes only affect the biodegradable fraction of waste, while materials with a high calorific value, such as plastic, paper, etc., could undergo thermochemical processing if they arise as RDF from mechanical processing facilities. The co-generation of electricity and heat is also considered a sustainable practice in the field of energy production from waste, achieving greater efficiency cumulatively. Furthermore, considering special streams, such as plastic, recent technological research further enhances regeneration for this type of waste [72].

Finally, the importance of establishing a methodological framework for a multi-criteria analysis for waste-to-energy methods, with specific and clear stages, should be emphasized. This framework should serve as a useful tool in the research process, avoiding gaps where critical aspects of the subject under consideration are overlooked.

5. Conclusions

The maximization of the efficiency of waste resources is strongly related to the optimal management of energy resources in order to establish a sustainable energy system for the greatest societal benefit, a vital issue for sustainable development. Undoubtedly, there are numerous technical specifications and uncertainties in the complex problem of selecting

## Page 18

the necessary mixture of WtE technologies for a real case under consideration. In this light, MCDA presents a strong capability to reproduce local or regional characteristics and processes and "imprint" them for the quantification of the economic, environmental, social, and technological performances of alternative WtE technological solutions and management strategies. Decision makers are advised to approach a WtE management problem considering MCDA principles in order to make better informed decisions and to put forward technological solution hierarchies tailored to local and regional characteristics, taking into account the local energy mix, treatment conditions, and efficiency. It is the author's strong belief that when WtE solutions are implemented through a multi-criteria framework, both a rational waste-treating strategy and low-carbon-footprint energy production can be accomplished simultaneously.

In this paper, a generic methodological framework to assess WtE technologies based on the PROMETHEE approach has been proposed. The method focused on large-scale applicability and social preference, adopting economic, environmental, social, and technological criteria. A combination of data sources was selected, including the scientific literature, a public survey, and an expert's opinion survey, providing alternative indices and data sources for the economic and environmental criteria and enriching the methodology with the input of location-specific data. The applicability of the methodology has been demonstrated for two different scenarios and four WtE technologies analyzed at a national level for the case of Greece. The results showed that Anaerobic Digestion is considered as the most preferable choice due to the cost effectiveness and lower environmental burden compared to gasification, pyrolysis, and incineration. More specifically, when all the criteria are evaluated with equal weights, anaerobic digestion greatly outperforms incineration (net flow 0.833 versus 0.1667), while incineration only becomes the most preferred choice if the social criterion is in high focus (i.e., over 63% weight).

The validity of the methodology was explored via sensitivity analysis for both scenarios. The application of the method for the case of Greece emphasized the need for an assessment of the large-scale applicability of WtE technologies, but also of the technology concerns, preferences, and public consensus.

**Supplementary Materials:** The following supporting information can be downloaded at: https://www.mdpi.com/article/10.3390/en17122971/s1, Criteria and data collection. Table S1. Question format for the large-scale application of technologies.

**Author Contributions:** Conceptualization, C.V.; Methodology, C.M.; Investigation, C.M.; data curation, C.M. and C.T.; Writing—original draft preparation, C.M. and C.T.; Writing—review and editing, A.V.M.; Supervision, C.V. All authors have read and agreed to the published version of the manuscript.

**Funding:** This research received no external funding.

**Data Availability Statement:** The data presented in this study are available on request from the corresponding author.

**Conflicts of Interest:** The authors declare no conflicts of interest.

**References**

1. Kaza, S.; Yao, L.C.; Bhada-Tata, P.; Van Woerden, F. What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050; World Bank Publications: Chicago, IL, USA, 2018.

2. Abdallah, M.; Shanableh, A.; Arab, M.; Shabib, A.; Adghim, M.; El-Sherbiny, R. Waste to energy potential in middle income countries of MENA region based on multi-scenario analysis for Kafr El-Sheikh Governorate, Egypt. J. Environ. Manag. 2019, 232, 58–65. [CrossRef] [PubMed]

3. Klinghoffer, N.B.; Castaldi, M.J. Gasification and pyrolysis of municipal solid waste (MSW). In Waste to Energy Conversion Technology; Elsevier Ltd.: Amsterdam, The Netherlands, 2013; pp. 146–176. [CrossRef]

4. Vlachokostas, C.; Michailidou, A.V.; Achilles, C. Multi-Criteria Decision Analysis towards promoting Waste-to-Energy Management Strategies: A critical review. Renew. Sustain. Energy Rev. 2021, 138, 110563. [CrossRef]

5. Almanaseer, N.; Abbassi, B.; Dunlop, C.; Friesen, K.; Nestico-Semianiw, E. Multi-Criteria Analysis of Waste-to-Energy Technologies in Developed and Developing Countries. Environ. Res. Eng. Manag. 2020, 76, 32–43. [CrossRef]

## Page 19

6. Hoang, N.H.; Fogarassy, C. Sustainability Evaluation of Municipal Solid Waste Management System for Hanoi (Vietnam)—Why to Choose the 'Waste-to-Energy' Concept. Sustainability 2020, 12, 1085. [CrossRef]
7. Hoang, G.M.; Fujiwara, T.; Phu, T.S.P.; Nguyen, L.D. Sustainable solid waste management system using multi-objective decision-making model: A method for maximizing social acceptance in Hoi An city, Vietnam. Environ. Sci. Pollut. Res. 2018, 26, 34137-34147. [CrossRef] [PubMed]
8. Coban, A.; Ertis, I.F.; Cavdaroglu, N.A. Municipal solid waste management via multi-criteria decision making methods: A case study in Istanbul, Turkey. J. Clean. Prod. 2018, 180, 159-167. [CrossRef]
9. Inglezakis, V.J.; Moustakas, K.; Khamitova, G.; Tokmurzin, D.; Sarbassov, Y.; Rakhmatulina, R.; Serik, B.; Abikak, Y.; Poulopoulos, S.G. Current municipal solid waste management in the cities of Astana and Almaty of Kazakhstan and evaluation of alternative management scenarios. Clean Technol. Environ. Policy 2018, 20, 503-516. [CrossRef]
10. Tan, S.T.; Ho, W.S.; Hashim, H.; Lee, C.T.; Taib, M.R.; Ho, C.S. Energy, economic and environmental (3E) analysis of waste-to-energy (WTE) strategies for municipal solid waste (MSW) management in Malaysia. Energy Convers. Manag. 2015, 102, 111-120. [CrossRef]
11. Afgan, N.H.; Carvalho, M.G. Multi-Criteria Assessment of New and Renewable Energy Power Plants. 2002. Available online: www.elsevier.com/locate/energy (accessed on 3 April 2024).
12. Kheybari, S.; Rezaie, F.M.; Naji, S.A.; Najafi, F. Evaluation of energy production technologies from biomass using analytical hierarchy process: The case of Iran. J. Clean. Prod. 2019, 232, 257-265. [CrossRef]
13. Thengane, S.K. Assessment of Different Technologies for Managing Yard Waste Using Analytic Hierarchy Process. Process Integr. Optim. Sustain. 2019, 3, 255-272. [CrossRef]
14. Fetanat, A.; Mofid, H.; Mehrannia, M.; Shafipour, G. Informing energy justice based decision-making framework for waste-to-energy technologies selection in sustainable waste management: A case of Iran. J. Clean. Prod. 2019, 228, 1377-1390. [CrossRef]
15. Alsabbagh, M. Mitigation of CO2e Emissions from the Municipal Solid Waste Sector in the Kingdom of Bahrain. Climate 2019, 7, 100. [CrossRef]
16. Khan, I.; Kabir, Z. Waste-to-energy generation technologies and the developing economies: A multi-criteria analysis for sustainability assessment. Renew. Energy 2020, 150, 320-333. [CrossRef]
17. Khoshand, A.; Kamalan, H.; Rezaei, H. Application of analytical hierarchy process (AHP) to assess options of energy recovery from municipal solid waste: A case study in Tehran, Iran. J. Mater. Cycles Waste Manag. 2018, 20, 1689-1700. [CrossRef]
18. Achilles, C.; Vlachokostas, C.; Moussiopoulos, N.; Banias, G.; Kafetzopoulos, G.; Karagiannidis, A. Social acceptance for the development of a waste-to-energy plant in an urban area. Resour. Conserv. Recycl. 2011, 55, 857-863. [CrossRef]
19. Brans, J.P.; Vincke, P. Note—A Preference Ranking Organisation Method. Manag. Sci. 1985, 31, 647-656. [CrossRef]
20. Ishizaka, A.; Nemery, P. Multi-Criteria Decision Analysis: Methods and Software; Wiley: Chichester, UK, 2013.
21. Taherdoost, H. Using PROMETHEE Method for Multi-Criteria Decision Making: Applications and Procedures. Iris J. Econ. Bus. Manag. 2023, 1. [CrossRef]
22. Aleluia, J.; Ferrão, P. Assessing the costs of municipal solid waste treatment technologies in developing Asian countries. Waste Manag. 2017, 69, 592-608. [CrossRef] [PubMed]
23. Katsanevakis, I.; Malamakis, A.; Perkoulidis, G.; Tsatsarelis, T. Evaluation of Municipal Solid Waste by Energy Point of View and the Perspectives of Application in Region of Central Macedonia; Technical Chamber of Greece: Thessaloniki, Greece, 2010; pp. 31, 55.
24. Langen, M.; Mitchinson, J. Processing of municipal solid waste before anaerobic digestion—Qualities, capex and OPEX of case studies. In Proceedings of the 15th European Biosolids and Organic Resources Conference, Leeds, UK, 15-17 November 2010.
25. Mckendry, P. Overview of Anaerobic Digestion and Power and Gas to Grid Plant CAPEX and OPEX Costs. Int. J. Bioprocess. Biotech. 2018, 2, 109. [CrossRef]
26. Fernández-González, J.M.; Grindlay, A.L.; Serrano-Bernardo, F.; Rodríguez-Rojas, M.I.; Zamorano, M. Economic and environmental review of Waste-to-Energy systems for municipal solid waste management in medium and small municipalities. Waste Manag. 2017, 67, 360-374. [CrossRef]
27. Aracil, C.; Haro, P.; Fuentes-Cano, D.; Gómez-Barea, A. Implementation of waste-to-energy options in landfill-dominated countries: Economic evaluation and GHG impact. Waste Manag. 2018, 76, 443-456. [CrossRef] [PubMed]
28. Panepinto, D.; Zanetti, M. Technical and environmental comparison among different municipal solid waste management scenarios. Sustainability 2021, 13, 3167. [CrossRef]
29. Satiada, M.A.; Calderon, A. Comparative analysis of existing waste-to-energy reference plants for municipal solid waste. Clean. Environ. Syst. 2021, 3, 100063. [CrossRef]
30. Zaman, A.U. Life cycle assessment of pyrolysis-gasification as an emerging municipal solid waste treatment technology. Int. J. Environ. Sci. Technol. 2013, 10, 1029-1038. [CrossRef]
31. Arafat, H.A.; Ijjakli, K.; Ahsan, A. Environmental performance and energy recovery potential of five processes for municipal solid waste treatment. J. Clean. Prod. 2015, 105, 233-240. [CrossRef]
32. Evangelisti, S.; Tagliaferri, C.; Clift, R.; Lettieri, P.; Taylor, R.; Chapman, C. Life cycle assessment of conventional and two-stage advanced energy-from-waste technologies for municipal solid waste treatment. J. Clean. Prod. 2015, 100, 212-223. [CrossRef]
33. Ramos, A.; Teixeira, C.A.; Rouboa, A. Assessment study of an advanced gasification strategy at low temperature for syngas generation. Int. J. Hydrogen Energy 2018, 43, 10155-10166. [CrossRef]

## Page 20

34. Zhou, Z.; Tang, Y.; Dong, J.; Chi, Y.; Ni, M.; Li, N.; Zhang, Y. Environmental performance evolution of municipal solid waste management by life cycle assessment in Hangzhou, China. J. Environ. Manag. 2018, 227, 23–33. [CrossRef]  
35. Dong, J.; Tang, Y.; Nzihou, A.; Chi, Y.; Weiss-Hortala, E.; Ni, M. Life cycle assessment of pyrolysis, gasification and incineration waste-to-energy technologies: Theoretical analysis and case study of commercial plants. Sci. Total Environ. 2018, 626, 744–753. [CrossRef]  
36. Ahamed, A.; Yin, K.; Ng, B.J.H.; Ren, F.; Chang, V.W.-C.; Wang, J.-Y. Life cycle assessment of the present and proposed food waste management technologies from environmental and economic impact perspectives. J. Clean. Prod. 2016, 131, 607–614. [CrossRef]  
37. Khoo, H.H. Life cycle impact assessment of various waste conversion technologies. Waste Manag. 2009, 29, 1892–1900. [CrossRef] [PubMed]  
38. Mayer, F.; Bhandari, R.; Gáth, S.A. Life cycle assessment on the treatment of organic waste streams by anaerobic digestion, hydrothermal carbonization and incineration. Waste Manag. 2021, 130, 93–106. [CrossRef] [PubMed]  
39. ISO 14040; Environmental Management—Life Cycle Assessment—Principle and Framework. International Standard: Geneva, Switzerland, 2006.  
40. Leme, M.M.V.; Rocha, M.H.; Lora, E.E.S.; Venturini, O.J.; Lopes, B.M.; Ferreira, C.H. Techno-economic analysis and environmental impact assessment of energy recovery from Municipal Solid Waste (MSW) in Brazil. Resour. Conserv. Recycl. 2014, 87, 8–20. [CrossRef]  
41. Mayer, F.; Bhandari, R.; Gáth, S. Critical review on life cycle assessment of conventional and innovative waste-to-energy technologies. Sci. Total Environ. 2019, 672, 708–721. [CrossRef] [PubMed]  
42. Dastjerdi, B.; Strezov, V.; Rajaeifar, M.A.; Kumar, R.; Behnia, M. A systematic review on life cycle assessment of different waste to energy valorization technologies. J. Clean. Prod. 2021, 290, 25. [CrossRef]  
43. Houghton, J.T. Climate Change 1995: The Science of Climate Change; Cambridge University Press: Cambridge, UK, 1996.  
44. Coventry, Z.A.; Tize, R.; Karunanithi, A.T. Comparative life cycle assessment of solid waste management strategies. Clean. Technol. Environ. Policy 2016, 18, 1515–1524. [CrossRef]  
45. Jeswani, H.K.; Azapagic, A. Assessing the environmental sustainability of energy recovery from municipal solid waste in the UK. Waste Manag. 2016, 50, 346–363. [CrossRef]  
46. Menikpura, S.N.M.; Sang-Arun, J.; Bengtsson, M. Assessment of environmental and economic performance of Waste-to-Energy facilities in Thai cities. Renew. Energy 2016, 86, 576–584. [CrossRef]  
47. Chhabra, V.; Parashar, A.; Shastri, Y.; Bhattacharya, S. Techno-economic and life cycle assessment of pyrolysis of unsegregated urban municipal solid waste in India. Ind. Eng. Chem. Res. 2021, 60, 1473–1482. [CrossRef]  
48. Ouedraogo, A.S.; Frazier, R.S.; Kumar, A. Comparative life cycle assessment of gasification and landfilling for disposal of municipal solid wastes. Energies 2021, 14, 7032. [CrossRef]  
49. Wang, J.; Okopi, S.I.; Ma, H.; Wang, M.; Chen, R.; Tian, W.; Xu, F. Life cycle assessment of the integration of anaerobic digestion and pyrolysis for treatment of municipal solid waste. Bioresour. Technol. 2021, 338, 125486. [CrossRef] [PubMed]  
50. Assefa, G.; Frostell, B. Social sustainability and social acceptance in technology assessment: A case study of energy technologies. Technol. Soc. 2007, 29, 63–78. [CrossRef]  
51. OECD. Environmental Performance Reviews: Greece 2020. In OECD Environmental Performance Reviews; OECD: Paris, France, 2020. [CrossRef]  
52. DIRECTIVE (EU) 2018/851 OF THE EUROPEAN PARLIAMENT AND OF THE COUNCIL of 30 May 2018 Amending Directive 2008/98/EC on Waste. Available online: https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32018L0851 (accessed on 27 March 2024).  
53. Vlachokostas, C. Closing the Loop Between Energy Production and Waste Management: A Conceptual Approach Towards Sustainable Development. Sustainability 2020, 12, 5995. [CrossRef]  
54. ISWA. White Book on Energy-from-Waste (EfW); ISWA: Rotterdam, NL, USA, 2022.  
55. Silva, M.G.; Przybysz, A.L.; Piekarski, C.M. Location as a key factor for waste to energy plants. J. Clean. Prod. 2022, 379, 134386. [CrossRef]  
56. Manousaki, I.; Konstandakopoulou, F. Environmental appraisal of alternative municipal solid waste management scenarios: The case of Chania, Greece. Prog. Ind. Ecol. Int. J. 2018, 12, 345–360. [CrossRef]  
57. Zitouni-Petrogianni, A.; Voutsas, E. Modeling, Optimization and Cost Analysis of Municipal Solid Waste Treatment with Plasma Gasification. Environ. Process. 2021, 8, 747–767. [CrossRef]  
58. Alatzas, S.; Moustakas, K.; Malamis, D.; Vakalis, S. Biomass potential from agricultural waste for energetic utilization in Greece. Energies 2019, 12, 1095. [CrossRef]  
59. Aravani, V.P.; Papadakis, V.G. Technoeconomic assessment for the viable exploitation of biomass residues by an innovative pyrolysis-anaerobic digestion processing plant. Environ Res 2024, 243, 117835. [CrossRef]  
60. Moya, D.; Aldás, C.; López, G.; Kaparaju, P. Municipal solid waste as a valuable renewable energy resource: A worldwide opportunity of energy recovery by using Waste-To-Energy Technologies. Energy Procedia 2017, 134, 286–295. [CrossRef]  
61. Singh, R.P.; Tyagi, V.V.; Allen, T.; Ibrahim, M.H.; Kothari, R. An overview for exploring the possibilities of energy generation from municipal solid waste (MSW) in Indian scenario. Renew. Sustain. Energy Rev. 2011, 15, 4797–4808. [CrossRef]  
62. Kumar, A.; Samadder, S.R. A review on technological options of waste to energy for effective management of municipal solid waste. Waste Manag. 2017, 69, 407–422. [CrossRef]

## Page 21

63. Lombardi, L.; Carnevale, E.; Corti, A. A review of technologies and performances of thermal treatment systems for energy recovery from waste. Waste Manag. 2015, 37, 26–44. [CrossRef] [PubMed]
64. Sipra, A.T.; Gao, N.; Sarwar, H. Municipal solid waste (MSW) pyrolysis for bio-fuel production: A review of effects of MSW components and catalysts. Fuel Process. Technol. 2018, 175, 131–147. [CrossRef]
65. Rulkens, W. Sewage sludge as a biomass resource for the production of energy: Overview and assessment of the various options. Energy Fuels 2008, 22, 9–15. [CrossRef]
66. Surendra, K.C.; Takara, D.; Hashimoto, A.G.; Khanal, S.K. Biogas as a sustainable energy source for developing countries: Opportunities and challenges. Renew. Sustain. Energy Rev. 2014, 31, 846–859. [CrossRef]
67. Sevillano, C.A.; Pesantes, A.A.; Carpio, E.P.; Martínez, E.J.; Gómez, X. Anaerobic digestion for producing renewable energy-the evolution of this technology in a new uncertain scenario. Entropy 2021, 23, 145. [CrossRef] [PubMed]
68. Shen, Y. A review on hydrothermal carbonization of biomass and plastic wastes to energy products. Biomass Bioenergy 2020, 134, 105479. [CrossRef]
69. Yu, S.; He, J.; Zhang, Z.; Sun, Z.; Xie, M.; Xu, Y.; Bie, X.; Li, Q.; Zhang, Y.; Sevilla, M.; et al. Towards Negative Emissions: Hydrothermal Carbonization of Biomass for Sustainable Carbon Materials. Adv. Mater. 2024, 36, 2307412. [CrossRef]
70. Yu, S.; Zhao, P.; Liu, M.-Q.; Gao, Y.; Li, Q.-H.; Zhang, Y.-G.; Zhou, H. Effects of decoupled temperature and pressure on the hydrothermal process of lignin. RaniiaoHuaxueXuebaoJ. Fuel Chem. Technol. 2023, 51, 1106–1113. [CrossRef]
71. Vlachokostas, C.; Achilles, C.; Michailidou, A.V.; Tsegas, G.; Moussipoulos, N. Externalities of energy sources: The operation of a municipal solid waste-to-energy incineration facility in the greater Thessaloniki area, Greece. Waste Manag. 2020, 113, 351–358. [CrossRef]
72. Yu, S.; Li, Q.; Zhang, Y.; Zhou, H. New possibility for PET plastic recycling by a tailored hydrolytic enzyme. Green Energy Environ. 2024, 9, 163–195. [CrossRef]

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content.

