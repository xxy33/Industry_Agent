## Page 1

Numerical Study of Biomass Grate Boiler with Coupled Time-Dependent Fuel Bed Model and Computational Fluid Dynamics Based Freeboard Model

Anqi Zhou, Hongpeng Xu, Wenming Yang, Yaojie Tu, Mingchen Xu, Wenbin Yu, Siah Keng Boon, and Prabakaran Subbaiah

*Sembcorp—NUS Corporate Laboratory, 1 Engineering Drive 2, 117576, Singapore
†Department of Mechanical Engineering, National University of Singapore, 9 Engineering Drive 1, 117575, Singapore
§Sembcorp Industries Ltd., 30 Hill Street, #05-04, 179360, Singapore

ABSTRACT: In this paper, a coupled numerical model is developed to provide an advanced simulation for industrial scale grate boilers. The detailed process of biomass conversion in the grate bed is captured using the developed one-dimensional fuel bed model, taking into consideration the separately controlled residence time and primary air supply in different zones. The distributions of gas concentrations, temperature, and bed height along the grate bed are described by the transient simulation results, which are then coupled to the three-dimensional freeboard simulation model as boundary conditions. The results from the coupled model are compared with the on-site measurement data from a wood-chip grate boiler for steam generation, and good agreements are achieved. The in-furnace combustion processes for different quality fuels are evaluated using the model. The results show that higher quality fuel has a larger high temperature combustion zone together with a lower bottom ash temperature, which suggests a higher efficiency. Moreover, a comparison between the standard grate speed control scheme and the modified one shows that increasing the fuel residence time in the first zone has the potential for improving the boiler's combustion efficiency.

1. INTRODUCTION

Nowadays, conventional energy resources are facing great challenges including limited global reserves, growing extraction difficulty, and greenhouse gas emissions. As biomass is the most reliable renewable energy resource, the utilization of biomass is playing an increasingly important role in the global energy supply. In addition, biomass firing provides a good solution for waste treatment which creates economic value from waste such as forestry, industrial wastes, and municipal solid wastes (MSW).1

Grate-firing is one of the most common technologies for heat and power production from biomass.2 A grate boiler can fire a broad range of fuels with varying compositions and requires less preprocessing of the fuel. However, after years of practice, biomass grate-firing still faces technical challenges such as on-grate fuel conversion, mixing of fuel and air, fouling, and corrosion, as well as emission formation. Therefore, better understanding is the key to the optimization of the biomass grate boilers for efficiency improvement and emission control.

Many experimental and numerical studies have been carried out to investigate the combustion dynamics of biomass fuel at both lab and industrial scales. Experimental studies provide fundamental knowledge on the characteristics of biomass conversion. Researchers from Linnaeus University conducted several measuring campaigns for the burning of various biomass fuels in different grate boilers, and results showed that higher primary air flow may increase CO release and decrease NO release from the fuel bed.3-5 Research focuses for industrial scale boilers have also been extended to boiler modifications,6 heat exchange behaviors,7 and emission formation characterization for composite feedstock.8 Other researchers approximated the traveling fuel block by lab-scale fixed bed reactors and evaluated the effects of air supply, particle size, and varying moisture contents through controlled experiments.9,10 From these studies, it can be noticed that the scale of experiments can be limited by the cost and accessibility.

On the other hand, numerical simulation is both economically and temporally efficient compared to experimental investigations. For grate boilers, because of the difficulty in integrated modeling, a common approach is to divide the boiler into two different parts: the traveling bed and the freeboard.11 The evaluation of the homogeneous combustion in the freeboard is done with the assistance of commercially available computational fluid dynamics (CFD) software such as Fluent. The freeboard model has been well-explored and progressively improved by many researchers. Researchers have examined the effects of various simulation parameters including turbulence models, gas mixture absorption coefficient, and mixing rate on the simulation accuracy for freeboard gas reactions.12-14 Using a similar modeling approach, Yu compared the boiler combustion behavior under conventional air and oxygen-enriched air, and concluded that oxygen-enriched air provided a better environment for pollutant reduction and fuel burnout.15

Received: May 25, 2018
Revised: July 16, 2018
Published: August 6, 2018

## Page 2

The fuel conversion on a grate can be modeled in three ways, namely the empirical model, porous media model, and discrete element model (DEM). Among the three, the empirical model is more common in providing boundary conditions for industrial scale simulation, but the model is not flexible in studying the grate-related parameters. The difference between the porous media model and DEM is the way of treating the biomass particles, where the former one treats packed solids as continuous phase while the latter one considers the dynamics of individual particles.

The empirical model divides the grate into different zones, by assuming the conversion rate in each zone empirically; the gas and temperature profile in each zone is calculated based on equilibrium and heat mass exchange between each zone and the freeboard. Rajh et al. used such a model to provide the grate input condition for freeboard simulation to evaluate how radiation and buoyancy affect the freeboard modeling results. Scharler et al. employed a similar model based on previous experimental results on fuel-N release to investigate the NO\(_x\) emission of both pilot and industrial scale boilers with detailed chemical reaction mechanisms. The prediction resolution and accuracy of the empirical model improve with increasing number of divisions. However, the limitation of such a model is its reliance on experimental prediction of the conversion rate, and therefore the model is not sensitive to changes of boundary conditions.

The other method is modeling the moving bed through the transient two phase packed bed model. The two approaches for this model can be classified into the Euler–Euler method and the Euler–Lagrange method. In the Euler–Euler method, also called the porous media model, the gas and solids are both described as continuous phases. Thunnan et al. used the porous media model to compare the difference between countercurrent and concurrent biomass combustion and the influence of devolatilization and mixing rate in several studies. Kær employed the “walking column” approach to simulate a moving grate with a one-dimensional model. Furthermore, to account for the fuel mixing and shrinkage along the grate, researchers from Sheffield University incorporated a semiempirical solid shrinkage velocity in their FLIC codes based on continuum approach, and the model has been verified by different experiments. Other studies using transient bed models for optimizing fuel bed conversion includes those by Porterio et al., Martinez-Garcia and Nussbaumer, and Meng et al.

The Euler–Lagrange model treats the solids as discontinuous particles. Transport equations are formulated and solved for individual particles, and all particle conversions are summed to interact with the gases in the DEM model. Mahmoudi et al. developed XDEM to perform analysis on conversion process initiation and propagation, and analyzed spontaneous heating and ignition in a packed bed. Wissing et al. was able to reproduce the effect of particle size distribution and grate transport mechanism in a boiler with similar approach. However, in the same study where the total biomass residence time is 90 min, the time step for calculation goes down to 0.0002 s. As a result, the computational cost of the DEM model is too high to be economical for performing comprehensive parametric studies related to industrial scale boilers.

In this study, an industrial-scale wood-chip grate boiler with a steam generation rate of 40 tons/h is investigated. Therefore, the transient porous media modeling approach is chosen in order to balance the computational time and model flexibility. Furthermore, in grate boilers, the solid biomass fuel traveling down the grate is subjected to changing boundary conditions in each zone, and to the best of our knowledge, there is currently no fuel bed model addressing these details. Hence, this study focuses on developing a dynamic one-dimensional fuel bed model, and improving the model to take into account the real operating conditions on the boiler grate, including primary air distribution, changing grate speeds, and different radiation temperatures over the bed. The extended fuel bed model is then coupled with three-dimensional (3D) CFD-based freeboard simulation to provide a robust and advanced modeling for the industrial scale boiler. The combustion dynamics of three quality fuels are simulated and evaluated using the developed model. Also, numerical study is performed to investigate the effect of varied grate speed control compared with standard operating conditions.

More details of the boiler can be found in section 2. Section 3 includes an introduction of the methodologies used. Section 4 presents the results and discussions, followed by conclusions in section 5.

2. GRATE BOILER FURNACE UNDER INVESTIGATION AND IN SITU MEASUREMENTS

The grate boiler under investigation is a wood-chip boiler, designed to produce 40 tons of steam per hour. The biomass used for heat generation consists of construction and demolition waste wood collected locally in Singapore. The fuel transmitting grate is divided into five zones of equal length, but the grate speed and the primary air (PA) flow rate are different in each zone to achieve adaptation for different fuels. The PA is supplied into air distribution compartments beneath the grate, and the varying of air flow in each zone is achieved by adjusting individual valves. There are also two rows of high speed secondary air (SA) supply nozzles on the two side walls of the furnace, respectively. The secondary air located directly above the gas mixing chamber assists the complete burnout of combustible gases. For the monitoring of the in-boiler combustion, there are three temperature measurement positions in the combustion chamber, as shown in Figure 1. In addition, the \(O_2\) and \(CO_2\) concentrations in the flue gas

## Page 3

after complete combustion are measured at the flue gas exhaust. The volume fractions of these species are analyzed and obtained by nondispersive infrared sensors (NDIR). The primary pollutant emissions from the flue gas, including CO, NO<sub>x</sub>, SO<sub>2</sub>, and particulate matter (PM), are also monitored at the exhaust.

3. MODELING METHODOLOGY

As mentioned in section 1, the modeling of the boiler is divided into two sections modeled with different methods boundary condition for the next iteration of fuel bed simulation. The coupling is complete when the change of the radiation temperature from the freeboard simulation is less than 1.5% between two consecutive iterations.32

3.1. Porous Media Model for Combustion in Packed Bed. The fuel bed is modeled as porous media, where the reactions accompanied by the heat and mass exchange between the gas and solids occur. The model is composed of a set of transient one-dimensional governing partial differential equations described as follows.

3.1.1. Governing Equations for Gas Phase. The gas mixture continuity equation, where \( S_{sg} \) is the source term describing the mass transfer between solid and gas phases, is

\[
\frac{\partial (\rho_g \epsilon)}{\partial t} + \frac{\partial (\rho_g \epsilon u_g)}{\partial y} = S_{sg}
\]

(1)

Gas flowing through a porous media experiences resistance, resulting in a pressure drop. In addition, the viscous and frictional effects at the gas–solid interface cause momentum loss \( F \) in the flow,33 so the momentum equation is written as

\[
\frac{\partial (\rho_g \epsilon u_g)}{\partial t} + \frac{\partial (\rho_g \epsilon u_g u_g)}{\partial y} = -\frac{\partial p}{\partial y} + F
\]

(2)

\[
F = -\left(\frac{\mu_g}{\alpha} u_g + \frac{3.5}{\gamma d_p} \frac{1 - \epsilon}{\epsilon^3} |u_g| u_g\right)
\]

(3)

where \( \alpha \) is the permeability coefficient and is related to the gas volume fraction \( \epsilon \).

\[
\alpha = \frac{d_p^2}{150 \gamma \mu^2} \frac{\epsilon^3}{(1 - \epsilon)^2}
\]

(4)

The concentration of each gas species with mass fraction \( X_i \) is determined by a conservation equation with the following form:

\[
\frac{\partial (\rho_g \epsilon X_i)}{\partial t} + \frac{\partial (\rho_g \epsilon u_g X_i)}{\partial y} = \frac{\partial}{\partial y} \left( D_{ig} + D_{gi} \right) \frac{\partial (\rho_g \epsilon X_i)}{\partial y} + S_{ig}
\]

(5)

where \( D_{gi} \) is the turbulent diffusion coefficient34.

Figure 2. Coupled freeboard and fuel bed model.

Figure 3. Iterative model coupling procedure and convergence.

## Page 4

Table 1. Homogeneous Reaction Rates

| no. | chemical formula | reaction rate | A | b | E |
|-----|------------------|---------------|----|----|----|
| 1   | \(C_1H_mO_n + \left(\frac{1}{2} + \frac{m}{4} - \frac{n}{2}\right)O_2 \rightarrow lCO + \frac{m}{2}H_2O\) | \(R_{CH_mO_n} = AT^{b_e(-E/RT)}C_{CH_mO_n}^{-0.1}C_{O_2}^{1.85}\) | \(1.35 \times 10^9\) | 0 | \(1.26 \times 10^8\) |
| 2   | \(CH_4 + 1.5O_2 \rightarrow CO + 2H_2O\) | \(R_{CH_4} = AT^{b_e(-E/RT)}C_{CH_4}^{0.7}C_{O_2}^{0.8}\) | \(5 \times 10^{11}\) | 0 | \(2 \times 10^8\) |
| 3   | \(CO + 0.5O_2 \rightarrow CO_2\) | \(R_{CO} = AT^{b_e(-E/RT)}C_{CO}C_{O_2}^{0.25}\) | \(2.24 \times 10^{12}\) | 0 | \(1.7 \times 10^8\) |
| 4   | \(H_2 + 0.5O_2 \rightarrow H_2O\) | \(R_{H_2} = AT^{b_e(-E/RT)}C_{H_2}C_{O_2}\) | \(9.87 \times 10^8\) | 0 | \(3.1 \times 10^7\) |

Figure 4. Traveling columns for changing boundary conditions on grate.

Figure 5. Mesh of 3D model of gas combustion zone: (a) XY-plane; (b) YZ-plane front wall.

\[
D_{g,t} = \begin{cases} 
0, & \text{Re} < 1 \\
0.5d_p l u_g l, & \text{Re} > 5 
\end{cases}
\]

(6)

The energy conservation equation of gas phase in porous media is

\[
\frac{\partial(\rho_g \epsilon h_g)}{\partial t} + \frac{\partial(\rho_g \epsilon u_g h_g)}{\partial y} = \frac{\partial}{\partial y} \left( k_g + k_{g,t} \right) \frac{\partial T_g}{\partial y}
\]

(7)

where \(k_{g,t}\) represents the effect of turbulence on the heat conductivity of gas phase and has an expression similar to that of the turbulent diffusion coefficient.

\[
k_{g,t} = \begin{cases} 
0, & \text{Re} < 1 \\
0.5d_p l u_g l \rho_g c_{p,g}, & \text{Re} > 5 
\end{cases}
\]

(8)

The convective coefficient is determined by the following equation.

\[
h_{sg} = \frac{k_g}{d_p} (2 + 1.1Pr^{1/3}Re^{0.6})
\]

(9)

3.1.2. Governing Equations for Solid Phase. The continuity equation for solid phase is written as

\[
\frac{\partial(\rho_s(1 - \epsilon))}{\partial t} + \frac{\partial(\rho_s(1 - \epsilon)v_s)}{\partial y} = -S_{sg}
\]

(10)

For each solid species \(X_{i,s}\) namely, moisture, volatile matter, char, and ash

\[
\frac{\partial(\rho_s(1 - \epsilon)X_{i,s})}{\partial t} + \frac{\partial(\rho_s(1 - \epsilon)v_sX_{i,s})}{\partial y} = S_{i,s}
\]

(11)

The governing equation of energy is

\[
\frac{\partial(\rho_s(1 - \epsilon)h_s)}{\partial t} + \frac{\partial(\rho_s(1 - \epsilon)v_sh_s)}{\partial y} = \frac{\partial}{\partial y} \left( \lambda_s \frac{\partial T_s}{\partial y} \right) + Q_{rad}(x) + S_p h_{sg}(T_g - T_s) + Q_s
\]

(12)

In a grate boiler, the ignition of biomass on the grate is prompted by the radiation from the freeboard combustion. Saastamoinen has experimentally proved that the radiative heat flux from over-bed flame decayed exponentially from the surface down the height of the bed, and the bed local heat absorption is proportional to this flux. Therefore, the radiative source term \(Q_{rad}(y)\) is represented in eq 13, where the decay coefficient \(\beta\) is proportional to the specific surface area of the particle and \(T_{rad}\) is the equivalent flame radiation temperature. This source term modeling has been demonstrated to be effective in predicting the biomass ignition by radiative heating.

\[
Q_{rad}(y) = \beta \sigma (\epsilon_{rad} T_{rad}^4 - \epsilon_s T_s^4) e^{-\beta (H_0 - y)}
\]

(13)

The effective heat transfer coefficient, \(\lambda_{s}\) is expressed by eq 14, where the first term is the composite heat conductivity and the last term represents the radiative contribution. At high temperature, interparticle radiation plays an important role in promoting ignition from propagation in packed bed.

\[
\lambda_s = (1 - \epsilon) (X_s \lambda_c + X_m \lambda_m + X_{vm} \lambda_{vm}) + \frac{\epsilon}{1 - \epsilon} 4 \sigma \epsilon_s d_p T_s^3
\]

(14)

## Page 5

The last two source terms in eq 12 represent the convective heat transfer between gas and solids with a coefficient \(h_{sg}\) and total reaction heat source \(Q_s\) from heterogeneous reactions.

In addition, the term \(v_s\) in the solid phase transport equations is introduced to account for the volume change of the fuel due to heterogeneous reactions. For each heterogeneous reaction, a coefficient \(a_i\) is introduced to capture the contribution to shrinkage. For example, if \(a_1\) for evaporation is 1, the consumption of fuel bounded moisture results in the shrinkage of the packed bed. Based on this assumption, the downward velocity is expressed as

\[
v_s = a_1 \frac{R'_{\text{evp}}}{\rho_2 \omega_{2A}(1 - \varepsilon_A)} (1 - V_{B,A}) + a_2 \frac{R'_{\text{pyr}}}{\rho_3 \omega_{3B}(1 - \varepsilon_B)} \\
(1 - V_{C,B}) + a_3 \frac{R'_{\text{char}}}{\rho_4 \omega_{4C}(1 - \varepsilon_C)} (1 - V_{D,C})
\]

(15)

\(R'\) represents the reaction rate of each process per cross-sectional area. More detailed information on these variables can be found in Table 1 of ref 22.

3.1.3. Heterogeneous Reactions. Since biomass contains a significant amount of moisture that affects the ignition time and energy exhaustion, a precise drying model is important. The over-bed radiation, together with the dry primary air entering from the bottom grate, prompts the evaporation process. Hence, the drying rate is

\[
R_{\text{evp}} = 
\begin{cases} 
S_p h_m (X_{m,s} - X_{m,g}), & T_s < 373 \text{ K} \\
S_p (h_{sg} (T_g - T_s) + \varepsilon_s \sigma (T_{\text{env}}^4 - T_s^4)), & T_s > 373 \text{ K} 
\end{cases}
\]

(16)

Moreover, volatile matter is lumped into one artificial solid species \(\text{CH}_x\text{O}_y\) based on the proximate and ultimate analyses of the fuel, and a one-step reaction model is employed to describe the pyrolysis reaction. The products from pyrolysis are determined by the stoichiometric balance and endothermic nature of the reaction. The reaction rate is represented by the Arrhenius equation, eq 18, and the kinematic parameters are selected from the literature according to the properties of the wood chip.

\[
\text{CH}_x\text{O}_y \rightarrow \beta_1 \text{CH}_4 + \beta_2 \text{CO} + \beta_3 \text{CO}_2 + \beta_4 \text{C}_7\text{H}_{m} \text{O}_n + \beta_5 \text{H}_2 \\
+ \beta_6 \text{H}_2\text{O}
\]

(17)

\[
R_{\text{pyr}} = A_{\text{pyr}} \exp(-E/(RT)) m_{\text{vm}}
\]

(18)

Char oxidation succeeds evaporation and pyrolysis. The char oxidizes fully or partially to produce a mixture of CO and \(\text{CO}_2\). The formation ratio of CO over \(\text{CO}_2\) is dependent on the local solid temperature.

\[
C + \varphi \text{O}_2 \rightarrow 2(1 - \varphi) \text{CO}_2 + (2\varphi - 1) \text{CO}
\]

(19)

\[
\varphi = \frac{0.5r_c + 1}{r_c + 1}
\]

(20)

\[
r_c = \frac{\text{CO}}{\text{CO}_2} = 33 \exp(-4700/T_s)
\]

(21)

The oxidation rate is given by the following equation:

\[
R_{\text{char}} = A_p \text{C}_{\text{O}_2}(1/k_r + 1/k_d)
\]

(22)

where \(k_r\) represents the kinetic reaction coefficient and \(k_d\) controls the oxygen diffusion to the surface of the char.

\[
k_r = 497 \exp(-8540/T_s)
\]

(23)

3.1.4. Homogeneous Reactions. The combustible products from devolatilization and CO from char partial oxidation mix with the air supply and go through oxidation reactions. The rates of the homogeneous reactions are limited by the mixing efficiency and the chemical reaction kinetics at the same time. The mixing rate is expressed in the form of the Ergun equation, taking into account the fluid viscosity and drag resistance.

\[
R_{\text{mix}} = C_{\text{mix}} \rho_g \left\{ \frac{D_g (1 - \varepsilon)^{2/3}}{d_p^2 \varepsilon} + 1.75 \frac{u_g (1 - \varepsilon)^{1/3}}{d_p \varepsilon} \right\} \\
\times \min \left\{ \frac{C_{\text{fuel}}}{\text{S}_{\text{fuel}}}, \frac{C_{\text{O}_2}}{\text{S}_{\text{O}_2}} \right\}
\]

(24)

The homogeneous reactions included are listed in Table 1. The gas reaction rates are obtained by comparing the mixing rate with the rate of chemical reaction, and taking the minimum between the two rates.

\[
R_i = \min (R_{\text{kinetic}}, R_{\text{mix}})
\]

(25)

3.2. Fixed Bed Representation of Fuel Blocks on Moving Grate. This transient one-dimensional model assumption is based on the fact that when the cross-sectional area of the fuel column is sufficiently small, the horizontal gradient of species and temperature is small compared to the vertical gradient. In this study, a mass corresponding to the fuel column transported per second is taken as the initial condition for performing one-dimensional bed model simulation. Various experiments and simulations have been done on fixed bed reactors based on this approximation to study the fuel conversion characteristics for steady state industrial facilities in the literature.

As demonstrated in Figure 4, to implement this model for an industrial scale boiler and simulate the real operating conditions, the following steps are performed: According to the collected data of grate operations, a different fuel transport speed \(u_i\) is used to approximate the fuel residence time in each zone of length \(L_i\) along the grate, as shown in eq 26. Accordingly, every \(t_i\) calculated corresponds to a location of division between two zones.

At each given time position \(t_p\), the boundary conditions for fuel bed model including the radiation temperature and air flow rate are varied accordingly.

\[
\Delta t_i = \frac{L_i}{u_i}
\]

(26)

In fixed bed combustions, the gas samples are extracted and analyzed from a fixed location on the reactor, which means the change of the bed height is overlooked. However, in the representation of boiler grate operation, such an approximation would induce errors in the gas species distribution such as the early oxidation of combustible gases. Therefore, in this study, the property of the released gas is always taken at the vicinity of the bed top instead of fixed-height sampling to be used as freeboard simulation input.

3.3. Model for Freeboard Combustion. The gas mixture produced from the fuel bed enters the freeboard and reacts

## Page 6

Table 2. Properties of the Fuel Samples

| no. | HHV (db) (MJ/kg) | moisture (wt %) | volatile (wt %) | char (wt %) | ash (wt %) | quality | C (wt %) | H (wt %) | O (wt %) | N (wt %) | S (wt %) |
|-----|------------------|------------------|------------------|-------------|-------------|--------|-----------|-----------|-----------|-----------|-----------|
| 1   | 18.47            | 21.89            | 55.00            | 17.97       | 5.14        | high   | 44.49      | 5.25       | 42.4      | 1.28       | 0.29      |
| 2   | 17.43            | 25.30            | 48.27            | 18.00       | 8.43        | high   | 46.75      | 6.08       | 34.2      | 1.64       | 0.24      |
| 3   | 15.51            | 25.91            | 44.68            | 15.41       | 14          | medium | 37.78      | 4.76       | 36.84     | 1.72       | 0.74      |
| 4   | 13.58            | 26.10            | 47.44            | 11.99       | 14.47       | medium | 33.32      | 4.09       | 41.3      | 1.39       | 0.72      |
| 5   | 7.79             | 20.40            | 33.00            | 7.90        | 38.70       | low    | 23.12      | 3.18       | 23.6      | 1.46       | 1.69      |

with the oxygen from the SA for a complete combustion. Reynolds-averaging Navier–Stokes forms of the gas conservation equations are solved in ANSYS Fluent for freeboard simulation. Fluent employs a finite volume discretization method, and the second-order upwind method is selected for the discretization of all the mixture conservation equations and species transport equations. The three-dimensional model of the furnace zone is first created in CAD (computer aided design) software in actual scale, and then meshed to 934 197 cells as shown in Figure 5. The mesh of the 3D freeboard is fixed, ignoring the change of the bed packing height.

The standard two-equation \( k-\epsilon \) model with standard wall functions is employed to account for the in-furnace turbulence flow dynamics. The P-1 radiation model is selected to predict the in-furnace radiative heat exchange. The absorption coefficient of the gaseous mixture is approximated by cell-based WSGGM (weighted sum of gray gases). The turbulence–chemistry interaction is modeled by the finite-rate/eddy-dissipation model (FR/ED), which evaluates the turbulent mixing and kinetic reaction dynamics at the same time. The gas mixture includes eight species with four reactions listed in Table 1.

4. RESULTS AND DISCUSSION

4.1. Fuel Bed Model for Fixed Bed Combustion. The model implemented in MFIX is first validated with the experiment done in a lab-scale fixed bed reactor. The biomass sample is 2 kg, piled to an initial height of 480 mm with a bulk density of 133 kg/m\(^3\). The air supply from the bottom is 0.13 kg/m\(^2\) s. The analysis of the fuel can be found in ref 38, and the average particle size is 12 mm.

The comparison of the height change of the fuel bed is exhibited in Figure 6b. Figure 6a shows the simulation results of CO, CO\(_2\), and O\(_2\) volume fractions compared with experimental measurements. As can be seen from the plot, the trends of all three species and the bed shrinkage agree well with the experiment.

Figure 6. Validation against fixed bed reactor experiment: (a) profile of simulated gas compositions against experimental measurements; (b) profile of simulated bed height change against experimental measurements.

Figure 7. Radiation temperature change during iterative calculations (sample 1).

## Page 7

According to the two graphs, a complete fuel conversion process can be divided into three stages: bed ignition, steady-state combustion, and final char burning. The first stage is the ignition of the fuel, marked by a slow decrease in the bed height. Heat from radiation heats up the solid fuel, and moisture evaporates from the solids at the same time. When the downward speed of the fuel increases gradually, the \(O_2\) level begins to fall from 21 to 0% as the flame front passes through the gas sampling location. Meanwhile, when \(CO_2\) rises from 0 to 19% with a steep increase in CO concentration, the fuel is considered to be ignited and enters a steady combustion stage.

It can also be noticed that the bed height decreases steadily with a nearly constant gradient during the steady state combustion. The local gas concentration remains at a stable level for a relatively long period of time. When the steady burning period reaches its end around \(t = 1000 \, \text{s}\), a peak of CO and a fall in \(CO_2\) level are observed. Consistent with the observations made in earlier research, this corresponds to the sudden increase of the devolatilization rate at the end of steady state conversion. Moreover, the peak of CO toward the end is from the final burnout of the char.

4.2. Modeling of Industrial Wood-Chip Boiler Combustion for Different Quality Fuels. The validated fuel bed model is then extended to represent the changing boundary conditions based on the assumption presented in section 3.2. To validate the coupled model, five samples of fuel

Figure 8. Results from fuel bed model for sample 1: (a) bed top gas species distribution; (b) mass flux and temperature profile.

Figure 9. In-bed temperature distribution and fuel bed shrinkage during on-grate conversion: (a) high quality fuel (sample 1); (b) medium quality fuel (sample 3); (c) low quality fuel (sample 5). (d) Over-bed radiation temperature for three quality fuels.

## Page 8

are selected. The properties of the fuel samples are listed in Table 2. The bulk densities of the fuels are around 300 kg/m³. The radiation temperature change during iterative coupling calculation for sample 1 is presented in Figure 7. A constant

## Page 9

radiation temperature of 950 K was assumed to start the first iteration of fuel bed simulation, and it can be seen that the convergence criterion given in Figure 3 is met within four iterations. After successful model coupling for each fuel, the simulated results are then compared with the on-site measurement data.

4.2.1. Biomass Conversion Process on Grate. The fuel bed model is able to predict the species distribution, gas mass flux, and temperature along the grate, and the results are presented in Figure 8. The varied air supply and residence time in each zone facilitate an advanced gas distribution for this specific furnace configuration. In the first zone, where fuel goes through heating and evaporation primarily, a low air flow rate limits the air cooling effect, which is favorable to achieving a successful fuel ignition. The increases in \( \text{H}_2\text{O} \), \( \text{CO} \), and \( \text{CO}_2 \) indicate that the volatile matter also starts to decompose in the first zone. However, the release of \( \text{H}_2\text{O} \) does not complete within zone 1 as a result of the relatively short residence time in this zone. After the gradual increase, the release of gases enters a steady stage. This stage is dominated by pyrolysis and char oxidation, requiring a generous supply of air for combustion, as well as heat and mass removal from the packed bed. Referring to the constant bed height decrease shown in Figure 9a, this period is the steady and consistent combustion. The steady combustion takes place in zone 2 and zone 3, and corresponds to a maximum on-grate degassing flux. Moreover, toward the end of zone 3, the release of \( \text{CO}_2 \) and other combustible gases reaches a peak, followed by a sudden drop. The peak is from the intensive pyrolysis of the left volatile matter. In addition, the outgoing gas temperature also increases sharply right after the final devolatilization. The heat generated from char oxidation is no longer actively removed after the completion of the two endothermic reactions, and consequently contributes to a temperature escalation. Another noticeable phenomenon is the small peak of \( \text{CO} \) and \( \text{CO}_2 \) in the last two zones. This peak is due to final char oxidation. The air-rich condition in the last two zones prompts the final conversion of the left combustibles and unburnt carbon. In addition, the final zone is dominated by air cooling of the ash before quenching to minimize the unaccountable ash loss. Although the air supply amount is low in this zone, the cooling is achieved by a prolonged residence time of the ash.

Furthermore, comparing the temperature distribution with height change for different quality fuels shown in Figure 9, high quality fuel is witnessed to have a longer steady state conversion reaction that only completes toward the very end of the third zone. The over-bed radiation temperature distribution for each fuel is included in Figure 9d. Moreover, for higher quality fuel with lower ash content, the cooling result is better in the last zone. The final ash temperature of high quality fuel with 5% ash content can be cooled to below 500 K according to Figure 9a. For low quality fuel, the ash is inhibiting the cooling of the biomass residue on the grate.

4.2.2. Validation with Online Monitoring Results. The results shown in previous sections are used as inputs for the freeboard simulation and model validation. The validation results are presented in Figure 10. The average of the measured data on the day of fuel sampling is used as the reference, and the error bar indicates the upper and lower bounds of daily fluctuations. The simulated temperature results at the three locations shown in Figure 1 match quite well with the measurements for different quality fuels. Therefore, the coupled model is capable of predicting the combined on-grate and in-furnace combustion for a wide range of fuel qualities.

4.2.3. Combustion and Flow Dynamics in the Furnace. The freeboard simulation gives more comprehensive results that explain the in-furnace combustion and flow behaviors. The middle plane temperature distribution for three quality fuels are presented in Figure 11. The combustion characteristics for different quality fuels are similar. The combustion behavior can be demonstrated by the \( \text{O}_2 \) and \( \text{CO} \) mass fraction distributions on the middle plane for high quality fuel shown in Figure 12, and Figure 13 shows the flow path lines. Large amounts of \( \text{CO} \)

## Page 10

and other combustible gases released from the bed in the second and third grate zones create an \(O_2\) deficit zone. Furthermore, the CO in the fourth zone from final char burnout is combusted when it mixes with the \(O_2\) from the last two grate sections. There is also a concentrated combustion zone around the planes of SA injection, which is a result of the mixing of the impinging air with the combustible gases from zone 2 and zone 3.

However, like on-grate conversion, high quality fuel has an extended combustion zone to the second radiation path, passing through the third temperature measuring location with a higher maximum temperature on the middle plane. Moreover, the detached flame after the concentrated combustion is due to the impinging cold SA, and it is more obvious for lower quality fuels.

In addition, from the flow path shown in Figure 13, it can be seen that there is a zone of recirculation going downward from the SA plane. This recirculation contributes to the larger high temperature zone near the front wall because of enhanced reactions. On the one hand, this high temperature is beneficial to radiative heating and drying of the incoming wood chips. On the other hand, such a phenomenon may also intensify the slagging problem in this region. The second zone of recirculation is close to the rear wall. The recirculation in the postsecondary air zone increases the residence time of the combustibles and ensures a complete combustion. Moreover, the maximum velocity magnitude is higher near the rear wall, which is from the large mass flux in grate zones 2 and 3.

4.2.4. Combustion with Different Residence Times in Traveling Bed. From the standard design, the fuel residence time in the first zone is very short, and is not sufficient for fuel drying. Therefore, the newly proposed scheme aims to investigate the effect of increased residence time in the first zone with unchanged total residence time. The simulation results for medium quality fuel sample 3 are shown in Figure 14. Figure 14a,b includes the properties of the released gas from the fuel bed: the dashed line and the solid line represent the results from the modified case and the standard case, respectively. It can be seen that the modified grate control scheme causes earlier gas release with early completion. For the same total residence time, the fuel residence in zone 1 is increased by 2.7 times, and the peak of \(H_2O\) is shifted from the third zone to the first. This change means that increasing the residence time of biomass in zone 1 prompts the moisture evaporation. Additionally, the bottom ash temperature is reduced by 20 K as a result of early char burnout conclusion after modification.

These gas properties affect freeboard combustion consequently. Comparing Figures 14d and 11b, the modified case has a larger combustion zone. By evaluating the temperature

## Page 11

distribution above zone 1 and comparing with species distribution, it is obvious that the early gaseous fuel release results in late combustion in the radiation shaft instead of consumption in the bottom mixing zone. In addition, both the average furnace temperature and the furnace outlet temperature increase by 10 K. Increased furnace temperature suggests enhanced radiative heat exchange, while increased furnace outlet temperature indicates better heat exchange efficiency in the convective path. Therefore, without alteration of the furnace design, a modified grate speed control scheme would improve the current boiler behavior in several aspects.

5. CONCLUSIONS
In this research, the transient one-dimensional model describing the heat and mass transfer during biomass combustion was developed, corrected with bed shrinkage velocity. This validated fuel bed model was then successfully extended for modeling of biomass combustion subject to changing primary air supply, over-bed radiation, and grate transport speed, traveling along the grate. According to the simulation results, in the industrial-scale counterflow grate boiler with five zones, biomass devolatilization process dominated in zone 2 and zone 3. Moreover, the final burnout in the fourth zone caused a steep temperature increase. After complete degassing, the final ash cooling was achieved through long residence time in the last zone. Furthermore, the completion of steady state combustion process and ash cooling efficiency were affected by the ash content of the fuel. Particularly, high quality fuel had a prolonged biomass incineration on the grate with a lower final ash temperature. The coupled fuel bed and freeboard model was successfully established to facilitate advanced modeling of industrial-scale grate boilers. While the freeboard model provided radiation information for fuel bed simulation, the fuel bed model results acted as boundary conditions for freeboard simulation in return. The predicted temperature from the model were compared with the real-time measurements in the furnace. The model was successful in predicting the combustion dynamic of different quality fuels. The in-furnace dynamics were evaluated based on the simulation results, and provided a foundation for boiler improvement in future studies.

In addition, the practical significance of separately controlled primary air supply and grate speed was demonstrated by the model through comparing combustions of the same fuel with different grate control schemes. The comparison showed that longer residence time in the first zone prompted early combustion completion with lower bottom ash temperature, and further increased the freeboard combustion temperature for better heat exchange behavior. All of the above-mentioned phenomena suggested better overall efficiency. Therefore, this developed model is capable of investigating the optimum grate operation conditions for a specific boiler design in application.

AUTHOR INFORMATION
Corresponding Author
*E-mail: mpeywm@nus.edu.sg.
ORCID
Hongpeng Xu: 0000-0002-0290-9758
Yaojie Tu: 0000-0002-0591-7411
Author Contributions
A.Z. and H.X.: These authors contributed equally to this work.

Notes
The authors declare no competing financial interest.

ACKNOWLEDGMENTS
The National Research Foundation Singapore, Sembcorp Industries Ltd., and National University of Singapore under the Sembcorp-NUS Corporate Laboratory support the research. Dr. Zheng Zhimin, Mr. Cai Yongti, and the staff from Sembcorp are gratefully acknowledged for their kind assistance in collecting the experimental data.

NOMENCLATURE
\(A = \text{pre-exponential factor}\) 
\(A_p = \text{internal surface area, m}^2/\text{m}^3\) 
\(C = \text{mass concentration, kg/m}^3\) 
\(C_{\text{mix}} = \text{mixing-rate constant}\) 
\(c_p = \text{specific heat capacity at constant pressure, J/(kg·K)}\) 
\(D = \text{diffusion coefficient, m}^2/\text{s}\) 
\(d_p = \text{particle diameter, m}\) 
\(E = \text{activation energy, J/kmol}\) 
\(h = \text{enthalpy, J/kg}\) 
\(H = \text{height, m}\) 
\(h_m = \text{mass transfer coefficient between solid surface and gas, m/s}\) 
\(h_{\text{sg}} = \text{convective heat transfer coefficient, W/(m}^2\text{K)}\) 
\(k = \text{heat conductivity, W/(m·K)}\) 
\(m_{\text{vm}} = \text{remaining mass of volatile matter}\) 
\(p = \text{gas pressure, Pa}\) 
\(Q = \text{heat of reaction, J/kg}\) 
\(R = \text{ideal gas constant, J/(mol·K); reaction rate, unit dependent on reaction}\) 
\(r_c = \text{CO to CO}_2 \text{ ratio}\) 
\(S_i = \text{mass source term, kg/(m}^3\text{s)}\) 
\(S_p = \text{surface area of particle, m}^2\) 
\(T = \text{temperature, K}\) 
\(u_g = \text{superficial gas velocity, m/s}\) 
\(X = \text{mass fraction}\)

Greek Symbols
\(e_s, e_{\text{rad}} = \text{emissivity}\) 
\(e = \text{volume fraction}\) 
\(\mu = \text{dynamic viscosity, kg/(m·s)}\) 
\(\rho = \text{density, kg/m}^3\) 
\(\sigma = \text{Stefan–Boltzmann constant, W/(m}^2\text{K}^4)\) 
\(\phi = \text{shape factor}\)

Subscripts
\(0 = \text{initial}\) 
\(c = \text{char}\) 
\(\text{char} = \text{char oxidation}\) 
\(\text{db} = \text{dry basis}\) 
\(\text{evp} = \text{evaporation}\) 
\(\text{env} = \text{environment}\) 
\(g = \text{gas}\) 
\(i = \text{ith species}\) 
\(j = \text{jth reaction}\) 
\(m = \text{moisture}\) 
\(\text{mix} = \text{gas mixing}\) 
\(p = \text{particle}\) 
\(\text{pyr} = \text{pyrolysis}\) 
\(\text{rad} = \text{radiation}\) 
\(s = \text{solid}\) 
\(\text{vm} = \text{volatile matter}\) 
\(\text{wt} = \text{weight}\)

## Page 12

### References
(1) Demirbas, A. Potential Applications of Renewable Energy Sources, Biomass Combustion Problems in Boiler Power Systems and Combustion Related Environmental Issues. Prog. Energy Combust. Sci. 2005, 31 (2), 171–192.  
(2) Yin, C.; Rosendahl, L. A.; Kær, S. K. Grate-Firing of Biomass for Heat and Power Production. Prog. Energy Combust. Sci. 2008, 34 (6), 725–754.  
(3) Razmjo, N.; Sefidari, H.; Strand, M. Measurements of Temperature and Gas Composition within the Burning Bed of Wet Woody Residues in a 4 MW Moving Grate Boiler. Fuel Process. Technol. 2016, 152, 438–445.  
(4) Sefidari, H.; Razmjo, N.; Strand, M. An Experimental Study of Combustion and Emissions of Two Types of Woody Biomass in a 12-MW Reciprocating-Grate Boiler. Fuel 2014, 135, 120–129.  
(5) Razmjo, N.; Sefidari, H.; Strand, M. Characterization of Hot Gas in a 4 MW Reciprocating Grate Boiler. Fuel Process. Technol. 2014, 124, 21–27.  
(6) Ahn, J.; Jang, J. H. Combustion Characteristics of a 16 Step Grate-Firing Wood Pellet Boiler. Renewable Energy 2018, 129, 678–685.  
(7) Hofgren, H.; Sundén, B.; Wang, L.; Norman, T.; Mando, M. Measurements of Some Characteristics of Thermal Radiation in a 400-kW Grate-Fired Furnace Combusting Biomass. Heat Transfer Eng. 2017, 38 (5), 498–509.  
(8) Sippula, O.; Lamberg, H.; Leskinen, J.; Tissari, J.; Jokiniemi, J. Emissions and Ash Behavior in a 500 kW Pellet Boiler Operated with Various Blends of Woody Biomass and Peat. Fuel 2017, 202, 144–153.  
(9) Ryu, C.; Yang, Y.; Bin Khor, A.; Yates, N. E.; Sharifi, V. N.; Swithenbank, J. Effect of Fuel Properties on Biomass Combustion: Part I. Experiments - Fuel Type, Equivalence Ratio and Particle Size. Fuel 2006, 85 (7–8), 1039–1046.  
(10) Liang, L.; Sun, R.; Fei, J.; Wu, S.; Liu, X.; Dai, K.; Yao, N. Experimental Study on Effects of Moisture Content on Combustion Characteristics of Simulated Municipal Solid Wastes in a Fixed Bed. Bioresour. Technol. 2008, 99 (15), 7238–7246.  
(11) Yin, C. Refined Weighted Sum of Gray Gases Model for Air-Fuel Combustion and Its Impacts. Energy Fuels 2013, 27 (10), 6287–6294.  
(12) Yin, C.; Rosendahl, L.; Kaer, L.; Clausen, S.; Hvid, L.; Hille, T. Mathematical Modeling and Experimental Study of Biomass Combustion in a Thermal 108MW Grate-Fired Boiler. Energy Fuels 2008, 22, 1380–1390.  
(13) Rajh, B.; Yin, C.; Samec, N.; Hirberšek, M.; Zadravec, M. Advanced Modelling and Testing of a 13 MWthwaste Wood-Fired Grate Boiler with Recycled Flue Gas. Energy Convers. Manage. 2016, 125, 230–241.  
(14) Tu, Y.; Zhou, A.; Xu, M.; Yang, W.; Siah, K. B.; Subbaiah, P. NOXreduction in a 40 T/h Biomass Fired Grate Boiler Using Internal Flue Gas Recirculation Technology. Appl. Energy 2018, 220, 962–973.  
(15) Yu, Z.; Ma, X.; Liao, Y. Mathematical Modeling of Combustion in a Grate-Fired Boiler Burning Straw and Effect of Operating Conditions under Air- and Oxygen-Enriched Atmospheres. Renewable Energy 2010, 35 (5), 895–903.  
(16) Scharler, R.; Widmann, E.; Obernberger, I. CFD Modelling of NOx Formation in Biomass Grate Furnaces with Detailed Chemistry. Presented at the 6th International Conference "Science in Thermal and Chemical Biomass Conversion", Victoria, Vancouver Island, BC, Canada, Aug 30–Sept 2, 2004.  
(17) Chaney, J.; Liu, H.; Li, J. An Overview of CFD Modelling of Small-Scale Fixed-Bed Biomass Pellet Boilers with Preliminary Results from a Simplified Approach. Energy Convers. Manage. 2012, 63, 149–156.  
(18) Johansson, R.; Thunman, H.; Leckner, B. Sensitivity Analysis of a Fixed Bed Combustion Model. Energy Fuels 2007, 21 (3), 1493–1503.  

(19) Thunman, H.; Leckner, B. Co-Current and Counter-Current Fixed Bed Combustion of Biofuel—a Comparison. Fuel 2003, 82 (3), 275–283.  
(20) Kær, S. K. Numerical Modelling of a Straw-Fired Grate Boiler. Fuel 2004, 83 (9), 1183–1190.  
(21) Yang, Y. B.; Goh, Y. R.; Zakaria, R.; Nasserzadeh, V.; Swithenbank, J. Mathematical Modelling of MSW Incineration on a Travelling Bed. Waste Manage. 2002, 22 (4), 369–380.  
(22) Goh, Y. R.; Yang, Y. B.; Zakaria, R.; Siddall, R. G.; Nasserzadeh, V.; Swithenbank, J. Development of an Incinerator Bed Model for Municipal Solid Waste Incineration. Combust. Sci. Technol. 2001, 162 (1–6), 37–58.  
(23) Zhang, X.; Chen, Q.; Bradford, R.; Sharifi, V.; Swithenbank, J. Experimental Investigation and Mathematical Modelling of Wood Combustion in a Moving Grate Boiler. Fuel Process. Technol. 2010, 91 (11), 1491–1499.  
(24) Porteiro, J.; Patiño, D.; Moran, J.; Granada, E. Study of a Fixed-Bed Biomass Combustor: Influential Parameters on Ignition Front Propagation Using Parametric Analysis. Energy Fuels 2010, 24 (7), 3890–3897.  
(25) Martinez-Garcia, J.; Nussbaumer, T. A One-Dimensional Transient Solid Fuel Conversion Model for Grate Combustion Optimization. Combust. Sci. Technol. 2015, 187 (8), 1208–1228.  
(26) Meng, X.; Sun, R.; Ismail, T. M.; El-Salam, M. A.; Zhou, W.; Zhang, R.; Ren, X. Assessment of Primary Air on Corn Straw in a Fixed Bed Combustion Using Eulerian-Eulerian Approach. Energy 2018, 151, 501–519.  
(27) Mahmoudi, A. H.; Hoffmann, F.; Peters, B. Application of XDEM as a Novel Approach to Predict Drying of a Packed Bed. Int. J. Therm. Sci. 2014, 75, 65–75.  
(28) Mahmoudi, A. H.; Markovic, M.; Peters, B.; Brem, G. An Experimental and Numerical Study of Wood Combustion in a Fixed Bed Using Euler-Lagrange Approach (XDEM). Fuel 2015, 150, 573–582.  
(29) Mahmoudi, A. H.; Besseron, X.; Hoffmann, F.; Markovic, M.; Peters, B. Modeling of the Biomass Combustion on a Forward Acting Grate Using XDEM. Chem. Eng. Sci. 2016, 142, 32.  
(30) Wissing, F.; Wirtz, S.; Scherer, V. Simulating Municipal Solid Waste Incineration with a DEM/CFD Method – Influences of Waste Properties, Grate and Furnace Design. Fuel 2017, 206, 638–656.  
(31) Syamal, M.; Rogers, W.; O'Brien, T. J. MFIX Documentation Theory Guide; DOE/METC-94/1004; U.S. Department of Energy: 1993.  
(32) Yang, Y. B.; Ryu, C.; Goodfellow, J.; Sharifi, V. N.; Swithenbank, J. Modelling Waste Combustion in Grate Furnaces. Process Saf. Environ. Prot. 2004, 82 (3), 208–222.  
(33) Vafai, K.; Sozen, M. Analysis of

## Page 13

(40) Khodaei, H.; Al-Abdeli, Y. M.; Guzzomi, F.; Yeoh, G. H. An Overview of Processes and Considerations in the Modelling of Fixed-Bed Biomass Combustion. Energy 2015, 88, 946–972.  
(41) Van Der Lans, R. P.; Pedersen, L. T.; Jensen, A.; Glarborg, P.; Dam-Johansen, K. Modelling and Experiments of Straw Combustion in a Grate Furnace. Biomass Bioenergy 2000, 19 (3), 199–208.  
(42) Sun, R.; Ismail, T. M.; Ren, X.; Abd El-Salam, M. Numerical and Experimental Studies on Effects of Moisture Content on Combustion Characteristics of Simulated Municipal Solid Wastes in a Fixed Bed. Waste Manage. 2015, 39, 166–178.  
(43) Kær, S. K. Straw Combustion on Slow-Moving Grates - A Comparison of Model Predictions with Experimental Data. Biomass Bioenergy 2005, 28 (3), 307–320.  
(44) Brunner, T.; Biedermann, F.; Kanzian, W.; Evic, N.; Obernberger, I. Advanced Biomass Fuel Characterization Based on Tests with a Specially Designed Lab-Scale Reactor. Energy Fuels 2013, 27 (10), 5691–5698.  
(45) ANSYS Fluent Theory Guide; Ansys: 2013; pp 724–746.

