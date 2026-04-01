## Page 1

# Numerical Simulation of Combustion Characteristics in a Small-Scale Biomass Chain Grate Furnace under Different Primary Air Conditions

Yucong Jin, NianNian Liu, Xiaohai Wei, Hao Chen, Jiyi Luan, Dongwei Shao, Ping Han, and Nuoyan Chen

**Cite This:** ACS Omega 2025, 10, 23775–23790

**ACCESS |** Metrics & More

**Article Recommendations**

**ABSTRACT:** A small-scale biomass chain grate boiler utilizing biomass as fuel plays a pivotal role in enhancing combustion efficiency and reducing emissions, directly contributing to energy conservation and emission reduction. This study employs FLIC-FLUENT to develop a multiphysics coupled model for the solid-phase combustion on the grate and gas-phase combustion in the furnace of a small-scale biomass chain grate boiler. The model enables the simulation of gas-side processes of the small-scale biomass boiler. By varying the primary air distribution strategy, the study examines the combustion characteristics and pollutant emissions, providing theoretical insights for energy conservation and emission reduction. The results indicate that the optimized primary air distribution stabilized the furnace temperature distribution and reduced \(\text{NO}_x\) emissions. Although the solid-phase bed burnout rate under design air distribution is 80.44%, which is lower than 82.94% under delayed air distribution and 85.19% under uniform air distribution, it is still fully acceptable for a small-scale biomass boiler. Meanwhile, the peak bed temperature rises to 1531.5 K. Additionally, under the design air distribution, the furnace temperature distribution remains stable, reducing temperature deviations on the heat exchange surfaces and enhancing boiler safety. Finally, the optimized oxygen distribution leads to a reduction in \(\text{NO}\) concentration at the outlet from 143.79 mg/m\(^3\) (at 9% \(\text{O}_2\)) with uniform air distribution and 148.61 mg/m\(^3\) with delayed air distribution to 129.79 mg/m\(^3\).

**1. INTRODUCTION**

Amid the growing global energy demand and escalating environmental challenges, biomass has garnered significant attention as a renewable energy source. Not only is biomass less prone to depletion, but it also plays a crucial role in protecting and improving ecological environments. Staged combustion is a technique used to burn biomass fuel for energy production. A biomass chain grate furnace, as a typical staged combustion boiler, is widely used due to its fuel flexibility. However, its relatively low combustion efficiency and high emissions are often points of criticism. Therefore, enhancing the combustion efficiency and reducing emissions of biomass chain grate furnaces are of paramount importance. Current research on biomass chain grate furnaces primarily focuses on improving furnace structure and investigating the combustion characteristics of biomass fuels, aiming to optimize combustion efficiency and reduce pollutant emissions.

Wang et al. conducted a systematic analysis of boiler types and identified the optimal scheme for modifying the heat exchange surfaces of boilers, aiming to significantly increase steam temperature. They proposed a cost-effective high-temperature

**Figure 1.** Bed volume change.

**Received:** March 31, 2025  
**Revised:** May 12, 2025  
**Accepted:** May 20, 2025  
**Published:** May 29, 2025

## Page 2

retrofit scheme to improve boiler thermal efficiency. In addition, Wang's team studied the denitrification efficiency of boilers using selective catalytic reduction (SCR). They incorporated deep learning techniques, developing a predictive method based on the random forest (RF) algorithm and a lightweight convolutional neural network (CNN) to forecast NO\(_x\) emissions at the SCR inlet. This approach provides valuable assistance in optimizing emission control in biomass chain grate furnaces. Arromdee and Ninduangdee discovered that the combustion reactivity of biomass pellets was lower than that of raw biomass. This was indicated by higher peak, ignition, and burnout temperatures and lower overall performance index values. The activation energy of biomass pellets was found to be higher than that of raw biomass, suggesting that biomass pellets require more energy, higher temperatures, and longer combustion times for complete combustion. This positions biomass pellets as a potential alternative fuel for sustainable energy production. Jia utilized thermogravimetric analysis (TGA) to study the combustion characteristics of five types of biomass pellets and calculated a comprehensive combustion characteristic index (S). Using the Arrhenius equation and the Coats–Redfern method, they analyzed the combustion kinetics of these five types of biomass pellets, determining activation energies and pre-exponential factors over different temperature ranges. These findings have the potential for further application in biomass pellet fuel development. Liu et al. investigated the pyrolysis and combustion characteristics of biomass fuels, with a particular focus on self-heating biomass pellets. They identified that the primary reaction stages of biomass pyrolysis and combustion occurred between 170–400 and 180–530 °C, respectively. As the heating rate increased, the TGA and DTG curves shifted to higher temperatures, with the activation energy for the char combustion stage being higher than that for the volatile matter devolatilization stage. These results provide crucial data to support the development of biomass storage technologies and the safe production of biomass pellets.

In the area of numerical simulation for biomass boilers, Thunnan and Johansson developed a generalized model for fuel combustion on a fixed grate, simplifying biomass fuel pellets as uniformly placed spherical particles. Due to the gaps between the spherical particles, the governing equations were divided into two distinct forms for the solid and gas phases. They investigated the influence of fuel particle size and other properties on the combustion behavior in a staged combustion model. The simulation results were consistent with experimental data. Kar proposed a one-dimensional numerical combustion model called the "Walking-column" method, which considers the energy equations for the gas–solid two-phase flow and the heat transfer between the two phases. The temperature and supply rate of the air were found to significantly affect the bed combustion process. This model provides boundary conditions for computational fluid dynamics (CFD) analysis at the inlet. Yang et al. analyzed the distribution characteristics of the bed layer, defining it as solid-phase grids, boundary grids, and gas-phase grids. They developed continuity equations, momentum equations, and energy equations for each phase and introduced a two-dimensional boiler combustion simulation software, FLIC. This software can simulate the combustion of biomass and solid waste, providing a comprehensive analysis of the combustion issues in mechanical grate boilers. The software also accurately describes the reaction mechanisms and the mixing rate of the volatiles with the primary air. The model outputs temperature and char distribution within the combustion layer and relates reaction rates and the volatile gas release with grate length, thereby quantifying the variation of the bed's volumetric thermal load, as shown in Figure 1.

Wang et al. conducted a numerical study on the combustion characteristics and pollutant emissions of a single biomass particle during transient oxygen combustion. They explored the combustion process of biomass particles under varying oxygen concentrations, finding that oxygen concentration significantly affects both combustion efficiency and pollutant emissions. An optimal oxygen concentration enhances combustion efficiency, while excessively high levels can increase NO\(_x\) emissions. Thus, controlling oxygen concentration and temperature fluctuations during combustion is key to reducing pollutant emissions. Zadravec et al. used CFD models to simulate the combustion of wood pellets in biomass boilers, considering the gas–solid two-phase flow, combustion reactions, and pyrolysis processes. They proposed an air staging method that can effectively optimize the combustion of wood pellets in biomass boilers, providing a theoretical basis for the design and optimization of pellet-fired biomass boilers. A Swedish research team studied the computational fluid dynamics (CFD) analysis of biomass boilers, focusing on the combustion process of biomass volatiles. Through CFD modeling, they analyzed the temperature, velocity, and species concentration fields within the boiler. These results were used to analyze and optimize the combustion process. The study demonstrated that optimizing the secondary air flow and operational conditions of the boiler can improve the mixing of gases and combustion air, thereby reducing pollutant emissions. Recent research by Su et al. focused on a 130 t/h large-scale biomass grate boiler, evaluating the applicability of three gas-phase reaction models (EDM, FR/ED, and EDC) for precise modeling of grate boilers. Using the most suitable model (FR/ED), they further simulated and quantified the impact of primary air distribution along the grate length on the combustion behavior of the fuel bed and dilute phase, offering valuable theoretical guidance for the modeling and optimization of grate boilers and the design of novel grate boilers. Su and Fang also developed a comprehensive three-dimensional integrated model to accurately predict the entire combustion process of biomass grate boilers. Using the Euler–Lagrange approach, the model addressed homogeneous and heterogeneous reactions occurring in the furnace and bed, considering the diversity and complexity of biomass particles. The model's reliability was validated through various measurements and field observations. It effectively solved the coupled gas–solid modeling problem, facilitating real-time interactions between intense heat and mass transfer between the furnace and bed. The model can predict the distribution of key parameters along the grate width, offering a new method for calculating fly ash particles in biomass grate boilers. Furthermore, Su and Fang used a DPM model to develop a three-dimensional (3D) full-scale integrated model for simulating a grate boiler with four vibrating grates corresponding to four separate fuel inlets. This model directly and synchronously couples the gas-phase and solid-phase combustion processes. The Ergun model was used to account for flow resistance in the thick bed and was applied as a source term in the momentum equation. After verifying the integrated model's reliability with comprehensive experimental data collected on-site, an optimization strategy was proposed to address the uneven distribution of fuel along the grate width, aiming to achieve complete combustion and low NO\(_x\) emissions.

## Page 3

Table 1. Solid-Phase Chemical Reactions and Kinetic Parameters

| reaction stage | chemical reactions | rate |
|---------------|-------------------|------|
| volatile analysis reveals | waste → volatile(CH4, CO, CO2, H2O, etc) + char | \( R_{vol} = \rho_{vol}(C_{vol,s} - C_{vol,g})A_{vol} \exp \left( -\frac{E_{vol}}{RT_s} \right) \) |
| coke combustion | \( C(s) + \alpha O_2 \rightarrow 2(1 - \alpha)CO + (2\alpha - 1)CO_2 \) | \( R_C = \frac{P_{O_2}}{\frac{1}{k_c} + \frac{1}{k_d}} \) |

The aforementioned studies primarily focus on improvements to boiler structure, the combustion characteristics of biomass fuels, and the use of numerical simulation techniques to propose and validate a series of optimization strategies aimed at improving combustion efficiency and reducing pollutant emissions. Building upon the work of these scholars, this study uses the multiphysics coupling model in FLIC-FLUENT to simulate the gas-side processes of a small-scale biomass chain grate furnace. This approach allows for the analysis of bed-layer Eulerian field data including temperature and species concentrations. Under identical primary and secondary air conditions, the study explores the effects of various primary air distribution strategies on different aspects of combustion in the small-scale biomass chain grate furnace. These aspects include the solid-phase bed burnout rate, flow field distribution, temperature distribution, concentration field distribution, and the \( NO_x \) concentration at the outlet. In contrast to the previously mentioned 130 t/h large-scale biomass grate furnace, the focus of this study is a 1.05 t/h small-scale biomass chain grate furnace. Compared to large-scale biomass chain grate furnaces, small-scale furnaces have a significantly lower proportion of radiant heat transfer within the furnace. Consequently, there are notable differences in the iterative calculation approach for this type of furnace. The goal of this work is to provide valuable theoretical support for the future optimization of primary air distribution in small-scale biomass chain grate furnaces.

2. OVERVIEW OF THE 1.05 T/H BIOMASS CHAIN GRATE FURNACE

This study focuses on a biomass chain grate boiler, model CWL1.05-85-65-S, as shown in Figure 2.

The boiler has a rated evaporation capacity of 1.05 t/h. Using the calorific value-to-energy conversion formula, the power output is approximately 0.7 MW. The maximum outlet water temperature is 85 °C, and the return water temperature is 65 °C. Compared to coal-fired boilers, biomass boilers require a longer

## Page 4

Table 2. Gas-Phase Chemical Reactions and Kinetic Parameters

| chemical reactions | pre-exponential factor | activation energy | rate coefficients |
|-------------------|------------------------|------------------|------------------|
| \( \text{CH}_4 + 1.5\text{O}_2 \rightarrow \text{CO} + 2\text{H}_2\text{O} \) | \( 5.012 \times 10^{11} \) | \( 2.000 \times 10^8 \) | \([\text{CH}_4]:0.7; [\text{O}_2]:0.8\) |
| \( \text{CO} + 0.5\text{O}_2 \rightarrow \text{CO}_2 \) | \( 2.239 \times 10^{12} \) | \( 1.702 \times 10^8 \) | \([\text{CO}]:1; [\text{O}_2]:0.25\) |
| \( \text{H}_2 + 0.5\text{O}_2 \rightarrow \text{H}_2\text{O} \) | \( 9.870 \times 10^8 \) | \( 3.100 \times 10^7 \) | \([\text{H}_2]:1; [\text{O}_2]:0.5\) |

Figure 3. Dimensions of the perspective view of the front elevation of the biomass chain furnace.

furnace high-temperature zone and a larger furnace volume due to the lower calorific value and longer combustion time of biomass fuel. Three thermocouples are inserted into the bed layer to measure the temperature at the fuel layer surface. Additionally, one thermocouple is placed at the throat to measure the temperature at the throat section after secondary air is introduced. The grate bars feature certain porosity to allow primary air to flow from below the grate upward into the furnace, ensuring contact with the fuel. The secondary air enters the furnace through the side walls of the throat, aiming to increase the turbulence kinetic energy of the air flow within the furnace. This action extends the flue gas residence time and ensures thorough mixing for the oxidation—reduction reactions to occur.

3. MATHEMATICAL PHYSICAL MODELING

3.1. Physical Modeling Assumptions. The combustion process occurring on the fuel bed is simulated using FLIC.

During solid-phase combustion, the fuel undergoes a series of complex physicochemical transformations, with intense heat and mass exchange occurring between the fuel and the primary air. Several reasonable assumptions and simplifications were made during the simulation process, which are as follows: (1) Fuel particles as porous media: The biomass particles on the bed are treated as a homogeneous porous medium with uniform particle size. Throughout the combustion process, the porosity remains constant, and the internal structure of the particles is assumed to be isothermal and adiabatic. (2) Composition of biomass particles: The biomass particles are composed only of moisture, volatiles, fixed carbon, and ash. The combustion process on the grate involves several stages, including drying, volatile release, gas combustion, and char combustion. The gases released from the grate are composed of \( \text{CH}_4, \text{CO}, \text{H}_2, \text{CO}_2, \text{H}_2\text{O}, \) and \( \text{NO} \) (with intermediate products including \( \text{NH}_3 \) and \( \text{HCN} \)). (3) Simplified directional changes: Only the movement of biomass particles in the direction of the grate motion and the variation in bed thickness are considered. (4) Exclusions in the model: The model excludes particle fragmentation, ash slagging, and melting during combustion. The gas is treated as an ideal gas, and the presence of fly ash particles is neglected. Only the gas phase is considered to leave the bed, with no solid particles involved in the outflow. The key physical models incorporated in this study include moisture evaporation, volatile release, and char combustion models. The description of the moisture evaporation model is as follows: After the biomass particles enter the grate, they are heated by the flue gas, radiation from the furnace walls, and primary air. The moisture in the biomass particles evaporates, and the evaporation rate can be expressed as follows

\[
\begin{align*}
R_{\text{evp}} &= A_s h_s (C_{w,s} - C_{w,g}) \quad T_s < 100 \, ^\circ \text{C} \\
R_{\text{evp}} &= \frac{Q_{\text{cr}}}{H_{\text{evp}}} \quad T_s \geq 100 \, ^\circ \text{C}
\end{align*}
\]

## Page 5

Table 3. Combustion Characteristic Parameters of Soybean Straw Particles

| fuel | proximate analysis (wt %) | elemental analysis (wt %) |
|------|-----------------------------|-----------------------------|
|      | \(M_{ar}\) | \(V_{ar}\) | \(A_{ar}\) | \(FC_{ar}\) | \(C_{ar}\) | \(H_{ar}\) | \(O_{ar}\) | \(N_{ar}\) | \(S_{ar}\) | net calorific power (KJ/kg) |
| soybean straw particles | 8.79 | 69.91 | 4.93 | 16.37 | 38.4 | 6.2 | 40.86 | 0.64 | 0.18 | 15,225 |

Table 4. Primary Air Distribution Scheme

| scheme | first wind chamber (%) | second wind chamber (%) | third wind chamber (%) | fourth wind chamber (%) |
|--------|--------------------------|---------------------------|---------------------------|-----------------------------|
| case 1 (design air distribution) | 10 | 60 | 20 | 10 |
| case 2 (uniform air distribution) | 25 | 25 | 25 | 25 |
| case 3 (delayed air distribution) | 10 | 50 | 30 | 10 |

Figure 5. Grid division.

where \(R_{evp}\) represents the moisture evaporation rate, in kg/(m\(^3\)·s); \(A_s\) represents the surface area of the biomass particles, in m\(^2\); \(h_s\) represents the gas–solid convective mass transfer coefficient, in m/s; \(C_{ws}\) represents the moisture concentration in the solid phase, in kg/m\(^3\); \(C_{w,g}\) represents the moisture concentration in the gas phase, in kg/m\(^3\); \(Q_{cr}\) represents the heat absorbed by the biomass particles, including convective and radiative heat transfer; and \(H_{evp}\) represents the latent heat of moisture evaporation, in J/kg.

Table 1 provides the chemical reactions and kinetic parameters for the volatile analysis and coke combustion model.

In the table, \(C_{vols}\) is the concentration of volatiles in the solid particles in kg/m\(^3\), \(C_{vol,g}\) is the concentration of volatiles in the gas phase in kg/m\(^3\), \(R\) is the universal gas constant, 8.3145 kJ/(mol·K), \(T_s\) is the solid temperature in K, \(A_{vol}\) is the pre-exponential factor, with a value of \(5.16 \times 10^6\) 1/s, \(E_{vol}\) is the activation energy, with a value of 10,700 J/mol. \(R_c\) is the coke combustion reaction rate in kg/(m\(^3\)·s), \(P_{O_2}\) is the oxygen partial pressure in Pa, \(k_c\) is the chemical kinetics rate constant in kg/(m\(^2\)·s·kPa), and \(k_d\) is the diffusion rate constant, in kg/(m\(^2\)·s·kPa).

For the gas-phase combustion, simulations are conducted using the computational fluid dynamics (CFD) software FLUENT, with a detailed analysis of the \(NO_x\) formation and reduction processes. Due to the turbulent nature of the gas within the furnace and the small diameter of the secondary air ducts, which result in high-velocity jets, the SST \(k-\omega\) model is employed. This model is particularly effective in simulating high-velocity jets, as it combines the near-wall accuracy of the \(k-\omega\) model with the stability of the \(k-\epsilon\) model in regions far from the wall. The turbulence–chemistry interaction was modeled using the finite-rate/Eddy dissipation model (FR/EDM) in FLUENT. This hybrid approach assumes that the reaction rate in turbulent flames is governed by the slower of two competing mechanisms: (1) Arrhenius kinetics (finite-rate chemistry) and (2) turbulent mixing rates (eddy dissipation). In high-temperature zones with intense turbulence (e.g., near the burner and flame stabilization regions), the characteristic time scale of eddy dissipation is typically shorter than the chemical time scale, leading to turbulence-dominated combustion regimes. This implies that the gas-phase reactions in such regions are primarily limited by turbulent mixing rather than kinetic rates, with the relevant chemical reactions and reaction kinetics parameters provided in Table 2. The radiation model utilizes the P1 radiation model, which accounts for scattering and particle effects. This model is particularly suitable for geometries with high optical thickness and complex structures, as it captures both radiative heat transfer within various parts of the furnace and the radiation interactions between particles. The temperature of the water-cooled walls, membrane walls, and furnace arch is set to 443 K.

The emission of \(NO_x\) is a key parameter in the simulations presented in this study, with the modeling approach utilizing the pollutant models incorporated in both FLIC and FLUENT. The formation mechanism of \(NO_x\) is primarily considered in two forms: fuel-bound nitrogen and thermal nitrogen. For fuel-bound nitrogen, the HCN mechanism for \(NO_x\) conversion is applied. This assumes that all nitrogen in the char from biomass fuel is converted into \(NO_x\) with the intermediate products of volatile-N, \(NH_3\), and HCN being set in a ratio of 9:1. The generation and reduction rates of \(NO_x\) are calculated using the De Soete model. Once the devolatilization process is completed, the nitrogen in the char continues to be oxidized to \(NO\) through a heterogeneous reaction, with the oxidation rate being directly proportional to the combustion rate of the char. The proportionality constant is related to the carbon and nitrogen content of the char. Its reaction pathways and process equations are as follows:

\[
S_{char,HCN} = 0 \tag{3}
\]

## Page 6

(a) Average temperature validation cross-section

Figure 6. Grid independence verification.

(b) Cross-sectional average temperature

Figure 7. FLIC/FLUENT combined simulation method.\(^{31}\)

\[
S_{\text{char, HCN}} = \frac{S_{\text{C}} Y_{\text{N, char}} M_{\text{w, NO}}}{M_{\text{w, N}} V} \tag{4}
\]

For thermal nitrogen, the concentrations of O and OH radicals are calculated based on the primary combustion products (O\(_2\), H\(_2\)O, CO\(_2\)) and local temperature using equilibrium relationships

\[
[O] = K_O(T)[O_2]^{1/2}, [OH] = K_{OH}(T)[H_2O]^{1/2}[O_2]^{1/4} \tag{5}
\]

where \(K_O(T)\) and \(K_{OH}(T)\) represent the temperature-dependent equilibrium constants.

For the N and H radicals, the quasi-steady-state approximation is applied based on the Zeldovich mechanism, described by the following equation\(^{27}\)

\[
[O] = K_O(T)[O_2]^{1/2}, [OH] = K_{OH}(T)[H_2O]^{1/2}[O_2]^{1/4} \tag{5}
\]

where \(K_O(T)\) and \(K_{OH}(T)\) represent the temperature-dependent equilibrium constants.

For the N and H radicals, the quasi-steady-state approximation is applied based on the Zeldovich mechanism, described by the following equation\(^{27}\)

## Page 7

Figure 8. Coordinate Setup for FLUENT modeling.

\[
\begin{align*}
N_2 + O &\equiv N + NO, N + O_2 \equiv O + NO, N + OH \\
&\equiv H + NO
\end{align*}
\tag{6}
\]

\[
\frac{d[NO]}{dt} = k_{f,1}[O][N_2] + k_{f,2}[N][O_2] + k_{f,3}[N][OH] \\
- k_{r,1}[NO][N] - k_{r,2}[NO][O] - k_{r,3}[NO][H]
\tag{7}
\]

where \( k_{f,1} = 1.8 \times 10^8 \text{e}^{-38370/T} \), \( k_{r,1} = 3.8 \times 10^7 \text{e}^{-425/T} \), \( k_{f,2} = 1.8 \times 10^4 \text{T} \text{e}^{-4680/T} \), \( k_{r,2} = 3.81 \times 10^3 \text{T} \text{e}^{-20820/T} \), \( k_{f,3} = 7.1 \times 10^7 \text{e}^{-450/T} \), and \( k_{r,3} = 1.7 \times 10^8 \text{e}^{-24560/T} \).

3.2. Numerical Modeling. Fundamental conservation equations:

The biomass bed is considered a porous medium, with the solid phase composed of biomass particles and the gas phase consisting of air-filled voids between the biomass particles.28

Continuity equation:

Gas phase

\[
\frac{\partial(\rho_g \varphi)}{\partial t} + \nabla \cdot (\rho_g \varphi V_g) = S_{sg}
\tag{8}
\]

Solid phase

\[
\frac{\partial}{\partial t} (\rho_s (1 - \varphi)) + \nabla \cdot (\rho_s (1 - \varphi) V_s) = S_s
\tag{9}
\]

where \(\varphi\) is the bed porosity; \(\rho_g\) is the gas-phase density in \(\text{kg/m}^3\); \(\rho_s\) is the solid-phase density in \(\text{kg/m}^3\); \(V_g\) is the gas-phase velocity in \(\text{m/s}\); \(V_s\) is the solid-phase velocity in \(\text{m/s}\); \(S_s\) is the mass-source term; and \(S_{sg}\) is the mass exchange of gases resulting from evaporation of moisture, release of volatiles, and burning of coke.

Momentum conservation equation:

Gas phase

\[
\frac{\partial}{\partial t} (\rho_g \varphi V_g) + \nabla \cdot (\rho_g \varphi V_g V_g) = -\nabla p_g + F(v)
\tag{10}
\]

Solid phase

\[
\frac{\partial}{\partial t} (\rho_s (1 - \varphi) V_s) + \nabla \cdot (\rho_s (1 - \varphi) V_s V_s) \\
= -\nabla \cdot \sigma - \nabla \cdot \tau + \rho_s (1 - \varphi) g + A
\tag{11}
\]

where \(\rho_g\) is the gas pressure, \(F(\nu)\) is the resistance of solids to fluid flow in a porous medium, calculated by the Ergun equation, \(\sigma\) is the normal stress tensor in the bed, and \(\tau\) is the tangential stress tensor in the bed.

Energy conservation equation:

Gas phase

\[
\frac{\partial(\rho_g \varphi H_g)}{\partial t} + \nabla \cdot (\rho_g \varphi V_g H_g) \\
= \nabla \cdot (\lambda_g \nabla T_g) + S_h h_s (T_s - T_g) + Q_h
\tag{12}
\]

where \(H_g\) is the gas enthalpy, \(T_g\) is the gas temperature, \(S_h\) is the solid surface area, \(h_s\) is the convective heat transfer coefficient between gas and solid phases, \(Q_h\) is the heat exchange, \(\lambda_g\) is the thermal diffusion coefficient consisting of diffusion and turbulence, \(\lambda_g = \lambda_0 + 0.5 d_p V_g \rho_g C_{pg}\) with \(\lambda_0\) being the effective thermal diffusion coefficient, \(d_p\) is the particle size in \(\text{m}\), and \(C_{pg}\) is the specific heat capacity of the gas mixture in \(\text{J/(kg·K)}\).

Solid phase

\[
\frac{\partial(\rho_s (1 - \varphi) H_s)}{\partial t} + \nabla \cdot (\rho_s (1 - \varphi) V_s H_s) \\
= \nabla \cdot (\lambda_s \nabla T_s) + S_h h_s (T_s - T_g) + \nabla \cdot q_t + Q_{sh}
\tag{13}
\]

where \(H_s\) is the solid-phase enthalpy, \(T_s\) is the solid-phase temperature, \(Q_{sh}\) is the solid-phase heat source, \(q_t\) is the radiative heat flux, and \(\lambda_s\) is the effective thermal conductivity of the bed, \(\lambda_s = \lambda_{s0} + \lambda_{sm}\) with \(\lambda_{s0}\) being the thermal conductivity of the solid material and \(\lambda_{sm}\) being the heat transfer due to the random motion of particles.

Transport equation:

Gas phase

\[
\frac{\partial(\rho_g Y_{i,g} \varphi)}{\partial t} + \nabla \cdot (\rho_g \varphi V_g Y_{i,g}) \\
= \nabla \cdot (D_{i,g} \nabla (\rho_g Y_{i,g})) + S_{Y_{i,g}} D_{i,g} \\
= E^0 + 0.5 d_p V_g^1
\tag{14}
\]

Solid phase

\[
\frac{\partial(\rho_s (1 - \varphi) Y_{i,s})}{\partial t} + \nabla \cdot (\rho_s (1 - \varphi) V_s Y_{i,s}) \\
= \nabla \cdot (D_s \nabla (\rho_s (1 - \varphi) Y_{i,s})) + S_{Y_{i,s}}
\tag{15}
\]

Radiative heat transfer

\[
\frac{dT_s}{dx} = -(k_a + k_s) I_s^{-} + \frac{1}{4} K_a E_b \\
+ \frac{1}{4} k_s (I_s^{+} + I_s^{-} + I_s^{+} + I_s^{-})
\tag{16}
\]

where \(k_s = 0\), \(k_a = -\frac{1}{d_p} \ln(\varphi)\).

3.3. Geometrical Model and Boundary Conditions. This section primarily describes the geometric model and mesh generation strategy employed in the numerical simulation of the small-scale biomass chain grate furnace, along with the associated boundary conditions. The key dimensions are

## Page 8

shown in Figure 3: the grate length is 2450 mm, divided into four wind chambers, each with a length of 612.5 mm, which supplies primary air to the furnace. A row of seven secondary air nozzles is positioned on the front arch, with a \(10^\circ\) angle relative to the horizontal plane, while six secondary air nozzles are arranged on the rear arch, also at a \(10^\circ\) angle. The nozzles are spaced 156 mm apart, with a diameter of 25 mm and a wall thickness of 4 mm. Additionally, a row of eight tertiary air nozzles is placed with a spacing of 125 mm, a diameter of 38 mm, and a wall thickness of 4 mm, positioned at a \(60^\circ\) angle to the horizontal plane.

Figure 4 presents the geometric model of the biomass chain grate furnace. The bottom section represents the grate, which also serves as the primary air inlet, with dimensions of 2450 by 900 mm. The upper section corresponds to the furnace outlet, while the remaining space is designated as the fluid domain, where gas-phase reactions and component transport occur.

To solve the various physical models described in Section 3.2, different values are assigned to the respective computational domains. For the solid domain on the grate, the fuel used is soybean straw pellets, with combustion characteristic parameters provided in Table 3. Primary air is supplied from four wind chambers below the grate, following three different configurations, as shown in Table 4. Among these, the “design air distribution” (Case 1) refers to a configuration based on early air distribution. To distinguish this, the term “design air distribution” is consistently used throughout the text. The excess air coefficient is set to 0.95, with the primary air temperature at 293 K, the total fuel flow rate at 193.403 kg/h, and the fuel temperature at 293 K. The grate movement speed is 4.2 m/h.

For the fluid domain within the furnace, the overall excess air coefficient is set to 1.45. The inlet velocity, composition, and initial temperature values are calculated by FLIC. The excess air coefficients for the secondary and tertiary air are both set to 0.5. The secondary air supplied to the front and rear arches is recirculated flue gas, comprising 15% of the flue gas volume, with an oxygen content of 5.66% and a velocity set to 35.8 m/s. The tertiary air, excluding the oxygen content from the secondary air, also has an excess air coefficient of 0.5, with a velocity of 20.7 m/s. The temperature of the water-cooled wall and membrane wall...

## Page 9

is set to 443 K, while the remaining walls are considered isothermal with a temperature of 750 K and a blackness coefficient of 0.8. The furnace outlet pressure is set to \(-20\) Pa. The governing equations are discretized using a second-order upwind scheme, and the calculation is considered converged when the residual reaches \(10^{-6}\). The initial number of iterations is set to 500 steps, with a time step interval of 1.

3.4. Mesh Generation and Independence Verification. The overall model was meshed using FLUENT-MESHING, as shown in Figure 5. The surface mesh size was controlled using the Curvature & Proximity function, while the volume mesh was filled using the poly-hexcore method. Three boundary layer cells were placed near the walls to accurately capture the wall shear stress, ensuring compliance with the turbulence model requirements. Additionally, the grid resolution was refined in the main combustion region, where significant variations in flow and temperature occur. The grid was sufficiently refined to accurately capture the large gradients of physical quantities within these regions.

A total of three different mesh configurations were evaluated to conduct a grid independence study. As shown in Figure 6, the comparison was based on the fact that the average temperature along the furnace height direction in the fluid domain did not exhibit significant variation with an increase in the number of mesh cells. The results show that when using a grid with 1,411,228 cells, the temperature in the burnout region differs significantly from the other two grids. Considering the tradeoff between simulation accuracy and computational cost, a grid system with 1,614,350 cells was chosen for the combustion simulation within the furnace.

3.5. Development of the FLIC-FLUENT Coupling Method. The coupling process is treated as a quasi-steady-state process, primarily involving two aspects of simulation. On the one hand, FLIC is used to model the combustion of biomass on the grate bed layer, while on the other hand, FLUENT simulates the gas-phase reactions within the furnace. As illustrated in Figure 7, the combustion gases and flames released from the bed layer into the furnace space, along with the radiation temperature of the bed layer influenced by the furnace walls, tightly couple these two processes. This study employs these two software tools for coupling, following the steps outlined below:

Step 1: Using actual operating parameters (such as biomass characteristics, primary air flow rate, primary air temperature, grate specifications, grate speed, fuel bed height, and radiation temperature), FLIC software is utilized to calculate the temperature at the top of the bed layer, the velocity of the escaping gases, and the composition of gases released from the bed into the furnace.

Step 2: The results obtained in Step 1 are imported into FLUENT as a Profile file, serving as boundary conditions for simulating the gas-phase combustion within the furnace. The radiation temperature calculated from the gas-phase simulation is then fed back into FLIC as a new boundary condition to update the simulation results for the bed layer.

Step 3: The above two steps are repeated until convergence is achieved, i.e., when the radiation temperature at the top of the bed layer no longer undergoes significant changes.

It is important to note that, compared to large-scale biomass chain grate furnaces, the proportion of radiative heat transfer within the furnace of small-scale biomass chain grate furnaces is much lower. Therefore, when using radiative temperature as an iterative parameter in simulations of small-scale biomass chain grate furnaces, an empirical coefficient must be applied, in contrast to simulations of traditional large-scale biomass furnaces. The range of this empirical coefficient is from 1.1 to 2.9.

In this study, when coupling FLIC and FLUENT to address the coordinate matching issue between the two solvers, as shown in Figure 8, the coordinate system in FLUENT was defined with the midpoint of the front end of the grate as the origin. The direction along the grate was set as the \(x\)-axis, the furnace height direction as the \(y\)-axis, and the outward direction along the grate width as the \(z\)-axis. This setup ensures alignment of the coordinates between the FLIC and FLUENT solvers. Following the iterative coupling strategy mentioned earlier, the results converged after \(4-5\) iterations.

4. RESULTS AND DISCUSSION

Different primary air distribution strategies significantly influence the combustion outcomes of the boiler. Under-standing the evolution of primary air distribution is crucial for the design of air distribution systems in biomass grate furnaces.

4.1. Analysis of FLIC Simulation Results for Solid-Phase Combustion in the Fuel Bed. 4.1.1. Analysis of Temperature Distribution. The temperature distribution of the bed layer under three different primary air distribution methods—design, uniform, and delayed—is shown in Figure 9. The fuel forms a packed bed on the grate with a height of approximately 101.34 mm. Combustion occurs due to radiation from the furnace arch and high-temperature flue gases within the furnace, with the ignition front propagating from top to bottom. The fuel on the grate undergoes three main stages: the moisture evaporation stage, the volatile matter release stage, and the char combustion stage. The variation rates of these three stages are

## Page 10

shown in Figure 10. In this simulation, the first 0.25 m along the grate length represents the moisture evaporation stage, primarily involving fuel dehydration, so there is no significant change in bed height or temperature. From 0.25 m to approximately 1 m corresponds to the volatile release stage, during which the bed height rapidly decreases due to the release of volatile matter, which accounts for 69.91% of the soybean straw particles. As the volatiles are released, the volume decreases rapidly, while the temperature increases sharply, mainly due to the combustion of the released volatiles. Although char combustion begins around 0.625 m, the combustion rate is very slow, with the main high-temperature combustion zone occurring around 0.735 m. This is because the release of volatiles inhibits oxygen diffusion to the char surface, and their combustion consumes a large amount of oxygen. Only when the volatile matter is nearly fully released does the combustion heat from the volatiles enhance radiation within the gas phase of the furnace, providing sufficient oxygen to the char surface and allowing it to burn more vigorously around 0.735 m.

A comparison of the three air distribution methods clearly shows that with the design air distribution, the volatiles are released first, which facilitates ignition in the early stage. However, the release rate only peaks when the char combustion is about to begin, which is similar to the delayed air distribution method. In the case of delayed air distribution, the oxygen supply is mainly concentrated in the third wind chamber (1.225–1.8375 m). Since most of the volatiles have already been released before reaching this chamber, fuel and oxygen are not fully mixed on the grate, leading to incomplete combustion. In contrast, with the uniform air distribution method, the volatile release rate peaks quickly and then decreases gradually, resulting in the longest high-temperature zone. However, because the four wind chambers provide a uniform air supply, the oxygen supply is insufficient when the volatiles are fully released, leading to incomplete combustion. On the other hand, with the design air distribution method, the high-temperature zone is the shortest, and the second wind chamber (0.6125–1.225 m) delivers the most oxygen, ensuring that combustible materials are completely burned in this stage, releasing more heat. As a result, the peak bed temperatures for the three methods are as follows: design air distribution (1531.5 K) > delayed air distribution (1453.6 K) > uniform air distribution (1447.9 K), with the temperatures primarily concentrated in the front-end second wind chamber of the grate. Correspondingly, the char burnout rates for the three methods are as follows: uniform air

Figure 11. Bed gas.

## Page 11

distribution (85.19%) > delayed air distribution (82.94%) > design air distribution (80.44%).

4.1.2. Analysis of the Gas Phase. The gas exit rate, temperature, and species concentration at the top of the bed layer under three primary air distribution strategies—design, uniform, and delayed—are shown in Figure 11. Variations in the primary air distribution significantly affect the gas exit rate at the top of the bed. As illustrated in Figure 11a, the peak gas exit rate occurs at nearly the same moment for all three distribution strategies. The peak rates for each strategy are as follows: design air distribution (1.83 m/s at 0.70 m), delayed air distribution (0.85 m/s at 0.70 m), and uniform air distribution (0.79 m/s at 0.70 m). Compared to the uniform and delayed air distributions, the design air distribution exhibits a notably faster exit rate. This is primarily due to the greater influence of forced convection from the primary air supply, which is most pronounced in the second wind chamber (0.6125–1.225 m), where the highest air volume is supplied. As shown in Figure 9, the high-temperature combustion zone mainly occurs around 0.735 m, which coincides with the peak gas exit rate. The earlier the gases exit, the more intense the combustion will be. This further supports the observed trend in Figure 9, where the peak bed temperature follows the order: design air distribution > delayed air distribution > uniform air distribution. However, a faster gas exit rate could result in a shorter residence time within the furnace. To address this, the ratio of primary air to secondary air must be carefully balanced. Reducing the proportion of primary air while increasing the secondary air flow will enhance the turbulence within the furnace and extend the gas residence time, ultimately improving combustion efficiency.

As observed in Figure 11c,d, combustible gases begin to generate and exit around the 0.25 m mark. The exit time for the design air distribution occurs slightly earlier than that for the uniform and delayed air distribution strategies, which corresponds to the volatile release phase. Moreover, the concentration of combustible gases for the design and delayed air distributions between 0.25 and 0.7 m is significantly higher than that observed under uniform air distribution conditions. Combining this with Figure 11f, it is evident that from 0.7 to 1.5 m, the oxygen concentration for the design air distribution is consistently higher than for the other two conditions. This promotes the complete combustion of these combustible gases in the solid fuel layer, thereby releasing more heat. This effect is reflected in the peak bed temperature values in Figure 9. Additionally, the decrease in combustible gas concentration in the gas-phase space, as shown in Figure 11c,d, results in a corresponding reduction in the peak gas-phase temperature, as indicated in Figure 11b.

## Page 12

For \(NO_x\) comparing Figure 11fg reveals that its concentration is closely related to the oxygen \((O_2)\) concentration. The primary source of \(NO_x\) pollution is fuel-derived, meaning that nitrogen \((N)\) in the biomass is oxidized during combustion to form \(NO_x\). Another source of \(NO_x\) comes from the oxidation of nitrogen \((N_2)\) in the air at temperatures above 1775 K, generating thermal \(NO_x\) or from the oxidation of \(N_2\) by active species like \(CH_x\) in the flue gas, forming prompt \(NO_x\). Prompt \(NO_x\) is generated from the hydrocarbon compounds in the fuel under high-temperature conditions, where \(CH\) radicals react with \(N_2\) molecules in the air, leading to the formation of \(HCN\) compounds. The produced \(HCN\) is then further oxidized to form prompt \(NO_x\). The amount of prompt \(NO_x\) formed is minimal and occurs only under low-oxygen-concentration conditions. Moreover, its formation is not constrained by temperature factors, and prompt \(NO_x\) accounts for less than 5% (by mass) of the total \(NO_x\) emissions. There is good evidence that prompt \(NO_x\) can be formed in a significant quantity in some combustion environments, such as in low-temperature, fuel-rich conditions and where residence times are short. Surface burners, staged combustion systems, and gas turbines can create such conditions. At present, the prompt \(NO_x\) contribution to total \(NO_x\) from stationary combustors is small (such as boilers). Therefore, we have excluded prompt \(NO_x\) from consideration. As for thermal \(NO_x\) such high-temperature conditions exceeding 1775 K generally do not occur during the bed combustion process. Therefore, we only consider fuel \(NO_x\). Specifically, the generation of fuel-derived \(NO_x\) is mainly attributed to the \(NO_x\) precursors formed during the combustion of char and volatile matter, namely, \(HCN\) and \(NH_3\). As a result, between 0.25 and 0.75 m, the gases produced are predominantly \(HCN\) and \(NH_3\).

During this stage, the \(O_2\) concentration is extremely low, while the concentration of reducing pyrolysis gases \((NH_3, HCN, and CO)\) is high. The \(NH_3\) generated in the reducing atmosphere reacts with \(O_2\), preferentially forming \(N_2\) rather than \(NO\). Hence, the \(NO\) concentration remains very low during this phase. From 0.75 to 1.5 m, the \(NO\) concentration increases initially and then decreases. This is because the oxygen concentration rises, forming an oxygen-rich zone. Subsequently, although the oxygen content continues to increase, the volatile matter is almost entirely consumed, and a reducing atmosphere forms again due to the presence of semichar, which adsorbs and reduces \(NO\) to \(N_2\). As a result, the \(NO\) concentration follows this trend. Compared with the uniform and delayed air distribution methods, the design air distribution shows a faster reduction in \(NO\) concentration. As shown in Figure 10, between 0.75 and 1.5 m, the char conversion rate is higher, leading to more semichar, which adsorbs \(NO\) and reduces it to \(N_2\). Therefore, the peak \(NO\) concentration in the solid-phase combustion of the bed follows the following order: uniform air distribution (1152 ppm) > delayed air distribution (1068 ppm) > design air distribution (852 ppm). Furthermore, in the dry, ash-free base, the nitrogen content is 0.7%, corresponding to a total fuel nitrogen concentration of 7000 ppm. Under the designed air distribution conditions, the volume concentrations of \(NH_3\), \(HCN\), and \(NO\) in the flue gas leaving the grate bed are 891, 170, and 426 ppm, respectively. When converted to mass concentrations using the molecular weights of the gases, the concentrations of \(NH_3\), \(HCN\), and \(NO\) are 522, 158, and 441 ppm, respectively. The total fuel nitrogen (TFN) mass concentration is 1121 ppm. Therefore, under the designed air distribution conditions, TFN accounts for approximately 16.0% of the total fuel nitrogen.

## Page 13

Figure 14. Mass fraction of each component.

## Page 14

Similarly, under uniform and delayed air distribution conditions, the TFN accounts for approximately 17.8 and 17.1% of the total fuel nitrogen, respectively.

4.2. Analysis of FLUENT Furnace Gas-Phase Combustion Simulation Results. 4.2.1. Analysis of Flow Characteristics. After importing the gas composition and other boundary conditions calculated by FLIC into FLUENT via a profile file, the combustion process in the furnace is simulated, and the resulting flow field is shown in Figure 12. The introduction of secondary air causes the ascending gas flow to mix with the secondary air at the throat, leading to disturbances that generate longitudinal vortices, as illustrated in the figure. Unlike transverse vortices, which compress the boundary layer, the longitudinal vortices directly disrupt the boundary layer, resulting in enhanced turbulence and mixing near the boundary layer. This phenomenon significantly improves heat transfer and increases the residence time of the gases within the furnace, ensuring complete combustion of the volatile gases.

4.2.2. Analysis of Heat Transfer Characteristics. The temperature distribution at the intermediate cross section of the furnace gas-phase combustion is shown in Figure 13. It is evident that the first high-temperature zone, or primary combustion zone, forms above the grate, with temperatures reaching approximately 1700 K. As the flue gas rises vertically, heat transfer causes a gradual decrease in temperature. After the gas reaches the throat region, the introduction of secondary air leads to the mixing of unburned combustible gases with oxygen, resulting in a secondary ignition and the formation of a second high-temperature zone, where temperatures can reach around 2000 K. Further analysis of Figure 11e,f reveals that, between 0.25 and 0.75 m above the grate, the intense combustion of combustible materials such as \(\text{CH}_4\), \(\text{CO}\), and fixed carbon leads to rapid oxygen consumption and a significant increase in \(\text{CO}_2\) concentration. During this stage, the large amount of combustible gases emitted from the bed do not combust immediately upon entering the furnace due to the lack of oxygen, which is a necessary oxidant for combustion. Instead, the gases experience ignition upon contacting the secondary air supplied to the furnace, leading to the occurrence of reignition. This explains why the second high-temperature zone has a higher temperature than the first. Upon further inspection of the temperature contours for the three different air distribution strategies, it is evident that the peak temperatures of the two high-temperature zones are more closely aligned under the design-based air distribution strategy, leading to a more uniform temperature distribution within the entire furnace. This is largely due to the fact that, as shown in Figure 11c,d, the major combustible gases—\(\text{CH}_4\), \(\text{H}_2\), and \(\text{CO}\)—under the design air distribution strategy undergo more complete combustion in the solid-phase fuel layer. Consequently, the total amount of combustible gases exiting the bed into the gas phase is reduced. Moreover, the design air distribution provides a substantial amount of oxygen where it is needed (between 0.7 and 1.5 m), facilitating rapid combustion of the emitted gases and promoting a reduction in the unburned combustible material in the combustion zone. These two factors together contribute to a more uniform temperature profile within the furnace. This improvement not only aids in reducing thermal deviations but also enhances the safety and reliability of the boiler.

4.2.3. Analysis of the Component Field. The component distribution at the midsection of the furnace, as shown in Figure 14, illustrates the behavior of the primary combustible gases—\(\text{CO}\), \(\text{H}_2\), and \(\text{CH}_4\)—as they escape from the top of the bed into the furnace space. Initially, the concentrations of these gases are relatively high. However, as the gases rise and secondary air is introduced, they mix with oxygen and undergo reignition, leading to a rapid decrease in their concentrations. Compared to the uniform and delayed air distribution schemes, the designed air distribution provides more oxygen during both the volatile release and char combustion stages. This is more favorable for the complete combustion of combustible gases in the solid fuel bed and promotes rapid combustion once the gases enter the furnace. As shown in Figure 14a–c, this results in a lower height of the three combustible gases for the designed air distribution scheme.

Furthermore, as shown in Figures 14d and 11f, during the high-concentration regions of combustible gases and the initial char combustion stage (0.25 to 1 m), the \(\text{O}_2\) concentration is extremely low. This is primarily due to the reaction between combustible gases and \(\text{O}_2\) within the solid fuel bed and the significant consumption of oxygen during char combustion. These two factors together result in a very low oxygen content in the gas phase. Even when some oxygen escapes during this stage, it quickly reacts with the combustible gases in the gas phase, further depleting the oxygen. The introduction of secondary air increases the oxygen concentration; however, the unburned combustible gases mix with the oxygen in the secondary air and reignite, causing the concentrations to decrease rapidly. This results in a wider low-oxygen region at the top compared to the width of the combustible gas concentration, as shown in the figure. Correspondingly, the combustion product \(\text{CO}_2\) forms two high-concentration zones—one at the top of the bed and the other where the secondary air enters. The \(\text{CO}_2\) concentration at the secondary air entry is higher than at the bed top. This is due to convection that drives the upward movement of \(\text{CO}_2\) and the fact that the secondary air consists of recirculated flue gas, which has a higher \(\text{CO}_2\) content. Because the combustible gases and char have already reacted with \(\text{O}_2\) in the front and middle sections of the bed, the oxygen consumption is minimal in the latter sections of the bed. This leads to oxygen accumulation in the furnace's rear, forming an oxygen-rich zone. In the case of uniform air distribution, the oxygen supplied in the front and middle sections of the bed is insufficient for the combustion of combustible gases and char. As

## Page 15

a result, more unburned combustible gases enter the latter sections of the bed and the upper furnace, leading to higher oxygen consumption in these regions for \(\text{CO}_2\) production. This is reflected in the figure, where the oxygen concentration in the rear sections of the bed and secondary air region is lower, while the \(\text{CO}_2\) concentration is higher.

4.2.4. Analysis of Contaminants. The distribution of NO concentration in the middle section of the furnace is shown in Figure 15. Compared to uniform air distribution and delayed air distribution, the peak NO concentration for the design air distribution is lower. As previously discussed in the grate simulation results, the \(\text{NO}_x\) generated on the grate primarily comes from fuel-type \(\text{NO}_x\). As shown in Figure 11g, the main generation zone is located between 0.75 and 1.5 m along the length of the grate, where the NO concentration first increases and then decreases. This trend can be explained by the increasing oxygen content, as seen in Figure 14d. The initial increase in NO concentration occurs because the rising oxygen concentration creates an oxygen-rich environment, where NO precursors such as \(\text{NH}_3\) and \(\text{HCN}\) react with oxygen and are oxidized to form \(\text{NO}\). Further along, although the oxygen concentration continues to increase and tends toward a steady value, no additional volatile components are available to participate in the reaction, and a substantial amount of semichar is produced. As the oxygen concentration increases, the char combustion rate accelerates, and the heat released from the char raises its temperature, thereby enhancing its ability to reduce \(\text{NO}\). As a result, the NO concentration decreases. It is evident from Figure 10 that the char burning rate for the design air distribution is higher than for the other two air distribution methods. Therefore, in Figure 15, the width of the \(\text{NO}\) concentration at the bottom is narrower for the design air distribution compared to the other two methods. As the flow moves upward in the furnace, the introduction of secondary air causes the unburned combustible gases to reignite in the secondary air zone. This, in combination with the high-temperature zone shown in Figures 13 and 14d, leads to a temperature peak exceeding 1775 K, where \(\text{N}_2\) in the furnace air is oxidized to form thermally generated \(\text{NO}_x\). Following this, the NO concentration decreases along with the flow of gases. The NO concentrations at the outlet for the three air distribution methods are as follows: design air distribution (133 ppm) < uniform air distribution (141 ppm) < delayed air distribution (146 ppm). The percentages of fuel nitrogen are as follows: design air distribution (1.90%) < uniform air distribution (2.01%) < delayed air distribution (2.09%). When converted to mg/m\(^3\), the concentrations are as follows: design air distribution (178.13 mg/m\(^3\)) < uniform air distribution (188.84 mg/m\(^3\)) < delayed air distribution (195.54 mg/m\(^3\)). The \(\text{O}_2\) mass fractions at the outlet are design air distribution (4.53%), uniform air distribution (5.24%), and delayed air distribution (5.21%). After adjusting for a 9% baseline oxygen concentration, the NO content at the outlet is recalculated as follows: design air distribution (129.79 mg/m\(^3\)) (at 9% \(\text{O}_2\)) < uniform air distribution (143.79 mg/m\(^3\)) < delayed air distribution (148.61 mg/m\(^3\)).

5. CONCLUSIONS

To investigate the combustion behavior of small-scale biomass grate furnaces under different primary air distribution schemes, this study establishes a multiphysics coupled model based on FLIC-FLUENT. The model provides insights into the solid-phase burnout rate, flow field distribution, temperature distribution, concentration field distribution, and the NO concentration at the outlet of the biomass grate furnace. These results are crucial for optimizing the air distribution scheme of small-scale biomass grate furnaces. The following conclusions are drawn:

(1) Compared to design and delayed air distribution schemes, the solid-phase burnout rate in the furnace with uniform air distribution is higher, increasing from 80.44 and 82.94 to 85.19%. Additionally, the peak bed temperature increases from 1447.9 K under uniform air distribution and 1453.6 K under delayed air distribution to 1531.5 K under design air distribution.

(2) The design air distribution facilitates the thorough combustion of combustible materials in the solid phase, thereby reducing the amount of combustible substances escaping into the gas phase. This results in a decreased total of combustible gases mixing with oxygen in the secondary air zone, leading to a smaller temperature difference between the peak temperatures of the high-temperature regions above the grate and in the secondary air zone. As a result, the temperature distribution within the furnace becomes more uniform, which not only helps to reduce thermal temperature deviations but also enhances the safety and reliability of the boiler.

(3) The design air distribution provides a more balanced oxygen supply, delivering ample oxygen during the phases where it is required while preventing excessive oxygen from accumulating and creating a high-oxygen region. This approach effectively suppresses the formation of \(\text{NO}_x\) within the furnace. Compared to uniform and delayed air distribution, the NO concentration at the outlet, when adjusted to a baseline oxygen content of 9%, reduces from 143.79 mg/m\(^3\) (at 9% \(\text{O}_2\)) and 148.61 mg/m\(^3\) to 129.79 mg/m\(^3\), respectively.

AUTHOR INFORMATION

Corresponding Author

Jiyi Luan – School of Mechanical Engineering, Jiamusi University, Jiamusi 154007, China; © orcid.org/0009-0009-0321-1798; Email: jmsdxljy@jmsu.edu.cn

Authors

Yucong Jin – School of Mechanical Engineering, Jiamusi University, Jiamusi 154007, China

NianNian Liu – Department of Engineering Mathematics, University of Bristol, Bristol BS8 1QU, United Kingdom

Xiaohai Wei – School of Mechanical Engineering, Jiamusi University, Jiamusi 154007, China

Hao Chen – School of Energy Science and Engineering, Harbin Institute of Technology, Harbin 150001, China

Dongwei Shao – School of Mechanical Engineering, Jiamusi University, Jiamusi 154007, China

Ping Han – School of Mechanical Engineering, Jiamusi University, Jiamusi 154007, China

Nuoyan Chen – School of Mechanical Engineering, Jiamusi University, Jiamusi 154007, China

Complete contact information is available at: https://pubs.acs.org/10.1021/acsomega.5c02888

Notes

The authors declare no competing financial interest.

## Page 16

ACKNOWLEDGMENTS

The authors acknowledge the financial support by the Science and Technology Department of Heilongjiang Province (2023ZXJ02C04), Basic Research Expenses for Provincial Colleges and Universities of Heilongjiang Province (2022-KYYWF-0586), and the 2022 Annual National Fund Cultivation Project (JMSUGPZR2022-021).

REFERENCES

(1) Wang, H.; Jin, D.; Liu, X.; Zhang, C. Analytical and Numerical Investigations on the High Temperature Upgrading Solution of Subcritical Boilers. Appl. Therm. Eng. 2022, 200, No. 117628.
(2) Wang, Z.; Peng, X.; Cao, S.; Zhou, H.; Fan, S.; Li, K.; Huang, W. NOx Emission Prediction Using a Lightweight Convolutional Neural Network for Cleaner Production in a Down-Fired Boiler. J. Cleaner Prod. 2023, 389, No. 136060.
(3) Arromdee, P.; Ninduangdee, P. Combustion Characteristics of Pelletized-Biomass Fuels: A Thermogravimetric Analysis and Combustion Study in a Fluidized-Bed Combustor. Energy Ecol. Environ. 2023, 8 (1), 69-88.
(4) Jia, G. Combustion Characteristics and Kinetic Analysis of Biomass Pellet Fuel Using Thermogravimetric Analysis. Processes 2021, 9 (5), No. 868.
(5) Liu, L.; Pang, Y.; Lv, D.; Wang, K.; Wang, Y. Thermal and Kinetic Analyzing of Pyrolysis and Combustion of Self-Heating Biomass Particles. Process Saf. Environ. Prot. 2021, 151, 39-50.
(6) Johansson, R.; Thunman, H.; Leckner, B. Influence of Intraparticle Gradients in Modeling of Fixed Bed Combustion. Combust. Flame 2007, 149 (1-2), 49-62.
(7) Thunman, H.; Leckner, B. Modeling of the Combustion Front in a Countercurrent Fuel Converter. Proc. Combust. Inst. 2002, 29 (1), 511-518.
(8) Thunman, H.; Leckner, B. Influence of Size and Density of Fuel on Combustion in a Packed Bed. Proc. Combust. Inst. 2005, 30 (2), 2939-2946.
(9) Johansson, R.; Thunman, H.; Leckner, B. Sensitivity Analysis of a Fixed Bed Combustion Model. Energy Fuels 2007, 21 (3), 1493-1503.
(10) Kar, S. Straw Combustion on Slow-Moving Grates?A Comparison of Model Predictions with Experimental Data. Biomass Bioenergy 2005, 28 (3), 307-320.
(11) Yang, Y. B.; Sharifi, V. N.; Swithenbank, J. Converting Moving-Grate Incineration from Combustion to Gasification - Numerical Simulation of the Burning Characteristics. Waste Manage. 2007, 27 (5), 645-655.
(12) Yang, Y. B.; Sharifi, V. N.; Swithenbank, J. Effect of Air Flow Rate and Fuel Moisture on the Burning Behaviours of Biomass and Simulated Municipal Solid Wastes in Packed Beds. Fuel 2004, 83 (11-12), 1553-1562.
(13) Yang, Y. B.; Yamauchi, H.; Nasserzadeh, V.; Swithenbank, J. Effects of Fuel Devolatilisation on the Combustion of Wood Chips and Incineration of Simulated Municipal Solid Wastes in a Packed Bed. Fuel 2003, 82 (18), 2205-2221.
(14) Yang, Y.; Ryu, C.; Khor, A.; Sharifi, V.; Swithenbank, J. Fuel Size Effect on Pinewood Combustion in a Packed Bed. Fuel 2005, 84 (16), 2026-2038.
(15) Yang, Y. B.; Goh, Y. R.; Zakaria, R.; Nasserzadeh, V.; Swithenbank, J. Mathematical Modelling of MSW Incineration on a Travelling Bed. Waste Manage. 2002, 22 (4), 369-380.
(16) Yang, Y. B.; Sharifi, V. N.; Swithenbank, J. Substiochimetric Conversion of Biomass and Solid Wastes to Energy in Packed Beds. AIChE J. 2006, 52 (2), 809-817.
(17) Wang, L.; Karimi, N.; Sutardi, T.; Paul, M. C. Combustion Characteristics and Pollutant Emissions in Transient Oxy-Combustion of a Single Biomass Particle: A Numerical Study. Energy Fuels 2019, 33 (2), 1556-1569.
(18) Zadravec, T.; Rajh, B.; Kokalj, F.; Samec, N. CFD Modelling of Air Staged Combustion in a Wood Pellet Boiler Using the Coupled Modelling Approach. Therm. Sci. Eng. Prog. 2020, 20, No. 100715.

(19) Silva, J.; Teixeira, J.; Teixeira, S.; Preziati, S.; Cassiano, J. CFD Modeling of Combustion in Biomass Furnace. Energy Procedia 2017, 120, 665-672.
(20) Su, X.; Ma, L.; Fang, Q.; Yin, C.; Zhuang, H.; Qiao, Y.; Zhang, C.; Chen, G. Optimizing Biomass Combustion in a 130 t/h Grate Boiler: Assessing Gas-Phase Reaction Models and Primary Air Distribution Strategies. Appl. Therm. Eng. 2024, 238, No. 122043.
(21) Su, X.; Chen, X.; Fang, Q.; Ma, L.; Tan, P.; Zhang, C.; Chen, G.; Yin, C. An Integrated Model for Flexible Simulation of Biomass Combustion in a Travelling Grate-Fired Boiler. Energy 2024, 307, No. 132605.
(22) Su, X.; Fang, Q.; Ma, L.; Zhang, C.; Chen, G.; Yin, C.; Yang, W. Efficient and Low-NO Combustion in a Grate-Fired Boiler by Feeding Biomass Non-Uniformly along Grate Width: An Integrated Modeling Study with Experimental Validation. Energy 2024, 312, No. 133583.
(23) Magnussen, B. F.; Hjertager, B. H. On Mathematical Modeling of Turbulent Combustion with Special Emphasis on Soot Formation and Combustion. Symp. (Int.) Combust. 1977, 16 (1), 719-729.
(24) Yan, M.; Antoni; Wang, J.; Hantoko, D.; Kanchanatip, E. Numerical Investigation of MSW Combustion Influenced by Air Preheating in a Full-Scale Moving Grate Incinerator. Fuel 2021, 285, No. 119193.
(25) Li, J.; Brzdekiewicz, A.; Yang, W.; Blasiak, W. Co-Firing Based on Biomass Torrefaction in a Pulverized Coal Boiler with Aim of 100% Fuel Switching. Appl. Energy 2012, 99, 344-354.
(26) De Soete, G. G. Overall Reaction Rates of NO and N2 Formation from Fuel Nitrogen. Symp. (Int.) Combust. 1975, 15 (1), 1093-1102.
(27) Hill, S. C.; Douglas Smoot, L. Modeling of Nitrogen Oxides Formation and Destruction in Combustion Systems. Prog. Energy Combust. Sci. 2000, 26 (4-6), 417-458.
(28) Chen, J.; Tang, J.; Xia, H.; Yu, W.; Qiao, J. Modelling the Furnace Temperature Field of a Municipal Solid Waste Incinerator Using the Numerical Simulation and the Deep Forest Regression Algorithm. Fuel 2023, 347, No. 128511.
(29) Ma, L.; Fang, Q.; Zhang, C.; Chen, G.; Li, K. A Novel Low-NO Swirl Burner with Coal-Ammonia Co-Firing: Effect of Ammonia Ratio in the Dual Channels on Combustion and NO Formation. Process Saf. Environ. Prot. 2024, 191, 85-93.
(30) Ma, L.; Li, K.; Fang, Q.; Chen, G.; Zhang, C. A Novel Swirl Burner with Coal Co-Firing Ammonia: Effect of Extension Length of the Dual-Channel Ammonia Pipe on Combustion and NO Formation. Int. J. Hydrogen Energy 2024, 78, 344-352.
(31) Ryu, C.; Yang, Y. B.; Nasserzadeh, V.; Swithenbank, J. Thermal reaction modeling of a large municipal solid waste incinerator. Combust. Sci. Technol. 2004, 176 (11), 1891-1907.
(32) Hong-jun, M.;

