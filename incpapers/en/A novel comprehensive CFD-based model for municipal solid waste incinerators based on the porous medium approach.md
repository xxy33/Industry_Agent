## Page 1

A novel comprehensive CFD-based model for municipal solid waste incinerators based on the porous medium approach

Quynh N. Hoang<sup>a*</sup>, Jo Van Caneghem<sup>a</sup>, Tom Croymans<sup>b</sup>, Rudi Pittoors<sup>b</sup>, Maarten Vanierschot<sup>c</sup>

<sup>a</sup>Department of Materials Engineering, Group T Leuven Campus, KU Leuven, Leuven, Belgium

<sup>b</sup>Keppel Seghers Belgium NV, Willebroek, Belgium

<sup>c</sup>Department of Mechanical Engineering, Group T Leuven Campus, KU Leuven, Leuven, Belgium

* Corresponding author

Email address: nhuquynh.hoang@kuleuven.be

Abstract

Simulation of municipal solid waste (MSW) grate incinerators is important to enhance the energy and material recovery potential of waste to energy plants. A grate incinerator consists of the waste bed on a grate and the freeboard. While the gas combustion in the freeboard can be readily solved by available CFD codes, modelling the waste combustion has been a challenge. In this paper, a comprehensive 2D CFD-based model has been developed to simulate on-grate MSW incineration. The waste bed is modelled as a porous zone with local volume-averaged properties. The gas flow is obtained using a commercial CFD code, while the solid phase is solved using an in-house code written in C. A new approach to characterize MSW is proposed to reduce the heterogeneity of waste while being capable of addressing its thermochemical characteristics. The model includes the effects of the bed packing on the gas flow. It also employs the mass movement approach and the walking column approach to account for the particle movement on the moving grate. A specific waste incinerator under two operating conditions has been modelled, including an iterative coupling between the waste bed and the freeboard. The simulation results are compared with industrial measurements in the freeboard, and a fair agreement is obtained. It is also shown that the primary air flows and grate speeds can be effectively controlled to ensure smooth operation of waste incinerators with varying waste compositions. In addition, the effects of moisture and ash content have been investigated. The results suggest that among waste streams with the same heating value, those with a higher moisture content have an ignition delay and prolonged combustion time.

Keywords: Municipal solid waste, grate incinerator, modeling, packed bed, porous medium

## Page 2

1. Introduction

Municipal solid waste (MSW) is considered an unavoidable by-product of anthropogenic activities, urbanization, and economic development. Global waste generation is expected to rise from 2.01 billion tonnes in 2016 to 2.59 billion tonnes by 2030 [1]. Waste management is therefore critically important for the global path to sustainable growth. In many countries, MSW is increasingly being considered as an alternative renewable energy source rather than a burden [2]. Among many MSW treatment techniques, incineration (using the grate-firing technique) is one of the main technologies for treating non-recyclable MSW in Europe [3]. Not only is the firing of waste a reliable process for recovering energy in the form of electricity and/or heat, but it also allows material recovery. Furthermore, incineration can destroy and eliminate toxic organic substances present in the waste [4].

Simulating MSW incineration in grate furnaces is important for diagnosing, optimizing, and designing waste to energy (WtE) plants. It also plays a pivotal role in tackling ongoing challenges in the WtE industry. In order to increase the energy and material recovery efficiency in WtE installations, plant designers and operators strive to better understand the waste incineration process, aiming to reduce NOx emission, prevent ash deposits and high-temperature corrosion [2]. However, MSW grate-firing simulations are very challenging due to the heterogeneous nature of MSW and the complexity of the system. As illustrated in Figure 1, an MSW furnace consists of a grate and a combustion chamber (i.e., the freeboard). On the grate, a dense-packed waste bed is formed and conveyed through different zones in the furnace. As the waste bed is exposed to the radiative heat flux emitted by the flame in the freeboard and to the primary air fed from the bottom, it heats up, subsequently dries, devolatilizes (i.e., pyrolyzed) and combusts. The thermal degradation of waste is enhanced by the intermittent mixing of different waste bed sections due to the grate movement. Volatiles released from the waste bed are combusted in the freeboard. The freeboard can be readily simulated by commercially available CFD codes, but the waste bed simulation remains an object of research.

A comprehensive review of numerical studies on the thermal treatment of MSW has recently been published by the same authors [2]. It shows that different approaches can be used to model moving waste beds. The network reactor modelling approach [5,6] considers the moving packed bed as a combination of stirred reactors. The continuous porous medium approach [7,8] treats the waste bed as

## Page 3

a porous medium in which the solid phase is described by a set of transport equations such as the continuity, energy and species equations. The Eulerian-Granular multiphase approach [9,10] uses the kinetic theory of granular flow (KTGF) to describe the rheological properties of the solid phase. The discrete phase modelling (DPM) approach solves the individual waste particles separately in the Lagrangian framework. Generally, each approach requires different assumptions in treating the heterogeneity of MSW, particle movement, heat and mass transfer within the waste bed, and the coupling between the waste bed and the freeboard. However, there have been no studies that include all these important aspects of MSW fired on an industrial grate while focusing on computational cost.

Figure 1: Walking column method and the coupling between the waste bed and freeboard models (adapted from [11])

MSW consists of everyday items discarded from the public, such as food and garden trimmings, paper and cardboard, wood, textiles, tires, glass, etc. [2]. MSW composition is complex and shows a large temporal and spatial variety, making an accurate model of its combustion a big challenge. There is no consensus on which reaction model can most accurately describe the devolatilization of MSW at a reasonable computational cost [2]. Most existing studies consider MSW as woody biomass because MSW contains a great share of lignocellulosic materials [2]. Accordingly, they describe the devolatilization of MSW using a one-step global mechanism [8,12-14] or a one-component competitive mechanism [15-17]. However, this assumption completely neglects the presence of other prominent fractions, such as plastics and/or low stability organic components. Furthermore, the used reaction

## Page 4

models lack the flexibility to predict changes in the composition of released volatiles. To tackle this problem, Netzer et al. [6] has recently used surrogated species to characterize MSW. They proposed a comprehensive kinetic model for the devolatilization of MSW, considering 35 species and 38 reactions. They succeeded in incorporating the developed reaction mechanism into a reactor network model to simulate waste combustion in a grate-firing system. Nevertheless, the applicability of this surrogate reaction mechanism in CFD-based models needs to be further developed because it significantly increases the computational cost.

The DPM approach appears to be the most advanced in handling the particle movement on the grate [12,18]. However, it remains practically impossible to accurately describe the forces acting on individual particles, because waste particles are irregular in size and shape. So far, the shape of MSW particles is assumed spherical, but their size distribution can be considered. The stochastic reactor models do not treat particle movement in detail but offer a stochastic treatment of mixing and heat transfer [19]. With the continuous porous medium approach, the particle movement can be theoretically described by the momentum equation. However, due to the lack of physical models for the stress terms, most existing studies limit the particle movement to the continuous bed shrinkage and horizontal grate movement [7,8]. Recently, Hermansson and Thunman [20] and Gómez et al. [21] have developed mass movement submodels to describe the bed compaction in fixed beds caused by continuous bed shrinkage and collapse. These submodels can be readily embedded into a CFD code to simulate the solid fuel combustion in packed beds using the porous medium approach. For the Eulerian-Granular multiphase approach [9,10], the momentum equation of the solid phase is derived based on the kinetic theory of granular flow, assuming that the random particle motion is analogous to the thermal motion of gas molecules. Even though this approach has been applied successfully to fluidized bed applications, its application to MSW grate incinerators is debatable because the particle movement is periodic [2].

The current paper presents a comprehensive CFD-based model based on the porous medium approach to simulate the incineration of MSW in grate-firing systems. Previously, this model was developed to simulate biomass combustion in a fixed bed and was validated with experimental data reported in the literature [22]. The novelty of this work is the ability to realistically handle the complexity of MSW grate incinerators while retaining the computational robustness and cost at a level suitable for industrial

## Page 5

use. A waste characterization method is first described, in which the combustible fraction of waste is considered as a mix of four reference species (cellulose, hemicellulose, lignin, and polyethylene). Accordingly, the waste devolatilization process is modelled using a five-step reaction mechanism [23]. The 2D moving bed model is simplified to a 2D fixed bed model using the walking column method [24], while the particle movement in the vertical direction is simulated by the mass movement approach. This treatment of particle movement is chosen to optimize the trade-off between computational cost and model accuracy, based on our previous study on different moving bed modelling strategies [24]. Furthermore, the model incorporates a detailed description of the gas phase characteristics in relation to the packing of waste, including the flow resistance and the turbulence field. Finally, the waste bed model is coupled with the freeboard model by an external information exchange procedure.

2. Theory

2.1. Overview

The waste bed is modelled as a porous zone, in which the local properties of the solid phase are volume averages of the surrounding particles. Both the solid and gas phases are described by a set of conservation equations on a control volume basis (i.e., cell). The gas phase is solved by a commercial CFD code (Ansys Fluent 2019 R1 [25]), while the solution of the solid phase is obtained by solving nine transport equations, as indicated in Table 1. The local state of the solid phase is characterized by nine scalar variables: 1) solid temperature (T<sub>s</sub>), 2) solid fraction (φ), 3 – 9) mass per unit cell (ρ<sub>i</sub>, i = moisture, cellulose, hemicellulose, lignin, polyethylene, liquid tar, and char). The transport equations of the solid phase are programmed in C/C++ and embedded into the Fluent platform via user-defined-functions (UDFs). The sub-models for the solid phase and the source terms describing the solid-gas phase interaction are also included in the in-house C/C++ code.

The following assumptions are made in the present model:

- There is a non-thermal equilibrium between the gas and solid phases.
- Particles are thermally thin.
- The combustible fraction of MSW is characterized as a mixture of four reference species (CE, HE, LI, PE). Its composition in terms of these species is estimated by means of the method

## Page 6

described in Section 2.2. The devolatilization process is modelled by a five-step reaction mechanism [23]. Models for the sub-processes involved in the thermal conversion of MSW are summarized in Table 2.

- A reduced mechanism (Table 3) and finite-rate/eddy-dissipation (FR-ED) model are employed to model the gas phase combustion.
- The relation between the gas flow and the porous zone is approximated as described in Section 2.3.
- The momentum equations of the solid phase are not considered. Instead, the horizontal particle movement is considered akin to the grate movement. The walking column method is adopted to reduce a moving bed model to a fixed bed model, as illustrated in Figure 1. The vertical movement (i.e., bed compaction) is modelled using the mass movement approach. Details of this assumption are given in Section 2.4.
- The speed variation of the grate at different primary air zones is considered, but its effect on the bed height is neglected.

### Table 1: Transport equations for the solid phase variables

| Solid temperature | \(\frac{\partial (\rho_b C_{p,s} T_s)}{\partial t} = \nabla \cdot (k_{eff} \nabla \cdot T_s) + S_Q\) | (1) |
|-------------------|---------------------------------------------------------------|-------|
|                   | \(\rho_b = \sum_i \rho_i\) | (1a) |
|                   | \(S_Q = S_Q^{rad} + S_Q^{inv} + S_Q^{he} + S_Q^{loss}\) | (1b) |
| Solid fraction    | \(\frac{\partial \phi}{\partial t} = -\sum_i \frac{R_i}{\rho_{si}}\) | (2) |
| Mass per unit cell | \(\frac{\partial \rho_i}{\partial t} = -R_i\) | (3-8) |

i: moisture, CE, HE, LI, PE, char

### 2.2. Waste characterization

Given the trade-off between computational cost and model accuracy, a five-step reaction model [23] is chosen to simulate the devolatilization process. To this end, the combustible fraction of MSW is characterized by four reference species: cellulose CE, hemicellulose HE, lignin LI and polyethylene PE. This assumption is considered reasonable because MSW is composed primarily of plastics and

## Page 7

Table 2: Solid combustion sub-processes

| Sub-processes | Rate expression (kg/m³s) | Eq |
|----------------|------------------------|----|
| Drying [8,9,11]: | \( H_2O(l) \rightarrow H_2O(g) \) | \( R_M = \begin{cases} f_M \left( \frac{T_s - T_{vap}}{\Delta H_M \Delta t} \right) \rho_B C_{p,s} & \text{if } T_s \geq T_{vap} \\ S_a h_m (C_{w,s} - C_{w,g}) M_{H_2O} & \text{if } T_s < T_{vap} \end{cases} \) | (9) |
| Devolatilization [23]: | \( CE C_6H_{10}O_5 \rightarrow 0.5 CO_2 + 2.5CO + 1.5H_2O + 0.5CH_4 + 2.5H_2 + 2.5G_{fixed} \) | \( R_{CE1} = 2 \times 10^8 \exp \left( -\frac{132 \times 10^3}{RT_s} \right) \rho_{CE} \) | (10a) |
| \( CE C_6H_{10}O_5 \rightarrow 0.125 CO_2 + 0.625CO + 0.375H_2O + 0.125CH_4 + 0.625H_2 + 0.625G_{fixed} + 0.75TARL \) | \( R_{CE2} = 3 \times 10^{13} \exp \left( -\frac{195 \times 10^3}{RT_s} \right) \rho_{CE} \) | (10b) |
| \( HE C_5H_8O_4 \rightarrow 0.5CO_2 + 2CO + H_2O + 0.5CH_4 + 2H_2 + 2G_{fixed} \) | \( R_{HE} = 1 \times 10^7 \exp \left( -\frac{105 \times 10^3}{RT_s} \right) \rho_{HE} \) | (10c) |
| \( LI C_{10}H_{14}O_4 \rightarrow 0.75 CO_2 + 2.5CO + 2.45CH_4 + 0.1H_2 + 4.3G_{fixed} \) | \( R_{LI} = 1.5 \times 10^{14} \exp \left( -\frac{192 \times 10^3}{RT_s} \right) \rho_{LI} \) | (10d) |
| \( TARL C_6H_{10}O_5 \rightarrow 1.5CO_2 + 2CO + 2.5CH_4 \) | \( R_{TARL} = 2 \times 10^7 \exp \left( -\frac{122 \times 10^3}{RT_s} \right) \rho_{TARL} \) | (10e) |
| \( PE (C_2H_4)_{980} \rightarrow 980 (C_2H_4) \) | \( R_{PE} = 2 \times 10^{16} \exp \left( -\frac{265 \times 10^3}{RT_s} \right) \rho_{PE} \) | (10f) |

Char conversion [21]: \( C + v_c O_2 \rightarrow 2(1 - v_c)CO + (2v_c - 1)CO_2 \) | \( R_{C,c} = k_{global} [O_2] S_a M_c \) | (11) |
| \( v_c = \frac{2 + 4.3 \exp \left( -\frac{3390}{T_s} \right)}{2 \left( 1 + 4.3 \exp \left( -\frac{3390}{T_s} \right) \right)} \) | \( k_{global} = \frac{1}{\frac{1}{k_c} + \frac{1}{h_m}} \) | (11) |
| \( k_c = 1.715 T_s \exp \left( -\frac{9000}{T_s} \right) \) | (11) |

Table 3: Homogeneous reactions

| Gas-phase reaction | Rate expression (kmol/m³s) | Ref.(s) | Eq |
|---------------------|----------------------------|--------|----|
| \( CO + 0.5O_2 \rightarrow CO_2 \) | \( R_{1f} = 2.239 \times 10^{12} \exp \left( -\frac{170 \times 10^3}{RT_g} \right) [CO][O_2]^{0.25} [H_2O]^{0.5} \) | [8,10,21,26] | (12a) |
| \( CO_2 \rightarrow CO + 0.5O_2 \) | \( R_{1b} = 5 \times 10^8 \exp \left( -\frac{170 \times 10^3}{RT_g} \right) [CO_2] \) | [26] | (12b) |
| \( CO + H_2O \rightarrow CO_2 + H_2 \) | \( R_{2f} = 2.78 \exp \left( -\frac{12.554 \times 10^3}{RT_g} \right) [CO][H_2O] \) | [11,21] | (12c) |
| \( CO_2 + H_2 \rightarrow CO + H_2O \) | \( R_{2b} = 93.69 \exp \left( -\frac{46.59 \times 10^3}{RT_g} \right) [CO_2][H_2] \) | [11] | (12d) |
| \( H_2 + 0.5O_2 \rightarrow H_2O \) | \( R_3 = 9.87 \times 10^8 \exp \left( -\frac{31 \times 10^3}{RT_g} \right) [H_2][O_2] \) | [21,26] | (12e) |
| \( CH_4 + 1.5O_2 \rightarrow CO + 2H_2O \) | \( R_4 = 5.012 \times 10^{11} \exp \left( -\frac{200 \times 10^3}{RT_g} \right) [CH_4]^{0.7} [O_2]^{0.8} \) | [8] | (12f) |
| \( C_2H_4 + 3O_2 \rightarrow 2CO_2 + 2H_2O \) | \( R_5 = 1.125 \times 10^{10} \exp \left( -\frac{125.6 \times 10^3}{RT_g} \right) [C_2H_4]^{0.1} [O_2]^{1.65} \) | [25] | (12g) |

The MSW composition in terms of reference species is estimated based on the lower heating value (LHV, H) and the correlated elementary composition of the waste. MSW can be characterized roughly by a system of atomic mass balances of carbon, hydrogen, and oxygen [27]. However, this method is only applicable if the elementary composition of MSW stays within a triangle formed by connecting the chosen reference species in the C-H diagram. Because of the MSW heterogeneity, this condition is

## Page 8

not always met. Therefore, a method of approximation is proposed, primarily based on the LHV of the actual waste and the reference species. More precisely, the combustible fraction of the actual waste (hereafter referred to as “dry waste, DW”) is defined by solving four equations (Eq. 13). The first two equations correspond to the weighted sum of the masses and the LHVs of the reference species, and the last two equations are concerned with the empirical ratios between the lignocellulosic fractions (CE, HE, LI).

\[
\begin{equation}
\begin{cases}
X_{CE} + X_{HE} + X_{LI} + X_{PE} = 1, \\
X_{CE}H_{CE} + X_{HE}H_{HE} + X_{LI}H_{LI} + X_{PE}H_{PE} = H_{DW}, \\
X_{CE} - aX_{HE} = 0, \\
X_{CE} + X_{HE} - bX_{LI} = 0,
\end{cases}
\end{equation}
\]

(13)

where H is calculated approximately as [28]:

\[
H_{i} = h_{i}^{0} - \left(\frac{X_{C,i}}{M_{C}} M_{CO_{2}} h_{CO_{2}}^{0} + \frac{X_{H,i}}{M_{H}} M_{H_{2}O} h_{H_{2}O}^{0}\right).
\]

(14)

The two empirical coefficients, \(a, b\) are assumed based on the empirical data on woody biomass but are also used to tune the atomic mass balances of carbon and hydrogen. Generally, the weighted sum of C and H of the reference species must stay within the range of those of the dry waste (\(\pm 10\%\)) (Eq. 15).

\[
\begin{equation}
\begin{cases}
44.45X_{CE} + 45.46X_{HE} + 61.85X_{LI} + 85.63X_{PE} = X_{C,mix}, \\
0.9X_{C,DW} < X_{C,mix} < 1.1X_{C,DW}, \\
6.22X_{CE} + 6.10X_{HE} + 5.19X_{LI} + 14.37X_{PE} = X_{H,mix}, \\
0.9X_{H,DW} < X_{H,mix} < 1.1X_{H,DW}.
\end{cases}
\end{equation}
\]

(15)

The devolatilization heat is defined as:

\[
\Delta H_{devol} = \sum_{i=0}^{4} X_{i} \left( \sum_{j} v_{j} h_{products} - h_{i} \right) + \left( \sum_{i=0}^{4} X_{i} h_{i} - h_{DW} \right),
\]

(16)

\[
h = h^{0} + \int_{T_{ref}}^{T_{devol}} C_{p} dT,
\]

(17)

where the first term on the right-hand side denotes the heat of the devolatilization reactions (Eq. 10a - f); the second term is for the difference in specific enthalpy between the mixture of reference components and the dry waste.

2.3. Relation between the gas flow and the packing of the bed

The resistance to the gas flow is generally modelled by introducing source terms to the momentum equations of the gas phase. However, there are no theoretical models that can accurately describe the relation between the gas flow and a complex geometrical configuration, such as the dense packing of

## Page 9

MSW components on the grate [2,29]. Due to this lack, previous studies [7–9] have adopted Ergun’s equation to model the pressure drop in packed beds, assuming a bed of spherical particles. Because this assumption often leads to an overestimation of the flow permeability [2], a few modifications are made to the momentum source term as follows:

\[
\overline{S_m} = -\left(A \frac{(1 - \epsilon)^2}{\epsilon^3} \mu \overline{u} + B \frac{(1 - \epsilon)}{\epsilon^3} \rho |u| \overline{u}\right).
\]  

(17)

The empirical coefficient \(A\) in the first term (i.e., viscous resistance) is modified based on the gas permeability values reported in two experimental studies on MSW landfills [30,31]. The coefficient \(B\) in the second term (i.e., inertial resistance) is estimated so that the simulated pressure drop values are within the same range as the measurements in the actual WtE plant. In this equation, the porosity \(\epsilon\), i.e., the interconnected void inside the bed (\(\epsilon = 1 - \phi\)), is modelled by two mechanisms. Firstly, the instantaneous change of porosity due to mass loss is approximated by equation 2, using the pseudo “particle density” (\(\rho_{si}\)). Secondly, the porosity change due to bed compaction and collapse is simulated by the mass movement approach as described in Section 2.4.

A modified \(k - \epsilon\) turbulence model [32] is selected for modelling turbulent flow within the porous waste bed. In comparison to the general \(k - \epsilon\) model, two extra production terms are added:

\[
S_k = 39 \epsilon^2 (1 - \epsilon)^{5/2} \frac{1}{d_{p,eq}} u^3, \\
S_\epsilon = 411 C_2 \epsilon^{5/2} (1 - \epsilon)^4 \frac{1}{d_{p,eq}^2} u^4,
\]  

(18)

where the equivalent spherical diameter (\(d_{p,eq}\)) is computed from the bed specific surface area (\(S_a\)) [11], considering that it is practically impossible to determine the size of irregularly-shaped MSW particles:

\[
d_{p,eq} = \frac{6(1 - \epsilon)}{\psi S_a}.
\]

2.4. Treatment of the particle movement

In this study, particle movement in the vertical and horizontal directions is modelled separately. The former is referred to as bed compaction, and the latter is considered equated with the grate travelling speed. Bed compaction is attributed to two mechanisms: the continuous shrinkage due to mass loss and the sudden change of the bed structure caused by the local porosity growth and the grate bar’s movement. Both mechanisms are modelled based on the mass movement approach similar to those

## Page 10

developed by Hermansson et al. [20] and Gómez et al. [21]. In principle, this approach mimics the exchange of solid mass between neighboring cells under the conditions defined by the bed compaction mechanisms. A detailed description of this approach can be found in Hoang et al. [22,24].

The mass movement approach can also model the horizontal movement, but the computational cost is high, and the simulation is unstable [24]. Therefore, the walking column method [29] is adopted, simplifying a moving bed model to a fixed bed model. Since the horizontal gradients of temperature and species concentration are relatively small [8], a moving bed can be presented as temporal sequences of a fixed bed segment. As illustrated in Figure 1, the transient changes of one segment over a time step \(\Delta t\) can be translated into corresponding changes over a distance \(\Delta x\). Although this method can reproduce the evolution of the waste bed on grates, it is less accurate in predicting the local temperature and composition of the released volatiles [24]. A note of caution is due here since this limitation might lead to a systematic error when performing the data exchange between the waste bed and the freeboard models.

2.5. Heat and mass transfer

The particle-to-gas convective heat transfer coefficient is defined as [33]:

\[
Nu_{lam} = \frac{0.664(Re/\epsilon)^{\frac{1}{2}}(Pr)^{\frac{1}{3}}}{0.037(Re/\epsilon)^{0.8}Pr},
\]

\[
Nu_{tur} = \frac{1 + 2.443(Re/\epsilon)^{-0.1}(Pr^{\frac{2}{3}} - 1)}{Nu_p = 2 + \sqrt{Nu_{lam}^2 + Nu_{tur}^2}},
\]

\[
Nu_b = (1 + 1.5(1 - \epsilon))Nu_p,
\]

\[
h_c = \frac{Nu_b \cdot k_g}{d_{p,eq}}.
\]

The interphase convective mass transfer coefficient is determined based on the analogous Sherwood number, which is similarly estimated in terms of the Reynolds and the Schmidt numbers:

\[
h_m = \frac{Sh_b D_i}{d_{p,eq}}.
\]

Radiation between particles can be modelled by detailed radiative heat transfer equations, for example, two-flux or four-flux radiation models [7,16]. However, this approach requires the absorption coefficient of the waste particles, which is not properly defined in the literature. The alternative approach, which is simple and has a low computational cost, is to simulate the radiative heat transfer

## Page 11

similar to the conductive heat transfer. In this manner, both conductive and radiative heat transfer are taken into account by using effective thermal conductivity \((k_{eff})\):

\[
k_{eff} = k_s + k_{sm} + k_{rad},
\]
\[
k_{sm} = \rho_b C_{ps} D_s,
\]
\[
k_{rad} = \frac{4 \epsilon}{(1 - \epsilon)} \epsilon_p \frac{T_s^3}{d_{p,eq}}.
\]

The first term \(k_s\) is the mass-weighted thermal conductivity of the solid phase. The second term accounts for the enhanced effect of particle movements on heat transfer [7]. The last term is the equivalent thermal conductivity contributed by radiation [34].

3. Validation effort

Measurements of operational parameters inside MSW grate furnaces are difficult because of technical limitations and safety concerns, especially within the waste bed [2]. Therefore, it is currently impossible to comprehensively validate waste bed models. In practice, results from the CFD freeboard model, which is coupled with the bed model, are compared with gas measurements in the freeboard, which are more common to obtain.

In this study, a specific MSW grate incinerator located in Europe was simulated. The incinerator has a normal thermal load of 33 MWth. The grate has a projected horizontal length of 9.4 m and a width of 5.7 m, with an inclination angle of 21 deg. The grate is divided into five zones, of which the grate speed and primary airflow are individually controlled.

The simulated domain consists of the grate and the first boiler pass above (see Figure 2). In order to reduce the computational cost, the waste bed on the grate was represented as two-dimensional and simulated by the model described in Section 2. The first boiler pass was simulated by a 3D CFD freeboard model, which was coupled with the waste bed model as described in Section 4.2. Two simulation cases were performed, corresponding to two operating modes of the plant (see Table 4). In case 1, the MSW has a lower LHV than in case 2; hence, the primary airflow rate is higher, and the residence time in zones 1 – 3 is longer.

The geometry of the first boiler pass and the locations of the measurement ports are depicted in Figure 2. Four thermocouples were used to measure the gas temperature above the primary air zones 3 and 4 (Z3, Z4). It should be noted that a systematic error of more than 100 deg can be expected on these

## Page 12

measurements, mainly due to radiation errors. A more accurate temperature measurement, AGAM (acoustic gas temperature measuring system), was located at the height of 11.54 m. The gas composition (H₂O and O₂ volume fractions) was not measured at the outlet of the first pass but at the end of the boiler before entering the flue gas cleaning system. Some chemical reactions inside the boiler pass, such as corrosion-related reactions in the fly ash [35], might cause small changes in gas composition. Nevertheless, the gas composition at the two locations is considered somewhat similar.

Figure 2: Mid-cut view of the first pass with the measuring locations

Table 4: Operating conditions and waste composition of two simulation cases

| Parameters                  | Unit  | Simulation cases |
|-----------------------------|-------|------------------|
| Waste feed rate             | ton/hr| 17.675           | 12.802         |
| LHV                         | kJ/kg| 6760            | 9150           |
| Composition                |       |                  |                  |
| Moisture                    | wt%  | 42.22           | 36.90          |
| Inert                       | wt%  | 20.07           | 15.30          |
| C                           | wt%  | 19.93           | 24.15          |
| H                           | wt%  | 2.73            | 3.81           |
| O                           | wt%  | 12.85           | 18.64          |
| Others                      | wt%  | 1.59            | 1.20           |
| Residence time (zones 1-3 vs zones 4-5) | %    | 50 – 50         | 34 – 66        |
| Primary airflow              | Nm³/hr| 38101           | 34480         |
| Primary air temperature      | K     | 467             | 447            |
| Secondary airflow           | Nm³/hr| 7220            | 10301         |
| Secondary air temperature    | K     | 306             | 308            |

## Page 13

### 4. The modelling procedure

#### 4.1. The 2D waste bed model

Figure 3 depicts the computational domain of a 2D waste bed segment and the boundary conditions. The domain is discretized into quadrilateral cells with a grid size of 2.5 mm. Initially, the whole domain is filled with fresh waste and air at atmospheric conditions. Primary air is introduced at the bottom of the bed, and volatiles leave the domain via the outlet at the top. Both the left and the right sides of the domain are subject to symmetry conditions, assuming zero normal gradients of all variables at the symmetry plane. At the start, cells adjacent to the outlet are marked as the bed top surface, where the heat exchange between the waste bed and the freeboard is accounted for. During the transient simulation, the bed top surface is updated according to the bed porosity.

In this model, a pressure-based solver is employed to solve the transport equations of the gas and solid phases. The finite-volume technique is used for the discretization of the transport equations. A second-order upwind scheme is selected for the convective and diffusion terms, and the gradients are computed using the least-squares cell-based method. The PRESTO! discretization scheme is used for the pressure term, and pressure-velocity coupling is achieved using the SIMPLE algorithm. For temporal discretization, a first-order implicit scheme is used. Simulations are performed using two Xeon Gold 6140 CPUs @2.3 GHz, 18 cores each. The simulation begins with a steady-state simulation in which continuity and turbulent equations are enabled. The converged fluid flow is then set as the initial condition for the transient calculation. The grid size and the time step size are chosen to achieve an optimal trade-off between computational cost and stability and accuracy of the simulations.

#### 4.2. Coupling procedure between the 2D waste bed and the 3D freeboard models

The interaction between the waste combustion on the grate and the gas combustion in the freeboard is dynamic. The radiative heat flux in the freeboard, which depends strongly on volatiles released from the waste bed, helps ignite and sustain the solid combustion processes. The coupling procedure between the waste bed and freeboard models requires two considerations. Firstly, the waste bed model is two-dimensional, and the freeboard model is three-dimensional; to this end, it is assumed that the data over the grate width is constant. Secondly, the waste bed model is conducted transiently while the freeboard model is a steady-state simulation; thus, the exchange of information is performed on the basis of one

## Page 14

transport cycle (i.e., equal to the residence time of waste on the grate). As shown in Figure 4, the coupling procedure is carried out until the simulated radiation temperature changes less than 5% between two consecutive iterations.

Figure 4: Coupling procedure between the waste bed and the freeboard models

The steady-state freeboard CFD simulation is also conducted on the ANSYS Fluent platform. The computational domain (Figure 2) is discretized to 785323 unstructured cells. The model considers heat transfer from the boiler walls to the water-steam in the pipes behind. The SST k-omega model is used for turbulent modelling, and the discrete ordinates model is employed to solve the radiative heat transfer. The gas combustion is modelled using the FR/ED model with the eddy dissipation constants A=0.6 and B=0.5 [36]. Simulations are carried out using four Xeon Gold 6140 CPUs @2.3 GHz, 18 cores each.

5. Results and Discussion

5.1. Numerical uncertainty

The root means square (RMS) and percentage errors (RMSP) were used to quantify the numerical uncertainty associated with the spatial and temporal discretization. Simulation of Case 1 (Table 4) was performed three times: on the coarse mesh (45600 cells) with two time step sizes (0.2 s and 0.1 s) and on the finer mesh (114000 cells) with a time step of 0.2 s. Three variables were compared: bed height, bed surface temperature, and overbed gas temperature.

RMS errors between the coarse and fine meshes were 0.004 m (0.61%) for the bed height, and 11.5 deg (0.87%) and 42.4 deg (4.41%) for the solid and gas temperatures, respectively. RMS errors between the

## Page 15

two time step sizes were 0.002 m (0.36%) for the bed height, and 4.7 deg (0.35%) and 42.7 deg (3.63%) for the solid and gas temperatures, respectively. Figure 5 shows a detailed comparison of the three simulations. It can be seen that all three simulations produced almost identical bed height profiles. The surface solid temperature was also predicted similarly except for one specific location where the char burn-out occurs (x/L = 0.6). The highest error was recorded for the overbed gas temperature during the main combustion process (x/L = 0.2 – 0.6). Reducing the mesh size (fine mesh) helped reduce the gas temperature fluctuation.

![Figure 5: Simulation results using coarse (114000 cells) and fine meshes (45600 cells) at two time step sizes (0.2 and 0.1 s)](image)

Notwithstanding the numerical errors caused by the spatial and temporal discretization, the coarse mesh with a time step of 0.2 s was chosen to limit the computational cost. Reducing the time step or the mesh size, as indicated above, generally doubles the computing time. Besides, the error introduced by discretization in the waste bed model has a marginal effect on the freeboard simulation. Moreover, the results from the coarse mesh simulations satisfy the purpose of this study, which is to assess the trends of key variables during the incineration of MSW in grate-firing systems.

5.2. Comparison between simulation results and industrial measurements

Table 5 compares the simulation results with measurements at two operating conditions of the studied plant (Table 4). Measured data were logged on an hourly basis and averaged over 24 hours. There is a variation on these measured data, explained by the inhomogeneity of incoming waste and the error of on-site measurements. Generally, the simulated results show similar trends to the measurements. In both cases, the model slightly underestimates the H₂O and O₂ volume fractions and the temperature at 11.54 m height. These differences can be explained by several factors. Firstly, the composition of the incoming waste, as shown in Table 4, was an approximation based on the daily-averaged LHV and the amount of ash removed monthly. Secondly, as discussed in [24], the walking column method tends to

## Page 16

amplify local fluctuations of gas-phase temperature and composition as it neglects the non-zero horizontal gradients in a moving bed. As a result, it introduces a source of uncertainty when exchanging data between the 2D waste bed and 3D freeboard models. Thirdly, as mentioned in Section 3, \(H_2O\) and \(O_2\) volume fractions were measured at the outlet of the boiler, while the simulated results are weighted-average data at the outlet of the first pass. Nevertheless, the model results are acceptable, given the large variations in operation and the high complexity of industrial-scale grate systems.

Table 5: Comparison between simulation results and measurements

| Case 1: Low LHV | Case 2: High LHV |
|----------------|----------------|
| Simulation results | Measurement | Simulation results | Measurement |
| T (above z4), K | 905.6 | 947.4 ± 26.3 | 980.6 | 952.7 ± 44.7 |
| T (above z5), K | 797.7 | 819.2 ± 21.7 | 856.1 | 838.0 ± 38.0 |
| T (z = 11.54 m), K | 1198.0 | 1314.7 ± 55.6 | 1119.2 | 1268.2 ± 48.3 |
| H2O vol% @outlet | 22.52 | 23.55 ± 1.74 | 19.02 | 22.21 ± 1.69 |
| O2 vol% @outlet | 4.45 | 5.39 ± 0.08 | 5.00 | 5.69 ± 0.29 |

5.3. Simulation results of case 1

Figure 6 illustrates the main results of the simulation of MSW incineration according to the grate operating conditions and waste composition in case 1 (Table 4). As shown in Figure 6b, the bed surface temperature (\(T_s\)) rises quickly after the waste is conveyed onto the grate, owing to the radiative heat flux from the freeboard. As a result, the moisture evaporation process starts immediately and is followed shortly by the devolatilization process (Figure 6d). In zone 1 (grate relative distance \(x/L = 0 - 0.2\)), the drying is dominant (Figure 6d), and the \(H_2O\) concentration is high, i.e., 15 vol% (Figure 6c). In contrast to the solid bed surface temperature (\(T_s\)), the overbed gas temperature increases relatively slowly (\(T_g\), Figure 6b). A note of caution is due here since the slow increase of the gas temperature in zone 1 is attributed to a low heat transfer between the solid and gas phases. This relies on an important yet realistic assumption that waste particles are relatively large (i.e., a few centimeters), and hence, they have a low surface area per unit volume.

At the beginning of the second zone (\(x/L = 0.2\)), the waste is ignited when the surface temperature attains 1200 K. As shown in Figure 6d, char combustion begins, and the drying and devolatilization rates increase sharply, releasing water vapor and carbon oxides (Figure 6c). As the whole thermal degradation process accelerates, the bed height decreases steadily (Figure 6a). At \(x/L = 0.6\), when the devolatilization process completes (Figure 6d), char burn-out peaks, resulting in high gas and solid

## Page 17

361 temperatures (Figure 6b) and a final sudden decrease of bed height (Figure 6a). Following the char 362 burn-out, ash is cooled along the rest of the grate (0.6 < x/L < 1.0). Generally, these results are in line 363 with the common know-how in the field of waste combustion on moving grates [7,18,37].

364 Figure 6: Results from the waste bed model for case 1 (low LHV, see Table 4) 365 (a) bed height (m), (b) temperature (K), (c) gas composition (wt. %), (d) decomposition rates (kg/m²s) 366

367 Figure 7a shows the solid temperature distribution along the bed height, as the moving bed is 368 represented by a cascade of fixed bed segments at increasing flow times. When the waste enters the 369 furnace, the bed surface is immediately exposed to the radiation from the freeboard. Heat propagates 370 downwards in the bed after being consumed for the drying and devolatilization processes. The high- 371 temperature zone, called the reaction zone, consists of two layers. In the high-temperature top layer (Tₛ 372 > 1000 K), char combustion takes place, while in the lower temperature layer (Tₛ > 600 K), 373 devolatilization takes place. Along the grate, the reaction thickness increases gradually until the reaction 374 front reaches the bottom and no more reaction occurs. 375 The trend of the solid fraction (φ = 1 - ε) is shown in Figure 7b. There are two distinct zones with a 376 low solid fraction (SF = 0.3 - 0.5): the main reaction zone advancing from the top of the bed and another 377 drying zone advancing from the bottom. The ongoing decomposition processes in these zones open up 378 closed pores and increase the local porosity but do not affect the local bed structure as long as the 379 porosity does not exceed the pre-defined threshold. When the decomposition completes (usually near 380 the bed surface), it is assumed that ash particles with smaller sizes are formed. These fine ash particles

## Page 18

do not accumulate on the bed surface but move to the bottom of the bed to form a lower porosity zone (i.e., high solid fraction zone). This tendency was also reported in a previous study using the DPM approach [18]. It is important to bear in mind that these results depend largely on the assumptions made for the mass movement approach. The main concern here is the lack of validation, as it is impossible to measure the local porosity of MSW packed beds, and it is also challenging to measure the bed height inside an industrial furnace. Furthermore, the mass movement approach does not offer a direct relationship between the grate design, primary airflow, and porosity. Notwithstanding these limitations, the proposed approach offers a solution to simulate both the continuous bed shrinkage and the bed collapse in porous medium models.

Figure 7: Detailed profiles of the fixed bed segment at different positions on the moving grate (a) solid temperature (K), (b) solid faction (m\(^3\) solid / m\(^3\) total)

Figure 8 shows the contours of gas temperature and composition in the vertical mid-plane of the first boiler pass above the grate. In Figure 8a, there is a high-temperature zone of 1200 – 1400 K above primary air zone 2 and at the beginning of zone 4, consistent with the temperature profile of the released volatiles above the waste bed (Figure 6b). The combustibles remaining from overbed combustion are further oxidized at the furnace “throat” in the freeboard, where the secondary air is injected. Due to the high degree of mixing at the throat (Figure 8b), the gas temperature rises to a peak of 1500 K (Figure 8a).

Figure 8c, d, e demonstrate the volume percentages of H\(_2\)O, CO, and O\(_2\), respectively. The high concentration of H\(_2\)O at the grate entrance is attributed to the pre-drying process before the waste enters the furnace. Corresponding to the drying rates (Figure 6d), the concentration of H\(_2\)O is the highest in zone 2, followed by zone 1. This trend agrees well with the results from Wissing et al. [18]. The contours

## Page 19

of CO and \(O_2\) concentrations are somewhat related, suggesting the trend in combustion reactions. It was inferred from the devolatilization rates (Figure 6d) that the release rate of volatiles is low in zone 1; hence enough \(O_2\) is present in the supplied primary air to fully oxidize the released CO to \(CO_2\). In zone 2, because of the higher devolatilization rate, almost all \(O_2\) reacts and the combustion is incomplete, hence the presence of CO. At the end of zone 3, \(O_2\) is entirely consumed by the char, resulting in a high CO concentration. As expected, the remaining CO is oxidized further at the secondary air injection.

![Figure 8: Distributions of (a) gas temperature (K), (b) velocity vector (m/s), (c) \(H_2O\) (vol %), (d) CO (vol%) and (e) \(O_2\) (vol%) at the center plane, as simulated by the freeboard model](image)

5.4. Control of the primary air flow, grate speed based on input heating values

In practice, the primary airflow and grate speed are controlled based on the LHV of the incoming waste to ensure smooth and stable operation of the incinerator. Cases 1 & 2 are examples of this practice in an industrial context. For the combustion of a waste stream with a low LHV (case 1), the primary air flow rate increases by 8% in zone 1 and 12% in zones 2&3. Because the time needed for drying and devolatilization is expected to be longer, the grate speed is adjusted to extend the residence time in zones 1 – 3. In other words, for case 1, the waste spends 50% of its total residence time in zones 1 – 3, while in case 2, this is only 34%.

Figure 9 presents the results of the waste bed model according to the grate operating conditions and waste composition in case 2 (high LHV, Table 4). Interestingly, the waste bed displays a similar behavior compared to case 1. As can be seen from Figure 6d and Figure 9d, both cases demonstrate that the ignition of waste takes place at the beginning of zone 2 (x/L = 0.2), the drying process finishes at

## Page 20

the middle of zone 3 (x/L = 0.5), and the devolatilization process halts at the end of zone 3 (x/L = 0.6). Because the waste for case 2 has higher volatiles and fixed carbon content, the devolatilization rate is generally higher, and the char conversion process is extended to the end of zone 4 (x/L = 0.8). In case 2 (Figure 9a), both the initial and the final bed height are lower because the waste feed rate and the inert content are lower. As Figure 9b shows, case 2 records a generally higher bed surface temperature than case 1 (Figure 6b), i.e. about 1300 K compared to 1200 K in zone 3. The overbed gas temperature is higher at the beginning of zone 2 but lower in zones 2 – 4, likely because oxygen is mainly consumed by solid combustion. The drop in gas temperature at x/L = 0.6 could be attributed to the bed collapse as modelled by the mass movement approach. Altogether, these results provide evidence that the primary airflow can be controlled in combination with the grate speed to secure stable operation of WtE plants with fluctuating waste composition.

Figure 9: Results from the waste bed model for case 2 (high LHV, see Table 4) (a) bed height (m), (b) temperature (K), (c) gas composition (%), (d) decomposition rates (kg/m\(^2\)s)

5.5. Effects of inert and moisture content

A sensitivity analysis was conducted to study the effects of inert and moisture content on the combustion process, as these two characteristics can be quite different for MSW collected in Europe and Southeast Asia. With the same LHV, MSW collected in Southeast Asia is often higher in moisture but lower in inert content than European MSW [38,39]. The model parameters are identical to case 1, except that the moisture content is increased to 50%, and the inert content is decreased to 12%.

## Page 21

Figure 10 shows the main results from the waste bed model for the sensitivity case. It can be seen from Figure 10b-d that the ignition of waste occurs at later stage, i.e. \(x/L = 0.3\), compared to \(x/L = 0.2\) in case 1 (Figure 6b). This result may be explained by the fact that more heat is needed for drying, and it takes more time to heat up the bed surface to the ignition temperature. As a result, the devolatilization rate (Figure 10d) is generally lower than in case 1 (Figure 6d). Finally, the whole combustion process is extended to the end of zone 4.

Figure 10: Results from the waste bed model for the sensitivity case (moisture content 50%, inert content 12%, LHV 6760 kJ/kg) (a) bed height (m), (b) temperature (K), (c) gas composition (%), (d) decomposition rates (kg/m²s)

6. Conclusion

A comprehensive CFD-based model has been proposed to simulate waste incineration in real WtE plants. The model, which is based on the porous medium approach, addresses several challenges in simulating the combustion of MSW on grates. First off, a waste characterization method is described, in which the estimated LHV and the elementary analysis of the incoming waste are used to approximate its composition in terms of four reference components (CE, HE, LI, and PE). This procedure allows a realistic simulation of the waste devolatilization process and the composition of the released volatiles. Next, the model considers the effects of the bed packing on the flow field, including the flow resistance and turbulence production terms. Finally, the mass movement approach is used to simulate particle movement in the vertical direction. In order to reduce the computational cost, the horizontal particle

## Page 22

velocity is simplified to be the grate travelling speed, and hence, the moving bed is modelled as a sequence of fixed bed segments.

The 2D bed model has been coupled with a 3D freeboard model to simulate an industrial MSW incinerator under two operating conditions. The simulation results show similar trends of gas temperature and composition to the industrial measurements. The comparison is good, considering the numerical uncertainty and the error of on-site measurements. A further investigation has shown that the system exhibits the same combustion quality under the two operating conditions despite the difference in waste composition. This consistent performance is achieved by controlling the primary airflow and grate speed based on the input heating value. In addition, a sensitivity analysis of two waste streams, which have the same LHV but different moisture and ash content, has been carried out. The results show that the higher moisture content leads to an ignition delay and increases the whole combustion time.

The authors are well aware of the model’s limitations. The model employs the porous medium approach in which the local properties of the waste bed are averages of the surrounding particles. This approach tends to overlook the local dynamics of the bed, which can be observed in real installations. While this study did not focus on these local phenomena, the proposed approach allows for further investigation in this field. For example, the local state of the waste bed can be more realistically modelled by introducing a variation in porosity and particle diameter.

An additional source of uncertainty is related to the reduced devolatilization mechanism and the walking column approach. These choices are motivated by the trade-off between computational cost and model accuracy, which is important in industrial applications. However, the model can be adapted to handle a more detailed devolatilization mechanism with a higher number of solid species. Furthermore, the mass movement approach can be employed to simulate the different primary air zones or even the whole moving bed, eventually allowing the full coupling between the waste bed and the freeboard. Finally, for further development of the model, experimental or industrial-scale data need to be available to improve the mass movement algorithm. There is also a need for a more accurate model on the relation between the gas flow and reacting packed beds.

## Page 23

Nevertheless, it should be noted that this study is concerned with a very complex industrial application. We have attempted to bring scientific knowledge in the field of solid combustion to solve real-world problems. Indeed, the model can be directly applied to diagnose, design, and optimize industrial waste incinerators. It can also be used to study the formation and transport of chemical species linked to \(\text{NO}_x\) emission, deposit formation and corrosion in \(\text{WtE}\) plants. While we cannot validate the model in every aspect, we consider our work one of the best attempts to deal with \(\text{MSW}\) incineration modelling.

**Funding:** This work was supported by Vlaanderen Agenschap Innoveren & Ondernemen (VLAIO) and Keppel Seghers Belgium NV under the Baekeland-mandate scheme (Grant No. HBC.2018.0185).

## Page 24

Nomenclature

a, b, A, B Empirical coefficients
C_w Moisture concentration (kmol/m³)
C_p Specific heat capacity (J/kgK)
d_{p,eq} Equivalent spherical particle diameter (m)
D_l Dispersion coefficient of the gas species i (m²/s)
D_s Particle mixing coefficient due to random movements of particles in the bed (m²/s)
f_M Factor to overcome potential numerical instability (-)
h Specific enthalpy (J/kg)
H Lower heating value (J/kg)
h_o Specific enthalpy at reference temperature (J/kg)
h_c Convective heat transfer coefficient (W/m²K)
h_m Convective mass transfer coefficient (m/s)
k_{eff} Effective thermal conductivity (W/mK)
k General rate constant
k Thermal conductivity (W/mK)
k_{sm} Equivalent thermal conductivity by mixing (W/mK)
k_{rad} Equivalent thermal conductivity by radiation (W/mK)
k_{global} Effective rate constant of char burning (m/s)
M_C Molecular weight of char (kg/kmol)
Nu Nusselt number (-)
Pr Prandtl number (-)
R Rate expression
R Universal gas constant (J/kmolK)
Re Reynolds number (-)
S_0^{conv} Solid-gas convective heat transfer (W/m³)
S_0^{he} Heat of heterogeneous reactions (W/m³)
S_0^{rad} Thermal radiation from the freeboard (W/m³)
S_0^{loss} Enthalpy loss due to the loss of solid mass (W/m³)
S_m Momentum source term (kg/m²s²)
S_a Specific surface area (1/m)
S_k Extra source term for turbulent kinetic energy (kg/ms³)
S_e Extra source term for turbulent dissipation rate (kg/ms⁴)
S_h Sherwood number (-)
t Time instant (s)
T_g Gas temperature (K)
T_{ref} Reference temperature (K)
T_s Solid temperature (K)
T_{vap} Evaporation temperature (K)
T_{co} Freeboard temperature (K)
u_g Grate travelling speed (m/s)
u Velocity (m/s)
X Mass fraction (-)
x/L Grate relative distance (-)
Y Mass fraction (-)

Greek letters

ΔH_M Latent heat of vaporization (J/kg)
ε Porosity (-)
ε_p Particle emissivity (-)
ρ The mass per unit cell or density (kg/m³)
ρ_s Pseudo "particle density" (kg/m³)
σ Stefan-Boltzmann constant (W/m²K⁴)
μ Dynamic viscosity (Pa s)
ν Stoichiometric ratio (-)

## Page 25

Subscripts

a, b, x, y, C₂ Empirical constants  
b Backward reaction  
b Solid bed  
C, C_fixed Char  
CE Cellulose  
DW Dry waste (sum of CE, HE, LI, PE)  
devol. Devolatilization  
f Forward reaction  
g Gas phase  
HE Hemicellulose  
l Liquid  
lam Laminar  
LI Lignin  
M Moisture  
PE Polyethylene  
s Solid phase  
TARL Liquid tar  
tur Turbulent

## Page 26

References

[1] Kaza S, Yao L, Bhada-Tata P, Van Woerden F. What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050. Washington: Urban Development; 2018.

[2] Hoang QN, Vanierschot M, Blondeau J, Croymans T, Pittoors R, Van Caneghem J. Review of numerical studies on thermal treatment of municipal solid waste in packed bed combustion. Fuel Commun 2021;7:100013. doi:10.1016/j.jfuelco.2021.100013.

[3] Neuwahl F, Cusano G, Gómez Benavides J, Holbrook S, Roudier S. Best Available Techniques (BAT) Reference Document for Waste Incineration. Luxembourg: European Commission; 2019. doi:10.2760/761437.

[4] Van Caneghem J, Van Acker K, De Greef J, Wauters G, Vandecasteele C. Waste-to-energy is compatible and complementary with recycling in the circular economy. Clean Technol Environ Policy 2019;21:925–39. doi:10.1007/s10098-019-01686-0.

[5] Beckmann M, Scholz R. Simplified Mathematical Model of the Combustion in Stoker Systems. 3rd Eur Conf Ind Furn Boil (INFUB), Lisbon, Port 1995:61–70.

[6] Netzer C, Li T, Lovás T. Surrogate Reaction Mechanism for Waste Incineration and Pollutant Formation. Energy & Fuels 2021;35:7030–49. doi:10.1021/acs.energyfuels.0c03485.

[7] Yang YB, Goh YR, Zakaria R, Nasserzadeh V, Swithenbank J. Mathematical modelling of MSW incineration on a travelling bed. Waste Manag 2002;22:369–80. doi:10.1016/S0956-053X(02)00019-3.

[8] Gu TB, Yin CG, Ma WC, Chen GY. Municipal solid waste incineration in a packed bed: A comprehensive modeling study with experimental validation. Appl Energy 2019;247:127–39. doi:10.1016/j.apenergy.2019.04.014.

[9] Ismail TM, Abd El-Salam M, El-Kady MA, El-Haggar SM. Three dimensional model of transport and chemical late phenomena on a MSW incinerator. Int J Therm Sci 2014;77:139–57. doi:10.1016/j.ijthermalsci.2013.10.019.

[10] Xia Z, Shan P, Chen C, Du H, Huang J, Bai L. A two-fluid model simulation of an industrial moving grate waste incinerator. Waste Manag 2020;104:183–91. doi:10.1016/j.wasman.2020.01.016.

[11] Duffy NTM, Eaton JA. Investigation of factors affecting channelling in fixed-bed solid fuel combustion using CFD. Combust Flame 2013;160:2204–20. doi:10.1016/j.combustflame.2013.04.015.

[12] Simsek E, Brosch B, Wirtz S, Scherer V, Krull F. Numerical simulation of grate firing systems using a coupled CFD/discrete element method (DEM). Powder Technol 2009;193:266–73. doi:10.1016/j.powtec.2009.03.011.

[13] Kuwagi K, Takami T, Bin Alias A, Rong DG, Takeda H, Yanase S, et al. Development of DEM-CFD Simulation of Combustion Flow in Incinerator with the Representative Particle Model. J Chem Eng Japan 2016;49:425–34. doi:10.1252/jcej.15we099.

[14] Ryu C, Shin D, Choi S. Combined Simulation of Combustion and Gas Flow in a Grate-Type Incinerator. J Air Waste Manage Assoc 2002;52:189–97. doi:10.1080/10473289.2002.10470769.

[15] Ryu C, Shin D, Choi S. Effect of fuel layer mixing in waste bed combustion. Adv Environ Res 2001;5:259–67. doi:10.1016/S1093-0191(00)00060-5.

[16] Shin D, Choi S. The combustion of simulated waste particles in a fixed bed. Combust Flame 2000;121:167–80. doi:10.1016/S0010-2180(99)00124-8.

## Page 27

[17] Lai ACH, Law AWK. Numerical modeling of municipal waste bed incineration. Int J Numer Methods Heat Fluid Flow 2019;29:504–22. doi:10.1108/Hff-04-2018-0165.

[18] Wissing F, Wirtz S, Scherer V. Simulating municipal solid waste incineration with a DEM/CFD method - Influences of waste properties, grate and furnace design. Fuel 2017;206:638–56. doi:10.1016/j.fuel.2017.06.037.

[19] Netzer C, Li T, Seidel L, Mauß F, Løvås T. Stochastic reactor-based fuel bed model for grate furnaces. Energy and Fuels 2020;34:16599–612. doi:10.1021/acs.energyfuels.0c02868.

[20] Hermansson S, Thunman H. CFD modelling of bed shrinkage and channelling in fixed-bed combustion. Combust Flame 2011;158:988–99. doi:10.1016/j.combustflame.2011.01.022.

[21] Gómez MA, Porteiro J, Patiño D, Míguez JL. CFD modelling of thermal conversion and packed bed compaction in biomass combustion. Fuel 2014;117:716–32. doi:10.1016/j.fuel.2013.08.078.

[22] Hoang QN, Vanierschot M, Croymans T, Pittoors R, Caneghem J Van. CFD-based Simulation of the Combustion of Low-Rank Solid Fuels in Packed Beds. Proc. Eur. Combust. Meet. 2021, Online Version: 2021.

[23] Matzing H, Gehrmann HJ, Seifert H, Stapf D. Modelling grate combustion of biomass and low rank fuels with CFD application. Waste Manag 2018;78:686–97. doi:10.1016/j.wasman.2018.05.008.

[24] Hoang QN, Caneghem J Van, Croymans T, Pittoors R, Vanierschot M. Simulation of moving grate waste incinerators using the continuous porous medium approach: a comparison between the conventional fixed bed method and a new feeding method. 13th Eur. Conf. Ind. Furn. Boil., 2022 (Submitted and approved).

[25] ANSYS Fluent Theory Guide 17.0. 2016.

[26] Collazo J, Porteiro J, Patiño D, Granada E. Numerical modeling of the combustion of densified wood under fixed-bed conditions. Fuel 2012;93:149–59. doi:10.1016/j.fuel.2011.09.044.

[27] Younan Y, van Goethem MWM, Stefanidis GD. A particle scale model for municipal solid waste and refuse-derived fuels pyrolysis. Comput Chem Eng 2016;86:148–59. doi:10.1016/j.compchemeng.2015.12.019.

[28] Thunman H, Niklasson F, Johnsson F, Leckner B. Composition of Volatile Gases and Thermochemical Properties of Wood for Modeling of Fixed or Fluidized Beds. Energy & Fuels 2001;15:1488–97. doi:10.1021/ef010097q.

[29] Jurena T, Hajek J. Mathematical Modelling of Grate Combustion: Bed and Freeboard Coupling Issues. Chem Eng Trans 2013;35:985–90. doi:10.3303/CET1335164.

[30] Stoltz G, Gourc JP, Oxarango L. Liquid and gas permeabilities of unsaturated municipal solid waste under compression. J Contam Hydrol 2010;118:27–42. doi:10.1016/j.jconhyd.2010.07.008.

[31] Zeng G, Liu L, Xue Q, Wan Y, Ma J, Zhao Y. Experimental study of the porosity and permeability of municipal solid waste. Environ Prog Sustain Energy 2017;36:1694–9. doi:10.1002/ep.12632.

[32] Nakayama A, Kuwahara F. A macroscopic turbulence model for flow in a porous medium. J Fluids Eng Trans ASME 1999;121:427–33. doi:10.1115/1.2822227.

[33] Achenbach E. Heat and flow characteristics of packed beds. Exp Therm Fluid Sci 1995;10:17–27. doi:10.1016/0894-1777(94)00077-L.

[34] Bryden KM, Ragland KW, Rutland CJ. Modeling thermally thick pyrolysis of wood. Biomass

## Page 28

and Bioenergy 2002;22:41–53. doi:10.1016/S0961-9534(01)00060-5.

[35] Verbinnen B, De Greef J, Van Caneghem J. Theory and practice of corrosion related to ashes and deposits in a WtE boiler. Waste Manag 2018;73:307–12. doi:10.1016/j.wasman.2017.11.031.

[36] Yin C, Rosendahl L, Clausen S, Hvid SL. Characterizing and modeling of an 88 MW grate-fired boiler burning wheat straw: Experience and lessons. Energy 2012;41:473–82. doi:10.1016/j.energy.2012.02.050.

[37] Ryu C, Yang YB, Nasserzadeh V, Swithenbank J. Thermal reaction modeling of a large municipal solid waste incinerator. Combust Sci Technol 2004;176:1891–907. doi:10.1080/00102200490504526.

[38] Chang Y-M, Liu C-C, Hung C-Y, Hu A, Chen S-S. Change in MSW characteristics under recent management strategies in Taiwan. Waste Manag 2008;28:2443–55. doi:10.1016/j.wasman.2007.10.014.

[39] Vervaet M, Raes W, Smeets K, De Boeck A, De Baere P, Braekevelt A, et al. Huishoudelijk afval en gelijkaardig bedrijfsafval 2017 - Opvolging van de indicatoren in het uitvoeringsplan. 2017.

