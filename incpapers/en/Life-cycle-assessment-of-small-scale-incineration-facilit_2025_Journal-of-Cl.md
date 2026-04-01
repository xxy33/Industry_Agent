## Page 1

Life cycle assessment of small-scale incineration facilities: Reducing environmental burdens in underdeveloped areas

Nanlin Liao<sup>a,b</sup>, Fan Lü<sup>a,c</sup>, Xiaojing Li<sup>a,b</sup>, Hua Zhang<sup>a,c</sup>, Pinjing He<sup>a,c, *</sup>

<sup>a</sup> Institute of Waste Treatment and Reclamation, College of Environmental Science and Technology, Tongji University, No. 1239 Siping Road, Shanghai, 200092, PR China  
<sup>b</sup> State Key Laboratory of Pollution Control and Source Reuse, Tongji University, No. 1239 Siping Road, Shanghai, 200092, PR China  
<sup>c</sup> Shanghai Institute of Pollution Control and Ecological Security, Shanghai, 200092, PR China

A R T I C L E I N F O

Handling Editor: Jian Zuo

Keywords:
Life cycle assessment  
Waste management  
Small-scale incineration  
Open burning  
Sustainability  
Underdeveloped areas

A B S T R A C T

Mismanagement of solid waste in underdeveloped areas causes severe hazards on the environment and human health. Mature waste technologies are still not available in these areas due to the shortages of funds and expertise. Small-scale incineration is one promising waste technology to solve the dilemma. However, there is still doubt in the environment aspects of it. Therefore, this study examines the environmental impacts of small-scale incineration using attributional life cycle assessment (LCA) based on field and literature data. The analysis encompasses waste generation, collection and transportation, auxiliary materials and energy, and pollution emissions, with calculations performed on a novel Python-based LCA tool integrating Monte Carlo methods and global sensitivity analysis. Two scenarios are set up, S0 for small-scale incineration alone and S1 for switching from open burning to small-scale incineration. The functional unit is treating 1 tonne waste. The results show that although average performances of small-scale incineration are worse than those of Waste-to-Energy (WtE) incineration, it has the potential to be improved to reach the same level of WtE. When compared to open burning, small-scale incineration shows substantial advantages environmentally. The sensitivity analysis identifies pollution emission and auxiliary materials and energy consumptions the most sensitive factors and finds emissions of black carbon, direct fossil CO₂, arsenic, mercury, NOx et al. the most sensitive parameters. Based on these findings, new standard limits emphasizing on aforementioned pollutants and pollutants derived directly from waste contents are proposed to better regulate the operation of small-scale incineration facilities.

1. Introduction

Mismanagement of waste in underdeveloped areas still exists. 38% of the total waste generated globally was estimated uncontrolled in 2020, which was either dumped or open burnt (United Nations Environment Programme.S.W.A., 2024). Dumped waste is a breeding ground for pests and fires and open waste burning releases airborne pollutants such as polychlorinated dibenzodioxins (PCDD) and black carbon, which all cause hazards to human and planetary health (Arctic Council, 2021; United Nations Environment Programme.S.W.A., 2024). Waste mismanagement is suggested to cause 400,000 to 1 million deaths in underdeveloped countries (Williams et al., 2019). Establishing an effective municipal solid waste management system in these regions at an early stage is of great practical significance. However, due to shortage of funds, as well as lack of technology and expertise (Gómez-Sanabria et al., 2022), mature waste management infrastructures, e.g., sanitary landfill sites, waste-to-energy (WtE) plants, etc., are not available in these areas for a long time in the future. In this context, some cheaper and easier technologies have been applied to alleviate the pressure; small-scale incineration is one of them.

Small-scale incineration facilities are often with a capacity between 5 and 120 tonnes waste per day (Sarbatly and Sariau, 2022) and can meet the “3T + E” (Time, Turbulence, and Temperature, plus Extra air) requirements of an incineration process and are equipped with air pollution control (APC) systems (Jiang et al., 2022). Compared to the large WtE incineration facilities, they require less investment, lower operational cost (Sarbatly and Sariau, 2022) due to fewer crews for facilities

* Corresponding author. Institute of Waste Treatment and Reclamation, College of Environmental Science and Technology, Tongji University, No. 1239 Siping Road, Shanghai, 200092, PR China.  
E-mail addresses: 1910523@tongji.edu.cn (N. Liao), lvfan.rhodea@tongji.edu.cn (F. Lü), 2130542@tongji.edu.cn (X. Li), zhanghua_tj@tongji.edu.cn (H. Zhang), solidwaste@tongji.edu.cn (P. He).  
https://doi.org/10.1016/j.jclepro.2025.144747  
Received 23 September 2024; Received in revised form 9 January 2025; Accepted 10 January 2025  
Available online 11 January 2025  
0959-6526/© 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

small-scale incineration facilities in a more comprehensive way and rediscuss its role on the waste management, especially in underdeveloped areas.

In this study, we utilize life cycle assessment (LCA) to quantify the environmental impacts of small-scale incineration facilities. To reflect the real application backgrounds of such facilities, we choose open burning as the reference case. To cover the performances of them as much as possible, we integrate on-site survey data from the aforementioned facility and literature data from previous research. We also use Monte Carlo method and global sensitivity analysis to determine key influencing factors and parameters. The results will bring better understanding on the environmental performances of small-scale incineration facilities. They will also be useful to guide the operation of such facilities and provide policy references for local authorities and for underdeveloped areas.

2. Materials and methods

2.1. Introduction of the incineration facilities

The incineration facilities in this study are with the capacity between 5 and 50 tonne waste per day as we investigated and also reported by other researchers. The capacities of facilities are decided according to the population density and topography. The workflow of these facilities is exemplified in Fig. 1 (the alternative case). Waste is first collected and transported to a storage pit for temporary storage. Then a crane grabs and throw it into the incineration furnace from the top. A two-gate input device is applied to avoid the release of flue gas. Then the input waste goes through a mixed process of gasification, pyrolysis and combustion. Part of water is evaporated and part of waste organic matter is pyrolyzed and gasified while going down by the hot flue gas generated at the bottom, where waste is aerated, ignited and combusted. Small particles generated also get trapped by the waste layer. The sieved flue gas then flows to the second combustion chamber with syngas and is mixed with air and completely combusted. The temperature in the second combustion chamber is over 850 °C and the retention time for the syngas is over 2 s to destroy dioxins. Selective non-catalytic reduction technology is selected for denitrification of the flue gas, and urea solution is sprayed.

List of abbreviations

A&F – agricultural and forestry waste  
AM – auxiliary materials  
APC – air pollution control  
BKG – background system for auxiliary materials production  
CI – small-scale incineration  
CT – collection and transport  
ELEC – background system for electricity production  
GWP – global warming potential  
HTP – human toxicity potential  
LCA – life cycle assessment  
OB – open burning  
PE – pollution emissions  
PMF – particulate matter formation potential  
S0 – basic scenario, small-scale incineration  
S1 – comparative scenario, switching from open burning to small-scale incineration  
WF – waste fractions  
WtE – waste to energy

and fleets, as well as shorter distance for waste collection and transport.

Small-scale incineration facilities typically emit higher levels of pollutants, e.g., dioxins and heavy metals emissions (Lei, 2018; Yan et al., 2018; Yang et al., 2019), compared to WtE facilities. The higher emission levels can be ascribed to discontinuous feeding, unstable operation of APC system, etc. (Li et al., 2024; Yan et al., 2018). Small-scale incineration seems infeasible in environmental perspective. Nevertheless, separate cases are not evidences strong enough to reject a technology and it is not justified to compare with WtE facilities as areas adopting small-scale incineration facilities usually have no sound waste management infrastructures. In addition, recent data from a small-scale facility with online monitor systems in Hanzhong city, Shaanxi Province, China show that the pollutant emissions (including dioxins and heavy metals) could be consistent with WtE incineration facilities. Therefore, it is necessary to explore the environmental performances of

## Page 3

into the second combustion chamber. Flue gas then flows through a deacidification tower to remove acids and to be quenched to avoid regeneration of dioxins. In this tower, flue gas goes in at the bottom and NaOH solution is sprayed at the top. Then it goes through the heat exchanger to heat up the intake air going into the second combustion chamber and the furnace. Finally, CaO and \( \text{Na}_2\text{CO}_3 \) and powder activated carbon are sprayed into the flue gas and the mixture flows through a bag filter. The flue gas is driven by an induced draft fan at the very end and then discharged into the atmosphere through the stack. The fly ash is collected from the neutralizing reactor and bag filter and chelated by adding chelating agents such as ethylenediaminetetraacetic acid (EDTA) or diethylenetriaminepentaacetic acid (DTPA) to reduce the bioavailability and environmental toxicity of the metals. The heavy metals in fly ash will be removed after chelation. Then, it is sent outside the facilities with bottom ash to landfilling. The leachate and waste wastewater from APC system are back spray into the furnace and no aqueous discharge happens as claimed by the contractors and operators of the facilities.

No resource recovery, including energy and materials, is considered due to the high capital investment and the difficulty to valorize the recovered products in the local areas. The workflows of those facilities are similar to the WtE incineration facilities but without recovery.

2.2. Goal and scope definition

The goal of this study is to investigate the life cycle environmental impacts of small-scale incineration, as well as comparing it with open burning method. Therefore, two scenarios were set up: the basic scenario (S0), which examines the environmental impacts of small-scale incineration in isolation, and the comparative scenario (S1), which evaluates the environmental impacts of transitioning from open burning to small-scale incineration.

There are two types of LCA, the attributional LCA and consequential LCA, which differ primarily in their objectives, system boundaries, and data usage (Weidema et al., 2018; Yang, 2016). Attributional LCA focuses on quantifying the environmental impacts of a product or system based on current or historical data, using fixed system boundaries and average data. It is commonly used for reporting, product labeling, and analyzing the status quo. In contrast, consequential LCA evaluates the potential environmental changes resulting from decisions or policy shifts. It uses dynamic system boundaries and marginal data to capture indirect effects, such as market responses and supply chain adjustments. It is often applied in policy assessment, strategic decision-making, and forecasting future impacts.

The functional unit for the system is combusting one tonne domestic solid waste. An attributional life cycle assessment method was adapted and average data for the pollution emissions from field investigations and literatures during the temporal scope were used. The boundary for the studied system is shown in Fig. 1. The top part is the reference case where domestic waste is open burnt. The bottom part is the small-scale incineration with flue gas cleansing. Direct emissions and consumptions for auxiliary materials and energy in the whole life cycle were included.

The subsystem for bottom ash and APC residue were excluded due to the unavailability of related data. The bottom ash is usually recovered as construction materials due to its relatively low concentration of contaminants (Juric et al., 2006; Silva et al., 2019; Stabile et al., 2019). The fly ash is taken as hazardous waste. However, it can also be recovered or landfilled as regular waste after removal of heavy metals, dioxins, and other pollutants (Ferreira et al., 2003; Zhang et al., 2021). In this study, both bottom ash and chelated fly ash were assumed landfilled as regular waste. However, the leaching process of them in the landfill site and the correspondent environmental impacts were not included due to the lack of data.

The studied small-scale incineration cases and the reference open burning cases were all divided into six modules, i.e., waste generation, collection and transportation, auxiliary materials/energy, background system for materials and electricity production, and pollution emissions (seen in Fig. S1), for the conveniences of compiling the inventory data and calculating the impact results. Direct emissions and consumptions for auxiliary materials and energy were then assigned to different modules to combined as different datasets, which was defined as factors (Laner et al., 2016). For open burning, no auxiliary materials and energy was consumed. Therefore, only factors related to the waste generation, collection and transportation, and pollution emissions were considered. For small-scale incineration case, all factors were considered, but factor related to waste generation was identical with that of open burning case. As a result, 6 factors were considered for S0 and 8 factors were considered for S1, and all the factors are listed in Table 1. For each factor, three alternatives were set to represent different situations of the scenarios. Combining all the factors and alternatives together, 729 and 6561 situations were setup for S0 and S1, separately.

2.3. Data for parameters and factors

Multiple datasets for the system parameters were obtained from field investigations and previous literatures on waste open burning and small-scale incineration. Three alternative values (maximum, minimum, and the mean values) were taken from these data for each parameter. As mentioned before, each parameter was assigned to a module and parameters assigned to the same module were combined as one factor.

Table 1
Explanations for factors and alternative datasets.

| Factors                  | Abbr. | Alternative 1 | Alternative 2 | Alternative 3 |
|---------------------------|-------|----------------|----------------|----------------|
| Waste fractions          | WF    | (WF1) Mixed collection | (WF2) Source separating organic fraction | (WF3) Source separating organic fractions and mixing with A&F waste |
| Collection & Transportation for open burning case | OBCT | (OB_D1) No collection. Burnt in backyard or household stoves | (OB_D2) Collected and burnt nearby | (OB_D3) Collected and burnt away from residents |
| Pollution emissions for open burning case | OBPE | (OB_PE1) Lower bound | (OB_PE2) Mean values | (OB_PE3) Upper bound |
| Collection & Transportation for small-scale incineration case | CICT | (CI_D1) Collected within a village | (CI_D2) Collected within a town | (CI_D3) Collected across towns |
| Auxiliary materials and energy for small-scale incineration case | CIAM | (CI_AM1) Lower bound | (CI_AM2) Mean values | (CI_AM3) Upper bound |
| Background system for material production | BKGD | (Dirty) “Dirty” system with emissions 50% higher than average | (Average) “Average” emissions from ECOINVENT database Version 3.9.1 | (Clean) “Clean” system with emissions 50% lower than average |
| Background system for energy production | ELEC | (2020) Chinese grid emission factor for year 2020 | (2030) Chinese grid emission factor for year 2030 | (2050) Chinese grid emission factor for year 2050 |
| Pollution emissions for small-scale incineration case | CIPE | (CI_PE1) Lower bound | (CI_PE2) Mean values | (CI_PE3) Upper bound |

Note: A&F – agricultural and forestry waste.

## Page 4

(Laner et al., 2016). The alternative values for each parameter are listed in Tables 1 – Tab. S8 in the supplementary information. Parameters in factor WF (Table 1) represents the waste fractions, which directly influence the emissions of pollution with carbon content. Those pollution in this study are input specific emissions (Bisinella et al., 2024) as they are determined by the input waste. Parameters in factors OBCT and CICT are the distances for the collection and transportation. Transport activity from ECOINVENT database is adopted, which includes the fuel consumption, road and vehicle attributions, etc. Parameters in factors OBPE and CIPE are the direct emissions of both cases that are not related to the input waste but are determined by the process (also called generic LCIs) (Bisinella et al., 2024). Parameters in factors CIAM are the consumptions of auxiliary materials and energy. Parameters in factor BKGD are the environmental impacts of producing auxiliary materials and energy. Activities for producing those materials are also taken from the ECOINVENT database, as listed in Table S5. Parameter in factor ELEC are the environmental impacts of producing electricity. Electricity is listed separately because it’s one of the most important components of the energy system and has a relatively clear developing roadmap (GEIDCO, 2021).

2.4. Impact assessment

The ReCiPe life cycle impact assessment model (Huijbregts et al., 2017) was selected to characterize the environmental impacts because it is one of the most widely recognized and applied models in waste LCA (Bisinella et al., 2024). In this model, 17 midpoint impact categories and 3 endpoint impact categories are covered. The 3 endpoint impact categories are derived from 17 midpoint categories using mid-to-endpoint factors. This model also provides characteristic factors for various pollutants, allowing pollutants with the same environmental impact to be represented by specific pollutant equivalents. Additionally, the model offers standardized scores for each impact category, facilitating the comparison of environmental impacts across different categories through normalized results.

In this study, we selected three midpoint impact categories whose normalized results were several orders of magnitude higher than those of other categories. The above choice does not imply that the excluded impact categories are considered unimportant, but it has been performed for the sake of a concise presentation of results. The selected impact categories were global warming potential (GWP), human toxicity potential (HTP), and particulate matter formation (PMF). The characterization factors for the three impact categories of emissions from this study were taken from the ReCiPe model. Whereas, the results for the three impact categories of auxiliary materials and energy were adopted from the ECOINVENT database (Version 3.9.1). All the characterization factors and results are listed in Table S9.

The environmental impact results can be calculated with Eq. (1). \( R^I \) is the result for \( i \)th impact category; \( M_j \) is the \( j \)th emissions or auxiliary materials/energy; \( CF_i^I \) is the characterization factor of the \( i \)th emission or auxiliary materials/energy for \( i \)th impact category. In our study, Eq. (1) was reformed to Eq. (2) to take the 8 factors into consideration. \( R \) is the environmental impact results matrix of \( c \) by \( r \) dimensions, where \( c \) is the number of cases and \( r \) is the number of impact categories. \( S \) is the module matrix of \( c \) by \( m \) dimensions, where \( m \) is the number of modules. \( E \) is the emission and materials matrix of \( m \) by \( f \) dimensions, where \( f \) is the number of emissions and consumptions of auxiliary materials and energy. \( E \) is the function of factors WF, CT (OBCT or CICT), AM and PE (OBPE or CIPE), as Eq. (3) shows. \( CF \) is the characterization factor matrix of \( f \) by \( r \) dimensions. \( CF \) is the functions of factors BKGD and ELEC, as Eq. (4) shows. The calculation was performed on a python program we developed.

\[
R^i = \sum_j M_j \times CF_j^i \quad \text{Eq. 1}
\]

\[
R_{c \times r} = S_{c \times m} \times E_{m \times f} \times CF_{f \times r} \quad \text{Eq. 2}
\]

\[
CF_{f \times r} = f_{cf} (BKGDD, ELEC) \quad \text{Eq. 4}
\]

2.5. Global sensitivity analysis

In order to find how the selected environmental impacts (GWP, HTP, and PMF) of the system change in response to variation of key factors and parameters, and how these factors and parameters interact, global sensitivity analysis was performed. A variance-based method, called Sobol' index, was adopted (Laner et al., 2016). The first-order indices represent the main contribution effect of input parameters to output results, while the total indices measure the first-order and higher-order sensitivities. For discrete input parameters, the indices can be calculated using Eq. (5) and Eq. (6). \( S_i^I \) and \( S_{f1}^I \) is the first-order and total sensitivity indices of factor or parameter \( i \) to impact category \( j \). \( F_i \) is the parameter or factor \( i \), while \( F \sim i \) are the parameters and factors except \( i \). \( V^I \) is the results for impact category \( j \). \( E_F \sim i \) is the mean value of \( V^I \) over all possible values of \( F \sim i \) while keeping \( F_i \) fixed. \( V_{F1} \) is the variance of the mean values over different factors or parameters \( F_i \). The numerator of Eq. (5) represents the variance of the mean results for impact category \( j \) when each \( F_i \) is fixed. The denominator, on the other hand, represents the total variance value of the results for impact category \( j \). The equation expresses the contribution to the variance of the results due to changes in \( F_i \). Similarly, the part following the minus sign in Eq. (6) represents the contribution to the variance of the results due to changes in all parameters except \( F_i \). Subtracting this part from 1 indicates the total contribution to the variance of the results attributable to the parameter \( F_i \).

\[
S_i^I = \frac{V_{F_i} (E_{F_i} (V^I | F_i))}{V(V^I)}
\]

\[
S_{f1}^I = 1 - \frac{V_{F_i} (E_{F_i} (V^I | F_{i-1}))}{V(V^I)}
\]

The first-order and total sensitivity indices of all eight factors and all the input parameters were calculated. These sensitivity index results were ultimately normalized, that is, dividing each index by the sum of all indices. All the calculations were performed with python program.

The second alternative of each factor were selected as the benchmark of the sensitivity analysis for parameters of S0 and S1. Then, a random sampling procedure was performed to generate 1000 samples for all parameters in the range of 90%–110% of the values in the benchmark. The sensitivity indices of selected parameters for S0 and S1 were analyzed based on the samples.

3. Results

3.1. Results of environmental impacts

The average values of the results for GWP, HTP, and PMF impact categories for S0 were 468.61 kg \( CO_2 \)-eq, 25.99 kg \( 1,4-DCB \)-eq, and 0.25 kg PM2.5-eq per tonne waste, respectively (Fig. 2 A, B, and C). The positive results suggest environmental impacts or burdens. For all situations of S0, the results for GWP and PMF impact categories varied gradually and two abrupt changes happened for results of HTP impact category. On the other hand, the average values of the results for GWP, HTP, and PMF for S1 were \(-2293 \, \text{kg} \, \text{CO}_2 \text{-eq}, -164.52 \, \text{kg} \, \text{1,4-DCB-eq},\) and \(-1.09 \, \text{kg} \, \text{PM2.5-eq}\) per tonne waste, respectively (Fig. 2 D, E, and F). The negative values for the impact categories suggest environmental savings or credits. For all the situations, small-scale incineration outperformed open waste burning for HTP and PMF impact categories. And so did about one-third of the situations for GWP impact category. Besides, the results for the PMF impact category of all situations and the results for the GWP of situations in S0 exhibited gradual variations,

## Page 5

Fig. 2. The cumulative distributions of the results for GWP (A, D), HTP (B, E), and PMF (C, F) impact categories. (A), (B), and (C) are results for S0, and (D), (E), and (F) are results for S1. The x-axes represent the scores of the impact categories, while the y-axes indicate the percentage of situations with scores below that particular score out of the total number of situations. Negative results for three selected impact categories mean that the small-scale incineration outperform open waste burning.

whereas the GWP results in S1 and HTP results in both S0 and S1 demonstrated several (2 and 5) abrupt changes. The disparity in the distribution of results may be related to the influence of different dominant factors on the three impact categories.

As aforementioned, both small-scale incineration and open burning cases were divided into six modules, thus the contributions of those modules were analyzed. As the modules of auxiliary materials/energy, background system for materials and electricity production together determined the environmental impacts of auxiliary materials and energy, they were combined as a whole part and the AM module was

Fig. 3. The contributions of different modules to GWP (A, D), HTP (B, E), and PMF (C, F) impact categories. (A), (B), and (C) are results for S0, and (D), (E), and (F) are results for S1. The four modules are waste fraction (WF), collection and transportation (CT), auxiliary materials/energy (AM), and pollution emissions (PE). The modules of background system for materials and electricity production are included in the AM module.

## Page 6

selected as the representative, and the contributions of the combined module (represented with AM) and the rest three modules are depicted in Fig. 3.

For the results of S0 (Fig. 3 A, B, and C), the PE module contributed significantly to all impact categories and it contributed the greatest uncertainties. The AM module contributed the second most to GWP and PMF impact categories. The WF contributed minimal to the impact categories except for GWP. The factor CT contributed little to all impact categories. On the other side, for the results of S1, similar tendencies were observed; the highest contributions (both values and uncertainties) to the GWP, HTP, and PMF impact categories also came from the PE module, followed by the AM module. The contributions of WF and CT modules, however, were minimal.

3.2. The sensitivity of factors

The sensitivity indices of factors in S0 are depicted in Fig. 4 A. Factor CIPE was the most sensitive for GWP and HTP impact categories. The GWP impact category was a little sensitive to factors WF and ELEC. The PMF impact category was sensitive to factors ELEC and CIAM. Besides, for factors ELEC, CICT, CIAM, and BKGD, there were interactions between them because of the existences of higher order sensitivity indices.

On the other side, the sensitivity indices of factors in S1 are depicted in Fig. 4 B. The GWP, HTP, and PMF impact categories were very sensitive to the factor OBPF. The factor CIPE was also influential for the three impact categories, especially for PMF. The sensitivity indices of factor OBPF for GWP and HTP impact categories were very close to one and there existed no higher-order sensitivity indices, suggesting this factor played a decisive role on the results. However, PMF impact category was less sensitive to the factor OBPF compared with GWP and HTP. Besides, higher-order sensitivity indices existed relating to the factors ELEC and CIAM, suggesting interactions between these two factors.

Based on the sensitivity results of the selected factors, the results for situations in two scenarios were grouped (Fig. 5) and information on how sensitive factors influencing the environmental performances of S0 and S1 were analyzed. Grouped results for S0 are depicted in Fig. 5 A, B, and C. All the results of the three impact categories increased significantly with factor CIPE switching from CI_PE1 to CI_PE3. The PMF results decreased with factor ELEC shifting from 2020 to 2050. On the other side, grouped results for S1 are shown in Fig. 5 D, E, and F. All the results for the three impact categories decreased significantly as the factor OBPF switching from OB_PE1 to OB_PE3. And PMF results increased when the factor CIPE shifting from CI_PE1 to CI_PE3. These results are intuitive and validates the rationality of the calculation tool in this study.

3.3. The sensitivity of parameters

The sensitivity indices of parameters for S0 and S1 are listed in Tables 10 and Tab. S11, respectively. Among all the parameters, only a small part depicted apparent sensitivities to the results for GWP, HTP, and PMF impact categories and are shown in Fig. S2. Some sensitivity indices of the parameters were close to zero with positive or negative signs because of the errors during float-point computation in the computer. Thus, these values were replaced with 0. Parameters with sensitivity indices higher than zero were selected and are shown in Fig. S2.

For S0, parameter black carbon emission (CIPE_BC) was the most sensitive one for GWP and parameter fossil carbon dioxide emission (CIWF.CO₂-f) was also sensitive. Parameter arsenic emission (CIPE_As) was the most sensitive one for HTP and parameter mercury emission (CIPE_Hg) was sensitive for HTP as well. Parameter nitrogen oxide emission (CIPE_NOx) was the most sensitive one for PMF and parameters related to electricity consumption and production (CIAM.electricity and ELEC.pmf_electricity) were also sensitive. The results of parameters' sensitivities were in accordance with those of factors' sensitivities.

For S1, parameter of black carbon emission from open burning (OBPE_BC) was the most sensitive for GWP. Parameters of arsenic, mercury, and dioxins emission from open burning (OBPE_As, OBPE_Hg, and OBPE_Dioxins) were the top three sensitive ones for HTP. Besides, parameter of particulate matter less than 2.5 mm from open burning (OBPE_PM2.5) was dominant for PMF and NOx emission from open burning (OBPE_NOx) was also sensitive. The results of parametric sensitivities were in accordance with factorial sensitivities as well.

Fig. 4. The sensitivity indices of selected factors for S0 (A) and for S1 (B). Legends prefixed with “1ST” denote the first-order sensitivity index, while those prefixed with “HO” represent the higher-order sensitivity index. The sum of the two yields the total sensitivity index.

## Page 7

4. Discussion

In this study, the environmental impact categories, GWP, HTP, and PMF of small-scale incineration (SO) and of substituting open burning with small-scale incineration (S1) were quantified. The sensitivity of factors and parameters were also identified. Only gaseous pollutants were included in the system boundary. Leachate was sprayed back into the furnace and it was assumed no liquid emission existed. Treatment of bottom ash and fly ash were excluded due to the lack of data. As a result, the potential emissions through leaching and potential savings through recovery in the processes were omitted (Dong et al., 2020; Silva et al., 2019; Zhang et al., 2021). The above choices could lead to uncertainties of the life cycle impact results. However, the results can still reveal the potential environmental impacts of small-scale incineration facilities and of switching from open burning to small-scale incineration facilities. Notably, the sensitivity results can still provide insights for policy making in gaseous pollutants control for small-scale incineration facilities.

In order to cover as many situations as possible, this study incorporates significant uncertainty in input parameters, particularly for open burning. This is due to the substantial variability in pollutant emissions reported in studies on open burning (Cheng et al., 2020; Firouzkouhi, 2021; Park et al., 2013; Reyna-Bensusan et al., 2019; Sharma et al., 2019; Wang et al., 2017; Zhang et al., 2011). The parameters for pollutant emissions are derived from various studies, and their inherent variability introduces additional uncertainty into the model results due to the differing ranges of parameter values, especially for impact scores influenced by a dominant factor (like HTP scores in SO and S1). The variabilities also inevitably impact the outcomes of the sensitivity analysis. However, artificially narrowing the parameter ranges could lead to a model that deviates excessively from real-world conditions. Therefore, this study retains these differences and groups potentially correlated parameters into factors. By conducting sensitivity analysis on these factors, the influence of such uncertainties can be mitigated to some extent.

Factors are combined parameters with potential correlations in some perspectives. However, in this study, such potential relationships are mainly intuitive and qualitatively assumed, rather than accurately quantified. For instance, within the CIPE factor, all pollutant emissions corresponding to the CI_PE1 alternative are assigned their lower bound values. This approach does not account for the possible relative proportions of these pollutants in actual flue gas treatment processes, nor for the relationships among pollutant removal efficiencies, material consumption, and energy use (Antonioni et al., 2014; Dal Pozzo et al., 2017). The primary reason for this limitation is the current lack of sufficient data to quantitatively analyze these relationships. Even in more extensively studied Waste-to-Energy (WtE) facilities, coupling these dynamics into a single model remains challenging (Dong et al., 2020). Therefore, the findings of this study are intended primarily as a reference for macro-level policy formulation, with secondary relevance for the operational guidance of specific facilities.

4.1. Environmental impact of small-scale incineration

An often-neglected pollutant, black carbon, which contributes significantly to GWP impact category (Programme, 2011), was included in the inventory of both scenarios. As a result, the average GWP results of SO are higher than those of WtE incineration plants (Guo et al., 2023; Kovacs et al., 2023). This could also be ascribed to the absence of energy recovery. Black carbon is generated from incomplete combustion, generally from cookstoves, open burning, and old diesel engines (Coppola et al., 2022; Schmidt, 2011). In well-engineered incineration facilities, no black carbon should be released as waste should be incinerated completely and flue gas should be filtered before emission through stack. However, in this study, in order to emphasize the impact of black carbon emission on GWP impact and to reflect the potential situations where small-scale incineration facilities operate inefficiently, such during the process of ignition, black carbon emissions from these facilities was assumed to be one-tenth of those from open burning. The high sensitivities of GWP to factor CIPE and to parameters CIPE.BC for SO indicate black carbon should be controlled in priority in these facilities.

The lowest value of GWP results for SO is close to that of WtE facility despite disparities in system boundaries and technical configurations.

## Page 8

Liao et al., 2022; Zhao et al., 2022). In the situation in S0 with the lowest GWP scores, the factor CIPE is assigned the alternative CI_PEI, where emission factor of black carbon is about 0.002 kg/t original waste (Table S2). It indicates that small-scale incineration has the potential to be a feasible waste treatment technology from the climate change perspective by controlling the black carbon emissions.

The HTP and PMF results are not compared with literatures due to the lack of comparable data from literatures. However, they could also be higher than those of WtE incineration because of the absence of energy recovery in small-scale incineration, which could substitute other sources of energy and gain avoided environmental impacts (Institute for Environment and Sustainability (Joint Research Centre) et al., 2011). On the other side, small-scale incineration also emits pollution potentially exceeding the limits of standards for centralized WtE incineration facilities (Lei, 2018; Li et al., 2024; Yan et al., 2018). Nevertheless, the lower bounds of HTP and PMF scores also indicate potentials for environmental feasibilities of these facilities.

The contribution analysis identifies the PE and auxiliary materials/energy AM modules as the primary contributors to environmental impacts across all situations in S0. WF also plays an important role in GWP impact category. The sensitivity analysis further revealed that pollution emissions (CIPE) is the most influential factor and CIAM, ELEC, and WF are also sensitive to one or several impact categories. These highlight the importance of pollution control and operation optimization for small-scale incineration. As the inconsistent feeding and unstable operation conditions of small-scale incineration are still common (Lei, 2018; Li et al., 2024), optimizing capacities of such facilities and feeding schemes to avoid feed interruptions are essential for better environmental performances. Necessary online monitoring system for pollutants is also needed to guarantee the functionality of APC system.

Parameter sensitivity analysis further identified specific and important pollution. For S0, black carbon and fossil carbon dioxide emissions from small-scale incineration are found the most sensitive parameters for GWP. The high sensitivity of the former comes from its high global warming factor, which is 100–2000 times that of CO₂ (Programme, 2011). The high sensitivity of the latter results from its high emission, which is about 300 kg per tonne waste incinerated (Table S2). Arsenic and mercury emissions were the most sensitive parameters for HTP. It could be ascribed to the relatively high concentrations and high toxicity characterization factors of both pollutants. As these pollution are from the waste contents (Brunner and Rechberger, 2015) and waste fractions vary significantly in different regions, the results of sensitivity parameters for HTP in this study may only suitable for China because data on emissions of heavy metals from small-scale incineration came from China (Wang et al., 2017). To effectively control these kinds of pollutants, the best practice could be waste source classification to separate waste fractions rich in heavy metals for safe treatment and disposal. Nitrogen oxides emissions and electricity consumptions are the most sensitive parameters for PMF. These indicate that applying efficient denitrification technology and using cleaner electricity could mitigate the environmental impact on PMF.

4.2. From open burning to small-scale incineration

The results of all impact categories for S1 are lower than zero in most situations. This is ascribed to the severe environmental impacts of the referential open burning method. It indicates that small-scale incineration can mitigate the environmental and health risks posed by open waste burning. This finding underscores the environmental feasibility for investing and operating small-scale incineration facilities, particularly in underdeveloped areas where open burning is a common practice (Nagpure et al., 2015; Sharma et al., 2019).

Substantial GWP savings were achieved by switching from open burning to small-scale incineration. This is mainly ascribed to the reduction of black carbon emissions and its potent global warming potentials (Programme, 2011). For one-third of the situations, the GWP results of small-scale incineration are higher than that of open burning, which only happens when black carbon emissions from small-scale incineration are at their maximum value, while those from open burning are at their minimum value.

The contribution and sensitivity analysis reveal PE module is the most contributing and factor OBPE is the most sensitive. Conversely, the waste fraction (WF) and collection and transportation (CT) modules has minimal impact on the overall environmental outcomes. These findings not only highlight the urgent need to eliminate open burning to reduce the release of these harmful substances, but also indicate that in regions without advanced waste management infrastructure, priority should be given to establishing effective waste treatment facilities (such as small-scale incineration) and optimizing operational conditions rather than focusing on waste segregation at the source.

4.3. Implications and limitations

To better regulate the construction and operation of small-scale incineration facility, legislations and standards are necessary. To the best of our knowledge, no specialized standards are available for small-scale incineration facilities and several facilities we investigated are operated according to the pollution control standard for WtE facilities (Commission, 2000; Ministry of Environmental Protection of P.R.C., 2014), which emphasize on particulate matter, NOx, SO₂, HCl, Hg, dioxins, etc. However, the restrictions on these pollutants are not in accordance with the sensitivity of pollutant emissions of small-scale incineration (S0). For instance, the black carbon emission is very sensitive to GWP and the arsenic emission are very sensitive to HTP, but they are not included or emphasized in the standards. Besides, emphasized pollutants, e.g., particulate matter, SO₂, and HCl, which are known sensitive to acidification impacts (Antonioni et al., 2014; Dal Pozzo et al., 2018; Zhang et al., 2019), are not sensitive for the environmental impacts we selected. Therefore, new standard limits for small-scale incineration in different regions are necessary with different emphasizes from standards for WtE facilities, not only on common pollutants generated from the incineration process (like dioxins), but on the pollutants derived from waste contents and determined by waste fractions (like heavy metals).

Some limitations also exist in this study. First, it does not achieve full comprehensiveness. Economic assessment and other environmental impacts (e.g., acidification) are not included, which may hinder the implication of small-scale incineration. We encourage future investigations on economic assessment and other environmental impacts. Black carbon can not only elevate the atmospheric temperature by absorbing more sunray (Bond et al., 2013; Coppola et al., 2022; Ramamathan and Carmichael, 2008), but can damage human health in multiple ways (Bové et al., 2019; Liu et al., 2023; Shu et al., 2023), which has not been included in the ReCiPe LCIA model, or other models to the best of our knowledge. Future attempts should be encouraged to including it into the HTP and other toxicity impact categories. Second, quantifications on inner correlations of parameters in factors are not sufficient. For instance, black carbon is also particulate matters, the proportion of black carbon vs. particulate matter was not considered in this study and these two parameters were assumed independent, which was simplified and should be considered in the future. Last but not least, a LCA calculating tool with graphic user interface integrated with the proposed model will be much more convenient. In addition, LCA studies following the framework of this study can provide more insights into product systems and treatment technologies.

5. Conclusion

This study provided a comprehensive life cycle view on the environmental performances of small-scale incineration facilities. Based on data from field investigation and from literatures, we conducted an attributional LCA using a novel Python-based calculation tool

## Page 9

The integration Monte Carlo method and global sensitivity analysis. The results indicated that the average environmental performances of small-scale incineration on GWP, HTP, and PMF were worse than WtE incineration facilities. However, the lower values of these three impact categories showed it could be as environmentally feasible as WtE facilities could be. When compared with the referential open burning method, small-scale incineration outperformed it substantially in all impact categories of nearly all situations, indicating it was a feasible practice to substituting open burning with small-scale incineration in underdeveloped areas. The sensitivity results of S0 found that black carbon and direct fossil \(\text{CO}_2\) emissions from small-scale incineration were the most sensitive parameters for GWP, that arsenic and mercury emissions were the most sensitive for HTP, and that NOx emission and electricity consumption were the most sensitive for PMF. Those finding revealed the need for specialized standard limits emphasizing on black carbon (and particulate matter), arsenic, mercury, NOx, and elements rich in waste contents to better regulate the construction and operation of such facilities. The sensitivity results of S1 found pollutants from open burning were most sensitive for all the three impact categories, indicating an urgent need to cease open burning and good opportunities for underdeveloped areas to improve local environment and human health.

The damages of black carbon on human health were not considered in this study because the LCIA method adopted don’t include characterization factors for human health damages of black carbon. Quantitative inner correlations among parameters were also not included because of shortages on data. Researches on these two perspectives should be encouraged in the future for better understanding of the life cycle environmental impacts of small-scale incineration. A calculation tool with graphic user interface integrating proposed model in this study can also make similar analysis more convenient.

**CRediT authorship contribution statement**

Nanlin Liao: Writing – review & editing, Writing – original draft, Visualization, Validation, Software, Resources, Project administration, Methodology, Investigation, Data curation, Conceptualization. Fan Lü: Writing – review & editing, Conceptualization. Xiaojing Li: Writing – review & editing. Hua Zhang: Writing – review & editing, Conceptualization. Pijing He: Supervision, Funding acquisition.

**Declaration of generative AI in scientific writing**

During the preparation of this work the authors used ChatGPT-3.5 in order to polish the language. After using this tool/service, the authors reviewed and edited the content as needed and take full responsibility for the content of the published article.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Acknowledgment**

This work was supported by the National Key R&D Program of China [2018YFD1100600].

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2025.144747.

**Data availability**

Data will be made available on request.

**References**

Antonioni, G., Guglielmi, D., Cozzani, V., Stramigioli, C., Corrente, D., 2014. Modelling and simulation of an existing MSWI flue gas two-stage dry treatment. Process Saf. Environ. Protect. 92, 242-250. https://doi.org/10.1016/j.psep.2013.02.005.

Arctic Council, 2021. Expert group on black carbon and methane - 3rd summary of progress and recommendations. Arctic Council Secretariat.

Bisinella, V., Schmidt, S., Varling, A.S., Laner, D., Christensen, T.H., 2024. Waste LCA and the future. Waste Manag. 174, 53-75. https://doi.org/10.1016/j.wasman.2023.11.021.

Bond, T.C., Doherty, S.J., Fahey, D.W., Forster, P.M., Berntsen, T., DeAngelo, B.J., Flanner, M.G., Ghan, S., Kärcher, B., Koch, D., Kinne, S., Kondo, Y., Quinn, P.K., Sarofim, M.C., Schultz, M.G., Schulz, M., Venkataraman, C., Zhang, H., Zhang, S., Bellouin, N., Guttikunda, S.K., Hopke, P.K., Jacobson, M.Z., Kaiser, J.W., Klimont, Z., Lohmann, U., Schwarz, J.P., Shindell, D., Storelvmo, T., Warren, S.G., Zender, C.S., 2013. Bounding the role of black carbon in the climate system: a scientific assessment. J. Geophys. Res. Atmospheres 118, 5380-5552. https://doi.org/10.1002/jgrd.50171.

Bové, H., Bongaerts, E., Slenders, E., Bijnens, E.M., Saenen, N.D., Gyselaers, W., Van Eyken, P., Plusquin, M., Roeffaers, M.B.J., Ameloot, M., Nawrot, T.S., 2019. Ambient black carbon particles reach the fetal side of human placenta. Nat. Commun. 10, 3866. https://doi.org/10.1038/s41467-019-11654-3.

Brunner, P.H., Rechberger, H., 2015. Waste to energy – key element for sustainable waste management. Waste Manag., Special Thematic Issue: Waste-to-Energy Processes and Technologies 37, 3-12. https://doi.org/10.1016/j.wasman.2014.02.003.

Cheng, K., Hao, W., Wang, Y., Yi, P., Zhang, J., Ji, W., 2020. Understanding the emission pattern and source contribution of hazardous air pollutants from open burning of municipal solid waste in China. Environ. Pollut. 263, 114417. https://doi.org/10.1016/j.envpol.2020.114417.

Commission, E., 2000. Directive 2000/76/EC of the european parliament and of the council of 4 december 2000 on the incineration of waste. Off. J. L 332, 91-111.

Coppola, A.I., Wagner, S., Lennartz, S.T., Seidel, M., Ward, N.D., Dittmar, T., Santin, C., Jones, M.W., 2022. The black carbon cycle and its role in the earth system. Nat. Rev. Earth Environ. 3, 516-532. https://doi.org/10.1038/s43017-022-00316-6.

Dal Pozzo, A., Guglielmi, D., Antonioni, G., Tugnoli, A., 2018. Environmental and economic performance assessment of alternative acid gas removal technologies for waste-to-energy plants. Sustain. Prod. Consum. 16, 202-215. https://doi.org/10.1016/j.spc.2018.08.004.

Dal Pozzo, A., Guglielmi, D., Antonioni, G., Tugnoli, A., 2017. Sustainability analysis of dry treatment technologies for acid gas removal in waste-to-energy plants. J. Clean. Prod. 162, 1061-1074. https://doi.org/10.1016/j.jclepro.2017.05.203.

Dong, J., Jeswani, H.K., Nzihou, A., Azapagic, A., 2020. The environmental cost of recovering energy from municipal solid waste. Appl. Energy 267, 114792. https://doi.org/10.1016/j.apenergy.2020.114792.

Ferreira, C., Ribeiro, A., Ottosen, L., 2003. Possible applications for municipal solid waste fly ash. J. Hazard Mater. 96, 201-216. https://doi.org/10.1016/S0304-3894(02)00201-7.

Firouzkouhi, H., 2021. Characteristics of Household Solid Waste Open Burning Emissions (D/OL). University of Nevada, Reno.

GEIDCO, 2021. China 2030 Energy and Power Development Planning Study and 2060 Outlook. Global Energy Internet Development Cooperation Organization.

Gómez-Sanabria, A., Kiesewetter, G., Klimont, Z., Schoepp, W., Haberl, H., 2022. Potential for future reductions of global GHG and air pollutants from circular waste management systems. Nat. Commun. 13, 106. https://doi.org/10.1038/s41467-021-27624-7.

Guo, J., Liu, L., Zhang, G., Yue, R., Wang, T., Zhang, X., Yang, S., Zhang, Y., Wang, K., Long, H., Feng, Q., Chen, Y., 2023. Temporal and spatial analysis of anthropogenic mercury and CO2 emissions from municipal solid waste incineration in China: implications for mercury and climate change mitigation. Environ. Int. 178, 108068. https://doi.org/10.1016/j.envint.2023.108068.

Huijbregts, M.A.J., Steinmann, Z.J.N., Elshout, P.M.F., Stam, G., Verones, F., Vieira, M., Zijp, M., Hollander,

## Page 10

Li, X., Li, L., Li, W., Liu, M., Cui, C., Huang, Q., Yan, D., Chen, C., 2024. Characterization of pollutant emissions from thermal treatment of rural domestic waste in qinghai-tibet plateau region. Res. Environ. Sci. 37, 1137–1149. https://doi.org/10.13198/j.issn.1001-6929.2024.03.21.  
Liao, N., Bolyard, S.C., Lü, F., Yang, N., Zhang, H., Shao, L., He, P., 2022. Can waste management system be a greenhouse gas sink? perspective from shanghai. China. Resour. Conserv. Recycl. 180, 106170.  
Liu, L., Lin, Y., Min, K., Xiao, K., Di, Y., Peng, L., Zhang, W., Long, Q., Liu, Q., Jiang, G., 2023. Detection of ambient black carbon in conjunctival sac washed fluid reveals the ocular exposure risks of particulate pollution. Environ. Sci. Technol. Lett. 10, 628–634. https://doi.org/10.1021/acs.estlett.3c00388.  
Ministry of Environmental Protection of P.R.C., 2014. Standard for Pollution Control on the Municipal Solid Waste Incineration (GB 18485–2014).  
Nagpure, A.S., Ramaswami, A., Russell, A., 2015. Characterizing the spatial and temporal patterns of open burning of municipal solid waste (MSW) in indian cities. Environ. Sci. Technol. 49, 12904–12912. https://doi.org/10.1021/acs.est.5b03243.  
Park, Y.K., Kim, W., Jo, Y.M., 2013. Release of harmful air pollutants from open burning of domestic municipal solid wastes in a metropolitan area of korea. Aerosol Air Qual. Res. 13, 1365–1372. https://doi.org/10.4209/aqr.2012.10.0272.  
Programme, U.N.E., 2011. Integrated Assessment of Black Carbon and Tropospheric Ozone: Summary for Decision Makers. UNEP.  
Ramanathan, V., Carmichael, G., 2008. Global and regional climate changes due to black carbon. Nat. Geosci. 1, 221–227. https://doi.org/10.1038/ngeo156.  
Reyna-Bensusan, N., Wilson, D.C., Davy, P.M., Fuller, G.W., Fowler, G.D., Smith, S.R., 2019. Experimental measurements of black carbon emission factors to estimate the global impact of uncontrolled burning of waste. Atmos. Environ. 213, 629–639. https://doi.org/10.1016/j.atmosenv.2019.06.047.  
Sarbatly, R., Sariau, J., 2022. Assessment and a case study of small-scale incinerators for municipal and agriculture waste disposal in rural regions. In: Yaser, A.Z., Tajarudin, H.A., Embrandiri, A. (Eds.), Waste Management, Processing and Valorisation. Springer, Singapore, pp. 61–76. https://doi.org/10.1007/978-981-16-7653-6.4.  
Schmidt, C.W., 2011. Black carbon: the dark horse of climate change drivers. Environ. Health Perspect. 119, A172–A175. https://doi.org/10.1289/ehp.119-a172.  
Sharma, G., Sinha, B., Pallavi, Hakkim, H., Chandra, B.P., Kumar, A., Sinha, V., 2019. Gridded emissions of CO, NOx, SO2, CO2, NH3, HCl, CH4, PM2.5, PM10, BC, and NMVOC from open municipal waste burning in India. Environ. Sci. Technol. 53, 4765–4774. https://doi.org/10.1021/acs.est.8b07076.  
Shu, Z., Huang, C., Min, K., Long, C., Liu, L., Tan, J., Liu, Q., Jiang, G., 2023. Analysis of black carbon in environmental and biological media: recent progresses and challenges. Trac. Trends Anal. Chem. 169, 117347. https://doi.org/10.1016/j.trac.2023.117347.  
Silva, R.V., de Brito, J., Lynn, C.J., Dhir, R.K., 2019. Environmental impacts of the use of bottom ashes from municipal solid waste incineration: a review. Resour. Conserv. Recycl. 140, 23–35. https://doi.org/10.1016/j.resconrec.2018.09.011.  
Stabile, P., Bello, M., Petrelli, M., Paris, E., Carroll, M.R., 2019. Vitrification treatment of municipal solid waste bottom ash. Waste Manag. 95, 250–258. https://doi.org/10.1016/j.wasman.2019.06.021.  
United Nations Environment Programme, I.S.W.A., 2024. Global waste management outlook 2024 - beyond an age of waste: turning rubbish into a resource. United Nations Environment Programme.  
Wang, Y., Cheng, K., Wu, W., Tian, H., Yi, P., Zhi, G., Fan, J., Liu, S., 2017. Atmospheric emissions of typical toxic heavy metals from open burning of municipal solid waste in China. Atmos. Environ. 152, 6–15. https://doi.org/10.1016/j.atmosenv.2016.12.017.  
Weidema, B.P., Pizzol, M., Schmidt, J., Thoma, G., 2018. Attributional or consequential life cycle assessment: a matter of social responsibility. J. Clean. Prod. 174, 305–314.  
Williams, M., Gower, R., Green, J., Whitehead, E., Lenkiewicz, Z., Schröder, D.P., 2019. Tackling the Plastic Pollution Crisis before Its Too Late.  
Yan, X., Jia, Y., Wang, M., Xu, R., Zheng, J., Ren, M., 2018. Emission characteristics and the environmental influence of pollutants in flue gas from small waste incinerators. J. Agro-Environ. Sci. 37, 820–824 (in Chinese).  
Yang, L., Liu, G., Zhu, Q., Zheng, M., 2019. Small-scale waste incinerators in rural China: potential risks of dioxin and polychlorinated naphthalene emissions. Emerging Contam. 5, 31–34. https://doi.org/10.1016/j.emcon.2019.01.001.  
Yang, Y., 2016. Two sides of the same coin: consequential life cycle assessment based on the attributional framework. J. Clean. Prod. 127, 274–281.  
Zhang, H., Yu, S., Shao, L., He, P., 2019. Estimating source strengths of HCl and SO2 emissions in the flue gas from waste incineration. J. Environ. Sci. 75, 370–377. https://doi.org/10.1016/j.jes.2018.05.019.  
Zhang, T., Fiedler, H., Yu, G., Ochoa, G.S., Carroll, W.F., Gullett, B.K., Marklund, S., Touati, A., 2011. Emissions of unintentional persistent organic pollutants from open burning of municipal solid waste from developing countries. Chemosphere 84, 994–1001. https://doi.org/10.1016/j.chemosphere.2011.04.070.  
Zhang, Yuying, Wang, L., Chen, L., Ma, B., Zhang, Yike, Ni, W., Tsang, D.C.W., 2021. Treatment of municipal solid waste incineration fly ash: state-of-the-art technologies and future perspectives. J. Hazard Mater. 411, 125132. https://doi.org/10.1016/j.jhazmat.2021.125132.  
Zhao, Y., Chang, H., Liu, X., Bisinella, V., Christensen, T.H., 2022. Climate change impact of the development in household waste management in China. Environ. Sci. Technol. 56, 8993–9002.

