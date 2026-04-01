## Page 1

Optimisation of biomass waste to energy conversion systems for rural grid-connected applications

R. Namuli a,*, B. Jaumard b, A. Awasthi c, P. Pillay a

a Department of Electrical and Computer Engineering, Concordia University, 1515 St. Catherine West, S-EV005139, Montreal, Quebec, Canada H3G 2W1
b Department of Computer Science and Software Engineering, Concordia University, Montreal, Quebec, Canada
c Concordia Institute of Information Systems Engineering, Concordia University, Montreal, Quebec, Canada

H I G H L I G H T S

► Maximum revenue from biomass waste system using Tabu Search optimisation.
► System for 500 cows has 150 hp engine set, 1350 m\(^3\) digester and 133 kW boiler.
► Better utilisation of installed capacity can lead to 48% more cost savings.

A R T I C L E I N F O

Article history:
Received 19 November 2011
Received in revised form 25 April 2012
Accepted 4 June 2012
Available online 23 July 2012

Keywords:
Biomass waste
Energy conversion
Tabu Search
Optimisation

A B S T R A C T

Several rural farms have installed anaerobic digestion systems as manure management systems. Such systems are also used to provide electricity and heating. In these systems, biogas is generated from anaerobic digestion of biomass waste and combusted in a boiler and an engine-generator set, to produce heat and electricity respectively. This paper calculates the size and mode of operation of a biomass waste to energy conversion system that would result in maximum revenue for a given herd size. A Tabu Search optimisation technique is used. A number of equally good solutions are generated. These solutions are plotted on a Pareto front and the best solution is defined as one that lies on this Pareto front. Optimisation of a biomass waste to energy conversion system reduces reliance on electricity from the grid. It also reduces reliance on the use of propane or other fossil fuels for heating.

© 2012 Elsevier Ltd. All rights reserved.

1. Introduction

Several rural farms around the world have installed anaerobic digestion systems as manure management systems. Such systems are also used to generate electricity and heat. Problems faced with existing systems stem from poor sizing and operation of the biomass waste to energy conversion systems. The objective of the optimisation being carried out is to determine the maximum revenue that can be obtained from these systems, for a given herd size. Revenue is maximised by optimal sizing and operation of the system. This minimises production of excess biogas and also reduces capital costs and the payback period. Maximisation of revenue from such a system will be a result of savings from avoided usage of grid electricity, revenue from selling electricity to the grid and savings from reduced heating costs.

The work is motivated from farms that have faced the problems in the implementation of these systems. Clover Hill Dairy had to upgrade to a 300 kW engine-generator set because of production of excess biogas [1]. Green Valley Dairy [1], Lamb Farms [2], Sunnyside Farms [3] and Swiss Valley Farms [4] flared excess biogas generated. A.A. Dairy farm installed a biomass waste to energy conversion system at a cost of USD 363,000 [5]. The system's estimated payback period was 6 years [6]. Sheland Farms spent USD 1,320,968 [7] on their biomass waste to energy conversion system that had an estimated payback period of 16 years [8]. The Klaesi Brothers Farm has a biomass waste to energy conversion system that cost CAD 290,000 and had a payback period of 10 years [9].

A Tabu Search technique (see [10,11]) is used for optimisation. The Tabu Search technique has not been applied before for optimisation of biomass to energy conversion systems. In [12], mixed integer linear programming was used to optimise the utilisation of waste heat from industries. An evolutionary strategy was used to determine the optimal choice of compressor power ratings, effluent mass flow rate and volume of storage tanks in a heat pump system in [13]. In [14], genetic algorithms and sequential quadratic programming were used to optimise a multi-biomass tri-energy

## Page 2

supply system. In [15], the energy production process for a biomass based system was optimised using mixed integer linear programming and mixed integer non-linear programming. The Tabu Search technique was chosen for two reasons: (i) the biomass waste to energy conversion system has a very large solution space and (ii) the system is complex and computationally demanding. Variables that impact on the objective function are used, in the optimisation. The solution space has a total of 1,261,656 variables. Although the variables are discrete, the problem cannot be solved by enumeration of potential solutions due to the large number of combinations of variables.

In addition, the optimisation problem being solved is a non-linear constrained problem. The system comprises of functions used to determine the electricity and heat generated.

The problem is computationally complex and has many local optima. The problem is therefore better suited to a heuristic approach of problem solving [16]. The choice of which heuristic to use was between population based heuristics like genetic algorithms, and trajectory based heuristics like Tabu Search. In population based heuristics a whole set of solutions is updated simultaneously, whereas in trajectory based heuristics single solutions are evaluated and updated [16]. Population based heuristics are more efficient with regard to exploring the whole space [16], however they are computationally expensive.

Trajectory based heuristics are more suited to computationally demanding problems. The Tabu Search technique was chosen in particular because it is good for exploring a discrete search space with a finite set of neighbouring solutions [16]. This is the case for the optimisation problem being solved.

The optimisation technique of this paper is an improvement on research work done so far in solving optimisation problems of biomass energy conversion systems. The other sections of this paper give details of the use of the Tabu Search technique. Section 2 of the paper describes the biomass waste to energy conversion system. Section 3 explains the choice of the optimisation technique. The results of the optimisation are given in Section 4, and Section 5 is on conclusions arrived at.

2. Description of models of the biomass waste to energy conversion system

This section describes the biomass waste to energy conversion system being optimised. A system diagram of the biomass waste to energy conversion system is shown in Fig. 1. The system model consists of a digester, a lagoon, an internal combustion engine, an induction generator, a boiler, a propane tank, a heat exchanger and the electricity grid. The source of biomass waste is dairy farm manure. Manure is stored in a lagoon that allows for variation of flow into the digester. Biogas is generated from the anaerobic digestion of the manure in the digester and combusted in an internal combustion engine to generate torque. The torque is applied to an induction generator to produce electricity. Some of the biogas generated is combusted in a boiler to produce heat. The exhaust heat from the internal combustion engine is captured by a heat exchanger. A propane tank is included in the system to provide a backup fuel supply. This is in the event that biogas generated is insufficient to run both the generator and the boiler, to meet the heating demand. The electricity grid connection is included since excess electricity can be sold to the grid or electricity can be obtained from the grid. The digester requires heating, which is obtained from the system. The following is a description of the modeling of the components of the biomass waste to energy conversion system.

A plug flow digester is used. It is modeled as four continuous stirred tank reactors [17,18]. A mass balance analysis is carried out on each of the waste components in the digester. The waste components undergo disintegration, hydrolysis, bacterial death, acidogenesis, acetogenesis or methanogenesis.

Disintegration, hydrolysis and bacterial death are each expressed by:

\[
r = kX_a \text{ kgCOD/m}^3/\text{day},
\]  

(1)

where \(r\) is the rate of accumulation of particulate substrate, \(X_a\) is the concentration of active biomass and \(k\) is a first order rate coefficient. \(\text{kgCOD/m}^3\) is the chemical component base unit used to model the anaerobic digestion process [17]. COD is the mass of oxygen required to completely oxidise a given organic compound. Acidogenesis, acetogenesis and methanogenesis are each expressed by:

\[
\rho = k_mSX_aI/(K + S) \text{ kgCOD/m}^3/\text{day},
\]  

(2)

where \(S\) is the concentration of the substrate, \(K\) is the concentration of the substrate giving one-half the maximum rate of substrate utilisation, \(\rho\) is the rate of substrate utilisation, \(k_m\) is the maximum specific rate of substrate utilisation and \(I\) is a modifier that describe the inhibition of the reactions.

Eqs. (1) and (2) are used to formulate the mass balance equations of the anaerobic digestion process as:

\[
\frac{dS_{\text{liq}}}{dt} = \frac{q_{\text{im}}S_{\text{in}} - q_{\text{out}}S_{\text{liq}}}{V_{\text{liq}}} + \rho v \text{ kgCOD/m}^3/\text{day},
\]  

(3)

\[
\frac{dS_{\text{gas}}}{dt} = -\frac{q_{\text{gas}}S_{\text{gas}}}{V_{\text{gas}}} + \rho \frac{V_{\text{liq}}}{V_{\text{gas}}} \text{ kgCOD/m}^3/\text{day},
\]  

(4)

where \(S_{\text{liq}}\) is the liquid components concentration, \(q_{\text{im}}\) is the volume flow rate of manure influent, \(S_{\text{in}}\) is the concentration of manure influent, \(q_{\text{out}}\) is the volume flow rate of manure effluent, \(V_{\text{liq}}\) is the volume of liquid in the digester, \(\rho\) is the rate of substrate utilisation, \(v\) is the stoichiometric coefficient, \(S_{\text{gas}}\) is the biogas components concentration, \(q_{\text{gas}}\) is the volume flow rate of biogas in the digester and \(V_{\text{gas}}\) is the volume of biogas in the digester. The mass flow rate of biogas is required for determination of energy converted to heat and electricity. This is calculated from the volume flow rate (4) and the density of the biogas. The density of the biogas is calculated from the pressure of the biogas, using the ideal gas law. The pressure of the biogas is the sum of the partial pressures of the biogas components and water vapour in the head space of the digester. The ideal gas law is also used to calculate the partial pressures of the biogas components. The partial pressure of the water vapour is calculated by:

\[
p_{\text{gas,H}_2\text{O}} = 0.0313 \exp(17.75(T - 298)/T) \text{ bar},
\]  

(5)

where \(p_{\text{gas,H}_2\text{O}}\) is the partial pressure of water vapour and \(T\) is the temperature of the biogas. In addition to the mass flow rate of the biogas, the air–fuel ratio and the LHV (Lower Heating Value) of the biogas are required to calculate torque and exhaust heat generated in the internal combustion engine.

The air–fuel ratio of biogas is computed by:

\[
AF = 4.76(2x_1 + 0.5x_3)M_{\text{air}}/M_{\text{biogas}},
\]  

(6)

where \(AF\) is the air–fuel ratio of the biogas, \(x_1\) and \(x_3\) are the molar fractions of \(CH_4\) and \(H_2\) respectively, \(M_{\text{air}}\) is the molecular mass of a standard composition of dry air and \(M_{\text{biogas}}\) is the molecular mass of the biogas.

The heat of combustion of the reactants in the digester is used to compute the LHV of biogas as:

\[
LHV_{\text{biogas}} = hrp/M_{\text{biogas}} \text{ kJ/kg},
\]  

(7)

where \(LHV_{\text{biogas}}\) is the Lower Heating Value of biogas, \(hrp\) is the heat of combustion of the reactants in the digester and \(M_{\text{biogas}}\) is the molecular mass of biogas.

## Page 3

The torque generated is applied to an induction generator to produce electricity. The induction generator ratings used in the optimisation are matched with internal combustion engines of similar ratings. The internal combustion engine models are obtained from the ADVISOR software. The John Deere natural gas engine model contained in the ADVISOR software is used to calculate engine power ratings that match the different induction generator ratings. A fuel use map is given in the ADVISOR software. This map gives fuel use at corresponding torque and speed. A user is able to change the torque scale to obtain fuel use for engines of different power ratings. This is because the ADVISOR software specifies the maximum torque at each speed. The user can specify the maximum torque at a required speed in order to match the required induction generator rating. ADVISOR software redefines the torque scale based on the maximum torque specified.

The redefined torque scale, the mass flow rate of the biogas, the LHV of the biogas, the air–fuel ratio of the biogas and the engine speed are interpolated to obtain the torque output. The torque output is used in an induction machine model to calculate the electricity output. The induction machine model is simulated [19] using:

\[
v_{sd} - R_i i_{sd} + \omega_d (L_i i_{sq} + L_m i_{rq}) - L_m \frac{di_{rd}}{dt} = L_s \frac{di_{sd}}{dt} \quad \text{V}, \tag{8}
\]
\[
v_{sq} - R_i i_{sq} - \omega_d (L_i i_{sd} + L_m i_{rd}) - L_m \frac{di_{rq}}{dt} = L_s \frac{di_{sq}}{dt} \quad \text{V}, \tag{9}
\]
\[
v_{rd} - R_i i_{rd} + \omega_d A (L_m i_{sq} + L_r i_{rq}) - L_m \frac{di_{sd}}{dt} = L_r \frac{di_{rd}}{dt} \quad \text{V}, \tag{10}
\]
\[
v_{rq} - R_i i_{rq} - \omega_d A (L_m i_{sd} - L_r i_{rd}) - L_m \frac{di_{sq}}{dt} = L_r \frac{di_{rq}}{dt} \quad \text{V}, \tag{11}
\]
\[
P_{mech} = v_{sd} i_{sd} + v_{sq} i_{sq} \quad \text{W}, \tag{12}
\]

where \( v_{sd}, v_{sq}, v_{rd} \) and \( v_{rq} \) are \( dq \) voltages, \( i_{sd}, i_{sq}, i_{rd} \) and \( i_{rq} \) are \( dq \) currents, \( \omega_d \) is the instantaneous speed of the \( dq \) winding, \( \omega_d A \) is the instantaneous speed of the \( dq \) winding with respect to the rotor axis, \( P_{mech} \) is the output power of the induction machine, \( R_s \) is the stator winding resistance, \( R_r \) is the rotor winding resistance, \( L_m \) is the stator magnetizing reactance, \( L_s \) is the stator leakage inductance and \( L_r \) is the rotor leakage inductance.

The exhaust heat captured by the heat exchanger is calculated as:

\[
Q_{HEX} = \eta_{HEXeff} m_{exh} cp_{exh} (T_{exh} - T_{water}) \quad \text{W}, \tag{13}
\]

where \( Q_{HEX} \) is the heat from the heat exchanger, \( \eta_{HEXeff} \) is the efficiency of the heat exchanger, \( m_{exh} \) is the mass flow rate of the exhaust from the internal combustion engine, \( cp_{exh} \) is the specific heat capacity of the exhaust from the internal combustion engine, \( T_{exh} \) is the temperature of the exhaust from the internal combustion engine, \( T_{water} \) is the temperature of water in the heat exchanger.

It is assumed that a dual fuel boiler is used. The heat output of the boiler is obtained by:

\[
Q_{boiler} = (u_1 LHV_{propane} + u_2 m_{biogas} LHV_{biogas}) \eta_{boiler} \quad \text{W}, \tag{14}
\]

where \( Q_{boiler} \) is the heat output of the boiler, \( u_1 \) is the variable mass flow rate of backup propane, \( LHV_{propane} \) is the Lower Heating Value of propane, \( u_2 \) is the variable biogas sharing ratio, \( m_{biogas} \) is the mass flow rate of biogas from the digester, \( LHV_{biogas} \) is the Lower Heating Value of biogas and \( \eta_{boiler} \) is the efficiency of the boiler.

The total heat output of the biomass waste to energy conversion system, \( y_2 \) is the sum of the boiler's and the heat exchanger's outputs.

A monthly heating demand profile is generated based on the number of cows. Heating demand on dairy farms comprises of space heating needs of the milking parlour, hot water for cleaning, and the digester's heating requirements. The space heating needs of the milking parlour are estimated using the software HOT2000 from Natural Resources Canada. The software takes into consideration the monthly variation in temperature. Weather data from Binghamton weather station in New York state is used for space heating needs estimation. This is the closest weather station to the sample farm used in the case study. Hot water needs are estimated from studies carried out on milking parlour heating needs of dairy farms [20,21]. The digester's heating requirement is modeled based on the heat losses from the walls, roof and floor of the digester. The heat required to raise the temperature of influent manure to the operating temperature of the digester is also included.

The boiler rating is determined from the heat demand by:

## Page 4

b_r = max(d_h) - Q_HEX + δ_b W, (15)

where b_r is the boiler rating, max (d_h) is the maximum heat demand, Q_HEX is the heat exchanger output that corresponds to the maximum heat demand and δ_b is an allowance for the boiler rating.

Electrical energy demand is obtained from a typical dairy farm in New York State [6].

The modeling of the components of the biomass waste to energy conversion system has been described in this section. The optimisation methodology is described next in Section 3.

3. Optimisation technique

This section describes the formulation of the optimisation problem. The objective function, the optimisation variables, inputs, outputs and parameters are defined. The optimisation strategy is also described.

3.1. Objective function

The objective of the optimisation is to maximise revenue from a biomass waste to energy conversion system for a given herd size. The objective function is expressed as:

\[
z = \min(C_{\text{capital}} + C_{\text{propane}} - C_{\text{incentives}} + C_{\text{grid_electricity}}),
\] (16)

where z is the minimal cost, C_{\text{capital}} is the capital cost amortized monthly, C_{\text{propane}} is the monthly cost of backup propane, C_{\text{incentives}} is the value of incentives given monthly for generation of renewable energy and C_{\text{grid_electricity}} is the monthly cost of electricity obtained or sold to the grid.

3.2. Optimisation variables, inputs, outputs and parameters

The four variables selected for use in the optimisation are given in Table 1 and shown in Fig. 1.

The maximum value of backup propane mass flow rate (u_1) is obtained from the propane flow rate that meets the maximum heat demand when the boiler is combusting propane only, and when the system is operating at the maximum digester volume flow rate. This is because heating is required to raise the temperature of influent manure to the operating temperature of the digester. The biogas sharing ratio (u_2) is the ratio of biogas sent to the boiler. In selection of the maximum value of the biogas sharing ratio, it is ensured that biogas is sent to the engine for electricity generation at all times. The ratings of the induction generator (u_3) are based on induction generators currently operational on dairy farms. The maximum value of the digester volume flow rate (u_4) is determined using:

\[
u_4^{\text{max}} = \frac{\nu_{\text{in}}(n_{\text{days\_max}} + n_{\text{lagoon\_storage}})}{n_{\text{days\_max}}} \frac{\text{m}^3}{\text{day}}
\] (17)

where u_4^{\text{max}} is the maximum digester volume flow rate, ν_{\text{in}} is the volume flow rate of manure from the cows, n_{\text{days\_max}} is the maximum number of days in a month and n_{\text{lagoon\_storage}} is the initial lagoon storage capacity in days. The volume flow rate of manure from the cows is determined from [22].

The inputs and outputs of the system model are given in Table 2 and shown in Fig. 1.

Table 1
Variables of the optimisation.

| Variable | Range |
|----------|-------|
| u_1 Backup propane mass flow rate | 0–0.0036 kg/s |
| u_2 Biogas sharing ratio | 0–0.99 |
| u_3 Induction machine rating | 10, 20, 50, 150, 200, 250 hp |
| u_4 Digester volume flow rate | 0–59 m³/day |

Table 2
Inputs and outputs of the optimisation.

| Input/output | Description |
|--------------|-------------|
| d_h          | Input heating demand (kW) |
| d_c          | Input electricity demand (kW) |
| ν_h          | Input volume flow rate of manure (m³/day) |
| y_1         | Output electricity generated (kW) |
| y_2         | Output heat generated (kW) |
| b_r         | Output boiler rating (kW) |

Table 3
Parameters of the optimisation.

| Parameter | Description | Value |
|------------|-------------|-------|
| n_days_max  | Maximum days in a month | 31 days |
| n_ligoon_storage | Initial lagoon storage capacity | 35 days |
| n_max_stop  | Number of iterations for stopping condition | 150 iterations |
| δ_b         | Boiler rating allowance | 10 kW |
| δ_h         | Heating demand allowance | 15 kW |
| C_cap_in     | Capacity incentive | 1000 $/kW² |
| max(C_cap_in) | Maximum capacity incentive | $850000 or 50% of engine cost³ |
| x_inc       | Performance incentive | 0.07 $/kWh³ |
| x_anc       | Factor for ancillary works | 1.15 |
| p           | Number of payments of capital cost | 240 |
| r           | Interest rate | 12% |
| C_ligoon    | Unit cost of unlined lagoon | 2.47 $/m³b |
| C_propane   | Unit cost of propane | 1.98 $/m³c |

a [23].
b [24].
c [25].

The parameters of the optimisation are given in Table 3.

3.3. Computation of costs of the objective function

This section describes the calculation of the cost components of the objective function.

The capital expenditure includes building of a digester and lagoon and purchase of a boiler and engine-generator set. Estimation of the cost of building a digester and purchase of an engine-generator set is based on a literature review [26–29] and is given in Tables 4 and 5. Estimation of the cost of the boiler is based on a literature review [30] and is given in Table 6. The total capital expenditure on the biomass waste to energy conversion system is expressed as:

\[
C_{\text{cost}} = (d_{\text{cost}} + g_{\text{cost}} + l_{\text{cost}} + b_{\text{cost}} - C_{\text{cap\_in}}) x_{\text{anc}} \quad \text{($8)},
\] (18)

where C_{\text{cost}} is the total capital expenditure, d_{\text{cost}} is the cost of the digester, g_{\text{cost}} is the cost of the engine generator set, l_{\text{cost}} is the cost of the lagoon, b_{\text{cost}} is the cost of the boiler, C_{\text{cap\_in}} is the capacity incentive and x_{\text{anc}} is a factor for ancillary works.

The total capital expenditure is amortized monthly by:

Table 4
Cost estimates for plug flow digesters.

| Digester size range (m³) | Cost ($) |
|-------------------------|---------|
| 900–1200               | 95,000  |
| 1200–1500              | 125,000 |
| 1500–1800              | 200,000 |
| 1800–2100              | 290,000 |

Sources: The Minnesota Project 2002, Eastern Research Group, Inc. 2004 and 2005, Resource Strategies, Inc. 2004.

## Page 5

Table 5  
Engine-generator set cost estimates.  

| Engine-generator set rating (hp) | Cost ($) |
|-------------------------------|----------|
| 10                           | 30,000   |
| 20                           | 40,000   |
| 50                           | 80,000   |
| 150                          | 250,000  |
| 200                          | 300,000  |
| 250                          | 330,000  |

Sources: The Minnesota Project 2002, Eastern Research Group, Inc. 2004 and 2005, Resource Strategies, Inc. 2004.

Table 6  
Boiler cost estimates.  

| Boiler rating range (kW) | Cost ($) |
|---------------------------|----------|
| 53.62-97.57             | 3325     |
| 97.57-118.08           | 3405     |
| 118.08-150.60          | 4855     |
| 150.60-182.83          | 5310     |
| 182.83-212.13          | 5815     |

Source: Pumps and Pressure, 2011.

\[C_{\text{capital}} = rC_{\text{cost}} / (1 - (1 / (1 + r))^p) \quad \text{($9$)} \tag{19}\]

where \( C_{\text{capital}} \) is the capital cost amortized monthly, \( r \) is the annual interest rate, \( C_{\text{cost}} \) is the capital expenditure and \( p \) is the number of payments.

The cost of electricity from the grid is computed based on the electricity tariff [31] and electricity demand [6]. The user may sell electricity generated from biogas, to the utility company. Net metering is also an option whereby the value of electrical energy sent to the grid is subtracted from the user's monthly electricity bill.

The objective function also includes a cost of incentives calculated by:  

\[C_{\text{incentives}} = \sum_{h=1}^{n_{\text{hours}}} x_{\text{inc}} y_1 h \quad \text{($20$)} \tag{20}\]

where \( C_{\text{incentives}} \) is the monthly cost of incentives, \( h \) is hours, \( n_{\text{hours}} \) is the number of hours for which the system generates electricity, \( x_{\text{inc}} \) is the performance incentive and \( y_1 \) is the power output.

Another cost component of the objective function is the monthly cost of propane, obtained from the unit cost of propane [25].

3.4. Optimisation strategy

This section describes the optimisation strategy used. The Tabu list, the neighbourhood, the termination criterion and the constraints are described. The use of pareto solutions to evaluate the objective function is also described.

Four variables are selected for use in solving the optimisation problem. Three of the variables i.e. the backup propane mass flow rate (\( u_1 \)), the biogas sharing ratio (\( u_2 \)) and the digester volume flow rate (\( u_4 \)) vary on a monthly basis. The fourth variable the induction machine rating (\( u_3 \)) is fixed for all the months of the year. In order to simplify the optimisation problem, the Tabu Search is run with the three variables that vary monthly, for a fixed induction machine rating (variable \( u_3 \)). The objective function (16) is modified to a cost vector:  

\[\vec{z} = [C_{\text{propane}}, C_{\text{grid.electricity}}], \tag{21}\]

where \( \vec{z} \) is a cost vector, \( C_{\text{propane}} \) is the monthly cost of propane and \( C_{\text{grid.electricity}} \) is the monthly cost of grid electricity. Once the minimum cost is obtained from (21) for the different induction machine ratings (variable \( u_3 \)), the objective function (16) is evaluated to determine the maximum revenue.

The Tabu Search is implemented by sampling each of the three variables (\( u_1, u_2 \) and \( u_4 \)) for a given neighbourhood. The month for which the optimisation is to be carried out is selected based on the optimisation strategy. The neighbourhood of the variable is defined as:  

\[\mathcal{N}(u)^{new} = \begin{cases} v : v = u_1^m + \delta_i & i = 1, 2, 4 \\ v = u_1^m - \delta_i & m = 1, 2, 3, \ldots 12 \end{cases} \]

\[LB_v \leq v \leq UB_v : v \in \mathcal{N}(u). \]

where \( \mathcal{N}(u) \) is the neighbourhood of the variable \( u_1^m \), \( LB_v \) is the lower bound of the neighbourhood and \( UB_v \) is the upper bound of the neighbourhood. The move from \( u_1^m \) to \( u_1^m \pm \delta_i \) is selected within specific limits and step sizes. These step sizes and limits are defined in Section 1.

A Tabu list is formulated from moves that result in the current solution. Each entry of the Tabu list is a vector of the move and its associated month. Reverse moves are also included in the Tabu list. The Tabu list includes a random number selected within a given interval, that decides for how many iterations a Tabu condition persists.

The Tabu Search algorithm is terminated if no improvement of the incumbent solution has been observed after \( n_{\text{max.stop}} \) iterations.

There are six sets of constraints for this optimisation problem which are defined as:  

\[(1 - u_2) m_{\text{biogas}} \leq m_{\text{biogas}}^1, \tag{22}\]

\[d_h \leq y_2 \leq (d_h + \delta_h), \tag{23}\]

\[\left( v_m^m d^m + V_{\text{lagoon}}^m - u_4^m d^m \right) \geq 0 \quad \text{for} \quad m = 1, 2, 3, \ldots 12, \tag{24}\]

\[V_{\text{lagoon}}^m \leq v_{\text{in}} V_{\text{capacity.lagoon}} \quad \text{for} \quad m = 1, 2, 3, \ldots 12, \tag{25}\]

\[HRT u_4^m \leq V_D \quad \text{for} \quad m = 1, 2, 3, \ldots 12, \tag{26}\]

\[b_r = \max(d_h) - Q_{\text{HEX}} + \delta_b, \tag{27}\]

where \( u_2 \) is the variable backup propane mass flow rate, \( m_{\text{biogas}} \) is the mass flow rate of biogas from the digester, \( m_{\text{biogas}}^1 \) is the mass flow rate of biogas required to generate rated power, \( d_h \) is the heating demand, \( y_2 \) is the heat output, \( \delta_h \) is the heating demand allowance, \( v_m \) is the volume flow rate of manure from the cows, \( d \) is the number of days in the month, \( V_{\text{lagoon}} \) is the volume of manure in the lagoon, \( u_4 \) is the variable digester volume flow rate, \( V_{\text{capacity.lagoon}} \) is the storage capacity of the lagoon, HRT is the hydraulic retention time of the digester, \( V_D \) is the volume of the digester, \( b_r \) is the boiler rating, \( Q_{\text{HEX}} \) is the output of the heat exchanger and \( \delta_b \) is the boiler rating allowance.

Infeasible solutions may be generated during the optimisation process if the constraints are not met. Infeasible solutions are allowed in the Tabu Search optimisation. It is good to allow infeasibility for non-convex constraints in order to shorten the path towards an optimal solution.

Two cost components are being evaluated in the cost vector (21). The Pareto optimal front method is used to ensure that the costs are non-dominating. To obtain Pareto optimal solutions, each cost component is summed separately for the whole year to form a solution vector. The solution vectors are then checked for non-dominance. Only the non-dominated solutions are retained. For a particular iteration, the best solution is selected as the minimum of the non-dominated solutions.

## Page 6

4. Results of the optimisation

A sample farm of herd size 500, A.A. dairy farm [6] was selected for testing of the optimisation algorithm. The farm has a plug flow digester. This section presents and analyses the results of running the Tabu Search optimisation for the sample farm. The results are compared with the currently installed biomass waste to energy conversion system on the sample farm. The sample farm has a 130 kW engine-generator set and a \(1133 \, \text{m}^3\) digester that processes 85,000 gallons of manure daily [6].

4.1. Electrical energy generation

The tariff structure [31] in the Tabu Search is such that the considered cost of energy is higher in the months of January, February, June, July, August, and December for an 8 h on-peak period. The results of the Tabu Search optimisation show high generation of power in these months for the 150 hp, 200 hp and 250 hp engine-generator sets (Figs. 2–4 respectively), with some exceptions. It is beneficial to the farmer to generate as much electricity as possible during these months, for sale to the utility company.

For the 150 hp engine-generator set, there are discrepancies in the months of February and December. The month of February has a low power output because the lagoon is building up manure storage for power production during the high demand months of March, April and May. The Tabu Search algorithm maximises revenue and thus avoids solutions that would lead to electricity production that does not meet the demand, hence the build up of manure storage. Manure storage is also being built up for use in the months of June, July and August when tariffs are high. The month of December has a low power output because manure is being stored in the lagoon for use in January. Since the electricity tariff for December and January is the same, the result is acceptable because the manure is used to generate electricity in January when it is sold to the utility company at a high tariff.

The 200 hp engine-generator system has high electricity generation in January, June, July and August in line with the high electricity tariffs for these months. The months of February and December have lower than expected electricity production for this engine-generator set. This is because manure is being built up in the lagoon to generate electricity in January, June, July and August.

The electricity generation profile for the 250 hp engine-generator set is shown in Fig. 4. Of all the engine-generator set systems, the 250 hp system gives the highest revenues from the renewable energy incentives and sale of electricity as shown in Table 7. The 200 hp system gives a revenue of \(68654\) and the 250 hp system gives a revenue of \(72978\), whereas the 150 hp engine-generator set system gives a revenue of \(70457\). The high revenue of the 250 hp engine-generator system is offset by its high capital cost.

The highest net revenue is obtained from the 150 hp engine-generator system. Electricity generation is not maximised for the 200 hp and 250 hp engine-generator systems. This is due to an insufficient supply of biogas. Fig. 3 for the 200 hp system shows that the lagoon almost empties in August, and has very little manure left in July and September, yet maximum electricity generation is not achieved for any of the months. This applies to the 250 hp system as well. Fig. 4 for the 250 hp system shows that the lagoon empties in July, yet maximum electricity generation is not achieved for any of the months. Thus the system with the 150 hp engine generator set is the most suitable for a farm with a herd size of 500 dairy cows.

The electricity generation profiles of the 50 hp and 20 hp engine-generator sets are as expected (Figs. 5 and 6 respectively). There is almost maximum electricity generation for all the months. These are engine-generator sets of low power rating and therefore electricity production is maximised in order to meet the farm's needs. It is assumed that production begins in September in the first year of use. The lagoon storage size is set to 90 days, hence the build up of manure stored from September of one year to August of the next year. The lagoon will always have a large

### Table 7

Summary of costs for different engine-generator set ratings.

| Eng.-gen. set rating (hp) | Cost of capital ($) | Cost of propane ($) | Cost of incentives ($) | Cost of grid elec. ($) | Total cost ($) |
|---------------------------|---------------------|---------------------|------------------------|---------------------|----------------|
| 10                        | 21,436              | 0                   | -3668                 | 19,301             | 37,069         |
| 20                        | 21,821              | 2                   | -7529                 | 16,537             | 30,831         |
| 50                        | 24,499              | 7                   | -17,086               | 9847              | 17,267         |
| 150                       | 36,526              | 49                  | -53,967               | -16,490            | -33,882        |
| 200                       | 38,455              | 0                   | -52,570               | -16,084            | -30,199        |
| 250                       | 40,613              | 62                  | -54,999               | -17,979            | -32,303        |

## Page 7

amount of manure left over at the end of the period, which is taken as September in this case.

The 10 hp engine-generator set's electricity generation profile (Fig. 7) also shows maximisation of power generation throughout the year except for the month of November. This discrepancy is attributed to the parameters used in the Tabu Search optimisation. These are the same parameters as those used for the 20 hp engine-generator set system, which has double the power rating. The parameters of the Tabu Search optimisation require further tuning for the 10 hp engine-generator set system.

4.2. Heat generation

The heat production profile vs. heat demand profile for the 150 hp engine-generator set system is shown in Fig. 8. The profile shows that heating demand is met at all times. This applies to all the engine-generator systems.

4.3. Evaluation of maximum revenue

The maximum revenue that can be obtained from a biomass waste to energy conversion system on the sample farm with a herd size of 500 dairy cows is evaluated using the objective function (16). Table 7 summarises the revenue from the different engine-generator set ratings.

The 50 hp, 20 hp and 10 hp engine-generator sets not only do not meet the electricity demand of the farm, but are unable to use all the manure generated. This results in the need to buy electricity from the utility company. For example, it is estimated that the farm will spend \(9847 per annum on electricity (Table 7), with the 50 hp engine-generator set system. The farm will however earn \)17086 from renewable energy generation incentives. The capital

Fig. 5. Power output profile for 50 hp engine-generator set.

Fig. 6. Power output profile for 20 hp engine-generator set.

Fig. 7. Power output profile for 10 hp engine-generator set.

Fig. 8. Heat output profile and cost of propane for 150 hp engine-generator set.

Fig. 9. Digester volume flow rate.

Fig. 10. Volume flow rate of biogas to engine-generator set.

## Page 8

costs of the system have to be factored in (Table 7), resulting in a net negative revenue of $17267 per annum. This analysis applies to the 20 hp and 10 hp engine-generator systems. Systems with engine-generator sets of 50 hp, 20 hp and 10 hp ratings are therefore not economically viable for a farm of herd size 500.

From Table 7 the solution with the 150 hp engine-generator set gives the maximum revenue for a herd size of 500. The sizing of the components of the 150 hp engine-generator set system is a digester of capacity 1350 m\(^3\), a lagoon of 40 days storage capacity and a boiler rated at 133 kW. The proposed digester volume flow rate and biogas volume flow rate to the engine-generator set are shown in Figs. 9 and 10 respectively.

The sample farm approximated its digester volume flow rate to 85,000 gallons per day [31], which translates to 32 m\(^3\)/day for 500 cows in contrast to the value used of 28 m\(^3\)/day for 500 cows [22]. This explains the higher digester volume flow rate for the sample farm (Fig. 9).

The cost of propane from the proposed system is shown in Table 7. The minimal cost of propane is explained by the fact that heat is supplied from combusting biogas in the boiler and from exhaust heat captured by the heat exchanger. The Tabu Search optimisation therefore minimises the cost of propane.

Data for the volume flow rate of biogas to the engine-generator set on the sample farm was only available for three months of the year hence the missing data in Fig. 10. The data available shows that a lower volume of biogas is sent to the engine-generator set, despite the farm's engine generator set having a higher rating than the proposed engine-generator set. This is also reflected in the lower electricity production in April, May and June (Fig. 11), on the sample farm (see Fig. 12).

The installed energy generation capacity of the sample farm is 175 hp. It is more than what is required to generate maximum revenue from a system with a herd size of 500. This capacity is not being fully utilised. This is reflected in the net savings shown in Fig. 13. The sample farm saves $25815 per annum and the Tabu Search optimisation predicts a maximum revenue of $38133 per annum from the sale of electricity and avoidance of usage of grid electricity. The sample farm is saving much less money than what is predicted for a 150 hp engine-generator set system. Based on the analysis of the Tabu Search optimisation carried out, better utilisation of the installed generation capacity will lead to 48% more cost savings for the sample farm.

5. Conclusion

It has been shown that the problem of prediction of maximum revenue from a biomass waste to energy conversion system can be solved using a Tabu Search optimisation technique. The system model and the Tabu Search optimisation strategy were described. A sample farm of herd size 500 was used to test the Tabu Search optimisation. The results obtained showed that maximised revenue is obtained with use of a 150 hp engine-generator set, a 1350 m\(^3\) digester, a lagoon of 40 days storage capacity and a boiler rated at 133 kW. The volume flow rate of manure going into the digester and biogas going into the engine-generator set were specified. Predicted electricity and heat generation profiles were presented. The electricity generation profile was compared with the actual generation profile of the sample farm. The monthly cost of a backup propane supply was also specified. The predicted cost savings were compared to actual data from the sample farm. The farm is under utilising its currently installed system. From the Tabu Search optimisation carried out, better utilisation of the installed generation capacity will lead to 48% more cost savings for the sample farm. In conclusion, the Tabu Search optimisation algorithm developed can be used to predict the maximum revenue that can be generated from a given herd size for a biomass waste to energy conversion system. Further work in this area can be done on modification of the algorithm to specify daily energy generation profiles, daily digester volume flow rates and daily biogas volume flow rates.

Acknowledgment

This project is part of the R&D programme of the NSERC Chair entitled "Energy efficiency in electrical machines for small scale renewable energy production systems" established in 2009 at Concordia University. The authors acknowledge the support of the Natural Sciences & Engineering Research Council of Canada and

## Page 9

Hydro-Quebec. Dr. Claude Laflamme of Hydro-Quebec Insitut de recherche is thanked for his comments.References[1] Kramer J. Wisconsin agricultural biogas casebook July 2008 edition. <http://www.focusonenergy.com/files/document_management_system/renewables/biogas08_casestudy.pdf> [accessed March 2012].[2] CDH Energy Corp. Lamb farms: biogas-driven engine system, <http://cdhnrg1.user.openhosting.com/Fact%20Sheets/Lamb%20Farms%20 Fact%20Sheet.pdf> [accessed January 2011].[3] NYSERDA. DG/CHP integrated data system sunnyside farms. <http://chp.nyserda.org/facilities/details.cfm?facility=156> [accessed March 2012].[4] CDH Energy Corp. Swiss valley farms: biogas-driven engine system. <http://cdhnrg1.user.openhosting.com/Fact%20Sheets/Swiss%20Valley%20Fact%20Sheet.pdf> [accessed January 2011].[5] Gooch C, Pronto J. Anaerobic digestion at AA dairy: case study; 2008. <http://ww2.bse.vt.edu/green/Documents/Cornell%20Merged.pdf> [accessed March 2012].[6] NYSERDA. DG/CHP integrated data system AA. dairy. <http://chp.nyserda.org/facilities/details.cfm?facility=33> [accessed March 2012].[7] New York State Environmental Investment Program. Capital project summary Sehland farms. <http://ed.ny.gov/businessPrograms/Data/EIP/EIPProjects/Organics-ShelandFarms.pdf> [accessed March 2012].[8] NYSERDA. DG/CHP integrated data system Sehland farms. <http://chp.nyserda.org/facilities/details.cfm?facility=69> [accessed March 2012].[9] House HK, Hilborn D. A small scale anaerobic digester operating in Ontario-Klaesi brothers farm. <http://www.wcasfmsra.org/biogas_docs/2010%20NRAES%20Paper%20-%20Klaesi%20Digester.pdf> [accessed March 2012].[10] Glover F. Tabu search - part I. ORSA | Comput 1989;1:190-206. [11] Glover F. Tabu search - part II. ORSA | Comput 1990;2:4-32. [12] Chae SH, Kim SH, Yoon S, Park S. Optimization of a waste heat utilization network in an eco-industrial park. Appl Energy 2010;87:1978-88. [13] Murr R, Thieriot H, Zoughaib A, Clodic D. Multi-objective optimization of a multi water-to-water heat pump system using evolutionary algorithm. Appl Energy 2011;88:3580-91. [14] Rentizelas AA, Tatsiopoulos IP, Tolis A. An optimization model for multi-biomass tri-generation energy supply. Biomass Bioenergy 2009;33:223-33. [15] Bruglieri M, Liberti L. Optimal running and planning of a biomass-based energy production process. Energy Policy 2008;36:2430-8. [16] Gilli M, Winker P. A review of heuristic optimization methods in econometrics. Swiss Finance Institute Research Paper Series No. 8-12; 2008. <http://www.cigrjournal.org/index.php/Ejournal/article/viewFile/1288/1144> [accessed September 2011].[17] Batstone DJ, Keller J, Angelidaki I, Kalyuzhnyi SV, Pavlostathis SG, Rozzi A, et al. IWA task group for mathematical modelling of anaerobic digestion processes. Anaerobic digestion model no. 1 (ADM1), 2002. IWA Publishing; 2002. Scientific and technical report no. 1 900222 78 7. [18] Page DI, Hickey KL, Narula R, Main AL, Grimberg SJ. Modeling anaerobic digestion of dairy manure using the IWA anaerobic digestion model no. 1 (ADM1). Water Sci Technol 2008;58:689-95. [19] Mohan N. Advanced electric drives analysis, control and modeling using simulink. 2001. MNPERE, Minneapolis, ISBN: 0971529205. [20] Thomas CV. Operations and economic models for large milking parlors. Ph.D. dissertation, University of Florida; 1994. [21] Hewett EJ. An interactive computer simulation of dairy farm systems as a method for making energy management decisions. Ph.D. dissertation, Michigan State University; 1983. [22] Barker EM, Neumann HP. Sizing dairy manure storage facilities. British Columbia Ministry of Agriculture and Food, Farm Structure Fact Sheet; 1990. <http://www.agf.gov.bc.ca/resmgmt/publist/300Series/383100-2.pdf> [accessed September 2011].[23] NYSERDA. Renewable portfolio standard customer-sited tier anaerobic digester gas-to-electricity program. Program Opportunity Notice (PON) 2138. <www.nyserda.org/funding/2138pon.pdf> [accessed September 2011].[24] Moser MA, Roos KF. AgSTAR program: three commercial scale anaerobic digesters for animal waste, making a business from biomass. In: Proceedings of the 3rd biomass conference of the Americas. Tarrytown, NY: Elsevier Science Inc.; 1997. [25] US Energy Information Administration. Weekly heating oil and propane prices (October-March). <http://www.eia.gov/dnav/pet/pet_pri_wfr_dcus_nus_w.htm> [accessed March 2010].[26] Nelson C, Lamb J. Habenbschild Farms Anaerobic Digester; 2002. <http://www.mnproject.org/pdf/Haubyrptupdated.pdf> [accessed September 2011].[27] Martin JH. A comparison of dairy cattle manure management with and without anaerobic digestion and biogas utilization; 2004. <http://www.epa.gov/agstar/documents/nydairy2003.pdf> [accessed September 2011].[28] Martin JH. An evaluation of a mesophilic, modified plug flow anaerobic digester for dairy cattle manure; 2005. <http://www.epa.gov/agstar/documents/gordondale_report_final.pdf> [accessed September 2011].[29] Kramer JM. Agricultural biogas casebook 2004 update; 2004. <http://www.renewwiconson.org/biogas/AD/Agricultural%20Biogas%20Casebook%202004%20Update.pdf> [accessed March 2012].[30] Hot water boiler and recirculating pump selection chart and distributor price. <http://www.pumpsandpressure.com/docs/tech/Hot-Water-Boiler-Selection-Guide.pdf> [accessed September 2011].[31] New York State Electric & Gas Corporation. New York state electric & gas corporation rules, regulations and general information; 2005. Schedule for electric service.

