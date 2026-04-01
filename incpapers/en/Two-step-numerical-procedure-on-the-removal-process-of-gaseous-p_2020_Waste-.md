## Page 1

Two-step numerical procedure on the removal process of gaseous potassium chloride generated from waste incineration via the injection of sulfate-based additives

Sangwoo Kim a, Beomjong Kim b, Uendo Lee b, Jungho Hwang a,*

a School of Mechanical Engineering, Yonsei University, Seoul 03722, Republic of Korea
b Thermochemical Energy System R&D Group, Korea Institute of Industrial Technology, Cheonan-si, Chungcheongnam-do 31056, Republic of Korea

ARTICLE INFO

Article history:
Received 18 November 2019
Revised 6 March 2020
Accepted 31 March 2020
Available online 8 April 2020

Keywords:
Municipal solid waste (MSW)
High-temperature corrosion
Alkali chloride
Sulfate additive
Numerical modeling

ABSTRACT

Gaseous potassium chloride (KCl) that constitutes a relatively large portion of the combustion gas of municipal solid waste can condense on the surface of boiler heat exchanger tubes, causing severe corrosion attacks. To reduce the chlorine-induced high-temperature corrosion, sulfate-based additives have been used. In this study, a two-step numerical procedure is proposed to quickly predict the effect of the injection of sulfate-based additives on the removal of gaseous KCl. A computational fluid dynamics (CFD) simulation is first carried out to obtain the temperature distribution. Then, the thermal decomposition of sulfate additives, sulfation of gaseous KCl, and condensation of \(K_2SO_4\) are calculated to predict the species concentration profiles at the temperature conditions given by the CFD simulation. After validation with a laboratory-scale experiment using \((NH_4)_2SO_4\), the procedure is applied to a pilot-scale boiler to examine the effects of \((NH_4)_2SO_4\), \(Fe_2(SO_4)_3\), and \(Al_2(SO_4)_3\). The calculation results show that each additive has an optimal injection temperature range: approximately 800 °C for \((NH_4)_2SO_4\) and 1000 °C for both \(Fe_2(SO_4)_3\) and \(Al_2(SO_4)_3\), which are consistent with the values reported in the literature. The expressions for the stoichiometric KCl removal efficiency of each additive are derived and compared with the calculated efficiencies.

© 2020 Published by Elsevier Ltd.

1. Introduction

With rapid urbanization, the global municipal solid waste (MSW) production is increasing at an alarming rate and is expected to double from 1.3 billion tons per year in the early 2010s to 2.2 billion tons per year by 2025. Waste incineration now plays an important role in MSW management because it allows for energy recovery while reducing the volume of disposed MSW by up to 90% (Hoornweg and Bhada-Tata, 2012). However, with the widespread use of waste incineration, potential high-temperature corrosion problems on heat exchanger tube surfaces have emerged, resulting in significant operational problems such as loss of material, frequent shutdowns for maintenance, and high operational costs.

It is well known that waste-firing boilers are exposed to more severe corrosion attacks than coal-firing boilers owing to less sulfur-bearing species and more chlorine-bearing species (Andersson et al., 2014). In the presence of chlorine in fuel, alkali metals in the flue gas are the most stable when forming chloride compounds, i.e., potassium chloride (KCl) and/or sodium chloride (NaCl) (Baxter et al., 1998; Jenkins et al., 1998; Tillman et al., 2009; Vainio et al., 2013). Alkali chlorides are known to condense on the heat exchanger surface and lower the melting temperature of ash (Hupa et al., 1990; Iisa et al., 1999; Vainio et al., 2013), which enhances fouling and corrosion. However, as sulfur coexists with alkali chlorides, the corrosive attack by the chlorine component can be significantly limited. Salmenoja and Mäkelä (2000) showed from field tests using various fuels that when the molar ratio of sulfur to chlorine contained in the fuel, \(S_{\text{fuel}}/C_{\text{l,fuel}}\), was higher than 4, corrosion problems were rarely observed. For most of the coal, \(S_{\text{fuel}}/C_{\text{l,fuel}}\) is larger than 4, while it is usually smaller than 2 for biomass and waste-driven fuels (Broström, 2010).

To reduce the chlorine-induced high-temperature corrosion by increasing the S content in the flue gas, sulfate-based additives such as ferric sulfate \((Fe_2(SO_4)_3)\), aluminum sulfate \((Al_2(SO_4)_3)\), and ammonium sulfate \((NH_4)_2SO_4\) have been used. Aho et al. (2008) sprayed \(Al_2(SO_4)_3\) and \(Fe_2(SO_4)_3\) aqueous solutions into a

## Page 2

20 kW bubbling fluidized bed reactor. In their study, a mixture of low chlorine bark and high chlorine recovered fuel (REF) was used to control the Cl loading under a constant S dosage. They reported that in the case of 40% REF and 60% bark, the amount of Cl contained in the fly ash was reduced to a reasonable level, and high-temperature corrosion was prevented when the molar ratio S/Cl was 0.75 for both additives. Wu et al. (2014) investigated the thermal decomposition characteristics and KCl destruction performances of \(\text{Fe}_2(\text{SO}_4)_3\) and \((\text{NH}_4)_2\text{SO}_4\). In the temperature range of 600–1000 °C, the decomposition of \(\text{Fe}_2(\text{SO}_4)_3\) released a constant distribution of approximately 40% SO\(_2\) and 60% SO\(_3\), while the decomposition of \((\text{NH}_4)_2\text{SO}_4\) produced a temperature-dependent distribution of SO\(_2\) and SO\(_3\) (higher amount of SO\(_2\) at higher temperatures). \(\text{Fe}_2(\text{SO}_4)_3\) showed the highest effectiveness when injected at approximately 950 °C, while \((\text{NH}_4)_2\text{SO}_4\) was more effective at 700–800 °C. Kassman et al. (2010) studied the reaction pathways between SO\(_2\) and SO\(_3\). They reported that SO\(_2\) was dominant in the furnace; however, additive injections increased the production of SO\(_3\), which was effective for chloride removal. Other experimental studies also stated that the injection of a sulfate additive was believed to produce SO\(_3\) directly by thermal decomposition, thereby allowing alkali chlorides to be converted into alkali sulfates more rapidly than with the injection of solid-phase elemental S or gaseous SO\(_2\) (Henderson et al., 2006; Tobiasen et al., 2007; Kassman et al., 2013; Wu et al., 2014).

After the thermal decomposition of a sulfate-based additive, KCl is converted into less corrosive potassium sulfate (\(\text{K}_2\text{SO}_4\)) via reaction with SO\(_3\), as shown below:

\[
2\text{KCl} + \text{H}_2\text{O} + \text{SO}_3 \rightarrow \text{K}_2\text{SO}_4 + 2\text{HCl} \quad (\text{Sulfation reaction})
\]  

The products of the sulfation reaction, alkali sulfates and HCl, are also known as corrosive substances. However, Pettersson et al. (2008) showed that the corrosivity of \(\text{K}_2\text{SO}_4\) was almost negligible compared to that of KCl. They compared the mass changes in stainless steel samples due to corrosion under KCl and \(\text{K}_2\text{SO}_4\) environments for 24 h at 600 °C, which lies in a typical temperature range of the heat exchanger surfaces. The increase in mass by \(\text{K}_2\text{SO}_4\)-induced corrosion was approximately one tenth of that by KCl. In addition, the typical temperature in the convective pass of a waste boiler (<700 °C) is usually much lower than the melting point of \(\text{K}_2\text{SO}_4\) (~1070 °C). Therefore, \(\text{K}_2\text{SO}_4\) exists mostly in the solid phase in the vicinity of heat exchanger tube banks; thus, it is regarded to be even less corrosive than gaseous KCl. The formation of gas-phase HCl is also desirable as HCl is not condensable on the heat exchanger surface, and the partial pressure of HCl in waste-derived flue gas is not sufficiently high to cause severe gas-phase corrosion. Nielsen et al. (2000) extensively reviewed Cl-induced corrosion phenomena. They summarized that Cl-induced corrosion is closely related to the behavior of alkali metals, and gaseous HCl would not result in severe gas-phase corrosion unless the HCl concentration is beyond 1000 ppm, which is a very harsh condition even with the use of sulfate-based additives. Many real-scale studies also reported that after long-term operations of 4–10 weeks of injecting the sulfate-based additives, the thicknesses of the fouling and corrosion layer did not increase but rather decreased (Henderson et al., 2006; Broström et al., 2007).

Recently, attempts have been made to numerically predict the degree of sulfation of KCl by additive injection, after Glarborg and Marshall (2005) and Hindiyarti et al. (2008) investigated the detailed mechanism of the sulfation reaction of gaseous KCl. Thus far, this detailed mechanism has been used as a framework for the numerical modeling of the sulfation of gaseous KCl, essentially via two different approaches. First, using the detailed mechanism, Wu et al. (2014) established a kinetic model describing the sulfation of KCl through the injection of sulfate-based additives. The results calculated with a commercial kinetics solver (CHEMKIN) showed that the kinetic model reasonably predicted the change in the KCl concentration by additive injection. This approach considered only the chemical reactions, which were governed by a system of ordinary differential equations, with a limited consideration of the flow field. Thus, the numerical calculation converged very quickly, generally in a few seconds. However, the method of Wu et al. (2014) had a limitation; the temperature inside the furnace should be known in advance. Garba et al. (2012), in contrast, solved the KCl sulfation mechanism using a commercial CFD software (ANSYS FLUENT). They developed a reduced reaction mechanism consisting of 137 reactions, based on the detailed mechanism of Hindiyarti et al. (2008). The reduced mechanism was implemented in the CFD code to predict the sulfation of KCl and its condensation on the superheater tubes. Because the flow and temperature distributions were also numerically calculated, no prior information on the flow and temperature fields was required. However, the calculation of numerous reactions in the CFD environment requires an extremely large amount of computational time, e.g., up to several weeks to obtain one converged solution field.

In this study, a two-step numerical procedure that combines the two approaches was proposed to reduce the computational time without requiring the need for prior information on the temperature distribution. First, a three-dimensional (3D) CFD simulation for a laboratory-scale reactor was conducted without considering chemical reactions to obtain the temperature distribution. This first step is based on the assumption that the heat of reaction of the KCl sulfation reaction has a negligible effect on the overall temperature distribution because the concentration of KCl is small (couples of hundred ppm at most in the common operation of a waste-firing boiler). For the second step, the chemical kinetics of the sulfation reaction (Eq. (1)) were calculated using the detailed reaction mechanism for the given temperature profile. Then, the efficiency of the KCl removal by adding an aqueous \((\text{NH}_4)_2\text{SO}_4\) solution was calculated and compared with the laboratory-scale experimental result. After validation, the two-step numerical procedure was applied to a pilot-scale waste-firing boiler to test the effects of various sulfate-based additives, such as \((\text{NH}_4)_2\text{SO}_4\), \(\text{Fe}_2(\text{SO}_4)_3\), and \(\text{Al}_2(\text{SO}_4)_3\), on the KCl removal. Two commercial codes, ANSYS FLUENT and ANSYS CHEMKIN, were used to perform the 3D CFD simulations and kinetics calculations, respectively.

It is noteworthy that heavy metals contained in the MSW, such as cadmium and lead, also interact with Cl and S (Liu et al., 2015a, 2015b, 2018a). The proportions of Cl and S in fly ash and bottom ash can also vary with the behaviors of the heavy metals (Liu et al., 2015c, 2016, 2018b). Under the interactions between the heavy metals, Cl, and S, the composition of flue gas such as KCl and \(\text{SO}_3\) can be changed considerably. Therefore, the interactions should be considered to accurately predict the effect of sulfate additives on the KCl removal. In this study, however, the effect of the heavy metals was not considered for simplicity.

2. Laboratory-scale experimental setup

A schematic diagram of the experimental setup for a laboratory-scale reactor is shown in Fig. 1. The reactor was made of quartz to prevent corrosion and consisted of three parts: a heating zone (HZ), mixing zone (MZ), and reaction zone (RZ). The inner diameter of both the HZ and RZ was 83 mm, and the diameter of the orifice nozzle in the MZ was 20 mm. The lengths of the HZ, MZ, and RZ were 660, 110, and 800 mm, respectively. An aqueous KCl solution was introduced into the HZ, through a KCl inlet (see H1 in Fig. 1), by a pump (Eldex, ReciPro® Optos 3HM), and air was blown into the HZ through an air inlet (H2) after being pre-heated to approx-

## Page 3

to convert KCl to \(K_2SO_4\) by \(SO_3\). In our study, with the airflow rate of 40 L/min, the average residence time in the RZ was maintained in the range of 1.0–1.5 s depending on \(S/C\) ratio. The feeding rate of the aqueous \((NH_4)_2SO_4\) solution was varied to observe the effect of \((NH_4)_2SO_4\) amounts on the KCl reduction. In this study, \(S/C\) ratios of 0.25, 0.50, 0.75, 1.00, 1.25, and 1.50 were investigated. The \(S/C\) ratio is defined as the ratio of the number of S elements to the number of Cl elements.

In addition, the temperature distribution inside the reactor was measured. For this purpose, 3.29 g of KCl(s) and 5.82 g of \((NH_4)_2SO_4\)(s) \((S/C = 1.00\) on the molar basis) were dissolved in 52.9 mL of water and injected through the KCl inlet for an hour. The airflow rate through the blower was 15 L/min. The wall temperature was maintained at 900 \(^\circ C\).

3. Numerical methods

3.1. Detailed reaction mechanism

Glarborg and Marshall (2005) proposed a detailed mechanism for the sulfation reaction of gaseous KCl. They showed that their mechanism predictions were in good agreement with the experimental results of Iisa et al. (1999). Later, Hindiyarti et al. (2008) suggested a modified version of the mechanism proposed by Glarborg and Marshall (2005) by including additional reaction paths for potassium-bearing species.

Li et al. (2013) extended the detailed mechanism suggested by Hindiyarti et al. (2008) by including the condensation of gaseous \(K_2SO_4\). The condensation process was modeled by a simplified, irreversible first-order reaction as follows:

\[
K_2SO_4 \rightarrow K_2SO_4(s) \tag{4}
\]

This simplified reaction includes both the homogeneous nucleation and the heterogeneous condensation of gaseous \(K_2SO_4\). The rate constant of the condensation reaction was adopted from Christensen and Livbjerg (2000):

\[
k_{\text{condensation}} = 1 \times 10^{-61} \exp(150000/T)[1/s] \tag{5}
\]

Wu et al. (2014) added the thermal decomposition reaction of some sulfates to the mechanism of Li et al. (2013). For \((NH_4)_2SO_4\), the thermal decomposition is described by two competing reactions as follows:

\[
(NH_4)_2SO_4(aq) \rightarrow 2NH_3 + H_2O + SO_3 \tag{6}
\]

\[
(NH_4)_2SO_4(aq) \rightarrow 2NH_3 + H_2O + SO_2 + \frac{1}{2}O_2 \tag{7}
\]

In the actual mechanism, Eqs. (6) and (7) are implemented in a slightly simplified manner as follows:

\[
SO_3^- \rightarrow SO_3 \tag{8}
\]

\[
SO_3^- \rightarrow SO_2 + \frac{1}{2}O_2 \tag{9}
\]

where \(SO_3^-\) is a dummy species representing the additive. That is, other residues produced by the decomposition were not considered in the simulation. The rate expressions for Eqs. (8) and (9), \(k_8\) and \(k_9\), were respectively given by,

\[
k_8 = 1.321 \times 10^4 \exp(-7307/T)[1/s] \tag{10}
\]

\[
k_9 = 1.834 \times 10^9 \exp(-19320/T)[1/s] \tag{11}
\]

In this study, the reaction mechanism of Wu et al. (2014) that comprises the thermal decomposition of sulfate-based additives, the detailed mechanism of sulfation of gaseous KCl, and the con-

Fig. 1. Schematic diagram of the experimental setup.

## Page 4

densation of gaseous \( K_2SO_4 \) was used. The activation energy, pre-exponential factor, and temperature exponent of each elementary reaction and the thermodynamic properties of each species are provided in Supporting Information II of Wu et al. (2014) in the CHEMKIN format.

3.2. Kinetics calculation

The downstream of the additive injection in the reactor (from H6 to H11 in Fig. 1) was modeled as a plug flow reactor (PFR) in ANSYS CHEMKIN. The PFR is a 1D reactor model used to describe the chemical reactions of fluids continuously flowing inside a cylindrical geometry with an assumption that the fluid is perfectly mixed in the radial direction but not in the axial direction. The gas mixture was initially assumed to consist of nitrogen (\( N_2 \)), oxygen (\( O_2 \)), water vapor (\( H_2O \)), KCl, and \( SO_3 \). The calculation conditions at the inlet are given in Table S1 in Supplementary Material I.

3.3. CFD simulation

3D CFD calculations were carried out to obtain a 1D temperature profile along the axial direction of the reactor. In the calculations, chemical reactions were not taken into account, and only the fluid flow and heat transfer were considered. \( H_2O \) was assumed to be in its gaseous phase. This was acceptable because the temperature inside the reactor was much higher than the boiling point of water; therefore, the injected water was expected to evaporate quickly. The boundary conditions for the fluid flow and heat transfer are given in Table S2 in Supplementary Material I.

The steady-state Reynolds-averaged Navier–Stokes (RANS) equations were solved using ANSYS FLUENT to obtain the flow field inside the reactor. The discrete ordinate (D.O.) radiation model with the domain-based weighted-sum-of-gray-gases model (WSGGM) was applied to include the radiative properties of each gas species. The shear-stress transport (SST) k-ω turbulence model was applied to close the RANS equations.

Computational grids were generated using ANSYS MESHING. An inflation prism layer was applied at the walls to resolve the impinging flows from the air and \( SO_3^- \) inlets and the flow through the orifice. To check the dependence of the solution fields on the number of grids, four types of grids consisting of 0.87, 1.48, 1.61, and 2.54 million cells were tested. The computational domain and grids of the reactor are given in Fig. S1 of Supplementary Material I.

4. Results and discussion

Fig. 2 shows the simulated and measured temperature distributions along the centerline of the reactor under test conditions. The gases introduced into the reactor were heated in the HZ and MZ, and the gas temperature was maintained in the range of 850–900 °C in most of the RZ region. The simulated temperature profile was in favorable agreement with the measured profile. When the number of computational cells changed, the temperature profile fluctuated slightly in the HZ. However, the temperatures converged closely to each other at the downstream of the additive inlet, where the kinetics calculation was performed. In this study, the grid consisting of 1.61 million cells was used.

The simulated temperature profile was used for the chemical kinetics calculation. Fig. 3 shows the concentrations of the main species over the residence time at \( S/Cl = 1.00 \). Here, the residence time was obtained by converting the distance along the PFR with the axial velocity determined by the size of the PFR, the mass flow rate, and the temperature profile. Ammonium sulfate (denoted by \( SO_3^- \)) was decomposed immediately (~0.1 s) after being injected at \( t = 0 \) (approximately 730 °C), forming \( SO_2 \) and \( SO_3 \). The \( SO_2 \) concentration became constant when the \( SO_3^- \) was completely decomposed. This implies that once produced in the considered temperature range, \( SO_2 \) no longer affects the sulfation of KCl. After the residence time of approximately 0.5 s, the concentration of each species reached equilibrium, and the sulfation reaction did not proceed any further even though the reactive intermediates, \( SO_3 \), \( KHSO_4 \), and \( K_2SO_4 \), were coexisting. This is in part consistent with the calculations of Wu et al. (2014) and Christensen and Livbjerg (2000) in that the condensation of \( K_2SO_4 \) to \( K_2SO_4(s) \) did not occur when the temperature was above 800 °C. When the concentration of \( K_2SO_4 \) decreases by condensation, the following reactions proceed in the manner described below (Wu et al., 2014):

\[
KCl + SO_3 + M \rightarrow (KO_2)S(O)Cl + M \tag{12}
\]

## Page 5

Table 1
Composition and heating values of MSW used in the pilot-scale experiments.

| Component                  | Fraction (wt%) |
|---------------------------|----------------|
| Proximate analysis        | Moisture 15.1    |
|                           | Ash 10.9       |
|                           | Combustible 74.0  |
| Ultimate analysis          | C 53.69       |
|                           | H 7.10        |
|                           | N 2.36         |
|                           | S 0.30         |
|                           | O 10.30        |
| Higher heating value (MJ/kg) | Cl 0.35        |
| Lower heating value (MJ/kg) | 26.6         |

In the CFD simulations, the chemical reactions on the grate and freeboard were not included; only the flow region after the combustors was simulated using the boundary conditions. The boundary conditions were derived from the heat and mass balances with the assumption of complete combustion (Basu et al., 2000). Therefore, the furnace and the combustors (dashed line in Fig. 4) were not included in the computational domain. Instead, it was assumed that the flue gas was introduced into the first empty pass. The superheater tube banks were also not considered in the simulation because it is highly time-consuming to fully resolve the tube banks. Instead, in this study, the convective pass was simplified as a duct without pipes and regarded as an extension of the outlet of the second empty pass.

The wall temperatures of the first and second empty passes and the convective pass were specified at 280 °C based on the designed value. The formulae used in the heat and mass balance calculations are given in Supplementary Material II. The boundary conditions used in the simulation are given in Table S3 in Supplementary Material I.

The computational grids on the center plane of the boiler are depicted in Fig. S2 of Supplementary Material I. The grids near the region where a swirling flow was expected to occur were intensively refined. The outlet was artificially augmented to prevent a reversed flow and to stabilize the simulation. A grid dependency test was performed by comparing the temperature profiles in the boiler under four types of computational grids consisting of 1.32, 2.83, 4.28, and 5.50 million cells. The test results given in Fig. S3 of Supplementary Material I show that the temperature profile did not change significantly even though the number of computational cells changed. In this study, the grid consisting of 4.28 million cells was employed.

To conduct kinetics calculations using the PFR model, the flow region should be modeled as a 1D domain. Unlike in the laboratory-scale reactor, it is not straightforward to simplify the flow field inside the boiler to a representative 1D profile because the flow is not straight. The 1D domain for the kinetics calculation was defined as a cylinder having the same volume as the boiler from A1 to A9 in Fig. 4. Here, A1 is the position at which the additives are to be injected, and A9 is the front of the heat exchanger tube banks where KCl should be removed. The diameter of the cylindrical domain was set as the hydraulic diameter of the first empty pass (2.8 m). Temperatures were averaged on the planes A1 to A9, and the profile obtained by the averaging was used as the chemical calculation condition. The concentration of \( \text{SO}_3^- \) was varied according to the desired S/Cl ratios while those of \( \text{O}_2 \), \( \text{CO}_2 \), \( \text{H}_2\text{O} \), \( \text{SO}_2 \), and KCl were fixed. The concentration of \( \text{N}_2 \) was adjusted such that the sum of the concentrations of all species remained as unity when that of \( \text{SO}_3^- \) was changed. The calculation conditions at the inlet are summarized in Table S4 in Supplementary Material I.

The kinetic parameters of the thermal decomposition of \( \text{Fe}_2(\text{SO}_4)_3 \) and \( \text{Al}_2(\text{SO}_4)_3 \) were adopted from Wu et al. (2014). Sim-

---

(\( \text{KO}_2 \))\( \text{S} \) (O)\( \text{Cl} \) + \( \text{H}_2\text{O} \) → \( \text{KHSO}_4 \) + \( \text{HCl} \) (13)

\( \text{KHSO}_4 \) + \( \text{KCl} \) → \( \text{K}_2\text{SO}_4 \) + \( \text{HCl} \) (14)

where Eqs. (12) and (13) show the absorption of \( \text{SO}_3 \), and Eq. (14) indicates the absorption of \( \text{KHSO}_4 \). In the laboratory-scale setup used in this study, the temperature did not decrease below 800 °C at the downstream. Therefore, \( \text{K}_2\text{SO}_4 \) did not condense, and thus, \( \text{SO}_3 \) and \( \text{KHSO}_4 \) were not absorbed.

The KCl removal efficiency, \( \eta_{\text{calc}} \), was evaluated using Eq. (2). In the calculation, it should be noted that \( \eta_{\text{KCl,in}} \) and \( \eta_{\text{KCl,out}} \) indicate a sum of the molar flow rates of the monomer (KCl) and dimer (\( \text{K}_2\text{Cl}_2 \)) at the inlet and the outlet, respectively (Wu et al., 2014). \( \eta_{\text{calc}} \) was 21.2, 40.5, 56.1, 66.0, 73.3, and 77.4% for S/Cl ratios of 0.25, 0.50, 0.75, 1.00, 1.25, and 1.50, respectively. At S/Cl = 1.00, \( \eta_{\text{exp}} \) was 62.5%, which was close to the calculated value, 66.0%.

5. Application to a pilot-scale boiler

5.1. Numerical methods

The numerical model established so far was applied to predict the effects of various sulfate-based additives on the KCl removal in a 48 ton/day waste-firing grate-type boiler located in Cheonan, Republic of Korea. The schematic diagram of the boiler is depicted in Fig. 4. MSWs were dumped into the grate-type furnace and were incinerated with supplied air. The flue gas leaving the grate-type furnace passed through two combustor regions, two empty passes, and a convective pass where the heat exchanger tube banks such as the evaporator and superheaters were installed. Three temperature probes (K type) were located at three different positions: the inlet of the first empty pass (see P1 in Fig. 4), outlet of the first empty pass (P2), and outlet of the second empty pass (P3). The representative design values of the MSW composition (Hansol Seentec Co., Ltd.) are given in Table 1. Higher and lower heating values (HHV and LHV) were estimated by Dulong's equations, which are empirical correlations expressed as follows (Green and Perry, 2007):

\[
\text{HHV} = 8100Y_C + 34000(Y_H - Y_O/8) + 2500Y_S[\text{kcal/kg}_{\text{fuel}}]
\]

(15)

\[
\text{LHV} = \text{HHV} - 600(9Y_H + Y_{\text{moisture}})[\text{kcal/kg}_{\text{fuel}}],
\]

(16)

where \( Y_i \) denotes the wet-basis mass fraction of component \( i \) in the fuel and can be obtained from the ultimate analysis.

![Fig. 4. Schematic diagram of the pilot-scale boiler.](image)

## Page 6

ilar to Eqs. (8)–(11), the thermal decompositions of \(\text{Fe}_2(\text{SO}_4)_3\) and \(\text{Al}_2(\text{SO}_4)_3\) were expressed in a simplified manner as follows:

\[
\text{SO}_3^{2-} \rightarrow 0.4\text{SO}_3 + 0.6\text{SO}_2 + 0.3\text{O}_2 \tag{17}
\]

\[
\text{SO}_3^{2-} \rightarrow 0.85\text{SO}_3 + 0.15\text{SO}_2 + 0.075\text{O}_2 \tag{18}
\]

The rate expressions for Eqs. (17) and (18), \(k_{17}\) and \(k_{18}\), were given by

\[
k_{17} = 1.079 \times 10^{11} \exp(-56558/T)[1/s] \tag{19}
\]

\[
k_{18} = 1.865 \times 10^{15} \exp(-86217/T)[1/s] \tag{20}
\]

In addition to a CI content of 0.35 wt% given in Table 1, the KCI removal efficiencies for the different CI contents in the MSW were calculated to investigate the effect of the CI loading. The concentrations of KCl and \(\text{SO}_3^{2-}\) were varied according to the desired CI content and S/CI ratio while those of \(\text{O}_2\), \(\text{CO}_2\), \(\text{H}_2\text{O}\), \(\text{SO}_2\), and KCI were fixed as given in Table S4 of Supplementary Material I. The concentration of \(\text{N}_2\) was adjusted such that the sum of the concentrations of all species remained as unity when those of KCl and \(\text{SO}_3^{2-}\) were changed.

5.2. Stoichiometric removal efficiency

When the sulfation reaction proceeds in a stoichiometric manner, two KCl molecules are converted into one \(\text{K}_2\text{SO}_4\) by one \(\text{SO}_3\). Then, the KCl removal efficiency can be expressed as follows:

\[
\eta_{\text{sto}} = \frac{2\text{SO}_{3,\text{input}}}{KCl_{\text{input}}} = 2 \frac{\text{SO}_{2,\text{input}} + \text{SO}_{3,\text{input}}}{KCl_{\text{input}}} \frac{\text{SO}_{3,\text{input}}}{\text{SO}_{2,\text{input}} + \text{SO}_{3,\text{input}}} \tag{21}
\]

When \((\text{NH}_4)_2\text{SO}_4\) is decomposed, the ratio of \(\text{SO}_2\) to \(\text{SO}_3\) is determined by the decomposition temperature as follows (Wu et al., 2014):

\[
\text{SO}_2 = 0.002388T - 1.2983 \tag{22}
\]

\[
\text{SO}_3 = 1 - \text{SO}_2 = 2.2983 - 0.002388T \tag{23}
\]

where \(T\) is the decomposition temperature in °C. Assuming that \(\text{SO}_2\) does not participate in the KCl sulfation, the KCl removal efficiency is linearly proportional to the \((\text{NH}_4)_2\text{SO}_4\) dosage for the given decomposition temperature. Therefore, a simple expression for the KCl removal efficiency can be formulated as a function of the S/CI ratio:

\[
\eta_{\text{sto,AM}} = (4.5966 - 0.004776T) \left( \frac{S}{CI} \right), \tag{24}
\]

where the subscript, AM, indicates \((\text{NH}_4)_2\text{SO}_4\). For the pilot-scale calculation condition, the decomposition temperature was 814 °C, which gives \(\eta_{\text{sto}} = 0.7089(S/CI)\). The stoichiometric KCl removal efficiencies of \(\text{Fe}_2(\text{SO}_4)_3\) and \(\text{Al}_2(\text{SO}_4)_3\) can also be expressed in the same manner except that they release constant fractions of \(\text{SO}_3\), as given in Eqs. (17) and (18). Therefore, the stoichiometric KCl removal efficiencies of \(\text{Fe}_2(\text{SO}_4)_3\) and \(\text{Al}_2(\text{SO}_4)_3\) are independent of the decomposition temperature as follows:

\[
\eta_{\text{sto,FE}} = 0.8 \left( \frac{S}{CI} \right) \tag{25}
\]

\[
\eta_{\text{sto,AL}} = 1.7 \left( \frac{S}{CI} \right), \tag{26}
\]

where the subscripts, FE and AL, indicate \(\text{Fe}_2(\text{SO}_4)_3\) and \(\text{Al}_2(\text{SO}_4)_3\), respectively.

5.3. Results and discussion

Fig. 5 shows the gas temperatures predicted and measured at P1 to P3. The error bars indicate three standard deviations of the mean temperature. The differences between the predicted and measured temperatures at P1 to P3 were less than 10%, which is sufficient to ensure the fidelity of the simulation.

The simulated temperature profile and species concentration profiles calculated using the temperature profile with the \((\text{NH}_4)_2\text{SO}_4\) dosage of S/CI = 1.00 are given in Fig. 6. The residence time was obtained in the same manner as in the laboratory-scale calculation. Unlike in the case of the laboratory-scale calculation, \(\text{SO}_3\), \(\text{KHSO}_4\), and \(\text{K}_2\text{SO}_4\) were all absorbed and did not remain downstream. As the temperature decreased below 800 °C, the gaseous \(\text{K}_2\text{SO}_4\) condensed, prompting Eqs. (12)–(14) to occur in the forward direction.

Fig. 7 shows the KCl removal efficiencies of various sulfate-based additives over the S/CI ratio in the pilot-scale boiler. For all conditions, the efficiency was linearly proportional to the S/CI ratio. As shown in Fig. 7(a), the KCl removal efficiencies, \(\eta_{\text{AM}}\), \(\eta_{\text{FE}}\), and \(\eta_{\text{AL}}\), were not dependent on the CI content in the MSW up to

![Fig. 5. Temperatures measured and calculated in the pilot-scale boiler.](image-url)

![Fig. 6. Temperature and concentration profiles along the pilot-scale PFR at CI = 0.35 wt% and S/CI = 1.00.](image-url)

## Page 7

2 wt% for the same S/Cl ratio. This could be attributed to the small concentration of KCl. That is, the chemical characteristics of the sulfation mechanism of gaseous KCl by additive injection did not change until the Cl content in the MSW increased to 2 wt%. \(\eta_{AM}\) closely approached \(\eta_{Stoil,AM}\), implying the stoichiometric reaction. As also shown in Fig. 6, \((NH_4)_2SO_4\) decomposed very quickly at 814 °C. Therefore, \((NH_4)_2SO_4\) could remove KCl almost stoichiometrically. In contrast, \(\eta_{FE}\) and \(\eta_{AL}\) were much lower than \(\eta_{Stoil,FE}\) and \(\eta_{Stoil,AL}\), respectively. At 814 °C, the rate constants of the thermal decompositions of \(\text{Fe}_2(\text{SO}_4)_3\) and \(\text{Al}_2(\text{SO}_4)_3\) (0.45 s\(^{-1}\) and 0.0084 s\(^{-1}\)) are very small compared to that of \((NH_4)_2SO_4\) (56.3 s\(^{-1}\)). As a result, \(\text{Fe}_2(\text{SO}_4)_3\) and \(\text{Al}_2(\text{SO}_4)_3\) were not completely decomposed until they passed through the computational domain and had limited effects on the KCl removal.

The effect of the decomposition temperature is shown in Fig. 7 (b). \(\eta_{AM}\) and \(\eta_{AL}\) were calculated as the temperature profiles shifted by 100 to 300 °C from the one given in Fig. 6. Overall, \((NH_4)_2SO_4\) showed lower efficiencies at temperatures higher than 814 °C. This is because \((NH_4)_2SO_4\) releases a higher amount of SO\(_2\) at higher temperatures. Because SO\(_2\) is much less reactive than SO\(_3\) in the KCl sulfation, the use of \((NH_4)_2SO_4\) at higher temperatures decreases its KCl removal performance. On the contrary, \(\eta_{FE}\) and \(\eta_{AL}\) showed different behaviors; they increased as the temperature profile was shifted up to T + 200 °C, and decreased again when the temperature profile was shifted further up to T + 300 °C. The increases in \(\eta_{FE}\) and \(\eta_{AL}\) with increasing temperature resulted mainly from the faster decomposition of the sulfates at higher temperatures. At 1014 °C (T + 200 °C case), the rate constants of the thermal decompositions of \(\text{Fe}_2(\text{SO}_4)_3\) and \(\text{Al}_2(\text{SO}_4)_3\) are 26.5 s\(^{-1}\) and 4.2 s\(^{-1}\), respectively, which have a similar order of magnitude as that of \((NH_4)_2SO_4\) at 814 °C. However, when the temperature was too high (T + 300 °C case), K\(_2\)SO\(_4\) did not condense to K\(_2\)SO\(_4\) (s), limiting the sulfation, as also mentioned with Fig. 3.

It is noted that in Fig. 7(b), at some high temperature conditions, the KCl removal efficiency exceeded the stoichiometric value. The expressions for the stoichiometric KCl removal efficiency were derived based on the assumption that SO\(_2\) does not participate in the sulfation of KCl. However, at high temperatures, SO\(_2\) was in part oxidized into SO\(_3\), resulting in a KCl removal efficiency higher than the stoichiometric value. For example, the decreasing profiles of the SO\(_2\) concentration under the \((NH_4)_2SO_4\) dosage of S/Cl = 0.25 at various temperature conditions are given in Fig. S4 of Supplementary Material I.

The application of the proposed procedure to lower decomposition temperatures requires careful attention, as the procedure is based on the kinetics of gaseous KCl. A thermodynamic study showed that a considerable amount of alkali chlorides such as KCl exist in a solid phase below approximately 750 °C (Otsuka, 2008). Many studies also showed that the kinetic characteristics of the sulfation reaction of alkali chlorides change at approximately 650–700 °C, probably due to the phase change of the alkali chlorides (Matsuda et al., 2005; Sengelov et al., 2013). In this study, this lower temperature range was not studied.

6. Conclusion

In this study, a two-step numerical procedure was proposed to provide a quick evaluation tool for predicting the effect of the injection of sulfate-based additives on the removal of gaseous KCl, employing a CFD simulation and chemical kinetics calculation in sequence. The numerical results were validated by laboratory-scale experiments. Then, the proposed procedure was applied to the pilot-scale boiler to examine the effects of various sulfate-based additives.

The calculation results showed that the sulfate-based additives had optimal injection temperature ranges. At low temperatures, the decomposition of sulfate was too slow to remove KCl effectively. On the contrary, at high temperatures, the performance of additives was limited because the produced K\(_2\)SO\(_4\) did not condense into a solid phase. \((NH_4)_2SO_4\) was most suitable when injected at approximately 800 °C, while \(\text{Fe}_2(\text{SO}_4)_3\) and \(\text{Al}_2(\text{SO}_4)_3\) showed the highest efficiencies at approximately 1000 °C. These optimal temperatures are consistent with the ranges recommended in the literature.

## Page 8

The expressions for the stoichiometric KCl removal efficiency of the additives were derived with the assumption that the produced SO₂ did not participate in the sulfation of KCl. At high temperature conditions, however, SO₂ was in part oxidized into SO₃, resulting in a KCl removal efficiency higher than the stoichiometric value.  

Declaration of Competing InterestThe authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.  

AcknowledgmentThis work was supported by the Korea Institute of Energy Technology Evaluation and Planning (KETEP) and the Ministry of Trade, Industry & Energy (MOTIE) of the Republic of Korea (No. 20193010093000).  

Appendix A. Supplementary materialSupplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2020.03.044.  

ReferencesAho, M., Vainikka, P., Taipale, R., Yrjas, P., 2008. Effective new chemicals to prevent corrosion due to chlorine in power plant superheaters. Fuel 87 (6), 647-654. Andersson, S., Blomqvist, E.W., Bäfver, L., Jones, F., Davidsson, K., Froitzheim, J., Karlsson, M., Larsson, E., Liske, J., 2014. Sulfur recirculation for increased electricity production in Waste-to-Energy plants. Waste Manage. 34 (1), 67-78. Basu, P., Kefa, C., Jestin, L., 2000. Boilers and Burners: Design and Theory. Springer-Verlag, New York, NY. Baxter, L.L., Miles, T.R., Jenkins, B.M., Milne, T., Dayton, D., Bryers, R.W., Oden, L.L., 1998. The behavior of inorganic material in biomass-fired power boilers: field and laboratory experiences. Fuel Process. Technol. 54 (1), 47-78. Broström, M., Kassman, H., Helgesson, A., Berg, M., Andersson, C., Backman, R., Nordin, A., 2007. Sulfation of corrosive alkali chlorides by ammonium sulfate in a biomass fired CFB boiler. Fuel Process. Technol. 88 (11-12), 1171-1177. Broström, M., 2010. Aspects of alkali chloride chemistry on deposit formation and high temperature corrosion in biomass and waste fired boilers (Doctoral dissertation, Umeå University, Umeå, Sweden). Christensen, K.A., Livbjerg, H., 2000. A plug flow model for chemical reactions and aerosol nucleation and growth in an alkali-containing flue gas. Aerosol Sci. Technol. 33 (6), 470-489. Garba, M.U., Ingham, D.B., Ma, L., Porter, R.T.J., Pourkashnian, M., Tan, H.Z., Williams, A., 2012. Prediction of potassium chloride sulfation and its effect on deposition in biomass-fired boilers. Energy Fuels 26 (11), 6501-6508. Glarborg, P., Marshall, P., 2005. Mechanism and modeling of the formation of gaseous alkali sulfates. Combust. Flame 141 (1-2), 22-39. Green, D., Perry, R., 2007. Perry's Chemical Engineer's Handbook. McGraw-Hill, New York, NY. Henderson, P., Szakalos, P., Pettersson, R., Andersson, C., Högberg, J., 2006. Reducing superheater corrosion in wood-fired boilers. Mater. Corros. 57 (2), 128-134. Hindiyarti, L., Frandsen, F., Livbjerg, H., Glarborg, P., Marshall, P., 2008. An exploratory study of alkali sulfate aerosol formation during biomass combustion. Fuel 87 (8-9), 1591-1600. Hoornweg, D., Bhada-Tata, P., 2012. What A Waste: A Global Review of Solid Waste Management. World Bank, Washington, DC.  

Hupa, M., Backman, R., Skrifvars, B.J., Hyöty, P., 1990. The influence of chlorides on the fireside behavior in the recovery boiler. Tappi J. 73 (6), 153-158. Iisa, K., Lu, Y., Salmenoja, K., 1999. Sulfation of potassium chloride at combustion conditions. Energy Fuels 13 (6), 1184-1190. Jenkins, B., Baxter, L.L., Miles, T.R., 1998. Combustion properties of biomass. Fuel Process. Technol. 54 (1), 17-46. Kassman, H., Bäfver, L., Åmand, L.E., 2010. The importance of SO₂ and SO₃ for sulfation of gaseous KCl- an experimental investigation in a biomass fired CFB boiler. Combust. Flame 157 (9), 1649-1657. Kassman, H., Normann, F., Åmand, L.E., 2013. The effect of oxygen and volatile combustibles on the sulfation of gaseous KCl. Combust. Flame 160 (10), 2231-2241. Li, B., Sun, Z., Li, Z., Aldén, M., Jakobsen, J.G., Hansen, S., Glarborg, P., 2013. Post- flame gas-phase sulfation of potassium chloride. Combust. Flame 160 (5), 959-969. Liu, J., Fu, J., Ning, X., Sun, S., Wang, Y., Xie, W., Huang, S., Zhong, S., 2015a. An experimental and thermodynamic equilibrium investigation of the Pb, Zn, Cr, Cu, Mn and Ni partitioning during sewage sludge incineration. J. Environ. Sci. 35, 43-54. Liu, J.Y., Fu, J.W., Sun, S.Y., Ning, X.A., Wang, Y.J., Chen, T., Luo, G.Q., Xie, W.M., Yang, Z.Y., Zhuo, Z.X., 2015b. Effect of different sulfides on cadmium distribution during sludge combustion based on experimental and thermodynamic calculation approaches. Environ. Sci. Pollut. Res. 22 (2), 1113-1126. Liu, J.Y., Huang, S.J., Sun, S.Y., Ning, X.A., He, R.Z., Li, X.M., Chen, T., Luo, G.Q., Xie, W. M., Wang, Y.J., Zhuo, Z.X., Fu, J.W., 2015c. Effects of sulfur on lead partitioning during sludge incineration based on experiments and thermodynamic calculations. Waste Manage. 38, 336-348. Liu, J., Zeng, J., Sun, S., Huang, S., Kuo, J., Chen, N., 2016. Combined effects of FeCl3 and CaO conditioning on SO₂, HCl and heavy metals emissions during the DDSS incineration. Chem. Eng. J. 299, 449-458. Liu, J., Zhuo, Z., Xie, W., Kuo, J., Lu, X., Buyukada, M., Evrendilek, F., 2018a. Interaction effects of chlorine and phosphorus on thermochemical behaviors of heavy metals during incineration of sulfur-rich textile dyeing sludge. Chem. Eng. J. 351, 897-911. Liu, J., Liu, C., Sun, G., Xie, W., Dang, X., Kuo, J., Chang, K., Sun, J., Sun, S., Buyukada, M., Evrendilek, F., 2018b. Thermodynamic behaviors of Cu in interaction with chlorine, sulfur, phosphorus and minerals during sewage sludge co-incineration. Chin. J. Chem. Eng. 26 (5), 1160-1170. Matsuda, H., Ozawa, S., Naruse, K., Ito, K., Kojima, Y., Yanase, T., 2005. Kinetics of HCl emission from inorganic chlorides in simulated municipal wastes incineration conditions. Chem. Eng. Sci. 60 (2), 545-552. Nielsen, H.P., Frandsen, F.J., Dam-Johansen, K., Baxter, L.L., 2000. The implications of chlorine-associated corrosion on the operation of biomass-fired boilers. Prog. Energy Combust. Sci. 26 (3), 283-298. Otsuka, N., 2008. A thermodynamic approach on vapor-condensation of corrosive salts from flue gas on boiler tubes in waste incinerators. Corros. Sci. 50 (6), 1627-1636. Pettersson, J., Svensson, J.E., Johansson, L.G., 2008. Alkali induced corrosion of 304-type austenitic stainless steel at 600 C; comparison between KCl, K2CO3 and K2SO4. Mater. Sci. Forum 595, 367-375. Salmenoja, K., Makela, K., 2000. March. Prevention of superheater corrosion in the combustion of biofuels. Corrosion 2000, Document ID 00238, Orlando, USA. Sengelov, L.W., Hansen, T.B., Bartolomé, C.,

