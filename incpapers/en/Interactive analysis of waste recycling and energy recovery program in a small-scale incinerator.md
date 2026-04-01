## Page 1

Journal of the Air & Waste Management AssociationPublication details, including instructions for authors and subscription information: http://www.tandfonline.com/loi/wawm20Interactive Analysis of Waste Recycling and Energy Recovery Program in a Small-Scale IncineratorJeng-Chung Chen<sup>a</sup>, Wei-Hsin Chen<sup>a</sup>, Ni-Bin Chang<sup>b</sup>, Eric Davila<sup>c</sup> & Cheng-Hsien Tsai<sup>d</sup><sup>a</sup> Department of Environmental Engineering and Sanitation, Fooyin University, Kaohsiung, Taiwan, Republic of China<sup>b</sup> Department of Civil and Environmental Engineering, University of Central Florida, Orlando, FL, USA<sup>c</sup> Llano Grande Center for Research and Development, Edcouch, TX, USA<sup>d</sup> Department of Chemical Engineering, National Kaohsiung University of Applied Sciences, Kaohsiung, Taiwan, Republic of ChinaPublished online: 02 Mar 2012.

To cite this article: Jeng-Chung Chen, Wei-Hsin Chen, Ni-Bin Chang, Eric Davila & Cheng-Hsien Tsai (2005) Interactive Analysis of Waste Recycling and Energy Recovery Program in a Small-Scale Incinerator, Journal of the Air & Waste Management Association, 55:9, 1356-1366, DOI: 10.1080/10473289.2005.10464723

To link to this article: http://dx.doi.org/10.1080/10473289.2005.10464723

PLEASE SCROLL DOWN FOR ARTICLE

Taylor & Francis makes every effort to ensure the accuracy of all the information (the "Content") contained in the publications on our platform. However, Taylor & Francis, our agents, and our licensors make no representations or warranties whatsoever as to the accuracy, completeness, or suitability for any purpose of the Content. Any opinions and views expressed in this publication are the opinions and views of the authors, and are not the views of or endorsed by Taylor & Francis. The accuracy of the Content should not be relied upon and should be independently verified with primary sources of information. Taylor and Francis shall not be liable for any losses, actions, claims, proceedings, demands, costs, expenses, damages, and other liabilities whatsoever or howsoever caused arising directly or indirectly in connection with, in relation to or arising out of the use of the Content.

This article may be used for research, teaching, and private study purposes. Any substantial or systematic reproduction, redistribution, reselling, loan, sub-licensing, systematic supply, or distribution in any form to anyone is expressly forbidden. Terms & Conditions of access and use can be found at http://www.tandfonline.com/page/terms-and-conditions

## Page 2

Interactive Analysis of Waste Recycling and Energy Recovery Program in a Small-Scale Incinerator

Jeng-Chung Chen and Wei-Hsin Chen
Department of Environmental Engineering and Sanitation, Fooyin University, Kaohsiung, Taiwan, Republic of China

Ni-Bin Chang
Department of Civil and Environmental Engineering, University of Central Florida, Orlando, FL

Eric Davila
Llano Grande Center for Research and Development, Edcouch, TX

Cheng-Hsien Tsai
Department of Chemical Engineering, National Kaohsiung University of Applied Sciences, Kaohsiung, Taiwan, Republic of China

ABSTRACT
Conflicting goals affecting solid waste management are explored in this paper to find the best implementation of resource recovery with a small-scale waste-to-energy process. Recycling paper and plastic material often leaves a shortage of thermal energy to support incineration that forces operators to supplement the process with auxiliary fuels. Although there are considerable profits to be made from material recovery, the increase of fuel usage causes conflict given that it is cost prohibitive. A series of trials performed on a small-scale 1.5-t/day incineration plant with a cyclone heat recovery system found that material recycling can impede performance. Experimental results are expressed as empirical regression formulas with regard to combustion temperature, energy transfer, and heat recovery. Process optimization is possible if the waste moisture content remains <30%. To test the robustness of the optimization analysis, a series of sensitivity analyses clarify the extent of material recycling needed with regard to plastic, paper, and metal. The experiments also test whether the moisture in the waste would decrease when recycling paper because of its exceptional capacity to absorb moisture. Results show that recycling paper is strongly recommended when the moisture content is >20%, whereas plastic recycling is not necessary at that moisture condition. Notably, plastic recovery reduces the heat needed to vaporize the water content of the solid waste, thus it is recommended only when the moisture content is <10%. For above-normal incineration temperatures, plastic recycling is encouraged, because it removes excess energy. Metal is confirmed as an overall priority in material recycling regardless of the moisture content of the incoming waste.

IMPLICATIONS
This analysis presents an insightful idea of how to combine the experimental results in a small-scale incinerator that have been statistically calculated as several empirical regression formulas with regard to combustion temperature, energy transfer, and heat recovery with a process optimization model. It leads to clarification of the extent of material recycling needed regarding plastic, paper, and metal to balance out the goal of energy recovery in a small 1.5-t/day incineration plant with a cyclone heat recovery system. A series of sensitivity analyses demonstrate the possible scenarios with respect to various moisture conditions.

INTRODUCTION
Incineration with heat recovery, in addition to having an excellent capacity of handling waste streams and minimizing landfill space depletion, is an attractive process of recovering energy in some countries.1-4 For instance, Japan owned 181 large-scale incineration plants that can generate 769 MW of electric power in 1998; meanwhile, Denmark used 31 waste-to-energy plants to incinerate >24% of municipal solid waste.6 Even with the most plentiful resources, the United States also used 106 large-scale incineration plants to generate >2964 MW of electric power in 1994.7 Such renewable energy is essential to

## Page 3

areas without sufficient energy resources, for example, Pakistan, which may also raise living standards.\(^8\)

Before fulfilling the national agenda of constructing 21 large-scale municipal solid waste (MSW) incinerators, Taiwan suffered from vast quantities of MSW that piled up on the streets and landfills, making people suffer from a severe deterioration of environmental quality in the 1980s. In addition to using incineration technology with energy recovery that handles >80% of the total current solid waste generation, the Environmental Protection Administration in Taiwan also actively encourages various types of reuse, recycling, and recovery of waste materials to meet the goals of resource conservation and sustainable development. Paper, plastics, and metal are major components of concern in municipal recycling programs. However, paper and plastics are also suitable for incineration to enhance the production of thermal energy because of their higher heating values. Of interest to the industrial sector are the significant interactions between waste recycling and energy recovery from an engineering optimization perspective. Recycling paper and plastics would decrease the heating value of raw waste; however, eliminating metal would extend the life of incinerator. The decision-making issue at the heart of this study is finding the extent to which an ordinary waste-recycling program should be controlled to generate valuable thermal energy in a small-scale waste-to-energy facility on a community basis.

To explore the interactions between waste recycling and energy recovery in association with given waste composition and heat recovery features, this optimization analysis investigates the synergy between material recycling and heat recovery in a community-based, small-scale incineration plant equipped with a cyclone heat recovery system (CHRS). The waste burning and heat recovery features of the CHRS are evaluated in terms of three different charging modes.\(^9\) Empirical regression formulas with regard to combustion temperature, energy transfer, and heat recovery correlate the relationship between material recycling and heat recovery. These formulas provide a linkage revealing that waste components and moisture contents are, to various degrees, related to the combustion state directly and heat recovery indirectly. Adding economic factors in the objective function and resource conservation and air pollution factors in the constraints, the interactions between material recycling and heat recovery in such a plant provide a series of value evaluations. The nonlinear programming model tailored to this unique process is proven instrumental for future operation.

**MATERIALS AND METHODS**

Incineration burns the combustible solid waste and discharges waste heat into the air. The burning characteristics of MSW are essential for analyzing the interactive responses between waste recycling and energy recovery. The facility of concern, located at Kaohsiung, South Taiwan, is a small-scale mass burn modular incinerator with a treatment capacity of 1.5 t/day. This plant is composed of a feeding gear, a dual combustor with primary and secondary combustion chambers, a CHRS, and air pollution control units. The incineration process in association with CHRS is depicted as Figure 1, in which CHRS dominates the heat recovery process. The incineration system consists of feeding equipment, a dual stoker with primary and secondary combustion chambers, a pair of cyclones in parallel (CHRS), and an energy recovery unit. To have a firm foundation of systems analysis, a rigorous field sampling and analysis composed of feeding speed, dry waste loading, moisture content of raw waste, and the principal composition of raw waste were conducted at several test runs. The unique CHRS equipped with two parallel cyclones can remove larger particles from the gas

Figure 1. Schematic diagram of the incinerator with CHRS.

## Page 4

steam and perform heat recovery via hot water in tandem.\(^{10}\)

With a need to accommodate a heat budget in the combustion process, a hypothesis is made to explain the energy distribution in this incineration plant. The hypothesis simply defines the relationship between several energy types, as below: energy supplied \((E_1)\), heat loss \((E_2)\), energy stream into CHRS \((E_3)\), heat recovery \((E_4)\), and waste heat discharged \((E_5)\). The energy supplied from MSW could be calculated as follows:

\[
E_1 = FR \times \Sigma (SC_1 \times EW_1) \tag{1}
\]

where \(FR\) is the feeding rate (times/hr), \(SC_1\) is the amount of waste component \(i\) incinerated (kg/feed), and \(EW_1\) means the heating value of waste component \(i\) (kcal/kg).

The heat losses \((E_2)\) are subtracted \(E_3\) from \(E_1\). Heat losses flow through several routes, for example, moisture absorption, heating raw waste, offset by the supplied air, and radiation. While calculating the energy through the stoker, the instantaneous enthalpy of a certain fluid with the temperature of \(T\) is presented as eq 2, which is inferred from the theory of thermodynamics.\(^{11}\)

\[
E H_k(t) = \int_0^T C_{p,k} dT \tag{2}
\]

The subscript \(k\) denotes air or water, and the enthalpy \((E H_k)\) is established based on \(0 K (= -273.16 ^\circ C)\). The heat capacity of air is assumed to be a linear function of temperature seen in eq 3.

\[
C_{p,air} = 0.2261 + 4.6605 \times 10^{-5} T (\text{Kcal/kg K}) \tag{3}
\]

The heat capacity of water is assumed constant \((C_{p,water} = 1.004 \text{ kcal/kg K})\), because water is quite invariant with temperature.\(^{12}\)

\(E_3\), \(E_4\), and \(E_5\) are calculated as the integration of the instantaneous enthalpy multiplied by mass flow rate within the time interval from \(t_1\) to \(t_2\), \(T_3\), \(T_{4o}\), \(T_{4i}\), and \(T_5\) stand for the temperature at cyclone inlet, water outlet, water inlet, and cyclone outlet, respectively.

\[
E_3 = \int_{t_1}^{t_2} m_{air} \times E H_{air1}(t) dt = \int_{t_1}^{t_2} m_{air} \int C_{p,air} dT dt \tag{4}
\]

\[
E_4 = \int_{t_1}^{t_2} m_{water} \times E H_{water}(t) dt = \int_{t_1}^{t_2} m_{water} C_{p,water} \int dT dt \tag{5}
\]

\[
E_5 = \int_{t_1}^{t_2} m_{air} \times E H_{air2}(t) dt = \int_{t_1}^{t_2} m_{air} \int C_{p,air} dT dt \tag{6}
\]

where \(m_{air}\) represents the flow rate of flue gas, and \(m_{water}\) represents the flow rate of water piping for heat recovery. Finally, the efficiencies of energy transferring \((\eta_{etr})\) and heat recovery \((\eta_{hrec})\) are defined, respectively, as follows:

\[
\eta_{etr} = \frac{E_3}{E_1} \times 100\% \tag{7}
\]

\[
\eta_{hrec} = \frac{E_4}{E_3} \times 100\% \tag{8}
\]

**Process Optimization Model**

This optimization model tries to search for the optimal solution providing insight of the interactions between heat water recovery in CHRS and the extent of material recycling to be pursued. Both technical and economic perspectives, including resource conservation, air pollution control, and cost/benefit information, are factored into this optimization model. The objective function is comprised of several cost and benefit terms. The cost terms considered cover fuel, labor, and maintenance costs. The only benefit term expressed in the objective function is the income of material recycling. To consider the benefit induced by heat recovery and to simplify the structure of optimization model, the benefit of heat recovery was embedded in the fuel demand calculation. Eventually the mathematical expression of objective function is designed to minimize the net expense of the incineration process, and thus:

**Objective Function:** Minimize \(C_t - B_t\)

The cost components consist of:

\[
\text{The fuel cost } C_1 = C_t \times Q_{\text{fuel}} \times T_{op} \tag{9}
\]

\[
\text{The manpower cost } C_2 = C_m \times Q_{\text{man}} \tag{10}
\]

The maintenance cost \(C_3 = C_{\text{fixed}} + C_{\text{extra}} \times [\text{AVETemp}_1 - OP_{t1}] + [\text{AVETemp}_2 - OP_{t2}]\) (11)

\[
\text{The total cost } C_t = C_1 + C_2 + C_3 \tag{12}
\]

## Page 5

in which \( C_t \) represents the total cost (NT\$/day), a decision variable (e.g., the currency ratio is 33 NT\$/1US\$ in 2004); \( C_f \) is the supplementary fuel cost (NT\$/kg); \( Q_{fuel} \) is the amount of fuel supplied per hour (kg/hr), a decision variable; \( T_{op} \) is the operating time of incinerator per day, which is 8 hr/day in this study; \( C_m \) is the manpower cost per day (NT\$/man-hour); \( Q_{man} \) is the demand of manpower per day (man-hr/day); \( C_{fixed} \) is the essential cost of incineration plant, including the depreciation of incineration facilities, annual cost for maintenance (NT\$/day); \( C_{extra} \) is the extra cost because of the outrage or over fire, that stands for the risk of acid or high-temperature corrosion (NT\$/day-°C); \( AVETemp_s \) (s = 1 or 2) is the average combustion temperature of the primary or the secondary chamber (°C); and \( OP_s \) (s = 1 or 2) is the operating temperature of chamber 1 or 2 suggested by the designer of this study plant (°C).

The benefit induced by material recycling is calculated as:

\[
B_r = T_{op} \times FR \times \sum (P_1 \times SR_i) \tag{13}
\]

where \( B_r \) represents the income of material recycling (NT\$/day), a decision variable; \( FR \) is the feed rate (times/hr); \( P_1 \) is the payment of recycling waste component \( i \) (NT\$/kg); and \( SR_i \) is the amount of waste component \( i \) recycled per feed (kg/feed), also a decision variable. Subsequently, the essential constraints are detailed as below.

In the capacity limitation constraint, the total capacity of incineration and recycling should be more than the yield of MSW.

\[
T_{op} \times FR \times \sum S_i \geq Y_g \tag{14}
\]

In the charge limitation, the operator must avoid overfeeding the waste into incineration on batch mode.

\[
\sum SC_i \leq Y_f \tag{15}
\]

In the stable burning state constraint, the fluctuation of burning temperature must be controlled for both system maintenance and air pollution control. The SDs of burning temperature in the primary or the secondary combustor are, therefore, minimized to the level <25 °C in this case.

\[
STDTemp_s \leq 25°C, (s = 1 or 2) \tag{16}
\]

\( S_1 (= SC_1 + SR_1) \) is the amount of component \( i \) in the raw waste stream before material recycling and incineration per feed (kg/feed), a decision variable; \( Y_g \) is the maximum waste generation rate in this campus per day (kg/day); \( Y_f \) is the available capacity of incinerator in each feed (kg/feed); \( SC_i \) is the amount of waste component \( i \) incinerated (kg/feed), a decision variable; \( STDTemp_s \) is the SD of burning temperature of the primary or the secondary combustor (°C).

For material recycling constraint, only three components, including metal, paper, and plastics, have been considered to be recycled in this case. There are different recycling conditions among these components. Metal is completely recycled, and its recyclable ratio could reach 100%; the others are partly recyclable (e.g., paper has the recyclable ratio of 50% and plastic only a ratio of 20%).

\[
SR_i \leq S_i \times R_i \tag{17}
\]

\( Ri \) is the recyclable ratio of waste component \( i \) (%).

Polychlorinated dibenzo-p-dioxins and polychlorinated dibenzofurans (PCDD/Fs) emissions are a serious problem during the process of waste incineration.13 PCDD/Fs are generally formed both in the gas phase at temperature >600 °C and on the surface of the solid phase within the range of 400–225 °C.14,15 For suppressing the formation of PCDD/Fs on the solid phase, very rapid gas cooling has been commonly used in the stage after incineration. On the other hand, literature confirmed that PCDD/Fs are rapidly destroyed in a well-mixed gas phase at a temperature >700 °C.16 To reduce the amount of PCDD/Fs formed in incineration, the burning conditions should be maintained as the following conditions, including the temperature >850 °C, at least 2-sec detention time, and >6% oxygen supplied.17,18

\[
AVETemp_s \geq 850°C, (s = 1 or 2) \tag{18}
\]

\( AVETemp_s \) is the average burning temperature of the primary or secondary combustor (°C).

For the fuel demand constraint, the supplement of auxiliary fuels could be calculated as follows:

\[
W_{hot} \times \rho_{water} \times C_{p,water} \times \frac{T_h - T_c}{T_{op}} \\
Q_{fuel} = \frac{-H_{rec} \times FR \times \sum (SC_i \times EW_i)}{E_{fuel} \times EFF_r} \tag{19}
\]

\( Q_{fuel} \) denotes the amount of fuel supplied per hour (kg/hr); \( W_{hot} \) is the demand of hot water at 1 day (m³/day), and the hot water supplied per day is almost 25 m³ in this case; \( \rho_{water} \) is the density of water (kg/m³); \( C_{p,water} \) is the heat capacity of water (1 kcal/kg °C); \( E_{fuel} \) is the fuel energy (kcal/kg); \( H_{rec} \) is the efficiency of incineration with CHRS (%); \( EFF_r \) is the efficiency of auxiliary boiler system (%), and usually the temperature of water was heated.

## Page 6

from \( T_c \) to \( T_h \) (\( T_c = 20^\circ C \), \( T_h = 50^\circ C \) in this case); and \( Ew_i \) stands for the heating value of waste component \( i \) (kcal/kg).

For the manpower demand constraint, the manpower serving the job of classifying waste and recycling material was defined as follows:

\[
Q_{\text{man}} = \#\text{FLOOR} \times FR \times \left[ \left( \frac{FR \times \sum SC_i}{M_c} \right) + 1 \right] \tag{20}
\]

\( \#\text{FLOOR} \) represents a function that returns the greatest integer less than or equal to its argument. \( M_c \) is the ability of a person to manually classify waste and recycling material within 1 hour (\( M_c \) was defined as 200 kg/hr in this case).

Regarding the waste mass balance constraint, while determining the allocation of material recycling or waste incineration, the sum of quantity for each component must comply with the nature of waste composition; for example, the total amount of waste component \( i \) treated via a different process must be constrained within the range of \( WCM_i \).

\[
\frac{S_i}{\sum S_i} \times 100\% = WCM_i \tag{21}
\]

\( WCM_i \) is the mean value of a quantity with respect to component \( i \) contained in the raw waste (%). \( WCSd_i \) is the SD of a quantity with respect to the quantity of component \( i \) contained in the raw waste (%).

For heat loss limitation, in lieu of resource conservation, one must suppress the heat loss as much as possible. Both the efficiency of energy transfer (\( \eta_{\text{etr}} \)) and the efficiency of heat recovery (\( \eta_{\text{hrrec}} \)) should be above a desired level.

\[
H_{\text{rec}} = \eta_{\text{etr}} \times \eta_{\text{hrrec}} \tag{22}
\]

\[
\eta_{\text{etr}} \geq \lambda \tag{23}
\]

\[
\eta_{\text{hrrec}} \geq \gamma \tag{24}
\]

\( \lambda \) and \( \gamma \) depend on the requirements for energy efficiency.

For the nonnegativity constraint, every decision variable must be a nonnegative value. The nomenclature for the optimization model is available in the Appendix.

**RESULTS AND DISCUSSION**

**Preoptimization Analysis**

The investigation of waste incineration at the plant in question starts with the characterization of the combustion properties of the MSW. This is essential for analyzing the dynamics between waste recycling and energy recovery, and the physical compositions and moisture content of solid waste can be summarized in Table 1. The heating values of waste components, in Table 2, are also derived for inclusion in the process optimization. All of the parameter values adopted in this model are contained in Table 3.

Some empirical regression formulas with regard to combustion temperature, energy transfer (\( \eta_{\text{etr}} \)), and heat recovery (\( \eta_{\text{hrrec}} \)), to name a few, are calculated based on the observations of the incineration procedure. All of the coefficients of the empirical regression formulas are included in Table 4. The results demonstrate that waste components and moisture contents are, to various degrees, relative to the combustion state.

\[
\eta_{\text{rec}} = d_1 + \sum a_{11}SC_1 + \sum b_{11}OF_1 \tag{25}
\]

\[
\eta_{\text{etr}} = d_2 + \sum a_{21}SC_1 + \sum b_{21}OF_1 \tag{26}
\]

\[
AVETemp_1 = d_3 + \sum_{q=1}^{3} \sum a_{3q1}SC_1^q + \sum_{q=1}^{3} \sum b_{3q1}OF_1^q \tag{27}
\]

**Table 1.** The characteristics of waste composition.

| Waste Components and Moisture in Mixed Waste | Average Percent by Weight (%) |
|--------------------------------------------|-------------------------------|
| Paper                                      | 26.5                           |
| Plastic                                     | 25.7                           |
| Food                                        | 7.0                            |
| Textile and leather                          | 1.4                            |
| Wood                                         | 3.8                            |
| Metal and glass                              | 3.7                            |
| Moisture                                      | 31.9                           |

**Table 2.** The heating values of waste components.

| The Heating Value of Waste Component | Average Heating Values (kcal/kg as collected) |
|--------------------------------------|---------------------------------------------|
| \( Ew_1 \) (paper)                      | 3440                                       |
| \( Ew_2 \) (plastic)                     | 6425                                       |
| \( Ew_3 \) (food)                        | 1810                                       |
| \( Ew_4 \) (textile and leather)          | 4000                                       |
| \( Ew_5 \) (wood)                        | 3852                                       |

Source: U.S. Environmental Protection Agency.

## Page 7

Table 3. System parameter values used in the optimization model.

| System Parameter | Value Defined in This Case |
|-------------------|-----------------------------|
| \(C_f\)            | 15.9 NT$/kg                |
| \(C_m\)            | 30,000 NT$/month           |
| \(C_{fixed}\)      | 18,000 NT$/month (600 NT$/day) |
| \(C_{extra}\)     | 3000 NT$/month, °C (100 NT$/day, °C) |
| \(T_{op}\)          | 8 hr/day                   |
| \(OP_1\)          | 850 °C                     |
| \(OP_2\)          | 1000 °C                    |
| \(M_c\)          | 200 kg/hr                  |
| \(Y_g\)          | 1000 kg/day                |
| \(Y_r\)          | 35 kg/feed                  |
| \(E_{fuel}\)      | 10,000 kcal/kg             |
| \(EFFr\)         | 70%                        |
| \(W_{hot}\)       | 25 m³                       |
| \(\lambda\)         | 0.002                      |
| \(\gamma\)         | 0.45                       |

| Variable | Paper | Plastic | Food | Leather | Wood | Glass | Content |
|----------|-------|----------|------|---------|------|-------|---------|
| \(P_i\) (NT$/kg) | value | 1 | 4 | 0 | 0 | 0 | 10 | 0 |
| \(W_{Cm}\) (%) | value | 26.5 | 25.7 | 7 | 1.4 | 3.8 | 3.7 | 31.9 |
| \(W_{Cst}\) (%) | value | 11.8 | 10.5 | 7 | 1.4 | 3.4 | 3.7 | 12.3 |
| \(R_i\) (%) | value | 50 | 20 | 0 | 0 | 0 | 100 | 0 |
| \(Ew_i\) (kcal/kg) | value | 3440 | 6425 | 1810 | 4000 | 3852 | 0 | 0 |

\[AVETemp_2 = d_4 + \sum_{q=1}^{3} \sum a_{4q}SC_i^q + \sum_{q=1}^{3} \sum b_{4q}OF_i^q\]

(28)

\[STDTemp_1 = d_5 + \sum_{q=1}^{3} \sum a_{5q}SC_i^q + \sum_{q=1}^{3} \sum b_{5q}OF_i^q\]

(29)

\[STDTemp_2 = d_6 + \sum_{q=1}^{3} \sum a_{6q}SC_i^q + \sum_{q=1}^{3} \sum b_{6q}OF_i^q\]

(30)

in which \(SC_i\) is the amount of waste component \(i\) incinerated (kg/feed; \(i = 1\), paper; \(i = 2\), plastic; \(i = 3\), food; \(i = 4\), textile and leather; \(i = 5\), wood; \(i = 6\), metal and glass; \(i = 7\), moisture content); \(OF_1\) ( \(= \Sigma SC_i\)) feeding amount (kg/feed); \(OF_2\) ( \(= FR\)) feed rate (times/hr); and \(q\) is the order of \(SC_i\) and \(OF_i\) in the empirical regression formulas.

**Process Optimization Analysis**

The focus of the investigation is on how to simultaneously optimize waste recycling and energy recovery in a small-scale incinerator. The “best or feasible” solution can be found only if this incineration process complied with all of the constraints considered in the former process optimization model. Otherwise, the answer of optimization analysis could be “nonfeasible.” The LINGO software package was used as a solver. Table 5 shows that the range of feasible solutions becomes narrower as the moisture content rises. Eventually there is no feasible solution when the moisture content of raw waste is \(>31\%\). Clearly, the moisture is a critical factor in the process optimization, because the raw waste contains a high-moisture content (see Table 1). In the history of investigating combustion characteristics of waste material containing high moisture, studies showed that the combustion rate of volatile matter is reduced in proportion to moisture content. One explanation of this trend is to suppose that the high-moisture content causes high fluctuations of combustion state. Moreover, extra heating is needed to vaporize the remaining water of waste before combustion; thus, the extra fuel supplied may increase the cost of incineration. This inference is consistent with the optimization results showing a greater net expense as the moisture content reaches 30% than at moisture content closer to 20%, as shown in Table 6. Interestingly enough, the investigation found a contrary performance as the moisture content below 10%. Overall, it is recommended that moisture content be maintained between 10% and 20% after the implementation of material recycling.

The next part of the discussion focuses on material recycling and the impacts that plastics, paper, and metal play in the incineration practice. Based on current material recovery techniques, the maximum possible recyclable capture for plastic is 20%, for paper it is 50%, and for metal, a recovery percentage of 100% is achievable. In light of the optimization analyses for material recycling and energy recovery impact on incineration, summarized in Table 4, the optimal ratio of material recycling is clearly not constant, in that it is dependent on the moisture content. The results confirm metal as an ever-present recycling priority regardless of the moisture of the incoming waste. The priority for paper recycling falls and is only considered when the moisture is \(>20\%\), and, furthermore, plastic recovery is not necessary at that moisture content. The material recovery disparities between paper and plastic are perplexing, and this presents an opportunity to clarify this vagueness in detail.

## Page 8

Table 4. Coefficients of the empirical regression formulas.

| Variable | Coefficients | \(R^2\) |
|----------|---------------|--------|
| \(\eta_{\text{rec}}\) | \(d_1\) | \(a_{111}\) | \(a_{112}\) | \(a_{113}\) | \(a_{114}\) | \(a_{115}\) | \(a_{116}\) | \(a_{117}\) | \(b_{111}\) | \(b_{112}\) | -0.85 |
|          | -0.18 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.02 | 0.02 | -0.01 | 0.03 | |
| \(\eta_{\text{ter}}\) | \(d_2\) | \(a_{211}\) | \(a_{212}\) | \(a_{213}\) | \(a_{214}\) | \(a_{215}\) | \(a_{216}\) | \(a_{217}\) | \(b_{211}\) | \(b_{212}\) | -0.93 |
|          | 1.42 | -0.03 | -0.05 | -0.02 | -0.06 | -0.05 | -0.02 | -0.04 | 0.24 | -0.11 | |
| AVETemp\(_1\) | \(d_3\) | \(a_{311}\) | \(a_{312}\) | \(a_{313}\) | \(a_{314}\) | \(a_{315}\) | \(a_{316}\) | \(a_{317}\) | \(b_{311}\) | \(b_{312}\) | -0.90 |
|          | 1486.6 | -4.49 | 0 | 38.54 | 39.75 | -122.1 | -62.72 | -21.44 | 4.54 | -119.9 | |
|          | — | \(a_{321}\) | \(a_{322}\) | \(a_{323}\) | \(a_{324}\) | \(a_{325}\) | \(a_{326}\) | \(a_{327}\) | \(b_{321}\) | \(b_{322}\) | |
|          | — | -4.22 | -2.43 | -11.20 | -158.2 | 50.27 | 30.99 | 1.58 | 0 | 0 | |
|          | — | \(a_{331}\) | \(a_{332}\) | \(a_{333}\) | \(a_{334}\) | \(a_{335}\) | \(a_{336}\) | \(a_{337}\) | \(b_{331}\) | \(b_{332}\) | |
|          | — | 0.24 | 0.11 | 0.55 | 63.32 | -7.03 | -3.80 | -0.09 | 0.01 | 1.43 | |
| STDTemp\(_1\) | \(d_4\) | \(a_{411}\) | \(a_{412}\) | \(a_{413}\) | \(a_{414}\) | \(a_{415}\) | \(a_{416}\) | \(a_{417}\) | \(b_{411}\) | \(b_{412}\) | 0.74 |
|          | -154.5 | -36.1 | 0 | -22.24 | -53.36 | 162.5 | 68.57 | 30.38 | -18.23 | 57.31 | |
|          | — | \(a_{421}\) | \(a_{422}\) | \(a_{423}\) | \(a_{424}\) | \(a_{425}\) | \(a_{426}\) | \(a_{427}\) | \(b_{421}\) | \(b_{422}\) | |
|          | — | 9.16 | 2.73 | 11.34 | 172.2 | -75.73 | -17.17 | 0.29 | 0 | 0 | |
|          | — | \(a_{431}\) | \(a_{432}\) | \(a_{433}\) | \(a_{434}\) | \(a_{435}\) | \(a_{436}\) | \(a_{437}\) | \(b_{431}\) | \(b_{432}\) | |
|          | — | -0.38 | 0.07 | -0.62 | -60.76 | 13.42 | 1.81 | -0.01 | -0.01 | -0.77 | |
| AVETemp\(_2\) | \(d_5\) | \(a_{511}\) | \(a_{512}\) | \(a_{513}\) | \(a_{514}\) | \(a_{515}\) | \(a_{516}\) | \(a_{517}\) | \(b_{511}\) | \(b_{512}\) | 0.64 |
|          | 1387 | 252 | 0 | 29.89 | 22.41 | -103.2 | 74.17 | -42.87 | -82.52 | -0.87 | |
|          | — | \(a_{521}\) | \(a_{522}\) | \(a_{523}\) | \(a_{524}\) | \(a_{525}\) | \(a_{526}\) | \(a_{527}\) | \(b_{521}\) | \(b_{522}\) | |
|          | — | -26 | 5.53 | 6.42 | -44.05 | 108.3 | -20.84 | 9.53 | 0 | 0 | |
|          | — | \(a_{531}\) | \(a_{532}\) | \(a_{533}\) | \(a_{534}\) | \(a_{535}\) | \(a_{536}\) | \(a_{537}\) | \(b_{531}\) | \(b_{532}\) | |
|          | — | 1.03 | -0.19 | -0.46 | 30.11 | -17.57 | 2.85 | -0.274 | 0.02 | -0.07 | |
| STDTemp\(_2\) | \(d_6\) | \(a_{611}\) | \(a_{612}\) | \(a_{613}\) | \(a_{614}\) | \(a_{615}\) | \(a_{616}\) | \(a_{617}\) | \(b_{611}\) | \(b_{612}\) | 0.85 |
|          | 157.7 | 16.83 | 0 | 25.43 | 152 | -59.36 | 6.93 | 55.99 | -2.26 | -177 | |
|          | — | \(a_{621}\) | \(a_{622}\) | \(a_{623}\) | \(a_{624}\) | \(a_{625}\) | \(a_{626}\) | \(a_{627}\) | \(b_{621}\) | \(b_{622}\) | |
|          | — | 3.51 | 3.63 | 3.68 | -141 | 70.11 | 21.85 | -1.28 | 0 | 0 | |
|          | — | \(a_{631}\) | \(a_{632}\) | \(a_{633}\) | \(a_{634}\) | \(a_{635}\) | \(a_{636}\) | \(a_{637}\) | \(b_{631}\) | \(b_{632}\) | |
|          | — | -0.17 | -0.12 | -0.28 | 39.4 | -12.88 | -2.84 | 0 | -0.02 | 2.45 | |

Interactive Analysis of Waste Recycling and Energy Recovery

To test the significance of maintenance costs in the optimization, two comparisons are evaluated based on either considering or neglecting said costs. Condition I purports a cost formula designed in the initial process optimization model. Condition II neglects the cost of maintenance; and the cost formula was revised as eq 31:

The total cost of Condition II: \(C_t = C_1 + C_2\) (31)

where \(C_t\) is the total cost (NT$/day), \(C_1\) is the fuel cost, and \(C_2\) is the manpower cost.

Figure 2 demonstrates several sensitivity analysis curves with respect to various moisture contents. The performance of Condition II is more stable than that of Condition I in terms of net expense (see Figure 2a). It is noteworthy to mention that the amounts of fuel supplied in Conditions I and II are very similar. This reveals that these two conditions make no obvious difference in fuel costs (see Figure 2b). To examine which factor marshals the difference in net expenses between Conditions I and II, a check into the performance of combustion temperatures was in order, and the observations are seen in Figure 2c and 2 days. There is an obvious divergence of combustion temperatures between Conditions I and II, specifically when the moisture content

Table 5. Optimization analyses based on different moisture contents.

| Moisture Content (%) | 10 | 20 | 30 | >31 |
|----------------------|----|----|----|----|
|                      | Feasible | Nonfeasible | Feasible | Nonfeasible | Feasible | Nonfeasible |
| The ratio of plastic recycling (%) | 0-20 | 0-20 | 0-20 | 0-20 | 0-20 | 0-20 |
| The ratio of paper recycling (%) | 0-50 | 0-15 | 15

## Page 9

Table 6. Optimal management of waste incineration with material and energy recovery.

| Moisture Content (%) | 5  | 10 | 20 | 30 |
|----------------------|----|----|----|----|
| The minimum net expense (NT$/day) | 11,577 | 4992 | 1939 | 18,300 |
| The optimal ratio of plastic recycling (%) | 20 | 20 | 0 | 0 |
| The optimal ratio of paper recycling (%) | 0 | 0 | 32 | 45 |
| The optimal ratio of metal recycling (%) | 82 | 21 | 35 | 49 |

Note: The above analyses are based on the recyclable ratio of plastic at 20%, for paper at 50%, and for metal at 100%.

lies <10%. Moreover, both the primary and secondary chamber temperature would surpass the ideal condition with moisture content <10%. This phenomenon explains a sharp increase in the net expense of Condition I when the moisture falls below 10%, although such change does not occur for Condition II. On the other hand, the highest net expense occurs at 30% moisture content that is not only because of the larger fuel cost, but also because of the high maintenance costs combined with a secondary chamber operating at a temperature lower than the ideal condition, as portrayed in Figure 3. Generally speaking, it is not necessary to dry the waste if the moisture content was <10%. For suppressing high-maintenance costs, an incinerator manager should best avoid nonideal combustion temperature conditions (too high or too low) and needs to control the moisture content of solid waste within a 10–20% range.

The ensuing portion of analysis will focus on the process optimization response to different measures of material recycling. Initial results show that recycling income is not sufficient to contribute a strong cost savings to the net expense. The point at issue is whether the conflict between the material and energy recovery objectives are too entrenched, so that finding any improvement in waste incineration via material recycling seems unfeasible. This conundrum drives a series of sensitivity analyses with an emphasis on the effects of varying plastic, paper, and metal recycling. After changing the recyclable ratio of the three waste components, responses to

Figure 2. System sensitivities accompany different moisture conditions: (a) net expense vs. moisture content, (b) demand of fuel supplied vs. moisture content, (c) combustion temperature of primary chamber vs. moisture content, and (d) combustion temperature of secondary chamber vs. moisture content.

## Page 10

the net expense, fuel demand, and primary and secondary chamber combustion temperature were observed. To isolate consequences of waste moisture, the following analyses are run at a fixed (10%) content.

Metal recovery is worth encouraging, because there is no obvious increase on the net expense, and the combustion state holds steady with changes in the recycling ratio presented in Figure 4. Conversely, a high recycling ratio for paper and plastic is in vain, because in the absence of these materials, a lack of thermal energy for supporting incineration will bring a need to supplement the process with auxiliary fuels. In addition to greater fuel costs, the maintenance cost associated with high levels of recycling paper and plastic (e.g., >60%) will be high priced on account of inconsistent (too high or low from the ideal) combustion temperatures.

There are a number of interactions between paper recycling and plastic recycling that reveal net expense savings. For example, fuel costs decrease when paper recycling increases from 0 to 70%, and, in contrast, the fuel costs always increase despite the extent of plastic recycling. Tests show that the benefits from improving the combustion state will offset the increase in fuel cost only when recycling plastic. When above-ideal temperatures occur, plastic recycling may remove excess energy and alleviate the fluctuation of combustion state. According to a comparison study between product yields for combustion of different refuse, the amount of volatiles emitted by plastics is higher than that generated by paper. Clearly plastics have a high percentage of carbon not completely decomposed during the combustion; contrary to the performance of plastic, lignocellulosic refuse (e.g., paper) has a higher transformation of carbon oxides. Plastic recycling indirectly reduces the amount of volatiles into the secondary chamber and, therefore, decreases the temperature of the secondary chamber, a behavior displayed in Figure 4d.

The moisture content of paper is generally higher than that of discarded plastics and metal. Additionally, paper may absorb significant quantities of moisture when it is mixed together with food waste. For this reason, the moisture of the waste would decrease by recovering more paper, because it has excellent absorbent qualities. This inference is consistent with the performance seen on the primary chamber temperature via recycling paper confirmed in Figure 4c.

**CONCLUSIONS**

The work confirms that there is significant interplay between material recycling and energy recovery. Aside from a numerical (nonlinear programming) means to reach strategic incineration conditions with respect to cost benefit values, what is most striking is an ability to reconcile material recycling within an energy recovery process. In order for the incinerator to function at ideal conditions, the essential management practices are presented in this paper to assure optimality between a set of complicated goals. Although different regimes of recycling effort are explored for various key materials, the monetary return for recycling metal and its ability to show no interference with the incineration process makes metal recovery a constant priority. When high-waste moisture levels dominating plastic recovery is not compulsory, recycling paper would alleviate the extra maintenance and fuel costs from incinerating material that is too damp. Plastic recycling is critical when facing critically high-chamber temperatures, because it removes an excess energy source. In all, it is clear that material recycling is not a hindrance to the energy recovery process and that following scenario-based and selective material recovery recommendations

## Page 11

may be the most environmentally sound practice. Future work should probably provide an assessment for the uncertainty/limitation of the reported results in the real-world application.

**NOMENCLATURE**

**Definition of System Parameters**

\(C_f\) = unit fuel cost (NT\$/kg).

\(C_m\) = unit manpower cost (NT\$/month).

\(C_{\text{fixed}}\) = the essential expense of maintenance (NT\$/month).

\(C_{\text{extra}}\) = the extra maintaining cost because of extraordinary burning state (NT\$/month).

\(T_{\text{op}}\) = the operating time of incinerator each day (hr/day).

\(OP_s\) = the operating temperature of \(s^{th}\) chamber suggested by the designer (℃).

\(M_c\) = the capacity of classifying waste and recycling material by one person (kg/hr).

\(Y_g\) = the maximum waste generation rate in this campus per day (kg/day).

\(Y_f\) = the available capacity of incinerator in each feed (kg/feed).

\(P_i\) = the recycling income from waste component \(i\) (NT\$/kg).

\(Wcm_i\) = the mean value of quantity with respect to component \(i\) contained in the raw waste (%).

\(Wcsd_i\) = the SD of quantity with respect to component \(i\) contained in the raw waste (%).

\(R_i\) = the recyclable ratio of component \(i\) in the waste stream at each feed (%).

\(Ew_i\) = unit energy of waste component \(i\) (kcal/kg).

\(E_{\text{fuel}}\) = unit energy of fuel (kcal/kg).

\(EFFr\) = heat recovery efficiency of auxiliary boiler system (%).

\(W_{\text{hot}}\) = the demand of hot water at 1 day (m\(^3\)).

\(\lambda\) = the maximum tolerance of heat variance.

\(\gamma\) = the minimum required level of heat transference.

**Figure 4.** System sensitivities accompany different material recyclable ratio (the moisture content is fixed at 10%): (a) net expense vs. the recyclable ratio, (b) demand of fuel supplied vs. the recyclable ratio, (c) combustion temperature of primary chamber vs. the recyclable ratio, (d) combustion temperature of secondary chamber vs. the recyclable ratio.

## Page 12

Definition of Decision Variables  
\(C_t\) = the total expense (NT\(^\text{th}\)/day).  
\(B_t\) = the benefit from material recycling (NT\(^\text{th}\)/day).  
\(Q_{\text{fuel}}\) = fuel supplied per hour (kg/hr).  
\(Q_{\text{man}}\) = manpower demand per hour (man/hr).  
\(FR\) = feed rate (times/hr).  
\(S_1\) = the amount of component \(i\) in the raw waste stream before material recycling and incineration on each feed (kg/feed), (i = 1, paper; i = 2, plastic; i = 3, food; i = 4, textile and leather; i = 5, wood; i = 6, metal and glass; i = 7, moisture content).  
\(SR_1\) = optimal recovery part of waste component \(i\) at each feeding period (kg).  
\(SC_1\) = optimal incineration part of waste component \(i\) at each feeding period (kg).  
\(H_{\text{rec}}\) = the efficiency of heat recovery at each feeding interval (%).  
\(AVET_{\text{mp}}\) = the average of burning temperature in the \(s^\text{th}\) combustion chamber (°C).  
\(STDT_{\text{mp}}\) = the variance of burning temperature in the \(s^\text{th}\) combustion chamber (°C).  
\(\eta_{\text{etr}}\) = the efficiency of energy transfer (%).  
\(\eta_{\text{threc}}\) = the efficiency of heat recovery (%).  

### REFERENCES

1. Chung, S.S.; Poon, C.S. Evaluating Waste Management Alternatives by the Multiple Criteria Approach; *Resour. Conserv. Rec.* 1996, 17, 189-210.  
2. Lanoir, D.; Trouve, G.; Delfosse, L.; Froelich, D.; Kassamaly, A. Physical and Chemical Characterization of Automotive Shredder Residues; *Waste Manage. Res.* 1997, 15, 267-276.  
3. Sonesson, U.; Bjorklund, A.; Carlsson, M.; Dalemo, M. Environmental and Economic Analysis of Management Systems for Biodegradable Waste; *Resour. Conserv. Rec.* 2000, 28, 29-53.  
4. Lidgate, D. The Effect on the Environment of Electricity Privatization; *Eng. Sci. Educ. J.* 2000, 9, 93-95.  
5. Vaccani, A.C. The Evolving Japanese Market for New Environmental Technologies; *The ISWA Yearbook*; Earthscan Publications Ltd.: London, UK, 1998, 30-39.  
6. Jakobsen, J.B.; Bruun, N.O. Minimization of the Environmental Impact from Waste Incineration; *The ISWA Yearbook* 1998, 40-41.  
7. Bernyi, E.B.; Gould, R.N. 1993–1994 Resource Recovery Yearbook; Governmental Advisory Associates: New York, 1994.  
8. Ghaffar, M.A. The Energy Supply Situation in the Rural Sector of Pakistan and the Potential of Renewable Energy Technologies. *Renew. Energ.* 1995, 6, 941-976.  
9. Chen, W.H.; Waste Burning and Heat Recovery Characteristic of a Small Mass Burn Incineration System; *J. Air & Waste Manage. Assoc.* 2003, 53, 136-142.  
10. Chen, W.H.; Chen, J.C. Combustion Characteristic and Energy Recovery of a Small Mass Burn Incinerator; *Int. Comm. Heat Mass Transfer* 2001, 28, 299-310.  

11. Lopez, L.; Blanco, J.M.; Bonilla, J.J.; Baeza, S.; Sala, J.M. Determination of Energy and Exergy of Waste Heat in the Industry of the Basque Country; *Appl. Therm. Eng.* 1998, 18, 187-197.  
12. Wark, K. Thermodynamics, 4th ed.; McGraw-Hill: New York, NY, 1983; p 1249.  
13. Oh, J.E.; Lee, K.T.; Lee, J.W.; Chang, Y.S. The Evaluation of PCDD/FS From Various Korean Incinerators; *Chemosphere* 1999, 38, 2097-2018.  
14. Halasz, A.; PCDD/fs Emission Control by Intermediate Dust Removal at Medical Waste Incinerators; *Waste Manage. Res.* 1996, 14, 3-14.  
15. Stanmore, B.R. Modeling the Formation of PCDD/f in Solid Waste Incinerators; *Chemosphere* 2002, 47, 565-573.  
16. Gullett, B.K.; Seeker, R. *Chlorinated Dioxin and Furan Formation, Control and Monitoring*; available at http://www.epa.gov/ttnatw01/iccr/dirsa/dioxinpr.pdf (accessed July 28, 2005).  
17. Zimmermann, R.; Blumenstock, M.; Heger, H.J.; Schramm, K.W.; Kettrup, A.; Emission of Non-Chlorinated and Chlorinated Aromatics in the Flue Gas of Incineration Plants During and After Transient Disturbances of Combustion Conditions: Delayed Emission Effects; *Environ. Sci. Technol.* 2001, 35, 1019-1030.  
18. McKay, G. Dioxin Characterization, Formation and Minimization During Municipal Solid Waste (MSW) Incineration: Review; *Chem. Eng. J.* 2002, 86, 343-368.  
19. Forecasts of the Quantity and Composition of Solid Waste; Final Report to the U.S. Environmental Protection Agency; International Research and Technology Corporation: Washington, DC, 1980.  
20. LINGO 8.0 Manual; LINDO: Chicago, IL, 2000.  
21. Saito, M.; Amagai, K.; Ogiwara, G.; Arai, M. Combustion Characteristics of Waste Material Containing High Moisture; *Fuel* 2001, 80, 1201-1209.  
22. Garcia, A.N.; Esperanza, M.M.; Font, R. Comparison between Product Yields in the Pyrolysis and Combustion of Different Refuse; *J. Anal. Appl. Pyrolysis* 2003, 68–69, 577–598.  
23. Niessen, W.R.; Chansky, S.H.; Field, E.L.; Dimitriou, A.N.; La Mantia, C.R.; Zinn, R.E.; Lamb, T.J.; Sarofim, A.S. *System Study of Air Pollution from Municipal Incineration;* Contract CPA 22–69-23; U.S. Department of Health Education and Welfare, National Asian Pacific Center on Aging: Seattle, WA, 1970.  

### About the Authors

Jeng-Chung Chen is an associate professor in the Department of Environmental Engineering and Science at the Fooyin University. Ni-Bin Chang is a professor in the Department of Civil and Environmental Engineering at University of Central Florida. Wei-Hsin Chen is a professor in the Department of Environmental Engineering and Science at the Fooyin University. Eric Davila is a research coordinator at the Lrano Grande Center for Research and Development. Cheng-Hsien Tsai is an assistant professor in the Department of Chemical Engineering at National Kaohsiung University of Applied Sciences. Address correspondence to: Ni-Bin Chang, Department of Civil and Environmental Engineering, University of Central Florida, Orlando, FL 32816; phone: +1-407-754-7521; fax: +1-407-542-5396; e-mail: nchang@mail.ucf.edu.

