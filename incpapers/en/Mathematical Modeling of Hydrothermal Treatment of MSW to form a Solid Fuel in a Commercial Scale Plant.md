## Page 1

10<sup>th</sup> International Conference on Applied Energy (ICAE2018), 22-25 August 2018, Hong Kong, China

Mathematical Modeling of Hydrothermal Treatment of MSW to form a Solid Fuel in a Commercial Scale Plant

Tamer M. Ismail<sup>a*</sup>, Kunio Yoshikawa<sup>b*</sup>, Hisham Sherif<sup>c</sup> and M. Abd El-Salam<sup>d</sup>

<sup>a</sup>Mechanical Engineering Department, Suez Canal University, Ismailia, Egypt
<sup>b</sup>School of Environment and Society, Tokyo Institute of Technology G5-8, 4259 Nagatsuta, Midori-Ku, Yokohama 226-8502, Japan
<sup>c</sup>Chemical Engineering Department, Minya University, Minya, Egypt
<sup>d</sup>Department of Basic Science, Cairo University, Giza, Egypt

Abstract

A numerical model is developed to describe the hydrothermal decomposition of MSW in pilot scale facilities. The modeling process involves the use of high-pressure steam to directly heat MSW to temperature and pressure at which decomposition reactions decompose organic matter into solid coal with properties suitable for commercial gasifiers. The model used in the present work namely, the COMMENT code. In order to deal fully with the transient behavior of the inherent batch process, the transient model is developed. The model allows the calculation of important process temperature, pressure, gas flow and composition based on time. The model has been used to determine the possible operational scenarios of the proposed pilot scale test, and these results are given. Based on the calculated results, the numerical predictions of the model are compared to experimental profiles obtained in the base case of hydrothermal treatment of pilot scale. These comparisons show very good agreement.

© 2019 The Authors. Published by Elsevier Ltd.
This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by-nc-nd/4.0/)
Peer-review under responsibility of the scientific committee of ICAE2018 – The 10th International Conference on Applied Energy.

Keywords: MSW, hydrothermal treatment, mathematical model, kinetic reaction, high-pressure steam;

1. Introduction

The increasing demand for energy and the rapid consumption of fossil fuels, which are not concentrated as fuel and as a manufacturing material, and the consequences of climate change, water pollution, make it necessary not only to find renewable energy but also to make more sustainable manufacturing methods.

* Corresponding authors: E-mail addresses: yoshikawa.k.aa@m.titech.ac.jp (Kunio Yoshikawa); temoil@aucegypt.edu, tamer.ismail@eng.suez.edu.eg (Tamer M. Ismail).

## Page 2

Many thermochemical processes can be used to convert MSW into energy (combustion, pyrolysis, gasification, biochemistry, activation processes, etc.). These methods usually require specific feedstock conditions (e.g., low water content, high carbon density or low ash content) or may be expensive and/or involve the use of harmful and/or unsustainable chemicals (usually from fossil fuels). In such cases, the sustainability of the process may be questioned even if it involves the use of MSW [1].

| Nomenclature |    |
|--------------|------|
| \(\alpha_S\)    | Stoichiometric coefficient for solid product from MSW decomposition |
| \(\alpha_S\)    | Stoichiometric coefficient for water from MSW decomposition |
| \(\alpha_G\)    | Stoichiometric coefficient for non-condensable gas |
| \(\Delta H_N(T)\) | Heat of reaction for MSW decomposition at temperature \(T\) |
| \(\Delta H_W(T)\) | Heat of reaction for steam condensation at temperature \(T\) |
| \(\beta\)    | Constant in condensation rate expression |
| \(\gamma\)    | Specific gravity of gas relative to air at same conditions |
| \(\Omega\)    | Constant in inter-vessel gas flow rate expression |

Since a large number of MSW problems can be solved by treating MSW, a treated MSW with a similar combustion characteristic to coal can be used as a solid fuel supply for industry. Another possibility of utilizing this treated MSW is the application of traditional gasification technologies to the production of synthetic fuels and power, as well as to the gasification of organic matter in MSW.

The economic incentive to consider using MSW as raw material for gasification rather than for coal comes from the fact that due to the operating costs of developing landfills, a disposal fee can be charged for the safe disposal of MSW. Tipping or tipping costs range from $25 to $100 a ton. This is in contrast to the $20 per ton coal cost and represents a source of revenue, which offsets the extra processing costs of using MSW as the feedstock [2].

One means of completing the required transformation of the original MSW into a similar material like coal is hydrothermal treatment. Hydrothermal treatment (HTT) defines the use of a combination of water and heat to convert waste into usable products. It is well known that German chemist Robert Benn was born in 1839 to use this principle to grow barium carbonate and strontium carbonate crystals in aqueous solutions at temperatures above 200 °C and more than 100 bar.

These MSW treatments using hydrothermal principles have been developed, but only some of them are designed for solid fuel and are marketed for high pressure and high temperature requirements or the need for catalysts [3, 4]. The hydrothermal treatment method developed by Tokyo Institute of Technology is to convert high moisture content solid wastes into dried uniform pulverized coal-like solid fuel using low energy consumption, as shown in Fig. 1 [5-7]. The difference between developed hydrothermal treatment and other hydrothermal treatment mainly lies in its operating conditions. As shown in Fig. 2, compared with subcritical and supercritical hydrothermal processes, the developed processes are generally in lower temperature and pressure regions, thus making the system more buildable. Compared with the waste autoclave and the waste converter, the developed hydrothermal treatment adopts higher temperature and pressure but also has the advantage of waste decolhorination. This product is acceptable as a substitute for solid fuel.

![Fig. 1 Raw MSW conversion by employing the hydrothermal treatment](image1.png)  
![Fig. 2 Operational condition summary of various hydrothermal treatments](image2.png)

## Page 3

In this study, the principles and applications of this innovative Japanese municipal solid waste water heat treatment will be described numerically in order to produce alternative solid fuels. The system characteristics and experimental results, namely the physical form of the product, the heating value, the natural drying capacity and the effect of the heat treatment on the removal of organic chlorides in MSW, have been introduced in [8, 9]. In the present work, an adopted model for hydrothermal treatment of MSW is employed, using the COMMENT code, a homemade code using C# language, to assess the chemical and physical behavior within the reactor.

![Fig. 3 Schematic diagram of the hydrothermal treatment process](image)

2. Hydrothermal experimental test rig

As a first step in the study of steam heating options for preparing suitable coal from MSW, commercial-scale experiments were planned to be used. The planned pilot facility is shown in Fig. 3. Processing will be done in batch mode. The MSW was first loaded into the reactor container. The container will be sealed and steam will be introduced into the reactor. As the temperature rises, the pressure in the system increases. At some point, the pressure limit of the system will be reached. At this point, the steam injection will decrease and the gas and steam will begin to flow. After the proper reaction time, the steam injection will be terminated and the system pressure will be released by gradually opening the pressure port. During the reaction and discharge stages, water vapor will be generated from the system and passed through the downstream condenser. After the pressure drops, some water will also remain in the reactor and in the dropout vessel. Mainly carbon dioxide, are suitable for discharge into the atmosphere.

3. Numerical Model Equations

The establishment of 2D mathematical models to describe physical and chemical phenomena in the reactors is a complex task. This model relies on several assumptions that need to be discussed first. Then, the governing equation of the model is given. The main assumption, in the reactor, there are several species of coexistences. The main part of the total mass flow of the fluid flowing into the reactor is water. Due to the nature of the waste itself, the water contains organic compounds. And, after the steam is injected, there may be some oxygen and some reaction products (such as CO₂) in the mixture. Therefore, the prediction of thermodynamic properties of the mixture (enthalpy and density) should take into account the mutual influence of these substances and the effects of temperature and pressure.

A simplified thermal model, capable to simulate the transient behaviour of the HTT reactor has been developed. This analytical model is based on the lumped capacitance method, which reduces the thermal system to a number of discrete components. A numerical transient model is developed to be able to estimate the time history of the HTT reactor only. It is assumed that the initial charge of the MSW exists in the main reactor by assumed that air initially fills the void space in the reactor.

3.1. Mass Balance Equation

The material and energy balance is prepared for the energy balance of the HTT reactor and its walls. MSW is assumed to undergo a first-order reaction to produce solid products non-condensing gas and water. It is assumed that the gas consists of air, products of non-condensable gases from decomposition, and water vapor or steam. The only

## Page 4

liquid matter considered is water, and solids are MSW and hydrothermal decomposition reactions. Total decomposition reaction:  

\[
MSW \rightarrow \alpha_1 \text{Solid product} + \alpha_2 \text{Steam} + \alpha_3 \text{non} - \text{condensable gas} \quad (1)
\]

Here \(\alpha_i\) are the stoichiometric coefficients for the assumed overall reaction.  

Solid material MSW and solid product materials are produced or destroyed by hydrothermal reactions, resulting in two simple equilibria [10]:  

\[
\begin{align*}
\frac{dN}{dt} &= -r_N \tag{2} \\
\frac{ds}{dt} &= \alpha_S r_N \tag{3}
\end{align*}
\]

Where \(t\) is time, \(N\) is the mass of MSW, \(S\) is the mass of the solid product, and \(r_N\) is the hydrothermal reaction rate. The reaction rate is assumed to be first order and given by the simple Arrhenius' form [11]:  

\[
r_N = Ae^{-\frac{T_a}{T}}N \tag{4}
\]

Here \(A\) is the pre-exponential factor, \(T_a\), the activation temperature and \(T\) the temperature of the reactor. In the treatment of water and steam mass balance, the stage change is not explicitly treated as an equilibrium process, but as a rate process. The water balance in the reactor using the rate-based condensation/evaporation expression is as follows [12]:  

\[
\begin{align*}
\frac{dW}{dt} &= \alpha_w kN + r_w \tag{5} \\
r_w &= \beta(P_w - P(T)) \tag{6}
\end{align*}
\]

Where \(W\) is the mass of water in the reactor expressed in mole, \(r\) is the rate of steam condensation (the negative rate is that the water evaporates) \(\beta\) is the transport constant of condensation/evaporation, \(P_w\) is the partial pressure of steam in the reactor, \(P(T)\) is the vapor pressure coming from the temperature of the reactor. \(\beta\) is large enough for the simulation near equilibrium conditions consistent with the stability of the solution.  

In the current model structure, a simple temperature independent heat capacity is used as follows:  

\[
\Delta H_w = -44 + 0.041(T - 25) (kJ/mol) \tag{7}
\]

Here the temperature, \(T\), is expressed in Celsius. The convention of negative heats of reaction representing exothermic reactions is followed. The Correlation Water vapour pressure estimates used in modelling and the Latent heat of condensation of water is compared to data from the literature [13]. The overall gas balance in the reactor is:  

\[
\frac{dg_1}{dt} = f_s + \alpha_G r_N - f - r_w \tag{8}
\]

Here \(g\) is the molar number of gas in the reactor \(f_s\) is the flow rate of steam entering the reactor, and \(f\) is the flow rate of gas leaving the reactor after the finishing of holding time. However, it is most convenient to use the fact that flow from the reactor is driven by pressure. The relationship of the process, written as follows:  

\[
f = \Omega(P_1 - P_2) \tag{9}
\]

\(\Omega\) is a constant. The pressure of the reactor is obtained from the calculated molar number of gases, the law of ideal gas and the volume of voids. The void volume in the reactor is simply calculated as follows:  

\[
V = V_0 - \frac{w}{\rho_W} - \frac{N}{\rho_N} - \frac{s}{\rho_S} \tag{10}
\]

Here \(V_0\) is the reactor volume and \(\rho\)'s are the densities. The species balances for non-condensable product gas and steam are as follows:  

\[
\begin{align*}
\frac{dy_G}{dt} &= \frac{1}{g} \left[ -y_G \frac{dg}{dt} + \alpha_G r_N - b_G \right] \tag{11} \\
\frac{dy_W}{dt} &= \frac{1}{g} \left[ -y_W \frac{dg}{dt} + f_s - r_W - b_W \right] \tag{12}
\end{align*}
\]

Where \(y_W\) is the mole fraction of steam in the reactor, \(y_G\) is the mole fraction of non-condensable product gas, \(b_G\) is the molar flow rate of non-condensable product gas, \(b_W\) is the molar flow rate of steam leaving the reactor. The flow terms \(b_G\) and \(b_W\) are obtained from the total flow rate \(f\) and gas mole fraction in the reactor from which the flow is exiting.  

### 3.2. Energy Balance Equation  

When the energy balance equation is written to the system, it is assumed that the gas, solid and liquid phase have the same temperature in the reactor, and a single temperature represents the characteristics of the wall. Energy balance

## Page 5

for the reactor wall is simply given by the following equation;

\[
\frac{dT_W}{dt} = \frac{1}{mc} (Q - q)
\]  

(13)

Where \(T_W\) is the wall temperature of the reactor, \(m\) is the mass of the wall of the reactor, \(C\) is the heat capacity of the metal wall, \(Q\) is the heat transfer rate from the reactor wall to its interior, and \(q\) is the heat transfer rate from the reactor to the surrounding environment. This formula assumes that the heat capacity of the metal wall is constant. The heat transfer rate is derived from a simple total heat transfer coefficient and an appropriate area [14]

\[
Q = HA(T - T_W) \quad (14)
\]

\[
q = hA(T_W - T_\infty) \quad (15)
\]

Where \(H\) and \(h\) are heat transfer coefficients, \(A\) is the wall area of the reactor, and \(T_\infty\) is the ambient air temperature. The energy balance for the reactor, assuming constant heat capacities, is given as follows;

\[
\frac{dT}{dt} = \frac{-Q - r_W \Delta H_W(T) - r_N \Delta H_N(T) + f_S C_{PW}(T_S - T) + B}{[NC_N + SC_S + WC_W + g(Y_W C_{PW} + y_G C_{PG} + y_A C_{PA})]} \quad (16)
\]

Here \(\Delta H_W(T)\) is the heat of steam condensation at temperature \(T\), \(\Delta H_N(T)\) is the thermal reaction of MSW decomposition at \(T\), \(C_N\) is the heat capacity of the MSW, \(C_S\) is the thermal capacity of the solid product, \(C_W\) is the heat capacity of the water, \(C_{PW}\) is the heat capacity of steam, \(C_{PG}\) is the heat capacity of non-condensable product gas and \(C_{PA}\) is the heat capacity of the air. The formula assumes constant heat capacity. The inflow correction \(B\) is defined as follows;

\[
B = f(Y_W C_{PW} + y_G C_{PG} + y_A C_{PA}) \quad for \quad f > 0 \quad (17)
\]

\[
B = 0 \quad for \quad f \leq 0 \quad (18)
\]

Due to the usual practice for defining the heat of reaction, the negative sign of the reaction term is required, and the endothermic reaction has a negative heat of reaction. The reaction heat is given by the formation of the heat of reaction and the heat capacities of the related species

\[
\Delta H_N(T) = \alpha_S H_{FS} + \alpha_W H_{FW} + \alpha_G H_{FG} - H_{FN} + (\alpha_S C_S + \alpha_W C_W + \alpha_G C_{PG} - \alpha_N C_N)(T - 298) \quad (19)
\]

Where the \(H_f\)'s are heats of formation at 25°C.

3.3. Numerical methods and boundary conditions

In the discretization method, the finite volume method is very attractive because the balance equation is satisfied on each control volume constituting the grid. That's why we derive the algebraic equation based on the divergence formula [15]

\[
\int div(\vec{\phi}).dV = \oint div(\vec{\phi}).d\vec{S} \quad (20)
\]

Where \((\vec{\phi})\) stands for any vectorial data.

The total number of grid cells is 100,000 with the uniform time step of \(10^{-4}\). The computational grid was adapted in each time step to the height of the reactor. Mesh sensitivity studies were performed as part of the model development work and this mesh density proved to be a reasonable compromise between the competing needs for accuracy and manageable run times. In order to make the mathematical system more stable, the stiffness of the system needs to mesh properly.

The transient model equations have been solved for a variety of possible experimental conditions. Finally, the algebraic system obtained after discretization is solved using Newton-Raphson's method for algebraic systems of nonlinear equations. The model parameters values are listed in Ref. [16]. The detailed composition of MSW is shown in Table 1, which indicates that the main components are organic. The proximate and ultimate analysis data of the hydrothermally treated MSW are presented in Table 2 [9].

4. Validation of the present model with current experiment

The durability, efficiency, and utility of the proposed mathematical model can be evaluated by comparing the results of the proposed model with the current experimental data. Fig. 6 illustrate the comparison between the numerical model and the existing experimental results for hydrothermal process characteristics with short holding time (30min) for reactor of \(3m^3\) volume, the operating conditions found in Ref. [8]. It can be seen from Fig. 4 that most of the water (approximately 60%) was consumed in the heating period (until \(t \sim 32min\)). While during the holding

## Page 6

time, starting from \(t \sim 32 \text{min}\) to \(t \sim 65 \text{min}\), steam supply is still needed to maintain the temperature, and at the end of the retention period, as the density of MSW decreases, more steam is consumed. The results obtained by this model show a good agreement with the experimental results. The base case was built for 30min holding time. So maybe this is the reason for the very less error.

### Table 1 Composition of MSW

| Classification | Waste Composition (%) |
|----------------|------------------------|
| Organic        | 59                     |
| Paper          | 23                     |
| Diapers        | 2                      |
| Plastic        | 13                     |
| Etc.           | 3                      |

### Table 2. Proximate and Ultimate Analysis

| Properties                  | MSW Processed | Ultimate Analysis (%) |
|----------------------------|---------------|----------------------|
| Proximate Analysis (%)    |               |                      |
| Moisture                   | 4.4           | C 45.2               |
| Volatile Matter           | 66.6          | H 6.0                 |
| Fixed Carbon              | 15.3          | N 1.8                 |
| Ash                       | 13.4          | S 1.7                 |
|                            |               | O (diff.) 27.3        |
|                            |               | HHV (MJ kg\(^{-1}\)) 17.9 |
| Chemical formula          | CH\(_{1.593}\)O\(_{0.453}\)N\(_{0.034}\)S\(_{0.014}\) |

### 5. Results and Discussion

Figs 5 and 6 display the calculated temperature, pressure and water contours of the basic case inside the reactor of \(10 \text{m}^3\) in volume for two different holding period, 30min and 45min respectively. From both figures, water is mainly consumed during heating to produce steam. A small amount of water is needed to maintain steam and reactor temperature during the holding period, but more water is consumed later in the holding time to produce steam, especially in the holding duration type shown in Fig. 5. The increasing water consumption at the end of the period can be attributed to the use of steam boilers as heat sources. Steam boilers detect reactor pressure rather than reactor temperature. During the holding period, the density of steam increases as a result of heat transfer to overcome external heat losses, sometimes even due to changes in the phase from steam to liquid. At the same time, the bulk density of fibrous MSW in water is increased, thus the available volume in the reactor is increased and the MSW in the reactor is further changed. In addition, shortening the holding period will reduce fuel and water consumption, but products will also have different characteristics.

![Fig. 4 Comparison between experimental and current model for hydrothermal process characteristics with short holding time (30min); T=215°C, P=2MPa, mass of MSW=707kg.](image)

## Page 7

Fig. 5. Numerical contours for temperature (°C), pressure (MPa) and water (lit) within the HTT reactor for 30min holding period of total time 85min with pressure 2.5 MPa, 1500kg steam and 3770 kg MSW.

Fig. 6. Numerical contours for temperature (°C), pressure (MPa) and water (lit) within the HTT reactor for 45min holding period of total time 100min with pressure 2.5 MPa, 1400kg steam and 3035 kg MSW.

6. Conclusion

This paper introduces a mathematical model for the hydrothermal treatment of MSW on a commercial scale. This model is based on the total mass, chemical species, momentum, and energy conservation laws, written in an unsteady state operation mode. It can predict the temperature, pressure and water distribution and describe in detail the occurrence of this reactor. In the current work, the results of the model are compared with the experimental data from current experimental work. As mentioned earlier, the numerical prediction is highly dependent on the kinetic data of the reaction itself. However, the model can well predict the temperature distribution of the reactor. This indicates that the different assumptions made are effective. The model is used to provide more information than the experimental device, and can also be used to enlarge the hydrothermal reactor.

References

[1] Khan MR. Clean energy from waste and coal. Washington, DC (United States); American Chemical Society; 1992 Jan 1.
[2] The Asahi Shimbun, Coal Prices Surging Due to Global Demand, Australia Flooding, (March 4th 2008).
[3] Shanableh A. Production of useful organic matter from sludge using hydrothermal treatment. Water Research. 2000 Feb 15; 34(3):945-51.
[4] He W, Li G, Kong L, Wang H, Huang J, Xu J. Application of hydrothermal reaction in resource recovery of organic wastes. Resources, Conservation and Recycling. 2008 Mar 1;52(5):691-9.
[5] Sato K, Jian Z, Soon JH, Namioka T, Yoshikawa K, Morohashi Y, Takase J, Nozaki M, Kaneko T. Studies on fuel conversion of high moisture content biomass using middle pressure steam. In Proceedings of the Thermal Engineering Conference 2004 Nov.
[6] Yoshikawa K. Fuelization and gasification of wet biomass with middle-pressure steam. Eco Ind. 2005;10(8):29-37. (in Japanese).
[7] Berge ND, Ro KS, Mao J, Flora JR, Chappell MA, Bae S. Hydrothermal carbonization of municipal waste streams. Environmental science & technology. 2011 Jun 14;45(13):5696-703.
[8] Prawisudha P, Namioka T, Yoshikawa K. Coal alternative fuel production from municipal solid wastes employing hydrothermal treatment. Applied Energy. 2012 Feb 1;90(1):298-304.
[9] SAFRIL TS, SAFRIL BI, YOSHIKAWA K. Commercial demonstration of solid fuel production from municipal solid waste employing the hydrothermal treatment. DEStech Transactions on Environment, Energy and Earth Sciences. 2017(eed).
[10] Braghiroli FL, Fierro V, Izquierdo MT, Parmentier J, Pizzi A, Celzard A. Kinetics of the hydrothermal treatment of tannin for producing carbonaceous microspheres. Bioresource technology. 2014 Jan 1;151:271-7.
[11] Danso-Boateng E, Holdich RG, Shama G, Wheatley AD, Sohail M, Martin SJ. Kinetics of faecal biomass hydrothermal carbonisation for hydrocarbon production. Applied energy. 2013 Nov 1;111:351-7.
[12] Álvarez-Murillo A, Sabio E, Ledesma B, Román S, González-García CM. Generation of biofuel from hydrothermal carbonization of cellulose. Kinetics modelling. Energy. 2016 Jan 1;94:600-8.

## Page 8

[13] N.B. Vargaftik, Tables on the Thermophysical Properties of Liquids and Gases, In Normal and Dissociated States, 2nd Edition (John Wiley & Sons, Inc., New York, 1975), pp 4345.  
[14] Luo GE, Strong PJ, Wang H, Ni W, Shi W. Kinetics of the pyrolytic and hydrothermal decomposition of water hyacinth. Bioresource technology. 2011 Jul 1;102(13):6990-4.  
[15] Patankar S. Numerical heat transfer and fluid flow. CRC press; 1980.  
[16] Beslin P, Cansell F, Rey S. Thermodynamic aspects of supercritical fluids processing: applications of polymers and wastes treatment. Revue de l'Institut français du pétrole. 1998 Jan;53(1):71-98.

