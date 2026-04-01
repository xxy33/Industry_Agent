## Page 1

Numerical simulation of flow-field and dioxins chemistry for incineration plants and experimental investigation

Antonio Ficarella, Domenico Laforgia*

Dip. di Ingegneria dell'Innovazione, Università di Lecce, Via Arnesano, 73100 LECCE, Italy

Accepted 8 September 1999

Abstract

The development of incineration units (kiln and afterburner) for hazardous wastes in terms of design and fluid-dynamic optimization has been carried out together with definition of a new design methodology. An extensive theoretical and experimental analysis has been carried out on a hazardous waste incineration pilot plant to test the methodologies and to optimize the entire system in terms of reduction of the polluting emissions and higher combustion efficiency. In particular, the combustion chamber and the afterburner have been thoroughly studied. A computer code for multiple chemical reactions occurring in an afterburner chamber of an incineration system was developed, based on the equations presented herein, to evaluate the decomposition rate of dioxins for different chamber geometries. The results of these analysis are presented herein. © 2000 Elsevier Science Ltd. All rights reserved.

Introduction

The present paper will discuss the results of an extensive research project carried out in order to investigate the influence of the design and the operating parameters on the overall performance of a hospital waste incineration pilot plant (800 kW thermal). The project has been carried out together with the Consortium for Ambient Protection (Co Pr Am) with the financial support of National Act 64/86. The main object of the research was the experimental characterization of a pilot plant and the optimization of such plant design. The extensive experimental campaign and the mathematical modeling carried out were aimed at:

- evaluating the performance of the incinerator operating with combustion air in co-current or counter-current flow, and evaluating the performance of the two-chamber combustion unit;
- evaluating the ideal air distribution between the two chambers of the kiln and the optimal over- and under-fire air flows;
- assessing the possibility of burning different wastes;
- optimizing the fumes (off-gases);
- creating a tool to analyze the performances of similar systems varying all the geometrical parameters.

The hazardous hospital waste incineration pilot plant analyzed is characterized by the fact that it can handle solid, pasty and liquid wastes. The incineration facility consists of charging equipment including a conveyor belt and a kiln-charging hopper, a primary combustion chamber comprising a stationary chamber and a rotating one, followed by an after-burner and a flue-gas treatment system.

In particular, in the present paper the primary combustion kiln (a two-chamber combustion unit) and the secondary combustion after-burner will be thoroughly analyzed. The results are discussed in two parts: the first part of the paper deals with the theoretical investigation of the primary combustion chamber geometry which has led to an optimized geometry. A comparative study of the geometries is made in terms of temperature profiles, emissions level and combustion efficiency, so as to determine the advantages and disadvantages of the optimized geometry over the previous one. The second part of the paper describes the afterburner in terms of burn-out behavior, effects of turbulence, pollutants formation and the whole experimental analysis.

## Page 2

1. Part I

1.1. Description of the incinerator primary combustion chamber

The pilot plant under investigation can dispose 200 kg/h of waste (0.84 MJ/kg of LHV). The two-chamber combustion unit has been designed to operate concurrent (the gas flow is in the same direction as the waste flow) or counter-current flow (the gas flows opposite the flow of waste). The combustion chamber is schematically shown in Figs. 1.1 and 1.2. It comprises a stationary chamber and a rotating one. The kiln speed is variable from 7 to 24 revolutions per hour and is normally run at approximately 9 revolution per hour. The chamber is lined with refractory and is generally operated at a temperature of 1250–1350 K. As illustrated in Fig. 1.2 the conventional grate has been replaced by lateral air ports located at combustion level. Other overfire and underfire air is provided by air nozzles. Secondary air nozzles have been installed in the rotating chamber atop the ash collection to be activated when the system operates counter-currently. Internal paddles help the motion along the chamber length to promote turbulence of the feed. Each combustion chamber is provided with separate flue-gas outlets which can operate independently.

Waste is charged in the stationary chamber through a charging door and conveyed by means of an intermittently operated shaft feed mechanism that pushes the material into the combustion chamber.

As stated above, one of the main objectives of the present investigation is the optimization of the combustion chamber and the assessment of a code to manage the combustion chambers varying the quality of waste to be burned. To this aim, temperature distribution, particles residence time, turbulence levels, and the characteristics of the flow field were simulated. For each of them a sensitivity analysis has been carried out varying the method of processing (parallel flow or counter-current flow), the volume of the stationary chamber, the diameter of the rotary chamber and the air distribution. Gas paths were calculated to highlight the characteristics of the motion field and to determine residence times in combustion.

1.2. Simulation model developed for the combustion chamber

A simulation model has been developed using a general computational code (Ref. [1]) which models these phenomena by solving the conservation equations for mass, momentum, energy and chemical species using a control volume based on finite difference technique. The governing equations are discretized on a curvilinear grid to enable computation in complex or irregular geometries. A body-fitted coordinated technique has been chosen to create a grid of cells that conformed to the geometric boundary of the chamber. Steady state conservation equations of mass, momentum, and energy describe the flow patterns inside the system (Essenhigh and Kuo, [2] Jeong and Ha, [3]). The turbulence behavior has been modeled by standard \( k - \varepsilon \) model (Hinze, Ref. [4]) using the Boussinesq hypothesis; whereas Arrhenius equation was used to control the chemical kinetics.

Equations were solved via higher order upwind schemes. The set of equations obtained has been solved by a semi-implicit iterative scheme, which starts from initial conditions and converges to the steady-state correct solution after performing several iterations.

The modeling has been carried out in two phases: first, the external profile of the computational domain followed by the mapping of the domain in calculation cells. Only one half of the physical domain has been included in the computational domain, with symmetric boundary conditions prescribed at the center plane. A 3D view of the combustion chamber is shown in Fig. 1.3.

The combustion has been simulated assuming the waste charge as a compact cubic slab whose faces were classified as inlet surfaces from a gas having the same characteristics of the waste pyrolysis; in such a way this gas was injected in the calculation domain, temperature and composition of this gas were calculated as suggested in Brunner [5]; Holman [6]; Perry [7]; Hughes and Brighton [8]; Brunner [9]. The mixing with the combustion air introduced by the underfire and overfire ports completes the schematization of the combustion. The size of the profile of the waste slab has been evaluated considering the amount of refuse treated, the mean time required for evaporation and mean ash residue. In particular, for 200 kg/h of waste a mean time of destruction of 90% of the waste equal to 510 s. has been calculated. To reduce the calculation time, the solution convergence technique has been optimized. By means of a control of the global mass and energy balances, a calculation technique could be determined to

## Page 3

converge all the variables in a reasonably short calculation time. The algorithm identified comprises a 3-step process. In each of the three steps the convergency parameters that control the solution must be properly set up. In the first step, the contemporary solution of all the conservative equations considering a first level of convergence with a higher error (higher residuals) is accomplished; in the second step, the sole equation of enthalpy is considered up to a good level of convergence (lower error or lower residuals); in the third step, the conservative equations are processed until the final convergence criterion. The convergence is identified with a residuals summation equal to 1.0E-4 for the field of motion and 1.0E-6 for the enthalpy.

1.3. Discussion of results

The temperature distribution, residence times in the kiln chambers, turbulence level, and the characteristics of the flow field have been analyzed to optimize the incinerator.

The numerical investigation suggests that the parallel flow design (as case F in Fig. 1.4) is to be preferred because its regular flow field produces a uniform temperature distribution (Fig. 1.5) and off-gases residence times higher than 3 s (Fig. 1.6). Instead, a low turbulence level in the rotary cylinder (Fig. 1.7) and excessive temperature in the stagnation zones of the closed gas outlet (Fig. 1.5) were reported. Low turbulence can be minimized increasing the overfire air rate which will convey the burned gases towards the rotating chamber bottom before reaching the rear gas outlet. The high temperature of the stagnation zones cannot be eliminated without modifying the kiln geometry, that is to say, removing the stagnation zones, and stabilizing the waste charging. Moreover, the ash collection chamber appears to be useless because the velocity of the gases is not reduced at the exit of the rotary chamber. On the other hand, the excessive size of this chamber prevents

Fig. 1.2. Schematic of the primary combustion chamber with flow patterns: (a) parallel; (b) counter-current.

Fig. 1.3. 3-D simulation of the kiln geometry, only half body is presented.

Fig. 1.4. Trend of the flow-field in the mid-cross-section of the reacting zone for case F.

## Page 4

the full penetration of the rear air injections in countercurrent flow process.

With counter-current flow the combustion chamber has shown the formation of a recirculation zone outside the combustion path and a region of poor mixing, producing temperature stratification and stagnation. These problems are caused by the restriction between the stationary chamber and the rotating one, the unwanted air penetrating the chamber, and the excessive size of the ash collection chamber.

The restriction between the two chambers obstructs the mixing of the gas flow with the air from the rear ports, and causes a local vortex at the rotary chamber inlet (as for case A in Fig. 1.8) which prevents an adequate temperature distribution (Fig. 1.9). The air from the rear ports reaches the stationary chamber but does not produce that turbulent effect which would help the combustion. The counter-current geometry could be monitored. In case C, Figs. 1.10 and 1.11 show, in fact, that the different geometry of the passage between the stationary chamber and the rotary chamber causes an inversion of gas flows and a good turbulence within the whole rotary chamber. The volume and the shape of the ash collection chamber minimize the penetration of rear air injections determining local dissipation that does not affect the combustion zone.

The optimal configuration of the combustion chamber under investigation would require geometrical

## Page 5

Fig. 1.9. Temperature distribution in the mid-cross-section of the reacting zone for case A.

Fig. 1.10. Temperature distribution in the mid-cross-section of the reacting zone for case C.

characteristics hardly compatible with the reversibility of the system. The ideal geometry of a counter-current flow kiln requires a strong reduction of the ash collection chamber, while that of the parallel flow kiln needs the elimination of the first gas outlet and the installation of additional ports to increase the turbulence level of the flow field.

1.4. Geometry optimization of the primary combustion chamber

Based on the results of the fluid dynamic analysis two new simulations (case L and M of Table 1) have been carried out using different models according to the type of process (parallel flow or counter-current flow). In particular, in the case of counter-current flow the ash discharge zone has been remarkably reduced by a conic structure closing on a rear port. Ash is discharged into a discharge chute at the bottom of the ash collection zone.

In both processes, improving the geometry of the stationary chamber, the dead zone of waste introduction has been eliminated and the volume of the two chambers has been modified to obtain the maximum continuity between the combustion zones. Lastly, another overfire air port has been installed in the stationary chambers on the arch joining the gap and the stationary chamber (Fig. 1.12). The modifications improved the fluid-dynamics of the kiln reducing or eliminating the above mentioned anomalies.

In the case of parallel-flow process, a visible improvement of the average turbulence level and a more homogeneous temperature distribution can be observed (Figs. 1.13 and 1.14). The use of new overfire air injection, exemplified in Fig. 1.15 for case N, provides a quite good gas velocity at the bed of the rotating cylinder, which is useful to complete the ashes combustion process and a strong mixing just above the waste bed.

The improvements in the counter-current flow operation are more significant for they signify a better employment of the rotating chamber and no temperature traverse stratification (Fig. 1.15 for case O). The parallel-flow system seems to be more advantageous, provided that the geometry of the combustion chambers and the distribution of nozzles and ports are carefully designed. In particular, the passage between the stationary chamber and the rotating one needs to be very smooth to

## Page 6

Table 1
List of the different geometries and feeding air

| Cases | Geometry | Mode | Stationary chamber volume (m³) | Rotary chamber diameter (m) | Underfire air %a | Overfire air %a |
|-------|----------|------|-------------------------------|-------------------------------|-----------------|-----------------|
| A     | Original  | Countercurrent | 3.11                            | 1.4                            | 70              | 30              |
| B     | Original  | Countercurrent | 2.5                             | 1.2                            | 70              | 30              |
| C     | Original  | Countercurrent | 3.11                            | 1.2                            | 70              | 30              |
| D     | Original  | Countercurrent | 3.11                            | 1.2                            | 50              | 50              |
| E     | Original  | Countercurrent | 3.74                            | 1.4                            | 70              | 30              |
| F     | Original  | Parallel   | 3.11                            | 1.4                            | 70              | 30              |
| G     | Original  | Parallel   | 2.5                             | 1.4                            | 70              | 30              |
| H     | Original  | Parallel   | 3.11                            | 1.2                            | 70              | 30              |
| I     | Original  | Parallel   | 3.11                            | 1.2                            | 50              | 50              |

| Cases | Geometry | Mode | Underfire air % | Overfire 1 air % | Overfire 2 air % | Back nozzles air % |
|-------|----------|------|----------------|-------------------|-----------------|-------------------|
| L     | Optimized | Countercurrent | 60 | 10 | 10 | 20 |
| M     | Optimized | Parallel | 50 | 20 | 20 | 10 |
| N     | Optimized | Parallel | 60 | 20 | 20 | 0 |
| O     | Optimized | Countercurrent | 60 | 15 | 15 | 10 |

a % of the total air mass flow.

Fig. 1.12. Trend of the flow-field in the mid-cross-section of the reacting zone for case L.

Fig. 1.13. Trend of the turbulent kinetic energy in the mid-cross-section for case M.

prevent the formation of stagnation zones and obstacles to the mixing.

Such considerations suggest some technical modifications in the primary combustion chamber design to accomplish a complete combustion. Considering the flow direction and temperature in the neighborhood of the fuel, the stationary chamber should take an egg-shaped geometry with the elongated side facing the rotating chamber, equipped with a grate to introduce underfire combustion air (Fig. 1.17). This geometry is particularly well-suited for it allows the maximum exploitation of the kiln walls radiation and a very strong reduction of the dead zones; it also matches the predicted gas flow and links up with the rotating chamber.

With an egg-shaped chamber the overfire air could be introduced tangential to the walls above and front rear of the waste bed so to reach the burned gases from above cooling down the walls and favoring their entry in the rotating chamber. Also the length and diameter of the rotating chamber should be limited to maintain a good turbulence level.

To provide adequate oxygen to complete the combustion of the gases a fixed ring to distribute the air with tangential air injections should be mounted at the end of the rotating chamber and before the ash collection

## Page 7

chamber facing the kiln to generate a counter-current flow. The increase in secondary air flow will result in higher turbulence and lower temperature of the rotating chamber walls.

Also for the second gas outlet an egg-shaped geometry is to be preferred. In this case, additional overfire air ports would be replaced by the fixed distribution ring.

1.5. Concluding remarks for Part I

The 3-D numerical simulation, based first upon the standard geometrical configuration of a two-chamber kiln incineration system and then upon the research of innovative geometrical solutions, has resulted in important considerations concerning the design of incineration kilns.

The simulation code revealed a useful tool to design and optimize the kiln. The results of this study have been summarized as follows:

- the best configuration is the parallel-flow system where residence times, a good turbulence in the burning zone, a uniform temperature and a regular flow field can be guaranteed;
- the counterflow system reveals a difficult mixing due to the formation of recirculation zone not involving the stationary chamber which causes a non uniform temperature;
- dead zones like the charging of wastes have to be reduced as much as possible;
- each geometrical discontinuity in the gap between stationary and rotating chamber is to be avoided to accomplish an efficient kiln operation;
- the velocity of air introduction of single groups of ports on the flow field is quite limited if not coordinated with the regulation of all the ports groups. More ports regularly distributed within the system implies a synergetic effect higher than the one produced by fewer ports. The latter produce also local dissipations which do not influence the flow behavior though they increase the turbulence effect.

A final optimized geometry, Fig. 1.17, has been proposed for a future experimental investigation.

## Page 8

2. Part II

2.1. Description of the afterburner chamber

The secondary combustion chamber (or after burner) forms an integral unit with the rotary kiln. It is placed immediately downstream of the two-chamber kiln in order to destroy the organics in the gas stream exiting the kiln by providing specific temperature and residence time conditions. The afterburner chamber (Fig. 2.1) can be divided into a mixing (stirring) chamber and reacting one (Rao, [10] Kuo, [11]). In the mixing chamber, the exhaust gas from the kiln combines with tertiary air and gas from burners, while temperature reaches the pre-selected level; in this zone mass flow and mean enthalpy variations occur (except of losses), together with mixing and chemical reactions. In the reacting (or plug-flow) zone, downstream of the blades, no mass- and mean-enthalpy variations occur. Chemical reactions take place with local variations of temperature, turbulence level and composition. Bulk residence time was calculated in this high temperature zone because it affects the pollutants decomposition. Suitable lades have been installed to vary the swirl level and so to optimize combustion. Regulations require the combustion of the material at 1223 K with a 2-s residence time and an inlet velocity of 10 m/s. All these parameters have been considered in the standard design and will be verified with the fluid-dynamic one.

2.2. Bulk residence time calculations

The determination of the ability of an afterburner chamber to destroy the pollutants in the off-gas of a particular waste incineration, requires consideration of the bulk residence time, and thus of the geometry of the chamber and the temperature distribution within it (Swithenbank, [12] Coghe, [13] Rovaglio, [14]). A first approximation, used for design purposes, is to assume a plug-flow in the chamber, with no longitudinal mixing of gaseous combustion products. The temperature, composition and velocity of the gases are uniform at any cross-section of the chamber. The design residence time \( t_r \), design can be defined as the ratio of the chamber volume \( V \) to the gas volume-flow \( Q \):

\[
t_r, \text{design} = \frac{V}{Q} \tag{1}
\]

Plug flow is an ideal flow which is not realized in actual afterburner chamber. There will be some longitudinal mixing, and a portion of the gas may find a faster path than the average gas flow, exiting the chamber in time less than \( t_r \). A more accurate modeling of the flow in the chamber allows us to calculate the fast-path resistance time, \( \theta \), and the residence time distribution considering all the possible paths or trajectories in the chamber for all the fluid particles that go through the chamber (Hasberg, [15] Zhu, [16] Cadoni, [17]). Then, for the different paths, a time-temperature relationship must be calculated to describe the temperature profile inside the chamber and to determine if there is a sufficient residence time inside the chamber to provide the necessary destruction parameters of a particular hazardous waste compound, using the general form of the equation of the chemical kinetic of thermal destruction (Liuzzo, [18]):

\[
\frac{d[C]}{[C]} = -Ae^{Ea/RT}dt \tag{2}
\]

The two main parameters are the design residence time and the fast-path minimum residence time \( [\theta] \). The chamber can be safely said to operate within these two trajectories. If the destruction requirements of a specific pollutant lie beneath these trajectories, the waste is a candidate for destruction in this particular chamber. If the waste characteristics are above these trajectories,

## Page 9

then the pollutant-chamber match is not good. If the waste destruction characteristics plot between these two trajectories, then the pollutant is likely a candidate for destruction in this chamber, but additional evaluations must be made.

Such evaluations include a definition of the frequency distribution of the residence time for different time-temperature paths, and then the calculation of the overall pollutant destruction using Eq. (2) for all the time temperature paths.

2.3. Mathematical code developed for the afterburner

It is necessary to describe the governing fluid flow equations, the boundary conditions, and the numerical procedure of the computer software used to perform the calculations presented hereafter.

The basic equations describing the laminar flow of continuous fluid are: conservation of mass, conservation of momentum, conservation of energy, conservation of species.

Closure of the conservation equations requires a description of the fluid density and other fluid properties. All fluid properties were defined as temperature and/or composition dependent.

Modeling of turbulent flows requires appropriate modeling procedures to describe the effects of turbulent fluctuations of velocity and scalar quantities on the basic conservation equations. While direct simulation of turbulence is currently studied at a research level, the code closes the equation set via the time averaging procedures and closure models. The conservation equations used in the code for turbulent flows are obtained from those for laminar flows using a time averaging procedure commonly known as Reynolds averaging. The value of a conserved scalar quantity (namely, velocity component, temperature, etc.) \(\phi\) in turbulent flow is assumed to be comprised of a mean value and a fluctuating part:

\[\phi = \bar{\phi} + \phi' \tag{3}\]

where \(\bar{\phi}\) is the time averaged value of \(\phi\) defined as:

\[\bar{\phi} = \frac{1}{\Delta t} \int_{0}^{\Delta t} \phi dt \tag{4}\]

and \(\Delta t\) is a time scale much larger than the largest time scale of turbulent fluctuations. Turbulent fluctuations \(\phi'\) are assumed to be random such that:

\[\bar{\phi}' = 0 \tag{5}\]

The \(k - \varepsilon\) turbulence model is an eddy-viscosity model in which the Reynolds stresses are assumed to be proportional to the mean velocity gradients, with the constant of proportionality being the turbulent eddy viscosity, \(\mu_t\).

The code uses a control volume based technique to solve the conservation equations for mass, momentum, energy, species, and turbulence quantities. This control volume based technique consists of:

- division of the domain into discrete control volumes using a general curvilinear grid;
- integration of the governing equations on the individual control volumes to construct the algebraic equations for discrete unknowns (velocities, pressure, scalars);
- solution of the discretized equations.

The control volume based technique allows to convert the differential conservation equations to algebraic equations which can be solved numerically. This control volume technique consists of integrating the differential equations about each control volume, yielding a finite-difference equation that conserves each quantity on a control-volume basis (Patankar, [19]). The code defines the discrete control volumes using a non-staggered grid storage scheme. In this scheme, the same control volume is employed for integration of all the conservation equations and all variables (pressure, Cartesian velocity components, and all scalars) are stored at the control volume cell center.

The code predicts the streakline or a path in the flow field using a stochastic calculation method which incorporates the instantaneous values of the fluctuating components of the continuous phase velocities appearing in the equations of motion, i.e.

\[u_{\infty,i} = \bar{u}_i + u'_i \tag{6}\]

The values of \(u', v'\) and \(w'\), which prevail during the lifetime of a fluid eddy that the particle is traversing are sampled by assuming that they obey a Gaussian probability distribution, so that

\[u_i = \zeta \sqrt{u'_i^2} \tag{7}\]

where \(\zeta\) is a normally distributed random number, and the remainder of the right-hand side is the local r.m.s. value of the velocity fluctuations. Since the kinetic energy of turbulence is known for turbulent flow calculations, these values of the r.m.s. fluctuating components can be obtained (assuming isotropy) as:

\[\sqrt{u'_i^2} = \sqrt{2k/3} \tag{8}\]

The value of the random number, \(\zeta\), is applied for the characteristic life-time of the eddy, defined as:

## Page 10

\[\tau = \frac{D_{\mu}^{3} \kappa}{\sqrt{2} \varepsilon} \quad (9)\]

after which a new value of \(\zeta\) is chosen. The value \(u_i\) and are \(\sqrt{\mu_i^2}\) are updated whenever migration into a neighboring cell occurs. When these two time constraints are combined, a time interval is obtained during which the turbulent velocity fluctuation remains constant. This permits the direct integration of the equations of motion to obtain a local closed form solution for the flow streaklines calculation.

The code provides the Discrete Transfer Radiation Model (DTRM) for prediction of surface-to-surface radiation heat transfer, with participating media. The described three-dimensional fluid dynamic model was used to study the afterburner chamber characteristics for design optimization. Temperature, turbulence level, velocity and composition of the gases were calculated at several cross-sections of the chamber.

The calculations were performed keeping constant the exhaust gas volume flow at the afterburner chamber exit, and bulk residence time \(t_r\) in the reacting zone, thus keeping constant the zone volume, but changing the ratio of the diameter to the height. Instead, the height of the mixing zone was kept constant for design reasons, the volume varying with the chamber diameter.

The kiln exhaust gas temperature was set to 1140 K; then, the overall mass- and enthalpy-balance equation applied to the afterburner chamber were used to determine the burner gas flow:

\[Q_e \rho_e = m_k + (1 + \alpha)m_b + m_a \quad (10)\]

\[Q_e \rho_e c_p e T_e = m_k c_p k T_k + (1 + \alpha)m_b c_p b + m_a c_p a T_a + m_b H_i \eta_b \quad (11)\]

where: \(T_a = T_b = T\) ambient, \(T_k\) and \(m_a\) are set, and the unknowns are \(m_k\) and \(m_b\).

The applied computational grid consisted of about 300,000 cells and was relatively fine for a 3D-case and with respect to the large number of variables; nevertheless, especially the spatial decomposition of the flame region is still rough.

The main computed parameters were: mean residence time; RMS of residence time frequency distribution; mean axial and tangential velocity in the chamber cross-section.

The parameters were computed using a simulation technique based on the MonteCarlo method: considering the first cross-section of the reacting zone, 100 locations were chosen at random; then, for each location, 100 flow streaklines were calculated considering the random effects of turbulence fluctuations; then, a residence-time frequency distribution (therefore based on 10,000 different streaklines) was calculated. In Table 2 the cases studied are listed with the different parameters and different geometrical features analyzed. Fig. 2.2 shows the typical results of streakline calculations considering different locations at the inlet cross section of the reacting zone; while Fig. 2.3 shows streakline calculations considering the same initial location and random fluctuations in the velocity due to the turbulence. Considering the residence time for each calculated path, \(t_{ri}\), the mean residence time \(t_r\), mean was calculated as the average value of the calculated frequency distribution, while the mean axial and tangential velocity in the cross-section was calculated weighting the velocity in each grid cell with the mass flow. Constant and varied parameters of the calculation are shown in Table 2. Factorial design of the experimental matrix was used to reduce the cases to be analyzed, based on the analysis of variance technique.

2.4. Dioxins formation

The term “dioxins” is a generalization of chlorinated organic compounds, some of which have been found to be extremely hazardous to life in minute quantities. Even public opinion is concerned about the disposal of refuse by municipal incinerators believing that these compounds may be generated by incineration processes.

The used kinetic model of the Tetrachlorodibenzop-dioxin (PCDD) mechanism of generation and decomposition in the gas phase formed by the off-gas of dangerous waste incineration, includes the steps indicated in Table 2, and follows the model suggested by Misiti et al. [20]. The thermal direct decomposition of chlorinated phenols was neglected, considering only the decomposition mechanics of reactions 1, 2 and 3 of Table 3.

The reaction rate is controlled by an Arrhenius kinetic rate expression. Modeling of source terms in species equations requires a description of turbulence-chemistry incineration. The problem of mathematical modeling of turbulent chemistry is the problem of modeling turbulent flow and chemical kinetics as well as the interaction between the flow and the chemical reactions. The main features of the reaction model can be described as follows. Reactants and products occur in separate eddies, due to their very low concentration (of the order of \(10^{-6} \div 10^{-12} \text{ gmol/m}^3\)). Due to the fact that in most cases chemical reactions occur very rapidly, it can be assumed that the reaction rate will be determined by the rate of intermixing on a molecular scale of reactants and products eddies: in other words, by the rate of dissipation of the eddies that is the rate at which the turbulent eddies release their reacting contents. Since products and reactants appear as fluctuating intermittent quantities, there will be a relationship between the fluctuation

## Page 11

Table 2
List of the different parameters and shapes studied

| Parameters                  | Value          |
|----------------------------|----------------|
| Computed parameters        |                |
| Mean residence time         |                |
| RMS of residence time distribution |                |
| Mean axial velocity in the cross-section |                |
| Mean tangential velocity in the cross-section |                |
| Constants values             |                |
| Mean residence time (s)     | 2              |
| Chamber temperature (K)     | 1223           |
| Outlet flow (Nm\(^3\)/s)     | 0.71           |
| Kiln exhaust temperature (K) | 1140           |
| Afterburner chamber volume (m\(^3\)) (2) | 6.35          |
| Height of the mixing zone (m) | 2.43          |
| Varied parameters of the chamber |                |
| Cases                      | Chamber height (m) | Chamber diameter (m) | Chamber height (m) | Gas inlet angle \(^\circ\) | Blade angle \(^\circ\) | Blade length (m) | Blade length (m) |
| P3324                      | 4.12            | 1.4             | 2.94            | 45               | 30               | 0.21            | 0.29            |
| P3440                      | 4.12            | 1.4             | 2.94            | 90               | 45               | 0.41            | 0.57            |
| P3132                      | 4.12            | 1.4             | 2.94            | 67.5            | 135              | 0.31            | 0.43            |
| P7434                      | 8.08            | 1              | 8.08            | 45               | 45               | 0.31            | 0.31            |
| P7342                      | 8.08            | 1              | 8.08            | 67.5            | 30               | 0.41            | 0.41            |
| P7120                      | 8.08            | 1              | 8.08            | 90               | 135              | 0.21            | 0.21            |
| P1330                      | 2.02            | 2              | 1.01            | 90               | 30               | 0.31            | 0.62            |
| P1422                      | 2.02            | 2              | 1.01            | 67.5            | 45               | 0.21            | 0.42            |
| P1144                      | 2.02            | 2              | 1.01            | 45               | 135              | 0.41            | 0.82            |

\(^\text{a}\) Respect to the chamber axis. \(^\text{b}\) Of the reacting zone.

and the mean concentration of the species. Consequently, the rate of dissipation can be expressed by the mean concentration of the reacting species: accordingly, the rate of reactions can be expressed by (Magnussen, [21]):

\[\frac{d[C]_{ik}}{dt} = -\frac{A}{v_{ik}} \frac{\varepsilon}{\kappa} \alpha_i \rho \tag{12}\]

Where the constant \(A\) assumes the value of 2 for reactants and 0.5 for product. Both the reaction rates from Arrhenius expression and the eddy-break-up-model were calculated: the lower of these two rates (e.g. the limiting rate) is used as the reaction rate. The steps of the solution procedure used in the present analysis are the following:

1. The conservation equations for the turbulent flow (with combustion) in the afterburner chamber were solved via the simulation code.
2. The same code predicts the streamlines (or paths) in the flow-field using a stochastic calculation method which incorporates the instantaneous values of the fluctuating components of the phase velocities appearing in the equation of motion.
3. Along the predicted streamline, velocity, temperature and oxygen availability (from the combustion calculations performed) profiles were determined.

## Page 12

Table 3
Mechanism of dioxins generation and decomposition

| N. | Reaction | Preexponent | Units | Activation energy | Units |
|----|----------|-------------|-------|----------------|-------|
| 1  | P→P° + H | 3.16E + 15 | 1/s   | 86,500          | cal mol/K |
| 2  | P + OH → P° + H₂O | 1.00E + 09 | 1/mol s |                |       |
| 3  | P° → Pr | 3.98E + 13 | 1/s   | 57,654          | cal mol/K |
| 4  | P + P° → PD + Cl | 1.00E + 09 | 1/mol s | 26,000          | cal mol/K |
| 5  | PD → D + HCl | 1.00E + 14 | 1/s   | 45,000          | cal mol/K |
| 6  | PD + OH → D + H₂O | 1.00E + 09 | 1/mol s |                |       |
| 7  | P° + R → P + R° | 1.00E + 08 | 1/mol s | 26,000          | cal mol/K |
| 8  | P° + OH → Pr | 1.00E + 09 | 1/mol s |                |       |
| 9  | D → Pr | 3.16E + 15 | 1/s   | 80,000          | cal mol/K |
| 10 | D + OH → Pr | 1.00E + 08 | 1/mol s |                |       |
| 11 | P° + O₂ → Pr | 1.00E + 08 | 1/mol s |                |       |
| 12 | R + OH → R° + H₂O | 1.00E + 09 | 1/mol s |                |       |
| 13 | R → Pr | 1.00E + 16 | 1/s   | 90,000          | cal mol/K |

P = polychlorinated phenols
P° = polycholinated phenoxy radical
PD = polychlorinated phenoxyphenol
D = dioxins
R = generic organic molecule
R° = generic organic molecule without an hydrogen atom
Pr = generic chemical compound

4. The dioxins generation and destruction rates, using the chemical and turbulence models, along the selected streamline, were evaluated.
5. A simulation technique, based on Monte Carlo method, was used to calculate the overall ability of the afterburner chamber to destroy the pollutants considering stochastic-calculated turbulent streamlines.
6. The effect of different geometric (design) parameters was evaluated.

2.5. Discussion of results for residence time and temperature calculations

In Table 4 computed mean residence time and r.m.s. of the related frequency distribution (expressed as percent of the mean value) are reported.

Figs. 2.4–2.7 depict the flow-field and temperature distribution in a longitudinal section through the afterburner chamber for P1330 and P7342 cases. Particularly, the flame zone is worthy of remark. The velocity distribution in the reacting zone is far from being uniform: this suggest that the disturbance heavily affects the flow, yielding to a contraction of the flow-field, due to the intersection of kiln gases and flame: the main flow is bent toward the chamber walls by the presence of the flame forming a large zone in the chamber where axial velocity is low, while near the wall the axial velocity is higher then the design value. The distance needed to approach the velocity uniform profile is of the same order of the chamber height. The computed residence time distribution at the afterburner chamber outlet is shown in Fig. 2.8 for P3324; particularly, the left branch of the distribution is essential for the burnout efficiency: the minimum residence time is about 1.3 s, while the mean residence time is 1.72 s, against a mandatory design residence time of 2 s.

Fig. 2.9 shows the calculated mean axial and tangential velocity in the cross-sections of the afterburner chamber for P3324 case; while the tangential component decreases from the inlet zone to the outlet one, from a value of about 4 m/s to zero value, the axial component is higher compared to the design value (about 2 m/s, solid line) — it is noticeable the peak at the burner level, about 2.7 m — and approaches the design value or the exit of the afterburner chamber. That confirms the presence of fast-paths in the afterburner chamber. Figs. 2.10 and 2.11 depict the influence of

## Page 13

chamber height to diameter ratio on the mean residence time and on the r.m.s. of the residence time distribution, that shows the consistence of the left branch (minimum residence time). The ratio may play an important role: the higher it is, the higher is the mean residence time (closer to the mandatory value of 2 s but anyhow lower) and the lower is the left branch distribution importance.

Fig. 2.12 depicts the variation of mean residence time for different inlet angles (with respect to the chamber axis) of the kiln off-gas. It is clear, that the mean residence time trend is to increase with the increasing of the inlet angles: it suggests that an inlet perpendicular to the chamber axis is the best design option from this point of view.

2.6. Discussion of results for dioxin destruction

The destruction kinetics and the thermal stability of chlorinated compounds are very significant for the burn-out behavior of a combustion chamber. Fig. 2.12 gives a comparison of the thermal stability of dioxins at different temperatures under ideal-plug-flow conditions, expressed as decomposition kinetics:

\[
\text{decomposition kinetics} = \frac{1}{[C]} \frac{d[C]}{dt}
\]

Fig. 2.5. Velocity vectors for P7342 case.

Three different hypotheses of initial gas-phase compositions in the after-burner chamber were considered:

(a) no presence of precursor therefore considering only dioxins thermal decomposition (reaction of Table 3);
(b) presence of precursors: chlorinated phenols \(3.16 \times 10^{-4}\) (molar fraction) dioxins \(3.16 \times 10^{-8}\) (molar fraction) other organics \(3.16 \times 10^{-2}\) (molar fraction) and oxygen concentration of 6% in volume. The results are very similar for oxygen concentration varying from 9% and 8% in volume; the precursor concentration can be considered typical of refuse incineration (Liuzzo, [18]).
(c) presence of precursors as the latter case, but with absence of oxygen (the destruction mechanism 11 of Table 3 is inactive).

Fig. 2.13 depicts the strong influence of temperature, showing a variation of the decomposition kinetics from 1–10 1/s at 1023 K to 1.000-10.000 1/s at 1473 K. It is noticeable that the complete kinetic (case b) is included between hypothesis (a) (only thermal destruction) and hypothesis (c) (destruction with precursors and absence of oxygen): while at low temperature case (a) and (b) are closed, suggesting that the oxygen controlled precursors destruction (reaction 11) is faster than the formation of dioxins via precursor decomposition (reaction 4), at higher temperature the decomposition mechanism is temperature-controlled since reaction 4 is faster than reaction 11.

Conventional incineration technology must be capable of destroying organics in waste to very high efficiencies.

## Page 14

Fig. 2.7. Temperature flow-field in the mid-cross-section of the reacting zone for case P7342.

Fig. 2.8. Residence time frequency distribution.

— typically in the order of 99.999% to 99.9999%, unless the concentration of toxic compound in the waste is very low. A minimum destruction and removal efficiency (DRE) of four nines, 99.99%, is equivalent to discharging less than one gram of compound per 10,000 grams of toxic compound burned. Fig. 2.14 depicts the relation between after burner chamber temperature and residence time to obtain a certain DRE level, under the hypothesis of a plug and isothermal flow and hypothesis (b) for the initial values of concentrations.

Plug flow is an ideal flow which, as already seen, is not realized in actual furnace. There will be some longitudinal mixing, and a portion of the gas may find a faster path than the average gas flow exiting the furnace in less than average time. Let us consider the residence-time distribution of the streaklines (flow paths) for a certain afterburner chamber with mean residence time of 2 s (defined as the ratio of the gas volume flow to the chamber volume) and different RMS (Fig. 2.15) under the hypothesis of a normal distribution. It is possible to compute, along the chosen streakline, the dioxin residue at time using Arrhenius reaction rate (Misiti, [20]).

Considering the residence time distribution on a mass flow base, where \( f_i \) (b) is the probability density function of streaklines with residence time equal to b, the dioxins residue can be evaluated as:

\[
(1 - DRE) = \frac{1}{C_0} \int_0^{+\infty} f_i(y)[C(y)]dy \quad (14)
\]

where \( C(y) \) is the computed dioxins residue for residence time equal to \( y \), considering the same initial concentration and an isothermal flow.

Fig. 2.16 shows the calculated dioxins residue, under initial conditions of hypothesis (b), for an isothermal flow at 1223 K. It is noticeable the strong influence of the fast-path minimum residence time (left branch of the time distribution): an afterburner chamber designed for a mean residence time of 2 s and an RMS of residence time distribution of 20%, shows the same behavior of a

## Page 15

chamber designed with a worse residence time of 1 s and RMS of 10%. The fast-paths with minimum residence time exerts a noticeable influence: the same figure shows that for RMS higher than 30%, the expected dioxins residue is roughly independent from the mean residence time, because of the high concentration of dioxins in the mass fractions that cross the afterburner chamber very rapidly.

In Fig. 2.17 the turbulence energy behavior is shown, together with dissipation and turbulence intensity, for a general case of an afterburner chamber with low height/diameter ratio (namely, P1330 case). For the same case, in Fig. 2.18 the dioxins decomposition kinetic-expressed as in Eq. (2.12) is shown. In Fig. 2.17, the dissipation peak in the mixing zone of the afterburner chamber, of the order of magnitude of \(10 \, \text{m}^2/\text{s}^3\), and the high level

## Page 16

rate is the Arrhenius kinetic (Eq. 2), because of the high value of the ratio \(\varepsilon /k\) (temperature-controlled zone): while the Arrhenius rate is of the order of magnitude of 1 l/s, the turbulence one is of 10 l/s; in the plug-flow (or reacting) zone (between 2.5 and 4.5 m on axial position), the turbulence mixing is the limiting decomposition rate (lower than 10 l/s, while Arrhenius rate in of the order of 10 l/s), until the turbulence level increases at the chamber exit.

Figs. 2.19 and 2.20 depict the same results for high height/diameter ratio chamber (namely P7342 case). It is noticeable, in Fig. 2.19, the higher level of dissipation in the reacting zone (downstream the flame) compared to the level of the previous case: in P7342 case the dissipation level is higher than \(1 \text{m}^2/\text{s}^3\), while in P1330 case it is lower than this value in the mixing zone (downstream 2.5 m on axial position). As Fig. 2.20 depicts, again in the reacting zone the kinetic-limiting rate is the turbulent mixing, but the turbulent mixing reaction rate is close or higher than 10 l/s, while in P1330 case it is lower than this value.

It is also noticeable that, in the reacting zone for high height/diameter ratio, the Arrhenius rate is higher for the one of low height/diameter ratio, because of the more non-uniform temperature profile in the mixing zone for P1330 case respect to P7342 case. As well as for the residence time, also the gas-paths characterized by a temperature lower than mean value exert a strong influence on the dioxins destruction as a whole. Considering:

- the different gas-path characterized by different travelling velocity;
- the values of temperature at each gas-path location;
- the level of turbulence at each gas-path location;
- the evaluation, at each gas-path location, of the chemical kinetic limiting rate (Arrhenius or turbulent mixing),

it is possible to evaluate the mean overall decomposition kinetic rate for each chamber, expressed as the rate

Fig. 2.17. Turbulence behavior–mean values, on mass-flow basis on the axis cross-section for P1330 case (Table 2).

Fig. 2.18 shows the three computed different decomposition kinetics for P1330 case (low height/diameter ratio chamber); in the mixing (inlet) zone, the limiting

Fig. 2.19. Turbulence behavior–mean values, on mass-flow basis on the axis cross-section for P7342 case (Table 2).

## Page 17

to use in the Arrhenius equation to obtain, considering the design residence time (ratio of volume chamber to gas flow — the same for all the cases analyzed), and the mean temperature (1223 K for the considered cases) the same dioxin residue evaluated using the Monte Carlo technique and the flow field-chemical kinetic coupling. As depicted in Fig. 2.21, once more to the increase of the height/diameter ratio corresponds an increase of the decomposition kinetics (or the chamber efficiency): or, in other words, the higher the design Reynolds number of the chamber is, the higher the efficiency (Fig. 2.22).

2.7. Concluding comments for Part II

A computer code for multiple chemical reactions occurring in an afterburner chamber of an incineration system was developed to evaluate the decomposition rate of dioxins for different chamber geometries. The overall model is constituted by several steps:

- combustion of the turbulent flow-field in the afterburner chamber, using a general-purpose commercially-available code;
- combustion, using a Monte-Carlo technique, of the stochastic behavior of the streaklines along the chamber, then for each streakline and for each location on the streakline, evaluation of temperature, turbulence and velocity values;
- calculation for each streakline of destruction kinetics taking into account Arrhenius rate and turbulence mixing-chemistry interaction;
- determination of the overall dioxins destruction efficiency of the afterburner chamber.

A simulation model has been set up that takes into account the influence of several effects on the overall performances of the afterburner unit. In particular, the design model has been set up considering:

1. the effect on the RMS of the different gas-paths residence time in the afterburner on the kinetic destruction of dioxins, instead of considering a mean residence time (equal to the ratio of the flow volume to the afterburner chamber volume);
2. the determination of the limiting rate of the destruction kinetic, namely, the Arrhenius rate of turbulent mixing rate;
3. the effect of low-temperature gas-paths: for example, the effect of the close-wall cooler gas-path, or deficiency in the mixing of hotter gas from the burner and colder gas from the kiln.

For all the analyzed geometries of the chamber, the numerical simulation revealed that while in the mixing (inlet) zone the controlling decomposition mechanism is the thermal-controlled Arrhenius kinetic, in the plug-flow (or reacting) zone the limiting rate is the turbulent mixing. From this point of view, the higher the height-to-diameter ratio of the chamber, the higher is the decomposition reaction rate, suggesting an optimal design of the afterburner chamber with high, as possible, Reynolds number. Calculating the overall dioxins destruction, the ratio of the afterburner height to its diameter exerts a strong influence. Increasing the height–diameter ratio, two outcomes are achieved: the increase of the residence time (for the same value of volume flow to the

## Page 18

AB volume), and an important reduction of the fast gas-path (gas-path with lower residence time with respect to the average volume); or, in other words, the reduction of RMS of the residence time of the different gas-paths in the chamber. Also the increase of the inlet angle of the gases from the kiln increases the residence time. These two effects suggest that an increase of the height-to-diameter ratio of the AB chamber will result in an improvement of the decomposition of the dioxins. Other geometrical parameters (blade length and angle, inlet angle) exert a slight influence on the turbulence mixing.

3. Experimental set-up of the kiln

The continuous monitoring of a number of parameters has been carried out to contribute to the development of innovative design proposals of incineration plants aimed at the complete control of the thermal destruction of wastes, and the reduction of the environmental impact.

A number of parameters (waste charge, undergrid air flowrate, secondary and tertiary air flowrates, chamber temperature, external wall temperature, gas pressure level, oxygen level, sulfur oxides level/CO₂ level, gases inlet temperature) have been constantly monitored and via data-base processed in different monitoring domains: in the stationary combustion chamber of the kiln, in the rotating chamber of the kiln, in the pipes connecting the kiln with the afterburner, in the afterburner and in the gas depuration system. The gas velocity and temperature have also been measured at the afterburner inlet, in the section downstream of the burner and at the afterburner outlet. To process the above-mentioned parameters a software has been created according to the following logic: regression analysis, calculation of the total mean values and of the mean values within each charge cycle, development of mass and energy balances (overall and for each cycle).

Tests were carried out using hospital wastes, but some were carried out with waste prepared in laboratory, and some others with this artificial waste mixed with the hospital ones: expired pharmaceutical products, sludge and lubricant oils.

3.1. Experimental investigation of the primary combustion chamber

The combustion efficiency (CE) expressed as the ratio CO₂/(CO₂ + CO) of the kiln increases with increased temperature in the stationary chamber (Fig. 3.1) from 99.75% at 1073 K to 99.85% at 1373 K. The parallel flow kiln has shown a better CE specially with low temperature in the stationary chamber. It should be noted, however, that only with temperatures higher that 1273 K, CE exceeds 99.9%. The combustion efficiency tends to increase with the increase of the thermal capacity of the kiln and to the increase of excess air in the kiln.

The unburned ash residue (analytical determination at 823 K) depends on the waste charge treated, i.e. with 350,000 kcal/h it amounts to 1% with parallel flow and to 5% with counter-current flow to increase to 6% with both operation modes with 1,000,000 kcal/h. These trends confirm that the parallel flow is to be preferred to the counter-current flow principally at low temperatures. As for the kiln operating parameters no significant relation between the temperature of the stationary chamber and the unburned residue has been found, whereas a relation between the reduction of unburned ash residue and the excess of air has been confirmed. Fig. 3.2 shows that with 40% of excess air the unburned ash residues are approximately 6%, to drop to 1% with an excess air of 140%. With the increase of the thermal efficiency the quality of the residue worsens and their amount increases: from 200 g per kilogram of waste with 400,000 kcal/h to 350 g per kilogram of waste with 1,000,000 kcal/h.

The unburned particulate has shown little relation with the kiln's thermal efficiency, the temperature in the stationary chamber and the excess of air; similarly, the direction of the flow (parallel flow and counter-current flow) has not produced important differences. The amount of particulate is of 30 g/kg of waste charged.

Fig. 3.1. Kiln's combustion efficiency.

Fig. 3.2. Unburned ash residues in the kiln.

## Page 19

with 400,000 kcal/h whereas it decreases up to 10 g/kg of waste charged with 1,000,000 kcal/h. With the counter-current flow there is a lower emission of the particulate. On the contrary, the relation between the particulate rate and the temperature in the stationary chamber or the excess air is not very significant. Conversely, CO emissions are strongly related to the stationary chamber temperature as shown in Fig. 3.3, going from 6 g of CO per kilogram of waste at 873 K to 1 g of CO per kilogram of waste at 1372 K. The excess air does not influence the formation of CO in the kiln.

The increase of NOx emissions, expressed as g NOx/kg of waste are not strictly correlated with the temperature nor with the excess of air.

Dioxin emissions decrease with higher thermal power due to the increase of the temperature in the combustion chamber. In fact, the temperature increase in the stationary chamber contributes to the reduction of dioxins as shown in Fig. 3.4. The graph of Fig. 3.5 shows an interdependence between dioxins and CO within the kiln, which confirms the importance of this parameter (of the increase of temperature) that is due to turbulent vortex mixing phenomena. Oxygen and excess of air in the kiln have shown a negative influence on dioxin emissions due to the temperature reduction as shown in Figs. 3.6 and 3.7: the kiln should run at optimal thermal capacity, very regular charge, low excess of air and preheating up to 950°C.

3.2. Experimental investigation of the afterburner

The particulate unburned residue (analytical determination at 823 K) exiting the afterburner has showed a reduction if the temperature inside the afterburner chamber increases: from about 50% at 972 K to 35% at 1373 K (Fig. 3.8). The dioxin destruction in the afterburner is strictly related to its temperature as Fig. 3.9 shows. The efficiency of the dioxin destruction is defined as the ratio of the destroyed dioxins to the amount of dioxins entering the afterburner. With a remarkable efficiency (>90%) obtained with artificial waste burning with parallel flow at more than 1173 K, a dramatic reduction has been noted, up to 10%, with hazardous wastes. With counter-current flow the efficiency values align with those obtained with the parallel flow (though the comparison has been carried out between artificial hospital wastes with parallel flow and standard hospital wastes with counter-current flow). Hazardous wastes have shown good results.

The factors that may influence the destruction efficiency are the residence time different turbulent mixing, Oxygen content and dioxins precursors’ concentration;

Fig. 3.3. CO concentration in the kiln off-gases.

Fig. 3.4. Dioxins concentration in the kiln off-gases.

Fig. 3.5. Dioxins concentration in the kiln off-gases.

Fig. 3.6. Dioxins concentration in the kiln off-gases.

## Page 20

whereas it does not seem to be influenced by the initial concentration of dioxins (Ficarella and Laforgia, [22]; Ficarella et al. [23]). The influence of the precursors' level on destruction efficiency were not measured, whereas that of the average oxygen content was proved quite weak.

The relation between CO concentration and the reduction of dioxins is quite interesting. Fig. 3.10 shows, in fact, that with any kind of waste and mode of operation (parallel or countercurrent) the destruction efficiency decreases when the CO concentration increases: from 100% with 6 ppm of CO to 10% with 200 ppm of CO. Considering the European Commission regulations that limit to 0.1 ng/Nm\(^3\) of TCDD at the afterburner outlet (neglecting the re-formation of dioxins and the gas depuration in the following treatment section), the amount of CO at the afterburner outlet should be less than 10 ppm, with a destruction efficiency of 99.99%. The presence of CO (as the more lasting indicator for its slow conversion into CO\(_2\)) resulting from a poor turbulent mixing and/or from a low oxygen concentration, shows that those factors exert a very important influence as indicated by the theoretical calculations of dioxins dynamics. That is, the afterburner has to be designed to ensure satisfactory and homogeneous levels of temperature, residence time, and turbulent mixing.

Fig. 3.8. Unburned residues of particulate in the afterburner off-gases.

Fig. 3.9. Dioxins destruction in the afterburner.

Fig. 3.10. CO at the afterburner outlet.

Fig. 3.11, in fact, shows that higher residence times (calculated on the chamber length downstream of the last combustor) lead to higher dioxin destruction efficiency. Fig. 3.12 shows the relation between the destruction of dioxins in the afterburner and the total residence time calculated on the total length of the chamber; whereas Fig. 3.13 depicts the relation between the afterburner's temperature and the dioxins total emission expressed in µg per kilogram of waste. Beside the destruction efficiency the system has showed a tendency to reduce the emission of dioxins when the global temperature increases, passing from 3.5 µg per kilogram of waste at temperatures lower than 750°C with 0.1 µg of dioxins per kilogram of waste. The dioxins emission has been favorably influenced by the afterburner's temperature and the Reynolds number as shown in Fig. 3.14. The correlation shows that to obtain emissions of 0.1 ng/Nm\(^3\) of TCDD the Reynolds number has to be higher than 30,000. Correlations have shown an increase in the dioxin emissions at the increase of O\(_2\) concentration in the afterburner (measured at the inlet of the fume depuration section; Fig. 3.15), at the increase of the excess of air in the afterburner, and at the decrease of temperature (Fig. 3.16). After all, increasing oxygen, or the excess of air, with a subsequent reduction of temperature, is damaging for

## Page 21

dioxin emissions. Dioxins destruction efficiency is little influenced by temperature, whereas it is strongly influenced by a low CO content and a high residence time. On the whole, the increase of the kiln's thermal power seems to influence favorably the dioxins reduction efficiency probably due to intermediate factors like the kiln's higher temperature and better temperature level. Lastly, Fig. 3.17 shows that CO at the afterburner outlet decreases when the temperature increases producing the aforementioned effects of the dioxins emission, whereas the level of NOx increases (Fig. 3.18). The afterburner's combustion efficiency has always been high though it did not show any significant relation with the other parameters. Finally, the tests have demonstrated that the combined combustion of hospital toxic waste and sludge causes the presence of particulate in the fumes and deposits on the system's walls. Consequently, the amount of the latter, when not completely eliminated, should be reduced to avoid these problems to the combustion process.

## Page 22

ratio > 7; which means that it is not recommended to use lower flowrates. Whereas for higher flowrates, high Reynolds number can be obtained using technically feasible lower height/diameter ratios assuming an incineration of 2,500,000–5,000,000 kcal/h and considering the following conditions:

- 2 s residence time;
- height/diameter ratio > 3 to avoid fluid particles with different residence times;
- Reynolds number > 30,000

an optimal sizing with a fumes flowrate of 10,000 Nm³/h (about 2,500,000 kcal/h) can be achieved.

**Acknowledgements**

The authors would like to thank the Consortium Co Pr Am for the financial support given.

**References**

[1] Fluent Incorporated. User Guide, 1991.
[2] Essenhigh EH, Kuo JT. Development of physical and mathematical models of incinerators. Part I: Statement of the problem. ASME Conference on Combustion and Emission Phenomena in Incinerators, July 1970.
[3] Jeong SH, Ha MY. Computer modeling of the continuous annealing furnace. Journal of Energy Resources Technology, 1992.
[4] Hinze JO. Turbulence. New York: McGraw-Hill Publishing Co, 1975.
[5] Brunner CR. Handbook of incineration systems. New York: McGraw-Hill Inc., 1991.
[6] Holman JP. Heat transfer. New York: McGraw-Hill Publishing Co, 1989.
[7] Perry JH. Chemical engineers' handbook. New York: McGraw-Hill, 1959.
[8] Hughes WF, Brighton JA. Fluid dynamics. New York: McGraw-Hill, 1967.
[9] Brunner CR. Handbook of hazardous waste incineration. New York: McGraw-Hill, 1991.
[10] Kuo TJ, Essenhigh RH. Characterization of stirring factors by cold-model simulation. ASME Conference on Combustion and Emission Phenomena in Incinerators, July 1970.
[11] Kuo TJ, Kuwata M, Shieh W, Essenhigh RH. Development of physical and mathematical models of incinerators, Part II: Initial testing of a real system. ASME Conference on Combustion and Emission Phenomena in Incinerators, July 1970.
[12] Swithenbank J. Mathematical modeling as a tool for waste incinerator design and optimisation. Waste incineration technology Workshop, 1–3 Oct. 1991, Bari, Italy.
[13] Coghe A, Antoni L, Gamma F, Ghezzi U, Brunello G. Influenza della configurazione sulle caratteristiche di turbolenza nella camera di post-combustione di un inceneritore: analisi sperimentale con l'impiego di un modello. 42° Congresso Nazionale dell'Associazione Termotecnica Italiana-ATI Genova 8–12 Sept. 1987.
[14] Rovaglio M, Falcon JA, Porcari G. Efficienza aerodinamica e definizione del numero di Reynolds efficace nelle camere di post-combustione con effetto di swirl. La Termotecnica, Nov. 1990.

**4. Conclusions**

A methodology to design and optimize incineration plants is provided. A series of numerical and experimental tests on an incineration plant for hospital wastes has been carried out to analyze the parameters that influence the plant's performance. The parallel-flow kiln has better performances than the counter-current kiln as for the unburned in the residues and the combustion efficiency of the kiln.

Dioxins emission depends both on the thermal efficiency of the combustion chamber (temperature and excess air) and on the turbulent mixing (associated with CO amount). As for the afterburner, temperature was not the most important parameter of the destruction efficiency of dioxins, while, on the contrary, the level of turbulent mixing and the residence time proved to be significant. Since the excess air has a negative influence on the destruction efficiency it should not be increased.

Summing up, the parameters to be considered are: temperature, residence time, Reynolds number, and CO grade which should be especially studied for it results from the chemical kinetics within the afterburner. The Reynolds number as a design parameter can be varied if the combustion chamber design varies. Furthermore, for gas flowrates in the range of 3000–3500 Sm³/h, Reynolds numbers > 30,000 can be achieved using a very high and technically unfeasible height/diameter ratio > 7; which means that it is not recommended to use lower flowrates. Whereas for higher flowrates, high Reynolds number can be obtained using technically feasible lower height/diameter ratios assuming an incineration of 2,500,000–5,000,000 kcal/h and considering the following conditions:

- 2 s residence time;
- height/diameter ratio > 3 to avoid fluid particles with different residence times;
- Reynolds number > 30,000

an optimal sizing with a fumes flowrate of 10,000 Nm³/h (about 2,500,000 kcal/h) can be achieved.

**References**

[1] Fluent Incorporated. User Guide, 1991.
[2] Essenhigh EH, Kuo JT. Development of physical and mathematical models of incinerators. Part I: Statement of the problem. ASME Conference on Combustion and Emission Phenomena in Incinerators, July 1970.
[3] Jeong SH, Ha MY. Computer modeling of the continuous annealing furnace. Journal of Energy Resources Technology, 1992.
[4] Hinze JO. Turbulence. New York: McGraw-Hill Publishing Co, 1975.
[5] Brunner CR. Handbook of incineration systems. New York: McGraw-Hill Inc., 1991.
[6] Holman JP. Heat transfer. New York: McGraw-Hill Publishing Co, 1989.
[7] Perry JH. Chemical engineers' handbook. New York: McGraw-Hill, 1959.
[8] Hughes WF, Brighton JA. Fluid dynamics. New York: McGraw-Hill, 1967.
[9] Brunner CR. Handbook of hazardous waste incineration. New York: McGraw-Hill, 1991.
[10] Kuo TJ, Essenhigh RH. Characterization of stirring factors by cold-model simulation. ASME Conference on Combustion and Emission Phenomena in Incinerators, July 1970.
[11] Kuo TJ, Kuwata M, Shieh W, Essenhigh RH. Development of physical and mathematical models of incinerators, Part II: Initial testing of a real system. ASME Conference on Combustion and Emission Phenomena in Incinerators, July 1970.
[12] Swithenbank J. Mathematical modeling as a tool for waste incinerator design and optimisation. Waste incineration technology Workshop, 1–3 Oct. 1991, Bari, Italy.
[13] Coghe A, Antoni L, Gamma F, Ghezzi U, Brunello G. Influenza della configurazione sulle caratteristiche di turbolenza nella camera di post-combustione di un inceneritore: analisi sperimentale con l'impiego di un modello. 42° Congresso Nazionale dell'Associazione Termotecnica Italiana-ATI Genova 8–12 Sept. 1987.
[14] Rovaglio M, Falcon JA, Porcari G. Efficienza aerodinamica e definizione del numero di Reynolds efficace nelle camere di post-combustione con effetto di swirl. La Termotecnica, Nov. 1990.

## Page 23

[15] Hasberg W, May H, Dorn I. Description of the residence-time behaviour and burnout of PCDD, PCDF and other higher chlorinated aromatic hydrocarbons in industrial waste incineration plants. Chemosphere 1989;19:565-71. [16] Zhu JG, Lai MC, Xiong TY. Numerical and experimental study of the non-reaction flowfield in cyclonic combustors. IGTI-vol. 7, ASME COGEN-TURBO, ASME 1992. [17] Cadoni V, Floris F, Partesotti C. Sulla progettazione, assistita al calcolatore, delle camere di postcombustione per inceneritori di rifiuti industriali. 45° Congresso Nazionale dell'Associazione Termotecnica Italiana-ATI, S. Margherita di Pula (CA), 18-21 Sept. 1990. [18] Liuzzo G. Combustione dei R.S.U.: aspetti scientifici normativi, tecnico-gestionali, energetici ed ambientali. Ingegneria sanitaria, n. 6 1990.

