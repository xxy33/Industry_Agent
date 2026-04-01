## Page 1

Mathematical modelling of sewage sludge incineration in a bubbling fluidised bed with special consideration for thermally-thick fuel particles

Yao Bin Yang a,b,\\*, Vida Sharifi b, Jim Swithenbank b

a School of Energy and Power Engineering, Xian Jiaotong University, Xian 710049, PR China
b Sheffield University Waste Incineration Centre, Sheffield University, Mappin Street, Sheffield S1 3JD, United Kingdom

Accepted 10 September 2007
Available online 29 May 2008

Abstract

Fluidised bed combustor (FBC) is one of the key technologies for sewage sludge incineration. In this paper, a mathematical model is developed for the simulation of a large-scale sewage sludge incineration plant. The model assumes the bed consisting of a fast-gas phase, an emulsion phase and a fuel particle phase with specific consideration for thermally-thick fuel particles. The model further improves over previous works by taking into account throughflow inside the bubbles as well as the floating and random movement of the fuel particles inside the bed. Validation against both previous lab-scale experiments and operational data of a large-scale industrial plant was made. Calculation results indicate that combustion split between the bed and the freeboard can range from 60/40 to 90/10 depending on the fuel particle distribution across the bed height under the specific conditions. The bed performance is heavily affected by the variation in sludge moisture level. The response time to variation in feeding rate is different for different parameters, from 6 min for outlet \(H_2O\), 10 min for \(O_2\), to 34 min for bed temperature.

© 2007 Elsevier Ltd. All rights reserved.

1. Introduction

Municipal sewage sludge contains undesirable components, including organic, inorganic and toxic substances, as well as pathogenic or disease-causing micro-organisms and has to be properly treated to prevent environmental contamination and health risk. The employed method is to separate the solids from the liquid by consecutive processes of thickening, dewatering and drying. The liquid goes to biological and chemical treatment before discharging into the environment, while the solids, among other alternatives, are incinerated in a furnace where they are reduced to small amount of residual ash for landfill. The whole process of incineration is accomplished, normally, in a local sewage treatment plant (STP).

The EC produces a staggering 10 million t of sludge in dry matter (d.m.) every year. Different disposal technologies had been reviewed by Werther and Ogada (1999). The fluidised bed combustor (FBC) is one of the widely employed technologies due to its stable performance over large variations in fuel properties. Fig. 1 shows the schematic of a typical bubbling fluidised bed incinerator, not including the accessory systems (heat exchangers and flue gas treatment facilities). Sludge is first dewatered in a centrifuge increasing the dry matter from 5 wt% to around 25 wt%. Further drying of the sludge is carried out in a thermal oil drier raising the dry matter to 30–35 wt%. The partially dried sludge is then transported to the top of the incinerator where it is fed under gravity into the fluidised bed at the bottom. The combustion air is preheated to 650 °C by an air heater. An oil gun is employed for starting-up the furnace as well as maintaining proper bed temperature level during operation. Some amount of industrial oil is also fed into the bed just above the air-distributor (grate) to maintain the bed temperature between 750 and

## Page 2

Nomenclature

A constant in the kinetic rate expression, various units
\( A_c \) cross-section area of the reactor, \( m^2 \)
\( A_p \) fuel particle surface area, \( m^2 \)
\( Ar \) Archimedes number
\( C \) concentration, \( kg \, m^{-3} \)
\( C_p \) specific heat capacity, \( J \, kg^{-1} \, K^{-1} \)
\( d \) diameter of particles (solid-fuel, sand or bubbles), \( m \)
\( D \) diameter, \( m \); diffusivity, \( m^2 \, s^{-1} \)
\( E \) activation energy, \( kJ \, mol^{-1} \)
\( f_b \) bubble volumetric fraction in the bed
\( f_w \) the wake volume fraction in the bed where the solids move up with the bubbles
\( g \) gravity, \( 9.81 \, m \, s^{-2} \)
\( H \) bed height, \( m \)
\( H_{mf} \) incipient fluidisation bed height, \( m \)
\( H_{evp} \) evaporation (latent) heat of water, \( J \, kg^{-1} \)
\( i \) index of gas-phase species
\( Q \) reaction heat, \( W \, m^{-3} \); heat transfer rate, \( W \)
\( k \) kinetic rate constant, various units
\( K_{be} \) mass exchange coefficient between the fast gas-phase and emulsion phase, \( s^{-1} \)
\( l \) value in the hydrocarbon formula, \( C_m H_n O_l \)
\( m \) solid-to-gas conversion rate in emulsion phase, \( kg \, m^{-3} \, s^{-1} \); process rate for fuel, \( kg \, s^{-1} \)
\( M \) mass in the bed, \( kg \)
\( m \) value in the hydrocarbon formula, \( C_m H_n O_l \)
\( n \) number of gas-phase species, value in the hydrocarbon formula, \( C_m H_n O_l \)
\( N \) number of holes on the distribution plate
\( N_{fuel} \) number density of solid-fuel particle in the emulsion phase, \( m^{-3} \)
\( Nu \) Nusselt number
\( P(y) \) probability function of the fuel particle position inside bed
\( Pr \) Prandtl number
\( Q \) reaction heat, \( W \, m^{-3} \)
\( Q_{loss} \) heat loss due to ash removal at the prevailing bed temperature, \( W \)
\( r \) radial direction of particles, \( m \)
\( S \) source term for generation/destruction of a species
\( t \) time, \( s \)
\( T \) temperature, \( K \)
\( u \) absolute velocity, \( m \, s^{-1} \)
\( U \) superficial primary air (fluidising) velocity, \( m \, s^{-1} \)
\( U_{mf} \) superficial minimum fluidisation velocity, \( m \, s^{-1} \)
\( W_{fuel} \) mass of the fuel particle, \( kg \)
\( W_{fuel} \) mass feeding rate of fuel, \( kg/s \)
\( X \) mass fraction of component in fuel
\( y \) coordinate in the gas-flow direction, \( m \)
\( Y \) mass fraction

Greek symbols

\( \alpha \) constant
\( \alpha_{c, fuel} \) convective heat transfer coefficient between emulsion phase and solid-fuel particles, \( W \, m^{-2} \)
\( \rho \) density, \( kg \, m^{-3} \)
\( \mu \) viscosity of fluidising gas, \( kg \, m^{-1} \, s^{-1} \)
\( \sigma \) Stephan-Boltzman constant, \( W \, m^{-2} \, K^{-4} \)
\( \sigma_p \) fuel particle distribution constant
\( \lambda \) thermal conductivity, \( W \, m^{-1} \, K^{-1} \)
\( \gamma \) constant to determine the \( CO/CO_2 \) ratio for char oxidation
\( \epsilon_{mf} \) bed porosity at incipient fluidisation
\( \psi_s \) sphericity of sand particles
\( \omega_{c, fuel} \) system emissivity for the emulsion and solid fuel phases
\( \nu \) stoichiometric coefficient

Subscripts

0 inlet, initial
b bubble or the fast gas phase
the bed reactor
\( fb \) freeboard
\( FC \) fixed-carbon
\( char \) char reaction
\( e \) emulsion phase
\( evp \) moisture evaporation
\( g \) gas
\( i \) gas species index
\( j \) reaction index
\( m \) maximum
\( mf \) status of minimum fluidisation
\( M \) moisture
\( p \) particles, primary
\( pore \) pores inside a fuel particle
\( vol \) devolatilisation
\( VM \) volatile matter
\( sand \) sand particles
\( w \) wall

Superscript

0 inlet

900 °C if necessary. To control the odour, combustion air is drawn from odour generation points in the plant.

The biggest advantages of FBC technology are intensive mixing, long residence time of the fuel in bed and relatively low combustion temperature. The highly turbulent mixing in the bed and the large surface area of the inert bed material (sand) for heat transfer provides virtually complete combustion at relatively low excess air levels. The residence time of the large lumps of sewage sludge in the hot bed can be several or even tens of minutes, long enough to ensure

## Page 3

improvement over a previous one-dimensional numerical isothermal model. Fyhr et al. (1999) developed a multi-particle model to take account for the horizontal dispersion when the bed length to width ratio is larger than unity, among others.

Modelling on sewage sludge incineration in FBC is rare, however. Khiari et al. (2006) presented a transient model for the incineration of sewage sludge. A five-zone representation of the hydrodynamics is described featuring a two-dimensional buffer zone between the bubble and the emulsion phases. Flash pyrolysis of sludge is assumed to occur as soon as the waste enters the reactor at the bed bottom. Results of a start-up procedure were presented to illustrate the ability of the model to describe transient behaviour.

Throughflow inside bubbles has been rather neglected in most of the previous modelling. A main feature of a bubbling fluidised bed is the visible, rising bubbles in the bed. However, depending on specific conditions, a stream of gas can make a short-cut through the bubbles and flows through the bed at a velocity much faster than the bubble rising speed. This is called throughflow. Neglecting the throughflow resulted in the failure to clarify the overall distribution of gas flow between the different phases. Witty (2003) realised this problem and modified the initial model to include a throughflow term in their investigation of fuel chemistry and bed properties in a fluidized bed black liquor steam reformer. Selçuk et al. (2003) also included the throughflow term in the overall mass balance, but the detailed treatment of the throughflow was rather vague in the calculations.

The flash pyrolysis assumption in the previous sewage sludge simulation is also questionable. Experimental measurements with a single sludge particle (Ogada and Werther, 1996) immersed in a bubbling fluidised-bed at 800 °C and flushed with \(N_2\) indicated that the pyrolysis process could take tens of second to complete. This is important when the effect of fuel feeding location is to be assessed. As illustrated in Fig. 1, if solid fuel is fed into the bed from the freeboard above (to avoid the potential blockage of the feeding tubes by melting ash or solid deposits from the bed), the flash pyrolysis assumption would mean most of the released volatile gases escaping the bed and being flushed into the freeboard immediately without much burning inside the bed. The reaction heat produced cannot therefore be fed back into the bed. Auxiliary fuel oil has to be introduced to the bed, as a consequence, to maintain a proper bed temperature level.

Another drawback of most previous models is the implicit assumption of uniform temperature across the fuel particle diameter. This is called the thermally-thin particle case, usually suitable for small particles. However, if the fuel particles are large in size, the situation may change. Biot number is traditionally used to determine particles are thermally-thin or thermally-thick otherwise (Yang et al., 2005). Under most fluidised-bed combustion conditions, fuel particles with a diameter over 10 mm are

## Page 4

significantly thermally-thick, having a Biot number much higher than 1. For those particles, a significant temperature gradient exists across the particle diameter, and this would have non-negligible effects on the combustion characteristics of the fuel, as indicated by the work of Yang et al. (2005) under packed-bed combustion conditions. For a better and more realistic simulation of the sewage sludge incineration process, this effect has to be taken into account.

In this paper, a model fully taking into account the throughflow in the bed, the detailed kinetic process for fuel devolatilisation, and the effect of thermally-thick fuel particles is developed for the conditions of an industrial-scale sewage-sludge bubbling-fluidised-bed incinerator. Effects of fuel moisture content, feeding rate variation and other operating parameters are assessed with the purpose of improving the efficiency of the plant and streamlining the control process. The model predictions are validated against both previous experimental measurements from literature and the operation data of the simulated plant. The outcome of this work is beneficial to improvement of the current FBC models as well as better understanding of the combustion characteristics of sewage-sludge incineration.

2. Model development

The whole model set consists of a hydrodynamic model for the assumed bed structure and sub-models for moisture evaporation, fuel devolatilisation, char burnout and volatile gas oxidation. A model for the freeboard process is also included. Models for pollutant formation can be added at a later stage.

2.1. Hydrodynamic model

The behaviour of solid particles in fluidised beds depends mostly on their size and density. Based on the careful observation of Geldart (1973, 1978), particle beds are divided into three (A, B and D) categories (Marmo et al., 1999). For the ‘sandlike’ particles of group B, visible bubbles are formed once the minimum fluidisation velocity is exceeded. The visible particle-free gas bubbles rise through the emulsion phase. At the same time, part of the excess gas also forms a fast gas column through the bubbles (the throughflow), using the bubbles as a shortcut. If the bubble rising velocity is at the same order as or slightly higher than the gas velocity in the emulsion phase, solid particles in the bed including the solid fuel are dragged to the wakes of the bubbles and move up together with the rising bubbles. The throughflow gas column also captures particles from its neighbouring area and causes a local upward movement of the particles. At the top of the bed, bubbles burst and the solids are splashed as a clump onto the top of the fluidised bed and descend near the wall or in areas with a weak upflow of the gases.

The following assumptions are made for the modelling of an industrial-scale sewage sludge fluidised-bed incinerator:

- the mass of sand presented in the bed is constant;
- the sewage sludge is fed at the top of the furnace, falling down under gravity to the fluidised-bed top and losing moisture content during the period by evaporation, or fed at the bed bottom;
- all of the primary combustion air is supplied at the bed bottom and secondary air in the freeboard;
- the bed consists of a fast gas phase, an emulsion phase and a circulating solid-fuel phase;
- the fast gas phase is solid-free and one-dimensional plug flow (it includes rising bubbles and the throughflow, which are well mixed);
- the emulsion phase consists of slow gas and sand, and is one-dimensional plug flow in terms of gaseous species concentration, but well mixed in terms of temperature distribution due to sand circulation;
- the solid-fuel particles flow upward in the area neighbouring the rising bubbles, but downward in the area near the side-wall, or regions where the gas-velocity is lower;
- auxiliary fuel-oil is fed at the bed bottom into the emulsion phase, and discomposed into gaseous species immediately after introduction.

Sketch of the hydrodynamic model is shown in Fig. 2. The solid-fuel is fed at the bed top and enters into the emulsion phase with an initial downward movement. The fresh fuel particles are heated up in the emulsion phase, releasing moisture and then volatile gases as they reach the bed bottom. Char is formed during the process. The fuel particles then move up by the circulation current caused by the fast moving bubbles. When they reach the bed top, they move downward again near the wall. It may take several or even dozens of recirculations for the complete combustion of the solid-fuel particles, depending on particle size, bed temperature, air flow rate and other operating conditions. The model tracks the circulation movement of the fuel particles until they are completely burned out. There is mass and heat exchange between the bubble (fast gas) phase and emulsion phase, as well as between the emulsion phase and the solid-fuel particle phase. Ash is removed from the bed continuously at the prevailing bed temperature.

By significantly increasing the fluidising velocity, bubble wakes can induce an increased emulsion circulation, which drags the gas down and backflow begins. According to Marmo et al. (1999), this happens at:

\[\frac{U}{U_{\text{mf}}} = 6 - 20\]

At these conditions, back-mixing in the emulsion is required to be accounted for. For all the gases in the emulsion phase to flow upward, the fluidisation velocity \( U \) should be smaller than \( 6 \times U_{\text{mf}} \). The model in this work

## Page 5

is limited to this range so that the 1D flow assumption is held for the gases in the emulsion phase.

A general mass balance of the fluidising air flow is given by:

\[
U = u_{\text{eg}} e_{\text{mf}} (1 - f_b) + u_{\text{bg}} f_b \tag{1}
\]

where \( u_{\text{eg}} \) is the gas velocity in the emulsion phase and \( u_{\text{bg}} \) is the gas velocity in the fast gas phase; \( f_b \) represents the volume fraction of the fast gas phase.

The minimum fluidisation velocity, \( U_{\text{mf}} \), for the sand is calculated from the Ergun equation (1952):

\[
1.75 \rho_{\text{eg}} U_{\text{mf}}^2 + \frac{150 \mu (1 - e_{\text{mf}}) U_{\text{mf}}}{d_{\text{p,sand}}^2 \psi_{\text{s}}^2 e_{\text{mf}}^3} = (\rho_{\text{sand}} - \rho_{\text{eg}}) g \tag{2}
\]

The void fraction \( e_{\text{mf}} \) depends on material, shape, and the size of the particles. For nearly spherical particles, McCabe et al. (2001) suggest that \( e_{\text{mf}} \) lines in the range of 0.40–0.45, increasing slightly with particle size. \( e_{\text{mf}} \) is taken as 0.45 in this model for the irregular-shaped sand particles. The material density of sand, \( \rho_{\text{sand}} \), is assumed to be 2620 kg/m\(^3\) (Bigelow et al., 2004), with an average sphericity of \( \psi_s = 0.8 \) taken from the data of Korbee et al. (2003).

Particle entrainment depends on both the air velocity and fuel properties. In the current work, fluidising-air velocity is relatively low and the fuel particles are very large initially (90 mm) and contain over 70% of water. In light of these facts, particle entrainment is expected to be low, and even with some extent of entrainment, it will be mainly fly ash and will have a noticeable effect on the overall combustion process.

Governing equations for different phases are described below.

The emulsion phase consists of circulating sand and upflow gases. It is basically at an incipient fluidisation state. The gas continuity equation in the emulsion phase can be described by the following,

\[
\frac{\partial e_{\text{mf}} \rho_{\text{eg}}}{\partial t} + \frac{\partial}{\partial y} (\rho_{\text{eg}} e_{\text{mf}} u_{\text{eg}}) = \dot{m}_{\text{evp}} + \dot{m}_{\text{vol}} + \dot{m}_{\text{char}} + \frac{f_b}{1 - f_b} K_{\text{be}} \sum_{i=1}^{n} (C_{i,b} - C_{i,e}) \tag{3}
\]

In the above equation, the first three terms on the right-hand-side of the equation represent solid-to-gas conversion in the particle phase due to moisture evaporation, devolatilisation and char burnout, respectively. The fourth term represents mass transfer from the fast gas phase to the emulsion phase.

Similarly, the gaseous species conservation equation in the emulsion phase can be written as:

\[
\frac{\partial e_{\text{mf}} \rho_{\text{eg}} Y_{\text{eg},i}}{\partial t} + \frac{\partial}{\partial y} (\rho_{\text{eg}} e_{\text{mf}} u_{\text{eg}} Y_{\text{eg},i}) = \sum_{j=1}^{m} S_{e_{i,j}} + \frac{f_b}{1 - f_b} K_{\text{be}} (C_{i,b} - C_{i,e}) \tag{4}
\]

where \( Y_{\text{eg},i} \) is the mass fraction of gaseous species \( i \), and the first-term on the R.H.S. represents generation/destruction of species \( i \) due to different reactions, including both heterogeneous and homogeneous.

Sand particles do not participate in chemical reactions, but carry heat around so that the emulsion phase can be regarded well-mixed in terms of temperature distribution. The temperature variation in the emulsion phase is therefore expressed as:

## Page 6

\[\frac{d}{dt} \left( C_{\text{p, sand}} M_{\text{sand}} + C_{\text{p, eg}} M_{\text{gas}} \right) T_e = \dot{W}_{\text{p, air}} C_{\text{p, eg}} (T_{\text{p, air}}^0 - T_e) + \dot{W}_{\text{fuel}} \left[ C_{\text{p, fuel}} (T_{\text{fuel, 0}} - T_e) + \dot{H}_{\text{evp}} Y_M, 0 \right] + \dot{W}_{\text{oil}} C_{\text{p, oil}} (T_{\text{oil, 0}} - T_e) - Q_{\text{loss}} + A_c (1 - f_b) \left[ \int_0^H \frac{f_b}{1 - f_b} K_{\text{be}} \rho_{\text{eg}} C_{\text{p, eg}} (T_b - T_e) \, \text{d}y \right] + \int_0^H \sum_{j=1}^m Q_{j,c} \, \text{d}y \right] \quad (5)\]

where \( M_{\text{sand}} \) and \( M_{\text{gas}} \) are the total mass in the emulsion phase of the sand and gases respectively. The first term on the R.H.S. represents the heat-flux difference between the in-flow and out-flow of the emulsion phase, the second and third terms are the heat absorbed by the sewage fuel and auxiliary oil, respectively, as they enter the bed, the fourth term \( Q_{\text{loss}} \) is due to the sand recirculation out of and into the bed for ash removing, and the last term represents heat exchange with the fast gas-phase (bubble + throughflow) and the heat released from combustion reactions.

The bubble or the fast gas phase is formed when the air flow rate exceeds the minimum fluidisation rate. Mori and Wen (1975) gave correlations of bubble size growth by coalescence as they rise in the bed:

\[d_b = d_{\text{b,m}} - (d_{\text{b,m}} - d_{\text{b,0}}) \exp \left( -0.3 \frac{y}{D_{\text{bed}}} \right) \quad (6)\]

where the bubble diameter upon formation at the porous plate distributor, \( d_{\text{b,0}} \) is estimated as (Kato and Wen, 1969):

\[d_{\text{b,0}} \approx 0.9 \left( \frac{(U - U_{\text{mf}})\pi D_{\text{bed}}^2}{4N} \right)^{0.4} \quad (7)\]

\( N \) is the number of holes on the distribution plate. The maximum bubble diameter is calculated from the following equation, as quoted in the work of Kim and Choi (2001):

\[d_{\text{b,m}} = 0.65 \left[ \frac{\pi}{4} D_{\text{bed}}^2 (U - U_{\text{mf}}) \right]^{0.4} \quad (8)\]

The average bubble diameter is obtained by integrating Eq. (6) over the whole bed height:

\[\bar{d}_b = \frac{1}{H} \int_0^H d_b \, \text{d}y = d_{\text{b,m}} - \frac{D_{\text{bed}}}{0.3H} \left[ 1 - \exp \left( -\frac{0.3H}{D_{\text{bed}}} \right) \right] (d_{\text{b,m}} - d_{\text{b,0}}) \quad (9)\]

The visible bubble rising velocity in the bed is assumed to be constant and is calculated using the correlation of Davidson and Harrison (1963):

\[u_b = U - U_{\text{mf}} + 0.711 \cdot \sqrt{g\bar{d}_b} \quad (10)\]

According Marmo et al. (1999), the volume fraction of bubbles in the bed can be expressed by several different correlations depending on bubble velocity. For intermediate bubbles:

\[f_b = \frac{U - U_{\text{mf}}}{u_b} \quad \text{or} \quad \frac{U - U_{\text{mf}}}{u_b + U_{\text{mf}}} \quad (11)\]

In this paper, the calculated bubble volume fraction by the above equation is regarded as the volumetric fraction of the whole fast gas phase, which includes both the bubbles and the throughflow inside them.

Two-dimensional experimental results indicated that the velocity of the gas relative to the bubble, the throughflow velocity, ranges from \( 0.8U_{\text{mf}} \) to \( 1.8U_{\text{mf}} \) in a 2D bed (Hailu et al., 1993), while for 3D beds, according to the reporting by Selçuk et al. (2003) of the work of Grace and Harrison (1969), the throughflow velocity could be as high as three times the minimum fluidisation velocity. In this paper, the fast gas phase velocity, which is a mix-average of the bubble velocity and the throughflow velocity, is calculated from the mass balance expressed in Eq. (1).

Bed height expands from the incipient level, \( H_{\text{mf}} \) to \( H \) due to bubble hold up in the bed, and:

\[H = \frac{H_{\text{mf}}}{1 - f_b} \quad (12)\]

The gas continuity equation in the fast gas phase can be described by:

\[\frac{\partial \rho_{\text{bg}}}{\partial t} + \frac{\partial}{\partial y} (\rho_{\text{bg}} u_{\text{bg}}) = K_{\text{be}} \sum_{i=1}^n (C_{i,e} - C_{i,b}) \quad (13)\]

The species transport equation is written as:

\[\frac{\partial \rho_{\text{bg}} Y_{\text{bg}, i}}{\partial t} + \frac{\partial}{\partial y} (\rho_{\text{bg}} u_{\text{bg}} Y_{\text{bg}, i}) = \sum_{j=1}^m S_{\text{bj}, j} + K_{\text{be}} (C_{i,e} - C_{i,b}) \quad (14)\]

And the respective energy conservation equation:

\[\frac{\partial \rho_{\text{bg}} C_{\text{p, b}} T_b}{\partial t} + \frac{\partial}{\partial y} (\rho_{\text{bg}} u_{\text{bg}} C_{\text{p, b}} T_b) = \sum_{j=1}^m Q_{j,b} + K_{\text{be}} \rho_{\text{bg}} C_{\text{p, b}} (T_e - T_b) \quad (15)\]

It is assumed that heat exchange due to the mass interchange between the fast gas-phase (bubbles + throughflow) and emulsion phase dominates other heat exchange mechanisms.

The gas exchange coefficient between the emulsion phase and the fast gas-phase, \( K_{\text{be}} \), is defined as the ratio of volume of gas exchanged to the volume of fast gas-phase in the bed over unit time and can be calculated using the following relationship (Davidson et al., 1985):

\[K_{\text{be}} = 7.14 \frac{u_{\text{eg}}}{d_b} + 5.46 \frac{D_{\text{g}}^0.5}{g^{0.25} d_b^{1.25}} \frac{\epsilon_{\text{mf}}}{1 + \epsilon_{\text{mf}}} \quad (16)\]

The solid-fuel particle phase is much lighter in density than the emulsion phase and the fuel sizes are also significantly bigger than the sand used for fluidisation. Although the sand particles move in circulation under normal fluidised conditions, the lighter and bigger fuel particles move in a

## Page 7

random way with a tendency to float on the top-surface of the fluidised bed. To describe the movement of fuel particles in such a way, a probability function is assumed for the height position inside the bed a fuel particle may take during its whole period of combustion, which can be written as:

\[
P(y) = \frac{H \exp \left[ -\frac{(H-y)^2}{2\sigma_p^2} \right]}{\int_0^H \exp \left[ -\frac{(H-y)^2}{2\sigma_p^2} \right] dy}
\]  

where \(\sigma_p\) is the fuel particle distribution constant and could be a function of fuel particle size and the density difference between the fuel and emulsion phase:

\[
\sigma_p = f(d_{\text{p, fuel}}, \rho_e - \rho_{\text{fuel}})
\]  

In this paper, the value of \(\sigma_p\) is indirectly obtained by calibration against gas species concentration profiles along the bed height employing the data of a previous lab-scale experiment.

Solid fuel is assumed to consist of moisture, volatile matter, fixed carbon and ash. The conservation equations for each of those components are listed below:

\[
W_{\text{fuel}} \frac{dX_k}{dt} = -\dot{m}_k
\]  

where \(X_k\) takes \(X_M\), for moisture, \(X_{\text{VM}}\) for volatile matter and \(X_{\text{FC}}\), for fixed-carbon. \(\dot{m}_k\) represents the rate of either moisture evaporation, devolatilisation or char burnout. The temperature increase of the solid fuel as it enters into the bed is described by:

\[
W_{\text{fuel}} C_{\text{p, fuel}} \frac{dT_{\text{fuel}}}{dt} \\
= \sum_{j=1}^{n} Q_{j, \text{fuel}} + \pi d_{\text{p, fuel}}^2 \left[ x_{\text{e, fuel}}^h (T_e - T_{\text{fuel}}) + \sigma \omega_{\text{e, fuel}} (T_{\text{e}}^4 - T_{\text{fuel}}^4) \right]
\]  

System emissivity \(\omega_{\text{e, fuel}}\) for the emulsion and solid fuel phases is taken as 0.85.

The convective heat transfer coefficient between the fuel particles and the emulsion phase \(x_{\text{e, fuel}}^h\) can be obtained from the interpolation equation of Palchonok (1998), which includes convective contributions from both the gas and the inert particles (sand):

\[
N u_{\text{e, fuel}} = \frac{d_{\text{p, fuel}} x_{\text{e, fuel}}^h}{\lambda_{\text{eg}}} \\
= \left[ (N u_I - N u_{\text{ex}}) \left( \frac{d_{\text{p, fuel}}}{d_{\text{p, sand}}} \right)^{0.333} + N u_{\text{ex}} \left( \frac{d_{\text{p, fuel}}}{d_{\text{p, sand}}} \right) \right] \phi_i^p
\]  

for \(1 \leq d_{\text{p, fuel}} / d_{\text{p, sand}} \leq 200\) and \(10 \leq Ar_i \leq 10^7\) where \(\phi_i\) is the form factor of the sand particles and the exponent \(P = 0.667\) when \(d_{\text{p, sand}} \geq 0.5\) mm. Other terms in the above equation are calculated from the following:

\[
N u_I = 6 + 0.117 Ar_i^{0.39} \text{Pr}^{0.33} \quad (\text{Palchonok, 1998})
\]  

and

\[
N u_{\text{ex}} = 0.85 Ar_i^{0.19} \\
+ 0.006 Ar_i^{0.5} \text{Pr}^{0.33} \quad (\text{Baskakov etal., 1978})
\]

The Archimedes number of the sand, \(Ar_i\) is defined as:

\[
Ar_i = \frac{gd_{\text{p, sand}} \rho_{\text{eg}} (\rho_{\text{sand}} - \rho_{\text{eg}})}{l_{\text{eg}}^2}
\]

2.2. Special treatment for thermally-thick particles

As mentioned in the introduction, sewage sludge fed into an industry-scale fluidised bed incinerator can be large in size sometimes and is therefore thermally-thick. For those fuel particles, the inside-temperature-gradient becomes significant and has to be taken into account. Special treatment is required. Yang et al. (2005) employed a double mesh approach to simulate the combustion of thermally-thick biomass particles in a packed-bed. Based on the same concept, temperature gradient inside a large sewage sludge particle is calculated by solving the following equation as a supplementary to the generalised Eq. (20):

\[
\rho_{\text{fuel}} C_{\text{p, fuel}} \frac{\partial T_{\text{fuel}}(r)}{\partial t} = \frac{1}{r^2} \frac{\partial}{\partial r} \left( r^2 \lambda_{\text{fuel}} \frac{\partial T_{\text{fuel}}(r)}{\partial r} \right) + \sum_j Q_{j, \text{fuel}}
\]  

where a spherical particle is assumed and \(r\) denotes the distance from the particle centre. The last term on the R.H.S. represents heat effect due to moisture evaporation, devolatilisation and char oxidation on the particle inside-temperature distribution. The effective thermal conductivity of the fuel particle is taken as:

\[
\lambda_{\text{fuel}} = 0.653 X_M + 0.25 X_{\text{VM}} + 0.15 X_{\text{FC}} + 0.05 X_{\text{ASH}} \\
+ 4 \sigma \omega_{\text{fuel}} d_{\text{pore}} T_{\text{fuel}}^3
\]  

The internal pore size \(d_{\text{pore}}\) is taken as \(5 \times 10^{- 5}\) m, as for most biomass fuels. The above formula was found to produce the best agreement between prediction and experimental data in terms of moisture evaporation rate and pyrolysis rate of a single wet sludge particle in a lab-scale bubbling bed reactor, as to be described in later sections.

2.3. Process rates

Fuel moisture evaporation is assumed being controlled by heat transfer rate from the emulsion phase to the particles, so that:

\[
\dot{m}_{\text{evp}} = \frac{Q_{\text{e, fuel}}}{H_{\text{evp}}}
\]  

The well-known global one-step first-order reaction model is applied to the devolatilisation of the sewage sludge fuel. The rate is expressed as:

\[
\dot{m}_{\text{vol}} = W_{\text{fuel}} X_{\text{VM}} A_{\text{vol}} \exp \left( -\frac{E_{\text{vol}}}{RT_{\text{fuel}}} \right)
\]

## Page 8

The rate parameters in the above equation are selected as \(A_{\text{vol}} = 3000 \text{ s}^{-1}\) and \(E_{\text{vol}} = 69 \text{ kJ mol}^{-1}\) from the data of Pyle and Zaror (1984) as reported in the work of Yang et al. (2003).

Char forms after the solid fuel lost its volatile matter by devolatilisation and is burned subsequently in the bed to produce CO and \(CO_2\):

\[
C + \gamma O_2 \rightarrow 2(1 - \gamma)CO + (2\gamma - 1)CO_2 \tag{R1}
\]

where \(\gamma\) is a constant determining the ratio of CO and \(CO_2\). The burning rate is controlled both by kinetics and diffusion:

\[
\dot{m}_{\text{char}} = \frac{12A_p v CO_2}{\frac{1}{k_r} + \frac{1}{k_d} + \frac{1}{k_{\text{eff}}}} \tag{R2}
\]

where \(k_r\), \(k_d\) and \(k_{\text{eff}}\) are Arrhenius rate constant, molecular diffusion rate and diffusion rate through ash later, respectively. Details of the char burnout model can be found in the work of Yang et al. (2006a).

The gaseous products of fuel devolatilisation are assumed to be a single product, \(C_mH_nO_l\) after Yang et al. (2006b) and the following reactions are considered:

\[
C_mH_nO_l + \left(\frac{m}{2} - \frac{l}{2}\right)O_2 \rightarrow mCO + n/2H_2 \tag{R2}
\]

\[
CO + \frac{1}{2}O_2 \rightarrow CO_2 \tag{R3}
\]

\[
H_2 + \frac{1}{2}O_2 \rightarrow H_2O \tag{R4}
\]

For the kinetic rates adopted, please see work of Yang et al. (2002).

For the combustion of auxiliary oil, it is assumed that the oil evaporates immediately after introduction into the bed and a single oil vapour forms with an equivalent molecular formulae \(C_{12}H_{26}\), which is then oxidised to CO and \(H_2\) in a similar way to reaction R2:

\[
C_{12}H_{26} + 6O_2 \rightarrow 12CO + 13H_2 \tag{R5}
\]

2.4. Freeboard region

Freeboard plays an important part in ensuring that any unburned hydrocarbons are combusted completely by providing extra residence time and secondary air. The process in the freeboard region is assumed to be one-dimensional and homogeneous, and gases from the fast gas phase and the emulsion phase in the bed mix well before they enter the freeboard. Following conservation equations are applied:

\[
\text{Continuity} \quad \frac{d}{dy} (\rho_{\text{fb}} u_{\text{fb},g}) = 0 \tag{R7}
\]

\[
\text{Species} \quad \frac{d}{dy} (\rho_{\text{fb}} u_{\text{fb},g} Y_{\text{fb},i}) = \sum_{j=1}^{m} S_{\text{fb},i,j} \tag{R8}
\]

\[
\text{Energy} \quad \frac{d}{dy} (\rho_{\text{fb}} u_{\text{fb},g} C_{\text{p},fb} T_{\text{fb}}) \tag{R9}
\]

\[
\sum_{j=1}^{m} Q_{j,\text{fb}} + \frac{4}{D_{\text{bed}}} \sigma \omega_{\text{w,fb}} (T_{\text{wall}}^4 - T_{\text{fb}}^4) \tag{R9}
\]

The gaseous species are combusted according to Reactions (R2)-(R4).

Boundary conditions:

\[
\text{At } y = 0 \text{ (bed bottom)} \quad u_{\text{eg}} = \frac{U_{\text{mf}}}{\epsilon_{\text{mf}}}, \quad u_{\text{bg}} = \frac{U - U_{\text{mf}}(1 - f_b)}{f_b}, \]
\[
Y_{\text{eg},i} = Y_{\text{bg},i} = Y_{\text{g},i}^0, \quad T_e = T_b = T_{\text{g}}^0
\]

For thermally-thick particles:

\[
\text{at } r = 0 \quad \frac{\partial T_{\text{fuel}}}{\partial r} = 0 \]
\[
\text{at } r = r_0 \quad \lambda_s \frac{\partial T_{\text{fuel}}}{\partial r} = \lambda_s^0 \epsilon_{\text{fuel}} (T_e - T_{\text{fuel}}) + \sigma \omega_{\text{e, fuel}} (T_e^4 - T_{\text{fuel}}^4)
\]

3. Results and discussion

3.1. Comparison to lab-scale experiments

The described model has been tested against the experimental measurements of wet sludge combustion and pyrolysis in a bubbling fluidised bed carried out by Ogada and Werther (1996). The sludge analysis is shown in Table 1. The combustor was made of a 100 mm i.d. stainless steel tube and electrically heated to 800 °C. The bed material was quartz sand of Sauter diameter 550 µm, with minimum fluidization velocity of 0.18 m s⁻¹. The first experiments were carried out using single wet sludge particles 18 mm in diameter, which were dropped from a height of 50 mm above the flue-gas exit point into the combustor. The bed was fluidised with nitrogen. The progress of drying and pyrolysis was recorded continuously. Fig. 3 shows a comparison between the model prediction and the measurements. For single particle experiments (Fig. 3a), the

Table 1
Analysis of sewage sludges

| Sample | Proximate analysis (wt%) | Ultimate analysis (wt% daf) | LCV, raw (kJ kg⁻¹) |
|--------|----------------------------|-------------------------------|---------------------|
|        | Moisture (raw) | Volatiles (db) | Fixed carbon (db) | Ash (db) | C | H | O | N | S |
| Sludge A | 76.0 | 51.7 | 4.4 | 43.9 | 51.9 | 7.8 | 29.8 | 8.8 | 1.7 | 1098 |
| Sludge B | 70 | 60 | 5.0 | 35 | 40.2 | 5.64 | 48.54 | 4.66 | 0.96 | 1029 |

a From Ogada and Werther (1996).
b Sample from the large-scale incineration plant.

## Page 9

predicted moisture evaporation profile compares well to the experiment and it is seen that the water evaporation rate reaches the highest point immediately following the wet sludge particle was dropped into the bed. The evaporation rate then gradually decreases due to heat transfer being hindered by the particle's internal thermal resistance as the evaporation front travels into the inside of the particle. The predicted volatile release, indicated by the concentration profile of \( \text{CO}_2 \) gas, starts almost 20 s later than the measurement, which indicates nearly immediate \( \text{CO}_2 \) release after the wet particle was immersed into the hot bed. One possible explanation to this very early release of \( \text{CO}_2 \) is that the sample may contain some proportion of highly unsteady organic species which decomposes between 100 and 250 °C, at much lower temperature range than most biomass fuels. Nevertheless, model prediction of the pyrolysis process agrees well with the measurement for most part of the devolatilisation period. The result indicates significant overlapping of moisture evaporation and devolatilisation for the 18 mm particle under fluidised-bed conditions.

Fig. 3b demonstrates the model and measurement comparison for the continuous operation model where the fuel particle distribution constant \( \sigma_p \) in Eqs. (17) and (18) is set to 0.2 for the best match. Oxygen at the fluidised-bed top is at 8% by volume. Compared to the \( \text{O}_2 \) outlet level of 6%, this suggests that around 85% of the combustion is taking place inside the bed, with the rest 15% occurring in the freeboard region. Obviously, \( \text{CO} \) is the main combustible species coming from the bed. Concentrations of hydrocarbon species are very low in the freeboard region in terms of combustion. These results are consistent with the work of Selçuk et al. (2003) where the bed/freeboard combustion split was found to be 84/16, determined from measured species profiles. Selçuk et al. (2003) used a lignite fuel with a similar dry-base approximate analysis to the sewage sludge in this work, but much drier (only 9% moisture). This indicates that moisture content does not affect the overall steady-state combustion characteristics in the bed.

Obviously, fuel particle distribution inside the bed can affect the combustion split between the bed and the freeboard, hence the heat feedback to the bed. Fig. 4 shows the predicted split percentage as a function of the fuel particle distribution constant \( \sigma_p \). A lower value of \( \sigma_p \) means fuel particles are more concentrated near the bed top, while a higher value represents that the particles more uniformly distributed across the bed. When fuel particles are more concentrated or floated at the bed top, less combustion takes place inside the bed. The opposite is true when fuel particles are more uniformly distributed across the bed. Fig. 4 also shows deduced splitting percentages from the experimental data with lignite (Oymak et al., 1993) and coffee husks specifically fed from over the bed top (Saenger et al., 2001), as compared to the sewage sludge of this work. Coffee husks have a very light density and if fed from over the bed top, most of the particles (pellets) would stay close to the bed top, hence less combustion inside the bed and more in the freeboard. Lignite has a heavier density and smaller particle sizes (around 2.1 mm) and is more likely to spread uniformly across the whole bed height.

Scala and Slatino (2002) took an alternative view on the combustion splitting. They considered much of the combustion taking place in the splashing region between the bed and the freeboard. Using their specifically developed

Fig. 4. Predicted combustion split between the bed and freeboard as a function of fuel particle distribution constant: "deduced from measured bed temperature level from the work of Saenger et al. (2001); "deduced from measured oxygen level at bed top from the work of Oymak et al. (1993).

## Page 10

model, they predicted that volatile matter segregation with respect to the bed and subsequent post-combustion in the splashing region are extensive. Significant heat release occurs in this region, comparable to that relative to the bed section. Extensive bed solids recirculation associated with bubble bursting/solid ejection at the bed top surface together with effective gas–solids heat transfer promote thermal feedback from this region to the bed. These phenomena keep the temperature in the splashing region within typically 40–50 °C above bed temperature. However, their predictions were not backed up by detailed gas species measurement along the bed height.

3.2. Effect of sludge size on the burning time of particles

The mass loss history of wet sludge (76 wt% moisture) with different feeding sizes at a fixed-bed temperature of 830 °C is calculated and shown in Fig. 5a. As expected, the mass loss is heavily dependent upon the fuel size. For 10 mm sludge particles, 97% of the combustible matter is lost in less than 100 s. When the sludge size increases to 30 mm, 350 s are required for the same extent of mass loss. If the fuel size becomes extremely large, 100 mm in diameter for example, the characteristic combustion time would be longer than 40 min, according to the prediction. The mass loss during the drying and pyrolysing stages is mainly controlled by the moisture content and the inside-particle heat transfer, which is determined by the thermal conductivity of the particle material. A lower thermal conductivity can prolong these processes, especially for large fuel particles. During the char burnout stage, however, \(O_2\) diffusion through the outer ash layer of the particle is the limiting factor to the mass loss rate. The time required for a complete char burnout is normally significantly longer than the time taken for drying and devolatilisation.

The predicted burning time at 98% burnout for the 18 mm sewage sludge at 800 °C in the fluidised bed is around 220 s. This figure compares well to the corresponding measured time of 240 s determined from \(CO_2\) emission from the work of Ogada and Werther (1996). Another interesting work relevant to this study is that of Scott et al. (2007). They investigated the devolatilisation of particles of dried sewage sludge (6.2% moisture) in a fluidised bed at 750 °C. For 8 mm fuel particles, the time for 95% conversion was around 120 s.

Information on the net chemical energy release as a function of time is equally important from the point of view of dynamic control of the system. The net chemical energy release is calculated as the chemical energy release in the form of combustible gases, as well as sensible heat minus the energy absorbed (basically for moisture evaporation). Fig. 5b demonstrates the modelling results. As expected, the sludge particle initially absorbs energy (negative chemical release) to vaporise the moisture, and later on releases energy in the form of released combustible matter in the volatile gases and released heat during char burnout. The particle size has a huge impact on the actual intensity of the profile, however. For smaller particles, the initial energy absorption and the later on energy release are more spike-like and intensive, comparing drastically to the slower and much less intensive profile for larger particles. For the 90 mm sludge, we even see a period of 6 min of nearly zero net chemical energy release from 150 to 500 s during which moisture evaporation and volatile release keep balance in terms of energy absorption/release.

3.3. Oil consumption and dynamic response characteristics of a large-scale sewage sludge incinerator

Based on the above results, the developed mathematical model is used to study the performance of a large-scale sewage sludge FBC incinerator. The incineration plant employs a bed 3.54 m in diameter with a similar configuration to that shown in Fig. 1. It has a capacity of burning 2 t h\(^{-1}\) of sewage sludge on dry basis; the detailed information is shown in Table 2. The analysis of the sludge is shown in Table 1.

Fig. 6 demonstrates the temperature and gas species profiles as a function of distance from the distribution plate for the large-scale incinerator. Air is preheated to 630 °C by an air heater. Auxiliary burning oil is provided at a rate of 250 l h\(^{-1}\). The initial CO peak just above the distribution plate is caused by the lance oil injection. The expanded bed height is 1 m. As can be seen clearly from the illustration, the major decrease in oxygen occurs in a short distance just

## Page 11

Table 2

Operating parameters of the large-scale FBC sewage sludge incinerator

| Parameter          | Unit   | Value     |
|--------------------|--------|-----------|
| Incineration capacity | kg h\(^{-1}\) on dry basis | 1950 |
| Bed temperature     | °C     | 830–855  |
| Incinerator outlet temperature | °C | 884–913 |
| Preheated air temperature | °C | 640–666 |
| Flue gas temperature | °C | 268–275 |
| Fluidising air        | m\(^3\) h\(^{-1}\) | 11,000–16,000 |
| Bed pressure drop    | mbar   | 70–85    |
| Oil consumption as auxiliary fuel | l h\(^{-1}\) | 330–400 |

Chimney outlet gas compositions

| O\(_2\) | vol% | 9.5–13.5 |
| CO    | mg m\(^{-3}\) | Non detectable |
| NOx   | mg m\(^{-3}\) | 80–100 |
| SO\(_2\) | mg m\(^{-3}\) | 9–20 |
| HCl   | mg m\(^{-3}\) | 0.04–0.18 |
| CO\(_2\) | vol% | 4–4.5 |

![Fig. 6. Temperature and gas species profiles as a function of distance from the distribution plate for the large-scale sewage sludge FBC incinerator. Air is preheated to 650 °C by an air heater and auxiliary burning oil is provided at a rate of 250 l h\(^{-1}\).](image)

Fig. 6. Temperature and gas species profiles as a function of distance from the distribution plate for the large-scale sewage sludge FBC incinerator. Air is preheated to 650 °C by an air heater and auxiliary burning oil is provided at a rate of 250 l h\(^{-1}\).

below the bed surface, indicating the fuel particles floating in the upper part of the bed. The temperature increases sharply above the bed, reaching a maximum 920 °C, then decreases slightly due to radiation back to the bed as well as to the side walls. Data from on-line plant measurements are also shown. Combustion of CO and hydrocarbons in the flue gases is complete.

Because of the high moisture content in the sewage sludge, auxiliary fuel oil has to be introduced either to preheat the air or burn directly in the bed as lance oil. Provided that the bed and freeboard temperatures are maintained at 840 and 890 °C, respectively, the required oil input as a function of moisture content in the sludge is shown in Fig. 7a for a burning rate of 1900 kg h\(^{-1}\) on dry basis and outlet oxygen at 8.5 vol%. Extra moisture requires a significant amount of energy to balance the latent heat of vaporisation, as well as the sensible heat to raise the temperature of water from room to the bed temperature level. As can be seen, reducing moisture from 76% to 70% can totally avoid the use of auxiliary oil at the specified conditions, increasing the energy efficiency of the plant and decreasing the running cost as a result.

Oil consumption is also a function of air-to-fuel stoichiometric ratio as reflected by the variation with the incinerator outlet O\(_2\) level. Fig. 7b demonstrates the predicted relationship at moisture level of 75%, wet basis. It is well known that combustion with less excess air (lower outlet O\(_2\)) increases the combustion temperature and hence helps reduce the oil consumption. The opposite is true if too much excess air is fired. Proper automatic control is required to maintain the optimum O\(_2\) level at the incinerator outlet.

Inevitably, variations in fuel properties and other operating parameters occur during routine operation. Dynamic response to these variations of the incinerator is important to the control system. The developed model has been used to assess the response characteristics of the FBC incinerator. Fig. 8 shows response of combustion temperature to variation in sludge moisture content, which fluctuates due to the changes in upstream drying processes (raw sewage feeding conditions, centrifuge, oil drier, etc.). An increase/decrease of 2% in moisture content from a base

## Page 12

value of 75% is simulated, provided that other operating parameters remain the same. After the moisture decreases in the feeding (Fig. 8a), the bed temperature and the freeboard temperature experience a steady rise (in much the same pattern). The extent of this temperature rise is substantial from this only 2% drop in moisture, from 850 to 920 °C in the bed and 910 to 980 °C in the freeboard. However, the response time is very long, taking 900 s (15 min) for 63.2% of the change and 1320 s (22 min) for 90% of the change taking place. This long response time is due to the sand bed which serves as a huge heat reservoir.

For the case of moisture increase (Fig. 8b), the bed temperature falls in a straight line, from the initial 860 °C to the minimum allowed level of 790 °C in around 24 min. The freeboard temperature, however, falls more slowly and to a lower extent as well (only half of the bed temperature drop). The fall in bed temperature is due not only to the increased moisture evaporation but also to the reduced combustion reactions at a lower temperature level. Some part of the reactions is thus shifted to the downstream freeboard region, where heat is recovered for this shifted part of the reactions. However, if the situation is allowed to continue without the interference of the control system, the bed temperature will continue to fall, and eventually the incompleteness of the combustion is to such an extent that the freeboard space cannot compensate for it, and the incinerator would fail.

This demonstrates how sensitive the bed performance is to the change in sludge moisture content. Fortunately, oil guns are provided to compensate for any adverse effects this could exert to the system. However, the substantial time lag makes the control very delicate, if not difficult, and a high intelligence control system is required for smooth operation of the plant.

Another fluctuation in the system is caused by variation in the sewage sludge feeding rate. This is caused by many factors, and an hourly variation of ±10% is normal during the plant operation. Fig. 9 demonstrates the resultant dynamic response of the bed performance when the feeding rate increases 10% from the baseline. The sludge comes to the bed in lump sizes. Although an exact measurement of the diameter is difficult, 100 mm is a reasonable estimation. After the increase in feeding rate, the extra moisture, volatile matter and formed char are not immediately released into the combustion system. Instead, they are released slowly from the sludge particles, as illustrated in Fig. 9a. The extra moisture starts to release immediately, and takes 900 s (15 min) for 90% of the release. There is 200 s (3 min)

Fig. 8. Dynamic response of the bed temperature to variation in sludge moisture content for the large-scale incinerator: (a) moisture reduces from 75% to 73%; (b) moisture increases from 75% to 77% (wet basis). Note: no change to other operating parameters.

Fig. 9. Dynamic response of the bed performance to variation in sludge feeding rate for the large-scale incinerator: (a) response of moisture evaporation and volatile release assuming sludge size at 100 mm; (b) response of combustion temperatures and outlet gas species concentrations.

## Page 13

Table 3 Characteristic time for the various processes in the large-scale FBC incinerator

| Sludge particle mass loss | Response of the incinerator to variation in sludge feeding rate |
|-------------------------|---------------------------------------------------------------|
| Particle size (mm)       | Time constant (s) | Assuming particle size at 100 mm | Time constant (s) |
| 30                      | 80                  | Outlet \( H_2O \) | 360 |
| 50                      | 168                 | Outlet \( O_2 \) | 600 |
| 70                      | 300                 | Freeboard temperature | 1720 |
| 90                      | 400                 | Bed temperature | 2040 |
| 110                     | 540                 |                                                   |

Note: the time constant is defined as the period when 63.2% of the change has taken place.

time delay for the volatile release (the threshold of devolatilization is around 260 °C), and it takes a time period of 1500 s (25 min) for 90% of the devolatilization process to take place.

Due to these delays and buffering periods, the full effect of the feeding rate increase is not felt until a much later stage. As can be seen in Fig. 9b, the outlet \( O_2 \) level falls slowly and gradually, similar to the increases in bed and freeboard temperatures. The outlet water (vapour) level in the flue gases, however, responds very quickly to the change. This is because the extra moisture takes a shorter time to release into the system.

It should be noted that the gas-phase combustion reactions are very rapid, so the response patterns of the outlet gas species concentrations are solely due to the fuel particle behaviours, as shown in Fig. 9a. However, the response patterns of the bed and freeboard temperatures depend not only on the fuel particle behaviour, but also on the heat buffering ability of the sand bed.

The various response times of the incinerator to variations in sludge feeding rate are shown in Table 3. The response time constant is defined as the time period when 63.2% of the change has taken place, as consistent with the standard practice. Those response characteristics are also depending on fuel particle sizes. Reducing fuel size can significantly reduce the response time (Table 3). For example, a 30 mm sludge particle takes only 1/7 the time of a 110 mm particle to respond to a change.

It is interesting to compare these results to the work of Khiani et al. (2006) where a transient model was employed to simulate the starting-up process of a FBC sewage sludge incinerator. Their modelling results showed a time period of 400 s for the bed temperature to settle down after the gas burner assisting the start-up is shut down. The model did not treat the fuel particles as thermally-thick, however, which would have made the prediction more realistic.

4. Conclusions

A comprehensive mathematical model has been developed and employed to simulate wet sewage sludge incineration in an FBC furnace. The results show that:

(1) Fuel particles floating near the bed top have an effect on the combustion split between the bed and the freeboard, which ranges from 60/40 to 90/10 depending on the fuel particle distribution across the bed height under the specific conditions.
(2) Fuel particle sizes have a significant effect on the combustion rate of the fuel, which is controlled mainly by inside-particle heat transfer.
(3) Consumption of auxiliary oil can be avoided if the moisture content in the feeding sludge is reduced to 70%, wet basis.
(4) The bed performance is heavily affected by the variation in sludge moisture level during operation, although a long buffering period of around 20 min is observed for the response in bed temperature.
(5) The response time to variation in feeding rate is different for different parameters. The outlet \( H_2O \) level has the shortest time constant of around 6 min, the outlet \( O_2 \) level 10 min, while the freeboard and bed temperature have 28 and 34 min, respectively.
(6) Those different and generally long response times make control of the processes more delicate and difficult. An automatic control system is required.

Acknowledgements

The authors thank Yorkshire Water Services (UK) for their financial support for this project and also Dr. Changkook Ryu and Dr. Adela Khor for their provision of some of the information.

References

Baskakov, A.P., Berg, B.V., Ryzhkov, A.F., Filippovskij, N.F., 1978. Heat and Mass Transfer Processes in Fluidized Bed. In: Baskakov, A.P. (Ed.). Metallurgia Publishing House, Moskow.
Beér, J.M., Sarofim, A.F., Lee, Y.Y., 1981. No formation and reduction in fluidized-bed combustion of coal. J. Inst. Energ. 54 (418), 38-47.
Bigelow, C.A., Bowman, D.C., Cassel, D.K., 2004. Physical properties of three sand size classes amended with inorganic materials or sphagnum peat moss for putting green rootzones. Crop Sci. 44, 900-907.
Bittanto, S., Bolzem, P., Campi, M.C., De Marco, A., Poncia, G., Prandoni, W., 2000. A model of a bubbling fluidized bed combustor oriented to char Mass Estimation. IEEE Trans. Contr. Syst. Technol. 8 (2), 247-256.
Brem, G., Brouwers, J.J.H., 1991. Mathematical modelling of staged combustion in an AFBC. In: Proceedings of the 11th International Conference on fluidized Bed Combustion. ASME, pp. 449-458.
Davidson, J.F., Harrison, D., 1963. Fluidized Particles. Cambridge University Press, New York.
Davidson, J.F., Clift, R., Harrison, D., 1985. Fluidization, second ed. Academic Press, London.
De Souza-Santos, M.L., 1989. Comprehensive modelling and simulation of fluidised bed boilers and gasifiers. Fuel 68, 1507-1521.
Ergun, S., 1952. Fluid flow through packed columns. Chem. Eng. Progr. 48, 89-94.
Fyhr, C., Kemp, I.C., Wimmerstedt, R., 1999. Mathematical modelling of fluidised bed dryers with horizontal dispersion. Chem. Eng. Process. 38, 89-94.
Geldart, D., 1973. Types of gas fluidization. Powder Technol. 7, 285-292.

## Page 14

Geldart, D., 1978. Homogeneous fluidisation in fine powder using various gases and pressures. Powder Technol. 19, 133–136. Grace, J.R., Harrison, D., 1969. The behaviour of freely bubbling fluidization beds. Chem. Eng. Sci. 24, 497–508. Hailu, L., Plaka, F., Clift, R., Davidson, J.F., 1993. Measurement of gas flow through a two-dimensional bubble in a fluidised bed: particle processing. Chem. Eng. Res. Des. 71 (4), 382–389. Kato, K., Wen, C.Y., 1969. Bubble assemblage for fluidized bed catalytic reactors. Chem. Eng. Sci. 24, 1351–1369. Khiari, B., Marias, F., Zagrouba, F., Vaxelaire, J., 2006. Use of transient model to simulate fluidised bed incineration of sewage sludge. J. Hazard. Mater. B135, 200–209. Kim, J.Y., Choi, K.Y., 2001. Modelling of particle segregation phenomena in a gas phase fluidized bed olefin polymerization reactor. Chem. Eng. Sci. 56, 4069–4083. Korbee, R., van Ommen, J.R., Lensselink, J., Nijenhuis, J., Kiel, J.H.A., van den Bleek, C.M., 2003. Early agglomeration recognition system (EARS). In: Proceedings of FBC2003. 17th International Fluidized Bed Combustion Conference, 2003, Jacksonville, Florida, USA. Loeffler, G., Wartha, C., Winter, F., Hofbauer, H., 2002. Study on NO and N2O formation and destruction mechanisms in a laboratory-scale fluidised bed. Energ. Fuel. 16 (5), 1024–1032. Marmo, L., Rovero, G., Baldi, G., 1999. Modelling of catalytic gas–solid fluidised bed reactors. Catal. Today 52, 235–247. McCabe, W.E., Smith, J.C., Harriott, P., 2001. Unit Operations of Chemical Engineering. McGraw Hill, New York. Mori, S., Wen, C.Y., 1975. Estimation of bubble diameter in gaseous fluidized bed. AIChE J. 21 (1), 109–117. Ogada, T., Werther, J., 1996. Combustion characteristics of wet sludge in a fluidized bed. Fuel 75 (5), 617–626. Oymak, O., Selçuk, N., Önal, I., 1993. Testing of a mathematical model for the combustion of lignites in an AFBC. Fuel 72 (2), 261–266. Palchonok, G., 1998. Heat and mass transfer to a single particle in fluidized bed. PhD Thesis, CTH, Göteborg, Sweden. Pyle, D.L., Zaror, C.A., 1984. Heat transfer and kinetics in the low-temperature pyrolysis of solids. Chem. Eng. Sci. 39, 147–158. Rajan, R., Wen, C.Y., 1980. A comprehensive model for fluidized bed combustors. AIChE J. 26, 642–655.  

Ross, D.P., Yan, H., Zhong, Z., Zhang, D.K., 2005. A non-isothermal model of a bubbling fluidised-bed coal gasifier. Fuel 84, 1469–1481. Saenger, M., Hartge, E.- U., Werther, J., Ogada, T., Siagi, Z., 2001. Combustion of coffee husks. Renew. Energ. 23, 103–121. Scala, F., Slatino, P., 2002. Modelling fluidized bed combustion of high-volatile solid fuels. Chem. Eng. Sci. 57, 1175–1196. Scott, S.A., Davidson, J.F., Dennis, J.S., Hayhurst, A.N., 2007. The devolatilisation of particles of a complex fuel (dried sewage sludge) in a fluidised bed. Chem. Eng. Sci. 62, 584–598. Selçuk, N., Degirmenci, E., Gogebakan, Y., 2003. Modeling of a bubbling AFBC with volatiles release. Trans. ASME 125, 72–81, must be refereed during discussion for comparison. Toomey, R.D., Johnstone, H.F., 1952. Gaseous fluidization of solid particles. Chem. Eng. Progr. 48, 200. Werther, J., Ogada, T., 1999. Sewage sludge combustion. Progr. Energ. Combust. Sci. 25, 55–116. Witty, K., 2003. Investigation of fuel chemistry and bed properties in a fluidized bed black liquor steam reformer. Quarterly report for the period of 04-01-2003 to 30-06-2003, DOE Cooperative Agreement DE-FC26-02NT41490, University of Utah. Yang, Y.B., Goh, Y.R., Zakaria, R., Nasserzadeh, V., Swithenbank, J., 2002. Mathematical modelling of MSW incineration on a travelling bed. Waste Manage. 22, 369–380. Yang, Y.B., Ymauchi, H., Nasserzadeh, V., Swithenbank, J., 2003. Effects of fuel devolatilisation on the combustion of wood chips and incineration of simulated municipal solid wastes in a packed bed. Fuel 82, 2205–2221. Yang, Y.B., Sharifi, V.N., Swithenbank, J., 2005. Numerical simulation of the burning characteristics of thermally-thick biomass fuels in packed beds. Trans IChemE Part B, Process Saf. Environ. Protect. 83 (B6), 549–558. doi:10.1205/psep.04284. Yang, Y.B., Ryu, C., Sharifi, V., Swithenbank, J., 2006a. Effect of model and operating parameters on air gasification of char. Energ. Fuel 20, 1698–1708. doi:10.1021/ef060036y. Yang, Y.B., Goodfellow, J., Sharifi, V., Swithenbank, J., 2006b. Investigation of biomass combustion systems using CFD techniques: a parametric study of packed-bed burning characteristics. Progr. Comput. Fluid Dyn. 6 (4/5), 262–271.

