## Page 1

COMPUTATIONAL FLUID DYNAMICS CALCULATIONS OF WASTE-TO-ENERGY PLANT COMBUSTION CHARACTERISTICSbyMiran KAPITLER\*, Niko SAMEC, and Filip KOKALJLaboratory for Combustion and Environmental Engineering, Institute for Power, Process and Environmental Engineering, Faculty of Mechanical Engineering, University of Maribor, Republic of SloveniaOriginal scientific paperUDC: 662.62:533.6.011:66.011DOI: 10.2298/TSCI10100408KThe combustion process for using municipal solid waste as a fuel within a waste to energy plant calls for a detailed understanding of the following phenomena. Firstly, this process depends on many input parameters such as proximate and ultimate analyses, the season of the year, primary and secondary inlet air velocities and, secondly, on output parameters such as the temperatures or mass fraction of the combustible products. The variability and mutual dependence of these parameters can be difficult to manage in practice. Another problem is how these parameters can be tuned to achieving optimal combustible conditions with minimal pollutant emissions, during the plant-design phase. In order to meet these goals, a waste-to-energy plant with bed combustion was investigated by using computational fluid-dynamics approach. The adequate variable input boundary conditions based on the real measurement are used and the whole computational work is updated using real plant geometry and the appropriate turbulence, combustion, or heat transfer models. The operating parameters were optimized on output parameters through a trade-off study. The different operating conditions were varied and the combustible products were predicted and visualized. Finally, the response charts and matrix among the input and output parameters during the optimization process are presented, which monitored the dependence among these parameters.Key words: municipal solid waste, bed combustion, computational fluid dynamics, numerical optimization, goal driven optimization, trade-off study, parameters correlationIntroductionNowadays, bed-combustion on a grate is the most common way to burn municipal solid waste (MSW) in waste to energy plants (WTEP). The combustion in these plants is very specific due to the characteristics of fuel (MSW), which depends on the waste's composition, such as proximate and ultimate analyses, season of the year, primary and secondary inlet air velocities and many other parameters which constantly change in some frames. The goals concern how to harmonize the optimal combustible conditions using minimal pollutant

## Page 2

emissions, during the WTEP project phase. In order to meet these goals, WTEP with bedcombustion was numerically investigated by using the computational fluid dynamics (CFD) approach [1-13], by the non-stationary calculation of the ANSYS CFX 12.0 code in a WORKBENCH 2 environment. By using this complex numerical tool, the input and output parameters were followed and their mutual interaction visualized. Mathematical models for boundary-condition predictions were developed, such as FLIC [6, 8-11] and the TAMARA [3] test project to find out combustible products distribution within the gaseous phase above the fuel bed and along the moving grate. The combustion of MSW during the gaseous combustion phase has many phases such as moisture evaporation, waste devolatilisation, combustion of volatiles, mixing and fixed carbon combustion during heterogeneous chemical reactions [10]. So the input boundary conditions have to be harmonized using these phenomena. Some optimization methods are described in literature [5, 14, 15], but these work do not discuss the interaction among the parameters, as used here.

Models description

The combustion in a WTEP is described quite accurately by a system of differential equations regarding reactive flow, the so called Reynolds averaged Navier-Stokes equations (RANS), as presented in the following form:

$$\frac{\partial \overline{\rho}}{\partial t} + \frac{\partial}{\partial x_j} \overline{\rho v_j} = 0 \tag{1}$$

$$\frac{\partial}{\partial t} \overline{\rho v_j} + \frac{\partial}{\partial x_j} (\overline{\rho v_j u_i}) = -\frac{\partial p}{\partial x_i} + \overline{f_{ui}} - \frac{\partial}{\partial x_j} (\overline{\tau_{ij}} + \overline{\rho v_j u_i'}) \tag{2}$$

$$\frac{\partial}{\partial t} (\overline{\rho h}) + \frac{\partial}{\partial x_j} (\overline{\rho v_j h}) - \frac{\partial p}{\partial t} + \frac{\partial}{\partial x_j} (\overline{q_j} + \overline{\rho v_j h'}) = \overline{I_T} + \overline{I_R} \tag{3}$$

Reynolds' stresses $\overline{\rho v_j u_i'}$ are modelled by the introduction of turbulent viscosity $\eta_t$:

$$\overline{\rho v_j u_i'} = \frac{2}{3} \delta_{ij} \left( \rho k + \eta_t \frac{\partial v_k}{\partial x_k} \right) - \eta_t \left( \frac{\partial v_i}{\partial x_j} + \frac{\partial v_j}{\partial x_i} \right) \tag{4}$$

Turbulent viscosity can be determined using various turbulent models to close-down the system of Reynolds' equations. The two-equation $k-\overline{\text{turbulent model}}$ is used for the purpose of the presented reactive flow modelling. The application of $k-\overline{\text{turbulent model}}$ in the modelling of reactive-flows has already been proven by many authors as very successful. Turbulent viscosity is computed using:

$$\eta_t = \rho C_\eta \frac{k^2}{\varepsilon} \tag{5}$$

where $k$ is the turbulent kinetic energy – $k = 0.5(\overline{u_i' u_i'})$ and $\varepsilon$ its dissipation (irreversible transformation of kinetic energy into internal energy).

Local values of $k$ and $\varepsilon$ are computed using the following transport equations:

## Page 3

\[\frac{\partial}{\partial t} \rho k + \frac{\partial}{\partial x_j} \bar{v}_j k - \frac{\partial}{\partial x_j} \left[ \left( \eta + \frac{\eta_t}{\sigma_k} \right) \frac{\partial k}{\partial x_j} \right] = I_k \quad (6)\]

\[\frac{\partial}{\partial t} \rho \epsilon + \frac{\partial}{\partial x_j} \bar{v}_j \epsilon - \frac{\partial}{\partial x_j} \left[ \left( \eta + \frac{\eta_t}{\sigma_\epsilon} \right) \frac{\partial \epsilon}{\partial x_j} \right] = I_\epsilon \quad (7)\]

the source terms are modelled as:

\[I_k = \eta_t \left( \frac{\partial \bar{v}_j}{\partial x_j} + \frac{\partial \bar{v}_j}{\partial x_j} \right) \frac{\partial \bar{v}_j}{\partial x_j} - \rho \epsilon \quad (8)\]

\[I_\epsilon = C_1 \frac{\epsilon}{k} \left[ \eta_t \left( \frac{\partial \bar{v}_j}{\partial x_j} + \frac{\partial \bar{v}_j}{\partial x_j} \right) \frac{\partial \bar{v}_j}{\partial x_j} \right] - C_2 \rho \frac{\epsilon^2}{k} \quad (9)\]

Reynolds' enthalpy flux \(\rho \bar{v}_j h'\) in eq. (3) is also defined with turbulent viscosity:

\[\overline{\rho \bar{v}_j h'} = -\frac{\eta_t}{\text{Pr}_t} c_p \frac{\partial T}{\partial x_j} \quad (10)\]

where \(\text{Pr}_t\) is the turbulent Prandtl number. \(C_p, C_1, C_2, \sigma_k\) and \(\sigma_\epsilon\) are constants, and their values used in the presented work are: \(C_p = 0.09; C_1 = 1.44; C_2 = 1.92; \sigma_k = 1, \text{ and } \sigma_\epsilon = 1.3\).

Advection – diffusive equation of mass species (\(\xi_k\)) of the component \(k\) has due to Reynolds' averaging, an additional term called turbulent mass species flux:

\[\overline{\rho \xi_k^T \bar{v}_j} = \frac{\eta_t}{\text{Sc}_t} \frac{\partial \xi_k}{\partial x_j} \quad (11)\]

and can be modelled with turbulent viscosity using the \(k-\epsilon\) model. The complete advection – diffusive mass species equation is:

\[\frac{\partial}{\partial t} \overline{\rho \xi_k} + \frac{\partial}{\partial x_j} \overline{\rho \bar{v}_j \xi_k} - \frac{\partial}{\partial x_j} \left[ \left( \rho D_k + \frac{\eta_t}{\text{Sc}_t} \right) \frac{\partial \xi_k}{\partial x_j} \right] = \overline{I_{\xi_k}} \quad (12)\]

where \(\text{Sc}_t\) is the turbulent Schmidt number and \(D_k\) molecular diffusion coefficient of component \(k\). With the new term:

\[I_{k, \text{eff}} = \rho D_k + \frac{\eta_t}{\text{Sc}_t} = I_k + \frac{\eta_t}{\text{Sc}_t} \quad (13)\]

the eq. (12) can be rewritten as:

\[\frac{\partial}{\partial t} \overline{\rho \xi_k} + \frac{\partial}{\partial x_j} \overline{\rho \bar{v}_j \xi_k} - \frac{\partial}{\partial x_j} \left( \Gamma_{k, \text{eff}} \frac{\partial \xi_k}{\partial x_j} \right) = \overline{I_{\xi_k}} \quad (14)\]

Source terms of energy and mass species transport equations are computed by the following two equations where \(\omega_k\) is computed by the turbulent combustion model:

\[\overline{I_T} = \sum_{k=1}^{N} \Delta H_{f,k}^\rho \overline{\omega_k} \quad (15)\]

\[\overline{I_{\xi_k}} = M_k \overline{\omega_k} \quad (16)\]

## Page 4

where \(\Delta H_{f,k}^o\) is the standard heat formation and \(M_k\) the molecular mass of the component \(k\). In eqs. (15) and (16) the \(\omega_k\) stands for the formation/consumption rate of component \(k\) and is defined by the following expression:

$$\bar{\omega}_k = \frac{d X_k}{dt} = \nu_k'' - \nu_k' \bar{R}_k$$  (17)

which is written in following form of general chemical reaction:

$$\sum_{k=1}^{N} \nu_k' X_k \xrightarrow{\frac{k_f}{k_b}} \sum_{k=1}^{N} \nu_k'' X_k,$$  (18)

where \(\nu_k'\) and \(\nu_k''\) designate the stoichiometric coefficients of component \(k\) for reactants and products, respectively. Chemical reaction rate \(R_k\) in eq. (17) is calculated by appropriate combustion models. It has to be pointed out that nowadays several turbulent combustion models are in practical use. Their application depends on the type of combustion (diffusion, kinetic, mixed), fuel type (solid, liquid, gaseous), and combustion device (furnace, boiler, engine). Most of models include various empirical constants which need to be individually determined case by case. In this case, the eddy dissipation combustion model has been applied on the basis of Ansys best practice recommendations and its references [14, 15] for this kind of combustion.

**Geometry, meshing, and boundary conditions**

Using the computational fluid dynamics (CFD) approach the combustion processes can be predicted and the operating conditions with combustion chamber design can be optimized in existing WTEP or during the project phase of the new one. Figure 1 shows the 2-D engineering plan view of WTEP. The WTEP was built on this basis and operates with refuse derived fuel (RDF) as a fuel produced with mechanical biological treatment (MBT) from MSW.

Figure 2 shows the grate details in the primary combustion chamber with waste input and fig. 3 shows the secondary combustion chamber with secondary and tertiary air inlets. Moreover, the exit of the secondary combustion chamber can be also seen.

**Figure 1. The 2-D engineering plan view of WTEP**

**Figure 2. Grate in primary combustion chamber**

**Figure 3. Secondary and tertiary air inlets in secondary combustion chamber**

## Page 5

The 3-D geometry plan on the basis of engineering plans in real measurements was drawn using a Design Modeler packet (fig. 4) which is also included within the Ansys Workbench environment. Each dimension is marked on the plan with corresponding input dimensions which can be varied. In this way each dimension is easy and quickly modified and the entire construction can be modified and redrawn, and further steps, such as like mesh creation or design optimization are possible in real time.

On this basis, the mesh of 160,871 nodes and 810,978 elements (fig. 5) is created. It is very important that the mesh creation is designed optimally which means that the mesh has more density in significant areas such as air-input or when the combustion processes are very intensive, such as in the primary and secondary combustion chambers. Due to these facts, an optimal control-volume size is needed and the remeshing iteration process is established to achieve the optimum mesh creation. This means that a smaller control volume is applied where the combustion process is more intensive or at the reactant's inlet in the WTEP, which is clearly seen in fig. 5. Now, the mesh is prepared for another step.

In addition, boundary conditions with entire combustion, radiation, particle tracking, and other models with input and output parameters are set up and the solver starts to reach the convergence criteria, such as the maximum number of iterations or the residual target. These input parameters have a operating conditions such as intake velocities, temperatures, reactants mass fraction (MFR), dimension values, and output parameters such as temperatures, combustion products MFR, and other exhaust parameters. It is well-known that the concentrations of gaseous components which are created from MSW combustion, such as carbon monoxide, methane, hydrogen, nitric oxide or oxygen, above the fuel bed, are differently distributed along the grate set. These facts are taken into consideration when defining the boundary conditions. Figure 6 shows the different MFR's of gaseous components created from MSW, including the temperature along the co-ordinate x (along the grate). These components are changeable and dependent on the distance of co-ordinate x. In this paper, the boundary conditions are set as a polynomial function of variable x:

\[
f_i(x) = a_i x^3 + b_i x^2 + c_i x + d_i, \quad i = 1 \ldots n; \quad a, b, c, d = \text{constants}
\]  

corresponding to the statistics of the local measurements of specific gaseous components along the grate [3, 5, 7, 8, 10].

## Page 6

Figure 7 shows the marked areas for primary, secondary and tertiary air inlets, the fuel inlet and flue gases outlet. In addition, a special cross-section for the secondary combustion chamber at the inlet (SecIn) and outlet (SecOut) were created to identify and to

## Page 7

monitor the combustion products and other parameters in this significant area. In this way, the location of a single parameter can be distinguishable.

In this study, the measured operating parameters from existing WTEP are used as the input parameters (IP). In addition, the reactions for gaseous combustion are also defined and the entire model is solved. Several other authors have used the FLUENT solver code [3, 5-12] but, in this study, the CFX V12.0 solver code in the Workbench 2 environment, which was developed by Ansys, Inc., was applied. These two solver codes now operate within the Workbench 2 environment by the same firm so we cannot expect any major differences by using one of the codes. Table 1 shows the main settings review, as applied in the CFD simulation.

**Results and discussion**

In this study three input parameters (IP) were used: secondary air inlet velocity (P1 – InSecAirVelocity), MSW velocity (P2 – MSWVelocity), and oxygen MFR (P3 – MassInVelocity), dimensionless) and many other output parameters (OP). The complete parameters review is shown in tab. 2.

The optimization process was carried out using design exploration which is a powerful tool for designing and understanding the analyses response of parts and assemblies. It is a deterministic method based on the design of experiments (DOE) and various optimization methods with parameters as their fundamental components. DOE techniques have one common characteristic: they try to locate the sampling points such that the space for random input parameters is explored in the most efficient way, or to obtain the required information with a minimum of sampling points.

Sample points (fig. 8) in efficient locations will not only reduce the required number of sampling points, but also increase the accuracy of the response surface derived from the results of the sampling points. By default the deterministic method uses a central composite design, which combines one centre point, points along the axes of the input parameters, and the points determined by a fractional factorial design. Using these three input parameters, fifteen different design points were created and the results for output parameters calculated, as which is shown graphically in fig. 8.

**Figure 7. Area definition in WTEP**

**Table 1. Applied main settings review**

| Submodel/phenomenon | Type/approach |
|-----------------------|---------------|
| Turbulence model      | \( k-\epsilon \) |
| Combustion model     | Eddy dissipation |
| Thermal radiation model | P1 |
| Spectral model       | Gray |
| Heat-transfer model | Fluid dependent |
| Fluid pair: methane air mixture MSW | Ash | Particle coupling = Fully coupled |
| Interphase heat transfer | Ranz Marshall |
| Interphase thermal radiation | Opaque emissivity = 1 |
| Momentum transfer: drag force | Schiller Naumann |

## Page 8

Table 2. Input and output parameters review

| Parameter number | Parameter mark | Parameter type | Parameter description | Unit |
|------------------|----------------|----------------|------------------------|-------|
| P1               | InSecAirVelocity2 | Input | Secondary air inlet velocity | [ms⁻¹] |
| P2               | MSWVVelocity    | Input | Minicipal solid waste velocity – gasfied phase | [ms⁻¹] |
| P3               | MassInSecOxygen  | Input | Oxygen mass fraction at secondary air inlet | [-] |
| P4               | AshTempMax      | Output    | Maximal ash temperature | [K] |
| P5               | CH4Out          | Output    | Methane mass fraction at outlet | [-] |
| P6               | COOut           | Output    | Mass fraction of carbone monoxide at outlet | [-] |
| P7               | COSecIn         | Output    | Mass fraction of carbone monoxide at secondary chamber inlet | [-] |
| P8               | COSecOut        | Output    | Mass fraction of carbone monoxide at secondary chamber outlet | [-] |
| P9               | O2Out           | Output    | Oxygen mass fraction at outlet | [-] |
| P10              | TempOut         | Output    | Outlet temperature | [K] |
| P11              | AshTime         | Output    | Ash residence time | [s] |

Figure 8. Parameters parallel chart for 15 different sample points with input and output parameters (color image see on our web site)

## Page 9

On the other hand, two different output parameters: maximal ash temperature (P11) and ash residence time (P4) can also be established by design points vs. a parameter diagram (fig. 9). In this diagram the calculated parameter's values from among different design point can be presented.

Goal driven optimization (GDO) is a constrained, multi-objective optimization technique in which the best possible designs are obtained from sample sets, given the objectives you set from parameters. GDO can be used for design optimization in three ways: the screening, the multi-objective generic algorithm (MOGA) approach, and non-linear programming by the quadratic lagrangian approach (NLPQL). The screening approach is a non-iterative direct sampling method using a quasi-random number generator based on Hammersley's algorithm. The MOGA approach is an iterative algorithm, which can optimize problems with continuous input parameters. NLPQL is a gradient-based single-objective optimizer which is based on a mathematical optimization algorithm developed by Klaus Schittkowski. GDO has several more possible objectives which are: no-objective, minimize, maximize, target value which is less or equal and grate or equal to the input target value. The importance of the parameter is default, lower, and higher.

By setting these targets, the three best candidates (A, B or C) were chosen, as they best met all the input requirements (tab. 3). Table 3 shows the setting and results of trade-off optimization using IP and OP. As can be seen, the oxygen MFR at the secondary air-inlet (P3) is set to minimize with higher importance due to the lowest oxygen consumption which presents the operating cost. Furthermore, maximal ash temperature (P4) is set to be less than 1,300 K, the COOut (P6) is also set to minimize like the oxygen at the exit (P9). These parameters have the importance set higher. In this way we chose that the oxygen consumption is minimal with complete combustion at the exit and with lower maximal ash temperature. The parameter which is met is marked with one, two or three yellow stars and when is not achievable, the red \( x \) is written. So we can choose the final candidate manually on the basis of these three better candidates.

### Table 3. Trade-off study parameter's objective settings and results

| Table 3. Trade-off study parameter's objective settings and results |
|-----------------------------------------------|
| **Table 3. Trade-off study parameter's objective settings and results** |
| **Name of Schematic: B4: Optimization** |
| **A** | **B** | **C** | **D** | **E** | **F** | **G** | **H** | **I** | **J** | **K** | **L** |
| **1** | **P1 - IndexKinVelocity2(m s⁻¹)** | **P2 - MSWVelocity(m s⁻¹)** | **P3 - MassIndexOxygen2** | **P4 - AshTempMax** | **P5 - CHOut** | **P6 - COOut** | **P7 - COSeth** | **P8 - COSethOut** | **P9 - ZOut** | **P10 - TempOut(K)** | **P11 - AshTime(s)** |
| **2** | **Optimization Study** |
| **3** | **Objective** | **No Objective** | **No Objective** | **Minimize** | **Values = Target** |
| **4** | **Target Value** | **1300** |
| **5** | **Importance** | **Default** | **Default** | **Higher** | **Higher** |
| **6** | **COOut (m/s)** | **1** |
| **7** | **Candidate A** | **31,89** | **- 1,2244** | **0,23555** | **- 1341,6** | **- 0,071487** | **- 0,043374** | **- 0,0182** | **- 0,161162** | **- 8,36956** | **- 87358** |
| **8** | **Candidate B** | **28,65** | **- 1,4093** | **0,23838** | **- 1333,5** | **- 0,070281** | **- 0,44962** | **- 0,1022** | **- 0,06153** | **- 8,32596** | **- 8,3799** |
| **9** | **Candidate C** | **27,03** | **- 0,903** | **0,23394** | **- 1364,3** | **- 0,070303** | **- 0,043144** | **- 0,10148** | **- 0,052481** | **- 4,14746** | **- 794,81** | **- 10,169** |

## Page 10

It is can also be seen, that certain output parameters were not achieved, such as maximal ash temperature (P4) which stays higher than target value less than 1,300 K. The trade-off study process (tab. 3) can be repeated using different parameter objectives and importance, and the resultants which met the main conditions can be re-evaluated.

Figure 10 shows a samples chart for visualizations using the best three candidates A, B and C which are best achieved given the objectives and importance of these objectives. In this way, the precise value for each input parameter can be chosen and the calculated output parameter's value-range can be read. The ash-residence time, for example can be predicted at between 6.5 s and 11 s or the output temperature can be between 795 K and 820 K. It can also be seen, that the maximal ash temperature cannot be less than 1,329 K, so this data should be taken into consideration.

The optimization response chart (fig. 11) which was created as a result of DOE, helps us to determinate the interaction among maximal ash-temperature vs. secondary air-velocity, and oxygen MFR in the secondary air inlet. The maximal ash-temperature from the secondary air-velocity of 27 m/s to 29 m/s increases rapidly and sets the maximum ash temperature at 1,850 K. On the other hand, there is no significant depen-dence of oxygen MFR in the region from 0.255 to 0.21. In this way we can predict and avoid the damage that can be caused by this phenomenon.

Figure 12 shows the temperature field comparison under different operating condition with different oxygen MFR (left 0.6 and right 0.232). The temperature in the secondary combustion chamber increases when oxygen-temperature is clearly seen by the temperature comparisons in this picture. On the other hand, we have to be sure that the maximum ash-temperature does not exceeded the ash melting point, and we have to avoid flying ash-deposit on heat the exchanger's walls, which can cause severe damage.

## Page 11

Figure 12. Temperature field for different oxygen MFR at secondary enriched air inlet (left – oxygen MFR 0.6 and right – MFR oxygen 0.232) (color image see on our web site)

Probabilistic sensitivities are based on a statistical correlation analysis between the individual probabilistic design variables. You can review the parameters correlation data that has been used to derive sensitivities and decide whether individual sensitivity values are significant or not. This information is collected in the correlation matrix of the random output parameters vs. the random input variables. The correlations that have been sampled between random input variables can also be reviewed. The correlations between random output parameters are important if you want to use the probabilistic results of your probabilistic analysis as input for another probabilistic analysis. When the optimization process is finished, all results can be studied and the response charts visualized.

Figure 13 shows the local parameters sensitivities among input and output parameters. It is important to know which input parameter has the influence on which output parameter and in which role (negative or positive). As can be seen, the input parameter MSWVelocity (P2) has a huge sensitivity on every output parameter and the other input parameters P1 and P3 have limited sensitivity or no sensitivity on the output parameters.

## Page 12

As can be seen, the CFD with additional optimization features is the most convenient tool to predict the optimal conditions which have to be achieved due to the thermal and environmental efficiency, and never to decrease the safety of the WTEP operation. With this tool we can also avoid the problems because we can predict the whole situation with appropriate inlet boundary conditions.

Figure 14 shows response a chart for parameter P11 – Ash Time which means the ash residence time through WTEP depends on the input of second air-velocity (P1) and MSW velocity (P2). It shows that the input second air-velocity within a range from 28 to 33 m/s, has no influence on ash-residence time. However, the ash residence time rapidly falls from 10.1 to 8.3 s when the input MSW velocity rises from 0.9 to 1.4 m/s. This finding can also be clearly seen in the correlation diagram between MSW velocity and ash residence time in fig. 15.

Response chart for maximal ash temperature (P4) is shown in fig. 16. On the one hand, the maximal ash-temperature increases rapidly from 1,300 K to 1,470 K when enriched air is used from oxygen MFR 0.25 to 0.5 at MSW velocity 1.5 m/s. At oxygen MFR 0.5 and the same MSW velocity, the temperature picked at 1,470 K then falls to 1,450 K when oxygen MFR is increased to 0.6. On the other hand, the maximal ash-temperature decreases from 1,550 to 1,450 K when the MSW velocity rises from 0.9 to 1.5 m/s. These facts should be taken into account when these input parameters change during operating WTEP, due to the ash-melting point and oxygen consumption and operating costs, respectively.

## Page 13

Figure 17 shows 3-D ash-temperature particle tracking through the WTEP. The ash-temperature changes through the WTEP and was picked in the secondary combustion chamber where the oxygen-enhanced combustion is used. In addition, the ash temperature has fallen due to the wall cooling. It was discovered when the flaying ash crashed into the walls and the probability of ash-deposit at these sections is high.

Streamlines with velocity review is shown in fig. 18. It can be seen, that the majority of the streamlines take the short way through the WTEP and the velocity becomes higher at the exit of the secondary chamber. It must be taken into consideration when the residence time is predicted.

Spider charts (figs. 19 and 20) allows you to visualize the impact that changing input parameters has on all of the output parameters, simultaneously. Figure 19 shows the impact at input parameters \(\text{P1} = 30 \text{ m/s}, \text{P2} = 1.2 \text{ m/s},\) and \(\text{P3} = 0.232\) on the output parameters and fig. 20 shows the impact at input parameters' maximal ash temperature by \(\text{P1} = 30 \text{ m/s}, \text{P2} = 1.2 \text{ m/s},\) and \(\text{P3} = 0.6\) which means that the oxygen enhanced combustion (OEC) is applied. The maximal ash temperature (P4) rises from 1,345 K to 1,465 K when the OEC is performed. The oxygen mass fraction at output (P9) is tripled and, on the other hand, the rest of the output parameters stay unchanged in both cases. In this way the whole interaction among input parameters and output parameters becomes easily scanned.

## Page 14

Figure 19. Spider chart of maximal ash-temperature for \(P1 = 30 \, \text{m/s}, P2 = 1.2 \, \text{m/s}\) and \(P3 = 0.232\)

Figure 20. Spider chart of maximal ash-temperature for \(P1 = 30 \, \text{m/s}, P2 = 1.2 \, \text{m/s}\) and \(P3 = 0.6\)

Figure 21. Linear correlation matrix (color image see on our web site)

Figure 21 shows the linear correlation matrix among input and output parameters. Correlation matrix allows you to visualize how closely the various input and output parameters are coupled. The strength of correlation is indicated by different colours in the matrix, which can be read in the matrix legend. Each parameters are indicated twice on the main row and on the main column. Placing your cursor over a particular square will show you the correlation value for the two parameters associated with that square. In the diagonal direction, the same parameter is crossed and marked with red color, which means that the strength is 1. On the other hand, the correlation strength between P9 and P5 or P9 and P6 is -1. The correlation strength between two parameters can be between +1 and -1, which can also be seen in the matrix legend. In this way, the correlation matrix has a huge value due to the

## Page 15

correlation among the whole input and output parameters being easily seen in the one correlation matrix.

Conclusions

The applicabilities of various combustion operating conditions was examined and analyzed, based on the real operating conditions. The CFD approach and the numerical optimization is used to identify, the appropriate conditions to achieve complete combustion conditions, minimize the pollutants emission, operating troubleshooting and keeping operational costs at a reasonable level. The input and output parameters were also studied and visualized in the response and spider charts. The local sensitivities among different parameters were presented graphically. Furthermore, some input and output parameters correlation was discovered and presented with charts, and also through the easily scanned linear correlation matrix.

This paper has shown huge benefits with the CFD approach, and specially the numerical optimization of the operating condition. These conditions which are presented as the input parameters varied between reasonable operating conditions and output parameters, which were previously defined, were predicted. In this way, certain important values for each output parameters without expensive and long-duration measurements and different operating conditions having been established. On the other hand, the goal-driven optimization has shown which candidates successfully met all our input requirements based on the objectives and importance which were defined previously.

Practically, by using numerical optimization the damage can be avoided, which can be caused by overheating or exceeding the ash melting point temperature. In addition, the needed residence time which is legally-regulated can be predicted under different operating conditions, and never the last to find out the input and output parameter interactions or correlations.

Finally, further simulations have to be done to include the geometrical dimensions as input parameters and find out the correlation on output parameters. The geometrical dimensions should also be included in the response charts, parameter's sensitivities, and in the linear correlation matrix. In this way, this optimization can be used, not only for operating parameter's prediction of real WTEP but also during the project phase which would reduce the research and development costs.

Nomenclature

\[
\begin{align*}
c_p & \text{— specific heat capacity at constant pressure, [m}^2\text{s}^{-2}\text{K}^{-1}] \\
D_k & \text{— molecular diffusion coefficient of component } k, [\text{kgm}^{-1}\text{s}^{-1}] \\
\bar{f}_{vi} & \text{— sum of all volume forces, [kgm}^{-2}\text{s}^{-2}] \\
\bar{h} & \text{— enthalpy, [m}^2\text{s}^{-2}] \\
\bar{I}_R & \text{— radiation source/sink terms, [kgm}^{-1}\text{s}^{-3}] \\
\bar{I}_T & \text{— energy source/sink terms, [kgm}^{-1}\text{s}^{-3}] \\
M_k & \text{— molecular mass of the component } k, [\text{kgkmol}^{-1}] \\
p & \text{— pressure, [kgm}^{-1}\text{s}^{-2}] \\
p_{ri} & \text{— turbulent Prandtl number, } (c_p \mu / \lambda_t) [\text{-}] \\
q_j & \text{— heat flux, [kgm}^{-1}\text{s}^{-3}] \\
\end{align*}
\]

\[
\begin{align*}
S_{ct} & \text{— turbulent Schmidt number, } (=\sqrt{\lambda_t}), [\text{-}] \\
T & \text{— absolute temperature, [K]} \\
\end{align*}
\]

Greek letters

\[
\begin{align*}
\bar{\tau}_{ij} & \text{— turbulent diffusivity, [kgm}^{-1}\text{s}^{-1}] \\
\bar{\mu} & \text{— Kronecker delta function, [\text{-}]} \\
\bar{\lambda}_t & \text{— turbulent viscosity, [kgm}^{-1}\text{s}^{-1}] \\
\rho & \text{— density, [kgm}^{-3}] \\
\bar{\tau}_{ij} & \text{— viscous stress tensor, [kgm}^{-1}\text{s}^{-2}] \\
\bar{\tau}_{ij} & \text{— fluid velocity, [ms}^{-1}] \\
\end{align*}
\]

Acronyms

CFD — computational fluid dynamics

## Page 16

References

[1] Yin, C., et al., Mathematical Modelling and Experimental Study of Biomass Combustion in a Thermal 108 MW Grate-Fired Boiler, Energy & Fuels, 22 (2008), 2, pp. 1380-1390
[2] Kokalj, F., Samec, N., An Analysis of the Combustion Conditions in the Secondary Chamber of a Pilot-Scale Incinerator Based on the Computational Fluid Dynamics, Journal of Mechanical Engineering, 51 (2005), 6, pp. 280-303
[3] Frey, H.-H., et al., Characterization of Municipal Solid Waste Combustion in a Grate Furnace, Waste Management, 23 (2003), 8, pp. 689-701
[4] Kapitler, M., Kokalj, F., Samec, N., Numerical Optimization of Operating Conditions of Waste to Energy, in: Waste Management and the Environment V (Eds. V. Popov, H. Itoh, U. Mander, C. A. Brebbia), ISBN 978-1-84564-460-4, 2010, pp. 31-41
[5] Costa, M., Dell'Isola, M., Massarotti, N., Numerical Analysis of the Thermo-Fluid-Dynamic Field in the Combustion Chamber of an Incinerator Plant, Energy, 34 (2009), 12, pp. 2075-2086
[6] Anderson, S. R., et al., Multi-Objective Optimization of Operating Variables in a Waste Incineration Plant, Computer & Chemical Engineering, 29 (2005), 5, pp. 1121-1130
[7] Yang, W., Nam, H.-S., Choi, S., Improvement of Operating Conditions in Waste Incineration Using Engineering Tools, Waste Management, 27 (2007), 5, pp. 604-613
[8] Yang, Y. B., Swithenbank, J., Mathematical Modelling of Particle Mixing Effect on the Combustion of Municipal Solid Wastes in a Packet-Bed Furnace, Waste Management, 28 (2008), 8, pp. 1290-1300
[9] Yang, Y. B., Sharifi, V. N., Swithenbank, J., Converting Moving-Grate Incineration from Combustion to Gasification – Numerical Simulation of the Burning Characteristics, Waste Management, 27 (2007), 5, pp. 645-655
[10] Yang, Y. B., et al., Effects of Fuel Devolatilisation on the Combustion of Wood Chips and Incineration of Simulated Municipal Solid Wastes in a Packet Bed, Fuel, 82 (2003), 18, pp. 2205-2221
[11] Yang, Y. B., et al., Mathematical Modelling of MSW Incineration on a Travelling Bed, Waste Management, 22 (2002), 4, pp. 369-380
[12] Yu, Z., Ma, X., Liao, Y., Mathematical Modelling of Combustion in a Grate-Fired Boiler Burning Straw and Effect of Operating Conditions under Air- and Oxygen-Enriched Atmospheres, Renewable Energy, 35 (2010), 5, pp. 895-903
[13] Živković, N. V., et al., Numerical Analysis of the Flue Gas-Coal Particles Mixture Flow in Burner's Distribution Channels with Regulation Shutters at the TPP Nikola Tesla – A1 Utility Boiler, Thermal Science, 14 (2010), 2, pp. 505-520
[14] ***, ANSYS, Inc., Southpointe, 275 Technology Drive, Canonsburg, PA 15317, United States, Software Packet Workbench 2 with CFX 12.0: Help Mode
[15] ***, ANSYS, Inc., Southpointe, 275 Technology Drive, Canonsburg, PA 15317, United States, www.ansys.com/customerportal/index.htm
[16] Baukal, C. E., Oxygen Enhanced Combustion, CRC Press, Boca Raton, Fla., USA, 1998

Paper submitted: October 4, 2010
Paper revised: November 3, 2010
Paper accepted: November 21, 2010

