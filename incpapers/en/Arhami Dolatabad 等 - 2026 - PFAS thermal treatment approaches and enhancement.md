## Page 1

PFAS thermal treatment approaches and enhancement

Alireza Arhami Dolatabad \(^{1}\), Jens Blotevogel \(^{2}\), Mohamed Ateia \(^{3,4}\), Jiamin Mai \(^{1}\), Ravi Naidu \(^{5}\), Kurt Pennell \(^{6}\), Joseph J. Pignatello \(^{7}\), Anthony Rappe \(^{8}\), Mohammedoor Altarawneh \(^{9}\), Lloyd Winchell \(^{10}\), Xuejia Zhang \(^{1}\) & Feng Xiao \(^{11}\)

Abstract

Thermal technologies, including incineration, pyrolysis and thermal desorption, are full-scale options for removing per- and polyfluoroalkyl substances (PFAS) from contaminated media. However, these thermal treatments generate products of incomplete destruction (PIDs), and complete PFAS mineralization is rarely achieved below 950 °C. In this Review, we examine the thermal degradation and mineralization pathways of PFAS and the PID-formation mechanisms, and highlight innovative strategies to enhance PFAS mineralization at reduced temperatures. PFAS-removal efficiencies are excellent (over 90%) across thermal technologies provided that high temperatures (above 700 °C) are used; however, mineralization efficiencies are generally less than 40% at temperatures below 700 °C and accompanied by the formation of PIDs, including perfluorocarbon greenhouse gases. Thermal phase transitions of PFAS (solid or sorbed to molten to vapour states) typically precede PFAS decomposition. Vapour containment is therefore essential to minimize fugitive emissions. The use of additives (activated carbon, alkali metals, alkaline-earth metals and platinum-group metals) can substantially minimize PID formation and improve mineralization (to more than 95%) at moderate temperatures (200–500 °C). However, additive-enhanced approaches are at varying stages of readiness, and further validation and process optimization are needed prior to large-scale implementation.

| Sections    |    |
|--------------|------|
| Introduction |    |
| Common treatment approaches |    |
| Degradation and mineralization mechanisms |    |
| Additive-enhanced thermal mineralization |    |
| Summary and future directions |    |

## Page 2

Review article

Key points

• The thermal degradation of per- and polyfluoroalkyl substances (PFAS) is linked to their phase transitions, which determine whether degradation occurs in the condensed or vapour phase. Understanding these phase-dependent PFAS degradation processes and correspondingly incorporating melting, volatilization and gas-phase reactions into reactor design will be necessary to mitigate fugitive PFAS emissions.

• The efficiency of conventional thermal technologies for PFAS degradation varies with temperature, oxygen availability and the material being treated. The major drawbacks of these systems include incomplete PFAS mineralization, the formation of products of incomplete destruction (PIDs) and fugitive PFAS emissions.

• PIDs, which include fluorinated greenhouse gases, result from chain-scission and radical-mediated pathways. The apparent PFAS degradation estimated by the mass loss often overestimates the true extent of mineralization, because PFAS can transform into PIDs instead of into final inorganic products.

• Granular activated carbon increases the mineralization of perfluoroactoanoic acid and its homologues by as much as tenfold at 400 °C or less by concentrating PFAS vapours on its surface, facilitating C–F bond cleavage, and suppressing PID formation. However, its performance is moderate for high-boiling-point PFAS (such as perfluoroactoane sulfonic acid) and needs to be further improved.

• The addition of alkali and alkaline-earth metal additives converts fluorine radicals and hydrogen fluoride (fluorane, HF) into stable inorganic calcium fluoride (CaF₂), resulting in PFAS mineralization of more than 95% at 500 °C while quenching HF and volatile PID emissions.

Introduction

Per- and polyfluoroalkyl substances (PFAS) comprise a group of synthetic chemicals that have been in production since the 1950s<sup>1–3</sup> and are used in a wide variety of industrial processes and consumer products, including the aqueous film-forming foams used for firefighting<sup>4</sup>, water-repellent textiles<sup>5</sup>, and cosmetics<sup>6</sup>. The strength of the carbon–fluorine bond in many PFAS, particularly those that are fully fluorinated, renders them resistant to chemical and biological degradation<sup>7–10</sup>. As a result, PFAS persist in the environment following their release and are now ubiquitous global contaminants<sup>11–13</sup>. Long-chain PFAS (≥7 perfluorocarbons, C7; ref. 14) can bioaccumulate in living organisms and biomagnify in food webs<sup>15–17</sup>. For example, perfluoroactoanoic acid (PFOA, C8) and perfluoroactoane sulfonic acid (PFOS, C8) have been detected in more than 95% of human blood samples collected in national population-based surveys in the USA<sup>18</sup>, which has raised public health concerns over the potential adverse effects of PFAS on the human immune and endocrine systems<sup>19–23</sup>.

In response, the United States Environmental Protection Agency has set maximum contaminant levels for PFOA and PFOS in drinking water<sup>24</sup> and has also declared both compounds to be hazardous substances under the Comprehensive Environmental Response, Compensation and Liability Act<sup>25</sup>. These actions reflect a global movement<sup>26</sup> towards stricter regulation of PFAS. Regulatory agencies, such as the European Food Safety Authority, have developed or adopted several limits and guidance values for PFAS<sup>26–32</sup>.

At present, the United States Environmental Protection Agency considers granular activated carbon (GAC) adsorption, ion exchange and high-pressure membrane filtration to be the best available treatment technologies for removing PFAS from water<sup>33</sup>. Yet these methods do not destroy PFAS; they transfer them to secondary waste streams, such as spent adsorbents, that still require further management<sup>26</sup>. Several degradation processes<sup>34–42</sup>, including reductive defluorination, advanced oxidation, electrochemical treatment, ultrasonic cavitation and photocatalysis, can break down PFAS in water; however, these methods are less effective in solid matrices, where diffusion limits the availability of sorbed molecules and the material's heterogeneity complicates reactions<sup>26,43,44</sup>.

To address these challenges, the scientific community has become increasingly interested in thermal-based technologies<sup>45–52</sup>. In particular, perfluoroalkane sulfonates and short-chain analogues that are recalcitrant to non-thermal, hydrothermal and plasma-based treatments<sup>53–58</sup> can be thermally degraded at ≤500 °C across a wide range of matrices, including municipal solid waste, soil, spent adsorbent media and biosolids<sup>45,51,59–64</sup>. These discoveries, combined with advances in pilot-scale<sup>46,52,65,66</sup> and full-scale<sup>48,67–70</sup> thermal demonstrations, have positioned thermal treatment as a flexible and scalable solution for PFAS remediation.

Ahead of broad application, the potential impact of PFAS thermal treatment, such as the risk of secondary pollution and the sustainability of thermal technologies over both the short and long term<sup>26,71</sup>, must be understood. The detection of PFAS in incineration ash and in the soil near incineration facilities<sup>67–70,72</sup> raises concerns about incomplete mineralization and fugitive emissions of PFAS. Conventional thermal treatments (such as incineration and pyrolysis) frequently result in the degradation of PFAS into products of incomplete destruction (PIDs)<sup>51,65,73–82</sup>, including perfluorocarbons (PFCs) and hydrofluorocarbons (HFCs) that retain partially fluorinated structures and exhibit high global warming potentials because of their atmospheric persistence and strong infrared absorption<sup>83</sup>. Achieving complete mineralization, which is the full conversion of PFAS into inorganic end products (including HF, CO₂, H₂O, SO₂, and N₂) through C–F bond cleavage (defluorination), is challenging. It generally requires high temperatures (≥950 °C; refs. 65,76,84,85) under non-catalytic conditions to reach >99.99% PFAS mineralization at relatively short residence times. Most studies evaluate the performance of thermal treatment by degradation, rather than by complete mineralization, giving an incomplete view of the overall sustainability and efficiency of these treatment technologies.

This Review discusses the challenges associated with conventional thermal methods, PFAS thermal degradation and mineralization mechanisms, PID-formation pathways, and emerging thermal methods of reducing PID formation while enhancing PFAS mineralization at low and moderate temperatures (≤500 °C). We focused on non-polymeric PFAS (such as PFOA and PFOS); polymeric PFAS were excluded from this Review because their high molecular weights and crystalline structures result in degradation pathways, kinetics and PID profiles that differ fundamentally from those of non-polymeric PFAS<sup>86</sup>. Instead of providing an exhaustive overview of thermal treatment technologies (such as microwave hydrothermal treatment<sup>87</sup>, subcritical or supercritical water treatments<sup>87</sup>, electrical discharge plasma technology<sup>87</sup> and combustion<sup>88</sup>), this Review emphasizes mechanistic understanding and

## Page 3

sustainability considerations often overlooked in previous work<sup>89,90</sup>. In this Review, the term additives encompasses both catalytic and reactive amendments that promote PFAS mineralization and suppress PID formation. We refrain from using the term 'destruction and removal efficiency'; if a study reports destruction or removal efficiency based solely on the loss of parent PFAS without accounting for PIDs, we explicitly note this limitation. By reconciling the literature with emerging strategies, we aim to provide a stocktake and future directions for cleaner, more sustainable PFAS thermal remediation practices.

**Common treatment approaches**

Thermal treatment technologies can be categorized as low-, moderate- and high-temperature technologies or according to whether oxygen is present or water is required (Fig. 1). These technologies are capable of decomposing PFAS at elevated temperatures, breaking them down into smaller transformation products. However, these products, often referred to as PIDs, frequently remain fluorinated and persistent<sup>51,65,73–82</sup>, meaning that degradation does not necessarily translate to complete contaminant removal or mineralization. For instance, more than 90% of parent perfluoroalkyl carboxylic acids (PFCAs) and perfluoroalkane sulfonic acids (PFSAs) degrade after heating for more than an hour at temperatures of 200 °C and 500 °C, respectively<sup>76,91</sup>. However, degradation is often assessed based solely on the loss of parent PFAS mass and can overestimate true mineralization or destruction, which are more accurately assessed through fluorine and carbon mass balances – typically yielding values below 40% at ≤700 °C in the absence of additives. The speciation and extent of PID<sup>76,91</sup> formation in PFAS thermal treatment processes, therefore, must be considered when assessing the sustainability of each approach.

The main limitations of conventional thermal processes include incomplete PFAS mineralization<sup>92</sup>, the formation of PIDs<sup>76</sup>, especially fluorocarbon greenhouse gases<sup>65</sup> and fugitive emissions<sup>93,94</sup> from improperly sealed or poorly operated systems (Fig. 2). Regulatory agencies and the private sector have both<sup>85</sup> emphasized PFAS mineralization at high levels (for example, >99.99%), with the aim of near-complete defluorination and minimal PID formation.

The following sections examine the performance aspects and limitations of major thermal technologies by synthesizing laboratory, pilot- and full-scale studies, identifying knowledge gaps, and evaluating the cleanliness of treatment with respect to PID formation, fugitive PFAS emissions and mineralization efficiency. We focus on technologies (Fig. 2 and Supplementary Fig. 1) that do not rely on the presence of bulk water<sup>26,45,84</sup> and can be applied to a wide range of solid matrices, including soil<sup>45</sup>, biosolids<sup>46</sup>, compost<sup>95</sup>, solid waste of various origins<sup>85</sup> and spent adsorbent material<sup>26,59</sup>. Hydrothermal (alkaline) technologies<sup>58,96–98</sup> and supercritical water oxidation<sup>53,54,58,99–101</sup> have been reviewed elsewhere<sup>58</sup>.

**Incineration**

Incineration, operated at ≥850 °C under oxidizing conditions, is widely adopted for its ability to process large quantities of mixed waste streams, including municipal solid waste, medical waste and certain hazardous wastes that are unsuitable for recycling or reuse. A variety of incineration technologies can be deployed, depending on the composition of the waste material to be treated and the waste treatment goals. Municipal waste incinerators can handle heterogeneous municipal solid waste but lack the stringent controls necessary for complete PFAS mineralization<sup>69,72</sup>. Hazardous waste incinerators are designed for the destruction of recalcitrant organic chemicals at high temperatures (≥950 °C) and adhere to strict regulatory emission standards. Other incineration systems include sewage sludge incinerators and medical waste incinerators. Owing to their widespread presence in solid waste streams, PFAS inevitably receive some level of thermal treatment at solid waste management facilities.

Laboratory data on PFAS degradation under controlled incineration conditions provide useful insight<sup>45</sup>. Degradation half-lives (t<sub>1/2</sub>) can be used as a measure of thermal stability. At 400 °C in air, hexafluoropropylene oxide dimer acid (HFPO-DA, a representative perfluoroalkyl ether carboxylic acid, PFECA), PFCAs and potassium salts of PFSAs (K-PFSAs) have t<sub>1/2</sub> values of 2.7, 3.1–5.0, and 28.7–51.8 min, respectively<sup>45</sup>. These rates decrease substantially at higher temperatures; for example, at 500 °C, the t<sub>1/2</sub> of K-PFSAs drops to 2.4–3.1 min, and PFCAs degrade in less than one minute<sup>45</sup>. A removal efficiency of 99.999% was achieved for PFOA and its C18 homologue at 850 °C with a 2-second incineration time; however, flue gas sampling and analysis for volatiles (such as PIDs) was not conducted<sup>102</sup>. Although ab initio quantum chemical calculations predict initial head group cleavage to occur at 400–700 °C within a typical 2-second afterburner residence time<sup>64,84,103</sup>, complete destruction requires temperatures of ≥950 °C to

---

### Temperature (°C)

- **Melting**
  - Long-chain PFCAs
  - Evaporation and boiling
  - Degradation and mineralization
  - High-temperature thermal desorption
  - High-temperature thermal desorption
  - Degradation
  - Degradation
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs
  - PFSAs


## Page 4

Review article

a Fluidized-bed furnace incinerator

b Pyrolysis reactor

Water sprayer Off-gas

800-1,200 °C Freeboard

Flame Sand bed

PFAS-affected feedstock

Fluidization air

c Smouldering combustion

Off-gas >800 °C

PFAS-affected feedstock

Ambient air

Off-gas 150-550 °C

Burner

PFAS-affected feedstock

Solid residue

d Rotary kiln thermal desorber

Off-gas 150-550 °C

Burner

PFAS-affected feedstock

Solid residue

e Additive-enhanced thermal treatment

PFAS-affected feedstock +

Alkali and alkaline-earth metals

Platinum-group metals

Alumina-based catalysts

Fig. 2 | Thermal reactors and treatment approaches. a, Fluidized-bed incineration systems introduce combustion air to a media bed at a rate sufficient to fluidize that media bed, resulting in uniform temperature distribution (800-1,200 °C) and efficient mixing of per- and polyfluoroalkyl substances (PFAS)-affected feedstock within the bed. b, Pyrolysis processes thermally decompose PFAS in an oxygen-limited environment at typically 400-900 °C and produce solid char and off-gas products for secondary treatment. c, Smouldering combustion is a flameless process in an oxygen-limited environment at temperatures of -900 °C. d, Rotary kilns thermally treat rotating solids at 150-550 °C to desorb PFAS from the treated media and enable the destruction of these materials in a gas-phase environment downstream of the kiln. e, Additive-enhanced PFAS thermal treatments, an emerging approach using materials such as granular activated carbon (GAC), alkali and alkaline-earth metals, platinum-group metals and alumina-based catalysts to enhance PFAS mineralization and reduce the formation of products of incomplete destruction (PIDs). The approaches in panels a-d are conventional approaches that are applied at laboratory, pilot and full scale for PFAS destruction. The purple-shaded arrows in a-d illustrate the thermal decomposition and transformation pathways of PFAS within these treatment systems. The additive-enhanced approaches in panel e are under development and include the use of GAC, alkali and alkaline-earth metals, platinum-group metals, and alumina-based additives to facilitate PFAS thermal mineralization at less than 500 °C and suppress PID formation.

overcome kinetic bottlenecks posed by PIDs, such as perfluoroalkanolyl fluorides and (hydro)perfluoroalkanes<sup>34,85</sup>.

Pilot-scale studies further illustrate the potential of incineration. More than 98% degradation of PFAS in aqueous film-forming foams was reported at temperatures of ≥870 °C, with enhanced degradation efficiency at 1,090 °C where only trace levels of two organofluorine byproducts were detected<sup>65</sup>. CF<sub>4</sub>, a potent fluorinated greenhouse gas, and CF<sub>2</sub>O, a highly toxic compound, were not found in the 810-1,180 °C range, suggesting that they were either not formed or that they formed at levels below analytical detection limits<sup>65</sup>. Consistent with these findings, pilot-scale fluoropolymer incineration operated at 860-1,095 °C and a 2-second gas residence time resulted in negligible PFAS emissions<sup>66</sup>.

By contrast, several full-scale incineration studies have revealed inconsistent outcomes, although most have focused on municipal waste incinerators and sewage sludge incinerators not designed for handling hazardous waste. A systematic survey of 27 municipal waste incinerators across Sweden (31 furnaces) revealed highly variable PFAS residuals in post-combustion streams<sup>68</sup>, with fly ash from 15 furnaces containing quantifiable PFAS (ZPFAS) concentrations ranging from 0.18-37.71 µg kg<sup>-1</sup> (median < 2 µg kg<sup>-1</sup>) and three facilities with elevated levels (21.3-37.7 µg kg<sup>-1</sup>)<sup>68</sup>. Bottom ash contained detectable PFAS in nine furnaces (0.22-12.76 µg kg<sup>-1</sup>), with PFCA precursors dominating<sup>68</sup>. Condensate water contained short-chain PFCA (0.28-182.95 ng per litre), and despite low annual volumes, contributed 17-83% of PFAS emissions<sup>68</sup>. Notably, five of the 27 plants had no detectable PFAS in any residual stream<sup>68</sup>. Another study analysing 26 ash samples from 11 Swedish municipal waste incinerators reported ZPFAS levels in fly ash ranging from 43.1 to 9,507 ng kg<sup>-1</sup> and in bottom ash from 43.1 to 716,950 ng kg<sup>-1</sup> (ref. 69), with PFOA being the most frequently detected compound (in 70% of samples)<sup>69</sup>. PFAS were detected in fly ash from all facilities (median -200 ng kg<sup>-1</sup>), whereas only 45% (5/11) had quantifiable PFAS in bottom ash<sup>69</sup>. Extreme outliers included 716,950 ng kg<sup>-1</sup> ZPFAS in one municipal waste incinerator combusting 100% household waste and 558,000 ng kg<sup>-1</sup> PFOS in another treating paper rejects and sludge<sup>69</sup>. However, in both surveys, the initial concentrations of PFAS in waste residuals prior to thermal treatment were not reported, and Other Test Method 50 (OTM-50)<sup>104</sup> flue gas sampling and analysis for volatile PIDs was not conducted<sup>68,69</sup>, preventing a reliable assessment of the overall treatment performance.

Another investigation<sup>105</sup> at a Swedish waste-to-energy facility detected PFAS in all residues, including bottom ash, fly ash, gypsum, treated process water, and gas (4.0-5.6 ng m<sup>-3</sup>), with short-chain PFCA (C4-C7) being the most abundant. Total levels of extractable PFAS were higher from incineration with added sewage sludge than from unamended municipal waste incinerators, yielding estimated annual releases of 47 g and 13 g, respectively. Likewise, in a full-scale multiple-hearth furnace used for sewage sludge incineration, processing dewatered sludge with an average PFAS concentration of 247 µmol per sample run emitted approximately 5% of the targeted PFAS, predominantly as short-chain alkyl compounds<sup>67</sup>. In contrast, a fluidized-bed furnace-fed sludge with a higher average PFAS load (1,280 µmol per sample run) had no consistent reportable PFAS emissions from the stack, although interpretation of the data was complicated by contamination<sup>67</sup>. In both systems, fluorinated PIDs were found to accumulate in the wet scrubber water<sup>67</sup>, a sign of incomplete PFAS mineralization. Incineration of sewage sludge at 830 °C led to only 51% PFAS removal<sup>72</sup>, but this result was not considered reliable owing to high variability of the data and the required background corrections.

The variability observed between these laboratory-, pilot- and full-scale studies underscores the obstacles associated with PFAS incineration efforts. As one example, PFCAs decompose rapidly in controlled laboratory conditions (for example, \( t_{1/2} \) of <1 min at 500 °C)<sup>45</sup>, but they were often detected in residues and off-gases of full-scale systems. This discrepancy suggests that incineration technologies are still at an early stage of development for PFAS-affected materials.

## Page 5

Furthermore, investigations of hazardous waste incinerators are limited. The only available full-scale investigation reported high PFAS destruction efficiencies (99.95–99.9999%) for nine spiked PFAS and for \(C_2F_6\), a representative PID \(^{85}\). These tests were conducted in a rotary kiln designed for diverse hazardous solid and liquid wastes (including containerized wastes, sludges and aqueous film-forming foam feed), at rotary-kiln exit temperatures of -1,100–1,220 °C and afterburner exit temperatures of -1,120–1,150 °C, with a 60-min residence time \(^{85}\). The destruction values reflected the combined performance of the rotary kiln, afterburner and air-pollution-control system \(^{85}\).

Pyrolysis
Pyrolysis is an anoxic thermal process to treat organic solid wastes at 400 and 900 °C (Figs. 1 and 2 and Supplementary Fig. 1). It is classified \(^{106}\) broadly into three types: conventional pyrolysis (temperature increase rate up to 10 °C per second), which is compatible with various feedstocks (such as plant biomass and biosolids); fast pyrolysis (10–200 °C per second), which can be applied to fine-particulate organics; and flash pyrolysis (>500 °C per second), which has been limited so far to feedstocks with low-mineral content to avoid fouling of reactors. Different pyrolysis modes produce different relative quantities of solid char, liquid bio-oil and pyrogas (a combustible gas mixture) \(^{107–111}\).

In the context of PFAS remediation, many studies have investigated conventional slow pyrolysis of biosolids \(^{46,112,113}\) and other organic-rich waste matrices. After the treatment, negligible levels of PFAS in solid residues but detectable levels in pyrolysis liquids are reported \(^{112}\). Comparable results show that pyrolysis of PFAS-contaminated soils likewise produces solids nearly free of PFAS \(^{45}\). Considerations for optimizing pyrolysis as a PFAS treatment technology include the temperature threshold for complete PFAS mineralization, PID capture and treatment, and process upscaling. Laboratory pyrolysis studies \(^{45,52,114}\) have established temperature ranges for certain PFAS classes, with PFCAs and PFECAs decomposing at 150–350 °C and PFSAs requiring higher temperatures (450–600 °C) \(^{45,60}\) (Fig. 3). Pilot-scale validation using a commercial pyrolysis system (549–586 °C, 19.1-minute residence time) achieved high PFAS removal efficiencies (81.3% to ≥99.9%) from biosolids \(^{46}\). However, both of these studies have two limitations – unquantified fluorine mass in gaseous phase emissions and incomplete mass balance – leading to uncertainty about the degree of PFAS mineralization.

A full-scale study on PFAS pyrolysis demonstrated that degradation and emission profiles depend on both operational parameters and feedstock characteristics \(^{115}\). Findings include >95% PFAS degradation efficiency from initial levels of 56–3,651 ng g\(^{-1}\) across tested pyrolysis conditions (500 and 800 °C; 20–40 min of residence time). The resulting biochar contained only trace PFAS residues (0.1–3.4 ng g\(^{-1}\)), predominantly long-chain congeners; flue gas emissions accounted for 3% of the original PFAS mass, primarily as short-chain PFAS \(^{115}\).

Taken together, these reports show the potential for using pyrolysis for PFAS degradation. However, issues \(^{111}\) such as formation of PIDs (Fig. 4 and Supplementary Tables 1 and 2), as well as a lack of standard methods for controlling emissions, must be further addressed in future studies. PIDs of PFAS treated by pyrolysis include perfluoroalkanes, perfluoroalkenes and HFCs at treatment temperatures of ≤500 °C (refs. 76,116,117) (Supplementary Table 2). Achieving near-complete PFAS mineralization through pyrolysis alone requires temperatures exceeding 900 °C (refs. 45,46,52,59), which can be technically and economically challenging for many pyrolysis systems that operate below this temperature range (Supplementary Table 1). As an alternative, pyrolysis is integrated with a supplementary thermal oxidizer has been explored to enhance mineralization efficiency and reduce emissions of PIDs \(^{113}\).

**Smouldering combustion**
Smouldering, a flameless, oxygen-deficient combustion condition \(^{47,48,118}\), can reach temperatures exceeding 800 °C that are sufficient for PFAS destruction \(^{119}\) in solid matrices (such as sewage sludge \(^{47}\), soil \(^{48}\) and GAC \(^{48}\)) (Figs. 1–3 and Supplementary Fig. 1). Laboratory ex situ batch experiments have demonstrated the remediation of PFAS-contaminated soils amended with GAC, achieving post-treatment concentrations at or below detection limits in most cases \(^{48}\). The key to this process is to maintain additions of above 35 g GAC per kilogram of soil to achieve temperatures of >900 °C, resulting in 44% destruction/mineralization of PFAS \(^{48}\). Emission analysis revealed that the primary PIDs were shorter-chained PFAS and volatile fluorinated PIDs \(^{48}\). Semi-pilot-scale drum tests confirmed the complete elimination of C4–C8 PFAS at combustion temperatures of >900 °C (ref. 47). However, operating below 800 °C resulted in incomplete PFAS mineralization \(^{47}\).

Despite its potential, the treatment of PFAS-affected soils using smouldering is still in a relatively early stage of development. Complete PFAS destruction is possible at elevated temperatures (>800 °C; ref. 47), but issues persist in managing PID emissions, reducing treatment duration and upscaling the process for field applications (Supplementary Table 1). Preliminary evidence suggests that smouldering combustion could be adapted for field remediation \(^{119}\); however, quantitative performance data are still lacking. Moreover, variations in temperature caused by treatment duration, air flow rate and uneven heat distribution within the smouldering treatment zone \(^{120,121}\) could make managing PID emissions a challenge. Although the addition of CaO can decrease HF \(^{47}\), a large reactor is needed to process the sludge for extended periods, corresponding to a considerable operational footprint for industrial-scale applications.

**Thermal desorption**
Thermal desorption has traditionally been used for remediating soils contaminated by volatile and semi-volatile organic contaminants. It works by heating the contaminated media and vaporizing and removing organic compounds. Conventional low-temperature thermal desorption (150–350 °C) is designed for organic contaminants with boiling points of less than 350 °C, whereas the removal of higher-boiling-point organics requires high-temperature thermal desorption \(^{122}\).

Thermal desorption has been used for PFAS-contaminated soil remediation \(^{49,123,124}\). In one study, \(^{49}\) 10-day thermal desorption treatment at 300 °C removed 93–97% of PFCAs and 52–75% of PFSAs from the studied soil, consistent with the higher boiling points of PFSAs. On-site trials have reported 71–99% removal of PFAS from field-contaminated soils at -550 °C (Fig. 3) \(^{124}\).

These data indicate that thermal desorption, particularly at elevated temperatures, can be an effective method for mobilizing and removing PFAS from contaminated soils, but it must be followed by treatment of the vapour phase to prevent atmospheric emissions. Because of the large range of boiling points between PFAS classes and chain lengths \(^{62,125}\), low-temperature thermal desorption can volatilize (short-chain) PFCAs with low boiling points, but is otherwise ineffective at removing high-boiling-point, long-chain PFSAs (Figs. 1 and 3). In contrast, while high-temperature thermal desorption can vaporize PFSAs, it also causes partial degradation of low-boiling-point PFAS.

## Page 6

Review article

a PFBA

b PFOA

c PFBS

d PFOS

e PFOA

f PFOS

Fig. 3 | Degradation and mineralization efficiencies of PFAS across thermal treatment methods. a, Perfluorobutanoic acid (PFBA). b, Perfluorooctanoic acid (PFOA). c, Perfluorobutane sulfonic acid (PFBS). d, Perfluorooctane sulfonic acid (PFOS). e, PFOA with and without granular activated carbon (GAC). f, PFOS with and without calcium hydroxide (Ca(OH)₂). Shaded areas represent temperature ranges in which partial degradation of per- and polyfluoroalkyl substances (PFAS) is usually observed. We note that residence time \(^{29,79}\) and reactor mixing conditions also influence PFAS degradation, although their combined effects are not yet fully understood. In panels e and f, PFOA and PFOS mineralization efficiencies (without GAC and Ca(OH)₂) are notably lower than the degradation efficiencies in panels c and d, because degradation does not necessarily imply mineralization. Mineralization efficiencies were determined from the yield of inorganic fluorine from treated PFAS \(^{92,129}\). The error bars represent the standard deviation. Data in panels a–d are taken from ref. 182, in panel e from ref. 92 and in panel f from ref. 129.

(such as PFCA and PFECAs) and the formation of PID \(^{45,62,78,92,116}\). In commercial full-scale thermal desorption plants, a secondary reactor, such as an afterburner or a thermal oxidizer, is used for the complete mineralization of vaporized PFAS \(^{51}\). Multi-stage treatment systems have been developed \(^{126}\) that incorporate a thermal desorption stage in which to vaporize PFAS, followed by a second stage designed to decompose the vaporized PFAS and their PIDs; however, performance results for these multi-stage systems have not yet been reported.

Degradation and mineralization mechanisms

The previous section highlighted major challenges faced by common thermal treatment technologies for PFAS. Addressing these challenges,

## Page 7

such as fugitive emissions and PID formation (Fig. 4), requires a deep understanding of PFAS thermal degradation mechanisms, which is the focus of this section.

Thermal phase transitions
Whether PFAS thermal degradation occurs in the crystalline, molten, vapour or sorbed state has received little attention in the literature. However, answering this question is key for achieving clean PFAS thermal remediation because the risk of fugitive emissions of unreacted but vaporized PFAS is potentially high in conventional thermal systems (see the 'Incineration' section for example). Thermal studies have shown that PFAS undergo thermal phase transitions (melting and volatilization) before degradation (in the gas phase) (Fig. 1a). In the case of PFOA, the molecules transition from the solid or sorbed state to the molten phase at -50 °C and begin degrading above -150 °C (refs. 45, 59, 78, 79), concurrent with volatilization of the molten phase. Fourier transform infrared analyses indicate that transformation to PIDs (such as perfluoro-2-alkene) initiates at -150 °C, suggesting gas-phase degradation pathways. Shorter-chain PFCAs, which have lower boiling points, volatilize more readily and therefore degrade at lower temperatures than their long-chain homologues, supporting the view that PFCA degradation primarily proceeds in the vapour phase. Similarly, K-PFOS exhibits no apparent thermal degradation below its melting point (277–283 °C) and begins to decompose only near -450 °C, where the volatilization of molten K-PFOS becomes notable. Similar results (thermal phase transition prior to degradation), were also observed by Fourier transform infrared spectroscopy coupled with thermogravimetric analysis. An operational evaporation point was observed for PFAS at temperatures below their boiling points, suggesting that the molten phase begins to evaporate before boiling.

These phase-dependent degradation behaviours indicate that PFAS degradation takes place mainly in the vapour phase (Fig. 1a). Understanding PFAS melting and boiling points is thus essential for selecting the temperature cut-offs and operational conditions for mitigating fugitive emissions. The reported melting points of PFCAs are consistent across studies and confirm an inverse relationship between PFAS volatility and chain length. Non-fluorinated alkyl carboxylic acids have lower melting points but higher boiling points than their fluorinated counterparts (such as PFCAs), indicating that fluorination increases crystalline-phase thermal stability while enhancing volatility once the compound is in the molten state. K-PFAS (C4, C6, C8) have higher melting points (277–283 °C) and evaporation points (428–456 °C) than PFCAs, with a wider melting–evaporation point differential, and thus are much less volatile. Zwitterionic and cationic precursors display melting points and evaporation points intermediate between those of PFCAs and PFAS. For all three classes of PFAS, the evaporation point has been shown to be a more appropriate indicator of volatility than the boiling point.

For remediation efforts, the observed phase-dependent degradation behaviours of PFAS introduce challenges associated with low-temperature inefficiency, variable compound volatility, and fugitive emission control. At temperatures below their operational evaporation or boiling points, PFAS degradation is thermodynamically unfavourable or kinetically hindered. The variation in evaporation or boiling points among PFAS classes means that a treatment temperature sufficient to volatilize and degrade one class (like PFCAs) would be inadequate for others (like PFASs). As a result, PFAS with the highest evaporation or boiling points could govern the overall thermal remediation efficiency; namely, the presence of the least volatile PFAS will dictate the minimum treatment temperature necessary to volatilize and thermally treat all species present. As volatilization precedes degradation (Fig. 1a), inadequate treatment temperatures and improper system sealing or containment can cause fugitive emissions of PFAS prior to degradation and mineralization.

Degradation and mineralization mechanisms
PFAS thermal degradation yields a complex suite of products, including both polar and nonpolar PIDs, as well as inorganic fluorine species. Polar PIDs comprise short-chained PFCAs, transient polyfluoroalkyl substances, perfluorinated compounds generated from polyfluorinated precursors, and certain non-ionizable species such as perfluoroalkyl aldehydes, fluorotelomer alcohols, ketenes and perfluoroalkanyl fluorides (Fig. 4 and Supplementary Table 2). These polar species could undergo further transformation into nonpolar PIDs or mineralization to inorganic fluorine. The resulting inorganic fluorine can be captured by calcium-containing materials, kaolinite or acid emission-control systems (such as scrubbers). Major PID classes include PFCs (such as perfluoroalkanes and perfluoroalkenes) and HFCs (Fig. 4). Examples of well characterized PIDs include perfluoropropene (CF3(CF=CF2)), perfluoro-1-butene (C2F5(CF=CF2)), perfluoro(propyl vinyl ether) (C3F7O-CF=CF2), and perfluorohept-1-ene (C5F11-CF=CF2), formed during the pyrolysis of PFBA, perfluoropentanoic acid (PFPeA), hexafluoropropylene oxide dimer acid (HFPO-DA), and PFOA and PFOS, respectively.

PFAS thermal degradation mechanisms govern the distribution of PID classes. Several key mechanisms have been identified (Box 1): initial thermal phase transitions including melting and evaporation; bond cleavage reactions (such as C-C and C-O cleavage and α-H elimination) leading to perfluoroalkyl radical formation; and progressive fragmentation and termination reactions yielding PIDs and inorganic end products. Given the resilience of the C-F bond, PID formation is probably initiated by the cleavage of C-X bonds (such as C-C and C-O bonds), where X represents entities other than F. The bond cleavage reactions lead to the formation of perfluoroalkyl radicals (equations (2)–(4) in Box 1) that are generally short-lived intermediates rather than stable PIDs.

Under N2, the perfluoroalkyl radicals undergo successive cleavage to form perfluoroalkenes (equations (5) and (6) in Box 1) and/or abstract hydrogen from water (vapour) to yield 1H-perfluoroalkanes, which further fragment into shorter radical chains. Their recombination (equations (18) and (19) in Box 1) produces diverse PIDs and inorganic species (Fig. 4). For example, PFCAs and PFECAs primarily degrade through HF elimination, random-chain scission, and end-chain scission (or decarboxylation), whereas PFECAs (such as HFPO-DA) also undergo preferential ether C-O cleavage near the carboxyl group, producing perfluoropropyl-oxidanyl radicals that subsequently yield PIDs such as perfluoropropionic acid (PFPRA) and trifluoroacetic acid (TFA). Both PFCAs and PFECAs thermally degrade to short-chained PFCAs (PFBA, PFPRA and TFA), indicating similar degradation pathways. Kinetic sensitivity analysis shows that the decomposition of HFPO-DA is likely to occur via biradical reactions in a pyrolytic medium. Once the neutral form of the PFAS is converted into a radical species, C-C bond fission readily forms perfluoroalkenes.

In the presence of oxygen, perfluoroalkyl radicals readily react with O2 to form perfluoroalkyl peroxy radicals. These peroxy radicals decompose to release oxygen radicals and generate other PIDs that can still contain oxygen atoms (equations (8) and (9) in Box 1). Additionally, fluorine radicals can react with O2 to form FO2· (equation (16)), and with

## Page 8

Review article

a Thermal decomposition in air

10:2 FTOH
6:2 FTOH
CF₃SO₃H
8:2 FTOH
PFOA
PFOSB
PFOSAmS
PFBA
AFFF Concentrate

b Pyrolysis

PFOS-K
PFOS
C₃F₇COOAg
C₄F₂n+₁COOLi
POSF
(C₃F₇COO)₃Al
(C₄F₂n+₁COO)₂Cu
PFOSAmS
C₄F₂n+₁COOLi
PFBA
PFOAAmS
PFPeA
PFOA
APFO
C₂F₇COONH₄
PFOAB
TFA
Fluoroacetic acid
PFDA
C₆F₁₅N
R₁-COO- CF₂-R₂
R₁-COO- CF₂-R₃
AFFF Concentrate

C₁₃F₇O₄H₂O
C₁₃F₁₇H₂O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁₇H₃O
C₁₃F₁

## Page 9

Review article

Fig. 4 | Products of incomplete destruction. a, b, Products of incomplete destruction (PIDs) formed from per- and polyfluoroalkyl substances (PFAS) and aqueous film-forming foams (AFFF) during thermal treatments in air (a) and under inert atmospheres (b). The thickness of the lines represents the frequency of occurrence of each product released from a given PFAS or sample. The temperatures or temperature ranges at which these products were detected are listed in Supplementary Table 2. This figure illustrates that PFAS thermal treatments conducted in both air and inert atmospheres (without additives) can yield a complex mixture of PIDs. APFO, ammonium perfluoroocannoate; CFCS, chlorofluorocarbons; COS, carbon oxysulfide; FOSA, perfluoroocanno-sulfonamide; FTOH, fluorotelomer alcohol; HCN, hydrogen cyanide;

HF, hydrogen fluoride; HFCs, hydrofluorocarbons; HONO, nitrous acid; HNCO, isocyanic acid; PEP, perfluoro-N-ethylpyrrolidine; PFBA, perfluorobutanoic acid; PFBS, perfluorobutane sulfonate; PFDA, perfluorodecanoic acid; PFHxA, perfluorohexanoic acid; PFHxS, perfluorohexane sulfonate; PFHpA, perfluoroheptanoic acid; PFNA, perfluorononanoic acid; PFOA, perfluorooctanoic acid; PFOAB, perfluorooctaneamido betaine; PFOS, perfluoroctanesulfonic acid; PFOS-K, potassium perfluorooctane sulfonate; PFOSAmS, perfluorooctanesulfonamido ammonium salt; PFOSB, perfluorooctanesulfonamido betaine; PFPeA, perfluoroepantoic acid; PFPrA, perfluoropropionic acid; POSF, perfluorooctanesulfonyl fluoride; TFA, trifluoroacetic acid; VOF, volatile organofluorine.

H2O to generate HF and hydroxyl radicals (equations (17)). The termination reactions in air involve the combination of radicals, potentially leading to various oxygen-containing PIDs, including perfluoroalkyl ethers (equation (10))<sup>137</sup>.

Successive C–C cleavage shortens the perfluoroalkyl chain, eventually forming low-molecular-weight PIDs such as fluoroforom (CHF3)<sup>65</sup>. Formation of CHF3 can also occur through the reaction of CF3 radicals with H2O<sup>138</sup>, as observed in the hydrothermal treatment of PFAS<sup>85</sup>. CHF3 then undergoes HF elimination to form difluorocarbene (CF2; equation (11))<sup>139</sup>, which is oxidized to carbonyl fluoride (COF2) in air (equation (12)). Mineralization of carbonyl fluoride requires OH radicals (equation (13) in Box 1) or bulk water for hydrolysis (equation (15) in Box 1)<sup>84</sup>.

The mechanisms described above are largely for perfluorinated compounds. However, real waste streams also contain zwitterionic and cationic polyfluoroalkyl substances (precursors), which contain non-fluorinated moieties. Precursors have been detected in soils<sup>140–142</sup>, municipal solid waste<sup>5,143</sup>, compost<sup>144</sup>, and sewage sludge and biosolids<sup>144,145</sup>, which are often treated thermally<sup>46,52,112</sup>. Although perfluorinated compounds (like PFOA and PFOS) remain largely inert under ambient non-thermal conditions, precursors are more chemically<sup>146–150</sup> and biologically<sup>151–155</sup> labile and can undergo side-chain cleavage of non-fluorinated moieties. Thermal degradation of zwitterionic polyfluoroalkyl sulfonamides, for instance, involves radical-mediated chain scission of the fluorinated chain, leading to PFCAs, as well as side-chain stripping, where the fluorinated carbon chain is cleaved from the non-fluorinated moiety to form PFSA<sup>80</sup>.

Taken together, the currently known mechanism shows that PFAS thermal degradation usually ends up at an intermediate, rather than achieving full mineralization. Emerging research has been concentrating on process augmentation by the addition of catalytic or reactive additives, which would steer reaction pathways toward complete mineralization by facilitating radical-mediated defluorination.

Additive-enhanced thermal mineralization
The incorporation of appropriate additives, including GAC<sup>79,92</sup>, platinum-group metals<sup>81,92</sup>, alumina (Al2O3)<sup>156</sup>, alkali and alkaline-earth metal additives<sup>129,156–159</sup>, and dimethyl sulfoxide (for liquid-phase PFAS mineralization)<sup>160</sup>, into PFAS thermal treatment has demonstrated three key advantages: PID suppression through alternative reaction pathways, improved mineralization of PFAS and reduced operational temperatures (<500 °C) to achieve effective mineralization. Although the mechanism varies between these additives, the primary goal of their use is to modify the thermal degradation pathways by transforming PFAS into desirable products (such as inorganic fluorine) while minimizing the formation of PIDs.

Perfluorohept-1-ene (C<sub>7</sub>F<sub>14</sub>), a representative PID of both PFOA and PFOS<sup>45,77,78</sup>, can be used to illustrate this general strategy (Fig. 5). Perfluorohept-1-ene begins to degrade at 200 °C (refs. 76,161), producing shorter-chained homologues (C<sub>4</sub>F<sub>8</sub> and C<sub>5</sub>F<sub>10</sub>) (see equations (20)–(31) in Fig. 5)<sup>161</sup> through homolysis (equation (20)), fluorine abstraction (equation (21)) and radical recombination (equation (22)). Low mineralization of C<sub>7</sub>F<sub>14</sub> can result from termination reactions in which the radicals generated combine to form stable intermediates (as in equation (30) in Fig. 5), reducing the extent of mineralization. The result of this series of reactions is the transformation of longer-chain perfluoroalkenes into shorter-chain PIDs. In contrast, radical generation reactions (equation (31)) counteract such termination steps and promote mineralization. Therefore, additives that selectively react with or scavenge F<sup>−</sup> radicals can inhibit their reactions with perfluoroalkyl radicals and allow perfluoroalkyl radicals to undergo more sequential chain reactions that lead to less fluorinated PIDs by suppressing the reactions in equations (22), (26) and (30).

This mechanism could account for the observed mineralization of PFAS, enhanced by the addition of GAC<sup>79,78,79</sup>, calcium-based<sup>129,156,157</sup> or sodium-based<sup>159</sup> compounds, and water<sup>162,163</sup>, resulting in end products such as CaF2 (refs. 129,157) or HF<sup>162</sup>. For example, water has been shown in thermokinetic modelling to theoretically enhance the thermal degradation of HPFO-DA by promoting the hydrolysis of persistent perfluoroaldehyde intermediates, such as C2F5CFO and CF3CFO<sup>163</sup>. Under humid conditions, these intermediates are more readily converted to HF and CO2, leading to improved overall mineralization compared with dry-air environments<sup>163</sup>. Studies have also been carried out on the effects of solid additives, such as platinum-group metals<sup>81,92</sup> and Al2O3 (ref. 156), and have shown that suitable additives can enhance the thermal degradation of PFAS and reduce the generation of PIDs (Table 1).

The sections below provide experimental evidence regarding how specific additive classes (alkali and alkaline-earth metals, alumina, platinum-group metals and GAC) can aid PFAS mineralization under various thermal conditions.

Alkali and alkaline-earth metals, alumina and platinum-group metals
Alkali and alkaline-earth metals (such as calcium-based compounds) and Al2O3-based materials are abundant, cost-effective, and have been shown to substantially improve PFAS thermal mineralization (Table 1). This improvement has been observed during GAC thermal regeneration with calcium hydroxide<sup>126</sup>, a process in which spent GAC laden with PFAS is heated to high temperature to restore its adsorption capacity while simultaneously degrading adsorbed PFAS. PFOS mineralization improved markedly under both N2 and air atmospheres, where, at temperatures

## Page 10

Box 1 | Mechanistic overview of PFAS thermal degradation

Proposed per- and polyfluoroalkyl substances (PFAS) thermal degradation mechanisms in \(N_2\) (pyrolysis) and air. Reactions that include \(O_2\) are exclusive to air; all other reactions proceed in both gases. Most reactions depict intermediate steps that form radicals, whereas selected terminal reactions (such as equations (18) and (19)) represent the formation of stable final products.

Phase transitions:

\[
\text{PFAS}(C_nF_{2n+1}-X) \rightarrow \text{PFAS}(C_nF_{2n+1}-X) \quad (g) \tag{1}
\]

Initial cleavage of perfluoroalkane sulfonic acids (PFSAs) forming perfluoroalkyl radicals:

\[
\text{PFSA}(C_nF_{2n+1}-SO_3H) \rightarrow C_nF_{2n+1} + \text{SO}_3H \quad (2)
\]

Initial α-elimination in perfluoroalkyl carboxylic acids (PFCAs) forming perfluoroalkyl radicals:

\[
\text{PFCA}(C_nF_{2m+1}-COOH) \rightarrow C_nF_{2m}O + \text{HF} + \text{CO} \quad (3)
\]

\[
C_nF_{2m}O \rightarrow C_nF_{2n+1} + C_2F_3O \quad \text{where } n = m-2 \quad (4)
\]

Successive cleavage steps; formation of perfluoroalkenes and other products:

\[
C_nF_{2n+1} \rightarrow R_1-CF_2 + R_2-CF = CF_2 \quad \text{(homolytic cleavage)} \quad (5)
\]

\[
C_nF_{2n+1} \rightarrow C_{n-2}F_{2n-3}-CF = CF_2 + F \quad \text{(β elimination)} \quad (6)
\]

Formation of 1H-perfluoroalkanes with water and subsequent cleavage:

\[
C_nF_{2n+1} + H_2O \rightarrow C_nF_{2n+1}H + HO \quad (7)
\]

\[
C_nF_{2n+1}H \rightarrow C_2F_{2j+1} + C_kF_{2k}H \quad (8)
\]

Perfluoroalkyl radical reactions in air:

\[
C_nF_{2n+1} + O_2 \rightarrow C_nF_{2n+1}OO \rightarrow C_nF_mO + O \quad (9)
\]

\[
R_1-CF_2 + O_2 \rightarrow R_1CF_2O \quad (10)
\]

Mineralization of 1H-perfluoroethane (fluoroform):

\[
\text{CHF}_3 \rightarrow \text{CF}_2 + \text{HF} \quad (11)
\]

\[
\text{CF}_2 + O_2 \rightarrow \text{CF}_2O_2 \rightarrow \text{COF}_2 + O \quad (12)
\]

\[
\text{COF}_2 + \text{OH} \rightarrow \text{CFOOH} + F \quad (13)
\]

\[
\text{CFOOH} \rightarrow \text{CO}_2 + \text{HF} \quad (14)
\]

\[
\text{COF}_2 + \text{H}_2O \rightarrow \text{CO}_2 + 2\text{HF} \quad (15)
\]

Other relevant reactions, including formation of products of incomplete destruction (PIDs):

\[
F + O_2 \rightarrow FO_2 \quad (16)
\]

\[
F + H_2O \rightarrow HF + HO \quad (17)
\]

\[
R_1-CF_2 \rightarrow \text{final products (such as HF, CO}_2, \text{stable PIDs)} \quad (18)
\]

\[
2R_1-CF_2 \rightarrow R_1-CF_2-CF_2-R_1 \quad \text{(recombination)} \quad (19)
\]

Here \(n\) and \(m\) are positive integers denoting the number of \(CF_2\)-units in the perfluoroalkyl tail; \(j\) and \(k\) are carbon indexes for a fragment length, with \(1 \leq j\) (or \(k\)) \(\leq n\). A dot (•) denotes a radical; (g) denotes the gas phase; (s) denotes a solid/crystalline phase. \(R_1\) = generic (per)fluoroalkyl residue remaining after bond scission, which could also represent partially fluorinated carbon fragments formed through side reactions.

around 500 °C, calcium hydroxide increased PFOS mineralization from <70% to >95% by converting organic fluorine to inorganic forms (such as CaF\(_2\); Fig. 3f) and reducing HF emissions\(^{129}\) (Table 1). Under simulated incineration conditions (300–600 °C) using PFAS-only feedstocks\(^{137}\), calcium hydroxide outperformed calcium oxide and calcium carbonate by promoting C–F bond cleavage, suppressing the formation of gaseous PIDs, and enhancing the formation of inorganic end products (CaF\(_2\))\(^{137}\). The mechanism of these additives might involve electron transfer from reactive sites in the mineral that enhances PFOS breakdown or provides a source of H\(_2\)O through dehydration reactions. The formation of CaF\(_2\) is probably due to the reactions with F\(^-\) ions (in the presence of water) or HF (2HF + Ca\(^{2+}\) → CaF\(_2\) + 2H\(^+\)) rather than fluorine radicals\(^{129}\).

The efficacy of Al\(_2\)O\(_3\)-based additives was tested with two PFAS surfactants (an 8:2 fluorotelomer alcohol and a sulfonamide) during a simulated thermal desorption process in air\(^{138}\). The additive enabled parent PFAS destruction at temperatures as low as 200 °C, whereas much higher temperatures (>400 °C) would be required without the additive. Once the reactor temperature reached ≥500 °C, both the parent PFAS and fluorinated PIDs were nearly eliminated\(^{138}\).

Although platinum-group metals are more expensive than the other additives described, their efficacy in promoting PFAS mineralization has been investigated\(^{81,92}\) owing to their catalytic properties in facilitating redox reactions under high-temperature conditions\(^{164,165}\). The presence of platinum and oxygen enhanced PFCA mineralization, as evidenced by the complete conversion of two short-chain PFCA to COF\(_2\) and SiF\(_4\) at ≥600 °C, whereas pyrolysis in N\(_2\) without Pt produced mainly stable organofluorines with limited defluorination\(^{81}\) (Table 1). However, under a simulated thermal desorption process, Pt/Al\(_2\)O\(_3\) was found to be less effective than Pd/Al\(_2\)O\(_3\), yielding only a moderate increase in PFOA mineralization efficiency from 6.5% to 13.4% at 300 °C in air, compared with 39.9% in the Pd/Al\(_2\)O\(_3\) amendment\(^{92}\).

**GAC-enhanced mineralization**

GAC is widely used for PFAS removal from water thanks to its adsorptive capabilities\(^{26}\), and this results in PFAS-contaminated GAC. Beyond its adsorption properties, GAC can accelerate PFAS degradation at low temperatures and improve mineralization yields under both air and inert atmospheres\(^{92}\). For instance, the thermal degradation rate constants of HFPO-DA and PFCA in air increased by up to 150-fold at 250 °C.

## Page 11

Review article

in the presence of GAC compared with non-ameded conditions<sup>79</sup>. Comparative studies of various additives<sup>92,161</sup> have indicated that GAC outperforms most materials tested, including some commercial inorganic additives, in enhancing the mineralization of PFOA<sup>92</sup> and PFCs or perfluorinated PIDs<sup>161</sup>.

The presence of GAC also alters the product speciation during PFAS degradation by reducing the yield of nonpolar PID and increasing the yields of shorter-chained homologues and inorganic fluorine species<sup>78,79,92</sup>. For example, the mineralization efficiency of PFOA, quantified by the yield of F, increased from 6.5% under non-ameded thermal treatment at 300 °C (60 min) to 70% in the presence of GAC<sup>92</sup> (Fig. 3e). Upon introducing GAC, the Fourier transform infrared spectroscopy peak intensities corresponding to PIDs of K-PFOS were substantially reduced or eliminated at temperatures of 500 °C and above, indicating the increased mineralization of this compound, although the yield of fluorine was not quantitatively determined for K-PFOS<sup>92</sup>. Comparable improvements in mineralization were observed for PFCs or perfluorinated PIDs, where perfluoroanilones (perfluorohept-1-ene and perfluorooct-1-ene) and perfluoroanilones (perfluorooctene-1 and octadecafluoron-<i>n</i>-octane) exhibited high mineralization yields – up to 30–45% fluorine yield at 500 °C in the presence of GAC, compared with <10% without GAC – across the 300–600 °C range<sup>161</sup>.

The mechanisms by which GAC facilitates the thermal mineralization of PFAS and PFCs remain an active topic of investigation. Current hypotheses centre on GAC’s adsorption capacity, which concentrates PFAS vapours on its high-surface-area structure, thereby promoting thermally induced dissociation reactions, including C–F bond cleavage<sup>79,161</sup>. Comparative studies with non-activated and activated biochar support an adsorption-enhanced mineralization pathway<sup>79</sup>. Additional proposed mechanisms include surface-mediated interactions that enhance defluorination reactions and the formation of mineralization products such as SiF<sub>4</sub> (refs. 166,167), possibly arising from reactions between PFAS-derived fluorine and silica impurities on GAC surfaces. Further research is needed to understand the mineralization mechanisms at the molecular level, including ab initio quantum chemical calculations.

Recycling thermally reactivated GAC could minimize waste and resource use. Spent GAC can be managed through various thermal treatments, including low-temperature regeneration (<300 °C), high-temperature reactivation (>700 °C), or use as a supplemental fuel in combustion systems<sup>59</sup>. Conventional thermal reactivation of GAC, usually carried out under N<sub>2</sub> at temperatures of 700 °C or higher, has been proved to be effective in removing PFAS from GAC<sup>50,59</sup>. Up to 99.99% degradation of HFPO-DA and PFCAs on GAC has been reported during thermal regeneration at 200–300 °C with a residence time of 20–40 min (ref. 59), with comparable degradation levels for PFSAs at ≥500 °C (ref. 59); however, the extent of thermal mineralization of the studied PFAS was not quantified<sup>39</sup>. In full-scale GAC reactivation systems<sup>50</sup>, PFAS degradation exceeded 99.98% after 1–4 h of furnace operation with temperatures ranging from 400–450 °C near the top of the furnace bed to ~950 °C towards the bottom. When combined with exhaust gas treatment in a thermal oxidizer, overall destruction and removal efficiency increased to >99.99%<sup>50</sup>, although emissions monitoring in this study focused solely on polar semi-volatile PFAS, excluding nonpolar species<sup>50</sup>.

In addition to conventional thermal reactivation, innovative regeneration techniques for PFAS-laden GAC are being investigated<sup>168</sup>. Microwave irradiation<sup>169</sup>, for example, can achieve >90% defluorination of PFAS in a few minutes while maintaining the integrity of the GAC’s porous structure through multiple adsorption–regeneration cycles. A complementary strategy, the concentrate-and-destroy approach, involves adsorbing PFAS onto GAC-based photocatalysts, followed by photolytic degradation<sup>170,171</sup>. Hydrothermal alkaline treatment has also been tested in treating PFAS-contaminated GAC<sup>96,172</sup>, with studies indicating that GAC can enhance the hydrothermal degradation of HFPO-DA<sup>172</sup>. Other regeneration routes<sup>173</sup> include chemical<sup>174</sup>, supercritical CO<sub>2</sub> extraction<sup>175</sup>, and smouldering combustion<sup>48</sup>, all of which have shown varying degrees of success in removing or destroying PFAS from GAC. On-site reactivation of spent GAC at moderate temperatures (500 °C for ≥30 min in air) has also been proposed for decentralized and household applications<sup>176</sup>. However, it is worth noting that all thermal regeneration methods should be accompanied by emissions-monitoring protocols to track volatile PFAS and fluorinated PIDs<sup>177</sup>.

The additive-assisted PFAS thermal treatments discussed above represent an emerging class of technologies that is distinct from conventional high-temperature thermal approaches, yet operates within overlapping temperature and atmospheric windows that bridge traditional categories. As an example, PFAS thermal mineralization facilitated by GAC<sup>92</sup> and calcium hydroxide<sup>129</sup> can occur under either oxidizing or inert atmospheres at 400–500 °C (Table 1), which is far below incineration and smouldering temperatures but similar to those used in pyrolysis and thermal desorption (Supplementary Table 1). In principle, these additive-enhanced processes can function as a stand-alone treatment method or be integrated with existing treatment platforms, including flue gas or post-incineration treatment units, to improve overall performance. As such, the addition of additives in PFAS mineralization can be considered cross-cutting to enhance PFAS mineralization across diverse thermal platforms.

Summary and future directions
This Review offers a critical synthesis of the current state of the art of PFAS thermal treatment technologies, with a focus on understudied elements, including phase changes, PID-formation mechanisms and additive-enhanced remediation approaches. It connects PFAS phase behaviour with degradation mechanisms, evaluates current thermal technologies and highlights innovative solutions. Contrary

Fig. 5 | Thermal degradation mechanism. Proposed thermal degradation of C<sub>F14</sub>, which is a product of incomplete destruction (PID) of perfluorooctanoic acid (PFOA) and perfluorooctane sulfonic acid (PFOS).

## Page 12

Table 1 | Comparison of materials applied for improving thermal mineralization

| Additives (references) | Approximate temperature range tested | Mineralization efficacy | PID formation | Practical considerations |
|------------------------|----------------------------------------|--------------------------|----------------|--------------------------|
| GAC<sup>59,92,166</sup> | <450 °C for PFCA<sub>5</sub> ≥450 °C for PFSA<sub>5</sub> (high boiling points) | Up to 90% mineralization (PFCA<sub>5</sub> at 300 °C; residence time ≥20 min)<sup>92</sup> Effective under both air and inert atmospheres<sup>92</sup> | Possible if operating temperature is too low; GAC surfaces can alter PFAS decomposition pathways<sup>59,92,166</sup> | Widely used for PFAS removal; cost-effective; reusable<sup>92</sup> |
| Alkali and alkaline-earth metals<sup>29,157</sup> | <500 °C to incineration temperatures | High mineralization of PFAS in GAC (>95% at 500 °C; residence time <5 min) Effective under both air and inert atmospheres<sup>129</sup> | PIDs form at 300 °C and 400 °C but generally fewer overall than in non-amended treatments<sup>29,157</sup> | Calcium-based; abundant and cost-effective; forms stable fluoride minerals such as CaF<sub>2</sub> |
| Platinum<sup>91</sup> | 200–780 °C | High efficiency in oxygen-rich conditions<sup>91</sup> | Low PID formation with oxygen<sup>91</sup>; quartz surfaces can introduce side reactions<sup>91</sup> | High cost; limited supply can restrict use |
| Platinum on alumina (Al<sub>2</sub>O<sub>3</sub> and palladium on Al<sub>2</sub>O<sub>3</sub> (ref. 92)) | 300 °C | Mineralization of PFOA: 13% on Pt/Al<sub>2</sub>O<sub>3</sub> and 40% on Pt/Al<sub>2</sub>O<sub>3</sub> in air<sup>92</sup> | PIDs appeared in the Fourier transform infrared spectra but were not quantitatively analysed<sup>92</sup> | Relatively high cost |
| Al<sub>2</sub>O<sub>3</sub>-based material<sup>158</sup> | 200 °C to >500 °C | 100% destruction of parent PFAS (such as 8:2 fluorotelomer alcohol) at 200 °C; PIDs destroyed at 350–500 °C (100% at 500 °C; residence time 15–20 min); tested in air | PIDs form at <500 °C; suppressed at ≥500 °C; involves aluminium fluoride bond formation and hydrolysis | Practical for gas-phase PFAS control; low energy costs |

GAC, granular activated carbon; PFAS, per- and polyfluoroalkyl substances; PFCA, perfluoroalkyl carboxylic acid; PFOA, perfluoroocotanoic acid; PFSA, perfluoroalkane sulfonic acid; PID, product of incomplete destruction.

to the longstanding perception of PFAS as being thermally stable, experimental evidence shows that major PFAS classes can degrade at moderate temperatures (<500 °C) within minutes (t<sub>1/2</sub> < 1 min for PFECAs and PFCA<sup>45,78</sup> and <5 min for K-PFSAs<sup>45</sup>). However, without appropriate additives, PFAS mineralization efficiencies at ≤500 °C remain limited and often yield PIDs (Fig. 4). The technologies reviewed here (incineration, pyrolysis, smouldering, thermal desorption and additive-enhanced processes) still require more stringent quantitative emissions testing, especially for nonpolar volatile compounds via OTM-50 (ref. 104).

Current limitations to full-scale PFAS thermal treatments include the lack of consistent PFAS-specific operational guidelines for thermal treatment, insufficient emission characterization methods, and limited commercial availability of published protocols (such as OTM-50 (ref. 104) for nonpolar semi-volatile fluorocarbons). The terms ‘destruction and removal efficiency’ and ‘destruction efficiency’ are often used interchangeably in the literature. In some cases, reported ‘destruction efficiency’ values merely reflect degradation efficiency, determined without considering volatile PIDs<sup>102</sup>.

Emerging additive-assisted thermal treatments in the 200–500 °C range are a promising avenue. Appropriate additives can redirect PFAS degradation to inorganic fluorine, improving mineralization efficiency and suppressing PID formation at moderate temperatures. This dual advantage supports a general transition from high-temperature, non-additive treatments to lower-temperature, additive-assisted thermal processes. Studies of additive-assisted PFAS thermal treatment have, however, been conducted only at the laboratory scale so far. A systematic evaluation of their scalability and a fundamental understanding of the identity of PIDs, particularly those formed under low-temperature, additive-assisted thermal treatment conditions, will be required to bring these approaches to industrial practice.

The vast majority of reported PIDs to date have been identified with targeted mass spectrometry methods. These methods, while selective, can overlook unknown and non-targeted compounds and are further complicated by the lack of standard sampling and analytical protocols. As a result, the fugitive PFAS and PID emissions reported in the literature (Fig. 4) probably represent only a small subset of total emissions. These analytical and mechanistic gaps therefore need to be addressed and should be a key research focus to improve the performance of current thermal reactors and further develop additive-enhanced systems.

Future research can focus on several key areas, including optimization of the temperature–residence time profile, design of additive formulation and large-scale validation. Studies are also encouraged to examine the effects of co-treatment processes (such as the co-pyrolysis of PFAS with the glycols<sup>76</sup> present in aqueous film-forming foams). The potential formation of polyfluorinated dibenzodioxins and dibenzofurans during PFAS thermal treatment warrants investigation, given the frequent detection of polychlorinated analogues in incinerators<sup>178–181</sup>. Improved thermokinetic data (such as the Arrhenius parameters derived from quantum or experimental analyses) are needed to improve our understanding of PFAS degradation mechanisms.

For practical implementation, operational guidelines, which are lacking across PFAS thermal systems, are critically needed. The process parameters of the reactors (including temperature, residence time, and gas-flow dynamics and mixing efficiency<sup>67,114</sup>) should always be recorded to support the development of operational protocols.

Data availability
All data generated and/or analysed during this study are included in this article and its Supplementary Information.

Published online: 05 January 2026

## Page 13

Review article

References
1. Wang, Z., DeWitt, J. C., Higgins, C. P. & Cousins, I. T. A never-ending story of per- and polyfluoroalkyl substances (PFASs)? Environ. Sci. Technol. 51, 2508–2518 (2017).
2. Buck, R. C. et al. Perfluoroalkyl and polyfluoroalkyl substances in the environment: terminology, classification, and origins. Integr. Env. Assess. Manag. 7, 513–541 (2011).
3. Prevedouros, K., Cousins, I. T., Buck, R. C. & Korzeniowski, S. H. Sources, fate and transport of perfluoroalkylates. Environ. Sci. Technol. 40, 32–44 (2006).
4. Barzen-Hanson, K. A. et al. Discovery of 40 classes of per- and polyfluoroalkyl substances in historical aqueous film-forming foams (AFFFs) and AFFF-impacted groundwater. Environ. Sci. Technol. 51, 2047–2057 (2017).
5. Lang, J. R., Allred, B. M., Peaslee, G. F., Field, J. A. & Barlaz, M. A. Release of per- and polyfluoroalkyl substances (PFASs) from carpet and clothing in model anaerobic landfill reactors. Environ. Sci. Technol. 50, 5024–5032 (2016).
6. Whitehead, H. D. et al. Fluorinated compounds in North American cosmetics. Environ. Sci. Tech. Lett. 8, 538–544 (2021).
7. Takagi, S. et al. Fate of perfluoroacetansulfonate and perfluoroctanoate in drinking water treatment processes. Water Res. 45, 3925–3932 (2011).
8. Eschauzier, C., Beerenbond, E., Scholte-Veenendaal, P. & de Voogt, P. Impact of treatment processes on the removal of perfluoroalkyl acids from the drinking water production chain. Environ. Sci. Technol. 46, 1708–1715 (2012).
9. Mejia Avendano, S., Zhong, G. & Liu, J. Comment on “Biodegradation of perfluoroacetansulfonate (PFOS) as an emerging contaminant”. Chemosphere 138, 1037–1038 (2015).
10. Yu, J., Hu, J. Y., Tanaka, S. & Fujii, S. Perfluoroacetate sulfonate (PFOS) and perfluorooctanoic acid (PFOA) in sewage treatment plants. Water Res. 43, 2399–2408 (2009).
11. Giesy, J. P. & Kannan, K. Global distribution of perfluoroacetate sulfonate in wildlife. Environ. Sci. Technol. 35, 1339–1342 (2001).
12. Greaves, A. K., Letcher, R. J., Sonne, C., Dietz, R. & Born, E. W. Tissue-specific concentrations and patterns of perfluoroalkyl carboxylates and sulfonates in East Greenland polar bears. Environ. Sci. Technol. 46, 11575–11583 (2012).
13. Boisvert, G., Sonne, C., Riget, F. F., Dietz, R. & Letcher, R. J. Bioaccumulation and biomagnification of perfluoroalkyl acids and precursors in East Greenland polar bears and their ringed seal prey. Environ. Pollut. 252, 1335–1343 (2019).
14. Conder, J. M., Hoke, R. A., De Wolf, W., Russell, M. H. & Buck, R. C. Are PFCAs bioaccumulative? A critical review and comparison with regulatory criteria and persistent lipophilic compounds. Environ. Sci. Technol. 42, 995–1003 (2008).
15. Song, X. W., Vestergren, R., Shi, Y. L. & Cai, Y. Q. A matrix-correction approach to estimate the bioaccumulation potential of emerging PFASs. Environ. Sci. Technol. 54, 1005–1013 (2020).
16. Langberg, H. A. et al. Bioaccumulation of fluorotelomer sulfonates and perfluoroalkyl acids in marine organisms living in aqueous film-forming foam impacted waters. Environ. Sci. Technol. 53, 10951–10960 (2019).
17. Gronnestad, R. et al. Levels, patterns, and biomagnification potential of perfluoroalkyl substances in a terrestrial food chain in a Nordic skiing area. Environ. Sci. Technol. 53, 13390–13397 (2019).
18. Fourth National Report on Human Exposure to Environmental Chemicals. Updated Tables, March 2021: Volume Three: Analysis of Pooled Serum Samples for Select Chemicals, NHANES 2005–2016. National Center for Environmental Health https://stacks.cdc.gov/view/cdc/105344 (2014).
19. Lau, C. et al. Perfluoroalkyl acids: a review of monitoring and toxicological findings. Toxicol. Sci. 99, 366–394 (2007).
20. Grandjean, P. et al. Serum vaccine antibody concentrations in children exposed to perfluorinated compounds. JAMA 307, 391–397 (2012).
21. Beans, C. How “forever chemicals” might impair the immune system. Proc. Natl Acad. Sci. USA 118, e2105018118 (2021).
22. Fenton, S. E. et al. Per- and polyfluoroalkyl substance toxicity and human health review: current state of knowledge and strategies for informing future research. Environ. Toxicol. Chem. 40, 606–630 (2021).
23. Hoffman, K., Webster, T. F., Weisskopf, M. G., Weinberg, J. & Vieira, V. M. Exposure to polyfluoroalkyl chemicals and attention deficit/hyperactivity disorder in U.S. children 12–15 years of age. Environ. Health Persp. 118, 1762–1767 (2010).
24. Per- and polyfluoroalkyl substances (PFAS). Final PFAS National Primary Drinking Water Regulation. United States Environmental Protection Agency https://www.epa.gov/sdwa/and-polyfluoroalkyl-substances-pfas (2025).
25. Designation of PFOA and PFOS as hazardous substances under CERCLA Release Reporting Requirements Factsheet. United States Environmental Protection Agency https://www.epa.gov/epcra/designation-pfoa-and-pfos-hazardous-substances-under-cercla-release-reporting-requirements (2024).
26. Xiao, F. et al. Cross-national challenges and strategies for PFAS regulatory compliance in water infrastructure. Nat. Water 1, 1004–1015 (2023).
27. Per- and polyfluoroalkyl substances (PFAS). European Food Safety Authority https://www.efsa.europa.eu/en/topics/per-and-polyfluoroalkyl-substances-pfas (2024).
28. Directive (EU) 2020/2184 of the European Parliament and of the Council of 16 December 2020 on the quality of water intended for human consumption. Access to European Union law https://eur-lex.europa.eu/eli/dir/2020/2184/oj (2020).
29. Guidelines for Canadian drinking water quality: guideline technical document — perfluoroctanoic acid (PFOA) Government of Canada https://publications.aws.tpsgc-pwgsc.cloud.nuage.canada.ca/site/eng/9.858757/publication.html (2018).
30. Guidelines for Canadian drinking water quality: guideline technical document — perfluoroctanoate sulfonate (PFOS) Government of Canada https://open.canada.ca/data/en/info/e94c83cb-e311-4d31-a0aa-0c4611ba43e8 (2022).
31. Standards for drinking water quality (GB 5749-2022). Ministry of Health of the PR China https://openstd.samr.gov.cn/bzqk/gb/newGblnfo?hcn=99E9C17E3547A3C0CE2FDFF9F2F7BE [in Chinese] (2022).
32. Ateia, M. & Scheringer, M. From “forever chemicals” to fluorine-free alternatives. Science 385, 256–258 (2024).
33. PFAS national primary drinking water regulation rulemaking. United States Environmental Protection Agency https://www.epa.gov/system/files/documents/2023-03/Pre-Publication%20Federal%20Register%20Notice_PFAS%20NDWR_NPRM_Final_313.23.pdf (2023).
34. Urtiaga, A., Gomez-Lavin, S. & Soriano, A. Electrochemical treatment of municipal landfill leachates and implications for poly-and perfluoroalkyl substances (PFAS) removal. J. Environ. Chem. Eng. 10, 107900 (2022).
35. Schaefer, C. E. et al. Electrochemical treatment of poly- and perfluoroalkyl substances in brines. Environ. Sci. Water Res. Technol. 6, 2704–2712 (2020).
36. Schaefer, C. E. et al

## Page 14

Review article60. West, C. P., Brown, H. M. & Fedick, P. W. Molecular characterization of the thermal degradation of per- and polyfluoroalkyl substances in aqueous film-forming foams via temperature-programmed thermal desorption-pyrolysis-direct analysis in real time-mass spectrometry. Environ. Sci. Tech. Lett. 10, 308–315 (2023).61. Baghizrade, B. S. et al. Thermal regeneration of spent granular activated carbon presents an opportunity to break the forever PFAS cycle. Environ. Sci. Technol. 55, 5608–5619 (2021).62. Xiao, F., Sasi, P. C., Alinezhad, A., Sun, R. & Abdulmalik Ali, M. Thermal phase transition and rapid degradation of forever chemicals (PFAS) in spent media using induction heating. ACS ES&T Eng. 3, 1370–1380 (2023).63. Ateia, M., Maroli, A., Tharayil, N. & Karanfil, T. The overlooked short- and ultrashort-chain poly- and perfluorinated substances: a review. Chemosphere 220, 866–882 (2019).64. Blotevogel, J., Giraud, R. J. & Rappé, A. K. Incinerability of PFOA and HFPO-DA: mechanisms, kinetics, and thermal stability ranking. Chem. Eng. J. 457, 141235 (2023).65. Shields, E. P. et al. Pilot-scale thermal destruction of per- and polyfluoroalkyl substances in a legacy aqueous film forming foam. ACS ES&T Eng. 3, 1308–1317 (2023).66. Gehrmann, H. J. et al. Mineralization of fluoropolymers from combustion in a pilot plant under representative European municipal and hazardous waste combustor conditions. Chemosphere 365, 143403 (2024).67. Winchell, L. J. et al. Fate of perfluoroalkyl and polyfluoroalkyl substances (PFAS) through two full-scale wastewater sludge incinerators. Water Environ. Res. 96, e11009 (2024).68. Strandberg, J. et al. PFAS in waste residuals from Swedish incineration plants: a systematic investigation. IVL https://www.ivl.se/download/18.556fc7e1fc75c849331b76d/1636533451380/B2422%20PFAS%20from%20Swedish%20Waste%20Incineration%20Plants.pdf (2021).69. Wohlin, D. Analysis of PFAS in ash from incineration facilities from Sweden. Orebro Universitet https://www.diva-portal.org/smash/get/diva2:1473805/FULLEXT01.pdf (2021).70. Liu, S. et al. Perfluoroalkyl substances (PFASs) in leachate, fly ash, and bottom ash from waste incineration plants: implications for the environmental release of PFAS. Sci. Total Environ. 795, 148468 (2021).71. Altarawneh, M., Almatarneh, M. H. & Dlugogorski, B. Z. Thermal decomposition of perfluorinated carboxylic acids: kinetic model and theoretical requirements for PFAS incineration. Chemosphere 286, 131685 (2022).72. Seay, B. A. et al. Per- and polyfluoroalkyl substances fate and transport at a wastewater treatment plant with a collocated sewage sludge incinerator. Sci. Total Environ. 874, 162357 (2023).73. Weber, N. H. et al. Formation of products of incomplete destruction (PID) from the thermal oxidative decomposition of perfluoroactoanoic acid (PFOA): measurement, modeling, and reaction pathways. J. Phys. Chem. A 128, 5362–5373 (2024).74. Weber, N. H. et al. Modeling and experimental study on the thermal decomposition of perfluoroactosulfonic acid (PFOS) in an α-alumina reactor. Ind. Eng. Chem. Res. 61, 5453–5463 (2022).75. Weber, N. H. et al. Thermal decomposition of PFOA: influence of reactor and reaction conditions on product formation. Chem. Eng. Sci. 278, 118924 (2023).76. Yao, B. et al. The first quantitative investigation of compounds generated from PFAS, PFAS-containing aqueous film-forming foams and commercial fluorosurfactants in pyrolytic processes. J. Hazard. Mater. 436, 129313 (2022).77. Krusic, P. J. & Roe, D. C. Gas-phase NMR technique for studying the thermolysis of materials: thermal decomposition of ammonium perfluoroactoane. Anal. Chem. 76, 3800–3803 (2004).78. Alinezhad, A. et al. Mechanistic investigations of thermal decomposition of perfluoroalkyl ether carboxylic acids and short-chain perfluoroalkyl carboxylic acids. Environ. Sci. Technol. 57, 8796–8807 (2023).79. Sasi, P. C. et al. Effect of granular activated carbon and other porous materials on thermal decomposition of per- and polyfluoroalkyl substances: mechanisms and implications for water purification. Water Res. 200, 117271 (2021).80. Xiao, F. et al. Thermal decomposition of anionic, awitterionic, and cationic polyfluoroalkyl substances in aqueous film-forming foams. Environ. Sci. Technol. 55, 9885–9894 (2021).81. Wang, J., Song, M., Abusallout, I. & Hanigan, D. Thermal decomposition of two gaseous perfluoro carboxylic acids: products and mechanisms. Environ. Sci. Technol. 57, 6179–6187 (2023).82. Adi, M. A. & Altarawneh, M. Formation of perfluoro carboxylic acids (PFCAs) from thermolysis of Teflon model compound. Environ. Sci. Pollut. Res. Int. 30, 21360–21367 (2023).83. ARS synthesis report: climate change 2014. Intergovernmental Panel on Climate Change https://www.ipcc.ch/report/ar5/syr/ (2014).84. Blotevogel, J., Joyce, J., Hill, O. & Rappé, A. Headgroup dependence and kinetic bottlenecks of gas-phase thermal pfas destruction. ACS ES&T Eng. 5, 910–921 (2025).85. Troxler, W. L. et al. PFAS destruction by a hazardous waste incinerator: testing results. United States Environmental Protection Agency https://cfpub.epa.gov/sis/si_public_record_Report.cfm?dirEntryId=367138&Lab=CEMM (2025).86. Dolatabad, A. A. et al. Thermal decomposition of fluoropolymers: stability, decomposition products, and possible PFAS release. J. Hazard. Mater. 496, 139322 (2025).87. Verma, S., Lee, T., Sahle-Demessie, E., Ateia, M. & Nadagouda, M. N. Recent advances on PFAS degradation via thermal and nonthermal methods. Chem. Eng. J. Adv. 13, 100421 (2023).88. Weitz, K. et al. Review of per- and poly-fluoroalkyl treatment in combustion-based thermal waste systems in the United States. Sci. Total Environ. 932, 172658 (2024).89. Longendyke, G. K., Katel, S. & Wang, Y. X. PFAS fate and destruction mechanisms during thermal treatment: a comprehensive review. Environ. Sci. Proc. Imp. 24, 196–208 (2022).90. Wang, J. et al. Critical review of thermal decomposition of per- and polyfluoroalkyl substances: mechanisms and implications for thermal treatment processes. Environ. Sci. Technol. 56, 5355–5370 (2022).91. Dolatabad, A. A., Mai, J., Zhang, X. & Xiao, F. Fluorine mass flow in long-chain perfluoroalkyl carboxylic acids during thermal regeneration of granular activated carbon. J. Water Process. Eng. 70, 106990 (2025).92. Sun, R. Z. et al. New insights into thermal degradation products of long-chain per- and polyfluoroalkyl substances (PFAS) and their mineralization enhancement using additives. Environ. Sci. Technol. 58, 22417–22430 (2024).93. Ye, Y. et al. Release of volatile per- and polyfluoroalkyl substances from plant fiber-based food packaging and municipal solid waste to gas under simulated landfill conditions. Environ. Sci. Technol. 58, 21295–21304 (2024).94. Lin, A. M. et al. Landfill gas: a major pathway for neutral per- and polyfluoroalkyl substance (PFAS) release. Environ. Sci. Technol. Lett. 11, 730–737 (2024).95. Rahman, A. et al. Understanding dynamics of PFAS in biosolids processed through composting, thermal drying and high temperature pyrolysis. J. Water Process. Eng. 72, 107508 (2025).96. Soker, O., Hao

## Page 15

text[[63, 135, 490, 936]]
116. Litvanova, K., Klemetsrud, B., Xiao, F. & Kubatova, A. Investigation of real-time gaseous thermal decomposition products of representative per- and polyfluoroalkyl substances (PFAS). J. Am. Soc. Mass. Spectrom. 36, 108-118 (2025).  
117. Stavinski, N. et al. Unraveling hidden infrared spectral signatures in PFAS thermal degradation with two-dimensional correlation spectroscopy. Environ. Sci. Technol. Lett. 12, 668-676 (2025).  
118. Switzer, C., Pironi, P., Gerhard, J. I., Rein, G. & Torero, J. L. Self-sustaining smoldering combustion: a novel remediation process for non-aqueous-phase liquids in porous media. Environ. Sci. Technol. 43, 5871-5877 (2009).  
119. Major, D. Demonstration of smoldering combustion treatment of PFAS-impacted investigation-derived waste. SERD/PESTCP https://serdp-estcp.mil/projects/details/f72ddeb1-71b-466f-8e68-afe857b9e983 (2019).  
120. Chen, Y. Y., Liang, Z. R., Lin, S. R. & Huang, X. Y. Limits of sustaining a flame above smoldering woody biomass. Combust. Sci. Technol. 195, 2801-2819 (2023).  
121. Palamba, P. & Werdhani, A. S. Experimental study of 1-D downward-opposed smoldering combustion of tropical peat and effect of excess air on the transition from smoldering to flaming. Therm. Sci. 27, 5063-5074 (2023).  
122. Feeney, R. J., Nicotri, P. J. & Janke, D. S. Overview of thermal desorption technology. Naval Facilities Engineering Service Center https://apps.dtic.mil/sti/tr/pdf/ADA352083.pdf (1998).  
123. Bolan, N. et al. Remediation of poly-and perfluoroalkyl substances (PFAS) contaminated soils — to mobilize or to immobilize or to degrade? J. Hazard. Mater. 401, 123892 (2021).  
124. Sörengård, M., Lindh, A. & Ahrens, L. Thermal desorption as a high removal remediation technique for soils contaminated with per-and polyfluoroalkyl substances (PFASs). PLoS ONE 15, e0234476 (2020).  
125. Zhang, M., Yamada, K., Bourguet, S., Guelfo, J. & Suuberg, E. M. Vapor pressure of nine perfluoroalkyl substances (PFASs) determined using the Knudsen effusion method. J. Chem. Eng. Data 65, 2332-2342 (2020).  
126. Barranco, F. Evaluation of indirect thermal desorption coupled with thermal oxidation to treat solid PFAS-impacted investigation-derived waste. SERD/PESTCP https://serdp-estcp.mil/projects/details/3bd7f8ca-aafc-48a6-9390-bb5d1d90ea50 (2024).  
127. Wang, Z., Alinezhad, A., Sun, R., Xiao, F. & Pignatello, J. J. Pre- and postapplication thermal treatment strategies for sorption enhancement and reactivation of biochars for removal of per- and polyfluoroalkyl substances from water. ACS ES&T Eng. 3, 193-200 (2023).  
128. Xu, M. G. et al. Direct measurement of fluorocarbon radicals in the thermal destruction of perfluorohexanoic acid using photoionization mass spectrometry. Sci. Adv. 11, eadt3363 (2025).  
129. Abou-Khalil, C. et al. Enhancing the thermal mineralization of perfluorooctanesulfonate on granular activated carbon using alkali and alkaline-earth metal additives. Environ. Sci. Technol. 58, 11162-11174 (2024).  
130. Lunde, K. E. Performance of equipment for control of fluoride emissions. Ind. Eng. Chem. 50, 293-298 (1958).  
131. Hughey, K. D. et al. PFAS remediation: evaluating the infrared spectra of complex gaseous mixtures to determine the efficacy of thermal decomposition of PFAS. Chemosphere 362, 142631 (2024).  
132. Carbonyl fluoride. PubMed https://pubchem.ncbi.nlm.nih.gov/compound/Carbonyl-fluoride (2023).  
133. Altarawneh, M. A chemical kinetic model for the decomposition of perfluorinated sulfonic acids. Chemosphere 263, 128256 (2021).  
134. Adi, M. A. & Altarawneh, M. Thermal decomposition of heptafluoropropylene-oxidemider acid (GenX). Chemosphere 289, 133118 (2022).  
135. Ellis, D. A., Mabury, S. A., Martin, J. W. & Muir, D. C. G. Thermolysis of fluoropolymers as a potential source of halogenated organic acids in the environment. Nature 412, 321-324 (2001).  
136. Sawada, H. Fluorinated peroxides. Chem. Rev. 96, 1779-1808 (1996).  
137. Mitov, S., Panchenko, A. & Roduner, E. Comparative DFT study of non-fluorinated and perfluorinated alkyl and alkyl-peroxy radicals. Chem. Phys. Lett. 402, 485-490 (2005).  
138. Pasteris, L., Oexler, E. V. & Staricco, E. H. Reaction of CF₃ radicals with H₂O and D₂O. Int. J. Chem. Kinet. 15, 835-844 (1983).  
139. Tschuikow-Roux, E. & Martell, J. E. Thermal decomposition of fluorofrom in a single-pulse shock tube. I. J. Chem. Phys. 42, 2049-2056 (1965).  
140. Baduel, C., Mueller, J. F., Rotander, A., Corfield, J. & Gomez-Ramos, M. J. Discovery of novel per- and polyfluoroalkyl substances (PFASs) at a fire fighting training ground and preliminary investigation of their fate and mobility. Chemosphere 185, 1030-1038 (2017).  
141. Houtz, E. F., Higgins, C. P., Field, J. A. & Sedlak, D. L. Persistence of perfluoroalkyl acid precursors in AFFF-impacted groundwater and soil. Environ. Sci. Technol. 47, 8187-8195 (2013).  
142. Nickerson, A. et al. Spatial trends of anionic, zwitterionic, and cationic PFASs at an AFFF-impacted site. Environ. Sci. Technol. 55, 313-323 (2021).  
143. Solo-Gabriele, H. M., Jones, A. S., Lindstrom, A. B. & Lang, J. R. Waste type, incineration, and aeration are associated with per- and polyfluoroalkyl levels in landfill leachates. Waste Manag. 107, 191-200 (2020).  
144. Munoz, G. et al. Target and nontarget screening of PFAS in biosolids, composts, and other organic waste products for land application in France. Environ. Sci. Technol. 56, 6056-6068 (2022).  

145. Thompson, J. T. et al. Underestimation of per- and polyfluoroalkyl substances in biosolids: precursor transformation during conventional treatment. Environ. Sci. Technol. 57, 3825-3832 (2023).  
146. Xiao, F., Hanson, R. A., Golovko, S. A., Golovko, M. Y. & Arnold, W. A. PFOA and PFOS are generated from zwitterionic and cationic precursor compounds during water disinfection with chlorine or ozone. Environ. Sci. Technol. Lett. 5, 382-388 (2018).  
147. Liu, Z. K. et al. Accelerated degradation of perfluorosulfonates and perfluoroicarboxylates by UV/sulfite plus iodide: reaction mechanisms and system efficiencies. Environ. Sci. Technol. 56, 3699-3709 (2022).  
148. Gonda, N., Choyke, S., Schaefer, C., Higgins, C. P. & Voelker, B. Hydroxyl radical transformations of perfluoroalkyl acid (PFAA) precursors in aqueous film forming foams (AFFFs). Environ. Sci. Technol. 57, 8053-8064 (2023).  
149. Singh, R. K. et al. Breakdown products from perfluorinated alkyl substances (PFAS) degradation in a plasma-based water treatment process. Environ. Sci. Technol. 53, 2731-2738 (2019).  
150. Sun, R. Z., Bhat, A. P., Arnold, W. A. & Xiao,

## Page 16

Review article

174. Ranjbar, E., Ahmadi, F. & Baghdadi, M. Regeneration of perfluoroocotane sulfonic acid (PFOS) loaded granular activated carbon using organic/inorganic mixed solutions. Chem. Eng. Sci. 300, 120623 (2024).
175. Didenko, T. et al. Regeneration of PFAS-laden granular activated carbon by modified supercritical CO₂ extraction. Chemosphere 370, 143986 (2025).
176. Sun, R. Z., Sasi, P. C., Alinezhad, A. & Xiao, F. Sorptive removal of per- and polyfluoroalkyl substances (PFAS) in organic-free water, surface water, and landfill leachate and thermal reactivation of spent sorbents. J. Hazard. Mater. Adv. 10, 100311 (2023).
177. Wen, J. Y., Neha, S., Biller, P., Kristensen, K. & Vergeynst, L. Detection of volatile hydroperfluoroalkanes during hydrothermal liquefaction of perfluoroalkyl carboxylic acids at circumneutral pH. J. Hazard. Mater. 476, 134955 (2024).
178. Smith, A. H. Infant exposure assessment for breast milk dioxins and furans derived from waste incineration emissions. Risk Anal. 7, 347-353 (1987).
179. Mininni, G., Sbrilli, A., Guerriero, E. & Rotatori, M. Dioxins and furans formation in pilot incineration tests of sewage sludge spiked with organic chlorine. Chemosphere 54, 1337-1350 (2004).
180. Cunliffe, A. M. & Williams, P. T. De-novo formation of dioxins and furans and the memory effect in waste incineration flue gases. Waste Manag. 29, 739-748 (2009).
181. Ajay, S. V. & Prathish, K. P. Dioxins emissions from bio-medical waste incineration: a systematic review on emission factors, inventories, trends and health risk studies. J. Hazard. Mater. 465, 133384 (2024).
182. PFAS Thermal Treatment Database. United States Environmental Protection Agency https://www.epa.gov/chemical-research/pfas-thermal-treatment-database-pfast (2024).

Acknowledgements
This work was supported by the University of Missouri's MizzouForward programme, the US Department of Defense Strategic Environmental Research and Development Program (ER21-1019, ER21-1234, ER22-4014 and ER24-4073), the Environmental Research and Education Foundation, and the US National Science Foundation (CBET 2320966).

Author contributions
A.A.D. contributed to the figure and manuscript preparation. F.X. contributed to the overall conception and design of the Review, figure development and manuscript writing. All authors contributed to reviewing the literature, manuscript preparation, providing critical feedback and revising the manuscript.

Competing interests
L.W. is an employee of Brown and Caldwell, an environmental engineering and consulting firm specializing in water and wastewater treatment and environmental remediation; Brown and Caldwell is not an equipment vendor. M.A. is an employee of AECOM Technical Services, which is not an equipment vendor. K.P. reports a relationship with Pennell Environmental LLC for consulting and expert advice, which is not an equipment vendor. The other authors declare no competing interests.

Additional information
Supplementary information The online version contains supplementary material available at https://doi.org/10.1038/s44359-025-00122-5.

Peer review information Nature Reviews Clean Technology thanks Takashi Fujimori; Hans-Joachim Gehrmann, who co-reviewed with Vanessa Nuredin and Anna Holfelder; and Igor Novosselov, who co-reviewed with Almond Lau, for their contribution to the peer review of this work.

Publisher's note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

Springer Nature or its licensor (e.g. a society or other partner) holds exclusive rights to this article under a publishing agreement with the author(s) or other rightsholder(s); author self-archiving of the accepted manuscript version of this article is solely governed by the terms of such publishing agreement and applicable law.

© Springer Nature Limited 2026

