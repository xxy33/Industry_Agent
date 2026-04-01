## Page 1

Analysis and Optimization of Chlorocarbon Incineration through Use of a Detailed Reaction Mechanism

Wenpin Ho,† Michael R. Booty,‡ Richard S. Magee,† and Joseph W. Bozzelli*,

Department of Chemical Engineering, Chemistry, and Environmental Science and Department of Mathematics and Statistics, New Jersey Institute of Technology, University Heights, Newark, New Jersey 07102-1982

Chemical species profiles are calculated by using a detailed reaction mechanism and a reactor code that simulates a well-mixed, three-zone incineration process. The chemical systems include CH₃Cl/CH₄ and CH₂Cl₂/CH₄ oxidation in air at fuel equivalence ratios \(\phi\) from 0.8 to 1.1, with additives injected at downstream positions. Combustion is characterized for temperature, principal organic hazardous constituent (POHC), and product of incomplete combustion (PIC) levels. Major PICs comprise Cl, Cl₂, CO, HOCl, and COCl₂ and are calculated versus time, temperature, fuel equivalence ratio, and feed conditions. Steam, H₂O₂, O₂, air, and other species are injected as additives in the burnout region to discern changes in the combustion chemistry. Steam addition improves or decreases the CO/CO₂ ratio at an additive mole fraction of 0.1. Atomic Cl is the active radical species of highest concentration in the initial high-temperature reaction zone when CH₃Cl is the POHC at a feed concentration above 1200 ppm and \(\phi \leq 1\). Cl₂ is found to be a major PIC under fuel-lean and stoichiometric conditions, while CO is a major PIC under fuel-rich conditions. Reduction of combined CO and Cl₂ levels in the incinerator stack effluent is achieved by operation at stoichiometric conditions or slightly fuel-lean with the controlled addition of high-temperature steam.

Introduction

Incineration is an effective way of handling the disposal of many combustible wastes, such as solids, semisolids, sludges, and concentrated liquids. It dramatically reduces volume, which eliminates future environmental exposure, and often converts waste material into recoverable energy. Incineration is becoming a more viable disposal option with the increase in regulation applied to more types of waste and the increased costs and prohibitions placed on disposal by landfill.

Although the incineration of hazardous wastes presents a means of disposal, applications of the technology have been hindered by environmental concerns regarding the stack effluent of such systems. Two important issues here are the capability of incinerators to reach the required high level of destruction of the original waste feed and the possible production during the incineration process of other hazardous species.

Hazardous waste incineration of chlorine compounds deserves attention because chloro carbons are a major component of waste solvents and because the behavior of chlorine is unique among the halogenated compounds. Organic chlorine compounds provide a source of chlorine atoms which readily abstract hydrogen atoms from other organic hydrocarbons, thereby extending the radical chain and accelerating the production of heavier hydrocarbons with the possible formation of soot. Concerns regarding the behavior of chlorine are not always easily resolved. For example, HCl is often a desirable product of combustion, since it removes chlorine and can easily be neutralized or removed from the stack effluent by scrubbing, but it can also inhibit the combustion process through reactions like OH + HCl → H₂O + Cl, which depletes the free OH radical that is needed for CO burnout.

In the analysis of incineration chemistry and systems Tsang (1990a) proposed that temperature is only one factor in the successful destruction of chlorinated hydrocarbons. Chuang and Bozzelli (1986a,b) have also noted the importance of the reaction mixture's chemical makeup and the need for an integral or larger ratio of hydrogen to chlorine. Sufficient hydrogen is needed both to convert Cl to HCl and to supply hydrogen for water formation, since the O-H and H-OH bond strengths are greater than the H-Cl bond strength. Tsang (1990b) also demonstrated the importance of atomic hydrogen in the high-temperature destruction of organic compounds.

Lyon (1990) suggested the presence of two different thresholds for effective combustion. The first threshold depends on the composition of the reaction mixture through its flammability limit. The second threshold depends on the radical pool experienced by the principal organic hazardous constituents (POHCs) which is created during the combustion process by the reaction of fuel and oxygen feed. He proposed that the second threshold can be improved by introducing a minimal amount of fresh fuel after the reaction process has started in order to raise the total fuel concentration above the threshold level that is needed to create an active, i.e., destructive, radical pool. This second active radical pool serves to promote further destruction of products of incomplete combustion (PICs).

Cooper and Clausen (1991) studied the effect of H₂O₂ and O₃ addition on the oxidation of heptane vapor in the temperature range from 773 to 973 K. They postulated that injection of hydrogen peroxide into the hot reacting gases would lead to increased free-radical levels, even in the absence of a flame, and observed that heptane destruction at 923 K and 0.9 s reaction time increased from 28% to 50% upon the addition of H₂O₂ at molar ratios H₂O₂/heptane of 4:10.

In this work we perform calculations that simulate an incinerator with the following three reactors in series: (i) a perfectly stirred flame reactor (PSR, usually adiabatic), (ii) a nearly constant temperature burnout zone (plug flow reactor (PFR), adiabatic), and (iii) a cool-down plug flow reactor (PFR, temperature-programmed).

## Page 2

This is intended as an initial study to illustrate the viability of computer modeling as a diagnostic for understanding, as well as for the improvement or optimization of, a particular combustion process under the following assumptions: (i) Ideal or perfect mixing occurs in the PSR and in the radical direction throughout the PFRs. (ii) The initial stages of incineration occur at high temperature (ca. 1900 K), with residence times in the PSR and adiabatic PFR that are sufficient to insure complete or near-complete reaction at that temperature. Thus, the product species and compositions we observe result from a combination of equilibrium and kinetic limitations, with the kinetic limitations caused primarily by cool-down of the effluent gases in the downstream section of the model incinerator.

We consider mixed chloroalcohols/hydrocarbon oxidation in air for a range of fuel equivalence ratios, and we study the effects of selected additives such as \(H_2O\), \(H_2O_2\), \(CH_4\), \(CH_2O\), and \(O_2\) which are injected into the reacting gases immediately after the PSR. The POHC chloroalcohols include \(CH_3Cl\) and \(CH_2Cl_2\); \(CH_4\) is the hydrocarbon fuel. POHC and selected PIC concentrations are calculated in both the high-temperature burnout zone and the low-temperature effluent of the incinerator stack.

Other variables that can readily be calculated but are not reported here include variable residence time in the PSR and PFRs, the use of POHCs with a higher chlorine to carbon or chlorine to hydrogen ratio, the use of other additives or combinations of additives, and additives supplied with the feed.

**Kinetic Mechanism**

The mechanism that we use is published; it is used in the combustion community and is well-validated by citations in the literature. A number of improvements have been made to the mechanism as a result of our continued research on chloroalcohol kinetics. The kinetic mechanism for the high-temperature oxidation of \(CH_3Cl\) and \(CH_2Cl_2\) consists of 281 elementary reactions and 61 species and is described in detail by Ho et al. (1992a–c). The mechanism will continue to be improved as we learn more about fundamental processes of the reaction kinetics.

There are other mechanisms that could also be applied here, for example, those of Karra and Senkan (1988), Karra et al. (1988), and Fisher et al. (1990). Our aim is not to support a particular mechanism but to illustrate that the use of a detailed reaction mechanism may lead to further understanding and facilitate the optimization of a given incineration process relative to the use of trial burns.

Since the mechanism is based on fundamental principles of thermochemical kinetics, its applicability should extend beyond the bounds of any experimental calibrations under which it was developed because of the validity of the thermochemical and kinetic theories upon which it is based. Thus, the model is not an optimized fit to experimental data recorded over a limited parameter range.

Some of the constraints that have been incorporated into the mechanism include the following:

(a) Evaluated rate constants as given in the literature, where possible (e.g., see NIST (1993), Cobos et al. (1992), Allara and Shaw (1980)).

(b) Accurate representation of thermodynamic variables for all reacting species.

(c) Constraints of microscopic reversibility are applied to insure that forward and reverse rate constants are consistent with thermochemical principles.

(d) Isomerization rate constants agree with transition state theory.

(e) Quantum RRK theory (Dean (1985), Dean et al. (1991)) and modified strong collision theory (Gilbert et al. (1983)) are applied to the temperature and pressure analysis of chemically activated reactions (combination, addition, and insertion) and are used to rate falloff in unimolecular dissociation reactions.

(f) Abstraction Arrhenius \(A\) factors as given in the literature (Kerr and Moss (1981), NIST (1993)) or generically derived. Abstraction activation energies as given by evaluation in the literature (Kerr and Moss (1981)) or as given by thermodynamic principles and Evans–Polanyi relations.

(g) The model conforms with data in the literature, when available.

(h) Thermochemical kinetic constraints are applied to all rate constants, thereby restricting the variation of rate constants by optimization.

The presence of chloroalcohols has long been known to inhibit the oxidation rate of hydrocarbons from studies of flame velocity, temperature, and flame stability; see, e.g., Westbrook (1982). Here, we use a detailed reaction mechanism to determine species concentrations at various locations in the combustor and to evaluate the effects of additives.

**Model Validation**

We have compared a number of different experimental results from our lab and from the literature with calculations that use the mechanism; see Ho et al. (1992c). The comparisons are satisfactory in all cases except for one, a microreactor molecular beam sampling mass spectrometric study by Hung and Pfefferle (1993), for which our mechanism gave only a fair fit to the data. A number of other researchers have also used the mechanism to compare its predictions with their data, and their experiments are listed in Table 1.

**Numerical Simulation and Code**

Ritter and Barat (1993) have developed the INCIN program (for Investigating Chemistry Important to Incineration), which is a flexible driver program for the widely used and referenced CHEMKIN suite of numerical codes for the study of chemical kinetics in flames and different types of reactor (Kee et al. (1989)). The program runs in about 10 min on a 486, 33 MHz, IBM-compatible PC provided a reasonable initial estimate of the PSR temperature is provided.

Here the INCIN program is used to simulate a series of three turbulent flow combustion chambers, as shown in Figure 1. The fuel and oxidizer enter a stabilized flame zone, which is modeled by a perfectly stirred reactor operating at either adiabatic or near-adiabatic conditions. On exit from the PSR, the gases enter a high-temperature burnout zone, which is modeled by an adiabatic plug flow reactor. A temperature-programmed plug flow reactor is then used to model cool-down of the incinerator gases in the stack before emission to the atmosphere. Perfect mixing is assumed throughout. We look to the future work of other researchers to improvements in incinerator simulations which include nonideal mixing effects in codes that run in reasonable time.

## Page 3

Table 1. List of Experiments for Which Data Is Compared to Mechanism Predictions

| researcher | species | experiment type |
|-------------|---------|----------------|
| (A) Comparison of Mechanism Predictions by NJIT to NJIT Data and Other Data |
| Ho et al. (1992a) | CH₃Cl/H₂O₂ | tubular reactor |
| Ho et al. (1992b) | CH₂Cl₂/H₂O₂ | tubular reactor |
| Ho and Bozzelli (1992c) | CH₃Cl/CH₄/O₂ | tubular reactor |
| Chiang and Bozzelli (1993) | CH₂Cl₂/CH₄/O₂ | tubular reactor |
| Karra and Senkan (1988) | CH₃Cl/O₂ | tubular reactor |
| Tsao (1987) | CH₂Cl₂/H₂ | tubular reactor |
| Tavakoli and Bozzelli (1994) | CH₂Cl₂/CH₄/Ar | tubular reactor |
| Miller et al. (1984) | CH₃Cl/CH₄/air | flat flame |
| Karra et al. (1988) | CH₃Cl/CH₄/O₂/Ar | flat flame |
| Qun and Senkan (1990) | CH₂Cl₂/CH₄/O₂/Ar | flat flame |
| (B) Comparison of Mechanism Predictions by Others |
| Wang et al. (1994) | CH₃Cl/CH₄/air | flat flame |
| Wang and Barat (1995) | CH₃Cl/CH₄/air | flat flame |
| Miller et al. (1994) | CH₂Cl₂/CH₄/air | flat flame |
| Lee and Puri (1993) | CH₃Cl/CH₄/air | opposed flame |
| Yang et al. (1993) | CH₃Cl/CH₄/air | opposed flame |
| Hammins (1993) | CH₂Cl₂/CH₄/air | flame |
| Roesler et al. (1992) | CH₃Cl/CO/O₂ | tubular reactor |
| Barat et al. (1990) | CH₃Cl/H₂/air | PSR |
| Brouwer et al. (1992) | CH₃Cl/C₂H₄/air | PSR |

Combustion modifiers or additives are inlet immediately downstream of the PSR. Data on four sets of operating conditions are reported. In all cases the gas pressure is 1 atm.

Results and Discussion

The fuel equivalence ratio \(\phi\) is calculated as the ratio of moles of chlorocarbon and hydrocarbon fuel to moles of oxidizer, relative to stoichiometric conditions at the same ratio of atomic chlorine to hydrogen.

The chlorocarbon/hydrocarbon/air mixture is fed at a temperature of 400 K into the adiabatic PSR, which has a volume of 250 cm³ and a residence time of 6.5 ms. The temperature in the adiabatic PSR is about 1950 K for fuel-lean operation at \(\phi = 0.8\) and about 1970 K for fuel-rich operation at \(\phi = 1.5\). The gases remain in the adiabatic PFR burnout zone for 15 ms, and the temperature in the cool-down PFR zone decreases to about 320 K during a residence time of 200 ms.

A typical temperature profile is plotted in Figure 2. In the cool-down PFR zone, the line follows the programmed or set temperature. In order to improve convergence of the temperature-programmed PFR subroutine, this profile is not followed exactly; at each integration step the subroutine "aims" for the temperature at selected points on the set temperature profile (marked by filled squares in the figure) based on zero net heat release of the reaction. The open circles in the figure mark the actual temperature at each step, including reaction heat release.

In the first two data sets the chlorocarbon is CH₃Cl, and in the last two data sets the chlorocarbon is CH₂Cl₂. Methane, CH₄, is the hydrocarbon.

Incineration Condition Set 1: CH₃Cl/CH₄/Air Oxidation

Base Conditions, without Additive. In this set of calculations we study the effect of a varied amount of CH₃Cl added to a CH₄/air feed. The CH₃Cl concentration in the PSR feed is varied from 0 to 7000 ppm, while the fuel equivalence ratio is fixed at a fuel-lean value of \(\phi = 0.8\).

Model

Figure 1. Scheme of incinerator simulation. An adiabatic perfectly stirred reactor (PSR) is followed by a high-temperature adiabatic plug flow reactor (PFR) modeling the burnout zone, which is followed by a temperature-programmed PFR cool-down zone.

Figure 2. Typical incinerator temperature profile. The line follows the programmed temperature in the cool-down PFR zone, and the circles mark the actual or calculated temperature.

Figure 3. Effect of CH₃Cl added to the CH₄/air PSR feed under fuel-lean conditions (\(\phi = 0.8\)), as calculated on exit from the burnout zone at 1950 K. Mole fractions of Cl₂ and COCl₂ are given on the right-hand axis; mole fractions of Cl, etc., are given on the left-hand axis.

Species concentrations versus initial CH₃Cl concentration are shown at the outlet of the burnout zone (1950 K) in Figure 3 and at the outlet of the cool-down PFR zone (320 K) in Figure 4.

The data of Figure 3 show that CO, H₂, H, and the radicals OH and HO₂ maintain nearly constant levels in the burnout zone as the quantity of CH₃Cl in the feed is increased up to a level of 1000 ppm. Significant decreases in the concentrations of these species only occur above this CH₃Cl feed level (note log scales). Cl₂ and COCl₂ (phosgene) concentrations, measured on the right-hand axis, and atomic Cl levels, measured on the

## Page 4

left-hand axis, are orders of magnitude lower but grow algebraically with the increase of CH\(_3\)Cl to the feed. At the 7000 ppm feed level, the CH\(_3\)Cl concentration on exit from the PSR is below 1/2000 of its initial value; i.e., 99.95% is destroyed within the PSR. On exit from the burnout zone the concentration of CH\(_3\)Cl is less than 1.5 × 10\(^{-11}\) of its initial value; i.e., about ten 9's destruction is achieved. Similar levels of destruction are achieved at the 1000 ppm feed level.

Figure 4 shows the OH, Cl, Cl\(_2\), H\(_2\), HO\(_2\), and COCl\(_2\) mole fractions versus CH\(_3\)Cl feed level at the low-temperature end of the cool-down PFR or outlet of the incinerator (320 K). The Cl\(_2\), Cl, and COCl\(_2\) levels increase with CH\(_3\)Cl feed, while the H\(_2\) and radical OH and HO\(_2\) levels decrease.

**Effect of Additives on CO/CO\(_2\) Ratio.** The CO/CO\(_2\) ratio and CO emission level are often used in the combustion community for the determination of combustion efficiency. We evaluate the CO/CO\(_2\) ratio under both fuel-rich and fuel-lean conditions with no additive and with additives of steam, H\(_2\)O\(_2\), CH\(_2\)O, and O\(_2\) injected at the inlet of the burnout zone.

**CO/CO\(_2\) Ratio, Fuel-Rich Conditions.** Figures 5 and 6 illustrate the effects of injection of various additives under fuel-rich conditions. The fuel-rich system with \(\phi = 1.5\) in the PSR is oxygen starved, so that it benefits from any additive that increases the overall content of oxidizer. The concentration of CH\(_3\)-Cl in the PSR feed is held fixed at 10 000 ppm, i.e., 1.0% mole fraction. In Figure 5, the concentration of additive injected to the burnout PFR is fixed at 1% of the PSR mass flux and the CO/CO\(_2\) ratio is plotted versus total residence time. In Figure 6, the concentration of additive is varied and the CO/CO\(_2\) ratio at the incinerator exit is plotted against the additive mole fraction.

Figures 5 and 6 show that the addition of pure oxygen has the most dramatic effect on the CO/CO\(_2\) ratio, while H\(_2\)O\(_2\) has a significant benefit, in agreement with the data of Cooper and Clausen (1991). The addition of H\(_2\)O\(_2\) does not, however, equal the improvement of O\(_2\) because one of the two oxygen atoms in each H\(_2\)O\(_2\) molecule is needed to form H\(_2\)O, which acts as a sink for the hydrogen content of the peroxide. Steam is also of some benefit to the CO/CO\(_2\) ratio but at the expense of H\(_2\) formation, whereas formaldehyde (CH\(_2\)O) inhibits combustion.

Although the improvements given by O\(_2\) addition are to be expected under fuel-rich conditions, they provide a check on the model and indicate that it is representative of a real combustion system. The predictions that we describe may not achieve complete quantitative accuracy, but the qualitative features should be valid, and an incinerator operator can verify the model's predictions by optimizing the operating conditions of a real incinerator.

**CO/CO\(_2\) Ratio, Fuel-Lean Conditions.** The effects of steam additive at concentrations from 0.0 to 0.5 mole fraction on the CO/CO\(_2\) ratio and CO mole fraction at the incinerator outlet (320 K) are shown in Figure 7 under fuel-lean conditions at a fuel equivalence ratio of \(\phi = 0.8\). Results for two different initial molar ratios of CH\(_3\)Cl/CH\(_4\) are given, 1:4 and 1:10. The CO/CO\(_2\) ratio is generally about 15% higher for the larger CH\(_3\)Cl/CH\(_4\) ratio.

A significant reduction in the CO/CO\(_2\) ratio occurs as steam is added. The CO mole fraction is also decreased,

## Page 5

by up to one half as the additive mole fraction approaches a value of about 0.15, but then rises with the further increase of additive. The \(\text{CO/CO}_2\) ratio shows a similar minimum and begins its increase at lower additive concentrations. Both here and in the fuel-rich case above, the continued increase of steam additive inhibits combustion by increasing the system's mass and heat capacity and by diluting the concentrations of the more active species.

**Incineration Condition Set 2: \(\text{CH}_3\text{Cl/CH}_4/\text{Air}\) Oxidation with Varied PSR Temperature**

For this data set the burnout PFR zone is removed, and the effects of a decrease in PSR temperature from the adiabatic value of 1950 K down to 1650 K are investigated at a fixed fuel equivalence ratio of 0.95 and a chlorine to hydrogen ratio of 1:10, i.e., a \(\text{CH}_3\text{Cl}\) feed level of 36 000 ppm. All other conditions, including the PSR residence time (6.5 ms) and cool-down PFR residence time (200 ms), are as above.

Species concentrations on exit from the PSR and at the outlet of the cool-down PFR zone versus PSR temperature are illustrated in Figures 8 and 9, respectively. The data of Figure 8 for the \(\text{POHC}\) and radical pool show that the time scale of reaction in the PSR begins to slow down to a value comparable to the PSR residence time as the temperature decreases below about 1750 K. However, for temperatures between 1750 and 1950 K the changes in species concentrations are small; e.g., although there is a 3-fold increase in the exit \(\text{CH}_3\text{Cl}\) mole fraction over this temperature range, its absolute value is always less than \(1.0 \times 10^{-4}\), so that between 99.86% and 99.95% of the \(\text{POHC}\) is destroyed within the PSR flame zone. Changes in the radical pool concentrations are similar.

On exit from the cool-down PFR, changes of effluent composition in the 1750–1950 K PSR temperature range are even smaller, as shown in Figure 9. Chlorine and HCl levels are almost constant, and the most noticeable change occurs in the relatively low emissions of CO. \(\text{CH}_3\text{Cl}\) emissions are zero, to within machine precision and estimated error of the integration codes, at PSR temperatures down to 1650 K.

**Incineration Condition Set 3: \(\text{CH}_2\text{Cl}_2/\text{CH}_4/\text{Air}\) Oxidation**

Initially Stoichiometric Conditions with Fuel Additives. Chlorine mole fractions and \(\text{CO/CO}_2\) ratios in the adiabatic PSR flame zone, at the exit from the adiabatic PFR burnout zone, and at the low-temperature exit of the cool-down PFR are calculated under stoichiometric conditions for a PSR \(\text{CH}_2\text{Cl}_2/\text{CH}_4\) molar feed ratio of 1:4. The results are illustrated in Figures 10 and 11 for combinations of fuel additive injected at the inlet of the burnout PFR at a level of 1% of the PSR mass flux. The three different additives selected are \(\text{CH}_2\text{Cl}_2\) and \(\text{CH}_4\) in the same ratio of 1:4 as in the PSR feed, pure \(\text{CH}_2\text{Cl}_2\), and \(\text{CH}_2\text{Cl}_2\) and \(\text{C}_2\text{H}_4\) in equal moles. All of these additives make the system slightly fuel-rich, but the last two change the system in such a way that most of the \(\text{Cl}_2\) at the outlet is converted to HCl.

## Page 6

However, this dramatically increases the CO/CO₂ ratio and CO emissions, as shown in Figure 11.

These data provide the first indication of an important effect in chloro carbon incineration. When incineration occurs at the relatively high temperature of these calculations, ca. 1950 K, Cl₂ can be a major product under fuel-lean conditions, which needs to be converted before effluent from the incinerator stack. In contrast, it is well-known that CO is a major product under fuel-rich conditions, and this is one reason why most incinerators operate fuel-lean. Thus, it appears that operation at stoichiometric conditions or slightly fuel-lean with the injection of steam to convert the Cl₂ after the initial stages of reaction may lead to reduced PIC emissions.

We note that, under conditions that are sufficient for the reaction of hydrocarbon and chloro carbon fuels to be almost complete within the PSR, the injection of hydrocarbon or oxyhydrocarbon fuels as additives which are intended to reduce chlorine emissions while still maintaining fuel-lean operation yields no benefit. With excess oxygen and temperatures leading to complete reaction in the PSR, the additives are converted to CO₂ and H₂O, while chlorine emissions remain unaltered. Different findings may result if the initial high-temperature flame zone is subject to constraints of mixing or heat loss, when fuel addition may increase the temperature and radical pool to enhance the overall conversion.

**Incineration Condition Set 4: CH₂Cl₂/CH₄/Air Oxidation with Varied Fuel Equivalence Ratio**

The above results suggest that a study focusing on chlorine and CO emissions at the low-temperature exit of the cool-down PFR versus fuel equivalence ratio might elucidate the emission characteristics for these species in chloro carbon incineration.

For these calculations the high-temperature burnout PFR is removed. The single cool-down PFR has a fixed residence time of 200 ms and a constant, uniform heat loss such that the temperature at its outlet is near 400 K. As above, the PSR has volume 250 cm³ and is fed with reactants at 400 K and 1 atm pressure at a mass flux of 9.14 g s⁻¹. However, the PSR is now maintained at a constant heat loss of 1200 cal s⁻¹, which implies a PSR temperature of about 1800–1900 K and a residence time close to 5 ms.

The ratio of atomic chlorine to hydrogen in the PSR feed is fixed at 1:10, while the fuel equivalence ratio is varied. Figure 12 shows the mole fraction of CO and Cl₂, as moles of Cl₂ plus moles of atomic Cl, at the PFR outlet versus the fuel equivalence ratio. This illustrates that chlorine can be a major product under fuel-lean conditions, for which the conversion of CO to CO₂ is of high efficiency. Chlorine mole fractions are reduced by 4 orders of magnitude under fuel-rich conditions, with the chlorine being converted to HCl, but CO emissions are now increased by the same 4 orders of magnitude.

Under stoichiometric conditions with no additive the mole fraction of CO emitted is slightly greater than that of Cl₂, and there is a fairly rapid change in the levels of CO and Cl₂ emissions as the fuel equivalence ratio φ is varied about 1.0. As φ is increased, CO emissions increase to a mole fraction of about 2 × 10⁻² and Cl₂ emissions, which consist of ca. 2–5% moles of Cl₂, decrease to 10⁻⁸. Under fuel-lean conditions the CO mole fraction is reduced to about 10⁻⁶ and the Cl₂ mole fraction, which consists of ca. 90% moles of Cl₂, is increased to 2.5 × 10⁻⁴.

Mole fractions of Cl₂ and CO under conditions of isothermal chemical equilibrium at 800 and 1100 K are shown in Figure 13, where all species in the mechanism are included. The data of Figures 12 and 13 show that the high concentrations of Cl₂ for φ < 1 and of CO for φ > 1 predicted by the mechanism calculations are near those of equilibrium. However, the equilibrium predictions of CO for φ < 1 and of Cl₂ for φ > 1 are much lower than those of the mechanism calculations, and this indicates the presence of kinetic limitations in the determination of PIC levels.

In an attempt to provide a reduction of combined Cl₂ and CO emissions, the additives injected at the inlet stage of the PFR are changed to a combination of steam and air. The additive mass flux is varied up to a maximum of 10% of the initial PSR mass flux with additive temperatures from 320 to 1000 K at a range of steam/air ratios that lead to overall fuel equivalence ratios from φ = 0.93 to 1.07. The effect on emissions is such that, as a representative example, the addition of 4.5% steam and 4.5% air at a temperature of 1000 K to the PFR conditions of Figure 12 with φ = 0.95 leads to a reduction in the CO mole fraction by about 72% (i.e., from 3.11 × 10⁻⁶ to 8.83 × 10⁻⁷), while the relatively high chlorine mole fraction is reduced by 36% (from 1.87 × 10⁻⁴ to 1.19 × 10⁻⁴).

Operation of the incinerator at near-stoichiometric conditions with the addition of high-temperature steam appears to be one means of minimizing both Cl₂ and CO emissions, but the CO emissions that result can be

## Page 7

higher than those achieved without additives at lower fuel equivalence ratios. The most extreme conditions tested, of 9% steam additive at a temperature of 2200 K, lead to an increase in CO emissions by a factor of 63 and a decrease in \( \text{Cl}_x \) emissions by a factor of 10.

The effects of \( \text{H}_2 \) as an additive are also considered. The PSR is run under fuel-lean conditions at \( \phi = 0.9 \), while hydrogen is added at 320 K in varied amounts such that the overall fuel equivalence ratio lies in the range from \( \phi = 0.95 \) to 0.97. Relative to the use of air alone as an additive, at the same temperature and fuel equivalence ratio, there is a reduction in CO emissions of about 50%. However, a similar reduction of the relatively high concentrations of chlorine is not attained, with reduction of the chlorine mole fraction being at most 6%.

Conclusions

Calculation of reactor operating conditions and emission characteristics through the use of a detailed reaction mechanism and the assumption of ideal mixing is shown to be a reasonable method for the analysis of incinerator operation.

It is shown that when the reaction is nearly complete at high temperature, chlorine is a major product of chlorocarbon/hydrocarbon incineration under fuel-lean conditions. Chlorine emissions are dramatically reduced by operation under fuel-rich conditions but at the expense of a similar increase in CO emissions.

Operation under conditions that are stoichiometric or slightly fuel-lean with the controlled addition of high-temperature steam after the initial stages of reaction is found to yield a lower combination of CO and chlorine emissions.

Under fuel-rich conditions, the addition of steam, hydrogen peroxide, and oxygen all improve the \( \text{CO/CO}_2 \) emission ratio. Of these combustion additives, oxygen is the most effective, whereas methane and formaldehyde increase CO levels.

The results that we show are specific to the conditions of this study. We look to future calculations to indicate how further reductions of combined CO and \( \text{Cl}_x \) emissions can be achieved.

Acknowledgment

The authors gratefully acknowledge discussions on the mechanism with John Roesler and Gary Miller and discussions on the INCIN program with Ed Ritter. This work is funded by the New Jersey Institute of Technology NSF Industry/University Hazardous Substance Research Management Center under Grant No. NJ 92-240050, from the USEPA Northeast Regional Research Center under Grant No. R819679, and from the NSF under Grant No. DMS-9403798.

Nomenclature

\( \phi = \) fuel equivalence ratio \( \text{PIC} = \) product of incomplete combustion \( \text{POHC} = \) principal organic hazardous constituent \( \text{PFR} = \) plug flow reactor \( \text{PSR} = \) perfectly stirred reactor

Appendix

Reactions Added to Ho et al. (1992a–c). Rate coefficients in the form \( k = AT^n \exp(-E_a/RT) \). Units are moles, cubic centimeters, seconds, Kelvin, and calories per mole.

| reaction | \( A \) | \( n \) | \( E_a \) |
|----------|--------|--------|---------|
| \( \text{C}_2\text{H}_5\text{Cl} + \text{O} = \text{CHCHCl} + \text{OH} \) | \( 6.02 \times 10^7 \) | \( 1.57 \) | \( 7190 \) |
| \( \text{C}_2\text{H}_5\text{Cl} + \text{O} = \text{CH}_2\text{CCl} + \text{OH} \) | \( 3.00 \times 10^7 \) | \( 1.57 \) | \( 6190 \) |
| \( \text{CHClCHCl} + \text{O} = \text{CHClCCl} + \text{OH} \) | \( 4.58 \times 10^{14} \) | \( 0.00 \) | \( 14610 \) |
| \( \text{CHClCHCl} + \text{O} = \text{CHCl}_2 + \text{CHO} \) | \( 8.50 \times 10^{11} \) | \( 0.00 \) | \( 1950 \) |
| \( \text{CHClCHCl} + \text{O} = \text{CHClCH}_2 + \text{Cl} \) | \( 8.50 \times 10^{11} \) | \( 0.00 \) | \( 1950 \) |
| \( \text{CH}_2\text{CCl}_2 + \text{O} = \text{CHCCl}_2 + \text{OH} \) | \( 6.02 \times 10^7 \) | \( 1.57 \) | \( 7190 \) |
| \( \text{CH}_2\text{CCl}_2 + \text{CH}_3 = \text{CH}_2\text{CCl} + \text{CH}_3\text{Cl} \) | \( 6.00 \times 10^{11} \) | \( 0.00 \) | \( 15390 \) |
| \( \text{CH}_2\text{CCl} + \text{CH}_4 = \text{C}_2\text{H}_5\text{Cl} + \text{CH}_3 \) | \( 2.90 \times 10^{11} \) | \( 0.00 \) | \( 11000 \) |
| \( \text{C}_2\text{HCl}_3 + \text{O} = \text{C}_2\text{Cl}_3 + \text{OH} \) | \( 3.10 \times 10^{12} \) | \( 0.00 \) | \( 7000 \) |
| \( \text{C}_2\text{H}_3\text{Cl} + \text{Cl} = \text{CHCHCl} + \text{HCl} \) | \( 5.00 \times 10^{13} \) | \( 0.00 \) | \( 8500 \) |
| \( \text{CH}_2\text{CCl}_2 + \text{Cl} = \text{CHCCl}_2 + \text{HCl} \) | \( 2.00 \times 10^{13} \) | \( 0.00 \) | \( 8500 \) |
| \( \text{CHClCHCl} + \text{Cl} = \text{CHClCCl} + \text{HCl} \) | \( 5.00 \times 10^{13} \) | \( 0.00 \) | \( 8500 \) |
| \( \text{C}_2\text{HCl}_3 + \text{Cl} = \text{C}_2\text{Cl}_3 + \text{HCl} \) | \( 1.70 \times 10^{13} \) | \( 0.00 \) | \( 7500 \) |
| \( \text{CHClCO} + \text{OH} = \text{CClCO} + \text{H}_2\text{O} \) | \( 7.50 \times 10^{12} \) | \( 0.00 \) | \( 2000 \) |
| \( \text{CHClCO} + \text{O} = \text{CHCl} + \text{CO}_2 \) | \( 1.74 \times 10^{12} \) | \( 0.00 \) | \( 1350 \) |
| \( \text{CHClCO} + \text{H} = \text{CH}_2\text{Cl} + \text{CO} \) | \( 5.00 \times 10^{12} \) | \( 0.00 \) | \( 5900 \) |
| \( \text{CHClCO} + \text{Cl} = \text{CClCO} + \text{HCl} \) | \( 3.00 \times 10^{13} \) | \( 0.00 \) | \( 2800 \) |
| \( \text{CHClCO} + \text{O} = \text{CHO} + \text{CO} + \text{Cl} \) | \( 2.00 \times 10^{12} \) | \( 0.00 \) | \( 5000 \) |

Corrected Typographical Errors in Ho et al. (1992a–c). Rate coefficients in the form \( k = AT^n \exp(-E_a/RT) \). Units are moles, cubic centimeters, seconds, Kelvin, and calories per mole.

| reaction | \( A \) | \( n \) | \( E_a \) |
|----------|--------|--------|---------|
| \( \text{CH}_3 + \text{O}_2 = \text{CH}_3\text{OO} \) | \( 5.78 \times 10^{36} \) | \(-7.82\) | \( 7500 \) |
| \( \text{CH}_3 + \text{O}_2 = \text{CH}_3\text{O} + \text{O} \) | \( 2.86 \times 10^{15} \) | \(-0.32\) | \( 30860 \) |
| \( \text{CH}_3 + \text{O}_2 = \text{CH}_2\text{OOH} \) | \( 8.04 \times 10^{14} \) | \(-2.35\) | \( 17720 \) |
| \( \text{CH}_3 + \text{O}_2 = \text{CH}_2\text{O} + \text{OH} \)

## Page 8



