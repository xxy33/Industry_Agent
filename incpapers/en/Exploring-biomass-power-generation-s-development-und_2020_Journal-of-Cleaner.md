## Page 1

Exploring biomass power generation's development under encouraged policies in China

Dunnan Liu a, Mingguang Liu a, b, Bowen Xiao b, Xiaodan Guo c, Dongxiao Niu a, Guangyu Qin a, Heping Jia a

a Beijing Key Laboratory of New-Energy and Low-Carbon Development (North China Electric Power University), Changping District, Beijing, 102206, China
b School of Economics and Management, Beihang University, Xueyuan Road, Haidian District, Beijing, 100191, China
c School of Environment & Natural Resources, Renmin University of China, Zhongguancun Road Haidian District, Beijing, 100872, China

ARTICLE INFO

Article history:
Received 16 September 2019
Received in revised form
9 February 2020
Accepted 26 February 2020
Available online 2 March 2020

Handling editor: Giorgio Besagni

Keywords:
Straw incineration power generation
Waste incineration power generation
Emission trading scheme
Investment subsidy
System dynamics

ABSTRACT

Biomass power generation is a resource-friendly, environment-friendly industry that requires policy support. Our contribution lies in that we proposed a system dynamics model to analysis the development of biomass power generation under emission trading scheme and investment subsidy in China. To our best knowledge, there is no research about this issue by system dynamics now. We found that (1) Due to the resource limitation, the trends of installed capacity of straw and waste incineration power generation in all scenarios are characterized by an "S" shape. (2) In the early stages of development, when two policies are issued simultaneously, they can reinforce each other. As time goes by, when biomass power generation is basically mature, two kinds of policies will weaken each other. (3) The change of investment subsidy has a greater impact than the change of emission trading price. In addition, waste and straw power generations are more sensitive to an increased subsidy than to a decreased subsidy. Waste power is more sensitive to an increased permit price, while straw power is more sensitive to a decreased permit price. The results and policy implications in this paper can help Chinese government to establish policy schemes for developing biomass power generation.

© 2020 Elsevier Ltd. All rights reserved.

1. Introduction

As the global air pollution and the greenhouse effect caused by fossil energy becomes more and more serious, biomass, as a clean energy with wide source of raw materials, low pollution and strong reproducibility, has attracted people's attention (Hiloidhari et al., 2019). In recent years, Biomass energy is of great importance fighting against global climate change and ecological environment pollution (Stougie et al., 2018; Breeze, 2019). As the fourth largest energy source, it has become an important force in the energy transformation around the world (Martinez-Guido et al., 2019).

Biomass power generation originated from the oil crisis in the 1970s and has developed rapidly in many European and American countries since 1990. International Energy Agency pointed out that biomass power generation will account for 15% of the electricity supply in industrial countries by 2020. It is normally acknowledged that biomass power generation mainly includes agricultural and forestry biomass, waste incineration and biogas power generation.

Biomass power generation started late in China, resulting in a small proportion of biomass power generation. Since 2003, Chinese government approved several straw power generation projects. Before 2005, large-scale straw power plants were almost new in China. The "Renewable Energy Law" in 2006 was a landmark event for biomass power generation, which induced a series of preferential feed-in tariff and other related supporting policies (Liu et al., 2014). See Fig. 1, we showed the biomass power generation installed capacity from 2006 to 2017. The biomass power generation has grown steadily and accounted for about 2% of electricity in China. Notice that the rapid growth of total installed capacity is caused by the rapid growth of waste and straw power generation. By the end of 2017, the biomass power generation installed capacity was 14.76 GW, including 7.01 GW of straw incineration power generation and 7.25 GW of waste incineration power generation, accounting for 96.61%. There are also 3.39% biogas and sludge power generation. Now, China's biomass power generation ranked second in the world, only after the United States.

## Page 2

Although the state has given preferential policies, the large-scale development of biomass power generation still has many obstacles. At present, the unit cost of straw power generation project in China is about 9000CNY/kW, and the fuel cost is about 0.42–0.45CNY/kWh, much higher than coal-fired power plants. Moreover, the inadequacy of biofuel supplies and difficulties in transporting and storage wastes and straws are also important reasons for the profit loss of biomass power plants. Now, most biomass power plants in China mainly rely on government support. Although there are many preferential policies, the profitability is still lower than conventional thermal power. Without government funding, biomass power generation will be in trouble. Under this background, we want to answer one following question in this paper: can biomass power generation in China be better developed under the support of policies. Our contribution lies in that we proposed a system dynamics model to analysis the development of biomass power generation under emission trading scheme and investment subsidy in China. To our best knowledge, there is no research about this issue by system dynamics now.

The rest of the paper is organized in the following manner: Section 2 provides the literature review. Section 3 presents the model framework. Section 4 provides the results. Finally, Section 5 presents the conclusions.

2. Literature review

2.1. Biomass power generation and policy incentive

In the past decades, governments and scientists have gradually found a variety of ways to use biomass energy. Among those biomass utilization technologies, biomass power generation technology is one of the most promising utilization technologies, which can significantly substitute coal, reduce \(CO_2\) and \(SO_2\) emissions, and generate huge environmental benefits (Lin and He, 2017; Wang et al., 2018). China is a big agricultural country with abundant biomass resources, which provides a large number of raw materials for the biomass industry (Zhao et al., 2012). However, these abundant biomass resources have not been used reasonably for a long time. A large amount of biomass is burned in the field, which causes environmental pollution and resource waste. In order to promote the efficient biomass energy development and utilization, Chinese government has implemented a series of related policies concerning the biomass energy (He et al., 2018). All those policies can be broadly classified into five categories: planning and management, price, tax levy, energy conservation and emission reduction and other supporting policies. Table 1 lists the references for policies on biomass power industry. For example, to accelerate energy restructuring and emission reductions, "Plan for Energy

## Page 3

Table 1
The detailed policy on biomass power.

| Planing and management | Relevant policy | Policy content and number<sup>a</sup> |
|------------------------|-----------------|---------------------------------|
|                        | The 12th five-year plan for biomass energy development | NEA: [2012]216 |
|                        | The 12th five-year plan for the development of strategic emerging industries | SC: [2012]28 |
|                        | Notice on strengthening and regulating the related requirements for the management of biomass power generation projects | NDRC: [2014]3003 |
|                        | The 13th five-year plan for biomass energy development | NEA: [2016]291 |
|                        | The 13th five-year plan for the development of strategic emerging industries | SC: [2016]67 |
| Price | Trial method for the administration of prices and cost-sharing for renewable energy power generation | NDRC price: [2006]7 |
|                        | Interim measures for the allocation of additional income from the electricity price of renewable energy | NDRC price: [2007]44 |
|                        | Notice on improving the pricing policy for agricultural, forestry and biomass power generation | NDRC price: [2010] |
|                        | Notice on improving the pricing policy for garbage incineration power generation | NDRC price: [2012] |
|                        | | 801 |
| Tax levy | Regulations for the implementation of the enterprise income tax law | / |
|                        | Notice on the comprehensive utilization of some resources and other VAT policies on products (abolition) | MOF, SAT: [2001]198 |
|                        | Notice on comprehensive utilization of resources and other VAT policies | MOF, SAT: [2008]156 |
|                        | Comprehensive utilization of resources products and services VAT catalogue | MOF, SAT: [2015]78 |
| Energy conservation and emission reduction | Work plan for strengthening air pollution prevention and control in energy industry | NDRC, NEA: [2014] |
|                        | Comprehensive work plan for the control of greenhouse gases in 13th five-year | 506 |
|                        | Comprehensive work plan for energy conservation and emissions reduction in 13th five-year | SC: [2016]61 |
|                        | | SC: [2016]74 |
| Other supporting policies | Regulation on the full purchase of renewable energy power by grid enterprises | / |
|                        | Measures for the administration of the identification and administration of comprehensive utilization of resources encouraged by the state | NDRC: [2006]1864 |
|                        | Medium and long-term development plan for renewable energy | NDRC: [2007]2174 |
|                        | Notice on value-added tax policy for comprehensive utilization of agricultural and forestry residues as raw materials | MOF, SAT: [2009]148 |
|                        | Notice on several issues concerning the policy of VAT rebate for renewable resources | MOF, SAT: [2009]119 |
|                        | Several opinions on further deepening the reform of the electric power system | CPC, SC: [2015]9 |
|                        | Interim measures for the administration of special funds for the development of renewable energy | MOF: [2015]87 |

<sup>a</sup> The policy webpage can be accessed through the following links (NEA: National Energy Administration; NDRC: National Development and Reform Commission; MOF: Ministry of Finance; SC: State Council; CPC: the Central Committee of the Communist Party of China; SAT: State Administration of Taxation; SERC: State Electricity Regulatory Commission).

Table 2
Scenarios and variable settings.

| Scenario | Policy Measure |
|----------|----------------|
| BAU scenario | No emission trading scheme & No investment subsidy (1) Investment subsidy = 0 (1) The governments withdraw investment subsidy (2) CO₂ emission price = 0 (2) Biomass power plants cannot participate in emission trading scheme |
| ETS scenario | Only emission trading scheme (1) Investment subsidy = 0 (1) The governments withdraw investment subsidy (2) CO₂ emission price = 0 |
| POL scenario | Only investment subsidy (1) Investment subsidy = (1) The governments provide investment subsidy <sup>2</sup> (2) Biomass power plants cannot participate in emission trading scheme |
| E&P scenario | Both emission trading scheme & investment subsidy (1) Investment subsidy = (1) The governments provide investment subsidy (2) Biomass power plants cannot participate in emission trading scheme |
| | (2) CO₂ emission price = 0 |
| | (1) Investment subsidy = (1) The governments provide investment subsidy (2) Biomass power plants cannot participate in emission trading scheme |
| | (2) CO₂ emission price = 0 |

## Page 4

Conservation and Emissions Reduction (13th Five-Year)" has been released by the State Council. Under this framework, National Energy Administration (NEA) issued the "Plan for Biomass Energy Development (12th and 13th Five-Year)" for guiding the biomass energy development. National Development and Reform Commission (NDRC) issued the "Notice on Improving the Pricing Policy for Agricultural, Forestry and Garbage Incineration Power Generation" for guiding the biomass power generation price (Zhang et al., 2014).

However, biomass power generation large-scale development is still hindered by immature biomass power generation technology, high project cost, large investment and high operation cost (Lin and He, 2016; Yang et al., 2018). Nowadays, the effects of renewable energy subsidy and energy conservation and emission reduction policies on renewable energy is an important topic. Plenty of researches tested the effects of subsidy on renewable energy and proved that the necessity of subsidy. Nicolini and Tavoni (2017) found that a 1% increase in the tariff leads to an increase in renewable generation of 0.4%–1%. Yang et al. (2019) pointed out that government subsidies are the main force supporting the renewable energy enterprises. Moreover, with the rise of energy conservation and emission reduction policies, their indirect effects on renewable energy is gradually being paid attention to. The carbon emission trading scheme can help government to reduce subsidy (Zhang et al., 2017). The previous researches studied the effects of \(\text{CO}_2\) emission trading scheme (ETS) on renewable energy and pointed out that ETS has significantly increased the production of renewable energy, indicating that the renewable energy growth has been successfully promoted through ETS (Traber and Kemfert, 2011; Yu et al., 2017). So far, there are seldom researches about the effects of ETS and government subsidy on biomass power generation in China.

2.2. System dynamic model

Recently, intensive previous literatures have studied renewable energy development around the world by various methods, including those bottom-up, top-down, and hybrid models (Liu et al., 2015; Abdelhady et al., 2018). In the branch of top-down model, system dynamics model (SD) (Forrester, 1969, 1971), was widely applied in the field of energy system modelling (Liu and Zeng, 2017), society system modelling (Hill and Camacho, 2017), ecosystem modelling (Rasmussen et al., 2012) climate system modelling (Fiddaman, 1997, 2002) and economy system modelling (Ge and Fan, 2013). In the field of energy planning and policy simulation by SD method, relevant researches have studied the development of photovoltaic power, natural gas power, nuclear power, hydropower, electric vehicles and some other policy issues such as the emission target and peaking. Typically, Aslani et al. (2014) provided a general system dynamics framework for renewable energy policy evaluation; Guo and Guo (2015) explored photovoltaic power generation development under air-pollution control policies in China by SD model; Xiao et al. (2016a) analyzed China's 2020 carbon intensity target by a scenario analysis based on SD approach; Xiao et al. (2016b) used SD model analyzed the dilemma of China's natural gas power generation; Liu and Xiao (2018) established a scenario-based SD to explore the development of electric vehicles under policy incentives; Zhang et al. (2017) analyzed the development of China's biomass power industry under feed-in tariff and renewable portfolio standard; Liu et al. (2018) analyzed the hydropower development under emission trade scheme and government policy. These previous literatures all showed that SD models are good tools for analyzing complex systems (Sterman, 2001), which also lay a foundation for us to establish a SD energy model and analyze biomass power generation.

Although previous researchers have studied various kinds of renewable energy, to our best knowledge, there is no research about the biomass power generation under emission trading scheme and investment subsidy policies by SD model now. Learning from the previous studies, we found that it is feasible to apply SD to simulate and analyze China's biomass power generation (Zhao et al., 2016). Moreover, the SD model has great advantages in explaining the internal mechanism and feedback of complex dynamic systems. As we demonstrated above, we want to answer that can biomass power generation be better developed under the support of policies. Under this background, we established a SD model to analysis and predict the China's biomass power development. In addition, we established scenarios to explore emission trading scheme and government investment subsidy effects.

3. Method and methodology

In this chapter, we establish our SD model following the steps: causal loop diagram - flow diagram (whole system) - flow diagram (subsystem) - scenario setting - model validation - simulation results - sensitivity analysis. After establishing the SD model, we use Vensim software to run the simulation results in this paper. All the equations and key variables' values in our SD model can be found in Appendix: equation list.

3.1. The framework of SD model

As the first step in the structural analysis of the model, Fig. 2 display the SD model's causal loop diagram, showing the causality relationship between variables. Waste incineration power generation subsystem, straw incineration power generation subsystem, electricity subsystem and policy subsystem consist our SD model.

After establishing the causal relationship between main variables, the relationship between key factors can be clearly identified by establishing the causal loop diagram, which lays a foundation for the comprehensive analysis model. On this basis, the following flow diagram is established by integrating and expanding the four subsystems and key feedback loops (marked by bold colored arrows) in above causal loop diagram. The flow diagram of SD model is shown in Fig. 3. Because the model is complex, we separately describe the four subsystems of the model to illustrate our whole SD model.

3.1.1. Electricity subsystem

The electricity sub-model is shown in Fig. 4. We can calculate first, second and third industrial electricity by multiplying electricity consumption intensity by industrial outputs of first, second and third industry separately. The first, second and third industrial output value can be calculated by GDP, and the intensity of electricity consumption can be calculated by the historical data of industrial output value and electricity consumption. In addition, growth and death rate can co-determine the level variable population. We can calculate the residential electricity consumption by per capita electricity consumption. At last, we can calculate the total electricity by summing up residential electricity, first, second and third industrial electricity.

3.1.2. Biomass power generation subsystem

(1) Waste incineration power generation subsystem

The flow diagram of waste incineration power generation subsystem can be found in Fig. 5. In this subsystem, we mainly focus on

## Page 5

the revenue, cost, investment etc. The waste incineration power generation is denoted as subscript w. The main equations are shown as following: The total revenue of waste incineration power generation is shown in Eq. (1).

\[
TR_w = WDI_w + PG_w \cdot (1 - SR_w) \cdot FIT
\]

where, \( TR_w \) is the total revenue (unit: \( 10^4 \text{CNY} \)), \( WDI_w \) is waste disposal income (unit: CNY/t) which depends on the waste disposal.

Fig. 2: Causal loop diagram of SD model.

## Page 6

subsidy and waste burning quantity. The waste disposal subsidy is related to the local financial revenue and environmental protection requirements. In general, the waste disposal subsidy is 50–130CNY/t, in our model it is 70CNY/t. FIT is feed-in tariff (0.75CNY/kWh), \(PG_w\) is waste power generation (unit: \(10^4\) kWh) and \(SR_w\) represents station service power consumption rate (15%).

The total cost of waste incineration power generation is shown in Eq. (2).

\[
TC_w = MC_w + OGC_w + TWC_w + MTC_w + TCC_w \tag{2}
\]

where, \(TC_w\) is the total cost of waste incineration power generation, \(TCC_w\) is total construction cost, \(OGC_w\) is other generation cost, \(MC_w\) is material cost, \(MTC_w\) is maintenance cost and \(TWC_w\) represents total waste cost which mainly includes waste disposal cost, waste storage cost and waste transportation cost (unit of all costs: \(10^4\)CNY).

The profit rate of waste incineration power generation is shown in Eq. (3).

\[
PR_w = NR_w / (CC_w \cdot IC_w) = (TR_w - TC_w) / (CC_w \cdot IC_w) \tag{3}
\]

where, \(PR_w\) represents the profit rate, \(NR_w\) is net revenue (unit: \(10^4\)CNY) which is the difference between total revenue and total cost of waste incineration power generation, \(CC_w\) is construction and installation cost per kW (unit: CNY/kW) whose values can be found in Appendix.

The installed capacity of waste incineration power generation at time \(t\) is shown in Eq. (4).

\[
IC_w(t) = IC_w(t-1) + NAC_w = IC_w(t-1) + NAI_w / CC_w \tag{4}
\]

where, \(IC_w(t)\) is installed capacity of waste incineration power generation at time \(t\) (unit: \(10^4\)kW), \(NAC_w\) is newly-added waste incineration power generation capacity (unit: \(10^4\)kW), and \(NAI_w\) is investment of waste incineration power generation (unit: \(10^4\)CNY).

The willingness to invest of waste incineration power generation is shown in Eq. (5).

\[
WTI_w = \begin{cases} 
q_1 & PR_w < p_1 \\
q_2 & p_1 \leq PR_w < p_2 \\
\vdots & \vdots \\
q_n & p_{n-1} \leq PR_w < p_n \\
q_{n+1} & p_n \leq PR_w 
\end{cases} \tag{5}
\]

where, \(WTI_w\) is willingness to invest of waste incineration power generation, \(p_1, p_2, \ldots, p_{n+1}\) (\(p_1 < p_2 < \ldots < p_{n+1}\)) represent the piecewise interval. \(q_1, q_2, \ldots, q_{n+1}\) (\(q_1 < q_2 < \ldots < q_{n+1}\)) represent the value of \(WTI_w\). Notice that a high profit rate corresponding to a high investment willingness.

(2) Straw incineration power generation subsystem

The flow diagram of straw incineration power generation subsystem is shown in Fig. 6. Similar to the waste incineration power generation subsystem, we mainly focus on the revenue, cost, investment etc. The straw incineration power generation is denoted as subscript \(s\).

The total cost of straw incineration power generation is shown in Eq. (6).

## Page 7

\[ TC_s = MC_s + OGC_s + TSC_s + MTC_s + TCC_s \] (6)

where, \( TC_s \) is total cost of straw incineration power generation, \( MC_s \) material cost, \( OGC_s \) is other generation cost, \( MTC_s \) is maintenance cost, \( TCC_s \) is total construction cost and \( TSC_s \) is total straw cost of straw incineration power generation (unit of all costs: \( 10^4 \) CNY).

Different from waste incineration power generation, straw incineration power station cannot earn waste disposal revenue. As shown in Eq. (7), it can only earn revenue from selling electricity.

\[ TR_s = PG_s \cdot (1 - SR_s) \cdot FIT \] (7)

where, \( TR_s \) is the total revenue (unit: \( 10^4 \) CNY), \( FIT \) is feed-in tariff (0.75 CNY/kWh), \( SR_w \) represents station service power consumption rate (10%) and \( PG_s \) is straw power generation (unit: \( 10^4 \) kWh).

The installed capacity of straw incineration power generation at time \( t \) is shown in Eq. (8).

\[ IC_s(t) = IC_s(t - 1) + NAC_s = IC_s(t - 1) + NAI_s / CC_s \] (8)

where, \( IC_s(t) \) is installed capacity of straw incineration power generation at time \( t \) (unit: \( 10^4 \) kW), \( NAC_s \) is newly-added straw incineration power generation capacity (unit: \( 10^4 \) kW), \( NAI_s \) is investment of straw incineration power generation (unit: \( 10^4 \) CNY) and \( CC_s \) represents construction cost per kW (unit: CNY/kW).

3.1.3. Policy subsystem

The policy subsystem mainly contains two kinds of policies, i.e.: government investment subsidy and emission trading scheme. Fig. 7 demonstrates the flow diagram of policy subsystem.

First, the government can increase investment subsidies (marked in red). In Eq. (9), we use a piecewise function to formalize investment subsidy (PY). The higher the difference between the actual and target value (GP), the larger the investment subsidy.

\[ PY = \begin{cases} 
a_1 & GP < b_1 \\
a_2 & b_1 \leq GP < b_2 \\
\vdots & \vdots \\
a_m & b_{m-1} \leq GP < b_m \\
a_{m+1} & b_m \leq GP 
\end{cases} \] (9)

where, \( b_1, b_2, \ldots, b_m \) ( \( b_1 < b_2, \ldots, b_m \) ) represent the piecewise interval. \( a_1, a_2, \ldots, a_{m+1} \) ( \( a_1 < a_2, \ldots, a_{m+1} \) ) represent the value of government subsidies.

Second, emission trading scheme can stimulate the biomass

## Page 8

power generation development (marked in green). In Eq. (10), emission trading revenue of waste (EMT<sub>w</sub>) and straw incineration power generation (EMT<sub>S</sub>) can be calculated by the difference between the CO<sub>2</sub> emissions from waste and straw incineration power generation and coal-fired power generation (unit: \(10^{4}\)CNY). In our model, we set carbon emission quota for electricity industry to be 100% level of CO<sub>2</sub> emission per kWh in thermal power plant.

\[
\begin{align*}
EMT_w &= CP \times PG_w \times CE = EC \times CCR \times CP \times PG_w \\
EMT_S &= CP \times PG_S \times CE = EC \times CCR \times CP \times PG_S
\end{align*}
\]

(10)

CP is CO<sub>2</sub> emission price (unit: CNY/tCO<sub>2</sub>), CE is CO<sub>2</sub> emission per kWh (unit: tCO<sub>2</sub>/kWh), CCR is coal consumption rate (unit: g/kWh), PG<sub>w</sub> is waste power generation and PG<sub>S</sub> is straw power generation (unit: \(10^{4}\) kWh). EC is emission coefficient of coal (tCO<sub>2</sub>/tce). According to the default value of the carbon content in "Guidelines for National Greenhouse Gas Inventories" (IPCC), emission coefficient of coal is 2.7716 tCO<sub>2</sub>/tce.

### 3.2. Model validation and scenario setting

After the establishment of SD model, the credibility of the model should be tested before the simulation. We validate our SD model from structural validity tests and behavioral validity tests. For structural validity tests, we checked the model boundary and structure, parameter and extreme condition. Boundary and structure test and is achieved by determining the causal structure of the model and checking all the endogenous variables and exogenous variables. The causal relationship between different subsystems and variables are verified in above sub-chapters. To make our parameters more reliable, we calibrate our model with statistical data. We referred to the "Data of China Power Enterprises Association", "Guidelines for National Greenhouse Gas Inventories", "BP Statistical Review of World Energy", "China Industry Statistics Yearbook" and "Data of China Power Enterprises Association" etc. As for the extreme condition test, we set different extreme conditions. When we set the GDP and population will not growth, the primary, secondary and third industrial output, and electricity consumption will stay at a constant level; when we set the investment rates of waste incineration and straw incineration power gradually decrease to 0, the newly-added capacity of waste incineration and straw incineration power will gradually decrease to 0; when we set the emissions coefficient of coal to 0, ETS revenue of waste incineration and straw incineration are all 0. These suggest that extreme condition cannot undermine the validity of the model. We conduct behavioral validity tests by comparing the simulated data with actual data. To verify the model fitting capability, we select several variables (GDP, population and installed capacity of biomass power generation) and compare their actual values and simulation results from 2006 to 2017. See Table 3, the difference between actual values and simulation values are relative low. Notice that mean absolute percent error (MAPE) of GDP, population and installed capacity are 2.7%, 0.09% and 8.19% respectively. Hence, we can say that SD model can fit well.

After validating our SD model, we constructed four simulation scenarios, i.e.: BAU scenario, ETS scenario, POL scenario and E&P scenario. Table 2 displays scenarios and variable settings. Some assumptions that form the basis of scenarios are shown as follows:

**Assumption 1.** There are two kinds of policies, i.e.: government investment subsidy and emission trading scheme. The government can implement two policies separately or jointly.

**Assumption 2.** The government investment subsidy is a piecewise variable, which mainly depends on the difference between the actual and target value of biomass power. The higher the difference between them, the larger the investment subsidy. (see "Investment subsidy" in Table 2).

**Assumption 3.** The carbon quota price will increase over time as the space to reduce carbon dioxide emissions falls. In our model, Carbon quota price will fluctuate around a growing trend over time (see "CO<sub>2</sub> emission price" in Table 2).

### 4. Results and discussions

#### 4.1. Straw incineration power generation

Fig. 8 depicts the growth rate and installed capacity of straw incineration power generation in 2006–2030. We can see that the straw incineration power generation development can achieve the target in "Plan for Biomass Energy Development (13th Five-Year)" in all scenarios. It will reach 10.4 GW, 11 GW, 11.4 GW and 12 GW separately in 2020 in all scenarios. In 2030, the straw incineration power generation installed capacity will be 19 GW in BAU scenario, while it will reach 20.4 GW in ETS scenario, if there is an emission trading market in the future. It will reach 21.3 GW in POL scenario, if the governments provide enough investment subsidies. Also, under both investment subsidy and emission trading market incentives, it will be 22.5 GW in 2030 in E&P scenario.

We found that the trends of straw incineration power generation installed capacity in all scenarios are characterized by an "S" shape. In other word, the development of straw power generation may encounter a bottleneck in the future. After around the year 2025, the growth will flatten out. The growth rate of straw incineration power generation installed capacity also help us verify this situation. The growth rates of straw incineration power generation installed capacity are shown in dotted line in Fig. 8. Obviously, BAU scenario obtains the lowest growth rate, and the E&P scenario obtains the highest growth rate. In all scenarios, the trends of the growth rate of straw incineration power generation installed capacity show the inversed-U shape, with the peaking at around the year 2010. After the year 2010, the growth rates in all scenarios show obvious downward trends. As the growth rate will decrease year by year, the development of straw incineration power generation installed capacity appears an "S" shape. In 2006–2016, straw incineration power generation installed capacity curve is relatively flat, and then the curve becomes relatively steep in 2017–2025, and then gradually tend to be smoother after the year 2026. We might wonder why there is an "S" shape development pattern and the growth rate is going down year after year in the future.

In the first stage, because of the insufficient attention and immaturity of technology, the straw incineration power generation

## Page 9

is in the initial development stage and the base is relatively small. Over time, thanks to mature technology and favorable policies, it will experience a rapid growth in the second stage. In the third stage, although technology will mature and the costs of equipment will fall in the future, the growth rate will stay low and gradually go down. This is mainly because of the high straw costs and resource constrains. Biomass, such as straw, is relatively dispersed, which makes it difficult for power plants to purchase. Secondly, some of the characteristics of straw led to additional costs, such as not easy to store and strong seasonality. Then, due to insufficient financial supports, the local government has not yet issued preferential policies on straw purchase, making it difficult to mobilize the enthusiasm of farmers to sell straw purchase price. These problems will become more serious when the installed capacity is large. After the golden time of rapid growth, the contradiction between the supply and demand of straw sources will become very prominent. Hence, the growth rate will gradually go down in the future.

4.2. Waste incineration power generation

Fig. 9 depicts the installed capacity and waste incineration power generation in 2006–2030. Promisingly, it will reach 9.6 GW, 10.2 GW, 10.6 GW and 11.3 GW separately in 2020 in all scenarios, which can also meet the development target of 7.5 GW of waste biomass power generation set by NEA in “Plan for Biomass Energy Development (13th Five-Year)”.

Apparently, the growth rate of waste incineration power generation installed capacity in all scenarios show clear downward trend. The reason why the installed capacity of waste incineration power generation appears an “S” shape is basically similar to the situation of straw incineration power generation installed capacity. After years of rapid development, the costs of wastes transportation, storage and disposal will increase, which will bring additional costs to waste incineration power plants.

We want to see how the government subsidy and emission trading scheme can influence the development of waste incineration power generation. Our simulation results tell us that the installed capacity will increase more under the stimulus of the two policies and less without any policy while the separate policy produces intermediate results. The installed capacity will reach 18.17 GW (in BAU), 19.63 GW (in ETS), 20.46 GW (in POL) and 21.83 GW (in E&P) separately in 2030. We can conclude that with

## Page 10

Table 4
The gaps between different scenarios (installed capacity).

| Waste incineration power generation | Straw incineration power generation |
|------------------------------------|-----------------------------------|
| ΔETS | ΔPOL | ΔE&P | ΔE&P-ΔETS-ΔPOL | ΔETS | ΔPOL | ΔE&P | ΔE&P-ΔETS-ΔPOL |
| 2006 | 1.08 | 1.66 | 2.82 | 0.08 | 0.89 | 1.37 | 2.32 | 0.06 |
| 2007 | 2.40 | 3.79 | 6.38 | 0.18 | 2.02 | 3.19 | 5.36 | 0.15 |
| 2008 | 4.03 | 6.17 | 10.51 | 0.31 | 3.44 | 5.26 | 8.97 | 0.27 |
| 2009 | 6.01 | 8.68 | 15.16 | 0.47 | 5.19 | 7.48 | 13.07 | 0.41 |
| 2010 | 8.40 | 11.27 | 20.32 | 0.65 | 7.34 | 9.88 | 17.79 | 0.57 |
| 2011 | 11.29 | 17.04 | 28.83 | 0.50 | 9.94 | 15.09 | 25.46 | 0.43 |
| 2012 | 14.74 | 23.39 | 38.42 | 0.29 | 13.07 | 20.86 | 34.17 | 0.25 |
| 2013 | 18.78 | 30.29 | 49.79 | 0.72 | 16.82 | 27.42 | 44.87 | 0.64 |
| 2014 | 23.49 | 37.62 | 62.33 | 1.21 | 21.23 | 34.48 | 56.81 | 1.10 |
| 2015 | 28.91 | 44.50 | 75.13 | 1.72 | 26.35 | 41.17 | 69.10 | 1.58 |
| 2016 | 35.05 | 55.61 | 93.25 | 2.59 | 32.21 | 52.06 | 86.69 | 2.42 |
| 2017 | 41.95 | 67.25 | 111.78 | 2.58 | 38.85 | 63.60 | 104.84 | 2.40 |
| 2018 | 45.93 | 79.69 | 127.64 | 2.03 | 46.39 | 76.01 | 124.68 | 2.29 |
| 2019 | 54.07 | 92.24 | 148.08 | 1.77 | 54.69 | 88.65 | 145.41 | 2.08 |
| 2020 | 62.85 | 104.59 | 168.84 | 1.40 | 63.69 | 101.18 | 166.62 | 1.74 |
| 2021 | 72.17 | 120.97 | 194.42 | 1.28 | 73.28 | 117.85 | 192.80 | 1.67 |
| 2022 | 81.86 | 135.77 | 218.60 | 0.97 | 83.27 | 133.01 | 217.69 | 1.41 |
| 2023 | 91.73 | 150.79 | 241.93 | -0.59 | 93.47 | 148.44 | 241.78 | -0.13 |
| 2024 | 101.56 | 164.55 | 263.79 | -2.32 | 103.63 | 162.63 | 264.41 | -1.85 |
| 2025 | 111.07 | 175.67 | 282.48 | -4.25 | 113.45 | 174.13 | 283.80 | -3.79 |
| 2026 | 120.00 | 189.80 | 305.07 | -4.72 | 119.32 | 189.18 | 303.73 | -4.77 |
| 2027 | 128.25 | 203.06 | 325.15 | -6.16 | 124.46 | 202.78 | 320.59 | -6.65 |
| 2028 | 135.37 | 214.53 | 342.47 | -7.43 | 128.73 | 214.47 | 334.87 | -8.33 |
| 2029 | 141.15 | 222.60 | 355.82 | -7.94 | 132.07 | 222.66 | 345.59 | -9.14 |
| 2030 | 145.47 | 228.59 | 365.74 | -8.32 | 134.46 | 228.66 | 353.37 | -9.76 |

a ΔETS = ETS-BAU, this means the difference between ETS scenario and BAU scenario. Similarly, ΔPOL=POL-BAU and ΔE&P = E&P-BAU.

the favorable policy supports, waste biomass power generation can achieve better development. This conclusion may seem to a certain extent obvious since, though in a different degree, both the government investment subsidy and emission trading scheme can increase the profit and thus boost the development of waste incineration power generation.

Although both emission trading scheme and investment subsidy can stimulate the waste incineration power generation development, different policies have different stimulating effects. Which policy is better? Should we use both two kinds of policies together? To answer these question, we try to get the difference between different scenarios. The results gaps between different scenarios can be found in Table 4 (we look at the installed capacity of both waste and straw incineration power generation). The installed capacity of both waste and straw power generation in ETS, POL and E&P scenario will increase more compared to BAU scenario in all years. Certainly, the increases in E&P are more than the increases in ETS and POL. We want to explore whether the use of both emission trading policy and investment subsidy can better promote the biomass power generation. Looking at the row ΔE&P-ΔETS-ΔPOL, this row means that the differences between the increases of separate policies and the increases when two kinds of policies exist. The positive value means that the sum of the increases when emission trading scheme or investment subsidy exist separately is less than the increase when the two policies exist at the same time, which means it is better to apply both policies at the same time. In other word, the two policies have the effect of \(1 + 1 > 2\). On the contrary, if the value is negative, it indicates that part of the policy stimulus has been reduced \((1 + 1 < 2)\).

We found that the values are positive before the year 2022, and they will be negative from the year 2023 (both waste and straw incineration power generation). In the early stages of development, when two policies are issued simultaneously, they can reinforce each other. This is because the waste and straw power generation is more sensitive to returns at the early stage of development. Therefore, the higher revenues caused by the implement of both policies simultaneously can bring better effects and further improve the investment enthusiasm of investors. There must be more or less overlaps in the implementation of several kinds of policies on one object at the same time, so “\(1 + 1 < 2\)” is the normal state (Xiao et al., 2016a). As time goes by, when biomass power generation is basically mature, the two kinds of policies will weaken each other.

4.3. Environment benefit

The biomass power generation can significantly reduce CO\(_2\) and SO\(_2\) emissions and generate huge environmental benefits. Due to the low carbon and low sulfur characteristics of biomass fuel itself, as well as the zero CO\(_2\) emissions during the combustion of biomass, NO\(_x\), SO\(_2\) and soot particles are 1/5, 1/10 and 1/28 of the emission standards of thermal power plants, respectively.

The CO\(_2\) emitted by biomass combustion is the same as that absorbed by plants during their growth. According to the mechanism of the Kyoto protocol, CO\(_2\) emitted by biomass fuel is ecological “zero”. Therefore, biomass fuel is a new energy with high energy saving and environmental protection and “zero” CO\(_2\) emissions. Fig. 10(a) shows the CO\(_2\) emission reduction achieved by straw and waste incineration power generations. It is estimated that 109.1, 117.2, 122.4 and 130.1 million tons of CO\(_2\) will be reduced by straw and waste incineration power generation in 2030 in BAU, ETS, POL and E&P scenarios respectively.

Coal substitution quantities achieved by straw and waste incineration power generation can be seen in Fig

## Page 11

straw incineration power generation can consume 142.4, 152.5, 159.5 and 168.9 million tons of agricultural wastes in 2030 in BAU, ETS, POL and E&P scenarios respectively.

4.4. Sensitivity analysis

Sensitivity analysis is used to assess the sensitivity of model output (or other components) to changes in input, parameters and other relevant components of the model. In this way, we can identify for which inputs, parameters etc. the model output is sensitive and this information can be used in calibration of models or uncertainty analysis. Since this paper aims to study the development of biomass power generation under the policies of investment subsidy and emission trading scheme of the Chinese government, it is very important that changes in investment subsidy and carbon market price bring about changes in simulation results. We shed light on the sensitivity of straw and waste incineration power generation installed capacity to investment subsidy and carbon market prices under single factor change.

The sensitivity of waste power generation installed capacity to emission trading price and investment subsidy can be found in Fig. 11(a) and (b), and the sensitivity of straw power generation installed capacity to emission trading price and investment subsidy can be found in Fig. 11(c) and (d). The 25%, 50%, 75% decreases and 25%, 50%, 75% and 100% increases of emission trading prices are simulated, and the 3%, 5%, 7%, 10% decreases and corresponding increases of investment subsidies are simulated.

Apparently, adding the emission trading price and the investment subsidy can help to stimulate the installed capacity of both waste and straw incineration power generation. We found that, both straw and waste power generation, the change of investment subsidy has a greater impact than the change of emission trading price. This conclusion is more apparent. Both waste and straw power generation are more sensitive to investment subsidies because the total amount of subsidies is larger than the benefits from the carbon market. The other reason is that the investment subsidy can directly influence the biomass power generation and the emission trading scheme can only affect it by selling the emission permits.

When cutting 10% of investment subsidy, the waste and straw power generation installed capacity will reduce by 16.98%

## Page 12

(18.12 GW) and 16.36% (18.85 GW) in 2030, respectively. When increasing 10% of investment subsidy, the waste and straw power generation installed capacity will increase by 19.03% (25.98 GW) and 18.39% (26.69 GW) in 2030, respectively. So, each 1% cut in subsidies can lead to a 1.698% and 1.636% decrease in waste and straw power generation installed capacity, and each 1% increase in subsidies can lead to a 1.903% and 1.839% increase in waste and straw power generation installed capacity in 2030. Waste and straw power generation installed capacities are more sensitive to an increased subsidy than to a decreased subsidy (the same is true in other years or at other subsidy levels). So cutting investment subsidies is not a good decision.

Then, we look at the sensitivity of changing emission trading price. Similar to the analyses about the investment subsidy above, we found that waste power generation installed capacity is more sensitive to an increased permit price, while straw power generation installed capacity is more sensitive to a decreased permit price (the same is true in other years or at other price levels). This shows that the expectations of carbon market and the additional benefits from the carbon market is important for straw power generation. Straw power generation is highly dependent on the carbon market, so the bad expectations on carbon market and continuous low carbon price will greatly affect the straw power generation development.

5. Conclusions and implications

In the large-scale utilization of biomass energy today, China's biomass power generation is still in its infancy. Hence, in this paper, we want to answer the following question: can biomass power generation be better developed under the support of policies. Under this background, we established a SD model to analysis and predict the China's biomass power development and explored

## Page 13

emission trading scheme and government investment subsidy effects. The main conclusions are as follows:

(1) We predict that the installed capacity of straw incineration power generation will be 19 GW (BAU), 20.4 GW (ETS), 21.3 GW (POL) and 22.5 GW (E&P), and the waste incineration power generation installed capacity will be 18.17 GW (BAU), 19.63 GW (ETS), 20.46 GW (POL) and 21.83 GW (E&P) separately in 2030. It is estimated that 109.1, 117.2, 122.4 and 130.1 million tons of CO₂ will be reduced, and 55.1, 59.2, 61.8 and 65.7 million tons of coal can be replaced in 2030 in BAU, ETS, POL and E&P scenarios respectively. More than 300 million tons of garbage and 140 million tons of agricultural wastes can be consumed by waste and straw incineration power generation in 2030.

(2) We found that the trends of installed capacity in all scenarios are characterized by an “S” shape. In 2006–2016, straw incineration power generation installed capacity curve is relatively flat, and then the curve becomes relatively steep in 2017–2025, and then gradually tend to be smoother after the year 2026. In the first stage, because of the insufficient attention and immaturity of technology, the straw incineration power generation is in the initial development stage and the base is relatively small. Over time, thanks to mature technology and favorable policies, it will experience a rapid growth in the second stage. In the third stage, although technology will mature and the costs of equipment will fall in the future, the growth rate will stay low and gradually go down in the future. After the golden time of rapid growth, the contradiction between the supply and demand of straw sources will become very prominent. In other word, the development of straw power generation may encounter a bottleneck in the future.

(3) Although both emission trading scheme and investment subsidy can stimulate the development of waste incineration power generation, different policies have different stimulating effects. Should we use both emission trading scheme and government investment subsidy together? The results show that in the early stages of development, when two policies are issued simultaneously, they can reinforce each other. This is because the waste and straw power generation is more sensitive to returns at the early stage of development. Therefore, the higher revenues caused by the implement of both policies simultaneously can bring better effects and further improve the investment enthusiasm of investors. There must be more or less overlaps in the implementation of several kinds of policies on one object at the same time, so “1 + 1 < 2” is the normal state. As time goes by, when biomass power generation is basically mature, the two kinds of policies will weaken each other.

(4) Apparently, adding the emission trading price and the investment subsidy can help to stimulate the installed capacity of both waste and straw incineration power generation. Whether straw or waste power generation, the change of investment subsidy has a greater impact than the change of emission trading price. The sensitivity analyses of changing investment subsidy show that waste and straw power installed capacities are more sensitive to an increased subsidy than to a decreased subsidy. So cutting investment subsidies is not a good decision. Then, we look at the sensitivity of changing emission trading price. Waste power generation installed capacity is more sensitive to an increased permit price, while straw power generation installed capacity is more sensitive to a decreased permit price. This shows that the expectations of carbon market and the additional benefits from the carbon market is important for straw power generation.

So, come back to the question: can biomass power generation be better developed under the support of policies? The answer is yes. At some circumstances, adopting both emission trading scheme and investment subsidy at the same time can reinforce each other and greatly stimulate the development of biomass power generation in China. Furthermore, some practical policy implications for decision-makers are proposed.

(1) The “S” shape results show that the development of straw power generation will be limited by resources in the future. At that time, the contradiction between supply and demand of straw resources will become very prominent. In order to adapt to the new situation of biomass power generation, it is necessary to establish a biomass fuel acquisition mechanism that adapts to the market development and challenges and improve the industrial chain of biomass energy utilization and related industrial standards. Meanwhile, the fuel purchase policy system needs to be improved. In terms of fuel acquisition, various raw material acquisition modes such as big customer acquisition and temporary seasonal acquisition should be established to ensure sufficient and high-quality supply of raw materials and lay a foundation for stable and efficient operation of the power plant.

(2) As the pressure to reduce emissions increases, energy conservation and emission reduction policies emerge one after another. ETS can help to reduce government subsidy. Although its effects can be weakened by government subsidy. The potential conflicts caused by “policy stacking” not only exist objectively, but also cannot be ignored. The interactions between different policies can be complementary. However, there is also a risk that different policy instruments could interfere with each other and harm each other. Thus, it is a pressing need for government to sort out the policy system and identify potential conflicts and synergies between policies.

(3) Biomass power generation is a new industry, but also a resource-friendly, environment-friendly green industry. In addition, the government has certain policy support for biomass power generation, but these policies are not detailed and clear enough, which leads to the lack of supervision and guidance in the industrial market and the imperfect relevant legal system. For now, the government subsidy is important for the development of biomass power generation. Although some energy saving and emission reduction policies can promote energy transformation, their effect is relatively weak. Thus, the government should increase tax support and subsidies for biomass power generation development.

The above results and policy implications can help Chinese government to establish policy schemes for developing Chinese biomass power generations. From the results of current research, we found things need to be developed as further research. Although both emission trading scheme and investment subsidy can stimulate the biomass power generation development, different policies have different stimulating effects. We found that when both two kinds of policies are implemented together, there are potential conflicts and synergies between them. Different types of policies have different mechanisms of action and different policy effects. Thus, future studies can focus more on the potential conflicts and synergies between different policies. Furthermore, this paper only focus on ETS and investment subsidy, future studies

## Page 14

should focus on more encouraged policies. Also, there should be further researches on investigating which policy interventions are most effective in stimulating the development of biomass power generation.  

Declaration of competing interestThe authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.  

# CRediT authorship contribution statement  

Dunnan Liu: Conceptualization. Mingguang Liu: Visualization, Software. Bowen Xiao: Visualization, Software. Xiaodan Guo: Visualization, Software. Dongxiao Niu: Conceptualization. Guangyu Qin: Investigation. Heping Jia: Visualization.  

# Acknowledgments  

The authors gratefully acknowledge the financial support from the 2018 Key Projects of Philosophy and Social Sciences Research, Ministry of Education, China (grant number 18JZD032) and Science and Technology Foundation of SGCC (SGTYHT/17- JS- 199).  

# Appendix A. Supplementary data  

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2020.120786.  

# References  

Abdelhady, S., Borello, D., Shaban, A., 2018. Techno-economic assessment of biomass power plant fed with rice straw: sensitivity and parametric analysis of the performance and the LCOE. Renew. Energy 115, 1026–1034. Aslani, A., Helo, P., Naaranoja, M., 2014. Role of renewable energy policies in energy dependency in Finland: system dynamics approach. Appl. Energy 113, 758–765. Breeze, P., 2019. Chapter 15- Biomass- Based Power Generation, Power Generation Technologies, third ed. Newnes, pp. 351–374. Fiddaman, T.S., 1997. Feedback Complexity in Integrated Climate- Economy Models. Doctoral dissertation. Massachusetts Institute of Technology. Fiddaman, T.S., 2002. Exploring policy options with a behavioral climate–economy model. Syst. Dynam. Rev. 18 (2), 243–267. Forrester, J.W., 1969. Urban Dynamics. The MIT Press, Cambridge. Forrester, J.W., 1971. World Dynamics. Wright- Allen Press, Cambridge. Ge, F., Fan, Y., 2013. A system dynamics model of coordinated development of central and provincial economy and oil enterprises. Energy Pol. 60, 41–51. Guo, X., Guo, X., 2015. China's photovoltaic power development under policy incentives: a system dynamics analysis. Energy 93, 389–398. He, J., Liu, Y., Lin, B., 2018. Should China support the development of biomass power generation? Energy 163, 416–425. Hill, A., Camacho, M.O., 2017. A system dynamics modelling approach to assess the impact of launching a new nicotine product on population health outcomes. Regul. Toxicol. Pharmacol. 86, 265–278. Hiloidhari, M., Baruah, D.C., Kumari, M., Kumari, S., Thakur, I.S., 2019. Prospect and potential of biomass power to mitigate climate change: a case study in India.  

J. Clean. Prod. 220, 931–944. Lin, B., He, J., 2016. Learning curves for harnessing biomass power: what could explain the reduction of its cost during the expansion of China? Renew. Energy 99, 280–288. Lin, B., He, J., 2017. Is biomass power a good choice for governments in China? Renew. Sustain. Energy Rev. 73, 1218–1230. Liu, D., Xiao, B., 2018. Exploring the development of electric vehicles under policy incentives: a scenario- based system dynamics model. Energy Pol. 120, 8–23. Liu, D., Zhao, W., Li, Z., Xu, X., Xiao, B., Niu, D., 2018. Can hydropower develop as expected in China? A scenario analysis based on system dynamics model. Energy 161, 118–129. Liu, J., Wang, S., Wei, Q., Yan, S., 2014. Present situation, problems and solutions of China's biomass power generation industry. Energy Pol. 70, 144–151. Liu, L., Ye, J., Zhao, Y., Zhao, E., 2015. The plight of the biomass power generation industry in China – a supply chain risk perspective. Renew. Sustain. Energy Rev. 49, 680–692. Liu, X., Zeng, M., 2017. Renewable energy investment risk evaluation model based on system dynamics. Renew. Sustain. Energy Rev. 73, 782–788. Martínez- Guido, I.S., Ríos- Badrán, M.I., Gutiérrez- Antonio, C., Ponce- Ortega, M.J., 2019. Strategic planning for the use of waste biomass pellets in Mexican power plants. Renew. Energy 130, 622–632. Nicolini, M., Tavoni, M., 2017. Are renewable energy subsidies effective? Evidence from Europe. Renew. Sustain. Energy Rev. 74, 412–423. Rasmussen, V., Rasmussen, K., Reenberg, A., Proud, S., 2012. A system dynamics approach to land use changes in agro- pastoral systems on the desert margins of Sahel. Agric. Syst. 107, 56–64. Sterman, J.D., 2001. System dynamics modeling: tools for learning in a complex world. Calif. Manag. Rev. 43 (4), 8–25. Stougie, L., Tsalidis, A.G., Kooi van der, J.H., Korevaar, G., 2018. Environmental and energetic sustainability assessment of power generation from biomass. Renew. Energy 128, 520–528. Traber, T., Kemfert, C., 2011. Refunding ETS proceeds to spur the diffusion of renewable energies: an analysis based on the dynamic oligopolistic electricity market model EMELIE. Util. Pol. 19 (1), 33–41. Wang, C., Chang, Y., Zhang, L., Chen, Y., Pang, M., 2018. Quantifying uncertainties in greenhouse gas accounting of biomass power generation in China: system boundary and parameters. Energy 158, 121–127. Xiao, B., Niu, D., Guo, X., 2016a. Can China achieve its 2020 carbon intensity target? A scenario analysis based on system dynamics approach. Ecol. Indicat. 71, 99–112. Xiao, B., Niu, D., Guo, X., 2016b. Can natural gas- fired power generation break through the dilemma in China? A system dynamics analysis. J. Clean. Prod. 137, 1191–1204. Yang, Q., Zhou, H., Zhang, X., Nielsen, P.C., Li, J., Lu, X., Yanga, H., Chen, H., 2018. Hybrid life- cycle assessment for energy consumption and greenhouse gas emissions of a typical biomass gasification power plant in China. J. Clean. Prod. 205, 661–671. Yang, X., He, L., Xia, Y., Chen, Y., 2019. Effect of government subsidies on renewable energy investments: the threshold effect. Energy Pol. 132, 156–166. Yu, M., He, M., Liu, F., 2017. Impact of emissions trading system on renewable energy output. Procedia Computer Science 122, 221–228. Zhang, M.M., Zhou, D.Q., Zhou, P., Chen, H.T., 2017. Optimal design of subsidy to stimulate renewable energy investments: the case of China. Renew. Sustain. Energy Rev. 71, 873–883. Zhang, Q., Zhou, D., Fang, X., 2014. Analysis on the policies of biomass power generation in China. Renew. Sustain. Energy Rev. 32, 926–935. Zhang, Y., Zhao, X., Ren, L., Liang, J., Liu, P., 2017. The development of China's biomass power industry under feed- in tariff and renewable portfolio standard: a system dynamics analysis. Energy 139, 947–961. Zhao, X., Wang, J., Liu, X., Feng, T., Liu, P., 2012. Focus on situation and policies for biomass power generation in China. Renew. Sustain. Energy Rev. 16 (6), 3722–3729. Zhao, Z., Zuo, J., Wu, P., Yan, H., Zillante, G., 2016. Competitiveness assessment of the biomass power generation industry in China: a five forces model study. Renew. Energy 89, 144–153.

