## Page 1

ORIGINAL CONTRIBUTION

KINETIC MODELING OF THE \(H_2O_2\) ENHANCED INCINERATION OF HEPTANE AND CHLOROBENZENE

Al Martinez, \(^1\) C. David Cooper, \(^1\) Christian A. Clausen \(^2\) and Cherie Geiger \(^2\)

\(^1\)Department of Civil & Environmental Engineering and \(^1\)Department of Chemistry, University of Central Florida, Orlando, FL 32816, U.S.A.

ABSTRACT. The addition of hydrogen peroxide (\(H_2O_2\)) into a stream of heated air containing volatile organic compounds (VOCs), such as heptane and chlorobenzene, has been found to increase the destruction of those VOCs. Detailed kinetic models for the enhanced oxidation of heptane (44 chemical species, 144 reactions), and chlorobenzene (62 species, 212 reactions) were developed. The computer code CHEMKIN was used for the model simulations, and sensitivity analyses were performed using the code SENKIN. Additional thermodynamic data needed for the model were calculated using the group addition methods of Benson, and the computer code THERM.

It was concluded that the \(H_2O_2\) enhancement effect in the oxidation of heptane occurs by the thermal dissociation of the peroxide molecule, providing two OH radicals, followed by hydrogen abstraction of the heptane molecule by an OH radical. In the un-enhanced case the key reaction is the thermal dissociation of the heptane molecule into two radicals.

For chlorobenzene the major VOC destruction pathway seems to be the attack of an \(H_2O_2\) radical to generate the phenoxy radical. The \(H_2O_2\) radicals are supplied by the peroxide indirectly, through OH radical attack on other \(H_2O_2\) molecules, and by other downstream reactions. This is a plausible explanation for the experimental observation of the need for much higher concentrations of \(H_2O_2\) with chlorobenzene than with heptane, and for the apparent delay in the destruction of chlorobenzene.

INTRODUCTION

The treatment and disposal of hazardous organic compounds is a subject of great interest to hazardous waste generators, regulatory agencies, researchers, and the general public. Incineration is a terminal treatment technology that responds appropriately to the need for a final disposal of certain hazardous wastes (1). However, large equipment and high temperatures are needed, both of which make incineration costly.

It has been shown experimentally that the addition of sources of radicals such as hydrogen peroxides enhances the kinetics of oxidation of hazardous compounds (2,3,4). Hydrogen peroxide is an important source of hydroxyl radicals, which have extremely high oxidation potential and are relatively nonspecific oxidizing agents. Such enhancement might result in lower incineration temperatures, shorter residence times, and higher destruction and removal efficiencies (DREs). Percent DRE is defined for a particular compound as: [(mass in - mass out)/mass in] \(\times\) 100%.

The expected commercial benefit is a potential savings in capital or operating costs. Furthermore, significant expense is involved in the extensive trial burns. Predictions based on fundamental kinetic models are less expensive than empirical results from actual trial burns. Good kinetic models may be useful tools for interpreting incinerator test burn data. This research focused on developing the chemical reaction mechanisms and establishing the kinetic parameters of the thermal oxidation of heptane and chlorobenzene when hydrogen peroxide is added to the VOC stream.

## Page 2

EXPERIMENTAL

To investigate the effect of the addition of hydrogen peroxide on the destruction of dilute organic vapors, laboratory experiments were conducted using dilute (1000 ppm) mixtures of n-heptane and chlorozenene in air flowing in an externally heated quartz tube (see Fig. 1). The experimental procedures and results are described elsewhere (2,3,4); only tabulated experimental results are presented herein (see Tables 1 and 2).

DETAILED KINETIC MODELING

A mechanistic kinetic model is defined by establishing the reactions that compose the mechanism, identifying the principal pathways, and determining the reaction rates and their temperature dependence (5). Predictions of the composition of incinerator exhaust gases by detailed kinetic modeling requires that at least five subprocesses be completed (6):

1. Develop a set of chemical reactions composing the mechanism and their rate constants.
2. Develop a set of governing equations that describe the operating regime of the specific reactor.
3. Provide the thermodynamic properties for all species.
4. Provide a computer program capable of solving the set of ordinary differential equations (ODEs) representing the kinetic and mass balance equations.

FIGURE 1. Schematic flow diagram of experimental equipment.

## Page 3

TABLE 1  
Concentration of n-heptane Remaining\*  

| React. Temp. (C) | Res. Time (s) | Hydrogen Peroxide Concentration (ppm) |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |

## Page 4

constant. The rate constants are related to the equilibrium constant in concentration units \( K_c \)

\[
k_{ri} = \frac{k_{fi}}{K_{ci}} \quad [4]
\]

and the equilibrium constant in concentration units is related to the equilibrium constant in pressure units, \( K_p \), by:

\[
K_{ci} = K_{pi} \left( \frac{P_{atm}}{RT} \right) \sum_{i=1}^{K} v_{ri}, \quad [5]
\]

where: \( P_{atm} \) denotes a pressure of 1 atm. Thus, \( K_{ci} \) can be determined from thermodynamic properties, using the following expression:

\[
K_{pi} = \exp \left( \frac{\Delta S_{i}^{\circ}}{R} - \frac{\Delta H_{i}^{\circ}}{RT} \right), \quad [6]
\]

where: \( S^{\circ} \) and \( H^{\circ} \) are entropy and enthalpy at standard state conditions, respectively.

The thermodynamic properties of many compounds are given within CHEMKIN (7) as polynomial functions of temperature. For those chemical species in the heptane and chlorobenzene mechanisms that were not tabulated in CHEMKIN, the properties were calculated using Benson's (8) group additivity principle as programmed in the computer code THERM (9,10).

**Sensitivity Analysis**

The use of sensitivity analysis is an important step in detailed kinetic modeling. The relative importance of each reaction on the destruction or formation of a particular species can be inferred by this type of analysis. This serves to screen, discard, and rank the reactions. Sensitivity analysis provides a unique insight of the reaction sequence, helping to understand the mechanisms of enhancement or inhibition.

**Formation of the Radical Pool**

The formation of the pool of very reactive radicals OH, H and O in nonflame oxidation is achieved through the downstream reactions of the radicals produced initially.

The principal reactions (11) for the generation of the radical pool without addition of \( H_2O_2 \) are:

\[
H + O_2 \rightarrow O + OH \quad [7]
\]

\[
O + H_2 \rightarrow H + OH \quad [8]
\]

\[
O + H_2O \rightarrow OH + OH \quad [9]
\]

\[
H_2 + OH \rightarrow H_2O + H. \quad [10]
\]

The first three reactions generate two radicals each and the fourth one gives the important H atom, which can go back and generate two radicals by the first reaction. However, after exiting the flame zone of an incinerator and cooling by more than 700°C, these reactions essentially cease to occur.

The addition of hydrogen peroxide can be a major source of radicals at the much lower temperatures in the mixed gas streams in a secondary combustion zone of a hazardous waste incinerator:

\[
H_2O_2 \rightarrow OH + OH \quad [11]
\]

\[
H_2O_2 \rightarrow HO_2 + H \quad [12]
\]

Reaction [11], which generates two OH radicals for each hydrogen peroxide molecule, is much more probable because breaking the O-O bond requires less energy (34 kcal/mol) than the HOO-H bond (259 kcal/mol), which must be broken for reaction [12] to occur (12). At higher concentrations of hydrogen peroxide, another reaction can occur, namely:

\[
H_2O_2 + OH \rightarrow HO_2 + H_2O. \quad [13]
\]

The hydroperoxyl radical (\( HO_2 \)) is not as reactive as H, O, or OH and therefore plays a minor role in alkane oxidation. But \( HO_2 \) can be important in the oxidation of aromatics, as will be discussed subsequently.

Termination reactions are those that consume two radicals:

\[
H + H + M \rightarrow H_2 + M \quad [14]
\]

\[
O + O + M \rightarrow O_2 + M \quad [15]
\]

\[
O + H + M \rightarrow OH + M \quad [16]
\]

\[
H + OH + M \rightarrow H_2O + M. \quad [17]
\]

**THE MECHANISM OF INCINERATION OF HEPTANE**

It is beyond the scope of this paper to present the entire detailed mechanism for each compound; however, the main points are discussed briefly.

## Page 5

Initiation Reactions

A pool of radicals is necessary for rapid chain branching propagating oxidation reactions to occur. In postflame gases, for the unenhanced case, the reactions that begin the generation of a radical pool are most commonly the thermal decomposition of the VOC molecules into two alkyl radicals. For n-heptane the major products of molecular decomposition are

\[
C_7H_{16} \rightarrow p - C_4H_9 + C_3H_7 \quad [18]
\]

\[
C_7H_{16} \rightarrow 1 - C_5H_{11} + C_2H_5. \quad [19]
\]

Breaking a C-H bond to produce H atoms (which requires about 104 kcal/mol) is very slow compared to the thermal decomposition of heptane (C-C bond cleavage requires about 90 kcal/mole).

Abstraction Reactions

Once a suitable pool of radicals is available, the oxidation of hydrocarbons takes place by a chain-branching radical attack and conversion to smaller fragments, eventually leading to \(C_1\) and \(C_2\) species. Alkyl radicals are formed by abstraction of hydrogen atoms from the original parent molecule by the attack of the small radicals and free atoms (H, O, OH, \(HO_2\)).

In fuel-lean situations, and temperatures in the range of 700°K, the reactions with OH radicals are dominant, followed to a lesser extent by reactions with O atoms. Abstraction of H atoms from a primary site (those attached to carbon atoms at both ends of the molecule) is similar for different molecules; the same is true for secondary (attached to intermediate carbons) and tertiary sites (one hydrogen attached to a branched alkane, at the branch position). This fact was used initially to estimate the rate of abstraction reactions in heptane from experimental data of shorter alkanes, such as propane or butane (13).

Alkyl Radical Reactions

The alkyl radicals can react through four possible pathways, including (1) thermal decomposition involving the elimination of an alkene, producing a shorter chain alkyl radical, (2) reaction with \(O_2\) to form the corresponding alkene by hydrogen abstraction, (3) reaction with O atoms to form an aldehyde and an alkyl radical, and (4) recombination and disproportionation, to form a longer chain alkyl radical and one hydrogen atom.

The thermal decomposition pathway is by far most prevalent for the longer chain alkyl radicals. Thus, alkyl radicals decompose quickly to form alkenes and successively smaller alkyl radicals. The newly formed alkyl radicals will decompose in a similar fashion. This process will continue until ethyl (\(C_2H_5\)) and methyl (\(CH_3\)) radicals are obtained (13).

The relative rates of formation of \(CH_3\) and \(C_2H_5\) play an important role in the extent of reaction. \(C_2H_5\) leads rapidly to chain branching by thermal decomposition into ethylene (\(C_2H_4\)) and H atoms. \(CH_3\) is relatively unreactive, because it does not decompose to form smaller fragments or reactive H atoms. Instead, these radicals recombine to form ethane (\(C_2H_6\)), resulting in chain termination (11).

\[
C_2H_5 \rightarrow C_2H_4 + H \quad [20]
\]

\[
CH_3 + CH_3 \rightarrow C_2H_6. \quad [21]
\]

Intermediate Olefins

The oxidation of the alkenes occurs by addition to the double bond, and abstraction reactions with the active radicals, H, O, OH and \(HO_2\). Those reactions follow different paths that lead—usually through aldehyde and ketone species—into CO and \(H_2\). It has been found experimentally that aldehydes or ketones are produced by reaction of the alkenes with OH radicals. At high temperatures, the reaction is by direct addition of the OH to the double bond. For pentene, the product would be formaldehyde and butyl radical, which are formed after the OH addition:

\[
C_5H_{10} + OH \rightarrow CH_2O + p - C_4H_9. \quad [22]
\]

Mechanism for \(C_4\) and Below

The reactions and rate constants for \(C_4\) and shorter hydrocarbons have been extensively studied; there is good agreement on the reactions composing this mechanism. The reaction rate constants have been determined experimentally and excellent critical surveys have been completed (11,13,14). Some important reactions leading to carbon monoxide formation are:

\[
C_3H_6 + O \rightarrow C_2H_4 + CH_2O \quad [23]
\]

\[
CH_2O + M \rightarrow HCO + H + M \quad [24]
\]

\[
C_2H_4 + O \rightarrow HCO + CH_3 \quad [25]
\]

\[
HCO + O \rightarrow CO + OH. \quad [26]
\]

Final Reactions

Recombination of the smallest radicals in the chain, \(CH_3\) and \(C_2H_5\), are slightly chain terminating

## Page 6

Recombination reactions for the longer radicals are unimportant because their rates cannot compete with the rapid thermal dissociation.

The rate of formation of \( \text{NO}_x \) is only rapid at flame temperature (about \( 1650^\circ \text{C} \)) so consideration of \( \text{NO}_x \) reactions are excluded from this paper.

The final reactions involve the oxidation of \( \text{H}_2 \) to water, and the oxidation of \( \text{CO} \) to carbon dioxide. These reactions occur mainly by reaction with the very reactive \( \text{OH} \) radicals (15):

\[
\text{H}_2 + \text{OH} \rightarrow \text{H}_2\text{O} + \text{H} \quad [30]
\]

\[
\text{CO} + \text{OH} \rightarrow \text{CO}_2 + \text{H}. \quad [31]
\]

MECHANISM OF CHLOROBENZENE INCINERATION

The oxidation of chlorobenzene was assumed to follow a simplified scheme characterized by the following steps:

1. Dissociation to produce \( \text{Cl} \) and Phenyl radical.
2. Displacement of the \( \text{Cl} \) atom by \( \text{H} \), \( \text{OH} \), \( \text{O} \) and \( \text{HO}_2 \) radicals. The major products are benzene, phenyl radicals, free chlorine atom and hydrochloric acid.
3. Ring opening by addition reactions with \( \text{O}_2 \), \( \text{HO}_2 \), \( \text{O} \) or \( \text{OH} \) to form oxygenated aromatic complexes. The oxygenated \( \text{C}_6 \) species break down through loss of \( \text{CO} \) into a \( \text{C}_5 \) species.
4. Oxidative process of the \( \text{C}_5 \) species to a \( \text{C}_4 \) species, followed by a rapid sequence of events that results in many \( \text{C}_2 \) species.
5. The \( \text{C}_2 \) species are oxidized to \( \text{CO} \) and later to \( \text{CO}_2 \).

Initiation Reactions

In a radical poor situation the initiation reaction can be the dissociation of chlorobenzene (\( \text{C}_6\text{H}_5\text{Cl} \)). Due to the lower \( \text{C}-\text{Cl} \) bond energy, this bond breaks preferentially, producing chlorine (\( \text{Cl} \)) and phenyl radical (\( \text{C}_6\text{H}_5 \)) (16):

\[
\text{C}_6\text{H}_5\text{Cl} \rightarrow \text{C}_6\text{H}_5 + \text{Cl}. \quad [32]
\]

It can be assumed that other radicals will react with \( \text{C}_6\text{H}_5\text{Cl} \) by a similar addition reaction, which would result, by decomposition, in the displacement of the \( \text{Cl} \).

In the case of \( \text{OH} \), the result would be phenol (\( \text{C}_6\text{H}_5\text{OH} \)):

\[
\text{C}_6\text{H}_5\text{Cl} + \text{OH} \rightarrow (\text{C}_6\text{H}_5)\text{ClOH} \rightarrow \text{C}_6\text{H}_5\text{OH} + \text{Cl}. \quad [33]
\]

For \( \text{O} \) attack, the product would be the important phenoxy radical (\( \text{C}_6\text{H}_5\text{O} \)):

\[
\text{C}_6\text{H}_5\text{Cl} + \text{O} \rightarrow (\text{C}_6\text{H}_5)\text{ClO} \rightarrow \text{C}_6\text{H}_5\text{O} + \text{Cl}. \quad [34]
\]

The attack of \( \text{HO}_2 \) in a similar displacement reaction probably results in a phenoxy radical, \( \text{OH} \) and \( \text{Cl} \):

\[
\text{C}_6\text{H}_5\text{Cl} + \text{HO}_2 \rightarrow \text{C}_6\text{H}_5\text{O} + \text{OH} + \text{Cl}. \quad [35]
\]

Phenyl Radical Oxidation

A major feature during the oxidation of aromatics is the opening of the ring structure. At our temperatures of interest the first steps of ring opening are likely by reactions with molecular oxygen (\( \text{O}_2 \)), atomic oxygen (\( \text{O} \)), or hydroperoxyl radical (\( \text{HO}_2 \)). The reaction with \( \text{O}_2 \) in air dilutions of \( \text{VOCs} \) is especially important for the abundance of \( \text{O}_2 \), the apparent reaction is an exothermic metathesis producing a phenoxy radical (\( \text{C}_6\text{H}_5\text{O} \)):

\[
\text{C}_6\text{H}_5 + \text{O}_2 \rightarrow \text{C}_6\text{H}_5\text{O} + \text{O}. \quad [36]
\]

This reaction not only gives the phenoxy radical, which is a key step in the ring opening sequence, but also becomes a branching reaction by the generation of one \( \text{O} \) atom.

Formation of phenoxy by reaction with \( \text{O} \), is a radical-radical reaction, and consequently an unlikely source of \( \text{C}_6\text{H}_5\text{O} \):

\[
\text{C}_6\text{H}_5 + \text{O} \rightarrow \text{C}_6\text{H}_5\text{O}. \quad [37]
\]

The reaction with \( \text{HO}_2 \) on the other hand has been found to be responsible for some peroxy formation (17), and the reaction proceeds through the decomposition of a phenylhydroperoxide (\( \text{C}_6\text{H}_5\text{OOH} \)) intermediate:

\[
\text{C}_6\text{H}_5 + \text{HO}_2 \rightarrow \text{C}_6\text{H}_5\text{OOH} \rightarrow \text{C}_6\text{H}_5\text{O} + \text{OH}. \quad [38]
\]

Production of phenol by \( \text{OH} \) recombination with the phenyl radical

## Page 7

has not been reported and seems unlikely (17).

Reactions of Benzene \((C_6H_6)\)

Benzene can react with H, OH, or O radicals. Reaction with H forms the cyclohexadienyl radical \((C_6H_7)\) by addition, but this adduct quickly decomposes back to reactants, in essence resulting in no reaction. But hydrogen abstraction is possible (18):

\[
C_6H_6 + H = C_6H_5 + H_2. \tag{40}
\]

Although much discussion remains about the actual pathways, reaction with OH apparently can follow two distinct directions. The first one is abstraction of one ring hydrogen producing a phenyl radical:

\[
C_6H_6 + OH \rightarrow C_6H_5 + H_2O. \tag{41}
\]

The second one is by addition to the ring and displacement of an H to give phenol \((C_6H_5OH)\):

\[
C_6H_6 + OH \rightarrow C_6H_5OH \rightarrow C_6H_5OH + H. \tag{42}
\]

The abstraction reaction is the preferred pathway. Oxygen atoms can also add to the benzene molecule giving again phenol (23):

\[
C_6H_6 + O \rightarrow C_6H_5OH. \tag{43}
\]

But it can also produce phenoxy \((C_6H_5O)\) and one H, which should be the most probable pathway:

\[
C_6H_6 + O \rightarrow C_6H_5O + H. \tag{44}
\]

Reaction with \(O_2\) produces phenoxy, probably through the dissociation of an intermediate addition adduct \((C_6H_5OOH)\):

\[
C_6H_6 + O_2 = C_6H_5O + OH. \tag{45}
\]

Thermal dissociation is not very important because of the high activation energy:

\[
C_6H_6 = C_6H_5 + H. \tag{46}
\]

Reactions of Phenol

The most probable reactions in an oxidizing atmosphere are hydrogen abstraction by the radicals producing phenoxy:

\[
C_6H_5OH + OH \rightarrow C_6H_5O + H_2O \tag{47}
\]

\[
C_6H_5OH + H_2O \rightarrow C_6H_5O + H_2O \tag{48}
\]

\[
C_6H_5OH + O_2 \rightarrow C_6H_5O + H_2 \tag{49}
\]

\[
C_6H_5OH + H \rightarrow C_6H_5O + H_2 \tag{50}
\]

\[
C_6H_5OH + O \rightarrow C_6H_5O + OH. \tag{51}
\]

Reactions of Phenoxy \((C_6H_5O)\)

The basic reactions of phenoxy produce the cyclopentadienyl radical \((C_5H_5)\) by expulsion of CO:

\[
C_6H_5O \rightarrow C_5H_5 + CO. \tag{52}
\]

Reactions of the Cyclopentadienyl Radical \((C_5H_5)\) and Cyclopentadiene \((C_5H_6)\)

Cyclopentadienyl is a very stable radical. Reaction with O produces cyclopentadienonyl radical \((C_5H_5O)\), which leads into cyclic structure opening by producing butadienyl radical \((C_4H_5)\) and expelling a CO,

\[
C_5H_5 + O \rightarrow C_5H_5O \tag{53}
\]

\[
C_5H_5O \rightarrow C_4H_5 + CO \tag{54}
\]

and the aromatic ring is opened.

A very similar reaction probably occurs with \(H_2O_2\):

\[
C_5H_5 + H_2O_2 \rightarrow C_5H_5O + OH. \tag{55}
\]

Reaction with OH gives cyclopentadienolyl which later decomposes to vinyl acetylene \((C_4H_4, CH_2 = CH-C = CH)\) and formyl radical \((HCO)\) effectively breaking the ring:

\[
C_5H_5 + OH = C_5H_4OH \tag{56}
\]

\[
C_5H_4OH \rightarrow C_4H_4 + HCO. \tag{57}
\]

Again, the aromatic ring is opened.

Reactions of \(C_4\) and Smaller Species

These reactions are essentially the same as discussed previously for heptane.

Formation of Polynuclear Aromatics

Over time in our experiments, black deposits formed at several parts of the apparatus and were especially visible on the inside of the quartz tube at the outlet of the reactor and at the first and second valves downstream from the reactor. That deposit was "soot," which is a common product of the ox-

## Page 8

idation of aromatics and more significant from chlorinated aromatics.

Those carbon solids can account for up to 35% of the destruction of the VOC (16), thus the reactions leading into the formation of the deposits need to be included in a detailed model. Analysis of other soot material by Ritter and Bozelli (16) indicated the presence of: biphenyl; chlorobiphenyl and dichlorobiphenyl; and chlorinated terpenyls and triphenylenes. Some typical reactions included in our mechanism were:

\[
C_6H_5 + C_6H_5Cl \rightarrow C_{12}H_9Cl + H \quad [58]
\]

\[
C_6H_5 + C_6H_5 \rightarrow C_{12}H_{10}. \quad [59]
\]

Effect of Chlorine in the Incineration Mechanism

As described above, the initial reactions produce chlorine atom displacement, which results in either free chlorine atoms or HCl. The presence of these species have been shown to inhibit CO oxidation (19,20).

The overall VOC oxidation mechanism is also inhibited because Cl is attacked by radicals preferably over the hydrocarbon. The following reactions are a sample of reactions leading to inhibition of the oxidation by scavenging of the radicals:

\[
Cl + HO_2 \rightarrow HCl + O_2 \quad [60]
\]

\[
ClO + O \rightarrow O_2 + Cl. \quad [61]
\]

OPTIMIZATION OF THE MODELS

Initially our mechanistic models were developed from theory and literature. They needed to be optimized. The objective of this optimization was to "calibrate" the models with the DRE data obtained in the laboratory experiments. This was an iterative process involving the following steps:

1. Run CHEMKIN to determine model predictions using initial rate parameters.
2. Analyze model predictions using CHEMKIN.
3. Determine the main reactions affecting the destruction of the VOC by sensitivity analysis.
4. Statistically compare the model predictions using CHEMKIN—with a selected set of the experimental data.
5. Adjust Arrhenius parameters for certain key reactions to try to improve model performance.
6. Repeat steps (4) and (5) as needed.

The relative importance of the reactions in the system towards the destruction of the VOC can be measured by the normalized sensitivity coefficients (21). The CHEMKIN package contains a powerful sensitivity analysis program named SENKIN (22), which is used in combination with CHEMKIN.

Analysis of the normalized sensitivities allowed the authors to produce a ranking of the reactions in the model, from most sensitive to least sensitive. This ranking of reactions provided a valuable tool for the analysis of the main pathways through which the VOC destruction proceeds.

The sensitivities of the reactions involving the enhancer—observed in their relationship to the main pathways—indicated the important reactions of the peroxide effect. Using sensitivities for the two cases of experiments—with and without \(H_2O_2\) addition—gave supporting information on the role of the enhancers.

Statistic to Quantify the Model Optimization

The statistic to measure the goodness of fit of the kinetic model to the experimental data was a simple sum of squares of the residuals, defined as follows:

\[
S^2 = \Sigma \{(C_{VOC,e} - C_{VOC,m})^2/C_{VOC,m}\}, \quad [62]
\]

where: \(S^2\) is the statistic of measurement, \(C_{VOC}\) refers to the concentration of the VOC and \(m\) and \(e\) to the model and experiment, respectively.

The iterative process to optimize the model involved repetitive analysis, in which values of the kinetic parameters \(A\) or \(E\) were adjusted (for one reaction) and the model rerun. The process was continued by adjusting the parameters of several key reactions, attempting to minimize \(S^2\).

The Optimized Heptane Model

The reactions adjusted during the optimization with the new rate parameters are listed in Table 3. The final sensitivity analysis for the modified heptane model at \(662^\circ C\), 94 ppm \(H_2O_2\) and 0.1 s reaction time are shown in Fig. 2. A sensitivity analysis conducted for the same conditions with no peroxide addition showed the most important reaction to be the thermal dissociation of heptane.

Figure 3 shows the concentration of heptane remaining as predicted by the model compared with the experiments for \(650^\circ C\) with 190 ppm \(H_2O_2\) added. Additionally, the initial (non-optimized) model predictions were included in the same graphs. Comparing the initial model with the final model serves to demonstrate the improvements gained by the model optimization. The steep slope of the curves at the initiation, for the cases of peroxide addition, compared with the no addition cases, highlight the rapid initial destruction effect of the OH radicals.

## Page 9

TABLE 3 Reactions Adjusted in Optimizing the Heptane Model

| # | Reaction | A | b | E |
|----|----------|----|----|----|
| 1 | \(C_7H_{16} \rightarrow p - C_4H_9 + nC_3H_7\) | 1E17 | 0 | 81200 |
| 2 | \(C_7H_{16} \rightarrow 1 - C_5H_{11} + C_2H_5\) | 9E17 | 0 | 81200 |
| 8 | \(C_7H_{16} + O \rightarrow 2 - C_7H_{15} + OH\) | 6E15 | 0 | 1068 |
| 9 | \(C_7H_{16} + O \rightarrow 3 - C_7H_{15} + OH\) | 1E13 | 0 | 1068 |
| 11 | \(C_7H_{16} + OH \rightarrow 1 - C_7H_{15} + H_2O\) | 5E12 | 0 | 1800 |
| 12 | \(C_7H_{16} + OH \rightarrow 2 - C_7H_{15} + H_2O\) | 1E11 | 0 | 2000 |
| 13 | \(C_7H_{16} + OH \rightarrow 3 - C_7H_{15} + H_2O\) | 1E11 | 0 | 2000 |
| 14 | \(C_7H_{16} + OH \rightarrow 4 - C_7H_{15} + H_2O\) | 3.3E12 | 0 | 860 |
| 21 | \(1 - C_7H_{11} \rightarrow 2 - C_5H_{11}\) | 9.9E12 | 0 | 19000 |
| 24 | \(C_5H_{10} + OH \rightarrow p - C_4H_9 + CH_2O\) | 3E14 | 0 | 0 |
| 77 | \(C_5H_4 + OH \rightarrow C_2H_3 + H_2O\) | 3E14 | 0 | 3500 |
| 98 | \(CH_3 + O_2 \rightarrow CH_3O + O\) | 3.85E13 | 0 | 29100 |
| 105 | \(CH_3HCO + O \rightarrow CH_3CO + OH\) | 5.0E12 | 0 | 1793 |
| 120 | \(CH_2O + OH \rightarrow HCO + H_2O\) | 9E13 | 0 | 500 |
| 149 | \(HO_2 + HO_2 \rightarrow H_2O_2 + O_2\) | 3E13 | 0 | 0 |
| 154 | \(H_2O_2 + M \rightarrow OH + OH + M\) | 5E16 | 0 | 45600 |
| 158 | \(OH + H_2O_2 \rightarrow H_2O + HO_2\) | 4E12 | 0 | 1000 |

Note: from sensitivity study, the most important reaction is 154.

Optimization of the Chlorobenzene Model
For the reactions optimized for the heptane model, which also were part of the \(C_6H_5Cl\) mechanism, the values of the optimized parameters were included at the start in the cholorobenzene model. Sensitivity analyses helped identify the relatively important reactions involved in chlorobenzene destruction, in each case (with or without the addition of \(H_2O_2\)).

An optimization statistic was calculated similar to that for heptane but for more experimental conditions. Table 4 is a list of the reactions and their new adjusted parameters. Sensitivity analysis of the final model was done to produce a definitive ranking of the reactions important in chlorobenzene destruction (see Fig. 4).

Analysis of the Model
After adjusting the parameters, the final model was run for all temperatures and all \(H_2O_2\) injection rates. The model was not perfect but adequately depicted the destruction of chlorobenzene; one example is shown in Fig. 5.

The apparently anomalous initial inhibition effect of the addition of water and water-peroxide (low concentrations) mixtures that were observed in the experiments (4) is well replicated by the model. It is noted that at sufficiently high temperatures, water itself is a source of OH radicals. The predicted DRE for the no injection case is higher than that predicted with pure water added (0 ppm \(H_2O_2\)) and higher than that predicted with low \(H_2O_2\) concentrations. As the peroxide increases, however, the enhancement effect of \(H_2O_2\) is observed.

The inhibition can be caused by the scavenging of \(HO_2\) radicals through recombination reactions. At higher concentrations of \(H_2O_2\), the production of \(HO_2\) radicals through reaction [13] becomes significant. The \(HO_2\) radicals are not generated directly from \(H_2O_2\) dissociation (which dissociates preferably to two OH radicals), but result from downstream reactions, primarily the OH attack on the \(H_2O_2\) molecule.

Another reaction (between \(H + H_2O_2\) to give \(H_2 + HO_2\)) could potentially use up available \(H\) atoms and stop chain branching via reaction [7]. However, in the post flame gases of an incinerator with plenty of excess oxygen, the concentration of \(H\) atoms will be extremely low (24), so that neither reaction [7], nor the direct reaction of \(H\) with \(H_2O_2\) is likely to be significant.

Thus, initial OH radicals generated from reaction [12] do not contribute directly to the chlorobenzene destruction; instead, \(HO_2\) radicals produced from reaction [13] play the principal role in the mechanism. This finding suggests fundamentally different mechanisms for the enhancement effect of hydrogen peroxide in heptane and chlorobenzene.

The usefulness of hydrogen peroxide injection for enhancement of incineration will be dictated by site-specific considerations. For example, if an incinerator is meeting all regulatory DRE and permit

## Page 10

TABLE 4 Reactions Adjusted in Optimizing the Chlorobenzene

| # | Reaction | A | b | E |
|----|----------|----|----|----|
| 1 | \(C_6H_5Cl = C_6H_5 + Cl\) | 7.1E15 | 0 | 75500 |
| 5 | \(C_6H_5Cl + Cl \rightarrow C_6H_4Cl + HCl\) | 3E12 | 0 | 12800 |
| 8 | \(C_6H_5Cl + O = C_6H_5 + Cl\) | 5E12 | 0 | 13000 |
| 9 | \(C_6H_5Cl + HO_2 = C_6H_5O + OH + Cl\) | 2.15E13 | 0 | 12450 |
| 23 | \(C_6H_5OH = C_6H_5O + H\) | 9.5E15 | 0 | 90700 |
| 25 | \(C_6H_5O \rightarrow C_5H_5 + CO\) | 1E10 | 0 | 50100 |
| 185 | \(O + HCl = OH + Cl\) | 3E12 | 0 | 8000 |
| 186 | \(OH + HCl = Cl + H_2O\) | 2E12 | 0 | 2000 |

Note: from sensitivity study, the most important reaction is 9.

requirements, then using hydrogen peroxide to save a bit of fuel by lowering the required temperature may not be cost effective. However, if an existing RCRA incinerator is being considered for TSCA wastes (in which case the DRE must be increased from 99.99% to 99.9999%), then using \(H_2O_2\) to achieve the increased DRE goal may be very cost effective.

SUMMARY

Detailed kinetic models of heptane and chlorobenzene incineration using hydrogen peroxide as an enhancer have been developed. The model for heptane involves 44 chemical species participating in 160 reactions. The model for chlorobenzene involves 62 chemical species participating in 212 reactions. These models are proposed to represent the chemical reactions occurring during incineration of these compounds in a nonflame flow reactor. The models are suited for applications with the CHEMKIN kinetic package. Thermodynamic data for 10 species not available in the CHEMKIN data base were developed as polynomial fits in the CHEMKIN format.

CONCLUSIONS AND RECOMMENDATIONS

The introduction of hydrogen peroxide into a hot air stream with premixed vapors of heptane or chlorobenzene increased the DRE of those VOCs at the conditions of these experiments.

These models can be used for the prediction of incineration DRE and exhaust gases composition of the pure compound. Subsets of the reaction mechanism can be used for other incineration or combustion oxidation cases, but care must be used since the models necessarily reflect the specific experimental conditions used in the investigation.

From the model sensitivities it was concluded that when \(H_2O_2\) is added to the hot gases, the thermal dissociation of the peroxide molecule into two OH radicals constitutes the most sensitive (important) reaction towards heptane destruction. This reaction is followed in importance by the hydrogen abstraction reactions occurring by the attack of OH radicals on the parent molecule. This explains the enhancement effect of \(H_2O_2\) on n-heptane. The supplemental OH radicals supplied by the thermal dissociation of the peroxide molecule initiate directly the destruction of the heptane molecule. That effect occurs by hydrogen abstraction reactions dominated by OH radicals.

The experiments with chlorobenzene indicated that peroxide enhances the destruction of \(C_6H_5Cl\) in the range of the experimental conditions. However, the concentrations of peroxide required to obtain this benefit were higher than those used in the heptane experiments.

FIGURE 4. Sensitivity analysis for chlorobenzene model at 725°C, 3363 ppm \(H_2O_2\), and 0.1 s residence time (note: reaction 9 is \(C_6H_5Cl + HO_2 \rightarrow C_6H_5O + OH + Cl\)).

## Page 11

From the sensitivity analysis of the final chloro-benzene model, it was concluded that, when hydrogen peroxide is added, the major reaction in the destruction of the chlorobenzene molecule is the attack by \(\text{H}_2\text{O}_2\) radicals on the chlorobenzene molecule producing phenoxy radicals.

The role of \(\text{H}_2\text{O}_2\) is that of indirect generator of \(\text{HO}_2\) radicals. Since the direct dissociation of \(\text{H}_2\text{O}_2\) to give \(\text{HO}_2\) radicals cannot compete with its dissociation into \(\text{OH}\) radicals, those are generated, instead, by the attack of \(\text{OH}\) radicals on the \(\text{H}_2\text{O}_2\) molecule. Other downstream reactions also contribute in the formation of more \(\text{HO}_2\) radicals.

It can be seen that the enhancement effect of the peroxide addition is not direct-as for heptane-but depends on other reactions to produce the \(\text{HO}_2\) radicals. This fact can be the explanation for the larger concentrations of \(\text{H}_2\text{O}_2\) needed for chlorobenzene incineration enhancement compared with heptane.

When hydrogen peroxide is not added, the radical pool formation is initiated by the slower thermal dissociation of the parent molecules, either the splitting of the heptane, or the liberation of the chlorine atom from the \(\text{C}_6\text{H}_5\text{Cl}\) molecule.

REFERENCES

1. Oppelt, E. T. Incineration of hazardous wastes-A critical review. J. of the Air Poll. Control Assoc. 37: 558 (1987).
2. Cooper, C. D., Clausen, C. A., Tomlin, D., Hewett, M., and Martinez A. Enhancement of organic vapor incineration using hydrogen peroxide. J. Hazardous Materials 27: 273 (1991).
3. Martinez, A., Geiger, C., Hewett, M., Clausen, C. A., and Cooper, C. D. Using hydrogen peroxide or ozone to enhance the incineration of volatile organic vapors. Waste Management 13: 261 (1993).
4. Dellinger, B. and Hall, D. L. Surrogate compounds for monitoring the effectiveness of incineration systems. Hazardous Waste Management 36: 179 (1986).
5. Frenklach, M. Modeling. In: Combustion Chemistry, Gardner, W. C., Jr. (ed.), chapter 7, pp. 423-453. Springer-Verlag, NY (1984).
6. Kee, R. J., Rupley, F. M., and Miller, J. A. CHEMKIN-II: A Fortran chemical kinetics package for the analysis of gas-phase chemical kinetics. SAND 8-8009-UC-401, Sandia National Laboratories (1989).
7. Kee, R. J., Rupley, F. M., and Miller, J. A. CHEMKIN thermodynamic data base. SAND 87-8215B.UC-4, Sandia National Laboratories (1991).
8. Benson, S. W. Thermochemical Kinetics: Methods for the Estimation of Thermodynamic Data and Rate Parameters, 2nd ed. John Wiley & Sons, NY (1976).
9. Ritter, E. THERM: A computer code for estimating thermodynamic properties for species important to combustion and reaction modeling. J. Chemical Inf. Computer Science 31: 400 (1991).
10. Bozelli, J. W. and Ritter, E. R. THERM User's Manual. Unpublished manuscript (1990).
11. Westbrook, C. K. and Dryer, F. L. Chemical kinetic modeling of hydrocarbon combustion. Prog. Energy Combustion Sci. 10: 1 (1984).
12. Sanderson, R. T. Simple Inorganic Substances. Robert E. Krieger Publishing Co., Malabar, FL (1989).
13. Warnatz, J. The mechanism of high temperature combustion of propane and butane. Combustion Science and Technology 34: 177 (1983).
14. Westbrook, C. K. Chemical kinetic modeling of higher hydrocarbon fuels. AIAA Journal 24: 2002 (1986).
15. Warnatz, J. Rate coefficients in the C/H/O system. In: Combustion Chemistry, Gardiner, W. C., Jr. (ed.), chapter 5, pp. 197-360. Springer-Verlag, NY (1984).
16. Ritter, E. R. and Bozzelli, J. W. Reactions of chlorinated benzenes in \(\text{H}_2\) and in \(\text{H}_2/\text{O}_2\) mixtures: Thermodynamic implications on pathways to dioxin. Combustion Science and Technology, 74: 117 (1990).
17. Brezinsky, K. The high temperature oxidation of aromatic hydrocarbons. Prog. Energy Combustion Science 12: (1986).
18. Bittker, D. A. Detailed mechanism for oxidation of benzene. Combustion Science and Technology 79: 49 (1991).
19. Chang, W. D., Karra, S. B. and Senkan, S. M. A computational study chlorine inhibition of CO flames. Combustion and Flame 69: 113 (1987).
20. Roesler, J. F., Letter, A. E. and Dryer, F. L. The inhibition of \(\text{CO}/\text{H}_2\text{O}/\text{O}_2\) reaction by trace quantities of HCl. Combustion Science and Technology 82: 87 (1992).
21. Tilden, J. W., Costanza, V., McRae, G. J., and Seinfield, J. H. Sensitivity analysis of chemically reacting systems. Springer Series in Chemical Physics 18, Ebert, K. H., Deufhard, P., and Jager, W., eds., p. 69. Springer-Verlag, NY (1981).
22. Lutz, A. E., Kee, R. J., and Miller, J. A. SENKIN: A Fortran program for predicting gas phase chemical kinetics with sensitivity analysis. SAND 87-8248 VC-401, Sandia National Laboratories (1991).
23. Sloane, T. M. Reaction product identification from \(\text{O}(\text{3P}) + \text{benzenes}\), toluene, and 1,3,5-trimethylbenzene collisions in crossed molecular beams. J. Chemical Physics 67: 2267-2274 (1977).
24. Tsang, W. and Shaub, W. Chemical processes in the incineration of hazardous materials. In: Detoxification of Hazardous Waste, Exner, J. H. (ed.), chapter 2, pp. 41-59. Ann Arbor Science, Ann Arbor, MI (1982).

