## Page 1

Expansion decision making of waste-to-energy combined heat and power project: A growth option perspective

Yuqun Dong, Yaming Zhuang

School of Economic and Management, Southeast University, Nanjing, 211189, PR China

ABSTRACT

Combined heat and power is an inevitable trend in the development of waste-to-power industry. Many waste incineration power generation projects that have already put into operation in China are waiting for transition and upgrading to combined heat and power projects. From a growth option perspective, this paper considers the irreversible process and uncertainty in economic benefits, introduces carbon emission trading mechanism and develops the growth option theory to design the expansion decision making model of waste-to-energy combined heat and power projects, so as to obtain the project value and find the optimal expansion timing. In this paper, a case study is carried out on the expansion decision making of a waste-to-energy combined heat and power project in Shandong Province in China. And two scenarios with specific and flexible expansion times are developed from European and American options separately, as European options require investors to expand at a certain time but American options not. The results indicate that 1) real option approach successfully improves the project value through considering uncertainty, and American option can achieve the optimal expansion time, 2) under the carbon emission trading mechanism, the carbon price affects the expansion index, which has a positive effect on the project value, 3) the linear nature of the income and cost expansion index can help investors make judgments on expansion investments. The effectiveness of the case study implies the practicality of the expansion option method for similar projects to reach dual carbon targets in cost and benefit analysis.

1. Introduction

Under the dual carbon targets, energy structure upgrading and energy efficiency improvement are crucial ways to achieve carbon emissions peak before 2030 and carbon neutrality before 2060 (Li et al., 2022a,b). In the comprehensive low-carbon transition, the sustainable transition in energy industry is the first to bear the brunt, as the shift from thermal power generation to biomass power generation significantly reduces carbon emissions, resulting in twice the result with half the effort (Akbarian et al., 2022).

With the strengthening of policy and financial support, prominent changes have taken place in waste-to-energy (WTE) industry in China (Zhao et al., 2016). WTE industry is facing potential market prospects as the number of waste incineration power plants in China has increased from 66 to 710 since 2007 till 2023 (data from China National Bureau of Statistics). However, most waste incineration power generation plants only have power generation capacity but lack heat supply capacity. And combined heat and power is an inevitable trend in the development of WTE industry (Liu et al., 2023). Many waste incineration power generation plants are waiting for transforming to combined heat and power plants, contributing to more economic and environmental energy management system as a bridge to energy transition (Jin, 2022).

Combined heat and power projects can bring significant economic benefits and energy utilization efficiency in Chinese particular energy management system. As the converted grid energy per ton of municipal solid waste (MSW) is temporarily 280 kWh (kilowatt hours), and the national unified power generation benchmark price is 0.65 yuan per kWh (tax included), the remaining electricity consumption on the grid shall be subject to the local electricity price of similar coal-fired power generation units on the grid based on the National Development and Reform Commission of the People's Republic of China issued in 2012. Extremely high quantity of power generation per ton on grid is not synchronized with the benefits of power capacity for MSW incineration power projects (Ledon et al., 2016). In other words, if the ton of power on grid reaches 400 kWh, then 120 kWh of that can only be sold cheaply as the benchmark is set at 280 kWh. Nevertheless, the value created by heating with this excess energy is much higher than the value of energy sold. And compared to the situation where fuel for agricultural and forestry biomass power generation needs to be purchased externally, the

* Corresponding author.
E-mail addresses: 230228714@seu.edu.cn (Y. Dong), 101010407@seu.edu.cn (Y. Zhuang).

https://doi.org/10.1016/j.jclepro.2023.140050
Received 5 July 2023; Received in revised form 29 November 2023; Accepted 30 November 2023
Available online 6 December 2023
0959-6526/© 2023 Elsevier Ltd. All rights reserved.

## Page 2

list of abbreviations

C t European compound value
C<sup>A</sup>t American compound value
c<sub>1</sub> Carbon emissions reduced by waste incineration
c<sub>2</sub> Carbon emissions reduced by high-temperature steam heating
CCER Chinese Certified Emission Reduction
CHP Combined Heat and Power
dW<sub>t</sub> Increment of standard Wiener process
T Filter
Gd Waste treatment fees
G<sub>t</sub> European growth option value
G<sup>A</sup>t American growth option value
I Investment cost of incineration power generation project
K Operation cost for waste incineration project
l The unit slag income
M The unit waste power generation in a single period
m The benchmark amount sold at the grid price of similar coal-fired power generation units
MSW Municipal Solid Waste
N(•) Standard normal cumulative distribution function
NPV Net Present Value
P Sunk cost invested in the expansion preparation period
P<sub>1</sub> Grid price of incineration power generation
P<sub>2</sub> Grid price of coal power generation
P<sub>3</sub> Unit price of high-temperature steam
P<sub>4</sub> Price of China Certified Emission Reduction

q tons of high-temperature steam per unit generated by waste incineration
Rc Carbon emission trading revenue
Re Electricity sales revenue
Rl Slag revenue
RO European real option value
RO<sup>A</sup> American real option value
ROA Real Option Approach
T<sub>n</sub>(•) Taylor expansion
T Latest expansion time
t<sub>0</sub> Beginning of expansion preparation period
t<sub>1</sub> Ending of expansion preparation period
Tf The unit waste treatment fee
V Operation income value
V* Optimal operation income value
WTE Waste-To-Energy
WTECHP Waste-To-Energy Combined Heat and Power
α Improvement index of energy utilization efficiency
β Expansion index of cost
ε Fixed error term
μ Stochastic drift of operation income
σ Standard deviation of operation income
τ Expansion timing
τ* Optimal expansion timing
φ(•) Bivariate normal cumulative distribution function
Ω Probability space
ω Expansion index of operating income

heating cost of MSW is lower and the heating profit is higher (He et al., 2018).

Owing to the successful nationwide promotion of waste sorting at the local and regional levels, energy utilization has been greatly enhanced (Q. Zhao et al., 2023). The water and salt content of municipal waste are significantly reduced (Hao et al., 2013), the water vapor, nitrogen oxide and hydrogen chloride in flue gas correspondingly decrease, and the furnace temperature increases to more than 2000 °F (1100 °C), which is conducive to supporting high-temperature and ultra-high pressure boilers, and the power generation efficiency can be greatly improved (Utami et al., 2020). As the combined heat and power (CHP) system mentioned in the WTE industry, the adjustment capacity while maintaining the maximum heat output and high thermal efficiency of CHP plants has been efficiently increased (Wu et al., 2019).

At present, WTE projects in China are divided into responsibilities by city basis (Ren et al., 2016). The implementation of the waste-to-energy combined heat and power (WTECHP) project can help cities to achieve dual carbon targets and social effects (Makarichi et al., 2018). The Guidelines for Carbon Reduction Calculation of Domestic Waste to Energy Power Generation and CHP Projects indicates that MSW incineration power generation and CHP projects have significant emission reduction benefits, belonging to high-quality China Certified Emission Reduction (CCER) (China Association for the Promotion of Industrial Development, 2022). Heat load elasticity can effectively help decrease the carbon emission and promote the optimized operation of the combined heat and power system (Zhu et al., 2021).

Besides environmental benefits, the WTECHP project also provides tremendous social benefits to cities (Fontaine and Rocher, 2023). To the best of our current knowledge, heat supply has radius requirements. Long distance heat supply will lead to high heat loss, so heat supply needs stable users. Generally, an effective waste treatment cycle can be formed for industrial users to support WTECHP projects for intelligent industrial parks that not only solve the problem of industrial waste treatment, but also provide stable power and heat for factories and residents (Ghadimi et al., 2016). A review based on heat and power generation systems indicates that it is economically and environmentally beneficial to invest in both small and large capacity power generation plants for combined heat and power production in the Nordic climatic conditions (Modi et al., 2017).

Therefore, based on the comprehensive evaluation of economic, environmental and social benefits, expanding the waste incineration power generation project into a waste-to-energy combined heat and power project is the priority for the long-term development of WTE industry. And this study fills the gap by investigating the optimal expansion time from waste incineration power projects to combined heat and power projects from cost and benefit analysis.

The present research is different from the relevant literature in at least two aspects. Firstly, traditional economic analysis of WTE industry in China focuses on NPV analysis, evaluating the project value through static calculation of cash flows over a certain period of time (Ogunjuyigbe et al., 2017; Eboh and Richards, 2019; H. Chen et al., 2022). In this paper, we apply Real Option Approach (ROA), which has the advantage of dynamic programming to capture uncertain factors in the decision-making process, to evaluate the project values and calculate optimal decision times to expand waste incineration power generation projects into WTECHP projects. This approach has recently been applied in WTE industry revealing feasibility and rationality (Agaton et al., 2020; Hu et al., 2022).

Secondly, this research is among the first empirical studies that makes expansion decisions for WTE projects from the perspective of life cycle management (Li et al., 2022a,b; T. Chen et al., 2023). This study, for the first time, regards WTECHP project as a continuation of the life cycle in waste incineration power generation project, rather than an energy project that requires independent decision-making. Simply put, it focus on the waste incineration power generation projects that have been completed and put into operation, in stages to help upgrade and optimize projects achieving higher efficiency and comprehensive income (Mustafa et al., 2022). The expansion decision on the platform

## Page 3

provided by waste incineration project is a multi-stage decision in WTE industry, leading the WTECHP project to a green comprehensive investment entity (Pan et al., 2021).  

Accordingly, this study provides decision making to expand waste incineration power generation projects into WTECHP projects from a growth option perspective. The project value under economic analysis is calculated under European growth option when the decision execution date has been determined. However, American growth option can smoothly achieve the optimal expansion time point (Barone-Adesi and Whaley, 1987). Thus, this study compared the different characteristics of European and American growth options in WTECHP projects, offering decision-makers and policymakers with insights and guidelines in expansion of WTECHP projects. Besides, this study introduces the carbon emission trading mechanism into the uncertainties under ROA, exploring the impact of the CCER carbon emission trading mechanism (Li et al., 2019; Geng et al., 2023). And the framework of this study is shown in Fig. 1.  

The remainder of the study is organized as follows: Section 2 focuses on the related literature review, and section 3 designs real option model under growth option perspective. A real world application is simulated in section 4, followed by a further discussion in section 5. Conclusions and several related policy implications are revealed in section 6.  

### 2. Literature review  

Energy transition refers to the abolition of original energy and the promotion of renewable energy (Batinge et al., 2019). There are currently two feasible paths for energy transition. One transition framework is to overturn existing energy mode and turns to more efficient and renewable mode. The other is to improve and upgrade existing energy modes combined with renewable energy, that is phased energy transition (Falcone et al., 2021; Z. Q. Zhao et al., 2023; Shen et al., 2023). The former is highly challenging and risky, whether based on the inherent public perception of sunk costs or from the perspective of resource utilization efficiency in government and material resources (Xu et al., 2023). However, the latter is more easily accepted by the public, as phased energy transition not only deepens the potential of existing resources, but also reduces the risk of energy changes (W. Chen et al., 2023). After all, even if the renovation fails, the energy system can still trace back to the initial stage. Waste-to-energy combined heat and power projects, as the research object of this paper, has typical characteristics of phased energy transition.  

Combined heat and power (CHP) refers to simultaneously generate electricity and useful heat from fuel combustion (Miao et al., 2022). In a separate power project some capacity must be discarded as waste heat, but some of these waste heat energy can be effectively put into use in a CHP project (Wang et al., 2015). As an important means of carbon neutrality and emission reduction, CHP is a crucial way to achieve highest exergy-economic and enviro-economic value (Shatar et al., 2022), and related decision-making of energy projects is usually driven by economic benefits in WTE industry.  

To quantitatively evaluate the efficiency and role of energy transition in energy management system, economic analysis is applied to evaluate energy transition process (Zhu et al., 2019). The economic benefits are reflected in the improvement of operation efficiency and the added value increment based on cost and benefit analysis in energy industry (Moosavi-Nezhad et al., 2022; Miao et al., 2022). On the premise of meeting the demand for electricity and heat, and minimizing the  

<center>Fig. 1. Framework of expansion decision making of WTECHP project based on ROA. </center>

## Page 4

overall fuel cost of power generation and heating units, scholars attempted to solve the practical optimization problem of cogeneration economic scheduling (Ginidi et al., 2021). Economic study analyzing the levelized cost of electricity provided criteria for multi-energy system (Bamisile et al., 2023), achieved total revenue and payback period for CHP projects (Yadegari et al., 2020; Azizi et al., 2023). In the decision-making process of the CHP projects, scholars believe that economic benefits cannot be obtained by sacrificing the environmental factors. Therefore, multi-objective optimization is applied in relevant literature to maximize output power and efficiency, and to minimize environmental impact and costs (Mei et al., 2022; Saeidi et al., 2022; Ren et al., 2021).

The expansion decision of a project refers to the multi-stage transition and upgradation of existing projects and is suitable for analyzing phased decisions from the perspective of life cycle assessment and management (Hatim et al., 2023; Hamidinasab et al., 2023). Life cycle assessment aims to tackle sustainability as environmental impacts are translated into cost integrated with financial cost in a life cycle costing approach (Miyamoto et al., 2022; Ilyas et al., 2021). And net present value (NPV) method usually combines environmental, economic and social factors for comprehensive analysis in life cycle assessment (Amoruso and Schuetze, 2022; Lopolito et al., 2022).

However, to solve the life cycle management in energy projects, traditional static NPV method might be misleading as it ignores the flexibility and uncertainties of decision making (Nunes et al., 2021). Real option approach (ROA), which fully takes into account uncertainties and risk, has gained widespread acceptance as an expansion decision-making tool advanced form NPV method and regards option value to reflect flexibility during decision making (Biancardi et al., 2021). The expansion decision making of WTECHP project is uncertain, irreversible and deferrable, which enables investors to wait for the appropriate investment triggers to select the optimal investment times under the real option theory as obtaining the optimal project value (Dixit and Pindyck, 1994).

For the existing waste incineration power generation projects to expand and upgrade to WTECHP projects, it is a typical growth option when considering managing projects as holding financial options, and such growth option approach is mostly used in large-scale construction or energy projects under a growth option perspective. With the help of real option approach, multistage development of large-scale construction or energy projects, such as expansion in flight equipment and service projects (Polat and Batta, 2021), highway expansion projects (Wang et al., 2023) and oil exploration projects (L. G. Wang et al., 2020), can obtain the project value and option investment timing with investment triggers.

The economic decision-making of CHP projects is often influenced by various uncertain factors, leading to qualitative changes in the decision-making results. Scholars have used different methods to capture uncertainties and reduce corresponding decision-making risks. Fang and Zhao (2020) established a dispatching model for power plants to participate in heating, and used risk seeker and risk aversion strategy to deal with uncertainty, so as to provide reasonable decision-making basis for dispatching operations more efficient. Uncertainty in electricity price, influencing cost and benefit analysis in CHP projects, was addressed by a robust approach with a stochastic framework modeling other uncertainties in the system (Lekvan et al., 2021). Besides, a multi-agent deep reinforcement learning approach was proposed to solve the complex decision-making problems with uncertainty (T. Y. Chen et al., 2022).

Another thorny issue in energy transition is how to evaluate environmental benefits, as the overall direction of energy transition is to pursue an efficient and green energy structure. Especially, the current energy transition has an impact on carbon emissions. China's carbon trading market is currently in its initial stage, with only power generation projects are included in the market (Zha et al., 2022). And reasonable planning of the carbon trading market and the transition of high-carbon power plants can effectively promote the low-carbon development (Wang et al., 2022). Energy projects under carbon emission trading mechanism are important research objects in ROA, especially WTECHP project as one of typical biomass CHP project with low-carbon operation.

ROA can not only quantitatively evaluate the impact of carbon trading mechanism, but reduce the investment risk through the introduction of the mechanism (Lin and Tan, 2021). As considering the flexibility and uncertainty in investment and operational stage, ROA explores the influence of carbon emission trading market on project investment (Li and Cao, 2022). And the uncertainty of carbon price has an important impact on the optimal investment opportunity of power producers under the carbon emission trading mechanism (L. Wang et al., 2020). With a real option model to support flexible investment decisions of waste power generation projects under carbon emission trading mechanism, the impact of open trading under Chinese certification and emission reduction mechanism in the carbon market on investment decisions of waste power generation projects is significant (Hu et al., 2022).

This study draws on the experience of predecessors through taking cost and benefit analysis as the standard to make decisions for WTECHP projects, and considers carbon emissions as an environmental factor in cost composition, reducing environmental pollution while pursuing economic benefits with the perspective of growth options from life cycle assessment and management. With the introduction of carbon emission trading mechanism, WTECHP projects are more pursuing the long-term goal of environmental protection and sustainable development. Regulators and participants in energy and carbon emission markets can benefit through wider appreciation of the benefits from real option approach (Cassimon et al., 2023).

3. Methodology

This paper studies a flexible expansion decision making for upgrading waste incineration power generation projects to waste-to-energy combined heat and power projects. The WTECHP project can be regarded as a completed waste incineration power generation project with growth options. In real applications, the execution time of expansion decisions is sometimes fixed at a certain time due to policy settings, and sometimes randomly carried out during the preparation period for maximizing benefits. This paper uses the European option model to analyze the former, as European options can only be exercised on the exercise date. Correspondingly, the American option model is applied to simulate the latter, as American options can be exercised at any time before the exercise date.

3.1. Element description

Let us assume that the investment cost of waste incineration power generation project is \(I\) and during the expansion preparation period \((t_0, t_1)\), decision makers can flexibly decide whether to expand to a WTECHP project or not.

The basis for judgment is determined by the cash flow analysis with uncertainties. Once decision makers decide to upgrade waste incineration power generation project to WTECHP project, during which the operation cost of WTECHP project will change from \(K\) to \((1 + \beta)K\). \(\beta K\) is the expansion cost from one waste incineration power generation project to corresponding WTECHP project, and also the execution price of the growth option. After the expansion, the operating income of the project also changed from \(V\) to \((1 + \alpha)\omega V\), where \(\omega\) is the expansion index of operating income generated by each unit of waste treatment from waste incineration power generation project to WTECHP project, \(\alpha\) is the improvement index of energy utilization efficiency after expansion, as the waste incineration power generation project can effectively improve the waste treatment capacity with the help of the waste sorting policy and technical advancement.

## Page 5

The operating income (V) of the waste incineration power generation project is mainly composed of waste treatment fees (Gd), electricity sales revenue (Re), carbon emission trading revenue (Rc) and slag revenue (Rl). To quantify the value of each component of operating income, we assume that the unit waste treatment fee is Tf and the slag income generated by the unit waste treatment amount is I yuan per ton. We also suppose that the unit waste power generation in a single period is M kWh, the unit incineration power generation output above m kWh will be sold at the grid price of similar coal-fired power generation units. The unit grid price of waste incineration power generation is \(P_1\), and the unit grid price of coal power generation is \(P_2\).

After expansion, the WTECHP project will generate an additional part of heat energy sales revenue (Rh). The output per unit of incineration power generation m kWh or more in the WTECHP project will be used to produce high-temperature steam for effective heating. Thus, we assume that the incineration power generation can generate q tons of high-temperature steam per unit, and the unit price of high-temperature steam is \(P_3\).

In terms of carbon emission reduction, we assume that compared with the carbon emissions generated by power generation of fossil fuel thermal power plants under the same conditions, waste incineration power generation can reduce carbon emissions \(c_1\) per kilowatt hour, high-temperature steam heating can reduce \(c_2\) carbon emissions, and the unit price of China Certified Emission Reduction (CCER) is \(P_4\).

Based on the above assumptions, the expansion index (ω) between the operating income of waste incineration power generation project is:

\[
\omega = \frac{V(Gd, Rl, Re, Rc, Rh)}{V(Gd, Rl, Re, Rc)} = \frac{Tf + l + mP_1 + (M - m)qP_3 + (mc_1 + (M - m)qc_2)P_4}{Tf + l + mP_1 + (M - m)P_2 + Mc_1P_4}
\]

(1)

Simply put, numerator of Eq. (1) indicates a component of the operating income of WTECHP project, which includes waste treatment fees, slag revenue, biomass electricity revenue, thermal energy revenue, and carbon emission reduction revenue (Hu and Chen, 2023). And the denominator is the corresponding income component of waste incineration power generation project, which are waste treatment fees, slag revenue, biomass power generation revenue, similar coal-fired power revenue, and carbon emission reduction revenue.

Also, we suppose that the operating income \(V_t\) of waste incineration power generation project conforms to geometric Brownian motion, that is, \(V\) satisfies the following stochastic differential equation (Oksendal, 2013):

\[
dV_t = \mu V_t dt + \sigma V_t dW_t
\]

(2)

Where \(\mu\) and \(\sigma\) are respectively the stochastic drift and standard deviation, \(dW_t\) is the increment of standard Wiener process, and \(t = 1, 2, \ldots\) is the time period. The stochastic process describes uncertainties contained in operation period that will influence the operating income of WTECHP project.

### 3.2. Option value with specific expansion time

Analyzing the expansion behavior of WTECHP projects from the perspective of growth options can fully consider optionality and flexibility in the life cycle management of projects. As investors managing related projects, just like holding European growth options, have the right but not the obligation to expand projects at time \(T\) while paying the sunk cost \(P\) in the end of expansion preparation period \((t_1)\), they buy the option at time \(t_1\) and pay the strike price \(P\) to have the right to expand projects at time \(T\) with payoff \(G_t\), with the cash flow under specific decisions shown in Fig. 2.

Simply put, during expansion preparation period \((t_0, t_1)\) investors obtain the opportunity to decide whether to expand or not through spending sunk cost \(P\). And during expansion decision period \((t_0, t_1)\) investors decide whether to expand or not at time \(T\), shown in Fig. 2. Thus, investors could consider expanding waste incineration power generation projects to WTECHP projects only if the decision would not lead to economic loss. Then how to measure the economic loss is solved through option value. The sunk cost paid in expansion preparation period brings investors right to make decision. And the expansion decision period allows investors to assess related market environment and make the final decision.

To solve option value, we assumed that \(V\) and \(K\) are the operating income and cost of the waste incineration power generation project, the profit of the growth option \((G_t)\) is:

\[
G_t = \max((1 + \alpha)\omega V_t - (1 + \beta)K : V_t - K)
\]

(3)

The situation is equivalent to investors holding a compound option, which is a European call option for growth options with execution time \((t_1)\). Therefore, under the premise of risk neutral probability measure \((\Omega)\) and filter \((t_0)\), there are:

\[
C_{t_0} = e^{-r(t_1 - t_0)} \mathbb{E} \left[ \max(G_{t_1} - P) | \mathcal{F}_{t_0} \right]
\]

(4)

Besides, when the total investment cost at time \(t_0\) of WTECHP project is \(I\), the real options held by investors \((RO)\) are:

\[
RO = -I + C_{t_0}
\]

(5)

Based on the European growth options \((G_t)\) and compound options \((C_{t_0})\) set out above, we can achieve the value of both options shown as following.

According to Biancardi et al. (2023), if the stochastic process \((V_t)\) satisfies geometric Brownian motion in the probability space \((\Omega, \mathcal{F}, (\mathcal{F}_t)_{t \geq 0}, \mathbb{P})\), that is \(dV_t = \mu V_t dt + \sigma V_t dW_t\), for growth option \(G_T = \max((1 + \alpha)\omega V_T - (1 + \beta)K : V_T - K)\), the expression for growth option is:

\[
G_t = (V_t - e^{-r(T-t_1)}K) + (\omega(1 + \alpha) - 1)[V_tN(\tilde{d}_t) - e^{-r(T-t_1)}\tilde{K}N(\tilde{d}_2)]
\]

(6)

where \(N(\bullet)\) is the standard normal cumulative distribution function, and

Fig. 2. Logic for European option values under cash flow analysis.

## Page 6

In order to calculate the optimal investment opportunity for WTECHP project, we use the iterative algorithm (Barone-Adesi and Whaley, 1987) to find the optimal expansion time. We divide expansion preparation and decision period into fixed time periods (i) to explore the optimal execution time i\* until the value between \(Q_1(v)\) and \(Q_2(v)\) is smaller than the fixed error term (ε), where we define

\[
Q_1(v) = (v - e^{-r(t_1 - t)}K + (\omega(1 + \alpha) - 1)(v - \bar{K})) \tag{13}
\]

\[
Q_2(v) = G_{t_1}(v) + \frac{(\omega - 1)v}{q} [1 - \varphi(d(v))] \tag{14}
\]

On the one hand, by comparing the execution times between European options and American options, we verify the rationality and feasibility of expansion time set under European options, thereby helping investors or decision-makers optimize project management. On the other hand, by calculating the option value that takes into account uncertainty, we obtain the project value more accurately, helping investors make decisions and analyze economic returns. Besides, after comparing project value under ROA and traditional NPV method in real world application, we directly indicate the advantages of ROA under a growth option perspective.

4. Real world application of the proposed method

In this section, a municipal waste incineration power generation project in Shandong in China, has been selected as a case study for real world application. This power generation project has been put into operation in 2020, and new function of heating has been unlocked in March 2023. It planned to realize the expansion decision of WTECHP project, with an expansion preparation period \((t_0, t_1)\) of 3 years and an expansion decision period \((t_1, T)\) of 27 years for CHP. We desire to reveal whether the preparation period is rational and feasible, and try to achieve the optimal expansion time and economic value with uncertainty.

4.1. Parameter setting

Table 1 shows the relevant parameter settings for the expansion project of WTECHP project in Shandong, China. Based on the corresponding parameters settings in Table 1, we can calculate the project value of the WTECHP project under expansion decision in Shandong, so as to obtain the optimal expansion timing.

4.2. Empirical result analysis

4.2.1. Analysis of the value of real options

According to the parameters set above, this section obtains the related option values of the WTECHP project in Shandong, China, through Matlab2023a software as shown in Table 2. Under the background that the expansion preparation period \((t_0, t_1)\) is 3 years, we obtain the project values of European related options and compare the project values of American related options of WTECHP project where the optimal time for expansion investment is uncertain.

As shown in Table 2, when the expected investment timing for expansion preparation under European options is 3 years, the corresponding values of growth options, compound options, and real options values are 20.922, 14.502, and 16.625 million yuan, respectively. Since the essence of the growth option is the difference between the project income and the investment cost, and the essence of the compound option is the present value of the difference between the growth option and the sunk cost in the expansion preparation period, the real option is the present value of the difference between the compound option and the investment cost. European corresponding option has the result that growth option value is smaller than compound option value, which is smaller than real option value. Accordingly, the expansion project value is the real option value after excluding the sunk cost during the

---

### 4.1. Parameter setting

#### 4.1.1. Parameter setting

\[
\begin{align*}
Q_1(v) &= (v - e^{-r(t_1 - t)}K + (\omega(1 + \alpha) - 1)(v - \bar{K})) \tag{13} \\
Q_2(v) &= G_{t_1}(v) + \frac{(\omega - 1)v}{q} [1 - \varphi(d(v))] \tag{14}
\end{align*}
\]

#### 4.1.2. Empirical result analysis

#### 4.1.2.1. Analysis of the value of real options

According to the parameters set above, this section obtains the related option values of the WTECHP project in Shandong, China, through Matlab2023a software as shown in Table 2. Under the background that the expansion preparation period \((t_0, t_1)\) is 3 years, we obtain the project values of European related options and compare the project values of American related options of WTECHP project where the optimal time for expansion investment is uncertain.

As shown in Table 2, when the expected investment timing for expansion preparation under European options is 3 years, the corresponding values of growth options, compound options, and real options values are 20.922, 14.502, and 16.625 million yuan, respectively. Since the essence of the growth option is the difference between the project income and the investment cost, and the essence of the compound option is the present value of the difference between the growth option and the sunk cost in the expansion preparation period, the real option is the present value of the difference between the compound option and the investment cost. European corresponding option has the result that growth option value is smaller than compound option value, which is smaller than real option value. Accordingly, the expansion project value is the real option value after excluding the sunk cost during the

## Page 7

Table 1

Parameter settings related to waste-to-energy combined Heat and Power (WTECHP) project.

| Parameters                  | Symbol | Unit | Value | Source and references                                                                 |
|-----------------------------|--------|------|-------|-----------------------------------------------------------------------------------------|
| Drift rate                 | μ     | %    | 5.71  | Calculated by Matlab2023a software based on the operating income related to Wind database |
| Volatility rate             | σ     | %    | 3.61  |                                                                                         |
| Operating income            | \(V_t\) | Million yuan | 1485.98 | Discounted by operating income based on Wind database |
| Discount rate              | \(r\) | %    | 7.5   | Based on the research of (Biancardi et al., 2021) |
| Investment cost of power project | \(K\) | Billion yuan | 380 | Data from Shandong Provincial Energy Bureau (2023) |
| Preparation cost of CHP project | \(P\) | Million yuan | 76 |                                                                                         |
| Investment cost of CHP project | \(I\) | Million yuan | 936 | According to the data provided by Weifang Evening News (2023) |
| Cost expansion coefficient | \(\beta\) | % | 24.63 |                                                                                         |
| efficiency improvement coefficient | \(\alpha\) | % | 45 |                                                                                         |
| Waste power generation per unit | \(M\) | kWh/ton | 400 |                                                                                         |
| similar coal-fired power price | \(m\) | kWh/ton | 280 | Implementation Plan for Improving the Construction and Operation of Biomass Power Generation Projects (NDRC Energy [2020] No. 1421) |
| Incineration power price | \(P_1\) | Yuan/kWh | 0.65 |                                                                                         |
| Coal power grid electricity price | \(P_2\) | Yuan/kWh | 0.3949 | Notice of the National Development and Reform Commission on Further Deepening the market-oriented reform of coal-fired power generation grid electricity prices (FGJG [2021] No. 1439) |
| High-temperature steam price | \(P_3\) | Yuan/ton | 349 | Notice on Issuing the Jinan Industrial Steam Price Pricing and Management Measures (Ji Fa Gai Ji [2022] No. 30) |
| CCER                      | \(P_4\) | Yuan/ton | 57.15 | Released by Fudan University Sustainable Development Research Center (2023) |
| Incineration CO2 emission reduction | \(C_1\) | Tons of CO2 emissions/ per ton of waste | 182 | Scoured from the National Bureau of Statistics Standards, Refinery Energy Consumption Calculation Methods, and China Energy Statistical Yearbook 2022 |
| Heating CO2 emission reduction | \(C_2\) | Tons of CO2 emissions/ per ton of heating | 142 |                                                                                         |
| Steam volume per unit of Incineration | \(q\) | tons of heating/ per ton of waste | 1.28 |                                                                                         |
| Waste treatment fee per unit | \(Tf\) | Yuan/ton | 45 | Weifang Municipal Bureau of Justice (2022) |
| Slag treatment fee per unit | \(l\) | Yuan/ton | 140 | China Government Procurement Network (2022) |
| Expansion index | \(\omega\) | % | 1.0125 | Calculated by the above parameter settings |

investment preparation period and the investment cost of the expansion project. And the empirical results reveal that American real option is overvalued, compared with European real option. When the type, maturity, direction, strike price, and market interest rate of the underlying asset of the option are completely consistent, the price of American real option is higher than that of European option. The reason is that American real option has an uncertain exercise time, allowing option holders to exercise more flexibly (Narsoo et al., 2023; Biancardi et al., 2023; Salvador et al., 2021).

For the expansion decision of WTECHP project, another issue worthy of attention is whether the expansion decision period is reasonable, that is, when is the optimal investment opportunity for the expansion project. Due to the fact that the holder of American real options can propose to exercise the investment on or before the execution date, unlike European options which can only be exercised on the execution date, American options give the option holder the added value of flexible execution date. In order to obtain the optimal expansion time of this WTECHP project, the corresponding European real option value of this project was upgraded to American real option value.

Table 2

Real option values related to waste-to-energy combined Heat and Power (WTECHP) project.

| Option type | Option value (Million yuan) |
|-------------|-------------------------------|
| European options | Growth option (\(G_{b_0}\)) 20.922 |
|             | Compound option (\(C_{b_0}\)) 16.625 |
|             | Real option (\(RO_{b_0}\)) 14.502 |
| American options | Growth option (\(G_{t_1}\)) 21.275 (+ 0.353) |
|             | Compound option (\(C_{t_1}\)) 16.978 (+ 2.476) |
|             | Real option (\(RO_{t_1}\)) 14.855 (+ 0.353) |

Because of the right to expand projects in advance, the value of American options held by the option holder will be higher than the corresponding European option value. As shown in Table 2, the American growth, compound and real option values of the WTECHP project are 21.275, 16.978 and 14.855 million yuan respectively. The portion of American options that is higher than European options is the added value of flexible investment, which increases by 0.353 million yuan for growth option, 2.476 million yuan for compound option, and 0.353 million yuan for real option. Due to the fact that the real option satisfies Eq. (5), the value of the real option is directly related to the value of the growth option. It is not accidental that the additional value of flexible investment exercise is 0.353 million yuan.

4.2.2. Analysis of optimal expansion time

In this section, we use Matlab2023a software to find the optimal expansion time of this WTECHP project under the iterative algorithm proposed by Barone-Adesi and Whaley based on the above relevant parameters of the WTECHP project. We divide the expansion preparation and decision period \((t_0, T)\) into limited, small, and fixed time periods from 100 to 3000, and set the fixed error \((\epsilon)\) terms to 0.001, 0.01, 0.1, and 1, respectively. As shown in Fig. 3, the optimal execution time is infinitely close to 3.28, 3.09, 3.03, and 3.01 years, indicating that when this waste incineration power generation project has been put into operation in 2020, 2023 is the optimal time to expand to WTECHP. This result is similar to the investment preparation period of 3 years set in the European option of the WTECHP expansion project, indicating that once the expansion preparation period ends, the project can proceed with expansion immediately.

## Page 8

optimal expansion timing has advanced and option value increases.

Based on a real word case in multi-stage infrastructure investment project, introducing deferment options increase project value, but the marginal benefit of increasing deferment time diminishes (Huang and Lin, 2023). We adjust the expansion preparation period and expansion decision period to testify the implications in previous studies. Shown in Fig. 4 (a), as expansion preparation period (t₁) increases from 0 to 3 which is set in case, the real option value decreases accordingly without increasing marginal loss. Because the longer the preparation period for expansion is, the more it will squeeze into the length of the expansion decision-making period, and the length of expansion preparation period is not sufficient to reflect significantly growing marginal loss. On the contrary, the longer the decision period for expansion is, the longer the period for investors to choose whether to invest or not is, shown in Fig. 4 (b). The implication that marginal benefit of increasing expansion decision period diminishes indicates that though waiting for decision leads to positive project value, the effect gradually decreases. In real application, investors should wait reasonably based on the investment triggers under ROA and make effective expansion when investment triggers firstly. In a broader context, The cost and benefit analysis indicates that flexible energy mode would decrease the marginal abatement cost and lead to a higher benefit (Dong et al., 2023).

5.2. Discussion on the properties of expansion index

Energy expansion is crucial part in energy system as the flexibilization of demand or an increase of storage capacities to guarantee energy security and mitigate markets change (Sander et al., 2023). As an index to measure the scale of energy expansion, the expansion index has a direct impact on the cost and benefit. Further observation of the growth option income expression in Eq. (3) shows that, compared with the value of the power generation project before expansion, the value of the WTECHP project after expansion is proportional to the revenue and cost, and the proportional coefficient of revenue and cost are \((1 + \alpha) \omega\) and \((1 + \beta)\) respectively. When \((1 + \alpha) \omega = 1 + \beta\), expansion of benefits and costs is linear, but in real world application, most of them are nonlinear, that is \((1 + \alpha) \omega \neq 1 + \beta\) (Rust et al., 2002). Using the relevant parameter settings of the WTECHP expansion project described above, this section compares the different option values and optimal investment opportunities when the expansion coefficient is linear or nonlinear.

When \((1 + \alpha) \omega < 1 + \beta\), the expansion degree of cost is greater than the expansion degree of income after expansion decision, squeezing the profit space of WTECHP expansion projects. As indicated in Table 3, when the expansion coefficient is non-linear and the cost expansion is more intense, the growth, compound and real option values of the WTECHP project are negative, respectively \(-14.207\) million yuan, \(-11.344\) million yuan and \(-11.334\) million yuan. The negative value of project options indicates that rational decision-makers should abandon their investment project expansion decisions (Hu and Chen, 2023).

Fig. 3. Optimal Execution Time of American Expansion Options under Different tolerance.

Fig. 4. Optimal Execution Time of American Expansion Options under Different tolerance.

## Page 9

Table 3
Real option value related to WTECHP project under different expansion coefficient properties.

| Expansion coefficient properties | American options | Option value (million yuan) | Optimal expansion timing (yrs) |
|----------------------------------|------------------|-------------------------------|-------------------------------|
| (1 + α)ω < 1 + β                | Growth option (C₁) | - 14.207                    | Abandon investment            |
|                              | Compound option (C₁) | - 11.344                    |                               |
|                              | Real option (RO₁) | - 11.334                    |                               |
| (1 + α)ω = 1 + β                | Growth option (C₁) | 18.513                       | 3.55                         |
|                              | Compound option (C₁) | 14.466                       |                               |
|                              | Real option (RO₁) | 14.175                       |                               |
| (1 + α)ω > 1 + β                | Growth option (C₁) | 21.275                       | 3.09                         |
|                              | Compound option (C₁) | 16.978                       |                               |
|                              | Real option (RO₁) | 14.855                       |                               |

As (1 + α)ω = 1 + β, the degree of cost expansion is the same as the degree of revenue expansion after expansion decision, where \(\bar{K} = K\). This reveals that the expansion coefficient is linear. At this time, the growth, compound and real option values of the WTECHP project are 18.513, 14.466 and 14.175 million yuan respectively, and the optimal investment opportunity is 3.55 years when the fixed error term is 0.01. Error term is so important under linear optimization models that limited flexibility can lead to erroneous capacity investments (Ouwkerkerk et al., 2022).

For (1 + α)ω > 1 + β, expansion projects often come with economies of scale, resulting in a much greater degree of revenue expansion than cost expansion (Xia et al., 2018). As shown in Table 3, the real options of the WTECHP project were 21.275 million yuan, 16.978 million yuan and 14.855 million yuan respectively, and the optimal execution time was 3.09 years.

Obviously, in the case with non-linear expansion coefficients, the expansion of revenue under scale effects is greater than the expansion of costs. Therefore, the option value under non-linear expansion coefficients is greater than that under linear expansion coefficients, and the optimal investment timing is correspondingly reduced. Thus, whether there is a non-linear expansion coefficient after the expansion project decision is an important factor in determining whether to execute the investment. It is easy to understand that ignoring the absolute values of costs and benefits before and after expansion, the expansion index of benefits greater than the expansion index of cost, helps to achieve rapid improvement in economic benefits.

5.3. Sensitivity analysis

This section conducts sensitivity analysis to study how the expansion index changes when the unit price assumption of the main income component changes under the carbon emission trading mechanism, thus affecting the project value of the growth option. As shown in Fig. 5(a) and (b), the unit grid price of waste incineration power generation, the unit grid price of coal power generation, and the unit price of high-temperature steam have slight impacts on the expansion index, while the carbon price has a significant impact on the expansion index.

Fig. 5(c) reveals the impact of expansion index (1 + ω) on the value of WTECHP project. When the expansion index (ω) increases by 0.02 from 0 to 0.2, the value of WTECHP project also increases, from 14.7078 million yuan to 17.6519 million yuan, with an average increase of 0.0163 million yuan. This indicates that the expansion index has a certain role in promoting the investment in WTECHP expansion projects. As shown in Fig. 5, the unit price of each part of the income component transmits the impact to the value of the WTECHP project through the expansion index, thus obtaining that the coal power generation grid price has a significant negative effect on the project value, while the CCER price has a significant positive effect on the project value even though the positive effect diminishes (Hu and Chen, 2023). Therefore, the increase in the price of CCER price can help promote the implementation of expansion projects, encourage decision-makers to obtain stable and high returns, and ensure considerable project value.

6. Conclusions and policy implications

Although energy management increasingly focuses on environmental and social benefits, most investors still pay more attention to economic benefits when making management decisions, and it is understandable to pursue maximum benefits. However, seeking a balance between environment and society is a long-term issue in the development of energy projects, and industry experts are increasingly paying attention to environmental benefits factors to achieve sustainable development through energy transition.

This paper establishes an investment decision model for the expansion of waste incineration power generation projects into WTECHP projects under growth option perspective, and then obtains the real option value of related projects and the optimal expansion timing and triggers to help decision-makers flexibly choose and solve the investment decision-making for the expansion. The project itself has the nature of green energy, and combined with an economic, social, and environmental perspective, the project converts carbon emission mechanism into economic benefits, and allows investors to make

Fig. 5. The impact of different income component prices on the expansion index.

## Page 10

waiting decisions during the decision-making process, thus taking into account uncertainty and flexibility in project value.

As we consider that in real world application, because of some institutional or technical reasons, some waste incineration power generation projects expand to WTECHP projects at a certain timing. Under European option perspective, we obtain the project value and testify whether the certain timing is reasonable or not. On the other hand, when the project has no requirements for execution time, we determine the optimal execution time based on the principle of maximizing benefits under American option perspective.

Our paper has the following policy implications. Establishing a stable carbon emission trading market helps to complement energy transition. The establishment of a carbon trading mechanism will promote more transition of traditional power projects to biomass power and heat generation projects, and provide sufficient platform resources to prepare for the expansion of WTECHP projects. Thus establishing a complete and effective energy transition system helps China achieve carbon reduction and carbon neutrality goals as planned.

In addition, although the transition of waste incineration power generation projects is imminent, relevant departments still need to provide investors with a certain investment preparation period and decision period, to alleviate the investment risks brought to investors by the uncertain social and economic environment (Ersen et al., 2018). Delaying investment is not a waste of resources, but a form of transforming investment risks into flexible investments. Moreover, relevant departments should appropriately relax the expansion timing for energy projects, allowing investors to independently choose the optimal investment timing within a certain range. Otherwise, investors need to sacrifice a portion of their economic benefits in exchange for expanding at a specific time.

Although the proposed decision making model under growth option perspective is reliable and robust, there are some limitations and should be study in further research. First, the model only considers the uncertainty of profit forecast. Hence, multiple uncertainties are ignored during the process leading to inaccuracy. Other stochastic elements, such as price of carbon and investment costs, will be applied in further study. Second, the decision making for waste incineration power projects is not limited to expansion. The process can also be studied as switch options where projects change scale and endure energy transitions (Li et al., 2022a,b; Nadarajah and Secomandi, 2023). Third, the real option approach relies highly on the prediction of parameters in the model, thus the project value and optimal investment timing are greatly influenced by the parameters. However, we did not take uncertainty and fuzziness of the parameters from social and environmental areas into consideration. Further studies are intended to resolve these restrictions and provide additional insight to evaluate energy transitions in waste industry.

**CRediT authorship contribution statement**

Yuqun Dong: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Project administration, Software, Validation, Visualization, Writing – original draft. Yaming Zhuang: Funding acquisition, Resources, Supervision, Writing – review & editing.

**Declaration of competing interest**

The authors declare the following financial interests/personal relationships which may be considered as potential competing interests: Yaming Zhuang reports financial support was provided by Emergency Management Project of China Natural Science Foundation. Yaming Zhuang reports financial support was provided by General Programs of Humanities and Social Sciences of the Ministry of Education. Yaming Zhuang reports financial support was provided by National Natural Science Foundation of China. Yaming Zhuang reports a relationship with National Natural Science Foundation of China that includes: funding grants. Supported by the Emergency Management Project of China Natural Science Foundation ‘Research on Policy Innovation of Financial Support for Rural Revitalization’ (72141019). Supported by the General Programs of Humanities and Social Sciences of the Ministry of Education ‘Modeling and simulation of systemic risk contagion between banks and enterprises under multiple correlation networks’ (21YJA630128). Aid person: Yaming Zhuang.

**Data availability**

Data will be made available on request.

**Acknowledgements**

This paper was supported by the Emergency Management Project of China Natural Science Foundation ‘Research on Policy Innovation of Financial Support for Rural Revitalization’ [72141019, 2022.01–2022.12]; General Programs of Humanities and Social Sciences of the Ministry of Education ‘Modeling and simulation of systemic risk contagion between banks and enterprises under multiple correlation networks’ [21YJA630128, 2021.8–2024.09].

**References**

Agaton, C.B., Guno, C.S., Villanueva, R.O., 2020. Economic analysis of waste-to-energy investment in the Philippines: a real options approach. Appl. Energy 275, 115265. https://doi.org/10.1016/j.aperenergy.2020.115265.

Akbarian, A., Andooz, A., Kowsari, E., Ramakrishana, S., Asgari, S., Cheshmeh, Z.A., 2022. Challenges and opportunities of lignocellulosic biomass gasification in the path of circular bioeconomy. Bioresour. Technol. 362, 127774 https://doi.org/10.1016/j.biortech.2022.127774.

Amoruso, F.M., Schuetz, T., 2022. Life cycle assessment and costing of carbon neutral hybrid-timber building renovation systems: three applications in the Republic of Korea. Build. Environ. 222, 109395 https://doi.org/10.1016/j.buildenv.2022.109395.

Azizi, S., Shakibi, H., Shokri, A., Chitsaz, A., Yari, M., 2023. Multi-aspect analysis and RSM-based optimization of a novel dual-source electricity and cooling cogeneration system. Appl. Energy 332, 120487. https://doi.org/10.1016/j.apenergy.2022.120487.

Bamisile, O., Cai, D.S., Adedeji, M., Dagbasi, M., Li, J., Hu, Y.H., Huang, Q., 2023. Thermo-enviro-exergoeconomic analysis and multi-objective optimization of a novel geothermal-solar-wind micro-multi-energy system for cleaner energy production. Process Saf. Environ. Protect. 170, 157–175. https://doi.org/10.1016/j.psep.2022.11.068.

Barone-Adesi, G., Whaley, R.E., 1987. Efficient analytic approximation of American option values. J. Finance 42 (2), 301–320. https://doi.org/10.1111/j.1540-6261.1987.tb02569.x.

Batinge, B., Musango, J.K., Brent, A.C., 2019. Sustainable energy transition framework for unmet electricity markets. Energy Pol. 129, 1090–1099. https://doi.org/10.1016/j.enpol.2019.03.016.

Biancardi, M., Bari, D.A., Villani, G., 2021. R&D investment decision on smart cities: energy sustainability and opportunity. Chaos, Solit. Fractals 153 (part 2), 111554. https://doi.org/10.1016/j.chaos.2021.111554.

Biancardi, M., Bufalo, M., Bari, D.A., Villani, G., 2023. Flexibility to switch project size: a real option application for photovoltaic investment valuation. Commun. Nonlinear Sci. 116, 106869 https://doi.org/10.1016/j.cnsns.2022.106869.

Bufalo, M., Orlando, G., 2022. An improved Barone-Adesi Whaley formula for turbulent markets. Comput. Appl. Math. 406, 113993 https://doi.org/10.1016/j.cam.2021.113993.

Cassimon, D., Engelen, P.J., Peters, L., Prowse, M., 2023. Valuing investments in the global carbon market mechanism as compound real options: lessons from the clean development mechanism. Sustain. Dev. https://doi.org/10.1002/sd.2595.

Chen, H., Li, J., Liu, J., Li, T.Y., Xu, G., Liu, W.Y., 2022. Thermodynamic and economic evaluation of a novel waste-to-energy design incorporating anaerobic digestion and incineration. Energy Convers. Manag. 252, 115083 https://doi.org/10.1016/j.enconman.2021.115083.

Chen, T.Y., Bu, S.R., Liu, X., Kang, J.K., Yu, F.R., Han, Z., 2022. Peer-to-Peer energy trading and energy conversion in interconnected multi-energy microgrids using multi-agent deep reinforcement learning. IEEE Trans. Smart Grid 13 (1), 715–727. https://doi.org/10.1109/TSG.2021.3124465.

Chen, T., Arshad, I., Iqbal, W., 2023. Assessing the supply chain management of waste-to-energy on green circular economy in China: an empirical study. Environ. Sci. Pollut. Res. https://doi.org/10.1007/s11356-023-29352-5.

Chen, W., Zou, W., Zhong, K., Aliyeva, A., 2023. Machine learning assessment under the development of green technology innovation: a perspective of energy transition. Renew. Energy 214, 65–73. https://doi.org/10.1016/j.renene.2023.05.108.

China Association for the Promotion of Industrial Development, 2022. Guidelines for Carbon Reduction Calculation of Domestic Waste Incineration and Cogeneration

## Page 11

Project (Draft for Soliciting Opinions). Beijing, China. http://www.ttbz.org.cn/up load/file/20220303/6378191601924850492867984.pdf (in Chinese).China Government Procurement Network, 2022. Public Bidding -2022-ZS2201Announcement of Winning Candidates for Slag Sales in Waste Incineration Power Plants. http://www.ccgp.gov.cn/cggg/dfgg/zbgg/202207/t20220713_18256327.htm.Dixit, A.K., Pindyck, R.S., 1994. Investment under Uncertainty. Princeton University Press, New Jersey. https://doi.org/10.2307/1909571.Dong, J., Cai, B., Zhang, S., Wang, J., Yue, H., Wang, C., Mao, X., Cong, J., Guo, F., 2023. Closing the gap between carbon neutrality targets and action: technology solutions for China's key energy-intensive sectors. Environ. Sci. Technol. 57 (11), 4396-4405. https://doi.org/10.1021/acs.est.2c08171.Driouchi, T., Chen, M., Lyu, Z., Bennett, D.J., So, R.H.Y., 2021. Ambiguity, managerial ability, and growth options. Br. J. Manag. 33 (3), 1323-1345. https://doi.org/10.1111/1467-8551.12534.Eboh, F.C., Richards, T.E., 2019. Economic evaluation of improvements in a waste-to-energy combined heat and power plant. Waste Manage. (Tucson, Ariz.) 100, 75-83. https://doi.org/10.1016/j.wasman.2019.09.008.Ersen, Y.H., Tas, O., Kahraman, C., 2018. Intuitionistic fuzzy real-options theory and its application to solar energy investment projects. Inz. Ekon. 29 (2), 140-150. https://doi.org/10.5755/j01.ee.29.2.19206.Falcone, P.M., Imbert, E., Sica, E., Morane, P., 2021. Towards a bioenergy transition in Italy? Exploring regional stakeholder perspectives towards the Gela and Porto Marghera biorefineries. Energy Environ. Sci. 80, 102238 https://doi.org/10.1016/j.erss.2021.102238.Fang, Y.C., Zhao, S.Q., 2020. Risk-constrained optimal scheduling with combining heat and power for concentrating solar power plants. Sol. Energy 208, 937-948. https://doi.org/10.1016/j.solener.2020.08.043.Fernandez-Gonzalez, R., Perez-Vas, R., Puime-Guillen, F., 2022. Small companies facing the mobility policy in Spain: is it profitable to remain in the market? Transport Pol. 128, 113-120. https://doi.org/10.1016/j.tranpol.2022.09.021.Fontaine, A., Rocher, L., 2023. Cities looking for waste heat: the dilemmas of energy and industry nexuses in French metropolitan areas. Urban Stud. 0 (0) https://doi.org/10.1177/00420980231183263.Fudan University Sustainable Development Research Center, 2023. Release of Fudan Carbon Price Index in March 2023. https://rcsd.fudan.edu.cn/info/1103/1352.htm.Geng, L., Hu, J., Shen, W., 2023. The impact of carbon finance on energy consumption structure: evidence from China. Environ. Sci. Pollut. Res. 30, 30107-30121. https://doi.org/10.1007/s11356-022-24303-y.Ghadimi, P., Kara, S., Kornfeld, B., 2016. The optimal selection of on-site CHP systems through integrated sizing and operational strategy. Appl. Energy 126, 38-46. https://doi.org/10.1016/j.apenergy.2014.03.085.Ginidi, A., Elsayed, A., Shaheen, A., Elattar, E., El-Sehiemy, R., 2021. An innovative hybrid heap-based and jellyfish search algorithm for combined heat and power economic dispatch in electrical grids. Mathesis 9 (17), 2053. https://doi.org/10.3390/math9172053.Hamidinasab, B., Javadikia, H., Hosseini-Fashami, F., Kouchaki-Penchah, H., Nabavipelesaraei, A., 2023. Illuminating sustainability: a comprehensive review of the environmental life cycle and exergetic impacts of solar systems on the agri-food sector. Sol. Energy 262, 111830. https://doi.org/10.1016/j.solener.2023.111830.Hao, Y.Q., Yu, H.J., Zhou, B.Y., Wang, Q., 2013. Analyze on actuality, problem and countermeasure of solid waste characteristic identification. Environ. Pollut. Control 35, 106-110. https://doi.org/10.3969/j.issn.1001-3865.2013.01.023.Hatim, M., Majidian, M., Tahmasebi, M., Nabavi-Pelesaraei, A., 2023. Life cycle assessment, life cycle cost, and exergoeconomic analysis of different tillage systems in safflower production by micronutrients. Soil Till. Res. 233, 105795 https://doi.org/10.1016/j.still.2023.105795.He, J.X., Liu, Y., Lin, B.Q., 2018. Should China support the development of biomass power generation? Energy 163, 416-425. https://doi.org/10.1016/j.energy.2018.08.136.Hu, J.F., Chen, H.Y., 2023. Flexible investment decision of waste-to-energy projects under carbon trading mechanism. Chin. J. Manage. Sci. 1-12 https://doi.org/10.16381/j.cnki.issn1003-207x.2022.2029.Hu, J., Chen, H., Zhou, P., Guo, P., 2022. Optimal subsidy level for waste-to-energy investment considering flexibility and uncertainty. Energy Econ. 108, 105894 https://doi.org/10.1016/j.eneco.2022.105894.Huang, Y.L., Lin, T.C., 2023. Compound deferrable options for the valuation of multi-stage infrastructure investment projects. Construct. Manag. Econ. 41 (8), 670-686. https://doi.org/10.1080/01446193.2023.2190993.Ilyas, M., Kassa, F.M., Darun, M.R., 2021. Life cycle cost analysis of wastewater treatment: a systematic review of literature. J. Clean. Prod. 310, 127549 https://doi.org/10.1016/j.jclepro.2021.127549.Jin, T., 2022. The effectiveness of combined heat and power (CHP) plant for carbon mitigation: evidence from 47 countries using CHP plants. Sustain. Energ. Techn. 50, 101809 https://doi.org/10.1016/j.seta.2021.101809.Ledon, Y.C., Gonzalez, P., Concha, S., Zaror, C.A., Arteaga-Perez, L.E., 2016. Exergoeconomic valuation of a waste-based integrated combined cycle (WICC) for heat and power production. Energy 114 (1), 239-252. https://doi.org/10.1016/j.energy.2016.07.165.Lekvan, A.A., Habibifar, R., Moradi, M., Khoshjahan, M., Nohavan, S., Jermsittiparsert, K., 2021. Robust optimization of renewable-based multi-energy micro-grid integrated with flexible energy conversion and storage devices. Sustain. Cities Soc. 64, 102532 https://doi.org/10.1016/j.scs.2020.102532.Li, C., Yuan, X.Z., Sun, Z.Y., Suvarna, M., Hu, X., Wang, X.N., Ok, Y.S., 2022a. Pyrolysis of waste surgical masks into liquid fuel and its life-cycle assessment. Bioresour. Technol. 346, 126582 https://doi.org/10.1016/j.biortech.2021.126582.  

Li, K., Qi, S.Z., Shi, X.P., 2022b. The COVID-19 pandemic and energy transitions: evidence from low-carbon power generation in China. J. Clean. Prod. 368, 132994 https://doi.org/10.1016/j.jclepro.2022.132994.Li, L.X., Li, Y.N., Chang, C.T., 2019. How will the Chinese Certified Emission Reduction scheme save cost for the national carbon trading system? J. Environ. Manag. 244, 99-109. https://doi.org/10.1016/j.jenvman.201

## Page 12

Y. Dong and Y. Zhuang

