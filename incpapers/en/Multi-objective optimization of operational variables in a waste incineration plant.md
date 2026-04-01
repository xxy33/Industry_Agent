## Page 1

Multi-objective optimization of operational variables in a waste incineration plant

S.R. Anderson\textsuperscript{a, *}, V. Kadirkamanathan\textsuperscript{b}, A. Chipperfield\textsuperscript{c}, V. Sharifi\textsuperscript{a}, J. Swithenbank\textsuperscript{a}

\textsuperscript{a} Sheffield University Waste Incineration Centre (SUWIC), University of Sheffield, Mappin Street, Sheffield S1 3JD, UK
\textsuperscript{b} Department of Automatic Control and Systems Engineering, University of Sheffield, Mappin Street, Sheffield S1 3JD, UK
\textsuperscript{c} School of Engineering Sciences, University of Southampton, Southampton SO17 1BJ, UK

Received 27 June 2003; received in revised form 1 December 2004; accepted 2 December 2004
Available online 16 January 2005

Abstract

One of the primary objectives of the operation of a waste incineration plant is to maximise throughput. However, increasing throughput can intensify the loading on the gas-clean-up system and also cause a violation of operational constraints. This may result in penalty costs due to excessive pollution emissions and the need for increased maintenance. Therefore, a multi-objective strategy is required to optimize plant operation in terms of economic and environmental goals, and operational constraints.

This paper develops a supervisory level optimization tool for a waste incineration plant, which utilises a multi-objective genetic algorithm (MOGA). A MOGA is ideally suited to providing decision support to a human operator because it returns a Pareto-optimal set of solutions; this allows the user to transparently assess the benefits and penalties associated with a range of candidate control decisions. Specifically, the tool enables controllable parameters to be adjusted for maximum throughput, whilst minimising emissions and keeping within operational constraints. The optimization procedure is independent of plant construction and waste stream input, and is demonstrated here on the model of a municipal solid waste incineration plant.

© 2004 Elsevier Ltd. All rights reserved.

Keywords: Waste incineration; Multi-objective optimization; Genetic algorithms

1. Introduction

Incineration is increasingly being used to dispose of various waste streams including municipal, hazardous and clinical waste. Benefits can be found from the reduction in waste volume, destruction of hazardous constituents and the energy that is recovered from the process (Swithenbank, Nasserzadeh, Wasantakorn, Lee, & Swithenbank, 2000). The higher level supervisory control of a waste incineration plant is typically left to the the decisions of a human operator. This is a distinct task from the automatic low-level control loops that regulate dynamic behaviour and provide dynamic disturbance rejection (see, for instance, Chen, Chang, & Chen, 2002). Decisions by the operator are based on experience and often rely on limited knowledge of the process (about the usual operating points). Decision support tools, which aid the operator, have been shown to be beneficial (particularly in related systems such as coal-fired power stations; Kalogirou, 2003). However, a methodology for effective decision support is currently lacking in waste incineration plant performance optimization.

The objectives that must be considered to assure optimal performance may be grouped by three categories: the maximization of economic performance (e.g. throughput), minimization of products of environmental concern (e.g. \(\text{NO}_x\), dioxins and carbon-in-ash) and to ensure that operational constraints are not violated (e.g. regarding temperature levels and oxygen concentration within the combustion chamber). The task of optimizing waste incineration plant performance is complicated by the trade-off that must occur when attempting to improve conflicting objectives. For instance, maximizing throughput conflicts with minimizing emissions and performing within operational constraints.

## Page 2

Such a multi-objective problem has no single solution that optimizes performance across all objectives. Rather a range of solutions will be obtained according to the specified optimization criteria, each with a unique trade-off.

Multi-objective evolutionary algorithms (MOEAs) (Fonseca & Fleming, 1995; Coello, 1999) are highly suited to problems where a range of optimal solutions are available. The use of genetic algorithms in combustion plant performance optimization (with a single objective) has been promoted in Chu et al. (2003). The advantage of using a multi-objective approach is that an optimal trade-off surface can be found in terms of all objectives of importance. The MOEA uses a population of potential solutions which can spread along the trade-off surface. This gives high flexibility to the incineration plant operator: the benefits and penalties associated with all potential decisions can be transparently assessed. This allows the operator to make an informed choice based on current operational requirements, which may change on a daily basis.

It is possible to use an approach that combines multiple objectives into a single cost function with appropriate weights for each objective (see, for instance, Canning, Irons, Mayes, & Turner, 1998). However, the selection of weights is not necessarily intuitive and more importantly limits the operator to a single solution with no knowledge of decision consequences for any other operational conditions. Therefore, MOEA has been selected in this investigation as a tool that has advantages in application to waste incineration plant optimization. In particular, a well-known MOEA, the multi-objective genetic algorithm (MOGA) (Fonseca & Fleming, 1993), with the ability to handle varying levels of constrained objectives, is applied to the problem.

The MOEA requires information on the effects of different operational conditions in order to direct the search. This means that a model of the plant must be available to test each set of input conditions. Combustion plant modelling has been successfully accomplished using neural networks (Stopford, Strachan, Turrell, & Sykes, 1998; Chang & Chen, 2000; Hao, Kefa, & Jiambo, 2001). Data driven methods are well-suited to incineration plant modelling: whilst the underlying physical functions governing behaviour are constant across all plants, each plant behaves in a unique way. Therefore, operational data, which can be routinely collected at all plants, is ideally suited to describe such individual behaviour. The relationships that need to be captured are often non-linear, which particularly motivates modelling using neural networks. In the case of this investigation, radial basis function networks (Broomhead & Lowe, 1988; Liu and Kadirkamanathan, 1999) are used to model the incineration plant.

In order to design and demonstrate the method, data was obtained from a physical model: fluid dynamic incinerator code (FLIC) (Yang, Goh, Zakaria, Nasserzadeh, & Swithenbank, 2002), developed in the Sheffield University Waste Incineration Centre (SUWIC). This model provided a well-understood, controlled test problem where the design and analysis of the optimization tool could be effectively accomplished without the additional complications and expense of using and collecting real-world data.

This paper aims to show the suitability of using MOEAs in optimizing waste incineration plant operation and to provide a decision support tool for plant operators where trade-offs in plant performance objectives may be transparently perceived. The use of MOGA in solving this problem is illustrated on a model of a municipal solid waste (MSW) incinerator, with a set of typical optimization decision variables and objectives.

Section 2 provides a brief review of MOGA. Section 3 explains the RBF modelling procedure used and Section 4 explains the FLIC model. The application of MOGA is presented in Section 5, and finally, the investigation is concluded in Section 6.

2. The multi-objective genetic algorithm (MOGA) with constraint handling

The consideration of multiple objectives in evolutionary based search algorithms has received much interest, with a number of algorithms having been proposed including MOGA, niched Pareto genetic algorithm (NPGA) (Horn & Nafpliotis, 1993), nondominated sorting genetic algorithm (NSGA) (Srinivas & Deb, 1994) and strength Pareto evolutionary algorithm (SPEA) (Zitzler & Thiele, 1999). These algorithms and variations thereof comprise the basis of the most popular MOEAs currently in use. For a review and comparison, which is beyond the scope of this paper, see Coello (1999) and Purshouse and Fleming (2001).

The commonality that links these methods is the use of Pareto-optimal ranking strategies and the use of techniques such as niching that aids in spreading the solutions along the Pareto-optimal front. The method that is utilized in this paper is a modification of MOGA that incorporates a methodology to handle constraint information (Fonseca & Fleming, 1998a), and hence, is particularly well-suited to the case of waste incineration. MOGA has been often utilized in the area of control engineering (Fleming & Purshouse, 2002) and, in particular, has been applied in the combustion-related area of gas turbine engine performance optimization (Chipperfield & Fleming, 1996).

Multi-objective optimization methods are required to be used when there is a problem that incorporates objectives that conflict, and hence, require a trade-off in the solution. The solution or decision variable vector, \( x \) will often be comprised of a number, \( m \) of adjustable parameters:

\[
x = [x_1, x_2, \ldots, x_m] \tag{1}
\]

The cost of one solution over another can be assessed by an objective function, which in the multi-objective case will be comprised of \( n \) evaluation functions, each related to a single objective:

\[
f(x) = [f_1(x^{(1)}), f_2(x^{(2)}), \ldots, f_n(x^{(n)})] \tag{2}
\]

## Page 3

where \( x^{(j)} \subseteq x \) for \( j = 1, \ldots, n \): each objective may only be dependent on a subset of the full range of decision variables.

The task in a multi-objective optimization is to find the set of decision variables that minimizes (2) according to some criteria. This is most often accomplished in MOEAs by comparing solutions in terms of Pareto-optimality: a solution is said to be part of the Pareto-optimal set if it not dominated (or out-performed) by any other solutions in terms of one or more objectives. A solution \( x^* \) can be said to be Pareto-optimal if:

\[
f_i(x^*) < f_i(x) \quad \forall \quad x \in \mathcal{X} \quad \text{for at least one } i \in \{1, \ldots, n\}
\]

(3)

where \( \mathcal{X} \) comprises the full set of all possible decision variables. Solutions can be ranked relative to each other using the concept of Pareto-dominance (Goldberg, 1989):

1. The dominant solutions are selected (in terms of Pareto-optimality).
2. This dominant set of solutions is ranked highest and then removed from the full solution set.
3. The procedure is repeated until all solutions have been ranked.

The MOGA is a method of search that can be used to solve (3), which is based on the Darwinian principle of ‘survival of the fittest’. A random initialization of solutions within the search-space leads to a multi-objective ranking, stochastic selection and crossover process that produces new individuals. These individuals can be thought of as the offspring of their predecessors. The fitter individuals within a population will have a higher chance of reproducing leading to their desirable characteristics being propagated through the search. The steps involved in the MOGA algorithm can be stated as (for more details, see Goldberg (1989) and Fonseca & Fleming (1998a):

1. Initialise candidate solutions.
2. Evaluate candidate solution performance using the objective function.
3. Rank solutions according to the given multi-objective ranking procedure.
4. Perform fitness sharing between individuals to prevent dominance by one group of solutions.
5. Select solutions for reproduction using a stochastic sampling method that is weighted by their fitness (e.g. stochastic universal sampling) to form the Parent set.
6. Apply mating restriction to the Parent set to prevent the occurrence of lethals.
7. Recombine Parent solutions to produce the Offspring solution set.
8. Select the new candidate solution set from some combination of the Parent and Offspring set.
9. Return to step 2 and repeat until the termination criteria is satisfied.

Ranking that is solely based on Pareto-optimality gives equal weighting to each objective. In real-world problems certain objectives may be more important to satisfy than others. For instance, many process plants will have hard constraints, violation of which will result in an emergency shutdown. A feature of the MOGA approach used in this investigation is the multi-objective ranking procedure, which gives the user the ability to articulate a preference for solutions beyond mere Pareto-optimality. Goal values, \( g \) are used to specify desired levels of performance (utilizing a priori knowledge), which the optimization must seek to satisfy:

\[
g = [g_1, g_2, \ldots, g_n]
\]

(4)

where there is a goal value for all \( n \) evaluation functions and

\[
f(x) < g
\]

(5)

Additionally, integer priority levels, \( p \) can be assigned to each individual objective to specify which are most important to satisfy.

\[
p = [p_1, p_2, \ldots, p_n]
\]

(6)

Objectives that have hard constraints are assigned the highest priority level. Softer constraints can be assigned lower priorities according to operational requirements. This goal and priority information can be used to perform a relative ranking of the solution set. This ranking procedure can be explained by the comparison of two candidate solutions, \( x^{(1)} \) and \( x^{(2)} \):

1. Initially the performance of \( x^{(1)} \) is compared to \( x^{(2)} \) in terms of the highest priority objectives where goals values (for \( x^{(1)} \)) are not met.
2. If the solution \( x^{(1)} \) out-performs \( x^{(2)} \) in terms of unsatisfied goals, then it is said that \( x^{(1)} \) dominates \( x^{(2)} \) and is ranked relatively higher.
3. If all goals are satisfied at the current priority level (or are violated to the same degree), then the next lower level priority objectives are considered and step 2 is repeated.
4. Finally, if all goals at all priority levels are found to be satisfied, and therefore, the dominance of \( x^{(1)} \) over \( x^{(2)} \) cannot be decided using this information, then the lowest priority level objectives are compared in terms of Pareto-optimality.

Each solution can be compared to all other solutions in this way leading to a relative ranking of the entire population. This comparison basis is referred to as preferability and more details can be found in Fonseca and Fleming (1998a). The significance of this ranking procedure is that solutions that most closely satisfy higher level priority objectives have a greater chance of propagating through the search.

3. Evaluating plant performance using radial basis function networks

An optimization study requires a way of testing, and hence, comparing potential solutions to find the best set according to the defined criteria. In this case, a radial basis function (RBF) network (Broomhead & Lowe, 1988) is used

## Page 4

to evaluate the performance of the plant under different operational conditions. RBF networks are two-layer feed forward networks that are able to approximate any continuous nonlinear function to an arbitrary accuracy (Bishop, 1995).

Given a set of of multi-input, multi-output data with \(m\) inputs, \(n\) outputs and \(N\) pairs of input and output training data vectors:

\[
\begin{align*}
x_t &= [x_1(t), x_2(t), \ldots, x_m(t)], & t &= 1, \ldots, N \tag{7} \\
y_t &= [y_1(t), y_2(t), \ldots, y_n(t)], & t &= 1, \ldots, N \tag{8}
\end{align*}
\]

where \(x_t\) is an input vector and \(y_t\) is an output data vector. Output data can be transformed so that predictions are made more robust by ensuring that they are made within limits that are physically possible. In this case, a sigmoidal transformation was used:

\[
z_i(t) = -\ln \left( \frac{1}{y_i(t)} - 1 \right), \quad i = 1, \ldots, n \tag{9}
\]

If \(z_t\) can be said to be dependent on \(x_t\), then they can be related by a fixed functional mapping:

\[
z_t = f(x_t) \tag{10}
\]

In the case of an RBF network, the input data set undergoes a non-linear transformation before mapping to the output via a set of weights. Specifically, a Gaussian RBF was used in this investigation of the form:

\[
\phi_j(x_t) = \exp \left( -\frac{\|x_t - c_j\|^2}{2\sigma^2} \right), \quad j = 1, \ldots, p \tag{11}
\]

where \(\sigma\) is the width of each RBF, \(c_j\) is the centre of the \(j\)th RBF, with \(p\) basis functions in total;

\[
\Phi(x_t) = [\phi_1(x_t), \phi_2(x_t), \ldots, \phi_p(x_t)]^T \tag{12}
\]

The transformation of each input training vector can be grouped as follows:

\[
\Psi = [\Phi(x_1), \Phi(x_2), \ldots, \Phi(x_N)] \tag{13}
\]

Therefore, the mapping referred to in (10) can be expressed for all training vector pairs as:

\[
Z = W^T \Psi \tag{14}
\]

where

\[
Z = [z_1, z_2, \ldots, z_N] \tag{15}
\]

and \(W\) is a fixed set of weights. The optimum set of weights, \(W^*\) can be found from minimizing the squared error in the usual way:

\[
W^* = (\Psi^T \Psi)^{-1} \Psi^T Z \tag{16}
\]

The user must define the structure of the network such as the number of RBFs, location of centres and widths of RBFs. A computational search may be performed to assist in the network structure selection (see for instance, Billings & Zheng, 1995 and Liu & Kadirkamanathan, 1999).

4. Physical model of a MSW incineration plant: FLIC

An MSW incinerator is required to thermally treat usual household waste such as cardboard, wood, glass, food wastes and tin cans, etc. The operation of a typical moving grate, MSW incinerator is a simple process: mixed waste is picked up from a storage bin by a grabber and dropped down a chute that leads onto the burning bed. The waste is agitated along by a moving grate system (or by rollers). Primary air is fed from underneath the bed and secondary air into the region above the burning bed to further aid in combustion of particles carried up in the gas stream (see Fig. 1). The general process can be described as:

\[
\text{Waste} \longrightarrow \text{volatile} (C_m H_n, CO_2, H_2O, O_2, CO, \text{etc.}) \tag{17}
\]

\[
+ \text{char}
\]

FLIC (Yang et al., 2002) provides a comprehensive model of all variables (both input and output) of significance concerning the operation of the burning bed in a moving grate incinerator. FLIC utilizes transport equations governing flow, heat transfer and combustion of the solid and gas phases to describe the burning bed region. The individual equations governing the reactions are too numerous to list here and require detail beyond the scope of this paper, however, the interested reader may refer to Yang et al. (2002) for more information. The combustion process can be summarized as follows (with appropriate mathematical model for each stage):

(1) evaporation of moisture from the solid waste;
(2) waste devolatilization;
(3) combustion of volatiles;
(4) gasification of char;

with further models governing:

(1) turbulent fluid flow;
(2) heat transfer in the gas-phase;
(3) heat transfer in the solid phase;
(4) radiation heat transfer in the bed.

Fig. 1. Diagram of a typical municipal solid waste incinerator.

## Page 5

Table 1
Set of input-output variables that can be set/predicted within the FLIC model

| Inputs | Outputs |
|--------|---------|
| Moisture content of waste | Carbon-in-ash |
| Calorific value of waste | Carbon monoxide |
| Waste feed rate | Nitrous oxides |
| Residence time | Sulfurous oxides |
| Primary air flow rate | Solids' temperature |
| Grate speed distribution | Gas temperature |
| Bulk density of waste | Hydrogen chloride |
| Primary air distribution | Oxygen |
| Secondary air flow rate | Heavy metals |

The differential equations contained within the models listed above are solved by iterative numerical methods, where the representation of the space of the burning bed is divided in many small sections forming a grid. The variables of interest are solved across this grid at the discrete points of intersection, where grid lines cross (also known as nodes). The only requirement for the solution of the model is that the boundary conditions at the input side of the grid are known, such as initial temperatures and waste composition.

A range of input and output variables can be described in the model and a typical selection of interest are shown in Table 1. It should be noted that any of the variables listed in Table 1 can be used in the optimization; the inputs comprise the decision variables, which must be adjusted for optimum operation. Objectives that define performance of the plant can be taken from both inputs and outputs; for instance, minimization of emissions such as \(\text{NO}_x\) and \(\text{SO}_x\) (output variables) and maximization of waste feed rate (an input variable).

5. Performance optimization of an industrial MSW incinerator

This performance optimization study investigates the use of MOGA applied to the model of an industrial MSW incineration plant. The following sections report on the problem definition, plant modelling and performance optimization.

5.1. Problem definition

The task was defined as follows. To find the set of parameter values for the operational input variables:

(1) waste feed rate, \(x_1\);
(2) residence time, \(x_2\);

that give optimal performance in terms of the following objectives:

(1) maximising waste feed rate, \(f_1 (x^{(1)})\);
(2) minimising carbon-in-ash, \(f_2 (x^{(2)})\);
(3) performing within temperature constraints, \(f_3 (x^{(3)})\);

where \(x^{(1)} = [x_1]\) and \(x^{(2)} = x^{(3)} = [x_1, x_2]\). The decision variables and objectives chosen to illustrate the optimization method comprise only a small subset of possible objectives that impact on plant performance. Each objective is chosen as a representative of the the three objective categories of concern outlined in the introduction: economic, environmental and operational.

The maximization of waste feed rate is necessary to ensure profitability. Minimization of unburnt carbon in the combustion ash (carbon-in-ash) gives a measure of the reactivity of the bottom ash collected from the incinerator: high values of carbon-in-ash engender penalty costs when sent to landfill (if over certain limits); conversely, nonreactive ash may be used in the construction industry, thereby creating a positive economic return. Temperature is chosen as an operational variable to constrain, which is a typical consideration in the operation of all waste incineration plants: excessively high temperatures may cause damage to the combustion chamber increasing maintenance costs; too low temperatures are undesirable for thorough burn-out of the waste. Peak solids' temperature was chosen as an indicator of the trend of temperature throughout the bed for different operating conditions.

5.2. Incineration plant modelling

The FLIC model was initially set up to the physical specification and usual waste content of a particular Japanese MSW incinerator; a selection of values can be seen in Table 2. All input variables were set to realistic values for a certain point of operation. The two decision variables investigated here (waste feed rate and residence time) were then varied within fixed limits about this point while other inputs were kept constant.

In the usual operation of an incineration plant, primary air flow rate, as well as other variables, would be adjusted by the plant operator based upon factors such as maintaining the best fuel/air ratio. However, such variables were left to a constant value in this investigation as they are decision variables that were not included within the model and were not significant with regard to illustrating the method of search. The important thing to note is that in a plant-wide optimization, all variables of significance should be included to ascertain the best performance conditions.

A set of output data comprising carbon-in-ash and peak solids' temperature was generated for a range of input data comprising waste feed rate and residence time from the FLIC model. The particular training and validation sets used are

## Page 6

shown in Fig. 2. RBFs were centred on each training data point (appropriate in this case because of the approximately regular grid of data points; Powell, 1987). Regularization was not needed as the magnitude of the weights were small enough to give a smooth surface.

Two separate networks were trained (on normalised data) to predict values of carbon-in-ash and peak solids’ temperature separately, which simplified the modelling procedure (widths of the basis functions were adjusted to 0.4 and 3, respectively). The prediction surface was tested on the validation data with root-mean-squared-error (RMSE) = 0.45% for the carbon-in-ash prediction values and RMSE = 2.70 Kelvin (K) (5.86%) for temperature prediction values.

Fig. 3 shows that carbon-in-ash varies in an approximately quadratic way at low residence time across all values of feed rate. This relationship changes as residence time increases to one that is approximately linear, with a slight increase in carbon-in-ash towards increased feed rate. The peak solids’ temperature appears to have a more complex relationship with residence time and feed rate. The major trends can be explained by examining different relative combinations of these input conditions and consideration of further simulation parameters:

(1) Low residence time and low waste feed rate: low residence time means that waste quickly passes through the burning bed, and in conjunction with low feed rates, this implies that there is only a thin layer of waste (and therefore fuel) on the bed. The volume of primary air is kept constant for all conditions throughout this investigation, and therefore, there is an excess of air (in this region), which leads to a damping effect on temperature and reduced burnout of the waste, hence high carbon-in-ash and a fall in peak solids’ temperature.

(2) Low residence time and high waste feed rate: under such conditions, there is a large volume of waste passing quickly through the bed which has a direct negative impact on the efficiency of combustion, e.g. the depth of the bed is large, therefore, radiation through the bed is poor and there would be a relative lack of primary air for the amount of waste. This leads to poor burn-out of the waste and high carbon-in-ash. The extra fuel that is available (resulting from higher feed rate) compared to the lower feed rate values is able to utilize what was previously excess air, therefore, higher temperatures result. However, this amount of air is not sufficient for perfect combustion conditions, in which case you would expect to see even higher temperatures.

(3) High to low residence time: Fig. 3 shows that carbon-in-ash falls with increasing residence time. This is simply explained as the waste has longer time to burn on the bed. The main trend in Fig. 4 shows that there is a rise then fall in temperature as the residence time increases. The drop in temperature at low residence times can be attributed to excess primary air. The fall in temperature towards higher residence time can be attributed to the increasing depth of the burning bed; heat energy must be radiated through a larger volume of waste, and therefore, temperature drops.

(4) High residence time and low to high waste feed rate: waste spends a long time on the burning bed allowing thorough combustion of the waste, hence low carbon-in-ash. The quadratic relationship appearing at lower residence time gradually shifts to a linear relationship with the increase in residence time. It appears, therefore, that residence time dominates the relationship with burn-out of the waste; in the limit as residence time is increased the waste will undergo thorough burn-out regardless of the feed rate, resulting in low carbon-in-ash.

5.3. Optimization results

The significant MOGA parameter values set in this investigation are shown in Table 3; the MOGA was implemented using a multi-objective ranking modification of a genetic algorithm tool box for MATLAB (Chipperfield, Fleming, &

## Page 7

Table 3
MOGA search parameters

| Parameter                  | Value |
|---------------------------|-------|
| Number of generations     | 100   |
| Population size           | 200   |
| Crossover rate            | 0.7   |
| Crossover function        | Intermediate recombination |
| Generation gap            | 1.0   |
| Selection function        | Stochastic universal sampling |
| Population encoding        | Real-valued |
| Selective pressure         | 2.0   |
| Mutation probability       | 0.1   |

5.3.1. Maximising waste feed rate and minimizing carbon-in-ash

Initially waste feed rate and carbon-in-ash were investigated in the optimization procedure, using Pareto-optimal ranking. The solution converged as expected to values of high residence time and a range of feed rate values (see Fig. 6). Fig. 5 clearly shows the trade-off that is experienced between attempting to maximise feed rate and minimize carbon-in-ash.

The secondary significance of Fig. 5 is in the gap between regions of the solution: this shows that there is a region where feed rate can be increased (between 5200 and 6300 kg/h) and no significant degradation in performance is suffered in terms of carbon-in-ash. This can be attributed to the fact that the central region of operation, where there is a gap in solutions, coincides with pre-tuned values of other operational parameters, which were kept constant during the investigation. The implication is that in the region of tuned operating points carbon-in-ash is burnt out to a constant level. As the feed rate increases the carbon-in-ash level rises, due to poor combustion resulting from the lack of air. As the feed rate decreases it is seen that carbon-in-ash also falls. This may be attributed to the stoichiometric point shifting: at mid-feed rate and mid-residence time (the pre-tuned operating point) there is the same amount of fuel on the bed as at low feed rate and high

Fig. 4. RBF model of relationship between waste feed rate, residence time and peak solids' temperature.

Polheim, 1994). A large population size was used in an attempt to fully cover the optimal front. The number of generations was set to 100 as a robust cut-off after a preliminary analysis of the apparent convergence rate: Fig. 5 shows a comparison of the Pareto-front (in terms of minimizing carbon-in-ash and maximising feed rate) found after the initialization of solutions, 10th and 100th generations (note that the figure is zoomed for clarity, and therefore, certain initial solutions are not shown, which come outside the figure limits). It is apparent from this figure that there is little difference between the solutions at the 10th and 100th iteration implying swift convergence. It should be noted that the true Pareto-optimal front is unknown in this problem, and therefore, only a relative assessment of convergence can be made as opposed to an absolute comparison. Further parameters such as cross-over rate were heuristically adjusted with experimentation.

Fig. 5. Pareto-optimal solutions based on maximising waste feed rate and minimizing carbon-in-ash at various iterations throughout the search.

Fig. 6. Location of decision variables for Pareto-optimal solutions based on maximising waste feed rate and minimizing carbon-in-ash.

## Page 8

residence time. At a constant air supply the stoichiometric point will shift with these changing conditions, improving burn-out to the region in which it moves to.

In waste incineration plant operation, a priori knowledge is usually available concerning desired levels of performance. Therefore, it is helpful to include this in the search procedure in the way discussed previously via solution ranking using goal and priority information. Therefore, goal values were set for feed rate to maximize beyond, \( g_1 \) and carbon-in-ash, \( g_2 \) to minimize below.

\[
g_1 = 7000 \, \text{kg/h} \\
g_2 = 6\%
\]

Priority levels for feed rate, \( p_1 \) and carbon-in-ash, \( p_2 \) were kept equal as both variables are arguably equally desirable to optimize (\( p_1 = p_2 = 0 \)). The optimization was then repeated using ranking based on the preferability method (Fonseca & Fleming, 1998a).

The results of the search are shown in Fig. 7. It is apparent that the region of the optimal front shown in Fig. 5 has been reduced to lie only in the area above the feed rate goal. There is a significant gap in the solution between 7200 and 7500 kg/h. With reference to Fig. 4, this can be explained as follows: there is a temperature rise towards the region of highest feed rate and highest residence time. This accounts for the lack of rise in carbon-in-ash (higher temperatures imply improved combustion, therefore, improved burn-out of waste).

5.3.2. The effect of operational constraints on optimization decisions: peak solids' temperature

The optimization for finding maximum feed rate and minimal carbon-in-ash was repeated with the addition of upper and lower temperature limits. Such limits in plant operation are often classed as hard constraints where violation results in a plant shut-down. The satisfaction of temperature limits was, therefore, classed as a higher priority objective, \( p_3 \) over feed rate and carbon-in-ash (\( p_1 = p_2 = 0 \) and \( p_3 = 1 \)). The upper, \( g_{3u} \) and lower, \( g_{31} \) temperature limits were defined to lie in the central region of operation (usually plants are required to operate away from extremes) and were specifically chosen as:

\[
g_{3u} = 1615 \, \text{K} \\
g_{31} = 1605 \, \text{K}
\]

The results from the optimization show that all preferred solutions lie within the temperature goal bounds (Fig. 8) and the carbon-in-ash and waste feed rate solutions are shifted from the initial study (Section 5.3.1) accordingly (Fig. 9). It is apparent from Fig. 9 that the optimal front is attempting to find the region in the lower right portion of the graph where both carbon-in-ash and feed rate goals are satisfied. However, the front does not cross into this preferred region (due to the temperature being too low in that area of operation), and therefore, the solutions are strung across from low feed rate and high carbon-in-ash, to high feed rate and high carbon-in-ash.

There is a steep increase in the carbon-in-ash at feed rates between 6500 and 7000 kg/h. This corresponds to the constrained temperature band entering the region of low residence time and high feed rate (the resulting increase in carbon-in-ash for these conditions can be seen in Fig. 3 and is explained in Section 5.2).

A feature of the results between feed rates of 4000 and 6500 kg/h is the gap in solutions; these show regions where increases in feed rate can be made with only a small penalty in increasing carbon-in-ash and occur mainly in two sections: either side of the mid-region of operation from 4200

## Page 9

penalty in increasing carbon-in-ash. However, in the central region (between feed rate values of 5000 and 5500 kg/h) the carbon-in-ash contours do not coincide with the temperature contours. Therefore, solutions are forced by the temperature constraints across increasing levels of carbon-in-ash.

The implication of these results is that the relationship between feed rate, residence time and temperature is approximately constant (in the region of the optimization solutions) and can be explained as follows: a decrease in residence time results in waste leaving the bed faster, and therefore, an increase in feed rate is required to maintain the same amount of fuel on the bed, and hence, a certain temperature. The further implication is that the relationship between feed rate, residence time and carbon-in-ash varies in a more complex way: as stated earlier the reason for a central carbon-in-ash region that does not vary with changes in feed rate is probably due to the fact that conditions for optimum combustion (in terms of fuel/air ratio) are met in this region and slight deviations about this point still produce good burn-out of the waste.

6. Conclusion

An optimization scheme for improving the operation of a generic waste incineration plant has been designed using a multi-objective evolutionary algorithm (specifically MOGA). The method was illustrated on the model of a MSW incineration plant (where the modelling was accomplished using radial basis functions). In this investigation a subset of typical important operational parameters and objectives were utilized to demonstrate the method. The approach will allow for extension to any further variables deemed useful to include (such as minimization of NO\(_x\) and SO\(_x\)), providing a potential plant-wide optimization procedure. It may also be applied, given suitable data, to any type of waste incineration facility.

Results from the simulation studies have demonstrated how the inclusion of additional constraints or objectives may lead to a different solution region; this often appears to take the form of distinct regions. The technique of Pareto-optimal ranking combined with goal and priority information has been shown to be ideally suited to this type of problem where a number of conflicting operational considerations must be taken into account by the plant operator. In conclusion, the use of MOGA to improve waste incinerator operation facilitates a robust plant-wide optimization procedure, across a non-linear search-space linking multiple decision variables, objectives and constraints that can be easily interpreted by a plant operator and used to improve performance.

Acknowledgements

The authors would like to thank the EPSRC for funding this work and UK industry for providing additional support.

## Page 10

ReferencesBillings, S., & Zheng, G. (1995). Radial basis function network configuration using genetic algorithms. Neural Networks, 8, 877–890. Bishop, C. M. (1995). Neural networks for pattern recognition. Oxford University Press.Broomhead, D. S., & Lowe, D. (1988). Multivariable functional interpolation and adaptive networks. Complex Systems, 2, 321–355. Canning, P., Irons, R., Mayes, I., & Turner, D. (1998). The development and application of an intelligent boiler control system. Proceedings of the British-French Flame Day – control of flames and combustion processes (p. 11).Chang, N. B., & Chen, W. C. (2000). Prediction of PCDDs/PCDFs emissions from municipal incinerators by genetic programming and neural network modelling. Waste Management Research, 18, 341–351. Chen, W. C., Chang, N. B., & Chen, J. C. (2002). GA-based fuzzy neural controller design for municipal incinerators. Fuzzy Sets and Systems, 129, 343–369. Chipperfield, A., & Fleming, P. (1996). Multi-objective gas turbine engine controller design using genetic algorithms. IEEE Transactions on Industrial Electronics, 43, 1–5. Chipperfield, A., Fleming, P. J., & Polheim, H. P. (1994). A genetic algorithm toolbox for MATLAB. Proceedings of the international conference on systems engineering (pp. 200–207). United Kingdom: Coventry.Chu, J. Z., Shieh, S. S., Jang, S. S., Chien, C. I., Wan, H. P., & Ko, H. H. (2003). Constrained optimization of combustion in a simulated coal-fired boiler using artificial neural network model and information analysis. Fuel, 82, 693–703. Coello, C. A. C. (1999). A comprehensive survey of evolutionary-based multiobjective optimization techniques. Knowledge and Information Systems, 1(3), 129–156. Fleming, P. J., & Purshouse, R. (2002). Evolutionary algorithms in control systems engineering: a survey. Control Engineering Practice, 10(11), 1223–1241. Fonseca, C. M., & Fleming, P. J. (1993). Genetic algorithms for multiobjective optimization: formulation, discussion and generalization. Proceedings of the fifth international conference on genetic algorithms Morgan Kaufmann (pp. 416–423). Fonseca, C. M., & Fleming, P. J. (1995). An overview of evolutionary algorithms in multiobjective optimisation. Evolutionary Computation, 3(1), 1–16. Fonseca, C. M., & Fleming, P. J. (1998). Multiobjective optimization and multiple constraint handling with evolutionary algorithms—part I: a unified formulation. IEEE Transactions on Systems, Man, and Cybernetics, Part A: Systems and Humans, 28(1), 26–37. Goldberg, D. (1989). Genetic Algorithms in Search, Optimization and Machine Learning. Reading, Massachusetts, USA: Addison-Wesley.Hao, Z., Kefa, C., & Jiambo, M. (2001). Combining neural network and genetic algorithms to optimize low NOx pulverized coal combustion. Fuel, 80, 2163–2169. Horn, J., & Nafpliotis, N. (1993). Multiobjective optimization using the niched Pareto genetic algorithm. Technical report 93005. Illinois Genetic Algorithms Laboratory (IlliGAL), University of Illinois, Urbana, Illinois.Kalogirou, S. (2003). Artificial intelligence for the modeling and control of combustion processes: a review. Progress in Energy and Combustion Science, 29, 515–566. Liu, G., & Kadirkamanathan, V. (1999). Multiobjective criteria for neural network structure selection and identification of nonlinear systems using genetic algorithms. IEE Proceedings Control Theory and Applications, 146, 373–382. Powell, M. J. D. (1987). Radial basis functions for multi-variable interpolation: a review. In J. C. Mason, & M. G. Cox (Eds.), Algorithms for approximation (pp.143–167). Oxford, United Kingdom: Clarendon Press.Spurshouse, R. C., Fleming, P. J. (2001). The multi-objective genetic algorithm applied to benchmark problems—an analysis. Technical Report 796. Department of Automatic Control and Systems Engineering, University of Sheffield, Sheffield, UK.Srinivas, N., & Deb, K. (1994). Multiobjective optimization using nondominated sorting in genetic algorithms. Evolutionary Computation, 2(3), 221–248. Stopford, P.J., Strachan, I.G.D., Turrell, M.D., & Sykes, J. (1998). On-line boiler performance modelling using computational fluid dynamics and neural networks. Proceedings of the British-French Flame Day – control of flames and combustion processes (p. 5).Swithenbank, J., Nasserzadeh, V., Wasantakorn, A., Lee, P., & Swithenbank, C. (2000). Future integrated Waste, Energy and Pollution management (WEP) systems exploit pyrotechnology. Transactions of the IChemE, 78, 383–398. Yang, Y., Goh, Y., Zakaria, R., Nasserzadeh, V., & Swithenbank, J. (2002). Mathematical modelling of MSW incineration on a travelling bed. Waste Management, 22, 369–380. Zitzler, E., & Thiele, L. (1999). Multiobjective evolutionary algorithms: a comparative case study and the strength Pareto approach. IEEE Transactions on Evolutionary Computation, 3(4), 257–271.

