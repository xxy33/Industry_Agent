## Page 1

Toward a Sustainable Municipal Solid Waste Incineration Fly-Ash Utilization Network: Integrating Hybrid Life Cycle Assessment with Multiobjective Optimization

Yao Wang, Jin Dong, Jingru Liu,∗ Rufeng Zheng, Yang Yue, Yu Zhang, and Guangren Qian∗

Cite This: ACS Sustainable Chem. Eng. 2022, 10, 7635–7647

ACCESS | Metrics & More | Article Recommendations | Supporting Information

ABSTRACT: A utilization network optimization model toward sustainable municipal solid waste incineration fly-ash (IFA) management is first established with the integration of hybrid life cycle assessment (HLCA) and multiobjective optimization (MOO), taking Shanghai as a case. For technology selection, we focus on two emerging nonthermally processed IFA utilization technologies and the most widely used cement kiln coprocessing. By HLCA results, byproduct offsetting could significantly improve the environmental performance of IFA utilization ways, while nonthermal utilization has much lower global warming potential than cement kiln coprocessing, regardless of the allocation of byproducts or not. By combining HLCA with MOO, the trade-off solutions on the Pareto curve provide optimal decision-making alternatives for the IFA utilization network under multifactor constraints, including technology selection, site location, feedstock supplier, logistics under capacity constraints, and planning restrictions. The results show that the mixed use of IFA-to-brick and wastewater discharge and IFA-to-brick and salt technology would be the most preferable choice from a climate perspective, while IFA-to-brick and salts would be the most profitable one. In addition, since the market acceptance of nonthermally processed byproducts will affect the optimization results through price shocks, additional marketing policies and industrial symbiosis approaches are essential to develop sustainable IFA utilization technology under win-win targets of environment and economy.

KEYWORDS: fly ash, municipal solid waste incineration, utilization network, nonthermal process, decision-making

INTRODUCTION

Incineration has become the mainstream technology to treat municipal solid waste (MSW) due to its capacity to reduce the amount of waste and recover energy. The incineration fly-ash (IFA) collected from air pollution control devices in the incinerator, classified as hazardous waste, grows significantly and reached over 10 million tons per year in China by 2019.1 Currently, a significant proportion of IFA is disposed of in landfills and poses non-negligible potential drawbacks that include potential leaching risk, landfill space shortage, and massive consumption of chelating agents and cement.2,3 On the other hand, the compositions of IFA are rich in CaO, SiO₂, and Al₂O₃, showing potential utilization as secondary construction materials.4–7 Consequently, various types of IFA utilization technology have been explored in the laboratory scale, pilot scale, and industrial application. IFA utilization technologies include high-temperature thermal processing methods such as plasma transforming IFA into an inert waste form,8–10 cement kiln coprocessing to produce clinkers,11–13 and nonthermal processing methods such as prewashing detoxification to partly substitute cementitious materials for manufacturing construction products.14,15 Additionally, since transition metals such as Zn, Pb, and Cd accumulated in IFA, metal separation and recovery with chemical extraction16 or high-temperature volatilization methods17 are also one of the hot topics.

It is noteworthy that the first technical specification for pollution control of IFA (HJ 1134-2020) had been launched in China in August 2020. The treated IFA could be classified as a general waste or even as a resource for further applications. Due to the promotion of policy support, as well as the proven environmental benefits of IFA utilization, it is of great significance than ever to develop a sustainable IFA utilization network, especially for megacities such as Shanghai in China. Nowadays, cement kiln coprocessing (IFA to clinker) is the most widely used thermal treatment in China, although it needs high energy consumption and complex equipment.18–21 Meanwhile, low-temperature catalytic pyrolysis and water-

Received: March 11, 2022
Revised: May 21, 2022
Published: May 31, 2022

## Page 2

washing-combined processes of IFA are being practiced at the industrial scale in Zhejiang Province, China. With this nonthermal treatment technology, the degradation efficiency of polychlorinated dibenzo-p-dioxins/furans in IFA could reach about \(\sim 99\%\) in an inert atmosphere at \(300-500^\circ C\), and most of the chlorides, leachable salts, and amphoteric heavy metals from IFA can be removed by the water-washing process. Importantly, finally, detoxicated IFA can be used as a raw ingredient for concrete or brick making. Additionally, Zheng et al. found that IFA treatment scenarios with washed wastewater discharge perform better in environmental credit and production cost than the scenarios with chloride recovery. However, in that case, the benefits from chloride salts entering the market are ignored, which may lead to an underestimated value chain of nonthermal treatment technology combined with chloride recovery.

Integrating process-based life cycle assessment (PLCA) with economic performance evaluation becomes a well-developed method to quantitatively compare IFA utilization technologies. Recent surveys tend to provide new insights with aggregation of environmental impact and economic performance, such as the weighting method, life cycle environmental externality cost approach, and integrated ecoefficiency index evaluation. However, this aggregation approach inevitably masks the conflicts between environmental impacts and economic performance of IFA treatment technologies. In addition, environmental impacts characterized by PLCA in previous studies are never complete. The hybrid LCA (HLCA) combining PLCA with the environmentally extended input–output (EEIO) model can achieve a systematically complete life cycle system extending to the entire economy and retain process specificity. Moreover, current comparative studies are conducted on static and predetermined life cycle inventory (LCI) data of specific scenarios, and the optimal technology is selected from a limited number of alternatives. In the real world, this practical method becomes unsuitable. The multitude of variables in the IFA utilization network (feedstock supplier, plant location-routing, manufacturing technology, etc.) may lead to a large number of scenarios with combinations of numerous alternatives. An approach to overcome these limitations is integrating HLCA and economic performance within a multiobjective optimization (MOO) framework.

The application of MOO in the design of the IFA utilization network can be inspired by the existing studies on manufacturing process improvements and system optimization. Since multiple objectives were considered in MOO problems, there are bound to be trade-offs and win-win solutions, which can be quantified using Pareto-optimal solutions found by the \(\epsilon\)-constraint method. While extremely insightful, most existing studies integrating PLCA with MOO were impeded in investigating environmental impacts extending to the whole economic system. However, there are only very few studies that fully capture LCI data using the HLCA method within a MOO framework. As a pioneer, Bakshi et al. developed an integrated matrix formulation that applies HLCA to sustainable process design problems. You et al. combined MOO with integrated HLCA in a consistent and robust mathematical framework and observed a significant contribution (12.8-58.4%) of EIO systems on life cycle GHG emission on the Pareto frontier of

## Page 3

Figure 2. Framework of MOO on the IFA utilization network.

shale gas supply chain optimization. The above attempts make IFA utilization network optimization integrating HLCA with MOO possible.

This study, for the first time, incorporates HLCA and economic performance evaluation within a MOO framework to design a sustainable IFA utilization network. We focus on two emerging nonthermally processed IFA utilization technologies and the most widely used cement kiln coprocessing technology. Taking Shanghai as a case, IFA utilization network optimization is performed to provide package solutions for optimal technology, facility layout, and logistics, considering the trade-off between global warming potential (GWP<sub>100</sub>) minimization and annualized economic profit maximization. In addition, the impacts of the byproducts' market acceptance on the IFA utilization network also have been investigated. The obtained Pareto solutions aim to provide an estimation of both the environmental and economic performance of upcycling IFA into valuable products from a regional planning perspective.

METHODS: INTEGRATING HLCA WITH MOO FOR IFA UTILIZATION

Problem Statement. Case Study Background. The IFA utilization network problem is considered for a real case in Shanghai, China. There are 11 MSW incineration plants (Supporting Information Table S1) with a capacity of 29,000 tons per day, which generate around 317.55 thousand tons of IFA annually. Currently, as a hazardous waste, IFA is disposed of in landfills after solidification treatment. This work concerns the sustainable design of the IFA utilization network, considering GWP<sub>100</sub> minimization and annualized economic profit maximization. Figure 1 depicts the network superstructure with possible transportation links between its components for the addressed problem.

In this study, three types of IFA utilization technologies are considered: (i) IFA-to-brick and salts (IFA<sub>t1</sub>) (Supporting Information Figure S1); (ii) IFA-to-brick and wastewater discharge (IFA<sub>t2</sub>) (Supporting Information Figure S2); (iii) IFA to clinker (IFA<sub>t3</sub>) (Supporting Information Figure S3). As presented before, IFA<sub>t1</sub> and IFA<sub>t2</sub> are emerging nonthermally processed IFA utilization tech-

## Page 4

nologies, while the latter is the most widely used IFA utilization technology at high temperatures. However, the application of the above technologies is subjected to the urban planning of Shanghai. The IFA<sub>te</sub> technology is only suitable for the candidate sites close to industrial wastewater treatment plant (WWTP) equipped with sea vents, while IFA<sub>ts</sub> technology is only suitable for the candidate sites located in the surrounding provinces since energy-intensive cement kilns are strictly forbidden in Shanghai. Thus, we selected 19 candidate sites for IFA utilization plants in Shanghai and the surrounding provinces. The sites labeled r1–r11 are the MSW incineration plants, sites labeled r12–r14 are the coal-fired power plants, and sites labeled r17–r19 are cement plants located in Zhejiang, Jiangsu, and Anhui provinces, respectively. It is worth noting that, there is a 20% discount on steam provided by MSW incineration plants since it has not yet entered the regional energy supply market.

Goal and Scope Definition. The goal of this work is to provide sustainable solutions for IFA utilization network design in Shanghai, determine the optimal configuration of the distributed IFA utilization sites, technologies, and the associated logistics transportation decisions that simultaneously maximize annual economic profit, and minimize GWP<sub>100</sub> over the specified planning horizon.

Figure 2 depicts the framework of MOO on the IFA utilization network. The functional unit is the treatment amount of IFA generated in 1 year. Accordingly, the life cycle environmental impacts and economic profits are evaluated based on this functional unit. The orange dotted line indicates the system boundary of economic profit evaluation, which includes the plant construction, transportation, operation, and sales revenue. The blue solid line indicates the system boundary of HLCA, starting from the collection and transportation of IFA from the MSW incineration plant to the final product leaving the factory. Byproducts (i.e., clinker, steam-cured brick, and crystallization salts) are considered to replace the traditional and similar commodities on the market in full.

MOO Model Formulation. Objective Functions. The aim of the model is to obtain the sustainable solutions for the IFA utilization network considering environmental impact (Obj<sub>env</sub>) minimization and economic profit (Obj<sub>eco</sub>) maximization. As shown below, the environmental objective and economic objectives are given in 1 and 2.

\[\text{max } \text{Obj}_{\text{eco}} = \text{SALE}^{\text{pro}} - \text{TC}^{\text{cost}} \tag{1}\]

\[\text{min } \text{Obj}_{\text{env}} = E_{\text{ns}} P_{\text{ns}} \tag{2}\]

Subject to:

- Economic constraints
- Environmental constraints
- Allocation constraints
- Mass balance constraints
- Bounding constraints
- Other logical constraints

The economic profit (Obj<sub>eco</sub>) indicates the annualized economic profit of the IFA utilization network, which is measured following LCC principles. SALE<sup>pro</sup> is the annualized sales revenue of IFA treatment services and byproducts. TC<sup>cost</sup> refers to annualized present costs of the IFA utilization network.

The environmental objective (Obj<sub>env</sub>) indicates the overall GWP<sub>100</sub> burden of the IFA utilization network, which is conducted following the HLCA principles and previous studies focus on life cycle environmental impact optimization. \(^{46,51-53}\) \(E_{\text{ns}}\) refers to the environmental impact factors of industrial sectors ns, and \(P_{\text{ns}}\) is the total output of sectors ns in the HLCA model.

Decision Variables. This model includes two decision variables, which are given by

\[X_{g,r,t}, \quad Z_r \in \{0, 1\}, \quad \forall g \in G, \quad r \in R, \quad t \in T \tag{3}\]

\(X_{g,r,t}\) is a binary variable that equals 1 if plant \(r\) equipped with technology \(t\) is constructed and receives the IFA from site \(g\). \(Z_r\) is a binary variable that equals 1 if the IFA processing plant is established.

\(G\) is the set of IFA generation points \(g\), \(R\) is the set of candidate sites for the IFA utilization plant \(r\), and \(T\) is the set of MSWIFA utilization technology \(t\).

Economic Constraints. SALE<sup>pro</sup> equals the summation of the charges of the IFA treatment service (SALE<sup>ifa</sup>) and sale proceeds of the byproducts (SALE<sup>bp</sup>).

\[\text{SALE}^{\text{pro}} = \text{SALE}^{\text{ifa}} + \text{SALE}^{\text{bp}} \tag{4}\]

SALE<sup>ifa</sup> indicates the charges of the IFA treatment service, calculated by

\[\text{SALE}^{\text{ifa}} = \sum_{t}^{T} \sum_{r}^{R} \sum_{g}^{G} \text{pri}^{\text{ifa}} \times m_{g}^{\text{ifa}} \times X_{g,r,t} \tag{5}\]

SALE<sup>bp</sup> indicates the sale proceeds of the byproducts including brick, sodium salt, potassium chloride, and cement clinkers), calculated by

\[\text{SALE}^{\text{bp}} = \sum_{t}^{T} \sum_{r}^{R} \sum_{g}^{G} \sum_{p}^{P} m_{t,p} \times \text{pri}_{p} \times m_{g}^{\text{ifa}} \times X_{g,r,t} \tag{6}\]

TC<sup>cost</sup> includes transportation costs (TC<sup>trans</sup>), depreciation of capital costs (TC<sup>cap</sup>), operating cost (TC<sup>oper</sup>, and tax costs (TC<sup>oper</sup>).<sup>54</sup>

\[\text{TC}^{\text{cost}} = \text{TC}^{\text{trans}} + \text{TC}^{\text{cap}} + \text{TC}^{\text{oper}} + \text{TC}^{\text{tax}} \tag{7}\]

TC<sup>trans</sup> indicates the logistics transportation of IFA from all incinerators to the utilization plants, coal fly ash from the nearest coal-fired power plant to utilization plants, and other materials and solid waste to the final disposal sites.

\[\text{TC}^{\text{trans}} = \sum_{r}^{R} \sum_{g}^{G} \sum_{t}^{T} \text{utc}^{\text{ifa}} \times \text{add}_{g,r} \times m_{g}^{\text{ifa}} \times X_{g,r,t} + \sum_{r}^{R} \sum_{g}^{G} \sum_{t}^{T} \text{utc}^{\text{ifa}} \times \text{add}_{g,r}^{\text{ifa}} \times m_{t}^{\text{ifa}} \times X_{g,r,t} + \sum_{r}^{R} \sum_{g}^{G} \sum_{t}^{T} \text{utc}^{\text{other}} \times \text{add}^{\text{other}} \times m_{t}^{\text{other}} \times m_{g}^{\text{ifa}} \times X_{g,r,t} \times X_{g,r,t} \tag{8}\]

TC<sup>cap</sup> indicates the annualized depreciation costs of fixed assets. These costs comprise the capital investment associated with IFA utilization plants and pipelines for wastewater discharge from the factory to the WWTP equipped with sea vents.

\[\text{TC}^{\text{cap}} = \sum_{t}^{T} \sum_{r}^{R} \left( \text{FIXC}_{r,t} + \text{FIXP}_{r,t} \right) \times \frac{(1 - \text{dr})}{\text{plt}} \tag{9}\]

\(\text{FIXC}_{r,t}\) is the capital cost of plant \(r\) equipped with technology \(t\), expressed by an interpolated piecewise linear cost curve for each capacity level.<sup>55</sup>

\[\text{FIXC}_{r,t} = \text{FIXC}_{r}^{\text{cap}} + \left( \frac{\text{FIXC}_{r}^{\text{cap}} - \text{FIXC}_{r}^{\text{cap}}}{\text{cap}_{r} - \text{cap}_{r}} \right) \times \left( \text{cap}_{r} - \text{cap}_{r} \right) \tag{10}\]

\[\text{cap}_{r} = \sum_{g}^{G} \sum_{t}^{T} m_{g}^{\text{ifa}} \times X_{g,r,t} \tag{11}\]

\(\text{FIXP}_{r,t}\) is the capital cost of the wastewater pipeline for plant \(r\) equipped with technology \(t\).

\[\text{FIXP}_{r,t} = \text{add}_{r}^{\text{pipe}} \times \text{fixc}_{r}^{\text{pipe}} \tag{12}\]

TC<sup>oper</sup> indicates the annualized operation costs. These costs include energy consumption, material costs, waste disposal costs, and labor costs. Energy consumption and material costs are related to technology, as well as facilities. Some candidate sites can provide free electricity, steam

## Page 5

the coal fly ash from the coal-fired power plant to plant \(r\), other feedstocks, and solid wastes to the final disposal site.

\[
f_{t_1} = \sum_{g}^{G} \sum_{r}^{R} m_{g}^{\text{ifa}} \times X_{g,r,t_1} \tag{19}
\]

\[
f_{t_2} = \sum_{g}^{G} \sum_{r}^{R} m_{g}^{\text{ifa}} \times X_{g,r,t_2} \tag{20}
\]

\[
f_{t_3} = \sum_{g}^{G} \sum_{r}^{R} m_{g}^{\text{ifa}} \times X_{g,r,t_3} \tag{21}
\]

where \(f_{t_1}\) is the final demand for IFA\(_{t_1}\) sectors, which indicates the amounts of IFA processed by the "IFA-to-brick-and-salt" technology in the IFA utilization network, \(f_{t_2}\) indicates the amounts of IFA processed by the "IFA-to-brick" technology in the IFA utilization network, and \(f_{t_3}\) indicates the amounts of IFA processed by the "IFA-to-clinker" technology in the IFA utilization network.

Allocation Constraints. All IFA generated in site \(g\) can only ship to just one IFA processing plant \(r\), according to the current status of IFA management in Shanghai.

\[
\sum_{t}^{T} \sum_{r}^{R} X_{g,r,t} = 1, \quad \forall g \in G \tag{22}
\]

Mass Balance Constraints. Mass input–output constraints ensure that no incinerator site may keep the waste.

\[
\sum_{g}^{G} \sum_{r}^{R} m_{g}^{\text{ifa}} \times X_{g,r,t} = \sum_{g}^{G} m_{g}^{\text{fa}} \tag{23}
\]

Bounding Constraints. The number of IFA utilization plants should be bound by the corresponding quantitative range. This relationship can be modeled by the following inequality

\[
M_{\text{min}} \leq \sum_{t}^{T} \sum_{r}^{R} \sum_{g}^{G} X_{g,r,t} \leq M_{\text{max}}, \quad \forall t \in T \tag{24}
\]

where \(M_{\text{min}}\) and \(M_{\text{max}}\) denote the minimum and maximum quantitates of IFA processing plants, respectively.

If an IFA utilization plant is established, its processing capacity should be bound by the corresponding capacity range. This relationship can be modeled by the following inequality

\[
\max_{g}^{G} \sum_{t}^{T} \sum_{r}^{R} m_{g}^{\text{ifa}} \times X_{g,r,t} \leq \max_{g}^{G} \sum_{t}^{T} m_{g}^{\text{fa}} \times X_{g,r,t} \leq \max_{g}^{G} \sum_{t}^{T} m_{g}^{\text{ifa}} \times X_{g,r,t} \tag{25}
\]

where \(\max_{g}^{G} \sum_{t}^{T} m_{g}^{\text{ifa}} \times X_{g,r,t}\) denotes the minimum and maximum capacities of the IFA utilization plant, respectively.

Other Logical Constraints. Only one technology \(t\) can only be chosen for each IFA utilization plant \(r\), considering the real statute of investment cost and operation scale from the perspective of investors.

This constraint is given by

\[
\sum_{t}^{T} \sum_{g}^{G} X_{g,r,t} \leq 1, \quad \forall r \in R \tag{26}
\]

Limited by urban planning of Shanghai, candidate sites \(r\) near the WWTP can choose technology \(t_1\) or technology \(t_2\), while other candidate sites \(r\) can only choose technology \(t_1\). Also, candidate sites \(r\) allowed to build cement kilns can only choose technology \(t_3\).

\[
X_{g,r,t_1} = 0, \quad \forall r \in R_c(r) \tag{27}
\]

\[
X_{g,r,t_2} = 0, \quad \forall r \in R_o(r) \cup R_c(r) \tag{28}
\]

## Page 6

Figure 3. GWP<sub>100</sub> burdens of four IFA treatment scenarios in Shanghai, China (ton CO<sub>2</sub>/ton IFA). IFA to salts and brick (IFA<sub>ti</sub>), IFA to brick and wastewater discharge (IFA<sub>ti</sub>), IFA to clinker (IFA<sub>ti</sub>), and IFA to landfills after stabilization (landfill).

\[
X_{g,r,t_3} = 0, \quad \forall r \in R_i(r) \cup R_o(r)
\]  

(29)

Solution Algorithm. The optimization formulation is a multi-objective integer nonlinear programing (INLP) problem. Nonlinear terms are introduced in the economic objective function to calculate the annualized depreciation costs of the IFA utilization network, while all the other constraints are linear with integer variables. Although the weighted sum method is one of the most widely used approaches in solving the MOO problem, it needs to assign a preference order to the multiobjectives choosing weighting coefficients and only works for convex Pareto fronts. Hence, we apply the linear approximation method to reformulate the resulting problem as the linear programming (NP) problem, then it is easily solved after using the CPLEX solver in MATLAB. The Pareto solutions are obtained by the augmented \(\epsilon\)-constraint method to reveal the trade-off between economics and environmental performances of IFA utilization networks. The solving time using this solver is about two working days (≈37 h) using an 11th Gen Intel(R) Core (TM) i5-1155G7@2.50 GHz and 16 GB RAM.

Data Sources. To conduct the HLCA of the IFA utilization network, both bottom-up process data and Chinese Environmentally Extended Input–Output (CEEIO) data are required. The zero burden of IFA assumption is used for LCI data collection, and the year 2012 is selected as the baseline in this study. We collect the input–output inventory of three utilization technologies and landfill disposal from enterprises in Zhejiang, Jiangsu, and Shanghai via plant investigation and establish the transfer coefficient model based on the original mass balance in the collected inventory data to track the whereabouts of recyclable elements and contaminants. Considering the high chlorine content of IFA in Shanghai after compulsory garbage classification, we conduct the washing process pilots with IFA generated from the grate incinerator to track the main components in the washing effluents and washed IFA residue (Supporting Information Table S2 and Figure S7). Finally, taking transfer coefficients in the collected inventory data and pilot tests results as a conversion medium, we get the bottom-to-top data of three utilization technologies and landfill disposal in this study (Supporting Information Table S3) and convert them into monetary units following the ratio of producers' price to purchasers' price (Supporting Information Table S4). For CEEIO data, GHG emission data are from the CEEIO database developed by Liang following the form of Chinese SUTs consisting of 42 industry sectors and 42 commodity sectors.

Economic data includes sales revenue and cost. For the sales revenue, the IFA service price is collected from the operating service charge list set by the Shanghai Municipal Government, and byproduct prices are obtained from the enterprise or public domain reflecting their market prices. While the operating, transportation, and depreciation costs are collected from enterprise investigations and their environmental impact assessment reports. Similarly, all economic data corresponding to functional units are converted to 2012 constant prices.

Sensitivity Analysis. The market acceptability of byproducts is one of the key bottlenecks for solid waste utilization technology development. Theoretically, the expected sale price of processed byproducts should be consistent with that of the traditional products. However, the market's perceptions influence the success of remanufactured products since consumers nowadays do not show a propensity toward adopting remanufactured products or waste products as a substitute for new products. Thus, due to market acceptance uncertainty, the actual sale price of byproducts may be lower or far lower than that of traditional industrial products.

It is well known that cement kiln codisposal is widely used at home and abroad, and the sale price of clinkers coproduced with IFA is consistent with that of traditional clinker products. We propose four scenarios focusing on price shock on nonthermally processed IFA byproducts to explore optimal solutions for the IFA utilization network under market acceptance uncertainty. In scenario 1 (S1), scenario 2 (S2), and scenario 3 (S3), IFA byproducts (steam-cured brick, sodium chloride, and potassium chloride) are sold at 90, 80, and 60% of the price of conventional products, respectively, whereas scenario 4 (S4) reflects the differences in market acceptance of different IFA byproducts: steam-cured brick and potassium chloride are sold at only 80 and 50% of the price of conventional products, and sodium chloride is for free.

RESULTS AND DISCUSSION

HLCA Results. We compare the GWP<sub>100</sub> burdens on three IFA utilization technologies with landfill disposal using the HLCA approach (Supporting Information Figures S4 and S6). The transportation distance of all feedstock and waste disposal is unified as 100 km. As depicted in Figure 3, the allocation of byproducts has a significant influence on HLCA results of three IFA utilization technologies. With byproduct offsetting, the GWP<sub>100</sub> burden of IFA<sub>ti</sub>, IFA<sub>t2</sub>, and IFA<sub>ti</sub> is 392.10, 333.50, and 626.20 kg CO<sub>2</sub> eq, respectively, which is decreased by 79.55, 81.09, and 92.12% in baseline scenarios (without byproduct offsetting). Notably, nonthermally processed

## Page 7

utilization technologies ( \(\text{IFA}_{t_1}\) and \(\text{IFA}_{t_2}\) ) perform much better than IFA to clinkers (\(\text{IFA}_{t_3}\) ) in scenarios with or without allocation of byproducts.

Direct impacts caused by IFA utilization technologies' emission on site and the indirect impacts from various economic sector groups are explored (Supporting Information Figure S8). In terms of direct emissions, three alternatives all exhibit a positive value. The direct \(\text{GWP}_{100}\) of \(\text{IFA}_{t_3}\) is 20 times more than that of \(\text{IFA}_{t_1}\) and \(\text{IFA}_{t_2}\) because codisposal with cement kiln generates the overwhelming majority of \(\text{CO}_2\) through coal combustion, the decomposition of fly ash, and limestone in the calcination process. However, the major contributor to direct GHG emissions in \(\text{IFA}_{t_1}\) and \(\text{IFA}_{t_2}\) is the combustion of natural gas for the pyrolysis of IFA at low temperature and diesel for transportation. In terms of indirect emissions, IFA to clinkers has much more offsetting impacts from the "manufacture of nonmetallic mineral products" and "manufacture of chemicals and chemical products" than \(\text{IFA}_{t_1}\) and \(\text{IFA}_{t_2}\) due to the allocation of the clinker byproduct, despite that it makes a higher embodied \(\text{GWP}_{100}\) on the "manufacture of refined petroleum, coke products, and processing of nuclear fuel" and "manufacture and processing of metals". However, lower energy consumption compared with \(\text{IFA}_{t_3}\) and indirect emission from the sector "production and supply of electricity and steam" are the main sources of \(\text{GWP}_{100}\) for nonthermal IFA technology \(\text{IFA}_{t_1}\) and \(\text{IFA}_{t_2}\) accounting for 74.34 and 72.95% of the total positive value, respectively. Hence, nonthermally processed utilization technologies (\(\text{IFA}_{t_1}\) and \(\text{IFA}_{t_2}\) ) moving toward renewable energy can help to further reduce \(\text{GWP}_{100}\) burdens.

In addition, we further examine the impact of distance uncertainty, which fluctuates between 0 and 100 km, on HLCA results. As Figure 3 depicts, nonthermally processed IFA utilization technologies (\(\text{IFA}_{t_1}\) and \(\text{IFA}_{t_2}\) ) exhibit lower \(\text{GWP}_{100}\) than that of landfills when the transportation distance is no more than 57.10 and 74.6 km, respectively. Besides, GHG emissions from transportation will significantly affect the \(\text{GWP}_{100}\) burden of nonthermally processed IFA utilization technologies since the ratio of \(\text{GWP}_{100}\) decreases from 4.04 to 1.17 when the transport distance increases from 0 to 100 km, caused by \(\text{IFA}_{t_1}\) and \(\text{IFA}_{t_2}\) . That is to say, not only the technology selection but also the layout of the IFA utilization plant and feedstock supplier are quite important since previous assessment results may be overturned under fluctuations in transport distances. However, in a real case, the decision-maker also needs to consider the investor's profit expectations, which will lead to a more complicated decision-making system.

**Optimization Results of the IFA Utilization Network.** Different from just technology selection, the MOO model of the IFA utilization network proposed in this paper could provide package solutions including optimal technology, facility layout, and logistics. By solving the INLP model, we obtain the Pareto-optimal curve consisting of 15 suboptimal solutions in Figure 4. The \(x\)-axis represents the annualized economic profit of the IFA utilization network, and the \(y\)-axis represents the \(\text{GWP}_{100}\) generated by all activities within the network. When the \(\text{GWP}_{100}\) generated by the utilization network reduces from 136.32 to 35.56 kiloton \(\text{CO}_2\) eq, the corresponding annualized economic profit reduces from 781.59 to 710.57 million yuan. The trend of this Pareto curve reveals the trade-off between economics and environmental performances. The smaller the impacts on \(\text{GWP}_{100}\) , the lower the economic profit resulting from the IFA utilization network. The minimum \(\text{GWP}_{100}\) burden is presented by Pareto-optimal solution point A, while the most profitable solution is presented by point C. In addition, the choice of point B as the most satisfying solution (good choice point) can be argued by the fact that from point A to point B, the economic profit has been significantly improved, while there is only a small increase of the impacts on \(\text{GWP}_{100}\) .

The plant locations, IFA logistics, technology options, and byproducts for the three Pareto solutions are given in Figure 5 and Table 1. The results of point A are obtained by minimizing impacts on \(\text{GWP}_{100}\) without setting any budget on the project profit. From this case, we can see that three IFA utilization facilities are located at coal-fired power plants (r12, r13, and r14), with capacities of 140, 140, and 50 thousand tons/year, respectively. The optimal location decisions of solution point A certainly lead to zero-distance transportation of coal fly ash. The mixed use of IFA-to-brick and wastewater discharge (\(\text{IFA}_{t_1}\) ) and IFA-to-brick and salt (\(\text{IFA}_{t_2}\) ) technologies is caused by the trade-off between location limitation of the latter technology and coal fly ash shipping. For the "good choice" solution (as point B in Figure 4), plant location, technology selections, and IFA logistics are quite different from point A. In this case, the annual economic profit of the IFA utilization network is 770.31 million yuan, and the corresponding \(\text{GWP}_{100}\) is 46.79 kiloton \(\text{CO}_2\) eq. IFA utilization plants are located at r3, r13, and r14, all of which are equipped with \(\text{IFA}_{t_1}\) technology. Compared with \(\text{IFA}_{t_2}\) technology, the industrial salt produced in the mechanical vapor recompression process of \(\text{IFA}_{t_1}\) technology can provide additional sales revenue. For the annual profit maximization solution (as point C in Figure 4), technology selection is the same as the "good choice" solution, while decisions of optimal location and IFA logistics are different. The IFA utilization facilities are located at MSW incineration plants (r3, r5, and r10) close to coal-fired power plants (r12, r13, and r14). This location decision not only effectively reduces the transport cost of coal fly ash but also the

## Page 8

cost of steam consumption. Waste incinerators could provide steam at below-market prices, which is not a mature byproduct entering the energy supply market. It is noteworthy that no Pareto-optimal points have selected IFA<sub>t</sub> technology due to the much higher GWP<sub>100</sub> value of IFA than that of IFA<sub>t</sub> and IFA<sub>t<sub>2</sub></sub>.

Solutions on the Pareto-optimal curve of IFA utilization network optimization depict that the GWP<sub>100</sub> value is more sensitive than the economic profit. From point A to point C, the annual profit increases by 10%, while the impact on GWP<sub>100</sub> increases by 283.35%. It results from the decision changes in technology selections, plant location, and feedstock logistics, while the sharp decrease in the annual GWP value after point B is mainly caused by the rapid growth of network logistic transport distance. Additionally, decisions on plant location and feedstock logistics reveal that coal fly ash has more important effects on the GWP<sub>100</sub> value and economic profit performance of IFA utilization network optimization results. This is because of the additional limitation of detoxified.

### Table 1. Detailed Information on Pareto-Frontier Solutions for the IFA Utilization Network

| solutions | location | technology | capacity (kiloton) | IFA treatment service (kiloton) | steam-cured brick | sodium chloride | potassium chloride |
|-----------|----------|-----------|-------------------|-----------------------------|-------------------|-----------------|-------------------|
| point A    | r12      | IFA<sub>t</sub> | 140                | 136.88                     | 1019.31          | 0.00            | 0.00              |
|           | r13      | IFA<sub>t</sub> | 140                | 131.40                     | 991.41           | 43.83           | 11.00             |
|           | r14      | IFA<sub>t</sub> | 50                 | 49.28                      | 371.78           | 16.44           | 4.12              |
| point B    | r3       | IFA<sub>t</sub> | 50                 | 49.28                      | 371.78           | 16.44           | 4.12              |
|           | r13      | IFA<sub>t</sub> | 140                | 131.40                     | 991.41           | 43.83           | 11.00             |
|           | r14      | IFA<sub>t</sub> | 140                | 136.88                     | 1032.72          | 45.65           | 11.46             |
| point C    | r3       | IFA<sub>t</sub> | 130                | 125.93                     | 950.10           | 42.00           | 10.54             |
|           | r5       | IFA<sub>t</sub> | 130                | 120.45                     | 908.80           | 40.18           | 10.08             |
|           | r10      | IFA<sub>t</sub> | 80                 | 71.18                      | 537.02           | 23.74           | 5.96              |

### Figure 5. IFA logistics of Pareto-frontier solutions for the IFA utilization network.

### Figure 6. Pareto-optimal curves of the IFA utilization network under price shocks on nonthermally processed byproducts. Baseline represents the Pareto-optimal curve without price shock; S1, S2, S3, and S4 represent four different price shock scenarios.

## Page 9

Figure 7. IFA logistics comparison of solution points by maximizing the annual profit of the IFA utilization network: points \((C_{s1}\) and \(C_{s2})\) in price shock scenarios (S1 and S2) and the baseline point (C).

IFA as substitutes for concrete, clinker, and cement production. All the solutions on the Pareto-optimal curve tend to locate the IFA utilization plant at coal-fired power plants (r12, r13, and r14) or incineration plants close to the coal-fired power plants (r3, r5, and r10) from 19 candidate sites to keep the transportation cost and environmental impact of coal fly ash shipping as minimum as possible. In contrast, the transport distance of IFA in the optimal network logistics is not the shortest.

Sensitivity Analysis Results. The Pareto-optimal curves of the IFA utilization network under price shocks reflect that market acceptance of nonthermally processed byproducts is crucial for optimization results. All scenarios in Figure 6 manifest that the sales revenue of nonthermally processed byproducts decreased as the price shock intensified, and then the slope of Pareto curves changed. First, the Pareto-optimal solution points \((A_{s1}, A_{s2}, A_{s3},\) and \(A_{s4})\) minimizing the GWP\(_{100}\) of four price shock scenarios are analyzed. The GWP\(_{100}\) value of these solution points \((A_{s1}, A_{s2}, A_{s3},\) and \(A_{s4})\) is the same as point A on the baseline curve in Figure 4 due to the same choice of plant location, IFA logistics, and nonthermal processing technologies. Nevertheless, the annual economic profit of the IFA utilization network has fallen by roughly 10.37, 20.72, 51.79, and 23.42%, respectively, since nonthermal processing technologies would produce byproducts hit by price shock. Next, in four price shock scenarios, the performance of Pareto-optimal solution points \((C_{s1}, C_{s2}, C_{s3},\) and \(C_{s4})\) maximizing annual profit is also changed. In comparison with point C on the baseline curve, the annual profit of each point on price shock scenarios goes down slightly by 4.70, 6.54, 9.74, and 10.86%, respectively, while their annual GWP\(_{100}\) goes up by 33.69, 54.31, 54.31, and 54.31%. In addition, Figure 7 depicts the shift of IFA utilization technology to IFA\(_{t3}\) that is immune to price shocks and the resulting changes in plant location and IFA logistics. In scenario S1, where nonthermal IFA byproducts are 10% below the market price of conventional products, the mixed use of IFA\(_{t1}\) and IFA\(_{t3}\) is preferred for IFA utilization network optimization. Moreover, with market acceptance continuously declining (S2, S3, and S4), to maximize annual profit, the three cement kiln candidates (r17, r18, and r19) equipped with IFA\(_{t3}\) technology are selected to avoid the production of nonthermally processed byproducts.

From the perspective of an environmental policymaker, in price shock scenarios, the preference for minimizing the global warming potential will lead to the decline of the annual economic profit. In scenario S3 where nonthermal IFA byproducts are 40% below the market price, the annual economic profit at the solution point \((A_{S3})\) significantly declined up to 51.79% compared with point A. However, from an investor’s point of view, if they want to maintain a certain profit margin, additional environmental impact is unavoidable. As shown by the gray dotted line standing upright in Figure 6, the annual profit of solution points \(B_{s1}\) and \(B_{s2}\) equipped with IFA\(_{t3}\) technology would not fall below that of point A, but the

## Page 10

GWP<sub>100</sub> burden increased by 2.43 and 4.47 times. Detailed solutions of Pareto points described above are illustrated in Table S5. In this case, the investors will turn to technology with greater environmental impact in pursuit of profit to counter the price shock caused by the lack of market acceptance.

**Implication of IFA Utilization Network Optimization.** Extendable Applicability of the IFA Utilization Network Optimization Model in Solid Waste Management. This study first proposes a new method of IFA utilization network design that incorporates HLCA and economic performance evaluation within a MOO framework to determine the optimal technology, facility layout, and logistics. The obtained Pareto solutions for IFA utilization network optimization can appease most stakeholders without large compromises. Moreover, different from the traditional industrial processes, the recycling process of solid waste not only provides solid waste treatment services but also produces various types of byproducts. Therefore, the offsetting impacts of byproducts replacing traditional ones on economic sectors can be well evaluated with the HLCA model extending to the entire economic system. Generally, the optimization of the IFA utilization network is just a microcosm of the solid waste utilization process. Therefore, integrating HLCA with the MOO model in this paper can be extended to the design and optimization of other solid waste recycling systems. Also, more perspectives can be integrated into this approach, such as social benefit indicators and the game between the government and private investors.

**Cooperative Utilization Improving the Market Acceptability of Byproducts.** As discussed above, Pareto solutions indicate that nonthermal processes have better performances than IFA to clinkers from both economic or environmental perspectives if byproducts can be well accepted as conventionally manufactured products. However, in a real case, the market acceptance of nonthermally processed byproducts will affect the decision-makers' confidence in nonthermal processing technology. As Figure 6 manifests, the sales revenue of nonthermally processed byproducts decreases as the price shock intensifies, and the IFA-to-clinker process with a much higher GWP<sub>100</sub> burden will replace nonthermally processed technologies. However, this high-carbon emission technology runs counter to the dual-carbon target proposed by the Chinese government. Therefore, in order to avoid the blocking of the IFA nonthermal utilization industrial chain caused by price shocks due to uncertainty of market acceptance, the high-value utilization industrial chain of IFA byproducts needs to be extended. For example, the secondary industrial salts generated by IFA nonthermal utilization are not well accepted by the market, while there is a large demand for sodium chloride in the chlor-alkali industry. The government could promote the point-to-point utilization of secondary industrial salts through policy design and standard implementation in order to improve market acceptability.

**Industrial Symbiosis Boosting the Better Benefits of the IFA Utilization Network.** The steam utilization of waste incineration plants has always been a shortcoming in China's energy industrial planning, while IFA nonthermal utilization technology needs a large amount of steam in salt crystallization vaporization and the brick production process. This study provides a perspective connecting the IFA nonthermal utilization industry with the steam supply market of waste incineration plants. As shown in Figure 4, to peruse the maximum annual economic profit, Pareto point C recommends that nonthermal processing facilities should be located in a waste incineration plant near a coal-fired power plant and not the coal-fired power plants, which can minimize the GWP<sub>100</sub> burden of the IFA utilization network. It results from the lower consumption cost of steam provided by the industrial symbiosis mode. If waste incineration plants could supply steam for the nonthermal IFA utilization process, both the IFA utilization industrial chain and MSW incineration industry chain will achieve better environmental and economic benefits with this industrial symbiosis mode.

**CONCLUSIONS AND FUTURE RESEARCH**

This study analyzes the GWP<sub>100</sub> of three IFA utilization technologies with HLCA based on SUTs and then further identifies the optimal design and operational alternatives for the IFA utilization network in Shanghai by integration of HLCA with MOO. Our findings present an environmental performance assessment of IFA utilization from a macro-sectoral perspective with consideration of process-based data and provide a wider perspective to promote the sustainable development of the IFA utilization network considering both economic and environmental criteria. In addition, this work also provides scientific foundations to improve the environmental and economic performance of IFA utilization systems in Chinese cities and other countries.

Some limitations of this study should be mentioned. First, this study primarily assesses the GWP<sub>100</sub> and economic profit of the IFA utilization network. Other environmental impacts (such as toxicity, acidification, and eutrophication) and social impacts are also important elements of sustainability. Future studies should pay special attention to assessing the comprehensive sustainability performances. Second, the Chinese make-use tables in the 42-sector format are highly aggregated, while a higher sector resolution can provide more detailed information on the economic structure. Third, the case study focuses on the optimization of location, technology, and logistics, and more variables (renewable or traditional energy, more utilization technology, and fluctuating price systems) need to be included in network optimization in the future. Finally, the policy relevance of the optimization results is dependent on the quality of the data used.

**ASSOCIATED CONTENT**

**Supporting Information**

The Supporting Information is available free of charge at https://pubs.acs.org/doi/10.1021/acssuschemeng.2c01468.

MSW incineration plants; IFA utilization and disposal technologies; framework of the HLCA model, IFA composition; bottom-up process data; price information; HLCA results; Pareto solutions under price shocks; and nomenclature (PDF)

**AUTHOR INFORMATION**

**Corresponding Authors**

**Jingru Liu** – State Key Laboratory of Urban and Regional Ecology, Research Center for Eco-Environmental Sciences, Chinese Academy of Sciences, Beijing 100085, China; Phone: +86-10-62849110; Email: liujingru@rcees.ac.cn  
**Guangren Qian** – SHU Center of Green Urban Mining & Industry Ecology, School of Environmental and Chemical Engineering, Shanghai University, Shanghai 200444, China;

## Page 11

Authors
Yao Wang – SHU Center of Green Urban Mining & Industry
Ecology, School of Environmental and Chemical Engineering,
Shanghai University, Shanghai 200444, China; Shanghai
Institute of Geological Survey, Shanghai 200072, China
Jin Dong – SHU Center of Green Urban Mining & Industry
Ecology, School of Environmental and Chemical Engineering,
Shanghai University, Shanghai 200444, China
Rufeng Zheng – SHU Center of Green Urban Mining & Industry
Industry Ecology, School of Environmental and Chemical
Engineering, Shanghai University, Shanghai 200444, China
Yang Yue – SHU Center of Green Urban Mining & Industry
Ecology, School of Environmental and Chemical Engineering,
Shanghai University, Shanghai 200444, China
Yu Zhang – SHU Center of Green Urban Mining & Industry
Ecology, School of Environmental and Chemical Engineering,
Shanghai University, Shanghai 200444, China
Complete contact information is available at:
https://pubs.acs.org/10.1021/acssuschemeng.2c01468

Notes
The authors declare no competing financial interest.

ACKNOWLEDGMENTS
This study was funded by the National Key Research and Development Program of China (no. 2019YFC1906900).

REFERENCES
(1) Wang, B.; Fan, C. Hydration behavior and immobilization mechanism of MgO–SiO2–H2O cementitious system blended with MSWI fly ash. Chemosphere 2020, 250, 126269.
(2) Fan, C.; Wang, B.; Zhang, T. Review on Cement Stabilization/Solidification of Municipal Solid Waste Incineration Fly Ash. Adv. Mater. 2018, 2018, 5120649.
(3) Luo, H.; Cheng, Y.; He, D.; Yang, E.-H. Review of leaching behavior of municipal solid waste incineration (MSWI) ash. Sci. Total Environ. 2019, 668, 90–103.
(4) Fan, W.-D.; Liu, B.; Luo, X.; Yang, J.; Guo, B.; Zhang, S.-G. Production of glass-ceramics using Municipal solid waste incineration fly ash. Rare Met. 2019, 38, 245–251.
(5) Guo, X.; Shi, H.; Wu, K.; Ju, Z.; Dick, W. A. Performance and risk assessment of alinite cement-based materials from municipal solid waste incineration fly ash (MSWIFA). Mater. Struct. 2016, 49, 2383–2391.
(6) Loginova, E.; Proskurnin, M.; Brouwers, H. J. H. Municipal solid waste incineration (MSWI) fly ash composition analysis: A case study of combined chelatant-based washing treatment efficiency. J. Environ. Manage. 2019, 235, 480–488.
(7) Marieta, C.; Guerrero, A.; Leon, I. Municipal solid waste incineration fly ash to produce eco-friendly binders for sustainable building construction. Waste Manag. 2021, 120, 114–124.
(8) Čarnogurská, M.; Lázár, M.; Puškár, M.; Lengyelová, M.; Václav, J.; Sirilová, L. Measurement and evaluation of properties of MSW fly ash treated by plasma. Measurement 2015, 62, 155–161.
(9) Ma, W.; Shi, W.; Shi, Y.; Chen, D.; Liu, B.; Chu, C.; Li, D.; Li, Y.; Chen, G. Plasma vitrification and heavy metals solidification of MSW and sewage sludge incineration fly ash. J. Hazard. Mater. 2021, 408, 124809.
(10) Ma, W.; Fang, Y.; Chen, D.; Chen, G.; Xu, Y.; Sheng, H.; Zhou, Z. Volatilization and leaching behavior of heavy metals in MSW incineration fly ash in a DC arc plasma furnace. Fuel 2017, 210, 145–153.
(11) Lederer, J.; Trinkel, V.; Fellner, J. Wide-scale utilization of MSWI fly ashes in cement production and its impact on average heavy metal contents in cements: The case of Austria. Waste Manag. 2017, 60, 247–258.
(12) Zhao, H.-I.; Liu, F.; Liu, H.-Q.; Wang, L.; Zhang, R.; Hao, Y. Comparative life cycle assessment of two ceramiste production technologies for reusing municipal solid waste incinerator fly ash in China. Waste Manag. 2020, 113, 447–455.
(13) Bogush, A. A.; Stegemann, J. A.; Zhou, Q.; Wang, Z.; Zhang, B.; Zhang, T.; Zhang, W.; Wei, J. Co-processing of raw and washed air pollution control residues from energy-from-waste facilities in the cement kiln. J. Clean. Prod. 2020, 254, 119924.
(14) Yang, Z.; Tian, S.; Ji, R.; Liu, L.; Wang, X.; Zhang, Z. Effect of water-washing on the co-removal of chlorine and heavy metals in air pollution control residue from MSW incineration. Waste Manag. 2017, 68, 221–231.
(15) Mao, Y.; Wu, H.; Wang, W.; Jia, M.; Che, X. Pretreatment of municipal solid waste incineration fly ash and preparation of solid waste source sulphoaluminate cementitious material. J. Hazard. Mater. 2020, 385, 121580.
(16) Fellner, J.; Lederer, J.; Purgar, A.; Winterstetter, A.; Rechberger, H.; Winter, F.; Laner, D. Evaluation of resource recovery from waste incineration residues—The case of zinc. Waste Manag. 2015, 37, 95–103.
(17) Tang, J.; Su, M.; Zhang, H.; Xiao, T.; Liu, Y.; Liu, Y.; Wei, L.; Ekberg, C.; Steenari, B.-M. Assessment of copper and zinc recovery from MSWI fly ash in Guangzhou based on a hydrometallurgical process. Waste Manag. 2018, 76, 225–233.
(18) Yang, Z.; Tian, S.; Liu, L.; Wang, X.; Zhang, Z. Application of washed MSWI fly ash in cement composites: long-term environmental impacts. Environ. Sci. Pollut. Res. 2018, 25, 12127–12138.
(19) Liu, X.; Zhao, X.; Yin, H.; Chen, J.; Zhang, N. Intermediate-calcium based cementitious materials prepared by MSWI fly ash and other solid wastes: hydration characteristics and heavy metals solidification behavior. J. Hazard. Mater. 2018, 349, 262–271.
(20) Yang, Z.; Ji, R.; Liu, L.; Wang, X.; Zhang, Z. Recycling of municipal solid waste incineration by-product for cement composites preparation. Constr. Build. Mater. 2018, 162, 794–801.
(21) Xue, Y.; Liu, X. Detoxification, solidification and recycling of municipal solid waste incineration fly ash: A review. Chem. Eng. J. 2021, 420, 13034910.
(22) Xiao, H.; Cheng, Q.; Liu, M.; Li, L.; Ru, Y.; Yan, D. Industrial disposal processes for treatment of polychlorinated dibenzo-p-dioxins and dibenzofurans in municipal solid waste incineration fly ash. Chemosphere 2020, 243, 125351.
(23) Hung, P. C.; Chen, Q. H.; Chang, M. B. Pyrolysis of MWI fly ash—Effect on dioxin-like congeners. Chemosphere 2013, 92, 857–863.
(24) Wang, X.; Zhang, L.; Zhu, K.; Li, C.; Zhang, Y.; Li, A. Distribution and chemical species transition behavior of chlorides in municipal solid waste incineration fly ash during the pressure-assisted sintering treatment. Chem. Eng. J. 2021, 415, 128873.
(25) Mendes, M. R.; Aramaki, T.; Hanaki, K. Comparison of the environmental impact of incineration and landfilling in São Paulo City as determined by LCA. Resour. Conserv. Recycl. 2004, 41, 47–63.
(26) Aubert, J. E.; Husson, B.; Vaquier, A. Use of municipal solid waste incineration fly ash in concrete. Cem. Concr. Res. 2004, 34, 957–963.
(27) Zheng, R.; Wang, Y.; Liu, Z.; Zhou, J.; Yue, Y.; Qian, G. Environmental and economic performances of municipal solid waste incineration fly ash low-temperature utilization: An integrated hybrid life cycle assessment. J. Clean. Prod. 2022, 340, 130680.
(28) Huang, T. Y.; Chiueh, P. T.; Lo, S. L. Life-cycle environmental and cost impacts of reusing fly ash. Resour. Conserv. Recycl. 2017, 123,

## Page 12

(30) Huber, F.; Fellner, J. Integration of life cycle assessment with monetary valuation for resource classification: The case of municipal solid waste incineration fly ash. Resour. Conserv. Recycl. 2018, 139, 17–26.  
(31) Shanmugam, K.; Jansson, S.; Gadhamshetty, V.; Matsakas, L.; Rova, U.; Tysklind, M.; Christakopoulos, P.; Upadhyayula, V. K. K. Ecoefficiency of Thermal Insulation Sandwich Panels Based On Fly Ash Modified with Colloidal Mesoporous Silica. ACS Sustain. Chem. Eng. 2019, 7, 20000–20012.  
(32) Suh, S. Functions, commodities and environmental impacts in an ecological-economic model. Ecol. Econ. 2004, 48, 451–467.  
(33) Agez, M.; Majeau-Bettez, G.; Margni, M.; Strömman, A. H.; Samson, R. Lifting the veil on the correction of double counting incidents in hybrid life cycle assessment. J. Ind. Ecol. 2020, 24, 517–533.  
(34) Peters, G. P.; Hertwich, E. G. A comment on “Functions, commodities and environmental impacts in an ecological–economic model”. Ecol. Econ. 2006, 59, 1–6.  
(35) Strömman, A. H.; Peters, G. P.; Hertwich, E. G. Approaches to correct for double counting in tiered hybrid life cycle inventories. J. Clean. Prod. 2009, 17, 248–254.  
(36) Zhao, S.; You, F. Comparative Life-Cycle Assessment of Li-Ion Batteries through Process-Based and Integrated Hybrid Approaches. ACS Sustain. Chem. Eng. 2019, 7, 5082–5094.  
(37) DeRousseau, M. A.; Kasprzyk, J. R.; Srubar, W. V. Computational design optimization of concrete mixtures: A review. Cem. Concr. Res. 2018, 109, 42–53.  
(38) Dabbaghi, F.; Tanhadoust, A.; Nehdi, M. L.; Nasrollahpour, S.; Dehestani, M.; Yousefpour, H. Life cycle assessment multi-objective optimization and deep belief network model for sustainable lightweight aggregate concrete. J. Clean. Prod. 2021, 318, 128554.  
(39) Nguyen, T. T. H.; Yamaki, T.; Taniguchi, S.; Endo, A.; Kataoka, S. Integrating life cycle assessment for design and optimization of methanol production from combining methane dry reforming and partial oxidation. J. Clean. Prod. 2021, 292, 125970.  
(40) Yang, P.; Yuan, M.; Liu, Z.; Xie, N.; Liu, Y.; Yang, S. Multi-objective optimization and life cycle assessment of a cascade system integrating LiBr/H2O absorption refrigeration with transcritical CO2 power cycle. Energy Convers. Manage. 2021, 244, 114453.  
(41) Esteves, E. M. M.; Brigagão, G. V.; Morgado, C. R. V. Multi-objective optimization of integrated crop-livestock system for biofuels production: A life-cycle approach. Renewable Sustainable Energy Rev. 2021, 152, 111671.  
(42) Liu, Z.; Xu, C.; Xu, T.; Jia, H.; Zhang, X.; Chen, Z.; Yin, D. Integrating socioecological indexes in multiobjective intelligent optimization of green-grey coupled infrastructures. Resour. Conserv. Recycl. 2021, 174, 105801.  
(43) Thakker, V.; Bakshi, B. R. Designing Value Chains of Plastic and Paper Carrier Bags for a Sustainable and Circular Economy. ACS Sustain. Chem. Eng. 2021, 9, 16687–16698.  
(44) Karimi, H.; Eksioglu, S. D.; Carbajales-Dale, M. A biobjective chance constrained optimization model to evaluate the economic and environmental impacts of biopower supply chains. Ann. Oper. Res. 2021, 296, 95–130.  
(45) Sen, B.; Ercan, T.; Tatari, O.; Zheng, Q. P. Robust Pareto optimal approach to sustainable heavy-duty truck fleet composition. Resour. Conserv. Recycl. 2019, 146, 502–513.  
(46) Budzinski, M.; Cavalett, O.; Nitzsche, R.; Strömman, A. H. Assessment of lignocellulosic biorefineries in Germany using a hybrid LCA multi-objective optimization model. J. Ind. Ecol. 2019, 23, 1172–1185.  
(47) Hanes, R. J.; Bakshi, B. R. Process to planet: A multiscale modeling framework toward sustainable engineering. AIChE J. 2015, 61, 3332–3352.  
(48) Hanes, R. J.; Bakshi, B. R. Sustainable process design by the process to planet framework. AIChE J 2015, 61, 3320–3331.  
(49) Yue, D.; Pandya, S.; You, F. Integrating Hybrid Life Cycle Assessment with Multiobjective Optimization: A Modeling Framework. Environ. Sci. Technol. 2016, 50, 1501–1509.  

(50) Gao, J.; You, F. Integrated Hybrid Life Cycle Assessment and Optimization of Shale Gas. ACS Sustain. Chem. Eng. 2018, 6, 1803–1824.  
(51) Cortés-Borda, D.; Ruiz-Hernández, A.; Guillén-Gosálbez, G.; Llop, M.; Guimerà, R.; Sales-Pardo, M. Identifying strategies for mitigating the global warming impact of the EU-25 economy using a multi-objective input-output approach. Energy Pol. 2015, 77, 21–30.  
(52) Lin, C. Identifying Lowest-Emission Choices and Environmental Pareto Frontiers for Wastewater Treatment Wastewater Treatment Input-Output Model based Linear Programming. J. Ind. Ecol. 2011, 15, 367–380.  
(53) Tan, R. R.; Culaba, A. B.; Aviso, K. B. A fuzzy linear programming extension of the general matrix-based life cycle model. J. Clean. Prod. 2008, 16, 1358–1367.  
(54) Cabestan, J.-P. Administrative Law-Making in the People's Republic of China In Law-Making in the People's Republic of China; Brill, 2000, pp. 175–188.  
(55) You, F.; Tao, L.; Graziano, D. J.; Snyder, S. W. Optimal design of sustainable cellulosic biofuel supply chains: Multiobjective optimization coupled with life cycle assessment and input–output analysis. AIChE J 2012, 58, 1157–1180.  
(56) Miller, R. E.; Blair, P. D. Input-Output Analysis: Foundations and Extensions; Cambridge University Press, 2022.  
(57) Zhao, W.; Yu, H.; Liang, S.; Zhang, W.; Yang, Z. Resource impacts of municipal solid waste treatment systems in Chinese cities based on hybrid life cycle assessment. Resour. Conserv. Recycl. 2018, 130, 215–225.  
(58) Ng, L. Y.; Chemmangattuvalappil, N. G.; Dev, V. A.; Eden, M. R. Mathematical Principles of Chemical Product Design and Strategies. In Computer Aided Chemical Engineering, Martin, M., Eden, M. R., Chemmangattuvalappil, N. G., Eds.; Elsevier, 2016; Vol. 39; pp 3-43.  
(59) Yang, X.-S. Multi-Objective Optimization. In Nature-Inspired Optimization Algorithms; Yang, X.-S., Ed.; Elsevier, 2014, pp 197–211.  
(60) Li, H.-L.; Chang, C.-T.; Tsai, J.-F. Approximately global optimization for assortment problems using piecewise linearization techniques. Eur. J. Oper. Res. 2002, 140, 584–589.  
(61) Huang, C.-H. An effective linear approximation method for separable programming problems. Appl. Math. Comput. 2009, 215, 1496–1506.  
(62) Mavrotas, G. Effective implementation of the \(\epsilon\)-constraint method in Multi-Objective Mathematical Programming problems. Appl. Math. Comput. 2009, 213, 455–465.  
(63) Huang, Y.; Li, S.; Ding, P.; Zhang, Y.; Yang, K.; Zhang, W. Optimal Operation for Economic and Exergetic Objectives of a Multiple Energy Carrier System Considering Demand Response Program. Energies 2019, 12, 3995.  
(64) Asefi, H.; Lim, S. A novel multi-dimensional modeling approach to integrated municipal solid waste management. J. Clean

## Page 13

(72) Liu, F.; Liu, H.; Yang, N.; Wang, L. Comparative study of municipal solid waste incinerator fly ash reutilization in China: Environmental and economic performances. \*Resour. Conserv. Recycl.\* 2021, 169, 105541.

