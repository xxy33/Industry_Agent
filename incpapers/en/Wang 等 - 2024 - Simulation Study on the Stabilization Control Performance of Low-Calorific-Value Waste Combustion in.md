## Page 1

Simulation Study on the Stabilization Control Performance of Low-Calorific-Value Waste Combustion in Waste Incinerators

Qian Wang, Dehong Gong, Zhengguang Huang, Changyang Peng, Jiandong Chen, Jie Luo, Jiangdong Zhu, and Qingling Luo

Cite This: ACS Omega 2024, 9, 48586–48597

ACCESS | Metrics & More

Article Recommendations

ABSTRACT: To address the instability of low-calorific-value waste incineration processes and suppress the generation of toxic dioxins, this study examines a 600 t/day waste incineration furnace as a case study. Numerical simulations of the incineration process were conducted by using bed calculation software FLIC and Fluent. A waste incineration cleanliness index was defined, and the impact of the reduced caloric value of the incoming waste on the temperature distribution within the incineration furnace was explored. The effectiveness of biomass steady combustion was compared to that of natural gas steady combustion, leading to the development of a control model for biomass steady combustion of low-calorific-value waste. The results indicate that a decrease in the caloric value of incoming waste reduces the cleanliness index; when the caloric value is 4739 kJ/kg, the cleanliness index drops to 0.96. The residence time of flue gas in the high-temperature zone of the first flue duct is less than 2 s, which is insufficient to effectively suppress dioxin formation. Therefore, steady combustion control measures are necessary. Both biomass and natural gas steady combustion can effectively increase the temperature of the incineration furnace; however, biomass, as a carbon-free energy source, significantly reduces carbon emissions compared with natural gas. A biomass-mixed control model for steady combustion of low-calorific-value waste was constructed and validated, achieving precise residence times in the high-temperature zones of 2.18 and 2.11 s, both exceeding 2 s, thereby achieving the desired control effect.

1. INTRODUCTION

With the development of China's economy and the improvement of people's consumption levels, the annual volume of municipal solid waste (MSW) in urban areas has increased from 164 million tons in 2012 to 244 million tons in 2022. Currently, major regions around the world produce approximately 3.5 million tons of municipal solid waste daily, and this figure is expected to reach 6.1 million tons by 2025. Traditional waste management primarily relies on landfilling, during which the degradation of organic waste generates significant amounts of methane gas, contributing to the greenhouse effect, along with issues such as leachate and odor that pose various environmental challenges. Additionally, landfilling requires a substantial land area. In recent years, many countries have begun advocating for waste-to-energy incineration technology as a long-term sustainable solution for managing municipal solid waste.

Waste-to-energy incineration technology involves burning municipal solid waste (MSW) as fuel and releasing its chemical energy to heat water in a waste heat boiler, which generates high-temperature, high-pressure steam. This steam then drives a turbine connected to a generator to produce electricity, thereby

Received: August 15, 2024
Revised: October 12, 2024
Accepted: November 13, 2024
Published: November 21, 2024

## Page 2

enabling resource utilization of municipal waste. Compared to landfilling, MSW incineration technology reduces land resource occupation and minimizes leachate pollution to the environment while also decreasing the combustion of fossil fuels and lowering carbon emissions. In the study by Zafar et al., the calorific value of waste is identified as a critical parameter in the incineration process. They employed the Dulong equation to calculate the calorific values of different types of municipal wastes to evaluate their electricity generation potential. Their research also found that moisture content significantly affects the thermal properties of waste, thereby affecting the incineration process. Most existing studies focus on the effects of specific components of municipal waste on the incineration process, with few examining the impact of varying calorific values of municipal waste. For instance, Bature et al. investigated the coupling effects of pyrolysis among solid wastes such as paper, plastics, and textiles, characterizing the volatile gases and char produced. Their results indicated that copyrolysis facilitated the generation of aromatics, olefins, water, phenols, and alcohols while inhibiting the formation of \(\text{CO}_2\), \(\text{CO}\), alkanes, and carbonyls. Qi et al. studied the influence of kitchen waste on the incineration process in a 500 t/d waste incineration furnace, finding that the oxygen concentration significantly affects the generation of \(\text{NO}_x\); higher \(\text{O}_2\) concentrations lead to a decreasing trend in \(\text{NO}_x\) production.

However, due to the complex composition of municipal solid waste, the waste collected from different regions and during different seasons varies significantly in both composition and moisture content. This variability leads to unstable combustion in incineration furnaces, resulting in low chamber temperatures that fail to effectively curb the generation of dioxins (DXN) and cause unstable \(\text{NO}_x\) emissions, severely impacting the operational efficiency of the facility. To increase the temperature of the incineration furnace, reduce dioxin formation, and maintain normal operation when burning low-calorific-value waste, it is often necessary to add fossil fuels to stabilize combustion. However, the combustion of fossil fuels increases carbon emissions from power plants and incurs higher costs, making it essential to find alternative energy sources for cofiring. Biomass, as a renewable and carbon-neutral energy source with higher hydrogen-to-carbon (H/C) ratio than coal, offers excellent combustion performance and net-zero carbon emissions. It is abundant in nature and can effectively replace fossil fuels for stabilizing combustion in waste incineration systems.

Currently, there is a substantial amount of literature on stable combustion control at low loads in coal-fired boilers. For example, Haidan et al. conducted a numerical simulation of low-load cofiring of oil sludge in a 330 MW pulverized coal boiler, while Liu et al. performed numerical simulations for ultralow load stability in a 350 MW pulverized coal furnace, examining the effects of burner arrangement and methane blending ratios on combustion stability and flue gas composition. However, there is a lack of published literature on stable combustion control technologies specific to waste incineration furnaces. Therefore, the goal of this study is to:

(1) Conduct numerical simulations using the FLIC and Fluent coupling approach to investigate the combustion conditions within a natural gas-stabilized incineration furnace when burning low-calorific-value waste and to study the impact of the decreased calorific value of the incoming waste on the operation of the incineration furnace.

(2) Analyze and compare the control mechanisms for biomass cofiring stabilization versus natural gas stabilization.

(3) Develop and validate a control model for biomass cofiring stabilization in waste incineration furnaces.

These objectives will contribute to understanding the feasibility and effectiveness of biomass cofiring stabilization control in waste-to-energy incineration technology, particularly when processing low-calorific-value waste.

2. RESEARCH OBJECT

A waste incineration power plant 600 t/d grate furnace is the object of study, with the grate total length of 14.83 m, divided into three sections with lengths of 3.61m, 5.61m, and 5.61 m, respectively. Between the two sections of the grate, there is a fall of 1.5 m, with the grate width of 7.02 m and the grate tilt angle of 15°. The primary air will be preheated by the air preheater through the grate below the six air chambers into the furnace chamber. The secondary air outlet is located at the top of the front arch and above the throat of the incinerator, and the secondary air is fed by 20 °C cold air through the secondary air outlet; the schematic diagram of the incineration furnace structure is shown in Figure 1. The auxiliary burner is an additional combustion device required for natural gas stabilization control, but it is not necessary for biomass stabilization control in the incineration furnace. The waste samples used in this study include Waste #1 to Waste #4, along with Waste #5 and Waste #6, which are used to validate the model's accuracy. The characteristics of biomass waste fuel are summarized in Table 1.

3. MATHEMATICAL MODEL AND BOUNDARY CONDITIONS

3.1. Model Assumptions.

(1) The refuse on the bed is regarded as a porous medium with the same particle size, the porosity remains constant throughout the combustion process, and the interior of the particles is regarded as isothermal and adiabatic (Bi < 1).

## Page 3

Table 1. Industrial and Elemental Analysis of Waste and Biomass Wastes

| category | moisture | volatility | fixed carbon | ash | C | H | O | N | S | calorific value (kJ/kg) |
|----------|----------|-----------|--------------|-----|----|----|----|----|----|---------------------|
| Waste #1 | 46.50    | 25.50      | 8.00         | 20.00| 20.20| 2.87| 9.52| 0.47| 0.02| 7631 |
| Waste #2 | 41.70    | 34.57      | 5.88         | 17.86| 18.64| 2.41| 19.08| 0.22| 0.09| 5683 |
| Waste #3 | 56.00    | 18.27      | 5.73         | 20.00| 14.25| 2.02| 7.10| 0.35| 0.01| 4739 |
| Waste #4 | 54.53    | 24.32      | 4.14         | 17.01| 13.24| 1.70| 13.29| 0.17| 0.06| 3439 |
| Waste #5 | 55.41    | 20.69      | 5.09         | 18.80| 54.24| 7.44| 36.43| 1.11| 0.10| 4220 |
| Waste #6 | 54.90    | 22.81      | 4.54         | 17.76| 49.74| 6.59| 42.42| 0.80| 0.16| 3765 |
| biomass | 11.99    | 71.52      | 5.73         | 10.98| 31.61| 5.00| 42.39| 2.80| 0.73| 10,785 |

Figure 2. Schematic diagram of the coupling principle.

Figure 3. Schematic diagram of the precise residence time of incinerator flue gas.

(3) Consider only the change in the direction of grate movement and the change in the bed thickness direction.
(4) Neglect the combustion process, particle crushing, ash slagging, and melting, the gas are ideal gases. Fly ash particles are ignored, and only the gas phase is considered as leaving the bed. Once gas is generated, it will be released.\(^{17}\)

3.2. Mathematical Model. The combustion process of waste in the incinerator can be divided into bed solid-phase combustion and furnace gas-phase combustion. The bed solid-phase combustion is simulated using the bed combustion simulation software FLIC developed by Yang et al.,\(^{18}\) and the furnace gas-phase combustion is simulated using Fluent, which is used to obtain the parameters of flue gas temperature, component, and velocity distribution in the upper part of the bed through the calculation of FLIC, which is used as the inlet boundary condition for the furnace gas-phase combustion, and the gas radiation obtained by Fluent as the radiation boundary condition of FLIC after the completion of the calculation of furnace gas-phase combustion. After the calculation of gas-phase combustion in the furnace, the gas radiation calculated by Fluent is used as the boundary condition of FLIC, and they iterate with each other until convergence; the coupling principle is shown in Figure 2. All software used in this study has been licensed and authorized for use.

The refuse bed is regarded as a porous medium structure, where the solid phase consists of refuse and the gas phase consists of air-filled inter-refuse pores.\(^{19}\) The combustion of refuse on the grate was modeled using the combustion model of Yang et al.,\(^{20}\); due to the complexity of the model, only the main equations for the solid phase of the bed are listed.

Continuity equation:

\[\frac{\partial}{\partial t} (\rho_s (1 - \varphi)) + \nabla (\rho_s (1 - \varphi) V_s) = S_s \tag{1}\]

where \(\varphi\) is the bed porosity, \(\rho_s\) is the solid-phase density (kg/m\(^3\)), \(V_s\) is the solid-phase velocity (m/s), and \(S_s\) is the mass source term.

Momentum conservation equation:

\[\frac{\partial}{\partial t} (\rho_s (1 - \varphi) V_s) + \nabla \cdot (\rho_s (1 - \varphi) V_s V_s) = -\nabla \cdot \sigma - \nabla \cdot \tau + \rho_s (1 - \varphi) g + A \tag{2}\]

where \(p_g\) is the gas pressure, \(F(v)\) is the resistance of solids to fluid flow in porous media, calculated by the Ergon equation, \(\sigma\) is the normal stress tensor in the bed, and \(\tau\) is the tangential stress tensor in the bed.

Energy equation:

\[\frac{\partial (\rho_s (1 - \varphi) H_s)}{\partial t} + \nabla \cdot (\rho_s (1 - \varphi) V_s H_s) = \nabla \cdot (\lambda_s \nabla T_s) + S_h h_s (T_s - T_g) + \nabla \cdot q_r + Q_{sh} \tag{3}\]

where \(H_s\) is the solid-phase enthalpy, \(T_s\) is the solid temperature, \(Q_{sh}\) is the solid-phase heat source, \(q_r\) is the radiant heat flux, and \(\lambda_s\) is the effective thermal conductivity of the bed, where \(\lambda_s = \lambda_{s0} + \lambda_{sm}\), \(\lambda_{s0}\) is the electrical conductivity of the solid material, and \(\lambda_{sm}\) is the heat transfer caused by the random motion of particles.

Transportation equation:

\[\frac{\partial (\rho_s (1 - \varphi) Y_{i,s})}{\partial t} + \nabla \cdot (\rho_s (1 - \varphi) V_s Y_{i,s}) = \nabla \cdot (D_s \nabla (\rho_s (1 - \varphi) Y_{i,s})) + S_{Y_{i,s}} \tag{4}\]

## Page 4

The gas-phase combustion process simplifies the gas mixture analyzed by volatilization from bed combustion to \(\text{CH}_4\), \(\text{CO}\), \(\text{H}_2\text{O}\), and \(\text{CO}_2\), and the gas-phase combustion is modeled using a finite-rate/vortex dissipation model with the following combustion kinetic equations.

\[\text{CH}_4 + 1.5\text{O}_2 \rightarrow \text{CO} + 2\text{H}_2\text{O} \tag{5}\]

\[\text{CO} + 0.5\text{O}_2 \rightarrow \text{CO}_2 \tag{6}\]

Reaction rate:

\[
R_{\text{CH}_4} = 5.012 \times 10^{11} \times \exp \left( -\frac{2 \times 10^8}{RT_g} \right) \times C_{\text{CH}_4}^{0.7} \times C_{\text{O}_2}^{0.2}
\]

\[
R_{\text{CO}} = 2.239 \times 10^{12} \times \exp \left( -\frac{1.7 \times 10^5}{RT_g} \right) \times C_{\text{CO}} \times C_{\text{O}_2}^{0.25}
\]

\[
\times C_{\text{H}_2\text{O}}^{0.5} \tag{8}
\]

3.3. Calculation Methods and Boundary Conditions. According to the actual size of the incinerator, the geometric model of the incinerator hearth part is established 1:1. The mesh division is done by Fluent meshing tool using polyhexcore mesh division, local encryption is carried out in the areas of intense combustion and large flue gas disturbance such as the secondary air outlet and the upper area of the grate, and the final number of meshes is 3,450,000, which is verified by mesh irrelevance before calculation. The gas-phase combustion simulation of the furnace is calculated using a three-dimensional steady-state discrete model, the gas-phase turbulence simulation uses the STANDARD model, the P1 model is used to simulate the radiative heat transfer, the combustion model adopts the finite-rate/vortex dissipation model, the SIMPLE algorithm is selected for the coupling of the velocity and pressure, and all the solution equations adopt the second-order windward format.

The amount of incoming waste is 600 t/d, the time of waste on the grate is 1.75 h, the excess air coefficient is taken as 1.3, the ratio of primary and secondary air is 0.8:0.2, the ratio of 6 air chambers is 0.20:0.15:0.15:0.15:0.2:0.15, and the temperature of primary air is 453 K.

3.4. Incinerator Combustion Cleanliness Index Construction. Due to the fixed position of the temperature measurement point of the waste incinerator and the small number of measurement points, it does not respond well to the temperature distribution in the incinerator, and there are big limitations. Waste in the incineration process will generate highly toxic substance dioxin; due to technical constraints, now, the power plant cannot do direct online measurement of dioxin concentration in the flue gas of waste incineration to determine whether there is dioxin in the flue gas of the power plant only through the monitoring of the furnace temperature. That is, the "Pollution Control Standards for Incineration of Household Waste" (GB18485-2014) stipulate that the incinerator furnace combustion temperature must exceed 850 °C.

Research has shown that temperature significantly influences the generation of dioxins. In the process of waste-to-energy incineration of municipal solid waste, it is essential to maintain a combustion temperature above 850 °C, with the residence time of flue gas in the high-temperature zone exceeding 2 s. This approach effectively suppresses the formation and emission of polychlorinated dibenzo-p-dioxins (PCDDs) and dibenzofurans (DFs), thereby controlling dioxin generation.

Through numerical simulation of the waste incinerator, the precise temperature distribution and velocity distribution inside the incinerator can be obtained, which is more helpful for analyzing the residence time of the flue gas in the high-temperature region and determining the presence of dioxins. To obtain the residence time of flue gas in the high-temperature region of the incinerator and to control the generation of dioxins, an accurate residence time calculation method for flue gas in the high-temperature region was constructed.

As shown in Figure 3, the first flue area of the incinerator (temperature measurement points in the region) will be divided into a \(\Delta h\) height of small areas, which can be derived from the upper and lower sections of each small area of the flue gas cross section through Fluent. The average temperatures were recorded as \(T_{i+1}\) and \(T_j\) and the average flow velocities of the flue gas cross section were recorded as \(V_{i+1}\) and \(V_j\). The arithmetic average was taken as the flue gas temperature and flow velocity of the region, respectively, by the formula 9 and 10 calculation.

\[
\bar{V}_i = \frac{V_i + V_{i+1}}{2} \tag{9}
\]

\[
\bar{T}_i = \frac{T_i + T_{i+1}}{2} \tag{10}
\]

Determine whether the temperature of the small area \(\bar{T}_i\) is greater than 1123 K. If the temperature of the area is greater than 1123 K, then it is a high-temperature area, and the residence time of the flue gas in the area is recorded as \(t_i\), which is calculated by eq 11.

\[
t_i = \frac{\Delta h}{\bar{V}_i} \tag{11}
\]

If the temperature in region i-1 is greater than 1123 K, then the temperature in region i is less than 1123 K, and the temperature in region i+1 is greater than 1123 K. The exact residence time of the flue gases in the high-temperature region of the first flue is calculated starting from region i+1, and the exact residence time of the flue gases in the high-temperature region of the first flue can be expressed by eq 12.

\[
t = \sum_{i=1}^{n} t_i \tag{12}
\]

Based on the previous analysis, the generation of dioxins in the incineration furnace can be assessed by the residence time of flue gas in the high-temperature zones, reflecting the stability of combustion within the furnace as well as the distribution of temperature and velocity fields. Since the flue gas must remain in the high-temperature area for more than 2 s to effectively control dioxin formation, we define the combustion cleanliness index based on this residence time. Thus, the definition of the combustion cleanliness index can be expressed as follows:

\[
\tau_{\text{clean}} = \frac{t}{2} \tag{13}
\]

According to this definition, when the residence time of flue gas in the high-temperature zone is sufficient, it indicates that the combustion process is stable and can effectively suppress the generation of dioxins. Conversely, if the residence time is insufficient, then this suggests that the combustion is unstable and fails to control dioxin formation.

## Page 5

4. RESULTS AND DISCUSSION

4.1. Impact of Decreasing Calorific Value of Incoming Waste on Incinerator Operation. Figure 4 shows the flue gas temperature at the top of the bed for different calorific values of waste combustion. As can be seen from the figure, for Waste #1 and Waste #2 in the dry grate section due to the completion of the evaporation of the upper layer of wastewater, with volatile analysis out of the combustion process, the temperature of the flue gas at the top of the bed rises rapidly, and for Waste #3 and Waste #4 due to the higher moisture content, the beginning of combustion is more lagging behind in relation to #1 and #2. As moisture content increases, the proportion of combustible components—volatile matter (VM) and fixed carbon (FC)—decreases, leading to a reduction in calorific value and making waste combustion more challenging. Moreover, under similar moisture conditions, a higher proportion of fixed carbon in the combustible components corresponds to a higher calorific value of the waste. Consequently, for waste samples #1 to #4, as the calorific value gradually decreases, the peak flue gas temperature at the top of the combustion bed also declines, measuring 1613.38, 1567.12, 1536.97, and 1450.21 K, respectively. These peak temperatures occur at heights of 8.35, 9.59, 9.92, and 11.49 m, respectively. The calorific value of waste decreases from 7631 to 5683 kJ/kg, and the peak temperature of the flue gas at the top of the bed decreased by 46.26 K. The calorific value decreased from 5683 to 4739 kJ/kg, and the peak temperature decreased by 30.15 K. The calorific value decreased from 4739 to 3439 kJ/kg, and the peak temperature decreased by 86.76 K. The peak temperature of the flue gas at the top of the bed decreased from 7631 to 5683 kJ/kg.

Figure 5 shows the temperature distribution in the center section of the incinerator chamber for the incineration of waste with different calorific values. From the temperature field distribution, it can be seen that the main combustion zone of the incinerator is located in the upper part of the secondary air outlet. As the calorific value of the incoming waste decreases, the temperature of the main combustion zone decreases, the temperature of the second flue outlet decreases, and the high-temperature flue gas deflects to the rear arch at the throat opening, which causes erosion of the rear arch and easily causes fly ash particles to be deposited at the rear arch. The low-temperature region in the front part of the grate increases, which is not favorable for waste drying on the grate. As the calorific value decreases, the combustion of the waste on the bed moves backward, the exhaustion degree of the waste decreases, the temperature distribution of the incinerator becomes poor, which is unfavorable to the operation of the incinerator, and the localized high temperature will aggravate the erosion at the rear arch.

Figure 6a shows the incinerator first flue along the height of the cross section of the average temperature distribution, flue gas in the first flue flow, and water-cooled wall heat exchange; the flue gas temperature along the direction of the flow gradually decreased. With the calorific value of the waste into the furnace gradually reduced, the first flue temperature gradually decreased.

Figure 6b shows the average flue gas velocity distribution along the height section of the first flue of the incinerator. As can be seen from the figure, the flue gas velocity distribution of Waste #1 to Waste #4 combustion decreases slowly along the height direction, the direction of the flue gas flow changes at the top of the first flue, and the flue gas flow rate becomes slower. As the calorific value of the waste decreases, the flow velocity of the flue gas decreases, which is due to the decrease in the calorific value of the waste; the primary and secondary air supplied to the combustion decreases, resulting in a decrease in the amount of flue gas produced by combustion and a decrease in the flow velocity of the flue gas. In addition, the calorific value significantly influences the combustion performance. Wastes with higher calorific values exhibit better combustion efficiency and higher combustion rate. This leads to an increased heat release per unit of time, resulting in higher temperatures, which subsequently impact the volume of the flue gas. For a given quantity of flue gas, higher temperature causes an increase in volume, which accelerates the flue gas flow rate across the cross section in the direction of the grate movement.

Figure 7 shows the combustion cleanliness index of an incinerator burning different calorific values of waste, from which it can be seen that the combustion cleanliness index decreases gradually as the calorific value of waste decreases, i.e., the decrease in calorific value of waste has a greater impact on the combustion in the furnace. When the calorific value is 7631 kJ/kg, the combustion cleanliness index is 1.36. When the calorific value is 5683 kJ/kg, the combustion cleanliness index is 1.18. When the calorific value is 4739 kJ/kg, the combustion cleanliness index is 0.96, the combustion cleanliness index is less than 1, and the flue gas stays in the high-temperature area of the first flue for less than 2 s, which cannot inhibit the generation of dioxin. When the calorific value of waste is 3439 kJ/kg, the combustion cleanliness index is 0, and the incinerator temperature is lower than 1123 K. The temperature of the incinerator is lower than 1123 K, and the temperature of the waste is lower than 1123 K.

4.2. Stabilization and Combustion Control Mechanism of Waste Incinerators with Co-firing. In the actual operation process, when the calorific value of the waste in the furnace is low, to keep the furnace temperature higher than 850 °C, the natural gas auxiliary burner is usually opened to stabilize the combustion. The auxiliary burner is arranged in the incinerator furnace first flue on both sides of the wall, with the arrangement of the location shown in Figure 1, and the burner rated gas volume is 190–850 N m³/h. With natural gas a fossil energy, the use of natural gas in the incinerator to stabilize the combustion

## Page 6

of the power plant will increase carbon emissions and economic cost.

Biomass is the world’s fourth-largest energy source after coal, oil, and natural gas, with abundant reserves, renewable characteristics, and significant potential for applications. Its carbon emissions are close to carbon neutrality. Biomass energy is the way solar energy is stored in biomass as chemical energy and is an important energy source for human survival. Biomass energy is widely distributed in nature, about 100 billion tons per year globally. Based on the findings from Section 4.1, the combustion cleanliness indices of Waste #1 and Waste #2, with calorific values of 7631 and 5683 kJ/kg, respectively, are both greater than 1. In contrast, Waste #3, with a calorific value of 4739 kJ/kg, has a cleanliness index of 0.96, which is less than 1. Additionally, during the incineration of Waste #4, which has a calorific value of 3439 kJ/kg, the furnace temperature drops below 1123 K, resulting in a cleanliness index of 0, indicating that stable operation within the incineration furnace cannot be maintained. Therefore, to investigate the stabilization control mechanisms of cofiring natural gas and biomass, Waste #3, with a cleanliness index of 0.96 and a calorific value of 4739 kJ/kg, has been selected as the subject of this study. The combustion calorific value of 4739 kJ/kg (Waste #3) was investigated by numerical simulation under the rated operating conditions of the incinerator using natural gas and biomass steady-state combustion, and the simulated operating conditions are shown in Table 2.

Figure 8 shows that in the natural gas and biomass steady combustion incinerator center cross-sectional temperature distribution diagram, natural gas blending steady combustion

Figure 5. Temperature distribution in the center section of the incinerator burning waste of different calorific values (K).

## Page 7

Table 2. Simulated Working Conditions

| working condition | #3 + CH4 | #3 + biomass |
|---------------------|---------|-------------|
| fuel               | Waste #3 + methane | Waste #3 + biomass |

is achieved through the arrangement of the flue in the auxiliary burner. The natural gas combustion into the furnace releases a large amount of heat to heat the flue gas, so the temperature distribution diagram of the high-temperature region area increased, and the incinerator temperature has been effectively improved. Biomass steady combustion is achieved through the waste mixed into the furnace. Its pyrolysis combustion on the grate releases a large number of volatile compounds in the incinerator near the secondary air outlet and a large number of secondary air carriers of oxygen into the furnace, and volatile compounds mixed with the intense combustion of volatile compounds release a large amount of heat to increase the temperature in the incinerator. Natural gas and biomass combustion can effectively increase the temperature of the incinerator chamber when incinerating low-calorific-value waste in the waste incinerator.

Figure 9a shows the temperature distribution of the first flue. Natural gas- and biomass-stabilized combustion can effectively improve the temperature of the first flue area, but the temperature increase for the natural gas-stabilized combustion in the height of \(-1\) to \(0\) m area is small; this is because the auxiliary burner is arranged in the upper part of the area, and it cannot effectively improve the temperature of the area. With biomass-stabilized combustion, a large amount of volatile matter in the role of secondary air burning results in the temperature of the area being about \(120\) K higher than that without stabilized combustion measures. With the flow of flue gas, the flue gas and water-cooled wall continuously exchanged heat, resulting in a gradual decrease in flue gas temperature.

Figure 9b shows the flue gas velocity distribution diagram of the first flue of the incinerator. Because the natural gas blending combustion of \(\text{CH}_4\) flow is small, the amount of flue gas produced by combustion is small, so the impact on the flow rate of flue gas is small. With the use of biostabilized combustion, because the calorific value of biomass is lower than that of \(\text{CH}_4\), in the incinerator, the blending amount is larger, resulting in an increase in the amount of air distribution, and the amount of flue gas after combustion increases, resulting in a significant increase in the flue gas flow velocity.

Figure 10 shows the combustion cleanliness index before and after steady gas and biomass combustion, the cleanliness index of the incinerator with steady gas combustion increased from 0.96 to 1.42 before steady combustion, and the cleanliness index of the incinerator with steady biomass combustion increased to 1.35. Natural gas and biomass steady combustion can effectively improve the combustion cleanliness index of the incinerator and effectively inhibit the generation of dioxin. Because natural gas-stabilized combustion has less effect on the flue gas flow rate, while biomass-stabilized combustion causes the flue gas flow rate to increase and reduces the residence time of the flue gas in the high-temperature region, the combustion cleanliness index of the incinerator with biomass-stabilized combustion is slightly lower than that with natural gas-stabilized combustion.

4.3. Construction and Validation of the Biomass Coffiring Smart Stabilization Control Model. To regulate the stable combustion of biomass when an incinerator burns low-calorific-value waste, it is necessary to establish the relationship between the calorific value of waste, the proportion

Figure 6. (a) Average temperature along the height section of the first flue of the incinerator. (b) Furnace height cross-sectional average velocity.

## Page 8

of biomass blending, and the incinerator combustion cleanliness index, such as eq 14.

\[\tau_{\text{clean}} = f(q, c) \tag{14}\]

where \(\tau_{\text{clean}}\) is the incinerator combustion cleanliness index, \(q\) is the calorific value of waste (kJ/kg), and \(c\) is the biomass mixing ratio (%). 

The combustion cleanliness indices of Waste #1 to Waste #4 under different biomass blending ratios are shown in Figure 11, obtained through numerical simulations. As observed, Waste #1 and Waste #2, due to their higher calorific values, maintain cleanliness indices greater than 1 across varying biomass blending ratios. However, their cleanliness indices slightly decrease with increasing blending ratios, likely because the higher blending ratio accelerates the flue gas flow velocity, while the temperatures in the first flue duct remain above 1123 K. For Waste #3, the incorporation of biomass gradually increases the high-temperature regions in the first flue duct, leading to an increased residence time of flue gas in these areas, which in turn raises the cleanliness index. In contrast, Waste #4, with its lower calorific value, experiences a rapid temperature increase in the first flue duct with biomass addition, resulting in a significant rise in the cleanliness index as the blending ratio increases.

Based on the relationship between the incinerator combustion cleanliness index, the calorific value of waste, and the biomass blending ratio derived from numerical simulation, eq 14 was fitted using the polynomial fitting method. The fitting results are shown in eq 15.

\[\tau_{\text{clean}} = 0.7877 - 4.274 \times 10^{-4} \times q + 8.864 \times 10^{-2} \times c + 1.509 \times 10^{-7} \times q^2 - 2.076 \times 10^{-5} \times qc - 1.115 \times 10^{-11} \times q^3 + 1.133 \times 10^{-9} \times q^2c \tag{15}\]

## Page 9

To verify the reliability of the model, combustion numerical simulation calculations were carried out for waste with a calorific value of 4220 kJ/kg (Waste #5) and waste with a calorific value of 3765 kJ/kg (Waste #6). The industrial analysis and elemental analysis compositions of the waste are shown in Table 1.

Since the incineration process needs to satisfy the residence time of the flue gas in the high-temperature region of the incinerator, which is greater than 2 s, i.e., the incinerator combustion cleanliness index is greater than 1, to effectively inhibit the generation of dioxins, the calculation \(\tau_{\text{clean}} = 1\) is taken. For Waste #5 and Waste #6, the calorific values of 4220 and 3765 kJ/kg, respectively, and the burner combustion cleanliness index of 1 were brought into the stable combustion regulation model (eq 15) to obtain the biomass blending ratios of 7.85 and 10.46%, respectively.

Through numerical simulation, the temperature distribution of the incinerator burning Waste #5 and Waste #6 and the center section of the furnace after biomass blending are obtained in Figure 12. From the figure, it can be seen that for Waste #5 and Waste #6, the high-temperature region of the furnace before biomass blending is small, the high-temperature region is skewed in the direction of the front wall, the temperature distribution of the incinerator after biomass blending becomes relatively uniform, the high-temperature region is concentrated in the central part of the furnace, and the temperature of the furnace is significantly increased. The temperature of the incinerator chamber increased significantly. When the incinerator burns Waste #5, the temperature of the second flue outlet before and after biomass blending increases from 981.79 to 1017.73 K, and when burning Waste #6, it increases from 966.98 to 995.68 K. The temperature distribution of the incinerator becomes relatively uniform after biomass blending, the high-temperature area is concentrated in the center of the furnace chamber, and the temperature of the incinerator chamber increases significantly.

Figure 13 shows the flue gas temperature distribution along the hearth height of the incinerator, from which it can be seen that the hearth temperature of Waste #5 is higher than that of Waste #6 because of the higher calorific value of Waste #5 than that of Waste #6. After blending biomass, the temperature difference between Waste #5 and Waste #6 is smaller, which indicates that biomass blending complements the calorific value difference between the two wastes, and biomass blending can effectively improve the combustion condition in the incinerator.

Table 3 shows the validation parameters of the stable combustion regulation model. From the table, it can be seen that the residence time of the flue gas in the high-temperature region is 1.84 s when Waste #5 is incinerated alone, the residence time of the flue gas in the high-temperature region of the incinerator is increased to 2.18 s after 7.85% biomass is blended in the incinerator, and the residence times of the flue gas in the high-temperature region of the incinerator before and after Waste #6 is blended in the biomass with 10.46% biomass are 0.34 and 2.11 s, respectively. The residence times of the flue gas in the high-temperature region of the incinerator before and after blending 10.46% biomass were 0.34 and 2.11 s, respectively. The actual residence time of the flue gas in the high-temperature region of the incinerator after blending biomass in proportion to Waste #5 and Waste #6 was more than 2 s, which made the model highly reliable.

5. CONCLUSIONS

1. The calorific value of waste entering the furnace decreases, the intensity of gas-phase combustion in the incinerator decreases, the high-temperature area decreases, the temperature distribution in the furnace deteriorates, and the flue gas aggravates the erosion at the rear arch; when the calorific value of waste is 4739 kJ/kg, the combustion cleanliness index is 0.96, the combustion cleanliness index is less than 1, and the flue gas stays in the high-temperature area of the first flue for

### Table 3. Simulated Working Conditions

| fuel   | calorific value/kJ·kg⁻¹ | biomass blending ratio/% | flue gas residence time before biomass blending/s | flue gas residence time after biomass blending/s |
|--------|--------------------------|--------------------------|-----------------------------------------------|-------------------------------------------------|
| Waste #5 | 4220                    | 7.85                     | 1.84                                             | 2.18                                              |
| Waste #6 | 3765                    | 10.46                    | 0.34                                             | 2.11                                              |

## Page 10

less than 2 s, which cannot effectively inhibit the generation of dioxin. It is necessary to impose stabilized combustion control measures.

2. When incinerating low-calorific-value waste in the waste incinerator, the use of biomass- and natural gas-stabilized combustion can effectively increase the temperature of the incinerator; due to the biomass being lower than the calorific value of natural gas, in the use of biomass-stabilized combustion, it is necessary to mix a large amount of biomass, which leads to an increase in the amount of flue gas after combustion. Biomass is a zero-carbon energy source; the use of its stabilized combustion will not introduce additional carbon emissions.

3. Low-calorific-value waste with calorific values of 4220 and 3765 kJ/kg was used to validate the stabilized combustion regulation model, and the accurate residence time in the high-temperature region of the flue gas was more than 2 s, which achieved the effect of stabilized combustion regulation.

AUTHOR INFORMATION

Corresponding Author
Dehong Gong – Electrical Engineering College, Guizhou University, Guiyang 550025, China; Email: dhgong@ gzu.edu.cn

Authors
Qian Wang – Electrical Engineering College, Guizhou University, Guiyang 550025, China; © orcid.org/0009-0008-1119-5954

## Page 11

Figure 13. Flue gas temperature distribution along the hearth height of the incinerator.

Zhengguang Huang – Electrical Engineering College, Guizhou University, Guiyang 550025, China; © orcid.org/0009-0001-5893-3466

Changyang Peng – Power China Guizhou Engineering Co., Ltd., Guiyang 550003, China

Jiandong Chen – Power China Guizhou Engineering Co., Ltd., Guiyang 550003, China

Jie Luo – Power China Guizhou Engineering Co., Ltd., Guiyang 550003, China

Jiangdong Zhu – Electrical Engineering College, Guizhou University, Guiyang 550025, China

Qingling Luo – Electrical Engineering College, Guizhou University, Guiyang 550025, China

Complete contact information is available at: https://pubs.acs.org/10.1021/acsomega.4c07552

Notes
The authors declare no competing financial interest.

ACKNOWLEDGMENTS
The research was sponsored by the Guizhou Province Science and Technology Support Program (QIANHEKE Support [2022] General 018).

NOMENCLATURE
PCDDs: polychlorinated dibenzo-\(p\)-dioxins
Fs: dibenzofuran
Bi: dimensionless number
\(T_{i+1}/T_i\): average flue gas temperature at the upper and lower cross sections
\(V_{i+1}/V_i\): average flue gas velocity at the upper and lower cross sections
\(\overline{V_i}\): flue gas temperature in a small area (m/s)
\(\overline{T_i}\): flue gas velocity in a small area (m/s)
\(t_i\): residence time of flue gas in the high-temperature small area \(i\) (s)
\(t\): residence time of flue gas in the high-temperature zone (s)
\(\Delta h\): height of the small area (m)
\(\tau_{clean}\): combustion cleanliness index
\(q\): calorific value of waste (kJ/kg)
\(c\): biomass blending ratio
\(\varphi\): bed porosity (kg/m³)
\(\rho_s\): solid-phase density (kg/m³)
\(V_s\): solid-phase velocity (m/s)
\(S_s\): mass source term
\(P_g\): gas pressure (Pa)
\(\sigma\): effective stress tensor in the bed calculation method (N/m²)
\(\tau\): shear stress tensor in the bed (N/m²)
\(q_i\): radiative heat flux (W/m²)
\(\lambda_s\): effective thermal conductivity of the bed (W/m·K)
\(\lambda_{50}\): electrical conductivity of solid materials (W/m·K)
\(\lambda_{sm}\): thermal transfer caused by random motion of particles (W/m·K)

REFERENCES
(1) China Statistical Yearbook 2023 (General No. 42); No.42 ed.; China Statistics Press Ltd., 2023.
(2) Jamalimoghadam, M.; Vakili, A. H.; Keskin, I.; Totonchi, A.; Bahmyari, H. Solidification and utilization of municipal solid waste incineration ashes: Advancements in alkali-activated materials and stabilization techniques, a review. J. Environ. Manage. 2024, 367, No. 122014.
(3) Sun, H.; Li, W.; Wang, J.; Qin, X.; Jin, L.; Tian, F.; Yang, T.; Zhang, F.; Chen, L.; Shi, Y.; et al. Integrated assessment of environmental and economic impact of municipal solid waste incineration for power generation: A case study in China. Heliyon 2024, 10, No. e33700.
(4) Han, X.; Chang, H.; Wang, C.; Tai, J.; Karellas, S.; Yan, J.; Song, L.; Bi, Z. Tracking the life-cycle greenhouse gas emissions of municipal solid waste incineration power plant: A case study in Shanghai. J. Clean. Prod. 2023, 398, No. 136635.
(5) Abdulyekeen, K. A.; Umar, A. A.; Patah, M. F. A.; Daud, W. M. A. W. Torrefaction of biomass: Production of enhanced solid biofuel from municipal solid waste and other types of biomass. Renewable and Sustainable Energy Reviews 2021, 150, No. 111436.
(6) Yang, N.; Zhang, H.; Chen, M.; Shao, L.; He, P. Greenhouse gas emissions from MSW incineration in China: Impacts of waste characteristics and energy recovery. Waste Management (Elmsford) 2012, 32, 2552–2560.
(7) Zafar, A. M.; Shahid, S.; Nawaz, M. I.; Mustafa, J.; Iftekhar, S.; Ahmed, I.; Tabraiz, S.; Bontempi, E.; Assad, M.; Ghafoor, F.; et al. Waste to energy feasibility, challenges, and perspective in municipal solid waste incineration and implementation: A case study for Pakistan. Chemical Engineering Journal Advances 2024, 18, No. 100595.
(8) Batuer, A.; Long, J.; Du, H.; Chen, D. Multi-products oriented copyrolysis of papers, plastics, and textiles in MSW and the synergistic effects. J. Anal. Appl. Pyrolysis 2022, 163, No. 105478.
(9) Qi, X.; Ma, X.; Yu, Z.; Huang, Z.; Teng, W. Numerical simulation of municipal waste and food digestate blending combustion and NOx reduction under oxygen-enriched atmospheres. Fuel (Guildford) 2023, 345, No. 128115.
(10) Qi, L.; Yuhui, S.; Wei, K.; Yanxin, C.; Xiaoming, W.; Zhongwen, L.; Huan, Z. Compositions analysis and anaerobic digestion characteristics on seasonal municipal solid waste. Chin. J. Environ. Eng. 2013, 7, 4507–4512.
(11) Li, Y.; Huang, S.; Wang, Q.; Li, H.; Zhang, Q.; Wang, H.; Wu, Y.; Wu, S.; Gao, J. Hydrogen transfer route and interaction mechanism during co-pyrolysis of Xilinhot lignite and rice husk. Fuel Process. Technol. 2019, 192, 13–20.
(12) Huang, Z.; Gong, D.; Peng, C.; Chen, J.; Luo, J.; Xu, Y.; Yang, L. Numerical Simulation Study on Combustion of Low Calorific Value Waste Blended with Biomass. Acs Omega 2024, 9, 14297–14309.
(13) Kim, K.; Kim, G.; Lee, B.; Jeon, C.; Keum, J. Methane Gas Coffiring Effects on Combustion and NOx Emission in 550 MW Tangentially Fired Pulverized-Coal Boiler. Acs Omega 2021, 6, 31132–31146.
(14) Haidan, Z.; Fanzhi, Z.; Xianming, F.; Zhen, L.; Guangxue, Z. Numerical simulation and experimental research on oil sludge co-firing in a 330 MW pulverized-coal boiler at low load condition. Therm. Power Gener. 2024, 53, 153–160.

## Page 12

(15) Liu, T.; Wang, Y.; Zou, L.; Bai, Y.; Shen, T.; Wei, Y.; Li, F.; Zhao, Q. Numerical investigation of stable combustion at ultra-low load for a 350 MW wall tangentially fired pulverized-coal boiler: Effect of burner adjustments and methane co-firing. Appl. Therm. Eng. 2024, 246, No. 122980.  
(16) Reyes-Urrutia, A.; Venier, C.; Mariani, N. J.; Nigro, N.; Rodriguez, R.; Mazza, G. A CFD Comparative Study of Bubbling Fluidized Bed Behavior with Thermal Effects Using the Open-Source Platforms MFiX and OpenFOAM. Fluids 2022, 7, 1.  
(17) Zalazar-Garcia, D.; Fernandez, A.; Cavaliere, L.; Deng, Y.; Soria, J.; Rodriguez, R.; Mazza, G. Slow pyrolysis of pistachio-waste pellets: combined phenomenological modeling with environmental, exergetic, and energetic analysis (3-E). Biomass Convers. Bioenergy 2024, 14, 9197–9215.  
(18) Yang, Y. B.; Yamauchi, H.; Nasserzadeh, V.; Swithenbank, J. Effects of fuel devolatilization on the combustion of wood chips and incineration of simulated municipal solid wastes in a packed bed. Fuel 2003, 82, 2205–2221.  
(19) Chen, J.; Tang, J.; Xia, H.; Yu, W.; Qiao, J. Modelling the furnace temperature field of a municipal solid waste incinerator using the numerical simulation and the deep forest regression algorithm. Fuel 2023, 347, No. 128511.  
(20) Yang, Y. B.; Goh, Y. R.; Zakaria, R.; Nasserzadeh, V.; Swithenbank, J. Mathematical modelling of MSW incineration on a travelling bed. Waste Manage. 2002, 22, 369–380.  
(21) Yang, Y. B.; Phan, A. N.; Ryu, C.; Sharifi, V.; Swithenbank, J. Mathematical modelling of slow pyrolysis of segregated solid wastes in a packed-bed pyrolyser. Fuel 2007, 86, 169–180.  
(22) Pollution control standards for domestic waste incineration; National Standard of the People's Republic of China, 2024.  
(23) Lin, X.; Wang, X.; Ying, Y.; Wu, A.; Chen, Z.; Wang, L.; Yu, H.; Zhang, H.; Ruan, A.; Li, X.; et al. Formation pathways, gas-solid partitioning, and reaction kinetics of PCDD/Fs associated with baghouse filters operated at high temperatures: A case study. Sci. Total Environ. 2023, 857, No. 159551.  
(24) Chong, L.; Su-Fen, L. Thesis, 2014.  
(25) Yanqun, Z.; Junjie, W.; Yanwei, X. U.; Chaoqun, X. U.; Yong, H. E.; Zhihua, W. Optimization of Deposition Prevention Structure of a Grate Type Municipal Solid Waste Incinerator Based on CFD Numerical Simulation. J. Chin. Soc. Power Eng. 2023, 43, 483–490.  
(26) Xu, J.; Liao, Y.; Yu, Z.; Cai, Z.; Ma, X.; Dai, M.; Fang, S. Combustion of paper sludge in a 750 t/d waste incinerator and effect of sludge moisture content: A simulation study. Fuel 2018, 217, 617–625.  
(27) Fan, H.; Gu, J.; Hu, S.; Yuan, H.; Chen, Y. Co-pyrolysis and co-gasification of biomass and polyethylene: Thermal behaviors, volatile products and characteristics of their residues. J. Energy Inst. 2019, 92, 1926–1935.  
(28) Wang, S.; Dai, G.; Yang, H.; Luo, Z. Lignocellulosic biomass pyrolysis mechanism: A state-of-the-art review. Prog. Energy Combust. Sci. 2017, 62, 33–86.  
(29) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(30) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(31) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(32) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(33) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(34) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(35) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(36) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(37) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(38) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(39) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(40) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(41) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(42) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(43) Chao-Fan, T.; Jian-Jun, L. I.; Guo-Jun, W.; Jian, Z.; Jun-Wu, Z. Improved Num-Local Piecewise Polynomial Fitting Algorithm for Accurate Correction of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 2024, 44, 1073–1080.  

(44) Chao-Fan, T.; Jian

