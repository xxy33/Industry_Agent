## Page 1

Analysis of Melting Phenomena in a DC Plasma Ash Melting Furnace

Akira Noma, \(^{*,†}\) Masayuki Mawatari, \(^{†}\) Chuhachi Goto, \(^{†}\) Younosuke Hoshi, \(^{†}\) Keita Inoue, \(^{§}\) and Kunio Yoshikawa \(^{§}\)

Yokohama Research & Development Center, Technical Headquarters, Mitsubishi Heavy Industries, Ltd., 1-8-1 Sachiura, Kanazawa-ku, Yokohama, Postal code 236-8515, Japan, Yokohama Dockyard & Machinery Works, Mitsubishi Heavy Industries, Ltd., 1-8-1 Sachiura, Kanazawa-ku, Yokohama, Postal code 236-8515, Japan, and Tokyo Institute of Technology, 4259 Nagatsuta, Midori-ku, Yokohama, Postal code 226-8502, Japan

When we design a DC plasma ash melting furnace, it is necessary to evaluate some performances, such as complete ash melting, continuous slag overflow, good durability of the refractory, and high thermal efficiency. However, up to now, we have had to rely on experience to design the furnace because various phenomena are complicatedly related to each other. The purpose of this study is to establish the evaluating method to design a DC plasma ash melting furnace. In this study, we made clear the melting phenomena in a DC plasma ash melting furnace by employing simulation approaches as well as measurement of a commercially operating furnace. In measurement, we selected the infrared camera which can visualize the interior of the commercially operating DC plasma ash melting furnace through dusty atmosphere. As a result, we observed that the liquid slag surface was covered with floating ash. Also, we measured the overflowed slag temperature near the outlet of the commercially operating furnace by using an inserting-type thermocouple protected by a resistant sheath. In the numerical simulation approaches, we modeled the ash covering area visualized in the commercially operating furnace by both ash and slag as separate fluids whose properties depend on the temperature, and we carried out a three-dimensional analysis to calculate ash covering area. We carried out an electrical and thermal fluid analysis, taking account of the electrical resistance and the viscosity of slag. The validity of the simulation model was demonstrated by comparing the simulation results with the measurements of the commercial operating furnace. Both measurements and simulation results led to a conclusion that the ash covering area grew larger and the slag temperature near the outlet became higher when we increased the ash feeding rate into the furnace and that these phenomena shorten the life of the refractory. This simulation model is useful for evaluating performances when we design a DC plasma ash melting furnace.

Introduction

In Japan, more than 6 million tons of ash are generated from waste incinerators in a year, and most of them are landfilled. However, landfill sites for big cities are rapidly becoming insufficient in recent years, and social needs for ash melting furnaces have been increasing. Especially, there are high demands for ash melting furnaces which decrease volume of wastes and make them harmless and usable material. When we design a DC plasma ash melting furnace, it is necessary to evaluate some performances, such as complete ash melting, the continuous slag overflow, high durability of the refractory, and high thermal efficiency. Especially, evaluation of the durability of the refractory is important because the life of the refractory is only a few months because of the strong corrosion effect of ash. So the maintenance cost of the refractory takes most of the total cost. However, up to now, we have not been able to evaluate these performances and had to rely on experience, because various phenomena are complicatedly related to each other. The purpose of this study is to establish the evaluating method of a DC plasma ash melting furnace which can be used in the design of the melting furnace. In this study, we made clear the melting phenomena in a DC plasma ash melting furnace by employing simulation approaches as well as measurement of a commercially operating furnace. There is a study on constant measurement of the gas temperature in ash melting furnaces by using thermocouples, \(^{1}\) and another study deals with constant measurement of the temperature by using thermocouples buried in the refractory. \(^{2}\) However, there is no study on the observation of the interior through the dusty atmosphere in commercially operating furnaces and on temperature measurement of the slag itself, which has a strong corrosion effect in commercially operating furnaces. Several numerical studies on melting furnaces have been carried out: a mathematical modeling of the arc region in a direct current electric arc furnace, \(^{3}\) a study aimed at clarifying only the slag flow in the plasma furnace, \(^{4}\) a two-dimensional axis symmetric simulation of heat transfer, fluid flow, and electromagnetic phenomena in the molten slag and in the metal pool regions of ESR (electroslag remelting process) systems, \(^{5}\) a two-dimensional axis symmetric simulation of heat transfer, fluid flow, and electromagnetic phenomena in the arc and in the molten pool regions of a plasma arc furnace, \(^{6}\) and an electromagnetic and thermal fluid dynamics analysis for the AC electric resistance furnace. \(^{7}\) However, there is no study which models the ash based on the observation and measurement in commercially operating DC plasma ash melting furnaces, and there is no three-dimensional analysis of electrical and thermal fluid dynamical phenomena for a DC plasma ash melting furnace by taking account of temperature dependence of the electrical resistance and the viscosity of slag made from ash coming from waste incinerators. So these studies are not

## Page 2

enough to explain the ash melting phenomena in DC plasma ash melting furnaces, and we cannot reflect these results on designing the furnaces.

In this study, we selected the infrared camera, which can visualize the interior of commercially operating DC plasma ash melting furnaces through dusty atmosphere. By using this camera, we successfully observed that the liquid slag surface was covered with floating ash and the size and shape of the ash covering area was confirmed. Next we measured the overflowed slag temperature near the outlet of a commercially operating furnace by using an inserting-type thermocouple protected by a resistant sheath. In the numerical simulation approaches, we modeled the ash covering area visualized in the commercially operating furnace by both ash and slag as separate fluids whose properties depend on the temperature, and we carried out a three-dimensional analysis to calculate ash covering area. We carried out an electrical and thermal fluid analysis by taking account of the electrical resistance and the viscosity of slag made from ash coming from waste incinerators. The validity of the simulation model was demonstrated by comparing the simulation results with the measurements in the commercially operating furnace. The purpose of this study is to establish the method of evaluating performances, such as complete ash melting, the continuous slag overflow, high durability of the refractory, and high thermal efficiency, to design a DC plasma ash melting furnace.

**System**

Figure 1 shows the flow diagram of a DC plasma ash melting furnace. The bottom ash and the fly ash produced from waste incinerators are mixed and then are fed into the plasma furnace. The bottom ash remains at the bottom of incinerators, and the fly ash is caught by bag filters installed with incinerators. There is a \(N_2\) plasma formed between the main electrode (cathode) and the bottom electrode (anode). The electric current runs from the anode to the cathode through the metal layer, the slag layer, and the plasma. The ash changes into the molten slag in the plasma furnace, and the slag overflows from the outlet. The exhaust gas goes from the slag outlet to the secondary combustion chamber. The inside wall of the furnace is made of refractory, and the refractory is covered by a water-cooled jacket to protect the furnace from the high-temperature molten slag which has a strong corrosion effect.

**Measurement in a Commercially Operating Furnace**

To investigate the phenomena in the plasma ash melting furnace, we visualized the plasma furnace and we measured the slag temperature near the outlet.

**Visualization of the Inside of the Plasma Furnace**

The dust derived from the ash and the powder generated from cooled chloride vapor near the wall reach to the amount of some \(10 \text{ g/m}^3\) particles in plasma ash melting furnaces, which prevents us from seeing even the plasma itself with naked eyes during the ash feeding time, as shown in the right picture of Figure 2. Therefore, we adopted a long-wavelength infrared camera (IR camera) which can permeate through particles to visualize the interior of the plasma ash melting furnace. The wavelengths of commercial IR cameras are near 1.0, 3.0–5.0, and 8.0–14.0 \(\mu \text{m}\). If we assume Rayleigh scattering to correlate the wavelength with the ray permeation, the scattering coefficient of the ray is in inverse proportion to wavelength to the fourth power,\(^6\) as shown in eq 1. So the longer the wavelength becomes, the easier the infrared can go through the dense atmosphere. The observations with all the commercially available IR cameras showed that only the \(8.0–14.0 \mu \text{m}\) IR camera can visualize the electrode, the plasma, and the ash, as shown in Figure 3. Other IR cameras cannot visualize all of them under the influence of particles. The \(8.0–14.0 \mu \text{m}\) IR camera showed that ash covering area spread near the outlet (as shown in Figure 4) and that the slag below the electrode rose from the bottom. Figure 4 shows the horizontal cross section of the furnace at the slag liquid surface.

\[
\tau_r = e^{-A/\lambda^4}L \tag{1}
\]

**Measurement of the Slag Temperature**

Normal thermocouples protected with sheaths are made molten by slag’s strong corrosion effect in some minutes. So we used a B-type thermocouple protected with a \( \text{MoZrO}_2 \) sheath to measure the slag temperature in the plasma furnace. The measuring point was near the outlet and \(20 \text{ mm}\) below the slag surface. The slag temperature fluctuated between \(1400\) and \(1600^\circ \text{C}\). We found it difficult to measure the slag temperature continuously because the thermocouple broke down within \(4 \text{ h}\) after inserting it into the molten slag.

## Page 3

### Figure 4. Sketch of ash covering area.

### Figure 5. Simulation model.

### Numerical Simulation

**Assumptions.** In this study, we used general purpose simulation software "STREAM", and the following assumptions were made. Figure 5 shows the simulation model. This figure shows a vertical cross section between the ash feeding port and the slag outlet.

(1) The calculation domain is the slag and the ash region, and the flow is in steady state.

(2) This is a three-dimensional thermal fluid dynamical analysis to calculate the size and shape of the ash covering area.

(3) The slag and the ash are regarded as one fluid, and melting of the ash and solidification of the slag are expressed as a function of temperature by taking account of temperature dependency of each property.

(4) The fluid is in laminar flow because the velocity of the slag and the ash is low.

(5) The ash is a Bingham fluid, and the slag is a Newtonian fluid.

(6) The fluid is in incompressible flow, and expansion of volume is expressed by the buoyancy.

(7) This simulation takes account of radiation from the slag surface to the wall.

(8) This simulation takes account of the joule heating of the slag region. However, this simulation neglects the joule heating of plasma and the metal region because they are smaller than the joule heating of the slag.

(9) This simulation neglects the heat transfer from the plasma to the slag surface and neglects the shearing force of plasma.

(10) The magnetic force is smaller than the flow force because the slag and the ash are much heavier than the gas. Therefore, this simulation neglects the magnetic force to simplify the calculation.

### Table 1. Analogy between the Heat Flux and the Electrical Current Density

| flux    | heat flux | electrical current density |
|---------|----------|---------------------------|
| Laplace equation | Fourier's equation | Ohm's equation |
|         | (1) \( q = -\lambda \nabla T \) | (1) \( J = -1/\rho \nabla V \) |
|         | (2) \( \nabla^2 T = 0 \) | (2) \( \nabla^2 V = 0 \) |
|         | \( q \) (W/m²) | \( J \) (A/m²) |
|         | \( \lambda \) [W/(m K)] | \( \rho_e \) (Ωm) |
| analogy   | \( q \rightarrow \) | \( -J \) |
|         | \( 1/\lambda \rightarrow \) | \( -\rho_e \) |
|         | \( \lambda \rightarrow \) | \( -\sigma \) (S/m) |

(11) The metal layer is regarded as solid.

**Governing Equations.** The governing conservation equations used for the numerical simulation are shown in eqs 2-4. We added the term of the buoyancy convection to conservation of momentum, and we added the term of the joule heating to conservation of energy.

\[
\frac{\partial \mu_i}{\partial x_i} = 0 \tag{2}
\]

(Conservation of mass)

\[
\frac{\partial \rho \mu_i}{\partial t} + \frac{\partial \rho \mu_i \mu_j}{\partial x_j} = \frac{\partial P}{\partial x_i} + \frac{\partial}{\partial x_j} \mu \frac{\partial \mu_i}{\partial x_j} - g \beta \rho (T - T_0) \tag{3}
\]

(Conservation of energy)

\[
\frac{\partial \rho C_p T}{\partial t} + \frac{\partial \mu_i \rho C_p T}{\partial x_j} = \frac{\partial}{\partial x_j} \lambda \frac{\partial T}{\partial x_j} + Q_{\text{joule}} \tag{4}
\]

### Electrical Model

We used the analogy between the density of the electrical current and the heat flux to shorten the calculation time. To explain the method more concretely, we calculate the Ohm's equation using the user subroutine of the fluid dynamical simulation because the Fourier's equation and the Ohm's equation are in the same style, as shown in Table 1. The joule heating shown in eq 5 is added to eq 4. Figure 6 shows the procedure of the electrical and the fluid dynamical analysis. We added the electroanalysis subroutine to the fluid simulation for calculating the slag's joule heating.

\[
Q_{\text{joule}} = \rho_e J^2 \tag{5}
\]

### Modeling of Ash and Slag

We regarded both the ash and the slag as separate fluids whose properties depend on the temperature. Visualization of

## Page 4

the commercially operating furnace made clear the phenomenon that the ash covers on the liquid slag surface. We modeled this phenomenon in the numerical simulation by regarding the fluid as the ash when the temperature was below the melting point and increasing the buoyancy on the ash.

Thermophysical Properties

There are no thermophysical properties of the ash and the slag coming from the waste incinerators. So we measured the following properties in this study.

(1) Specific Resistance of the Slag. We referred to data on the electrical specific resistance of the steel slag, but there are no data on the electrical specific resistance of the molten slag produced from the ash coming from waste incinerators. So we measured the electrical specific resistance of the molten slag produced from the ash coming from a waste incinerator by adopting the method used for the steel slag. We used a millihohm meter employing the high frequency alternating current to avoid the polarization. The experimental device is shown in Figure 7. The melting pot filled with the slag was installed in the electric furnace, and two platinum electrodes were inserted into the slag and heated. An alternating voltage was supplied to platinum electrodes, and the reactance, the capacitance, and the resistance were measured, respectively. After the experiment, the liquid level of the slag was recorded and the same experiment was done in the normal temperature with KOH aqueous solution whose electrical specific resistance was already known, and the electrical specific resistance of the slag was calculated by comparing the electrical resistance of the slag with the electrical resistance of KOH aqueous solution. Figure 8 shows the specific resistance of the slag in the temperature range from 1000 to 1500 °C. The electrical specific resistance decreases with increasing temperature and is \(\sim 1.0 \Omega m\) at 1400 °C. We approximated the electrical specific resistance, assuming the exponential equation in the simulation model as a function of the temperature as shown in Table 2.

(2) Viscosity of Slag. We referred to data on the viscosity of the steel slag, but there are no data on the viscosity of the molten slag produced from the ash coming from the waste incinerators. So we measured the viscosity of the molten slag produced from the ash coming from a waste incinerator by adopting the method used for the steel slag. The measuring device of the slag viscosity is shown in Figure 9. The melting pot filled with the slag was installed in the electric furnace, and the rod of the B-type viscometer was inserted into the slag and heated. The atmosphere in the electric furnace was purged by nitrogen gas, as the one in the commercial furnace was nitrogen. We set the shearing speed of 4.1/s. The viscosity of the slag is plotted against temperature, as shown in Figure 10. The viscosity of the slag decreases with an increase of temperature and is \(\sim 1.0 Pa \cdot s\) at 1500 °C. We approximated this by an equation in the simulation model as a function of temperature.

(3) Specific Heat of Ash and Slag. We measured the specific heat of the ash and the slag by using DSC (differential scanning calorimetry). The DSC result was too complicated to be modeled because of the volatile chlorides in the ash. So we simplified the result, as shown in Figure 11. We added the averaged latent heat to the base specific heat in the temperature range where the slag discharges latent heat, as shown in eq 6.

(4) Ash as a Fluid. It is necessary to regard the powdered ash as a fluid for modeling. When the ash fell down into the melting furnace, it started flowing over the surface at a specific

### Table 2. Physical Properties

| Property                  | Mixed ash | slag |
|---------------------------|-----------|------|
|                           | bottom/fly = 10:3 | solid | liquid |
| (1) bulk (kg/m³)         | \( T < 1250 \, ^\circ \text{C} \): 1000 | 2800 |  |
|                           | \( 1250 \, ^\circ \text{C} \leq T \): 2800 |  |  |
| (2) viscosity coefficient (Pa·s) | Bingham fluid | | |
|                           | \( \tau_0 = 100 \, \text{Pa} \) | | |
|                           | \( \mu_0 = 1.0 \times 10^{-3} \, \text{Pa} \cdot \text{s} \) | | |
| (3) expansion rate (1/°C) | | | |
|                           | \( 1008 \) | 1008 |  |
| (4) specific heat (J/(kg °C)) | | | |
|                           | 0.14 | 1.4 | 2.8 |
| (5) thermal conductivity (W/(m K)) | | | |
|                           | | | |
| (6) latent heat (J/kg) | | | |
|                           | | | |
| (7) melting point (°C) | | | |
|                           | | | |
| (8) electrical specific resistance (Ωm) | | | |
|                           | \( 997 \leq T < 1063 \, ^\circ \text{C} \): 1/3 x 1.32 x 10^{-12} \exp[4.02 x 104/(T + 273)] \) | | |
|                           | \( 1063 \leq T < 1527 \, ^\circ \text{C} \): 1/3 x 3.61 x 10^{-6} \exp[2.04 x 104/(T + 273)] \) | | |
|                           | | | |
|                           | (1/3 is fitting coefficient) | | |

## Page 5

repose angle. So we treated the ash as a Bingham fluid, as shown in eq 7. We decided \(\tau_0\) and \(\mu_0\) from the result of the repose angle test at 1000 °C in a small electrical furnace. Table 2 shows the physical properties used in this simulation.

(Increased specific heat) 
\[
C_p^* = C_p + \frac{L}{T_s - T_f} \quad (6)
\]

(Bingham fluid) 
\[
\mu = \tau_0 \gamma^{-1} + \mu_0 \quad (7)
\]

Boundary Conditions

(1) Slag Surface. The top wall and the side wall are heated by the radiation from slag surface and plasma radiation and gas heat transfer. In this model, we assumed that the radiation from the slag surface is the only heat transfer mechanism. The fitting coefficient \(C_1\) in eq 8 was decided based on the measurement in the commercially operating furnace. We assumed that the ash surface was heat insulating, where \(T_w = 1260 \, ^\circ \text{C}, \epsilon_s = 0.4, \epsilon_w = 0.7\), and \(C_1 = 2.0\).

\[
q_s = \sigma (T_s^4 - T_w^4) \frac{C_1}{(1/\epsilon_s) + (1/\epsilon_w) - 1} \quad (8)
\]

(2) Heat Transfer between Ash and Slag. When the ash melts, it changes into particles which spread in the slag pool and the heat transfer area becomes larger. So this model expressed that the heat transfer area increases as the thermal conductivity of the slag near the ash increases. The fitting coefficient \(C_2\) in eq 9 was decided based on the measurement in the commercially operating furnace, where \(\delta = 20 \, \text{mm}, \lambda_s = 2.8 \, \text{W/(m K)},\) and \(C_2 = 3.0\).

\[
\alpha = \frac{C_2 \lambda_s}{\delta} \quad (9)
\]

(3) Other Assumptions. Heat transfer between the wall and the molten slag was 250 W/(m² K), and heat transfer between the jacket plate and the water was 3500 W/(m² K). Inlet temperature of ash and water temperature was 30 °C. A reference point of voltage (=0 V) was the slag surface, and the electrical current density was provided uniformly in the electrode area of the slag surface. The thermal conductivity of the metal was 40 W/(m K), and the thermal conductivity of each part refractory was set at 1.0–24 W/(m K) as the commercially operating furnace was designed.

Results and Discussions

We measured and calculated the commercially operating furnace whose inside diameter was \(\varphi 3.1 \, \text{m}\) and slag depth was 200 mm.

(1) Comparison of Simulations with Measurements. The ash covering area and the distribution of temperature are shown in Figure 11. The area below the ash melting point is the ash covering area painted gray in this figure. The upper figure shows the slag surface. The ash feeding port is located at the left side, and the slag outlet is located at the right side. The lower figure shows the vertical cross section between the ash feeding port and the slag outlet. The ash covering area observed in the commercially operating furnace and the measured slag temperature near the outlet are shown in this figure. The highest temperature point is located in the center of the slag surface, and the temperature is uniform in the horizontal direction, while there is \(\sim 400 \, ^\circ \text{C}\) temperature difference in the vertical direction. The ash covering area agrees well with the visualization result shown in Figure 4, and the temperature near the outlet, which is \(\sim 1550 \, ^\circ \text{C}\), agrees well with the measurement. So the validity of the simulation model is demonstrated.

(2) Distribution of the Velocity. Figure 12 shows the distribution of the velocity to understand the detailed phenomena in the furnace. Inside the slag pool, there is a rising flow at the center of the slag pool. The downflow cooled by the wall is

## Page 6

observed near the wall, and the buoyant natural convection flow is formed in the entire slag pool. On the surface, the flow consists of the slag flow rising radially from the center of the furnace, the ash flow generated by the feeding going along the circle to the direction of the outlet, the slag flow moving backward in the boundary between the ash and the slag, and the slag overflow to the outlet.

### Table 3. Conditions and Results of the Calculation

| item          | case 1 | case 2 |
|---------------|--------|--------|
| conditions     | feeding rate (t/h) | 1.55 | 1.80 |
|               | power (kW) | 1562 | 1843 |
| results        | outlet slag temperature (cal) (°C) | 1592 | 1632 |
|               | outlet slag temperature (meas) (°C) | 1571 | 1621 |
|               | ash covering area (calc) (%) | 81 | 86 |
|               | ash covering area (meas) (%) | 80 | 90 |

(3) Distribution of Joule Heating. Figure 13 shows the distribution of the joule heating to analyze the rising flow at the center of the slag pool. It is presumed that the joule heating concentrates in the center of the slag pool and that its buoyancy generates the rising flow that leads large natural convection in the entire slag pool.

(4) Distribution of Electric Current and Voltage. Electric current distribution and voltage distribution are shown in Figure 14. The electric current concentrates at the center of the furnace on the slag surface. It spreads a little from the main electrode in the direction of the slag outlet. The voltage also concentrates under the main electrode, and the voltage outside from one-third of the furnace radius is <20 V. It is distributed in the range of ~300 V in the vertical direction, and the voltage drop around the surface is large. The electrical current and the joule heating concentrate at the center of the slag pool, and its buoyancy generates the rising flow that leads large natural convection in the entire slag pool.

### Influence of Ash Feeding Rate

We measured the temperature and the ash covering area in the commercial plasma ash melting furnace by changing the feeding rate of the ash and compared them with the result estimated by using the electrical and fluid dynamical model. Table 3 shows the conditions and results of the simulation and results of measurement, when the feeding rate of ash is 1.55 t/h (case 1) and 1.80 t/h (case 2). The ash covering areas obtained from the simulation and observed in the commercial furnace are compared in Figure 15. In this figure, the ash covering area observed in the commercial furnace is shown with the short-dashed line. We also show both the temperature calculated from the simulation and the temperature measured in the commercial furnace by using an expendable-type thermocouple. The ash covering area of the simulation agrees well with the one of observation result, though they have a small difference in the shape. The slag temperature near the outlet calculated from the simulation was 10-20 °C higher than the

### Figure 12. Distribution of the velocity (upper is the horizontal cross section at the slag surface, lower is the vertical cross section).

### Figure 13. Distribution of the joule heating (upper is the horizontal cross section at the slag surface, lower is the vertical cross section).

### Figure 14. Distribution of the electric current and the voltage (upper is the horizontal cross section at the slag surface, lower is the vertical cross section).

## Page 7

one of measurement, which difference is very small. Therefore, we confirmed the validity of the simulation model. The durability of the refractory in case 2 may be lower than that in case 1 because the slag temperature near the outlet is over 1600 °C in case 2 when the ash feeding rate increases. A decrease of the electric power to decrease the slag temperature near the outlet may result in the spread of unmelted ash covering area. So we need to lower the electric power in the range that unmelted ash does not flow to the outlet. Therefore, the optimum operating condition is one that satisfies both the high durability of the refractory and the complete melting of the ash. This simulation model is effective to estimate whether the unmelted ash flows to the outlet or not and to estimate the durability of the refractory. We will collect the commercially operating furnace data about the ash covering area and the durability of the refractory.

Conclusion

We studied the melting phenomena in a DC plasma ash melting furnace through simulation approaches as well as measurement of a commercially operating furnace, and the following conclusions were obtained.

(1) We successfully visualized the interior of a DC plasma ash melting furnace through dusty atmosphere by using an 8–14 μm infrared camera and observed that the liquid slag surface was covered with floating ash.

(2) The slag temperature near the slag outlet in the commercial operating furnace was measured to be in the range from 1400 to 1600 °C by using a B-type thermocouple protected with a MoZrO₂ sheath.

(3) In the numerical simulation approaches, we had three-dimensional analysis of electrical and thermal fluid dynamical phenomena taking account of temperature dependency of the electrical resistance and the viscosity of the slag. Also, we modeled the ash covering area visualized in the commercial operating furnace by regarding both the ash and the slag as separate fluids whose properties depend on the temperature.

(4) The validity of the simulation model was demonstrated by comparing the simulation results with the experimental measurements of the commercial operating furnace.

(5) Both the experimental measurements and simulation results led to the conclusion that the ash covering area becomes larger and the slag temperature near the outlet rises higher when we increase the ash feeding rate supplied into the DC plasma ash melting furnace.

(6) This simulation model is useful to clarify whether the unmelted ash flow goes to the outlet or not and to estimate the durability of the refractory in a DC plasma ash melting furnace.

Nomenclature

\( A = \) coefficient \( C_p = \) specific heat

\( C_p^* = \) specific heat added with the latent heat \( C_1, C_2 = \) fitting coefficient \( g = \) gravity \( I = \) electrical current \( J = \) electrical current density \( L = \) distance of penetrate \( P = \) pressure of fluid \( Q_1 = \) joule heating of slag \( Q_L = \) latent heat \( q_s = \) heat flux of slag surface \( T = \) temperature \( T_f = \) ending temperature of the latent heat discharge \( T_s = \) starting temperature of the latent heat discharge, slag temperature \( T_w = \) wall temperature \( T_0 = \) standard temperature \( t = \) time \( U, u = \) velocity of fluid \( V = \) electrical voltage \( x = \) position of fluid \( \alpha = \) heat transfer coefficient between slag and ash \( \beta = \) expansion rate of volume \( \gamma = \) shearing velocity of ash \( \delta = \) boundary layer of temperature \( \epsilon_s = \) emissivity of slag \( \epsilon_w = \) emissivity of wall \( \lambda = \) thermal conductivity \( \lambda_s = \) wavelength of ray \( \lambda_s = \) thermal conductivity of slag \( \mu = \) viscosity of fluid \( \mu_0 = \) viscosity of ash decided from the experiment \( \rho = \) density of fluid \( \rho_e = \) electrical specific resistance of slag \( \sigma = \) Stephan–Boltzman coefficient \( \tau_f = \) transmissivity of ray \( \tau_0 = \) shearing stress of ash decided from the experiment

Subscripts

\( i, j = \) \( i, j \) follows the Einstein’s summation law

Literature Cited

(1) Gen, J.; Toshirou, A. Test Plant Results of Plasma Municipal Ash Melting Furnace; Ebara technical report (in Japanese); Ebara Corporation: Tokyo, Japan, 1994; Vol. 111, pp 26–32.

(2) Kouji, A.; Akira, K. Plasma Slagging System for Incineration Ash; KHI technical report (in Japanese); Kawasaki Heavy Industries, Ltd.: Tokyo, Japan, 1995; Vol. 125, pp 2–7.

(3) Marco, K.; Gerardo, I. Mathematical Modeling of a DC Electric Arc-Dimensionless Representation of a DC Arc. ISIJ Int. 2003, 43 (8), 1167–1176.

(4) Tomio, S.; Yasuo, H. Plasma Melting Process for Municipal Solid Ash Waste Incineration; R&D Kobe Steel Engineering Reports (in Japanese); Kobe Steel Group: Kobe, Japan, 1995; Vol. 45 (No. 2), pp 6–10.

(5) Szekely, J.; Dilarwari, A. H. The mathematical modeling of slag and metal flows in the ESR process. Int. Conf. Vac. Metall. Electroslag. Remelting Process. 1977, 157, 160.

(6) Seungho, P.; Hoa, D. N. Numerical modeling of multiphase plasma/soil flow and heat transfer in an electric arc furnace. Int. J. Heat Mass Transfer 1995, 38 (7), 1161–1171.

(7) Mitsuhiro, T.; Katsuhiro, I. Electro-magnetic and Thermal Fluid Dynamics Analysis of NKK Electric Resistance Furnace; NKK technical report (in Japanese); NKK: Tokyo, Japan, 2002; No. 176, pp 21–25.

(8) Infrared rays technology research meeting. Infrared rays engineering foundation and application (in Japanese); 1991; pp 84–85.

(9) Allibert, M. Slag Atlas, 2nd ed.; Verlag Stahlseisen GmbH.: Germany, 1995.

Received for review November 29, 2005
Revised manuscript received April 12, 2006
Accepted April 20, 2006

