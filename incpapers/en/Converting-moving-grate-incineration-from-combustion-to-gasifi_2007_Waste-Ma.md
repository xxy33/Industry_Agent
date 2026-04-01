## Page 1

Converting moving-grate incineration from combustion to gasification – Numerical simulation of the burning characteristics

Yao Bin Yang *, Vida N. Sharifi, Jim Swithenbank

Sheffield University Waste Incineration Centre (SUWIC), Department of Chemical and Process Engineering, Sheffield University, Mappin Street, Sheffield S1 3JD, UK

Accepted 7 March 2006
Available online 26 May 2006

Abstract

Waste incineration is a politically sensitive issue in the UK. The major current technology is based on direct combustion of wastes in a moving-grate furnace. However, general public opinion prefers non-direct burning technologies. Waste gasification is one of those nearest technologies available. By reducing the primary air-flow rate through the grate of a packed-bed system, operation of the existing solid-waste incineration equipment can be easily converted from combustion mode to gasification mode without major modification of the hardware. The potential advantages of this are lower dust carry-over in the flue gases, lower bed temperature (and therefore lower NO\(_x\) formation in the bed), simplified gas-treatment procedures and lower running cost, among other benefits. The major disadvantages are, however, reduced throughput of the wastes and possibly higher carbon in the ash at exit. In this study, numerical simulation of both combustion and gasification of municipal solid wastes in a full-scale moving grate furnace is carried out employing advanced mathematical models. Burning characteristics, including burning rate, gas composition, temperature and burning efficiency as a function of operating parameters are investigated. Detailed comparisons between the combustion mode and gasification mode are made. The study helps to explore new incineration technology and optimise furnace operating conditions.

© 2006 Elsevier Ltd. All rights reserved.

1. Introduction

Sustainable energy strategy requires diverse sources of energy production. Municipal solid wastes (MSW) constitute a major part of our daily life, and in the UK wastes generated amount 30 million tonnes per year. Although there is an opinion insisting that landfill is the best way for carbon sequestration (Marxsen, 2001), the available energy from these wastes could produce 2000 MW of electricity and 6000 MW of heat, equal to one major power station, i.e., about 10% of UK power requirements, with significantly reduced net CO\(_2\) emission to the environment. However, no more than 20% of MSW is being incinerated in the UK, with the rest discharged into landfills (Martin, 2004). So the potential for energy from wastes is very high. On the other hand, waste incineration is a politically sensitive issue in the UK. There is a general misunderstanding in the public about waste incineration, which is perceived to be dirty, smelling and polluting the environment. While this is not true for modern incineration plants, some political and environmental groups demand that wastes not be incinerated but be treated and utilised in a ‘cleaner’ way. General public opinion also shows a preference for non-direct burning technologies.

Waste gasification is one of the nearest technologies to incineration available. By reducing the primary air-flow rate through the grate of a packed-bed system, operation of the existing solid-waste incineration equipment can be easily converted from combustion mode to gasification mode without major modification to the hardware. Fig. 1 shows the extracted results that Yang et al. (2004) obtained for a fixed bed reactor burning simulated wastes at 20% moisture. It is seen that as the primary air flux decreases below 0.25 kg m\(^{-2}\) s\(^{-1}\), the combustion stoichiometry becomes lower than 1.0 and the burning of the bed

## Page 2

Nomenclature

A particle surface area, m² m⁻³  
\(A_r\) pre-exponent factor in char burning rate, kg m⁻² s⁻¹  
\(A_v\) pre-exponent factor in devolatilisation rate, s⁻¹  
\(C\) constant; molar fractions of species  
\(C_{\text{fuel}}\) fuel concentration, kg m⁻³  
\(C_p\) specific heat capacity of the gas mixture, J kg⁻¹ K⁻¹  
\(C_{\text{mix}}\) mixing-rate constant, 0.5  
\(C_{\text{w,g}}\) moisture mass fraction in the gas phase  
\(C_{\text{w,s}}\) moisture mass fraction at the solid surface  
\(D_{\text{ig}}\) dispersion coefficients of the species \(Y_p\), m² s⁻¹  
\(d_p\) particle diameter, m  
\(E_b\) black body emission, W m⁻²  
\(E_r\) activation energy in char burning rate, J kmol⁻¹  
\(E_v\) activation energy in devolatilisation rate, J kmol⁻¹  
\(E^0\) effective diffusion coefficient  
\(H_{\text{evp}}\) evaporation heat of the solid material, J kg⁻¹  
\(H\) enthalpy, J kg⁻¹  
\(h_s\) convective mass transfer coefficient between solid and gas, kg m⁻² s⁻¹  
\(h'_s\) convective heat transfer coefficient between solid and gas, W m⁻² K⁻¹  
\(I_x^+\) radiation flux in positive \(x\) direction, W m⁻²  
\(I_x^-\) radiation flux in negative \(x\) direction, W m⁻²  
\(k_a\) radiation absorption coefficient, m⁻¹  
\(k_d\) rate constants of char burning due to diffusion, kg m⁻² s⁻¹  
\(k_r\) rate constants of char burning due to chemical kinetics, kg m⁻² s⁻¹  
\(k_v\) rate constant of devolatilisation, s⁻¹  
\(k_s\) radiation scattering coefficient, m⁻¹  
\(p_g\) gas pressure, Pa  
\(Q_h\) heat loss/gain of the gases, W m⁻³  
\(Q_{\text{sh}}\) thermal source term for solid phase, W m⁻³  
\(q_r\) radiative heat flux, W m⁻²  
\(R\) universal gas constant; process rate, kg m⁻³ s⁻¹  
\(R_{\text{mix}}\) mixing-rate of gaseous phase in the bed, kg m⁻³ s⁻¹  
\(S\) stoichiometric coefficients in reactions  
\(S_{\text{sg}}\) conversion rate from solid to gases due to evaporation, devolatilisation and char burning, kg m⁻³ s⁻¹  
\(S_{\text{yig}}\) mass sources due to evaporation, devolatilisation and combustion, kg m⁻³ s⁻¹  
\(S_{\text{vis}}\) source term, kg m⁻³ s⁻¹  
\(t\) time instant, s  
\(T\) temperature, K  
\(U\) \(x\) velocity, m s⁻¹  
\(V\) \(y\) velocity, m s⁻¹;  
VM volatile matter in fuel, wt%  
\(x\) co-ordinate in bed forward-moving direction, m  
\(y\) co-ordinate in bed height direction, m  
\(Y\) mass fractions of individual species  
\(\epsilon_s\) system emissivity  
\(\sigma_b\) Stefan–Boltzmann constant, \(5.86 \times 10^{-8}\) W m⁻² K⁻⁴  
\(v\) remaining volatile in solid at time \(t\)  
\(v_{\infty}\) ultimate yield of volatile  
\(\phi\) void fraction in the bed  
\(\lambda\) thermal dispersion coefficient, W m⁻¹ K⁻¹  
\(\lambda_0^g\) effective thermal diffusion coefficient, W m⁻¹ K⁻¹  

Subscripts

env environmental  
g gas phase  
i identifier for a component in the solid or gaseous phases  
p particle  
s solid phase  

becomes sub-stoichiometric or fuel-rich. In traditional terminology, the conditions of the bed turn to gasification, producing combustible gases which exit from the bed top. The concentration of the major combustible gaseous species (CO + H₂) increases as the primary air flux decreases. The potential advantages of this are lower dust carry-over in the flue gases (Beckmann et al., 1997), lower bed temperature (and therefore lower NOₓ formation in the bed), simplified gas-treatment procedures (fewer stages of dust collectors required) and lower running cost (slower deposition rate on convection heat exchanger tubes and hence prolonged life-cycle of material), among other benefits. As seen in the figure, bed temperature can decrease from a maximum of 1280 °C at a primary air flux of 0.30 kg m⁻² s⁻¹ to below 1000 °C at a primary air flux of 0.10 kg m⁻² s⁻¹. Lower bed temperature also reduces the amount of heavy metal evaporated into the gaseous phase, and thus reduces heavy metal emission into the atmosphere.

The major disadvantages are, however, reduced throughput of the wastes and possibly higher carbon in the ash at exit. Fig. 1 shows that as the primary air flux reduces from the stoichiometric point (around 0.25 kg m⁻² s⁻¹) to lower sub-stoichiometric region (<0.1 kg m⁻² s⁻¹), the burning rate falls from the maximum of 0.055 to below 0.03 kg m⁻² s⁻¹.

In this study, numerical simulation of both combustion and gasification of municipal solid wastes in a full-scale moving grate furnace is carried out employing advanced mathematical models. Burning characteristics, including burning rate, gas composition, temperature and burning efficiency as a function of operating parameters, are inves-

## Page 3

tigated. A detailed comparison between the combustion mode and gasification mode is made. The study helps to explore new incineration technology and optimise furnace operating conditions.

Mathematical modelling of a full-scale bed and furnace has been carried out by a number of researchers. Thunman et al. (2001) employed a four-layer model for the fuel bed characterised by the unreacted fuel layer, the reaction front, the char and surface layers. Conservation of energy and species was applied to each layer, and the free-room space above the bed was solved by commercial CFD software. The modelling prediction was compared to data obtained from a large-scale measurement operation. Shin and Choi (2000) carried out numerical simulations of a moving bed and used flux model to calculate the radiation heat transfer in the bed. Goh et al. (1998) also employed the theory of fuel layers to numerically simulate the combustion process of a burning waste bed. Peters (2003) summarised the previous mathematical models on packed bed combustion. Those models can be generally classified into four categories: continuous-medium models (Behrendt, 1992; Krüll et al., 1998; Shin and Choi, 2000) where the solid bed was treated as a continuous medium; neighbouring-layers models (Adams, 1980; Goh et al., 1998) where the packed bed above the grate was divided into four layers representing fuel, drying, pyrolysis and ash; well-stirred reactor models (Beckmann and Scholz, 1995; Stapf et al., 1997) where the bed was simulated by a cascade of well-stirred reactors; and the 1d + 1d model (Wurzenberger, 2001) where a one-dimensional and transient single-particle model in spherical coordinates was implemented in a transient one-dimensional fuel-bed model.

Yang et al. (2002a,b, 2003a,b, 2004) have carried out systematic studies on packed bed combustion of solids employing advanced mathematical models and numerical techniques. Based on the model presented by Peters (1995), Yang et al. (2002a) first implemented the whole set of governing equations and reaction mechanisms to solve the distributions of temperature and species of both gaseous and solid phases inside a travelling bed, where a novel model for the mixing rate of released the volatile gases with the primary air was proposed. A computer code, FLIC, was developed based on this work. The code was then used and improved to solve for a full-scale bed, compared to measured results from a novel in-suite electronic device (Yang et al., 2002b; Ryu et al., 2004). The code also has been used to assess the effects of fuel moisture (Yang et al., 2003a), devolatilisation rate (Yang et al., 2003b) and primary air flux (Yang et al., 2004).

The study carried out in this work is based on previous studies and on the experience obtained from extensively using the mathematical models and running the FLIC code.

2. The waste-to-energy plant

The simulated bed and furnace geometry, as well as the operating parameters, are based on an existing waste-to-energy plant which has two incineration lines, a capacity of \(2 \times 23.5\) tonnes of MSW per hour and 25 MW of electricity output. The furnace section of the plant is illustrated in Fig. 2. The furnace grate has a total length of \(11.34\) m and a width of \(6.25\) m, and the total height of the furnace and radiation shaft above the grate is about \(20\) m. The grate is a forward reciprocating grate and primary air is supplied to the underside of the grate in five separate zones, each with a different primary air-flow rate. Secondary air is injected through a series of nozzles above the burning waste bed, in the neck of the furnace, each with a diameter

![Fig. 1. Combustion stoichiometry, burning rate, CO + H₂ concentration and bed temperature as a function of primary air flux (data are extracted from Yang et al. (2004)).](image)

## Page 4

of 90 mm. The simulated bed and furnace operating conditions are given in Table 1.

Six different cases are simulated. Case #0 is the baseline case of normal combustion conditions where the overall air to fuel stoichiometric ratio is around 1.1 in the bed (combustion mode) and 1.8 for the whole furnace (including the secondary air). Case #1 reduces the primary air supply by 50% and the air to fuel stoichiometric ratio in the bed is reduced to 0.55 (gasification mode) while maintaining the total air supply to the furnace unchanged. Case #2 is similar to Case #1 except that the bed height is kept constant, i.e., the same as the bed height at the feeding point of the bed. Normally, the bed height decreases as the material burns along the grate. However, this situation can be changed by employing slower moving speed in the latter sections of the grate so that the burning fuels accumulate locally, offsetting the effect of mass loss (which causes the decrease in bed height), and a constant bed height can be achieved. By doing this, the residence time of the fuel on the grate can be significantly prolonged, depending on the specific burning conditions. Case #3 further reduces the primary air to 30% of the baseline supply and makes the air to fuel stoichiometric ratio in the bed only 0.33. No simulation in the radiation shaft has to be made and so the use of secondary air is not applicable. Case #4 is similar to Case #3 except that the bed height is maintained constant along the grate length. Case #5 is the case with optimised operating conditions for the gasification mode. The waste feed rate is slightly reduced (90% of the combustion mode) and the air to fuel stoichiometric ratio in the bed is around 0.5.

The composition of typical municipal waste feedstock is shown in Table 2.

3. Mathematical modelling

The mathematical models used in this work are based on the authors' previous works (Yang et al., 2002a,b, 2003a,b, 2004; Ryu et al., 2004); all of the equations and reaction rates are summarised in Table 3. Details of the models, parameters used and numerical procedures are presented in the relevant references.

Basically, the whole incineration process consists of moisture evaporation, devolatilisation, gas phase combustion and char burnout. Parameters across the bed width are assumed to be uniform so that the problem is simplified to a two-dimensional one. The whole bed is subdivided into \(460 \times 700\) cells and after ignition at the bed top, a single flame front is formed and travels down towards the bed bottom. The whole process is governed

### Table 1
Simulated bed and furnace conditions

| Case ID | Waste rate, tonnes/h | Primary air-flow rate (kg\(^{-1}\))/temperature (°C) | Secondary air at 20 °C, kg/s | Constant bed height |
|---------|---------------------|-----------------------------------------------|-----------------------------|---------------------|
|         |                     | Grate zone | Frontwall | Rearwall |
| #0      | 23.5                | 3.35/110 | 6.69/110 | 7.81/20 | 3.35/20 | 1.12/20 | 7.45 | 7.45 | No |
| #1      | 23.5                | 1.67/110 | 3.35/110 | 3.90/20 | 1.67/20 | 0.56/20 | 13.0 | 13.0 | No |
| #2      | 23.5                | 1.67/110 | 3.35/110 | 3.90/20 | 1.67/20 | 0.56/20 | 13.0 | 13.0 | Yes |
| #3      | 23.5                | 1.12/110 | 2.23/110 | 2.60/20 | 1.12/20 | 0.37/20 | n/a | n/a | No |
| #4      | 23.5                | 1.12/110 | 2.23/110 | 2.60/20 | 1.12/20 | 0.37/20 | n/a | n/a | Yes |
| #5      | 21.0                | 1.51/110 | 3.01/110 | 3.51/20 | 1.51/20 | 0.50/20 | 12.2 | 12.2 | Yes |

### Table 2
Composition of typical waste feedstock

| Proximate analysis (wt%) | Ultimate analysis (wt%, daf) | LCV (MJ/kg) |
|---------------------------|-------------------------------|--------------|
| Moisture                 | Volatile matter               | Fixed carbon | Ash | C | H | O | N | S | Other |
| 28                       | 40.8                         | 7.2              | 24  | 49.6 | 7.3 | 38.3 | 1.5 | 0.4 | 2.9 | 9.05 |

## Page 5

Table 3 Summary of the transport equations and reaction rates for the mathematical models

| Process rate equations | Moisture evaporation | $R_m = A_p h_s (C_{w,s} - C_{w,g})$ when $T_s < 100^\circ C$ | Reference |
|------------------------|----------------------|---------------------------------------------------------------|------------|
|                        |                      | $R_m = \frac{A_p |h_s (T_g - T_s) + \epsilon_0 n_s (T_{sw} - T_s^4)|}{H_{cp}}$ when $T_s = 100^\circ C$ | Yang et al. (2002a) |
|                        | Devolatilisation       | $R_v = (1 - \phi) \rho_s k_v (v_\infty - v)$ $k_v = A_v \exp \left( -\frac{E_v}{RT} \right)$ | Badzioch et al. (1970) |
|                        | Combustion of volatiles | $C_m H_n + \frac{m}{2} O_2 \rightarrow m CO + \frac{n}{2} H_2$ $R_{c,m} H_n = 59.87 T_g P^{0.3} \exp(-12200 / T_g) C_{c,m} H_n C_{O_2}$ | Siminski et al. (1972) |
|                        |                      | $CO + \frac{1}{2} O_2 \rightarrow CO_2$ $R_{CO} = 1.3 \times 10^{11} \exp(-62700 / T_g) C_{CO} C_{H_2O}^{0.5}$ | Howard et al. (1973) |
|                        |                      | $H_2 + \frac{1}{2} O_2 \rightarrow H_2O$ $R_{H_2} = 3.9 \times 10^{17} \exp(-20500 / T_g) C_{H_2O}^{0.85} C_{O_2}^{1.2}$ | Hautman et al. (1981) |
|                        |                      | $R_{mix} = C_{mix} \rho_s \left[ 150 \frac{D_g (1 - \phi)^{3/2}}{d_g^5} + 1.75 \frac{V_g (1 - \phi)^{1/3}}{d_g \phi} \right] \min \left[ \frac{C_{total}}{S_{fuel}}, \frac{C_{O_2}}{S_{O_2}} \right]$ $R = \min [R_{kinetic}, R_{mix}]$ | Yang et al. (2002a) |
|                        | Char gasification      | $C(S) + xO_2 \rightarrow 2(1 - x)CO + (2x - 1)CO_2$ $C_{CO} = 2500 \exp \left( -\frac{6x}{T} \right)$ | Arthur (1951) |
|                        |                      | $R_4 = A_p C_{O_2} / \left( \frac{1}{k_t} + \frac{1}{k_d} \right)$ $k_t = A_t \exp \left( -\frac{E_t}{RT} \right)$ | Gray et al. (1974), Field (1969) |
| Gas phase conservation equations | Continuity | $\frac{\partial (\rho_g U_g \phi)}{\partial t} + \frac{\partial (\rho_g U_g \phi)}{\partial x} + \frac{\partial (\rho_g U_g \phi)}{\partial y} = S_{gg}$ | Peters (1995) |
|                        | $x$-Momentum | $\frac{\partial (\rho_g U_g \phi)}{\partial t} + \frac{\partial (\rho_g U_g \phi)}{\partial x} + \frac{\partial (\rho_g U_g \phi)}{\partial y} = -\frac{\partial p_g}{\partial x} + F(U_g)$ | |
|                        | $y$-Momentum | $\frac{\partial (\rho_g U_g \phi)}{\partial t} + \frac{\partial (\rho_g U_g \phi)}{\partial x} + \frac{\partial (\rho_g U_g \phi)}{\partial y} = -\frac{\partial p_g}{\partial y} + F(U_g)$ | |
|                        | Species | $\frac{\partial (\rho_g U_g \phi)}{\partial t} + \frac{\partial (\rho_g U_g \phi)}{\partial x} + \frac{\partial (\rho_g U_g \phi)}{\partial y} = \frac{\partial}{\partial x} \left( D_t \frac{\partial (\rho_g U_g \phi)}{\partial x} \right) + \frac{\partial}{\partial y} \left( D_t \frac{\partial (\rho_g U_g \phi)}{\partial y} \right) + S_{Y_g}$ | Wakao and Kaguei (1982) |
|                        | Energy | $\frac{\partial (\rho_g H_g \phi)}{\partial t} + \frac{\partial (\rho_g U_g H_g \phi)}{\partial x} + \frac{\partial (\rho_g U_g H_g \phi)}{\partial y} = \frac{\partial}{\partial x} \left( \lambda_g \frac{\partial T_g}{\partial x} \right) + \frac{\partial}{\partial y} \left( \lambda_g \frac{\partial T_g}{\partial y} \right) + Q_h$ | Peters (1995) |
|                        |                      | $\lambda_g = \lambda^0 + 0.5 d_p |V_g| \rho_g C_{pg}$ | Wakao and Kaguei (1982) |
| Solid phase conservation equations | Continuity | $\frac{\partial ((1 - \phi) \rho_s)}{\partial t} + \frac{\partial ((1 - \phi) \rho_s U_s)}{\partial x} + \frac{\partial ((1 - \phi) \rho_s V_s)}{\partial y} = -S_{sg}$ | Yang et al. (2003b) |
|                        | Species | $\frac{U_s = f(X), \text{ pre-defined}}{\partial ((1 - \phi) \rho_s U_s)}{\partial t} + \frac{\partial ((1 - \phi) \rho_s U_s)}{\partial x} + \frac{\partial ((1 - \phi) \rho_s V_s)}{\partial y} = -S_{Y_s}$ | |
|                        | Energy | $\frac{\partial ((1 - \phi) \rho_s H_s)}{\partial t} + \frac{\partial ((1 - \phi) \rho_s U_s)}{\partial x} + \frac{\partial ((1 - \phi) \rho_s V_s)}{\partial y} = \frac{\partial}{\partial x} \left( \lambda_s \frac{\partial T_s}{\partial x} \right) + \frac{\partial}{\partial y} \left( \lambda_s \frac{\partial T_s}{\partial y} \right) + \frac{\partial q_{sv}}{\partial y} + Q_{sh}$ | |
| Radiation heat transfer | $\frac{dT_g}{dx} = -(k_a + k_s) I_{xi} + \frac{1}{2} k_a E_b + \frac{1}{2} k_s \sum_{i=1}^{N} (I_{xi} + I_{xi})$, $i = 1, N$ | $k_a = -\frac{1}{d_p} \ln (\phi)$ | Gosman and Lockwood (1972) |
|                        |                      | $k_s = -\frac{1}{d_p} \ln (\phi)$ | Shin and Choi (2000) |

## Page 6

by reaction kinetics, heat transfer (especially radiation heat transfer) and mechanical movement of the grate. Both gas-phase and solid-phase transport equations have to be solved in terms of species, energy and velocity. The kinetic rate of char combustion is taken as (Yang et al., 2005) \(k_r = A_c \exp(-E_c/R)\), where \(A_c = 3 \text{ kg/m}^2 \text{ s kPa}\) and \(E_c/R = 10,300 \text{ K}\). The devolatilisation rate parameters for the waste are taken as \(A_v = 3000 \text{ s}^{-1}\) and \(E_v/R = 7950 \text{ K}\). For combustion of gas-phase species such as \(C_mH_n\), CO and \(H_2\) inside the bed, the reaction rate not only depends on kinetics (temperature related) but also the mixing intensity between the reactants (under-grate air and combustible gases). \(C_{\text{mix}}\) in the mixing rate equation is taken as 0.5.

The whole computation area is divided into bed-combustion-zone, and the rest includes over-bed combustion chamber and radiation shaft. The conservation equations listed in Table 3 are solved numerically for the bed-combustion-zone using the FLIC code that Yang et al. (2002a,b, 2003a,b, 2004, 2005) developed for packed-bed waste incineration calculations. For the over-bed combustion chamber and radiation shaft section, full geometry (three-dimensional) calculations were carried out using the FLUENT code. Conservation equations for momentum, heat and mass transfer are in similar forms. Results from the inside-bed calculation are used as the boundary or input conditions for the calculations of the over-bed space. A standard \(k-\varepsilon\) two-equation model for turbulence and a discrete-ordinates (DO) model for radiation are selected. The radiation absorption coefficient is calculated as a function of characteristic cell size and gas concentrations (see FLUENT manual for details).

4. Results and discussion

4.1. The baseline case and the combustion mode

Case #0 is the baseline case where the simulated plant operates at typical combustion mode. The simulated results are shown in Fig. 3. It is seen that the bed temperature gets hotter as the waste feed moves along the grate. The hottest part is in the latter part of the bed where char begins to burn intensively after the completion of the devolatilisation process. The maximum bed temperature reaches 1500 K or 1227 °C. The ash temperature at the bed-exit ranges from 400 to 900 K (127–627 °C). The fixed carbon increases from the initial 7% to a maximum 23% of the solid mass as the waste is deprived of moisture and volatile matter. At the same time, formed char begins to burn, starting from half of the bed length. The fixed carbon mass-percentage then decreases gradually along the bed and at 9.5 m of the grate length, the char burning process is completed.

The temperature profile in the over-bed furnace space indicates that the hottest region is located a short distance just above the bed-top in the combustion chamber, the maximum temperature not exceeding the temperature inside the bed. With the injection of secondary air, temperature in the radiation shaft gradually falls as heat in the gaseous flow is transferred to the water-cooled furnace wall. The gas temperature at the furnace exit is around 1130 K or 857 °C.

Secondary air jets from the front and rear walls impinge and merge at the furnace neck (Fig. 3d), forming a narrow stream of flow of high velocity at the central line of the furnace. Large recirculation zones are found both near the front wall and the rear wall.

4.2. The gasification mode and the burning characteristics

The remaining five cases are devoted to the gasification mode where the primary air supply is only 30–50% of the combustion mode. Fig. 4 shows the burning rate as a function of position along the grate length. Four cases of gasification mode, as well as the baseline case for combustion mode, are illustrated. It is seen that sharp rise of the burning rate occurs from 2.5 to 3 m of the grate length position, indicating the ignition of the fresh waste feed. All of the investigated cases have similar ignition distances except for Case #1 where the ignition point is 0.5 m later than the others. For the main burning stage following the ignition, the burning rate is apparently case sensitive. The baseline case has a relatively high burning rate. As the primary air is reduced to 50% (Case #1), the burning rate is greatly reduced. However, by employing a constant bed height (Case #2), the burning rate is significantly increased, even exceeding the baseline case for the combustion mode. As the primary air flow is further reduced to 30% (Case #3), the burning rate obtained is the lowest, although employing a constant bed height (Case #4) slightly increases the burning rate in the latter part of the bed.

Following the primary stage is the final char burning period with a much slower mass loss rate. Ignition is delayed for Case #1 compared to the other three cases in the gasification mode (Case #2, Case #3 and Case #4). This can be explained by the following reasoning. When waste is fed into the grate bed, it first undergoes moisture evaporation before the release of volatile gases (ignition). Moisture evaporation needs heat input to the fuel and normally the heat is provided by over-bed radiation. But the heat input to the wet fuel can be offset by strong local air flow, which carries away part of the heat from the fuel before ignition, so the moisture evaporation process is delayed and hence the start of the ignition. That is what happens to Case #1 where the air-flow rate through zone 1 of the grate is the highest.

The CO concentration in the flue gases exiting the grate bed top is shown in Fig. 5 as a function of position along the grate length. For the combustion mode of the baseline case (Case #0), the CO level is around 2.5% for most of the combustion period. For the gasification mode of Case #1, the CO level is around 4–7% for the devolatilisation period and 2% for the char burning period. For

## Page 7

Case #2, CO is around 5% during the devolatilization period but increases sharply to about 15% during the char burning stage. Case #3 has CO from 5% to 7% for most of the burning and for Case #4 a similar profile is obtained except that CO is back to 5% for the char burning stage.

Fig. 3. Profiles for the baseline case: (a) waste-bed temperature; (b) waste-bed fixed carbon; (c) temperature in the over-bed combustion chamber and radiation shaft; (d) gas velocity.

Fig. 4. Burning rate as a function of position along the grate length.

## Page 8

CO concentration in the flue gases exiting the bed

Fig. 5. CO concentration in the flue gases exiting the bed top.

Overall, Case #2 results in the highest CO level in the flue gases exiting the grate bed. CO comes from both the devolatilisation process and the combustion of \(C_mH_n\) (\(C_mH_n + O_2 \rightarrow CO + H_2\)). Case #2 has the highest CO concentration from the grate bed top because much of the \(C_mH_n\) is converted to CO due to the higher local air flow.

4.3. The optimum gasification mode

The optimum gasification mode (Case #5) is based on Case #2 but the waste feed rate is reduced to 90% and the primary air flow to 45% of the combustion mode. This is done to get the unburned carbon below 2% at a distance 2 m from the ash exit. For Case #2, the distance is 1 m. Fig. 6 shows the details of the gasification profiles both inside the bed and in the over-bed furnace space.

It is seen that the bed is much hotter in the latter part of the bed (Fig. 6a) and there is a large area where the temperature level is around 1500 K (1227 °C). This is due to the increased bed height holding up the combustion heat. This is beneficial to the char gasification reactions which require higher temperatures. Fig. 6b shows that the char gasification reactions occur in a band roughly 0.5 m in width, judging from the thickness of the gradient of the fixed carbon concentration. It also suggests that the gasification front travels upwards, in the same direction of the primary air flow.

Fig. 6c shows the temperature profile in the over-bed combustion chamber and radiation shaft. There are two hot zones: one in the upper part of the combustion chamber just below the front wall secondary air jets and another near the bed exit. The former indicates strong combustion reactions in the region and the latter is the result of char burning near the bed exit, which turns from gasification mode to combustion mode as the char gasification approaches completion.

For the furnace space above the bed top, Fig. 6d shows that the secondary air jets from the rear wall impinge the secondary jets from the front wall and overcome them, forming a strong upward gas flow next to the front wall. Adjacent to the rear wall, a recirculation zone roughly one-third of the radiation shaft space is observed. The graph also suggests some recirculation of gases in the combustion chamber immediately above the bed. This compares quite differently to Case #0 of the combustion mode (Fig. 3d), where the gases flow centrally in the radiation shaft and there is no obvious recirculation zones in the combustion chamber below the furnace neck. The flow pattern with Case #5 is due to strong secondary air flow (80% of the total combustion air) and weak primary air flow (20% of the total combustion air). The recirculation of gases in the over-bed combustion chamber benefits mixing of the gasification gases (high proportion of combustible species) from the bed top with the strong secondary jets and enhances the burning of these gases.

4.4. Effects of operating parameters

The effects of operating parameters are summarised in Table 4. Thermal energy efficiency is defined as the percentage of chemical energy stored in the wastes which is released to the gas-phase either in thermal form or chemical form. For Cases #1-4, computation was not performed in the over-bed combustion chamber and radiation shaft, as the poor conditions in the bed make it meaningless to perform such a computation. So furnace outlet values were not presented for those cases. It is seen that lower primary air flux helps to reduce dust emissions from the bed into the gas stream and benefits the gas cleaning system in the downstream. Cases #3 and #4 have the lowest primary air flux but the unburned carbon in the ash is over 15%. The energy efficiency is around 90%, which is far below the 98% level required normally by the environmental agencies. Cases #2 and #5 have the longest waste residence time in the bed, nearly two times that of the combustion mode (Case #0). This is achieved by reducing the bed speed as the waste feed moves forward along the grate so that a

## Page 9

Table 4 Summary of the effects of operating conditions on gasification

| Case#0 | Case #1 | Case #2 | Case #3 | Case #4 | Case #5 |
|--------|---------|---------|---------|---------|---------|
| Waste bed |         |         |         |         |         |
| Primary air flux (kg m\(^{-2}\) s\(^{-1}\)) | 0.32 | 0.16 | 0.16 | 0.11 | 0.11 | 0.14 |
| Waste residence time (min) | 80 | 80 | 150 | 80 | 127 | 150 |
| Unburned carbon in ash (wt%) | 3.0 | 13.3 | 2.5 | 19.3 | 14.4 | 1.5 |
| Thermal energy efficiency (%) | 98.5 | 93.2 | 99 | 88.1 | 91.4 | 99.8 |
| Primary gasification stage |         |         |         |         |         |
| Gasification rate (kg m\(^{-2}\) s\(^{-1}\)) | 0.16 | 0.12 | 0.16 | 0.08 | 0.13 | 0.15 |
| CO + \(C_mH_n + H_2\) at bed top (vol%) | 7.5 | 15 | 16.5 | 18.7 | 18.0 | 17 |
| Char gasification stage |         |         |         |         |         |
| Gasification rate (kg m\(^{-2}\) s\(^{-1}\)) | 1.7 × 10\(^{-2}\) | 1.0 × 10\(^{-2}\) | 1.8 × 10\(^{-2}\) | 6.9 × 10\(^{-3}\) | 8.7 × 10\(^{-3}\) | 1.5 × 10\(^{-2}\) |
| CO at bed top (vol%) | 2.3 | 1.6 | 15.2 | 1.5 | 5.0 | 16 |
| Gas temperature (K) | 1130 |         |         |         | 1100 |
| CO (ppm) | 933 |         |         |         | 283 |
| \(C_mH_n\) (ppm) | 212 |         |         |         | 73 |
| \(H_2\) (ppm) | 695 |         |         |         | 31 |

## Page 10

constant bed height is obtained. The longer residence time especially helps the gasification of char which takes a considerable proportion of the burning process (1/3–1/2 of the total grate length). Table 4 shows that the char reaction rate is highest with Cases #0 and #2. Cases #2 and #5 have the highest CO product from the char gasification, around 15–16% by volume, which is 3–10 times higher than the CO product for the other cases. The char reaction rate is, nonetheless, much lower than the devolatilisation rate. The latter constitutes the major part of mass loss during the primary stage. For the optimum gasification mode (Case #5), the primary mass loss rate (0.15 kg m\(^{-2}\) s\(^{-1}\)) is only a bit lower than the combustion mode (Case #0), but the primary air flux employed is significantly lower, i.e., 43% of the combustion mode. As a result, the combustible species in the gaseous products from the bed make up 17% of the gas mass, two times higher than for the combustion mode (Case #0).

For the gasification mode, both Cases #2 and #5 produce satisfactorily low carbon in the ash and over 99% of the energy efficiency.

It is very interesting to compare the gas temperature and species concentrations in the furnace outlet between the combustion mode and the optimum gasification mode. The gasification mode produces lower exit temperature and lower concentration of residual un-burned combustible gases. This is due to the higher secondary air flux (103 m/s compared to 58 m/s), and the impingement of the secondary air jets from the front and rear walls causes very intensive turbulence mixing in the furnace neck region. Earlier completion of gaseous combustion means that more heat is transferred to the cooled furnace walls.

5. Conclusions

Mathematical modelling has been employed to simulate the burning process of a furnace in a waste-to-energy plant. The operating parameters cover typical combustion mode as well as gasification mode where the primary air-flow rate is significantly reduced. The FLIC code, which has been used in many applications, was employed to solve the governing equations for fluid flow, and heat and mass transfer inside a moving packed bed. Different cases were compared. The main conclusions are:

1. By employing the constant bed height technique, the same burning rate of waste can be achieved with only half of the primary air supply.
2. At the optimum gasification conditions, waste residence time in the bed is twice as long as that of the combustion mode, ensuring complete gasification of the waste and 99% of thermal energy efficiency.
3. Higher velocity of the secondary air jets at the gasification mode results in strong mixing of the combustible gases coming from the waste bed with the oxygen from the secondary air, producing much lower CO and hydrocarbon concentrations at the furnace outlet.

Acknowledgement

The authors thank the UK Engineering and Physical Sciences Research Council (EPSRC) for the financial support of this project.

References

Adams, T., 1980. A simple fuel bed model for predicting particulate emissions from a wood waste boiler. Combust. Flame 39, 225–239.
Arthur, J.R., 1951. Reactions between carbon and oxygen. Trans. Faraday Soc. 47, 167–178.
Badzioch, S., Hawksley, P.G.W., Peter, C.W., 1970. Kinetics of thermal decomposition of pulverized coal particles. Ind. Eng. Chem. Process Des. Develop. 9, 521–530.
Beckmann, M., Scholz, R., 1995. Simplified mathematical model of combustion in stoker systems. In: Proceedings of the Third European Conference on Industrial Furnaces and Boilers, Porto, Portugal, pp. 61–70.
Beckmann, M., Scholz, R., Wiese, C., Davidovic, M., 1997. Optimization of gasification of waste materials in grate systems. Available from: <http://www.uni-weimar.de/Bauing/ vwu/hauptframe/veroeffentlichungen/publikationen>.
Behrendt, Th., 1992. Thermodynamische Modellierung des Betriebsverhaltens einer Hausmüllverbrennungsanlage am Beispiel TAMARA. Fortschrittberichte Reihe 15: Umwelttechnik. VDI Verlag, Düsseldorf.
Field, M.A., 1969. Rate of combustion of size-graded fractions of char from a low rank coal between 1200 K and 2000 K. Combust. Flame 13, 237–252.
Goh, Y.R., Siddall, R.G., Nasserzadeh, V., Zakaria, R., Swithenbank, J., Lawrence, D., Garrod, N., Jones, B., 1998. Mathematical modelling of the waste incinerator burning bed. J. Inst. Energy 71, 110–118.
Gosman, A.D., Lockwood, F.C., 1972. Incorporation of a flux model for radiation into a finite-difference procedure for surface calculations. In: Proceedings of the 14th Symposium (International) on Combustion. The Combustion Institute, Pittsburgh, PA, pp. 661–671.
Gray, D., Cogoli, J.G., Essenhigh, R.H., 1974. Problems in pulverised coal and char combustion. Adv. Chem. Ser. 131, 72–91.
Hautman, A.N., Dryer, F.L., Schlug, K.P., Glassman, I., 1981. A multiple-step overall kinetic mechanism for the oxidation of hydrocarbons. Combust. Sci. Technol. 25, 219.
Howard, J.B., William, G.C., Fine, D.F., 1973. Kinetics of carbon monoxide oxidation in postflame gases. In: Proceedings of the 14th Symposium (International) on Combustion. The Combustion Institute, Pittsburgh, PA, pp. 975–986.
Krüll, F., Kremer, H., Wirtz, S., 1998. Feuerraumsimulation einer Müllverbrennungsanlage bei gleichzeitiger Simulation der Verbrennung auf dem Rost. VDI Bericht 1390, Modellierung und Simulation von Dampferzeugern und Feuerungen, pp. 199–212.
Martin GmbH, 2004. Global use and future prospects of waste-to-energy technologies. In: Waste-to-Energy Research and Technology Council, Fall Meeting Columbia University, October 7–8, 2004.
Marxsen, C.S., 2001. Potential world garbage and waste carbon sequestration. Environ. Sci. Policy 4, 293–300.
Peters, B., 1995. A detailed model for devolatilisation and combustion of waste material in packed beds. In: Proceedings of the 3rd European Conference on Industrial Furnaces and Boilers (INFUB), Lisbon, Portugal, 18–21 April, 1995.
Peters, B., 2003. Thermal Conversion of Solid Fuels. WIT Press, Southampton, Boston.
Ryu, C., Yang, Y.B., Sharifi, V.N., Swithenbank, J., 2004. Thermal reaction modelling of a large municipal solid waste incinerator. Combust. Sci. Technol. 176, 1891–1907.
Shin, D., Choi, S., 2000. The combustion of simulated waste particles in a bed. Combust. Flame 121, 167–180.

## Page 11

Y. B. Yang et al. / Waste Management 27 (2007) 645–655

Siminski, V.J., Wright, F.J., Edelman, R.B. Economos, C., Fortune, O.F., 1972. Research on methods of improving the combustion characteristics of liquid hydrocarbon fuels. AFAPL TR 72–74, Vols. I and II, Air Force Aeropropulsion Laboratory, Wright Patterson Air Force Base, OH.
Stapf, M., Kircherer, A., Kolb, Th., Wölfert, A., Seifert, H., 1997. Verbrennung im Drehrohrofen: Modellierung, Betriebs – und Technikumsversuche, Volume 15 of VDI-Berichte 1313. VDI Verlag, Düsseldorf.
Thunman, H., Åmand, L.-E., Ghirelli, F., Leckner, B., 2001. Activity 3.1.3 – Modelling and verifying experiments on the whole furnace, in principles and models of solid fuel combustion, Ph.D. Thesis, Chalmers University of Technology, Göteborg, Sweden.
Wakao, N., Kaguei, S., 1982. Heat and Mass Transfer in Packed Beds. Golden & Breach Science Publishers, London, New York.
Wurzenberger, J.C., 2001. A combined packed bed and single particle model applied to biomass combustion, Ph.D. Thesis, Graz University of Technology.
Yang, Y.B., Goh, Y.R., Zakaria, R., Nasserzadeh, V., Swithenbank, J., 2002a. Mathematical modelling of MSW incineration on a travelling bed. Waste Manage. 22, 369–380.
Yang, Y.B., Nasserzadeh, V., Goodfellow, J., Goh, Y.R., Swithenbank, J., 2002b. Parameter study on the incineration of municipal solid waste fuels in packed beds. J. Inst. Energy 75, 66–80.
Yang, Y.B., Yamauchi, H., Sharifi, V.N., Swithenbank, J., 2003a. Effect of moisture on the combustion of biomass and simulated solid waste in a packed bed. J. Inst. Energy 76, 105–115.
Yang, Y.B., Yamauchi, H., Nasserzadeh, V., Swithenbank, J., 2003b. Effects of fuel devolatilisation on the combustion of wood chips and incineration of simulated municipal solid wastes in a packed bed. Fuel 82, 2205–2212.
Yang, Y.B., Swithenbank, J., Sharifi, V.N., 2004. Effect of air flow rate and fuel moisture on the burning behaviours of biomass and simulated solid waste in a packed bed. Fuel 83, 1553–1562.
Yang, Y.B., Goodfellow, J., Sharifi, V.N., Swithenbank, J., 2005. Study on the transient process of waste fuel incineration in a full-scale moving-bed furnace. Combust. Sci. Technol. 177 (1), 127–150.

