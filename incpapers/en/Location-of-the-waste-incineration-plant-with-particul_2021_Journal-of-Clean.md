## Page 1

Location of the waste incineration plant with particular emphasis on the environmental criteria

Krzysztof Gaska a, Agnieszka Generowicz b,*, Paweł Oclon c, Sławomir Stelmach d

a Department of Water and Wastewater Engineering, Silesian University of Technology, Konarskiego 18, 44-100, Gliwice, Poland
b Department of Environmental Technologies, Cracow University of Technology, Warszawska 24, 31-155, Cracow, Poland
c Energy Department, Faculty of Environmental and Energy Engineering, Cracow University of Technology, Warszawska 24, 31-155, Cracow, Poland
d Institute for Chemical Processing of Coal, Zamkowa 1 St., 41-803, Zabrze, Poland

ARTICLE INFO

Article history:
Received 10 December 2020
Received in revised form
13 March 2021
Accepted 24 March 2021
Available online 1 April 2021

Handling Editor: Cecilia Maria Villas Boas de Almeida

Keywords:
Environmental quality index
GIS
Waste
Waste incineration plant
Air emission

ABSTRACT

The paper presents a methodology for the analysis of impact exerted by waste management systems on the environment, basing on the definition of environmental quality index. The index is determined by analyzing the distribution of pollutant concentrations in ambient air in effect of waste processing or waste disposal technological processes carried out in the integrated waste management systems in the area under consideration. The proposed methodology for determining the environmental quality index allows to compare different location variants for the same technology in terms of its impact on the natural environment. The result of the calculations is a matrix that allows to determine the quantitative and objective environmental assessment of the location variant. The correctness and usefulness of the model used was confirmed by a calculation example. The model is an environmental management tool that can be used for any installation.

The value of the indicator is a matrix in which the size (number of components) is a function of the number of pollutants, the number of points with exceedances, incident points with the sub-areas (thematic layers) of the thematic map and the adopted values of conventional weights (depending on the size and time of deposition of a given pollutant). Comparing the matrix values, e.g. for \(NO_x\) emissions for individual locations (between 1.099.98–57.901.82), indicates the measurable value of the most advantageous location.

© 2021 Elsevier Ltd. All rights reserved.

1. Introduction

The dynamic model of environmental protection not only defines the reduction of pollution, but also has a positive effect on the costs of the gravel farm with waste. (Giannetti et al., 2020). The objectives of this type of activity include not only the reduction of pollution, but e.g. the transfer of waste to installations in accordance with the principle of self-sufficiency and proximity to the closest places where they can be recovered or disposed of (Ghisellini et al., 2016). Three descriptions of such “sustainable principles” are described by Lindsey (2011). These principles are rooted in the time-tested techniques associated with pollution prevention. They focus on developing and implementing better systems that reduce wastefulness through improved quality of products, processes and systems (Olejnik et al., 2017; Giannetti et al., 2020). The decision support systems based on specialized computer programs is often used in waste management (Bilitewski et al., 1996). De Oliveira et al. (2007) presents the conception, modeling, and implementation of a decision support system applied to the operational planning of solid waste collection systems. Adamides et al. (2009) aim their paper at demonstrating how the solid waste management (SWM) problem and its solution process can be addressed in a more holistic way by adopting a multi-methodological point of view. The need for sustainability and social responsibility investments is magnified as the world faces a significant loss of ecosystem function and biodiversity. Unfortunately, current assessment and decision-making support tools used to establish local sustainability priorities have limited efficacy (Winans et al., 2021).

Barlishen et al. (1996) suggested a prototype decision support system developed to assist with the preliminary planning of waste

## Page 2

temporal dimensions in the Geographic Information System. Asefi et al. (2017) provided study, which aims to satisfy the sustainability requirements for designing a solid waste management system by taking economic, environmental and social factors into account in the Geographic Information System (GIS) environment. In GIS systems a number of spatial analyses are carried out on the basis of a model of overlay maps (master maps for design purposes, topographic maps, hydrogeological maps, zoological maps, etc.) (Dyson et al., 2005). Specialized software (ArcGIS, MapInfo), through the use of COM (Microsoft Component Object Model) technology, allows the pre-defined object-oriented component libraries (which offer a range of advanced methods) to be enhanced, by the addition of components related to the nature of the problems at hand, particularly in the context of modeling and analysis of variants of integrated waste management systems (Gaska et al., 2017). In practice, different forms of extension of these software environments may be applied. The first consists in defining object components on the basis of predefined types, and compiling them to a DLL (Dynamic Link Library) or.com form to register them in the MS Windows Registry and assign them to a suitable category of components. The second method consists in developing standalone applications that use the components of a predefined COM library of a GIS software system (e.g. the library Arc Objects of the ArcGIS software) (Gaska et al., 2017).

An integrated framework for promoting regenerative and preventative eco-industrial development (EID) is proposed so that powerful synergies for addressing both local environmental quality and global impacts and ways to track these improvements through the governance framework, can be created (Geng et al., 2016). Planning and selection of waste management system structure is a multi-stage process involving identification of differences and common elements of variant solutions, selection the most favorable solution, and evaluation of operation results (Gaska et al., 2018).

Decision support systems in choosing the optimal solution, with special regard to environmental protection criteria, in waste management require consideration of many factors, the determination of measurable assessment criteria and the processing of large amounts of information. For this purpose, thematic maps developed in the GIS system were used (Gaska et al., 2018), enabling the assessment of the impact of emitted substances on individual natural components, recorded in the thematic content of the layers of these maps.

The objective of the proposed solution is the introduction of a measurable emission factor developed in the GIS system, allowing correlation of the indicator of environmental pollution with local data. This will enable effective waste management in terms of environmental impact.

The solutions presented so far present multi-criteria assessments of the solutions of the waste management system, without taking into account the location and emission at the same time, thus changing the state of the natural environment in a specific real place.

The novelty of the presented (proprietary) solution consists in the use of a multi-threaded polymorphic system for the detection and identification of pollutants and hazards (from thermal waste conversion processes), taking into account individual elements of the environment (atmospheric air, soil). Supporting the decision-making process consists in searching for the optimal location or other objects of the waste management system dispersed in the region. Solving the problem of optimal control of intelligent dynamic objects with a logical representation of knowledge about the process, object control and control process, for which the learning process consists in the successive validation and updating of knowledge and using the results of this update to determine decisions.

## Page 3

Modeling of waste management systems is carried out on many levels: economic, ecological and social.

In the proposed method, modeling will be linked to the geographic location and location of the waste management facility in geographic and environmental conditions. It will be a new solution, and modeling will be linked to the local conditions of the region.

2. Materials and methods

2.1. The basics of waste management systems

A waste management system (Leao et al., 2001) is defined as a set of components (objects, processes) linked by relations. Fig. 1 shows the schematic of an integrated waste management system (municipal, industrial and hazardous wastes) decomposed into subsystems. The system was decomposed according to the type of waste: municipal, industrial and hazardous. Each subsystem is the subject to further decomposition, taking into account its component processes (waste acquisition and accumulation, waste treatment and disposal, the logistic processes of waste transport). The purpose of decomposing the global waste management system is to single out the so-called subsystems, which, given the assumption that they are not related by constraint equations (typical of energy systems), that allows the individual, elementary processes within these subsystems to be examined selectively. In addition, the division of the integrated system into components makes their analysis easier, and it is crucial in the design process of a mathematical model and then a numerical one (Choi et al., 2019). The lowest level in the structure of the hierarchical tree is occupied by the pollutant propagation processes related to individual waste conversion operations. The models of pollutant transport are based on the equation of mass conservation.

A general three-dimensional equation of advection-dispersion with a reaction term describing the mechanism of contaminant transport by advection, diffusion and dispersion is presented below Eq. (1):

\[\frac{\partial C(x,t)}{\partial t} + u \cdot \nabla C = \nabla \cdot D \nabla C \pm R_{x n}(C) + S_{v}(x,t) \quad (1)\]

where:

- \(u\) - velocity vector, \(x\) - position vector, \(\nabla\) - gradient operator, \(D\) - dispersion tensor (composition of the processes of molecular and turbulent diffusion), \(C(x,t)\) - contaminant concentration, \(t\) - time, \(R_{x n}\) - term describing chemical reactions, \(S_{v}(x,t)\) - term of contaminant source and absorption.

After suitable modifications, the Equation (1) can be used to model the transport of pollutants in ambient air, surface waters, and groundwater. By taking into account the processes of pollutant migration in different components of the environment, it is possible to analyze and evaluate the impact of individual objects, or even entire subsystems or integrated systems on surface and underground water, soil and ambient air. In addition to the technical and economic analysis (economic efficiency), environmental analysis is one of the basic multi-variant methods for the analysis of waste management systems and their interaction with environmental systems, determining the choice of an optimal solution (Malecki et al., 2006).

2.2. Analysis of the environmental impact of waste management systems - conceptual model

The methodology for the analysis of the impact of waste management systems on the environment is based on the definition of environmental quality index, which is determined basing on the analysis of the distribution of pollutant concentrations in ambient air and in the groundwater from waste processing and disposal processes in the integrated waste management systems in a given area. The environmental quality index is determined for a given object or a group of pollutant sources in relation to the cover of a given set (the vertex cover of the graph), in a given variant of the waste management system. The cover of sets is an element of the algorithmic graph theory used in the greedy approximation algorithm, addressing the so-called vertex cover problem in the graph. Thus, it is a structure containing topological relationships between the elements of waste management system, and it is used to determine optimal parameters of load distribution between the system elements in the model of multi-variant analyses. The values of the elements of the matrix representing the index determine the choice of an optimal variant of the system, taking into account the cumulative impact of the source or a set of sources on the selected components of the environment (ambient air, surface water and groundwater). Due to a considerable diversity of pollutants allowed for in the propagation models, the matrix representing the environmental quality index is defined separately for each component of the environment. The index is of qualitative character, and it is determined for the needs of multicriteria analysis of waste management systems, as a criterion for the selection of an optimal solution. The elements of the matrix represent the deviation from the limit values of the concentration of substance "i" at the critical points of the discretized calculation area (receptor network). The points are obtained by analytically identifying the coordinates where the limit values are exceeded, or where the deviations reach maximum values. The analysis is carried out by superposing the layers of thematic maps – the maps of the distribution of pollutant concentrations, the zoological map and the map of an acyclic weighted digraph (with distinguished subsets of vertex cover in the graph), mapped in the real geodetic coordinate system (GIS environment) (Fig. 2) (Erkut et al., 2008).

2.3. Mathematical model of the environmental quality index

The adopted model is discrete, deterministic, based on the analysis of the distribution of pollutant concentrations in various components of the environment.

The methodology for determining the concentrations of various pollutants in ambient air is based on the trail Gaussian model expressed in a general form (2):

\[C(x,y,z) = \frac{E}{2\pi \sigma_y \sigma_z u} \exp \left[ -\frac{y^2}{2\sigma_y^2} \right] \left\{ \exp \left[ -\frac{(z - H_e)^2}{2\sigma_z^2} \right] + \exp \left[ -\frac{(z + H_e)^2}{2\sigma_z^2} \right] \right\}\] (2)

where:

\(C(x, y, z)\) - 20-min concentration of gaseous pollutant caused by emission of pollutant from one point emission source at any chosen point with coordinates \(x, y, z, \sigma y, \sigma z, -\) standard deviations of the pollutant concentration distribution in the plume in the axis directions: OY, OZ, \(u\) - average wind speed, \(E\) - pollution emission rate, \(H_e\) - effective emission amount.

## Page 4

The data structure of the model of the environmental quality index is based on sets of parameters describing the dispersion process of pollutants in the environment (Gruda et al., 2019). The model of the propagation process of impurities (Lotfi, 2007) consists of the atmospheric model (the so-called meteorological pre-processor), the model proper of the pollutant transport (the processor) as well as a postprocessor, which is responsible for the transfer of calculation results, their visualization and interpretation. The data structures of the model can be divided into the following blocks of parameters (Ortigosa et al., 2000):

i. The scale of the modeled process,
ii. The characteristics of emission sources,

Fig. 1. The logical structure of the decomposed waste management system.

## Page 5

iii. The description of the topography and land cover, the coefficient of aerodynamic roughness of the area 20, iv. The zoological description (the characteristics of subareas defined in the thematic layers of the zoological map for the analyzed area subjected to the impact of the pollution source or a set of pollution sources). According to GIS-4 technical guidelines for the Zoological Map, the thematic content of the map consists of the following groups of elements, arranged into several information levels (the protection of nature, green areas, degradation of surface ground, landfills, surface water, groundwater, degradation of the atmosphere). v. Meteorological data a) the statistics involving the equilibrium states of the atmosphere, wind speed and its direction (wind rose), b) the average air temperature for the calculation period (year, season, or sub-period) – T0, vi. Initial conditions (in the case of transient processes) and boundary conditions, vii. The structure of chemical transformations (in extended models), viii. Discretization of the meteorological model should correspond to the discretization parameters used for the pollutant propagation model. The spacing of the discretization grid (network of squares) in the area of modeling \(\Delta k\). Note, that the modeling area must be large enough to accommodate significant changes in size, related to the mesoscale inputs. On the other hand, the mesh size of the discretization network should be sufficiently small so that the mesoscale inputs and the responses to them are properly represented. The global index (a cumulative value) of the environmental quality for a given variant of the waste management system is represented by a following rectangular \(|k| \times |i|\) matrix \(W.W = (w_{ki}) = \begin{bmatrix} w_{11} & w_{12} & \dots & w_{1i} \\ w_{21} & \dots & w_{2i} \\ \dots & \dots & \dots & \dots \\ w_{k1} & \dots & w_{ki} \end{bmatrix}\), where \(w_{ki}\) - is the value of the environmental quality index for the substance \(i\) in the \(k\)-th variant of the waste management system. The value of the matrix elements \(w_{ki}\) express the weighted sum of deviations \(\sum \Delta c\) of the concentrations of contaminants in various component processes in the subsystems of the variant, from the acceptable level in a given component of the environment under a given variant. Fig. 1 shows a hierarchical block diagram (a hierarchical tree) of the waste management system with various degrees of nesting, which allows us to derive the matrix dependencies defining the cumulative environmental quality index for each variant.

2.3.1. Matrix equations of the model of environmental quality index

The formulation of the matrix equations which define the environmental quality index is based on Fig. 1, which represents the logical model of waste management system, comprising the following:

- the definition of objects of each class (objects - sources of waste, waste treatment facilities, objects representing logistic processes and others) (Fig. 3),
- the definition of global elements, i.e. variants of systems (K),
- the definition of waste management subsystems (subsystems K-A (B, C, D,..)- S) (according to the groups of waste) in different variants,
- the definition of the constituent processes (K-S-L) in the subsystems of the variants,
- the definition of the covers of the sets in the processes (K-S-L-P) of the subsystems of the variants,
- the definition of disjoint subsets (K-S-L-P-D) of a given cover in the processes of the subsystems of the variants.
- the definition of topology (based on the parameterized planar graphs), the definition of topological relations.

\[P = OS, \text{ where } p_{pi} = \sum o_{pz}S_{zi} \quad (3)\]

## Page 6

where.

\[
O = (o_{pz}) = \begin{bmatrix} o_{11} & o_{12} & \cdots & o_{1z} \\ o_{21} & \cdots & o_{2z} \\ \vdots & \ddots & \vdots \\ o_{p1} & \cdots & o_{pz} \end{bmatrix} - \text{is the } |p| \times |z| \text{ rectangular }
\]

incidence matrix, such that:

\( (o_{pz}) \) - stands for the elements of the incidence matrix of the relation: cover of the sets — object, which assumes the binary values \( 0 \) or \( 1 \). This matrix represents the mapping of the topology of vertex cover in the graph representing a given variant.

\[
S = (s_{zi}) = \begin{bmatrix} s_{11} & s_{12} & \cdots & s_{1i} \\ s_{21} & \cdots & s_{2i} \\ \vdots & \ddots & \vdots \\ s_{z1} & \cdots & s_{zi} \end{bmatrix} - \text{is the } |z| \times |i| \text{ rectangular matrix, }
\]

such that:

\( (s_{zi}) \) - stands for the elements of the matrix with the values of the sum of weighted concentration deviations of the \( i \)-th substance for the \( z \)-th object (or group of objects) (the sources polluting a given component of the natural environment).

The methodology for determining the components \( (szi) \) is based on the analysis of the distribution of the concentrations of various pollutants in ambient air and in groundwater, on mapping the resulting isolines onto the thematic layers of the digital maps (sozological, hydrographic and hydrological) and on the acyclic, weighted directed graph obtained by mapping the geometric structure of the digital map (in GIS).

The elements of the matrix \( S = (szi) \) are determined from the following relationship:

\[
(s_{zi}) = \sum_p \sum_k w_p^q \Delta c_{zi}^k
\]

where:

\[
w_p^q = \begin{bmatrix} w_{11} & w_{12} & \cdots & w_{1i} \\ w_{21} & \cdots & w_{2i} \\ \vdots & \ddots & \vdots \\ w_{p1} & \cdots & w_{pi} \end{bmatrix} - \text{is the matrix of weighting factors}
\]

for the specific subareas of the sozological map (weights denote the impact of substance \( i \) on the degradation of the environment in the subarea \( p \)).

\[
\Delta c_{zi}^k = \left| c_{zi}^k - c_{zi}^{dop} \right| - \text{is the absolute value of the difference between the peak concentration of the pollutant \( i \) (for the object \( z \)) at point } P_{zi}^k (x_k, y_k, z_k) \text{ and the limit value of the concentration of the substance \( i \) in a given component of the environment,}
\]

\[
c_{zi}^k = S^k p_{k(xyz)} = \frac{E}{2\pi\sigma_y\sigma_z u} \exp \left[ -\frac{y^2}{2\sigma_y^2} \right] \left\{ \exp \left[ -\frac{(z - H_e)^2}{2\sigma_z^2} \right] + \exp \left[ -\frac{(z + H_e)^2}{2\sigma_z^2} \right] \right\}
\]

where:

\[
E - \text{the intensity of the emission of pollution, } He \text{-the altitude of effective emission, } H_e = h + \Delta h \text{ where:}
\]

\( h \) - geometric height of the stack (emitter), \( \Delta h \) - elevation of gas streaks

The summation of the terms of the Equation (4) takes place in the subareas (the first summation sign) and at the points of the maximum values of pollutant concentrations (the second summation sign).

For example, for the distribution of \( NO_x \) concentrations in ambient air (Fig. 4a i 4b) the element of the matrix \( (szi) = (s1NOx) \) for the object denoted by the index \( Z1 \) - is described by Equation (6):

\[
(s_{1NOx}) = w_{NOx}^1 \left( \Delta c_{1NOx}^4 + \Delta c_{1NOx}^5 \right) + w_{NOx}^2 \left( \Delta c_{1NOx}^1 + \Delta c_{1NOx}^2 \right) + w_{NOx}^3 \Delta c_{1NOx}^3
\]

To illustrate this dependence the following notation was used:

2.3.2. Matrix equation for the environmental quality index for the \( i \)-th pollutant in the \( l \)-th component process of the \( k \)-th variant for the \( z \)-th pollution source object or group of objects

\[
R = AP \text{ where } r_{li} = \sum a_{lp}p_{pi}
\]

\[
A = (a_{lp}) \text{ denotes the } ||x p \text{ rectangular incidence matrix, such that:}
\]

\( a_{lp} \) - are the components of the incidence matrix of the relation: process - covers of sets, assuming the binary values \( 0 \) or \( 1 \).

\( P = (p_{pi}) \) - is the \( |p| \times |i| \text{ rectangular matrix, such that:} \)

\( (ppi) \) - are the elements of the matrix with the values of concentration deviations of the \( i \)-th substance for the \( p \)-th cover of the sets.

2.3.3. Matrix equation for the environmental quality index for the \( i \)-th pollutant in the \( s \)-th subsystem of the \( k \)-th variant for the \( z \)-th polluting source object or group of objects

\[
Y = BR, \text{ where } y_{si} = \sum b_{si}r_{li}
\]

\[
B = (b_{si}) - \text{is the } |s| \times || \text{ rectangular incidence matrix, such that:} \]

\( (b_{si}) \) - are the elements of the incidence matrix of the relation: subsystem - process, assuming the binary values \( 0 \) or \( 1 \).

\( R = (r_{li}) - \text{is the } ||x |r \text{ rectangular matrix, such that:} \)

\( (rli) \text{ are the elements of the matrix with the values of the concentration deviations of the } i \text{-th substance for the } l \text{-th component process of the subsystem in a given variant}
\]

## Page 7

2.3.4. Matrix equation for the environmental quality index for the ith pollutant in the k-th variant

\[
W = CY, \text{ where } w_{ki} = \sum c_{ks}y_{si} \quad (9)
\]

where,

\[
C = (c_{ks}) - \text{is the } |k| \times |s| \text{ rectangular incidence matrix, such that:} \\
\text{(cks) are the components of the incidence matrix of the relation:} \\
\text{variant - subsystem, assuming the binary values 0 or 1} \\
Y = (y_{si}) - \text{is the } |s| \times |i| \text{ rectangular matrix, such that:} \\
(y_{si}) - \text{are the elements of the matrix with the values of the} \\
\text{concentration deviations of the } i\text{-th substance for the } k\text{-th} \\
\text{variant.}
\]

3. Case study – geoenvironmental optimization of the location of waste incineration plant

In order to optimize the geoenvironmental location of the waste incineration installation in the waste management subsystem, simulation calculations were carried out on the example of a real object, i.e. the installation of municipal waste incineration. The calculations were carried out using the methodology presented in the following steps:

- a georelation database was designed in the Arc GIS system, in which elements of the thematic maps (sozological and hydrographic ones) were contained - Fig. 7.

- calculations of the distribution of pollution concentration from the set of point emitters were performed,
- calculations of the environmental quality index were carried out using the developed model.

The accuracy of the geoenvironmental optimization model is determined by the selection of an appropriate model for determining the dispersion of pollutants in the natural environment, which is of key importance in the determination process of the matrix component values of the defined environmental quality index.

The presented methodology, based on the model of environmental quality index, makes use of ready-made application solutions, where the basic indicator defining the correctness of the model is - Root Mean Square Error (RMSE) described by the formula (10)

\[
RMSE = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (x_p - x_m)^2} = 0.08 \quad (10)
\]

where:

- \( x_p \) - denotes the calculated value, \( x_m \) - denotes the measurement value, \( N \) - denotes the number of measurements

The key and novel element of the proposed solution involves the implementation of the described model in the optimizing control layer of SCADA systems. The advantage of the proposed solution

## Page 8

over the existing ones results from the use of advanced models of predictive data diagnostics, validation and reconstruction of data, implemented in functional tools, which allow to stabilize the performance of the objects of waste management system by the application of FTC technology and soft sensors, predictive diagnostics of measurement paths (sensors, transducers), validation and reconstruction of measurement data from the sensors in measurement paths in real time.

An important element determining the acquisition of high precision in the detection of pollution is the use of the proprietary, advanced tool which makes use of the methodology of validation and reconstruction of measurement data from the sensors in measurement paths in real-time and from virtual sensors (soft sensors). The solution comprises two modules implementing validation methods based on the so-called quality levels to detect anomalies and missing data, and the data reconstruction method based on the method of space time series analysis used to estimate the missing/incorrect data. The advanced model of the environmental quality index comprises:

- pre-processing module, with the elements of validation and reconstruction of measurement data from environmental monitoring systems and from SCADA systems.
- processing module with the elements calculating the distribution of pollutants in the atmospheric air,
- post-processing module, which involves the visualization of calculation results and simulation by generating thematic layers of pollution distributions and by their superposition with the layers of zoological maps.

The presented model of environmental quality index has been developed in MATLAB/Simulink environment. Basing on the said model, specialized diagnostic and analytical tools have been developed. The proposed model comprises a library of components (for the needs of extension of SCADA system of the objects of waste management system) which is provided in the form of compiled.NET libraries as (.dll) files). In order to extend the functionality of the SCADA systems, a complete library of components was developed and made available to the programmers, including also graphic libraries.

The model of predictive diagnostics of measurement data and models of validation and reconstruction of data in measurement lines implemented in the optimization control layer of the SCADA system (managing the waste incineration technological line) is used on an industrial scale to make decisions to control technological processes, including combustion in the boiler chamber) and was formulated as a problem of optimal control for intelligent dynamic objects with a logical representation of knowledge about the control and control object, for which the learning process consists in the successive validation and updating of knowledge and the use of the results of this updating to determine control decisions (trajectory of controlling actuators in a technological installation.

A three-layer hierarchical control system was introduced – Fig. 5 (Gaska et al., 2020). The direct control layer is used to control actuators, the supervisory control layer is responsible for data supervision and acquisition, and the third of the layers – the optimizing control layer, consists of an additional computer unit realizing complex predictive control algorithms, using specialized scientific applications (Matlab/Simulink, PADO, CEP, Neuro-solution), including advanced proprietary solutions (iRTDS).

The structure of hierarchical control system consists of main layers and sublayers. The higher layer generates controls and decisions that help the lower layer to accomplish its tasks. The division into layers results from the functional decomposition of the control system, while the division into sub-layers is the result of the decomposition of system dynamics in the time scale. In addition, it uses available information about the system, about its dynamics and mutual relations between its individual elements.

The Supervisory Control Layer (SuCL) has the task of coordinating individual elements of the control structure of the system, assessing the operational state of this system and selecting the best control trajectory. The observation of the current control results and comparing them with the prediction facilitates making decisions about a possible change in the control strategy.

The Optimizing Control Layer (OCL) is responsible for generating control trajectories of individual control variables. Here, the MPC technology is applied - Model of Predictive Control. This layer determines the trajectories of values preset for the lowest layer.

The Follow Up Control Layer (FCL) is the lowest layer, and it is responsible for safe operation of processes in the object, in line with the control trajectories determined in the upper layer. It has direct access to the control object. These tasks are realized by direct control algorithms in the form of classic PID algorithms, or by the algorithms stored in the memory of logic programmable controllers of the PLC type.

The work of MPC algorithms is based on the use of knowledge about the future behavior of the controlled quantity to determine the values of control variables. When predicting the future values of controlled parameters, we use the mathematical model of the control object (control object model), previous values of the control signal and the values of interfering signals (past, present and possibly future ones).

The MPC algorithm directly takes into account various types of constraints; constraints involving the value of control variables; constraints involving the increments in the value of control variables; constraints involving output variables; constraints of technological variables, which are formulated analogously to the constraints involving output variables. The MPC/APC system is implemented at a higher level of supervision to manipulate the setpoints of many control loops, to optimize control systems and track the changes in the values of process variables, and it is based on modeling the state space of the processes (Gaska et al., 2020).

3.1. Data adopted for calculations

In order to apply the presented model, simulation calculations were made on the example of a municipal waste thermal treatment installation in various locations. Finding the most advantageous location, in terms of the environment, i.e. one that, within the existing constraints and environmental conditions, will have the least impact on the environment in which it operates. To assess individual locations in terms of their natural value, the environmental quality index was calculated for each of the potential locations, taking into account the natural and terrain conditions. The indicator expressed by the matrix will be a criterion for assessing the quality of the environment, after locating the thermal conversion plant.

It is needed to adopt assumptions and data such as: climatic conditions, meteorological parameters, location of the object in question together with the basic characteristics of the object of analysis, characteristics of the emitter geometrical and emission parameters, and the background of pollution in the area. Climatic conditions include, above all, wind strength and direction, important for pollutant emissions. For the region of the analyzed area, west winds (24.2%) and southwest (23.8%) winds predominate. Quite frequent, but still almost twofold lower, are the winds from the eastern sector, especially northeast (14.1%) and east (12.8%) winds. Very rare winds include winds from the north (7.9%) as well as from the south and south-east, which occur with the lowest frequency, 4.0% and 3.1%, respectively. The dominance of winds

## Page 9

from the western quadrant and a significant share of east winds are attributed not only to the general circulation of the atmosphere, but also to the location of the city "X". Thus, the directions of the maximum frequency are consistent with the longitudinal course of the Vistula valley. Table 1 presents the meteorological parameters of the analyzed area.

The analysis and assessment of the optimal location of the thermal waste treatment facility Table 2 was carried out using a zoological map in the GIS system for the selected area. 6 different locations of the object were considered, which were determined initially on the basis of the local spatial development plan and the map of the utilities network.

The analysis and assessment of the optimal location of the thermal waste transformation object was carried out using a zoological map in the GIS system for one of the areas of Poland. The locations (L1, L2, L3, L4, L5, L6) were considered, which were pre-determined based on the local spatial development plan and on the map of land facility networks. Fig. 6 presents selected thematic layers (protection forms of the natural environment), in line with the manual GIS-4, with mapped location points of the analyzed object.

Physical characteristics of the proposed point emission sources to the air (emitters) are presented in the table below. The analyzed object is a thermal waste conversion installation with two technological lines and an installation for waste gas purification.

3.2. Calculations results of the environmental quality index for the analyzed object

The methodology applied to determine the environmental quality index is described in point 3.2. It consists in calculating the components of the matrix (table) denoting the deviations of the concentrations of the substances at the critical points of the discretized area (network of receptors) from the permissible values obtained by analyzing the coordinates of the points of the occurred exceedances, or the maximum values of these deviations.

The following tables contain additional parameters of the environmental quality index model and the final results of the calculations.

Table 3 presents the weighting factors adopted for the calculations for individual sub-areas of the zoological map, denoting the impact of pollutants on the degradation of individual environmental components designated as thematic layers in the GIS-4 system.

The analysis is carried out through the superposition of the layers of thematic maps, contour maps of chemical substance concentration distributions, the zoological map mapped in a real geodetic coordinate system (GIS environment). Thus, the algorithm searches through the sets of points with exceedances, incidental with individual sub-areas (specified in the content of the zoological map). Then it hallmarks the found points and creates their subsets.

The following tables contain additional parameters of the model of environmental quality index and the calculation results. Due to a very large number of calculation results, the work was limited to presenting tabular results for one of the pollutants, i.e. nitrogen oxides — NOx (Table 4). The visualizations of the results of the carried out computer simulations in the form of superposition of the contour maps of pollution substance concentration isolines and the selected layers of the zoological map of the area are presented in Figs. 8 and 9 for all the analyzed substances in locations L1 and L6, i.e. extreme solutions: L1 - the most favorable and L6 - the most unfavorable.

The final result of the model is the value of the environmental quality index model and the final results of the calculations.

| Years | Average temperature of air °C | Annual rainfall totals in mm | Average wind speed in m/s | Average cloud cover in octanes |
|-------|-------------------------------|-----------------------------|-----------------------------|-------------------------------|
| 2011  | 12.1                         | 1134                         | 2.4                         | 4.1                           |
| 2015  | 9.1                          | 1298                         | 2.5                         | 4.8                           |
| 2017  | 10.5                         | 996                          | 3.9                         | 3.6                           |
| 2018  | 11.3                         | 827                          | 4.1                         | 4.9                           |

## Page 10

Table 2
Characteristics of the emitters in the analyzed object.

| Description of the emitter | Height of the emitter [m] | Internal diameter of the emitter [m] | Flow in the emitter or fan efficiency [Nm³/h] | Outlet temperature of gases [°C] |
|---------------------------|---------------------------|--------------------------------------|---------------------------------------------|----------------------------------|
| Stack of the line 1       | 90                        | 1.6                                     | 69,620                                       | 119                                |
| Stack of the line 2       | 90                        | 1.6                                     | 69,620                                       | 119                                |
| Venting of the sorbent silo | 9.5                        | 1.0                                     | 0                                          | 21                                 |
| Venting of the ash silo    | 8.4                        | 1.0                                     | 0                                          | 21                                 |
| Ventilation of the slag valorization hall | 11.8 | 1.0 | 0 | 21 |

Fig. 6. Analyzed locations (L1 – L6) based on the thematic layers of the zoological map.

quality index calculated after the hypothetical location of the thermal waste treatment plant at individual potential locations.

Indicator values for potential locations and for example pollutants accepted are presented in Table 5.

The size of the table (number of components) is a function of the number of pollution substances, the number of points with exceedances, incidental with the sub-areas (thematic layers) of the thematic (sozological) map and the adopted values of conventional weights (dependent on the size and deposition time of a given pollution component).

The crucial influence on the value of the components of the table of the environmental quality index is exerted by the distribution of the concentrations of pollution substances, dependent on the parameters of the model of pollution propagation process (parameters of the model, temporal and spatial discretization parameters, meteorological parameters, geometric parameters, location of the emitter, accuracy of thematic maps, spatial mapping system, etc.).

The carried out analysis involving the simulation of the distribution of pollutants in the atmospheric air for the selected locations (L1 – L6) made it possible to determine the optimal (in terms of the environment) location of the object. The determined environmental quality indexes for individual pollutants at the selected location points of the object determine the choice of the optimal solution, i.e. location L1, which is characterized by low impact on the individual components of the natural environment. In the case of location at point L1, the isolines of pollution concentrations intersect only two subareas (corresponding to the thematic layers of the sozological map): protected arable land and organized green spaces, while the most unfavorable location L6 involves a significant impact of the object on the environment due to the fact that the isolines of the pollutants (NOₓ, SOₓ, PM10, CₘHₙ) intersect the subareas listed in Table 5.

The determined weights of the subareas are of conventional nature, and they are relevant during qualitative rather than quantitative analysis with respect to the optimization of the location of objects that may have a negative impact on the natural environment.

The model is universal. For all installations, the same criteria for assessing the quality of the natural environment can be taken into account for the calculations, as indicated in the description of the location on GIS maps. The assessment may be differentiated by the emission values from individual installations, which should be calculated each time.

3.3. Summary of calculations

The final result of the model is the value of the environmental quality index calculated after the hypothetical location of the thermal waste treatment plant at individual potential locations. The value of the indicator is a matrix in which the size (number of components) is a function of the number of pollutants, the number of points with exceedances, incidental sub-areas (thematic layers) of the thematic map and the assumed values of conventional weights (depending on the size and time of deposition of a given pollutant). The values of the indicator for potential locations and, for example, of the pollutants accepted are presented in Table 5 and Figs. 7–8. The decisive influence on the value of the components of

## Page 11

the environmental quality indicator table is the distribution of pollutant concentrations, depending on the parameters of the pollutant propagation model (model parameters, temporal and spatial discretization parameters, meteorological parameters), geometric parameters, location of the emitter, accuracy of thematic maps, spatial projection system, etc. Determined indicators of environmental quality for individual pollutants at selected points in the location of the object determine the selection of the optimal solution. components of the natural environment.

4. Conclusions

The presented methodology for analyzing the environmental impact of integrated waste management systems, using matrix calculus to define the environmental quality index is the basis for multi-criteria analyses of variants, determining the choice of the optimal solution from the environmental point of view.

The proposed methodology for determining the environmental quality index allows for a comparison of different location variants for the same technology in terms of its impact on the natural environment.

The index is qualitative (not quantitative), which makes it independent from the choice of weighting factors for various sub-areas, as defined in the content of thematic layers of the sozological map.

Due to a considerable diversity of pollutants included in the models of pollutant propagation, the matrix representing the environmental quality index is defined separately for each component of the environment. The index is qualitative and is determined for the purposes of multicriteria analysis of waste management systems, acting as a criterion for the selection of the optimal solution:

- The accuracy of the model of the environmental quality index depends on the choice of a suitable model to determine the dispersion of pollutants in the environment (atmospheric air, surface waters and groundwater), which is essential in the

## Page 12

Table 4

Exemplary maximum concentration values (exceeding the permissible concentrations) of NOₓ at incident points with the individual subareas defined in the content of the thematic layers of the zoological map - location L6 (unfavorable).

| Subarea k | Concentrations of the substance \( P_{ik}(x_k, y_k) \) | \( P_{ik}(x_k, y_k) \) (averaged to 1 h) for the set of emitters \( (c_{xi}^k) \mu g/m^3 \) at the points with exceedances | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | |

## Page 13

Table 5

| Type of pollution | NOx | SOx | PM10 | Total Dust | CO | Hydrocarbons |
|------------------|-----|-----|------|------------|----|-------------|
| L1 1099.98       | 989.67 | 128.21 | 1284.43 | 2187.11 | 869.77 |             |
| L2 17,983.31     | 6301.61 | 590.11 | 2112.78 | 13,998.06 | 6022.92 |             |
| L3 18,043.59     | 9712.48 | 599.69 | 3199.72 | 14,993.33 | 7134.19 |             |
| L4 35,801.63     | 12,602.55 | 1978.14 | 1171.97 | 4198.88 | 12,101.21 |             |
| L5 43,099.17     | 15,200.82 | 2402.11 | 1398.60 | 5102.16 | 14,588.77 |             |
| L6 57,901.82     | 20,401.21 | 3233.45 | 1901.02 | 6834.87 | 19,543.60 |             |

based on the so-called quality levels to detect anomalies and missing data, and the data reconstruction method based on the method of space time series analysis used to estimate the missing/incorrect data.

The superiority of the discussed systems in relation to the existing ones lies, among others, in the application of MPC predictive control model, which is integrating the knowledge base on control objects and technological processes, models of state and event space. The dedicated tools (iRTDS - Intelligent Real Time Diagnostic System) built into the system of a hierarchical, multithreaded optimizing control system of SCADA system allow for advanced diagnostics of technological processes in a real time. By the application of the proprietary iRTDS tool, we can obtain a significant increase of energy efficiency of technological processes in key sectors of the economy, which in global terms, e.g. urban agglomeration, improves the economic efficiency. The Application Programming Interface (API, for the needs to expand SCADA system) is delivered in the form of compiled.NET libraries as files (.dll), as the dedicated tools for control systems supervising technological processes in many industries, including in particular network companies in the energy, water and sewage and waste management sectors. The set of these tools comprises in particular the following:

- Dedicated tool - Validation and reconstruction of process data (Sensor Data Validation and Reconstruction)
- Dedicated tool - Identification and diagnostics of errors (in real time) of measurement parameters in the monitoring and control systems,
- Dedicated tool - Diagnostics (in real time) of error detection in the measuring paths of SCADA system,
- Dedicated tool - Diagnostics and optimization of the control quality indicator,

The models presented in the article are available in the form of API, and thus they can be implemented in monitoring and control systems, providing advanced tools to expand the environment of SCADA systems with a thread optimizing the control of process parameters and thus to generate significant economic benefits.

Further research and development works are aimed at extending the precision and functionality of the methods of error detection in measuring tracks and reduction of calibration errors of predictive models and reduction of prediction errors in control signal trajectories for executive devices controlled by freely programmable PLC controllers in SCADA systems, determining the increase in the quality indicator of technological processes control and the increase in energy efficiency of these processes.

**CRediT authorship contribution statement**

Krzysztof Gaska: Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Resources, Writing – original draft, Writing – review & editing, Visualization, Supervision, Project administration, Funding acquisition. Agnieszka Generowicz: Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review & editing, Project administration, Funding acquisition. Pawel Oclon: Conceptualization, Methodology, Validation, Investigation, Writing – original draft, Writing – review & editing, Project administration, Funding acquisition. Slawomir Stelmach: Conceptualization, Methodology, Formal analysis, Investigation, Writing – original draft, Writing – review & editing,

## Page 14

Project administration, Funding acquisition.Declaration of competing interestThe authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.ReferencesAdamides, E.D., Mitropoulos, P., Giannikos, I., Mitropoulos, I., 2009. A multimethodological approach to the development of a regional solid waste management system. J. Oper. Res. Soc. 60, 758–770. Asefi, H., Lim, S., 2017. A novel multi-dimensional modeling approach to integrated municipal solid waste management. J. Clean. Prod. 166 (10), 1131–1143. Barlishen, K.D., Baetz, B.W., 1996. Development of a decision support system for municipal solid waste management systems planning. Waste Manag. Res. 14, 71–86. Bilitewski, B., Härdtle, G., Marek, K., 1996. Waste Management. Springer. Choi, T.M., Luo, S., 2019. Data quality challenges for sustainable fashion supply chain operations in emerging markets: roles of blockchain, government sponsors and environment tax. Transport Res E-Log. 131, 139–152. Cleary, J., 2009. Life cycle assessments of municipal solid waste management systems: a comparative analysis of selected peer-reviewed literature. Environ. Int. 35, 1256–1266. De Oliveira Simonetto, E., Borestein, D., 2007. A decision support system for the operational planning of solid waste collection. Waste Manag. 27, 1286–1297. Ding, Z., Zhu, M., Tam, V.W.Y., Yi, G., Tran, C.N.N., 2018. A system dynamics-based environmental benefit assessment model of construction waste reduction management at the design and construction stages. J. Clean. Prod. 176, 676–692. Dyson, B., Chang, N., 2005. Forecasting municipal solid waste generation in a fastgrowing urban region with system dynamics modelling. Waste Manag. 25, 669–679. Eras, C.J.J., Gutiérrez, A.S., Capote, D.H., Hens, L., Vandecasteele, C., 2013. Improving the environmental performance of an earthwork project using cleaner production strategies. J. Clean. Prod. 47, 368–376. Erkut, E., Karagiannidis, A., Perkoulidis, G., Tjandra, S.A., 2008. A multicriteria location model for municipal solid waste management in North Greece. Eur. J. Oper. Res. 187, 1402–1421. Gaska, K., Generowicz, A., 2017. Advanced computational methods in component-oriented modelling of municipal solid waste incineration process. Arch Civ Eng Enviro 10, 117–130. Gaska, K., Generowicz, A., 2020. SMART Computational solutions for the optimization of selected technology processes as an innovation and progress in improving energy efficiency of Smart Cities – a case study. Energies 13 (13), 3338. Gaska, K., Generowicz, A., Zimoch, I., Ciula, J., Siedlarz, D., 2018. A GIS based graph oriented algorithmic model for poly-optimization of waste management system. Architecture Civil Engineering Environment 4, 152–159. Geng, Y., Fujita, T., Park, H., Chiu, A.S.F., Huisingh, D., 2016. Recent progress on innovative eco-industrial development. J. Clean. Prod. 114, 1–10. Ghisellini, P., Cialiani, C., Ulgiati, S., 2016. A review on circular economy: the expected transition to a balanced interplay of environmental and economic systems. J. Clean. Prod. 114, 11–32. Giannetti, B.F., Agostinho, J.J., Cabello Eras, J.J., Yang, Z., Almeida, C.M.V.B., 2020. Cleaner production for achieving the sustainable development goals. J. Clean. Prod. 271, 122127. Gruda, N., Bisbis, M., Tanny, J., 2019. Impacts of protected vegetable cultivation on climate change and adaptation strategies for cleaner production – a review. J. Clean. Prod. 225, 324–339. Kulczycka, J., Smol, M., 2016. Environmentally friendly pathways for the evaluation of investment projects using life cycle assessment (LCA) and life cycle cost analysis (LCCA). Clean Technol Environ 18, 829–842. Leao, S., Bishop, I., Evans, D., 2001. Assessing the demand of solid waste disposal in urban region by urban dynamics modelling in a GIS environment. Resour. Conserv. Recycl. 33, 289–313. Lindsey, T.C., 2011. Sustainable principles: common values for achieving sustainability. J. Clean. Prod. 19 (5), 561–565. Liu, X., Wen, Z., 2012. Best available techniques and pollution control: a case study on China's thermal power industry. J. Clean. Prod. 23 (1), 113–121. Lopez Alvarez, J.V., Aguilar, L.M., Fernandez-Carrion Quero, S., Jimenez del Valle, A., 2008. Optimizing the collection of used paper from small businesses through GIS techniques: the Legane's case (Madrid, Spain). Waste Manag. 28 (2), 282–293. Lotfi, S., Habibi, K., Koohsari, M.J., 2007. Integrating GIS and fuzzy logic for urban solid waste management (A case study of Sanandaj City, Iran). Pakistan J. Biol. Sci. 10 (22), 4000–4007. Lukasheh, A.F., Droste, R.L., Warith, M.A., 2001. Review of Expert system (ES), geographic information system (GIS), decision support system (DSS), and their applications in landfill design and management. Waste Manag. Res. 19, 177–185. Malecki, J., Nawalany, M., Witczak, S., Gruszczyński, T., 2006. Determination of Pollution Migration Parameters in a Porous Medium for the Needs of Hydrological Research and Environmental Protection. University of Warsaw, Faculty of Geology, Warsaw (in Polish). Morrissey, A.J., Browne, J., 2004. Waste management models and their application to sustainable waste management. Waste Manag. 24, 297–308. Olejnik, T.P., Sobiecka, E., 2017. Utilitarian technological solutions to reduce CO₂ emission in the aspect of sustainable development. Probl Sust Develop 12 (2), 173–179. Ortigosa, G.R., De Leo, G.A., Gatto, M., 2000. VVF: integrating modeling and GIS in a software tool for habitat suitability assessment. Environ. Model. Software 15, 1–12. Reich, M.C., 2005. Economic assessment of municipal waste management system—case studies using a combination of life cycle assessment (LCA) and life cycle costing (LCC). J. Clean. Prod. 13 (3), 253–263. Winans, K., Dlott, F., Harris, E., Dlott, J., 2021. Sustainable value mapping and analysis methodology: enabling stakeholder participation to develop localized indicators mapped to broader sustainable development goals. J. Clean. Prod. https://doi.org/10.1016/j.jclepro.2021.125797. Wu, H., Wang, J., Duan, H., Ouyang, L., Huang, W., Zuo, J., 2016. An innovative approach to managing demolition waste via GIS (geographic information system): a case study in Shenzhen city, China. J. Clean. Prod. 112 (1), 494–503.

