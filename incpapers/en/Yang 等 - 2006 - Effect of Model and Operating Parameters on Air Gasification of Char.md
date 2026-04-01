## Page 1

Effect of Model and Operating Parameters on Air Gasification of Char

Yao Bin Yang, ChangKook Ryu, Vida N. Sharifi, and Jim Swithenbank

Sheffield University Waste Incineration Centre (SUWIC), Department of Chemical and Process Engineering, Sheffield University, Mappin Street, Sheffield S1 3JD, United Kingdom

Received January 25, 2006. Revised Manuscript Received March 31, 2006

Char is one of the major products of solid-fuel pyrolysis. It is lightweight and yet retains a substantial proportion of the original thermal energy. Gasification of char provides cleaner energy compared to its original fuel for both domestic heating and electricity production. The effect of the thermal as well as chemical parameters on the char gasification process, however, has not yet been fully investigated. In this paper, mathematical models are employed to simulate the char gasification process in a fixed bed and model parameters are varied to assess the subsequent effect on the characteristics of fixed-bed char gasification. A series of benchtop experiments were carried out to validate the theoretical simulation. It is found that the gasification processes is affected by not only the reaction kinetics but also the heat and mass transfer between the gas and solid phases and correct model parameters are critical for the prediction of gasification performance, especially the gas compositions.

Introduction

Char is the product of solid-fuel pyrolysis processes. In pyrolysis, solid-fuels are heated in a container, isolated from an oxidizer (O₂). As the solid temperature reaches over 250 °C, the fuels begin to decompose, releasing gases and liquid (oil). The finally remaining solid is called char. The density of the obtained char is substantially lower than its original fuel, but its calorific value can be much higher. Swithenbank et al. investigated char production from biomass fuels, and at a pyrolysis temperature of 500 °C, 25% of the original mass was retained as char which contains 38% of the original energy. The calorific value of the char reached 32 MJ kg⁻¹, making it one of the highest energy-compact fuels.

Char is chemically stable, easy to handle, and suitable for long-term storage. Char is desirable not only for its high calorific value but also for the relative cleanness during its further conversion to energy. Much of the volatile organic compounds (VOCs) have been removed during the pyrolysis process which can be toxic to humans and are sources for micropollutant emissions. The absence of tar in char also reduces unburned hydrocarbon levels in flue gases and ultrafine particle emissions in a combustion system, which in air have a higher potential to penetrate into the human lung and cause inflammation.

Gasification of char has further benefits compared to direct combustion. It produces gaseous species such as CO, H₂, and CH₄ which can either be burned in a separated chamber with ultralow pollutant emissions or further synthesized into materials for the chemical industry. The advantage of char utilization is that it can be produced abundantly from many primary energy sources, such as biomass, coal, waste, etc.

Mathematical modeling of solid gasification dates back to decades ago. The team of Smoot et al. developed a two-zone, well-mixed, partial equilibrium model to estimate fixed-bed coal gasifier effluent temperature, tar production, and gas composition. Total equilibrium in the gas phase and a uniform temperature were assumed in the oxidation/gasification zone, and volatile gases and water vapor were assumed to be nonreactive in the dry/devolatilization zone. While this gives an effective and quick estimation of the final product compositions (very useful for engineering purposes), the model lacks the ability to look at the details inside the reaction bed, which is useful for process optimization. As an alternative, they also developed a one-dimensional model for countercurrent fixed-bed coal gasification. Axially variable gas and solid temperatures and species distribution were solved, and a sensitivity analysis was carried out to assess the effect of model options and operational parameters.

More recently, Blasi proposed a one-dimensional unsteady model for biomass gasification in a stratified concurrent (downdraft) reactor. Heat and mass transfer across the bed was coupled with moisture evaporation, biomass pyrolysis, char combustion and gasification, gas-phase combustion, and thermal cracking of tars. Numerical solutions were sought, and two different stabilization modes of reaction front were determined.

Although the above studies dealt with coal and biomass, they provide bases for further exploration of the gasification processes for countercurrent char gasification. The other relevant model development has been in the area of packed-bed combustion, as summarized by Peters. Those models can be generally classified into four categories: continuous-medium models.

## Page 2

where the solid bed was treated as a continuous medium; neighboring-layers models<sup>9,10</sup> where the packed bed above the grate was divided into four layers representing fuel, drying, pyrolysis, and ash; well-stirred reactor models<sup>11,12</sup> where the bed was simulated by a cascade of well-stirred reactors; and the 1d+1d model<sup>13</sup> where a one-dimensional and transient single-particle model in spherical coordinates was implemented in a transient one-dimensional fuel-bed model. Other developments include those of Cooper and Hallett<sup>14</sup> and Ryan & Hallett<sup>15</sup> for packed-bed combustion of char particles where an energy conservation equation for the solid-phase was included, apart from the continuity, species, and energy transport equations for the gas-phase.

All the above models were based on the assumption of thermally thin particles in one way or another. Peters<sup>16</sup> developed a discrete particle model (DPM) to simulate the combustion of a packed-bed of individual fuel particles. First, a single particle model is developed which is based on a system of one-dimensional transient conservation equations for mass and energy to predict major properties such as temperature and the distribution of species inside a particle. The particles are coupled to the surrounding gaseous phase by heat and mass transfer. The single particle model is then applied to each particle in the packed bed and the entire conversion of a packed bed is represented as a sum of processes for all the involved particles. However, in a practical packed-bed, the boundary conditions for a single particle are not uniform at its surface, especially if the particle is large. Therefore, temperature and other parameters cannot be one-dimensional to the particle radius and the one-dimensional single particle model on which the DPM model is based is not applicable in the most strict terms.

In this paper, an advanced double-mesh numerical model is adopted which takes into account of the three-dimensional nature of the boundary conditions for an individual particle in a packed bed. The double-mesh model is employed to simulate the char gasification process in a packed-bed countercurrent gasifier. Compared to concurrent gasification where both the solid fuel and gases flow in the same direction, countercurrent gasification provides higher quality producer gas and a higher gasification rate. Air is used as the oxidizer for the initial assessment. The advantage of the model is in its ability to take into account the temperature gradient inside thermally thick particles, making the modeling more realistic. Model parameters as well as operating conditions are varied to assess the subsequent effect on the characteristics of the char gasification process. Compared to experiments, this is a very economic way to optimize the actual operation.

A series of experiments were also carried out in this work to validate the model predictions. A benchtop gasifier reactor and a commercial charcoal were used.

**Mathematical Models**

Fixed-bed systems are simple and reliable, have higher thermal efficiency, and require minimum pretreatment of feed fuel. A schematic of the countercurrent char gasifier is shown in Figure 1. A layer of char sits upon a grate and unreheated air enters the char bed from underneath the grate. A pilot gas burner is fired under the grate at the beginning of operation to initialize the reaction. As the air passes the bed, it is preheated by the ash layer and then oxidizes char to produce \( \text{CO}_2 \) and \( \text{CO} \) in the oxidation zone. \( \text{CO}_2 \) in the gases is further converted to \( \text{CO} \) in the gasification zone downstream. The exiting-gas compositions from the bed are primary \( \text{CO} \), \( \text{CO}_2 \), and \( \text{N}_2 \), although, in practice, small amounts of \( \text{CH}_4 \) and \( \text{H}_2 \) may exist due to residual volatiles in the char feed.

The double-mesh scheme developed by Yang et al.<sup>17</sup> is adopted here for packed-bed gasification simulation. For thermally thick particles, the temperature gradient from the particle surface to its center could reach several hundred degrees under combustion conditions and the double-mesh scheme provides means to take this into account. The double-mesh scheme separates the gaseous phase from the solid phase in the packed bed. As shown in Figure 2, the packed bed is discretized into two types of meshes: the gas-phase mesh and solid-phase mesh. The gas-phase mesh is indicated as void cells as they occupy the gap between neighboring particles. The solid-phase mesh includes boundary cells and inner cells. Boundary cells are solid-phase cells neighboring the gas-flow around the particle outer surfaces. Inner cells are cells inside a particle.

The double-mesh scheme solves the gas-phase governing equations on void cells and the solid-phase governing equations.

---

(6) Behrendt, Th. Thermodynamische Modellierung des Betriebsverhaltens einer Hausmüllverbrennungsanlage am Beispiel TAMARA; Fortschrittberichte Reihe 15: Umwelttechnik. VDI Verlag: Düsseldorf, 1992.  
(7) Krull, F.; Kremer, H.; Wirtz, S. Feuerraumsimulation einer Müllverbrennungsanlage bei gleichzeitiger Simulation der Verbrennung auf dem Rost. VDI Bericht 1390, Modellierung und Simulation von Dampferzeugern und Feuerungen, 1998; pp 199–212.  
(8) Shin, D.; Choi, S. The combustion of simulated waste particles in a bed. Combust. Flame 2000, 121, 167–180.  
(9) Goh, Y. R.; Siddall, R. G.; Nasserzadeh, V.; Zakaria, R.; Swithenbank, J.; Lawrence, D.; Garrod, N.; Jones, B. Mathematical modelling of the Waste Incinerator Burning Bed. J. Inst. Energy 1998, 71, 110–118.  
(10) Adams, T. A simple fuel bed model for predicting particulate emissions from a wood waste boiler. Combust. Flame 1980, 39, 225–239.  
(11) Stapf, M.; Kircherer, A.; Kolb, Th.; Wölfert, A.; Seifert, H. Verbrennung im Drehrohrofen: Modellierung, Betriebs – und Technikumsversuche; VDI–Berichte 1313; VDI Verlag: Düsseldorf, 1997; Vol. 15.  
(12) Beckmann, M.; Scholz, R. Simplified mathematical model of combustion in stoker systems. Proceedings of The Third European Conference on Industrial Furnaces and Boilers. Porto, Portugal, 1995; pp 61–70.  
(13) Wurzenberger, J. C. A combined packed bed and single particle model applied to biomass combustion. Ph.D. Thesis, Graz University of Technology, 2001.  
(14) Cooper, J.; Hallett, W. L. H. A numerical model for packed-bed combustion of char particles. Chem. Eng. Sci. 2000, 55, 4451–4460 (DOI: 10.1016/S0009–2509(00)00097–X).  
(15) Ryan, J. S.; Hallett, W. L. H. Packed bed combustion of char particles: experiments and an ash model. Chem. Eng. Sci. 2002, 57, 3873–3882 (DOI: 10.1016/S0009–2509(02)00235–X).  
(16) Peters, B. Measurements and application of a Discrete Particle Model (DPM) to simulate combustion of a packed-bed of individual fuel particles. Combust. Flame 2002, 131, 132–146 (DOI: 10.1016/S0010–2180(02)-00393–0).

## Page 3

on inner cells. Coupling between the two phases is through the energy and species conservation in the boundary cells.

For the gas-phase mesh cells, the continuous-medium model through a porous entity is used. The transport equations are as follows:

Continuity \(\frac{\partial (\phi \rho_g V_g)}{\partial t} + \nabla \cdot (\phi \rho_g V_g) = S_{sg}\) (1)

Momentum \(\frac{\partial (\phi \rho_g V_g)}{\partial t} + \nabla \cdot (\phi \rho_g V_g V_g) = -\nabla p_g + F(v)\) (2)

where \(F(v)\) represents resistance of solids to fluid flow in a porous medium (Ergon equation),

\(F(v_g) = \)

\[\begin{cases} 
-\frac{\mu}{\kappa} V_g \\
\frac{150\mu(1-\phi)^2}{d_p^2\phi^3} V_g - \frac{1.75\rho_g(1-\phi)}{d_p\phi^3} V_g |V_g| \text{ if } Re \geq 10 \text{ (Forchheimer)} 
\end{cases}\]

(3)

Species transport

\[\frac{\partial (\phi \rho_g Y_{ig})}{\partial t} + \nabla \cdot (\phi \rho_g V_g Y_{ig}) = \nabla \cdot (D_{ig} \nabla (\rho_g Y_{ig})) + S_{y_i} \quad (4)\]

Energy \(\frac{\partial (\phi \rho_g H_g)}{\partial t} + \nabla \cdot (\phi \rho_g V_g H_g) = \nabla \cdot (\lambda_g \nabla T_g) + S_d h_s (T_{so} - T_g) + Q_h\) (5)

The fluid dispersion coefficient \(D_{ig}\) is considered to consist of diffusion and turbulent contributions and is given by the following equation for the in-flow component:

\[D_{ig} = E^0 + 0.5d_p |V_g| \quad (6)\]

Similarly, for gas-phase heat dispersion,

\[\lambda_g = \lambda_g^0 + 0.5d_p |V_g| \rho_g C_{pg} \quad (7)\]

For the solid-phase mesh cells, volume shrinkage of char particles during gasification is calculated by the following equation:

\[\frac{V}{V_0} = 1 - a_1 (M_0 - M) - a_2 (VM_0 - VM) - a_3 (C_0 - C) \quad (8)\]

where \(V\) and \(V_0\) represent the current and initial volumes of a particle and \(a_1, a_2, a_3\) are shrinkage factors during moisture evaporation, volatile release, and carbon burnout, respectively. For boundary cells, the energy conservation for the boundary cells is described by

\[\frac{\partial (\rho_s H_s)}{\partial t} = \nabla \cdot (\lambda_s \nabla T_s) - S_d h_s (T_{so} - T_g) + \nabla \cdot q_r + Q_{sh} - Q_{loss} \quad (9)\]

where \(H_s\) presents the solid-phase enthalpy, \(\lambda_s\) is the effective thermal conductivity of the solid bed, and \(q_r\) is the radiative heat flux. The source term \(Q_{sh}\) summarizes heat effects due to moisture evaporation and heterogeneous combustion. Heat loss to the side wall is accounted for by \(Q_{loss}\).

For inner cells, the above equation is reduced to

\[\frac{\partial (\rho_s H_s)}{\partial t} = \nabla \cdot (\lambda_s \nabla T_s) + Q_{sh} \quad (9a)\]

by dropping out the radiation and convection terms.

The effective thermal conductivity of the solid material consists of a conductive and a radiative contribution:

\[\lambda_s = \lambda_c + \lambda_{rad} \quad (10)\]

The radiative part is calculated as follows:

\[\lambda_{rad} = 4\epsilon_{rad} \sigma_b T_s^3 d_{pore} \quad (11)\]

The solid fuel is assumed to consist of four components: moisture, volatile matter, fixed carbon, and ash. The mass conservation equation for those components is

\[\frac{\partial \rho_s Y_{is}}{\partial t} = S_{y_{is}} \quad (12)\]

(18) Yang, Y. B.; Goh, Y. R.; Zakaria, R.; Nasserzadeh, V.; Swithenbank, J. Mathematical modelling of MSW incineration on a travelling bed. Waste Manage. 2002, 22, 369–380. (19) Wakao, N.; Kaguei, S. Heat and Mass Transfer in Packed Beds. Gorden & Breach Science Publishers: New York, London, 1982.

## Page 4

where \(\mathbf{Y}_{is}\) represents mass fractions of particle compositions (moisture, volatile, fixed carbon, and ash).

Radiation is the major mechanism of heat transfer between solid particles in a packed bed and the widely used flux model\(^2\) is employed:

\[\frac{dI_{xi}^{+}}{dx_i} = -(k_a + k_s)I_{xi}^{+} + \frac{1}{2N} k_a E_b + \frac{1}{2N} \sum_{i=1}^{N} (I_{xi}^{+} + I_{xi}^{-}) \quad (13a)\]

\[\frac{dI_{xi}^{-}}{dx_i} = -(k_a + k_s)I_{xi}^{-} + \frac{1}{2N} k_a E_b + \frac{1}{2N} \sum_{i=1}^{N} (I_{xi}^{+} + I_{xi}^{-}) \quad (13b)\]

where \(N\) is the total number of space discretization and \(I_{xi}^{+}\) and \(I_{xi}^{-}\) (\(i = 1, N\)) are the radiation fluxes in the positive and negative directions, respectively, of each discretisation. \(E_b\) represents the blackbody radiation. The terms \(k_a\) and \(k_s\) denote the absorption and scattering coefficients. In this work, \(N\) is set to 1 and \(k_s\) is assumed to be zero while \(k_a\) is approximated by the following equation:\(^8\)

\[k_a = -\frac{1}{d_p} \ln(\phi) \quad (14)\]

The Nusselt number for heat transfer and Sherwood number for mass transfer between the solid and gas phases are calculated as

\[Nu = 2 + 1.1 Pr^{1/3} Re^{0.6} \quad (15)\]

and

\[Sh = 2 + 1.1 Sc^{1/3} Re^{0.6} \quad (16)\]

respectively for a nonreacting fixed-bed system.\(^19\) It has been reported,\(^23\) however, that, for reacting packed-bed systems, the solid-to-gas heat transfer coefficient typically ranges between 0.02 and 0.1 times that for nonreacting systems. Equation 15 is thus rewritten as

\[Nu = \psi(2 + 1.1 Pr^{1/3} Re^{0.6}) \quad (15a)\]

where the investigated range of \(\psi\) in this work extends from 0.02 and 0.2.

Following Blasi,\(^4\) char is assumed to be formulated as \(\text{CH}_\alpha \text{O}_\beta\) to reflect its elemental composition, and the heterogeneous reactions on the char surface include the oxidization and gasification reactions

\[\text{CH}_\alpha \text{O}_\beta + (\gamma - \alpha) \text{O}_2 \rightarrow\]

\[(2 - 2\gamma - \beta + \frac{\alpha}{2}) \text{CO} + (2\gamma + \beta - \frac{\alpha}{2} - 1) \text{CO}_2 + 2\alpha \text{H}_2 \quad (R1)\]

with the ratio of CO and \(\text{CO}_2\) as\(^24\)

\[\text{CO}/\text{CO}_2 = 2500 \exp(-6420/T) \quad (17)\]

where \(N\) is the total number of space discretization and \(I_{xi}^{+}\) and \(I_{xi}^{-}\) (\(i = 1, N\)) are the radiation fluxes in the positive and negative directions, respectively, of each discretisation. \(E_b\) represents the blackbody radiation. The terms \(k_a\) and \(k_s\) denote the absorption and scattering coefficients. In this work, \(N\) is set to 1 and \(k_s\) is assumed to be zero while \(k_a\) is approximated by the following equation:\(^8\)

\[k_a = -\frac{1}{d_p} \ln(\phi) \quad (14)\]

The Nusselt number for heat transfer and Sherwood number for mass transfer between the solid and gas phases are calculated as

\[Nu = 2 + 1.1 Pr^{1/3} Re^{0.6} \quad (15a)\]

and

\[Sh = 2 + 1.1 Sc^{1/3} Re^{0.6} \quad (16)\]

respectively for a nonreacting fixed-bed system.\(^19\) It has been reported,\(^23\) however, that, for reacting packed-bed systems, the solid-to-gas heat transfer coefficient typically ranges between 0.02 and 0.1 times that for nonreacting systems. Equation 15 is thus rewritten as

\[Nu = \psi(2 + 1.1 Pr^{1/3} Re^{0.6}) \quad (15a)\]

where the investigated range of \(\psi\) in this work extends from 0.02 and 0.2.

Following Blasi,\(^4\) char is assumed to be formulated as \(\text{CH}_\alpha \text{O}_\beta\) to reflect its elemental composition, and the heterogeneous reactions on the char surface include the oxidization and gasification reactions

\[\text{CH}_\alpha \text{O}_\beta + (\gamma - \alpha) \text{O}_2 \rightarrow\]

\[(2 - 2\gamma - \beta + \frac{\alpha}{2}) \text{CO} + (2\gamma + \beta - \frac{\alpha}{2} - 1) \text{CO}_2 + 2\alpha \text{H}_2 \quad (R1)\]

with the ratio of CO and \(\text{CO}_2\) as\(^24\)

\[\text{CO}/\text{CO}_2 = 2500 \exp(-6420/T) \quad (17)\]

where \(N\) is the total number of space discretization and \(I_{xi}^{+}\) and \(I_{xi}^{-}\) (\(i = 1, N\)) are the radiation fluxes in the positive and negative directions, respectively, of each discretisation. \(E_b\) represents the blackbody radiation. The terms \(k_a\) and \(k_s\) denote the absorption and scattering coefficients. In this work, \(N\) is set to 1 and \(k_s\) is assumed to be zero while \(k_a\) is approximated by the following equation:\(^8\)

\[k_a = -\frac{1}{d_p} \ln(\phi) \quad (14)\]

The Nusselt number for heat transfer and Sherwood number for mass transfer between the solid and gas phases are calculated as

\[Nu = 2 + 1.1 Pr^{1/3} Re^{0.6} \quad (15a)\]

and

\[Sh = 2 + 1.1 Sc^{1/3} Re^{0.6} \quad (16)\]

respectively for a nonreacting fixed-bed system.\(^19\) It has been reported,\(^23\) however, that, for reacting packed-bed systems, the solid-to-gas heat transfer coefficient typically ranges between 0.02 and 0.1 times that for nonreacting systems. Equation 15 is thus rewritten as

\[Nu = \psi(2 + 1.1 Pr^{1/3} Re^{0.6}) \quad (15a)\]

where the investigated range of \(\psi\) in this work extends from 0.02 and 0.2.

Following Blasi,\(^4\) char is assumed to be formulated as \(\text{CH}_\alpha \text{O}_\beta\) to reflect its elemental composition, and the heterogeneous reactions on the char surface include the oxidization and gasification reactions

\[\text{CH}_\alpha \text{O}_\beta + (\gamma - \alpha) \text{O}_2 \rightarrow\]

\[(2 - 2\gamma - \beta + \frac{\alpha}{2}) \text{CO} + (2\gamma + \beta - \frac{\alpha}{2} - 1) \text{CO}_2 + 2\alpha \text{H}_2 \quad (R1)\]

with the ratio of CO and \(\text{CO}_2\) as\(^24\)

\[\text{CO}/\text{CO}_2 = 2500 \exp(-6420/T) \quad (17)\]

where \(N\) is the total number of space discretization and \(I_{xi}^{+}\) and \(I_{xi}^{-}\) (\(i = 1, N\)) are the radiation fluxes in the positive and negative directions, respectively, of each discretisation. \(E_b\) represents the blackbody radiation. The terms \(k_a\) and \(k_s\) denote the absorption and scattering coefficients. In this work, \(N\) is set to 1 and \(k_s\) is assumed to be zero while \(k_a\) is approximated by the following equation:\(^8\)

\[k_a = -\frac{1}{d_p} \ln(\phi) \quad (14)\]

The Nusselt number for heat transfer and Sherwood number for mass transfer between the solid and gas phases are calculated as

\[Nu = 2 + 1.1 Pr^{1/3} Re^{0.6} \quad (15a)\]

and

\[Sh = 2 + 1.1 Sc^{1/3} Re^{0.6} \quad (16)\]

respectively for a nonreacting fixed-bed system.\(^19\) It has been reported,\(^23\) however, that, for reacting packed-bed systems, the

## Page 5

core in the ash layer while a value of 1 represents the nonrecession case. The concept of the recession model can be found in the work of Smoot and Pratt.\(^{22}\)

The effective diffusivity, \(D_{\text{eff}}\), in eq 13 can be obtained by multiplying the molecular diffusivity by the value of porosity in the developing ash layer, \(\phi_{\text{ash}}\), which is valued between 0.03 and 0.3 for fixed-bed gasifiers\(^3\) and fixed at 0.3 in this work.

The major gas-phase reactions in the char gasification process are the oxidization of CO and \(H_2\). Water gas shift reactions are neglected due to only air being employed as the oxidizer gases:

\[
\text{CO} + 0.5\text{O}_2 \rightarrow \text{CO}_2 \tag{R3}
\]

\[
\text{H}_2 + 0.5\text{O}_2 \rightarrow \text{H}_2\text{O} \tag{R4}
\]

Those reactions are controlled by both kinetic and mixing rates. The kinetic rate for CO, \(R_{\text{co}}\) was given by Howard et al.\(^26\) as

\[
R_{\text{co}} = 1.3 \times 10^{11} \exp(-62700/T_g)C_{\text{CO}}C_{\text{H}_2\text{O}}^{0.5} C_{\text{O}_2}^{0.5} \tag{21}
\]

The kinetic rate for \(H_2\), \(R_{\text{H}_2}\) is adopted from Hautman et al.\(^27\) as

\[
R_{\text{H}_2} = 3.9 \times 10^{17} \exp(-20500/T_g)R_{\text{H}_2}^{0.85} C_{\text{O}_2}^{1.42} C_{\text{C}_mH_n\text{O}_i}^{0.56} \tag{22}
\]

The gas-phase mixing rate of CO and \(H_2\) with oxygen from the under-grate air is modeled by the formulation of Yang et al.,\(^18\)

\[
R_{\text{mix}} = C_{\text{mix}}\rho_g \left\{ 150 \frac{D_g(1-\phi)^{2/3}}{d_p^2\phi} + 1.75 \frac{|V_g|(1-\phi)^{1/3}}{d_p\phi} \right\} \min \left\{ \frac{C_{\text{fuel}}}{S_{\text{fuel}}}, \frac{C_{\text{O}_2}}{S_{\text{O}_2}} \right\} \tag{23}
\]

where \(C_{\text{mix}}\) was optimized as 0.5 for packed-bed waste incineration and biomass combustion.\(^18,28,29\) The actual reaction rate is taken as the minimum of the temperature-dependent kinetic rate and their mixing rate with oxygen:

\[
R = \text{Min}[R_{\text{kinetic}}, R_{\text{mix}}] \tag{24}
\]

There is heat loss through the side wall from the hot reaction zone, and this heat loss is estimated roughly by

\[
Q_{\text{loss}} = \epsilon_{\text{wall}} \sigma (T_s^4 - T_{\text{wall}}^4) \tag{25}
\]

In the above reaction mechanisms, \(H_2\text{O}\) is only produced by secondary reactions (gas-phase \(H_2\) combustion (R4) and char gasification (R2)). Its concentration is much less than that of CO\(_2\). Steam gasification reaction is thus neglected without major effect on the predicted results.

**Solving Technique, Boundary Conditions, and Model Parameter Options.** Except for radiation, the governing equations described above are generalized into a standard form

\[
\frac{\partial \rho \Phi}{\partial t} + \nabla \cdot (\rho \mathbf{V} \Phi) = \nabla \cdot (\lambda \nabla \Phi) + S_{\Phi} \tag{26}
\]

where \(\rho\) represents density, \(\mathbf{V}\) velocities, \(\Phi\) the parameter to be solved, \(\lambda\) the transport coefficient, and \(S_{\Phi}\) the source term. The whole geometrical domain of the bed is divided into a number of small cells, and eq 26 discretized over each cell and solved using the SIMPLE algorithm.\(^30\) The FLIC code developed by Yang et al.\(^18\) was used to solve the discretized equations.

**Boundary conditions:**

at the bed bottom (\(x = 0\)),

\[
T_g = 300 \text{ K}; \quad \text{O}_2 = 21 \text{ vol} \%; \quad \text{N}_2 = 79 \text{ vol} \% \]

\[
V_g = 25 - 170 \text{ g m}^{-2} \text{ s}^{-1}
\]

\[
\partial T_g / \partial x = 0; \quad \partial V_g / \partial x = 0
\]

at the bed top (\(x = L_b\)),

\[
\partial T_g / \partial x = 0; \quad \partial V_g / \partial x = 0; \quad \partial V_g / \partial x = 0
\]

\[
\partial T_g / \partial x = 0; \quad \partial V_g / \partial x = 0
\]

At \(t = 0\), the temperature of the solids with a depth of 5 mm at the bottom of the bed is set to 1500 K to initiate the gasification process.

Particle shrinkage factors \(a_1\), \(a_2\), and \(a_3\) in eq 8 are taken as being 0.8. Other fuel properties employed in the model are the following: the porosity of the char particle \(\epsilon_p = 0.6\); the porosity in the developing ash layer \(\phi_{\text{ash}} = 0.3\); char conductivity \(\lambda_C = 0.1 \text{ W m}^{-1} \text{ K}^{-1}\); particle pore size \(d_{\text{pore}} = 50 \times 10^{-6} \text{ m}\); and pore cell emissivity \(\epsilon_{\text{rad}} = 0.9\). These data are based on Peters’s work\(^5\) after Yang et al.\(^17\) Sensitivity analysis has shown that variation of the particle thermal conductivity, \(\lambda_s\), from 0.1 to 0.3 W m\(^{-1}\) K\(^{-1}\) causes no more than a 2% change in the average burning rate of the bed.

The model is three-dimensional (3-D) locally, where the shape of individual particles has to be taken into account. But for the whole char bed, it is presented as “one-dimensional” in the macroscale as parameters across a bed cross section are uniform in the macroscale, only varying in the direction of bed height. Only a 3-D slice is cut for calculation with periodic boundary conditions, not the whole bed geometry enclosing the whole cross section of the bed.

**Experiments**

A fixed-bed gasification reactor with an internal diameter of 20 cm was built up for char gasification tests using room-temperature air. The total length of the rig is 2 m, and the rig is hung on an electronic scale for easy recording of the mass loss rate during tests. Initially, 1.5 kg of charcoal sample was put on the grate and the height of the formed packed bed was approximately 200 mm. The charcoal sample was bought from a supermarket store, and the analysis of the charcoal is illustrated in Table 2 which gives the char formulation as \(\text{CH}_0.57\text{O}_{0.136}\). The size of the charcoal sample ranged from 10 to 20 mm. To initiate the gasification processes, a pilot burner was switched on for 3 min. Temperatures at three positions along the bed height were measured using K-type thermocouples continuously, and the gas sample was extracted after

\(
(30) \text{ Patankar, S. V. Numerical Heat Transfer and Fluid Flow; Hemisphere, Washington, London, 1980.}
\)

## Page 6

Table 2. Standard Fuel Analysis of the Char Sample

| sample | moisture | volatile matter | fixed carbon | ash |
|--------|----------|----------------|--------------|-----|
| char briquette | 4.57 | 23.11 | 68.64 | 3.68 |

a By difference.

The condenser. On-line GC equipment was employed to measure five gas compositions (O₂, CO, CO₂, CH₄, and H₂) in the producer gas at the bed top.

Six air velocity levels were tested, i.e. 50, 70, 100, 120, 150, and 180 L min⁻¹. For this study, only air was employed to simplify the situation. This helps to isolate the basic combustion/gasification reactions from the rest of the reactions in more complicated air/steam systems so that effective assessment of individual reactions can be made.

Results

Reaction Profiles along the Bed Height. In the following sections where results are presented, fitted kinetic constants as shown in Table 1 were used as default values, unless stated otherwise. Figure 3 shows reaction profiles along the bed height for an air flow rate of 76 g m⁻² s⁻¹ or 120 L min⁻¹ equivalent to the experimental conditions of this work. The time instant is 30 min after the start of the gasification processes where a relatively stable period is reached. The bed height is 120 mm, reduced from the initial height of 200 mm, and 40% of the char sample has been gasified. Figure 3a shows the gas-phase temperature and composition along the whole bed height. The gas temperature rises sharply from 300 K at the grate inlet to a peak value of 1500 K just 12 mm above the grate and then falls quickly to 1330 K at 20 mm of the height position. Further up in the bed, the gas temperature undergoes steady decrease, dropping to around 900 K at the bed top; the O₂ level starts a sharp fall at 6 mm above the grate, the fall becomes slower from 10 mm, and the level of O₂ is reduced to 0% at 20 mm above the grate. CO₂ is at a detectable level at 6.5 mm, rises quickly to a peak value of 10% at 10 mm above the grate, and then undergoes a further slower rise until 20 mm above the grate, reaching 12.5 vol%. No change in CO₂ level is observed further up the bed height; similar to the CO₂ profile, CO is at a detectable level at 6.5 mm above the grate, followed by a quick rise until 10 mm, reaching 12.6 vol%. A further slow rise in CO is observed between 10 and 20 mm, and no change in CO level occurs for the rest of the bed height. The final CO at the bed top is 14 vol%.

Figure 3b shows the detailed gas-phase and solid-phase temperatures and the profiles of reactants in the reaction zone as well as in the ash layer. The ash layer is around 6 mm in thickness, as indicated by the profile of \( X_{CARB} \), the carbon mass fraction in char. In the ash layer, the solid-phase temperature is 450 °C higher on average than the gas-phase temperature, indicating the fresh air being heated by the hot ash before it enters the reaction zone. As the air enters the char layer, the gas-phase temperature increases sharply and exceeds the solid-phase temperature at 8 mm where the gas-phase reaction (R3) is at its most intensive (see Figure 3c). Further up the bed height, the gas temperature is around 200 °C higher than the solid temperature on average. At the bed top, the temperature difference between the two phases reduces to 50 °C, at 850 K and 800 K, respectively.

Figure 3c shows the axial reaction rate profiles in the reaction zone. For the oxidation reaction of char (R1), it starts at 6 mm above the grate as soon as the fresh air contacts with the char layer after being preheated by the ash layer. The oxidation rate quickly reaches the peak value of 0.34 kmol m⁻³ s⁻¹ at 6.5 mm, just 0.5 mm away from the ignition front. The oxidation of char then slows down further up the bed height and completes at 20 mm when all the oxygen in the air supply is consumed. The ratio of CO to CO₂ in the product gas is also shown and ranges from 8 to 20, suggesting that CO is the only major product in the char oxidation reaction. For the char gasification reaction (R2), it starts at 6.5 mm from the grate where the char oxidation reaction (R1) reaches maximum intensity. The

## Page 7

used in the calculations are shown in the previous sections for fixed values and for the variable model parameters, the following values are used which are found to best match the measurements: kinetic rates of this work shown in Table 1; gas-to-solid heat transfer factor \(\psi = 0.20\); carbon-core recession factor \(\eta = 0.5\); and a fixed wall temperature of 873 K for the heat loss through the side wall. It is seen that, as the air velocity increases, the measured bed temperature at the reaction zone increases, from 1073 K at 31 g m\(^{-2}\) s\(^{-1}\) to 1363 K at 112 g m\(^{-2}\) s\(^{-1}\). The calculated gas-phase temperature is 40 °C higher on average than the measured ones, but the calculated solid-phase temperature ranges 30–100 °C lower than the measured ones, the latter being weighted-average results of the two-phase temperatures. With the increase in air velocity, the gasification rate also increases, almost linearly, from as low as 2.6 at 31 g m\(^{-2}\) s\(^{-1}\) to 11 at 112 g m\(^{-2}\) s\(^{-1}\) by experiment. The calculated gasification rate is slightly higher than the measured values at high air velocity.

The compositions in the exiting gases demonstrate a significant dependence on the air velocity as well (Figure 4b), though not linearly. As the air increases, CO\(_2\) in the exiting gases decreases, from 18 vol % at 31 g m\(^{-2}\) s\(^{-1}\) to 12 vol % at 112 g m\(^{-2}\) s\(^{-1}\). At the same time, CO, as well as H\(_2\), increases in the producer gas, from 4 to 17% and 0.5 to 3%, respectively. This is understandable in view of the fact that increasing air velocity causes the rise of the bed temperature in the reaction zone which favors a higher CO to CO\(_2\) ratio (eq 17) in the products of the major gasification reaction (R1).

**Effect of Kinetic Rate.** It is known that char from different origins and even produced by different processes has different physical properties. This is reflected as different kinetic rates for the combustion reaction (R1) and the gasification reaction (R2). It is very interesting, therefore, to investigate the effect of different kinetic rates on the whole performance of a gasification process. Following the work of Hobbs et al., some existing kinetic constants derived from different fuels are shown in Table 1, which include the kinetic constants for all ranks of fuel, HVBA, HVBC, SUBC, and the optimized ones of this work; the latter have been obtained by testing a series of assumed values to get the best fit to the experimental measurements. Figure 5a shows the heterogeneous reaction rates of combustion (R1) and gasification (R2) as a function of the reaction-zone height at an air velocity of 80 g m\(^{-2}\) s\(^{-1}\). It is seen that the order of the peak rate for the combustion reaction (R1) from the highest to lowest is HVBA, HVBC, SUBA, this work, and all ranks. The molar ratio of CO to CO\(_2\) in the products of the reaction (R1) as determined by eq 17 is also shown, ranging from 7 to 21 across the height of the reaction zone. The gasification reaction (R2) makes only a marginal contribution as its rate is far lower than that of the combustion reaction (R1). From the viewpoint of CO production, the different kinetic rate is only comparable by multiplying the reaction rate (R1) by the molar ratio of CO to CO\(_2\), producing the order of CO production from the highest to the lowest as HVBC, SUBC, HVBA, this work, and all ranks. This order is consistent with the results in Figure 5b where the molar ratio of CO to CO\(_2\) in the exiting producer gas is demonstrated. It is seen that the ratio increases with increasing air velocity and the kinetic constants of HVBC and SUBC produce on average a CO to CO\(_2\) ratio 0.5 higher than the other kinetic rates. The kinetic constants of this work are selected to give the best fit to the measurements.

Contrary to the high sensitivity of the CO to CO\(_2\) ratio in the producer gas to the variation in the kinetic rate, the overall

**Figure 4.** Effect of air velocity: (a) temperature and gasification rate; (b) producer gas compositions. \(T_b\) (exp), \(T_g\), and \(T_s\) represent the measured bed temperature and the calculated gas-phase and solid-phase temperatures, respectively, at 2.5 cm above the grate.

**Figure 3** indicates that the major reactions take place in a zone 15 mm in thickness.

**Effect of Air Velocity.** Figure 4 shows the effect of air velocity on the char gasification rate, producer gas compositions, and temperature levels in the bed. Three temperatures are presented: the measured bed temperature, \(T_b\) (exp), using K-type thermocouples at 2.5 cm above the grate; the calculated gas-phase temperature \(T_g\); and solid-phase temperature \(T_s\) at the same location which is in the reaction zone. The model parameters

## Page 8

Figure 5. Effect of kinetic rates: (a) bed-height profile of heterogeneous reaction rates at an air velocity of 80 g m\(^{-2}\) s\(^{-1}\); (b) molar ratio of CO to CO\(_2\) in producer gas; (c) gasification rates.

gasification rate or mass loss rate in the bed is only marginally effected by the change in the kinetic rate, as shown in Figure 5c. For the air velocity range covered, the change in the gasification rate is less than 6%.

**Effect of Gas-to-Solid Heat Transfer.** As stated in the previous sections, there exists uncertainty on the gas-to-solid heat transfer coefficient as depicted by eq 15a. The basic relationship (eq 15) was obtained for nonreacting packed-bed systems and a correction factor, \(\psi\), has to be introduced for reacting systems, which is usually much smaller than 1.0. Hobbs et al. adopted the value of \(\psi = 0.1\) for a coal gasifier based on the data introduced by Lowry. But there was no solid evidence on the exact value for \(\psi\) in the case of countercurrent char gasification. In this study, a range of \(\psi\) from 0.02 to 0.2 has been investigated and the effects are shown in Figure 6.

Figure 6a shows the calculated solid temperature at 20 mm above the grate as well as the gasification rate as a function of air velocity for different levels of \(\psi\). It is seen that a higher value of \(\psi\) results in higher solid temperatures than does a smaller value of \(\psi\), and the temperature gap increases with increasing air velocity. The maximum temperature difference can be up to 100 °C. This is explained in this way: the gas temperature is around 200 °C higher than the solid temperature in the reaction zone (see Figures 3b and 4a); at a higher \(\psi\), gas-to-solid heat transfer is intensified so that the solid absorbs more heat from the gas, and its temperature is raised. The corresponding gasification rate is enhanced as a result of the higher solid temperature. The maximum value of \(\psi\) (0.20) produces a gasifying rate 10% higher than does the minimum value of \(\psi\) (0.02).

The effect of gas-to-solid heat transfer is more significant for a molar ratio of CO to CO\(_2\) in the producer gas than for the gasification rate, as demonstrated in Figure 6b. A higher value of \(\psi\), hence stronger heat coupling between the two phases, results in more CO in the producer gas, and the effect is magnified as air velocity increases. It is seen that the results with \(\psi = 0.20\) best match the experimental results, while a much lower \(\psi\) (0.02) underpredicts the CO concentration by up to 50%.

**Effect of Gas Diffusion through the Ash Layer.** As depicted in eq 20a, the carbon-core recession factor, \(\eta\), is an important model parameter. For the oxidizing reactant (either O\(_2\) or CO\(_2\)) to reach the carbon layer inside a particle, the reactant has to penetrate the ash layer surrounding the carbon core by molecular diffusion, and the diffusion rate is defined by eq 20. When

## Page 9

carbon is lost from the particle mass, as is left. The carbon core can recede inward leaving an outer layer of ash \((\eta = 1)\) which acts as a barrier against \(\text{O}_2\) or \(\text{CO}_2\) penetration into the particle, or the ash layer comes off the particle, leaving the fresh carbon core exposed to the oxidizing reactants \((\eta = 0)\). The particles can also behave in an intermediate way \((0 < \eta < 1)\), i.e., only part of the ash comes off the particle as the reactions proceeds. In this work, three values of \(\eta\) are investigated, 0, 0.5, and 1.0, and the results are shown in Figure 7.

It is seen that, for the three levels of \(\eta\), the solid temperatures in the reaction zone (marked at 20 mm above the grate) are only slightly different, being no more than \(20^\circ \text{C}\) different (Figure 7a). Surprisingly, however, the case for full carbon-core recession \((\eta = 1)\) results in the highest solid temperature, and the case for no carbon-core recession \((\eta = 0)\), the lowest solid temperature. This can be explained in this way: full carbon-core recession tends to prohibit \(\text{O}_2\) or \(\text{CO}_2\) from reaching the carbon layer, so the reaction rate is reduced, reducing CO production from the combustion reaction (R1). This would shift the stoichiometry for the gas-phase oxidation of CO so that a higher combustion temperature is reached in the gas-phase, which then increases the solid temperature.

The effect on the gasification rate is very small, though, no more than 3%, and the case for \(\eta = 0\) results in a slightly higher gasifying rate than \(\eta = 1\).

A stronger effect is observed for the molar ratio of CO to \(\text{CO}_2\) in the producer gas, however (Figure 7b). The full carbon-core recession case \((\eta = 1)\) produces much lower CO in the exiting gases than it does in the other two cases. This is reasonable because less CO is produced as a consequence of the falling reaction rate, making more \(\text{O}_2\) to convert CO into \(\text{CO}_2\). The difference between \(\eta = 0\) and \(\eta = 0.5\) is not significant.

**Effect of Heat Loss through the Wall.** The effect of heat loss through the wall is shown in Figure 8. Two cases are compared: no heat loss through the wall and a fixed wall temperature of 873 K, which is thought to represent the actual situation in the experiments. It is seen that the solid temperatures in the reaction zone are \(120^\circ \text{C}\) higher on average when there is no heat lost through the side wall. The effect of this on the gasification rate is a \(7-15\%\) increase compared to the case where heat is lost through the wall. For the molar ratio of CO to \(\text{CO}_2\) in the producer gas, the level is nearly doubled when there is no heat loss through the wall.

**Discussion**

Calculations reveal that there is a significant difference between the gas-phase and solid-phase temperatures inside the reaction zone and the gas temperature is around \(200^\circ \text{C}\) higher than the solid temperature. This is consistent with the work of Hobbs et al.\(^3\) with coal gasification but contrary to the prediction of Blasi\(^4\) where the solid-phase temperature was shown to be several hundred degrees lower than the gas-phase temperature. The reason lies in the assumption about the compositions of products in the heterogeneous combustion reaction (R1). Blasi actually assumed that the heterogeneous reaction only produces \(\text{CO}_2\) so that a higher reaction heat is absorbed by the solid-phase, while Hobbs et al. assumed CO to be the only product.

## Page 10

in the combustion reaction so that a lower reaction heat is absorbed by the solid-phase. In this work, the equation (eq 17) presented by Arther<sup>24</sup> on the ratio of CO to CO<sub>2</sub> in the combustion products is employed, which is temperature-dependent, and Figure 3c shows that CO/CO<sub>2</sub> ranges from 8 to 20 in the reaction zone.

Calculations reveal that the gasifying reaction of carbon by CO<sub>2</sub> (R2) is negligible compared to the combusting reaction by O<sub>2</sub> (R1). The results of Blasi<sup>4</sup> also showed that the gasification rate of carbon by CO<sub>2</sub> is only one-tenth of the combustion rate by O<sub>2</sub>. But Hobbs et al.<sup>3</sup> reported those two rates roughly at the same level. This can be explained by the temperature level in the reaction zone. In Hobbs’s case, the temperature ranges from 1400 to 2000 K, much higher than 1100–1500 K in this work and 1000–1200 K in Blasi’s case. The activation energy of the gasifying reaction (R2) is much higher than that of the combustion reaction (R1), so that the gasifying reaction only becomes significant at high temperatures.

Dependence on the air velocity of the gasification rate as well as the CO/CO<sub>2</sub> ratio in the producer gas has useful implications to practical operations. A higher air velocity is therefore desired for better quality gasification processes. Additional calculations (not shown) indicate that doubling the value of the air velocity from the current maximum 160 g m<sup>−2</sup> s<sup>−1</sup> would double the gasification rate and increase the CO/CO<sub>2</sub> ratio in the producer gas by 35%. The bed temperature would rise by around 100 °C.

The gas compositions are sensitive to the reaction constants of the combustion reaction (R1) though variation in those model parameters has little effect on the gasification rate. Hobbs et al.<sup>3</sup> showed that the solid temperature in the reaction zone is sensitive only to the gasification reaction (R2) with CO<sub>2</sub>. The current results complement this earlier work in the lower-temperature range where the combustion reaction with O<sub>2</sub> dominates. This shows that reliable kinetic rate constants are important for both the combustion and gasification reactions if the whole temperature range is to be covered. In this work, an optimized set of kinetic constants for the combustion reaction (R1) is presented which best match the experimental results observed.

The gasification processes depend not only on the kinetic rates but also on the molecular diffusion rate of the gaseous reactants through the ash layer surrounding the carbon core inside a particle, as demonstrated by the variation in the carbon-core recession factor. It shows that full recession of the carbon core against the ash layer produces lower CO in the exiting gases, but the solid-temperature difference resulting from the different recession modes is negligibly small. The latter conclusion is consistent with the results of Hobbs et al.,<sup>3</sup> who, however, did not further check the gas-composition dependence on the carbon-core recession mode.

Heat transfer between the two phases has noticeable impacts on the gasification processes. The heat transfer coefficient in a reacting system is much lower than that corresponding to a nonreacting system, and a correction factor, \(\psi\), is defined as the ratio between the reacting and nonreacting systems. Calculations reveal that stronger coupling between the two phases (larger \(\psi\)) increases the bed temperature, gasification rate, and the CO/CO<sub>2</sub> ratio in the exiting gases, and predictions with a value of 0.2 for \(\psi\) best match the experimental observation. Hobbs et al.<sup>3</sup> tried two levels of \(\psi\), 0.1 and 0.5, in the models and found none of the measured and predicted temperature profiles correspond when \(\psi\) is greater than 0.1. By reasoning, the actual value of \(\psi\) might depend on volume of outward mass flow from the particle, which tends to push the boundary layer off the particle surface, thus, reducing heat exchange between the particle and the external gas flow. For Hobbs’s case, the gasification rate is two times higher and it is not surprising that the best-matching \(\psi\) (0.1) is smaller than the best-matching \(\psi\) of this work (0.2).

**Conclusions**

The gasification processes of char by room-temperature air is affected by not only the kinetics but also the heat and mass transfer between the gas and solid phases, and reliable model parameters are required to predict the correct gasification performance, especially the gas compositions. The following are found:

(1) Increasing air velocity in the tested range increases the gasification rate as well as the CO/CO<sub>2</sub> ratio in the producer gas.

(2) The fitted combustion-reaction activation energy of the tested charcoal is higher than those obtained for other reference fuels.

(3) Increasing the heat transfer coefficient between solid particles and gas flow increases the bed temperature and, therefore, the quality of the producer gas by producing more CO.

(4) Differing assumptions about the ash-layer structure around a burning particle have an effect on the CO/CO<sub>2</sub> ratio but not on the temperature and gasification rate.

(5) The producer-gas CO/CO<sub>2</sub> ratio can be significantly increased if no heat loss through the side-wall is assumed in the model.

**Acknowledgment.** The authors thank the UK Engineering and Physical Sciences Research Council (EPSRC) for the financial support of this project.

**Nomenclature**

\(A_p\) = external particle surface area, m<sup>2</sup> m<sup>−3</sup>
\(C\) = constant; molar fractions of species (fuel, oxygen, fixed carbon), kmol m<sup>−3</sup>
\(C\) = fixed carbon fraction
\(C_0\) = fixed carbon fraction in fresh fuel
\(C_{\text{mix}}\) = constant for mixing rate of gaseous fuel with oxygen from under-grate air
\(D_{ig}\) = molecular diffusion coefficient, dispersion coefficients of the species \(\mathbf{Y}_{ig}\), m<sup>2</sup> s<sup>−1</sup>
\(D_{\text{eff}}\) = effective diffusivity of gases in developing ash layer, m<sup>2</sup> s<sup>−1</sup>
\(d_p\) = particle diameter, m
\(d_{\text{pore}}\) = pore diameter in particle, m
\(E^0\) = effective diffusion coefficient, m<sup>2</sup> s<sup>−1</sup>
\(F\) = remaining fraction of carbon in char
\(I\) = radiation heat flux, W m<sup>−2</sup>
\(H_g\) = gas enthalpy, J kg<sup>−1</sup>
\(H_s\) = solid-phase enthalpy, J kg<sup>−1</sup>
\(h_s'\) = convective heat transfer coefficient between solid and gas, W m<sup>−2</sup> K<sup>−1</sup>
\(k_a\) = absorption coefficient of radiation, m<sup>−1</sup>
\(k_s\) = scattering coefficient of radiation, m<sup>−1</sup>
\(k_r\) = Arrhenius rate constant, m s<sup>−1</sup>
\(k_m\) = molecular diffusion rate, m s<sup>−1</sup>
\(k_{\text{eff}}\) = diffusion rate through ash layer, m s<sup>−1</sup>
\(M\) = moisture fraction in solid
\(M_0\) = initial moisture fraction in solid
\(M_{\text{wp}}\) = molecular weight of species, kg kmol<sup>−1</sup>
\(Nu\) = Nusselt number, dimensionless
\(p_g\) = gas pressure, Pa

## Page 11

Pr = Prandtl number, dimensionless  
\(Q_h = \text{heat loss/gain of the gases, W m}^{-3}\)  
\(Q_{sh} = \text{thermal source term for solid phase, W m}^{-3}\)  
\(q_t = \text{radiative heat flux, W m}^{-2}\)  
\(r = \text{reaction rate of char, kg m}^{-3} \text{s}^{-1}\); carbon-core radius during char gasification, m  
\(r_0 = \text{char particle radius during gasification, m}\)  
\(Re = \text{Reynolds number, dimensionless}\)  
\(S = \text{stoichiometric coefficient for gasification reactions}\)  
\(S_a = \text{particle surface area, m}^2\)  
\(S_{sg} = \text{conversion rate from solid to gases due to evaporation, devolatilization, and char burning, kg m}^{-3} \text{s}^{-1}\)  
\(S_{yig} = \text{mass sources due to evaporation, devolatilization, and combustion, kg m}^{-3} \text{s}^{-1}\)  
\(S_{ys} = \text{source term, kg m}^{-3} \text{s}^{-1}\)  
\(Sc = \text{Schmidt number, dimensionless}\)  
\(Sh = \text{Sherwood number, dimensionless}\)  
\(t = \text{time instant, s}\)  
\(T_g = \text{gas temperature, K}\)  
\(T_s = \text{solid temperature, K}\)  
\(T_{s0} = \text{solid temperature at the particle surface, K}\)  
\(V_g = \text{superficial gas velocity (vector), m s}^{-1}\)  
\(V_m = \text{volatile matter in solid}\)  
\(V_{M0} = \text{initial volatile matter in solid}\)  
\(v_s = \text{stoichiometric coefficient}\)  
\(X_{O_2} = \text{molar fraction of oxygen}\)  
\(X_{CO_2} = \text{molar fraction of CO}_2\)  
\(X_{CARB} = \text{mass fraction of carbon in char}\)  
\(Y_{ig} = \text{mass fractions of gaseous compositions (CO, CO}_2, O_2, CH_4, H}_2, \text{etc.})\)  
\(Y_{is} = \text{mass fractions of particle compositions (moisture, volatile, fixed carbon, and ash)}\)  

### Greek Letters

\(\eta = \text{carbon core recession factor}\)  
\(\epsilon_p = \text{solid emissivity}\)  
\(\sigma_h = \text{Boltzmann radiation constant, 5.86} \times 10^{-8} \text{ W m}^{-2} \text{ K}^{-4}\)  
\(\phi = \text{void fraction in the bed}\)  
\(\phi_{ash} = \text{void fraction in the developing ash layer}\)  
\(\epsilon_p = \text{porosity inside a particle}\)  
\(\epsilon_{rad} = \text{emissivity of pores inside a particle}\)  
\(\rho_g = \text{gas density, kg m}^{-3}\)  
\(\rho_s = \text{solid bulk density in the bed, kg m}^{-3}\)  
\(\kappa = \text{permissivity of the packed bed}\)  
\(\lambda_c = \text{thermal conductivity of char, W m}^{-1} \text{ K}^{-1}\)  
\(\lambda_g = \text{thermal dispersion coefficient, W m}^{-1} \text{ K}^{-1}\)  
\(\lambda_s = \text{solid-phase thermal conductivity in bed, W m}^{-1} \text{ K}^{-1}\)  
\(\mu = \text{gas viscosity, kg m s}^{-1}\); ratio of the current to the initial biomass mass  
\(\psi = \text{factor for gas–solid heat transfer coefficient in reacting packed-bed systems}\)  

### Subscripts

\(i = \text{index for species and reactions}\)  
EF060036Y

