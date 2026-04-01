## Page 1

Low-temperature oxidation pathways are critical to thermal incineration of PFAS-laden materials

Rodger E. Cornell\textsuperscript{a,b, *}, Michael P. Burke\textsuperscript{c,d,e}

\textsuperscript{a} US Army DEVCOM – Army Research Laboratory, Weapon Propulsion Sciences Branch, Aberdeen Proving Ground, MD 21005, United States
\textsuperscript{b} Department of Mechanical Engineering, Colorado School of Mines, Golden, CO 80401, United States
\textsuperscript{c} Department of Mechanical Engineering, Columbia University, New York, NY 10027, United States
\textsuperscript{d} Department of Chemical Engineering, Columbia University, New York, NY 10027, United States
\textsuperscript{e} Data Science Institute, Columbia University, New York, NY 10027, United States

A R T I C L E I N F O

Keywords:
PFAS
Chemical kinetics
Incineration
Combustion
Reactor

A B S T R A C T

With growing desire to destroy per- and poly-fluoroalkyl substances (PFAS) now known to be detrimental to human health, a sound understanding of fluorocarbon combustion chemistry is important to efficient thermal destruction within incinerators. While most fluorocarbon combustion models and the sets of reactions contained within them were originally developed for the high temperatures encountered in flame suppression applications, they have often been used to assess PFAS destruction in incinerators, which emphasize a lower range of temperatures. We present results that demonstrate that low-temperature fluorocarbon oxidation pathways—not yet known to play a role in fluorocarbon combustion—impact key incinerator performance metrics, including: PFAS surrogate mole fractions, products of incomplete destruction, and waste destruction efficiencies. The results further point to the utility of NO as a potential additive. The present results show the influence of these pathways for CF\textsubscript{3}O\textsubscript{2}, for which some data are available, but analogous pathways would also occur for other fluoralkylperoxy radicals, for which little is known. The results demonstrate the need for future work to identify and characterize low-temperature pathways more generally, consider such pathways in kinetic model development, and experimentally probe intermediate temperature conditions to better understand, design, and control thermal destruction technologies for improved PFAS management.

1. Introduction

Throughout the world, per- and poly-fluoroalkyl substances (PFAS) have seen widespread use across an astonishing range of applications that include firefighting foams, energetic materials and munition components, heat transfer fluids for semiconductor manufacturing, stain- and water-resistant coatings for active wear, and non-stick cookware and food packaging, among countless others (Shojaei et al., 2022; Dewapriya et al., 2023; Wallace et al., 2023). Due to their widespread use and long-lasting nature, PFAS – aptly coined “forever chemicals” – have been detected at significant concentrations in water, air, soil, food, animals, and humans that continue to increase at an alarming rate (Borthakur et al., 2021; Zhang et al., 2021; Lasee et al., 2022). It is now widely believed that PFAS exposure at elevated concentrations can lead to serious health complications in humans (e.g., reduced infant birth weights) – prompting efforts to both phase out their future use and safely dispose of PFAS-laden materials from prior uses.

A common approach to destroying PFAS (like many other hazardous wastes) is thermal destruction within incinerators (Altarawneh et al., 2022; Winchell et al., 2021), where the elevated temperatures and radicals produced during their co-combustion with hydrocarbon fuels and/or other wastes lead to the conversion of PFAS to HF and other compounds. In this regard, knowledge of the key reaction pathways – and associated predictive models – are of paramount importance in ensuring their efficient destruction with minimal formation of undesirable compounds (e.g. species that are highly toxic or have high global warming potential) over wide ranges of incinerator conditions (including variations in temperature and waste composition).

Essentially all combustion kinetic mechanisms for fluorocarbons to date find their basis in those developed for the evaluation of

\textsuperscript{*} Corresponding author at: U.S. Army DEVCOM – Army Research Laboratory, Weapon Propulsion Sciences Branch, Aberdeen Proving Ground, MD 21005, United States.
\textsuperscript{e-mail address: rodger.e.cornell.civ@army.mil (R.E. Cornell).}

https://doi.org/10.1016/j.hazl.2023.100100
Received 6 October 2023; Received in revised form 19 December 2023; Accepted 27 December 2023
Available online 30 December 2023
2666-9110/Published by Elsevier B.V. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

fluorocarbons as flame suppressants. Consequently, fluorocarbon combustion models have primarily been validated against experimental data from shock tubes (Takahashi et al., 1998; Yamamori et al., 1999; Yamamoto et al., 2005; Mathieu et al., 2023) and flames (Saso et al., 1998; Takahashi et al., 2019, 2020). Likewise, these models are primarily composed of high-temperature, flame-relevant kinetic pathways for fluorocarbon combustion, i.e. unimolecular decomposition reactions and abstraction reactions by radicals. Due to the burgeoning interest in PFAS destruction, there has been considerable recent literature focused on improving such mechanisms and, more specifically, the rate constants for the known reactions within them (Sharma et al., 2023; Burgess and Manion, 2021; Burgess et al., 2022a,b; Babushok et al., 2021a,b; Linteris and Babushok, 2020).

While these kinetic models were originally developed for high temperature flame suppression applications, they have often been used to assess PFAS destruction in incinerators (Tsang et al., 1998; Altarawneh et al., 2022; Narimani et al., 2022), which emphasize a lower range of temperatures (∼700–1400 K). At such temperatures, hydrocarbons are well known to engage in a very different set of low-temperature chemical pathways (Zádor et al., 2011; DeSain et al., 2003; Taatjes, 2006) involving oxygen addition to alkyl radicals (R)

\[
R + O_2 \leftrightarrow RO_2 \tag{R1}
\]

to form alkylperoxy radicals (RO₂), which can lead to an internal H abstraction (whose fluorocarbon counterpart would be energetically unfavorable – at least for internal F abstraction, owing to the very strong C-F bond), self-reaction, and/or cross-reaction with other RO₂, e.g.

\[
RO_2 + RO_2 \leftrightarrow RO + RO_2 \tag{RII}
\]

Interestingly, while low-temperature fluorocarbon oxidation pathways are known to be important to atmospheric chemistry (Burkholder et al., 2020; Atkinson et al., 1989, 2007), they are not included within present fluorocarbon combustion models, even though they are likely important to the intermediate temperature ranges encountered in incinerators based on analogous low-temperature hydrocarbon oxidation pathways known to be critical to combustion behavior.

Furthermore, within the context of hydrocarbon combustion, the mediating radicals in this low-temperature sequence are known Dagaut and Nicolle (2005) to provide a means of coupling with NOₓ kinetics via the (typically barrierless) radical-radical reactions

\[
RO_2 + NO \leftrightarrow RO + NO_2 \tag{RIII}
\]

\[
R + NO_2 \leftrightarrow RO + NO \tag{RIV}
\]

which effectively catalyze the conversion of R to RO. This sequence, and coupling with NOₓ kinetics in general, could be important to PFAS evolution in incinerators given that NOₓ can be formed during combustion of any fuel in air and could reach high fractions when nitrogen is a co-occurring element in the waste stream or plasma is used to enhance the destruction process. For context, nitrogen-containing PFAS have been found near AFFF testing sites Barzen-Hanson et al. (2017) and PFAS-laden materials may comprise nitrogen compounds in the form of fertilizers on agricultural lands, unexploded ordinance on military sites, or synthetic fabrics in clothing and protective equipment. Likewise, based on our results shown below, this catalytic NOₓ sequence points to the potential value of NOₓ as a promising waste stream additive. While such reactions are known to be important in atmospheric chemistry and electronics fabrication, interactions of fluorinated compounds with NOₓ have apparently not been considered previously within the context of PFAS incineration.

Therefore, the objective of the present work is to provide a first study on the role of these low-temperature fluorocarbon oxidation pathways in PFAS incineration and the role of their mediating RO₂ radicals in coupling with NOₓ. In particular, this study focuses on the role of pathways mediated by CF₃O₂ as a case study, for which limited kinetic data are available (despite its exclusion from fluorocarbon combustion mechanisms).

2. Simulation methods

Simulations Goodwin et al. (2022) were conducted for models without ('nominal') and with ('modified') the CF₃O₂ reaction set presented in Table 1. Both models were assembled by combining the CFHO model of Babushok et al. (2021b) and Burgess et al. (2022b) with the CHNO model of Glarborg et al. (2018). The influence of CF₃O₂ kinetics and NOₓ addition was explored using plug flow reactor simulations representative of incinerators (similar to prior work on incinerator kinetics (Tsang et al., 1998; Babushok et al., 1995)). Analogous perfectly stirred reactor simulations were also performed, but those results are not shown here as they exhibited similar trends. For simplicity and clarity, equivalence ratios were calculated assuming the fuel was 100% C₂H₆ – 10% of each resulting fuel mole fraction was then replaced with an equivalent number of CHF₃ moles.

3. Results and discussion

Results are shown in Figs. 1–3 for a waste stream consisting of a representative fluorocarbon (CHF₃, whose primary abstraction product is CF₃), auxiliary fuel (C₂H₆), and air with and without NO addition.

As shown in Fig. 1, inclusion of CF₃O₂ kinetics yields a 5-fold peak reduction in and a much stronger equivalence ratio dependence for predictions of CF₃-CF₃, an important species often used as a PFAS destruction surrogate and known for its extraordinarily high global warming potential. Likewise, Fig. 2 reveals that inclusion of CF₃O₂ kinetics for simulations with NO addition yields a 3-fold peak increase in and stronger equivalence ratio dependence for predictions of CF₂O (an exceedingly toxic and corrosive PIC). Finally, Fig. 3 shows that NO addition and CF₃O₂ kinetics also influence overall destruction efficiencies – 1000 ppm NO addition yields a ∼ 50 K reduction in the predicted onset temperature for CHF₃ destruction that increases to a ∼ 75 K reduction when CF₃O₂ kinetics are added to the nominal model.

4. Conclusions and future work

Altogether, the results demonstrate that low-temperature

| Table 1 | The selected CF₃O₂ reaction set. |
|---------|-----------------------------------|
| R#     | Reaction | A | n | \( E_a \) | Ref. |
| 1      | CF₃ + O₂ (+M) ↔ CF₃O₂ (+M) | | | | Burkholder et al. (2020) |
| 1      | Low pressure limit | 8.87 × 10²⁸ | -4.00 | 0.00 |
| 1      | High pressure limit | 5.38 × 10¹⁴ | -1.00 | 0.00 |
| 2      | CF₃O₂ + CF₃O₂ ↔ CF₃O + O₂ | 1.02 × 10¹² | 0.00 | 0.00 | Atkinson et al. (2001) |
| 3      | CF₃O₂ + HO₂ ↔ CF₃OOH + O₂ | 7.83 × 10¹⁰ | 0.00 | -1569.80 | Hayman et al. (1994) |
| 4      | CF₃O₂ + CO ↔ CF₃O + CO₂ | 3.01 × 10⁸⁸ | 0.00 | 0.00 | Burkholder et al. (2020) |
| 5      | CF₃O₂ + NO ↔ CF₃O + NO₂ | 3.25 × 10¹² | 0.00 | -635.90 | Burkholder et al. (2020) |
| 6      | CF₃O₂ + OH ↔ CF₃O + HO₂ | 2.41 × 10¹³ | 0.00 | 0.00 | Biggs et al. (1997) |
| 7      | CF₃O₂ + H ↔ CF₃O + OH | 6.62 × 10¹³ | 0.00 | 0.00 | Biggs et al. (1997) |
| 8      | CF₃O₂ + O ↔ CF₃O + O₂ | 3.61 × 10¹³ | 0.00 | 0.00 | Ravishankara et al. (1994) |

units: length = cm, time = s, quantity = mole, activation energy = cal/mol, temperature = K modified Arrhenius expression coefficients: \( k = AT^n e^{-E_a/RT} \)

## Page 3

fluorocarbon-derived \(\text{RO}_2\), whose characterization would be a worthwhile topic for future study and future inclusion in fluorocarbon incineration models. In fact, even more significant impacts might be expected for larger fluorine-containing \(\text{RO}_2\) that also contain \(\text{H}\)—such that internal abstraction to yield carbon-centered \(\text{QOOH}\) radicals (Zádor et al., 2011; Hansen et al., 2021) responsible for radical chain branching may be energetically favorable. Furthermore, given that the rate constants in Table 1 are based on limited studies near atmospheric temperature (where the only kinetic data are available) and would correspondingly have high uncertainties at higher temperatures, the results highlight the need for rate constant studies at higher temperatures and a broader set of kinetic pathways even for \(\text{CF}_3\text{O}_2\). Likewise, the present results emphasize the need for experimental combustion validation data at intermediate temperatures, which are much less studied than previous literature oriented to fluorocarbons as flame suppressants.

**Funding**

This work was supported by the FY24 Department of Defense Science, Mathematics, and Research for Transformation (SMART) SEED Grant program and the Department of Energy Gas Phase Chemical Physics Program (DE-SC0019487).

**Credit Attribution contribution statement**

Cornell Rodger E.: Data curation, Formal analysis, Investigation, Validation, Writing – original draft, Visualization. Burke Michael P.: Conceptualization, Investigation, Methodology, Supervision, Writing – review & editing.

**Declaration of Competing Interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

Data will be made available on request.

**Acknowledgments**

The authors gratefully acknowledge financial support from the FY24 Department of Defense Science, Mathematics, and Research for Transformation (SMART) SEED Grant program and the Department of Energy Gas Phase Chemical Physics program (DE-SC0019487).

**Appendix A. Supporting information**

Supplementary data associated with this article can be found in the online version at doi:10.1016/j.hazd.2023.100100.

**References**

Altarawneh, M., Almatarneh, M.H., Dlugogorski, B.Z., 2022. Thermal decomposition of perfluorinated carboxylic acids: Kinetic model and theoretical requirements for PFAS incineration. Chemosphere 286, 131685.
Atkinson, R., Baulch, D., Cox, R., Hampson Jr, R.F., Kerr, J., Troe, J., 1989. Evaluated kinetic and photochemical data for atmospheric chemistry: supplement III. IUPAC subcommittee on gas kinetic data evaluation for atmospheric chemistry. J. Phys. Chem. Ref. Data 18, 881–1097.
Atkinson, R., Baulch, D., Cox, R., Crowley, J., Hampson Jr, R., Kerr, J., Rossi, M., Troe, J., 2001. Summary of evaluated kinetic and photochemical data for atmospheric chemistry. IUPAC Subcomm. Gas Kinet. Data Eval. Atmos. Chem. 20.
Atkinson, R., Baulch, D., Cox, R., Crowley, J., Hampson, R., Hynes, R., Jenkin, M., Rossi, M., Troe, J., 2007. Evaluated kinetic and photochemical data for atmospheric chemistry: Volume III–gas phase reactions of inorganic halogens. Atmos. Chem. Phys. 7, 981–1191.

## Page 4

Table 1: Summary of the study's findings on the effects of different treatments on the growth and development of the plant.

