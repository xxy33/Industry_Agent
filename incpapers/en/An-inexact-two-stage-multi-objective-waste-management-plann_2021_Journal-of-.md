## Page 1

An inexact two-stage multi-objective waste management planning model under considerations of subsidies and uncertainties: A case study of Baotou, China

Jianan Yin<sup>a</sup>, Guohe Huang<sup>a, *</sup>, Yulei Xie<sup>b</sup>, Chunjiang An<sup>c</sup>, Xiujuan Chen<sup>a</sup>

<sup>a</sup> Faculty of Engineering and Applied Science, University of Regina, Regina, Saskatchewan, S4S 0A2, Canada  
<sup>b</sup> Institute of Environmental and Ecological Engineering, Guangdong University of Technology, Guangzhou, 510006, China  
<sup>c</sup> Building, Civil, and Environmental Engineering, Concordia University, Montréal, QC, H3G 1M8, Canada

ABSTRACT

Article history:
Received 8 May 2020
Received in revised form 20 September 2020
Accepted 24 March 2021
Available online 28 March 2021

Handling editor: Yutao Wang

Keywords:
Solid waste management
Environmental risks
Economic performance
Subsidy policy
Uncertainty

Government subsidy for waste incineration is an effective measure to promote the economic growth of the waste management system. It is of vital importance to formulate optimal management strategies for decision-makers by considering conflicting objectives among system cost and environmental risk under complex uncertainties. In this study, an inexact two-stage multi-objective planning (ITMOP) model is proposed for supporting municipal solid waste (MSW) management. This model advanced existing optimization methods through integrating interval linear programming and two-stage stochastic programming within the multi-objective programming framework, where various uncertainties expressed as interval value and probability distributions were effectively reflected. The environmental risks associated with exhaust gas and leachate emission from incineration and landfill are quantitatively assessed. The economic performance of these two waste disposal facilities is evaluated through the introduction of different energy recovery and subsidy policy scenarios. The ITMOP-based municipal solid waste management model is applied to a case study of MSW management planning in the Baotou city of China. Ten scenarios integrated with different economic incentives are designed for analyzing the optimized solutions. The generated waste flow allocation pattern and facility expansion capacity results provide scientific waste management strategies for local authorities. Moreover, the obtained total system cost and environmental risks under different scenarios can help policymakers resolve eco-economic conflicts according to their preferences. Waste incineration will gradually replace landfilling as the mainstream of waste treatment in the future. Revenues from energy recovery and financial subsidies for incineration can compensate for its high economic cost and promote waste resource utilization. The results indicate that the local government can use the subsidy policy to encourage waste disposal to proper facilities and simultaneously reduce environmental emissions.

© 2021 Elsevier Ltd. All rights reserved.

1. Introduction

The rapid pace of social-economic development subsequently leads to increased municipal solid waste (MSW) generation rates (Ramachandra et al., 2018). By 2050, 3.40 billion tonnes of MSW is estimated to be generated around the world (Wang et al., 2020). For emerging economies like China are facing severe challenges of designing scientific MSW management schemes and searching feasible ways to reduce environmental risks. Landfilling and incineration are the most conventional solid waste treatment methods. According to the hierarchy of waste management in the European Commission (Hedemann-Robinson, 2014), landfilling is the least preferable option for waste disposal, considering the surface water pollution, greenhouse gas emission and land shortage. However, despite these environmental impacts, landfilling is still broadly used as an MSW disposal method in many regions due to its feature of low economic cost (Sauve and Van Acker, 2020). Although incineration has a higher operation cost, it

## Page 2

is believed to be a much favorable waste treatment choice than landfill if it is combined with energy recovery (Wang et al., 2015). Policy incentives have been initiated in many countries to encourage the implementation of waste to energy (Shi et al., 2020). Since 2012, the Chinese National Development and Reform Commission has decided to provide government subsidy for converting MSW to electricity. These subsidies have accounted for a large portion of the total revenue of waste-to-energy (WTE) plants, which significantly promotes the diversion of waste stream to this technology. However, this policy entails a high financial burden to the Chinese government while there are still large amounts of carbon emission from WTE facilities (He and Lin, 2019). Therefore, proper subsidy policies should be adopted into the MSW management system planning while achieving a balance between the benefit of the waste disposal plants and the environmental pollutant control.

How to generate optimal management strategies among various conflicting objectives has become an issue for the decision-makers (Henry et al., 2006). Multi-objective programming (MOP) is a popular approach to deal with problems with multiple considerations, such as the economy, environment, government, and other factors. Meanwhile, MSW management is a very complex system with a high degree of uncertainties from waste generation sources to final disposal facilities (Cai et al., 2009; Chen et al., 2016; Huang et al., 2002). These uncertainties can be the uncertain parameters derived from fluctuating statistical data or ambiguous information, which are handled as interval values or random variables with discrete distributions (Cheng et al., 2017; Tsai et al., 2020; Tian et al., 2021). For example, the rate of waste production varies significantly with different areas and seasons; the technical-economic factors may be indeterminate during the operation and planning of the MSW management system. Failing to address such uncertain features in the system can consequently influence the associated optimization methods and decision-making process (Jin et al., 2019; Soltani et al., 2017). Therefore, effective methods are desired for resolving the conflicts among multiple objectives and supporting reliable MSW management under uncertainty.

Previously, several inexact programming models have been established to deal with the uncertainties in MSW management planning (Chen et al., 2017; Dai et al., 2011; Li et al., 2019). Among them, interval two-stage stochastic programming (ITSP) is widely explored for interpreting combined uncertainties and economic consequences of violating the promised targets in many energy and environmental management problems (Badiouzamani et al., 2019; Li, 2019; Li et al., 2020). For example, Huang and Loucks (2000) developed an inexact two-stage stochastic programming (ITSP) for water resources management under considering random character in available water resources quantity. Maqsood and Huang (2003) proposed an interval two-stage stochastic solid waste management model with minimized system cost and maximized system feasibility for improving the overall ecological environment. Zhou et al. (2016) presented a two-stage fractional programming (TSPF) model in a long-term MSW management planning, where the conflicting objectives, policy scenarios, and capacity expansions were addressed.

Although ITSP could effectively integrate the ambiguous information with probability density functions, a variety of impact factors interact with each other with multi-period, multi-scale, and

### Nomenclature

#### Decision variables
- \(X_{ijk}^\pm\): quantity of allowable waste stream from district \(j\) to facility \(i\) in period \(k\) (ton/day)
- \(EX_{ijkh}^\pm\): quantity of excess waste stream by which the waste generation allowance is exceeded from district \(j\) to facility \(i\) in period \(k\) under level \(h\) (ton/day)
- \(W_{ijkh}^\pm\): quantity of waste residue flow from WTE to landfill (ton/day)
- \(Y_{ik}^\pm\): binary decision variable for identifying whether to expand capacity of facility \(i\) in period \(k\)
- \(CE_{ik}^\pm\): amount of capacity expansion for facility \(i\) during period \(k\) (landfill: ton, WTE: ton/day)

#### Input parameters
- \(i\): index for waste disposal facility (\(i = 1 \ldots l\) for the number of landfill, \(i = l+1 \ldots l\) for the number of incineration)
- \(j\): index for districts
- \(k\): index for planning period
- \(h\): level for per capita waste generation rate
- \(n\): type of air emission from incineration
- \(m\): water contaminants from landfill leachate
- \(L_k\): length of planning period \(k\) (day)
- \(TR_{ijk}^\pm\): unit transportation cost for waste from district \(j\) to facility \(i\) during period \(k\) (¥/ton)
- \(ETR_{ijk}^\pm\): transportation cost for excess waste from district \(j\) to facility \(i\) during period \(k\) (¥/ton)
- \(P_{kh}\): probability of waste generation in period \(k\) with level \(h\)

### Table
| FT\(_k^\pm\) | residue transportation cost from incineration to landfill during period \(k\) (¥/ton) |
|------------|-------------------------------------------------------------------------------------------------|
| OP\(_{ik}^\pm\) | unit operating cost of facility \(i\) during period \(k\) (¥/ton) |
| EOP\(_{ik}^\pm\) | unit operating cost for exceeded waste of facility \(i\) during period \(k\) (¥/ton) |
| FLK\(_{ik}^\pm\) | expansion cost for facility \(i\) during period \(k\) (¥/ton) |
| RF\(_{k}^\pm\) | revenue from waste treatment fee of WTE facility during period \(k\) (¥/ton) |
| ER | revenue from energy recovery of WTE facility during period \(k\) (¥/ton) |
| SUB | revenue from government subsidy of WTE facility during period \(k\) (¥/ton) |
| EAP\(_{i}^\pm\) | emission intensity of air pollutant \(n\) from incineration facility (ton) |
| EWP\(_{i}^\pm\) | emission intensity of water pollutant \(m\) discharged from landfill leachate (ton) |
| CAP\(_{i}^\pm\) | detected CH\(_4\) emission from landfill gas (ton) |
| AGB\(_{i}^\pm\) | environmental emission limit of air pollutant \(n\) from waste incineration (ton) |
| WGB\(_{i}^\pm\) | environmental emission limit of water pollutant \(m\) discharged from landfill leachate (ton) |
| CGB\(_{i}^\pm\) | environmental emission limit of CH\(_4\) from landfill gas (ton) |
| AIU\(_{i}^\pm\) | important unit of air pollutant \(n\) |
| WIU\(_{i}^\pm\) | important unit of water pollutant \(m\) |
| CIU | important unit of CH\(_4\) emission |
| AP\(_{i}^\pm\) | probability of pollution occurrence impacted by air pollutant \(n\) |
| WP\(_{i}^\pm\) | probability of pollution occurrence impacted by water pollutant \(m\) |
| CP | probability of climate change impacted by CH\(_4\) emission |

## Page 3

multi-objective features in the solid waste management system (Eriksson et al., 2005). Effective reflection of such system complexities is desired for addressing the tradeoffs among multiple objectives and providing valuable decision support for waste management planning under uncertainty. Multi-objective programming (MOP) can help policymakers facilitate decision-making with multiple conflicting objectives and generate feasible decision alternatives. Zhang and Huang (2013) developed a dynamic stochastic possibilistic multi-objective programming (DSPMP) model to support solid waste management and associated greenhouse gas (GHG) emission control. Zhu and Huang (2017) applied the waste management privatization model (WMPM) to a case study in Toronto by minimizing the inexact costs under three waste service delivery scenarios, where the tradeoff between the system cost and the service quality were analyzed. However, few studies were reported on the application of combining ITSP techniques and MOP to solid waste management problems. Moreover, no study has been proposed to incorporate energy recovery and government subsidy policy within a multi-objective MSW management framework, especially when complex uncertainties are involved.

Therefore, the aim of this study is to propose an inexact two-stage multi-objective planning (ITMOP) model for solid waste management under considering the tradeoff between economic benefits and environmental impacts. Two conflicting objectives are considered in this model, including minimization of total system cost and minimization of environmental risks associated with GHG emission, air and water pollution from waste management facilities. The waste flow allocation pattern, facility capacity expansion plan, total system cost, and associated environmental risks will be analyzed under different energy recovery and economic subsidy scenarios. The major contribution of this work are summarized as: (1) the ITMOP model advanced the existing optimization methods through integrating ITSP within the MOP framework, where various uncertain parameters and conflicting objectives are effectively reflected, and making the model more practical in real-world decision-making process; (2) the government subsidy for incineration is firstly integrated into the ITMOP model to address its impact on waste management planning. This ITMOP model is then applied to a typical case study of Baotou City in China. Ten scenarios corresponding to different energy recovery and subsidy incentives are compared under the single objective evaluation as well as the mutually constrained multi-objective conditions. The generated waste flow allocation pattern and facility expansion capacity results provide scientific waste management strategies for decision-makers. Moreover, the obtained total system cost and environmental risks under different scenarios can help policymakers resolve the eco-economic conflicts according to their preferences.

The rest of this paper is organized as follows. Section 2 explains the methodological of the ITMOP model, the environmental risk assessment method, and the model formulations process. In Section 3, the proposed methodology is applied to a real solid waste management case study in China to explore its practicality. The key problem, data collection, and scenario analyses are given. Section 4 presents the results under multiple objectives and scenarios. Based on the analyses, comprehensive discussion and conclusions are summarized in Section 5 and Section 6.

2. Methodology

In the solid waste management system, the environmental risk assessment is useful for decision-makers to reach a sustainable development objective and avoid potentially harmful consequences. Considering the air pollution of incineration and wastewater discharged from landfill during the solid waste disposal processes, an environmental risk assessment method is applied to quantify risks from incineration (e.g., SO\(_x\), NO\(_x\), PM, dioxin, and CO\(_2\)) and landfilling (e.g., CH\(_4\), COD, NH\(_3\)-N, and heavy metal) in MSW management system. An ITMOP approach that incorporated with interval-parameter programming, two-stage stochastic programming, and multi-objective programming is developed to combine uncertain information with conflicting objectives, and finally generating an optimized waste flow pattern.

2.1. Inexact two-stage multi-objective planning (ITMOP) model

Many uncertainties are involved in the waste management system, including amounts of waste generation, cost of waste transportation/operation and the probability of pollution occurrence. The waste allocation target also has an impact on economic uncertainties. If the predefined target is violated, financial penalties for corrective measures will be applied due to the raised transportation and operation cost in the system (Ding et al., 2017). Interval two-stage stochastic programming (ITSP) is effective for solving issues associated with recourse actions and tackling uncertain parameters represented as probability distributions and interval values (Maqsood and Huang, 2003). The detailed methodology for the ITSP approach is shown in the Supplementary Materials. In order to handle the multiple conflicting objectives in MSW management system, an ITMOP model is proposed by integrating ITSP model into the multi-objective linear programming (MOP) framework. As such, the conflicting objectives coupled with uncertain features can be presented in this novel ITMOP approach. Fig. 1 illustrates the key issues and framework of the ITMOP model. In this context, e-constrained method is utilized to handle the MOP problems, where one of the objective functions is optimized using the other objective as constraints (Mavrotas, 2009). The optimal solutions can be obtained by varying the parameter (e\(_i\)) on the right-hand side of the constrained objective functions. The ITMOP model is shown below and the solution process of this model is summarized in the Supplementary Materials.

\[\min f_1^\pm = c^\pm x^\pm + \sum_{s=1}^{N} p_s Q(y^\pm, \omega_s^\pm) \tag{1a}\]

\[\min f_2^\pm = r^\pm x^\pm + \sum_{s=1}^{N} p_s E(y^\pm, \omega_s^\pm) \tag{1b}\]

subject to:

\[f_1^\pm (x) \leq e_1^\pm \tag{1c}\]

\[a^\pm x^\pm \leq b^\pm \tag{1d}\]

\[T(\omega_s^\pm) x^\pm + W(\omega_s^\pm) y^\pm = h(\omega_s^\pm) \tag{1e}\]

\[x^\pm \geq 0, y(\omega_s^\pm) \geq 0 \tag{1f}\]

where, \(f^\pm\) is the objective function; the \(\pm\) superscripts represent lower and upper bounds of an interval parameter/variable; \(x\) is first-stage decision variable; \(y\) is second-stage decision variable; \(\omega\) is random events defined in probability \(p_s\); \(s\) is the scenario of the happening of random events; \(Q(y, \omega_s)\) and \(E(y, \omega_s)\) is system recourse at the second-stage under the occurrence of the event \(\omega_s\); \(e_i\) is the optimal solution for the constrained objective function; \(c, r, a\) and \(b\) are known coefficient matrices; \(T(\omega_s), W(\omega_s),\) and \(H(\omega_s)\) are functions of the random variable \(\omega_s\).

## Page 4

2.2. Environmental impact and risk assessment

Environmental impact assessment is usually used to evaluate environmental consequences and potential dangers from the pollution treatment process. This method has been widely applied in water resource management, surface water pollution, and air quality control (Topuz et al., 2011). As shown in Eq. (2a), the environmental impact and associated risk assessment (EIRA) method consider environmental risk (ER) as a function of the magnitude of environmental impact (EI) and its probability of occurrence (P) (Teodosiu et al., 2015). The environmental risk from two solid waste treatment technologies can be calculated by Eq. (2d).

\[
ER = EI \times P \tag{2a}
\]

\[
EI = \frac{1}{k} \sum_{i=1}^{k} (EI_i) \tag{2b}
\]

\[
EI_i = \frac{C_{deti}}{C_{maxi}} \cdot IU_i \tag{2c}
\]

\[
ER = \frac{1}{k} \sum_{i=1}^{k} \left( \frac{C_{deti}}{C_{maxi}} \cdot IU_i \right) \cdot P \tag{2d}
\]

## Page 5

where, \( C_{\text{deti}} \) is the detected pollutant concentration of environmental indicator \( i \), and \( C_{\text{maxi}} \) is the maximum allowed concentration of indicator \( i \) according to the environmental standard. \( IU_i \) is the important unit that is in accordance with the quality class of ambient air quality standard and environmental quality standards for surface water. \( k \) denotes the total number of quality indicators.

In this study, the EIRA method is used to evaluate the risks related to the air emission from waste incineration, as well as the risk of air and leachate emission from landfills. Five air quality indicators (e.g., \( SO_x \), \( NO_x \), \( PM \), dioxin, and \( CO_2 \)) are considered for assessing the environmental risk from waste incineration. Three water quality indicators (e.g., COD, \( NH_3-N \), and heavy metal) and one air quality indicator (\( CH_4 \)) are designed to evaluate the risk associated with landfilling. These indicators are suggestive for MSW pollution. The detected concentrations of the above-mentioned environmental indicators are referred to the monitoring data from two facilities. The maximum allowed concentrations represent the standard for pollution control on the municipal solid waste incineration and landfill sites in China (GB18485-2004 and GB 16889-2008).

2.3. Model development for MSW management planning

In a general waste management system, there are several problems that need to be considered in order to achieve the goal of effective waste disposal, reduced environmental pollution, and stable economic growth. Therefore, the aim of this study is to develop an optimization model to solve the following issues: (1) how to plan waste flow schemes with the increasing waste generation load and uncertainties in the system; (2) how to maximize system profits under the stringent environmental regulation; and (3) how to make rational government subsidies for waste incineration under the influence of policy intervention. The ITMOP-based solid waste management model is formulated to solve the above-mentioned problems. Lingo 11 is used to solve the linear optimization programming in this study. Two objective functions are considered: (1) to minimize the net system cost; and (2) to minimize the environmental risks associated with air emission and leachate emission from two waste treatment facilities. The ITMOP-based MSW management model is developed as follows:

2.3.1. Objective 1: minimize system costs

(a) Total transportation cost: The solid waste generated from different districts need to be shipped to landfill and incineration facility. This includes the transportation costs of predetermined (first stage) waste, recourse (second stage) solid waste and the bottom ash delivered from incineration to landfill.

(b) Total operation cost: The operation cost covers fixed and variable expenses, including workers' wages, land-use cost, equipment operation and maintenance cost, as well as other taxation costs. The total operation costs of two facilities in the first and second stage are listed in Table 1.

(c) Total expansion cost: When the existing capacities of waste disposal facilities are insufficient, expansion is necessary to treat the increased volume of waste. The investment for expansion contains labor fees, extra land-use cost, new equipment investment and operation cost.

(d) Revenue from WTE incineration: The revenue of incineration mainly comes from the waste treatment fee, benefit from electricity recovery, and government subsidy for power generation. The components are expressed as the first stage and second stage revenue from WTE.

2.3.2. Objective 2: minimize the environmental risk of incineration and landfill

The incineration of waste may cause air pollution and carbon emission, whereas the landfill can lead to environmental risks by the emission of GHG gas and leachate. The environmental risk of two waste management facilities is defined as the product of related environmental impact and its probability of occurrence.

\[
\begin{align*}
\frac{1}{N} \sum_{n=1}^{N} \frac{EAP_n^+}{AGB_n^+} \cdot AIU_n^+ \cdot AP_n^+ + \frac{1}{M} \sum_{m=1}^{M} \frac{EWP_m^+}{AGB_m^+} \cdot WIU_m^+ \cdot WP_m^+ \\
+ \frac{CAP^+}{CGB^+} \cdot CIU^+ \cdot CP^+
\end{align*}
\]

(3b)

2.3.3. Constraints

(a) Facility capacity constraint: This study system involves one incineration plant and a landfill facility to treat the overall generated solid waste. This constraint is established to ensure that each treatment capacity should be less than or equal to the existing allowable capacity. \( TE_0 \) and \( TL_0 \) are the

## Page 6

Table 1
Input information for technical-economic parameters.

| Technical-economic parameters | Time period | k = 1 | k = 2 | k = 3 |
|-------------------------------|--------------|------|------|------|
| Cost of transportation to landfill (¥/tonne) |              |      |      |      |
| District KDL                   | [44.6, 66.0]  |      |      |      |
| District QS                   | [64.1, 79.5]  |      |      |      |
| District JY                   | [69.7, 82.5]  |      |      |      |
| District BH                   | [83.6, 90.0]  |      |      |      |
| Incineration to landfill        | [64.1, 79.5]  |      |      |      |
| Cost of transportation to WTE (¥/tonne) |              |      |      |      |
| District KDL                   | [24.5, 60.0]  |      |      |      |
| District QS                   | [44.6, 66.0]  |      |      |      |
| District JY                   | [30.7, 61.0]  |      |      |      |
| District BH                   | [27.9, 60.0]  |      |      |      |
| Operation cost (¥/tonne)       |              |      |      |      |
| Landfill                     | [60.0, 65.0]  |      |      |      |
| Incineration                  | [140.0, 150.0]|      |      |      |
| Expansion cost (¥/tonne)      |              |      |      |      |
| Landfill                     | [30.0, 35.0]  |      |      |      |
| Incineration                  | [285000.0, 300000.0]|      |      |      |
| Revenue from waste treatment fee (¥/tonne) |              |      |      |      |
| Landfill & Incineration        | [58.0, 60.0]  |      |      |      |

current capacity of incineration (ton/day) and landfill (ton). \(TE_{jk}^\pm\) and \(TL_{jk}^\pm\) denote the capacity of incineration (ton/day) and landfill (ton) in period \(k\). for WTE:

\[\sum_{i=l+1}^{I} \sum_{j=1}^{J} \left( X_{ijk}^\pm + EX_{ijk}^\pm \right) \leq TE_{k}^\pm; \forall k, h \tag{3c}\]

\[TE_{k}^\pm = TE_{k-1}^\pm + Y_{ik}^\pm CE_{ik}^\pm; i = l + 1 \ldots I, k > 1 \tag{3d}\]

\[TE_{1}^\pm = TE_{0} + Y_{i1}^\pm CE_{i1}^\pm; i = l + 1 \ldots I \tag{3e}\]

for Landfill:

\[L_k \sum_{i=1}^{I} \sum_{j=1}^{J} \left( X_{ijk}^\pm + EX_{ijk}^\pm \right) \sum_{i=l+1}^{I} \sum_{j=1}^{J} W_{ijk}^\pm \leq TL_{k}^\pm; \forall k, h \tag{3f}\]

\[TL_{k}^\pm = TL_{k-1}^\pm + Y_{ik}^\pm CE_{ik}^\pm; i = 1 \ldots I, k > 1 \tag{3g}\]

\[TL_{1}^\pm = TL_{0} + Y_{i1}^\pm CE_{i1}^\pm; i = 1 \ldots I \tag{3h}\]

\[Y_{ik}^\pm = \begin{cases} 1, & \text{if expansion for facility } i \text{ is undertaken in period } k \\ 0, & \text{if otherwise} \end{cases} \tag{3i}\]

(b) Mass balance constraint: This constraint guarantees that the planned amount of waste flow should be greater than or equal to the amount of waste generation. To ensure all the generated waste can be effectively delivered to the disposal facility is a critical issue for public health. \(WG_{ijk}^\pm\) is the waste generation amount of district \(j\) in period \(k\) under level \(h\) (ton/day). \(FE\) denotes the waste residue percentage of total waste mass in incineration.

\[\sum_{i=1}^{I} \left( X_{ijk}^\pm + EX_{ijk}^\pm \right) \geq WG_{ijk}^\pm; \forall j, k, h \tag{3j}\]

\[\sum_{i=l+1}^{I} W_{ijk}^\pm = \sum_{i=l+1}^{I} \left( X_{ijk}^\pm + EX_{ijk}^\pm \right) FE, \forall j, k, h \tag{3k}\]

(c) Pollutants emission equation: The emission of individual pollutants from the waste treatment facility is directly proportional to the waste amount to be transported to the facility. Equation (31) denotes the air emission intensity released from WTE incineration facility after the pollutant control process. (3m) and (3n) list the water pollutants and \(CH_4\) emission through landfilling.

\[EAP_{n}^\pm = \sum_{i=l+1}^{I} \sum_{j=1}^{J} \sum_{k=1}^{K} \sum_{h=1}^{H} \left( X_{ijk}^\pm + EX_{ijk}^\pm P_{kh} \right) FP_{n}^\pm (1 - FC_{n}^\pm); \forall n \tag{3l}\]

\[EWP_{m}^\pm = \begin{cases} \sum_{i=1}^{I} \sum_{j=1}^{J} \sum_{k=1}^{K} \sum_{h=1}^{H} \left( X_{ijk}^\pm + EX_{ijk}^\pm P_{kh} \right) \cdot (Q_{0}^\pm - Q_{c}^\pm) \cdot C_{m}^\pm \\ \sum_{i=l+1}^{I} \sum_{j=1}^{J} \sum_{k=1}^{K} \sum_{h=1}^{H} W_{ijk}^\pm P_{kh} (Q_{1}^\pm - Q_{c}^\pm) \cdot CC_{m}^\pm \\ \times (1 - FW_{m}^\pm); \forall m \end{cases} \tag{3m}\]

\[CAP^\pm = \sum_{i=1}^{I} \sum_{j=1}^{J} \sum_{k=1}^{K} \sum_{h=1}^{H} \left( X_{ijk}^\pm + EX_{ijk}^\pm P_{kh} \right) CFP^\pm (1 - CF^\pm) \tag{3n}\]

where, \(FP_{n}^\pm\) is the emission factor of air pollutant \(n\) from incineration facility (ton pollutant per ton waste); \(CFP^\pm\) is the emission factor of \(CH_4\) from landfilling (ton \(CH_4\) per ton waste); \(FC_{n}^\pm, FW_{m}^\pm\) and \(CFC^\pm\) represent the air pollutant control efficiency of incineration, water pollutant control efficiency of landfill leachate, and \(CH_4\) control efficiency of landfill gas; \(Q_{0}^\pm, Q_{1}^\pm\) and \(Q_{c}^\pm\) denote the initial water content percentage of landfill, WTE, and compacted waste, respectively; \(C_{m}^\pm\) and \(CC_{m}^\pm\) are the emission factor of leachate pollutant \(m\) for landfill and WTE residue (ton pollutant per ton waste).

## Page 7

(d) Leachate collection capacity: This constraint ensures the amount of generated leachate should not be higher than the leachate collection capacity of landfill. \(LC\) is the leachate collection capacity for landfill (ton);  

\[\sum_{i=1}^{L} \sum_{j=1}^{K} \sum_{k=1}^{K} \left(X_{ijk}^{2} + EX_{ijk}^{2} P_{kh}\right) \cdot \left(Q_{0}^{2} - Q_{e}^{2}\right) + \sum_{i=L+1}^{L} \sum_{j=1}^{L} \times \sum_{k=1}^{K} W_{ijk}^{2} \left(Q_{i}^{2} - Q_{e}^{2}\right) \leq LC; \forall h \quad (30)\]  

(e) Technical constraint: This constraint assures that only positive waste loading is considered in calculating the solution in the model.  

\[X_{ijk} \geq 0, \forall i, j, k \quad (30)\]  

plant has a processing capacity of about 1350 tons/day (Baotou Environmental Sanitation Industry, 2016). About 4.5% residuals (fly and bottom ash) from waste incinerator need to be disposed via landfilling since they are rich in heavy metals and hazardous materials. With the rapid social and economic development of Baotou City, the volume of MSW is increasing sharply. However, waste collection and processing activities are not yet efficient. Moreover, the existing capacities of waste disposal facilities cannot meet the increasing treatment requirements, and the capacity expansion of waste treatment facilities is demand. Therefore, a long-term MSW management plan involves activities associated with waste transportation, allocation and capacity expansion is needed.  

Landfilling is still the most prevalent method for treating MSW in Baotou owning to the profit-driven nature of stakeholders. However, uncontrolled air emissions (especially methane) from landfilling has a significant contribution to global warming (Asif and Chen, 2020). Simultaneously, the hazardous leachate contains highly toxic chemicals (e.g., COD, \(\mathrm{NH}_3\) – N, and heavy metal), posing great risks to surface water. Considering the negative environmental impacts and the limitation of land resources, the government has put in force the "Twelfth Five-Year Plan" to promote the development of waste incineration power generation (Ministry of Housing and Urban-Rural Development of China, 2016). They also issued an electricity price subsidy policy for the waste incineration power industry, where the benchmark power price for waste incineration power plants is unified as 0.65 ¥/kWh. This is much higher than the local ordinary electricity price set as 0.40 ¥/kWh. Incineration can effectively reduce the volume of waste and provide energy recovery for resources. However, insufficient waste supply, substandard emission of airborne pollutants (e.g., \(\mathrm{SO}_x\) , \(\mathrm{NO}_x\) , PM, and dioxin) and carbon dioxide are also critical issues for waste incineration in Baotou. Meanwhile, the subsidy policy exerts a heavy financial burden on the government, whether to continue this subsidy incentive remain a question for local authorities. Therefore, economic analysis for the incineration power plant under different subsidy scenarios is desired to ensure a sustainable waste management planning. Besides, from a long term perspective, the solid waste management system is of dynamic features, which consists of multiple uncertain information related to the  

3. Case study  

3.1. Study area and problem overview  

Baotou City ( \(40^{\circ}15' - 42^{\circ}43'\) N, \(109^{\circ}15' - 110^{\circ}26'\) E) is the largest economy in the Inner Mongolia Autonomous Region of China. As shown in Fig. 2, the municipal city of Baotou includes four districts named as Kundulun (KDL), Qingshan (QS), Jiuyuan (JY), and Binhe (BH). The quantities of the waste generation of different districts vary significantly depending on their population and the associated waste generation rate. According to Baotou Statistic Yearbook (2019), the total amount of MSW generation is estimated to be 2500 tons/day with an average increase rate of \(8 - 10\%\) per year. At present, there is only one WTE incineration plant and one landfill disposal facility for MSW treatment in Baotou. The mixed municipal wastes from different districts are transported to these two facilities for final disposal. The landfill site was established in 2008 with a capacity of 2.34 million tons, and the waste incineration  

image[[166, 620, 833, 911]]
image_caption[[321, 924, 673, 936]]

## Page 8

Table 2Per-capita waste production, population and solid waste generation.

| District | Per-capita waste production (kg/day) | Population (10^4) | Solid waste generation WG (ton/day) |
|----------|--------------------------------------|-----------------|--------------------------------------|
|          |                                      | k = 1            | k = 2            | k = 3            |
| KDL      | L [0.70, 0.85]                        | 85.8            | 92.0            | 98.6            | [600.8, 729.6] | [644.1, 782.1] | [690.4, 838.4] |
|          | M [1.01, 1.12]                        |                 |                 | [866.9, 961.3] | [929.3, 1030.5] | [996.2, 1104.7] |
|          | H [1.22, 1.37]                        |                 |                 | [1047.1, 1175.9] | [1122.5, 1260.5] | [1203.3, 1351.3] |
| QS       | L [0.70, 0.85]                        | 56.9            | 61.0            | 65.4            | [398.2, 483.6] | [426.9, 518.4] | [457.6, 555.7] |
|          | M [1.01, 1.12]                        |                 |                 | [574.6, 637.2] | [616.0, 683.0] | [660.3, 732.2] |
|          | H [1.22, 1.37]                        |                 |                 | [694.1, 779.4] | [744.0, 835.5] | [797.6, 895.7] |
| JY       | L [0.70, 0.85]                        | 11.8            | 12.7            | 13.6            | [82.7, 100.5] | [88.7, 107.7] | [95.1, 115.5] |
|          | M [1.01, 1.12]                        |                 |                 | [119.4, 132.4] | [128.0, 141.9] | [137.2, 152.1] |
|          | H [1.22, 1.37]                        |                 |                 | [144.2, 161.9] | [154.6, 173.6] | [165.7, 186.1] |
| BH       | L [0.70, 0.85]                        | 17.2            | 18.4            | 19.7            | [12.0, 14.6] | [12.9, 15.6] | [13.8, 16.8] |
|          | M [1.01, 1.12]                        |                 |                 | [17.3, 19.2] | [18.6, 20.6] | [19.9, 22.1] |
|          | H [1.22, 1.37]                        |                 |                 | [20.9, 23.5] | [22.4, 25.2] | [24.1, 27.0] |

data collection process. Hence, how to allocate MSW to suitable disposal facilities by simultaneously considering system cost and environmental risk under uncertainties is a critical concern for decision-makers. The proposed ITMOP model is regarded as an appropriate tool for handling these solid waste management problems.

3.2. Data collection and scenario design

In this study, three periods with 5-year in each period (2020–2024, 2025–2029, 2030–2034) are considered over 15 years planning horizon. As shown in Table 1, due to the dynamic variation and imprecise features in data acquisition, the main technical-economic parameters are expressed as interval numbers. MSW generation rate is affected by many factors, such as geographic location, people's awareness of conservation, and season of the year (Han et al., 2018). Three discrete waste generation rates associated with different probabilities (low, medium and high level) are presented in Table 2. The population and waste generation amounts in the four districts during the planning period are also listed. The revenues from waste incineration are mainly from energy recovery and government subsidy (Shi et al., 2020). These revenues may have a significant influence on the system cost, leading to a distinct waste flow pattern and environmental impact. Therefore, different levels of revenues are integrated into the proposed model. Their practical effects corresponding to different economic tradeoffs can be measured through scenario analysis. In this study, ten scenarios under the scheme of a single objective or interactive objectives are designed to help policymakers adjust waste management strategies according to their preferences. These scenarios are described as follows:

(1) Scenario 1 (E0): A single objective of minimizing total system cost is considered without the implementation of energy recovery (basic scenario).
(2) Scenario 2 (E1): A single objective of minimizing total system cost is considered with the implementation of energy recovery.
(3) Scenario 3 (E2): A single objective of minimizing total system cost is considered with the implementation of energy recovery and government subsidy.
(4) Scenario 4 (R0): A single objective of environmental risk is minimized without considering total system cost.
(5) Scenario 5 (E0-R0): Total system cost is minimized without considering energy recovery. Meanwhile, environmental risk is limited by a fixed value in the model's constraints.

(6) Scenario 6 (E1-R0): Total system cost is minimized considering energy recovery. Meanwhile, environmental risk is limited by a fixed value in the model's constraints.
(7) Scenario 7 (E2-R0): Total system cost is minimized considering energy recovery and government subsidy. Meanwhile, environmental risk is limited by a fixed value in the model's constraints.
(8) Scenario 8 (R0-E0): Environmental risk is minimized considering system cost control as a constraint for the model, where the energy recovery is not taken into account.
(9) Scenario 9 (R0-E1): Environmental risk is minimized considering system cost control as a constraint for the model, where the energy recovery is taken into account.
(10) Scenario 10 (R0-E2): Environmental risk is minimized considering system cost control as a constraint for the model, where the energy recovery and government subsidy are both taken into account.

4. Results analysis

Table 3, Table S1, and Table S2 present solutions obtained from each single objective sub-model over the whole planning horizon. In each period, there are two optimized solutions in terms of system cost minimization and environmental risk minimization. From the results, it indicates that solid waste will be mainly shipped to landfill from an economic perspective. As shown in Table 3, the target waste flow to landfill from four districts is 273.4, 295.8, 24.8, and 30.0 ton/day in period 1, respectively. In comparison, allowable waste flows to incineration from different districts are 500.2, 102.4, 94.6, and 40.0 ton/day, respectively. In general, the pattern of optimized waste flow allocation varies among different districts and periods. As the waste generation rate increasing, there are more excess solid waste flow to landfill instead of WTE incineration. For example, during the first planning period with a high waste generation level, the optimized waste flow allocated to landfill is [546.9, 675.6], [591.7, 677.0], [49.6, 67.4], and 30.0 ton/day in KDL, QS, JY and BH district, respectively. In contrast, the optimized amount of waste delivered to the incineration facility is the same as loads of allowable waste flow in each district. It is mainly because both the regular and penalty costs for the landfill are lower than that of incineration, leading to the optimized waste diverted to the landfill for reaching to a lower economic objective. In the case of system risk minimization, more solid waste flow from different districts tends to be treated by incineration facility. For example, as shown in Table S1, the optimized waste delivered to incineration under medium level from four districts is [679.3, 780.5], [466.0, 533.0], [98.0, 111.9], and 45.0 ton/day, respectively. However, the amount of waste allocated to landfill is much smaller, which is

## Page 9

Table 3
Optimized solid waste flows of each single-objective sub-model in period 1.

| Facility | District | Allowable waste flow \(X_{ijk}\) | Excess waste flow \(EX_{ijk}\) | Optimized waste flow \(X_{ijk} + EX_{ijk}\) |
|----------|----------|-------------------------------|---------------------------------|--------------------------------------|
|          |          | Low | Medium | High | Low | Medium | High |
| Optimization solution under minimization of system cost (ton/day) | | | | | | | |
| Landfill | KDL | 273.4 | 0 | [93.2, 187.6] | [273.5, 402.2] | 273.4 | [366.7, 461.1] | [546.9, 675.6] |
|          | QS | 295.8 | [0, 85.3] | [176.4, 238.9] | [295.8, 381.2] | [295.8, 381.2] | [472.2, 534.8] | [591.7, 677.0] |
|          | JY | 24.8 | 0 | [0, 13.0] | [24.8, 42.6] | 24.8 | [24.8, 37.8] | [49.6, 67.4] |
|          | BH | 30.0 | 0 | 0 | 0 | 30.0 | 30.0 | 30.0 |
| Incineration | KDL | 500.2 | 0 | 0 | 0 | 500.2 | 500.2 | 500.2 |
|          | QS | 102.4 | 0 | 0 | 0 | 102.4 | 102.4 | 102.4 |
|          | JY | 94.6 | 0 | 0 | 0 | 94.6 | 94.6 | 94.6 |
|          | BH | 40.0 | 0 | 0 | 0 | 40.0 | 40.0 | 40.0 |
| Optimization solution under minimization of environmental risk (ton/day) | | | | | | | |
| Landfill | KDL | 200.0 | 0 | 0 | 180.2 | 200.0 | 200.0 | 380.2 |
|          | QS | 100.0 | 0 | 0 | 100.0 | 100.0 | 100.0 | 200.0 |
|          | JY | 20.0 | 0 | 0 | 20.0 | 20.0 | 20.0 | 40.0 |
|          | BH | 30.0 | 0 | 0 | 0 | 30.0 | 30.0 | 30.0 |
| Incineration | KDL | 333.4 | [67.4, 196.1] | [333.4, 427.9] | [333.4, 462.2] | [400.8, 529.5] | [666.9, 761.3] | [666.9, 795.6] |
|          | QS | 247.0 | [51.2, 136.5] | [227.6, 290.1] | [247.0, 332.4] | [298.2, 383.6] | [474.6, 537.2] | [494.1, 579.4] |
|          | JY | 52.1 | [10.6, 28.4] | [47.3, 60.3] | [52.1, 69.8] | [62.7, 80.5] | [99.4, 112.4] | [104.2, 121.9] |
|          | BH | 40.0 | 0 | 0 | 0 | 40.0 | 40.0 | 40.0 |

(a) Landfill

(b) WTE

Fig. 3. Optimized waste flow pattern under single objective scenarios.

250.0, 150.0, 30.0, and 30.0 ton/day, respectively. It indicates that the landfill gas and leachate emission have a higher environmental impact than the air emission risk from waste incineration facility. From Table 3, Table S1, and Table S2, if only considering economic benefit, most of the solid waste will flow to landfill. On the contrary, incineration is a better choice for reducing the risks of air and leachate pollution in the environment. The value of both objective functions provides two extremes for system cost and risk under the optimal solution over three periods. In addition, for different objective models, the total waste amount for incineration treatment will increase significantly during the whole planning horizon.

Fig. 4. Waste flow pattern under varying subsidy schemes (upper bound).

It indicates that WTE incineration will be mainstream for solid waste disposal in the future.

The optimized waste flow pattern among different districts and facilities under every single objective scenario is presented in Fig. 3. During the whole planning period, KDL and QS district will be the main contributors to waste production, which is attributed to the large population and developed economy in these two districts. In each planning period, the optimized waste flow to landfill will decrease gradually from scenario E0 to scenario E2. Compared with the least-cost scenario E0, less waste will be transported to landfill.

## Page 10

under scenario R0 owning to the high environmental risk of gas and leachate emission. For example, during period 2, the solid waste allocated to landfill in QS district with a high waste generation rate will be 278.1, [594.0, 685.5], [150.0, 241.5], and 150.0 ton/day in R0, E0, E1, and E2, respectively. In opposite, the optimized waste flow shipped to incineration will increase from scenario E0 to scenario E2. It indicates that as more economic incentives are coupled into the system, more solid waste will be transported to the incineration facility for obtaining ancillary benefits from electricity generation and government subsidy. For example, during period 2, the solid waste amount allocated to incineration in KDL district will be [679.3, 817.3], 444.2, 1296.4, and 1480 ton/day under high level in scenario R0, E0, E1, and E2, respectively. Although the waste stream to landfill has slightly increased from period 1 to period 3, however, compared with the total amount of waste delivered to WTE incineration, landfilling is still not a preferred option for waste disposal in the future, no matter from a sustainable environmental consideration or an economic perspective (Istrate et al., 2020). The waste flow to incineration increase with the planning period. This corresponds to the vast revenue (energy recovery and subsidy) generated from the incineration facility, offsetting the total system cost and supporting their bids to waste stream.

In order to reflect the influence of different government incentive schemes on the waste flow patterns, five levels of subsidy scenarios (0% Subsidy, 25% Subsidy, 50% Subsidy, 75% Subsidy, and 100% Subsidy) are compared under the system cost minimization objective. As shown in Fig. 4, the amount of waste (the upper bound value) transported to landfill have negligible changes as varying subsidy policies. This is because the subsidy is established to encourage waste incineration, therefore it has little impact on the waste allocation pattern to landfill. However, when the subsidy is reduced to 0% and 25%, the waste in QS and JY district under high level will be delivered to landfill for achieving lower system costs. In comparison, the waste flow to WTE facility increases as the rising subsidy incentives from 0% to 50%, especially in period 2 and 3. However, it is noted that as the subsidy increasing from 50% to 100%, the waste allocation patterns have no apparent changes in each district under different periods (the lines overlap with each other under 50%, 75, and 100% Subsidy scenarios). This information will be beneficial for decision-makers when they need to formulate an appropriate subsidy strategy, which will neither sacrifice the effectiveness of the policy nor increase the government's financial burden.

Figure S1 represents the optimized solutions from one objective with another as a constraint. The results indicate that the optimized waste flow to both facilities under scenarios E0-R0, E1-R0, and E2-R0 is almost the same during the planning horizon. This implies that under a controlled environmental risk condition, variations of the economic incentive approach have a weak impact on the waste flow allocation pattern. Besides, the amount of solid waste allocated to incinerator under environmental risk constrained scenarios will be higher than that of economically constrained scenarios. For example, under the medium level in period 1, solid waste allocated to incinerator in KDL district will be [666.9, 761.3], [666.9, 761.3], [666.9, 761.3], 500.5, 666.9, and [666.9, 761.3] ton/day in scenarios E0-R0, E1-R0, E2-R0, R0-E0, R0-E1, and R0-E2, respectively. In period 2 and period 3, the waste flow pattern to the incinerator is similar to period 1. However, there is a slight increment for the amount of waste flowing to the landfill from period 1 to period 2. From the above analysis, it thereby implicates that waste incineration is an economic-favorable disposal method, especially under the incentive of subsidy policy. Therefore, increasing the portion of waste incineration and keeping a steady growth of waste load to landfill will be the primary trend for supporting the sustainable development of MSW management in Baotou City during the next 15 years.

Since the rapidly increasing population is accompanied by a rising rate of waste generation, the total capacity of the existing landfill and WTE facility is not sufficient for treating more waste in the planning periods. Table 4 shows the expansion capacity for two disposal facilities under different scenarios. The existing landfill capacity is 2.34 million tons, and the capacity expansion for landfill will mainly occur in period 1 under different scenarios. By the end of the first period, a new landfill waste disposal facility needs to be built. For the incineration facility, the capacity expansion will also occur in period 1 except for R0 scenario. Under single objective scenarios E0-E2, the capacity expansion for incineration will increase significantly due to the economic stimulus. However, the expansion capacity will remain the same for both treatment facilities in scenarios E0-R0, E1-R0, and E2-R0. This is in accordance with the waste flow pattern in Figure S1, suggesting the restricted environmental risk control plays an essential role in balancing the

### Table 4
Solutions for capacity expansion of each treatment technologies.

| Facility | Scenario | Expansion capacity |
|----------|----------|---------------------|
|          |          | k = 1 | k = 2 | k = 3 |
| Landfill (10\(^5\) ton) | E0 | [33.5, 43.4] | 0 | 0 |
|          | E1 | [0.45, 5.15] | 0 | 0 |
|          | E2 | [1.97, 2.54] | 0 | 0 |
|          | R0 | [2.28, 7.75] | 5.73 | 3.59 |
|          | E0-R0 | [11.56, 13.75] | 0 | 0 |
|          | E1-R0 | [11.60, 13.75] | 0 | 0 |
|          | E2-R0 | [11.60, 13.75] | 0 | 0 |
|          | R0-E0 | [33.53, 43.39] | 0 | 0 |
|          | R0-E1 | [12.99, 22.96] | 0 | 0 |
|          | R0-E2 | [0, 10.02] | 2.04 | 0 |
| Incineration (ton/day) | E0 | 124.38 | 0 | 0 |
|          | E1 | 2770.00 | 0 | 0 |
|          | E2 | 4850.00 | 0 | 0 |
|          | R0 | [1260.29, 1996.56] | [100.00, 100.25] | [100.87, 101.11] |
|          | E0-R0 | [1376.80, 1825.52] | 0 | 0 |
|          | E1-R0 | [1376.80, 1825.52] | 0 | 0 |
|          | E2-R0 | [1376.80, 1825.52] | 0 | 0 |
|          | R0-E0 | 124.91 | 0 | 0 |
|          | R0-E1 | 1297.42 | 0 | 0 |
|          | R0-E2 | 1922.27 | 0 | 0 |

## Page 11

system tradeoffs. For waste incineration facility, a larger expansion capacity under system risk constraint scenarios is expected than the economic constraint scenarios. For example, in period 1, the capacity expansion is [1376.80, 1825.52] ton/day for both E0-R0 and E1-R0 scenario. While the expanded amount decreases to 124.91 and 1297.42 ton/day in scenarios R0-E0 and R0-E1. Government subsidy policy for electricity generation has a significant influence on the capacity expansion of two treatment technologies, especially for scenario E2 and R0-E2, where most expansion will take place in waste incineration facility and less expansion is required for landfill. From the above analysis, capacity expansion for both facilities will be undertaken to meet the daily waste disposal requirement. The expansion capacity will heavily depend on economic oriented activities, such as energy recovery implementation and government subsidy policies.

Fig. 5 presents the system costs and environmental risks under different scenarios. Due to economic policy incentives in MSW management system, a higher revenue corresponds to a lower system cost (Yin et al., 2021). The total system costs under scenarios E0, E1, E2, E0-R0, E1-R0, and E2-R0 will be [1004.84, 1541.22], [-324.40, 292.54], [-3315.00, -2526.49], [1438.90, 2248.55], [684.53, 1433.44], and [-293.35, 376.81] million CNY, respectively. Under scenario E2, the total system cost will be negative due to the offsetting revenues from government subsidy. In addition, if the economic objective is constrained by environmental risk, a higher system cost will be generated for maintaining sustainable waste management. As shown in Fig. 5b, there is a tradeoff between system cost and environmental risk. A willingness to achieve more economic benefit will directly result in worse environmental consequences. Compared with the single risk scenario R0, a higher environmental risk is presented in the scenario coupled with economic considerations. Under scenarios R0-E0, R0-E1, and R0-E2, the environmental risks will decline from [120.18, 520.13] to [87.12, 473.05] and [84.00, 437.62] with the increasing revenues. Figure S2 represents the cost-risk tradeoff curves of scenario E0-R0, E1-R0, and E2-R0. Three different cost measures are minimized by varying the upper bound of constrained risks from 364 to 390. It is indicated that the system cost decreases with the increase of environmental risk. This result can assist in the decision-making process when the policymakers have different cost-risk biases.

5. Discussion

In reviewing the literature of waste management planning, several studies have addressed the tradeoff between the net system cost and environmental risks. However, few of them have taken the uncertainties (uncertain modeling parameters and dynamic planning horizon) and subsidy policies (deriving from energy recovery and government subsidies for waste incineration) into consideration. As landfill corresponds with high environmental risks and low operation costs while waste incineration leads to little environmental impacts but high system costs, the idea of the present study is to identify the best strategy to find a tradeoff solution among the two conflicting objectives. From the above analysis, it is indicated that landfilling remains an indispensable waste disposal facility under the current economic situation of most developing cities in China. However, the energy recovery and financial subsidies for waste incineration can compensate for economic loss and promote waste resource utilization. Therefore, incineration is possible to gradually replace landfilling as the primary method for solid waste treatment in the future, considering its environmental benefits and government supports. Different scenarios represent different attitudes of decision-makers toward the issues of waste management. Their preferences will result in the varied waste flow pattern as well as facility expansion capacity, and consequently influence the total system cost and environmental risk. The solutions under different scenarios will support stakeholders to derive more robust decisions for a variety of issues in the waste management system and assess sustainability in both MSWM performance and city development.

In 2019, Baotou city proposed a work plan for the pilot program of "zero-waste city" building. The concept of "zero-waste city" is to promote the development of a green lifestyle, reduce the amount of waste production, strengthen waste resource recycling, minimize environmental impact, and coordinate the economic development. Under the guidance of this plan, the goal of economic growth and environmental protection can be achieved by integrating these objectives into the ITMOP model. The obtained results from this study may provide guidelines for MSW management system managers and policymakers to formulate appropriate plans to optimize waste allocation schemes, evaluate facility expansion capacity, and orient the regional policy into a more sustainable practice. Meanwhile, as an extension of the previous mathematical models, the developed model can effectively solve the typical problems in solid waste management planning through incorporating the uncertainties in economic policies and environmental pressure into the traditional solid waste management framework. Moreover, formulating rational government subsidies for waste incineration is a national challenge rather than a regional issue. Many regions in Western China, such as Sichuan, Shanxi, and Chongqing are confronting the same challenges as similar to Baotou City in China. This general ITMOP model as well as the

## Page 12

corresponding waste management planning scheme can be therefore extended to other large-scale regions with similar conditions and MSW types in the world. The regional managers can use the subsidy policy to encourage waste disposal to proper facilities and simultaneously reduce the related pollutants and carbon emissions. Also, it is suggested to consider differentiated subsidy incentives according to the economic and environmental performance of local waste incineration plants. More energy-efficiency technologies and waste resources reuse strategies need to be considered in the long-term sustainable MSW planning.

6. Conclusion

In this study, an inexact two-stage multi-objective planning (ITMOP) model is developed for sustainable waste management and planning under uncertainties. It improves upon the existing optimization models through integrating interval-parameter programming and two-stage stochastic programming into a general framework of multi-objective programming. Various uncertain parameters expressed as discrete interval values and probability density distribution are reflected in the multiple objective problems. Two conflicting objectives are considered in this waste management system, including total cost minimization and environmental risk minimization. The environmental risks associated with gas and leachate emission from disposal facilities are quantitatively assessed. By introducing different scenarios of energy recovery and subsidy policy into the model, the economic performances of the waste treatment plants can be successfully evaluated based on the preference of local authorities.

The ITMOP-based municipal solid waste management model is applied in a case study in Baotou city of China. Ten scenarios integrated with different economic incentives and objectives are designed. The obtained waste allocation pattern and facility capacity expansion are useful for planning an economical-efficiency and environmental-friendly waste management scheme. The results indicate that more waste flow to landfill will result in higher environmental risks due to the emission of greenhouse gases and hazardous leachate. While waste transported to incineration facility will lead to a lower environmental impact. It is noted that the associated high operation cost of waste-to-energy incineration plants can be substantially offset by the revenue from electric generation and government subsidy, making this treatment as an eco-economic waste disposal technology. In the context of mutually constrained multi-objective, the presence of subsidies will not have a significant influence on the waste allocation pattern. However, the related system cost and environmental risk are comprehensively affected under different scenarios. Encouraging waste incineration will replace landfilling as the mainstream of waste treatment in the future. Therefore, more strict environmental regulations and rational subsidy policy strategies need to be considered in the development of a sustainable waste management system.

This research has some limitations which can be addressed in future studies. First, the incineration and landfill as two treatment measures are considered in the proposed model, other waste reduction approaches such as recycle were not included in this study. This is due to the fact that the recycling system is still imperfect in most areas of China, especially in Central and Western China. Although many cities have assorted dustbins, the lack of public awareness for waste recycling and the unclassified waste collection process have brought the subsequent work of resource recovery to a standstill. However, with the implementation of MSW sorting regulation in 46 urban recycling pilot cities in China, future studies would extend the model framework by considering recycle in the waste management system. Furthermore, this study produces a set of scenarios corresponding to different subsidy policies under two conflicting objectives. It is recommended that further studies employ multi-criteria decision analysis to compare the responses obtained in different scenarios. This will provide decision-makers a useful reference to select the best alternatives among them.

CrediT authorship contribution statement

Jianan Yin: Conceptualization, Methodology, Software, Data curation, Formal analysis, Writing – original draft. Guohe Huang: Supervision, Project administration, Funding acquisition, Resources. Yulei Xie: Writing – review & editing. Chunjiang An: Writing – review & editing. Xiujuan Chen: Writing – review & editing.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgment

This research was supported by Canada Research Chair Program, Natural Science and Engineering Research Council of Canada, Canada (155701), Western Economic Diversification, Canada (15269), and MITACS. We are also very grateful for the helpful inputs from the Editor and anonymous reviewers.

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2021.126873.

References

Asif, Z., Chen, Z., 2020. A life cycle based air quality modeling and decision support system (LCAQMS) for sustainable mining management. J. Environ. Inf. https://doi.org/10.3808/jei.201900406.
Baotou Statistic Yearbook, 2019. http://www.btj.gov.cn/upload/2019/indexch.htm.
Baotou Environmental Sanitation Industry, 2016. Measures for the Administration of Construction Projects. http://www.bthwcy.com/article_show.aspx?id=420.
Badiozamani, M.M., Ben-Awua, E., Askari-Nasab, H., 2019. Mixed integer linear programming for oil sands production planning and tailings management. J. Environ. Inf. https://doi.org/10.3808/jei.201900405.
Cai, Y.P., Huang, G.H., Lu, H.W., Yang, Z.F., Tan, Q., 2009. I-VFRP: an interval-valued fuzzy robust programming approach for municipal waste-management planning under uncertainty. Eng. Optim. https://doi.org/10.1080/03052150802488381.
Chen, X., Huang, G., Zhao, S., Cheng, G., Wu, Y., Zhu, H., 2017. Municipal solid waste management planning for Xiamen City, China: a stochastic fractional inventory-theory-based approach. Environ. Sci. Pollut. Res. https://doi.org/10.1007/s11356-017-0027-x.
Chen, X., Huang, G., Zhu, H., Suo, M., Dong, C., 2016. Inexact inventory theory-based waste management planning model for the city of xiamen, China. J. Environ. Eng. (N.Y.). https://doi.org/10.1061/(ASCE)EE.1943-7870.0001069.
Cheng, G., Huang, G., Dong, C., Xu, Y., Chen, X., Chen, J., 2017. Distributed mixed-integer fuzzy hierarchical programming for municipal solid waste management. Part I: system identification and methodology development. Environ. Sci. Pollut. Res. https://doi.org/10.1007/s11356-016-8284-7.
Dai, C., Li, Y.P., Huang, G.H., 2011. A two-stage support-vector-regression optimization model for municipal solid waste management - a case study of Beijing, China. J. Environ. Manag. https://doi.org/10.1016/j.jenvman.2011.06.038.
Ding, X., Hua, D., Jiang, G., Bao, Z., Yu, L., 2017. Two-stage interval stochastic chance-constrained robust programming and its application in flood management. J. Clean. Prod. https://doi.org/10.1016/j.jclepro.2017.07.205.
Eriksson, O., Reich, M.C., Frostell, B., Björklund, A., Assefa, G., Sundqvist, J.O., Granath, J., Baky, A., Thyselius, L., 2005. Municipal solid waste management from a systems perspective. In: Journal of Cleaner Production. https://doi.org/10.1016/j.jclepro.2004.02.018.
Han, Z., Liu, Y., Zhong, M., Shi, G., Li, Q., Zeng, D., Zhang, Y., Fei, Y., Xie, Y., 2018. Influencing factors of domestic waste characteristics in rural areas of

## Page 13

The text is a journal article discussing the development of a new method for measuring the effective permeability of porous media using a new method. The article includes a detailed description of the method, including the experimental setup, data analysis, and results. The article also includes a discussion of the limitations of the method and suggestions for future research.

