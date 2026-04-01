## Page 1

Joint maintenance scheduling of the municipal solid waste incineration power plant and connected power system devices

Yangyang Liu, Zhongqi Shen, Xiaowei Tang, Hongbo Lian, Jiarui Li

Songjiang Power Supply Company, State Grid Shanghai Electric Power Company, Shanghai 201699, People's Republic of China
E-mail: lyy_liu@163.com

Published in The Journal of Engineering; Received on 11th October 2017; Accepted on 1st November 2017

Abstract: Municipal solid waste (MSW) incineration power plant is an environmentally friendly way to deal with the increasing MSW. The generation of the MSW incineration plant is affected by the solid waste quantities, heating value, and maintenance scheduling. Both of the maintenance scheduling for generators and connected power system devices define the MSW power plant’s operating states. Thus, their maintenance scheduling should be jointly elaborated, considering local MSW conditions. This study built a model of the MSW power plant in the view of power systems, taking full consider of its generation procedures. Then, this study proposed a joint maintenance scheduling model for the MSW power plant and connected power system devices, maximising the MSW power plant’s monthly generations. This maintenance scheduling model was illustrated and compared in the case study. The MSW power plant can obtain the optimal maintenance scheduling by the proposed model, considering the interaction with power systems.

Nomenclature

Indexes

d indicator of fermentation time of MSW
i indicator of generator’s number
j indicator of equipment’s number
t index of days

Constants

C<sup>t</sup> collected MSW’s weight, t
H<sup>i, min</sup>/H<sup>i, max</sup> minimum/maximum requirement of incinerator’s input heating value, GJ
H<sup>d</sup><sub>HV</sub> lower heating value of the MSW fermented for d days, MJ/t
I<sup>d</sup> weight changes of MSW fermented from d days to d + 1 days
ND maximum days of MSW’s fermentation number of generators
NG days in 1 month
P<sup>i, min</sup>/P<sup>i, max</sup> minimum/maximum generation limit of generator i, MWh
Q<sup>i, min</sup>/Q<sup>i, max</sup> minimum/maximum limit of MSW fed into incinerator, t
T<sup>i</sup> maintenance days requirement of equipment j which affects the generator i’s operation states, days
T<sub>LHV=5000</sub> fermentation time for MSW’s LHV to be equal to 5000 kJ/kg, days
V<sup>max</sup> maximum storage limit of incineration plant’s storage bunker, t
V<sup>end</sup> terminal MSW’s weight requirement, t
W<sup>d</sup> remaining weight of fermented MSW, t
η<sub>WTE</sub> waste to energy efficiency

Variables

P<sup>t</sup> incineration plant’s generation, MWh
P<sup>i, t, d</sup> generator i’s generation by burning the MSW fermented for d days on day t, MWh
Q<sup>i, t, d</sup> the weight of MSW fermented for d days fed into incinerator i, MWh
u<sup>i, t</sup> indicator of generator i’s operation states, 1 means operation, 0 otherwise
V<sup>t</sup> weight of all MSW stored, t
V<sup>t, d</sup> weight of MSW fermented for d days on day t, t
y<sub>i</sub><sup>t</sup> indicator of the maintenance start day of equipment j which affects the generator i’s operation states. 1 means the equipment i start maintenance on day t, 0 otherwise

1 Introduction

Owing to the accelerated urbanisation in China, increasing municipal solid waste (MSW) increases the burden on the environment and influences urban environmental quality. The total MSW disposal has increased from 25 million t (1979) to 171 million t (2012) [1]. In order to dispose of the MSW, landfill, recycle, and incineration are the three major approaches.

Incineration plants can reduce up to 90% of the origin waste volume and recover energy [2]. It is regarded as an effective, harmless, economic, and promising way to deal with the sharp increase in MSW. In 2012, 22.3% of the total MSW volume was burned in China. Unlike traditional coal-fired power plants, generation of incineration plants is affected by the collected MSW quantities, heating value, and unit characters. Chen et al. [3] proposed a prediction model for MSW quantities with time series models. Komilis et al. [4] estimated the effects of organic matter and moisture on the heating value of solid wastes. Owing to the heat of vaporisation of water, MSW’s moisture affects its self-sustained combustibility.

## Page 2

and heating value. In the developed countries like EU and USA, MSW is classified and only the MSW with high heating value was burned. In some Asian countries like China, MSW is collected non-classified and characterised as 'three high and one low', i.e. high mixture, high inorganic matter content, high per cent of putrescible waste (waste with high water content), and low calorific heating value (<4000 kJ/kg) [5]. In order to remove water and increase heating values, MSW is always stored for 3–4 days before feeding into the incinerator in China. Owing to the pressure and microbial degradation, some water can be taken away in the form of leachate. This pre-treatment can be regarded as a simplified bio-drying technology for MSW which is a promising solution to improve MSW combustibility. However, most of the studies incineration plants focused on the chemical analysis and pre-treatment of MSW. Few literatures studied incineration plants from the view of electrical power systems.

Owing to incineration plants' characters discussed above, their production plans like generation and maintenance schedules should be total different from the traditional coal-fired power plants, and the influence factors discussed above should be considered. Mid-term maintenance scheduling determines the exact time for incineration plants to examine equipment and reduce their deterioration in weeks ahead [6]. Maintenance scheduling is crucial, because it affects the generators' operation states and economic dispatch [7]. Fu et al. studied the coordination of generation and transmission maintenance scheduling in [8] and combined the maintenance scheduling problem with short-term security-constrained unit commitment in [9]. However, the maintenance scheduling problem for incineration plants has not been studied.

This paper first built a generation model of the MSW incineration power plant considering the pre-treatment requirements for the MSW with high water content. Then a joint mid-term maintenance scheduling for the incineration plant and connected power system devices, which affect the incineration plants' operation states, was proposed.

The main contributions of this paper are as follows:

(i) A generation model of the MSW incineration power plant was built.
(ii) A joint mid-term maintenance scheduling for the incineration plant and connected power system devices was proposed.

2 Generation models of MSW power plants

As MSW was burned as fuels, MSW's heating value and generator's waste to energy (WtE) efficiency determines the incineration plants' generation.

Heating value is always measured by lower heating value (LHV) and higher heating value (HHV). The LHV is equal to subtracting the heat of vaporisation of the water content in the fuel from the HHV.

MSW contains various kinds of waste, such as plastics, paper, and food, each component has different LHV and water content degree. The MSW's components change cities, economic development, and seasons. Besides, the water content of MSW in different cities and season is also different. In China, MSW is collected non-classified and the mixed MSW has high degree of water content. Water content reduces the MSW's LHV and incinerator's waste to energy (WtE) efficiency, as shown in Fig. 1a. As the components and water content change with seasons, it is assumed that the initial LHV and water content of MSW are constants in 1 month.

In general, 7 MJ/kg is regarded as the least LHV for MSW to render their incineration viable. Thus, coal or oil is always added to MSW to increase heating value. To get government subsidies, the LHV of MSW feeding into the incinerator was required to be no less than 5 MJ/kg without any additional fuel [10]. In order to increase MSW's LHV, MSW is always stored for 3–4 days for fermentation before incineration in China. Fig. 2b shows the effects of fermentation on MSW's moisture content. According to results shown in Figs. 1a and b, the relationship of fermented MSW's combustion characters, such as LHV and WtE efficiency, and fermentation time is illustrated in Fig. 1c. The MSW that fermented for a longer time has lower water content, higher LHV, and higher WtE efficiency. As squeezed leachate and biochemical reactions,

## Page 3

MSW's weight is continuously decreased with fermentation time, as shown in Fig. 1d.

3 Mid-term maintenance scheduling strategy

In this paper, a mid-term maintenance scheduling strategy is proposed. This strategy determines the optimal maintenance time for the incineration plant and connected power system devices in 1 month. The time interval is 1 day. The objective function maximises the incineration plant's total generation, as shown below

\[
\text{Max} \sum_{t=1}^{\text{NT}} P^t \tag{1}
\]

As the MSW's LHV and WtE efficiency changes with fermentation time, the incineration plant's generation \( P^t \) is the sum of energy from burning fermented MSW of different time, as shown in (2). \( P^{i,t,d}_{\text{WtE}} \) is the generator \( i \)'s generation by burning the MSW fermented for \( d \) days on day \( t \). As the collected MSW's initial LHV and water content are unchanged in this 1 month, the heating value \( H^d_{\text{HV}} \) and WtE efficiency \( \eta^d_{\text{WtE}} \) of fermented MSW can be determined according to Fig. 1c. \( P^{i,t,d}_{\text{WtE}} \) is the function of fermentation time \( d \) and weight of burned MSW \( Q^{i,t,d} \), as shown in (3). If MSW's different initial status should be considered, multiple curves can be adopted to represent the MSW's combustion characters in Fig. 1c

\[
P^t = \sum_{i=1}^{\text{NG}} \sum_{d=1}^{\text{ND}} P^{i,t,d}_{\text{WtE}} \tag{2}
\]

\[
P^{i,t,d}_{\text{WtE}} = \eta^d_{\text{WtE}} \times H^d_{\text{LHV}} \times Q^{i,t,d} \tag{3}
\]

Everyday the collected MSW \( C^t \) is stored in the incineration plant's storage bunker, as shown in (4). The remaining fermented MSW suffered weight losses in (5). \( l^d \) measures the weight changes of MSW fermented from \( d \) days to \( d + 1 \) days, and it can be calculated by the ratio of remaining weights in Fig. 1d, as shown in (6)

\[
V^{t,0} = C^t \tag{4}
\]

\[
V^{t+1,d+1} = (V^{t,d} - \sum_{i=1}^{\text{NG}} Q^{i,t,d}) \times l^d \tag{5}
\]

\[
l^d = W^{d+1}/W^d \tag{6}
\]

\[
V^t = \sum_{d=1}^{\text{ND}} V^{t,d} \tag{7}
\]

\[
V^t \leq V^{\text{max}} \tag{8}
\]

The stored MSW's weight is the sum of all fermented MSW's weight, and it should limited by the storage bunker's size, as shown in (7) and (8). The fermented MSW feeding into incinerator should be no more than the storage in (9). The total MSW burned is composed of MSW with different fermented degree. In order to get government subsidies in China, the MSW with LHV <5 MJ/kg is forbidden to feed into incinerators, as shown in (11)

\[
0 \leq \sum_{i=1}^{\text{NG}} Q^{i,t,d} \leq V^{t,d} \tag{9}
\]

\[
Q^{i,t,d} = 0 \quad t \leq T_{\text{LHV}=5000} \tag{10}
\]

Owing to incinerators' characters, the MSW's weight fed into incinerators is limited, as shown in (11). Constraint (12) limits the interval of MSW's heat input into incinerators. In (13), the generators' daily generation are limited by its installed capacity an operation status. As the shut down and start up operation take several hours, the generators and incinerators' operation status are assumed to be unchanged in 1 day. Furthermore, the total MSW weight at the end of the month should be no less than the threshold \( V^{\text{end}} \) for the incineration plants' operation in next month. The operation states of generators and incinerators are the same all the times, because they are matched and generation needs them to work together

\[
u^{i,t}Q^{i,\text{min}} \leq \sum_{i=1}^{\text{ND}} Q^{i,t,d} \leq u^{i,t}Q^{i,\text{max}} \tag{11}
\]

\[
u^{i,t}H^{i,\text{min}} \leq \sum_{d=1}^{\text{ND}} (H^d_{\text{LHV}} \times Q^{i,t,d}) \leq u^{i,t}H^{i,\text{max}} \tag{12}
\]

\[
u^{i,t}P^{i,\text{min}} \leq \sum_{d=1}^{\text{ND}} P^{i,t,d}_{\text{WtE}} \leq u^{i,t}P^{i,\text{max}} \tag{13}
\]

\[
V^{\text{NT}} \geq V^{\text{end}} \tag{14}
\]

\( y^{i,t} \) indicates the maintenance start day of equipment \( j \) which affects the generator \( i \)'s operation states. \( y^{i,t} = 1 \) means the equipment \( j \) start maintenance on day \( t \), \( y^{i,t} = 0 \) otherwise. Constraint (15) requires the equipment should maintenance once in this month. If equipment \( j \) affects the generator \( i \)'s operation states, the generator \( i \) needs to be shut up in its maintenance time window \( T^t_j \), as shown in (16). Constraint (17) requires the maintenance operation should be finished in the month. The equipment contains not only the generators, incinerators, and transformers in the power plants, but also the breaker, disconnecting switch, and other power system devices belonged to power grid companies

\[
\sum_{t=1}^{\text{NT}} y^{i,t} = 1 \tag{15}
\]

\[
\sum_{k=1}^{T^t_j} (1 - u^{i,t+k-1}) \geq y^{i,t} \times T^t_j \tag{16}
\]

\[
\sum_{t=1}^{\text{NT}-T^t_j+1} y^{i,t} = 1 \tag{17}
\]

The proposed joint maintenance scheduling considers the condition, pre-treatment, and generation of incineration plants. It also determines the optimal maintenance scheduling plan of connected power systems which affects generators' operation states. The whole flowchart of this maintenance scheduling is illustrated in Fig. 2.

4 Case studies

In the case study, an incineration plant in Shanghai, China, is adopted. It contains two 20 MW generators, and its maintenance is planned to be implemented in April. The exact date is determined by the proposed mid-term maintenance scheduling model month ahead. In its storage bunker, MSW can be stored up for 14 days. The fermentation effects of MSW in first 10 days can be simulated as Fig. 1c, and the weight, heating value, and WtE efficiency between day 10 and day 14 are assumed to be unchanged. The incineration plant's operating characters are given in Table 1. The predicted weight of collected MSW in the month is illustrated in Fig. 3a. On 1 April (Saturday), the initial storage of the incineration plant has 12,000 t of MSW. The MSW fermented for 0, 1, 2, and 3 days all has 2000 t, respectively. The MSW fermented for 4, 5, 6, and 7 days all has 1000 t, respectively.

## Page 4

Table 1 Operating characters of the incineration plant

| variables | \(H^{i, \text{min}}\) | \(H^{i, \text{max}}\) | \(p^{i, \text{min}}\) | \(p^{i, \text{max}}\) |
|----------|----------------|----------------|----------------|----------------|
| value    | 2000 GJ/day   | 5000 GJ/day    | 192 MWh/day    | 480 MWh/day    |
| variables | \(Q^{i, \text{min}}\) | \(Q^{i, \text{max}}\) | \(V^{i, \text{end}}\) | \(V^{i, \text{max}}\) |
| value    | 400 t/day     | 1000 t/day     | 12,000 t       | 14,000 t       |

Substation B

Substation C

T1 T6 T7

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1 L1 L3

T4 L1 L3

T2 L2 L4

T3 T4

T1

## Page 5

Table 5: Generation under fixed maintenance plan for the incineration plant

| Fixed generators' maintenance start date | Generation, MWh |
|------------------------------------------|-----------------|
| G1 on day 5, G2 on day 15                  | 24,468          |
| G1 on day 15, G2 on day 25                | 24,137          |

Table 6: Generation under fixed maintenance plan for the connected power system devices

| Fixed T5's maintenance start date | Generation, MWh |
|----------------------------------|-----------------|
| day 10                             | 24,459          |
| day 15                             | 24,466          |
| day 20                             | 24,539          |
| day 25                             | 24,299          |

The proposed maintenance scheduling strategy considers the collection, fermentation, and generation of incineration plant. If the generators' maintenance time is determined randomly, Table 5 gives the incineration plant's generation in this month. The generation decreases up to 413 MWh, nearly 1.7% of the total generation. It is because that the collected MSW cannot fermented well and reduce its water content as much as possible.

As the power system devices are belong to the power grid companies, the maintenance scheduling of power system devices and incineration plants are always determined separately. In the case study, the transmission line L3 is fixed to transformer T5 because of relay protection. Thus, generator G1 is affected by the operation states of T5, even though their distance and voltage level are totally different. If transformer T5's maintenance start date is determined and fixed by the power grid company, the maximum generation of the incineration plant is given in Table 6. Up to 251 MWh, nearly 1% of the total generation may be decreased. Thus, the joint maintenance scheduling for incineration plants and connected power system devices is important and necessary.

5 Conclusion

In China, MSW is collected non-classified, its water content is high, and heating value is low. Thus, pre-treatment like fermentation is always used to deal with MSW before incineration. A generation model of incineration plants is built in this paper. The collection, pre-treatment, and generation procedures are all considered. With the increase in fermentation time, the MSW's heating value and WtE efficiency increase, water content and weight decrease.

Then, a joint mid-term maintenance scheduling strategy for incineration plants and connected power system devices is proposed. All equipment's maintenance time is optimised to ensure MSW's fermentation time and maximise the monthly generation. According to the case studies, the maintenance scheduling always keeps away from Monday and Tuesday when their collected MSW is more than other days. Before maintenance, the incineration plants would reduce its storage to allow spaces for the MSW collected in maintenance days. The mid-term maintenance scheduling strategy considering incineration plants' procedures can increase up to 1.7% generation. Compared to the maintenance plans determined separately, the proposed joint strategy can increase the total generation up to 1%.

Further studies can focus on the stochastic optimisation of incineration plants' dispatch plans and risk management.

6 References

[1] National Academy of Development and Strategy: 'Renmin University of China'. Report on Municipal Solid Waste Management Assessment in China. Available at http://nads.rus.edu.cn/displaysnews.php?id=2541

[2] Tom A.P., Pawels R., Haridas A.: 'Biodrying process: a sustainable technology for treatment of municipal solid waste with high moisture content', Waste Manage., 2016, 49, pp. 64-72

[3] Chen D., Liu H., Zhu T.: 'Choices of heat exchanger network for incineration plant fuelled with high water content municipal solid waste', WIT Trans. Eng. Sci., 2004, 46, pp. 193-202

[4] Komilis D., Kissas K., Symeonidis A.: 'Effect of organic matter and moisture on the calorific value of solid wastes: an update of the Tanner diagram', Waste Manage., 2014, 34, (2), pp. 249-255

[5] Lou Z., Bilitewski B., Zhu N., et al.: 'Environmental impacts of a large-scale incinerator with mixed MSW of high water content from a LCA perspective', J. Environ. Sci., 2015, 30, pp. 173-179

[6] Wang Y., Li Z., Shahidehpour M., et al.: 'Stochastic co-optimization of midterm and short-term maintenance outage scheduling considering covariates in power systems', IEEE Trans. Power Syst., 2016, 31, (6), pp. 4795-4805

[7] Mollahassani-pour M., Abdollahi A., Rashidinejad M.: 'Investigation of market-based demand response impacts on security-constrained preventive maintenance scheduling', IEEE Syst. J., 2015, 9, (4), pp. 1496-1506

[8] Fu Y., Shahidehpour M., Li Z.: 'Security-constrained optimal coordination of generation and transmission maintenance outage scheduling', IEEE Trans. Power Syst., 2007, 22, (3), pp. 1302-1313

[9] Fu Y., Li Z., Shahidehpour M., et al.: 'Coordination of midterm outage scheduling with short-term security-constrained unit commitment', IEEE Trans. Power Syst., 2009, 24, (4), pp. 1818-1830

[10] Ministry of Housing and Urban-Rural Development of the People's Republic of China. 'Policy of municipal solid waste treatment and pollution prevention and control technology'. Available at http://www.mohurd.gov.cn/csjsc/sjsczfb/200611/t20061101_157018.html

