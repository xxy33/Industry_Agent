## Page 1

Full length article

On the role of system integration in plastic waste management

Rafael Castro-Amoedo \(^{a,*}\), Julia Granacher \(^{a}\), Ivan Kantor \(^{a,b}\), Alina Dahmen \(^{a}\), Ana Barbosa-Povoa \(^{c}\), François Maréchal \(^{a}\)

\(^{a}\) Industrial Process and Energy Systems Engineering (IPESE), Ecole Polytechnique Fédérale de Lausanne, Sion, Switzerland
\(^{b}\) Department of Chemical and Materials Engineering, Gina Cody School of Engineering and Computer Science, Concordia University, Montréal, Québec, Canada
\(^{c}\) Centre for Management Studies, Instituto Superior Técnico, University of Lisbon, Av. Rovisco Pais, 1049 Lisbon, Portugal

ARTICLE INFO

Keywords:
Plastic waste management
Supply chain
Optimization
System integration
Incineration
Recycling

ABSTRACT

The management of plastic waste is a growing concern that can harm wildlife and ecosystems, and its end-of-life policies are key to mitigating plastic environmental impact. This work presents a decision-making methodology for the thermal and material valorization of plastic waste, coupling a supply chain model with multi-objective optimization and data analytics. It highlights the challenges and vulnerabilities of plastic waste management, the importance of system integration and holistic analysis, as well as the potential for carbon capture to reduce emissions. Our results suggest that efficient incineration, coupled with simplified waste logistics, can compete with existing mechanical recycling strategies in terms of emissions and costs. This study provides insights into municipal, regional, and European waste management, with the potential for a common EU platform and savings of 210 Mton of CO₂ by harvesting benefits from plastic recycling and incineration with carbon capture.

1. Introduction and motivation

Together with cement, steel, and ammonia, plastic is a pillar of the modern economy. The current world production is close to 380 million tons (Geyer et al., 2017) and by 2050, humankind is expected to have produced 30,000 million tons. With such a projected growth trend, plastic production, use, and disposal are becoming an even more urgent and critical issue. At the same time, 6% of worldwide oil consumption – half of which is used as raw material and half as energy input (Kosior and Mitchell, 2020) – is committed to the production of polymers.

In the same vein, plastic waste generation, amounting to 250 million tons, is a growing concern (Kaza et al., 2018). Based on the analysis by Cabernard et al. (2022), 32% of global plastic production is still mismanaged worldwide and ends up either in dumps or the oceans. Although the US and the majority of European countries have a modern and well-equipped waste disposal infrastructure, estimates point out that up to 3% of all plastic production leaks to the environment (Law et al., 2020), ultimately ending up in the oceans – typically in the form of microplastics, that constitute a danger to all marine fauna and, by virtue of the food chain, to humans. In Europe, a road map on plastics has been established in the context of the circular economy (European Commission, 2020a). Besides curbing single-use plastics and reducing the presence of micro-plastics in consumer products, the European Union (EU) is fighting for sourcing, labeling, and deployment of ‘bio-based’ plastics as well as increased uptake of recycled fractions. However, high-quality recycling relies on an effective segregated collection and efficient sorting of contaminants.

Different plastic types remain in the economy for different lengths of time. As of 2018, in the EU, 25% of plastics were permanently stored in construction or textiles, whereas 75% needed replacement (Europe, 2020a). Of those, 25% were dumped in landfills, 32% were recycled, and 43% were thermovalorized. The end-of-life treatment of plastic waste has been the focus of elaborate debate, with a dispute between thermal and material valorization (Lange, 2021), motivated by plastics’ energy-to-mass ratio, which is comparable to fossil fuels (Fig. A.1). As discussed by Baytekin et al. (2013), polymers by virtue of their high calorific content can be a usable and useful source of energy – by either breaking or reordering their chemical bonds.

In Europe, while accounting on average for 17% of incinerated waste mass, plastics are responsible for 42% of its energetic content (Kaza et al., 2018; Wälti and Almeida, 2016) – contributing not only to energy recovery from unsorted waste but also to stable combustion behavior (Cudjo and Wang, 2022). Adding to this material-energy duality, waste management is a complex supply chain task, involving multiple stakeholders and

\(*\) Corresponding author.
\(E\)-mail address: rafael.amoedo@epfl.ch (R. Castro-Amoedo).

https://doi.org/10.1016/j.resconrec.2023.107295
Received 6 June 2023; Received in revised form 4 October 2023; Accepted 27 October 2023
Available online 23 November 2023
0921-3449/© 2023 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

comprising the collection, transport, and treatment of waste. Primarily a municipal (i.e. public) responsibility, waste management decisions have economic, environmental, and social consequences, affecting a network of actors from citizens to local industries, and often reaching political levels, thus requiring tools that encompass the full scope of its supply chain (Stegmann et al., 2022).

2. State-of-the-art

Managing plastic waste is a supply chain problem, which couples process systems engineering (PSE) and operations research (OR), enabling the utilization of methods and techniques from both fields. It presents opportunities to address research questions and problems not only from a process-oriented standpoint, which entails a comprehensive understanding of the intricacies involved in plastic waste incineration and recycling, but also from a system-level perspective.

Supply chain management has been extensively used to tackle waste management and generally considers, according to Barbosa-Póvoa (2014, 2018), three levels: strategic, tactical, and operational. Strategic planning concerns selection, size, and facility location, all of which constitute significant long-term commitments. Conversely, tactical decisions pertain to flow allocation between network nodes according to intrinsic material properties and conversion efficiencies, whereas operational decisions refer to scheduling and routing. Optimizing operational decisions is normally an NP-hard problem (Lin and Kwok, 2006), which is outside the scope of this approach. Therefore, in this study, the focus is on the interplay between strategic and tactical decision-making. This interplay has been explored in the literature associated with waste management, although primarily focused on biomass (Akbarian-Saravi et al., 2020; d'Amore and Bezzo, 2016; De Meyer et al., 2015; Luo et al., 2021). The advantage of coupling both strategic and tactical decisions is harvesting economic benefits, with multi-criteria approaches being paramount in designing competitive and robust supply chains (Farahani et al., 2014). Moreover, the presence of multiple interests and stakeholders generates conflicting objectives and different criteria for decision-making. As pinpointed by Bing et al. (2016), a holistic view needs to be prioritized, leveraging tailored designs and conversion technologies for different waste types.

From a process perspective, there is an often flawed aggregation of landfill and incineration. This misses the contribution of efficient incineration as a way to valorize plastic waste, and therefore its contribution to the energy system at large. For instance, Cabernard et al. (2022) claimed that incinerating all the plastics produced in 2015 would result in an increase of 19% of plastic's annual carbon footprint. In other words, an extra 350 Mton of CO₂-equivalent would be emitted which, according to the authors, already accounts for energy recovery credits. However, the values claimed for heat (7.66 MJ/kg plastics) and electricity (3.92 MJ/kg plastics) recovery were particularly low. With an assumption of 40 MJ/kg of plastics, such values correspond to heat and electrical efficiencies of 19% and 10%, respectively, which is below the values reported in this work of 20% and 26%, respectively (Table C.4). Furthermore, information regarding the supply chain was not disclosed.

Burgess et al. (2021) have recently advocated for a joint collection of plastic waste in the UK and the importance of cooperation among different supply chain agents. One of their main assumptions, however, was that only 5% of a polymer's chemical energy is recoverable in incineration, which is in clear disagreement with even the least efficient values – close to 20% – reported by Fricke et al. (2011). Indeed, Fricke et al. (2011) compared net energy savings between material and thermal recovery of waste plastics, based on cumulative energy demand. Recycling was able to keep a higher fraction of embodied energy (78%) than the most efficient thermal recovery option (48%), mainly due to the preservation of chemical bonds. Based upon improved energy efficiency, the authors went further and argued for a 'lower climate-changing impact' of recycling and claimed its intensification. However, neither system boundaries, substitution effects nor any kind of system expansion was mentioned, jeopardizing the conclusion. Moreover, in a recent study, Brown et al. (2023) have shown that between 6 to 13% of plastic waste processed in recycling facilities may end up as microplastics, having devastating impacts on numerous ecosystems. This underscores the need for a holistic approach that bears the full consequences of decision-making, including the consideration of supply chains and logistics.

Already in 1996, Morris (1996) compared recycling and incineration for 25 solid waste materials, including all major classes of plastics. Although recycling was found to be more energy efficient on an energy conservation analysis, the focus on incineration was limited to electricity generation, disregarding both the heat and the supply chain contributions. At the same time, twenty-five years of technology evolution have brought more efficient conversion facilities (Tugov, 2022), allowing for a better energy recovery strategy. In 2009, Eriksson and Finnveden (2009) discussed the use of plastic waste as fuel from a carbon and environmental perspective, recommending a ban on plastic incineration up to the point when more efficient combined heat and power (CHP) incinerators would be available. Albeit using the energy mix of 2009, the authors point out that incineration efficiencies of 65% would make plastic incineration compete directly with recycling, and even achieve net-negative emissions. In another study, Merrild et al. (2012) investigated plastic waste management supply chains and concluded that with state-of-the-art efficient thermovalorisation systems, plastic incineration might surpass recycling benefits. In a more recent study, Ghosh et al. (2023) studied different approaches for Polyethylene terephthalate (PET) bottles, showing how a combination of recycling (both mechanical and chemical), with incineration and landfill, can contribute to a circular economy for plastics.

On environmental grounds, Sharma and Chandel (2019) pointed out that, albeit frequently excluded due to their low nominal value when compared to waste-to-energy technologies, logistic emissions are proving to be non-negligible, especially with increasing regulations in the EU. The same perspective is defended by Ügdüler et al. (2020), who estimated the supply chain (mainly transportation) contribution to be non-negligible, accounting for up to 20% of a polymer's carbon footprint. Besides stand-alone waste management frameworks, the role of logistics within the overall system has also been addressed from an economic perspective. Waste collection and transport can represent up to 70% of the system operating costs, including salaries and fuel (Baetz et al., 1989; Ghosh et al., 2023; Tavares et al., 2009), with fuel costs representing close to 50% of the total expenses of waste collection vehicles (Colvero et al., 2020). Long distances between waste sources and conversion units – which equate to higher costs and emissions – corroborate the dimensions highlighted in Ackerman (2000), namely the energy consumption for moving waste, which should not be neglected; therefore, the contribution of logistics to the system is consequential. Furthermore, as discussed in Mavrotas et al. (2015), supply chain problems have failed to simultaneously address heat integration features, which are particularly relevant in end-of-life treatments. Santibanez-Aguilar (2013, 2015) proposed a methodology for the optimal design and planning of a supply chain, by addressing facility configuration, location, and capacity problems regarding MSW treatment. By making use of multi-period approaches to deterministic models they were able to generate configurations compatible with real-world solutions. However, robust generation and parameter uncertainty were frequently overlooked, hindering further application of the optimization results.

Indeed, on waste materials, the logistics dimension is frequently neglected and gives the field of waste management an accrued degree of complexity: an intricate and difficult-to-optimize supply chain, comprising of waste collection, transportation, and conversion (Mavrotas et al., 2015). Waste treatment facilities show a more dispersed space distribution (i.e. decentralized) compared to a typical industry. This is mainly due

## Page 3

to the nature of waste as a feedstock, which typically does not travel for more than 100 km between the source and final destination (Burg et al., 2019). Therefore, decisions regarding recycling and incineration should be regarded in a supply chain context.

2.1. Mathematical approaches

To deal with decisions in supply chain management and their associated complexity, OR methods can assist the development of tools to support the decision-making process (Barbosa-Póvoa et al., 2018). Platforms that include economic, environmental and social indicators, subject to geographical and technical constraints, are able to capture trade-offs and provide a set of transparent solutions and guidelines. As discussed by Klibi et al. (2010), the inclusion of OR methods are helpful in real-world applications, in which uncertainty is ubiquitous, and robustness, i.e. how a proposed design responds to volatility, is a critical condition to ensure sustainable value creation.

Specific plastic waste studies addressing uncertainty in great detail are not common; however, uncertainty in MSW is frequently discussed. For instance, Soltani et al. (2017) applied uncertainty tools to a waste management system in Canada, assessing the costs and benefits of different waste treatment processes. They showed not only how uncertain parameters affected decisions, but also revealed shortcomings and bottlenecks of using aggregated measures. Saif et al. (2019) developed a two-stage stochastic mixed-integer linear programming (MILP) formulation to examine the effects of electricity supply and demand coupled with price uncertainty on waste treatment. A remarkable result was the almost negligible transport cost (below 2%), which differed from the large body of existing supply chain literature Baetz et al. (1989); Boskovic et al. (2016); Tavares et al. (2009), most likely due to the excessive weight given to technologies investment and operation. Gambella et al. (2019) studied a two-stage stochastic programming model with numerical results showing significant cost savings; however, due to being oversimplified at an early stage, it lost intrinsic optimization features.

2.2. Gaps, contributions and limitations

Alongside the thermodynamic features of handling plastic waste, the supply chain dimension is often overlooked. At most, large-scale problems in this domain considered logistics and transportation a posteriori, by adding costs and emissions based on the amount of waste to be collected and transported. In other words, the system perspective was disregarded, with the design of the logistics network neither a primary concern nor taken into the early-stage design. In the same vein, the importance of system integration and holistic analysis has been disregarded, promoting sub-optimal solutions.

Moreover, there seems to be some evidence that methodologies that simultaneously address large-scale complex systems with multiple stakeholders, and are usable by industry and decision-makers, are scarce. Particularly, in the field of plastic waste supply chains, the following elements are lacking:

1. Approaches that produce a reasonable number of efficient solutions, reflecting real-world challenges and the complexity of collection, transport, and conversion. Such approaches gain relevance in multi-stakeholder problems that tackle competing objectives.
2. Process system models that include symbiotic features of different conversion technologies, such as heat integration, and are relevant to generate different system configurations. The way the problem is framed limits or skews its scope.
3. Tools to generate a diverse set of solutions via optimization coupled with uncertainty analysis for ranking and selection.
4. Holistic approaches that insert plastic waste within the energy system context, bearing the full consequences of different management decisions, not only in terms of energy but also in terms of cost and environmental impact, within the associated supply chain context.

Our approach combines a deterministic procedure with a stochastic framework and data analytics to fill these gaps. It couples logistic models with thermodynamic ones to generate robust designs, using an MILP formulation. At the macro-scale, this work aims to break down the dichotomy between recycling and incineration of plastics, positioning these processes as allies in promoting sustainable growth. It contributes to the ongoing debate: supply chain design and logistics integrated into a full system perspective can positively contribute to the open discussion on the evaluation between thermovalorisation and recycling.

This work suffers from a few limitations: (i) it is restricted to the comparison between mechanical recycling and incineration of plastics which, although being the main end-of-life technologies for plastic waste, neglects alternative approaches such as upcycling and chemical recycling options; (ii) the environmental impact assessment is restricted to one single and aggregated indicator (IPCC 2013 GWP100a); (iii) the location of end-of-life technologies is fixed.

3. Modeling and optimization

An optimization approach is used to generate a database of solutions. A bi-level MILP thermo-environmental supply chain model is proposed, combining a superstructure of conversion technologies and transport modes with energy integration techniques. A multi-objective optimization (MOO) framework is developed blending economic and environmental indicators and solved using the augmented epsilon method, based on lexicographic optimization. Similar approaches have also been developed and validated in numerous industrial sectors such as wastewater treatment (Castro-Amoedo et al., 2020), biowaste management (Castro-Amoedo et al., 2021b), industrial demand side response (Santechcia et al., 2022), pulp and paper production (Granacher et al., 2022) or supply chains (Castro-Amoedo et al., 2021a).

The overall framework, shown in Fig. 3.1, couples an uncertainty propagation step and multi-time step approach, with logistic considerations, introduced by transport units and the corresponding constraints, regarding potential forbidden matches, transport modes, and capacity. Conversion units can supply or demand resources and can have, when applicable, a temperature-enthalpy profile, which defines the heat supply or requirements for the functioning of that unit. A set of costs (investment and operating), together with an LCIA Ecoinvent profile (Wernet et al., 2016) is included, using an environmental layer (LCA database in Fig. 3.1). Transport units are responsible for connecting flows between supply and demand units. Similarly to conversion units, their operation requires resources and entails costs and emissions. All technologies are assumed to be price takers in the spot market and do not measurably influence market prices over time.

Thermal streams are used to build an energy integration model which, using heat cascade constraints and a pinch analysis approach, identifies the supply chain configuration that minimizes total cost (superstructure optimization block in Fig. 3.1). The mass balance and other technical

## Page 4

constraints, such as capacities and infeasible transport connections, are added. The system configuration (i.e. the MILP solution) pertains to flow allocation, unit activation and sizing as well as scheduling. The techno-environmental configuration is used to compute key performance indicators (KPIs) which are returned to the master level (Fig. 3.1), which propagates parameter uncertainty (i.e. resource prices, environmental impacts and economic assumptions) to other blocks: (i) to the superstructure optimization affecting the generation procedure and (ii) to the performance evaluation and ranking, affecting decision.

Parameter sampling, at the master level, is handled by the low discrepancy Latin hypercube sampling (LHS) technique. Modifying market values guarantees the generation of multiple promising configurations that would otherwise be absent. Solutions are identified using the K-medoids algorithm, with the optimal number of clusters set according to the Silhouette (Rousseeuw, 1987) and Elbow (Davies and Bouldin, 1979) methods, after data normalization and dimensional reduction (Clustering in Fig. 3.1). To do so, a t-distributed stochastic neighbor embedding formulation is used, transforming a space of high dimension to a 2D object, using principal component analysis (PCA) and keeping a high-degree (0.99) of explained variance.

Supply chain configurations are subsequently treated under variable market conditions. The use of quasi-Monte-Carlo (QMC) simulation recomputes decision criteria for each process design and for each set of parameters. This not only allows for bounding and ranking solutions, but also to produce statistics and insight (Performance evaluation and Ranking in Fig. 3.1). System configurations are enumerated together with the relevant KPIs and respective ranges. The robustness of the model allows for little human involvement, mainly circumscribed to a phase when a large set of solutions is already available. This reinforces the confidence of non-specialists in optimization tools and promotes engagement, based on the nature of the procedure, which reduces the likelihood of missing relevant solutions.

3.1. Mathematical formulation

The mathematical approach builds upon the formulation developed by Kantor et al. (2020), and describes a framework with material, energy and thermodynamic constraints encompassing multiple time scales. Modifications are made to accommodate for the specificities of this problem, particularly the supply chain optimization superstructure and route selection.

Objective function

Parametric optimization with multiple objectives is used to generate and evaluate configurations. For MILP techniques applied to supply chain problems, many objective functions are available in the literature. However, economic objectives are the most pertinent for this work, given that the distance can easily be monetized. Therefore, the main objective (Equation (1)) is the total cost of the system. System emissions are selected as a second objective, and assessed using the GWP100a method developed by the IPCC, due to its extensive use and benchmark. This objective is integrated in the mathematical framework using \(\epsilon\)-constraints, according to Equation (5), with \(s_{m,\epsilon}\) the entrance on a Sobol sampling matrix \(S_{M,P}\); \(\epsilon^{max}\) and \(\epsilon^{min}\), the upper and lower bounds coming from single optimization of the environmental impact, respectively. \(M\) market scenarios are generated with \(P\) uncertain parameters, the latter identified by a \((\cdot)\) on the respective definition.

\[\min_{f_{u},y_{u},f_{u,l},y_{u,l}} \text{Total Cost (TC)} = \text{Opex} + \text{ Capex} \tag{1}\]

with:

## Page 5

To account for logistics, the set Z of transportation modes is included. \(m_{r,u,t,z}^*\) and \(m_{r,u,t,z}^*\) are the reference flowrate of resource \(r\), produced and consumed, respectively, in unit \(u\), at time \(t\) and transported by \(z\). A five-index variable \(x_{r,i,j,t,z}\) defines the amount of resource \(r\), transported from unit \(i\) to unit \(j\), at time \(t\) by transport mode \(z\). Equation (7) and Equation (8) ensure the overall production and consumption of resources in units \(u\); the global mass balance is given by Equation (9). Exchanges between units follow Equation (10), and Equation (11) limits exchanges to the amount each unit can supply. A new binary variable \(g_{i,j,z}\) accounts for forbidden matches between units using transport \(z\). Lastly, Equation (12) limits the transport between a minimum \((x_{r,i,j,t,z}^L)\) and maximum \((x_{r,i,j,t,z}^U)\) amounts. This last constraint is particularly useful when handling real industrial problems.

\[
\begin{align*}
M_{r,u,t}^* &= \sum_{z \in Z} m_{r,u,t,z}^* \cdot f_{u,t} \quad \forall r \in \mathbb{R}, \forall u \in \mathbb{U}, \forall t \in \mathbb{T} \tag{7} \\
M_{r,u,t}^* &= \sum_{z \in Z} m_{r,u,t,z}^* \cdot f_{u,t} \quad \forall r \in \mathbb{R}, \forall u \in \mathbb{U}, \forall t \in \mathbb{T} \tag{8} \\
\sum_{u \in \mathbb{U}} M_{r,u,t}^* &= \sum_{u \in \mathbb{U}} M_{r,u,t}^* \quad \forall r \in \mathbb{R}, \forall t \in \mathbb{T} \tag{9} \\
M_{r,u,t}^* + \sum_{z \in Z} \sum_{i \in \mathbb{U}} x_{r,i,u,t,z}^* &= M_{r,u,t}^* + \sum_{z \in Z} \sum_{j \in \mathbb{U}} x_{r,u,j,t,z}^* \quad \forall r \in \mathbb{R}, \forall u \in \mathbb{U}, \forall t \in \mathbb{T} \tag{10} \\
\sum_{z \in Z} \sum_{i \in \mathbb{U}} x_{r,u,i,t,z}^* &\le M_{r,u,t}^* \quad \forall r \in \mathbb{R}, \forall u \in \mathbb{U}, \forall t \in \mathbb{T} \tag{11} \\
x_{r,i,j,t}^* \cdot g_{i,j,z} &\le x_{r,i,j,t,z}^* \cdot g_{i,j,z} \quad \forall i \ne j \in \mathbb{U}, \forall r \in \mathbb{R}, \forall t \in \mathbb{T}, \forall z \in \mathbb{Z} \tag{12}
\end{align*}
\]

Distributions, correlation ratios and sampling

Resource prices and electricity carbon content are significant sources of uncertainty. However, their distribution is likely to follow a given probability density function (pdf). By employing an empirically constructed formulation, the distribution that best fits collected data can be identified (Tables B.2–B.4). This is done using the Kolmogorov-Smirnov (KS) test (Massey, 1951), a non-parametric method that compares data with a set of possible functions. Appendix B contains more details, including the set of functions tested.

Besides a distribution, a degree of correlation between the different market parameters is expected. To establish such a relation, both the Pearson and the Spearman correlation coefficients are tested according to Appendix B.1. Hence, independently drawing from the distributions is not enough; one must be assured that the relation between them is plausible. In order to do so, empirical ratios are defined: (i) between electricity price \((P_{elec})\) and diesel price \((P_{diesel})\) – Equation (13); (ii) between electricity price and impact \((I_{elec})\) – Equation (14). Samples are accepted if the ratio is between the \(5^{th}\) and the \(95^{th}\) percentile of the empirical ratios, which is a way to account for outliers and extreme values. Whenever necessary, the ratio median is an appropriate measure of the relatedness of both variables, as it accounts for data skewness and the probable existence of outliers. Values are reported in Table B.5.

\[
\begin{align*}
R_{P_{elec}} &= \frac{P_{elec}}{P_{diesel}} \quad \forall i \in \text{dataset} \tag{13} \\
R_{P_{elec}} &= \frac{P_{elec}}{I_{elec}} \quad \forall i \in \text{dataset} \tag{14}
\end{align*}
\]

Drawing valid market samples is thus a multi-step procedure:

1. Sampling from the individual distribution; accept the sample only if it is between the min and max of the empirical raw data; otherwise repeat.
2. Compute ratios and accept sample set only if all ratios are within the \(5^{th}\) and the \(95^{th}\) percentile.
3. Repeat until the desired sample size is reached.

As a simplification, and given the prospective increase of electricity in district heating systems – motivated by heat pumps and renewable technology deployment – a perfectly linear correlation between heat and electricity price is assumed.

3.2. Identifying regions of decision

The feasibility of a solution can be broken down into its energy and money-risk contribution. The former is associated with flows, whereas the latter is associated with investments, both of which are characteristic of a certain system configuration, and are not dependent on external

## Page 6

market conditions. Conversely, the way these flows and investments are valued and perceived is contingent on market conditions, which in turn are influenced by a myriad of factors, from broad geopolitics to local policy-making and taxes.

The total cost definition (Equation (1)), can be split between capital and operating expenditures. The latter can be further split into energy (EN) contributions and non-energy (NE) contributions (Equation (15)), with \(\tau\) as the annualization factor given by Equation (4). The energy contribution is then divided into its three main contributors (Equation (16)): electricity (E), heat (Q), and diesel (D), multiplied by the corresponding normalized cost (C).

\[
\text{Opex}_{EN} + \text{Opex}_{NE} + \frac{1}{\tau} \cdot \text{Investment} = \text{TC} \tag{15}
\]

\[
(C_{elec} \cdot \dot{E} + C_{heat} \cdot \dot{Q} + C_{diesel} \cdot \dot{D}) + \text{Opex}_{NE} + \frac{1}{\tau} \cdot \text{Investment} = \text{TC} \tag{16}
\]

Solutions can have a positive or a negative Total Cost depending on whether their implementation at current nominal values is profitable or not. An energy multiplier (\(\alpha\)) can be defined that brings the total cost to zero, according to Equation (17). The way heat and diesel are bounded to change with the price of electricity is given by \(\beta\) and \(\gamma\), respectively. These values are determined for each macroeconomic scenario, i.e. a country, a region, or even a period of time.

\[
\alpha(C_{elec} \cdot \dot{E} + \beta \cdot C_{heat} \cdot \dot{Q} + \gamma \cdot C_{diesel} \cdot \dot{D}) + \text{Opex}_{NE} + \frac{1}{\tau} \cdot \text{Investment} = 0 \tag{17}
\]

The \(\alpha\) value can be isolated, assuming \(\beta\) and \(\gamma\) to be constant in the variation range (Equation (18)). Here, \(\alpha\) represents the value the society gives to the generic energy vector, whereas \(\tau\) is a measure of the money cost and an expression of the risk associated with the investment – with its lower bound being the inflation rate. The product \(\alpha\tau\) is, at nominal market values, unique for each design, and can therefore be used to compare and rank solutions.

\[
\alpha = \frac{-\frac{1}{\tau} \cdot \text{Investment} - \text{Opex}_{NE}}{C_{elec} \cdot \dot{E} + \beta \cdot C_{heat} \cdot \dot{Q} + \gamma \cdot C_{diesel} \cdot \dot{D}} = f(\tau) \tag{18}
\]

\[
\alpha\tau = \frac{-\text{Investment} - \tau \cdot \text{Opex}_{NE}}{C_{elec} \cdot \dot{E} + \beta \cdot C_{heat} \cdot \dot{Q} + \gamma \cdot C_{diesel} \cdot \dot{D}} \tag{19}
\]

Similar reasoning can be made for recycled plastics (\(\delta\)), as a function of the energy vector multiplier (\(\alpha\)). It can be obtained by rewriting Equation (15) into Equation (20), with \(\text{Opex}_{NE}\) the operating expenditures that rely neither on energy nor on plastic material value. Isolating \(\delta\), one arrives at Equation (21). An underlying assumption is that all plastic prices change similarly. In other words, an increase of 50% in one plastic type price is followed by an increase of 50% in all the others.

\[
\text{Opex}_{NE} + (C_{PET} \cdot \dot{m}_{PET}^+ + C_{PE} \cdot \dot{m}_{PE}^+ + C_{MP} \cdot \dot{m}_{MP}^+) + \text{Opex}_{NE} + \frac{1}{\tau} \cdot \text{Investment} = TC \tag{20}
\]

\[
\delta = \frac{-TC_{min} - \frac{1}{\tau} \cdot \text{Investment} - \text{Opex}_{NE} - \alpha(C_{elec} \cdot \dot{E} + \beta \cdot C_{heat} \cdot \dot{Q} + \gamma \cdot C_{diesel} \cdot \dot{D})}{C_{plastics} \cdot \dot{m}_{plastics}^+} \tag{21}
\]

Rather than bringing solution values to zero total cost, solutions are compared to the one achieving the minimum total cost at a nominal value. This allows computing how much should the material value of plastic change, compared to the energy vector.

4. Applications

The methodology is applied to a plastic waste supply chain problem in an MSW framework. It is used to showcase the approach in two ways: by effectively solving a complex supply chain problem, and correctly describing the current system in terms of flow allocation and KPIs; by producing and ranking configurations based on different waste collection and conversion treatments, proving the applicability of the method to generate insight.

The case study case is located in Switzerland, and includes 74 municipalities with 300,000 inhabitants-equivalent, and an average urban waste generation of 235 kg/cap/year. It is considered to represent a typical European region in terms of waste collection and transport distances, as well as yearly patterns of heat and electricity consumption. The considered waste types (\(w \in \text{WT}\)) are: Non-sorted waste (NSW), PET, PE (both HDPE and LDPE), mixed plastics (MP) – which include PE, PP, PS and others – as well as other incinerable waste (Oiw) such as street sweepings and bulky waste. The recycled products (\(rp \in \text{RP}\)) are: PET (bottle grade), PETa (i.e. amorphous), HDPE, LDPE and PP. The supply chain network is composed of several nodes – schematically represented in Fig. 4.1 – including generation, transfer stations, treatment facilities and markets, and geographically represented in Fig. C.1. Arcs represent transportation routes between nodes. Sorting centers divide incoming waste into a set of sub-wastes that are further materially or thermally valued, generating recycled products with the same or lower grade as virgin materials, or energy flows, respectively. Markets represent end nodes for the set of added-value products.

The focus of the method is the network and process designs (or system configurations), which differ in terms of waste collection strategies, conversion pathways (flow allocation, energy consumption and use) and investment, with the end results depending not only on resource prices but also on financial and economic assumptions, such as project lifetime and interest rate. More broadly, the generated designs represent different plastic collection policies, corresponding to distinct management directives implemented at the level of the municipalities. These designs, further clustered according to their degree of similarity, are the representative solutions of the plastic waste system, used for post-optimization processing and European analysis.

The reference (BAU) and current scenario for waste collection in Switzerland comprises a segregated PET and PE collection route, while NSW and MP are collected together. Oiw is deposited in the communal waste disposal site of each municipality. The values used for conversion technologies and logistics, as well as economic and environmental assumptions are provided in Appendix C.1 and Table C.6, respectively.

## Page 7

Fig. 4.1. Simplified superstructure supply chain diagram, highlighting conversion technologies and transportation routes (represented by arcs).

4.1. Key performance indicators

Different process options are evaluated by thermodynamic, economic and environmental performance indicators which reflect decision-maker preferences, and are used for evaluation and ranking. Besides the use of Total Cost, Capex and Opex as previously defined (Section 3.1), a thermodynamic indicator is considered, given by the ratio between energy outputs and inputs, according to Equation (22). A \( \text{CO}_2 \) avoidance cost is computed for each solution according to Equation (23), and represents by how much should emissions be valued to bring two different solutions to the same cost level. By default, the BAU solution is chosen as reference. It is worth noting that this avoidance cost can work as a tax – whenever the impact is higher than the BAU – or as an incentive, for the opposite case.

\[
\text{Global efficiency} = \frac{\sum_{i \in T} \left( M_{elec,export,i}^- + M_{heat,export,i}^- + \sum_{r \in RP} \sum_{u \in U} M_{p,u,i}^+ \cdot LH V_{rp} \right)}{\sum_{i \in T} \sum_{u \in U} \left( M_{diesel,u,i}^- \cdot LH V_{diesel} + \sum_{w \in W} M_{w,u,i}^+ \cdot LH V_{w} \right)}, \forall w \in WT, \forall r \in RP \tag{22}
\]

\[
\text{CO}_2 \text{ avoidance cost} = \frac{\Delta \text{Total cost}}{\Delta \text{Impact}} \tag{23}
\]

European performance assessment

The most promising designs, in both cost and environmental perspectives, are extrapolated to a set of EU countries, using national cost profiles and electricity carbon intensity. Although such designs are not optimal for each country individually, they provide a benchmark upon which further studies can be compared. Reference waste values for each country are retrieved from Eurostat (European Commission, 2021) and are identified by \( \text{ref} \). For each country, the solution achieving the lowest total cost (\( c^* \)) and the lowest impact (\( i^* \)) are also identified.

Economic

A set of economic indicators is designed to compare and contrast the application of plastic waste strategies. The Extra cost, computed according to Equation (24), is the difference between the current cost and the cheapest optimized design (\( c^* \)). The Green incentive (Equation (25)) is the emissions value that avoids the most economical solution but instead adopts the one with the lowest emissions. The abatement cost normalizes the investment required per ton of \( \text{CO}_2 \) eliminated (Equation (26)), whereas the Civil waste tax normalizes by the population of each country (Equation (27)). The Waste GDP change (Equation (28)), measures the economic impact of the solution with the lowest emissions in each country's waste budget.

\[
\text{Extra cost} = \text{TC}(ref) - \text{TC}(c^*) \quad [\text{EUR}/\text{tonwaste}] \tag{24}
\]

\[
\text{Green incentive} = \frac{\text{TC}(i^*) - \text{TC}(c^*)}{\text{Impact}(c^*) - \text{Impact}(i^*)} \quad [\text{EUR}/\text{tonCO}_2] \tag{25}
\]

\[
\text{Abatement cost} = \frac{\text{Investment}(i^*)}{\text{Impact}(ref) - \text{Impact}(i^*)} \quad [\text{EUR}/\text{tonCO}_2] \tag{26}
\]

\[
\text{Civil waste tax} = \frac{\text{Investment}(i^*)}{\text{Population}} \quad [\text{EUR}/\text{cap}] \tag{27}
\]

\[
\text{Waste GDP change} = \frac{\text{Investment}(i^*)}{\text{GDP}_{\text{waste}}} \cdot 100 \quad [\%] \tag{28}
\]

Environmental

Environmental indicators are tuned to measure the effective change in emissions delivered by optimal environmental design. The absolute emissions reduction is given by Equation (29). It can be normalized by the waste generation (Equation (30)), or the population (Equation (31)).

\[
\text{Absolute emissions reduction} = \text{Impact}(ref) - \text{Impact}(i^*) \quad [\text{kgCO}_2] \tag{29}
\]

\[
\text{Waste emissions reduction} = \frac{\text{Impact}(ref) - \text{Impact}(i^*)}{\text{Waste generation}} \quad [\text{kgCO}_2/\text{tonwaste}] \tag{30}
\]

\[
\text{Civil emissions reduction} = \frac{\text{Impact}(ref) - \text{Impact}(i^*)}{\text{Population}} \quad [\text{kgCO}_2/\text{cap}] \tag{31}
\]

## Page 8

The MILP problem is written in AMPL (AMPL, 2013) and solved by IBM ILOG CPLEX Optimization Studio (Cplex, 2009).

5. Results and discussion

In this work, a data-driven approach was developed to gain insight into a plastic waste supply chain problem, employing 10,000 different market scenarios. This approach ensured that sub-optimal solutions at current nominal values were not preliminarily excluded from the solution space.

5.1. The consequential contribution of logistics

Common approaches typically allocate a cost and environmental impact to transportation, disregarding the effect of logistics to generate different configurations. In Fig. 5.1 the effect of including transport and collection patterns into a system design problem is shown. It represents a trade-off between Total Cost and Impact for solutions that embedded logistics in the optimization framework – thus a priori (green, squares) – and solutions that considered logistic a posteriori (blue, circles) – after the design and flow allocation problem is solved. In other words, this is equivalent to adopting a process approach, or a system approach, respectively. The results show that a posteriori solutions are dominated (i.e. are sub-optimal) compared to a priori ones. Therefore, it is crucial to take into account logistics and supply chain considerations at an early stage and develop a holistic approach when addressing complex problems such as waste management.

![Fig. 5.1. Trade-off between total cost and environmental impact (GWP100a) for solutions considering logistics a priori (green, squares) and a posteriori (blue, circles). The latter are always sub-optimal. The values are obtained using the uncertain parameters at nominal values according to Table C.10.](image)

5.2. Solutions clustering

From an original set of 263 unique configurations of plastic waste collection and treatment, based on thirty-seven different properties, pertaining to waste flows as well as unit activation and size, seven clusters were obtained (Figs. D.1 and D.2), corresponding to seven unique designs. In Table 5.1, the major features of such designs are presented – none pertaining to economic or environmental indicators – such as plastic flow allocation, fleet composition, electricity production, diesel consumption, and global efficiency. Two major groups can be identified: (i) solutions (c, d, e and g) involving a high degree (above 85%) of PET and PE recycling, and a residual value on MP (ii) solutions that either fully incinerated the collected plastics (b and f) or have high incineration rates for PE (a). Closer inspection of the Table 5.1 shows the difficulty associated with MP collection schemes. Indeed, the maximum fraction of MP recycling, corresponding to solution g, required a large investment for only 23% of the recycling rate – which corroborates the complex, expensive, and laborious sorting task.

The first group, i.e. recycling arrangements, showed higher fractions of waste transported by train, with values between 23% and 24% of the total. These were also the solutions consuming the most diesel per ton of waste (close to 3 L/ton). Indeed, by promoting segregated collection strategies, diesel consumption increased by 15% if compared with non-segregated policies, which was directly linked to a larger number of collection points. Solutions c and e promoted an individual collection of PET, but had different PE and MP routes. The fractions of MP recycled in the former were due to small amounts of PP generated from PET and PE sorting and recycling. There was, however, no further investment in new sorting facilities, but rather the use of in-place facilities as defined in the network map (Fig. C.1). The energetic trade-off between recycling and incineration can be perceived by changes in global efficiency. Solutions d, e and g, in line with Morris (1996) ranked among the most efficient strategies. This reinforces the idea that an increase in efficiency can be accomplished even with a pronounced increase in the overall share of logistics - motivated by road transport and thus increased diesel consumption. Furthermore, recycling stores a higher net amount of energy in the form of chemical connections compared with the amount of energy converted by incineration. Unsurprisingly, the amount of electricity injected in the grid in those solutions ranked the lowest, with a 15% drop when compared to incineration designs.

In the second group of solutions, two configurations had substantial plastic incineration, though different collection policies were proposed: solution f gathered all plastics in a separate collection bag, whereas solution b had no segregation at all. By centralizing plastic collection in one place, diesel consumption in solution f had an intermediate value between fully segregated and fully centralized policies. However, it ranked

## Page 9

among the lowest in efficiency, with an avoidable collection route, as plastics were incinerated further on. Conversely, solution b benefited from a simplified logistic system and maximized energy conversion, highlighting the above-mentioned trade-off: simplified logistics with energy recovery competed with a more complex collection system with recycling facilities. Pursuing an aggregated collection of NSW and all plastics rendered waste suitable only for incineration, as plastic separation was not realistic due to the high level of contamination. Although this solution is against current legislation and indications promoting recycling, it ranked the best for diesel consumption due to simplified logistics, while generating the largest quantities of electricity, close to 1,200 kWh/ton. However, efficiency was slightly compromised – an oversimplified logistics strategy coupled with incineration does not compensate for the efficiency loss by preventing recycling.

In future energy systems, CO₂ capture from flue gases is expected to be widespread. Therefore, for each unique configuration, carbon capture (CC) (solutions with 'CC') was included as an option and modeled according to Fig. C.2. Whereas this technology reduced direct emissions by almost 65%, it increased investment and reduced effective energy conversion, which was translated by lower global efficiency. These scenarios are also presented in Table 5.1 and evaluated further in the next section.

### Table 5.1

Unique configuration features. Solutions are labeled from a to g, with or without carbon capture (CC) sorted by increasing investment. Direct emissions pertain to process emissions. Collection (V1 and V2) and transport vehicle (V1,V2, and V3) nomenclature follows appendix Table C.8.

| Solution ID | a   | b   | c   | d   | e   | f   | g   | a<sub>CC</sub> | b<sub>CC</sub> | c<sub>CC</sub> | d<sub>CC</sub> | e<sub>CC</sub> | f<sub>CC</sub> | g<sub>CC</sub> |
|-------------|-----|-----|-----|-----|-----|-----|-----|---------|---------|---------|---------|---------|---------|---------|
| Investment   | (EUR/ton) | 0   | 0   | 1   | 9   | 10  | 16  | 118     | 123     | 132     | 123     | 141     | 143     | 168     | 241     |
| Recycling (%) | PET | 98   | 0   | 98   | 98   | 100 | 0   | 98      | 98      | 0      | 98      | 98      | 100     | 0      | 98      |
|             | PE  | 69   | 0   | 88   | 88   | 85  | 0   | 100     | 69      | 0      | 88      | 88      | 85      | 0      | 100     |
|             | MP  | 6    | 0   | 8    | 8    | 5   | 0   | 23      | 6       | 0      | 8       | 8       | 5      | 0      | 23      |
|             | Total | 52   | 0   | 63   | 63   | 60  | 0   | 74      | 52      | 0      | 63      | 63      | 60      | 0      | 74      |
| Collection   | V1 (%) | 63.5 | 65.1 | 63.3 | 61.2 | 61.2 | 61.2 | 61.2     | 61.2     | 63.5     | 61.3     | 61.2     | 61.2     | 61.2     | 61.2     |
|             | V2 (%) | 36.5 | 34.9 | 36.7 | 38.8 | 38.8 | 38.8 | 38.8     | 38.8     | 36.5     | 34.9     | 36.7     | 38.8     | 38.8     | 38.8     |
| Degree segregation | (%) | 29.0 | 0.0 | 32.0 | 71.0 | 71.0 | 71.0 | 71.0     | 29.0     | 0.0     | 32.0     | 71.0     | 71.0     | 71.0     | 71.0     |
| Transport     | V1 (%) | 0.6 | 0.0 | 0.6 | 0.6 | 0.6 | 0.0 | 1.4      | 0.6      | 0.0     | 0.6      | 0.6      | 0.6      | 0.6      | 0.6      |
|             | V2 (%) | 65.8 | 61.7 | 66.2 | 65.3 | 63.7 | 59.9 | 69.9     | 65.8     | 61.7     | 66.2     | 65.3     | 63.7     | 59.9     | 69.9     |
|             | V3 (%) | 10.2 | 10.7 | 10.1 | 10.2 | 10.3 | 10.7 | 10.7     | 10.2     | 10.7     | 10.1     | 10.2     | 10.3     | 10.7     | 10.0     |
|             | Train (%) | 23.5 | 21 | 23.7 | 23.3 | 22.5 | 20.4 | 23.7     | 23.5     | 21      | 23.7     | 23.3     | 22.5     | 20.4     | 23.7     |
| Electricity production | (kW h/ton) | 1086 | 1202 | 1083 | 1128 | 1128 | 1143 | 1068     | 1027     | 1139     | 1024     | 1064     | 1064     | 1070     | 1008     |
| Diesel         | (L/ton) | 2.96 | 2.68 | 2.99 | 3.06 | 3.06 | 2.9  | 3.01     | 2.96     | 2.68     | 2.99     | 3.06     | 3.06     | 2.9      | 3.01     |
| Direct Emissions | (kgCO₂/ton) | 539 | 577 | 536 | 576 | 577 | 650 | 539     | 192     | 204     | 192     | 202     | 202     | 220     | 191     |
| Global efficiency | (-) | 0.53 | 0.57 | 0.54 | 0.61 | 0.61 | 0.53 | 0.64     | 0.44     | 0.41     | 0.45     | 0.52     | 0.51     | 0.49     | 0.55     |

### 5.3. Evaluating solutions

The use of different market conditions was not only responsible for the diversity of configurations but also for solutions ranking and performance. This highlights the dependency of the latter upon a set of uncertain and difficult-to-forecast values. Fig. 5.2 shows the interquartile range of Total Cost and Impact associated with each solution (Fig. 5.2a) or, equivalently, the uncertainty cloud (Fig. 5.2b). Two main results follow: the variation range of both performance indicators validates the relevance of a detailed sensitivity and uncertainty analysis of the results, justifying the proposed approach. Moreover, the results show how waste management is predominantly a profitable sector, able to offset its expenses by generating value-added products. In a broader sense, each citizen is in fact a net sponsor of the waste management system, despite contributing with non-negligible CO₂ emissions.

![Fig. 5.2. Uncertainty and sensitivity analysis of generated designs. (a) Range of variation in Total Cost and Impact (GWP100a) for the selected configurations. Circles represent the median with the values ranging between the first (q1) and third (q3) quartile; (b) Uncertainty analysis of the Pareto-efficient solutions between the 10,000 market values (green points are from solutions with CC; blue points without). The medians of the probability functions are identified by crosses for unique configuration (a to g and aCC to gCC, with CC denoting carbon capture). The complete set of values is provided in Table D.1.](image-url)

## Page 10

Each market condition generated a different relative position among unique solutions. This information was used for ranking and scoring. From a qualitative approach, the results presented in Fig. 5.2 allow to infer that: solutions b and f were on the high-end range for Impact and on the lower one for Total Cost, while solution g showed the reverse pattern. Carbon capture shifted solutions toward lower (even net-negative) environmental impact, with a consequent increase in investment and Total Cost. In solutions with recycling, logistics accounted for almost 34% of operating expenditures, whereas for solutions without, the values ranged between 25% and 28%, according to Fig. D.3a. Regardless, this finding is contrary to previous studies attributing up to 70% of operating costs to logistics (Baetz et al., 1989; Tavares et al., 2009). This discrepancy can be attributed to different cost structures and more efficient collection routes. From an environmental perspective (Fig. D.3b) the differences are more subtle: logistics accounts on average for 6% of overall emissions in designs with full plastic incineration, and up to 7% for recycling configurations. The introduction of CC changes these values to 19% and 17%, respectively.

Solutions persistence

A quantitative approach was required to help navigate the decision-making procedure. Fig. 5.3a shows the chosen design when relying on Total Cost as the ranking metric. If no restriction was applied on Impact – i.e. if GWP100a was allowed to take any value below 500 kgCO₂eq/ton, which was above the maximum registered among solutions – solution f achieved the lowest total cost regardless of market conditions. This solution, promoting incineration as the single approach for waste treatment (according to Table 5.1), showed that the current economic system – represented by the combination of different market values – does not encourage the reduction of CO₂ emissions by promoting neither recycling strategies nor deploying carbon capture technologies.

Fig. 5.3. Configurations ranking according to: (a) Total Cost as a function of GWP100a. The size of the circle indicates how often a solution is the best for the KPI total cost, with vertical lines representing constraints on environmental impact. Vertical bars represent the relative frequency of each configuration; (b) GWP100a as a function of the total cost, by applying constraints on the latter.

By imposing constraints on equivalent CO₂ emissions (corresponding to the vertical lines from right to left), solution b, which also did not feature recycling, became competitive, since it required no investment. Recycling strategies began to be economically relevant below 100 kgCO₂eq/ton, with configurations c, d, e and g featuring among the most economically competitive, despite an increased cost introduced by carbon capture. The frequency, translated by the size of the circles, decreased with stricter emission limits since only a few solutions – particularly those with carbon capture – were able to go as low as -200 kgCO₂eq/ton. Moreover, the persistence of solution f, both with and without CC, shows that from an economic and environmental perspective, incinerating plastics while deploying CC techniques was not only profitable but could also be advantageous from an environmental perspective.

The differences between solutions b and f and the remaining lot were made more clear in Fig. 5.3b. What stands out in this figure is the clear dominance of both incineration designs on the profit side, and their associated positive emissions. It exposes a well-known problem and reality: emitting CO₂ is a profitable activity. However, from Fig. 5.3b, deploying the same configurations with carbon capture, i.e. solutions bCC and fCC, was able to effectively offset emissions, and still be profitable. Not surprisingly, solutions with recycling and carbon capture were the ones that promoted the largest offset, despite a large increase in cost. Solution gCC, the pinnacle of emissions reduction, was never deployed for costs below 10 EUR/ton of waste.

Promoting designs

A most relevant policy-making and institutional result pertains to the amount by which CO₂ emissions need to be valued to promote more sustainable behaviors. Each solution was compared with a reference (i.e. business-as-usual) design – according to Equation (23). This CO₂ avoidance cost has two interpretations and thresholds: (i) if Total Cost is below the reference cost and Impact is above, it represents a CO₂ tax – how emissions should be priced to compensate for the extra profit. Values above this threshold make such solution unattractive; (ii) vice-versa, if the Total Cost is above the reference cost and Impact below, it shows to what extent emission savings should be rewarded, with values above the threshold making a solution viable.

## Page 11

For solutions without carbon capture (configurations a to g in Fig. 5.4a) a \(\text{CO}_2\) median tax above 100 EUR/ton \(\text{CO}_2\) will price emissions higher than the profit obtained by generating value-added products, i.e. energy vectors and recycled plastics. For solutions with carbon capture (configurations aCC to gCC in Fig. 5.4a), \(\text{CO}_2\) incentives ranging from 25 to 75 EUR/ton \(\text{CO}_2\) were required to promote this technology. Interestingly, values between 75 and 100 EUR/ton \(\text{CO}_2\) foreshadow the co-existence of solutions with and without carbon capture. The maximum limit was approximately 140 EUR/ton \(\text{CO}_2\), for which solution \(g\) became economically unappealing. Perhaps more importantly, these results show the cost of inaction for each design. The average value between a solution and its carbon capture counterpart, allows one to compute the tipping point. For carbon avoidance costs above such a threshold, deploying carbon capture is economically sound, and inaction has a price.

Not surprisingly, given the methodology framework, high levels of uncertainty permeate the solutions: the 95% confidence interval (CI) shows values as high as 200 EUR/ton \(\text{CO}_2\) and 400 EUR/ton \(\text{CO}_2\) for solutions with and without carbon capture, respectively. The degree of dispersion is presented in Fig. 5.4b, where solutions without CC dominate the higher part of the \(\text{CO}_2\) avoidance cost spectrum.

Overall, these results are in line with those of Kikstra et al. (2021), who computed the social cost of \(\text{CO}_2\) (a metric designed to assess the social cost of releasing an additional ton of \(\text{CO}_2\)) at 300 EUR and a 5%-95% range between 80 EUR and 830 EUR, highlighting the uncertain nature of the assumptions. Similarly, Jacobson et al. (2022) have estimated the social cost of the energy transition between 119 and 257 EUR/ton of \(\text{CO}_2\) eliminated, but more importantly the cost of not transitioning between 1,015 and 1,300 EUR/ton of \(\text{CO}_2\) emitted.

![Fig. 5.4. (a) \(\text{CO}_2\) avoidance cost per configuration ID, ordered by increasing investment. Bars correspond to median values: green bars (for solutions a to g) correspond to the maximum \(\text{CO}_2\) tax that can be imposed before break-even; red bars correspond to insufficient \(\text{CO}_2\) incentives to promote CC technologies. Thus only values above the corresponding bar are interesting. The grey area, between the two dashed lines, identifies a co-existence region. (b) Frequency histogram showing \(\text{CO}_2\) avoidance cost dispersion according to each configuration.](image)

5.4. Regions of decision

The decoupling of solution generation and performance assessment is one of the pillars of this work. Stating that solutions are characterized by flows and investments is equivalent to assigning them a characteristic value of \(\alpha \tau\) (Equation (19)). These values are the vertically aligned points in Fig. 5.5. The horizontal bars account for the error committed when using the observed median \(\beta\) (Fig. B.1). Different colors correspond to different interest rates (\(\tau\)), ranging from 2% to 16%, and measuring the risk of the investment and the value society gives to money.

Overall, \(\alpha \tau\) is a weighted measure of the risk associated with deploying each solution. Lower values of \(\alpha \tau\) correspond to lower risk. According to Fig. 5.5, configuration f was the most robust, scoring below the \(\alpha\) unitary threshold for any interest rate value. This threshold defines the current energy vector cost. In other words, for the most demanding investment conditions under study (16%), solution f was profitable even if the energy cost decreased by 20%. For less demanding economic conditions, the distance to the threshold increases, making solutions more robust, and more likely to be selected by the decision-maker (DM).

Another significant aspect is that the current energy system hardly promotes solutions with CC, which were profitable only for very low-interest rates. This jeopardizes the investment in green strategies. Solution gCC, which features high levels of plastic recycling with CC, had no chance of being selected from a cost-only perspective. Indeed, for an extremely risk-averse investor (demanding a 16% return), this solution only becomes interesting in a market with a three-fold increase in the current energy vector price.

In short, the current energy system is prone to promote solutions f and b, which are the most robust. In other words, plastic waste is more valuable as a thermal resource than as a recycled material. However, no single plastic management solution dominates all others. The results suggest three main points: (i) deployment of CC technologies is essential for both a net-zero and net-negative waste sector; (ii) recycling plastics is an interesting solution as long as it is coupled with CC, highlighting the consequential contribution of logistics, in particular, its centralized vs segregated strategies; (iii) in economic grounds, plastic incineration outperforms recycling if no environmental consideration is taken, or no tax is levied. The plastic waste designs suggested were generated for Switzerland. Notwithstanding, the impact of such designs can be extended to different EU countries, provided the cost structure and the electricity carbon mix are adapted.

5.5. A new European perspective on plastic waste management

Each European country is expected to follow norms concerning waste management and treatment, implementing European directives into national legislation. Based on national cost profiles of heat, electricity, and diesel, as well as grid carbon intensity (Tables B.6–B.8), the fourteen

## Page 12

Fig. 5.5. Market robustness assessment per unique configuration. \(a\), which represents the multiplier on the current energy vector, as a function of \(\alpha \tau\), a characteristic of each unique configuration. Colored lines show different levels of investment interest rate, ranging from 2% to 16%, that should account for inflation and risk. Bars represent the uncertainty of using a median \(\beta\) value (0.963), according to Equation (18) and Fig. B.1. Values below threshold value \(a = 1\) (corresponding to 42 EUR/MWh) are currently profitable.

solutions (a to gcc) previously obtained were applied to each country. It is worth emphasizing that the optimization was not performed for each country individually, but rather using designs in different economic and environmental settings. Differences between countries include labor costs, resource emissions, available infrastructure, collection and transportation distances, and waste collection schemes - all of which were outside the scope of this work. Eventually one can expect a better environmental solution if local factors are applied. The results here presented are thus the upper limit of potential mitigation strategies at the European level.

In Fig. 5.6, the effect of deploying two approaches is explored: the design that minimizes Total Cost (Fig. 5.6a), and the one that achieves the lowest Impact (Fig. 5.6b). Again, it seems that, from a purely economic perspective, there is no incentive to promote plastic recycling, with plastic incineration (solution f) listed as the soundest economic option. Concerning emissions, the deployment of strategy gcc, which is the design that maximizes recycling, comes as no surprise. Coincidentally, the effective 'practical' maximum of 74% of plastic recycling associated with this solution (the remaining 26% were not possible to recycle, due to technical challenges, but also unavoidable sorting mistakes, material losses, and degradation), is identical to the value recently proposed by Bachmann et al. (2023) to comply with sustainability metrics related to planetary boundaries. Moreover, the use of CC technologies changes the perception of plastic incineration, placing it as an environmentally competitive solution (beige-filled countries in Fig. 5.6b, identifying solution fCC). The difference originates from the impact associated with electricity, for which the tipping value is between to 450 and 530 gCO₂/kWh, as shown in Fig. D.9.

Fig. 5.6. (a) Minimizing Total Cost yields solution f (orange) for all European countries - entailing no recycling at all; (b) Minimizing emissions yields solution fCC (beige) and solution gCC (pink). Solution fCC entails no recycling, whereas solution gCC maximizes recycling (see Table 5.1).

## Page 13

Incentives and waste potential

European countries have different waste management costs, which at the bottom line depend on specific country assumptions, such as cost allocation and resource prices. Eurostat database (European Commission, 2021) suggests values as low as 30 EUR/ton waste for Finland, Slovenia and Denmark and as high as 540 EUR/ton waste for the Netherlands and the United Kingdom, summarized in Table D.2.

Fig. 5.7a shows the amount each country is losing or, equivalently, paying in excess by not adopting the solution with the lowest cost which, according to Fig. 5.6a, is the same across all European countries. Countries that are currently paying more can see a higher loss, and vice-versa. In this regard, some central, eastern, and northern European countries are considerably closer to their cost optimum (green colors) compared with other central and southern European countries, namely France, Switzerland, Italy, and Greece, joined by the Netherlands, the United Kingdom and Norway (brown colors). A few explanations may justify these results. On the one hand, countries closer to their optimum might have an optimized waste management system. However, such a simplistic approach fails when comparing countries with similar income and size, such as Austria and the Netherlands. Another possibility is that for some countries, waste management is a secondary concern, receiving low priority and budget. This might justify differences between low- and high-GDP countries. It is clear that grounding conclusions based merely on a superficial cost analysis is most definitely error-prone. Specific environmental concerns, waste policies, and local regulations are expected to be significant cost drivers.

Nevertheless, when confronted with a set of options, DMs are interested in comparing them. Fig. 5.7b shows (per country) the amount by which CO₂ emissions ought to be taxed in order to avoid choosing solution f but instead adopt a solution with CC (fCC or gCC, according to Fig. 5.6b). Values above such a threshold favor solutions with CC. The large majority of European countries require a tax close to 100 EUR/ton CO₂, although a few countries – Estonia, the Netherlands, Poland, Czechia, Croatia, Bulgaria, and Greece – require values of approximately 40 EUR/ton CO₂.

It is likely and reasonable to assume, given current European directives on waste management, that each EU country will, with or without carbon incentives, adopt the solution with the lowest environmental impact (fCC or gCC), according to Fig. 5.6b. The waste emissions reduction is shown in Fig. D.10. It highlights the potential of numerous countries, among which Hungary, Poland, Bulgaria, and Romania, to offset large emission quantities, well above 1,000 kg CO₂/ton of waste. These values are in line with the justification ventured above, namely that concerns with waste are secondary in lower-income countries. Indeed, countries with lower management standards are the ones in which more emission reductions are obtained. Simultaneously, countries with the largest potential are also those in which EU investment should be prioritized, as they represent the largest emission reductions per EUR invested. Cumulatively, in the EU, close to 210 Mt of CO₂ can be avoided (Table D.2), by promoting different collection and treatment schemes for plastics. This value represents close to 12% of global life-cycle GHG emissions of conventional plastics (Zheng and Suh, 2019), and should be part of the currently discussed alternatives. For Switzerland, the reduction potential associated with waste of 381 kgCO₂/ton, is within its policies for net-zero emissions. Indeed, according to Li et al. (2020), up to 686 kg CO₂/ton of waste can be captured, if all waste types are considered.

Cost of change

There are numerous ways of subsiding change in policies. Fig. 5.8 shows the effect of pricing emissions. By increasing the level by which carbon emissions are taxed, the solution with the lowest cost progressively changes, until reaching the solution for which the impact is minimal (Fig. 5.6b). About half of the European countries will change their current operation at a carbon tax below 250 EUR/ton CO₂, and some with values as little as 110 EUR/ton CO₂ in France, 120 EUR/ton CO₂ in Switzerland, or 140 EUR/ton CO₂ in Spain. However, for countries in which the grid is more carbon-intensive, taxes can be as high as 360 EUR/ton CO₂ (e.g. Germany, 437 gCO₂/kWh). Eventually, incentives are not enough to promote recycling strategies, such as in Poland (944 gCO₂/kWh) or the Netherlands (535 gCO₂/kWh).

The required investment to reduce 1 ton of CO₂ is also assessed and reported in Fig. D.11, and measures the trade-off between cost and reduction potential. The lowest values are registered in Cyprus (28 EUR/ton CO₂), Croatia (36 EUR/ton CO₂), and Poland (36 EUR/ton CO₂), whereas the highest ones are achieved in central and Nordic countries, with values above 250 EUR/ton CO₂ in Denmark and Sweden. Similarly, the investment burden can also be propagated to each citizen (Fig. D.12). Countries require different investment levels from their citizens, spanning from 18

## Page 14

EUR/cap in Romania, and up to 51 EUR/cap in Denmark. In the same vein, the required investment can be put in the perspective of the national budget already allocated to waste, according to Table D.2. It is likely that the reduction will be relatively small in countries that already invest a great deal in their waste management system. Values below 30% are expected in Belgium, Switzerland, France, the United Kingdom, Greece, Italy, the Netherlands, and Norway. Conversely, a three-fold increase (i.e. above 200% change) would be attended in Denmark, Finland, Ireland, and Slovenia. Such countries either have an already efficient and rather optimized waste management system or do not prioritize waste in their national economy.

These results also have further policy implications for decision-makers, as waste is currently traded in the EU market. Such cross-border trades should take into account the results presented here, not only where it is cheaper and most effective to eliminate emissions, but also to develop a common European waste policy.

6. Conclusions

A decision-making methodology was developed and tested, coupling data analytics and optimization tools in order to evaluate alternatives in plastic waste supply chains with energy and material conversion technologies. The multi-objective formulation targeted economic, thermodynamic, environmental, and policy-making values, and used a stochastic approach with market uncertainty to rank solutions. The inclusion of logistics in early decision-making proved to be consequential and guaranteed economically- and environmentally-sound solutions.

## Page 15

The application of the present methodology to plastic waste management, which included the entire plastic waste supply chain from sorting and collection to conversion strategies, highlighted the challenges and vulnerabilities of the supply chain, with recycling on average outperforming incineration in terms of emissions. It is worth highlighting that this work deals exclusively with comparing mechanical recycling and incineration, thus excluding the upcycling of plastic products, chemical recycling technologies, and the production of intermediary products. Besides, it does not directly consider the economic or environmental cost of human health and ecosystem damage.

Solutions without plastic recycling were among the most economically robust alternatives, suggesting that surprisingly, society values plastics more for their energy fraction than their material content. This contributes to the debate on different valorization routes for plastic waste and emphasizes the increasing thermal and electrical efficiencies of thermovalorization units. Furthermore, carbon capture had the potential to reduce emissions by up to 65% compared to solutions without it, and could be economically viable with emissions pricing ranging from 25 to 75 EUR/ton CO₂. Carbon capture could bring incineration and recycling up to the same environmental level, both achieving net-negative emissions. However, due to more simplified logistics and sorting requirements, incineration solutions were cheaper.

This work sheds light on different scales, from municipal and regional challenges in plastic waste management to broad European perspectives. Designs can be applied to EU countries, with modifications at the level of cost structure and electricity carbon content. Overall, adopting optimized designs for each European country could reduce the EU waste sector emissions by 210 Mton, representing almost 7% of European CO₂ emissions and 12% of global life-cycle GHG emissions of conventional plastics. Countries have different reduction potentials and investment costs, which could be as low 40 EUR/ton CO₂ in Cyprus, Croatia, and Poland. Conversely, changing the current waste management system in order to promote a net-negative sector requires taxing emissions by as low as 110 EUR/ton CO₂ in France and up to 360 EUR/ton CO₂ in Germany. Although the supply chain designs in this work are not optimal for each country, they lay down the foundations for developing a common EU waste management platform and compensation scheme between nations.

**CRediT authorship contribution statement**

RCA: Conceptualization, methodology, validation, formal analysis, data generation and curation, writing – original draft, review and editing. JG: methodology, writing – review and editing. IK: methodology, writing – review and editing. AD: methodology, data generation. ABP: writing – review and editing. FM: Conceptualization, supervision, methodology, writing – review and editing.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

Data will be made available on request.

**Acknowledgements**

The authors acknowledge the European Union's Horizon 2020 research and innovation programme under the Marie Sklodowska-Curie grant agreement No 754462, as well as FCT SFRH/BD/143538/2019 and UIDB/00097/2020.

**Appendix A. Technologies**

Plastics and fossil energy vectors have similar heating values and store similar quantities of carbon - Fig. A.1.

![Fig. A.1. Carbon content as a function of its energy content. The area represents the amount of carbon in form of CO₂ emitted per MJ of energy retrieved.](image)

## Page 16

Incineration

The incineration of plastics is a way of partially recovering the intrinsic plastic energy value, and achieving up to 99% volume reduction (Al-Salem et al., 2009). It can also provide additional benefits. For instance, in the steel-making industry, mixing plastic waste with coal can reduce CO₂ emissions by 25% (Baytekin et al., 2013) which, due to the higher polymeric hydrogen-to-carbon ratio, makes such a combination more interesting than stand-alone coal burning. Nevertheless, besides CO₂ emissions, the production of NOₓ, SOₓ, VOCs, and particulate matter, including heavy metals, is a top priority. Many methods were developed to minimize and even prevent such emissions (Ho et al., 2022; Hu et al., 2018), to the extent that incineration is the predominant technology for waste-to-energy (WtE), representing close to 90% of the global (WtE) market and an estimated valuation of 50 billion USD (Li et al., 2022). It consists of the combustion of waste materials at temperatures between 750 and 1200 °C. Modern facilities have a system of co-generating heat and electricity that can achieve up to more than 90% efficiency (LHV-based) (Tugov, 2022). In high-income countries, that technology is dominant, but it is almost nonexistent in low-income countries. Nevertheless, in developed countries the differences in incineration fraction can be remarkable: Japan incinerates 75% of its MSW, whereas the US only incinerates 12%, and still with a striking 50% landfill rate. Indeed, in the US, social concerns, mainly regarding toxic pollutants and carcinogens, have been hindering its further deployment, despite compliance with strict criteria set by the Clean Air Act (Li et al., 2022).

Mechanical recycling

Approximately 10% of US plastic is recycled (Li et al., 2022), whereas in Europe this value rises to 32% (Europe, 2020a). Despite legislation to promote recycling, such low numbers highlight the difficulty of collecting and sorting the different plastic fractions. This is associated with the multitude of compositions and uses given to plastics. Nevertheless, mechanical recycling is the most common technology for plastic recycling. In most countries, it has a well-established infrastructure for collection, sorting, and processing. It is a physical process – thus keeping the chemical structure intact – that comprises of washing and drying, shredding/granulation, extrusion or pelletization, and manufacture of the end product. Depending on the degree of segregation at the collection stage, it can directly replace its virgin counterpart. However, plastic strains are often contaminated (with other plastics) which can alter the properties of the recycled product. Such an effect is common, and known as ‘downcycling’ – recycled plastics are used in less demanding applications, for which the quality of the polymer (e.g. its pristine properties) is not a major concern. Cabernard et al. (2022) provided a thorough overview of plastic recycling techniques and challenges.

Appendix B. Data uncertainty

The rationale behind the KS-test is to go through each point of the empirical cumulative density function (cdf) and compare it with a known one. It starts by assuming the null hypothesis H0: both data sets (empirical and known cdf) come from the same distribution. The statistic of the test is the maximum difference between both (Equation (32), with sample sizes \(m\) and \(n\)). By computing the p-value (Equation (33)), i.e. the probability that the statistic of the KS-test would be as large or larger than observed, one can then compare it with a critical significance level (in this case 0.05).

The great contribution of Smirnov to the field of statistics is to demonstrate Equation (34), which allows commercial numerical packages to accurately approximate the p-value. The end result of the statistical test is to reject the null hypothesis if the p-value is below 0.05, and fail to reject it otherwise. By failing to reject, one can then have a certain degree of confidence that both distributions belong to the same distribution. The higher the p-value, the more confidence one has. Therefore, the reference function that maximizes the p-value is chosen as the best fit.

\[
D_{m,n} = \sup |F_m(x) - F_n(x)| \tag{32}
\]

\[
p - value = P(D_{m,n} \geq D_{0.05}|H0) \tag{33}
\]

\[
\lim_{n,m \to \infty} P(D_{0.05} \geq \sqrt{\frac{mn}{m+n}} D_{m,n}) = L(D_{0.05}) = 1 - 2 \sum_{i=1}^{\infty} (-1)^{i-1} e^{2i^2 D_{0.05}^2} \tag{34}
\]

The set of theoretical distributions corresponds to those that are common in cost analysis. Most of them are non-zero and positively skewed, thus representative of price levels: Normal, Log-normal, Chi, Chi-squared, Exponentiated Weibull, Weibull, Weibull maximum, Weibull minimum, Pareto Type II or Lomax, Generalized Extreme Value (GEV), Power-function, Power Log-normal, Power Normal, Beta, and Uniform. In the eventuality that the data are insufficient to achieve a p-value greater than the significance level (0.05), a uniform distribution between the minimum and maximum values is assumed. This is equivalent to assuming no preference between any of the values in the range. The same approach is applied to model the uncertainty associated with electricity carbon content (Table B.4).

B.1. Data correlation

One can foresee a certain degree of correlation between electricity price and its carbon content, as well as between electricity and diesel price, with the latter being a proxy of oil price. To establish a correlation, both the Pearson and the Spearman correlation coefficients are used. The use of such correlations is important when building market scenarios, as there are certain combinations between parameters that were not observed by the market in the past twenty years. When sampling, odd combinations of parameters are likely. Defining acceptable ranges and ratios is useful to prevent abnormal values.

Pearson correlation

The Pearson correlation coefficient is likely the most used test for measuring the linear correlation between two data sets. It represents the ratio between the covariance of the two variables and the product of their standard deviation, which can be interpreted as a normalized covariance measure. Thus, by construction, Pearson coefficients are between -1 and 1. Both extreme values indicate perfectly negative and positive linear correlated variables, respectively. A value of zero indicates no correlation at all. The Pearson coefficient can be calculated for populations or for samples. The former involves knowing a population pdf, which is a priori unknown. Applied to samples, the coefficient can be calculated according

## Page 17

to Equation (35), in which \(s_x\) (analogously for \(s_y\)) represents the sample standard deviation and can be computed according to Equation (36). \(\bar{x}\) and \(\bar{y}\) represent the sample mean for \(x\) and \(y\), respectively.

\[
r_{xy} = \frac{\sum_{i=1}^{n} x_i y_i - n \bar{x} \bar{y}}{(n-1) s_x s_y}
\]

\[
s_x = \sqrt{\frac{1}{n-1} \sum_{i=1}^{n} (x_i - \bar{x})^2}
\]

(35)

(36)

The correlation coefficient represents then the relation between the two variables in a specific sample. A significance test is essential to understand if the observed correlated result can be expected to be true in the entire population. The first step is formulating the null hypothesis H0: there is not a significant linear correlation between the two variables. The result of the test allows one to reject (or fail to reject) H0. The Student's T-test is employed and its result ( \(t \in \mathbb{R}\) ) is used to compute the p-value, which is the probability of observing such t-value within the H0 population. In other words, the lower the p-value, the higher the chance of the studied correlation is not due to chance or coincidence. Interpreting the p-value depends again on the level of significance (\(\alpha\)). A typical value is 0.05 or 5%, meaning that if one is not 95% sure that the two data sets differ significantly, the null hypothesis cannot be rejected. On the contrary, a p-value below \(\alpha\) rejects the H0 and accepts the opposite, notably that the observed correlation can be repeated in larger populations and does not occur by accident. An important remark is the study of correlation and not causation. One cannot conclude based on correlation that there is a link cause-effect between both variables. Indeed, multiple other factors might be affecting the outcome, which are left outside the scope of this coefficient.

The main limitation of the Pearson correlation coefficient is the assumption that the underlying data is normally correlated. Although this might be true for a large set of experiments, there are also numerous real-life cases for which it does not hold. Therefore, normality tests are required prior to determining the Pearson coefficient.

**Normality tests** In this work, the study of normally distributed data relies on three common tests: (i) the Jarque Bera test, (ii) the Shapiro test and (iii) the Kolmogorov-Smirnov test. The null hypothesis (H0) is that the data does not come from a normal distribution. Therefore, if the p-value is above the level of significance, one is able to significantly fail to reject the null hypothesis, i.e. that the data is significantly different from a normal distribution. Again, in the scope of this work, normality is only considered if the p-value of the three tests is above 0.05.

**Spearman correlation**

Whenever data is not normally distributed the Spearman Correlation coefficient can be used. It is closely related to the Pearson correlation. However, differently from it, does not use raw data values, but rather ranks of individual values. It measures the monotonic relation between pairs of variables. Monotonic means that whenever X increases (decreases), Y also increases (decreases), but not forcibly on a linear basis. Extreme values (-1 and 1), indicate a perfectly monotonically increasing and decreasing relationship, respectively, whereas 0 indicates a non-monotonic relation.

Similarly to Pearson, the Spearman coefficient can be calculated for populations or for samples. Applied to the latter, the coefficient can be calculated according to Equation (37), in which \(n\) is the number of samples, and \(d_i\) (Equation (38)) is the difference between the two ranks (\(R\)).

\[
r_{xy} = 1 - \frac{6 \sum_{i=1}^{n} d_i^2}{n(n^2 - 1)}
\]

\[
d_i = R(X_i) - R(Y_i)
\]

(37)

(38)

The same significant test as in the Pearson coefficient is here applied. A p-value less than the significance level allows rejecting the null hypothesis H0: the two variables are not correlated. Table B.1 summarizes the correlation values and p-value of the statistical test.

**Distributions and monthly factors per EU country**

The distributions for diesel cost, electricity price, and electricity carbon content, for each EU country, are summarized in Table B.2, Table B.3 and Table B.4. The ratios between these different parameters, defined and explored in Section 3.1, are given in Table B.5. Moreover, seasonal fluctuations for diesel price (Table B.6), electricity and heat prices (Table B.7), and electricity carbon content (Table B.8) are estimated per month and assumed to be fixed. The relationship between the energy multiplier (\(\alpha\)) and the diesel multiplier (\(\beta\)) for Switzerland, as discussed in Section 3.2 is represented in Fig. B.1.

## Page 18

Table B.1
Spearman correlation coefficient and p-value for (x,y) pairs.

| Country | x: electricity price | x: electricity price |
|---------|---------------------|---------------------|
|         | y: electricity carbon content | y: diesel price |
|         | Spearman metrics | Spearman metrics |
|         | coefficient | p-value | coefficient | p-value |
| AT      | 0.585 | 1.01E-15 | -0.082 | 0.576 |
| BE      | 0.751 | 1.56E-31 | -0.213 | 0.141 |
| BG      | 0.266 | 5.06E-04 | -0.429 | 0.002 |
| CH      | 0.706 | 1.51E-26 | -0.163 | 0.263 |
| CY      | 0.770 | 5.43E-34 | -0.411 | 0.003 |
| CZ      | 0.633 | 4.51E-20 | -0.238 | 0.100 |
| DE      | 0.878 | 3.09E-51 | -0.164 | 0.260 |
| DK      | 0.529 | 2.10E-13 | 0.037 | 0.801 |
| EE      | 0.389 | 2.02E-07 | -0.051 | 0.729 |
| ES      | 0.692 | 3.86E-25 | -0.104 | 0.478 |
| FI      | 0.395 | 1.27E-07 | -0.162 | 0.266 |
| FR      | 0.776 | 7.07E-35 | -0.088 | 0.549 |
| UK      | 0.770 | 5.43E-34 | -0.269 | 0.062 |
| GR      | 0.478 | 6.48E-11 | -0.311 | 0.030 |
| HU      | 0.533 | 1.24E-13 | -0.560 | 0.00003 |
| IE      | 0.447 | 1.38E-09 | -0.374 | 0.008 |
| IT      | 0.676 | 1.30E-23 | -0.231 | 0.111 |
| LT      | 0.558 | 4.72E-15 | -0.129 | 0.378 |
| LV      | 0.519 | 6.63E-13 | -0.263 | 0.068 |
| NL      | 0.619 | 5.13E-19 | -0.059 | 0.685 |
| NO      | 0.112 | 1.55E-01 | -0.029 | 0.843 |
| PL      | 0.595 | 2.37E-17 | -0.034 | 0.817 |
| PT      | 0.825 | 1.16E-42 | 0.024 | 0.871 |
| RO      | 0.518 | 7.99E-13 | -0.618 | 0.000002 |
| HR      | 0.373 | 2.59E-01 | -0.430 | 0.002 |
| SE      | 0.622 | 3.12E-19 | 0.028 | 0.851 |
| SI      | 0.562 | 2.81E-15 | -0.450 | 0.001 |
| SK      | 0.547 | 1.93E-14 | -0.518 | 0.0001 |

Table B.2
Probability distributions used to draw the diesel price for a set of European countries. The Kolmogorov-Smirnov test was used for ranking and the distribution with the largest p-value is selected. min and max values are used as criteria for accepting or rejecting drawn samples.

| Country | Distribution | min | median | mean | max | Parameters | p1 | p2 | p3 | p4 | p-value |
|---------|--------------|-----|--------|------|-----|-----------|-----|-----|-----|-----|---------|
| AT      | dwbeubll     | 1.175| 1.205  | 1.206| 1.249| 0.951     | 1.205| 0.014| - | 0.931|
| BE      | dwbeubll     | 1.36 | 1.432  | 1.437| 1.558| 1.095     | 1.434| 0.025| - | 0.792|
| BG      | dwbeubll     | 1.065| 1.112  | 1.111| 1.145| 0.772     | 1.112| 0.014| - | 0.977|
| CH      | dwbeubll     | 1.25 | 1.298  | 1.296| 1.337| 1.203     | 1.296| 0.016| - | 0.913|
| CY      | dwbeubll     | 1.171| 1.242  | 1.233| 1.277| 1.327     | 1.237| 0.023| - | 0.624|
| CZ      | genextreme  | 1.198| 1.236  | 1.234| 1.261| 0.547     | 1.23 | 0.018| - | 0.958|
| DE      | dwbeubll     | 1.226| 1.253  | 1.255| 1.308| 0.896     | 1.253| 0.014| - | 0.866|
| DK      | powerlognorm| 1.308| 1.389  | 1.395| 1.512| 1.253     | 0.179| 1.183| 0.216| 0.832|
| EE      | dwbeubll     | 1.23 | 1.324  | 1.327| 1.393| 1.105     | 1.327| 0.026| - | 0.962|
| ES      | dwbeubll     | 1.13 | 1.215  | 1.214| 1.261| 0.867     | 1.215| 0.016| - | 0.986|
| FI      | powernorm   | 1.343| 1.414  | 1.408| 1.46  | 358.759   | 1.608| 0.068| - | 0.888|
| FR      | beta       | 1.376| 1.44   | 1.439| 1.49  | 3.271     | 2.528| 1.362| 0.136| 0.995|
| UK      | dwbeubll     | 1.25 | 1.298  | 1.296| 1.337| 1.203     | 1.296| 0.016| - | 0.913|
| GR      | dwbeubll     | 1.33 | 1.383  | 1.38 | 1.418| 0.934     | 1.383| 0.016| - | 0.749|
| HU      | dwbeubll     | 1.158| 1.227  | 1.226| 1.284| 1.376     | 1.224| 0.022| - | 0.957|
| IE      | lognorm     | 1.259| 1.32   | 1.321| 1.352| 0.004     | -3.12| 4.441| - | 0.885|
| IT      | dwbeubll     | 1.426| 1.479  | 1.478| 1.525| 1.128     | 1.477| 0.019| - | 0.983|
| LT      | dwbeubll     | 1.084| 1.143  | 1.141| 1.196| 0.765     | 1.143| 0.014| - | 0.792|
| LV      | dwbeubll     | 1.166| 1.194  | 1.198| 1.25  | 0.989     | 1.194| 0.015| - | 0.309|
| NL      | beta       | 1.277| 1.366  | 1.357| 1.403| 5.586     | 2.243| 1.23| 0.177| 0.763|
| NO      | dwbeubll     | 1.25

## Page 19

Table B.3 Probability distributions used to draw electricity price for a set of European countries. The Kolmogorov-Smirnov test was used for ranking and the distribution with the largest p-value is selected. min and max values are used as criteria for accepting or rejecting drawn samples.

| Country | Distribution | min | median | mean | max | Parameters | p1 | p2 | p3 | p4 | p-value |
|---------|--------------|-----|--------|------|-----|-----------|----|----|----|----|---------|
| AT      | dwiebull     | 20.8| 43.7   | 42.6 | 70.3| 1.044     | 43.407| 5.545| - | 0.339|         |
| BE      | dwiebull     | 31  | 42.2   | 42.6 | 70.1| 1.209     | 41.558| 6.418| - | 0.912|         |
| BG      | powernorm    | 22.8| 51.8   | 50   | 79.5| 1.746     | 57.026| 15.109| - | 0.958|         |
| CH      | dwiebull     | 27.9| 42.7   | 43.3 | 72.8| 1.155     | 42.248| 6.753| - | 0.963|         |
| CY      | dwiebull     | 35.5| 47.5   | 47.6 | 71.4| 0.961     | 47.258| 4.201| - | 0.713|         |
| CZ      | dwiebull     | 24  | 43.4   | 43.2 | 73.3| 0.987     | 43.447| 5.333| - | 0.634|         |
| DE      | dwiebull     | 13.3| 41.6   | 40.4 | 69.9| 0.939     | 41.556| 6.051| - | 0.449|         |
| DK      | lognorm      | 16.6| 41     | 40.1 | 68.2| 0.026     | -275.688| 315.709| - | 0.516|         |
| EE      | dwiebull     | 33.8| 48.6   | 49.1 | 68.8| 1.278     | 49.04| 5.943| - | 0.99|         |
| ES      | norm        | 28.5| 50     | 49.8 | 65.6| 49.798    | 6.945| - | - | 0.999|         |
| FI      | dwiebull     | 22.2| 48.4   | 47.6 | 68.8| 1.106     | 48.847| 6.742| - | 0.793|         |
| FR      | dwiebull     | 29.2| 41.7   | 42.3 | 71.5| 1.242     | 41.169| 7.266| - | 0.924|         |
| UK      | genextreme   | 37.5| 49.2   | 50.7 | 70.7| 0.016     | 47.09| 6.412| - | 0.982|         |
| GR      | powerlognorm | 45.2| 65.1   | 65.4 | 82.8| 13.741    | 0.18| -12.101| 104.594| 0.994|         |
| HU      | lognorm      | 29.5| 50.3   | 53.3 | 106.9| 0.322     | 14.168| 37.091| - | 0.807|         |
| IE      | genextreme   | 28.5| 50.1   | 53.7 | 88.4| 0.16     | 47.866| 13.053| - | 0.917|         |
| IT      | genextreme   | 37.7| 51     | 52.7 | 72.7| 0.099     | 49.738| 6.026| - | 0.887|         |
| LT      | lognorm      | 33.8| 48.5   | 48.9 | 68.8| 0.156     | 2.722| 45.592| - | 1 |         |
| LV      | norm        | 33.8| 48.6   | 49.2 | 68.8| 49.202    | 7.161| - | - | 0.993|         |
| NL      | dwiebull     | 31.4| 42.2   | 42.9 | 69.5| 0.891     | 41.685| 4.831| - | 0.575|         |
| NO      | lognorm      | 25.7| 40.1   | 39.9 | 68.5| 0.246     | 9.654| 29.384| - | 0.653|         |
| PL      | dwiebull     | 10.1| 53.6   | 50.7 | 66.5| 0.892     | 52.69| 8.869| - | 0.524|         |
| PT      | lognorm      | 28.5| 50     | 50.1 | 66.2| 0.042     | -119.417| 169.256| - | 0.999|         |
| RO      | dwiebull     | 22.3| 51.3   | 51.6 | 102.8| 1.161     | 50.316| 11.043| - | 0.984|         |
| HR      | dwiebull     | 35.5| 47.5   | 47.6 | 71.4| 0.961     | 47.258| 4.201| - | 0.713|         |
| SE      | dwiebull     | 21.1| 38.9   | 39.4 | 68.8| 0.988     | 38.905| 5.434| - | 0.959|         |
| SI      | genextreme   | 34.7| 50.6   | 55.3 | 157.7| -0.209    | 47.664| 8.828| - | 0.968|         |
| SK      | dwiebull     | 24.4| 45     | 44.3 | 73.3| 0.905     | 45.102| 5.782| - | 0.32|         |

Table B.4 Probability distributions used to draw electricity carbon content for a set of European countries. The Kolmogorov-Smirnov test was used for ranking and the distribution with the largest p-value is selected. min and max values are used as criteria for accepting or rejecting drawn samples.

| Country | Distribution | min | median | mean | max | Parameters | p1 | p2 | p3 | p4 | p-value |
|---------|--------------|-----|--------|------|-----|-----------|----|----|----|----|---------|
| AT      | exponweib    | 45.9| 248.4  | 252.5| 428.0| 248.445   | 1919197.117| -845998330.158| 845997796.059| 0.730|         |
| BE      | chi2        | 95.9| 204.0  | 214.2| 364.7| 112.289    | 69.625| 11.762| - | 0.723|         |
| BG      | dwiebull    | 153.0| 277.4  | 281.4| 384.9| 1.162     | 279.365| 30.632| - | 0.607|         |
| CH      | beta       | 55.5| 177.9  | 178.2| 320.9| 4.042     | 5.765| 31.514| 356.020| 0.995|         |
| CY      | dwiebull    | 224.9| 310.0  | 312.0| 418.3| 1.064     | 309.554| 27.873| - | 0.784|         |
| CZ      | beta       | 509.1| 781.1  | 764.0| 917.

## Page 20

Table B.5
Empirical ratios between electricity price (P_{ele}), diesel price (P_{diesel}) and electricity carbon content (I_{elec}), for a set of European countries using 2019 as reference year. 0.05 and 0.95 correspond to the 5th and the 95th percentiles, respectively.

| Country | R^0.05_{P_{elec}} | R^0.05_{P_{diesel}} | R^0.05_{P_{elec}} | R^0.05_{P_{diesel}} | R^0.05_{P_{elec}} | R^0.05_{P_{diesel}} | R^0.05_{P_{elec}} | R^0.05_{P_{diesel}} |
|--------|----------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|
| AT      | 27.34           | 35.37            | 36.25            | 46.74            | 0.1128          | 0.1765          | 0.1614          | 0.2952          |
| BE      | 22.15           | 29.67            | 28.74            | 41.01            | 0.1364          | 0.1878          | 0.1916          | 0.2573          |
| BG      | 26.96           | 45.13            | 46.45            | 62.15            | 0.1095          | 0.1805          | 0.1737          | 0.2662          |
| CH      | 25.13           | 33.49            | 32.29            | 46.88            | 0.1620          | 0.2446          | 0.2336          | 0.3583          |
| CY      | 32.12           | 38.73            | 38.25            | 49.60            | 0.1186          | 0.1449          | 0.1444          | 0.1700          |
| CZ      | 26.65           | 35.02            | 35.06            | 44.59            | 0.0357          | 0.0530          | 0.0535          | 0.0673          |
| DE      | 21.27           | 32.19            | 33.06            | 40.83            | 0.0571          | 0.0851          | 0.0887          | 0.1098          |
| DK      | 19.45           | 28.80            | 29.22            | 36.87            | 0.1012          | 0.2185          | 0.1842          | 0.4539          |
| EE      | 29.40           | 37.02            | 37.23            | 46.87            | 0.0523          | 0.0918          | 0.0800          | 0.1703          |
| ES      | 33.21           | 41.07            | 41.02            | 53.00            | 0.1674          | 0.2166          | 0.2075          | 0.2835          |
| FI      | 23.43           | 33.79            | 34.08            | 43.38            | 0.1480          | 0.2674          | 0.2176          | 0.4986          |
| FR      | 21.30           | 29.44            | 28.66            | 40.53            | 0.3974          | 0.6233          | 0.6021          | 0.9096          |
| UK      | 31.10           | 39.19            | 37.80            | 54.51            | 0.1186          | 0.1449          | 0.1444          | 0.1700          |
| GR      | 38.44           | 47.39            | 47.50            | 55.81            | 0.0774          | 0.0965          | 0.0964          | 0.1142          |
| HU      | 29.04           | 43.61            | 41.84            | 65.46            | 0.0997          | 0.1390          | 0.1342          | 0.1883          |
| IE      | 23.68           | 40.72            | 37.70            | 58.40            | 0.0854          | 0.1451          | 0.1306          | 0.2468          |
| IT      | 29.77           | 35.67            | 34.31            | 45.11            | 0.1067          | 0.1372          | 0.1378          | 0.1635          |
| LT      | 33.69           | 42.86            | 41.88            | 54.39            | 0.1062          | 0.2135          | 0.2104          | 0.3304          |
| LV      | 32.31           | 41.10            | 40.13            | 51.10            | 0.0754          | 0.1147          | 0.1110          | 0.1613          |
| NL      | 24.74           | 31.63            | 31.05            | 42.45            | 0.0642          | 0.0795          | 0.0779          | 0.1026          |
| NO      | 23.09           | 30.85            | 30.67            | 42.11            | 0.2611          | 0.6076          | 0.5963          | 0.9549          |
| PL      | 9.98            | 43.23            | 45.40            | 54.29            | 0.0525          | 0.2161          | 0.2449          | 0.2782          |
| PT      | 29.82           | 36.79            | 36.63            | 47.35            | 0.1104          | 0.1775          | 0.1667          | 0.2944          |
| RO      | 26.95           | 43.20            | 43.15            | 70.44            | 0.4130          | 0.6243          | 0.6279          | 0.8367          |
| HR      | 29.99           | 36.19            | 35.65            | 46.31            | 0.1054          | 0.1402          | 0.1434          | 0.1687          |
| SE      | 18.91           | 26.06            | 25.82            | 35.58            | 0.3635          | 0.9831          | 1.0071          | 1.2973          |
| SI      | 31.17           | 44.31            | 40.67            | 65.83            | 0.1060          | 0.1544          | 0.1468          | 0.2277          |
| SK      | 26.12           | 36.14            | 36.11            | 46.94            | 0.0695          | 0.1064          | 0.1066          | 0.1407          |

Table B.6
Diesel monthly factors (dimensionless) and average cost (EUR/L) for EU countries. Factors are computed from European Commission (2022), using 2021 as the reference year. Conversions: 1 GBP = 1.16 EUR, 1 PLN = 0.224 EUR, 1 CHF = 0.925 EUR, 1 RON = 0.2032 EUR, 1 BGN = 0.511 EUR. * average EU values used.

| Country | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Average [EUR/L] |
|---------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|----------------|
| Austria | 0.875| 0.900| 0.940| 0.945| 0.960| 0.979| 1.003| 1.010| 1.020| 1.101| 1.141| 1.126| 1.235|
| Belgium | 0.890| 0.925| 0.952| 0.952| 0.974| 0.993| 1.005| 1.010| 

## Page 21

Table B.7 Electricity and heat factors (dimensionless) and average electricity and heat prices (EUR/kWh) for EU countries. Monthly electricity factors are computed using hourly points retrieved from ENTSOE database (ENTSO-E, 2022), using 2021 as the reference year. Heat is assumed to follow the same price trend, despite a different average cost, retrieved from Werner (2016) and updated to 2021 using 4.7% of yearly price increase. Conversions: 1 GBP = 1.16 EUR, 1 PLN = 0.224 EUR, 1 CHF = 0.925 EUR, 1 BGN = 0.511 EUR. * average EU values used.  

<table>CountryJanFebMarAprMayJunJulAugSepOctNovDecAvg. Electricity cost [EUR/kWh]Avg. Heat cost [EUR/kWh]Austria1.400.180.130.140.140.130.150.140.140.150.160.150.0400.098Belgium1.541.210.960.960.970.700.960.860.850.961.130.920.0390.094*Bulgaria1.420.840.740.880.880.851.171.101.171.180.880.900.0470.048Switzerland1.521.190.870.940.930.780.930.830.910.981.121.000.0410.060Cyprus1.371.080.900.970.950.871.031.010.991.020.970.840.0450.094*Czechia1.381.120.820.940.940.841.050.990.990.961.040.930.0400.097Germany1.311.140.810.981.000.861.050.980.950.981.090.850.0380.110Denmark1.311.110.871.010.970.851.010.980.920.991.080.880.0390.150Estonia1.221.030.880.920.920.951.071.071.061.041.000.850.0460.088Spain1.301.131.021.061.010.991.080.940.880.990.880.710.0480.094*Finland1.271.060.910.940.900.701.041.111.111.051.040.870.0440.085France1.551.180.860.960.940.740.950.850.900.981.160.920.0390.097United Kingdom1.421.171.031.010.960.900.960.890.840.861.040.910.0490.066Greece1.181.080.940.981.031.070.971.000.950.990.870.930.0640.094*Hungary1.460.990.790.920.840.821.091.171.111.130.870.810.0500.062Ireland1.581.090.980.990.980.831.000.910.880.921.040.910.0500.094*Italy1.321.121.041.040.970.870.990.880.991.020.940.820.0510.094*Lithuania1.221.020.870.940.960.971.061.071.061.020.970.840.0460.101Latvia1.221.020.870.940.960.971.061.071.061.020.980.840.0460.078Netherlands1.421.140.980.990.980.880.960.910.890.921.040.910.0410.101Norway1.421.181.071.051.000.770.890.880.760.931.080.970.0390.106Poland1.131.010.941.071.121.171.131.261.151.080.730.210.0490.063Portugal1.311.141.031.061.020.991.070.940.880.990.880.700.0480.094*Romania1.470.970.770.900.810.771.091.191.201.140.850.830.0500.090C

## Page 22

Fig. B.1. Relation between \( \alpha \) and \( \beta \) for Switzerland (CH), representing the electricity and diesel multiplier, respectively. Values are obtained from past data; the dashed line is the median of the obtained relationship.

Appendix C. Application

This section complements Section 4, by elaborating on the modeling assumptions, logistics considerations, and uncertainty parameters.

Modeling assumptions

Different collection strategies entail a series of characteristics to waste flows, which are simultaneously relevant from an energetic (i.e. LHV for combustion purposes) and a logistics (e.g. different truck loads) perspective – Table C.1. Although average generation rates for non-sorted waste (NSW) are presented, the generation rate used in the model is specific to each source node.

According to Baskar et al. (2022), PET bottles have a density of 20 kg/m\(^3\) when whole, and 44 kg/m\(^3\) when flattened by the consumer. Based on a 50:50 ratio, the average density totals 32 kg/m\(^3\). For PE, 34 kg/m\(^3\) was computed following similar reasoning. For other plastic combinations, the KUH bag, which is a joint collection of mixed plastics (MP) and PE described in Gasser et al. (2017), an average density of 47 kg/m\(^3\) was used. Similar values are reported by Iriarte et al. (2009). The density of OIW was calculated based on data from a third-party logistics (3PL) that operates in the region. In line with the study of Iriarte et al. (2009), a compaction rate of 0.25 and 0.40 is used for NSW and plastic waste, respectively.

The optimizer also designs the collection strategy. Different segregated collection patterns are possible with different plastic fractions and ratios. By collecting different fractions, the uncompacted waste density (D.Uncomp.) is bound to change (according to Equation (39)a, with \( x_i \) the mass fraction of each waste) and with it, the number of bins and storage capacity. Compacted waste density (D. Comp.) affects truckload capacity (Equation (39)b). Likewise, from an energy perspective, different compositions imply different energy potentials, weighted linearly according to Equation (39)c.

## Page 23

Table C.1
Lower heating value (LHV), generation rate, uncompressed (D. Uncomp.) and compressed (D. Comp.) densities of different waste fractions. Generation rate represents an average for the area under study. Specific source node values are used within the optimization model.

| Waste fraction | Generation Rate [kg/cap/year] | LHV [MJ/kg] | D. Uncomp. [kg/m³] | D. Comp. [kg/m³] | Comments |
|----------------|--------------------------------|-------------|-------------------|----------------|-----------|
| NSW            | 117                            | 10.5        | 158              | 634            | Excluding plastics |
| HDPE           | 16                             | 43.1        | 34               | 85             |           |
| LDPE           | 5                              | 46.0        | 34               | 85             |           |
| PET            | 5                              | 24.1        | 32               | 81             |           |
| PP             | 5                              | 46.5        | 47               | 117            |           |
| PS             | 1                              | 40.6        | 47               | 117            |           |
| Other plastics  | 7                              | 30.0        | 47               | 117            | Polyamides and Nylon |
| OIW            | 79                             | 11.2        | 67               | -              |           |

Table C.2
Waste source coordinates used in the case study.

| Location | Latitude | Longitude | Population | Location | Latitude | Longitude | Population |
|----------|-----------|-----------|------------|----------|-----------|------------|------------|
| Municipality1 | 46.498810 | 6.769202 | 5974 | Municipality38 | 46.397437 | 6.928963 | 5932 |
| Municipality2 | 46.319214 | 6.971251 | 10177 | Municipality39 | 46.622437 | 6.792023 | 595 |
| Municipality3 | 46.249775 | 7.013551 | 7782 | Municipality40 | 46.330479 | 6.958333 | 1073 |
| Municipality4 | 46.464530 | 6.895529 | 6201 | Municipality41 | 46.071575 | 7.223063 | 8958 |
| Municipality5 | 46.488998 | 6.726856 | 5469 | Municipality42 | 45.949101 | 7.210763 | 267 |
| Municipality6 | 46.477322 | 6.834081 | 2996 | Municipality43 | 46.080208 | 7.086670 | 900 |
| Municipality7 | 46.470534 | 7.126207 | 3532 | Municipality44 | 46.181091 | 6.874937 | 2411 |
| Municipality8 | 46.349537 | 6.894058 | 431 | Municipality45 | 46.122744 | 7.133351 | 1892 |
| Municipality9 | 46.348885 | 6.959657 | 475 | Municipality46 | 46.271505 | 6.946502 | 9250 |
| Municipality10 | 46.606554 | 6.742771 | 448 | Municipality47 | 46.169813 | 7.033325 | 784 |
| Municipality11 | 46.470645 | 6.828949 | 2322 | Municipality48 | 46.149216 | 7.042389 | 975 |
| Municipality12 | 46.474838 | 6.847898 | 3392 | Municipality49 | 46.177380 | 7.023846 | 1276 |
| Municipality13 | 46.563657 | 6.789412 | 374 | Municipality50 | 46.082584 | 6.976224 | 512 |
| Municipality14 | 46.546409 | 6.768617 | 2090 | Municipality51 | 46.139027 | 7.117348 | 8964 |
| Municipality15 | 46.282717 | 7.067546 | 1803 | Municipality52 | 46.162890 | 7.244415 | 872 |
| Municipality16 | 46.483953 | 6.846972 | 1583 | Municipality53 | 45.992423 | 7.185131 | 735 |
| Municipality17 | 46.597680 | 6.769728 | 2901 | Municipality54 | 46.105035 | 7.075887 | 19085 |
| Municipality18 | 46.455320 | 6.861441 | 11974 | Municipality55 | 46.083219 | 7.048745 | 2405 |
| Municipality19 | 46.223120 | 7.014034 | 1037 | Municipality56 | 46.243074 | 6.987586 | 1810 |
| Municipality20 | 46.345677 | 7.011713 | 4603 | Municipality57 | 46.252575 | 6.946834 | 17917 |
| Municipality21 | 46.553762 | 6.871690 | 492 | Municipality58 | 46.027928 | 7.148735 | 3622 |
| Municipality22 | 46.583945 | 6.740459 | 643 | Municipality59 | 46.383010 | 6.860849 | 4523 |
| Municipality23 | 46.434531 | 6.910225 | 27913 | Municipality60 | 46.173390 | 7.222044 | 3514 |
| Municipality24 | 46.385582 | 6.899261 | 1182 | Municipality61 | 46.171063 | 7.185386 | 2902 |
| Municipality25 | 46.303417 | 6.992809 | 9628 | Municipality62 | 46.120668 | 7.019684 | 1686 |
| Municipality26 | 46.365642 | 7.052493 | 1310 | Municipality63 | 46.151127 | 7.177312 | 6155 |
| Municipality27 | 46.356755 | 7.157510 | 1717 | Municipality64 | 46.076896 | 7.155032 | 1057 |
| Municipality28 | 46.568376 | 6.833848 | 5578 | Municipality65 | 46.391441 | 6.804984 | 920 |
| Municipality29 | 46.377430 | 6.918489 | 827 | Municipality66 | 46.214964 | 7.004418 | 4670 |
| Municipality30 | 46.362618 | 6.931459 | 1775 | Municipality67 | 46.057033 | 6.996808 | 240 |
| Municipality31 | 46.616320 | 6.751567 | 499 | Municipality68 | 46.232036 | 6.919711 | 5898 |
| Municipality32 | 46.471863 | 7.082800 | 552 | Municipality69 | 46.204317 | 6.891843 | 2295 |
| Municipality33 | 46.493501 | 7.207652 | 1293 | Municipality70 | 46.134629 | 7.039671 | 1954 |
| Municipality34 | 46.573148 | 6.778260 | 1945 | Municipality71 | 46.211278 | 6.987542 | 780 |
| Municipality35 | 46.476348 | 6.877451 | 5274 | Municipality72 | 46.310528 | 6.902413 | 2984 |
| Municipality36 | 46.465318 | 6.842140 | 20344 | Municipality73 | 46.087595 | 7.170919 | 2047 |
| Municipality37 | 46.421037 | 6.928423 | 908 | Municipality74 | 46.337344 | 6.889130 | 4248 |

Uncompacted Density = \(\frac{1}{n_w \sum_{i=1}^{n_w} D. Uncomp._{i}}\)

Compacted Density = \(\frac{1}{n_w \sum_{i=1}^{n_w} D. Comp._{i}}\)

\(\text{LHV} = \sum_{i=1}^{n_w} \text{LHV}_{i} \cdot x_{i}\)

Distances between different network nodes are calculated based on Euclidean distances, and corrected by a factor of 1.2, as recommended by Goetschalckx (2011); this multiplier represents the average ratio between the road distance and the Euclidean one. Waste originates in the center of each municipality. Coordinates are reported in Table C.2 for the waste origin and in Table C.3 for conversion technologies and transfer stations.

Assumptions on waste conversion technologies are summarized in Table C.4. Economic assumptions are reported in Table C.5, while environmental considerations are reported in Table C.6. Environmental impact is limited to global warming potential in this study, using the IPCC 2013 global warming potential impact method, considering a time range of 100 years (GWP100a). Its widespread use and bench-marking capability for comparison with

## Page 24

Depending on collection policy, investment in waste bins might be engendered, particularly when plastic fractions are segregated. Investment is also incurred for a hypothetical sorting center to be placed within the premises of the thermovolarization facility (SCT1). All other units are considered to be in place and thus not inducing investment (sunk costs policy). Operating costs account for a unit's maintenance and normal operation, as well as leasing expenditures (when applicable). Resource costs are accounted for in market units, which are obtained from past market data (European Commission, 2021). Life cycle impacts and indicators are used to label and rank alternatives on environmental grounds. Ecoinvent database v3.7 is used (Wernet et al., 2016). The system expansion approach is considered for all resources reaching the market, offsetting the same amount by conventional production means.

Table C.3
Conversion technologies and transfer station coordinates.

| Location          | Latitude | Longitude | Observations |
|-------------------|----------|-----------|---------------|
| Incineration       | 46.281391 | 6.960543  | –             |
| TS1                | 46.278434 | 6.973665  | –             |
| TS2                | 46.781385 | 6.640365  | –             |
| TS3                | 46.710167 | 6.568011  | –             |
| TS4                | 47.045499 | 9.444828  | –             |
| TS5                | 47.384375 | 8.659195  | –             |
| TS6                | 47.415580 | 8.163359  | –             |
| TS7                | 47.558081 | 8.896872  | –             |
| TS8                | 47.405834 | 8.404422  | –             |
| Metal recovery     | 46.372869 | 8.926166  | –             |
| Ash stabilization  | 47.308923 | 8.820530  | –             |
| SC1                | 46.281391 | 6.960543  | All plastics (not in place) |
| SC2                | 46.807422 | 6.641947  | PET&PE         |
| SC3                | 47.566933 | 8.909520  | PET&PE         |
| SC4                | 47.453494 | 8.328614  | OnlyPET        |
| Recycling1 (RC1)   | 47.567394 | 8.910009  | OnlyPET        |
| Recycling2 (RC2)   | 47.151944 | 9.033806  | OnlyPET        |
| Recycling3 (RC3)   | 47.416194 | 8.169269  | All plastics     |

Table C.4
Waste conversion parameters by technology and general assumptions. ** - obtained from internal reports or expert information.

| Section | Operating conditions | Unit | Value | Reference |
|----------|------------------------|------|------|----------|
| Furnace/ Incineration | Radiative temperature Stack temperature Losses Excess airflow ratio Air heat capacity (@400°C, 1 bar) Waste heat capacity Air pre-heating temperature Flue gases CO₂ content smoke Clinker generation fraction NSW/PET/PE/MP Fine clinker generation fraction NSW/PET/PE/MP | °C °C % % kJ/kg kJ/kg °C m³/tonₐₓₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜₐₜ

## Page 25

Table C.4 (continued)

| Section | Operating conditions | Unit | Value | Reference |
|----------|------------------------|------|-------|-----------|
| Recycling (R.) | Substitution policy PET/PETA/HDPE/LDPE/PP | – | 1/1/0.7/0.7/0.7 | Meys et al. (2020) |
| PET       | r-PET bottle grade production | kg/kg<sub>diet</sub> | 0.625 | Wernet et al. (2016) |
|          | r-PET amorphous grade production | kg/kg<sub>diet</sub> | 0.28 | Wernet et al. (2016) |
|          | plastic residues production | kg/kg<sub>diet</sub> | 0.095 | Wernet et al. (2016) |
|          | electricity requirements | kWh/h<sub>ton<sub>diet</sub></sub> | 338 | Wernet et al. (2016) |
|          | heat requirements (@260°C) | kWh/h<sub>ton<sub>diet</sub></sub> | 714 | Scheirs (1998); Wernet et al. (2016) |
| PETA      | r-PET amorphous grade ratio | kg/kg<sub>diet</sub> | 0.95 | Wernet et al. (2016) |
|          | plastic residues ratio | kg/kg<sub>diet</sub> | 0.05 | Wernet et al. (2016) |
|          | electricity requirements | kWh/h<sub>ton<sub>diet</sub></sub> | 417 | Wernet et al. (2016) |
|          | heat requirements (@260°C) | kWh/h<sub>ton<sub>diet</sub></sub> | 2005 | Scheirs (1998); Wernet et al. (2016) |
| HDPE      | r-HDPE ratio | kg/kg<sub>diet</sub> | 0.8 | Europe (2020b) |
|          | plastic residues ratio | kg/kg<sub>diet</sub> | 0.2 | Europe (2020b) |
|          | electricity requirements | kWh/h<sub>ton<sub>diet</sub></sub> | 811 | Wernet et al. (2016) |
|          | heat requirements (@230°C) | kWh/h<sub>ton<sub>diet</sub></sub> | 216 | Al-Talib et al. (2020); Wernet et al. (2016) |
| LDPE      | r-LDPE ratio | kg/kg<sub>diet</sub> | 0.85 | Haupt et al. (2018) |
|          | plastic residues ratio | kg/kg<sub>diet</sub> | 0.15 | Haupt et al. (2018) |
|          | electricity requirements | kWh/h<sub>ton<sub>diet</sub></sub> | 811 | Wernet et al. (2016) |
|          | heat requirements (@180°C) | kWh/h<sub>ton<sub>diet</sub></sub> | 216 | Al-Talib et al. (2020); Wernet et al. (2016) |
| PP        | r-PP ratio | kg/kg<sub>diet</sub> | 0.8 | Europe (2020b) |
|          | plastic residues ratio | kg/kg<sub>diet</sub> | 0.2 | Europe (2020b) |
|          | electricity requirements | kWh/h<sub>ton<sub>diet</sub></sub> | 811 | Scheirs (1998); Wernet et al. (2016) |
|          | heat requirements (@180°C) | kWh/h<sub>ton<sub>diet</sub></sub> | 216 | Scheirs (1998); Wernet et al. (2016) |

| Rankine cycle | Production level | – | 50 bar (T<sub>sat</sub> = 264), superheating of 100 | – |
|                | Utilization levels | – | 5 bar (152) and 1.98 bar (120) | – |
|                | Condensation level | – | 0.1 bar (T = 46) | – |
| Carbon capture | Heat requirements (@118°C) | MJ/tonCO<sub>2</sub> | 3300 | Tock and Maréchal (2012) |
|                | Electricity requirements | kWh/h<sub>tonCO<sub>2</sub></sub> | 170 | Tock and Maréchal (2012) |
|                | Capture efficiency | – | 0.85 | Tock and Maréchal (2012) |
| General assumptions | Reference/ambient temperature | °C | 25 | – |
|                | Lower heating value PET, HDPE, LDPE, PP, plastic residue | MJ/kg | 24.7/40.2/45.7/44.1/35 | Zevenhoven et al. (1997) |
|                | District heating network supply/return temperature | °C | 75/55 | – |
|                | Heat recovery minimum approach temperature | °C | 5 | – |

## Page 26

Table C.5Economic assumptions, **: internal information.  

<table>DescriptionParameterUnitValueReferenceRecycled Bottle grade PETcPETEUR/ton400Plastiker (2021)Recycled Amorphous PET (PETa)cPETaEUR/ton400Plastiker (2021)Recycled HDPEcHDPEEUR/ton450Plastiker (2021)Recycled LDPEcLDPEEUR/ton430Plastiker (2021)Recycled PPcPPEUR/ton415Plastiker (2021)Used GoldcGoldEUR/kg37,000Price (2020)Used SilvercSilverEUR/kg374Price (2020)Used CoppercCopperEUR/kg4.9Index Mundi (2021)Used AluminumcAluminumEUR/kg1.5Index Mundi (2021)Recovered Ferrous metalscFerrousEUR/ton485Says (2020)Recovered Non-ferrous metalscFerrousEUR/ton1,670Ietsrecycle (2021)Recovered GlasscGlassEUR/ton53European Commission (2020b)HeatcHeatEUR/kWh0.085Office fédéral de la statistique (2016); Werner (2016)WatercWaterEUR/m³0.53Turton (2018)Electricity (nominal value)cElectricityEUR/kWh0.05/-0.05ENTSO-E (2022); Office fédéral de la statistique (2016)Diesel (nominal value)cDieselEUR/L1.33European Commission (2022), GmbH (2021)Fixed investment for advanced (16.6 t/h) sorting centercSCTaMEUR24.2Cimpan et al. (2016)Specific investment for advanced sorting centercSCTaEUR/ton28Cimpan et al. (2016)Operating cost for advanced sorting centercSCTaEUR/ton54Cimpan et al. (2016)Fixed investment for a medium size (12.5 t/h) sorting centercSCTaMEUR14.3Cimpan et al. (2016)Specific investment for a medium size sorting centercSCTaEUR/ton33Cimpan et al. (2016)Operating cost for a medium size sorting centercSCTaEUR/ton87Cimpan et al. (2016)Cost of recycling waste plastic to granulatecRecyclingEUR/ton620Gradus et al. (2017)Specific incineration costcIncineratationEUR/ton85**Specific incinerator fumes and fine ash treatmentcFumesEUR/ton12**Specific incinerator ash inerting and handlingcAshEUR/ton270**Specific incinerator clinker handling and inertingcClinkerEUR/ton85**, Office fédéral de l&#x27;environnement (OFEV) (no date)Specific incinerator fine clinker handling and inertingcClinkerEUR/ton140**, Office fédéral de l&#x27;environnement (OFEV) (no date)Specific wastewater treatmentcWWEUR/m³0.5**Fixed Operating Cost RCV 1cRCV1EUR/h11.0**Fixed Operating Cost RCV 2cRCV2EUR/h13.6**Fixed Operating Cost RC 3cRCV3EUR/h18.6**Specific Operating Cost RCV 1cRCV1EUR/km0.5928**Specific Operating Cost RCV 2cRCV2EUR/km0.7296**Specific Operating Cost RCV 3cRCV3EUR/km1.003**Specific Operating Cost TraincTrainEUR/ton.km0.146**Specific investment for NSW/MP containerscContainerEUR/unit1,500**Specific Investment for PE/PET containerscContainerEUR/unit540**Specific operating cost for NSW/MP containerscContainerEUR/unit100**Specific operating cost for PE/PET containerscContainerEUR/unit30**</table>

## Page 27

Table C.6  
Environmental impacts. Source: Ecoinvent 3.7.

| Description                                                                 | Parameter | Unit | IPCC 2013 GWP 100a (kgCO2-eq) |
|---------------------------------------------------------------------------|-----------|------|-----------------------------|
| Maintenance lorry 28 metric ton [CH]                                    | \( \text{imp2} \) |      |                             |
| Municipal waste collection service by 21 metric ton lorry, [CH]         | \( \text{comp2} \) | 1    | 1 tkm 1.2157               |
| Transport, freight, lorry 16-32 metric ton, EURO6, [RER]              | \( \text{comp2} \) | 1    | 1 tkm 0.1631               |
| Injection molding, [RER]                                            | \( \text{comp2} \) | 1    | 1 kg 0.96427               |
| Transport, freight train, diesel, with particle filter [CH]          | \( \text{comp2} \) | 1    | 1 tkm 0.048683            |
| Polyethylene terephthalate production, granulate, bottle grade, [RER] | \( \text{imp2} \) | 1    | 1 kg 2.7521               |
| Polyethylene terephthalate production, granulate, amorphous, [RER]   | \( \text{imp2} \) | 1    | 1 kg 2.9491               |
| Polypropylene production, granulate, [RER]                            | \( \text{imp2} \) | 1    | 1 kg 1.907               |
| Polyethylene production, high density, granulate, [RER]              | \( \text{imp2} \) | 1    | 1 kg 1.932               |
| Polyethylene production, low density, granulate, [RER]                | \( \text{imp2} \) | 1    | 1 kg 1.9824               |
| Polyethylene terephthalate production, granulate, bottle grade, recycled [CH] | \( \text{imp2} \) | 1    | 1 kg 0.44472              |
| Polyethylene terephthalate production, granulate, amorphous, recycled [CH] | \( \text{imp2} \) | 1    | 1 kg 0.40358              |
| Polyethylene production, high density, granulate, recycled [CH]       | \( \text{imp2} \) | 1    | 1 kg 0.60177              |
| Gold mine operation and gold production, unrefined, [RoW]              | \( \text{imp2} \) | 1    | 1 kg 63106               |
| Market for scrap copper, [CH]                                          | \( \text{imp2} \) | 1    | 1 kg 0.018066              |
| Market for scrap aluminum, [CH]                                        | \( \text{imp2} \) | 1    | 1 kg 0.019888              |
| Market for scrap steel, [CH]                                          | \( \text{imp2} \) | 1    | 1 kg 0.009486              |
| Market for scrap tin sheet, [CH]                                        | \( \text{imp2} \) | 1    | 1 kg 0.016241              |
| Market for silver, unrefined, [GLO]                                      | \( \text{imp2} \) | 1    | 1 kg 854.05               |
| Market for waste glass, [CH]                                           | \( \text{imp2} \) | 1    | 1 kg 0.020292              |
| Treatment of municipal solid waste, municipal incineration with fly ash extraction, [CH] | \( \text{imp2} \) | 1    | 1 kg 0.51227              |
| Treatment of waste plastic, mixture, municipal incineration with fly ash extraction, [CH] | \( \text{imp2} \) | 1    | 1 kg 2.3673               |
| Treatment of hard coal ash, municipal incineration with fly ash extraction, [CH] | \( \text{imp2} \) | 1    | 1 kg 0.021949              |
| Treatment of inert waste, sanitary landfill, [CH]                       | \( \text{imp2} \) | 1    | 1 kg 0.0081897             |
| Treatment of wastewater, average, capacity 4.7E10/year, [CH]            | \( \text{imp2} \) | 1    | 1 \( m^3 \) 0.28733          |
| Treatment of waste polyethylene terephthalate, for recycling, unsorted, sorting, [CH] | \( \text{imp2} \) | 1    | 1 kg 0.23483              |
| Treatment of waste polyethylene, for recycling, unsorted, sorting, [CH] | \( \text{imp2} \) | 1    | 1 kg 0.42422              |
| Market for electricity, low voltage, [CH]                              | \( \text{imp2} \) | 1    | 1 kW h 0.10591/-0.10591     |
| Market for tap water, [CH]                                          | \( \text{imp2} \) | 1    | 1 kg 0.00011073           |
| Market for diesel, [CH]                                            | \( \text{imp2} \) | 1    | 1 kg 0.36983              |
| Market for heat, district or industrial, other than natural gas, [CH] | \( \text{imp2} \) | 1    | 1 MJ -0.0027729           |

C.1. Capture

The flue gas generated from industrial processes undergoes a \( \text{CO}_2 \) separation stage. Mature post-combustion carbon capture mainly relies on wet scrubbers using MEA, given its high reactivity toward \( \text{CO}_2 \) and low cost (Tock and Maréchal, 2012). Fig. C.2 is a schematic representation of the model developed in Aspen Hysys. The \( \text{CO}_2 \) capture process is known to be energetically penalizing (Table C.7). Therefore, a good heat integration strategy is also vital to promote its industrial use.

![Fig. C.2. \( \text{CO}_2 \) Capture process using an MEA scrubber based on the work of Tock and Maréchal (2012). The flue gas enters the bottom of an absorption column at approximately 60 °C, counter-current to the MEA solvent. A selective exothermic reaction occurs between MEA and \( \text{CO}_2 \). The saturated solution is heated up and fed to the top of a stripping column at \( T = 102 \) °C where the recovery of used MEA solvent and the break up of chemical bounds take place. The captured \( \text{CO}_2 \) leaves from the top stage and the lean solvent closes the solvent loop.](image)

## Page 28

Table C.7
Temperature-enthalpy profile of the MEA capture per ton of CO₂.

| Streams | T° (°C) | T°w (°C) | h° (kWh/t) | h°w (kWh/t) |
|--------|--------|---------|-----------|------------|
| MEA s1 | 105    | 35      | 92        | 0          |
| MEA s2 | 107    | 121     | 0         | 92         |
| MEA s3 | 126    | 128     | 0         | 54         |
| MEA s4 | 47     | 108     | 0         | 843        |
| MEA s5 | 95     | 35      | 123       | 0          |

Logistics

Nodes are interconnected by transport modes when a connection is available. Trains and refuse collection vehicles (RCVs) are considered. The waste collection in municipalities and all further transportation within the network was considered to be carried out by a 3PL company. A profit margin of 20% was assumed. The logistics includes two distinct phases:

- **Phase 1** - The collection of waste from the municipalities and its transportation to a waste treatment unit or a train station. The collection requires the use of bins and bags for MSW. Bins are used for both MSW and different plastic collection strategies. They need to be regularly washed, and additional investment might be required to ensure sufficient capacity for waste generation. Afterward, the collected waste is transported to either a facility or a train station by road, using a diesel RCV with an associated cost, resource consumption, and environmental impact due to operation. No investment cost is considered. It is further assumed that municipalities hold dedicated trucks for waste collection, which are 100% allocated to the task. Thus, costs that are relative to the collection vehicle are fully supported by the system as the vehicle cannot be used for any other purpose, whereas labor costs are accounted for hours effectively used.

- **Phase 2** - The transportation of waste between waste treatment facilities, train stations, and markets. It is carried out by either road or rail, with road transport having similar costs and impact structure as phase 1 RCV. The particularity is the assumption of non-exclusive vehicles, which can therefore be used for activities other than waste transport. The quantities of transported materials are in comparison to phase 1, justifying the assumption.

For logistic phase 1 two distinct RCVs were considered: one for regular NSW (vehicle 1) and one for recyclables (vehicle 2), while for phase 2, three different types of vehicles were examined, according to specifications provided by different network agents. The average fuel consumption for hauling and collection, as well as the average load of the trucks, were obtained from a local transporter. The fuel consumption with loading and compacting was based on Groot et al. (2014). For the second phase of transportation, three different types of vehicles were examined, according to specifications provided by different network agents. Their consumption was estimated based on the work of the Board on Energy and Environmental Systems in Washington DC (Council, 2010). Logistics accounts for transport costs (including fixed and variable vehicle costs), fuel expenditures, and taxes. There are two main taxes in Switzerland: fixed heavy vehicle tax, which depends on the weight of the vehicle (560 EUR per year until 4,000 kg vehicle and an additional 140 EUR for each additional 1,000 kg), and a kilometer variable heavy vehicle tax (Equation (40)), which depends both on vehicle weight and its EURO classification; c corresponds to 0.0228 for EURO 6 vehicles. Transport by train was estimated to be 0.146 EUR/ton.km based on institutional information. Table C.8 summarizes the relevant characteristics.

\[
\text{HVT}_{\text{Variable}} = \text{Weight} \times \text{Distance} \times c
\]

(40)

NSW was homogeneously collected in a 3 m³ drop-off container system; similar values are used in the literature, such as a 3.2 m³ in Iriarte et al. (2009). For the implementation of a new waste plastic collection system, a similar arrangement was considered, with the cost of 1,500 EUR per container (Iriarte et al., 2009). For the collection of PET, based on average values from retailers, companies, and privates, the average capacity is 1,000 L at a cost of 540 EUR/container. 80% of PET is collected in these containers, while the remaining 20% comes from drop-off containers, assumed to be underground containers with 800 L capacity, and a cost of 1500 EUR. The collection of PE was assumed to be the same as for PET, due to lack of data. Table C.9 summarizes collection data for each type of waste. Parameters such as waste collection frequency are considered to be fixed - implying that for an increase in separate waste collection, additional containers are needed and not a change in the frequency of collection.

Table C.8
Vehicle parameters. HVT: Heavy vehicle tax.

| Description | RCV1 Coll. | RCV2 Coll. | RCV1 Haul | RCV2 Haul | RCV3 Haul | Unit |
|-------------|-----------|-----------|-----------|-----------|-----------|------|
| Vehicle model | EURO 6    | EURO 6    | EURO 6    | EURO 6    | EURO 6    | -    |
| Vehicle Weight | 26        | 32        | 26        | 32        | 44        | t    |
| Vehicle Cap. in weight | 9         | 18        | 9         | 18        | 30        | t    |
| Vehicle Cap. in volume | 30        | 40        | 30        | 40        | 40        | m³   |
| Vehicle Loaders | 2         | 2         | 0         | 0         | 0         | #    |
| Consumption loading | 3         | 3         | -         | -         | -         | L/h  |
| Consumption in collection area | 0.55 | 0.55 | - | - | - | L/km |
| Consumption hauling | 0.4 | 0.4 | 0.24 | 0.33 | 0.4 | L/km |
| Av. speed in collection area | 25 | 25 | - | - | - | km/h |
| Av. speed while hauling | 60 | 60 | 60 | 60 | 60 | km/h |
| Availability of vehicle | 2080 | 2080 | 2080 | 2080 | 2080 | h/year |
| Leasing Cost | 83 | 102 | 83 | 102 | 140 | kEUR/y |
| Maintenance Cost | 10 | 12.3 | 10 | 12.3 | 16.9 | kEUR/y |
| HVT Fix | 3.6 | 4.5 | 3.6 | 4.5 | 6.1 | kEUR/y |
| HVT Variable | 0.5928 | 0.7296 | 0.5928 | 0.7296 | 1.003 | EUR/km |

## Page 29

Table C.9

Collection parameters according to different MSW and plastic fractions. NSW: Non-sorted waste; MP: Mixed plastics.

| Parameter          | NSW | MP  | PET | PE  | PE+PET | unit |
|-------------------|-----|-----|-----|-----|---------|------|
| Distance containers | 0.75 | 0.75 | 0.7 | 0.7 | 0.7     | km   |
| Container Capacity  | 3   | 3   | 1   | 1   | 1       | m³   |
| Collection frequency | 3   | 3   | 0.5 | 0.5 | 0.5     | #/week |
| Time per stop      | 3   | 3   | 2.2 | 2.2 | 2.2     | min   |
| Filling of container | 30  | 70  | 90  | 90  | 90      | %    |
| Cost container      | 1500| 1500| 540 | 540 | 540     | EUR/unit |
| Container maintenance | 100 | 100| 30  | 30  | 30      | EUR/unit.y |
| Average truck load  | 60  | 80  | 90  | 90  | 90      | %    |
| Vehicle ID         | 1   | 2   | 2   | 2   | 2       | -    |
| Container Lifetime  | 15  | 15  | 10  | 10  | 10      | y    |
| Container maint water | 87 | 87 | 40  | 40  | 40      | L    |
| Container maint elec | 1.2 | 1.2 | 0.5 | 0.5 | 0.5     | kWh   |
| Container cleaning frequency | 6 | 6 | 4 | 4 | 4      | #/y   |

Table C.10

Parameters uncertainty, nominal value, and range of variation in Switzerland, using 2021 as the reference year. 10% and 30% correspond to low and medium uncertainty levels, respectively. Monthly values are computed by multiplying the sampled parameter with the respective monthly factor (Tables appendix Tables B.6–B.8).

| Parameter          | Unit | Nominal value | Variation |
|-------------------|------|----------------|-----------|
| Price electricity   | [EUR/kWh] | 0.041 | [Distribution based] |
| Impact electricity  | [kgCO₂-eq/kWh] | 0.172 | [Distribution based] |
| Price heat         | [EUR/kWh] | 0.085 | [Distribution based] |
| Price diesel       | [EUR/L] | 1.32 | [Distribution based] |
| Interest rate      | [-]   | 0.08 | [30%] |
| Life expectancy infrastructure | [y] | 20 | [10%] |
| Investments        | [EUR] | [-] | [30%] |

Uncertain parameters

Electricity, heat, and diesel - the three major system resources - are subject to a wide range of price variations, as well as the grid carbon intensity. Investments are also subject to uncertainty, with 30% variation on the nominal value being recognized by several authors (Henchoz et al., 2015; Turton, 2018). Other investment-related parameters such as interest rate and project lifetime were also studied. Table C.10 summarizes the values and variations used. Uncertainty ranges are used on two distinct occasions: (i) for initial solution generation, in which steering promotes the emergence of different configurations, and (ii) for a post-optimization ranking and scoring, where market values are used to assess configurations performance.

Waste generation rates per country

Reference waste metrics per country are shown in Table C.11, and are used for computing the environmental potential and economic changes.

Table C.11

Country waste production rate and emissions associated with waste treatment pathways. Values retrieved from Eurostat (European Commission, 2021), with the exception of Switzerland (using data from the Federal Office of Environment (FOEN, 2022)). MSW rate concerns household waste production, thus disregarding industrial fractions.

| Country          | Plastic waste rate (kg/cap/year) | MSW rate (kg/cap/year) | Emissions MSW (kgCO₂/ton) | Cost MSW (EUR/ton) |
|------------------|---------------------------------|-------------------------|----------------------------|---------------------|
| Austria          | 20.0                             | 500                     | 301                        | 43                  |
| Belgium          | 8.2                              | 429                     | 285                        | 424                 |
| Bulgaria         | 24.9                             | 446                     | 1223                       | 122                |
| Switzerland       | 39.0                             | 235                     | 312                        | 472                |
| Cyprus           | 0.0                              | 447                     | 1936                       | 126                |
| Czechia           | 14.6                             | 547                     | 904                        | 111                |
| Germany          | 1.3                              | 451                     | 289                        | 159                |
| Denmark          | 8.6                              | 609                     | 228                        | 38                 |
| Estonia           | 3.9                              | 416                     | 500                        | 122                |
| Spain            | 0.5                              | 486                     | 709                        | 291                |
| Finland          | 6.8                              | 370                     | 1047                       | 27                 |
| France           | 4.7                              | 444                     | 714                        | 402                |
| United Kingdom    | 7.9                              | 399                     | 823                        | 544                |
| Greece            | 1.0                              | 429                     | 1084                       | 303                |
| Hungary           | 1.5                              | 280                     | 1618                       | 223                |
| Ireland           | 1.1                              | 329                     | 669                        | 39                 |

(continued on next page)

## Page 30

Table C.11 (continued)

| Country | Plastic waste rate (kg/cap/year) | MSW rate (kg/cap/year) | Emissions MSW (kgCO₂/ton) | Cost MSW (EUR/ton) |
|----------|--------------------------------|------------------------|---------------------------|---------------------|
| Italy    | 22.5                            | 499                    | 686                     | 358                 |
| Lithuania| 6.8                             | 504                    | 608                     | 83                  |
| Latvia   | 6.9                             | 299                    | 1070                    | 196                 |
| Netherlands | 2.2 | 504 | 411 | 541 |
| Norway   | 8.7                             | 457                    | 541                     | 329                 |
| Poland   | 0.0                             | 243                    | 1368                    | 72                  |
| Portugal  | 8.9                             | 507                    | 1036                    | 107                 |
| Romania   | 3.6                             | 214                    | 1375                    | 189                 |
| Croatia   | 4.4                             | 315                    | 1395                    | 50                  |
| Sweden    | 11.5                            | 445                    | 253                     | 130                 |
| Slovenia  | 1.2                             | 311                    | 573                     | 30                  |
| Slovakia  | 9.1                             | 414                    | 747                     | 178                 |

Appendix D. Results

The number of clustered designs that meaningfully represents the original solution space is obtained using the Elbow and Silhouette methods, according to Fig. D.1a and Fig. D.1b, respectively. A 2D representation of such unique designs is shown in Fig. D.2, with colors representing solutions that belong to the same cluster. Each of those solutions is assessed under an uncertain domain. The overall values of Total Cost and Impact, as well as partial values for logistics, are provided in Table D.1. In addition, the values pertaining to logistics are shown in Fig. D.3.

Fig. D.1. Elbow (a) and silhouette (b) methods. k represents the number of clusters.

Fig. D.2. Cluster solutions based on 37 solution features. Axes have no physical meaning and result from a data reduction technique (t-distributed stochastic neighbor) for visual representation in 2D.

## Page 31

Table D.1  
Statistical results for each design in Switzerland. q1 and q3, represent the first and third quartile, respectively. q2 represents the median. LW and UW represent the lower and upper whiskers, respectively.  
LW = q1 - (q3-q1); UW = q3 + (q3-q1).  

| Solution ID | TC    | GWP100a    | TC Logistics    | GWP Log    |
|-------------|--------|-------------|-------------|-------------|
|             | q1    | q2    | q3    | mean | LW | UP | q1    | q2    | q3    | mean | LW | UP | q1    | q2    | q3    | mean | LW | UP | q1    | q2    | q3    | mean | LW | UP |
| a           | -8.5  | -3.4    | 1.0    | -4.1 | -22.6 | 15.2 | 258 | 290  | 319  | 287  | 166  | 411 | 32.4 | 32.4 | 32.4 | 32.4 | 32.3 | 32.4 | 6.6 | 6.6 | 6.6 | 6.6 | 6.6 | 6.6 |
| b           | -23.0 | -17.7  | -13.1 | -18.4 | -37.9 | 1.8 | 293 | 326  | 357  | 323  | 196  | 454 | 28.4 | 28.4 | 28.4 | 28.4 | 28.4 | 28.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 |
| c           | -10.1 | -5.0   | -0.6   | -5.7  | -24.2 | 13.1 | 255 | 287  | 316  | 284  | 163  | 408 | 33.5 | 33.5 | 33.5 | 33.5 | 33.5 | 33.6 | 6.6 | 6.6 | 6.6 | 6.6 | 6.6 | 6.6 |
| d           | -10.4 | -5.2   | -0.6   | -5.9  | -25.1 | 14.1 | 285 | 318  | 349  | 316  | 190  | 444 | 32.2 | 32.2 | 32.2 | 32.2 | 32.2 | 32.3 | 6.6 | 6.6 | 6.6 | 6.6 | 6.6 | 6.6 |
| e           | -8.5  | -2.8   | 2.1    | -3.5  | -24.3 | 17.9 | 285 | 318  | 349  | 316  | 190  | 444 | 33.1 | 33.1 | 33.1 | 33.1 | 33.0 | 33.1 | 6.2 | 6.2 | 6.2 | 6.2 | 6.2 | 6.2 |
| f           | -30.8 | -25.2  | -20.3  | -25.9 | -46.4 | -4.6 | 352 | 388  | 420  | 385  | 251  | 522 | 25.7 | 25.7 | 25.7 | 25.7 | 25.7 | 25.7 | 5.7 | 5.7 | 5.7 | 5.7 | 5.7 | 5.7 |
| g           | 4.3   | 9.3    | 13.6   | 8.6   | -9.6  | 27.5 | 236 | 267  | 296  | 265  | 145  | 386 | 29.1 | 29.1 | 29.1 | 29.1 | 29.1 | 29.1 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 |
| aCC         | 3.8   | 8.9    | 13.3   | 8.2   | -10.3 | 27.5 | -89 | -57  | -28  | -60  | -181 | 64  | 30.9 | 31.0 | 31.0 | 31.0 | 30.9 | 31.0 | 17.7 | 17.7 | 17.7 | 17.7 | 17.7 | 17.7 |
| bCC         | -9.8  | -4.5   | 0.1    | -5.2  | -24.7 | 15.0 | -81 | -47  | -16  | -50  | -178 | 80  | 27.1 | 27.1 | 27.1 | 27.1 | 27.0 | 27.1 | 19.7 | 19.6 | 19.6 | 19.6 | 19.6 | 19.6 |
| cCC         | 2.1   | 7.2    | 11.6   | 6.5   | -12.0 | 25.7 | -89 | -57  | -28  | -60  | -181 | 64  | 32.1 | 32.1 | 32.1 | 32.1 | 32.0 | 32.1 | 17.4 | 17.4 | 17.4 | 17.4 | 17.4 | 17.4 |
| dCC         | 2.8   | 8.0    | 12.6   | 7.3   | -11.9 | 27.3 | -89 | -56  | -25  | -59  | -185 | 70  | 30.7 | 30.7 | 30.7 | 30.7 | 30.7 | 30.7 | 16.8 | 16.8 | 16.8 | 16.8 | 16.8 | 16.8 |
| eCC         | 4.8   | 10.5   | 15.4   | 9.8   | -11.0 | 31.2 | -90 | -57  | -26  | -59  | -185 | 69  | 31.5 | 31.5 | 31.5 | 31.5 | 31.5 | 16.8 | 16.8 | 16.8 | 16.8 | 16.8 | 16.8 | 16.8 |
| fCC         | -15.6 | -10.0  | -5.1   | -10.7 | -31.2 | 10.6 | -77 | -42  | -9   | -45  | -179 | 93  | 24.3 | 24.3 | 24.3 | 24.3 | 24.3 | 24.3 | 18.1 | 18.1 | 18.1 | 18.1 | 18.1 | 18.1 |
| gCC         | 16.6  | 21.6   | 25.9   | 20.9  | 2.7   | 39.8 | -112 | -81  | -52  | -84  | -203 | 38  | 27.8 | 27.8 | 27.8 | 27.8 | 27.8 | 27.9 | 16.8 | 16.8 | 16.8 | 16.8 | 16.8 | 16.8 |

Table D.2  
Effect of implementing the solution with the lowest environmental impact (\(i^*\)) and the lowest cost (\(c^*\)) in each European country. GDP values report to 2021 and are retrieved from Eurostat (Greenhouse gas emissions by source sector, source:EEA) European Commission (2021), but for the UK, in which OECD statistics (OECD, 2022) were used. The 'runner-up' defines the second most green solution per country.  

| Country | Current | Minimum TC (\(c^*\)) | Minimum Impact (\(i^*\)) | Runner-up | Efficiency cost | Green incentive | Green cost | Abatement charge | GDP change | Civil waste emissions reduction | Absolute emissions reduction | Waste emissions reduction | Civil waste emissions reduction |
|---------|----------|---------------------|------------------------|------------|-----------------|-----------------|------------|-----------------|-------------------|----------------------------|----------------------------|----------------------------

## Page 32

Fig. D.3. Logistics effect on (a) operating costs and (b) environmental impact assessed according to IPCC 2013 GWP100a indicator.

Fig. D.4. The energy multiplier (α) as a function of interest rate for the set of 14 unique configurations.

D.1. Regions of decision

Fig. D.4 uses the interest rate as an explicit parameter and complements the analysis provided in Fig. 5.5. For a given interest rate, only solutions below the threshold \( \alpha = 1 \) are economically interesting.

In the same vein, for the set of solutions that promote recycling, Fig. D.5 shows how much the current value of plastics needs to change, compared to its nominal values (Table C.5). Solutions without CC logically require lower material multipliers. Among those, solutions e, c and d require less than a 30% increase. The gap between solutions with and without CC can be perceived as the material value required to promote such a transition, should all the required investment be sponsored based on recycled plastic.

## Page 33

Fig. D.5. Required plastic recycled value multiplier (δ) to reach the level of profitability of the solution with the lowest total cost, as a function of the energy vector multiplier (α).

Market analysis

Identifying market conditions for which certain configurations are promoted is essential. It allows one to identify the set of market values for which plastic incineration is favored over recycling. Results are analyzed from three different, though complementary, perspectives:

- **Solution perspective**: an overall analysis per unique solution;
- **Stakeholder perspective**: an analysis on constraining emissions for the solution selection;
- **Market perspective**: an analysis on the role of the energy vector cost in the solution selection;

Solution perspective

Fig. D.6 provides information for four configurations and complements Fig. 5.3. Colors correspond to different Impacts for which the solution was selected. Not surprisingly, solutions b, f and fCC were chosen for a wide range of parameters combination. However, solution b is exclusively selected for impact between 200 and 400 kgCO₂/ton, whereas solution f is the only option for an environmental impact as high as 500 kgCO₂/ton, regardless of the energy vector cost. Solution fCC is pertinent across multiple environmental impacts, making it the most robust solution among CC options. It is worth highlighting that none of them feature recycling of any kind of plastic. Recycling solutions are relevant when trying to promote net-zero or net-negative waste systems. Among them, solution gCC, with 74% of total plastic recycling was the most robust for a large range of energy vectors costs and electricity mix.

Stakeholder perspective

Fig. D.7 also expanded the information of Fig. 5.3 by sectioning it according to different environmental constraints. Here, colors correspond to the different solutions and each frame to a different constraint. Again, solution f dominated if environmental restrictions were not strictly imposed (Fig. D.7 (a)). More demanding constraints were responsible for solutions b and fCC to enter the pool. Fig. D.7 (d) confirms the presence of recycling strategies, chosen preferably at energy costs close to, or below, nominal conditions. Taking the expected EU energy mix for 2050 of approximately 0.22 kgCO₂/kWh, and aiming at a net-zero system, would lead to solution fCC (Fig. D.7 (d)), regardless of the cost of energy.

In a net-negative scenario, the solutions without recycling but with CC (i.e. bCC and fCC) were selected in more carbon-intensive mixes. Conversely, solution gCC was preferred for low-carbon mixes. Promoting a waste management system with net-negative emissions below -200 kgCO₂/ton waste is not possible unless substitution credits are claimed for materials with sequestrated CO₂.

Market perspective

Lastly, solutions were assessed from the energy cost perspective (Fig. D.8). A unitary α identified nominal conditions and was a condensed version of Fig. 5.3. Recycling strategies were preferred, i.e. were more often selected, at low energy costs (α ≤ 1). Contrarily, a 20% energy cost increase (α = 1.2) promoted incineration solutions, given its capacity to co-generate valuable heat and electricity. Although nominal conditions were an average of the yearly operation, both low and high α values can model seasonal effects, representing summer and winter periods, respectively. It comes as no surprise that a higher (economic) interest is set in cold seasons, and therefore the routing of plastics for incineration.

D.2. An European perspective

The extrapolation to EU countries of the different plastic waste strategies featured in Section 5.5 is complemented here. Table D.2 summarizes, per country, the economic and environmental effects of adopting the cheapest (c*) and the greenest (i*) solution, together with a set of KPIs as defined in Section 4.1. An analysis of the grid carbon intensity that promotes different configurations across countries is shown in Fig. D.9. The required investment per inhabitant to promote the greenest solution is provided in Fig. D.12.

## Page 34

Fig. D.6. Results per solution. Points identify the set of conditions (electricity carbon content and energy vector multiplier) for which the corresponding solution should be chosen based on total cost. Colors correspond to different environmental impact constraints.

## Page 35

Fig. D.7. Results per increasing environmental impact constraint (from (a) to (d)). Colored points identify the solution ID that should be chosen based on Total Cost for the set of conditions (electricity carbon content and energy vector multiplier).

## Page 36

Fig. D.8. Results per energy cost multiplier (alpha, \(\alpha\)). Colored points identify the solution ID.

## Page 37

Fig. D.9. Configuration choice as a function of grid carbon intensity. Green and red points represent the first and second choice, respectively, when minimizing environmental impact. The relative size of the circles informs the absolute difference between the first and second choices in terms of environmental impact, according to Table D.2. More fossil-based grids (i.e. higher carbon intensity) prefer plastic waste incineration (0% recycling), thus profiting from higher compensation schemes.

Fig. D.10. Emissions reduction potential (kgCO₂/ton waste) for EU countries, computed according to Equation (30). Brown colors identify countries in which the potential is larger. Detailed values are available in Table D.2.

Fig. D.11. Abatement costs, computed as the ratio between required investment and avoided emissions. Detailed values are available in Table D.2.

## Page 38

Fig. D.12. Investment per capita, to promote the cleanest plastic waste solution strategy. Investment accounts for sorting units, recycling facilities, and carbon capture technologies. Detailed values are available in Table D.2.

References

Ackerman, F., 2000. Waste management and climate change. Local Environ. 5, 223-229.
Akbarian-Saravi, N., Mobini, M., Rabbani, M., 2020. Development of a comprehensive decision support tool for strategic and tactical planning of a sustainable bioethanol supply chain: real case study, discussions and policy implications. J. Clean. Prod. 244, 118871.
Al-Salem, S.M., Lettieri, P., Baeyens, J., 2009. Recycling and recovery routes of plastic solid waste (PSW): a review. Waste Manag. 29, 2625-2643.
Al-Talib, A.M., Yong, J.C.E., Yu, L.J., Choong, J., 2020. A domestic plastic waste recycling procedure to find the optimal heat treatment for better hardness and compression properties. IOP Conf. Ser. Earth Environ. Sci. 498, 012064.
AMPL, 2013. In: Gass, S.I., Fu, M.C. (Eds.), Encyclopedia of Operations Research and Management Science. Springer US, Boston, MA, p. 52.
Bachmann, M., et al., 2023. Towards circular plastics within planetary boundaries. Nat. Sustain., 1-12.
Baetz, B.W., Pas, E.I., Neebe, A.W., 1989. Trash management: sizing and timing decisions for incineration and landfill facilities. Interfaces 19, 521-61.
Barbosa-Póvoa, A.P., 2014. Process supply chains management – where are we? Where to go next? Front. Energy Res. 2.
Barbosa-Póvoa, A.P., da Silva, C., Carvalho, A., 2018. Opportunities and challenges in sustainable supply chain: an operations research perspective. Eur. J. Oper. Res. 268, 399-431.
Baskar, C., et al., 2022. Handbook of Solid Waste Management. Springer Nature, Singapore.
Baytekin, B., Baytekin, H.T., Grzybowski, B.A., 2013. Retrieving and converting energy from polymers: deployable technologies and emerging concepts. Energy Environ. Sci. 6, 3467-3482.
Bing, X., et al., 2016. Research challenges in municipal solid waste logistics management. Waste Manag. 48, 584-592.
Boskovic, G., Jovicic, N., Jovanovic, S., Simovic, V., 2016. Calculating the costs of waste collection: a methodological proposal. Waste Manag. Res. 34, 775-783.
Brown, E., MacDonald, A., Allen, S., Allen, D., 2023. The potential for a plastic recycling facility to release microplastic pollution and possible filtration remediation effectiveness. J. Hazard. Mater. Adv. 10, 100309.
Burg, V., Bowman, G., Hellweg, S., Thees, O., 2019. Long-term wet bioenergy resources in Switzerland: drivers and projections until 2050. Energies 12, 3585.
Burgess, M., Holmes, H., Sharmina, M., Shaver, M.P., 2021. The future of UK plastics recycling: one bin to rule them all. Resour. Conserv. Recycl. 164, 105191.
Cabernard, L., Pfister, S., Oberschelp, C., Hellweg, S., 2022. Growing environmental footprint of plastics driven by coal combustion. Nat. Sustain. 5, 139-148.
Castro-Ameodo, R., Damartzis, T., Granacher, J., Marechal, F.M.A., 2020. System design and performance evaluation of wastewater treatment plants coupled with hydrothermal liquefaction and gasification. Front. Energy Res. 8.
Castro-Ameodo, R., Dahmen, A., Barbosa-Povoa, A., Marechal, F., 2021a. Network design optimization of waste management systems: the case of plastics. In: Türkay, M., Gani, R. (Eds.), Computer Aided Chemical Engineering. In: 31 European Symposium on Computer Aided Process Engineering, vol. 50. Elsevier, pp. 185-190.
Castro-Ameodo, R., Morisod, N., Granacher, J., Marechal, F., 2021b. The role of biowaste: a multi-objective optimization platform for combined heat, power and fuel. Front. Energy Res. 9, 417.
Cimpan, C., Maul, A., Wenzel, H., Pretz, T., 2016. Techno-economic assessment of central sorting at material recovery facilities – the case of lightweight packaging waste. J. Clean. Prod. 112, 4387-4397.
Colvero, D.A., Ramalho, J., Gomes, A.P.D., de Matos, M.A.A., Tarelho, L.A.d.C., 2020. Economic analysis of a shared municipal solid waste management facility in a metropolitan region. Waste Manag. 102, 823-837.
Council T.R.B.a.N.R., 2010. Technologies and Approaches to Reducing the Fuel Consumption of Medium- and Heavy-Duty Vehicles.
Cplex, I.I., 2009. V12.1: User's Manual for CPLEX. International Business Machines Corporation 46, 157.
Cudjoe, D., Wang, H., 2022. Plasma gasification versus incineration of plastic waste: energy, economic and environmental analysis. Fuel Process. Technol. 237, 107470.
d'Amore, F., Bezzo, F., 2016. Strategic optimisation of biomass-based energy supply chains for sustainable mobility. Comput. Chem. Eng. 87, 68-81.
Dastjerdi, B., Strezov, V., Rajaeifar, M.A., Kumar, R., Behnia, M., 2021. A systematic review on life cycle assessment of different waste to energy valorization technologies. J. Clean. Prod. 290, 125747.
Davies, D.L., Bouldin, D.W., 1979. A cluster separation measure. IEEE Trans. Pattern Anal. Mach. Intell. PAMI-1, 224-227.
De Meyer, A., Cattrysse, D., Van Orshoven, J., 2015. A generic mathematical model to optimise strategic and tactical decisions in biomass-based supply chains (OPTIMASS). Eur. J. Oper. Res. 245, 247-264.
ENTSO-E, 2022. Transparency platform restful API - central collection and publication of electricity generation, transportation and consumption data and information for the pan-European market. https://transparency.entsoe.eu/. (Accessed 24 March 2022).
Eriksson, O., Finnveden, G., 2009. Plastic waste as a fuel - CO 2 - neutral or not? Energy Environ. Sci. 2, 907-914.
Europe, P., 2020a. Plastics - the Facts 2020. Tech. Rep., Plastics Europe.
Europe, P.R., 2020b. HDPE & PP market in Europe. State of play. Production, collection and recycling data. Tech. Rep., Plastics Recyclers Europe.
European Commission, 2020a. Communication from the Commission to the European Parliament, the Council, the European Economic and Social Committee and the Committee of the Regions a New Circular Economy Action Plan for a Cleaner and More Competitive Europe.

## Page 39

European Commission, 2020b. Recycling – secondary material price indicator - statistics explained. https://ec.europa.eu/eurostat/statistics-explained/index.php/Recycling_%E2%80%93_secondary_material_price_indicator#General_overview. (Accessed 9 July 2020).European Commission, 2021. Database - eurostat. https://ec.europa.eu/eurostat/web/main/data/database.European Commission, 2022. Weekly Oil Bulletin. https://energy.ec.europa.eu/data-and-analysis/weekly-oil-bulletin_en. (Accessed 24 April 2022).Faitli, J., Magyar, T., Erdélyi, A., Murányi, A., 2015. Characterization of thermal properties of municipal solid waste landfills. Waste Manag. 36, 213-221.Farahani, R.Z., Rezapour, S., Drezner, T., Fallah, S., 2014. Competitive supply chain network design: an overview of classifications, models, solution techniques and applications. Omega 45, 92-118.FOEN, 2022. Federal Office for the Environment - Homepage. Tech. Rep.Fricke, K., Bahr, T., Bidingmaier, W., Springer, C., 2011. Energy efficiency of substance and energy recovery of selected waste fractions. Waste Manag. 31, 644-648.Gambella, C., Maggioni, F., Vigo, D., 2019. A stochastic programming model for a tactical solid waste management problem. Eur. J. Oper. Res. 273, 684-694.Gasser, M., Boni, H., Wäger, P., 2017. Monitoring der Pilotphase des KUH-Bag Systems. Tech. Rep.Geyer, R., Jambeck, J.R., Law, K.L., 2017. Production, use, and fate of all plastics ever made. Sci. Adv. 3, e1700782.Ghosh, T., Uekert, T., Walzberg, J., Carpenter, A.C., 2023. Comparing parallel plastic-to-x pathways and their role in a circular economy for PET bottles. Adv. Sustain. Syst., 2300068.GmbH, M., 2021. Prix du diesel en moyenne mensuelle et annuelle. https://www.avenergy.ch/fr/prix-statistiques/prix/diesel-moyenne-mensuelle-et-annuelle. (Accessed 12 April 2021).Goetschalckx, M., 2011. Supply Chain Engineering. International Series in Operations Research & Management Science. Springer US.Gradus, R.H.J.M., Nillesen, P.H.L., Dijkgraaf, E., van Koppen, R.J., 2017. A cost-effectiveness analysis for incineration or recycling of Dutch household plastic waste. Ecol. Econ. 135, 22-28.Granacher, J., Nguyen, T.-V., Castro-Ameodo, R., Maréchal, F., 2022. Overcoming decision paralysis—a digital twin for decision making in energy system design. Appl. Energy 306, 117954.Groot, J., Bing, X., Bos-Brouwers, H., Bloemhof-Ruwaard, J., 2014. A comprehensive waste collection cost model applied to post-consumer plastic packaging waste. Resour. Conserv. Recycl. 85, 79-87.Haupt, M., Kägi, T., Hellweg, S., 2018. Life cycle inventories of waste management processes. Data Brief 19, 1441-1457.Henchoz, S., Weber, C., Maréchal, F., Favrat, D., 2015. Performance and profitability perspectives of a CO2 based district energy network in Geneva's City centre. Energy 85, 221-235.Ho, H.-J., Iizuka, A., Lee, C.-H., Chen, W.-S., 2022. Mineral carbonation using alkaline waste and byproducts to reduce CO2 emissions in Taiwan. Environ. Chem. Lett.Hu, Y., Cheng, H., Tao, S., 2018. The growing importance of waste-to-energy (WTE) incineration in China's anthropogenic mercury emissions: emission inventories and reduction strategies. Renew. Sustain. Energy Rev. 97, 119-137.Index Mundi, 2021. Commodity prices - price charts, data, and news - IndexMundi. https://www.indexmundi.com/commodities/. (Accessed 9 July 2021).Iriarte, A., Gabarrell, X., Riera, J., 2009. LCA of selective waste collection systems in dense urban areas. Waste Manag. 29, 903-914.Jacobson, M.Z., von Krauland, A.-K., Coughlin, S.J., Palmer, F.C., Smith, M.M., 2022. Zero air pollution and zero carbon from all energy at low cost and without blackouts in variable weather throughout the U.S. with 100% wind-water-solar and storage. Renew. Energy 184, 430-442.Kägi, T., Dinkel, F., Bunge, R., Pohl, T., Stäubli, A., 2017. KuRVe - Kunststoff Recycling und Verwertung Ökonomisch-ökologische Analyse von Sammel- und Verwertungssystemen von Kunststoffen aus Haushalten in der Schweiz.Kantor, I., Robineau, J.-L., Bütin, H., Maréchal, F., 2020. A mixed-integer linear programming formulation for optimizing multi-scale material and energy integration. Front. Energy Res. 8.Kaza, S., Yao, L.C., Bhada-Tata, P., Van Woerden, F., 2018. What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050. World Bank, Washington, DC.Kikstra, J.S., et al., 2021. The social cost of carbon dioxide under climate-economy feedbacks and temperature variability. Environ. Res. Lett. 16, 094037.Klibi, W., Martel, A., Guitouni, A., 2010. The design of robust value-creating supply chain networks: a critical review. Eur. J. Oper. Res. 203, 283-293.Kosior, E., Mitchell, J., 2020. Chapter 6 - Current industry position on plastic production and recycling. In: Letcher, T.M. (Ed.), Plastic Waste and Recycling. Academic Press, pp. 133-162.Lange, J.-P., 2021. Towards circular carbon-chemicals – the metamorphosis of petrochemicals. Energy Environ. Sci. 14, 4358-4376.Law, K.L., et al., 2020. The United States' contribution of plastic waste to land and ocean. Sci. Adv. 6, eabd0288.letsrecycle, 2021. Non-ferrous metal prices 2020. https://www.letsrecycle.com/prices/metals/non-ferrous-metal-prices/non-ferrous-metal-prices-2020/. (Accessed 9 July 2021).Li, H., et al., 2022. Expanding plastics recycling technologies: chemical aspects, technology status and challenges. Green Chem. 24, 8899-9002.Li, X., et al., 2020. Decarbonization in complex energy systems: a study on the feasibility of carbon neutrality for Switzerland in 2050. Front. Energy Res. 8.Liljenström, C., Finnveden, G., 2015. Data for Separate Collection and Recycling of Dry Recyclable Materials. KTH Royal Institute of Technology.Lin, C.K.Y., Kwok, R.C.W., 2006. Multi-objective metaheuristics for a location-routing problem with multiple use of vehicles on real data and simulated data. Eur. J. Oper. Res. 175, 1833-1849.Luo, L., et al., 2021. An integrated strategic and tactical optimization model for forest supply chain planning. For. Policy Econ. 131, 102571.Massey, F.J., 1951. The Kolmogorov-Smirnov test for goodness of fit. J. Am. Stat. Assoc. 46 (68-78), 2280095.Mavrotas, G., Gakis, N., Skoulaxinou, S., Katsouros, V., Georgopoulou, E., 2015. Municipal solid waste management and energy production: consideration of external cost through multi-objective optimization and its effect on waste-to-energy solutions. Renew. Sustain. Energy Rev. 51, 1205-1222.Merrild, H., Larsen, A.W., Christensen, T.H., 2012. Assessing recycling versus incineration of key materials in municipal waste: the importance of efficient energy recovery and transport distances. Waste Manag. 32, 1009-1018.Meys, R., et al., 2020. Towards a circular economy for plastic packaging wastes – the environmental potential of chemical recycling. Resour. Conserv. Recycl. 162, 105010. Morris, J., 1996. Recycling versus incineration: an energy conservation analysis. J. Hazard. Mater. 47, 277-293. OECD, 2022. Gross domestic product (GDP). https://stats.oecd.org/index.aspx

## Page 40

R. Castro-Amoedo, J. Granacher, I. Kantor et al. Resources, Conservation & Recycling 201 (2024) 107295

Uğdüler, S., Van Geem, K.M., Roosen, M., Delbeke, E.I.P., De Meester, S., 2020. Challenges and opportunities of solvent-based additive extraction methods for plastic recycling. Waste Manag. 104, 148–182.

Wälti, C., Almeida, João, 2016. Élimination des déchets. Illustration en Suisse. Office Fédéral de l'Environnement 46.

Werner, S., 2016. European District Heating Price Series. Tech. Rep.

Wernet, G., et al., 2016. The ecoinvent database version 3 (part I): overview and methodology. Int. J. Life Cycle Assess. 21, 1218–1230.

Zevenhoven, R., Karlsson, M., Hupa, M., Frankenhaeuser, M., 1997. Combustion and gasification properties of plastics particles. J. Air Waste Manage. Assoc. 47, 861–870.

Zheng, J., Suh, S., 2019. Strategies to reduce the global carbon footprint of plastics. Nat. Clim. Change 9, 374–378.

