## Page 1

Optimization of ultrasound-assisted extraction of brominated flame retardants from acrylonitrile butadiene styrene (ABS) derived from e-waste: Efficiency and life cycle assessment

Imane Belyamani\textsuperscript{a, *}, Layla Gripon\textsuperscript{b}, Laurent Cauret\textsuperscript{c, *}

\textsuperscript{a} Department of Environmental Sciences and Sustainability, College of Natural and Health Sciences, Zayed University, P. O. Box 144534 Abu Dhabi, United Arab Emirates
\textsuperscript{b} ISPA, Pole Universitaire d'Alençon, Campus de Damiogy, 61250 Damiogy, France
\textsuperscript{c} Institut des Molécules et Matériaux du Mans (IMMM), UMR 6283 CNRS – Le Mans Université, Avenue Olivier Messiaen, 72085 Le Mans Cedex 9, France

ABSTRACT

The removal of brominated flame retardants (BFRs) from acrylonitrile butadiene styrene derived from e-waste was investigated using ultrasound-assisted extraction (UAE). A Taguchi experimental design evaluated the effects of solvent type, particle size, and solvent-to-polymer ratio on extraction performance. Optimal conditions (diethyl ether, <500 μm particles, 1:10 ratio) enabled 98.5 % BFR removal, thus reducing persistent organic pollutants content below regulatory limits. Ethanol, while more environmentally favorable, achieved lower removal efficiencies. Structural and thermal analyses confirmed the integrity of the polymer and supported effective debromination, with increased glass transition temperatures and reduced thermal degradation. Life cycle assessment identified solvent use, drying, and micronization as the most environmentally impactful stages. Incineration showed the lowest impacts, within a system boundary excluding metal recovery, outperforming UAE combined with mechanical recycling. Despite its drawbacks, incineration remains the most sustainable option for high-BFR plastics under current conditions, highlighting the need for a realistic evaluation of circular strategies.

1. Introduction

Waste Electrical and Electronic Equipment (WEEE) is among the fastest-growing global waste streams, driven by technological advancement and increased consumer demand. In 2019, 53.6 million tonnes were generated, projected to reach 110 million tonnes by 2050 (Cardamone et al., 2021; Forti et al., 2020). However, only 20 % is properly recycled, posing major environmental and health risks (Parajuly et al., 2019).

Plastics account for 10 to 33 wt % of WEEE, depending on device type (Parajuly and Wenzel, 2017). This fraction is heterogeneous, consisting of polymers such as acrylonitrile butadiene styrene (ABS), high impact polystyrene (HIPS), and polycarbonate (PC)/ABS blends, along with additives including flame retardants (FRs) (Belyamani et al., 2024, 2021; Maris et al., 2015). To meet flammability standards, many contain brominated flame retardants (BFRs), several now restricted due to their persistence and toxicity. A maximum bromine threshold of 2000 ppm has been established to facilitate safe sorting and treatment (BSEF, 2023; Regulation 2019/1021, 2019). Materials exceeding this threshold are excluded from recycling streams and must be treated according to Regulation (EU) 2019/1021 on persistent organic pollutants. Despite the global phase-out of POP-designated BFRs in new products, their presence in legacy and post-consumer WEEE remains a risk to environmental and human health if not properly managed at end-of-life.

While mechanical recycling substantially lowers environmental impacts and energy use compared to incineration or landfilling (Wäger et al., 2015), BFRs remain a major obstacle. Recycling ABS and HIPS cuts energy use by \(\sim 90 \%\) and \(\text{CO}_2\) emissions by 84-87 % relative to virgin production (Mendes Campolina et al., 2017). Incineration, although effective in reducing volume, may release toxic compounds, while landfilling raises leachate and land use concerns (Alston and Arnold, 2011; Kiddee et al., 2020). Broader end-of-life strategies, such as reuse and remanufacturing, can yield up to 39 % GHG savings and 66.5 % cost reduction over conventional WEEE treatment (Nikolic et al., 2024).

\textsuperscript{*} Corresponding authors.
\textsuperscript{E-mail addresses: Imane.belyamani@zu.ac.ae, imane.belyamani@gmail.com (I. Belyamani), laurent_cauret@orange.fr (L. Cauret).}

https://doi.org/10.1016/j.resconrec.2025.108770
Received 28 August 2025; Received in revised form 30 November 2025; Accepted 26 December 2025
Available online 2 January 2026
0921-3449/© 2025 Elsevier B.V. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

Several extraction-based pre-treatment methods have been investigated to address BFR contamination and enable plastic recovery, including Supercritical \(\text{CO}_2\) (sc- \(\text{CO}_2\)) extraction (Altwaig et al., 2003; Xia et al., 2021; Gripon et al., 2021), and solvent-based processes (Belyamani et al., 2025a; Charitopoulou et al., 2022; Das et al., 2023; Gaudin et al., 2025; Schlummer et al., 2006; Schlummer, 2014). Gaudin et al. (2025) developed a dissolution-interfacial leaching method that achieved 98% BFRs and antimony trioxide removal while preserving polymer integrity. Microwave-assisted extraction (MAE) has also shown promise, with optimized conditions achieving >73% bromine removal from polymer blends (Charitopoulou et al., 2022) and 95.8% of Tetra-bromobisphenol A (TBBPA) from ABS (Das et al., 2023). Ultrasound-assisted extraction (UAE) reached comparable efficiency (93.9%). UAE, in particular, has gained attention for its simplicity, speed, and affordability (Möller et al., 2008; Ügdüler et al., 2020b; Vandenburg et al., 1997). It relies on acoustic cavitation to generate localized high-pressure and temperature zones that enhance solute diffusion and solvent penetration (Capelo-Martínez, 2009). UAE has yielded high extraction rates: 93.9% for TBBPA from ABS (Das et al., 2023) and 50–60% from HIPS (Vilaplana and Karlsson, 2008). Pöhlein et al. (2005) further demonstrated rapid detection of polybromodiphenylethers (PBDEs) and polybrominated biphenyls (PBBs) following UAE pre-treatment.

Despite its advantages, the influence of UAE parameters on extraction efficiency, environmental impact, and polymer integrity remains underexplored. Most studies focus on specific BFR types, primarily TBBPA, overlooking the broader chemical complexity of WEEE plastics, and few include environmental metrics. Although average carbon reduction can reach up to 56.6%, performance varies across recycling technologies, with key challenges linked to energy demand and low legal recycling rates (Sun et al., 2024). These insights highlight the need to evaluate the sustainability of emerging pre-treatment methods for safe recovery of brominated WEEE plastics.

To address these gaps, this study combines extraction efficiency analysis with a full life cycle assessment (LCA) to evaluate the environmental viability of UAE as a scalable pre-treatment method for the recovery of bromine-free ABS from WEEE. Using a Taguchi experimental design, the influence of solvent type, particle size, and solvent-to-polymer ratio on BFR extraction is systematically examined. In parallel, material characterization and LCA provide a comprehensive evaluation of UAE's performance within a recycling framework.

2. Materials and methods

2.1. Materials

The study was conducted on ABS containing BFRs, sourced from representative samples of a 600 kg big bag of WEEE, as detailed by Gripon et al. (2021). The material, supplied by a specialized dismantling and sorting facility, consisted of 1–2 cm shredded fractions identified for bromine content exceeding the regulatory detection threshold of 2000 ppm (Regulation 2019/1021, 2019). Since ABS represents about 30% of the plastic fraction in WEEE, it was selected for investigation. A polymer-type sorting process isolated the ABS-rich fraction, hereafter referred to as ABS-WEEE-Br. The material was prepared in two particle sizes: micronized powder (~500 μm) and flakes (1–2 mm).

All solvents employed in the study were of analytical grade (purity ≥ 99.8%), provided by Honeywell.

2.2. Ultrasonic-assisted extraction and experimental design

The required ABS-WEEE-Br/solvent ratio was placed in a 100 mL gas washing bottle with a reflux condenser and treated in an Elmasonic S100H ultrasonic bath (37 kHz, 6 h, sweep mode). Bath temperature was monitored continuously, and after sonication, the mixture was cooled in an ice bath, filtered, and the ABS was rinsed and vacuum-dried at 60 °C for at least 48 h to remove any residual solvent. Solvent recovery was performed using a rotary evaporator, and the extract was dried under the same conditions. All experiments were conducted under fume hood. The absence of residual solvent in ABS was confirmed by TGA and FTIR, and in the BFR-containing extract by GC–MS.

A Taguchi \(\text{L}_8(2^3)\) design of experiments was applied to assess the influence of solvent type, particle size, and solvent-to-polymer ratio, with conditions summarized in Table 1.

2.3. Characterization methods

Following each extraction, the material was analyzed to assess extraction efficiency. Samples with the particle size > 500 μm were cryogenically micronized using a ZM200 mill (Retsch) with liquid nitrogen to achieve < 500 μm particles, ensuring homogeneity and analytical reproducibility.

2.3.1. Chemical and physico-chemical characterization

X-Ray Fluorescence (XRF): Elemental analysis was conducted with an ARL Quant X energy-dispersive XRF spectrometer. A semi-quantitative method via Uniquant software was used, excluding light elements (C, N, H, O, F, Be, B). Samples were analyzed under vacuum as 0.2 mm compressed tablets made from powders (<500 μm) pressed at 190 °C. Results were normalized using the total inorganic fraction of 4%, determined following the standard ISO 3451–1. Residual bromine content was measured by X-ray fluorescence (XRF). The detection limit for bromine in this semi-quantitative method is in the low hundreds of mg/kg, which is below the regulatory threshold of 2000 mg/kg. Bromine extraction efficiency was calculated as:

\[
\text{Br Extraction Efficiency} (\%) = \frac{\text{Cm}_{\text{Br (before treatment)}} - \text{Cm}_{\text{Br (residual)}}}{\text{Cm}_{\text{Br (before treatment)}}} \times 100
\]

(1)

\(\text{Cm}_{\text{Br}}\) is the bromine mass concentration (% w/w).

Quantification of BFRs by GC–MS: A method based on IEC 62,321–6:2015 was used to extract and quantify BFRs. One gram of micronized sample (<500 μm) was extracted with 50 mL of toluene using either Soxhlet (2 h) or ultrasound (1 h at 60 °C). One milliliter of the cooled extract was diluted 1:10 in hexane. For quantification of PBBs, PBDEs, Hexabromocyclododecane (HBCDD), and TBBPA, the extract was purified with 1 mL of 95% sulfuric acid. Internal standards (PCB-180, PCB-209, 4ClNBDE) were added to account for matrix effects. Analysis was performed on an Agilent 7890B gas chromatograph coupled with a 5977A mass spectrometer. Detection limits and recovery procedures for BFRs are defined and validated in IEC 62,321–6:2015. Spiking recoveries were verified through the use of internal standards, ensuring accurate quantification.

Size Exclusion Chromatography (SEC): SEC analysis was performed on a Waters system with autosampler (2707), pump (1515), pre-column, and two analytical columns (Styragel HR2 and HR4) at 35 °C. Detection used a diode array UV detector (2998) and a differential refractometer (2414, 30 °C). THF was the mobile phase (1 mL/min), filtered through a 0.45 μm PTFE membrane. Calibration employed PMMA standards with known peak-average molar masses (\(\overline{Mp}\)) ranging from 810 to 305,000 g/mol. Samples (5–25 mg) were dissolved in 2–4 mL THF/toluene (1000:1 v/v), filtered, and injected. Number-average molecular weights and polydispersity indices were calculated using Breeze2 software.

Fourier Transform Infrared Spectroscopy (FTIR): analyses were performed using a Nicolet iS50 spectrometer (Thermo Fisher Scientific) equipped with an ATR accessory. Each sample was scanned three times at 2 cm\(^{-1}\) resolution over the 4000–500 cm\(^{-1}\) range (128 scans per run).

2.3.2. Thermal analysis

Thermogravimetric Analysis (TGA): Thermal degradation was assessed by thermogravimetric analysis (TGA) using a TGA1 STARe

## Page 3

Table 1 Experimental design and mass measurements with corresponding Br content from XRF analysis for ABS-WEEE-Br samples.

| Trial No. | Factors | Maximum Temperature (°C) | Recovered Extract Mass (%) | Polymer Mass Loss* (%) | Br Extraction Efficiency (%) |
|----------|---------|--------------------------|---------------------------|------------------------|--------------------------------|
|          | F1 Solvent | F2 Particle Size | F3 ABS/solvent ratio (g/mL) |                          |                          |
| 1        | Diethyl ether | 500μm | 1/10 | 39.5 | 10.3 | 14.6 | 85.0 ± 0.4 |
| 1'       | Diethyl ether | 500μm | 1/10 | 40.0 | 13.0 | 13.6 | 80.8 ± 1.2 |
| 1''      | Diethyl ether | 500μm | 1/10 | 40.0 | 13.8 | 14.4 | 81.8 ± 1.1 |
| 2        | Diethyl ether | 500μm | 1/20 | 49.0 | 13.8 | 14.5 | 87.0 ± 0.8 |
| 3        | Diethyl ether | 1-2 mm | 1/10 | 39.5 | 9.1 | 9.0 | 66.0 ± 0.9 |
| 3'       | Diethyl ether | 1-2 mm | 1/10 | 44.4 | 4.8 | 9.3 | 68.6 ± 1.9 |
| 4        | Diethyl ether | 1-2 mm | 1/20 | 43.0 | 11.6 | 9.6 | 70.0 ± 0.3 |
| 5        | Ethanol | 500μm | 1/10 | 48.0 | 8.7 | 9.7 | 62.0 ± 1.0 |
| 5'       | Ethanol | 500μm | 1/10 | 44.4 | 9.5 | 9.8 | 54.0 ± 2.8 |
| 6        | Ethanol | 500μm | 1/20 | 48.0 | 7.8 | 9.3 | 58.0 ± 1.1 |
| 7        | Ethanol | 1-2 mm | 1/10 | 45.5 | 3.8 | 2.3 | 27.0 ± 1.9 |
| 8        | Ethanol | 1-2 mm | 1/20 | 43.0 | 3.8 | 0.9 | 31.0 ± 1.8 |

*Polymer mass loss refers to extraction, as masses were determined after drying to constant weight.

system (Mettler Toledo) under ISO 11,358. Samples (10–20 mg) were heated in alumina crucibles from 30 °C to 900 °C at 10 °C/min under dry nitrogen (45 mL/min) to evaluate pyrolytic degradation, followed by a 10 min isothermal hold at 900 °C under dry air (45 mL/min) to oxidize carbonaceous residues. All measurements were performed in duplicate, and thermograms were analyzed with STARE Evaluation software.

Differential scanning calorimetry (DSC) was performed on a DSC Q100 instrument (TA Instruments) to assess polymer thermal transitions. Samples (3–5 mg) were sealed in aluminum crucibles and run against an empty reference. The protocol included heating to 200 °C at 10 °C/min to erase thermal history, cooling to 0 °C at the same rate, then reheating to 200 °C. Each sample was analyzed in triplicate. Heat flow data were processed with TA Universal Analysis software to identify thermal transitions and post-treatment behavior.

3. Results and discussion

3.1. Evaluation of ultrasonic-assisted extraction

UAE was investigated for removing brominated compounds from ABS-WEEE-Br. Unlike conventional Soxhlet extraction, UAE offers continuous agitation, reducing particle agglomeration observed in Soxhlet-based techniques (unpublished work). To investigate the influence of process variables, a Taguchi design was employed. Solvent type (diethyl ether vs. ethanol), particle size (<500 μm vs. 1–2 mm), and solvent-to-polymer ratio (1/10 vs. 1/20) were evaluated using an \(\text{L}_8(2^3)\) orthogonal array. Solvent selection followed Hansen solubility parameters (HSP). A detailed description of this approach is provided by Belyamani et al. (2025b). This approach allowed identification of solvents with the best affinity for ABS and BFRs. In addition to solubility, safety and toxicity were considered as key criteria. Solvents such as toluene, hexane, cyclohexane, tetrahydrofuran (THF), and dichloromethane are identified by the National Research and Safety Institute as toxic and were therefore excluded. In contrast, ethanol and diethyl ether, not included in the toxic list, were retained for this study. Diethyl ether was ultimately selected as the optimal solvent due to its high extraction efficiency and comparatively lower toxicity, although its volatility and flammability required careful handling. Extract yields and bromine contents are reported in Table 1.

All conditions yielded a brown-orange extract, with no particle agglomeration, confirming effective ultrasonic dispersion. Diethyl ether caused greater discoloration and swelling than ethanol, indicating a stronger solvent-polymer interaction. This enhanced penetration facilitates BFR migration from the polymer matrix, consistent with mechanisms reported for n-hexane and isopropanol (Ügdüler et al., 2020a; Vilaplana et al., 2009).

Minor deviations between extract mass and polymer mass loss in some trials (e.g., Trials 4, 7, and 8) caused slight mass balance inconsistencies, likely from incomplete drying or filtration loss. Trial 2, with diethyl ether, fine particles, and 200 mL of solvent, resulted in the highest extract yield (~13.8 %) and polymer mass loss (~14.5 %), indicating enhanced removal of extractables. XRF confirmed trial 2 also achieved the highest bromine removal (Table 1). These results informed the Taguchi design to identify optimal bromine extraction parameters applying a no-interaction Taguchi model (Sabre, 2007):

\[
y = l + [a1, a2]F1 + [b1, b2]F2 + [c1, c2]F3 \tag{2}
\]

F1, F2, and F3 denote solvent type (diethyl ether vs. ethanol), particle size (<500 μm vs. 1–2 mm), and solvent-to-polymer ratio (1/10 vs. 1/20), respectively. Each factor had two levels, with coefficients ai, bi, ci derived from average responses at each level. For instance, m1(F1) is the mean Br extraction for diethyl ether (experiments 1–4), and m2(F1) for ethanol (experiments 5–8). The same approach was applied to the other factors, and coefficients were then computed as:

\[
a1 = m1(F1) - l a2 = m2(F1) - l
\]

\[
b1 = m1(F2) - l b2 = m2(F2) - l
\]

\[
c1 = m1(F3) - l c2 = m2(F3) - l
\]

with l being the overall mean of all responses. Based on the experimental results, the fitted model was:

\[
y = 60.8 + [16, 2; -16, 2]F1 + [12, 2; -12, 2]F2 + [-0, 7; 0, 7]F3
\]

Maximum bromine extraction was achieved using diethyl ether (F1, level 1), particle size <500 μm (F2, level 1), and a solvent-to-polymer ratio of 1/20 (F3, level 2), the combination with the highest predicted extraction efficiency. This reflects enhanced solvent swelling, analyte affinity, and diffusion from the polymer matrix, consistent with findings by Vilaplana et al. (2008) using mixed polar/non-polar solvents and reduced particle size. Results from Taguchi design matched the observed extract mass and polymer mass loss. Solvent volume showed limited

## Page 4

impact, with Taguchi coefficients (-0.7 and +0.7) below 1. Solvent type had the strongest effect, as indicated by the higher absolute a1, compared to b1.

Method reproducibility was assessed through replicated trials under identical conditions. Trials 1' and 1'' gave a mean extract of 13.4 ± 0.6 %, an average polymer mass loss of 14.0 ± 0.6 %, and an average bromine extraction of 81.3 ± 0.7 % (Table 1), with low standard deviations confirming reproducibility. However, including the original Trial 1 led to broader variation: 12 ± 2 % extract, 14.2 ± 0.5 % polymer mass loss, and 83 ± 2 % bromine extraction. Replicates 3/3' and 5/5' showed a similar trend. Trials 3/3' yielded 67 ± 2 % bromine extraction at bath temperatures of 39.5 °C and 44.4 °C, while trials 5/5' reached 58 ± 6 % at 48.0 °C and 44.4 °C. Simultaneous experiments gave lower variability, whereas separate trials varied up to 6 %, largely due to sample heterogeneity and bath temperature fluctuations (Table 1). Temperature rise, caused by ultrasonic input, enhanced diffusion and extraction, but was uncontrolled, stabilizing only after ~2.5 h. These inconsistencies highlight the need for thermal stability in UAE, consistent with Vilaplana et al. (2009) and Das et al. (2023), who noted the importance of maintaining elevated and stable temperatures to improve the swelling process, additive diffusion, and analyte release.

GC-MS quantification of extracted and residual BFRs

To assess the specific removal efficiency of individual BFRs, GCMS-analysis was conducted on selected samples. Only trials 2 and 5 were analyzed due to their representative performance within each solvent category. Trial 2 was the most efficient condition overall per Taguchi analysis, while trial 5 yielded the highest bromine removal among ethanol trials. These were selected to evaluate solvent-specific UAE performance on BFR removal. Given that PBDEs, classified as POPs, represented only ~8 % of the total BFRs vs. ~88 % TBBPA in untreated samples (Table 2), it was necessary to assess whether their removal was sufficient to meet regulatory thresholds. This predominance of TBBPA is consistent with earlier findings (Gallen et al., 2014; Gripon et al., 2021; Kousaiti et al., 2020). Results are presented in Table 2.

In sample 2, residual PBDEs were below the instrument's detection limit (<50 mg/kg), reflecting 99 % removal and compliance with POP regulations, confirming diethyl ether's high efficiency. In contrast, sample 5 retained PBDEs at four times the legal threshold, similar to untreated material. Both solvents showed good solubility for TBBPA; however, residual levels were significantly lower with diethyl ether (~731 mg/kg) than with ethanol (~3280 mg/kg). Ethanol removed ~93 % of TBBPA and ~84.5 % of total BFRs, whereas diethyl ether achieved 98.5 % removal of both TBBPA and total BFRs, and ~99 % of PBDEs, successfully reducing POPs below regulatory thresholds (Table 2). These efficiencies surpass UAE-based values typically limited to 50–60 % for TBBPA (Kousaiti et al., 2020; Vilaplana et al., 2008) and even exceed microwave-assisted extraction, which reached 95.8 % (Das et al., 2023). These findings demonstrate diethyl ether's exceptional performance and regulatory compliance potential.

Extract composition showed higher PBDEs in diethyl ether extracts, and predominant TBBPA in ethanol extracts, indicating similar TBBPA efficiency, but superior PBDE selectivity with diethyl ether. This agrees with previous studies showing polar solvents like ethanol solubilize phenolic compounds such as TBBPA through hydroxyl interactions (Xie et al., 2007). Effective extraction requires solvent penetration, polymer swelling, flame retardant dissolution, and migration into the solvent (Ugdüler et al., 2020a). Since BFRs diffuse slowly from plastic matrices, efficiency depends strongly on solvent compatibility and polymer permeability (Sun et al., 2016).

GC-MS and XRF showed consistent bromine extraction trends but differed in absolute values. In experiment 2, XRF measured 87 % removal versus 84.5 % by GC-MS, while in experiment 5, the gap was larger: 61.9 % by XRF versus 84.5 % by GC-MS. Even with ±6 % XRF variation, the ethanol trial showed clear inconsistency. This likely reflects GC-MS limitations, as it quantifies only selected BFRs and shows higher variability, whereas XRF measures total bromine. Additionally, GC-MS detected but did not quantify 1,2-Bis(2,4,6-tribromophenoxy) ethane (BTBPE), a compound poorly soluble in ethanol (National Center for Biotechnology Information, n.d.), leading to overestimation of extraction efficiency. Inclusion of BTBPE would likely align GC-MS values more closely with XRF.

Effect of extraction on polymer properties

Polymer stability after UAE was evaluated by TGA, DSC, and SEC. Fig. 1A displays thermal degradation profiles for the untreated ABS-WEEE-Br and samples extracted under conditions 2 (diethyl ether, <500 µm, 1:20) and 5 (ethanol, <500 µm, 1:10).

TGA of untreated material revealed two steps (Fig. 1A): ~21 % mass loss near 300 °C and ~72 % loss at 395 °C. Treated samples showed reduced first-step degradation, lowest in trial 2, which also had the highest extraction efficiency. Extract recovery correlated with reduced initial mass loss and higher degradation onset temperature.

These trends align with BFR decomposition, which occurs before polymer breakdown. The first step is attributed to BFRs and antimony trioxide (Sb₂O₃), a synergistic promoting bromine release via SbBr₃ formation (Belyamani et al., 2025a; Gripon et al., 2021; Czégény et al., 2012; Grause et al., 2010; Jakab et al., 2003). The second peak corresponds to ABS matrix degradation, consistent with virgin ABS. TGA thus provides a qualitative indicator of BFR extraction, supporting XRF results.

To further assess the impact of extraction on polymer thermal properties, DSC analysis showed a clear increase in ABS glass transition temperature (Tg) after treatment. The treated samples exhibited an average Tg of 109 ± 2 °C, compared to 98.6 ± 0.9 °C for the untreated material, with no solvent-dependent differences. This ~10 °C rise likely reflects the removal of plasticizers or other low-molecular-weight additives along with BFRs. In addition, partial loss of stabilizers such as antioxidants and UV absorbers may have contributed. Comparable Tg elevations have been reported by Karahalilou and Tarantili (2009), attributed to polymer aging effects, including crosslinking and interactions with oxidation products.

To clarify whether the Tg increase arose from ABS degradation or additive removal, SEC was performed on samples 2 and 5 (Fig. 1B). The untreated sample showed Mn = 77,000 ± 7000 Da, compared to 80,416

## Page 5

Da (ether, trial 2) and 80,116 Da (ethanol, trial 5). Mw values were 150,000 ± 3000 Da before extraction, versus 152,227 Da (ether), and 151,159 Da (ethanol) after treatment. Peak molar masses (133,000 ± 15,000 Da untreated) also remained stable (146,352 and 145,188 Da), while polydispersity indices (D) decreased slightly from 1.96 ± 0.14 to 1.89. These results confirm that no significant polymer degradation occurred, and the Tg rise is instead linked to the removal of low-molecular-weight additives.

Consistently, SEC chromatograms (Fig. 1B) showed the disappearance of a 19.6 min peak present in untreated ABS, further indicating the extraction of additives. Although the compound could not be identified, its absence reinforces that UAE removed plasticizers rather than degrading the polymer.

FTIR analysis (Fig. 1C) further confirmed the chemical stability of the polymer matrix after extraction. The characteristic absorption bands of the recovered ABS, i.e., C≡N stretching at \(\sim 2240 \, \text{cm}^{-1}\), aromatic C=C stretching at 1600 and 1495 \(\text{cm}^{-1}\), and aliphatic C-H stretching between 3025 and 2850 \(\text{cm}^{-1}\), were consistent with those of virgin ABS. No additional bands or shifts were detected, demonstrating the absence of new functional groups or oxidation products. Moreover, the spectra showed no solvent-related absorptions, namely the broad O-H stretch (3200-3550 \(\text{cm}^{-1}\)) or C=O/C=O-C bands (1050-1120 \(\text{cm}^{-1}\)), confirming complete solvent removal. These results corroborate the TGA, DSC, and SEC findings, collectively demonstrating that UAE effectively eliminated BFRs and additives without inducing chemical degradation of the ABS matrix.

Life cycle assessment

The ISO normative on LCA, specifically ISO 14,040:2006 and 14,044:2006, outlines a structured framework comprising four distinct phases. These phases include goal and scope definition, inventory analysis, impact assessment, and interpretation.

3.1.1. Goal and scope

This research investigates the environmental impacts associated with the end-of-life management of brominated ABS from WEEE, focusing on debromination as a pre-treatment before mechanical recycling. Using Life Cycle Assessment (LCA), it evaluates the ecological performance of this pathway and its potential to support sustainable decision-making. The analysis first identifies key environmental contributors in the UAE process and subsequently compares recycling the treated material with traditional incineration of BFR-POP-containing plastics.

3.1.2. Functional unit and system boundary

The study adopts a functional unit of one kilogram of debrominated ABS from post-consumer brominated WEEE, and applies a gate-to-gate perspective limited exclusively to the UAE debromination step. As illustrated in Fig. 2, the system boundary includes all direct material and energy flows, including cooling water for heating and distillation. Upstream stages, including collection, transport, sorting, and infrastructure, are excluded since they are common to both mechanical recycling and incineration, and thus do not influence the comparative outcomes. The environmental burden of producing laboratory equipment is also considered negligible relative to its operational impacts and therefore omitted.

3.1.3. Life cycle inventory (LCI)

The inventory data were derived from the UAE process outcomes. Energy use was estimated from equipment specifications and validated with wattmeter measurements to ensure accurate operational demand. Table 3 summarizes the material and energy flows, based on the following assumptions:

## Page 6

Table 3  
Material and energy inventory. Functional unit: 1 kg of debrominated ABS.

| Process | Materials | Quantity (kg) | Operation | Energy (KWh) | Materials | Quantity (kg) |
|---------|-----------|-------------|-----------|--------------|-----------|--------------|
| UAE     | Diethyl ether | 8.02 | Ultrasound | 2.13 | ABS | 1.00 |
|         | Liquid Nitrogen | 7.5 | Filtration | 0.09 | Diethyl ether | 6.42 |
|         | Cooling water | 70.00 | Distillation | 2.36 | BFRs | 0.10 |
|         |           |         | Drying | 16.69 |         |         |
|         |           |         | Micronization | 0.8 |         |         |

- The UAE process achieved a 98.5% removal efficiency of BFRs (based on Trial 2), with the initial BFR content at 11.5 wt% (Gripon et al., 2021).
- \(\sim 80\%\) of the diethyl ether utilized was successfully recovered.
- The cooling water was introduced via the tap and subsequently expelled through the drain.
- The power supply relied on the average French electricity mix reported in the EcoInvent database within SimaPro at the time of the study.
- The extracted additives were disposed of via hazardous waste incineration.

A subsequent phase of mechanical recycling was simulated using generic datasets from the EcoInvent database in SimaPro, representing the reprocessing of the treated plastic. Its environmental impacts were compared with those of hazardous waste incineration, the current end-of-life option for brominated WEEE, also modelled using EcoInvent datasets. Both processes were defined under consistent system boundaries and functional units to ensure comparability. The incineration model represents end-of-life treatment without material recovery and therefore does not include the production of new ABS to replace the incinerated material. Table 3 details material and energy flows per kilogram of debrominated ABS.

3.1.4. Environmental impact assessment and results interpretation

The SimaPro MultiUser 7.3.3 software and the EcoInvent database were used in this investigation, which followed the CML 2 baseline 2000 V2.05/World 1990 calculation approach. The calculation method employed in this study is based on a variety of relevant effect indicators (Acero et al., 2014; Schiesser, 2011; Theriault and Reyes, 2011). Detailed methodology can be found in our previous paper (Belyamani et al., 2025b). The impact categories include:

- Climate change (kg CO₂ eq.) represents greenhouse gas emissions in relation to CO₂.
- Acidification (kg SO₂ eq.), associated with the potential for acid rain.
- Human toxicity and eco-toxicity (kg 1,4-dichlorobenzene eq.), assessing exposure and effect of poisonous compounds on human health over the next 100 years, and the impact of detrimental chemical emissions on both aquatic and terrestrial ecosystems, respectively.
- Depletion of the ozone layer (kg CFC-11 eq.), indicating the degradation of stratospheric ozone.
- Eutrophication (kg PO₄³⁻ eq.) results from the accumulation of nutrients in ecosystems.
- Abiotic resource use (kg Sb eq.), addressing depletion of non-renewable resources.
- Photochemical oxidation (kg C₂H₄ eq.) serves as an indicator of smog formation potential.

Fig. 3A shows normalized impact categories, expressed as percentages of the maximum recorded value, enabling comparison of energy use, water consumption, solvent recovery, and hazardous waste output. Negative values indicate environmental benefits, while the highest values highlight major contributors. The LCA results demonstrate that recycling ABS from WEEE reduces impacts across all categories relative to virgin ABS production, with clear benefits in abiotic depletion, acidification, eutrophication, and climate change due to avoided fossil resource extraction. However, drying emerges as the most impactful unit operation, accounting for 100% of toxicity-related categories and eutrophication, about 50% of global warming potential, and nearly 70% of ozone layer depletion. The burdens arise primarily from the high thermal energy required for prolonged heating to eliminate residual solvents and moisture from the ABS matrix.

Micronization, though less prevalent overall, imposes substantial burdens in specific categories, accounting for 100% of ozone layer depletion and about 80% of global warming potential. These impacts result from the energy-intensive production of liquid nitrogen through cryogenic air distillation and its evaporative loss during grinding, causing energy waste and indirect emissions. Optimizing UAE process parameters for 1–2 mm flakes can eliminate micronization but reduces extraction efficiency to \(\sim 22\%\), based on the average of trials 3, 3', and 4, compared to 87% with micronized material (trial 2, Table 1). Thus, while avoiding micronization mitigates ozone depletion and climate impacts, it entails a major efficiency loss. A balanced process design should improve performance with larger particle sizes while addressing

## Page 7

the energy and emissions associated with drying and micronization.

Solvent use is another major contributor to the overall environmental burden of bromine extraction, accounting for 100% of the photochemical oxidation, mainly due to VOC emissions, \(\sim 75\%\) to abiotic resource depletion and eutrophication, and nearly 50% of global warming and ozone layer depletion. These impacts arise from the production and partial loss of petroleum-based solvents and the energy required for their recovery, despite 80% recycling efficiency. Although ethanol is widely regarded as a greener alternative to diethyl ether, its use in this process reduced extraction efficiency from \(\sim 87\%\) to \(\sim 62\%\) (Table 1). Several UAE-based determination studies have used n-hexane and isopropanol for their extraction efficiency and compatibility with BFR-plastic matrices (Charitopoulou et al., 2022; Das et al., 2023; Vilaplana et al., 2009). However, both present environmental and safety drawbacks: n-Hexane is highly volatile and neurotoxic, while isopropanol, though less hazardous, still emits VOCs and depends on non-renewable sources.

This outcome reflects the broader challenge in environmentally conscious process design, where environmentally preferable options may not always meet technical requirements. Future work should be directed toward reducing solvent volumes, improving energy efficiency in recovery, and exploring bio-based or low-impact alternatives that do not compromise extraction performance.

While process-level improvements are essential to reduce the environmental footprint of bromine recovery, it is equally important to consider how this process fits within broader end-of-life (EoL) strategies for brominated WEEE plastics. To this end, a comparative LCA evaluated three EoL scenarios (Fig. 3B): UAE alone, UAE with mechanical recycling of debrorninated ABS, and incineration of ABS-WEEE-Br with hazardous waste, the current dominant practice. Results show that UAE with recycling unexpectedly produced the highest impacts across all categories, largely due to the high energy demand outweighing the benefits of virgin material substitution. By contrast, incineration outperformed both UAE-based routes in most categories, suggesting that, despite its drawbacks, it remains the most environmentally balanced EoL option for brominated plastics exceeding regulatory thresholds under current conditions.

These findings challenge common beliefs regarding circularity and emphasize the significance of evaluating the actual performance of mechanical recycling and recovery strategies, in addition to their intended purpose. Until the energy and environmental costs of debrornination and mechanical recycling can be significantly reduced. Incineration, while not ideal, remains the most sustainable end-of-life pathway available for high-BFR ABS from WEEE within the system boundaries of this study. It should be noted that this assessment focuses exclusively on the polymer fraction (ABS), while the recovery of metals and precious metals from other WEEE components was not included and could influence the overall environmental balance at a broader system level.

4. Conclusion

The removal of BFRs from ABS derived from WEEE stream was evaluated using UAE. A Taguchi experimental design was employed to assess the influence of solvent type, particle size, and solvent-to-polymer ratio on extraction efficiency. Optimal conditions were identified as a 1:10 ABS-to-solvent ratio, particle sizes below 500 \(\mu m\), and the use of diethyl ether. Under these parameters, POP concentrations were reduced below regulatory thresholds, with 98.5% of TBBPA and total BFRs, and nearly 99% of PBDEs, successfully removed. Ethanol, though more environmentally benign, was less effective, extracting approximately 93% of TBBPA and 84.5% of total BFRs. The efficiency of diethyl ether was supported by visual swelling of ABS during extraction, indicating enhanced solvent penetration and facilitated BFR migration. Thermal and structural analyses supported these findings; TGA showed reduced initial-stage mass loss with increasing BFR removal, DSC indicated a \(\sim 10^{-5}\)C increase in glass transition temperature due to the extraction of plasticizing additives, and SEC confirmed the preservation of polymer chain integrity.

LCA identified solvent use, drying, and micronization as the most environmentally impactful stages. Among the EoL scenarios assessed, incineration exhibited the lowest overall environmental impact within the defined system boundary that excludes metal recovery. It outperformed both UAE alone and UAE followed by mechanical recycling. Although mechanical recycling is often favored for its circularity, in this context, the environmental burden of post-extraction processing outweighed its benefits. Despite its criticisms, incineration currently represents the most environmentally balanced EoL option for brominated WEEE plastics exceeding regulatory thresholds. These findings challenge assumptions about recycling and emphasize the importance of evaluating the actual performance, not just the intent, of recovery strategies. Unless the energy and environmental costs of debrornination and recycling are substantially reduced, incineration remains the most sustainable route for high-BFR WEEE plastics within the system boundaries of this study.

## Page 8

equipment- derived ABS using supercritical carbon dioxide. Waste Manag. 131, 313-322.  
Jakab, E., Uddin, Md.A., Bhaskar, T., Sakata, Y., 2003. Thermal decomposition of flame-retarded high-impact polystyrene. J. Anal. Appl. Pyrolysis Pyrolysis 2002 Conf. issue 68-69, 83-99. https://doi.org/10.1016/S0165-2370(03)00075-5.  
Karahaliou, E.-K., Tarantili, P.a., 2009. Stability of ABS compounds subjected to repeated cycles of extrusion processing. Polym. Eng. Sci. 49, 2269-2275. https://doi.org/10.1002/pen.21480.  
Kiddee, P., Pradhan, J.K., Mandal, S., Biswas, J.K., Sarkar, B., 2020. An Overview of Treatment Technologies of E-Waste. Handbook of electronic waste management, pp. 1-18.  
Kousaiti, A., Hahladakis, J.N., Savvilitodou, V., Piveneko, K., Tyrovola, K., Xekoukoulotakis, N., Astrup, T.F., Gidarakos, E., 2020. Assessment of tetrabromobisphenol-A (TBBPA) content in plastic waste recovered from WEEE. J. Hazard. Mater 390, 121641.  
Maris, E., Botané, P., Wawrer, P., Froelich, D., 2015. Characterizing plastics originating from WEEE: a case study in France. Min. Eng. 76, 28-37.  
Mendes Campolina, J., São, Leandro, Sigrist, C., Faulstich De Paiva, J.M., Oliveira Nunes, A., Da Silva Moris, V.A., 2017. A study on the environmental aspects of WEEE plastic recycling in a Brazilian company. Int. J. Life Cycle Assess 22, 1957-1968. https://doi.org/10.1007/s11367-017-1282-2.  
Möller, J., Strömberg, E., Karlsson, S., 2008. Comparison of extraction methods for sampling of low molecular compounds in polymers degraded during recycling. Eur. Polym. J. 44, 1583-1593. https://doi.org/10.1016/j.eurpolymj.2008.03.027.  
Nikolic, M., Bergmann, G., Schelte, N., Severengiz, S., 2024. Closing the loop of small WEEE – life cycle based approach for the evaluation of end-of-life strategies on the example of coffee machines. Resources. Conserv. Recycl. Adv. 23, 200220. https://doi.org/10.1016/j.rcrad.2024.200220.  
National Center for Biotechnology Information, n.d. PubChem Compound Summary for CID 37840, 1,2-Bis(2,4,6-tribromophenoxy)ethane. Retrieved June 17, 2025, from https://pubchem.ncbi.nlm.nih.gov/compound/1,2-Bis_2,4,6-tribromophenoxy_eth ane.  
Parajuly, K., Kuehr, R., Awasthi, A.K., Fitzpatrick, C., Lepawsky, J., Smith, E., Widmer, R., Zeng, X., 2019. Future E-Waste Scenarios.  
Parajuly, K., Wenzel, H., 2017. Potential for circular economy in household WEEE management. J. Clean. Prod. 151, 272-285.  
Pöhlein, M., Llopis, A.S., Wolf, M., Eldik, R.van, 2005. Rapid identification of RoHS-relevant flame retardants from polymer housings by ultrasonic extraction and RP-HPLC/UV. J. Chromatogr. A 1066, 111-117. https://doi.org/10.1016/j.chroma.2005.01.036.  
Regulation 2019/1021, 2019. Regulation (EU) 2019/1021 of the European Parliament and of the Council of 20 June 2019 on Persistent Organic Pollutants.  
Sabre, R., 2007. Design of Experiments. URL https://www.techniques-ingenieur.fr/e n/resources/article/ti700/design-of-experiments-f1006/v1 (accessed 6.17.25).  
Schisser, P., 2011. Éco-conception. Indicateurs. Méthodes. Réglementation. Dunod.  
Schlummer, M., 2014. Recycling of Postindustrial and Postconsumer Plastics Containing Flame retardants, in: Polymer Green Flame Retardants. Elsevier, pp. 869-889.  
Schlummer, M., Maurer, A., Leitner, T., Spruzina, W., 2006. Report: recycling of flame-retarded plastics from waste electric and electronic equipment (WEEE). Waste Manage Res. 24, 573-583. https://doi.org/10.1177/0734242X0606520.  
Sun, B., Hu, Y., Cheng, H., Tao, S., 2016. Kinetics of brominated flame retardant (BFR) releases from granules of waste plastics. Environ. Sci. Technol. 50, 13419-13427. https://doi.org/10.1021/acs.est.6b04297.  
Sun, L., Dong, H., Dai, Y., Dong, J., Fujii, M., Geng, Y., Lou, Z., Liu, X., 2024. Environmental benefit of recycling plastics from waste electrical & electronic equipment. Resources, conservation and recycling 211, 107855. https://doi.org/10.1016/j.resconrec.2024.107855.  
Thériault, N., Reyes, M.T., 2011. Dans Le Cadre D’une ACV, Conception D’un Outil D’aide à La Sélection D’un Jeu De Catégories D’impact Pour Les Entreprises Européennes Et Nord-Américaines Du Secteur Textile.  
Úgdüler, S., Van Geem, K.M., Roosen, M., Delbeke, E.I., De Meester, S., 2020a. Challenges and opportunities of solvent-based additive extraction methods for plastic recycling. Waste Manag. 104, 148-182.  
Úgdüler, S., Van Geem, K.M., Roosen, M., Delbeke, E.I.P., De Meester, S., 2020b. Challenges and opportunities of solvent-based additive extraction methods for plastic recycling. Waste Manag. 104, 148-182. https://doi.org/10.1016/j.wasman.2020.01.003.  
Vandenburg, H.J., Clifford, A.A., Bartle, K.D., Carroll, J., Newton, I., Garden, L.M., Dean, J.R., Costley, C.T., 1997. Analytical extraction of additives from polymers. Analyst 122, 101R-116R. https://doi.org/10.1039/a704052k.  
Vilaplana, F., Karlsson, P., Ribes-Greus, A., Ivarsson, P., Karlsson, S., 2008. Analysis of brominated flame retardants in styrene polymers: comparison of the extraction efficiency of ultrasonication, microwave-assisted extraction and pressurised liquid extraction. J. Chromatogr. A 1196, 139-146.  
Vilaplana, F., Karlsson, S., 2008. Quality concepts for the improved use of recycled polymeric materials: a review. Macromol. Mater. Eng. 293, 274-297.  
Vilaplana, F., Ribes-Greus, A., Karlsson, S., 2009. Microwave-assisted extraction for qualitative and quantitative determination of brominated flame retardants in styrene plastic fractions from waste electrical and electronic equipment (WEEE). Talanta 78, 33-39. https://doi.org/10.1016/j.talanta.2008.10.038.  
Wäger, P.A., Hischier, R., 2015. Life cycle assessment of post-consumer plastics production from waste electrical and electronic equipment (WEEE) treatment

## Page 9

residues in a Central European plastics recycling plant. Sci. Total Environ. 529, 158–167. https://doi.org/10.1016/j.scitotenv.2015.05.043.

