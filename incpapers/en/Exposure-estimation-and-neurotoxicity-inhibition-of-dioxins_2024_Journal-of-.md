## Page 1

Journal of Hazardous Materials 469 (2024) 134066

Contents lists available at ScienceDirect

Journal of Hazardous Materials

journal homepage: www.elsevier.com/locate/jhazmat

Research Paper

Exposure estimation and neurotoxicity inhibition of dioxins in sensitive populations near domestic waste incineration plant through adverse outcome pathway

Qing Li \(^{a,1}\), Yunxiang Li \(^{a,1}\), Qikun Pu \(^{a}\), Hao Yang \(^{a}\), Meijin Du \(^{a}\), Xinao Li \(^{a}\), Yu Li \(^{a}\), Xixi Li \(^{b,c,*}\)

\(^{a}\) College of Environmental Science and Engineering, North China Electric Power University, Beijing 102206, China  
\(^{b}\) State Key Laboratory of Environmental Criteria and Risk Assessment, National Engineering Laboratory for Lake Pollution Control and Ecological Restoration, State Environmental Protection Key Laboratory for Lake Pollution Control, Chinese Research Academy of Environmental Sciences, Beijing 100012, China  
\(^{c}\) Northern Region Persistent Organic Pollution Control (NRPOP) Laboratory, Faculty of Engineering and Applied Science, Memorial University, St. John's, NL A1B 3×5, Canada

H I G H L I G H T S

• Six kinds of dioxins with high neurotoxicity risk were identified.
• Different adsorption properties of cell membranes to dioxins were first simulated.
• A comprehensive adverse outcome pathway of dioxins in humans was constructed.
• Dietary scheme could reduce dioxins' composite neurotoxicity risk by 29.52%.

G R A P H I C A L A B S T R A C T

A R T I C L E I N F O

Editor: Nan Sang

Keywords:
Dioxins
Adverse outcome pathway
Composite neurotoxicity risks
Molecular dynamics
Dietary scheme

A B S T R A C T

The neurotoxicity induced by dioxins has been recognized as a serious concern to sensitive population living near waste incineration plants. However, investigating the intracellular neurotoxicity of dioxin in humans and the corresponding mitigation strategies has been barely studied. Thus, a domestic waste incineration plant was selected in this study to characterize the neurotoxicity risks of sensitive populations by estimating the ratio of dioxin in human cells using membrane structure dynamics simulation; and constructing a complete dioxin neurotoxicity adverse outcome pathway considering the binding process of AhR/ARNT dimer protein and dioxin response element (DRE). Six dioxins with high neurotoxicity risk were identified. According to the composite neurotoxicity risk analysis, the highest composite neurotoxicity risk appeared when the six dioxins were jointly exposed. Dietary schemes were designed using 1/2 partial factor experimental design to mitigate the composite neurotoxicity risk of six dioxins and No. 16 was screened as the optimum combination which can effectively alleviate the composite neurotoxicity risk by 29.52%. Mechanism analysis shows that the interaction between

* Corresponding author at: State Key Laboratory of Environmental Criteria and Risk Assessment, National Engineering Laboratory for Lake Pollution Control and Ecological Restoration, State Environmental Protection Key Laboratory for Lake Pollution Control, Chinese Research Academy of Environmental Sciences, Beijing 100012, China.

E-mail address: xixi.li@mun.ca (X. Li).

\(^{1}\) These authors have contributed equally to the study and they receive equal credit

https://doi.org/10.1016/j.jhazmat.2024.134066

Received 14 January 2024; Received in revised form 9 March 2024; Accepted 16 March 2024

Available online 21 March 2024

0304-3894/© 2024 Elsevier B.V. All rights reserved.

## Page 2

1. Introduction

Dioxins, such as polychlorinated dibenzo-p-dioxins (PCDDs) and polychlorinated dibenzofurans (PCDFs), represent a significant environmental hazard primarily generated through industrial production and waste combustion processes [38,49]. Dioxins were listed as the first batch of persistent organic pollutants (POPs) through the Stockholm Convention in 2001 [35]. Among them, the 17 dioxins containing chlorine atoms at positions 2, 3, 7, and 8 have attracted widespread attention due to their extremely high biological toxicity [42].

The neurotoxic effects induced by dioxins have recently been recognized as a serious concern following investigations into dioxin pollution incidents. Women exposed to dioxin during the Seveso accident suffered motor nerves [3]. A survey conducted among individuals residing near Agent Orange-contaminated areas in Vietnam revealed that dioxin exposure can result in abnormal brain morphology and social anxiety in men, as well as impact cognitive and motor abilities in children [56,60]. Lee et al. [23] found that exposure to Agent Orange can lead to long-term adverse effects, with accelerated brain atrophy and subsequent peripheral neuropathy occurring as the human body ages. In addition, studies have found that veterans affected by the Agent Orange incident have a higher risk of developing neurodegenerative diseases, such as amyotrophic lateral sclerosis, Alzheimer, and Parkinson’s disease [40,48,69]. Yoshida et al. [70] found that residents living near a city’s waste incinerator were more likely to develop neurotoxic risks caused by dioxins. Thus, research into how dioxins induce neurotoxicity in the human body is crucial.

Adverse outcome pathway (AOP) provides a bottom-up risk assessment framework, starting with the combination of chemical substances and specific biological targets, through a series of subsequent high-order effects, and finally mapping to the impact of individuals and even populations. The AOP include Molecular Initiating Event (MIE), Key Event (KE) and Adverse Outcome (AO) [4,50]. Dioxins enter the bodies of sensitive populations living near domestic waste incineration plants mainly through inhalation [11]. After inhalation, dioxins can enter the alveoli and then penetrate the bloodstream, and diffuse through the blood circulation. From the bloodstream, dioxins pass through the blood-brain barrier and enter astrocytes (the cell we used in this study), resulting in neurotoxicity [19,21]. The neurotoxicity of dioxin depends on the mediation of the aryl hydrocarbon receptor (AhR) protein, and its impact on the nervous system is not produced through direct interaction with active proteins such as acetylcholinesterase [33,43]. Studies showed that, dioxins bind to the AhR protein in the cytoplasm (MIE pathway), and then the dioxin-AhR are translocated into the nucleus and bind to the aryl hydrocarbon receptor nuclear translocator (ARNT) (KE pathway), forming a polymer of dioxin and the AhR/ARNT dimer protein. However, neurotoxicity can only be caused when dioxins bind to a specific Dioxin Response Element (DRE) [65,73]. Therefore, how to characterize the intracellular neurotoxicity pathways of dioxin needs to be urgently deduced and has never been tackled before.

Research on the neurotoxic risks of dioxins has primarily concentrated on assessing dioxin concentrations in the environment and organisms, as well as investigating specific neurotoxic effects associated with individual dioxins [19,41]. However, few studies have assessed the neurotoxicity of multiple dioxin compounds, highlighting the urgent need to address strategies for reducing the neurotoxicity risk of dioxin in sensitive populations. Dietary regulation schemes have been used to simulate the risk mitigation of contaminants [14,26,68]. For example, Li et al. [26] designed supplementary diet plans to mitigate the spontaneous abortion risk of synthetic musk. Thus, the dietary regulation schemes were constructed in this study to mitigate the neurotoxicity risk of dioxins. This topic has been never been reported yet.

Therefore, a domestic waste incineration plant was selected as an example to conduct research on the neurotoxicity exposure risks of sensitive populations around the emission source: (1) constructing a comprehensive Adverse Outcome Pathway (AOP) for dioxin-induced neurotoxicity by incorporating the DRE influencing process and utilizing abnormal expression of genes related to neurotoxicity as the endpoint; (2) screening dioxins with high neurotoxicity risk and their composite risk assessment based on the constructed AOP, and (3) designing dietary schemes to reduce the dioxin neurotoxicity in sensitive populations.

2. Methodologies

2.1. The construction of dioxin neurotoxicity adverse outcome pathways (AOP)

2.1.1. Estimation of dioxin exposure concentration and the concentration ratio of different dioxins in the air - literature search method

The concentration ratios of different dioxins were collected from the literature for further theoretical simulation in this study. The 12-month of a year dioxin emission concentration data of a domestic waste incineration plant was selected from Deng et al. [11] as an example to convert its dioxin emission concentration (mass concentration). The information of domestic waste incineration plant was shown in Text S1. The average molar concentration and exposure concentration ratio (the concentration ratio is an approximate integer) for the annual emissions of 17 dioxins (i.e., 2,3,7,8-TeCDF, 1,2,3,7,8-PeCDF, 2,3,4,7,8-PeCDF, 1, 2,3,4,7,8-HxCDF, 1,2,3,6,7,8-HxCDF, 2,3,4,6,7,8-HxCDF, 1,2,3,7,8,9-HxCDF, 1,2,3,4,6,7,8-HpCDF, 1,2,3,4,7,8,9-HpCDF, OCDF, 2,3,7, 8-TeCDF, 1,2,3,7,8-PeCDF, 1,2,3,4,7,8-HxCDD, 1,2,3,6,7,8-HxCDD, 1, 2,3,7,8,9-HxCDD, 1,2,3,4,6,7,8-HpCDD and OCDD), were used as the exposure concentration and concentration ratios of different dioxins in sensitive populations (Table 1), respectively.

As can be seen from Table 1, the concentration distribution range of PCDFs exposure is \(5.21 \times 10^{-5.43} \times 10^{-4} \text{pmol/m}^3\). Among them, the 1,2,3,4,6,7,8-HpCDF exposure concentration ratio (11) is the most significant. The concentration distribution range of exposure to PCDDs is \(3.78 \times 10^{-5.58} \times 10^{-4} \text{pmol/m}^3\), among which the OCDD exposure concentration ratio (14) is particularly prominent. The exposure concentration of polychlorinated dibenzofurans (PCDFs) typically exceeds that of polychlorinated dibenzodioxins (PCDDs) by approximately one order of magnitude. Sensitive populations are consequently more susceptible to the risks associated with PCDF exposure.

2.1.2. Estimation of dioxin exposure proportion in cells of environmentally sensitive populations —Molecular dynamics simulations

The cell membrane, as the outermost structure of human cells, provides support and protection to the cell. It also facilitates the exchange of substances between the cell and the external environment, thereby serving a function in material transportation [47,54]. The toxic effects of dioxin occur through activating the AhR pathway by binding with intracellular aromatic hydrocarbon receptor proteins (AhR) [5]. Therefore, the interaction between dioxins and the cell membrane before entering the cell can influence subsequent transmembrane transport and binding with AhR proteins. The main body of the cell membrane structure is a self-assembled phospholipid bilayer, with the polar head of the phospholipid on the outside and the hydrophobic tail on the inside [32]. Research has found that phosphatidylcholine (PC) is

## Page 3

Table 1 Distribution characteristics of dioxin concentration emitted from a domestic waste incineration plant.

| Dioxins | Average concentration* (pg/m³) | Average concentration (pmol/m³) | Exposure ratio |
|---------|-------------------------------|---------------------------------|------------------|
| PCDFs   | 2,3,7,8-TcCDF 8.90 × 10⁻² 2.91 × 10⁻⁴ 8 |
|         | 1,2,3,7,8-PeCDF 9.00 × 10⁻² 2.64 × 10⁻⁴ 7 |
|         | 2,3,4,7,8-PeCDF 1.02 × 10⁻¹ 3.00 × 10⁻⁴ 8 |
|         | 1,2,3,4,7,8-HxCDF 8.84 × 10⁻² 2.36 × 10⁻⁴ 6 |
|         | 1,2,3,6,7,8-HxCDF 8.21 × 10⁻² 2.19 × 10⁻⁴ 6 |
|         | 2,3,4,6,7,8-HxCDF 7.99 × 10⁻² 2.13 × 10⁻⁴ 6 |
|         | 1,2,3,7,8,9-HxCDF 2.19 × 10⁻² 5.85 × 10⁻⁵ 2 |
|         | 1,2,3,4,6,7,8-HpCDF 1.77 × 10⁻¹ 4.33 × 10⁻⁴ 11 |
|         | 1,2,3,4,7,8,9-HpCDF 2.13 × 10⁻² 5.21 × 10⁻⁵ 1 |
|         | OCDF 8.90 × 10⁻² 2.01 × 10⁻⁴ 5 |
| PCDDs   | 2,3,7,8-TcDD 1.95 × 10⁻² 6.05 × 10⁻⁵ 2 |
|         | 1,2,3,7,8-PeCDD 1.68 × 10⁻² 4.72 × 10⁻⁵ 1 |
|         | 1,2,3,4,7,8-HxCDD 1.48 × 10⁻² 3.78 × 10⁻⁵ 1 |
|         | 1,2,3,6,7,8-HxCDD 1.99 × 10⁻² 5.10 × 10⁻⁵ 1 |
|         | 1,2,3,7,8,9-HxCDD 1.77 × 10⁻² 4.52 × 10⁻⁵ 1 |
|         | 1,2,3,4,6,7,8-HpCDD 9.38 × 10⁻² 2.20 × 10⁻⁴ 6 |
|         | OCDD 2.47 × 10⁻¹ 5.38 × 10⁻⁴ 14 |

Note: * obtained from reference Deng [11].

Abbreviations: 2,3,7,8-TcCDF: 2,3,7,8-tetrachlorodibenzofuran; 1,2,3,7,8-PeCDF: 1,2,3,7,8-pentachlorodibenzofuran; 2,3,4,7,8-PeCDF: 2,3,4,7,8-pentachlorodibenzofuran; 1,2,3,4,7,8-HxCDF: 1,2,3,4,7,8-hexachlorodibenzofuran; 1,2,3,6,7,8-HxCDF: 1,2,3,6,7,8-hexachlorodibenzofuran; 2,3,4,6,7,8-HxCDF: 2,3,4,6,7,8-hexachlorodibenzofuran; 1,2,3,7,8,9-HxCDF: 1,2,3,7,8,9-hexachlorodibenzofuran; 1,2,3,4,6,7,8-HpCDF: 1,2,3,4,6,7,8-heptachlorodibenzofuran; 1,2,3,4,7,8,9-HpCDF: 1,2,3,4,7,8,9-heptachlorodibenzofuran; OCDF: Octachlorodibenzofuran; 2,3,7,8-TcCDF: 2,3,7,8-tetrachlorodibenzofuran; 1,2,3,7,8-PeCDF: 1,2,3,7,8-pentachlorodibenzofuran; 1,2,3,4,7,8-HxCDF: 1,2,3,4,7,8-hexachlorodibenzofuran; 1,2,3,6,7,8-HxCDF: 1,2,3,6,7,8-hexachlorodibenzofuran; 2,3,4,6,7,8-HxCDF: 2,3,4,6,7,8-hexachlorodibenzofuran; 1,2,3,7,8,9-HxCDF: 1,2,3,7,8,9-heptachlorodibenzofuran; 1,2,3,4,6,7,8-HpCDF: 1,2,3,4,6,7,8-heptachlorodibenzofuran; 1,2,3,4,7,8,9-HpCDF: 1,2,3,4,7,8,9-heptachlorodibenzofuran.

The most abundant phospholipid molecule in mammals, comprising up to 50% of the total [58]. Therefore, 1,2-dipalmitoyl-sn-glycero-3-phosphorylcholine (DPPC) was selected as the template phospholipid molecule to build a phospholipid bilayer, thereby simulating the adsorption of dioxins by the cell membrane structure.

During the cell membrane adsorption dioxin simulation process, the initial structure of the DPPC phospholipid bilayer was built by the genmixmem program developed by Lu (http://sobereva.com/245, accessed Aug. 15, 2023). The topological information of phospholipid molecules in the cell membrane structure was collected from the literature [22]. The constructed cell membrane structure contained 128 DPPC molecules (8 × 8 × 2). The center of mass of the initial cell membrane structure was placed at the center of a periodic boundary cube box with dimensions of 6.26 nm × 6.21 nm × 12.44 nm using the GROMACS 5.1.4 program. The upper and lower edges of the phospholipid bilayer were 3 nm from the upper and lower boundaries of the cube box. The 17 dioxins (center of mass) were placed in the internal space 2 nm from the upper edge of the box, respectively. The SPC water model (SPC216) was used to fill the inner space of the box outside of the phospholipid molecules. Since the initial structure was constructed using a repeated and ordered arrangement of single phospholipid molecule, the membrane structure was unstable. Therefore, it is necessary to carry out energy optimization (EM) and pre-equilibration (NPT) processing first. The membrane structure can be relatively stable by optimizing the unreasonable conformation between atoms within the molecule (by adjusting bond lengths and bond angles) and the non-bonding interactions between molecules. The conjugate gradient algorithm (integrator = cg) was used for energy optimization, and the maximum stress threshold of the system was set to 100 kJ·mol⁻¹·nm⁻¹. The isothermal and isobaric (NPT) ensemble was used in the pre-equilibrium stage, the V-rescale thermostat was used for temperature coupling, and the simulation temperature was set to 310 K. The Berendsen barostat was used for the pressure coupling (semi-isotropic: semi-isotropic pressure coupling method) [63], and the simulation pressure was set to 1 bar. During this period, the position of the dioxins was restricted (POSRES=1000 kJ·mol⁻¹·nm⁻¹) until the cell membrane structure was simulated to a stable conformation. The stability of cell membrane structure was assessed by calculating the area per lipid (APL) [13]. The APL can be calculated by the surface area of the box divided by the number of monolayer phospholipids (64) of the membrane structure.

When APL value tends to be stable during the simulation, it indicates that the membrane structure becomes steady [13]. After the pre-equilibration stage was completed, the position restrictions on the dioxins were released, the pressure coupling was changed to the Parrinello-Rahman barostat,

## Page 4

pathway in this study. The AhR (Mmbd.id: 152180) and ARNT (Mmbd.id: 149992) proteins were obtained by homology modeling of SWISS-MODEL (https://swissmodel.expasy.org, accessed on Aug. 8, 2023) online evaluation server, and the AhR/ARNT dimer protein was obtained by docking AhR protein and ARNT protein. Previous studies have shown that 5'-CACGC-3' is the core neurotoxic DRE sequence [65]. To give a more appropriate description of the dioxin neurotoxicity, three base pairs before and after 5'-CACGC-3' were also selected; thus, the 5'-GCCCACGCAGG-3' gene sequence was used in the following investigation.

The AhR protein and AhR/ARNT dimer protein were used as receptor proteins, and 17 dioxins were used as ligand molecules for the MIE and KE neurotoxicity simulation. The docking of dioxins to AhR was performed using Discovery Studio 2020 software. The docking process started with searching and confirming the potential site cavities by "Define and Edit Binding Site" module [39]. The 17 dioxins were sequentially identified and docked to the selected site cavities by "LibDock" module [76]. The docking effect is represented by LibDock_Score, where larger values indicate better docking of dioxins to receptor proteins [8]. The topological information of the receptor protein was obtained through the gmx pdb2gmx function of the GROMACS 5.1.4 program, and the topological information of the dioxin molecule was obtained with the help of ATB version 3.0 [51]. The dioxin-protein complex was placed in the center of a periodic boundary cube box, and the minimum distance between the box boundary and the edge of the complex was 1 nm. The inner space of the box outside the complex was filled by the SPC water model (SPC216). The charge of the system was balanced and made electrically neutral by adding Na ions or Cl ions. The steepest descent method (integrator = steep) was used to optimize energy, and the maximum stress threshold of the system was set to 1000 kJ·mol⁻¹·nm⁻¹. The pre-equilibrium stage adopted the isotropic pressure (isotropic) coupling method, and the remaining details can be found in Section 2.1.2. At the end of the pre-equilibration stage, the pressure coupling was changed to a Parrinello-Rahman barostat, and a simulation of the protein-ligand structure was performed using the leapfrog Newton integration algorithm. The above simulations were performed under the GROMOS 96 54A7 force field. The docking structure of the DRE sequence (5'-GCCCACGCAGG-3') and AhR/ARNT dimer protein was confirmed by the HDOCK server, and the simulation of the neurotoxicity impact by DRE was conducted by the Amber99bc1 force field [66]. The Molecular Mechanics/Poisson-Boltzmann Surface Area (MM-PBSA) method was used to calculate the binding energy [44]. The absolute values of the docking binding energy of dioxins and AhR protein, the docking binding energy of dioxins and AhR/ARNT dimer protein, and the docking binding energy of AhR/ARNT dimer protein and DRE were used to represent the neurotoxicity risk of dioxin in MIE, KE, and the third pathway (DRE impact).

2.1.4. Estimated dioxin neurotoxicity risk in sensitive populations from AOP—Entropy weight method

The entropy weight method (objective weighting method) was used in this study to estimate the weight for the risks of dioxins from MIE, KE, and DRE pathways [46]. Then, the neurotoxicity risk values of 17 dioxins from the AOP pathways in sensitive populations were estimated. First, the neurotoxicity risk of 17 dioxins in MIE, KE, and DRE were normalized:

\[
Y_{ij} = \frac{X_{ij} - \min(X_i)}{\max(X_i) - \min(X_i)}
\]

(1)

in which, \(\max(X_i)\) represents the maximum value of the neurotoxicity risk value from the MIE, KE and DRE impact of 17 dioxin molecules; \(\min(X_i)\) represents the minimum value of neurotoxicity risk values of 17 dioxins from MIE, KE, and DRE pathways; \(X_{ij}\) represents the neurotoxicity risk values of 17 dioxins from MIE, KE, and DRE pathways. Next, a non-negative shift was performed on the normalized dioxin molecular neurotoxicity risk values (with a value of 0). The "0" value is assigned 0.00001. Then the information entropy can be calculated as follows:

\[
P_{ij} = \frac{Y_{ij}}{\sum_{i=1}^{n} Y_{ij}}
\]

(2)

\[
E_j = -\ln(n)^{-1} \sum_{i=1}^{n} P_{ij} \ln P_{ij}
\]

(3)

in which, \(Y_{ij}\) is the normalized neurotoxicity risk of 17 dioxins from MIE, KE, and DRE pathways; \(P_{ij}\) represents the information entropy of 17 dioxins from MIE, KE, and DRE pathways; \(E_j\) represents the information entropy of 17 dioxins from MIE, KE, and DRE pathways. The indicator weight can be calculated as follows:

\[
G_j = 1 - E_j
\]

(4)

\[
W_j = \frac{G_j}{\sum_{i=1}^{n} G_j}
\]

(5)

in which, \(G_j\) represents the difference coefficient of 17 dioxins from MIE, KE, and DRE pathways. \(W_j\) represents the weight of 17 dioxins from MIE, KE, and DRE pathways.

The estimated comprehensive neurotoxicity risk of dioxins in the AOP can be calculated by the following equation:

\[
C_i = r_i \sum_j W_j Y_{ij}
\]

(6)

in which, \(Y_{ij}\) is the normalized neurotoxicity risk data of 17 dioxins from MIE, KE, and DRE pathways. \(W_j\) represents the weight for the risks of dioxins from MIE, KE, and DRE pathways. \(r_i\) is the concentration ratio of 17 dioxins in human cells. \(\sum_j W_j Y_{ij}\) is neurotoxicity risk value for a single dioxin from MIE, KE, and DRE pathways. \(C_i\) is the comprehensive neurotoxicity risk of 17 dioxins from MIE, KE, and DRE pathways. The larger the \(C_i\) value, the higher the risk of neurotoxicity of dioxins in sensitive populations.

In order to verify the representativeness of the high comprehensive neurotoxicity risk of dioxins calculated by setting the weights of the entropy weighting method, the coefficient of variation and the extreme weighting methods (assigning the weight share of each pathway to 1 in turn) were used to reset the weights. The Eq. (6) was used to estimate the comprehensive risk values of the neurotoxicity AOP of 17 dioxins, respectively. As an objective weighting method, the coefficient of variation method uses the volatility of data to measure the weight. The equation is expressed as follows:

\[
CV_i = \frac{S_i}{\bar{X}_i}
\]

(7)

\[
W_i = \frac{CV_i}{CV_1 + CV_2 + CV_3}
\]

(8)

in which, \(S_i\) represents the standard deviation of the neurotoxicity risk normalized data of 17 dioxins from MIE, KE, and DRE pathways. \(\bar{X}_i\) represents the average of the neurotoxicity risk normalized data of 17 dioxins from MIE, KE, and DRE pathways. \(CV_i\) represents the coefficient of variation, and is represented by the ratio of the standard deviation of the data in the respective paths to the mean. The weight is ultimately determined by the ratio of the CV of each pathway to the total CV value of all pathways. The extreme weighting method is considered from the perspective of the extreme, focusing on the MIE (1:0:0), KE (0:1:0) and DRE impact (0:0:1), respectively, which maximizes the respective pathways influence.

## Page 5

2.2. Estimated dioxins composite neurotoxicity in sensitive populations from AOP—Full factorial experimental design method

After evaluations, dioxins with the highest neurotoxicity risk among 17 dioxins were selected as examples for investigating the composite neurotoxicity. A full factorial experiment allows researchers to study the effect of each factor on the response variable, as well as the effect of the interaction between factors on the response variable [34]. The full factorial experiment can estimate the size of the main effect value and the interaction effect value of each order, and then analyze the main effect of each factor and its antagonistic or synergistic effects to find the optimal level factor [34]. In this study, dioxins with the highest neurotoxicity risk were used as factors, and the presence or absence of each dioxin molecule was used as 2 levels.

2.3. Dietary regulation schemes for mitigating the neurotoxicity of dioxins in sensitive populations—Partial factorial experimental design method

Dietary regulation schemes have been used to simulate the risk mitigation of contaminants [14,26,68]. For example, Li et al. [26] designed supplementary diet plans to mitigate the spontaneous abortion risk of synthetic musk. The basis of constructing a proper dietary regulation scheme is finding the proper dietary combinations. Arrange and combine the selected dietary, then calculate the neurotoxicity (binding energy) of dioxins in humans under the supplementary food program. Thus, the dietary regulation schemes were constructed in this study to mitigate the neurotoxicity risk of dioxins. In the dioxin neurotoxicity pathway, the influence of DRE is the last step before abnormal gene expression, and its relationship with neurotoxicity is more direct than the MIE and KE. Based on this, the dioxin combination with the highest composite neurotoxicity risk was selected as an example for the design of the dietary regulation schemes to reduce the DRE impact. An attempt was made to reduce the risk of neurotoxicity of dioxins in sensitive populations before the endpoint. Studies showed that carvacrol (thyme), cordycepin (Cordyceps sinensis), tanshinone IIA (Salvia miltiorrhiza), chalcone (tomatoes), 7-ethoxy-4-methylcoumarin (pepper), baicalein (Scutellaria baicalensis), curcumin (turmeric), hordenine (wheat germ), resveratrol (grapes), quercetin (onions), trace elements boron (3-pyridylboric acid as an example) and trace elements selenium (selenomethionine as an example) has a certain alleviating effect on neurotoxicity [6,10,15,17,18,24,25,36,55,57,72,75]. By testing the mitigating effect of each dietary dioxin molecule on neurotoxicity, it was found that seven kinds of diet, including thyme, Cordyceps sinensis, Salvia miltiorrhiza, turmeric, wheat germ, onions and the trace element boron, can alleviate the neurotoxicity risk of dioxins. A 1/2 partial factor experimental design with seven factors (seven diets) and two levels was carried out to analyze the interaction between each diet and its impact on the risk of neurotoxicity (Table S1). The optimal dietary programs that reduce the composite neurotoxicity of dioxin were screened as recommended.

2.4. Analysis of mitigation mechanism for dioxin neurotoxicity risk in sensitive populations—Simulation trajectory analysis method

In this study, the optimal dietary combination scheme and no dietary addition scheme in Section 2.3 were selected to explore the mitigation mechanism of neurotoxicity risk in sensitive populations. The absolute value of binding energy between DRE and AhR/ARNT dimer protein during the DRE impact process was used to characterize the neurotoxicity risk, and the DRE impact simulation process was analyzed in the case of no dietary scheme and the optimal dietary scheme. In the analysis process, the built-in modules of Gromacs program (hbond, mindist and gyrate modules) were used to make statistics on the hydrogen bond, minimum distance and gyroradius between DRE and AhR/ARNT dimer protein in the simulation trajectory process [1,74,77]. The View Interaction module in Discovery Studio 2020 software was used to conduct statistics on non-bonding interactions at the end point of the simulation trajectory, and the difference analysis was conducted based on the conformation of the initial point and the end point of the simulation trajectory. The visualization of the initial conformation and the final conformation during the analysis was realized by the VMD program [16]. The electrostatic potential distribution of AhR/ARNT dimer protein was calculated by Multiwfn program [31]. The polarity of dioxins was calculated using the Gaussian program.

3. Results and discussions

3.1. Estimation of intracellular dioxin concentration ratio in sensitive populations—Molecular dynamics simulation

3.1.1. Stability assessment of phospholipid bilayer structure in human cells adsorbed with dioxins

In this study, the area per lipid (APL) was used to evaluate the stability of the phospholipid bilayer structure of the cell membrane. The results are shown in Fig. 1.

Part (a) in Fig. 1 shows the arrangement and conformation of phospholipid membrane molecules after the NPT stage. The region enclosed by the black dashed lines, with the water layers at both ends and the phospholipid bilayer sandwiched in the middle, constitutes the box space of the simulated system. For better observation, the phospholipid bilayer in the simulated system was extended by a membrane structural unit along the X-axis in both positive and negative directions. The membrane structure exhibited a corrugated distribution, and the hydrophobic end of the phospholipid molecules was found to be tilted to a certain extent. This finding is consistent with previously conducted simulations [45,62]. It can be seen from part (b) in Fig. 1 that the size of the APL of DPPC is close to stable, around 3000 ps, and the unit phospholipid interface area is close to 58 Å2. This indicates that the membrane structure has achieved dynamic stability during the pre-equilibrium period of the NPT stage, and the arrangement of DPPC phospholipid molecules can be utilized for subsequent adsorption simulations.

3.1.2. Estimation of proportions of 17 dioxins entering human cell

The DPPC phospholipid membrane structure reached a steady state at the end of the pre-equilibration stage. Subsequently, the positional constraints on the dioxin molecules were removed, and simulations of the adsorption of dioxin molecules onto the cell membrane structure were conducted. The absolute value of the adsorption energy between dioxins and phospholipid membranes was used to characterize the adsorption capacity of human cell membranes to dioxin and its impact on subsequent transmembrane processes. The estimation results are shown in Table 2.

It can be seen from Table 2 that the binding ability of dioxins and membrane structures shows an overall increasing trend as the number of chlorine atoms in the molecules increases. This phenomenon is consistent with the conclusion that halogen elements increase the lipophilicity of molecules [37]. Subsequently, the ratio of the adsorption energy of 17 dioxins to the membrane structure was rounded (referred to as banker's rounding) and used as the penetrating coefficient. The proportion of dioxins that finally enter the cell membrane can be obtained by multiplying the exposure ratio and the penetrating coefficient, which were further used as the estimated intracellular ratio of the 17 dioxin molecules. The proportion of dioxin molecules ultimately entering the cell membrane can be obtained by multiplying the exposure ratio by the penetration coefficient. The ratio is defined as the "Intracellular ratio" for the 17 dioxins.

3.2. Molecular Screening for high-risk dioxins in sensitive populations—AOP method

After dioxins encounter AhR protein in the cytoplasm, AhR specifically recognizes and binds dioxin. Then the AhR protein carries the

## Page 6

Table 2

Estimated proportions of 17 dioxins in human cell.

| Dioxins | Exposure ratio | Adsorption energy (kJ/mol) | Penetrating coefficient | Intracellular ratio |
|---------|----------------|---------------------------|-------------------------|---------------------|
| PCDFs   | 2,3,7,8-TeCDF   | 8                       | 95.771                 | 1                    |
|         | 1,2,3,7,8-PeCDF  | 7                       | 101.122                | 2                    |
|         | 2,3,4,7,8-PeCDF  | 8                       | 103.369                | 2                    |
|         | 1,2,3,4,7,8-HxCDF| 6                       | 92.647                 | 1                    |
|         | 1,2,3,6,7,8-HxCDF| 6                       | 90.373                 | 1                    |
|         | 2,3,4,6,7,8-HxCDF| 6                       | 84.114                 | 1                    |
|         | 1,2,3,7,8,9-HxCDF| 2                       | 96.318                 | 2                    |
|         | 1,2,3,4,6,7,8-HpCDF| 11                      | 122.377                | 2                    |
|         | 1,2,3,4,7,8,9-HpCDF| 1                       | 118.130                | 2                    |
|         | OCDF           | 5                       | 105.581                | 2                    |
| PCDDs   | 2,3,7,8-TeCND    | 2                       | 108.290                | 1                    |
|         | 1,2,3,7,8-PeCND  | 1                       | 64.250                 | 1                    |
|         | 1,2,3,4,7,8-HxCND| 1                       | 106.080                | 2                    |
|         | 1,2,3,6,7,8-HxCND| 1                       | 137.888                | 2                    |
|         | 1,2,3,7,8,9-HxCND| 1                       | 145.206                | 2                    |
|         | 1,2,3,4,6,7,8-HpCND| 6                       | 116.858                | 2                    |
|         | OCDD           | 14                      | 140.543                | 2                    |

Note: The adsorption energy here is an absolute value.

dioxins into the nucleus and binds to the ARNT protein in the nucleus to form the AhR/ARNT dimer protein. Dimeric proteins carry dioxins that bind to different DREs on DNA, leading to abnormal expression of downstream genes, thereby producing various toxicities [7]. It can be seen that the binding of dioxin to AhR protein and AhR/ARNT dimer protein is a common event in the toxic mechanism of dioxin, and different types of DRE are responsible for the other toxic effects of dioxin. Therefore, this study further refines the neurotoxicity risk assessment framework based on AOP by considering the impact of DRE in addition to the initiating and key events.

3.2.1. Expression of molecular initiating event in human neurotoxicity AOP

As the protein in the MIE, the AhR protein first contacts and binds to the dioxin molecules. The molecular docking method was used in this study to identify the action site of dioxin. Eight potential active pocket sites of the AhR protein were searched, 17 dioxins were docked with the active sites in sequence, and the LibDock_Score of each molecule interacting with different sites was calculated (Figure S1) by the Discovery Studio 2020 software.

As can be seen from Figure S1, the shaded parts appear at sites 3 and 8, indicating that 17 dioxins cannot recognize and bind to the corresponding active sites. Most LibDock_Score values of dioxin complexes are distributed around 80 at site 1. Dioxin complexes at site 1 have higher LibDock_Score than those at sites 2, 4, 5, 6 and 7, indicating that site 1 is the potential binding site of the dioxin molecule to the AhR protein [24]. Seventeen dioxins were sequentially docked into site 1 as the initial conformation for molecular dynamics simulations, and the absolute value of the binding energy of the dioxins to the AhR protein was used as the neurotoxicity risk value in the MIE.

3.2.2. Expression of key event in human neurotoxicity AOP

In the KE pathway, the AhR protein carries dioxins into the nucleus, forming the dioxin-AhR/ARNT dimer protein complex. In this process, the receptor is AhR/ARNT dimer protein and the ligand is dioxin molecule. Since AhR protein carries dioxins into the nucleus, the docking site of the ligand molecule dioxins is site 1 of the AhR protein in the MIE. The docking conformation of 17 dioxins with AhR/ARNT dimer protein was used as the initial conformation to simulate the molecular dynamics. The absolute value of binding energy of dioxins to AhR/ARNT dimer protein was used as the risk value of neurotoxicity in KE.

3.2.3. Expression of DRE impact in human neurotoxicity AOP

In DRE impact, the complex composed of dioxins and AhR/ARNT dimer protein is close to the DNA in the nucleus. When the DRE sequence associated with neurotoxicity is recognized, the complex binds to it and activates the expression of downstream genes, thus producing subsequent neurotoxicity. During this process, the docking position for 17 dioxins to AhR protein was set as site 1 in MIE. The docking structure of the DRE sequence (5'-GCCCACGCAGG-3') and AhR/ARNT dimer protein was confirmed by the HDOCK server. Dioxins, AhR/ARNT dimer protein and DRE were used as initial conformations for molecular dynamics simulation. The absolute binding energy value between DRE and AhR/ARNT dimer protein was used as the neurotoxicity risk in DRE impact.

## Page 7

Table 3
Weights calculation of human neurotoxicity AOP in MIE, KE and DRE impact.

| Dioxins | MIE | KE | DRE impact |
|--------|-----|----|------------|
|        | Binding energy (kJ/mol) | Normalization | Binding energy (kJ/mol) | Normalization | Binding energy (kJ/mol) | Normalization |
| PCDFs  | 124.825 | 0.54903 | 118.525 | 0.54268 | 1912.322 | 0.38001 |
|        | 122.718 | 0.52172 | 131.704 | 0.72679 | 2100.778 | 0.58619 |
|        | 133.147 | 0.65687 | 110.778 | 0.43445 | 1953.485 | 0.42505 |
|        | 82.456 | 0.00001 | 101.081 | 0.29899 | 1803.799 | 0.26128 |
|        | 107.360 | 0.32271 | 125.963 | 0.64659 | 1912.188 | 0.37987 |
|        | 125.155 | 0.55330 | 79.679 | 0.00001 | 1564.971 | 0.00001 |
|        | 134.414 | 0.67328 | 120.027 | 0.56366 | 2479.024 | 1.00000 |
|        | 159.627 | 1.00000 | 105.440 | 0.35988 | 2246.714 | 0.74585 |
|        | 119.135 | 0.47530 | 148.306 | 0.95872 | 2167.859 | 0.65958 |
|        | 155.821 | 0.95068 | 150.280 | 0.98630 | 2085.695 | 0.56969 |
|        | 109.714 | 0.35322 | 110.608 | 0.43208 | 1991.049 | 0.46614 |
|        | 100.565 | 0.23466 | 98.656 | 0.26511 | 2002.716 | 0.47891 |
|        | 106.666 | 0.31372 | 136.762 | 0.79745 | 1989.863 | 0.46484 |
|        | 109.564 | 0.35127 | 117.826 | 0.53291 | 1707.900 | 0.15637 |
|        | 139.565 | 0.74003 | 151.261 | 1.00000 | 2388.819 | 0.90131 |
|        | 148.546 | 0.85641 | 121.279 | 0.58115 | 2158.130 | 0.64893 |
|        | 144.898 | 0.80914 | 136.141 | 0.78877 | 1862.086 | 0.32505 |
|        | 0.336 | 0.314 | 0.350 | 0.350 | 0.350 | 0.350 |

Note: The binding energy here is an absolute value; Weight \((W_e)\) is entropy weight method.

3.2.4. Weight setting in human neurotoxicity AOP—Entropy weight method

In this paper, the neurotoxicity risk of 17 dioxins from MIE, KE and DRE pathways were used as the initial data for the calculation of weights, and the results are shown in Table 3. According to Table 3, the absolute values of the binding energies of the 17 dioxins are between 82.456 and 159.627 kJ/mol in the MIE pathway. The absolute values of the binding energies of the 17 dioxins are between 79.679 and 151.261 kJ/mol in the KE pathway. The absolute values of the binding energies of the 17 dioxins are distributed between 1564.971 and 2479.024 kJ/mol in the DRE impact pathway. Based on the binding energies and Eq. 5, the weight ratio of the MIE, KE and DRE impact calculated by the entropy weight method is 0.336:0.314:0.350.

3.2.5. Comprehensive neurotoxicity risk of dioxins from the AOP pathways

The risk values shown in Table 4 are the neurotoxicity of dioxins from all the AOP pathways without units. Based on the \(W_e\) and Eq. 6, the single dioxin neurotoxicity risk, which represents the risk of one dioxin from MIE, KE and DRE pathways, can be calculated. The comprehensive neurotoxicity risks of 17 dioxins were calculated by multiplying the single molecule risk by the corresponding intracellular ratio (Table 2). According to Table 4, the comprehensive neurotoxicity risk in sensitive populations is greatly affected by the intracellular ratio, among which OCDD (17.728) and 1,2,3,7,8-PeCDD (0.330) have the highest and lowest risk, respectively. OCDD, 1,2,3,4,6,7,8-HpCDF, 1,2,3,7,8-PeCDF, 1,2,3,4,6,7,8-HpCDD, OCDF, and 2,3,4,7,8-PeCDF, which have the highest comprehensive neurotoxicity risks among the 17 dioxins, were selected for the composite neurotoxicity risk assessment.

The coefficient of variation and extreme weighting methods were used respectively (assigning the weight proportion of each pathway to 1 in turn) to verify the representativeness of six dioxins with high comprehensive risk of neurotoxicity (Fig. 2). The weight ratio for the MIE, KE and DRE pathways calculated by coefficient of variation method is 0.335:0.320:0.345. For the extreme weighting method, three combinations (i.e., \(W_1\), \(W_2\) and \(W_3\)) of weights from the MIE, KE and DRE pathways were considered (details of the combinations were provided in Fig. 2).

As shown in Fig. 2, the ranking of comprehensive risk values obtained by coefficient of variation method was consistent with that obtained by entropy weight method, except for 2,3,4,6,7,8-HxCDF and 1,2,3,4,7,8-HxCDF. The rank for the comprehensive neurotoxicity risks of the 17 dioxins calculated by the coefficient of variation and extreme weighting methods were almost the same. Although there are slight differences for the ranking of comprehensive risk value compared extreme weighting method with entropy weight and extreme weighting methods, the six dioxins with the highest comprehensive risk values are still OCDD, 1,2,3,4,6,7,8-HpCDF, 1,2,3,7,8-PeCDF, 1,2,3,4,6,7,8-HpCDD, OCDF and 2,3,4,7,8-PeCDF. The result indicates that the six dioxins with high neurotoxicity risk potential screened by the entropy weight method are reasonable.

## Page 8

Fig. 2. Comprehensive neurotoxicity risk of dioxins in sensitive populations calculated by coefficient of variation and extreme weighting methods. (The radial bar chart represents the comprehensive neurotoxicity risk of sensitive populations obtained after calculating the weight by the coefficient of variation method; \(W_1\) (1:0:0) represents the weightings for MIE, KE and DRE are 1, 0 and 0, respectively; \(W_2\) (0:1:0) represents the weightings for MIE, KE and DRE are 0, 1 and 0, respectively; \(W_3\) (0:0:1) represents the weightings for MIE, KE and DRE are 0, 0 and 1, respectively).

3.3. Composite neurotoxicity risk assessment in high-risk dioxin exposure in sensitive populations—Full factorial design

3.3.1. Composite neurotoxicity risk assessment of the MIE, KE and DRE impact pathways

The composite neurotoxicity risk of the selected six dioxins was assessed. The full factorial experimental design was constructed to reveal the main effect value and the interaction effect value of the six dioxins. The absolute value of the binding energy between the dioxins and the AhR protein in the MIE was used as the response value. The absolute value of the binding energy between the dioxin molecule and the AhR/ARNT dimer protein in the KE was used as the response value. The absolute value of the binding energy between the AhR/ARNT dimer protein and the DRE fragment during the DRE impact process was used as the response value. Thus, six dioxins were used as the six factors, and the presence or absence of each dioxin was used as 2 levels. A total of 64 (2⁶) groups were designed (Table S2).

According to the intracellular ratios (Table 2) of the six dioxins, the numbers of dioxins for molecular dynamic simulation were confirmed as 3 (OCDD): 2 (1,2,3,4,6,7,8-HpCDF): 2 (2,3,4,7,8-PeCDF): 1 (1,2,3,7,8-PeCDF): 1 (1,2,3,4,6,7,8-HpCDD): 1 (OCDF). The binding energy of the receptor and the ligand from MIE, KE and DRE pathways was calculated and shown in Table S3. Group No. 1 was the control group that does not contain dioxins in the three pathways, so the proposed neurotoxicity risk value is 0. Pathway 1 represents the dioxin neurotoxicity risk in MIE. The group with the highest neurotoxicity risk in the MIE is Group No. 64, characterized by a binding energy of 799.033 kJ/mol. The group with the lowest neurotoxicity risk in the MIE is Group No. 9, characterized by a binding energy of 66.235 kJ/mol. The neurotoxicity in the highest risk combination increased by 1106.36% compared to the lowest risk combination. Pathway 2 represents the neurotoxicity risk of dioxin in KE. The combination with the highest neurotoxicity risk in KE is Group No. 64, which has a binding energy of 821.906 kJ/mol. The neurotoxicity in the highest risk combination increased by 2256.52% compared to the lowest risk combination. Pathway 3 represents the neurotoxicity risk of dioxin from DRE impact. The combination with the highest neurotoxicity risk in DRE impact pathway is Group No. 22, which has a binding energy of 2632.859 kJ/mol. The combination with the lowest neurotoxicity risk in DRE impact is Group No. 51, which has a binding energy of 370.846 kJ/mol. The neurotoxicity in the highest risk combination increased by 609.96% compared to the lowest risk combination. The neurotoxicity risk under each pathway is significantly different, indicating that the combinations of varying dioxins significantly impact the neurotoxicity risk.

The DOE (Design of Experiment) module in Minitab was used to analyze the neurotoxicity impact of dioxins. The absolute values of the binding energies under the three pathways were used as response values for the factorial analysis, and the main effect and interaction effect estimates of some dioxin factor fixed effect models were calculated (Table 5). The results of the suitability test for the fixed effects model are shown in Figure S2. The suitability test is used to confirm the accuracy of the model. The dispersion pattern of the model residuals can be used to verify whether the model is reasonable. The residual plot shows a scattered and irregular point distribution, indicating that the model is reasonable [67]. In the normal distribution diagram and histogram of the residuals, no abnormal trends in the residuals and samples deviate from the normal distribution. Results show that the distribution of residual points is scattered and irregular, which satisfies the homogeneity assumption of the model itself. The relationship between the residuals and the order of experiments shows that the residuals do not change due to the order of experiments, proving the model's independence assumption. The above evaluation shows that the constructed fixed effects model meets the requirements.

3.3.1.1. Estimation of main effect of MIE in neurotoxicity AOP. As shown in Table 5, in the MIE (Pathway 1), the contribution rate of the estimated

## Page 9

Table 5 Main effect and interaction effect estimates of composite neurotoxicity risk of six dioxins under MIE, KE and DRE pathways.

| Item | Estimated effect | Pathway 1 Contribution rate of estimated effect | Contribution rate | Estimated effect | Pathway 2 Contribution rate of estimated effect | Contribution rate | Estimated effect | Pathway 3 Contribution rate of estimated effect | Contribution rate |
|------|------------------|-----------------------------------------------|------------------|------------------|-----------------------------------------------|------------------|------------------|-------------------------------------------------|------------------|
| A    | 293.10           | 26.49%                                      | 69.57%          | 288.39          | 25.89%                                        | 70.17%          | 166.00          | 3.93%                                             | 22.86%          |
| B    | 128.20           | 11.58%                                      | 132.54          | 11.90           | -138.20                                        | -3.28%          | -               | -                                               | -               |
| C    | 142.37           | 12.87%                                      | 143.87          | 12.92           | 238.30                                           | 5.65%           | -               | -                                               | -               |
| D    | 57.63            | 5.21%                                      | 55.74           | 5.00            | 222.10                                           | 5.26%           | -               | -                                               | -               |
| E    | 66.71            | 6.03%                                      | 91.24           | 8.19            | 84.90                                            | 2.01%           | -               | -                                               | -               |
| F    | 81.83            | 7.39%                                      | 69.89           | 6.27            | -115.00                                          | -2.73%          | -               | -                                               | -               |
| A*B  | 11.87            | 1.07%                                      | 16.50%          | -16.70          | -12.34                                           | -98.50          | -2.33%                                          | 28.31%           |
| A*C  | -33.71           | -3.05%                                     | -32.20          | -2.89            | -204.60                                          | -4.85%          | -               | -                                               | -               |
| A*D  | -13.95           | -1.26%                                      | -5.29           | -0.48            | -101.50                                          | -2.41%          | -               | -                                               | -               |
| A*E  | -23.78           | -2.15%                                      | -4.25           | -0.38            | -55.70                                           | -1.32%          | -               | -                                               | -               |
| A*F  | -13.19           | -1.19%                                      | -1.97           | -0.18            | 7.40                                             | 0.17%           | -               | -                                               | -               |
| B*C  | -3.64            | -0.33%                                      | 10.45           | 0.94            | 116.60                                           | 2.76%           | -               | -                                               | -               |
| B*D  | -5.85            | -0.53%                                      | -3.13           | -0.28            | 159.90                                           | 3.79%           | -               | -                                               | -               |
| B*E  | 8.78             | 0.79%                                      | -1.84           | -0.17            | 1.10                                             | 0.03%           | -               | -                                               | -               |
| B*F  | -2.81            | -0.25%                                      | -4.04           | -0.36            | -143.60                                          | -3.40%          | -               | -                                               | -               |
| C*D  | 0.17             | 0.02%                                      | -17.43          | -1.56            | -55.60                                           | -1.32%          | -               | -                                               | -               |
| C*E  | -14.39           | -1.30%                                      | 19.27           | 1.73            | -24.80                                           | -0.59%          | -               | -                                               | -               |
| C*F  | 4.87             | 0.44%                                      | -5.13           | -0.46            | 40.60                                             | 0.96%           | -               | -                                               | -               |
| D*E  | -5.73            | -0.52%                                      | 1.82            | 0.16            | -107.90                                          | -2.56%          | -               | -                                               | -               |
| D*F  | 18.66            | 1.69%                                      | -11.69          | -1.05            | -38.70                                           | -0.92%          | -               | -                                               | -               |
| E * F  | 21.18            | 1.91%                                      | -2.26           | -0.20            | -38.00                                           | -0.90%          | -               | -                                               | -               |
| A*B*C| 4.50             | 0.41%                                      | 13.93%          | 5.72            | 17.49%                                           | -62.10          | -1.47%                                          | 48.83%           |
| A*B*D| 18.43            | 1.67%                                      | -5.58           | -0.50            | 58.50                                             | 1.39%           | -               | -                                               | -               |
| A*B*E| 5.60             | 0.51%                                      | -3.90           | -0.35            | 121.10                                           | 2.87%           | -               | -                                               | -               |
| A*B*F| -10.75           | -0.97%                                      | -4.21           | -0.38            | 206.90                                           | 4.90%           | -               | -                                               | -               |
| A*C*D| -4.06            | -0.37%                                      | -8.69           | -0.78            | 36.70                                             | 0.87%           | -               | -                                               | -               |
| A*C*E| 2.38             | 0.22%                                      | 16.61           | 1.49            | 98.70                                             | 2.34%           | -               | -                                               | -               |
| A*C*F| 4.19             | 0.38%                                      | 10.88           | 0.98            | -100.30                                          | -2.38%          | -               | -                                               | -               |
| A*D*E| -18.08           | -1.63%                                      | 0.94            | 0.08            | 76.90                                             | 1.82%           | -               | -                                               | -               |
| A*D*F| 1.58             | 0.14%                                      | -15.27          | -1.37            | -28.50                                           | -0.68%          | -               | -                                               | -               |
| A*E * F| 23.72            | 2.14%                                      | 14.35           | 1.29            | 44.50                                             | 1.05%           | -               | -                                               | -               |
| B*C*D| -1.38            | -0.12%                                      | 0.20            | 0.02            | 36.70                                             | 0.87%           | -               | -                                               | -               |
| B*C*E| -4.43            | -0.40%                                      | 14.08           | 1.26            | 33.50                                             | 0.79%           | -               | -                                               | -               |
| B*C*F| -14.42           | -1.30%                                      | -14.67          | -1.32            | 183.50                                           | 4.35%           | -               | -                                               | -               |
| B*D*E| -0.47            | -0.04%                                      | -5.90           | -0.53            | 179.70                                           | 4.26%           | -               | -                                               | -               |
| B*D*F| -9.33            | -0.84%                                      | 6.90            | 0.62            | 144.20                                           | 3.42%           | -               | -                                               | -               |
| B*E *

## Page 10

of A\*E\*F and A\*B\*D are 23.72 and 18.43, respectively, indicating significant synergistic interactions among A, E, and F and among A, B, and D. The estimated effect value of A\*D\*E is -18.08, indicating a significant antagonistic interaction among A, D, and E. It shows that the synergy of A\*E\*F and A\*B\*D can be weakened without affecting the A\*D\*E antagonism by reducing 1,2,3,4,6,7,8-HpCDF (B) and OCDF (F). This will alleviate the risk of neurotoxicity along the MIE to a certain extent.

3.3.1.3. Estimation of effect of KE in neurotoxicity AOP. In the KE (Pathway 2), the contribution rate of the estimated main effect value, second-order interaction effect value and estimated third-order interaction effect value is 70.17%, 12.34%, and 17.49%, respectively. The values reveal that the main effect significantly impacts the neurotoxicity risk. For the main effects, the P values of A (P = 0.000), B (P = 0.000), C (P = 0.000), D (P = 0.000), E (P = 0.000), and F (P = 0.000) are all less than 0.05, indicating that six dioxins have a significant impact on the neurotoxicity in KE. The estimated effect value of OCDD (A) is 288.39, which is higher than the other five factors, indicating that A has a significant positive correlation with neurotoxicity in the MIE. The neurotoxicity along the KE pathway can be effectively reduced by reducing or effectively controlling OCDD (A). The second-order interaction A\*C (p = 0.008) and the third-order interaction C\*D\*F (p = 0.008) significantly affect the neurotoxicity risk, and the estimated effect values are -32.20 and -32.02, respectively. The above results showed significant antagonistic interactions between A and C and among C, D and F. Neurotoxicity can be mitigated to a certain extent in the KE pathway without compromising the antagonism by reducing 1,2,3,4,6,7,8-HpCDF (B) and 1,2,3,4,6,7,8-HpCDD (E).

3.3.1.4. Estimation of effect of DRE impact in neurotoxicity AOP. In the DRE impact pathway (Pathway 3), the contribution rate of the estimated main effect, second-order and third-order interaction effect value is 22.86%, 28.31% and 48.83%, respectively. This shows that both main effects and multi-order interactions impact the neurotoxicity risk, and third-order interactions contribute the most. The P values for the main effects C (p = 0.031), D (p = 0.043), and the third-order interaction B\*E\*F (p = 0.032) are all less than 0.05, indicating that all the three effects are significant in the neurotoxicity value. The estimated effect values of C and D are 238.3 and 222.1, respectively, indicating that C and D have a significant positive correlation with neurotoxicity. The estimated effect value of B\*E\*F is 236.4, indicating a significant synergistic effect between B, E and F on neurotoxicity. The neurotoxicity risk along the DRE impact pathway can be reduced from the main effect level by reducing 2,3,4,7,8-PeCDF (C) and 1,2,3,7,8-PeCDF (D). The synergy of B\*E\*F can be weakened by reducing 1,2,3,4,6,7,8-HpCDF (B), 1,2,3,4,6,7,8-HpCDD (E) or OCDF (F) from the interaction level, thereby mitigating the neurotoxicity risk along the DRE impact pathway.

3.3.1.5. Estimation of relative contribution of MIE, KE and DRE impact in neurotoxicity AOP. Comparing the MIE, KE and DRE impact pathways from the perspective of contribution rate, it can be found that the main effect contribution rates of Pathway 1 and Pathway 2 are around 70%. It shows that the neurotoxicity of dioxin during the MIE and KE is mainly related to the amount of dioxin monomer molecules, and the overall interaction between molecules is relatively weak. The neurotoxicity caused by dioxins can be effectively controlled by reducing any dioxin molecules. The contribution rate of the third-order interaction in the DRE impact pathway is close to 50%, while the contribution rate of the main effect is only 22.86%. This suggests that neurotoxicity may not be mitigated by reducing specific dioxins when multiple dioxins coexist. Among the 20 third-order interaction terms in the DRE impact pathway, 15 interaction terms are positive, and their sum of the contribution rates is 40.60%. It is suggested that dioxins in these interaction terms synergize with neurotoxicity, potentially increasing its risk. Different dioxins in the DRE impact pathway exert a stronger composite effect on neurotoxicity risk compared to the MIE and KE pathways.

3.3.2. Estimation of composite neurotoxicity risk effects in high-risk dioxin exposure in sensitive populations

The composite neurotoxicity risk of six high-neurotoxicity dioxins on sensitive populations was evaluated in this study. The weight ratio of the three pathways calculated by the entropy weight method in Section 3.2 (MIE: KE: DRE impact is 0.336:0.314:0.350) was selected. The affected composite neurotoxicity risk values from MIE, KE and DRE impact in Section 3.3.1 were weighted and summed to obtain the overall composite neurotoxicity risk. Considering the relatively large binding energy values of AhR/ARNT and DRE used in the DRE impact pathway, the neurotoxicity risks of the three pathways were normalized before calculating the overall neurotoxicity risk (Table S4).

According to Table S4, except for the No. 1 (control group), group No. 64 has the highest composite neurotoxicity risk of dioxin, and group No. 35 has the lowest risk. When OCDD, 1,2,3,4,6,7,8-HpCDF, 2,3,4,7,8-PeCDF, 1,2,3,7,8-PeCDF, 1,2,3,4 (or 6,7,8-HpCDD and OCDF coexist), the composite neurotoxicity risk (0.92753) of dioxins in sensitive populations is the highest. When 1,2,3,4,6,7,8-HpCDF and OCDF coexist, they demonstrate the lowest composite neurotoxicity risk overall, with a corresponding value of 0.27139. The combination with the highest neurotoxicity risk is 241.77%. The ten groups (i.e., No. 16, No. 24, No. 32, No. 46, No. 52, No. 54, No. 56, No. 60, No. 62 and No. 64) with the highest composite neurotoxicity risk of dioxins and the ten groups (i.e., No. 3, No. 5, No. 9, No. 17, No. 25, No. 33, No. 35, No. 41, No. 43 and No. 51) with the lowest composite neurotoxicity risk of dioxins were selected as examples for further analysis.

The neurotoxicity risk for the above 20 combinations from MIE, KE and DRE impact pathways (refers to Table S3) were also analyzed, respectively. It was found that the ten combinations with the highest composite neurotoxicity risk were all ranked in the top 32 in the MIE and KE pathways, and belonged to combinations with high composite neurotoxicity risk. In the DRE impact pathway, except for groups No. 56 and No. 62 (which are located at the 50th and 45th positions, respectively), the other eight groups (i.e., No. 64, No. 32, No. 16, No. 60, No. 46, No. 24, No. 52 and No. 54) were all ranked in the top 32, basically belonging to a combination with a higher composite neurotoxicity risk. The ten combinations with the lowest risk of dioxin composite neurotoxicity were all ranked at the bottom 32 in the MIE and KE pathways, and they were all belong to a low composite neurotoxicity risk. In the DRE impact pathway, except for the No. 3 group and No. 25 group (which are located at 20th and 24th, respectively), and the other eight groups (i.e., No. 5, No. 9, No. 17, No. 33, No. 35, No. 41, No. 43 and No. 51

## Page 11

Table 6 Composite neurotoxicity risk mitigation effects of 12 diets on DRE impact pathway.

| Diet          | Binding Energy (kJ/mol) | Change rate | Rank |
|---------------|------------------------|-------------|------|
| Thyme         | 2087.723              | -           | -    |
| Cordyceps sinensis | 2046.823 | -1.96%     | 6    |
| Salvia miltiorrhiza | 1918.982 | -8.08%     | 2    |
| Tomatoes      | 1983.906            | -4.97%     | 4    |
| Pepper        | 2501.476            | 19.82%     | 10   |
| Scutellaria baicalensis | 2192.504 | 6.38%      | 9    |
| Turmeric       | 1826.580            | 5.02%      | 8    |
| Wheat germ     | 1965.077            | -12.51%    | 1    |
| Grapes         | 2542.001            | -5.87%     | 3    |
| Onions         | 2017.803            | 21.76%     | 11   |
| Trace element boron | 2054.964 | -3.35%     | 5    |
| Trace element selenium | 2584.224 | -1.57%     | 7    |

former contains two 1,2,3,4,6,7,8-HpCDF, one 1,2,3,7,8-PeCDF, and one OCDF, the latter containing two 1,2,3,4,6,7,8-HpCDF, one 1,2,3,4,6,7,8-HpCDD and one OCDF. Groups No. 9, No. 17 and No. 33 all contain one dioxin molecule, corresponding to one 1,2,3,7,8-PeCDF and one 1,2,3,4,6,7,8-HpCDD and one OCDF, respectively. It can be inferred that the composite neurotoxicity of dioxin in sensitive populations is positively correlated with the number of dioxin molecules. The more dioxins there are, the higher the risk of composite neurotoxicity.

3.4. Dietary mitigation measures for composite neurotoxicity risks in sensitive populations exposed to dioxin

3.4.1. Screening of dietary regulation schemes for mitigating the composite neurotoxicity risk of dioxins

Dietary regulation, a form of dietary therapy, can assist or directly have a therapeutic effect on the human body [12,52]. Studies have shown that carvacrol (thyme), cordycepin (Cordyceps sinensis), tan-shinone IIA (Salvia miltiorrhiza), chalcone (tomatoes), 7-ethoxy-4-methylcoumarin (pepper), baicalein (Scutellaria baicalensis), curcumin (turmeric), hordenine (wheat germ), resveratrol (grapes), quercetin (onions), trace elements boron (3-pyridylboric acid as an example) and trace elements selenium (selenomethionine for example) have certain mitigating effects on neurotoxicity. Given that 1) DRE impact is more directional to toxicity risk categories than MIE and KE pathways; 2) Dioxins pose a higher composite neurotoxicity risk through the DRE impact pathway compared to the MIE and KE pathways. The combination with the highest overall composite neurotoxicity in Section 3.3.2 (Group No. 64) was selected. Each diet was initially tested for its mitigating effect on the composite neurotoxicity risk of dioxins against the DRE impact pathway (Table 6). The above 12 dietary were sequentially added as external conditions to the kinetic simulation system corresponding to Group No. 64. The composite neurotoxicity of dioxin was characterized by the absolute value of the binding energy between AhR/ARNT dimer protein and DRE.

As shown in Table 6, seven of 12 diets are have varying degrees of mitigating composite neurotoxicity risk of dioxin in the DRE impact pathway. The ranking results of the mitigation effect from high to low are turmeric, Cordyceps sinensis, wheat germ, Salvia miltiorrhiza, onions, thyme, and the trace element boron, with a relief range of 1.57%–12.51%. The remaining five kinds of dietary (i.e., turmeric, pepper, tomatoes, grapes, and the trace element selenium) cannot alleviate the composite neurotoxicity risk of dioxin in the DRE impact pathway.

3.4.2. Evaluation of the effect of dietary schemes to mitigate the composite neurotoxicity risk

In this paper, the above seven types of diets with risk mitigation effects were selected as seven factors, and adding (without adding) a

Table 7 Neurotoxicity risk in DRE impact pathways under different combinations of 7 diets.

| No. | A | B | C | D | E | F | G | Binding energy (kJ/mol) |
|-----|----|----|----|----|----|----|----|------------------------|
| 1   | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2054.964 |
| 2   | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2046.823 |
| 3   | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1918.982 |
| 4   | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1680.364 |
| 5   | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1933.576 |
| 6   | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 2035.910 |
| 7   | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 2258.334 |
| 8   | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1855.883 |
| 9   | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1826.580 |
| 10  | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 2202.840 |
| 11  | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 2312.011 |
| 12  | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 2127.719 |
| 13  | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 2297.409 |
| 14  | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 2629.986 |
| 15  | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 2051.516 |
| 16  | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1471.469 |
| 17  | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1965.077 |
| 18  | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1846.019 |
| 19  | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1718.098 |
| 20  | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1964.851 |
| 21  | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 2048.431 |
| 22  | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1672.628 |
| 23  | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1652.270 |
| 24  | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 2260.254 |
| 25  | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 2429.112 |
| 26  | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 2406.200 |
| 27  | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 1818.883 |
| 28  | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 2116.619 |
| 

## Page 12

Dietary diet was used as two levels for a 1/2 partial factorial design. The absolute value of the binding energy between AhR/ARNT dimer and DRE was used as the response value to characterize the composite neurotoxicity risk of dioxin (the higher the absolute value of the binding energy, the greater the risk). Dietary schemes for the composite neurotoxicity risk of dioxin in the DRE impact pathway were provided in Table 7.

From Table 7, it can be observed that the absolute value of the binding energy in the control group is 2087.723 kJ/mol, corresponding to the scenario where no dietary scheme is implemented. Among the 64 dietary schemes, 34 have been found to effectively mitigate the composite neurotoxicity risk of dioxin in the DRE impact pathway, with absolute binding energy values ranging between 1471.469 and 2060.488 kJ/mol. Group No. 16 (1471.469 kJ/mol) exhibits the minimum value, indicating that the inclusion of thyme (A), Cordyceps sinensis (B), Salvia miltiorrhiza (C), turmeric (D), and trace element boron (G) has the most significant effect on mitigating composite neurotoxicity risk, with a reduction of 29.52%. Thus, Group No. 16 was selected as the optimum dietary scheme in this study to mitigate the composite neurotoxicity risk of dioxin.

The remaining 30 dietary schemes did not demonstrate any reduction in composite neurotoxicity risk. This suggests a potential strong interaction among the seven dietary components. Consequently, factor analysis was performed on the 64 dietary schemes to calculate the estimated values of main effects and interaction effects (Table 8).

As shown in Table 8, the contribution rate of the main effect is 32.58%, and the contribution rate of the second-order interaction effect is 67.42%. This shows that the interaction between factors in the dietary schemes has more significant impacts on the composite neurotoxicity risk. This is consistent with the reasons mentioned above why 30 groups of dietary schemes cannot alleviate the composite neurotoxicity risk. Among the main effects, the negative effect values of factors A, B, C, E and G indicate that when consuming five diets of thyme, Cordyceps sinensis, Salvia miltiorrhiza, wheat germ, and trace element boron promote the alleviation of composite neurotoxicity. The positive effect values for factors D and F indicate that turmeric and onions inhibit the alleviation of composite neurotoxicity when consumed in different dietary combinations. F is the significant effect (p = 0.041), indicating that the appearance of onions should be avoided when matching meals to prevent the weakening of the dietary scheme from mitigating the composite neurotoxicity risk. Nineteen out of 32 groups containing F have no alleviating effect on the risk of composite neurotoxicity. Eleven out of 32 groups without F have no alleviating effect on the risk of composite neurotoxicity. Compared with the F-factor-containing dietary schemes, the number of schemes that cannot alleviate the risk nearly reduces by half, reflecting the inhibitory effect of the F-factor on the risk of composite neurotoxicity. Among the second-order interactions, the effect sizes of eight interactions (A\*D, A\*E, A\*F, B\*C, B\*F, C\*D, C\*G, and E\*F) are positive, indicating that the occurrence of the corresponding eight dietary combinations should be avoided during meal preparation. Thirteen interactions (A\*B, A\*C, A\*G, B\*D, B\*E, B\*G, C\*E, C\*F, D\*E, D\*F, D\*G, E\*G and F\*G) exhibit negative values, indicating that these dietary combinations can enhance the mitigating effect on the risk of composite neurotoxicity. Among them, the interaction (B\*D) exhibits a significant effect (p = 0.023), indicating that the combination of Cordyceps sinensis and turmeric should be included in dietary preparation to ensure that the combination can effectively alleviate the risk of composite neurotoxicity. For example, the best dietary scheme (i.e., group No. 16) includes B\*D but without F factor, which is consistent with the above inference.

3.4.3. Mechanism analysis for composite neurotoxicity risks in sensitive populations exposed to dioxin by dietary mitigation measures

The best dietary scheme No. 16 (thyme, Cordyceps sinensis, Salvia miltiorrhiza, turmeric and trace element boron) and the control group (no dietary combination) in the DRE impact pathway were selected in this section to analyze the mitigation mechanisms by dietary regulation programs. According to Section 3.4.2, the mitigation degree of dioxin composite neurotoxicity is reflected by the binding energy value between AhR/ARNT dimer protein and DRE. The lower the absolute value of the binding energy, the smaller the corresponding composite neurotoxicity risk. Therefore, it is necessary to analyze the effect of dietary combination on the binding of AhR/ARNT dimer protein and DRE.

The hbond, mindist, and gyrate tools in the Gromacs program were used to calculate the number of hydrogen bonds between the AhR/ARNT dimer protein and the DRE during the simulation process, the minimum distance and the radius of gyration of the AhR/ARNT dimer protein for dynamic analysis (Fig. 3).

As shown in Fig. 3, part (a) of Fig. 3 performs hydrogen bond statistics for the entire simulation process. A frame structure was extracted every two ps during the statistical process for the statistics of hydrogen bonds between the AhR/ARNT dimer protein and DRE to prevent incorrect estimation of hydrogen bond lifetimes caused by excessive sampling time intervals. When no dietary schemes were added, the number of hydrogen bonds between the AhR/ARNT dimer protein and DRE ranged from 6 to 17, with an average of 12. When added the optimal dietary scheme, the number of hydrogen bonds between the AhR/ARNT dimer protein and DRE was distributed between 5 and 17, with an average number of 11 hydrogen bonds. The hydrogen bond lifetime for adopting and no adopting the optimal dietary scheme is 7.64 ps and 8.46 ps, respectively. Results show that after adopting the optimal dietary scheme, the role of hydrogen bonds between AhR/ARNT dimer protein and DRE is weakened. The binding effect between the two is weakened, thus alleviating the composite neurotoxicity risks. In part (b) of Fig. 3, sampling is conducted with frames collected every ten ps, from the initial simulation time at 0 ps to 1000 ps. The minimum distance between the AhR/ARNT dimer protein and DRE is calculated for each frame structure. Results showed that in the first 500 ps, the minimum distance between the dimer protein and the DRE was basically at the

## Page 13

same level when adopting the optimal dietary scheme and not adopting dietary schemes. After 500 ps, the minimum distance between the AhR/ARNT dimer protein and DRE using the optimal dietary scheme was larger than that without using the dietary scheme. During the process from 500 to 1000 ps with the optimal dietary scheme, the average minimum distance between the AhR/ARNT dimer protein and DRE. (a) is the statistics of the number of hydrogen bonds between AhR/ARNT dimer protein and DRE; (b) is the statistics of the minimum distance between AhR/ARNT dimer protein and DRE; (c) is the statistics of AhR/ARNT dimer Protein radius of gyration statistics).

same level when adopting the optimal dietary scheme and not adopting dietary schemes. After 500 ps, the minimum distance between the AhR/ARNT dimer protein and DRE using the optimal dietary scheme was larger than that without using the dietary scheme. During the process from 500 to 1000 ps with the optimal dietary scheme, the average minimum distance between the AhR/ARNT dimer protein and DRE. (a) is the statistics of the number of hydrogen bonds between AhR/ARNT dimer protein and DRE; (b) is the statistics of the minimum distance between AhR/ARNT dimer protein and DRE; (c) is the statistics of AhR/ARNT dimer Protein radius of gyration statistics).

minimum distance between the AhR/ARNT dimer protein and the DRE was 0.173 nm. The average minimum distance between the AhR/ARNT dimer protein and the DRE was 0.169 nm when no dietary scheme was added. It can be seen that under the influence of the optimal dietary scheme, the interaction distance between DRE and AhR/ARNT dimer

## Page 14

protein is slightly increased, weakening the binding between the two and further reducing the composite neurotoxicity risk. In the radius of gyration statistics in part (c) of Fig. 3, samples were taken every 10 ps (from 0 to 1000 ps). The radius of gyration of the AhR/ARNT dimer protein in each frame structure was counted to simulate the structural changes in the AhR/ARNT dimer protein. The protein's radius of gyration is inversely related to the tightness of its structure, with larger values indicating looser protein structures [29,71]. The radius of gyration of the AhR/ARNT dimer protein was larger in the simulation with the optimal dietary scheme (3.04 nm) than in the simulation without the dietary scheme (2.98 nm). It can be seen that when the optimal dietary scheme is adopted, the structure of the AhR/ARNT dimer protein is relatively loose. This may cause DRE to be unable to interact with the amino acids in the AhR/ARNT dimer protein within an effective distance, thereby reducing the binding effect between the dimer protein and DRE and mitigating the composite neurotoxicity risk.

The VMD, Multiwfn program and Discovery Studio 2020 software were then used to observe the impact of adding or without adding the dietary scheme on the conformational characteristics of AhR/ARNT dimer protein, and the impact of the non-bonding interaction between AhR/ARNT dimer and DRE. The electrostatic potential distribution characteristics of the AhR/ARNT dimer protein itself were calculated [64].

Fig. 4 part (a) compares the effects of including or excluding the dietary scheme on the structure of the AhR/ARNT dimer protein. The green structure represents the initial structure of the AhR/ARNT dimer protein built before the simulation started. The red transparent structure is the AhR/ARNT dimer protein structure at the end of the simulation without adopting the dietary scheme. The purple transparent structure is the AhR/ARNT dimer protein structure at the end of the simulation using the optimal dietary scheme. Compared with the initial conformation, the structure distribution of the dimeric protein without dietary schemes did not change significantly, and only the β-turn structure appeared at the distal end of the DRE site. The structural distribution of dimeric proteins using the optimal dietary scheme had a relatively slightly looser trend, which is consistent with the phenomenon inferred when calculating the radius of gyration (Rg). An α-helical structure appears at the distal end of the DRE site, and an unwinding trend occurs in the middle of the α-helical long chain structure at the proximal end of the DRE site, slightly bending the long chain tail. It is speculated that the unwinding trend at the near point may be one of the reasons for the weakening of the interaction between AhR/ARNT dimer protein and DRE. The weakening of hydrogen bonding interactions, as reported by the h-bond module, may also be attributed to this factor.

To further verify the above phenomenon, we analyzed and counted the non-hydrogen bond interactions between the receptor (AhR/ARNT dimer protein) and the ligand (DRE) at the end of the simulation using Discovery Studio 2020 software. The results are shown in part (b) of Fig. 4. When no dietary schemes are adopted, 16 non-bonded forces were generated between DRE and 8 amino acid residues (i.e., Arginine: ARG, Alanine: ALA, Leucine: LEU, and Lysine: LYS) in the AhR/ARNT dimer protein. The 16 non-bonded forces include ARG: 148 (2 forces) and LEU: 208 (1 force) in the AhR protein, and LYS: 19 (1 force), ALA: 23 (1 force), ARG: 24 (4 forces), ARG: 33 (4 forces), ARG: 34 (1 force) and ARG: 35 (2 forces) in the ARNT protein. After adopting the optimal dietary scheme, 15 non-bonding forces were generated between DRE and seven amino acid residues (i.e., ARG, ALA, and LEU) in the AhR/ARNT dimer protein. The 15 non-bonding forces include ARG: 148 (4 forces), ARG: 206 (1 force) and LEU: 208 (1 force) in AhR protein; and ALA: 23 (1 acting force), ARG: 24 (2 acting forces), ARG: 33 (3 acting forces) and ARG: 34 (3 acting forces) in the ARNT protein. The α-helical long chain structure belongs to the ARNT protein. Due to the unwinding tendency of the long chain structure, the interaction between DRE and α-helical long chain is weakened. The number of forces was reduced from 13 (with no dietary schemes) to 9 (with the optimal dietary scheme). After calculation, the average distance of the 16 forces without the dietary scheme was 3.52 Å, and the average distance of the 15 forces with the optimal dietary scheme was 3.59 Å. Therefore, the composite neurotoxicity mitigating effect of the optimal dietary schemes is also reflected in the number and distance of the force.

Finally, this article analyzes the structural characteristics of the dimer protein itself by conducting statistics on the electrostatic potential distribution and polarity of the AhR/ARNT dimer protein.

Part (c) of Fig. 4 shows the van der Waals surface electrostatic potential distribution of the initial structure of the AhR/ARNT dimer protein [30]. The red in Part (c) indicates that the electrostatic potential in the corresponding area is positive, and the blue shows that the electrostatic potential in the corresponding area is negative. The maximum van der Waals surface electrostatic potential of the dimeric protein is 11.40 eV, and the minimum value is -24.49 eV. The red area is

## Page 15

distributed on the right side of the figure, and the blue area is concentrated on the left side. The red and blue regions are distributed almost on the entire van der Waals surface. It is speculated that the AhR/ARNT dimer protein has higher polarity. Therefore, the polarity of dimeric proteins was analyzed with the help of the Multiwfn program [27]. The non-polar surface area of the AhR/ARNT dimer protein is 2081.83 Å2, the polar surface area is 34233.88 Å2, and the polar surface area accounts for as high as 94.27%, indicating that the dimer protein is highly polar [53]. It is speculated that the stronger the polarity of nutritional molecules in dietary components, the easier it is to produce electrostatic interactions with the AhR/ARNT dimer protein. In the preliminary screening of diets in Section 3.4.1, seven diets can effectively alleviate the composite neurotoxicity risk during the DRE impact process. The seven dietary components include carvacrol (thyme), cordycepin (Cordyceps sinensis), tanshinone (Salvia miltiorrhiza), curcumin (turmeric), hordenine (wheat germ), quercetin (onions) and 3-pyridine boric acid (trace elements Boron). Turmeric and Cordyceps sinensis show better neurotoxicity mitigating effects in the ranking. To verify the influence of the polarity of dietary components, the Gaussian program was used to optimize the structure of seven dietary nutrient molecules at B3LYP/6-31 G* * basis set, and the single point energy was calculated using the B3LYP/def2TZVP basis set [20,61]. The polar surface area ratios of seven dietary nutrient molecules were obtained with the help of the Multiwfn program. The polar surface area ratios of dietary nutrient molecules were 31.22% (thyme), 56.59% (Cordyceps sinensis), 32.23% (Salvia miltiorrhiza), and 56.58% (turmeric), 30.14% (wheat germ), 48.24% (onions) and 46.01% (trace element boron). Among them, the nutritional molecules corresponding to turmeric and Cordyceps sinensis have the highest polarity. This may be why the turmeric and Cordyceps sinensis are prone to electrostatic interactions with the AhR/ARNT dimer protein, affecting the protein conformation to a certain extent and indirectly mitigating the risk of dioxin composite neurotoxicity during the DRE impact process.

4. Conclusion

The membrane adsorption kinetic simulation was used in this study to estimate the proportion of dioxin exposure in human cells of sensitive populations. Combining the influence of DRE with MIE and KE, the neurotoxicity AOP of dioxin exposure in sensitive populations was constructed. The neurotoxicity risk of 17 dioxins and the composite neurotoxicity risk of high-risk dioxins were successfully calculated based on the intracellular ratio of human bodies. Effective dietary schemes were proposed for the dioxin combinations with the highest neurotoxicity risk. In addition, the conformation during kinetic simulations was used to analyze the mitigating effect of the optimal dietary scheme on the risk of composite neurotoxicity. This study provided a valuable evaluation of the composite toxic effects of pollutants and the interpretation of the toxic effect mitigation mechanisms.

Environmental Implications

Dioxins are a class of highly toxic environmental pollutants. The neurotoxicity risk of dioxins on sensitive populations who live around the waste incineration power cannot be ignored. An adverse outcome pathway was constructed in this study, and the neurotoxicity risk of dioxins was analyzed and ranked by in-silico methods. Dietary schemes for reducing the neurotoxicity risk of sensitive populations were first generated, and an optimum dietary scheme was found to mitigate the neurotoxicity risk effectively. This study provided theoretical support for investigating toxicity risk and health regulation of environmental pollutant emissions.

CRediT authorship contribution statement

Qing Li: Writing - original draft, Software, Methodology, Formal analysis, Data curation, Conceptualization. Yunxiang Li: Writing - original draft, Software, Methodology, Formal analysis, Data curation. Qikun Pu: Writing - original draft, Software, Methodology, Formal analysis, Data curation. Hao Yang: Writing - original draft, Software, Data curation. Meijin Du: Writing - original draft, Methodology, Formal analysis. Xinao Li: Writing - review & editing, Methodology, Formal analysis. Yu Li: Writing - review & editing, Project administration, Funding acquisition, Conceptualization. Xixi Li: Writing - review & editing, Supervision, Project administration.

Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data Availability

Data will be made available on request.

Acknowledgement

Thanks to Prof. Wenjin Zhao from Jilin University for providing the Discovery Studio 2020 software.

Appendix A. Supporting information

Supplementary data associated with this article can be found in the online version at doi:10.1016/j.jhazmat.2024.134066.

References

[1] Ai, Y., Zhao, C., Sun, L., Wang, X., Liang, L., 2020. Coagulation mechanisms of humic acid in metal ions solution under different pH conditions: A molecular dynamics simulation. Sci Total Environ 702, 135072. https://doi.org/10.1016/j.scitotenv.2019.02.395.
[2] Alluli, A., James, W.R.S., Eidelman, D.H., Baglole, C.J., 2023. Dynamic relationship between the aryl hydrocarbon receptor and long noncoding RNA balances cellular and toxicological responses. Biochem Pharmacol, 115745. https://doi.org/10.1016/j.bcp.2023.115745.
[3] Ames, J., Warner, M., Brambilla, P., Mocarelli, P., Satariano, W.A., Eskenazi, B., 2018. Neurocognitive and physical functioning in the Seveso women's health study. Environ Res 162, 55-62. https://doi.org/10.1016/j.envres.2017.12.005.
[4] Ankley, G.T., Bennett, R.S., Erickson, R.J., Hoff, D.J., Hornung, M.W., Johnson, R. D., Mount, D.R., Nichols, J.W., Russom, C.L., Schmieder, P.K., Serrrano, J.A., Tietge, J.E., Villeneuve, D.L., 2010. Adverse outcome pathways: a conceptual framework to support ecotoxicology research and risk assessment. Environ Toxicol Chem 29 (3), 730-741. https://doi.org/10.1002/etc.34.
[5] Bak, S.M., Iida, M., Hirano, M., Iwata, H., Kim, E.Y., 2013. Potencies of red seabream AHR1-and AHR2-mediated transactivation by dioxins: Implication of both AHRs in dioxin toxicity. Environ Sci Technol 47 (6), 2877-2885. https://doi.org/10.1021/es304423w.
[6] Bavarsad, K., Barreto, G.E., Hadjazadeh, M.A.R., Sahebkar, A., 2019. Protective effects of curcumin against ischemia-reperfusion injury in the nervous system. Mol Neurobiol 56, 1391-1404. https://doi.org/10.1007/s12035-018-1169-7.
[7] Becker, R.A., Patlewicz, G., Simon, T.W., Rowlands, J.C., Budinsky, R.A., 2015. The adverse outcome pathway for rodent liver tumor promotion by sustained activation of the aryl hydrocarbon receptor. Regul Toxicol Pharmacol 73 (1), 172-190. https://doi.org/10.1016/j.yrtph.2015.06.015.
[8] Chen, C., Zhou, X.H., Cheng, W., Peng, Y.F., Yu, Q.M., Tan, X.D., 2022. Identification of novel inhibitors of S-adenosyl-L-homocysteine hydrolase via structure-based virtual screening and molecular dynamics simulations. J Mol Model 28 (10), 336. https://doi.org/10.1007/s00894-022-05298-2.
[9] Chen, Y., Xie, H.Q., Sha, R., Xu, T., Zhang, S., Fu, H., Xia, Y., Liu, Y., Xu, L., Zhao, B., 2020. 2,3,7,8-Tetrachlorodibenzo-p-dioxin and up-regulation of neurofilament expression in neuronal cells: Evaluation of AhR and MAPK pathways. Environ Int 134, 105193. https://doi.org/10.1016/j.envint.2019.105193.
[10] Das, S.S., Jha, N.K., Jha, S.K., Verma, P.R.P., Ashraf, G.M., Singh, S.K., 2023. Neuroprotective role of quercetin against alpha-synuclein-associated hallmarks in Parkinson's disease. Curr Neuropharmacol 21, 1464-1466. https://doi.org/10.2174/1570159x-21666221221092250.
[11] Deng, Y.Y., 2020.

## Page 16

Table 1: Summary of the study's findings on the impact of different interventions on various health outcomes.  
<table>StudyInterventionEffect Size1Intervention: Intervention:Effect Size2Intervention: Intervention:Effect Size3Intervention: Intervention:Effect Size4Intervention: Intervention:Effect Size5Intervention: Intervention:Effect Size6Intervention: Intervention:Effect Size7Intervention: Intervention:Effect Size8Intervention: Intervention:Effect Size9Intervention: Intervention:Effect Size10Intervention: Intervention:Effect Size11Intervention: Intervention:Effect Size12Intervention: Intervention:Effect Size13Intervention: Intervention:Effect Size14Intervention: Intervention:Effect Size15Intervention: Intervention:Effect Size16Intervention: Intervention:Effect Size17Intervention: Intervention:Effect Size18Intervention: Intervention:Effect Size19Intervention: Intervention:Effect Size20Intervention: Intervention:Effect Size21Intervention: Intervention:Effect Size22Intervention: Intervention:Effect Size23Intervention: Intervention:Effect Size24Intervention: Intervention:Effect Size25Intervention: Intervention:Effect Size26Intervention: Intervention:Effect Size27Intervention: Intervention:Effect Size28Intervention: Intervention:Effect Size29Intervention: Intervention:Effect Size30Intervention: Intervention:Effect Size31Intervention: Intervention:Effect Size32Intervention: Intervention:Effect Size33Intervention: Intervention:Effect Size34Intervention: Intervention:Effect Size35Intervention: Intervention:Effect Size36Intervention: Intervention:Effect Size37Intervention: Intervention:Effect Size38Intervention: Intervention:Effect Size39Intervention: Intervention:Effect Size40Intervention: Intervention:Effect Size41Intervention: Intervention:Effect Size42Intervention: Intervention:Effect Size43Intervention: Intervention:Effect Size44Intervention: Intervention:Effect Size45Intervention: Intervention:Effect Size46Intervention: Intervention:Effect Size47Intervention: Intervention:Effect Size48Intervention: Intervention:Effect Size49Intervention: Intervention:Effect Size50Intervention: Intervention:Effect Size51Intervention: Intervention:Effect Size52Intervention: Intervention:Effect Size53Intervention: Intervention:Effect Size54Intervention: Intervention:Effect Size55Intervention: Intervention:Effect Size56Intervention: Intervention:Effect Size57Intervention: Intervention:Effect Size58Intervention: Intervention:Effect Size59Intervention: Intervention:Effect Size60Intervention: Intervention:Effect Size61Intervention: Intervention:Effect Size62Intervention: Intervention:Effect Size63Intervention: Intervention:Effect Size64Intervention: Intervention:Effect Size65Intervention: Intervention:Effect Size66Intervention: Intervention:Effect Size67Intervention: Intervention:Effect Size68Intervention: Intervention:Effect Size69Intervention: Intervention:Effect Size70Intervention: Intervention:Effect Size71Intervention: Intervention:Effect Size72Intervention: Intervention:Effect Size73Intervention: Intervention:Effect Size74Intervention: Intervention:Effect Size75Intervention: Intervention:Effect Size76Intervention: Intervention:Effect Size77Intervention: Intervention:Effect Size78Intervention: Intervention:Effect Size79Intervention: Intervention:Effect Size80Intervention: Intervention:Effect Size81Intervention: Intervention:Effect Size82Intervention: Intervention:Effect Size83Intervention: Intervention:Effect Size84Intervention: Intervention:Effect Size85Intervention: Intervention:Effect Size86Intervention: Intervention:Effect Size87Intervention: Intervention:Effect Size88Intervention: Intervention:Effect Size89Intervention: Intervention:Effect Size90Intervention: Intervention:Effect Size91Intervention: Intervention:Effect Size92Intervention: Intervention:Effect Size93Intervention: Intervention:Effect Size94Intervention: Intervention:Effect Size95Intervention: Intervention:Effect Size96Intervention: Intervention:Effect Size97Intervention: Intervention:Effect Size98Intervention: Intervention:Effect Size99Intervention: Intervention:Effect Size100Intervention: Intervention:Effect Size101Intervention: Intervention:Effect Size102Intervention: Intervention:Effect Size103Intervention: Intervention:Effect Size104Intervention: Intervention:Effect Size105Intervention: Intervention:Effect Size106Intervention: Intervention:Effect Size107Intervention: Intervention:Effect Size108Intervention: Intervention:Effect Size109Intervention: Intervention:Effect Size110Intervention: Intervention:Effect Size111Intervention: Intervention:Effect Size112Intervention: Intervention:Effect Size113Intervention: Intervention:Effect Size114Intervention: Intervention:Effect Size115Intervention: Intervention:Effect Size116Intervention: Intervention:Effect Size117Intervention: Intervention:Effect Size118Intervention: Intervention:Effect Size119Intervention: Intervention:Effect Size120Intervention: Intervention:Effect Size121Intervention: Intervention:Effect Size122Intervention: Intervention:Effect Size123Intervention: Intervention:Effect Size124Intervention: Intervention:Effect Size125Intervention: Intervention:Effect Size126Intervention: Intervention:

## Page 17

[67] Yang, J.W., Li, X.X., Zhao, Y.Y., Yang, H., Li, Y., 2022. The exposure of OPFRs in fish from aquaculture area: Backward tracing of the ecological risk regulation. Environ Pollut 293, 118550. https://doi.org/10.1016/j.envpol.2021.118550.  
[68] Yang, L., Sun, P., Zhao, W., Liu, M., 2022. Human developmental toxicity mechanism of polybrominated biphenyl exposure and health risk regulation strategy for special populations. Ecotoxicol Environ Saf 237, 113543. https://doi.org/10.1016/j.ecoenv.2022.113543.  
[69] Yi, S.W., Hong, J.S., Ohrr, H., Yi, J.J., 2014. Agent Orange exposure and disease prevalence in Korean Vietnam veterans: the Korean veterans health study. Environ Res 133, 56-65. https://doi.org/10.1016/j.envres.2014.04.027.  
[70] Yoshida, K., Ikeda, S., Nakanishi, J., 2000. Assessment of human health risk of dioxins in Japan. Chemosphere 40 (2), 177-185. https://doi.org/10.1016/S0045-6535(99)00253-2.  
[71] Yu, Z., Ma, W., Ji, H., Fan, Y., Zhao, W., 2023. Interaction mechanism of egg derived peptides RVPSL and QIGLF with dipalmitoyl phosphatidylcholine membrane: Microcalorimetric and molecular dynamics simulation studies. J Sci Food Agric 103, 6383-6393. https://doi.org/10.1002/jsfa.12714.  
[72] Zeng, W., Zhang, W., Lu, F., Gao, L., Gao, G., 2017. Resveratrol attenuates MPP+ induced mitochondrial dysfunction and cell apoptosis via AKT/GSK-3β pathway in SN4741 cells. Neurosci Lett 637, 50-56. https://doi.org/10.1016/j.neulet.2016.11.054.  
[73] Zhang, W., Xie, H.Q., Li, Y., Zhou, M., Zhou, Z., Wang, R., Hahn, M.E., Zhao, B., 2022. The aryl hydrocarbon receptor: A predominant mediator for the toxicity of emerging dioxin-like compounds. J Hazard Mater 426, 128084. https://doi.org/10.1016/j.jhazmat.2021.128084.  
[74] Zhao, C., Sun, L., Ai, Y., Liu, W., 2022. Adsorption dynamics and intrinsic mechanism of POPs on corbic-based COP: A computational study. J Clean Prod 338, 130566. https://doi.org/10.1016/j.jclepro.2022.130566.  
[75] Zhao, X., Kong, D., Zhou, Q., Wei, G., Song, J., Liang, Y., Du, G., 2021. Baicalein alleviates depression-like behavior in rotenone-induced Parkinson's disease model in mice through activating the BDNF/TrkB/CREB pathway. Biomed Pharmacother 140, 111556. https://doi.org/10.1016/j.biopha.2021.111556.  
[76] Zhong, S., Hou, Y., Zhang, Z., Guo, Z., Yang, W., Dou, G., Lv, X., Wang, X., Ge, J., Wu, B., Pan, X., Wang, H., Yang, Q., Mou, Y., 2022. Identification of novel natural inhibitors targeting AKT Serine/Threonine Kinase 1 (AKT1) by computational study. Bioengineering 13 (5), 12003-12020. https://doi.org/10.1080/21655979.2021.2011631.  
[77] Zhou, E., Li, Q., Xu, R., Pan, F., Tao, Y., Li, X., Xue, X., Wu, L., 2024. Covalent conjugation with quercetin mitigates allergenicity of the bee pollen allergen Bra cp in a murine model. Food Chem 436, 137722. https://doi.org/10.1016/j.foodchem.2023.137722.

