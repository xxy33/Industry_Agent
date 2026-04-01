## Page 1

### Robust trading strategies for a waste-to-energy combined heat and power plant in a day-ahead electricity market

**C. Hu**<sup>1,2,3</sup>  
**X. Liu**<sup>1</sup>  
**J. Lu**<sup>1</sup>*

*Department of Industrial Engineering & Management, Shanghai Jiao Tong University, Shanghai, P.R. China (e-mail: {huchenlian, z.liu}@sjtu.edu.cn).  
**Centre for Artificial Intelligence, Faculty of Engineering and Information Technology, University of Technology Sydney, Sydney, Australia, (e-mail: jie.lu@uts.edu.au).*

**Abstract:** Waste-to-energy (WtE) technologies have been used all over the world as they can solve the dilemma of waste management, energy demand, and global warming. Many modern WtE plants are built and operated in a combined heat and power (CHP) mode due to the high overall energy efficiency. This paper studies robust trading strategies for a WtE CHP plant which sells electricity in a day-ahead electricity market and exports heat to a district heating network. Owing to the requirements of the day-ahead electricity market, plant operators must determine the trading strategy one day before real delivery of electricity. However, many key problem parameters including electricity price, heat demand, and the amount of waste delivered to the plant are uncertain at the day-ahead stage. To derive robust electricity trading strategies for the WtE CHP plant under different types of uncertainty, a two-stage robust optimization model is developed and a solution procedure based on the column-and-constraint generation method is designed. A case study is also performed to illustrate the effectiveness of the robust model and the solution procedure.

© 2019, IFAC (International Federation of Automatic Control) Hosting by Elsevier Ltd. All rights reserved.

**Keywords:** operational strategy, waste-to-energy, robust optimization, uncertainty, electricity market, combined heat and power

#### 1. INTRODUCTION

Due to the increasing speed of municipal solid waste (MSW) generation, energy consumption, and greenhouse gas emission, countries worldwide are beset by environmental and energy issues. Waste-to-energy (WtE) technologies have drew the world’s attention over the last few decades because they are widely used to solve the dilemma of energy demand, MSW management, and global warming. Unlike traditional power plants, WtE plants are often located close to population centers or industrial parks. Thus, WtE plants can operate in a combined heat and power (CHP) production mode and the residual heat after power production can be used for district heating or exported to nearby heat demanding factories (Ryu and Shin, 2012). Operating WtE plants in a CHP mode can improve the overall thermal efficiency. In Denmark, there are around 30 WtE plants which treat about 3.5 million tonnes of waste annually and the majority of them produce both heat and electricity (Fruergaard et al., 2010). Moreover, these WtE CHP plants export heat to district heating networks and sell electricity on commercial terms (Kirkeby et al., 2014).

Short-term operation of WtE CHP plants is a challenging task. The responsibility of treating waste and the requirement for the simultaneous production of electricity and heat make the operation of WtE CHP plants extremely hard. If WtE CHP plants participate in deregulated electricity markets (e.g., day-ahead markets), the operation task will become even harder. Since electricity is traded one day before real delivery in day-ahead markets, operators of the WtE CHP plants must decide the electricity trading strategy under different types of uncertainty such as electricity price and heat demand. Moreover, the electricity trading strategy to be determined should cover a whole day with hourly granularity which reflects the multi-stage nature of the problem.

Determining the electricity trading strategy for a WtE CHP plant in a day-ahead market is a short-term operation planning problem. Unfortunately, the research related to the short-term operation planning of WtE plants is very limited. Tous et al. (2015) addressed the short-term operation planning of an existing WtE CHP plant in the Czech Republic using a combination of black-box modeling and stochastic simulation. Abaeherli et al. (2017) introduced a very comprehensive mixed-integer linear programming model to tackle the short-term operation planning of an industrial waste incineration plant. However, neither of these two papers considered the operation of WtE plants in deregulated electricity markets. Technically speaking, WtE CHP plants can be seen as CHP systems. Although the study on the operation planning of WtE plants is limited, researchers have developed various stochastic programming models to address the short-term...

## Page 2

operation planning of CHP systems in deregulated electricity markets under uncertainty. Rolfsman (2004) developed a stochastic model to plan the energy production of a CHP plant in a deregulated electricity market under heat demand and electricity price uncertainty. De Ridder and Claessens (2014) also developed a stochastic programming model to study the optimal power trading strategy for industrial CHP systems in both day-ahead and real-time markets. Dimoulkas and Amelin (2015) proposed a three-stage stochastic model to tackle the unit commitment and energy dispatch problem of a CHP system in a day-ahead electricity market. Kumbartzky et al. (2017) developed a multi-stage stochastic model to optimize the daily operation plan of a CHP plant in multiple electricity markets with electricity price uncertainty. In addition to the stochastic programming approach, researchers started to apply robust optimization (Ben-Tal et al., 2009) to tackle the uncertainty issue in the operation planning of CHP systems. Zugno et al. (2016) proposed a two-stage robust optimization model to address the short-term operation planning problem of a CHP system in both day-ahead and real-time power markets under heat demand and electricity price uncertainty. Although WtE CHP plants can be seen as CHP systems, determining the electricity trading strategy for a WtE CHP plant in a day-ahead market is more complex than a typical CHP system. This is because the amount of waste delivered to a WtE CHP plant is uncertain at the day-ahead stage. This uncertainty may trigger an energy generation shortage in daily operations. Moreover, the primary goal of a WtE plant is to treat waste. Energy production is a useful by-product for cost recovery. Thus, this paper develops a two-stage robust optimization model to generate robust electricity trading strategies for a WtE CHP plant in a day-ahead market under different types of uncertainty.

The rest of the paper is organized as follows. In Section 2, we first describe the problem, then introduce the two-stage robust optimization model and the uncertainty sets. The solution procedure for the developed model is discussed in Section 3. In Section 4, results from a case study are presented. Finally, we conclude the paper in Section 5.

2. PROBLEM DESCRIPTION AND MODEL FORMULATION

2.1 Problem description

We consider a WtE CHP plant that sells electricity in a day-ahead electricity market and exports heat to a district heating network. The plant has two kinds of CHP production units which are back-pressure and extraction units. A diagram which roughly shows the operation process of the WtE CHP plant is depicted in Fig. 1.

In Fig. 1, waste is first delivered to the plant and temporarily stored in a waste bunker. Then, waste is combusted to release the chemical energy which is transferred to CHP units to generate heat and electricity. Since the electricity trading process happens one day before real delivery in the day-ahead market, the plant operators have to determine the electricity trading strategy under different types of uncertainty. To tackle the problem, we develop a two-stage robust model that considers three types of uncertainty including district heating demand, day-ahead electricity price, and the amount of waste delivered to the plant. The first-stage decisions are about the hourly amount of electricity to be sold in the day-ahead market (trading strategy) for a particular day. The second-stage (recourse) decisions are related to waste incineration, heat production, and electricity delivery on the same day. The model aims to derive the robust optimal electricity trading strategy that can minimize the worst-case daily expense of the WtE CHP plant under uncertainty.

2.2 Model formulation

Sets:

\[
\begin{align*}
T & \text{set of time periods, } T = \{1, \dots, |T|\} \\
I & \text{set of production units, } I = \{1, \dots, |I|\} \\
I_{bp} & \text{set of back-pressure units, } I_{bp} \subseteq I \\
I_{ex} & \text{set of extraction units, } I_{ex} \subseteq I
\end{align*}
\]

Parameters:

\[
\begin{align*}
H_i^{max} & \text{maximum heat output of unit } i \\
H_i^{min} & \text{minimum heat output of unit } i \\
P_i^{max} & \text{maximum power output of unit } i \\
P_i^{min} & \text{minimum power output of unit } i \\
R_i^{HD} & \text{heat ramp-down limit of unit } i \\
R_i^{HU} & \text{heat ramp-up limit of unit } i \\
R_i^{PD} & \text{power ramp-down limit of unit } i \\
R_i^{PU} & \text{power ramp-up limit of unit } i \\
M_i^{max} & \text{maximum waste consumption for unit } i \\
M_i^{min} & \text{minimum waste consumption for unit } i \\
W_{max} & \text{maximum amount of waste in the waste bunker} \\
W_{min} & \text{minimum amount of waste in the waste bunker} \\
c_i & \text{marginal operating cost for waste treatment of unit } i \\
r_i & \text{heat-to-power ratio of unit } i \\
f_i^p & \text{marginal waste consumption for power production of unit } i \\
f_i^h & \text{marginal waste consumption for heat production of unit } i \\
\lambda_t & \text{day-ahead electricity price in period } t \\
d_t & \text{heat demand in period } t \\
q_t & \text{amount of waste delivered to the plant in period } t \\
w_0 & \text{amount of waste stored in the waste bunker at the beginning of the time horizon} \\
p_{i0} & \text{power output of unit } i \text{ at the beginning of the time horizon} \\
h_{i0} & \text{heat output of unit } i \text{ at the beginning of the time horizon}
\end{align*}
\]

Fig. 1. The operation process of the WtE CHP plant

## Page 3

Decision variables:

\(x_t\) amount of electricity to be sold in the day-ahead market in period \(t\)

\(p_{it}\) power output of unit \(i\) in period \(t\)

\(h_{it}\) heat output of unit \(i\) in period \(t\)

\(w_t\) amount of waste stored in the waste bunker in period \(t\)

The two-stage robust model can be formulated as follows:

\[\min_x \max_{d \in D, \lambda \in \Lambda, q \in Q} R(x, d, \lambda, q) \tag{1}\]

\[\text{s.t.} \sum_{i \in I} P_i^{min} \leq x_t \leq \sum_{i \in I} P_i^{max}, \quad \forall t \in T \tag{2}\]

\[x_t \geq 0, \quad \forall t \in T \tag{3}\]

where \(R(x, d, \lambda, q)\) represents the expense of the WtE plant given electricity trading strategy \(x_t\), heat demand \(d_t\), day-ahead electricity price \(\lambda_t\), and the amount of waste delivered to the plant \(q_t\). Note that notation \(x\) subsumes \(x_t\). Notations \(d, \lambda\), and \(q\) subsume uncertain parameters \(d_t, \lambda_t\), and \(q_t\), respectively. Moreover, \(d, \lambda\), and \(q\) respectively take values from the predefined uncertainty sets \(D, \Lambda\), and \(Q\). These uncertainty sets will be discussed in detail in the next subsection. \(R(x, d, \lambda, q)\) equals the optimal objective value of the following problem

\[R(x, d, \lambda, q) = \min \sum_{i \in I} c_i \sum_{t \in T} (f_i^p p_{it} + f_i^h h_{it}) - \sum_{t \in T} x_t \lambda_t \tag{4}\]

\[\text{s.t.} p_{it} = r_i h_{it}, \quad \forall i \in I_{bp}, t \in T \tag{5}\]

\[p_{it} \geq r_i h_{it}, \quad \forall i \in I_{ex}, t \in T \tag{6}\]

\[f_i^p p_{it} + f_i^h h_{it} \geq (f_i^p + f_i^h / r_i) P_i^{min}, \quad \forall i \in I_{ex}, t \in T \tag{7}\]

\[f_i^p p_{it} + f_i^h h_{it} \leq f_i^p P_i^{max}, \quad \forall i \in I_{ex}, t \in T \tag{8}\]

\[H_i^{min} \leq h_{it} \leq H_i^{max}, \quad \forall i \in I, t \in T \tag{9}\]

\[M_i^{min} \leq f_i^p p_{it} + f_i^h h_{it} \leq M_i^{max}, \quad \forall i \in I, t \in T \tag{10}\]

\[p_{it} - p_{i(t-1)} \leq R_i^{PU}, \quad \forall i \in I, t \in T \tag{11}\]

\[p_{i(t-1)} - p_{it} \leq R_i^{PD}, \quad \forall i \in I, t \in T \tag{12}\]

\[h_{it} - h_{i(t-1)} \leq R_i^{HU}, \quad \forall i \in I, t \in T \tag{13}\]

\[h_{i(t-1)} - h_{it} \leq R_i^{HD}, \quad \forall i \in I, t \in T \tag{14}\]

\[\sum_{i \in I} h_{it} \geq d_t, \quad \forall t \in T \tag{15}\]

\[\sum_{i \in I} p_{it} = x_t, \quad \forall t \in T \tag{16}\]

\[w_t = w_{t-1} + q_t - \sum_{i \in I} (f_i^p p_{it} + f_i^h h_{it}), \quad \forall t \in T \tag{17}\]

\[W_{min} \leq w_t \leq W_{max}, \quad \forall t \in T \tag{18}\]

\[w_{|T|} \leq w_0 \tag{19}\]

\[h_{it}, p_{it}, w_t \geq 0, \quad \forall i \in I, t \in T \tag{20}\]

Objective function (1) minimizes the worst-case daily expense of the WtE plant. Constraints (2) ensure that the amount of electricity to be sold in the day-ahead market should be more than the plant's minimum power output and less than its maximum output in period \(t\). Objective function (4) minimizes the daily expense of the WtE plant, expressed as the difference between the operating cost and the revenue from selling electricity. Note that we do not consider the revenue from heat sales in objective (4). Because heat price is assumed to be unchanged and this revenue does not affect the optimal solution. Constraints (5) and (6) reflect the relationship of the power and heat generation in back-pressure and extraction units, respectively. Constraints (7)-(9) define the feasible regions for the power and heat production of back-pressure and extraction units. Constraints (10) impose the upper and lower bounds for waste consumption of unit \(i\) in period \(t\). Constraints (11) and (12) respectively impose the upward and downward power ramping limits for unit \(i\). Constraints (13) and (14) respectively impose the upward and downward heat ramping limits for unit \(i\). Constraints (15) ensure that the heat produced by all units can meet the demand of the district heating network in period \(t\). Note that surplus heat may be produced since the primary goal of the WtE plant is to treat waste. Constraints (16) guarantee that the power produced by all units in period \(t\) should be equal to the amount of electricity sold in the day-ahead market. Constraints (17) calculate the amount of waste stored in the waste bunker in period \(t\). Constraints (18) ensure that the amount of waste stored in the waste bunker does not exceed the upper and lower limits. Constraint (19) forces that the amount of waste in the waste bunker at the end of the optimization horizon to be less than that at the beginning. This condition corresponds to the WtE plant's primary goal of treating waste. Constraints (3) and (20) deal with the nature of the variables. In this paper, we refer to formulation (1)-(3) as the first-stage problem and formulation (4)-(20) as the second-stage problem.

2.3 Uncertainty set definition

Defining uncertainty sets is important for an effective representation of different types of uncertainty in the problem. Based on the uncertainty sets introduced in Bertsimas and Sim (2004), we define three uncertainty sets \(D, \Lambda\), and \(Q\) which respectively model the uncertain parameters \(d_t, \lambda_t\), and \(q_t\). The details of these uncertainty sets are shown in the following equations (21a)-(21c).

\[D = \left\{ d : d_t = \bar{d}_t + z_t^d \hat{d}_t, |z_t^d| \leq 1, \sum_{t \in T} |z_t^d| \leq \Gamma_d, t \in T \right\} \tag{21a}\]

\[\Lambda = \left\{ \lambda : \lambda_t = \bar{\lambda}_t + z_t^{\lambda} \hat{\lambda}_t, |z_t^{\lambda}| \leq 1, \sum_{t \in T} |z_t^{\lambda}| \leq \Gamma_{\lambda}, t \in T \right\} \tag{21b}\]

\[Q = \left\{ q : q_t = \bar{q}_t + z_t^q \hat{q}_t, |z_t^q| \leq 1, \sum_{t \in T} |z_t^q| \leq \Gamma_q, t \in T \right\} \tag{21c}\]

In uncertainty set \(D, \bar{d}_t\) denotes the nominal value of the uncertain heat demand \(d_t\). \(\hat{d}_t\) denotes the maximum possible deviation of \(d_t\) from its nominal value. \(z_t^d\) denotes the auxiliary variable and \(\Gamma_d\) is the uncertainty budget which limits the variation of \(d_t\). From (21a), it is clear that \(d_t\) takes values from the interval \([\bar{d}_t - \hat{d}_t, \bar{d}_t + \hat{d}_t]\) for all \(t \in T\). However, it is controlled by \(\Gamma_d\). If \(\Gamma_d = 0, d_t = \bar{d}_t\). If \(\Gamma_d = |T|, d_t\) can take any value in the interval \([\bar{d}_t - \hat{d}_t, \bar{d}_t + \hat{d}_t]\). The parameters of uncertainty sets \(\Lambda\) and \(Q\) have similar meanings as those introduced in set \(D\).

## Page 4

To solve the above two-stage robust model, we design a solution procedure based on the column-and-constraint generation (C&CG) method proposed in Zeng and Zhao (2013). The solution procedure relies on an iterative process where a master problem, a feasibility check problem, and a subproblem are solved in each iteration. To derive the solution procedure with simplicity and clarity, we use a general formulation to represent the proposed robust model as shown in (1)-(20). The corresponding general formulation can be expressed as follows:

\[\min_x \max_{d \in D, \lambda \in \Lambda, q \in Q} R(x, d, \lambda, q) \tag{22a}\]

\[\text{s.t.} \quad Ax \leq b \tag{22b}\]

\[x \geq 0 \tag{22c}\]

where \(R(x, d, \lambda, q)\) is given as

\[R(x, d, \lambda, q) = \min_y c_y^\top y - \lambda^\top x \tag{23a}\]

\[\text{s.t.} \quad By \geq Ed + Fq + Gx + g \tag{23b}\]

\[y \geq 0 \tag{23c}\]

In formulation (22), \(x\) denotes the first-stage decision variables. Constraints (22b) and (22c) correspond to constraints (2) and (3), respectively. In formulation (23), \(y\) denotes the second-stage decision variables that subsume variables \(h_{it}, p_{it}, w_t\). \(c_y\) represents the corresponding coefficients in the objective function (4). Constraints (23b) subsume constraints (5)-(19), where matrices \(B, E, F\), and \(G\) respectively denote the corresponding coefficients of variables \(y, d, q\), and \(x\). Vector \(g\) represents the corresponding constants.

Next, we present the subproblem and the feasibility check problem which need to be solved in the solution procedure. The subproblem is shown in the following formulation (24):

\[R(x) = \max_{d \in D, \lambda \in \Lambda, q \in Q} R(x, d, \lambda, q) \tag{24}\]

where \(R(x)\) denotes the worst-case second-stage objective value over the uncertainty sets given the first-stage decisions \(x\). As shown in formulation (24), the subproblem has a max-min optimization structure, which makes it difficult to solve. Since the inner second-stage minimization problem \(R(x, d, \lambda, q)\) in formulation (23) is a linear program, we can dualize it and rewrite the subproblem with a new formulation (25). Note that the term \(\lambda^\top x\) is a fixed constant given \(x\) and \(\lambda\) in the objective function of the second-stage problem (23). Thus, \(\lambda^\top x\) keeps unchanged when performing the dual transformation.

\[R(x) = \max_{d, \lambda, q, \mu} (Ed + Fq + Gx + g)^\top \mu - \lambda^\top x \tag{25a}\]

\[\text{s.t.} \quad B^\top \mu \leq c_y \tag{25b}\]

\[\mu \geq 0, d \in D, \lambda \in \Lambda, q \in Q \tag{25c}\]

In formulation (25), \(\mu\) denotes the dual variables corresponding to constraints (23b). However, the bilinear terms \(d^\top \mu\) and \(q^\top \mu\) in (25a) still make the subproblem (25) difficult to handle. Thus, we use the linearization method discussed in Thiele et al. (2009) to tackle the bilinear terms and the subproblem (25) can be solved efficiently after linearization. Note that the inner second-stage problem (23) of the subproblem (24) can be infeasible given some first-stage decisions \(x\) and realizations of the uncertain parameters. Thus, we need to cut the first-stage decisions which may make the second-stage problem (23) infeasible. Effective C&CG feasibility cuts can be generated by solving the following feasibility check problem (26):

\[F(x) = \max_{d \in D, q \in Q} \min_y 1^\top \xi \tag{26a}\]

\[\text{s.t.} \quad By + \xi \geq Ed + Fq + Gx + g \tag{26b}\]

\[y, \xi \geq 0 \tag{26c}\]

where \(\xi\) represents slack variables of constraints (26b). Note that the subproblem (24) is unbounded if and only if \(F(x) > 0\) at optimality given the first-stage decisions \(x\). Feasibility check problem (26) also can be solved by dualizing its inner minimization problem and it can be transformed to the following formulation (27):

\[F(x) = \max_{d, q, \beta} (Ed + Fq + Gx + g)^\top \beta \tag{27a}\]

\[\text{s.t.} \quad B^\top \beta \leq 0 \tag{27b}\]

\[\beta \leq 1 \tag{27c}\]

\[\beta \geq 0, d \in D, q \in Q \tag{27d}\]

where \(\beta\) denotes the dual variables corresponding to constraints (26b). After introducing the subproblem (25) and feasibility check problem (27), we present the detailed solution procedure for the proposed two-stage robust model.

### Solution procedure based on the C&CG method

1. Set lower bound \(LB = -\infty\), upper bound \(UB = +\infty\), counter \(k = 0\), and set \(S = \emptyset\).

2. Solve the following master problem (28):

\[\min_x \theta \tag{28a}\]

\[\text{s.t.} \quad Ax \leq b \tag{28b}\]

\[\theta \geq c_y^\top y - \lambda_i^\top x, \forall i \in S \tag{28c}\]

\[By^\top \geq Ed_i^\top + Fq_i^\top + Gx + g, \forall i \leq k \tag{28d}\]

\[x \geq 0, y^\top \geq 0, \forall i \leq k \tag{28e}\]

Derive the optimal solution \((x_{k+1}^*, \theta_{k+1}^*, y_{k+1}^*, \ldots, y_{k+1}^*)\) and update \(LB = \theta_{k+1}^*\).

3. Solve the feasibility check problem (27) with \(x_{k+1}^*\). If \(F(x_{k+1}^*) > 0\), create variables \(y_{k+1}^*\) and add the following constraints:

\[By_{k+1}^* \geq Ed_{k+1}^* + Fq_{k+1}^* + Gx + g \tag{29}\]

to the master problem (28). \(d_{k+1}^*\) and \(q_{k+1}^*\) are the optimal outcomes of the uncertain parameters solving \(F(x_{k+1}^*)\). Update \(k = k + 1\) and go to Step 2. Otherwise, go to Step 4.

4. Solve the subproblem (25) with \(x_{k+1}^*\) and update \(UB = \min\{UB, R(x_{k+1}^*)\}\). If \(|UB - LB|/LB < \epsilon\), return \(x_{k+1}^*\) as the optimal solution and terminate. Otherwise, create variables \(y_{k+1}^*\) and add the following constraints:

\[\theta \geq c_y^\top y_{k+1}^* - \lambda_{k+1}^\top x \tag{30a}\]

\[By_{k+1}^* \geq Ed_{k+1}^* + Fq_{k+1}^* + Gx + g \tag{30b}\]

to the master problem (28) where \(d_{k+1}^*\), \(\lambda_{k+1}^*\), and \(q_{k+1}^*\) are the optimal outcomes solving \(R(x_{k+1}^*)\). Update \(k = k + 1\), \(S = S \cup \{k + 1\}\) and go to Step 2.

In each iteration of the above solution procedure, the master problem (28) is initially solved to generate the first-stage decisions \(x^*\). A lower bound \(LB\) is also calculated based on the optimal objective value of the master problem. Next, the feasibility check problem (27) is solved.

## Page 5

If \( F(x^*) > 0 \), constraints (29) which serve as feasibility cuts are added to the master problem. If \( F(x^*) = 0 \), the subproblem (25) is solved. Constraints (30a)-(30b) which serve as optimality cuts are added to the master problem. An upper bound \( UB \) is also calculated based on the optimal value of function \( R(x^*) \). The solution procedure stops when \( |UB - LB|/LB \) is less than a predefined tolerance \( \epsilon \).

4. CASE STUDY

The results of a case study are presented in this section. In this study, we consider a WtE CHP plant that sells electricity in a day-ahead electricity market and exports heat to a district heating network. The WtE plant consists of an extraction unit and a back-pressure unit. The technical parameters related to the CHP units of the WtE plant are shown in Table 1. These parameters are mainly derived from the production units of the existing WtE CHP plants as reported in Force Technology (2018) and Energinet.dk (2012). The maximum and minimum allowable amount of waste \( W_{max} \) and \( W_{min} \) in the waste bunker are 8000 and 2000 tonnes, respectively. The initial amount of waste \( w_0 \) in the waste bunker is set to 3000 tonnes.

Table 1. Parameters for the CHP units

| Parameters | Unit    | CHP units | Extraction | Back-pressure |
|-------------|---------|------------|------------|---------------|
| \( H_i^{max} \) | MWh    | 14         | 30         |               |
| \( H_i^{min} \) | MWh    | 0          | 4          |               |
| \( P_{max} \) | MWh    | 12         | 12         |               |
| \( P_{min} \) | MWh    | 4          | 1.6        |               |
| \( R_i^{HD} \) | MWh/h  | 6          | 3          |               |
| \( R_i^{HU} \) | MWh/h  | 6          | 3          |               |
| \( R_i^{PD} \) | MWh/h  | 6          | 4          |               |
| \( R_i^{PU} \) | MWh/h  | 6          | 4          |               |
| \( M_i^{max} \) | tonne   | 12         | 18         |               |
| \( M_i^{min} \) | tonne   | 4          | 2.4        |               |
| \( c_i \)    | €/tonne | 53         | 50         |               |
| \( r_i \)    | -        | 0.65       | 0.40       |               |
| \( f_i^p \)  | tonne/MWh | 1          | 1          |               |
| \( f_i^h \)  | tonne/MWh | 0.19       | 0.20       |               |
| \( p_{i0} \)  | MWh     | 6          | 10.8       |               |
| \( h_{i0} \)  | MWh     | 3          | 27         |               |

We consider a 24-hour operating time horizon and assume each time period to be one hour. Since uncertain parameters \( \lambda_t \), \( d_t \), and \( q_t \) take values from the predefined uncertainty sets, the data used to construct the uncertainty sets is described as follows. The day-ahead electricity price uncertainty set \( \Lambda \) is built with data from the El-spot electricity market (Energinet.dk, 2018). The district heating demand uncertainty set \( D \) is built with the heat consumption data in the west Copenhagen area, Denmark (Madsen, 2018). However, the data is modified to fit the case study. The uncertainty set \( Q \) which models the amount of waste delivered to the plant is built with the simulated data based on the capacity of the WtE plant since no real-world data is available for this parameter. The nominal values of the electricity price \( \bar{\lambda}_t \) and the heat demand \( \bar{d}_t \) in each time period are shown in Fig. 2. The nominal amount of waste delivered to the plant \( \bar{q}_t \) in each time period is shown in Fig. 3. We assume that each uncertain parameter can deviate by up to 10% of its nominal value. We also assume that uncertainty budgets \( \Gamma_d = \Gamma_\lambda = \Gamma_q = 18 \) and set the tolerance of the optimality gap to 0.01%. The robust model is solved by CPLEX 12.3 on a laptop with an Intel Core i7 2.9GHz CPU and 16GB memory.

Fig. 2. Nominal day-ahead electricity price and district heating demand

Fig. 3. Nominal amount of waste delivered to the plant

The robust electricity trading strategy for the WtE CHP plant in the case study is shown in Fig. 4. Note that we also generate the deterministic trading strategy by running the proposed model without considering uncertainty. The deterministic strategy is depicted in Fig. 4 as well. Let us first focus on the robust trading strategy. It is clear that a relatively large amount of electricity is sold between periods 12 and 21 where the day-ahead electricity prices are relatively high. Next, we compare the robust trading strategy with the deterministic strategy. By comparing these two strategies, we observe that the robust strategy sells more electricity in most of the time periods. This behavior is mainly caused by the uncertainty of the amount of waste delivered to the plant and the district heating demand. In the worst-case scenario, more waste is delivered to the plant and needs to be burned because the primary goal of the WtE plant is to treat waste. Moreover, higher heat demand needs to be satisfied by burning extra waste. Thus, the robust trading strategy determines to sell more electricity to reduce the plant’s expense in the worst-case scenario.

## Page 6

it's Campus for Research Excellence and Technological Enterprise (CREATE) program.

REFERENCES

Abaecherli, M.L., Capón-García, E., Szijjarto, A., and Hungerbühler, K. (2017). Optimized energy use through systematic short-term management of industrial waste incineration. Computers & Chemical Engineering, 104, 241–258.

Ben-Tal, A., El Ghaoui, L., and Nemirovski, A. (2009). Robust optimization. Princeton University Press.

Bertsimas, D. and Sim, M. (2004). The price of robustness. Operations research, 52(1), 35–53.

De Ridder, F. and Claessens, B. (2014). A trading strategy for industrial CHPs on multiple power markets. International Transactions on Electrical Energy Systems, 24(5), 677–697.

Dimoulkas, I. and Amelin, M. (2015). Probabilistic day-ahead CHP operation scheduling. In Power & Energy Society General Meeting, 2015 IEEE, 1–5. IEEE.

Energinet.dk (2012). Technology data for energy plants.

Energinet.dk (2018). Download of electricity market data. < https://en.energinet.dk> (accessed 25.09.18).

Force Technology (2018). European biomass CHP in practice. < https://bio-chp.force.dk> (accessed 25.09.18).

Fruegaard, T., Christensen, T.H., and Astrup, T. (2010). Energy recovery from waste incineration: Assessing the importance of district heating networks. Waste Management, 30(7), 1264–1272.

Kirkeby, J., Grohnheit, P.E., Andersen, F.M., Herrmann, I.T., and Karlsson, K.B. (2014). Experiences with waste incineration for energy production in Denmark.

Kumbartzky, N., Schacht, M., Schulz, K., and Werners, B. (2017). Optimal operation of a CHP plant participating in the German electricity balancing and day-ahead spot market. European Journal of Operational Research, 261(1), 390–404.

Madsen, H. (2018). Time series analysis. Assignments and Data. < http://www.imm.dtu.dk/~hmad/time.series.analysis/assignments/> (accessed 25.09.18).

Rolfsman, B. (2004). Combined heat-and-power plants and district heating in a deregulated electricity market. Applied energy, 78(1), 37–52.

Ryu, C. and Shin, D. (2012). Combined heat and power from municipal solid waste: current status and issues in South Korea. Energies, 6(1), 45–57.

Thiele, A., Terry, T., and Epelman, M. (2009). Robust linear optimization with recourse. Rapport technique, 4–37.

Touš, M., Pavlas, M., Putna, O., Stehlík, P., and Crha, L. (2015). Combined heat and power production planning in a waste-to-energy plant on a short-term basis. Energy, 90, 137–147.

Zeng, B. and Zhao, L. (2013). Solving two-stage robust optimization problems using a column-and-constraint generation method. Operations Research Letters, 41(5), 457–461.

Zugno, M., Morales, J.M., and Madsen, H. (2016). Commitment and dispatch of heat and power units via affinely adjustable robust optimization. Computers & Operations Research, 75, 191–201.

