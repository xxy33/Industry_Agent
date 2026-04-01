## Page 1

Supervisory control of a selective catalytic reactor for NO\(_x\) removal in incineration plants

M. Rovaglio\*, D. Manca, F. Rusconi

Dipartimento di Chimica Industriale ed Ingegneria Chimica “G. Natta”, Politecnico di Milano, Piazza Leonardo da Vinci 32, 20133 Milan, Italy

Abstract

The purpose of this work is to present an industrial application of an optimization tool for the supervisory control of the NO\(_x\) reduction section. This work does not pretend to address any new technique of NO\(_x\) reduction but rather to show the results obtained when a comprehensive on-line optimization tool has been successfully applied. The optimization procedure consists of the search of the best working conditions that satisfy the operating and legal constraints, in terms of emission amounts and combustion quality. This procedure adopts a simulation algorithm and data reconciliation tool to verify and improve the consistency of the calculated values by experimental data. Using such algorithm it is possible to identify all the updated data necessary to optimize the plant’s performance. Specifically, the DeNO\(_x\) section optimization, both from an economical and environmental point of view, is strongly related to the estimation of the nitrogen waste mass fraction together with the catalytic reactor efficiency. The results obtained in many case studies show that it is possible to achieve the desired performance and to reduce the operating costs by defining the optimal operating temperature and the corresponding amount of ammonia required for the catalytic reduction of NO\(_x\) subject to the emission limits. These tools were successfully tested on a municipal waste incineration plant. © 1999 Elsevier Science Ltd. All rights reserved.

Nomenclature

\(A_{\text{TOT}}\) reactor cross section (m\(^2\))  
\(D_{ej}\) effective intraporous diffusivity of component \(i\) (m\(^2\)/s)  
\(F\) objective function of the reconciliation problem  
\(F_{\text{obj}}\) objective function of the optimization problem  
\(K_{\text{NO}}^{\text{eq}}\) NO equilibrium constant at a specific temperature  
\(K_{\text{O}}^{\text{eq}}\) radical oxygen equilibrium constant at a specific temperature  
\(K_{\text{NH}_3}^{\text{eq}}\) adimensional ammonia adsorption constant  
\(NY\) is the number of the active variables in the reconciliation problem  
\(Q\) volumetric flow rate (m\(^3\)/s)  
\(R\) gas universal constant (atm m\(^3\)/kmol k)  
\(R\) reconciliation redundancy  
\(R_{i,\text{eff}}\) effective reaction rate for component \(i\) referred to catalyst volume (kmol/m\(^3\) s)  
\(R_{\text{SO}_2}\) rate of SO\(_2\) oxidation (mol\(_{\text{SO}_2}\)/m\(^3\) s)  
\(R_{\text{NO}}\) rate of NO reduction (mol\(_{\text{NO}}\)/m\(^3\) s)  
\(R_{i,w}\) rate of reduction of component \(i\) on the catalyst surface (kmol/m\(^3\) s)  
\(S^{\text{(m)}}\) specific mass transfer surface (m\(^2\)/m)  
\(Sh\) Sherwood number  
\(T\) gas temperature (K)  
\(c_{\text{NO}}\) nitrogen oxide concentration in gas phase (kmol/m\(^3\))  
\(c_{\text{O}_2}\) oxygen concentration in gas phase (kmol/m\(^3\))  
\(c_{\text{N}_4}\) nitrogen concentration in gas phase (kmol/m\(^3\))  
\(c_{\text{O}^*}\) radical oxygen equilibrium concentration in gas phase (kmol/m\(^3\))  
\(c_i\) gas phase concentration for component \(i\) (mol/cm\(^3\)) [reactions Eqs. (14) and (15)]  
\(c_i(x)\) intraporous concentration for component \(i\) (mol/cm\(^3\)) [reactions Eqs. (14) and (15)]  
\(c_{i,w}\) surface concentration of the component \(i\) (mol/cm\(^3\))  
\(c_{\text{TOT}}\) total concentration in the gas phase bulk (kmol/m\(^3\))  
\(h_p\) catalyst wall thickness (m)  
\(k_1\) direct kinetic constant of Eq. (4) (m\(^3\)/kmol s)  
\(k_{-1}\) inverse kinetic constant of Eq. (4) (m\(^3\)/kmol s)

## Page 2

direct kinetic constant of Eq. (5) (m\(^3\)/kmol s) inverse kinetic constant of Eq. (5) (m\(^3\)/kmol s) gas-solid mass coefficient (kmol/m\(^2\) s) effective rate of reaction \(j\) [Eqs. (11) and (13)] estimate of the \(i\)th variable variance mole fraction of component \(i\) on catalyst surface computed value of the \(i\)th variable experimental value obtained from the statistical analysis axial coordinate of monolith reactor (m) stoichiometric coefficient for waste combustion (\(kg_{O_2}/kg_{waste}\)) where the waste refers to the combustible fraction and the \(O_2\) consumption refers to CO formation. Thiele modulus for species \(j\) [Eqs. (18) and (19)] at reactor inlet

1. Introduction

In order to achieve the optimization of the SCR section in an incineration plant, the first step of this work consists of the realization of a process model which includes a detailed description of each plant section and the formation/reduction kinetics of pollutants throughout the different units. In particular, the most important aspect of the global problem is the kinetics of the nitrogen species through the whole plant and the \(DeNO_x\) section.

The detailed model to be defined has two main targets:

- Through a reconciliation tool, focusing the attention on the \(NO_x\) measures available, the N waste content can be calculate so that the amount of \(NH_3\) solution, necessary for the \(DeNO_x\) reaction, can be precisely predicted (model based control).
- The detailed model allows the conversion to be predicted in different operating points (along the optimization path) taking into account all the operating variables.

The kinetics related to the macro-pollutant formation were considered in the hot section of the incineration plant (kiln, postcombustion and radiative boiler section) where the temperatures are high enough to obtain a significant reactive system.

The Bowman theory was adopted to describe the partial oxidation of the waste nitrogen to NO in the heterogeneous zone of the primary kiln chamber; the kinetics of \(NO_x\) formation in the homogeneous zone of combustion, postcombustion and heat recovery sections were described by means of the Zeldovich mechanism for thermal \(NO_x\). A different relationship was adopted to evaluate the \(NO_x\) production in the auxiliary burners:

the correlation was taken from the theory presented by Westemberg which refers to premixed flames.

As far as the \(NO_x\) removal section is concerned, a detailed model of selective reduction over monolithic catalysts was implemented. The mathematical model is able to simulate the whole incineration plant that comprises the combustion section, heat recovery and tail gas treatments. Each unit was described in terms of material and thermal balances that give a complete representation of the physico-chemical phenomena involved. For a more detailed and extended description of the incineration process model see Rovaglio et al [1].

The simulation model quality and reliability can be improved through the use of an on-line reconciliation procedure which allows the available measures to be accounted for a better identification along the process operations.

NO together with CO measure devices are the most significant process elements for their impact on the:

- waste characterization
- emissions evaluation
- process optimization.

As it is shown in the following, the success of the global optimization tool is strictly related to the availability and the reliability of such measurements.

2. Process model

2.1. Primary kiln

The primary kiln is modeled by means of a drums kiln technology. The primary kiln was divided into two zones: the solid bed where heterogeneous reactions take place and the combustion chamber characterized by homogeneous reactions.

For the heterogeneous reactions one global reaction was adopted:

\[
C_nH_mS_pO_qCl_kN_y \xrightarrow{\mu_{O_2}} nCO + kHCl + pSO_2 + xNO
\]

\[
+ \frac{y - x}{2}N_2 + \frac{m - k}{2}H_2O
\]

(1)

In the heterogeneous reaction zone, C is converted to CO, Cl to HCl and the remaining hydrogen to water. Nitrogen is converted in part to \(N_2\) and in part to NO. The split factor \(x = \psi_{NO_y}\) is determined using the Bowman formula [2] for the gas-solid heterogeneous combustion (for details see Ref. [3]). According with this theory the NO formation is enhanced at high temperature and oxygen excess.

The homogeneous section of the primary kiln chamber was sketched as a continuous stirred tank reactor (CSTR) where the following reactions take place:

## Page 3

2.2. Postcombustion chamber

The postcombustion chamber was sketched as a sequence of three CSTRs with decreasing temperature profile (see Fig. 2). For each CSTR the reaction scheme and the corresponding reaction rates are exactly the same as for the aforementioned homogeneous section of the primary kiln [Eqs. (2) and (3)].

However, a different relationship was adopted to evaluate the NO production in the auxiliary burner that keeps the specified temperature constant. The correlation was taken from the theory presented by Westernberg [4] which refers to premixed flames. In particular such theory is based on a radicalic reaction scheme and it supplies a kinetic equation which defines, as an asymptotic value, the NO concentration corresponding to the equilibrium conditions at the specified combustion temperature: where:

\[\frac{dY}{dt} = \frac{M}{2} \cdot \left( \frac{1 - Y^2}{1 + C \cdot Y} \right) \quad \text{where:} \quad Y = C_{\text{NO}} / C_{\text{NO}}^{\text{eq}} \quad (8)\]

\[C = \frac{k_{-1} \cdot K_{\text{NO}}^{\text{eq}} \cdot (C_{\text{N}_2})^{0.5}}{k_2 \cdot \left( C_{\text{O}_2}^{\text{eq}} \right)^0 \cdot \left( 1 + k_3 \cdot C_{\text{OH}^*} / \left( k_2 \cdot C_{\text{O}_2}^{\text{eq}} \right) \right)} \quad (9)\]

\[M = \frac{4 \cdot k_1 \cdot K_{\text{O}_2}^{\text{eq}} \cdot K_{\text{O}_2}^{\text{eq}} \cdot (C_{\text{N}_2})^{0.5}}{K_{\text{NO}}^{\text{eq}} \cdot (R \cdot T)} \quad (10)\]

For the kinetic constants expression see Ref. [3]. The Westernberg's reaction scheme considers also CO reactions together with NO. For the radiative section of the boiler, where the temperatures are sufficiently high, the kinetic scheme can be defined similarly to the previous ones.

2.3. DeNOₓ section

The final zone is designed for the reduction of nitrogen oxides produced in the combustion units of the plant.

Industrially such reduction is often realized with the help of catalysts. In this case the catalyst is a V₂O₅-WO₃.

Fig. 1. Fluid dynamic scheme of the drums kiln. Fig. 2. Fluid dynamic scheme of the postcombustion chamber.

## Page 4

system supported on \(\text{TiO}_2\) arranged in a monolith honeycomb structure. This kind of catalysts exhibit high \(\text{DeNO}_x\) activity, good stability and relatively low activity in the oxidation of \(\text{SO}_2\) present in the flue gases [5].

The operative temperature range is usually 290–350°C. Below these temperatures the catalytic activity is not satisfactory.

As aforementioned, the \(\text{NO}_x\) reduction section comprises a burner that supports the preheating of the smokes to a temperature at which the catalyst is active. Preheating the inlet smokes with the outlet ones in not sufficient; the burner is therefore fed with \(\text{CH}_4\) and air.

From an economic point of view the SCR section is a key unit in the plant: the costs for the fuel are very high; in the municipal plant we considered the fuel flowrate is about 100–200 \(\text{Nm}^3/\text{h}\) (around 8–10% of the total energy input from the waste) and, for a process optimization, it is desired to burn the smallest amount of fuel while keeping as good as possible the performances of the reactive system.

In order to obtain a satisfactory model of the catalyzed kinetics several literature works were adopted as reference and a model that considers the \(\text{DeNO}_x\) reaction together with the \(\text{SO}_2\) oxidation was developed. Such reactions are strictly correlated.

The following reactions were adopted:

\[
4\text{NO} + 4\text{NH}_3 + \text{O}_2 \rightarrow 4\text{N}_2 + 6\text{H}_2\text{O} \tag{11}
\]

\[
6\text{NO}_2 + 8\text{NH}_3 \rightarrow 7\text{N}_2 + 12\text{H}_2\text{O} \tag{12}
\]

\[
\text{SO}_2 + 1/2\text{O}_2 \rightarrow \text{SO}_3 \tag{13}
\]

The SCR reactor model relies on some simplifying assumptions [6]:

- operating conditions are identical within all monolith channels
- the reactor is isothermal because of the high dilution of the reactants
- axial mass diffusion is negligible if compared to the convective term
- fully developed laminar flow is assumed in the monolith channels
- \(\text{O}_2\) and \(\text{H}_2\text{O}\) concentration are virtually constant throughout the reactor due to their large excess.

The transport of \(\text{NO}\) and \(\text{NH}_3\) from the gas phase to the surface of the catalyst is evaluated according to the analogy with the corresponding heat transfer problem, namely the Graetz–Nusselt formulation at constant wall temperature.

Experimentally the \(\text{SO}_2\) oxidation occurs in the whole catalytic volume; under SCR conditions the limiting stage in \(\text{SO}_2\) oxidation is the chemical reaction to due its very slow rate.

The rate expression adopted is [6]:

\[
R_{\text{SO}_2} = \frac{(k_1 \cdot c_{\text{SO}_2} \cdot c_{\text{SO}_3} \cdot (1 + b \cdot c_{\text{NO}}))}{\left(1 + k_2 \cdot c_{\text{SO}_3} + k_3 \cdot c_{\text{SO}_2} \cdot c_{\text{SO}_3} + k_4 \cdot c_{\text{SO}_3} \cdot c_{\text{H}_2\text{O}} + k_5 \cdot c_{\text{SO}_3} \cdot c_{\text{NH}_3} + k_6 \cdot c_{\text{SO}_2} \cdot c_{\text{SO}_3} / \sqrt{c_{\text{O}_2}}\right)} \tag{14}
\]

where:

\[
\begin{align*}
k_1 &= 7.97 \times 10^9 \text{ (cm}^3/\text{mol s)} \\
k_3 &= 2.06 \times 10^{18} \text{ (cm}^6/\text{mol}^2) \\
k_5 &= 4.28 \times 10^{19} \text{ (cm}^9/\text{mol}^2) \\
k_2 &= 5.36 \times 10^8 \text{ (cm}^3/\text{mol)} \\
k_4 &= 9.39 \times 10^{18} \text{ (cm}^15/\text{mol}^2) \\
k_6 &= 1.14 \times 10^{14} \text{ (cm}^4.5/\text{mol}^1.5) \\
b &= 1.71 \text{ (cm}^3/\text{mol)}
\end{align*}
\]

As far as the \(R_{\text{SO}_2}\) expression is concerned, we can observe that the variable order with respect to \(\text{SO}_2\) is approximately one at low \(\text{SO}_2\) concentrations while decreases when increasing \(c_{\text{SO}_2}\); water and ammonia have an inhibiting action; \(\text{NO}\) plays a slightly promoting effect.

\(\text{DeNO}_x\) reaction is limited by the intraparticle diffusion rate.

With reference to the \(\text{SO}_2\) rate expression, the oxidation reaction rate depends on the \(\text{NO}_x\) concentration so that the two rate expressions must be integrated together along the catalyst thickness. For the model adopted it can be considered that the \(\text{NO}_x\) reacts as \(\text{NO}\) so that the reaction we refer to is Eq. (11).

The \(\text{DeNO}_x\) reaction rate when the limiting stage is the chemical reaction [7] is:

\[
R_{\text{NO}} = k_{\text{NO}} \cdot c_{\text{NO}} \cdot \frac{K_{\text{NH}_3} \cdot c_{\text{NH}_3}}{1 + K_{\text{NH}_3} \cdot c_{\text{NH}_3}} \tag{15}
\]

where \(K_{\text{NH}_3}\) is the ammonia adsorption constant, its value depends on the catalyst type. We assumed:

\[
K_{\text{NH}_3}^* = 1000
\]

where:

\[
\begin{align*}
K_{\text{NH}_3}^* &= K_{\text{NH}_3} \cdot c_{\text{NO},b}^0 \\
c_{\text{NO},b}^0 &= \text{NO}_x \text{ concentration in the inlet gas phase.}
\end{align*}
\]

For the kinetic constant we used the following value:

\[
k_{\text{NO}} = 9.14 \times 10^4 A_s \text{ s}^{-1}
\]

where:

\[
A_s = 1.64 \times 10^6 \text{ (cm}^2/\text{cm}^3) \text{ catalyst surface area.}
\]

The kinetic expression order is one under asymptotic conditions, i.e.: and \(K_{\text{NH}_3} \cdot c_{\text{NH}_3} \ll 1\) and \(K_{\text{NH}_3} \cdot c_{\text{NH}_3} \gg 1\).

## Page 5

These are typical operating conditions of large excess or lack of ammonia.

For such asymptotic conditions the intraporous concentration profiles are:

\[
c_{\text{NO}}(x) = c_{\text{NO, w}} \cdot \frac{\cosh(\phi_{\text{NO}} \cdot x / h_p)}{\cosh \phi_{\text{NO}}} \tag{16}
\]

\[
c_{\text{NH}_3}(x) = c_{\text{NH}_3, \text{w}} \cdot \frac{\cosh(\phi_{\text{NH}_3} \cdot x / h_p)}{\cosh \phi_{\text{NH}_3}} \tag{17}
\]

where \( c_{\text{NO}}, c_{\text{NH}_3} \) are the concentrations (kmol/m\(^3\)) that are function of the \( x \) catalyst thickness coordinate which has its origin at the gas phase-catalytic wall interface; \( h_p \) is the catalyst wall thickness and \( \phi_{\text{NO}} \) and \( \phi_{\text{NH}_3} \) are the Thiele moduli defined by:

\[
\phi_{\text{NO}}^2 = \frac{h_p^2 \cdot R_{\text{NO, W}}}{D_{e, \text{NO}} \cdot c_{\text{NO, W}}} \tag{18}
\]

\[
\phi_{\text{NH}_3}^2 = \frac{h_p^2 \cdot R_{\text{NH}_3, \text{W}}}{D_{e, \text{NH}_3} \cdot c_{\text{NH}_3, \text{W}}} \tag{19}
\]

\( R_{i, w} \) represents the \( i \) component rate of reduction on the catalyst surface, which is function of the surface concentrations of the components; \( D_{e, i} \) is the effective diffusivity of component \( i \) in m\(^2\)/s; where [8]:

\[
D_{e, \text{NO}} = 2.2 \times 10^{-2} \text{ (cm}^2/\text{s)} \\
D_{e, \text{NH}_3} = 2.7 \times 10^{-2} \text{ (cm}^2/\text{s})
\]

These expressions are derived from the stationary diffusion with first order reaction theory, under the hypothesis of isothermal conditions, in terms of an integration of the equation in the simplified case of a plain surface (it is, in fact, possible, to approximate the catalyst wall in this way).

For the intermediate situation the intraporous concentration profile can be determined by a suitable interpolation of the two asymptotic solutions. Furthermore the surface concentrations are related to the indefinite material balance of NO and \( \text{NH}_3 \) across the gas phase and the catalytic surface:

\[
k_y \cdot \left( y_i^{(s)} - y_i \right) \cdot S^{(m)} = R_{i, \text{eff}} \cdot V_{\text{reax}} \tag{20}
\]

where:

\[
\begin{align*}
k_y &= \text{gas-solid mass coefficient (kmol/m}^2 \text{ s)} \\
y_i^{(s)} &= \text{mole fraction of component } i \text{ on catalyst surface (interface between the two phases)} \\
S^{(m)} &= \text{specific mass transfer surface (m}^2/\text{m)} \\
R_{i, \text{eff}} &= \text{effective reaction rate for component } i \\
&\quad \text{referred to catalyst volume (kmol/m}^3 \text{ s)} \\
V_{\text{reax}} &= \text{reaction volume referred to length (m}^3/\text{m)}
\end{align*}
\]

The equation for the gas-solid mass coefficient was taken from the Graetz-Nusselt formulation in the case of constant wall temperature:

\[
Sh = 2.977 + 8.827 \cdot (1000 \cdot z^*)^{-0.545} \cdot \exp(-48.2 \cdot z^*) \tag{21}
\]

where: \( z^* = \frac{(z \cdot D_{e, \text{NO}})}{(u_{\text{AV}} \cdot d_i^2)} \) is the dimensionless axial coordinate, \( z \) is the axial coordinate, \( d_i \) is the hydraulic diameter of a reactor channel (m) and \( u_{\text{AV}} \) is the average flow velocity (m/s).

From Sherwood number expression the gas-solid mass transfer coefficient can be calculated as follows:

\[
Sh = \frac{k_c \cdot d_i}{D_{e, \text{NO}}} \tag{22}
\]

\[
k_y = k_c \cdot c_{\text{TOT}} \tag{23}
\]

where \( c_{\text{TOT}} \) is the total concentration (kmol/m\(^3\)). Usually, in the industrial plants these reactors operate in defect of ammonia in order not to have it in the outlet gases.

The reactor was represented by means of a number of parallel PFRs (the single channels). The concentration profile can be studied in a single channel since it is the same as in each of the other ones.

At every step of integration the components intraporous concentration profile was integrated in order to evaluate the effective reaction rate.

To adequately fit the reactor behavior a corrective factor of the intraporous reaction rate profile was introduced in the model; it is necessary to fit all the situations in which the model hypotheses are not verified (non stationary condition, catalyst fouling, non uniform temperature profile).

The corrective factor proposed is:

\[
r_{\text{eff}} = r_{\text{calc}} \cdot f_c \tag{24}
\]

\[
\begin{align*}
r_{\text{eff}} &= \text{effective reaction rate in the model} \\
r_{\text{calc}} &= \text{calculated reaction rate without corrective factor} \\
f_c &= \text{DeNO}_x \text{ catalyst efficiency corrective factor.}
\end{align*}
\]

This adaptive factor was derived by means of the data reconciliation procedure.

The mass balance for the single component is:

\[
\frac{dn_i}{dV} = R_{\text{eff}, i} \cdot \frac{1 - \alpha}{\alpha} \tag{25}
\]

where \( \alpha \) is the void fraction, \( n_i \) the mole flow rate of component \( i \), \( R_{\text{eff}, i} \) the effective reaction rate for component

## Page 6

i referred to the catalyst volume, and \(dV\) is referred to the reactor volume.

The \(R_{\text{eff},i}\) (component production rate) and \(r_{\text{eff},j}\) (reaction rate) are related as follows:

\[
R_{\text{eff},i} = \sum_{j=1}^{N_R} v_{ij} \cdot r_{\text{eff},j} \tag{26}
\]

where \(v_{ij}\) is the stoichiometric coefficient for component \(i\) in \(j\) reaction. Since:

\[
n_i = y_i \cdot F \text{ and } \frac{dF}{dz} = \frac{r_{\text{eff},1}}{4} - \frac{r_{\text{eff},2}}{2} \tag{27}
\]

where:

\[
\begin{align*}
y_i &= \text{mole fraction of component } i \\
F &= \text{mole flow rate} \\
r_{\text{eff},1}, r_{\text{eff},2} &= \text{effective rate for reactions (11) and (13)}
\end{align*}
\]

the final differential equation for mass balance is:

\[
\frac{dy_i}{dz} = \frac{A_{\text{TOT}}}{Q \cdot c_{\text{TOT}}} \cdot (1 - \alpha) \cdot R_{\text{eff},i} - \frac{y_i}{Q \cdot c_{\text{TOT}}} \cdot \left( \frac{r_{\text{eff},1}}{4} - \frac{r_{\text{eff},2}}{2} \right) \tag{28}
\]

\[
\begin{align*}
A_{\text{TOT}} &= \text{reactor cross section (m}^2\text{)} \\
Q &= \text{volumetric flow rate (m}^3\text{/s)} \\
c_{\text{TOT}} &= \text{total concentration in the gas phase bulk (kmol/m}^3\text{)}
\end{align*}
\]

Due to the absence of interphase and intraphase gradients, the \(SO_2\) and \(SO_3\) concentrations can be regarded as constant over each monolith cross section, whilst the \(NO_x\) and \(NH_3\) are subject to the diffusion rate. The reaction efficiency increases with increasing operating temperature; between 300 and 350°C the conversion is usually satisfactory as shown in Fig. 3. Over 350°C the conversion as an asymptotic behavior which does not justify any further increase.

Fig. 3 shows two different process simulations; the smokes flowrate is 67,000 kg/h with 380 mg/Nm\(^3\) inlet nitrogen oxides; in case (a) the ammonia solution flow rate is 75 kg/h, whilst in case (b) it is 30 kg/h. These situations are asymptotic and representative of large excess and lack of ammonia. The conversion is slightly lower in case (b) but the qualitative trend results to be the same. The ammonia adsorption kinetics has not a significant dependence from the ammonia excess.

In Fig. 4 we can observe the amount of \(NO_x\) through the catalytic bed. In this simulation the operating temperature was 330°C and the inlet \(NO_x\) concentration was 390 mg/Nm\(^3\); the conversion was about 96%.

In order to evaluate the reliability of the adopted model, the predicted emissions values were compared with the experimental data of a whole operating day (Fig. 5). The results are very satisfying, the remaining difference between the model and the experimental data are fitted by the reconciliation procedure that evaluates the corrective factor \(f_c\) [Eq. (24)] for each set of analyzed data. It must be underlined that the calculated data reported in the Fig. 5 correspond to a corrective factor equal to 1. This confirm the reliability of the adopted global model which is able to follow qualitatively but also quantitatively the \(NO_x\) emission. Therefore, the corrective factor is used only to match exactly the experimental data but it is evident that it is taking care only minor effects.

3. Data reconciliation and gross-error detection

The problem of data reconciliation can be simply stated as the situation in which all measurements are subject to normal experimental errors and the problem is how to extract best estimates of stream and process conditions from apparently conflicting observations.

Fig. 3. \(NO_x\) conversion at different temperatures. Fig. 4. \(NO_x\) concentration along catalytic bed.

## Page 7

package able to perform simulations of the plant with a resulting consistent set of output data for material and thermal balances of each unit and for connections between units. These models require some computation efforts, but they allow to perform the reconciliation with a smaller set of measurements and with a complete description of the real process.

The approach here adopted to solve data reconciliation is a black-box model with convergence for the simulator within the inner loop, and convergence for the minimization problem within the outer loop: the main reason of this choice is strictly related to the availability of a tested steady-state process simulator, based on a sequential modular type, which makes use of robust and efficient internal convergence algorithms. The process variables involved can be classified as follows:

- measured variables: validation will be performed according to this set;
- “constant” variables: confidence on these values is very high and no validation is needed;
- unmeasured variables: this set defines some of the degrees of freedom available to minimize the objective function.

The first problem which must be considered is the redundancy, i.e. the difference between the number of available measurements and the number of degrees of freedom:

\[
R = NY - NPAR \tag{30}
\]

where \( R \) is the redundancy, \( NY \) is the number of measured variables and \( NPAR \) is the number of degrees of freedom.

Using a small set of measurements it must be taken into account that reconciliation is possible only with positive redundancy: otherwise the problem is under-constrained with an infinite number of possible solutions. If the previous conditions are satisfied, the solution of the reconciliation problem (limiting the attention to coaptation and model identification) is the minimization of an objective function, like in a general nonlinear regression, in which the parameters to be estimated are the activated degrees of freedom. This is performed by using a regression algorithm where two important steps can be underlined:

- identification of the search direction for minimizing the objective function with the Newton–Gauss algorithm. All the variables are approximated by a linear expression:

\[
y_t = y_{t_0} + \sum_{k=1}^{NPAR} \left( \frac{\delta y_t}{\delta x_k} \right) \Delta x_k \tag{31}
\]

where \( x \) is the vector of degrees of freedom.

Fig. 5. Output values from the model (line) compared with the experimental data (points).

However, in most operating processes, not all the variables are measured. They can be evaluated on the basis of the measured process data. This problem can be termed coaptation [9].

Moreover, in most industrial applications, the reconciliation procedure has been also adopted for model identification with the aim to determine the correct values of “phenomenological tuning factors” available inside the mathematical model in order to achieve a better description of the real process behavior. Finally, gross errors may occur as a result of defective measurements or out-of-tune instruments, leaks, fouling, etc. [10]. Isolation and identification of such gross errors is valuable not only because they directly affect all the possible reconciliation procedures, but also for scheduling equipment and instrument maintenance. All the previous definitions can be mathematically formulated as a minimization problem, where the objective function is represented by the sum of squares of the differences between calculated and measured variable values, weighted by an estimate of the measurement scattering. The formulation most commonly used [11,12] is the following:

\[
\text{Min} \left( F = \sum_{i=1}^{NY} \frac{(y_i(t) - y_s(t))^2}{s^2(t)} \right) \tag{29}
\]

where:

- \( F \) is the objective function;
- \( y_i(t) \) is the computed value of the \( i \)th variable;
- \( y_s(t) \) is the experimental value obtained from the statistical analysis;
- \( s^2(t) \) is the estimate of the \( i \)th variable variance;
- \( NY \) is the number of the active variables in the reconciliation problem.

The reconciliation procedure is a general nonlinear problem, because of the mathematical models available for each unit. As a matter of fact, the proposed procedure is based on phenomenological models implemented in a

## Page 8

The solution of the minimization problem becomes:

\[
X = \begin{bmatrix} \frac{\partial y_1(1)}{\partial x_1} & \cdots & \frac{\partial y_1(1)}{\partial x_{\text{NPAR}}} \\ \vdots & \ddots & \vdots \\ \frac{\partial y_t(NY)}{\partial x_1} & \cdots & \frac{\partial y_t(NY)}{\partial x_{\text{NPAR}}} \end{bmatrix} \tag{32}
\]

\[
E = \begin{bmatrix} y_s(1) - y_t(1) \\ \vdots \\ y_s(NY) - y_t(NY) \end{bmatrix} \tag{33}
\]

\[
(X^T X) \Delta x = (X^T E) \tag{34}
\]

where \( X \) is the matrix of the first derivatives of the variables (at the \( n \)th iteration) and \( y_i(t) \) is the value of the \( i \)th variable at the previous estimation [13].

- Search in the found direction by mean of the golden section rule to reach the monodimensional optimum. This search uses step-lengths calculated with the equation:

\[
\tau^2 - \tau - 1 = 0 \tag{35}
\]

(where \( \tau \) represents the ratio between two successive step sizes) to perform an efficient exploration for the minimum.

Independently from the convergence criteria adopted, the reconciliation problem is the minimization of the objective function, which is generally affected by the scale factor of the function, and by the corresponding weights introduced for each measured variable. So, the objective function value is actually used just to find the search direction and to verify the improvements, but the convergence criterion is set to be the difference between calculated and measured values. If this check is satisfied, i.e. maximum difference is smaller than a specified value, convergence is reached, otherwise, all the data can be processed with a statistical analysis to check occurrence of gross errors and internal inconsistencies of experimental data which may be outside of the normal instruments accuracy.

The reconciliation problem can be formulated as reported in Eq. (29) with a solution procedure that should match the specified measures through a sequence of model simulations. Computations are based on some inlet streams, which are known, plus a set of degrees of freedom related to inlet waste stream and to the model structure, namely:

- inlet waste flow rate
- ash mass fraction
- \( \text{H}_2\text{O} \) mass fraction
- Cl mass fraction
- N mass fraction
- air leakage
- ash mass fraction
- \( \text{H}_2\text{O} \) mass fraction
- ash mass fraction
- inlet scrubbing flow rate
- outlet postcombustion temperature
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet postcombustion CO concentration
- outlet scrubbing flow rate
- outlet

## Page 9

Step 9 outlet postcombustion temperature outlet postcombustion \(O_2\) concentration inlet scrubbing flow rate outlet scrubbing \(O_2\) concentration outlet postcombustion CO concentration outlet scrubbing HCl concentration outlet scrubbing \(SO_2\) concentration outlet scrubbing NO concentration

\[
\begin{align*}
\text{H}_2\text{O mass fraction} & \quad \text{ash mass fraction} \\
\text{inlet waste flow rate} & \quad \text{air leakage} \\
\text{by-pass flow} & \quad \text{Cl mass fraction} \\
\text{S mass fraction} & \quad \text{N mass fraction}
\end{align*}
\]

where each subproblem remains zero redundant but with an easier solution path so reducing the required computational time. A comparison between the results obtained by a global reconciliation and a parametric reconciliation procedure is reported, for some variables, in Figs. 6-8. The results clearly show that the global reconciliation, after a large number of plant simulations, does not achieve the final solution. Conversely, the parametric reconciliation is robust and faster so matching the specifications for an efficient on-line tool. Although the parametric reconciliation and the continuation method applied to the solution of an ordinary differential equation are substantially different, they both try to achieve the same objective: to reach the final solution through a progressive and guided route. In this sense the parametric reconciliation increases the robustness of the mathematical algorithm, converging step by step to the final solution through a more physical approach.

Moreover, to underline the importance of the internal model parameters, in Fig. 9 is reported the waste characterization, along time, obtained by the algorithm described above. The experimental information available seems to confirm the reliability of the model adopted. It should be noted that the experimental values reported in Fig. 9 correspond to batches of waste weighted each hour but the feeder is continuous and the waste very heterogeneous, therefore a better evaluation of the waste flowrate is the average of the computed values across 1 h or more. The comparison between the curves reported must be performed in terms of average.

4. Optimization

When approaching an optimization problem there are several key points that must be addressed, namely:

- decisional variables (degrees of freedom)
- constraints (equality, inequality and upper and lower limits)
- objective function
- optimization algorithm.

For an incineration plant the objective function can be defined as the maximum profit for time unit and evaluated by the sum of the main incomes (treated waste, produced steam) and costs (reactants for pollutants reduction, fuel for auxiliary burners, etc.). It can be formulated as follows:

\[
F_{\text{obj}} = \sum_{i=1}^{NI} w_i \cdot c_i - \sum_{j=1}^{NC} w_j \cdot c_j \tag{36}
\]

where \(NI\) is the total number of incomes, \(NC\) the total number of costs, \(w_i, w_j\) the amounts and \(c_i, c_j\) incomes/costs units.

Such a function gives a simple definition of the search direction but an infinite number of solutions can be

Fig. 6. \(NO_x\) reconciliation: (a) global procedure, (b) parametric procedure.

## Page 10

determined as a function of different values of the degrees of freedom. However, the large number of operating and legal constraints gives rise to a well bounded search domain where the optimal solution is often the same even starting from an initial point outside of the boundaries. The right choice of the constraints is responsible for the improvement of the process behavior and, at the same time, it makes easier the solution of the optimization problem.

Fig. 10 shows the \(\text{DeNO}_x\) section of the examined plant. Flue gases, coming from the wet scrubbing system, are first heated by low pressure steam and then, through a very large exchanger, they allow a significant heat recovery from the reactor outlet stream. However, the temperature achieved (around \(250-280^\circ \text{C}\)) cannot be considered the optimal one to ensure the emission limits. Therefore, a direct heating system is adopted to reach an average temperature of \(300-310^\circ \text{C}\). Unfortunately this action requires a large amount of auxiliary fuel which represents a cost. Table 1 shows the schematic representation of the optimization problem.

For every degree of freedom there is a search domain to be defined in order to avoid the algorithm to find physically non-correct solutions. Such domains are chosen both on the basis of technical and operating considerations.

Focusing the attention on the SCR section, the degrees of freedom should be the ammonia and the fuel flowrates (together with the other decisional variables of the plant that indirectly influence the operating conditions in this section such as the waste inlet stream and the total air flowrate). In effect the real degree of freedom bound to the SCR zone is the fuel flowrate.

On the contrary the ammonia stream is deduced from the \(\text{NO}_x\) content, simulated during the optimization procedure. In this sense we can speak of model based.

## Page 11

control. In other words: the reconciliation tool identifies the nitrogen content in the waste so that the consequent optimization procedure can evaluate the amount of \(\text{NO}_x\) produced in the hot section of the plant; consequently the ammonia solution flowrate is assigned as the 95% of the stoichiometric value in order to avoid significant amounts of \(\text{NH}_3\) in the outlet gas.

On the other hand the SCR constraints are: the \(\text{DeNO}_x\) operating temperature, the \(\text{NO}_x\) emissions, outlet ammonia concentration. They, obviously, are legal and operating constraints:

- for optimal performance and economic optimization the inlet reactor temperature must lay between \(290-310^\circ \text{C}\) [it cannot be below \(250^\circ \text{C}\) to avoid \((\text{NH}_4)_2\text{SO}_4\) deposition];
- the outlet ammonia concentration must be smaller than \(5 \text{mg/Nm}^3\).
- the \(\text{NO}_x\) emissions have been fixed below the legal constraint \((25 \text{mg/Nm}^3)\).

The optimization algorithm adopted is the Successive Quadratic Programming (SQP); it is one of the most recent optimization techniques proposed for the minimization of a non-linear function with non-linear constraints. It performs a quadratic approximation of the objective function and an iterative linearization of the active constraints. For more details we recommend the specific literature on the subject [14-17].

4.1. Results

The optimization tool has a global supervisory task. If all the constraints are satisfied the algorithm moves the plant towards the maximum point. If different working conditions are required by the active constraints or the degrees of freedom domain, it is able to drive the plant to a new operating point.

For the \(\text{DeNO}_x\) section this means that if all the variables are within the legal and operating constraints, the optimization objective is to reduce the plant costs. On the contrary if this condition is not satisfied the algorithm advantages the process optimization with respect to the economic one. In the following some results are presented to support these considerations.

Figs. 11 and 12 show the behavior of the optimization tool in two alternative conditions. In the first one (Fig. 11) a classical situation is reported where the supervisory system is able to achieve a better operating point by increasing the objective function. As a matter of facts, starting at high operating temperature and low value of \(\text{NO}_x\) emission, the optimizer, through few steps, reduces the fuel consumption, therefore decreasing the temperature while increasing the \(\text{NO}_x\) concentration in the outlet flue gas to the upper limit. At the same time, Fig. 11(c) and (f) show that the algorithm

## Page 12

defines also an increase in the waste and steam flow-rates. Consequently, the negligible price to be paid is a small increase of the \(\text{NH}_3\) consumption.

A second set of results is reported in Fig. 12 which corresponds to a “high” starting point where the outlet \(\text{NO}_x\) concentration exceeds the upper limit, the steam production is maximum and the \(\text{DeNO}_x\) inlet temperature is around the lower limit. As reported in Fig. 12(a) and (e), the optimization algorithm defines a reduction of the waste flow rate and an increase of the fuel consumption. This variation is obviously related to a decrease of the objective function but at the same time the operating point is forced to stay within the constrained domain. As a matter of facts, initially the algorithm attempts to reduce the high \(\text{NO}_x\) concentration with an increased \(\text{DeNO}_x\) reaction temperature but since this action is not enough, the only option available, to reach the legal constraints, is to reduce the waste load and, consequently, the objective function. This is not a typical situation but a reliable supervisory control.

## Page 13

tool must be able to manage the plant behavior also in such boundary conditions.

5. Conclusions

This paper presents an application of an on-line optimization tool used not only, but also, as supervisory control of the NO\(_x\) removal efficiency. In the algorithm structure, the waste feed rate is manipulated on the basis of the steam production through a conventional control system, plus a model based control tool, that anticipates the inverse response of the kiln (for more details see Ref. [18]). However, when the NO\(_x\) emission is higher (or it is predicted to be higher) than the legal limit and the SCR achieves the operating constraints, the waste flow rate can be reduced to match the environmental requirements. At the same time, when the NO\(_x\) emission is low, the SCR temperature can be reduced with a corresponding decrease of fuel consumption.

## Page 14

Moreover, the inferential evaluation of the nitrogen waste content plus the kinetic model available allow the exact amount of \(\text{NH}_3\) need to be predicted, so avoiding undesired ammonia sleep.

The model has been tested and verified on large municipal waste incineration plant and the results show a significant reduction, along time, of fuel consumption (objective function of the \(\text{DeNO}_x\) section); more details about model and confidence interval of the model predictions, applied to the overall plant, are reported elsewhere [1,3,18].

On the basis of the several experimental observations it can be concluded that the use of such supervisory control system, plus a direct model based control of the ammonia flowrate, allows the steam production to be maintained compatible with emission limits and operating constraints.

Acknowledgements

The authors wish to thank the Amministrazione Provinciale di Bolzano and Snamprogetti for their availability, cooperation and support.

References

[1] Rovaglio M, Manca D, Biardi G. Dynamic modeling of waste incineration plants with rotary kilns comparisons between experimental and simulation data. Chem. Eng. Science 1998;53(15):2727-42.
[2] Bowman CT. Kinetics of pollutant formation and destruction in combustion. Prog Energy Comb Sci 1975;1:33-42.
[3] Rovaglio M, Manca D. Reconciliation and model identification as a first step for on-line optimization of incineration processes. IT3 Proceedings, San Francisco, CA, 1997;661-8.
[4] Westemberg AA. Kinetics of NO and CO in lean, premixed hydrocarbon-air flames. Comb Sci Eng Tech 1971;4:59-64.
[5] Forzatti P, Lietti L. Recent advances in de-\( \text{NO}_x \)ing catalysis for stationary applications. Heterogeneous Chemistry Reviews 1996;3:33-51.
[6] Tronconi E, Forzatti P, Gomez Martin JP, Malloggi S. Selective catalytic removal of \( \text{NO}_x \): a mathematical model for design of catalyst and reactor. Chem Eng Science 1992;47(9-11):2401-6.
[7] Tronconi E, Beretta A, Elmi AS, Forzatti P. A complete model of SCR monolith reactors for the analysis of interacting \( \text{NO}_x \) reduction and \( \text{SO}_2 \) oxidation reactions. Chem Eng Science 1994;49(24):4277-87.
[8] Svachula J, Ferlazzo N, Forzatti P, Tronconi E. Selective reduction of \( \text{NO}_x \) by \( \text{HN}_3 \) over honeycomb de-\( \text{NO}_x \)ing catalysts. Ind Eng Chem Res 1993;32:1053-60.
[9] Mah RSH, Stanley GM, Downing DM. Reconciliation and rectification of process flow and inventory data. Ind Eng Chem Res, Process Des Dev 1976;15:175-83.
[10] Heyen G, Kalitventzeff B. Process optimization and data-reconciliation. Lecture notes from Phase equilibria and process simulation and design. EEC summer school, Lyngby DTH, Denmark, 9-20 Aug 1993.
[11] Crowe CM, Garcia Campos YA, Hrymak A. Reconciliation of process flow rates by matrix projection: part I—the linear case. AIChE Journal 1983;29:881-8.
[12] Crowe CM. Reconciliation of process flow rates by matrix projection: part II—the nonlinear case. AIChE Journal 1986;32:616-23.
[13] Hosten LH, Froment GF. In: Catalysis science and technology, Anderson, JR and Boudart, M., editors, vol. 2. Berlin: Springer, 1981.
[14] Biegler LT, Grossman IE, Westemberg AW. A note on approximation techniques used for process optimization. Comp Chem Eng 1985;9201-6.
[15] Biegler LT, Huges RR. Feasible path optimization with sequential modular simulators. Comp Chem Eng 1985;9:379-94.
[16] Box MJ. A new method of constrained optimization and a comparison with other methods. Comp Journal 1965;8:42-51.
[17] Kisala TP, Trevino-Lozano RA, Boston JF, Britt HI, Evans LB. Sequential modular and simultaneous modular strategies for process flowsheet optimization. Comp Chem Eng 1987;11:567-79.
[18] Manca D, Rovaglio M, Pazzaglia G, Serafini G. Dynamic modeling and control of incineration plants: Inverse response compensation and optimal control for energy production. Comp Chem Eng, 1998;22(12):1879-96.

