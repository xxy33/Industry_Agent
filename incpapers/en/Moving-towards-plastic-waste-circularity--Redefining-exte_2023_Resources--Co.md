## Page 1

Full length article

Moving towards plastic waste circularity: Redefining extended producer responsibility with externality consideration via P-graph-life cycle optimization framework

Zhen Xin Phuang, Kyle Sebastian Mulya, Zheng Xuan Hoy, Kok Sin Woon

School of Energy and Chemical Engineering, Xiamen University Malaysia, Jalan Sunsuria, Bandar Sunsuria, 43900 Sepang, Selangor, Malaysia

ABSTRACT

Keywords:
Plastic waste management
Externalities
Graphical optimization
Life cycle assessment
Extended producer responsibility

Neglecting externality cost in extended producer responsibility (EPR) fiscal planning worsens the free-ridership issue in plastic waste (PW) management. An integrated P-graph-life cycle optimization framework is developed to optimize PW management pathways based on the synergistic trade-off between the environmental and economic concerns via graphical output with cost-bearing responsibilities illustrated. Malaysia (i.e., the top PW import destination) is chosen as the case study. Mechanical recycling has the largest externality gain (12.10 US \(2022/T PW\)); incineration has the highest externality loss (-119.58 US \(2022/T PW\)). The optimal solutions encompassing landfill, incineration, and mechanical recycling yield profit if only considering budget cost with revenue from secondary products (i.e., 0.78-112 M US \(2022/y\)). When externality cost is included, the solutions suffer financial loss (i.e., -20.6 to 50 M US \(2022/y\)). Sensitivity analysis indicates optimal pathways are sensitive to collection fees and prices of secondary products. This study provides new insights to promote circular PW policy implementation with externality consideration.

1. Introduction

Global plastic waste (PW) generation is at unprecedented height for its single-use property (Yuan et al., 2021) and considerable demand in major industrial sectors (e.g., food and beverages, automobile, and electrical devices), reaching an average total of 300 Mt/y of PW (UNEP, 2022). Around 79% of PW across the world remains in landfills unmanaged, while the rest are distributed to incineration and recycling facilities (OECD, 2018). Mismanagement of PW leads to persistent environmental issues (e.g., biodiversity and human health deterioration, and climate change (Cabernard et al., 2021)). China’s ban on PW import in 2018 abruptly triggered an influx in the PW import market, further worsening developing countries’ underdeveloped PW management, especially Southeast Asia countries which eventually became top destinations for PW (Wen et al., 2021). Although developed countries own diverse advanced resource recovery and emission reduction technologies for PW management, most contaminated PW is discarded in landfills (Geyer et al., 2017) because of technical difficulties and resource allocation challenges (Hossain et al., 2022). Most developed countries have adopted the Extended Producer Responsibility (EPR) scheme in waste management, and an increasing number of developing countries are following this to curb the burgeoning PW predicament. EPR is an environmental policy approach where producers’ financial and physical responsibilities on the product extend to the post-consumer stage from a life cycle perspective (OECD, 2001). The EPR scheme is crucial to accomplish PW circular economy through practical national action plans and policy governance (Colelli et al., 2022).

However, the disconnectivity of externality cost from the waste economic modeling jeopardizes the sustainable development of the EPR scheme (OECD, 2001). From the environmental policy viewpoint, externality cost is associated with environmental damages incurred outside the conventional monetary system and is tied to economic welfare (Martinez-Sanchez et al., 2015). Externality cost garners attention in PW management studies for its potential to identify free ridership (i.e., a financial loophole where EPR actors receive unpaid benefits) within the plastic circular value chain by delegating environmental damage responsibilities on a monetary basis (Kaffine and O’Reilly, 2015). Monetary valuation methods for externality, such as contingent valuation (Pizzol et al., 2015) and budget constraint (Arendt et al., 2020), are developed to assess the suitability of these approaches in externality cost speculation for a broader consideration of environmental damages. Developed countries attempted to estimate

## Page 2

environmental taxes (e.g., Pigouvian tax and green value-added tax) and disposal fee pricing using externality cost (Thi et al., 2016) due to its importance to verify the completeness of circular waste economy (Tian et al., 2020). Still, carbon pricing is the only externality cost with the matured trading mechanism, though under development (Rennert et al., 2022).

Coupling life cycle analysis with decision-making tools (e.g., heuristics methods, multi-criteria approach, mathematical optimization, stochastic process techniques) is commonly known as life cycle optimization (LCO). LCO is popular in scientific studies to optimize solid waste's environmental and benefit-cost performance of solid waste (e.g., PW) management ((de Souza Melaré et al. (2017); Costa et al. (2019)). The emerging research trend of LCO dates to the 1990s when Azapagic and Clift (1999a) explored the potential of LCO to identify and evaluate the best solution based on the trade-off between environmental and economic objective functions. Azapagic and Clift (1999b) further demonstrated the methodology formulation of an optimum life cycle assessment (LCA) performance tool which can tackle multi-objective functions. In the subsequent decade, Jeswani et al. (2010) reviewed the suitable approaches to deepen and broaden the LCA functionality in considering environmental, economic, and social aspects. Nevertheless, the complicated interrelation between economic and social aspects might affect the reliability of the results when being assessed via multi-objective optimization. Therefore, externality cost appears as a moderating factor between both aspects.

P-graph optimization tool is originally discovered in the 1970s to tackle process network synthesis (PNS) problems in industry sector by computatively autogenerating process network alternatives to avoid "topological trap" mainly caused by manual definition of network topology (Friedler et al., 2019). Underpinning five fundamental axioms as the mathematical basis, the bipartite graphical optimization tool optimizes PNS by conducting superstructure optimization with Maximal Structure Generation (MSG) algorithm. MSG algorithm produces viable superstructure (i.e., maximal structure) of the input and output processes (Friedler et al., 1992a); it also exterminates possible human error for superstructure generation (Kovács et al., 2000). Subsequently, Solution Structure Generation (SSG) yields all combinatorially feasible networks (i.e., subsets of the maximal structure) where the structurally infeasible networks are eradicated automatically (Friedler et al., 1992b). Accelerated branch-and-bound (ABB) algorithm later succeeds SSG as a more computatively efficient algorithm in PNS solutions searching via redundant solutions elimination (Friedler et al., 1996). The foremost advantage of P-graph optimization is the two-stage optimization approach, where the optimization is performed locally within the existing networks and globally throughout the structures in the PNS problem. This characteristic enables the auto-generation of optimal and near-optimal solutions using SSG and ABB algorithms to identify appropriate solutions for real-life application (Voll et al., 2015). Widely introduced in PNS problem solving, P-graph application proliferates in professional chemical engineering materials for the past 40 years to counter industrial problems (e.g., reaction pathways, process integration) through functionality extensions in mostly multi-objective (Vance et al., 2015) and multi-period optimization (Bertok and Bartos, 2018). Recently, P-graph application begins to thrive in sustainability topics such as renewable energy, circular economy, energy saving and carbon capture (Tóth et al., 2023). Despite the growing utilization of P-graph in chemical engineering process studies for a circular economy, their application in the waste management sector is still immature. The capability of the P-graph to generate multiple optimal solutions is essential for PW management to offer numerous feasible solutions which are both environmentally favorable, cost-effective, and suitable for real-life application (Fan et al., 2020). Several P-graph studies in Table A.2 indicated that the graphical optimization tool could be integrated with life cycle assessment as LCO for a broader analysis.

Considering the externality cost in waste economic optimization modeling begins to gain prominence, 23 studies (Tables A.1 and A.2 in Supporting Information A) related to the sustainability assessment (i.e., LCO and P-graph) of PW management for the past ten years were reviewed. The literature review findings reveal the following common research gaps:

- The optimization between budget and externality costs in PW management planning is not performed (Andreasi Bassi et al., 2022), leading to inaccuracies in PW economic optimization modeling.
- The optimization approaches applied in designing PW management solutions could not visualize the optimal pathways and categorize the stakeholder's environmental damage responsibilities on a monetary basis, thus obscuring resource allocation in policy decision-making (Faraca et al., 2019).
- The externalization of emissions is commonly limited to only human health and global warming but overlooks the externality cost of other damage categories from a life cycle perspective ((Woon and Lo (2016); Lim et al. (2021)). Neglect of partial emissions externalization could affect overall externality cost representation.

To address the aforementioned gaps, a novel P-graph-life cycle optimization (LCO) integrated methodology framework is developed to optimize the synergistic effect between externality costs from environmental damages (i.e., human health, ecosystem quality, resource scarcity) and budget cost of PW management. Malaysia is chosen as the case study considering the country became the largest PW importer upon China's PW import ban (Wen et al., 2021). Like most global South countries, Malaysia lacks the adequate technical capabilities and financial budget to manage PW systematically and effectively (Chen et al., 2021). By developing this integrated framework, the optimal PW footprint based on the budget and externality costs of the assessed PW management pathway is identified through a graphical network output and conduct a cost-benefit analysis for the PW footprint. The integrated optimization framework flexibly generates multiple optimal pathways for PW management with externality consideration, allowing PW stakeholders to delegate cost-bearing responsibilities for highly feasible EPR scheme formulation. This integrated framework fulfils SDG 12 by implementing PW circularity with the support of externality consideration in the EPR scheme.

2. Materials and methods

2.1. P-graph-LCO framework for EPR formulation

Fig. 1 demonstrates the integrated framework emphasizing the synergistic approach between LCA, life cycle costing (LCC), and P-graph optimization. This integrated framework in PW management bridges the research gaps by providing the following methodological advantages:

- Environmental impact assessment truncation and hotspot identification
- Environmental impact monetization (i.e., externality cost)
- PW footprint optimization based on budget and externality costs
- Graphical representation of optimal and near-optimal solutions
- Visualization of financial responsibilities delegation for PW management for EPR scheme development

The integrated framework begins with the LCA of PW management pathways individually for environmental performance assessment, followed by the expression of environmental impact on a monetary basis in Phase 2. In Phase 3, PW footprint is formulated as the objective function for P-graph modeling to generate optimal and near-optimal solutions that could maximize the environmental and economic profit for PW management. Sensitivity analysis is performed to examine the adaptability and resilience of the integrated framework by varying the sensitive parameters identified from the optimization results. Subsequently, the recommended optimal and near-optimal solutions from P-graph

## Page 3

optimization can serve as blueprints to delegate financial responsibilities among stakeholders in the EPR scheme for sustainable PW management.

2.1.1. Phase 1: life cycle approach modeling

To ensure uniform conduct in LCA and LCC, both assessments adhere to the key steps endorsed by ISO14040 (ISO, 2006) to conduct a systematic investigation. The system boundary of the PW management (Fig. 1), where the pathways to three waste management facilities, namely incineration, landfill, and mechanical recycling plant, begins with PW separation from the other waste types, following the waste collection and transportation to the respective waste management. The avoided impact from the secondary products is also considered. Those three PW management facilities are chosen for assessment as they are commonly adopted to discard and treat PW globally (OECD, 2018). The functional unit is 1 t of mixed PW (i.e., low-density polyethylene (LDPE), high-density polyethylene (HDPE), polypropylene (PP), polystyrene (PS), polyvinyl chloride (PVC), polyethylene terephthalate (PET), and others). Data inventories for the PW management facilities (e.g., energy and water consumption, chemicals usage, emissions (air, water, and soil), and secondary products recovered from PW) indicated in Fig. 1 are collected. Detailed information of the data inventories is compiled in the Supplementary Materials and further described in Section 2.3.

ReCiPe 2016 (H) characterization method (Huijbregts et al., 2017) is applied to quantify the environmental performance of different PW management pathways. All 18 impact categories (Fig. A.1) and three damage categories (i.e., human health, ecosystem quality, and resource scarcity) of the characterization method at midpoint and endpoint perspectives are considered in the environmental assessment. Impact categories with negligible environmental influence (i.e., environmental load below 10% in the corresponding damage categories) to the overall environmental performance of the studied pathway are truncated for further assessment using Eq. (1) by Phuang et al. (2022):

\[
IC_{x, n}(\%) = \frac{IC_{x, n}}{\sum IC_{y, n}} \times 100\% \tag{1}
\]

Where:

\( IC_x(\%) \) = Environmental damage percentage of \( x \) impact category result under \( y \) damage assessment

\( x \) = Investigated impact category (18 impact categories)

\( y \) = Investigated damage assessment (three damage assessments)

\( IC_x \) = Environmental damage value of \( x \) impact category result under \( y \) damage assessment

\( \sum IC_y \) = Sum of the environmental damage value from impact categories under \( y \) damage assessment

\( n \) = {landfill pathway, mechanical recycling pathway, incineration pathway}

## Page 4

2.1.2. Phase 2: life cycle costing

PW footprint, Eq. (2) is modified from the indicator proposed by Klemeš et al. (2021) to calculate the LCC of PW. Eq. (2) is the primary indicator for comparing the LCC of PW management pathways.

\[
PW footprint (US\$_{2022} / t PW) = \Sigma (Rev_n + Ext_n - OPEX_n - CAPEX_n) \quad (2)
\]

Where:

\(
Rev = \text{Expected profit from the secondary products}
\)

\(
Ext = \text{Expected gain (+) or loss (-) of economic welfare that occurs when one additional kilo (1 kg) of the pollutant enters the environment.}
\)

The externality gain represents the economic welfare gain from environmental saving, while the externality loss represents the economic welfare loss from environmental damages.

\(
OPEX = \text{Expenditure in waste management operation and transportation between the stages within the system boundary}
\)

\(
CAPEX = \text{Fixed assets of waste management facilities and other important components}
\)

The budget cost incurred by PW management processes is analyzed via the benefit-cost ratio in Supporting Information A. Unlike budget cost, the externality cost in Eq. (2) is calculated using the Environmental Prices Handbook developed by CE Delft (de Bruyn et al., 2018). In this handbook, three premises of research methods: characterization models, impact pathway analyses, and economic valuation are harmonized to construct the externality cost of environmental impacts (illustrated in Fig. A.2). The categorization of externality cost follows the impact categories defined in ReCiPe 2016 characterization method, making it the preferred externality calculation tool among other options (e.g., STEPWISE, Ecotax). Externality cost was calculated using the handbook and further adjusted using the consumer price index and purchasing power parity to 2022 (detailed calculation in Supporting Information B). The monetized environmental impacts are comparable under the same base unit (i.e., US\$_{2022}).

2.1.3. Phase 3: P-graph assessment for PW footprint optimization

P-graph is applied to determine the optimal and near-optimal configurations suitable for developing an environmentally and economically effective PW management system by optimizing the cost components (i.e., budget and externality costs) in the PW footprint. The solution generation is based on key parameters, such as the mass flow of materials and products, operating units, process constraints, and objective function. Unlike conventional optimization approaches, P-graph conducts a two-stage approach where all feasible pathways are presented in a maximal structure, followed by flow optimization in each identified feasible pathway (Fan et al., 2020).

Analogous to the system boundary in LCA modeling, the simplified P-graph configurations (i.e., with and without externality considerations) illustrated in Fig. 2 are designed with three process layers: waste separation and collection, waste transportation, and waste management facilities. Each P-graph material component, product component, and operating unit is represented with different colors for distinguishing

Fig. 2. Maximal structure of the P-graph (a) with externality and (b) without externality consideration.

## Page 5

and provided with a short description in Fig. 2. The elaborated description and illustrated steps of structuring configurations in the P-graph optimization tool are presented in Fig. A.3 under the Supplementary Materials. Meanwhile, the detailed layout of the P-graph configurations with all three PW management pathways is pictured in Fig. A.4.

To maximize the profit of PW footprint, Eq. (2) also serves as the objective function for the P-graph configurations to generate optimal and near-optimal solutions. A specific requirement is imposed in the P-graph configurations (i.e., with and without externality), where polystyrene (PS) and polyvinyl chloride (PVC) wastes are not allowed to be channeled to incineration plant because of the emissions of toxic substances such as chlorine and sulfur gases from the combustion of these PW (Sharma et al., 2021).

2.2. Sensitivity analysis

Based on the results from LCA and P-graph, the sensitive parameters were identified and assessed by varying the increment and decrement of the parameters under sensitivity analysis. Twelve parameters are determined and evaluated in the sensitivity analysis for preferred and integrated scenarios with and without externality consideration. The P-graph optimization tool is intricately linked to cost changes; thus, parameters expressed in monetary units are included in this sensitivity assessment. Six expenditure parameters (i.e., PW collection fee, transportation cost, operating cost of the three selected waste management facilities) and six revenue parameters (i.e., gate fees of the three selected waste management facilities, Feed-in Tariff (FiT), bottom ash price, and recycled plastic price) are selected. The sensitivity analysis is conducted by increasing and decreasing the base value of the sensitive parameters in each scenario at 10% consecutively until the increment and decrement reach 500% and −100%, respectively. The sensitivity coefficient, as described in Eq. (3), evaluates the degree of sensitivity of the parameter toward the PW footprint.

\[
\text{Sensitivity coefficient} = \frac{(\Delta \text{ Income})_n}{(\Delta \text{ Parameters})_n} \quad (3)
\]

Where:

\( n = \text{The parameter subjected to alteration (i.e., increment or decrement)} \)

\( (\Delta \text{ Income}) = \text{The difference between the net PW footprint from the original optimal solution and the net income from the optimal solution with altered } n \text{ parameter} \)

\( (\Delta \text{ Parameters}) = \text{The increment or decrement applied to } n \text{ parameter} \)

The breaking points (i.e., changes in the generated number of P-graph solutions) of the P-graph configurations are also investigated to study the effect of cost components in altering optimal and near-optimal solutions.

2.3. Case study description: current status of plastic waste in Malaysia

Malaysia domestically produces 839,500 t PW/y on average (JPSPN, 2013). Most PW in the nation are disposed of at landfills or not properly handled (i.e., 73%); 24% are recycled as value-added products (e.g., plastic flakes), and the remaining 3% is utilized in energy recovery (KASA, 2021). Fifty-five PW recycling projects with 45.5 B US\$2018 worth of investment operate nationwide (MIDA, 2018). With only a 24% recycling rate, the estimated profit from the plastic recycling industry could reach 814.85 M US\$2018 (CNA, 2018).

Tables A.4 and A.5 summarize the essential data inventories for PW and waste management facilities in Malaysia. The detailed input and output data illustrated in Fig. 1 can be found in Supporting Information B. Additional descriptions regarding the waste management facilities are also available in Table A.3. The foreground and background data are sourced mainly from local government reports and peer-reviewed articles based on Malaysia and coevinent database to guarantee data authenticity and reliability. Aside from collecting environmental-related data, the budget cost incurred by waste management processes and the selling prices of the secondary products are extracted from governmental reports and surveys (Table A.5). Two scenarios (i.e., preferred and integrated) are proposed under two situations (i.e., with and without externality) and compared to the baseline scenario. Table 1 describes the proposed and baseline scenarios investigated in the analysis.

3. Results and discussion

3.1. Externality cost: monetization of life cycle environmental assessment

Table 2 shows that the incineration pathway incurs the highest externality loss (i.e., −119.58 US\$2022/t PW), approximately 11.5 times higher than the landfill pathway, which also incurs externality loss (i.e., −19.34 US\$2022/t PW). The externality loss from the incineration pathway could turn the PW footprint into loss despite being presented as profitable when the externality is excluded. The mechanical recycling pathway incurs externality gain (i.e., 12.10 US\$2022/t PW), exhibiting obvious contrast to the other pathways because of its high environmental saving (i.e., 62% of avoided impact) compared to other pathways.

The high externality loss for incineration plant is due to the environmental load from terrestrial ecotoxicity (contributed mainly by vanadium emission) and its high externality cost conversion rate (i.e., −8.69 €2015/kg 1,4-DCB). Effective air and wastewater pollution regulations on the incineration facility should be implemented via advanced vanadium emission control techniques (Bai et al., 2021) to lessen terrestrial ecosystem impact. By minimizing the impact of terrestrial ecotoxicity, the externality loss of incineration plants can be lower than landfills. An LCA study on PE recycling by (Wang et al., 2019) also deduced that ecotoxicity-related impacts (i.e., terrestrial, freshwater and marine ecotoxicity) have higher externality cost conversion rate (i.e.,

## Page 6

Table 2

Budget, externality costs, and PW footprint analysis of the individual PW treatment pathway.

| Stages in PW management in each pathway | Budget cost (US\$2022/t PW) | Externality cost (US\$2022/t PW) | PW footprint (i.e., total net profit) (US\$2022/t PW) |
|------------------------------------------|-------------------------------|---------------------------------|-----------------------------------------------|
|                                            | Expense | Revenue | Gain | Loss | Without externalities | With externalities | aPercentage difference (%) |
| **Incineration pathway**                |          |         |      |      |                             |                               |                                 |
| PW collection                          | -29.00b | N/A     | N/A  | N/A  | -29.00                        | -29.00                        | N/A                                 |
| PW transportation                      | -5.97   | N/A     | N/A  | -4.58 | -5.97                        | -10.55                        | -76.7                                |
| Waste facility                         | -26.48  | 80.13   | N/A  | -115.00 | 53.65                        | -61.35                        | -214                                 |
| **Total:**                            | -61.45  | 80.13   | N/A  | -119.58 | 18.68                        | -100.90                       | -640                                 |
| **Mechanical recycling pathway**         |          |         |      |      |                             |                               |                                 |
| PW collection                          | -29.00  | N/A     | N/A  | N/A  | -29.00                        | -29.00                        | N/A                                 |
| PW transportation                      | -5.97   | N/A     | N/A  | -4.58 | -5.97                        | -10.55                        | -76.7                                |
| Waste facility                         | -5.77   | 445.92  | 12.10 | N/A  | 440.15                        | 452.25                        | 2.75                                 |
| **Total:**                            | -40.74  | 445.92  | 12.10 | -4.58 | 405.18                        | 412.70                        | 1.86                                 |
| **Landfill pathway**                    |          |         |      |      |                             |                               |                                 |
| PW collection                          | -29.00  | N/A     | N/A  | N/A  | -29.00                        | -29.00                        | N/A                                 |
| PW transportation                      | -5.97   | N/A     | N/A  | -9.34 | -5.97                        | -15.31                        | -356                                |
| Waste facility                         | -6.04   | 6.97    | N/A  | -10.00 | 0.93                         | -9.07                         | -1075                               |
| **Total:**                            | -41.01  | 6.97    | N/A  | -19.34 | -34.04                       | -53.38                        | -56.8                                |

a The net PW footprint is compared with the net PW footprint with externality consideration.

b Negative value represents a loss in budget or externality cost. The externality cost with a negative sign signifies the economic welfare loss from environmental damages.

c N/A stands for non-applicable.

Note: Segregation cost is not included in the study because PW segregation is uncommon in Malaysia, and the cost is volatile (Schuldt et al., 2020).

3.2. P-graph optimization for PW footprint

All P-graph configurations of the optimal and near-optimal solutions with externality consideration for the analyzed scenarios (i.e., preferred and integrated scenarios) are presented in Figs. 5–7, while the solutions for scenarios without externality consideration and baseline scenario analysis are provided in Figs. A.11–17. Fig. 3 represents the overall net PW footprint from the analyzed scenarios with or without externality. P-graph optimization affects the net PW footprint of each PW management stage and shows different values compared to those shown in Table 2. The optimized net PW footprint values can be found in Table A.7. The mechanical recycling plant appears almost in most optimized solutions due to the low environmental assessment and high profitability of recycled plastics.

All optimal and near-optimal solutions of preferred and integrated scenarios are more profitable (i.e., 0.7–341 M US\$2022/y) than the baseline scenario when externality cost is excluded. The corresponding preferred and integrated scenarios with externality consideration do not conform to a similar result trend. This trend indicates that externality

Fig. 3. PW footprint of feasible solutions in (a) preferred scenarios and (b) integrated scenarios. The PW footprints displayed for the P-graph solution are expressed in the unit of US\$2022/t PW. The gray dot indicates the resulting net gain or net loss from the summation of revenue, externality gain, externality loss, and budget cost. The miniature graphs on the right corner amplify the externality loss and gain results, with the gray dot representing the net value. The PW footprint of INT-FS3 with externality consideration is unavailable because the solution is unfeasible in the P-graph optimization tool.

## Page 7

cost can heavily influence the environmental and economic planning of PW management when environmental-threatening emissions are not mitigated. When scrutinizing the influence of externality cost on the optimized solutions, Fig. 3(a) and (b) illustrate that INT-FS1 and PRE-FS1 show higher externality gain than the baseline scenario, with only PRE-FS1 showing net externality gain. PRE-FS2 displays a net externality loss in Fig. 3 (a) despite summing up to a positive gain in PW footprint, proving that a cost-optimized PW footprint does not ensure a positive net externality in the studied pathway. Aligned with the policy implication proposed by Martinez-Sanchez et al. (2017), the combined budget and externality cost investigation should be considered for solid waste management optimization planning. The reason is that the budget cost and environmental impact are not intricately correlated to externality costs from economic volatility and behavioral pattern of waste generation.

3.2.1. Preferred scenario with externality consideration

Externality consideration in this scenario changes the net PW footprint of P-graph optimal solutions compared to the scenario without externality consideration. Assuming the market substitution of recycled plastic ideally equals to one, the mechanical recycling pathway is preferred over incineration and landfill pathways in PRE-FS1, where 100% of the PW is sent to the former (Fig. 4). As mechanical recycling produces only externality gain, the inclusion of externality consideration still enables a surge of 2% profit (i.e., around 10 M US \(2022/y\)). This study supports Bassi et al. (2022), who reported that 830 M \(2019/y\) externality cost could be avoided via recycling with a high PW collection rate, effective segregation, and 100% closed-loop recycling.

PRE-FS2 offers a diverse PW treatment option capable of generating a total profit of 112 M US \(2022/y\) without considering externality. This solution prompts a separation process for PS and PVC wastes from the rest of PW before sending 77% (i.e., 646,415 t PW/y) of PW to the incineration plant, while 23% (i.e., 193,085 t PW/y) to the mechanical recycling plant. An upheaval is noticed when externalities are included, where the net PW footprint drops steeply by 65% due to the externality loss from the incineration plant. The second near-optimal solution, PRE-FS3 (with PVC and PS separation; 77% to incineration + 23% to landfills), shows huge contrast in net PW footprint between the inclusion and exclusion of externality in the solution. PRE-FS3 generates a net profit of 27.5 M US \(2022/y\) when externality cost is excluded but suffers from a net loss of -50 M US \(2022/y\) when externality is considered (Fig. 4(c)), primarily due to the externality loss from the incineration plant.

Without specific constraints or limitations, coupling mechanical recycling and incineration facilities in PW treatment diversification underperforms environmentally and economically compared to absolute reliance on mechanical recycling. However, the transition to 100% mechanical recycling for PW is impractical in the preferred scenario. Thus, the integrated scenario was investigated.

Fig. 4. Optimal and near-optimal P-graph solution for the preferred scenario with externality consideration: (a) 1st feasible solution (PRE-FS1), (b) 2nd feasible solution (PRE-FS2), and (c) 3rd feasible solution (PRE-FS3).

## Page 8

3.2.2. Integrated scenario with externally consideration

Distinct changes occur in P-graph solutions generation between the inclusion and exclusion of externality cost for the integrated scenario, except for INT-FS1 (Fig. 5). INT-FS2 offers a diverse PW treatment option capable of generating a total profit of 15.5 M US\$2022/y without considering externality. This solution prompts a separation process for PS and PVC wastes from the rest of PW before sending 9.2%, 30.8%, and 60.0% of PW to the incineration plant, mechanical recycling plant, and landfills, respectively. When externality is considered, the optimized footprint of INT-FS2 turns from a net profit of 15.4 M US\$2022/y to a net loss of -20.6 M US\$2022/y, which mainly suffers from the overwhelming externality loss incurred from the terrestrial ecosystem impact from incineration (87%) and landfill (13%) facilities. INT-FS3 is not available when the externality cost is concerned because of the overwhelming externality loss incurred from the combination of incineration and landfill facilities (Fig. A.17).

Given that externality costs could affect the net profit and choice of optimal solutions for PRE scenarios, as discussed in the previous section, a similar pattern is perceived in the case of the INT scenarios. Real-life constraints altered in the P-graph configurations, such as the 60% quality retention rate of recycled plastics and the 60% PW diversion to the landfills, have further limited the availability of optimal solutions of INT scenarios because the constraints inadvertently increase the proportion of externality loss in the economic assessment aside from budget cost.

3.3. Sensitivity analysis for expenditure and revenue parameters

Only eight sensitive parameters (Fig. 6) could overturn the net PW footprint of the P-graph feasible solutions or yield breaking points are selected for in-depth discussion. The sensitivity coefficient of revenue sources is positively proportional to the optimized PW footprint, while that of expenditures is negatively proportional; unless breaking points are detected in the subsequent increment or decrement of the sensitive parameters. The sensitivity coefficient of expenditures and profitable sources in the preferred scenario is greater than those in the integrated scenario, except for landfill operating cost and gate fee. The main contributing factor to this phenomenon is the compulsory 60% diversion of PW to landfills in the integrated scenarios.

PW collection fee has the highest sensitivity coefficient of all scenarios (i.e., -29). This is due to the high expenditure of PW collection fees (i.e., -29 US\$2022 per t PW). When the PW collection fee increment reaches 170% for the preferred scenario with externality consideration and 470% for the preferred scenario without externality consideration, the remaining economically-viable solutions are PRE-FS1 and INT-FS1, respectively. The second-most sensitive expenditure is the incineration plant's operating cost. Due to the high percentage of PW diversion to the incineration plant, the breaking point of its operating cost occurs when the parameter is increased to 4.1 times its original value, where PRE-FS2 and PRE-FS3 are no longer feasible as optimal pathways.

The parameter with the highest sensitivity coefficient for revenue sources is the price of recycled plastics. When the recycled price decreases by 60%, the optimal pathway remaining in the preferred scenarios with externality consideration is PRE-FS1 (100% transfer of PW to mechanical recycling plant). The FiT gained from the electricity generation of the incineration plant is the second-most sensitive parameter. This parameter has two breaking points, where one occurs in the increment region of the heat map while the other is in the decrement region. At a 20% increment, an additional P-graph configuration (i.e., 60% PW to landfills + 40% PW to incineration plant) is available in the integrated scenarios with externality consideration but still incurs a loss. While the FiT decrement approaches 80%, all optimal solutions in the preferred scenarios with externality consideration are rejected. The gate fee of the incineration plant has a lower benefit-cost ratio than FiT, thus showing a lighter red shade.

PW treatment diversification is inevitable to diminish the landfill's presence, manage contaminated PW and minimize toxic emissions from PW burning (Burlakovs et al., 2019). The findings reveal that the integrated framework allows the diversification of PW treatment without overlooking the optimal performance of the combined pathways and enables flexible pathway selection in the P-graph solutions, which are adaptive to the price fluctuation risks of secondary products and gate fees.

4. Implications of the extended producer responsibility scheme in malaysia

Optimized PW footprint potentially represents an environmentally and economically measurable benchmark indicator determined from the P-graph-LCO framework for financial responsibility delegation among the stakeholders in the plastic value chain. Fig. 7 compiles the recommended actions for respective PW stakeholders to implement the mandatory EPR scheme fiscal planning for PW circularity. Further elaboration of the recommendations on plastic credit mechanism and governmental subsidization for FiT can be found in Supporting Information A. The externality loss incurred from the optimal pathways is

Fig. 5. Optimal and near-optimal P-graph solution for the integrated scenario with externality consideration: (a) 1st feasible solution (INT-FS1) and (b) 2nd feasible solution (INT-FS2).

## Page 9

Fig. 6. Sensitivity analysis of the selected eight sensitive parameters. The maximum increment of the parameters is capped at 500% because the PW collection fee (i.e., the costliest expenditure) yielded its first breaking point at the specified increment. The color gradient chart on the left represents the range of sensitivity coefficient, where the red region represents the sensitivity of the revenue sources while the blue region represents expenditures. More-saturated colors on parameters that show the most change in value after applying an increment or decrement. gray cells indicate no sensitivity comparison due to breaking points or unavailable scenarios (i.e., all INT-Ex-FS3 scenarios). Note: The term ‘Ex’ appeared along the x-axis of the heat maps represents ‘externality consideration’.

## Page 10

viewed as the future loss suffered by the PW stakeholders resulting from environmental damages; the externality gain represents PW stakeholders' future gain from the avoided impact of resource recovery. The PW producers and plastic consumers in the EPR scheme for the operation of PW management facilities can compensate for externality loss. Externality gain can serve as a reference for the governmental authorities to plan financial subsidies for PW treatment methods and for the investors to fund sustainable PW treatment technologies and research.

PW collection and segregation is the most crucial but challenging stage to improve the recovery rate of PW and avoid unwanted contamination for varying treatment and recovery technologies (Damayanti et al., 2022). Thailand's monthly waste collection and management fee was seven times lower (i.e., 1.99 US\$2020) than the predicted results due to the exclusion of externality cost (Talang and Sirivithayapakorn, 2021), indicating that considering only budget cost is impractical for waste management accounting. Though the waste collection and segregation stage bears a minimal environmental load, the integrated framework reveals that the PW collection fee occupies a significant portion of the expenditure (i.e., −29 US\$2022/t PW). The sensitivity analysis further deduces that the PW collection fee is expected to incur a loss for the optimized solution with externality consideration when the collection fee is increased to 1.7 times the original expenditure. Since the segregation fee is uncalibrated in Malaysia, the collection fee can be adjusted higher based on the sensitivity analysis outcomes to include the segregation expense.

Considering the potential influence of externality cost in the LCC of PW management, the Malaysian government shall plan the waste collection and segregation fees by including externality costs incurred from the respective pathway to properly introduce the circular economy in PW management. The available methods of modeling externality cost suited to Malaysia's PW collection and segregation fees are advanced disposal fee and refund-deposit system. This highlights the importance of including externality cost in the PW footprint for EPR fiscal planning to expressly delegate the cost that those responsible for the PW produced should bear. Considering Malaysia's population reached 32.78 M in 2021 and assuming that INT-FS2 (9.2% to incinerator + 30.8% to mechanical recycling plant + 60.0% to landfills) as the preferred national PW treatment configuration, the annual PW disposal fee of PW to be applied to the public shall cost around 1.10–5.17 US\$2022/capita based on the obtained PW footprint of INT-FS2 (i.e., −24.54 US\$2022/t PW). Nevertheless, it is worth noting that the exclusion of segregation cost in the study might affect the annual disposal fee if the government intends to phase out landfills and increase the recycling target. In the case of PRE-FS2, which is also a diverse configuration (77% to incinerator + 23% to mechanical recycling), though the obtained PW footprint is 48 US\$2022/t PW, a disposal fee of 2.20–3.74 US\$2022/capita from the public is still required since more PW are incinerated in this configuration. The finding demonstrates that the externality cost should not be neglected despite the PW footprint of the PW management value chain yields profit. With practicable PW management modeling, especially in regulating PW collection and segregation fees, reaching the 76% national collected-for-recycling rate and phasing out single-use plastics will be more efficient and practically sound.

With a higher benefit-cost ratio and promising environmental advantages of recycled plastics, diversified PW management pathways with mechanical recycling as one of the treatment facilities consistently show a net positive PW footprint in Fig. 4, except when the incineration facility is included. The Malaysian government emphasizes the importance of mechanical recycling in spearheading a circular EPR scheme and acknowledges the importance of diversifying PW treatment facilities. The current study outcomes align with the Malaysian government to prioritize recycling PW, but the potential technical limitations (i.e., inconsistency of quality retention rate, contamination, life span of recycled plastics) of PW mechanical recycling open opportunities for PW treatment diversification. As shown in Fig. 7, the stakeholders are advised to calibrate the PW collection fee based on the end-of-life options for PW. Well-planned calibration of PW collection fee can further heighten the target of 15% recycled content in the nation's market.

5. Conclusion

The integrated P-graph-LCO framework provides methodological advantages in assessing and optimizing PW management by considering externality cost. The optimized PW footprint generated from multiple feasible solutions of the integrated framework can serve as bench indicators for several options in realizing plastics' circular economy. From the policymaking perspective, this integrated framework also possesses the potential as a measurable and graphical decision-making tool that aids the EPR scheme implementation and financial responsibility delegation. Based on the integrated framework, the mechanical recycling pathway is both environmentally (62–88% of avoided impact) and economically (−12.10 US\$2022/t PW) efficient. The incineration pathway has the highest externality loss (i.e., −119.58 US\$2022/t PW), mainly caused by the terrestrial ecosystem impact. The optimal solutions from both preferred and integrated scenario yield profit (0.78–112 M US\$2022/y) when externality cost is neglected, whereas most optimal solutions suffered from externality loss (i.e., −3.17–77.2 M US\$2022/y) when externality cost is considered, except for PRE-FS1 (100% PW to mechanical recycling pathway). The sensitivity analysis deduced that the sensitivity coefficient of revenue sources is positively proportional to the optimized PW footprint, whereas that of expenditures is negatively proportional; unless breaking points are detected from the variation of the cost parameters.

Aligned with SDG 12, the integrated framework displays specific environmental and financial responsibility recommendations for PW stakeholders to realize optimized PW management. The study can be further extended by including other potentially sensitive parameters (e.g., life year of recycled plastic product, heating value of different PW) for sensitivity and uncertainty analyses, expanding the system boundary to the upstream process including virgin materials production and results analysis according to income groups to strengthen the integrated framework's applicability and flexibility. With enhanced robustness and resilience, the novel integrated framework is expected to apply to other countries struggling with optimizing circular PW management. Performance indicators of the integrated framework, such as PW footprint, can also serve as a reference of PW green market value across different levels of the value chain and PW management comparative benchmarking between various countries.

Supplementary materials

Literature review table of LCA, LCC, and P-graph studies, relationship of midpoint and endpoint in ReCiPe 2016 characterization method, mechanism of Environmental Prices Handbook, maximal structure of P-graph configurations (with and without externality considerations, additional description of waste management facilities, description of the modeled scenarios, midpoint results of waste management facilities, environmental performance differences with and without secondary product recovery, benefit-cost ratio results, baseline scenario analysis, and P-graph configurations of solutions without externality consideration. Additional elaboration of the EPR implementation is also further elaborated. (Supporting Information A) (MS Word)

Detailed data inventory of waste management facilities, externality cost calculation, P-graph tabulated results, plastic waste footprint calculation, and additional information regarding sensitivity analysis. (Supporting Information B) (XLSX)

CRediT authorship contribution statement

Zhen Xin Phuang: Conceptualization, Methodology, Software, Visualization, Formal analysis, Validation, Writing – original draft. Kyle

## Page 11

Z.X. Phuang et al. Sebastian Mulya: Visualization, Formal analysis, Writing – original draft. Zheng Xuan Hoy: Validation, Writing – review & editing. Kok Sin Woon: Supervision, Conceptualization, Validation, Writing – review & editing, Project administration, Funding acquisition. Declaration of Competing Interest The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper. Data availability I have shared the details of the research data in the supplementary materials Acknowledgements The authors would like to thank for the financial support from the Ministry of Higher Education Malaysia through the Fundamental Research Grant Scheme (FRGS/1/2020/TK0/XMLU/02/2) and Xiamen University Malaysia through the Xiamen University Malaysia Research Fund (XMUMRF/2019-C4/IENG/0022) and (XMUMRF/2023-C11/IENG/0057). Besides, the authors would also like to extend gratitude towards Dr. Yee Van FAN and Dr. Hon Huin CHIN from Brno University of Technology, Czech Republic for their contribution in providing technical advices regarding P-graph application. Supplementary materials Supplementary material associated with this article can be found, in the online version, at doi:10.1016/j.resconrec.2023.107187. References

## Page 12

Z.X. Phuang et al.  

Schuldt, T., Lee, J., Mohamed, T., Choo, A., Hashim, D., Indrani, R., 2020. Study on EPR Scheme Assessment for Packaging Waste in Malaysia. Petaling Jaya, Malaysia. Sharma, B., Goswami, Y., Sharma, S., Shekhar, S., 2021. Inherent roadmap of conversion of plastic waste into energy and its life cycle assessment: a frontrunner compendium. Renew. Sustain. Energy Rev. 146, 111070 https://doi.org/10.1016/J.RSER.2021.111070. Talang, R.P.N., Sirivithayapakorn, S., 2021. Environmental and financial assessments of open burning, open dumping and integrated municipal solid waste disposal schemes among different income groups. J. Clean. Prod. 312, 127761 https://doi.org/10.1016/J.JCLEPRO.2021.127761. Thi, T.L.N., Laratte, B., Guillaume, B., Hua, A., 2016. Quantifying environmental externalities with a view to internalizing them in the price of products, using different monetization models. Resour. Conserv. Recycl. 109, 13–23. https://doi.org/10.1016/J.RESCONREC.2016.01.018. Tian, X., Gao, W., Liu, Y., Xu, M., 2020. Secondary resource curse's formation and transmission mechanism based on environmental externality theory. Resour. Conserv. Recycl. 161, 104958 https://doi.org/10.1016/J.RESCONREC.2020.104958. Tóth, Á., Suta, A., Pimentel, J., Argoti, A., 2023. A comprehensive, semi-automated systematic literature review (SLR) design: application to P-graph research with a focus on sustainability. J. Clean. Prod. 415, 137741 https://doi.org/10.1016/J.JCLEPRO.2023.137741. UN ESCAP, 2021. Asia-Pacific Futures in 2040: Raising ambitions for a Healthy Environment.  

UNEP, 2022. World Leaders Set Sights On Plastic Pollution [WWW Document]. URL. http://www.unep.org/news-and-stories/story/world-leaders-set-sights-plastic-pollution. accessed 12.10.22. Vance, L., Heckl, I., Bertok, B., Cabezas, H., Friedler, F., 2015. Designing sustainable energy supply chains by the P-graph method for minimal cost, environmental burden, energy resources input. J. Clean. Prod. 94, 144–154. https://doi.org/10.1016/J.JCLEPRO.2015.02.011. Voll, P., Jennings, M., Hennen, M., Shah, N., Bardow, A., 2015. The optimum is not enough: a near-optimal solution paradigm for energy systems synthesis. Energy 82, 446–456. https://doi.org/10.1016/J.ENERGY.2015.01.055. Wang, Q., Tang, H., Ma, Q., Mu, R., Yuan, X., Hong, J., Zhang, J., Zuo, J., Mu, Z., Cao, S., Liu, F., 2019. Life cycle assessment and the willingness to pay of waste polyester recycling. J. Clean. Prod. 234, 275–284. https://doi.org/10.1016/J.JCLEPRO.2019.06.123. Wen, Z., Xie, Y., Chen, M., Dinga, C.D., 2021. China's plastic import ban increases prospects of environmental impact mitigation of plastic waste trade flow worldwide. Nat. Commun. 12 https://doi.org/10.1038/s41467-020-20741-9. Woon, K.S., Lo, I.M.C., 2016. An integrated life cycle costing and human health impact analysis of municipal solid waste management options in Hong Kong using modified eco-efficiency indicator. Resour. Conserv. Recycl. 107, 104–114. https://doi.org/10.1016/J.RESCONREC.2015.11.020. Yuan, X., Wang, X., Sarkar, B., Ok, Y.S., 2021. The COVID-19 pandemic necessitates a shift to a plastic circular economy. Nat. Rev. Earth Environ. 2, 659–660. https://doi.org/10.1038/s43017-021-00223-2.

