## Page 1

Mathematical modelling of MSW incineration on a travelling bed

Y.B. Yang, Y.R. Goh, R. Zakaria, V. Nasserzadeh, J. Swithenbank*

Sheffield University Waste Incineration Centre (SUWIC), Sheffield University, Mappin Street, Sheffield S1 3JD, UK

Abstract

The rising popularity of incineration of municipal solid waste (MSW) calls for detailed mathematical modelling and understanding of the incineration process. In this paper, governing equations for mass, momentum and heat transfer for both solid and gaseous phases in a moving bed in a solid-waste incineration furnace are described and relevant sub-models are presented. The burning rates of volatile hydrocarbons in the moving bed of solids are limited not only by the reaction kinetics but also the mixing of the volatile fuels with the under-fire air. The mixing rate is averaged across a computation cell and correlated to a number of parameters including local void fraction of the bed, gas velocity and a length scale comparable to the particle size in the bed. A correlation equation is also included to calculate the mixing in the freeboard area immediately next to the bed surface. A small-scale fixed bed waste incinerator was built and test runs were made in which total mass loss from the bed, temperature and gas composition at different locations along the bed height were measured. A 2-D bed-modelling program (FLIC) was developed which incorporates the various sub-process models and solves the governing equations for both gases and solids. Thermal and chemical processes are mainly confined within a layer about 5-9 times in thickness of the averaged particle size in the burning bed. For a large part of the burning process, the total mass loss rate was constant until the solid waste was totally dried out and a period of highly rising CO emission followed. The maximum bed temperature was around 1200 K. The whole burning process ended within 60 min. Big fluctuations in species concentration were observed due to channelling and subsequent 'catastrophic' changes in the local bed conditions. Reasonably good agreement between modelling and measurements has been achieved. Yet the modelling work is complicated by the channelling phenomenon in the bed. Numerical simulations without consideration of the channelling effect produced very good agreement with experiments concerning the total mass loss, but significant discrepancy exists for temperature and gas composition profiles. Transient phenomena such as the breaking of waste particles and the "catastrophic" creation of new burning channels occurring during waste incineration is a vital area requiring further investigation at the fundamental level. The underlying theory of bed behaviour must be extended to include these transient events. © 2002 Elsevier Science Ltd. All rights reserved.

1. Introduction

The growing scarcity of dumping sites for municipal solid waste and the increasing environmental problems with landfill have led to more stringent regulations on and increasing cost of waste disposal in many countries. A lot of alternative methods have been proposed, and among them, waste incineration has been gaining more and more popularity by significantly reducing the volume of collected material into an inert residue and at the same time producing a combination of heat and electricity.

The first municipal waste incinerator was built in 1876 in the UK (Reimann and Hammerli, 1995). It featured a packed bed combustor which was operated in a discontinuous way. Although there have been many improvements in the furnace design ever since, packed bed combustion is still the most common method of incinerating municipal solid waste. A layer of solid particles are packed on a grate at the bottom of the incinerator and an air feed is supplied to the furnace. If also the solid material is supplied continuously, a moving bed incinerator results. Most of the combustible material in waste is burned in the bed and its immediately adjacent freeboard region, producing \(CO_2\) and \(H_2O\) if sufficient air is supplied, or plus \(CO\) and unburned hydrocarbons if there is a lack of oxygen in bed, which are then burned in the over-bed region by adding secondary air. The solid products are bottom ash and fly ash.

Accurate modelling of the sophisticated thermal and chemical processes in packed-bed incineration of waste is a challenge to scientists, considering the wide variations in waste composition and the many different pollutants.

## Page 2

they may be generating. Nevertheless, mathematical modelling is a necessity, and a comprehensive and advanced computer program needs to be developed which can predict not only the burn-out of various wastes but also the formation of major pollutants and toxic materials. The work presented in this paper is part of a continuous effort by the authors to achieve this goal. In this paper, governing equations for mass, momentum and heat transfer for both solid and gaseous phases in a moving packed bed of waste solids are described and relevant sub-models are presented. A 2-D interactive computer program has been developed to solve all the concerned equations numerically, and theoretical predictions were made of the burning of a high-moisture and high-volatile solid waste in a moving packed bed. Validation of the numerical simulation was achieved by building and firing a bench-top stationary incinerator. Total mass loss rate, temperature and gas compositions at different locations along the bed height as a function of time were measured and compared.

The early attempt to model the incineration processes in packed-beds of wastes dates back to at least 1970s (Essenhigh and Kuo, 1970). The past few years, however, have been seeing a dramatic increase in the modelling work thanks to the growing interests in the waste incineration technology during the last decade. Peters (1995) summarised the general governing equations for both gaseous and solid phases in a moving bed, and Goh et al. (1998, 1999) carried out numerical calculations in a stationary shrinking bed of solid waste material. Other recent important work include those by Swithenbank et al. (1997), Beckmann et al. (1997), Kremer et al. (1999), Larfeldt et al. (2000), Pattikangas et al. (2000) and Zakaria et al. (2000), among many others. Most of the past work, however, were more on the empirical side and usually have not been able to give the spatial details of the incineration processes within the packed-beds. The current paper works on a much more detailed scale. The whole bed and the freeboard area above are divided into many small volumes, the transport equations concerning the flow, heat transfer and combustion of the solid and gas phases are then discretised over these volumes or cells, and solved iteratively over the whole computation domain. The computation gives the results on the distributions of temperature, waste components, gas species and other properties both within the bed and in the freeboard space. Individual process rates such as moisture evaporation, volatile devolatilization and char burning etc. can easily be monitored and analysed. Other features of the program include estimation of the channelling effect and analysis of the transient effects of changing the waste input or other bed operating conditions.

The following sections introduce the development of the numerical program and the comparison of numerical predictions against the experimental measurements.

2. Mathematical description of the incineration processes

The incineration process of solid wastes can be divided into four successive sub-processes: evaporation of moisture from the solids, volatile release/char formation, burning of the hydrocarbon volatiles in the gaseous space, and the gasification of char particles. These four processes may overlap to some extent. Mathematical models for each of these processes are described as follows.

2.1. Moisture evaporation

Waste solids are first heated up by over-bed radiation when they enter the incinerator and the moisture is released as evaporation proceeds. Moisture can also be driven out by the mass exchange between the wet solids and the drier air-flow from the grate. The rate of moisture release from solids can be expressed as:

\[
R_{\text{evp}} = S_{\text{a}}h_{\text{s}}(C_{\text{w,s}} - C_{\text{w,g}}) \text{ when } T_{\text{s}} < 100 \, ^\circ\text{C} \tag{1a}
\]

or

\[
R_{\text{evp}} = Q_{\text{cr}}/H_{\text{evp}} \text{ when } T_{\text{s}} < 100 \, ^\circ\text{C} \tag{1b}
\]

\(Q_{\text{cr}}\) includes both convection and radiation heat transfer which is expressed as

\[
Q_{\text{cr}} = S_{\text{a}}(h'_{\text{s}}(T_{\text{g}} - T_{\text{s}}) + \varepsilon_{\text{s}} \sigma_{\text{b}}(T_{\text{env}}^{4} - T_{\text{s}}^{4})) \tag{2}
\]

2.2. Waste devolatilization

Volatile matter in municipal waste is normally much higher than that in coals. A typical figure of volatile content in municipal refuse is 85% of the combined volatile matter and fixed carbon, compared with 37% for an average industrial coal (Field and Rolfe, 1969). Depending on specific conditions, volatile yield could range from 10% to as high as 60% of the original mass, and the gases are composed mainly of hydrocarbon (CmHn), CO, CO₂, H₂, O₂ and other trace compounds:

\[
\text{Waste} \rightarrow \text{Volatile (CmHn, CO, H₂, CO₂, O₂, etc)} + \text{Char}
\]

Established mathematical models have included the simple one-step global reaction mechanism, competing parallel two reaction models and the Gauss distribution activation energy model (Smoot and Pratt, 1979). Due to the diversity in the types of waste materials to be burned in municipal incinerators, the continuous Gaussian distribution of activation energies is considered more reasonable,

## Page 3

The temperature-dependent burning rates or kinetic rates, \( R_{co} \) and \( R_{CmHn} \), are given by Howard et al. (1973) for CO and Siminski et al. (1972) for \( C_mH_n \) as

\[
R_{co} = 1.3 \times 10^{11} C_{CO} C_{H_2O}^{0.5} C_{O_2}^{0.5} \tag{7}
\]

and

\[
R_{CmHn} = 59.8 T_g P^{0.3} C_{CmHn}^{0.5} C_{O_2} \exp(-12200/T_g) \tag{8}
\]

The actual reaction rates of volatile species are calculated as the minimum of the temperature-dependent kinetic rates and their mixing-rates with oxygen:

\[
R = \min[R_{\text{kinetic}}, R_{\text{mix}}] \tag{9}
\]

2.4. Gasification of char

Char forms as volatiles escape from the particles. The primary products of char gasification are CO and \( CO_2 \),

\[
C(s) + \alpha O_2 \rightarrow 2(1 - \alpha) CO + (2\alpha - 1) CO_2 \tag{10}
\]

with the ratio of CO and \( CO_2 \) as (Arthur, 1951):

\[
CO/CO_2 = 2500 \exp(-6420/T) \tag{11}
\]

for temperatures between 730 and 1170 K. Ratios outside of this temperature range are bracketed to the limits.

The char consumption rate is expressed as (Smoot and Pratt, 1979):

\[
R_{C(s)} = C_{O_2} / (1/k_r + 1/k_d) \tag{12}
\]

3. Transport equations for gas and solid phases

3.1. Gas-phase: turbulent fluid flow and species transport in a packed bed of solids

Turbulent flow in a packed bed of solids is quite different from flow inside a duct. Large-scale turbulence is impossible within a packed bed due to the restriction imposed by the narrow and irregular channels through which fluid has to pass, and the spectrum of turbulence moves towards smaller scale, which means an increase in dissipation rate of turbulent kinetic energy. Particle resistance to the flow becomes much more important and the subsequent large pressure drop will dominate the flow field distribution.

Peters (1995) has summarised the general governing equations for both gas and solid phases in a moving packed bed. Readers can refer to elsewhere (Peters, 1995) for more detailed description. The hydraulic radius theory of porous media applies here and initial

## Page 4

work was carried out by Darcy, who related flow in porous media to the governing pressure gradient through viscosity and porosity as an essential parameter of porous media, and the continuity and momentum equations of the gas-phase in a packed bed can be written as:

Continuity:

\[\frac{\partial \rho_{\text{g}}}{\partial t} \nabla \cdot (\rho_{\text{g}} g (V_{\text{g}} - V_{\text{B}})) = S_{\text{g}} \quad (13)\]

Momentum:

\[\frac{\partial \rho_{\text{g}} V_{\text{g}}}{\partial t} \nabla \cdot \rho_{\text{g}} (\rho_{\text{g}} g (V_{\text{g}} - V_{\text{B}}) V_{\text{g}}) = -\nabla p_{\text{g}} F(v) \quad (14)\]

The function \(F(v)\) accounts for different flow regimes and was expressed as,

\[F(V_{\text{g}}) = 
\begin{cases} 
-\frac{\mu}{k} V_{\text{g}} & \text{if } \text{Re} < (\text{Darcy}) \\
-\frac{\mu}{k} V_{\text{g}} - \rho_{\text{g}} C V_{\text{g}} |V_{\text{g}}| & \text{if } \text{Re} \geq (\text{Forchheimer})
\end{cases} \quad (15)\]

where \(\kappa\) is the permeability and \(K\) and \(C\) are constants of the form (Hunt and Tien, 1988; Vafai and Sozen, 1990):

\[K = \frac{d_{\text{p}}^3 \phi^3}{150(1 - \phi)^2} \quad (16)\]

\[C = \frac{1.75(1 - \phi)}{d_{\text{p}} \phi^3} \quad (17)\]

Similarly, the species transport equation can be written as:

\[\frac{\partial \rho_{\text{g}} Y_{\text{ig}}}{\partial t} + \nabla \cdot (\rho_{\text{g}} (V_{\text{g}} - V_{\text{B}}) Y_{\text{ig}}) = \bullet (D_{\text{ig}} \cdot (\rho_{\text{g}} Y_{\text{ig}})) \quad (18)\]

The fluid dispersion coefficient is considered to consist of diffusional and turbulent contributions. The diffusion contribution corresponds to the effective diffusion coefficient at zero flow and is isotropic. In the range of laminar flow, \(\text{Re} < 1\), the dispersion coefficient only consists of a diffusional contribution. At Reynolds number greater than 5, flow becomes turbulent. Hence the cross-flow and in-flow dispersion coefficients are given by the following equations (Wakao and Kaguei, 1982):

\[D_{\text{r}} = D_{\text{ax}} = E^0 \text{ for } \text{Re} < 1 \quad (19a)\]

\[D_{\text{r}} = E^0 + 0.1 d_{\text{p}} |V_{\text{g}}| \text{ for } \text{Re} > 5 \quad (19b)\]

\[D_{\text{ax}} = E^0 + 0.5 d_{\text{p}} |V_{\text{g}}| \text{ for } \text{Re} > 5 \quad (19c)\]

### 3.2. Gas-phase: transport equation for heat transfer

The energy equation for the gas phase in a packed bed can be written as:

\[\frac{\partial \rho_{\text{g}} H_{\text{g}}}{\partial t} + \nabla \cdot (\rho_{\text{g}} (V_{\text{g}} - V_{\text{g}}) H_{\text{g}}) = \nabla \cdot (\lambda_{\text{g}} \nabla T_{\text{g}}) + \frac{D_{\text{p}}}{D_{\text{r}}} - F(v_{\text{g}}) v_{\text{g}} + Q_{\text{h}} \quad (20)\]

The thermal dispersion coefficient \(\lambda_{\text{g}}\) consists of diffusional and turbulent contributions in a similar way to species dispersion, and can be expressed as (Wakao and Kaguei, 1982):

\[\lambda_{\text{rg}} = \lambda^0 \text{ for laminar flow } (\text{Re} < 1) \quad (21a)\]

\[\lambda_{\text{rg}} = \lambda^0 + 0.1 d_{\text{p}} |V_{\text{g}}| \rho_{\text{g}} C_{\text{pg}} \text{ for turbulent flow } (\text{Re} < 5) \quad (21b)\]

\[\lambda_{\text{axg}} = \lambda^0 \text{ for lamina flow } (\text{Re} < 1) \quad (22a)\]

\[\lambda_{\text{axg}} = \lambda^0 + 0.5 d_{\text{p}} |V_{\text{g}}| \rho_{\text{g}} C_{\text{pg}} \text{ for turbulent flow } (\text{Re} < 5) \quad (22b)\]

### 3.3. Solid-phase: particle movement and heat transfer in a packed bed

The equations of particle movement in a packed bed take similar forms as those for a fluid and are expressed as follows:

Continuity:

\[\frac{\partial \rho_{\text{sb}}}{\partial t} + \nabla \cdot (\rho_{\text{sb}} (V_{\text{s}} - V_{\text{B}})) = S_{\text{s}} \quad (23)\]

Momentum:

\[\frac{\partial \rho_{\text{sb}} V_{\text{s}}}{\partial t} + \nabla \cdot (\rho_{\text{sb}} (V_{\text{s}} - V_{\text{B}}) V_{\text{s}}) = -\nabla \cdot \sigma - \nabla \cdot \tau + \rho_{\text{sb}} g + A \quad (24)\]

The fourth term on the right hand side of Eq. (24) is included to account for particle random movements (mixing) caused by the mechanical disturbance of the moving grate and other random sources. At the present stage, Eq. (24) is not being solved for the particle velocities in the bed due to lack of proper models for the stress terms. Instead the horizontal movement of the bed is predefined and the vertical particle velocity in the bed is then obtained using Eq. (23).

The conservation equation for the solid-phase species is expressed as:

## Page 5

\[\frac{\partial \rho_{sh} Y_{\text{is}}}{\partial t} + \nabla \cdot (\rho_{\text{sh}} (V_s - V_B) Y_{\text{is}}) = \nabla \cdot (D_s \nabla (\rho_{\text{sh}} Y_{\text{is}})) + S_{\text{vis}} \quad (25)\]

The energy equation for solid-phase is:

\[\frac{\partial \rho_{sh} H_{\text{is}}}{\partial t} + \nabla \cdot (\rho_{\text{sh}} (V_s - V_B) H_{\text{is}}) = \nabla \cdot (\lambda_s \nabla T_s) + \nabla \cdot q_t Q_{\text{sh}} \quad (26)\]

The source term \(Q_{\text{sh}}\) summarises effects such as heat transfer between gas and particles and heat generation due to heterogeneous combustion.

The solid bed effective thermal conductivity \(\lambda_s\) in Eq. (26) consists of two parts, the solid material conductivity \(\lambda_{\text{s0}}\), and thermal transport caused by particle random movements, \(\lambda_{\text{sm}}\).

\[\lambda_s = \lambda_{\text{s0}} + \lambda_{\text{sm}} = (1 - \phi) \lambda' + \lambda_{\text{sm}} \quad (27)\]

The transport coefficients of the solid-phase, i.e. \(\mu_s\), \(D_s\) and \(\lambda_{\text{sm}}\) in a packed bed have to be estimated. We can define "Particle Prandtl Number", \(\text{Pr}_s\), and "Particle Schmidt Number", \(\text{Sc}_s\), by analogy with the fluid phase, and by assuming:

\[\text{Pr}_s = \text{Sc}_s = 1 \quad (28)\]

We get

\[\mu_s = \rho_{\text{sb}} D_s \text{ and } \lambda_{\text{sm}} = \mu_s C_{\text{ps}} = \rho_{\text{sb}} C_{\text{ps}} D_s \quad (29)\]

\(D_s\) can be approximated by lab measurements and is affected by physical properties of waste, grate type and operation conditions of furnaces.

3.4. Radiation heat transfer in the bed

Radiation is the major mechanism of heat transfer between solid particles in a packed bed, and a proper model has to be developed to simulate the process. The already widely used flux model (Smoot and Pratt, 1979) for gaseous and entrained-flow combustion seems to be the first choice, although development of more appropriate models is needed in the future. A four-flux radiation model is presented in the following:

\[\frac{\text{d} I_y^+}{\text{d}_y} = -(k_a + k_s) I_y^+ + \frac{1}{4} k_a E_b + \frac{1}{4} k_s \quad (30a)\]

\[\left( I_y^+ + I_y^- + I_z^+ + I_z^- \right)\]

\[\frac{\text{d} I_y^-}{\text{d}_y} = -(k_a + k_s) I_y^- + \frac{1}{4} k_a E_b + \frac{1}{4} k_s \quad (30b)\]

\[\left( I_y^+ + I_y^- + I_z^+ + I_z^- \right)\]

\[\frac{\text{d} I_z^+}{\text{d}_z} = -(k_a + k_s) I_z^+ + \frac{1}{4} k_a E_b + \frac{1}{4} k_s \quad (30c)\]

\[\left( I_y^+ + I_y^- + I_z^+ + I_z^- \right)\]

\[\frac{\text{d} I_z^-}{\text{d}_z} = -(k_a + k_s) I_z^- + \frac{1}{4} k_a E_b + \frac{1}{4} k_s \quad (30d)\]

\[(I_y^+ + I_y^- + I_z^+ + I_z^-)\]

\(k_s\) is assumed zero as the first approximation, and \(k_a\) is taken as

\[k_a = -\frac{1}{D_p} \ln(P) \quad (31)\]

4. Solving

Except for radiation, the governing equations described above are generalised into a standard form:

\[\frac{\partial \rho \Phi}{\partial t} + \nabla \cdot (\rho V \Phi) = \nabla \cdot (\lambda \nabla \Phi) + S_{\Phi} \quad (32)\]

The whole geometrical domain of the bed is divided into a number of small cells and Eq. (32) discretised over each cell and solved using the SIMPLE algorithm (Patankar, 1980). For each cell the equation becomes:

\[a_{ij} \Phi_{ij} + a_{i-1,j} \Phi_{i+1,j} + a_{i,j-1} \Phi_{i,j-1} + a_{i,j+1} \Phi_{i,j+1}\]

\[= S_{i,j} \quad (i = 1, M; j = 1, N) \quad (33)\]

The radiation equations are solved by the fourth-order Runge-Kutta method (Harnbeck, 1975). A graphically interactive computer program, The Fluid Dynamic Incinerator Code (FLIC) has been developed to carry out the calculations.

5. Experimental

Fig. 1 shows the schematic diagram of the experimental rig which was constructed in order to study the combustion of municipal solid waste. The combustion rig consists of a cylindrical combustion chamber holding about 2 kg of sample waste. The height of the chamber is 1.5 m with an internal diameter of 20 cm. The chamber is mounted on a weighing balance to permit the burning rate to be determined. The internal lining of the chamber is made of Inconel 600 nickel alloy. Inconel 600 was chosen because of its resistance to corrosion at high temperature and its ability to withstand the high temperature of the combustion, which is expected to reach 1200 °C. The outside casing is a stainless steel cylinder

## Page 6

of 420 mm outside diameter and 30 mm thick wall. Sandwiched between the Inconel lining and the casing is a thick layer of insulation (Kaowool thermal ceramic blanket) which can withstand high temperature up to 1260 °C. Underfire air preheated to 100 °C was supplied through a stainless steel perforated plate with 7% open area and secondary air was injected at three different positions in the top section of the chamber. The waste sample was loaded on the grate to a depth of 580 mm from the grate. A gas burner is placed at 45° towards the waste at 750 mm above the grate and is used to initiate the burning process and maintain a freeboard temperature in the chamber at about 800 °C. Gas samples can also be drawn from any sampling positions for continuous measurement during the experiment. The gas was analysed for O₂, CO, CO₂, NOₓ and volatile organic carbon (VOC). Thermocouples are located at fixed positions within the fuel bed and temperatures were recorded continuously.

The simulated waste was a mixture of wood, cardboard, paper and vegetable matter. Its analysis is presented in Tables 1 and 2. Air flow rate into the bottom of the bed is 0.052 kg/(m² s) at 373 K.

Table 1
Proximate analysis (as fired; % weight)

| Moisture | Volatile matter | Fixed carbon | Ash | Average size (mm) |
|---------|-----------------|--------------|-----|-------------------|
| 48.5    | 41.53           | 7.07         | 2.9 | 12.0              |

Table 2
Ultimate Analysis (daf; % weight)

| Carbon | Hydrogen | Oxygen | Nitrogen | Sulphur |
|--------|----------|--------|----------|---------|
| 46.63  | 5.77     | 47.06   | 0.27     | 0.27     |

6. Results and discussion

For mathematical modeling the calorific value of the waste is calculated as 6873 kJ/kg from elemental composition. Bed bulk density is measured as 130 kg/m³. Modified devolatilization rate parameters were adopted as (Anthony et al., 1975) \( A = 3.2 \times 10^9 \text{s}^{-1} \), \( E_0 = 203 \text{ kJ/mol} \) and \( \sigma = 39.26 \text{ kJ/mol} \). Rate parameters for char combustion are taken as \( A = 860 \text{ kg m}^{-2} \text{s}^{-1} \text{kPa}^{-1} \) and \( E/R = 18,000 \text{ K} \) (13). \( C_{\text{mix}} \) in Eq. (4a) is optimized as 0.5. The whole bed volume is divided into 25×50 cells.

Fig. 2 shows the predicted solid temperature distribution in the stationary bed. The vertical co-ordinate represents the position in mm above the grate and the horizontal co-ordinate represents the time of duration in seconds. This rule applies also to Figs. 3 and 4. For most of the time duration, changes in bed temperature are only seen in a thin layer about 60–100 mm in thickness along the bed height, i.e. 5–8 times of the average particle diameter. The most severe temperature change occurs at half of the layer thickness indicating the position of the flame front. The highest solid temperature is around 1150 K and located between 2250 and 2800 mm along the bed length, where moisture in the waste has been driven out completely and fixed carbon begins to burn vigorously. The bed surface here is the hottest because there is only a very small amount of ash in the waste. In this region it can be calculated that the burning front propagates downwards from the bed surface at a speed about 15 mm/min.

Fig. 3 shows the predicted rate of moisture evaporation in the stationary bed against time. Because of the high moisture content of the waste (48% by mass), the moisture evaporation process becomes a very significant factor in this waste incineration, and the rate of drying out largely controls the overall mass loss in the bed. The moisture content in the waste begins to reduce at the bottom of the bed as hot air (373 K) from the grate drives it out, but the bulk of moisture evaporation is at the upper part of the bed where intensive heat from combustion and over-bed media radiation raise the solid temperature quickly. Thus the figure shows that intensive evaporation occurs within a layer about 70 mm in depth and not far away from the bed surface. The moisture evaporation process extends about two-thirds of the whole time duration.

Fig. 4 demonstrates the predicted release rate of volatile material from solid particles in the packed bed. Devolatilization begins shortly after the waste feed enters the furnace. A combination of high temperature and freshness of the waste material produces a high release rate per unit volume at this early stage of particle devolatilization. Further on, the devolatilization rate reduces to a more or less stable level until around 2200 s of the time duration. At this point the moisture in the waste has been completely driven out, bed temperature

## Page 7

Fig. 2. Predicted solid temperature distribution vs. time duration in the bed.

Fig. 3. Predicted moisture evaporation rate vs. time duration in the bed.

Fig. 4. Predicted release rate of volatile gases vs. time duration in the bed.

## Page 8

rises quickly and a higher release rate of the volatile material is predicted as a result. Remembering that the volatile material comprises over 40% of the total waste weight, i.e. 85% of the combustible mass, it is not surprising that the devolatilization process extends over nearly the whole combustion time. Nevertheless, its intensive part is confined to a thin layer about 40–60 mm in depth at the top of the bed, which is 4–5 times the average particle size.

The waste mass loss against time is shown in Fig. 5. A roughly linear relationship between mass loss and time is observed from time zero till \( t = 2000 \, \text{s} \), corresponding to the point where there is no moisture left in the waste material. This indicates that the mass loss rate is roughly constant during this time period, which features mainly the moisture evaporation and release of volatiles from the solids. After this point, however, the mass loss accelerates dramatically because all the heat absorbed by solids is now used to raise the solid temperature only and hence the high rate of particle devolatilization. Furthermore, the mass loss rate gradually levels off as the devolatilization process approaches completion and the residual fixed carbon begins to burn. In this specific case the combustion of fixed carbon or char comprises only a small portion of the whole waste burning process due to the relatively small amount (7% by mass). The whole combustion process is complete when \( t = 3300 \, \text{s} \).

Temperature profiles for the whole computation region are shown in Fig. 6 at four different heights above the grate. Lines of different pattern represent the predicted profiles at normal bed conditions without channeling, and the symbols represent measured profiles. According to measurement, temperature at 30 mm above the initial bed surface (i.e. 610 mm above the grate) rose very quickly during the first 320 s, to 1023 K, and this time duration can be considered as the ignition time for the waste material. A gradual increase in temperature followed until \( t = 850 \, \text{s} \) where roughly constant temperature (about 1230 K) was reached. Temperature at 600 mm began to fall slowly at \( t = 2100 \, \text{s} \) when the bed surface dropped far below the measuring point and radiation heat loss to the cooler walls of the furnace significantly reduced the gas temperature. A similar pattern was observed for the temperature at 520 mm above the grate, and the highest temperature measured was the same as at 620 mm above the grate. The only difference is that the process was delayed for a certain time, about 350 s, compared to the latter, an expected phenomenon under ideal circumstances. The situation at 430 mm above the grate was no longer following such ideal pattern, however. A longer delay of the combustion process was obvious at the measuring point, about 700 s compared to the previous point (520 mm), and also, the highest temperature was much lower than that at the two measuring points above, by 170 K. This irregularity of the combustion process is considered to be caused by channeling in the bed. Channeling in the bed causes the feed air to by-pass the normal void portions between the bed particles and escape through short-cuts or big holes in the bed to the over-bed space without the expected reaction with those particles. Because of this and depending on the scale of channeling, the temperature distribution across bed is no longer uniform, and the bed conditions drift away from the ideal uniformity.

The measuring point nearest to the grate was located 90 mm above the grate. A significant temperature increase started from \( t = 2200 \, \text{s} \), and the temperature reached its highest, 1327 K, around \( t = 2800 \, \text{s} \). This is higher than the maximum temperature measured at previous points (about 1230 K). Model prediction indicates that the combustion mode in this region was basically fixed-carbon or char burning. And because of the small percentage of fixed-carbon in the feed waste (7% by mass), the char quickly burnt out, and the bed temperature decreased sharply afterwards.

Figs. 7–9 demonstrate dry and molar percentages of \( \text{CO}_2 \), \( \text{O}_2 \) and \( \text{CO} \), respectively, against time at position 430 mm above the grate. The patterns of \( \text{CO}_2 \) and \( \text{O}_2 \) varied according to measurements. Starting at \( t = 950 \, \text{s} \) where the flame front was just passing, oxygen level dropped dramatically and carbon dioxide rose sharply within the following 300 s. Estimation shows that this time duration corresponds to 60 mm downward bed movement along the height, or equivalent bed height of the same amount above the flame front when it is passing the 430 mm point. The numerical prediction (see

## Page 9

Fig. 7. CO₂ vs. time at 430 mm above the grate.

Fig. 8. O₂ vs. time at 430 mm above the grate.

Fig. 9. CO vs. time at 430 mm above the grate.

Figs. 2–4) clearly indicates a reacting layer of nearly the same height, and very good agreement between calculation and measurement is reached in this respect.

The fluctuations in CO₂ and O₂ concentrations above the bed surface are clearly seen in Figs. 7 and 8 from measurement. The biggest fluctuation was at \( t = 2200 \) s where the oxygen level fell to a 3% minimum at the highest CO₂ of 12% and then rose to 15% maximum with lowest CO₂ at 4.5%. This specific bed characteristic of fluctuations in gaseous concentrations was due to the channeling phenomenon in the bed and a subsequent catastrophic change (e.g. sudden local collapse

## Page 10

of the bed) in local bed conditions including void fraction, particle surface area, etc. Bed channeling is an unwanted phenomenon because it reduces the efficient contact between feed air and burning solids, resulting in low combustion efficiency. Yet this is a very important phenomenon in practical situations although many designers of MSW incinerators try to avoid this by proper grate design that creates right disturbances in the bed.

The molar fraction of carbon monoxide against time at 430 mm above the grate is shown in Fig. 9. After passage of the flame front and above the bed surface, the measured CO level was between 1000 and 3000 ppmv before \( t = 2200 \) s. However, the CO level was well above 3000 ppmv (which is the upper limit of the instrument detection) after \( t = 2200 \) s, and according numerical prediction, could reach as high as 6% by volume. This high CO region corresponds the end of moisture evaporation in the waste (see Fig. 3), faster devolatilization of the solids (see Fig. 4) and fierce combustion of volatile gases and fixed carbon. The insufficient air supply from the grate is the reason for the high CO concentration in a region which is towards the end the whole combustion process.

7. Conclusions

Governing equations for mass, momentum and heat transfer in a moving packed bed are described and mathematical descriptions for the processes of moisture evaporation, particle devolatilisation, volatile combustion and char burnout are presented. Radiation in the bed is simulated by a four-flux model. The burning rates of volatile hydrocarbons in a packed bed are limited by not only the reaction kinetics but also the mixing of the volatile fuel with the feed air. The cell-averaged mixing rate is correlated to a number of parameters including local void fraction, gas velocity and a length scale comparable to particle size or the size of void space. A correlation equation is also included to calculate the mixing in the freeboard area immediately next to the bed surface. A bench-top stationary waste incinerator was built and test runs made in which total mass loss from the bed, temperature and gas composition at different locations along the bed height were measured. A 2-D bed-modeling program, FLIC, was developed which incorporates the various sub-process models and solves the governing equations for both gases and solids.

The total mass loss from the bed was dominated by moisture evaporation and volatile release from the waste solids. A roughly linear relationship was found between the total mass loss and the time period until moisture was totally driven out of the waste. The majority of the physical and chemical processes were confined within a layer of 60–100 mm along bed height at the top surface, which is 5–9 times the average particle size in the bed.

This combustion zone was around 60 mm in depth at the bed surface. The maximum bed temperature was around 1200 K. The CO level in the bed was between 1000 and 3000 ppmv for the first two-thirds of the total combustion time, and rose highly shortly after due to the increased rate of devolatilisation and fierce fixed-carbon burnout. \( \text{CO}_2 \) and \( \text{O}_2 \) fluctuated at the measuring point, and big differences were observed from the minimum to the maximum due to channelling and subsequent 'catastrophic' changes in the local bed conditions.

Reasonably good agreement between modelling and measurements has been achieved. Yet the modelling work is complicated by the channelling phenomenon in the bed that inhibits mixing between combustible gases and air, and causes a lower combustion efficiency of hydrocarbons and increased CH emission in the flue gas. Numerical simulations without consideration of the channelling effect produced very good agreement with experiments concerning the total mass loss, but significant discrepancy exists for temperature and gas composition profiles.

Further efforts are needed to incorporate aspects of 'catastrophe' theory into the current model to predict the fluctuating character of gas composition caused by channelling and sudden changes in bed status.

8. Notation

A momentum exchange due to particle random movement, N/m³  
\( C \) constant; molar fractions of species (fuel, oxygen)  
\( C_{\text{pg}} \) specific heat capacity of the gas mixture, J/kg K  
\( C_{\text{mix}} \) mixing-rate constant  
\( C_{\text{w,g}} \) moisture concentration in the gas phase, kg/m³  
\( C_{\text{w,s}} \) moisture concentration at the solid surface, kg/m³  
\( D_{\text{ax}} \) cross-flow dispersion coefficient in bed, m²/s  
\( d_{\text{ch}} \) channel size, m  
\( D_{\text{g}} \) molecular diffusion coefficient of volatile hydrocarbons in air, m²/s  
\( D_{\text{ig}} \) dispersion coefficients of the species \( Y_{\text{ig}} \), m²/s  
\( d_{\text{p}} \) particle diameter, m  
\( D_{\text{r}} \) in-flow dispersion coefficient in bed, m²/s  
\( D_{\text{s}} \) particle mixing coefficient due to random movements of particles in the bed, m²/s  
\( E \) activation energy, kJ/mol  
\( E_0 \) the central value of activation energy in a Gaussian distribution, kJ/mol  
\( E^0 \) effective diffusion coefficient, m²/s  
\( E_{\text{b}} \) black-body radiation, W/m²  
\( g \) the gravity  
\( H_{\text{evp}} \) evaporation heat of the solid material, J/kg  
\( H_{\text{g}} \) gas enthalpy, J/kg  
\( H_{\text{s}} \) solid-phase enthalpy, J/kg

## Page 11

h_s convective mass transfer coefficient between solid and gas, m/s  
h_s' convective heat transfer coefficient between solid and gas, W/m² s  
I_+^, I_-^, I_+^, I_-^, and I radiation intensities in the four directions, W/m²  
k_a absorption coefficient, 1/m  
k_s scattering coefficients respectively, 1/m  
k_d rate constants due to diffusion, kg/m²s  
k_r rate constants due to chemical kinetics, kg/m²s  
l_p turbulence length scale in the bed, m  
p_g gas pressure, Pa  
P pressure, atm  
Q_cr heat absorbed by the solids, W  
Q_h heat loss/gain of the gases, W/m³  
Q_sh thermal source term for solid phase, W/m³  
q_r radiative heat flux, W/m²  
R_evp moisture evaporation rate, kg/s  
R_mix overall mixing-rate of gaseous phase in the bed, kg/m³s  
S stoichiometric coefficients in reactions  
S_a particle surface area, m²  
S_g mass source term, kg/m³s  
S_ig mass sources due to evaporation, devolatilization and combustion, kg/m³s  
S_vis source term, kg/m³s  
S_φ general source term  
T_env environmental temperature, K  
T_g gas temperature, K  
T_s solid temperature, K  
V superficial gas velocity, m/s  
V_B velocity of a moving boundary, m/s  
V_g superficial gas velocity (vector), m/s  
V_s particle velocity, m/s  
Y_ig mass fractions for gaseous species (e.g. H₂, H₂O, CO, CO₂, C_mH_n, ...)  
Y_is mass fractions of particle compositions (moisture, volatile, fixed carbon and ash)  
y^+ distance above the bed-top surface, m  

8.1. Greek symbols  

ε_s system emissivity  
σ deviate of activation energy in a Gaussian distribution, kJ/mol  
σ_b Boltzmann radiation constant, W/m²K⁴  
σ normal stress exerted on the particles, N/m²  
ν the remaining volatile amount at time t  
ν_∞ the ultimate yield of volatile  
δ void fraction in the bed  
Φ parameter to be solved  
ρ density, kg/m³  
ρ_g gas density, kg/m³  
ρ_sb solid bulk density in the bed, kg/m³  
λ general diffusion coefficient  
λ_g thermal dispersion coefficient, W/mK  
λ_s effective thermal conductivity of the solid bed, W/mK  
λ⁰ effective thermal diffusion coefficient, W/mK  
τ shear stress exerted on the particles, N/m²  

Acknowledgements  
This study was funded by EPSRC grant GR/M17082. The authors also thank ABB, Sheffield MSW incinerator and Kingfield Electronics for their support and cooperation.  

References  
Anthony, D.B., Howard, J.B., Hottel, H.C., Neissner, H.P., 1975. Rapid Devolatilization of Pulverized Coal, 15th Symposium (International) on Combustion, The Combustion Institute, p. 1303.  
Arther, J.A., 1951. Reactions between carbon and oxygen. Trans. Faraday Soc. 47, 164-178.  
Beckmann, M., Scholz, R., Wiese, C., Busch, M., Peppler, E., 1997. Gasification of Waste Materials in Grate Systems. The 4th European Conference on Industrial Furnaces and Boilers (INFUB). Espinho-Porto-Portugal.  
Essenhigh, R.H., Kuo, T.J., 1970. Combustion and Emission Phenomena in Incinerators: Development of Physical and Mathematical Models of Incinerators, Part I: Statement of the Problem. National Incinerator Conference, ASME, New York, 261-271.  
Field, M.A., Rolfe, T.J.K., 1969. The principles of burning solid wastes, particularly house refuse. Brighton Conference on the Incineration of Municipal and Industrial Waste.  
Goh, Y.R., Siddall, R.G., Nasserzadeh, V., Zakaria, R., Swithenbank, J., Lawrence, D., Garrod, N., Jones, B., 1998. Mathematical modelling of the Waste Incinerator Burning Bed. Journal of the Inst. Of Energy.  
Goh, Y.R., Lim, C.N., Chan, K.H., Zakaria, R., Reynolds, G., Yang, Y. B., Siddall, R.G., Nasserzadeh, V., Swithenbank, J., 1999. Mixing, Modelling and Measurements of Incinerator Bed Combustion, 2nd International Symposium on Incineration and Flue Gas Treatment Technology, Sheffield, UK.  
Hornbeck, R.W., 1975. Numerical Methods. Quantum Publishers.  
Howard, J.B., William, G.C., Fine, D.H., 1973. Kinetics of carbon monoxide oxidation in postflame gases. 14th Symposium (International) on Combustion, The Combustion Institute, 975-986.  
Hunt, M.L., Tien, C.L., 1988. Non-darcian convection in cylindrical beds. Journal of Heat Transfer 110, 378-384.  
Kremer, H., Krull, F., Muller, E., Murza, S., Ruhle, S., Wirtz, S., 1999. Numerical Investigation of a Coke Firing Burner on the Operation of a Waste Incinerator. 2nd International Symposium on Incineration and Flue Gas Treatment Technology, Sheffield, UK.  
Larfeldt, J., Tao, L., Berge, N., 2000. Development of an Engineering Tool for Design and Optimisation of Biomass Combustion in Grate-Fired Boilers. 5th European Conference on Industrial Furnaces and Boilers (INFUB), Espinho-Porto-Portugal.  
Patankar, S.V., 1980. Numerical Heat Transfer and Fluid Flow. Hemisphere.  
Pattikangas, T.J.H., Saastamoinen, J.J., Sutinen, J., Kjaldman, L., 2000. Numerical Simulations of Grate Firing of Coal, 5th European Conference on Industrial Furnaces and Boilers (INFUB). Espinho-Porto-Portugal.

## Page 12

Peters, B., 1995. A detailed Model for Devolatilization and Combustion of Waste Material in Packed Beds, 3rd European Conference on Industrial Furnaces and Boilers (INFUB). Portugal.Reimann, D.O., Hammerli, H., 1995. Verbrennungstechnik fur Abfalle in hoerie und Praxis. Schriftenreihe Umweltschutz, Bamberg.Siminski, V.J., Wright, F.J., Edelman, R.B., Economos, C., Fortune, O.F., 1972. Research on methods of improving the combustion characteristics of liquid hydrocarbon fuels., AFAPL TR 72-74, Vols. I and II, Air Force Aeropropulsion Laboratory, Wright Patterson Air Force Base, OH.Smoot, L.D., Pratt, D.T., 1979. Pulverized-coal Combustion and Gasification. Plenum Press.Swithebank, J., Nasserzadeh, V., Goh, Y.R., Siddall, R., 1997. Fundamental Principles of Incinerator Design. Keynote paper, 1st International Symposium on Incineration and Flue Gas Treatment Technology, University of Sheffield, UK.Vafai, K., Sozen, M., 1990. Analysis of energy and momentum transport for fluid flow through a porous bed. Journal of Heat Transfer 112, 690-699.Wakao, N., Kaguei, S., 1982. Heat and Mass Transfer in Packed Beds. Gordon & Breach Science Publishers.Yang, Y.B., Goh, Y., Nasserzadeh, V., Swithenbank, J. Effect of Channel Size on the Mixing/Combustion Process in a packed-Bed Waste Incinerator, in preparation.Zakaria, R., Goh, Y., Yang, Y., Lim, C., Goodfellow, J., Chan, K., Reynolds, G., Ward, D., Siddall, R., Nasserzadeh, V., Swithenbank, J., 2000. Reduction of NOx Emission From the Burning Bed in a Municipal Solid Waste Incinerator, 5th European Conference on Industrial Furnaces and Boilers. Espinho-Porto-Portugal.

