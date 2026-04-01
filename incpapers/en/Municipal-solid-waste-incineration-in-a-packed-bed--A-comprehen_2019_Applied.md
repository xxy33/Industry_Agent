## Page 1

Municipal solid waste incineration in a packed bed: A comprehensive modeling study with experimental validation

Tianbao Gu\textsuperscript{a,b}, Chungen Yin\textsuperscript{a,∗}, Wenchao Ma\textsuperscript{b}, Guanyi Chen\textsuperscript{b,c}

\textsuperscript{a} Department of Energy Technology, Aalborg University, DK-9220 Aalborg East, Denmark
\textsuperscript{b} School of Environmental Science and Engineering, Tianjin University, Tianjin 300072, China
\textsuperscript{c} School of Science, Tibet University, Lhasa 850012, Tibet Autonomous Region, China

H I G H L I G T S

- A comprehensive model for MSW incineration in a packed bed developed and validated.
- In-bed combustion mechanism depends on feedstock property and primary air flowrate.
- Large MSW particles tend to delay ignition but promote burnout of the fuel bed.
- Low operation pressures can remarkably delay the burnout of the packed fuel bed.
- Methods to transfer the model to travelling grates and accommodate real MSW given.

A R T I C L E I N F O

Keywords:
Municipal solid waste
Incineration
Packed bed
Modeling
Ignition
Burnout

A B S T R A C T

Grate-firing technology is one of the commonly used technologies for municipal solid waste incineration, which recovers energy and largely reduces the volume of the solid wastes for landfilling. In grate-fired incinerators, the solid wastes are packed in the fuel bed on the grate, where the major heterogeneous conversion takes place. A proper modeling of the fuel conversion process in the bed not only benefits an in-depth understanding of the in-bed incineration but also facilitates the freeboard simulation. In this paper, a comprehensive model is developed to simulate solid wastes incineration in a packed bed, which advances the state-of-the-art with corrected boundary conditions, homogeneous reactions, and calculation method for pyrolysis products. The model is first validated by a simplified analytical problem. Then, the model is validated in detail by a dedicated experimental study in literature, in which the pyrolysis and gas combustion front and the subsequent char oxidation front both propagate from the bed surface to the grate due to the abundant oxygen availability in the fuel bed. The model also outperforms a latest modeling study in literature for reproducing the same experimental study. Finally, a model-based parametric study is conducted to investigate the effects of solid waste particle sizes and solid waste incineration in high-altitude areas. This paper also clearly explains the methods to transfer the packed-bed model to travelling grates and to accommodate the different waste fractions in real municipal solid waste, in order to make the model applicable to travelling grate-firing of real municipal solid wastes.

1. Introduction

Global municipal solid waste (MSW) generation is 1.3 billion tons in 2010 and is projected to reach 2.2 and 4.2 billion tons by 2025 and 2050, respectively [1]. Global MSW management methods vary from waste disposal options such as landfilling and incineration for energy, to waste diversion options such as material recovery and recycling (aiming to reduce the quantity of disposed wastes), and reuse and reduction (to reduce solid waste quantity at generation points) [2]. Among the solid waste disposal options, MSW incineration, which can reduce solid volume by up to 90%, effectively recover energy, avoid CH\textsubscript{4} release and mitigate soil and water contamination, gains a lot of attention worldwide, in particular in developing countries such as China and India [3]. By 2015, more than 255 million tons of MSW are incinerated annually in about 1180 MSW incineration plants with power generation around the world [4]. In China, about 80 million tons of MSW are combusted in 220 MSW incinerators in 2015, corresponding to 32.7% of the country's total MSW disposal in this year [5].

## Page 2

In most of the MSW incinerators, grate-firing or fluidized bed technology is used [6], in which a dense fuel bed is located at the bottom of the incinerators. A proper understanding and modeling of MSW combustion in the incinerators plays a critical role in improving the overall performance of a MSW-to-energy plant [7,8]. For fluidized bed incinerators, the multiphase flow approach has been commonly used in commercial or open source computational fluid dynamics (CFD) codes, due to the fluidization of the fuel in the incinerator [9]. However, the standard multiphase flow approach can be hardly used for the packed fuel bed in grate-fired furnaces. Therefore, the further explanations are focused on grate-firing incinerators.

Based on the movement patterns of grates, grate-firing systems can be classified as stationary sloping grates, travelling grates, vibrating grates and reciprocating grates. All the grate-firing systems have been successfully applied for municipal solid waste incineration, among which travel grates represent the industrial standard. For the different grate-firing systems, the overall modeling strategy are similar. For instance, the prevailing modeling methodology for solid waste incineration in a grate boiler involves two parts: modeling of solid waste incineration in the fuel bed on the grate and simulation of reacting dilute two-phase flow in the freeboard, as illustrated in Fig. 1 [10]. The two processes are strongly coupled by the combustibles leaving the fuel bed into the freeboard and the radiative heat flux emitted by the flame and furnace walls onto the fuel bed. The coupled modeling method needs to iteratively switch between the in-bed fuel conversion modeling and the freeboard CFD simulation, until there is no substantial change in either the combustibles leaving the fuel bed or the radiative heat flux incident onto the fuel bed. In such an overall methodology, simulation of the freeboard combustion can be readily handled by the standard multiphase flow approach as implemented in most of commercial and open source CFD codes, whereas modeling of solid waste incineration in the fuel bed is the bottleneck problem.

This study is focused on developing and validating a model for solid waste incineration in a fixed bed, which can be readily transferred to a traveling bed because of their great similarity in the incineration characteristics. In both beds, solid wastes are packed on the grate, primary air enters from beneath the fuel bed through the grate, and the fuel is ignited by the radiative heat flux from the freeboard and burned

## Page 3

out on the grate [11]. For the one-dimensional transient model developed for solid waste incineration in a fixed bed, the time (t) elapsed since ignition in the fixed bed can be mapped to the horizontal distance (x) away from the start point (x₀) on the travelling grate in an industrial grate incinerator [10,12], by \(x = x_0 + ut\) as illustrated in Fig. 1. Here \(u\) denotes the travelling speed of the grate. Such an approximation may be acceptable because of the relatively small horizontal gradients in temperatures and species concentrations in industrial travelling grate incinerators. There have been some models in literature for solid fuel conversion in a packed bed, which can be classified in three groups – empirical models, discrete element models, and continuum models.

The empirical models divide the fuel bed into several zones (e.g., drying, devolatilization, char burning, inert heating) along the grate, for each of which a fixed conversion rate is assigned based on experience or experimental data. Then, the overall heat, mass and momentum balances are solved for each zone to yield the temperature, species and velocity profiles at the top of the fuel bed. This model facilitates the freeboard CFD simulation by providing the inlet conditions from the fuel bed [13], but does not contribute to an improved understanding of solid fuel conversion within the fuel bed or optimization of the primary air supply [14].

The discrete element model, also called Euler-Lagrange model, treats the fuel particles as a discrete phase. The mass, momentum, energy and species transport equations of the gas phase are numerically solved in the Eulerian framework, and the motion and conversion (e.g., drying, devolatilization and char oxidation) of fuel particles are solved in the Lagrangian framework, both of which are coupled to each other. The discrete element model developed for waste wood combustion in a fixed bed shows a good agreement between the model predictions and measurement results [15]. A discrete element model is also developed for MSW incineration on a grate, based on which a parametric study is performed to investigate the effects of waste composition, waste particle size distribution, and irradiative heat flux onto the MSW bed on waste bed conversion [16]. Wiese et al. present a DEM-CFD coupled model for fuel conversion in a pellet stove, in which the fuel particles are approximated as objects defined by triangulated surfaces for reduction of computational cost and the results reveal the details of the unsteady release of water vapor, pyrolysis gases and combustion products [17]. Compared to other models, the discrete element model is able to describe the particle motion, but it is computationally expensive especially applying in large-scale beds with non-uniform solid fuels.

The continuum model, also called the Euler-Euler model, considers the fuel bed as a porous medium with continuous solid and gas phase. The model numerically solves the mass, momentum, energy and species transport equations for both solid and gas phases, in which different conversion sub-processes such as drying, devolatilization, volatile combustion and char consumption are taken into account and the corresponding kinetic rate equations and sub-models are used [18,19]. The model can reasonably predict the transient fuel conversion behavior in the bed and the profiles of temperature, species and velocity at the top of the fuel bed, which can be used as the inlet boundary conditions for the freeboard simulation. The continuum model can be developed based on the porous zone model available in commercial CFD in combination with user-defined functions for some source terms and so on. This is a good option particularly when the incinerator freeboard CFD is performed [20]. However, it is less likely to investigate the details of the fuel bed conversion separately [21]. A separate model for the fuel bed is very important not only for optimizing the grate system itself (e.g., moving pattern, primary air distribution) tailored for various feedstocks but also for providing the necessary interaction with the freeboard simulation. Alternatively, the continuum model can be developed as a stand-alone model, making it possible to investigate solid fuel bed conversion in much more details and refine or extend the model for any specific purpose. Among the stand-alone continuum models for MSW incineration in a packed bed, the FLIC developed at the Sheffield University Waste Incineration Centre [18,19] gains most concerns. This model can reliably simulate the in-bed MSW incineration and predict the profiles of velocity, pressure, temperature and species for both solid and gas phases. It has been coupled with the freeboard CFD simulations [22]. However, there has been no update with FLIC for

## Page 4

years. More recently, Ismail et al. develop a bed model for MSW combustion in a packed bed with validation by FLIC prediction results and experimental data in literature [23], which is further refined by more complicated source term of momentum equation, effective heat conductivity sub-model and \(\text{NO}_x\) formation and reduction mechanisms [12,24]. Zhou et al. also develop a bed model for grate-fired boiler burning biomass, in which the volatile matter is lumped into one artificial species \(\text{CH}_3\text{O}_y\), and the products from pyrolysis are determined by the stoichiometric balance and endothermic nature of the reaction [25].

Although the previous models are able to describe MSW conversion process in the bed, they can still be improved in various aspects for a better accuracy and generalizability. Here are some examples. First, the zero-gradient boundary conditions as used in the existing models for gaseous concentrations and temperature at the top surface of the fuel bed, i.e., \(\frac{\partial u}{\partial x}\bigg|_s = 0\), \(\frac{\partial v}{\partial x}\bigg|_s = 0\) and \(\frac{\partial T}{\partial x}\bigg|_s = 0\), need to be refined due to the substantial heat and mass transfer between the packed bed and the freeboard. Second, only three gas-phase reactions are taken into account in the existing models, i.e., \(\text{CO}\), \(\text{H}_2\) and \(\text{C}_m\text{H}_n\text{O}_l\) (the lumped hydrocarbons) with \(\text{O}_2\). In MSW incineration, other homogeneous reactions may also be important and need to be considered, such as \(\text{CH}_4 + \text{H}_2\text{O}\) and \(\text{CO} + \text{H}_2\text{O}\), due to the high moisture content in MSW. The models can also be extended to accommodate the description of minor species which are important for MSW incineration such as N and S. Third, the gas group products of MSW pyrolysis can be greatly improved to assure its consistence with the feedstock properties such as the proximate and ultimate analysis data. This is very important due to the great diversities in MSW properties. Finally, the FLIC model has been put on suspension for updates for years, and the recent efforts do not solve the above issues yet. All these spur the interest of developing a new model for MSW incineration in a packed bed.

In this study, a new continuum model of improved accuracy and generalizability, termed BASIC (Bulk Accumulated Solids Incineration Code), is developed for MSW incineration in a packed bed. The new model properly addresses the above-mentioned defects in the existing models and therefore better describes MSW incineration in a packed bed. This model can be reliably transferred to travelling grates as explained above. This model can also be extended to accommodate different components in real MSW, e.g., wood and plastics, which have different combustion behavior. In such a case, the physical properties of the feedstock are calculated as the weighted sum of the corresponding components. When incineration starts, the kinetic data of each component are used in the calculation of the individual reaction rates and the relevant sources in the transport equations of energy, momentum and mass fractions of various species to update the local velocity, pressure, temperature and composition.

In this paper, the detailed model is presented first, which is followed by various efforts on the model validation. After that, a model-based parametric study is performed for the effects of both particle size of the feedstock and operation pressure of the packed bed, before concluding remarks are made finally.

2. Modeling of municipal solid waste incineration in a packed bed

Fig. 2(a) shows the schematic of a packed bed reactor for MSW incineration. Subject to the external heat flux incident from the freeboard onto the surface of the bed and primary air flow entering the bed from beneath the grate (flowrate \(Q_{PA}\) and temperature \(T_{PA}\)), the whole MSW bed, which is initially under the room temperature and atmospheric pressure and has an initial height of \(H_{in}\) and porosity of \(\phi_0\), undergoes a series of conversion sub-processes. In principle, the incineration of a packed bed of MSW is similar to combustion of a single fuel particle, including sub-processes such as drying, devolatilization and combustion of the volatiles, and char reactions, as shown in Fig. 2(b).

The combustion behaviors of a packed fuel bed are comprehensively reviewed and discussed in [9]. The generally accepted combustion mechanism is as follows. Upon the external heat flux incident onto the surface of the fuel bed, drying and ignition starts from the surface of the bed. After ignition, the heat generated in the reaction front (and the external heat flux incident onto the bed surface) is transported downwards against the direction of the primary air flow, which dries and devolatilizes the raw fuel further in the bed and allows the reaction front to propagate downwards. Due to the opposite directions of the heat flow and the air flow, the heat is not transferred downwards far away from the position where it is released. As a result, the reaction front is limited in a narrow layer. Behind the reaction front, a char layer is formed, which may be partly burned depending on the primary air flow rate (or the availability of oxygen after gas phase combustion). When the reaction front reaches the grate, a secondary reaction front (i.e., char burnout front) propagates upwards towards the bed surface,

## Page 5

which burns out the char layer previously formed. Such a general combustion mechanism may not be always observed in a packed bed, since the combustion behavior greatly depends on fuel properties (e.g., the content of volatiles and char) and operation conditions (in particular the primary air flowrate). For instance, if sufficient primary air is provided from beneath the grate, one may observe the various reaction fronts propagating always downwards, burning out the volatiles released from pyrolysis and the formed char layer almost simultaneously. In this case, a secondary char burnout front propagating upwards may not be observed. If the primary air flowrate increases further, an extinction by convection could also occur. In a real MSW incinerator, MSW combustion in the fuel bed is most likely under sub-stoichiometric conditions and the general combustion mechanism may prevail.

2.1. Main assumptions used in the model

The assumptions commonly used in modeling of combustion of a packed fuel bed are also employed in this work. (1) The fuel bed is assumed to be a porous medium. The void fraction is a constant and the shrinking of solid is accounted for by a volume changing model [26]. (2) A local thermal equilibrium is assumed, i.e., the same temperature for different phases at the same position in the packed bed [27]. As a result, only one lumped energy transport equation is numerically solved for all the phases. (3) The MSW may move slightly downwards during the incineration process. However, the downward moving velocity of the solids is neglected in the model, which simplifies the solid phase transport equations [28]. (4) In totally, 11 gas species are included in the model: \(N_2, O_2, CO, CO_2, CH_4, H_2, NH_3, NO, H_2S, SO_2\) and \(H_2O\). The gas mixture is treated as an ideal gas [29].

2.2. Reactions considered in the model

All the key reactions, occurring in the four sub-processes as depicted in Section 2.1, are properly considered in this model. Fig. 3 gives an overview of the reaction schemes used, in which 11 gas species are considered. Here, only the key differences from the relevant state-of-the-art are elaborated in detail.

The first is about the pyrolysis scheme. In literature, the two-step scheme (i.e., feedstock into light gas, tar and char as the first step and tar cracking into light gas and char as the second step) is often used in modeling of biomass and/or waste combustion. Partly because in practice the detailed kinetic data for the 2-step pyrolysis scheme are not readily attainable for MSW and partly because the 2-step scheme cannot secure the correct volatiles and char yields in comparison to the given proximate analysis data, the one-step pyrolysis scheme is used in this model. For the one-step scheme, the devolatilization kinetic data can be easily obtained from a traditional TGA analysis. Here it is assumed that the pyrolysis kinetic data derived from TGA analysis of tiny particles are applicable to large particles as long as the particle materials are the same. Moreover, a good agreement in the yields of volatiles and char can be secured between the model prediction and the proximate analysis.

The second is about how to properly represent the volatiles by a mixture of real gas species in order to fulfill the element and heating value conservation. In this model, N- and S-related species and pollutant formation are also taken into account. In biomass/waste combustion modeling, volatiles from pyrolysis are often lumped into an artificial species, \(C_4H_9O_2N_4S_v\), in which (x, y, z, u, v) can be properly determined from the given proximate and ultimate analysis data. After that, the formation enthalpy of the lumped species can be correctly determined from the heating value of the fuel. In this model, a mixture of real gas species is used to better represent the volatiles by enforcing the element and heating value conservation, based on [30]. The procedure is described as follows.

\[
\begin{align*}
\text{Volatiles} & \quad (C_xH_yO_zN_uS_v) \equiv \gamma_1H_2 + \gamma_2CH_4 + \gamma_3CO + \gamma_4CO_2 + uNH_3 \\
& \quad + vH_2S \tag{1}
\end{align*}
\]

in which,

\[\begin{align*}
\gamma_2 + \gamma_3 + \gamma_4 &= x \\
2\gamma_1 + 4\gamma_2 + 3u + 2v &= y \\
\gamma_3 + 2\gamma_4 &= z \\
\gamma_1 \Delta H_{CH_4} + \gamma_2 \Delta H_{H_2} + \gamma_3 \Delta H_{CO} + \gamma_4 \Delta H_{CO_2} + u \Delta H_{NH_3} + v \Delta H_{H_2S} \\
&= LHV_{vol} \tag{2}
\end{align*}
\]

The coefficients, \(\gamma_i\), can be readily evaluated from the following matrix.

\[\begin{bmatrix}
0 & 1 & 1 & 1 \\
2 & 4 & 0 & 0 \\
0 & 0 & 1 & 2 \\
\Delta H_{H_2} & \Delta H_{CH_4} & \Delta H_{CO} & \Delta H_{CO_2}
\end{bmatrix}
\begin{bmatrix}
\gamma_1 \\
\gamma_2 \\
\gamma_3 \\
\gamma_4
\end{bmatrix}
=
\begin{bmatrix}
x \\
y - 2u - 2v \\
z \\
LHV_{vol} - u \Delta H_{NH_3} + v \Delta H_{H_2S}
\end{bmatrix}
\tag{3}\]

For the minor N- and S-related species, \(NH_3\) is the dominant \(NO_x\) precursor during pyrolysis of wastes [31], and \(H_2S\) is assumed as the only sulfur-containing species during pyrolysis. As a result, \(NH_3\) and \(H_2S\) are both included in the volatile gas mixture.

The third is about char oxidation. A temperature-dependent char oxidation scheme is considered in this model. As shown in Section 10 in Fig. 3, the split ratio between the two products \(CO\) and \(CO_2\) is dependent on the reaction temperature, \(CO/CO_2 = 2500 \exp(-6240/T)\), if the temperature is in the range of 730–1170 K. For temperatures out of this range, the split ratio of \(CO/CO_2\) can be computed using either 730 K or 1170 K [32]. Here, it has to be mentioned that char gasification reactions (\(C + CO_2 \rightarrow CO\) and \(C + H_2O \rightarrow CO + H_2\)) are also expected to play some roles in the fuel bed conversion due to the local sub-stoichiometric conditions and needs to be included in a generic model. In this paper, the char gasification reactions are not considered due to the very low char content in the feedstock.

For all the reactions shown in Fig. 3, the rate expressions and kinetic

\[\begin{align*}
H_2 + 0.5O_2 & \xrightarrow{r_1} H_2O \\
CH_4 + 1.5O_2 & \xrightarrow{r_4} 2H_2O + CO \\
CH_4 + H_2O & \xrightarrow{r_5} 3H_2 + CO \\
CO + 0.5O_2 & \xrightarrow{r_6} CO_2 \\
CO + H_2O & \xrightarrow{r_7} CO_2 + H_2 \\
NH_3 + 1.5O_2 & \xrightarrow{r_8} NO + H_2O + 0.5H_2 \\
H_2S + 1.5O_2 & \xrightarrow{r_9} SO_2 + H_2O \\
C + \alpha O_2 & \xrightarrow{r_{10}} 2(1-\alpha)CO + (2\alpha-1)CO_2
\end{align*}\]

Fig. 3. Reactions considered in the model.

## Page 6

data are summarized in Table 1. For the gas phase reactions, R3-R9, the reaction rates are determined by the mixing rates and the chemical kinetic rates,  

\[r = \min \{r_{kinetic}, r_{mix}\} \quad (4)\]  

in which the chemical kinetic rates \(r_{kinetic,i}\) are given in Table 1 and the mixing rate in the porous medium \(r_{mix}\) is calculated by Ergun equation as follows:  

\[r_{mix} = C_{mix}\rho_g\left\{150\frac{D_g(1 - \phi)^{2/3}}{d_p^2\phi} + 1.75\frac{u(1 - \phi)^{1/3}}{d_p\phi}\right\} \times \min \left\{\frac{C_1}{S_1}, \frac{C_2}{S_2}\right\} \quad (5)\]  

where \(C_{mix}\) is an empirical constant of 0.5, \(D_g\) is the mixture gas diffusivity, \(C\) is the mass fraction of the reactants, \(S\) is the corresponding stoichiometric coefficient in the reaction, and the subscript 1 and 2 denote the different reactants in the reaction.  

Drying of the raw MSW proceeds at a rate of \(r_1\) (cf. Table 1), in which the MSW solid surface moisture concentration \(C_{w,s}\) is determined by the surface pressure \(P_{w,s}\).  

\[C_{w,s} = \frac{P_{w,s}}{1000RT} \quad (6)\]  

\[P_{w,s} = \exp \left(20.386 - \frac{5132}{T}\right) \times 133.322 \quad (7)\]  

For the char oxidation (R10), the reaction rate is controlled by both chemical kinetics and diffusion [33]. The rate expression, oxygen diffusion rate \(k_d\) and char specific area \(S_{a,char}\) are given in Table 1.  

### 2.3. Governing equations, boundary and initial conditions  

The transport equations for the gas and solid phases in the packed bed, Eqs. (8)-(13), are summarized in Table 2, which describe the transport and combustion phenomena in the porous bed [34]. The physical properties used in the model are summarized in Table 3, among which the radiation within the bed is taken into account via the effective thermal conductivity [29].  

As heterogeneous reactions of drying, pyrolysis and char oxidation proceed, the solid MSW particles are expected to shrink. As a result, the bed height will decrease. The shrinking model of each control volume is represented as follows [26]:  

\[\frac{V}{V_0} = 1 - x_M(1 - \alpha_M) - x_V(1 - \alpha_V) - x_C(1 - \alpha_C) \quad (14)\]  

where the shrinking factor of drying, devolatilization, and char oxidation, \(\alpha_M, \alpha_V\) and \(\alpha_C\), has a value of 0 or 1, depending on the corresponding reaction occurring or not [35].  

In this model, the bulk density is updated for all solid components. When the bulk density is updated at each time during the conversion process, the local control volumes or cells are not updated in their sizes. After the solution is converged at each time step, the change in local solid bulk density is converted into the change in the sizes of the corresponding cells via the above shrinking model to assure the local mass conservation. The changes in volume of all the cells sum up to the change in volume of the fuel bed, which is then used to evaluate the bed height at the current time step. In such a way, the moving mesh is avoided.  

In order to numerically solve the governing equations for the temporal and spatial evolution of the key variables in the packed bed during MSW incineration, boundary conditions and initial conditions are also needed. They are summarized in Table 4.  

For the heat and mass transfer boundary conditions, the heat and mass transfer coefficients, \(h_T\) and \(h_M\), are calculated from the Nusselt number and Sherwood number, respectively, using the following correlations valid for porous medium formed by near-spherical particles [12].  

\[Nu \equiv \frac{h_T \cdot d_p}{k_f} = 2 + 1.1Pr^{0.33}Re^{0.6} \quad (15)\]  

\[Sh \equiv \frac{h_M \cdot d_p}{D_g} = 2 + 1.1Sc^{0.33}Re^{0.6} \quad (16)\]  

The gas properties used in Eqs. (15) and (16), e.g., heat conductivity, diffusion coefficient, specific heat, density, dynamic viscosity, Prandtl number and Schmidt number, are all evaluated at a reference temperature and gas species mass fraction [30],  

\[T_{ref} = T_s + \frac{1}{3} (T_{\infty} - T_s), \quad \text{and} \quad Y_{j,ref} = Y_{j,s} + \frac{1}{3} (Y_{j,\infty} - Y_{j,s}) \quad (17)\]  

in which the subscripts, s and \(\infty\), represent the values at the surface of the packed bed and the ambient flow over the surface, respectively.  

Table 1 Reactions, rate expressions and kinetic data, where \(k_i = A_i T^{b_i} \exp \left(-\frac{E_i}{RT}\right)\) (i = 2, ..., 10).   

<table>No.Rate expressionA (s-1)bE (J/kmol)ΔH (kJ/kg)Source1r1 = {A3h3(Cw,s-Cw,g) if T &amp;lt; 373K<br>r1 = {Qcr<br>Hep if T &amp;gt; 373K<br>where Qcr = A3 [hT(T-Tep) + εσ(T4-Tep)]----2.26 × 106[19]2r2 = -βv<br>r2 = -βv<br>r3 = -βv<br>r3 = -βv<br>r4 = -βv<br>r4 = -βv<br>r5 = -βv<br>r5 = -βv<br>r6 = -βv<br>r6 = -βv<br>r7 = -βv<br>r7 = -βv<br>r8 = -βv<br>r8 = -βv<br>r9 = -βv<br>r9 = -βv<br>r10 = -βv<br>r10 = -βv<br>r11 = -βv<br>r11 = -βv<br>r12 = -βv<br>r12 = -βv<br>r13 = -βv<br>r13 = -βv<br>r14 = -βv<br>r14 = -βv<br>r15 = -βv<br>r15 = -βv<br>r16 = -βv<br>r16 = -βv<br>r17 = -βv<br>r17 = -βv<br>r18 = -βv<br>r18 = -βv<br>r19 = -βv<br>r19 = -βv<br>r20 = -βv<br>r20 = -βv<br>r21 = -βv<br>r21 = -βv<br>r22 = -βv<br>r22 = -βv<br>r23 = -βv<br>r23 = -βv<br>r24 = -βv<br>r24 = -βv<br>r25 = -βv<br>r25 = -βv<br>r26 = -βv<br>r26 = -βv<br>r27 = -βv<br>r27 = -βv<br>r28 = -βv<br>r28 = -βv<br>r29 = -βv<br>r29 = -βv<br>r30 = -βv<br>r30 = -βv<br>r31 = -βv<br>r31 = -βv<br>r32 = -βv<br>r32 = -βv<br>r33 = -βv<br>r33 = -βv<br>r34 = -βv<br>r34 = -βv<br>r35 = -βv<br>r35 = -βv<br>r36 = -βv<br>r36 = -βv<br>r37 = -βv<br>r37 = -βv<br>r38 = -βv<br>r38 = -βv<br>r39 = -βv<br>r39 = -βv<br>r40 = -βv<br>r40 = -βv<br>r41 = -βv<br>r41 = -βv<br>r42 = -βv<br>r42 = -βv<br>r43 = -βv<br>r43 = -βv<br>r44 = -βv<br>r44 = -βv<br>r45 = -βv<br>r45 = -βv<br>r46 = -βv<br>r46 = -β

## Page 7

Table 2  
Governing equations numerically solved in the model.

| Governing equations | Phase | Expression |
|----------------------|-------|------------|
| Continuity equation   | Gas   | \(\frac{\partial (\rho \rho_g)}{\partial t} + \text{div}(\phi \rho_g u) = S_g\) |
|                      | Solid | \(\frac{\partial \rho_g}{\partial t} = -S_g\) |
| Momentum equation    | Gas   | \(\frac{\partial (\rho \rho_g u)}{\partial t} + \text{div}(\phi \rho_g uu) = -V P - \frac{\mu u}{k} - \beta \rho_g u^2\) |
|                      | Lumped | \(\frac{\partial (\rho \rho_g C_{pg} T + \rho_g C_{pg} T)}{\partial t} + \text{div}(\phi \rho_g u C_{pg} T) = \text{div}(k_{eff} \nabla T) + S_T\) |
|                      | Gas   | \(\frac{\partial (\phi \rho_g Y_{ig})}{\partial t} + \text{div}(\phi \rho_g u Y_{ig}) = \text{div}(D_{ig} V Y_{ig}) + S_{ig}\) |
|                      | Solid | \(\frac{\partial \rho_{ig}}{\partial t} = S_{ig}\) |

in which the source terms are \(S_g = r_1 + r_2 + r_{10}, S_{ig} = r_{ig}, \text{ and } S_T = -\sum_{i=1}^{N_1} h_{s,i} r_{ig} + \sum_{j=1}^{N_j} \Delta H_j\)

Table 3  
Physical properties used in the model.

| Property          | Expression or value | Source |
|-------------------|----------------------|-------|
| Dynamic viscosity (Pa·s) | \(\mu = \frac{\sum Y_{ig} \mu_i \sqrt{M_i}}{\sum Y_{ig} \sqrt{M_i}}, \mu_i = 2.67 \times 10^{-6} \frac{\sqrt{M_i^T}}{\sigma_i^2 \Omega}\) | [43] |
| Permeability       | \(K = \frac{\phi^3 d_p^2}{150(1-\phi)^2}\) | [44] |
| Drag force coefficient | \(\beta = \frac{1.75(1-\phi)}{d_p \phi^3}\) | [44] |
| Heat capacity (kJ/kg·K) | \(C_{ph} = 1.5 + 0.001 \times T\) | [45] |
| Thermal conductivity (W/m·K) | \(C_{pc} = 0.44 + 0.001 T - 7 \times 10^{-8} T^2\) | [45] |
|                  | \(C_{pv} = 4.18\) | [46] |
|                  | \(C_{pg} = \sum C_{pi} Y_{gi}\) | [46] |
|                  | \(k_M = 0.13 + 0.0003 (T - 273)\) | [47] |
|                  | \(k_c = 0.08 - 0.0001 (T - 273)\) | [47] |
|                  | \(k_w = 0.58\) | [42] |
|                  | \(k_{gi} = 8.3127 \times 10^{-2} \frac{\sqrt{M_i^T}}{\sigma_i^2 \Omega} + 1.32 (C_{pi} - 2.5 R/M_i) \mu_i\) | [48] |
|                  | While mixture rule used to calculate \(k_g\) | [41] |
| Diffusion coefficient (m²/s) | \(D_{ij} = \frac{0.001867 t^{1.5}}{p \sigma_i^2 \Omega} \sqrt{\frac{1}{M_i} + \frac{1}{M_j}}, D_{gi} = \frac{\phi}{t} D_{ij} + 0.5 d_p u\) | [36] |
| Specific area (m²/m³) | \(S_u = 6(1-\phi)/d_p\) | [45] |
| Emissivity          | \(S_{a,char} = 1 \times 10^6\) | [27] |
|                  | \(\epsilon = 0.8\) | [18] |

2.4. Numerical method

All the transport equations in Table 2 can be expressed in the following general form.

\[\frac{\partial (\rho \phi)}{\partial t} + \text{div}(\rho u \phi) = \text{div}(\Gamma \nabla \phi) + S_\phi\]

The packed bed is divided into a number of control volumes or cells, on each of which the governing equations (cf. Table 2) are integrated and then discretized into linear algebraic equations using the finite volume method [36]. In this model, the central differencing scheme and the implicit scheme are used for spatial and temporal discretization, respectively. The low gas velocity in the packed bed and the use of fine enough mesh in the model can secure the boundedness of the central differencing scheme. The staggered grid is used and the SIMPLE algorithm is employed for pressure-velocity coupling. The detailed flowchart of the model, programmed in MATLAB, is shown in Fig. 4.

3. Results and discussion

3.1. Model validation by solving the general transport equation under given conditions

Properly solving the general governing equation, Eq. (18) using the finite volume method is a necessary condition for modeling of MSW incineration in a packed bed. Such a subroutine, once validated, can be readily extended for any governing equation. So, this subroutine needs to be validated first. Here a simplified general transport problem is used for such a purpose.

The variable \(\phi\) in a 1D domain (0 ≤ \(x\) ≤ \(L\) where \(L = 1.5 \, m\)) is transported by the general governing equation, Eq. (18), in which the density, velocity and diffusivity, the initial condition and boundary conditions and the piecewise source term are all known as given in Eq. (19).

Table 4  
Boundary and initial conditions.

| Items | Conditions |
|-------|-----------|
| Boundary conditions at the bottom surface of the bed | \(u = u_{in}; P \equiv P_{atm}\) |
| Boundary conditions at the top surface of the bed | \(D_g A \frac{\partial Y_g}{\partial x} = A h_M (Y_{oo} - Y_{gs})\) |
| Initial conditions of the fuel bed | \(k_{eff} A \frac{\partial T}{\partial x} = A h_T (T_{in} - T_s) + A \epsilon \sigma (T_{in}^4 - T_s^4)\) |
|                   | \(u = u_{N-1} \times \rho_{N-1}/\rho_{out}; P \equiv P_{atm}\) |
|                   | \(D_g A \frac{\partial Y_g}{\partial x} = A h_M (Y_{oo} - Y_{gs})\) |
|                   | \(k_{eff} A \frac{\partial T}{\partial x} = A h_T (T_{oo} - T_s) + A \epsilon \sigma (T_{rad}^4 - T_s^4)\) |
|                   | \(u = 0; P \equiv P_{atm}; T = T_{room}; Y_g = Y_{air}; Y_s = Y_{s,in}; \rho_g = \rho_{air}; \rho_s = \rho_{s,in}\) |

## Page 8

Fig. 4. Flowchart of the solving algorithm.

## Page 9

a) Density, velocity, diffusivity: \(\rho = 1.0 \, \text{kg/m}^3\), \(\mathbf{u} = 2 \, \text{m/s}\), \(\Gamma = 0.03 \, \text{kg/(m·s)}\)  
b) Initial condition: \(\phi = 0\) everywhere in the 1D domain at \(t = 0 \, \text{s}\)  
c) Boundary condition: \(\phi = 0\) at \(x = 0\); \(\partial \phi / \partial x = 0\) at \(x = L\)  
d) Source term:  
\[\begin{cases} 
S_{\phi} = -200x + 100 & \text{if } 0 \leq x < 0.6 \\ 
S_{\phi} = 100x - 80 & \text{if } 0.6 \leq x \leq 0.8 \\ 
S_{\phi} = 0 & \text{if } 0.8 < x \leq 1.5 
\end{cases}\]  
(19)

For this problem, the temporal evolution of the profile of \(\phi\) along the 1D domain reaches a steady state after 1.58 s, according to the available analytical solution.

Fig. 5 plots the numerical results of the temporal evolution of the spatial profile of \(\phi\) in the 1D domain, in which the central difference scheme is used for spatial discretization (1000 cells used for the 1D domain) and the implicit scheme is employed for temporal discretization (\(\Delta t = 0.01 \, \text{s}\)). As time elapses, the numerical solution converges to the steady state after 1.58 s, for which the numerical solution coincides perfectly with the analytical steady state solution. This verifies that the all the governing equations in Table 2 are correctly solved numerically by using the finite volume method.

3.2. Model validation by reproducing experimental MSW incineration behavior in a packed bed

A comprehensive test is performed for incineration of MSW (consisting of cardboard and potatoes with a constant weight ratio of 1.85:1) in a packed bed rig. The chamber is 1500 mm in height and 200 mm in inner diameter. 2 kg simulated MSW particles (mean particle size \(d_p\) of 12 mm and proximate and ultimate analysis data in Table 5) are put into the chamber, resulting in a fuel bed height of 480 mm above the grate. The bulk density and void fraction of the fuel bed are 137 kg/m\(^3\) and 0.65, respectively. Primary air of 200 l/min at 15 °C enters the packed fuel bed from beneath the grate. A heating source (i.e., a gas burner) is placed at 750 mm above the grate in the experiment to provide the incident heat flux for initiating the incineration process and maintaining the temperature in the freeboard. In this model, to keep the consistence with the reference model and experiment, the freeboard temperature \(T_{oc}\) and radiative temperature \(T_{rad}\) are both set to 1173 K with the emissivity \(\epsilon = 0.8\) in the calculation of the incident heat flux [18]. The mass of the entire fuel bed, the composition of the gas (\(O_2\), \(CO_2\) and \(CO\)) at the bed centerline 430 mm above the grate, the temperature of the flue gas and the in-bed temperatures at different heights along the bed centerline are measured during the tests. More details about the experiment can be seen in [18]. The BASIC code developed in this paper is used to reproduce the above MSW incineration process, the results also compared with reference prediction [25].

Fig. 6(a) shows the mass loss history of the entire fuel bed during the incineration process in measurement, prediction by this model and the reference model [25], from which a good agreement between the model prediction and the measurement is observed. The model prediction shows a nearly linear decrease in the mass of the fuel bed as a function of time in the range of 200–1300 s due to the steady-state incineration process. Before 200 s, the mass loss is mainly due to the insignificant moisture evaporation and devolatilization, since the fuel bed is not yet ignited because of the relatively low temperatures. In the reference model [25], the solid mass linear decrease appears around the range of 100–1200 s, and did not show the critical point due to the bed ignited.

Fig. 6(b)–(d) compare the model-predicted temporal evolution of in-bed \(O_2\), \(CO_2\) and \(CO\) at 430 mm above the grate against the experimental data. Both predictions show good agreements with the experimental data. However, the prediction produced by this model is more accurate than the reference model [25], especially in the beginning of the bed igniting; the reference model always shows 100 s delay to the experimental data. It needs to be mentioned that there is no experimental data of \(CO\) in the region of 300–1200 s. The sharp decrease in \(O_2\) and sharp increase in \(CO\) and \(CO_2\) at about 240 s indicates that the reaction front propagating from the bed surface reaches 480–430 = 50 mm into the bed after about 240 s. After that, the reaction front propagates further downwards, consuming the local \(O_2\) and yielding an \(O_2\)-deficient gas mixture at the location 430 mm above the grate until the entire bed is burned out at about 1400 s. After the entire bed is incinerated, the bed is flushed by the primary air again and a local gas mixture with 21 vol% \(O_2\) and zero \(CO\) and \(CO_2\) is detected in the predictions of both the models and the experiment.

Fig. 6(e) shows the temperature and gas velocity at the top surface of the packed fuel bed. When the fuel bed is suddenly exposed to the heating source of 1173 K in the freeboard, the surface of the fuel bed is heated up rapidly, which triggers the increasingly intensive evaporation. The endothermic evaporation slows down the rate of increase in the surface temperature. When the bed surface temperature reaches about 900 K, intensive ignition and combustion occurs, which can also be reflected from the onset of the sharp decrease in \(O_2\) and the sharp increase in \(CO_2\) and \(CO\) in Fig. 6(b)–(d). The ignition and combustion results in a rapid increase in the surface temperature again. During the period of MSW incineration, the surface temperature is stabilized at about 1260 K due to the heat generation in the bed and the heat loss to the freeboard. After all the MSW is burned out in the fuel bed, the surface temperature is maintained at about 920 K because of the upward flowing cold primary air (298 K) and the heating source in the freeboard (1173 K). The gas velocity at the bed surface shows the same trend as the local temperature due to the ideal gas law used in the model.

Fig. 6(f) shows the in-bed temperature evolution at 160 mm, 250 mm, 340 mm and 430 mm above the grate, respectively, from which one can clearly see that the reaction front propagates downwards from the bed surface to the grate. Since there is no temperature prediction data in the reference paper [25], only experimental data compared for temperature prediction. It takes about 200 s for the fuel at 50 mm into the bed (i.e., 430 mm above the grate) to ignite and burn, and about 900 s for the fuel at 320 mm into the bed (i.e., 160 mm above the grate) to burn. After the entire fuel bed is burnt out, the in-bed temperature is mainly governed by the cold primary air at the upstream side. The in-bed temperature evolution at the same locations is also monitored during the experiment, which shows the similar trend as the model predictions. However, still some remarkable differences can be observed in Fig. 6(f). After ignition, the measured temperatures at the 4 locations increase first and then decrease again, whereas the model-predicted temperatures reach a plateau due to the heat released by the subsequent char oxidation. This might be explained from different aspects. The model predictions are based on an ideal situation, such as

Fig. 5. Temporal evolution of the spatial profile of \(\phi\) in a 1D domain towards steady state.

## Page 10

Table 5
Proximate and ultimate analysis data of the MSW used in testing and modeling.

| Proximate analysis (wt%) | Ultimate analysis (wt%) |
|--------------------------|-------------------------|
| Moisture Volatiles       | Fixed carbon           |
| Ash LHV (kJ/kg)        | C H O N S         |
| 35.0 53.3 8.4 3.3 9000 28.6 3.3 29.8 0 0 |

uniformly packed fuel bed and uniform porosity in the bed, with a constant-temperature (1173 K) heat source in the freeboard. The measurements reflect a real-world situation, e.g., a gas burner placed at 270 mm above the bed surface with an angle of 45° towards the surface as the heat source in the tests, and channelling formation around the thermocouples due to the interaction between the sinking fuel materials and the fixed thermocouples. The former induces a largely fluctuating freeboard temperature although the average temperature during the major period of MSW incineration is about 1173 K, and the latter may under-measure the local temperatures in the bed.

Fig. 7 shows the bed height and in-bed temperature profile during the incineration period. As mentioned above, the initial MSW bed height is 480 mm and initial bed temperature is 288 K. During the first 200 s, the bed height drops slightly due to the moisture evaporation and a little devolatilization, and the in-bed temperatures are all below the char ignition temperature (ca. 900 K). When temperature increases, significant devolatilization occurs, initiating the intense volatiles combustion and the subsequent char burning. As a result, a steady incineration process prevails in the packed bed during the period of 200–1300 s, in which the bed height decreases at a nearly constant speed and the reaction fronts propagate downwards from the bed surface to the grate. After the MSW is incinerated completely, only ash is left in the bed of 50 mm in height, which is cooled down quickly by the primary air flow.

In short, the new model is well validated by the experimental study of MSW incineration in a packed bed. From the practical point of view, the agreement between the model prediction and the experimental

(a) Mass left in the packed bed

(b) In-bed \( O_2 \) at 430 mm above the grate

(c) In-bed \( CO_2 \) at 430 mm above the grate

(d) In-bed \( CO \) at 430 mm above the grate

(e) Predicted temperature and velocity at the fuel-bed top

(f) Predicted in-bed temperatures at distances above the grate

Fig. 6. MSW incineration behavior in a packed fuel bed of 480 mm in height.

## Page 11

results in Fig. 6 is very good, considering the fact that large variations in the behavior of individual MSW fuel particles (including local packing and local fluctuations) commonly exist in any real packed fuel bed but can hardly be addressed in any model. The new model also outperforms the reference model [25], in terms of agreement with the experimental results, partly due to the correct heat and mass exchange boundary conditions used at the bed top. For the test case, the pyrolysis and gas combustion front, as well as the subsequent char burnout, are both found to propagate downwards from the bed surface to the grate due to the abundant oxygen availability in this fuel bed. It is different from the generally accepted incineration mechanism, in which a second reaction (char burnout) front propagates upwards from the grate and results in a second sharp increase in temperature plots. After the experimental validation, the model can be reliably used for a parametric study below.

## Page 12

3.3. Model-based parametric study

The validated model is used to explore unfamiliar operation conditions, in particular, the effects of MSW particle sizes and operation pressure.

Different from coal or biomass prepared for combustion, MSW fed into real incinerators often have highly non-uniform and also quite large particle sizes. The size of fuel particles can affect the combustion process in a packed bed via different ways, such as heat and mass transfer between gas phase and solid phase, radiation intensity inside the bed, turbulent dispersion of energy and gas species in the porous bed, and moisture evaporation rate. It is reported that larger particles may favor an earlier ignition [37], and the particles of 15 mm attain the maximum ignition rate for particle sizes in the range of 5–25 mm [38]. From modeling point of view, the effect of particle sizes is reflected in the effective thermal conductivity [39], which combines gas and solid conductivity, radiative flux, and turbulence in the airflow.

Fig. 8(a) shows the effect of MSW particle sizes on the effective thermal conductivity and temperature distribution in the packed bed. For the three particle sizes investigated here (15, 20 and 25 mm in diameter), the larger particle size gives rise to a higher effective conductivity, which tends to result in a more uniform temperature profile within the entire fuel bed due to the more effective energy diffusion in the packed bed. The temporal evolution of the mass of the fuel bed for the three different particle sizes is plotted in Fig. 8(b), which shows that large particles delay the ignition but promote the burnout of the packed bed. For the onset of ignition, the heat source is from the incident radiation flux from the freeboard. The higher effective conductivity of the larger particles will more effectively dissipate the incident radiation flux into the fuel bed, which slows down the heating of the bed surface and then delays the ignition of the fuel bed. On the other hand, once the packed bed is ignited, the more effective diffusion of the released heat throughout the packed bed favors an earlier burnout of the bed. This is different from some other combustion technologies, e.g., finer particles always preferred in suspension-firing for a good burnout.

The effect of operation pressure is also investigated in the parametric study for various purposes, e.g., the atmospheric incineration of MSW in Tibet where the normal pressure is only about 0.6 atm [40]. The pressure can also affect the combustion process via different ways, e.g., density of the gas flow and rates of some reactions [41]. Fig. 9(a) and (b) shows the in-bed gas velocity, \( \text{CO}_2 \) molar fraction and relative pressure at 430 mm above the grate under two different operation pressures: 1 atm and 0.5 atm, respectively. In real MSW grate boilers, there are fluctuations in the parameters due to, e.g., channelling flows, non-uniform combustion process and so on [49]. In this model, the small fluctuations are probably induced by the layer-to-layer combustion pattern. When a layer is ignited, the extensive chemical reactions occur, resulting in the peaks in temperature, velocity and gas species. Then with the consumption of solid fuels and \( \text{O}_2 \), they will be reduced to some extent slowly, until the next layer is ignited. Besides the different fluctuations in the evolution of the local pressure and velocity under the different pressures, the most practically useful observation from such a comparison is that a lower operation pressure will delay the burnout of the fuel bed. The bed burnout time is about 1300 s under the pressure of 1 atm and 1900 s under 0.5 atm, corresponding to 46% delay in the bed burnout time.

4. Conclusions

A comprehensive model for municipal solid waste incineration in a packed bed, which is beyond the state-of-the-art by properly addressing various defects, has been successfully developed. The model predictions show a good agreement with the experimental results of solid waste incineration in a packed bed and also outperforms a latest modelling study in literature for reproducing the same experimental study. The in-bed combustion mechanism depends on the feedstock property and primary air flowrate. For the given solid waste and primary air flowrate in the test case, the pyrolysis and gas combustion front and the subsequent char burnout front both propagate downwards from the bed surface to the grate due to the abundant oxygen availability in the bed, which is different from the generally accepted combustion mechanism for packed bed incineration.

The model-based parametric study indicates that large particles tend to delay the ignition but promote the burnout of the packed bed while a low operation pressure can remarkably delay the burnout of the packed bed, which is significant for municipal solid waste incineration technology applied in high-attitude low-pressure regions such as Tibet, China.

The methods for transferring the packed-bed model to travelling grates and for accommodating the different waste fractions in real municipal solid waste are also proposed and discussed, so that the model can be properly integrated in advanced simulation of industrial municipal solid waste incinerators for trouble-shooting and/or design and operation optimization.

Acknowledgement

Tianbao Gu acknowledges China Scholarship Council for the financial support of his study in Aalborg University. The financial support of the work by National Key R&D Program of China (2018YFC1901305) and National Natural Science Foundation of China (51776139) is also acknowledged.

References

[1] Islam KMN. Municipal solid waste to energy generation: An approach for enhancing climate co-benefits in the urban areas of Bangladesh. Renew Sustain Energy Rev 2017;81:2472–86.
[2] Tan ST, Hashim H, Lim JS, Ho WS, Lee CT, Yan J. Energy and emissions benefits of renewable energy derived from municipal solid waste: Analysis of a low carbon scenario in Malaysia. Appl Energy 2014;136:797–804.
[3] Intharathirat R, Salam PA. Valorization of MSW-to-energy in Thailand: Status, challenges and prospects. Waste Biomass Valorization 2016;7:31–57.
[4] Reddy PJ. Energy recovery from municipal solid waste by thermal conversion technologies. London: CRC Press; 2016.
[5] China statistical yearbook. Beijing: China Statistics Press; 2016.
[6] Mao Y, Wang X, Zhao D, Yang J. Comprehensive evaluation of different municipal solid waste (MSW) incineration technologies. Environ Pollut Control 2015;02.
[7] Xu J, Liao Y, Yu Z, Cai Z, Ma X, Dai M, et al. Co-combustion of paper sludge in a 750 t/d waste incinerator and effect of sludge moisture content: A simulation study. Fuel 2018;217:617–25.
[8] Yin C, Yan J. Oxy-fuel combustion of pulverized fuels: Combustion fundamentals and modelling. Appl Energy 2016;162:742–62.
[9] Mikulčić H, von Berg E, Vujanović M, Wang X, Tan H, Duić N. Numerical evaluation of different pulverized coal and solid recovered fuel co-firing modes inside a large-scale cement calciner. Appl Energy 2016;184:1292–305.
[10] Yin C, Rosendahl L, Kær S. Grate-firing of biomass for heat and power production. Prog Energy Combust Sci 2008;34:725–54.
[11] Khodaei H, Al-Abdeli YM, Guzzomi F, Yeoh GH. An overview of processes and considerations in the modelling of fixed-bed biomass combustion. Energy 2015;88:946–72.
[12] Sun R, Ismail TM, Ren X, El-Salam MA. Numerical and experimental studies on effects of moisture content on combustion characteristics of simulated municipal solid wastes in a fixed bed. Waste Manage 2015;39:166–78.
[13] Rajh B, Yin C, Samec N, Hirberšek M, Zadravec M. Advanced modelling and testing of a 13MWh waste wood-fired grate boiler with recycled flue gas. Energy Convers Manage 2016;125:230–41.
[14] Haberle I, Skreiberg Ø, Lazar J, Haugen NEL. Numerical models for thermochemical degradation of thermally thick woody biomass, and their application in domestic wood heating appliances and grate furnaces. Prog Energy Combust Sci 2017;63:204–52.
[15] Mahmoudi AH, Markovic M, Peters B, Brem G. An experimental and numerical study of wood combustion in a fixed bed using Euler-Lagrange approach (XDEM). Fuel 2015;150:573–82.
[16] Wissing F, Wirtz S, Scherer V. Simulating municipal solid waste incineration with a DEM/CFD method – Influences of waste properties, grate and furnace design. Fuel 2017;206:638–56.
[17] Wiese J, Wissing F, Höhner D, Wirtz S, Scherer V, Ley U, et al. DEM/CFD modeling of the fuel conversion in a pellet stove. Fuel Process Technol 2016;152:223–39.
[18] Yang YB, Yamauchi H, Nasserzadeh V, Swithenbank J. Effects of fuel devolatilisation on the combustion of wood chips and incineration of simulated municipal solid wastes in a packed bed. Fuel 2003;82:2205–21.
[19] Yang YB, Goh Y, Zakaria R, Nasserzadeh V, Swithenbank J. Mathematical modelling

## Page 13

of MSW incineration on a travelling bed. Waste Manage 2002;22:369–80.  
[20] Gómez MA, Porteiro J, Patiño D, Míguez JL. CFD modelling of thermal conversion and packed bed compaction in biomass combustion. Fuel 2014;117:716–32.  
[21] Mehrabian R, Shiehnejadhesar A, Scharler R, Obernberger I. Multi-physics modelling of packed bed biomass combustion. Fuel 2014;122:164–78.  
[22] Yu Z, Ma X, Liao Y. Mathematical modeling of combustion in a grate-fired boiler burning straw and effect of operating conditions under air-and oxygen-enrichedatmospheres. Renew Energy 2010;35:895–903.  
[23] Ismail TM, El-Salam MA, El-Kady MA, El-Haggar SM. Three dimensional model of transport and chemical late phenomena on a MSW incinerator. Int J Therm Sci 2014;77:139–57.  
[24] Sun R, Ismail TM, Ren X, El-Salam MA. Influence of simulated MSW sizes on the combustion process in a fixed bed: CFD and experimental approaches. Waste Manage 2016;49:272–86.  
[25] Zhou A, Xu H, Yang W, Tu Y, Xu M, Yu W, et al. Numerical study of biomass grate boiler with coupled time-dependent fuel bed model and computational fluid dynamics based freeboard model. Energy Fuels 2018;32:9493–505.  
[26] Goh Y, Yang YB, Zakaria R, Siddall RG, Nasserzadeh V, Swithenbank J. Development of an incinerator bed model for municipal solid waste incineration. Combust Sci Technol 2001;162:37–58.  
[27] Lu H, Robert W, Peirce G, Ripa B, Baxter LL. Comprehensive study of Biomass particle combustion. Energy Fuels 2008;22:2826–39.  
[28] Lans R, Pedersen LT, Jensen A, Glarborg P, Dam-Johansen K. Modelling and experiments of straw combustion in a grate furnace. Biomass Bioenergy 2000;19:199–208.  
[29] Zhou H, Jensen AD, Glarborg P, Jensen PA, Kavaliauskas A. Numerical modeling of straw combustion in a fixed bed. Fuel 2005;84:389–403.  
[30] Yin C, Kær SK, Rosendahl L, Hvid SL. Co-firing straw with coal in a swirl-stabilized dual-feed burner: Modeling and experimental validation. Bioresour Technol 2010;101:4169–78.  
[31] Weissinger A, Fleckl T, Obernberger I. In situ FT-IR spectroscopic investigations of species from biomass fuels in a laboratory-scale combustor: the release of nitrogenous species. Combust Flame 2004;137:403–17.  
[32] Tu Y, Zhou A, Xu M, Yang W, Siah KB, Subbaiah P. NOx reduction in a 40 t/h biomass fired grate boiler using internal flue gas recirculation technology. Appl Energy 2018;220:962–73.  
[33] Li J, Paul MC, Younger PL, Watson I, Hossain M, Welch S. Characterization of biomass combustion at high temperatures based on an upgraded single particle model. Appl Energy 2015;156:749–55.  
[34] Selim H. Characteristics and chemical kinetics of hydrogen sulfide combustion in thermal Claus reactor PhD Thesis University of Maryland; 2012.  
[35] Versteeg HK, Malalasekera W. An introduction to computational fluid dynamics: The finite volume method. 2nd ed. England: Pearson Education Limited; 2007.  
[36] He W, Lv W, Dickerson JH. Gas diffusion mechanisms and models. Springer International Publishing; 2014.  
[37] Rönnbäck M, Axell M, Gustavsson L, Thunman H, Leckner B. Combustion processes in a biomass fuel bed-Experimental results. Blackwell Science Ltd; 2001.  
[38] Peters B. Thermal conversion of solid fuels. Southampton, UK: WIT Press; 2003.  
[39] Fjellerup J, Henriksen U, Jensen AD, Jensen PA, Glarborg P. Heat transfer in a fixed bed of straw char. Energy Fuels 2003;17:1251–8.  
[40] Song SG, Yang JS, Xu ZQ, Liou JG, Shi RD. Metamorphic evolution of the coesite-bearing ultrahigh-pressure terrane in the North Qaidam, Northern Tibet, NW China. J f Metamorphic Geol 2003;21:631–44.  
[41] Cai J, Zhang L, Yang J, Li Y, Zhao L, Qi F. Experimental and kinetic modeling study of tert-butanol combustion at low pressure. Energy 2012;43:94–102.  
[42] Miltner M, Makaruk A, Harasek M, Friedl A. Computational fluid dynamic simulation of a solid biomass combustor: modelling approaches. Clean Technol Environ Policy 2008;10:165–74.  
[43] Smoot LD, Pratt DT. Pulverized-coal combustion and gasification: Theory and applications for continuous flow processes. New York: Plenum Press; 1979.  
[44] Civan F. Porous media transport phenomena (civan/transport phenomena), Fluid motion in porous media. Wiley; 2011.  
[45] Fernando N, Narayana M. A comprehensive two dimensional computational fluid dynamics model for an updraft biomass gasifier. Renew Energy 2016;99:698–710.  
[46] Perry RH. Perry's chemical engineers' handbook. 7th ed. McGraw-Hill; 1997.  
[47] López R, Fernández C, Martínez O, Sánchez ME. Modelling and kinetics studies of a corn–rape blend combustion in an oxy-fuel atmosphere. Bioresour Technol 2015;183:153–62.  
[48] Yaroshenko TI. Application of the third approximation of the Chapman-Enskog theory to calculating the thermal conductivity of binary mixtures of monatomic gases and estimating the influence of the diffusional thermoeffect. J Eng Phys 1978;35:1407–12.  
[49] Yang YB, Ryu C, Goodfellow J, Sharifi VN, Swithenbank J. Modelling waste combustion in grate furnaces. Process Saf Environ Prot 2004;82:208–22.

