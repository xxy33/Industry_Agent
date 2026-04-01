## Page 1

TRU incineration using passive compact molten salt reactor

R. Andika Putra Dwijayanto ☒; Farisy Yogatama Sulistyo; Zuhair Zuhair; Andang Widi Harto

AIP Conf. Proc. 2967, 130002 (2024)
https://doi.org/10.1063/5.0192922

Articles You May Be Interested In

Passive compact molten salt reactor (PCMSR), modular thermal breeder reactor with totally passive safety system

AIP Conference Proceedings (June 2012)

Preliminary assessment of solid TRU layer for transmutation in molten salt reactor

AIP Conf. Proc. (October 2023)

Brief overview of the long-lived radionuclide separation processes developed in france in connection with the spin program

AIP Conference Proceedings (September 1995)

## Page 2

TRU Incineration using Passive Compact Molten Salt Reactor

R Andika Putra Dwijayanto\(^{1,2, a}\), Farisy Yogatama Sulistyo\(^{1, b}\), Zuhair Zuhair\(^{1, c}\), and Andang Widi Harto\(^{2, d}\)

\(^{1}\)Research Centre for Nuclear Reactor Technology, Research Organisation for Nuclear Energy, National Research and Innovation Agency, Building No 80 Puspipetk Area, South Tangerang, Indonesia 15314. \(^{2}\)Department of Nuclear Engineering and Physics Engineering, Faculty of Engineering, Universitas Gadjah Mada, Jl. Grafika No. 2, Yogyakarta, Indonesia 55281.

\(^{a}\) Corresponding author: rand002@brin.go.id \(^{b}\) fari016@brin.go.id \(^{c}\) zuha001@brin.go.id \(^{d}\) andangwh@ugm.ac.id

Abstract. Transuranic (TRU) elements are often considered both a proliferation hazard and radiation hazard if not properly managed. Instead of directly disposing it, incinerating TRU in a nuclear reactor can be beneficial in increasing its usefulness as a nuclear fuel whilst simultaneously reducing the aforementioned perceived risks. This study analyses the efficiency of TRU incineration in Passive Compact Molten Salt Reactor (PCMSR) using various types of TRU, namely Reactor Grade Plutonium (RGPu), Reactor Grade Plutonium with Minor Actinide (RGPuMA), Weapon Grade Plutonium (WGPu), and Weapon Grade Plutonium with Minor Actinide (WGPuMA). Key parameters such as k<sub>eff</sub>, temperature coefficient of reactivity (TCR), and transmutation efficiency (TE) were calculated using MCNP6 radiation transport code. The reactor was run in converter mode, ignoring online fuel reprocessing apart from gaseous fission products and non-soluble metals. The result show that for all cases, PCMSR can effectively transmute TRU whilst maintaining negative TCR, fulfilling inherent safety criteria.

INTRODUCTION

Typical spent fuel of nuclear power plant (NPP) contains around 1%wt of transuranic (TRU) elements [1]. TRU isotopes generally have long half-life, and thus become the primary contributor of the long-term radioactivity of the spent fuel [2]. TRU is also considered as a potential proliferation hazard due to its plutonium content, especially weapon-grade plutonium (WGPu). To reduce these perceived risks, TRU can be incinerated prior to disposal, either in or ex-reactor. Incineration can reduce the amounts of long-lived radionuclides whilst simultaneously decreasing plutonium purity even further up to a point of completely unusable for nuclear weapon.

For better utilisation, TRU can be incinerated within a nuclear reactor as a fuel. TRU incineration in nuclear reactor has been studied for various types of nuclear reactor, ranging from research reactor [3-6], light water reactors [1,2,7-9], molten salt reactors [10-12], and fast reactors [13-18]. To optimise TRU incineration, mixing it with thorium can also be beneficial. Thorium generate significantly less TRU than uranium, and consequently, negative TRU yield can be achieved [19].

Molten salt reactor (MSR) is a Generation IV nuclear reactor concept designed to use liquid salt as its fuel. This distinctive characteristic allows MSR to reprocess its fuel without shutting down the reactor and achieve high burnup without hindered by mechanical integrity issue as observed in conventional light water reactors. Nuclear fuel in the form of fluoride or chloride salt is dissolved in a carrier salt. Therefore, the fuel salt acts both as fuel and coolant. MSR is often associated with thorium fuel cycle, as its online reprocessing capability allows MSR to achieve thermal breeding [20,21].

## Page 3

Incinering TRU in MSR is potential in term of no requirement of fuel fabrication, high TRU burnup, and negative TRU yield when mixed with thorium [10]. This study explores the possibility of TRU incineration in Passive Compact Molten Salt Reactor (PCMSR), a graphite-moderated thermal breeder MSR concept being developed in Indonesia. Various TRU compositions are used as the fuel mixed with thorium. The effective multiplication factor (k\textsubscript{eff}), temperature coefficient of reactivity (TCR), and transmutation efficiency (TE) are the parameters of interest in this study. To perform the analysis, MCNP6 radiation transport code with ENDF/B-VII.0 neutron cross section library are used.

**PCMSR**

Passive Compact Molten Salt Reactor (PCMSR) mainly refers to a whole reactor module instead of a single core type. Nevertheless, PCMSR development primarily revolves around single fluid MSR with two moderation zones, i.e., virtual one-and-half fluid. In this configuration, fissile and fertile fuel is dissolved within the same carrier salt and flows as a single fluid stream through and out the reactor core. The fuel channel has two zones, namely core zone and blanket zone. The former has narrower radius, intended for optimising fission reactor. The latter, with wider radius, is intended to optimise thorium capture [22-24].

Main parameters of PCMSR are given in Table 1. To support its high operating temperature, PCMSR uses \(^7\text{LiF}\) as its carrier salt. Omitting BeF\textsubscript{2} from the salt increases its melting and boiling temperature, as well as avoiding toxicity hazard associated with beryllium. PCMSR core size is significantly smaller than other MSRs. To compensate, it uses high-density graphite and large heavy metal fraction (30%mol).

| Table 1. PCMSR main parameters [23] |
|----------------------------------------|
| Thermal Power 570 MWt                |
| Core diameter 180 cm                 |
| Core height 179 cm                   |
| Active core diameter 260 cm           |
| Active core height 220 cm             |
| Graphite density 2.2 g/cm\textsuperscript{3} |
| Hastelloy thickness 5 cm              |
| Core channel radius 4.5 cm            |
| Blanket channel radius 6.5 cm         |
| Operational temperature 1200K           |
| Fuel type Molten salt LIF-ThF\textsubscript{4}(TRU)F\textsubscript{3} |
| Composition LIF-ThF\textsubscript{4}(TRU)F\textsubscript{3} |

Computational model of PCMSR core is shown in Fig. 1. From previous study [23], this design is neutronically insufficient to achieve thermal breeding. In case of TRU incineration, however, breeding is not necessary. Thereby, this core configuration can be used for the study.

**FIGURE 1.** PCMSR model (a) axial cross section, (b) radial cross section

## Page 4

# METHODOLOGY

The primary objective of this study is to obtain the efficiency of TRU transmutation using PCMSR. MCNP6 radiation transport code was employed for the neutronic calculation, with ENDF/B-VII.0 continuous neutron cross section library. MCNP6 has been used to analyse several MSR designs, such as MSR-FUJI [25], MSBR [26], and PCMSR [23] with sufficient accuracy. Thus, MCNP6 is suitable to perform neutronic calculations in MSR.

Four TRU compositions were used, namely reactor grade plutonium (RG Pu), reactor grade plutonium + minor actinide (RG PuMA), weapon grade plutonium (WG Pu), and weapon grade plutonium + minor actinide (WG PuMA). Vector compositions for each TRU components are given in Table 2 [27-30]. WG Pu is not normally accompanied by MA, as it was intended as a nuclear weapon fuel at the first place, thereby requiring extremely high purity. Nonetheless, this study assumed that WG Pu is mixed with separated MA for comparison. For RG PuMA and WG PuMA, the ratio of Pu:MA is 9:1.

## TABLE 2. TRU isotopic vectors [25-28]

| Isotope | Mass fraction | Isotope | Mass fraction | Isotope | Mass fraction |
|---------|---------------|---------|---------------|---------|---------------|
| Pu-238  | 0.01%         | Pu-238  | 1.58%         | Np-237  | 42.25%        |
| Pu-239  | 93.80%        | Pu-239  | 57.76%        | Am-241  | 47.57%        |
| Pu-240  | 5.80%         | Pu-240  | 26.57%        | Am-243  | 8.50%         |
| Pu-241  | 0.13%         | Pu-241  | 8.76%         | Cm-242  | 0.32%         |
| Pu-242  | 0.02%         | Pu-242  | 5.33%         | Cm-243  | 0.01%         |
|         |               |         |               | Cm-244  | 1.26%         |
|         |               |         |               | Cm-245  | 0.07%         |
|         |               |         |               | Cm-246  | 0.01%         |

## TABLE 3. Fuel composition

| Type | Mol% fraction (Li-Th-Pu-MA) |
|------|--------------------------|
| RG Pu | 70-25.49-4.51-0.5 |
| RG PuMA | 70-24.99-4.51-0.5 |
| WG Pu | 70-26.81-3.19 |
| WG PuMA | 70-26.25-3.19-0.36 |

As previously mentioned, PCMSR fuel composition consists of 70LiF-30(HM)F\(_x\) in mol%. One issue regarding the usage of TRU in MSR is trifluoride solubility in the molten salt. Ignatiev et al. [16] denoted that trifluoride solubility increases by temperature. Although not directly implied in the reference, omitting BeF\(_2\) seemed to increase trifluoride solubility as well. Therefore, this study opted to use large fraction of TRU. To provide more precise comparison, fissile content in all TRU variations were set to 3 mol%. Complete composition details are shown in Table 3.

Neutronic calculation comprises of \(k_{eff}\), kinetic parameters, TCR, and TE. Fuel compositions were set as specified (Table 3), then calculated for the criticality. Calculation parameters were set at 10,000 neutrons per iteration, 2050 total iterations, and first 50 iterations discarded for fission source convergence. Kinetic parameters were obtained by activating KOPTS card. Effective delayed neutron fraction (\(\beta_{eff}\)) and average neutron generation time (\(\Lambda\)) figures were collected from reactor kinetics calculation [31].

TCR calculation was divided into three constituents, Doppler coefficient (DC), salt density coefficient (SDC), and moderator temperature coefficient (MTC). To calculate DC, fuel temperature was lowered from 1200K to 900K whilst other components were constant. SDC was calculated by increasing salt density into its density at 900K, whilst MTC was calculated by lowering graphite temperature from 1200K to 900K and setting its s(\(\alpha, \beta\)) library to 800K.

To calculate TE, burnup calculation was performed for all four variations. PCMSR was designed as breeder reactor, but in this study, it was simulated as a TRU incinerator. Therefore, online fuel reprocessing was not performed save from gaseous fission product (FP) and non-soluble metal removal. MATMOD card was used to

## Page 5

continuously remove the aforementioned FPs [26]. Burnup time was set at 720 days. Total iteration for burnup calculation was reduced to 250 iterations to save computation time.

TE was obtained using Eq. 1 [5].

\[
TE (\%) = 100\% - \frac{TRU_{\text{end}}}{TRU_{\text{init}}}
\]  

(1)

where \(TRU_{\text{end}}\) denotes the amount of TRU left after 720-days of burnup and \(TRU_{\text{init}}\) denotes the initial amount of TRU prior to burnup. This is a simplified formula that ignores TRU transmutation into another nuclide, only considering the total reduction of TRU mass.

**RESULTS AND DISCUSSION**

\(K_{\text{eff}}\) evolution for four TRU variations are given in Fig. 2. Since WGPu has the lowest impurities, it gives the highest initial \(k_{\text{eff}}\), whilst RGPuMA is the lowest since it contains the most impurities. However, WGPu also shows the largest reactivity swing, whilst the opposite is shown in RGPuMA despite its lowest initial \(k_{\text{eff}}\). The reason is that WGPu contains no neutron-absorbing MA to begin with, so that it relies solely to the fissile Pu isotopes for fission, rapidly diminishes their quantities. On the other hand, it is interesting that WGPuMA and RGPu graphs almost intersect each other, showing that mixing WGPu with MA with 9:1 proportion gives similar \(k_{\text{eff}}\) profile with RGPu.

![FIGURE 2. \(k_{\text{eff}}\) evolution of various TRU fuel](image)

After 720-days of burnup, all variations show that the \(k_{\text{eff}}\) is still far above unity. Although RGPuMA has the smallest reactivity swing, its low initial \(k_{\text{eff}}\) makes it difficult to maintain criticality for much longer than two effective full power years (EFPY). Meaning, if the TE is calculated at the point of criticality in which the reactor is subcritical, RGPuMA should have the lowest TE. On the other hand, from the decrease patterns, other options can maintain criticality up to around 3-4 EFPY, despite identical fissile fraction. Again, this is caused by the impurities in RGPuMA, of which the contribution of MA in maintaining lowest reactivity swing is self-counteracted by its own neutron absorbing capability that prevents high initial \(k_{\text{eff}}\). More on TE will be discussed in the later sub-section.

## Page 6

FIGURE 3. PCMSR neutron spectra with various TRU fuels; (a) BOC, (b) EOC

Fig. 3 show the neutron spectra of PCMSR in the BOC and EOC. As with MSRs fuelled with Pu [26,32], the neutron spectrum is generally hard. There are no significant differences between WGPu and RG Pu save from in the small region of energy. Noticeable spectral shift is observed only in thermal spectrum, whilst spectra in fast region are generally unchanged. Although all fuel variations show a slightly softer spectra in between region 1.1-2.3×10⁻⁷ MeV, WGPu and WGPuMA give off more spectrum softening in between region 4-9×10⁻⁷ MeV, as the result of MA formation in the fuel salt. The shift, nonetheless, affects little to the neutron spectrum.

FIGURE 4. Evolution of kinetic parameters of PCMSR with various TRU fuel; (a) effective delayed neutron fraction, (b) average neutron generation time

The evolution of kinetic parameters, namely βeff and Λ, is provided in Fig. 4. In Fig. 4a, an irregularity with small changes in the effective delayed neutron fraction as a function of burnup is seen. However, if observed further, RG Pu and RG PuMA generally show a higher βeff than WGPu and WGPuMA, due to the lower composition of Pu-239 isotope in the TRU component which has smaller delayed neutron fraction than other plutonium isotopes. The addition of MA, in this case Am-241, contributes to the lower βeff value because of its smaller delayed neutron fraction.

In RG Pu and WGPu, βeff values are generally increasing. This is possibly due to the contribution of βeff from newly formed U-233, whose delayed neutron fraction is larger than Pu. Similar trend does not occur in RG PuMA and WGPuMA, where the βeff evolution pattern is generally flat despite U-233 formation is generally the same. The explanation is that the positive contribution from U-233 is counteracted by the reduction of MA due to incineration.

## Page 7

The results of mean neutron generation time in Fig. 4b shows an increasing trend with increasing fuel burnup. A values of RGPuMA and WGPuMA are always higher compared to RGPu and WGPu. It is known that the value of neutron generation time is inversely proportional to the reactor multiplication factor [33]. MA isotopes have low fission probability, so capture reaction occurs more often than fission. The strong-absorbing properties of MA leads to a smaller reactivity, and consequently, the presence of MA in RGPu and WGPu causes \(\Lambda\) to be higher.

As fission products build up, neutron absorption also increases and causing the \(\Lambda\) to be slower, despite the reduction of MA through incineration. In term of reactor kinetics, larger \(\Lambda\) is desirable to allow better control of the core reactivity. Nevertheless, all fuel variations in PCMSR show larger \(\Lambda\) than LWR [34], thus any option is acceptable.

In term of inherent safety, TCR calculation was performed to observe the temperature feedback characteristic when the PCMSR is fuelled by various TRU possibilities. The results are summarised in Table 4. At BOC, all variations exhibit strongly negative TCR, significantly stronger than U-233 fuelled PCMSR. RGPuMA, contributed by its significant quantity of impurities, has the strongest negative TCR.

Meanwhile, WGPu with the lowest amounts of impurities exhibit the weakest TCR, almost a third of that of RGPuMA. From here, it can be implied that fertile Pu isotopes and MA provide negative feedback temperature in MSR, just as suggested by [35]. MA gives stronger negative feedback, as shown that WGPuMA has more negative TCR than RGPu, albeit both variations have similar initial \(k_{\text{eff}}\).

| Fuel type | TCR (pcm/K) |
|-----------|-------------|
|           | BOC | MOC | EOC |
| RGPu      | -5.63 | -5.19 | -4.38 |
| RGPuMA    | -11.92 | -7.03 | -6.29 |
| WGPu      | -3.77 | -3.08 | -2.30 |
| WGPuMA    | -6.18 | -4.65 | -3.99 |

As more MA and fission products build up, TCR weakened in varying degree. MA-bearing fuels show the largest TCR weakening, as the negative values are almost halved after 720-days of burnup. Meanwhile, MA-absent fuels only encounter TCR weakening for 1.3-1.5 pcm/K. This weakening is primarily contributed by the less negative MTC caused by the formation of U-233.

As U-233 builds up, positive graphite coefficient is induced due to spectral shift of graphite which has resonance cross section close to U-233 resonance [36]. This is further exacerbated by the reduction of MA through transmutation, which provides less negative MTC. The combination of both resulted in considerably severe negative TCR weakening in MA-bearing fuels. Meanwhile, MA-absent fuels are only affected by U-233 formation.

Value changes are also observed in DC and SDC, albeit not significantly. Apart from RGPuMA, DC values are strengthened as burnup increases. On the contrary, SDC values are weakened, i.e., becoming more positive at the EOC, due to spectrum shift as a result of FPs formation, which changes the moderator-to-fuel ratio (MFR) into under-moderated zone.

Calculated for 720-days of burnup, TCR values for all variations are still sufficiently negative despite being weakened. As original PCMSR fuelled with U-233 still has negative TCR anyway, albeit weakly, long-term TRU incineration should not cause the TCR to be positive, even if U-233 is not recovered from the fuel salt. Therefore, in term of inherent safety, incinerating TRU in PCMSR can be considered as safe.

Fig. 5 and 6 summarise the mass evolution of Pu and MA, respectively. For the fissile isotopes (Pu-239 and Pu-241), there are no significant differences between MA-bearing and MA-absent fuels, both for RGPu and WGPu. Nonetheless, the mass of fissile nuclides in MA-bearing fuels are slightly higher than MA-absent fuels, owing to fission contribution from MA itself. In RGPu and RGPuMA, the mass of fissile Pu-239 is lower than fertile Pu-240 at EOC. Thus, after 720-days of burnup, incinerating RGPu in PCMSR can render the Pu completely unusable for diversion.

In WGPu and WGPuMA, Pu-239 content at EOC is still higher than Pu-240, but already reduced so much that its Pu vector composition is similar with RGPu. Longer incineration can also lead to Pu-239 being reduced to lower than Pu-240, rendering it useless for proliferation attempt.

Slight difference between MA-bearing and MA-absent fuels is observed in term of fertile Pu isotopes. In RGPu, Pu-238 content is decreasing as it captures neutron and converted into Pu-239. However, in RGPuMA, Pu-238

## Page 8

content is increasing, as a result of Np-237 capture. Pu-238 content is increasing in both WGPu and WGPuMA, for different reason. WGPu has its Pu-238 increasing as Cm-242 started to form and decays through \(\alpha\)-decay, whilst in WGPuMA the increase is resulted from Np-237 capture. Other Pu isotopes in WGPuMA are increasing more rapidly than in WGPu, as a result of various MA capture and decay, reducing its grade quicker.

MA reduction is only accounted for RGPuMA and WGPuMA. Am-241 degraded more rapidly in WGPu, as there is little Pu-241 to replenish it through \(\beta\)-decay. Thus, Am-241 is more efficiently incinerated when blended with WGPu. Similarly, Np-237 is more efficiently incinerated when blended with WGPu, albeit only slightly.

Am-243 behaves the opposite between RGPuMA and WGPuMA; it increases in the former and decreases in the latter. The reason is the low Pu-242 content in WGPuMA, whom neutron capture resulted in Pu-243 that decays into Am-243 through \(\beta\)-decay. In this case, the rate of Am-243 destruction is higher than Am-243 replenishment. Meanwhile, RGPuMA contains significantly more Pu-242, which causes Am-243 buildup to be faster than its incineration. For Cm isotopes, the behaviour is increasing in all fuel variations, as their initial amount is small and thus yet to reach saturation point.

## Page 9

FIGURE 6. Evolution of MA mass; (a) RGPuMA, (b) WGPuMA

TE values of total TRU and MA are provided in Tables 5 and 6, respectively. From Table 5, TRU incineration is apparently more efficient in WGPu fuels for obvious reason, that is lower Pu impurities. Most of incinerated TRU in WGPu is the fissile Pu-239, which rapidly diminishes without isotope impurities. The difference is considerable, around 10% for both MA-bearing and MA-absent fuels. MA addition slightly impedes TRU incineration, primarily due to rapid Cm buildup.

If MA content is the primary objective of incineration, Table 6 offers better perspective. It is clear that blending MA with WGPu resulted in better incineration, as Am-241 and Am-243 rapidly decrease. RGPuMA incineration is hindered by Am-243 buildup, resulting in TE less than half of that WGPuMA. Whilst more than a third of MA is successfully incinerated in WGPuMA, only 16.31% of TRU is incinerated in RGPuMA. Therefore, either from total TRU or MA perspective, WGPuMA shows a better incineration level than that of RGPuMA.

| Fuel type | TRU mass in BOC (kg) | TRU mass in EOC (kg) | TE  |
|----------|---------------------|---------------------|-----|
| RGPu     | 1432.19             | 1046.00             | 26.96% |
| RGPuMA   | 1590.31             | 1202.39             | 24.39% |
| WGPu     | 1006.47             | 625.68              | 37.83% |
| WGPuMA   | 1119.13             | 736.94              | 34.15% |

| Fuel type | MA mass in BOC (kg) | MA mass in EOC (kg) | TE  |
|----------|---------------------|---------------------|-----|
| RGPu     | 158.98              | 133.05              | 16.31% |
| RGPuMA   | 112.35              | 72.90               | 35.11% |

It must be noted that the TE values were calculated after 720-days of burnup with different \( k_{\text{eff}} \) at EOC. The value can alter if the burnup was calculated further until the cores are subcritical. Using 720-days of burnup for all variations was decided to provide fairer comparison. Judging from Fig. 2, TE in WGPu and WGPuMA should be even higher than those of RGPu and RGPuMA at point of subcriticality.

CONCLUSION

TRU incineration in PCMSR using various TRU variations has been studied. In term of inherent safety, all variations fulfil safety criteria. Both RGPu and WGPu, MA-bearing and MA-absent fuels, all achieved strong negative TCR. TRU incineration and U-233 formation from thorium weakened the TCR, but still sufficiently negative to maintain high level of inherent safety. In term of TE, after 720-days of burnup, WGPu and WGPuMA exhibit better incineration efficiency than RGPu and RGPuMA. Pu-239 isotope in RGPu and RGPuMA are degraded so much so that diversion attempt is futile, whilst in WGPu and WGPuMA, their Pu-239 grades are reduced into reactor-grade. To summarise, PCMSR can be employed to incinerate TRU quite efficiently whilst maintaining adequate safety level.

## Page 10

# ACKNOWLEDGMENTS

No fundings declared by the authors for the work presented in this paper. The publication of this work is supported by the Directorate for Talent Management, National Research and Innovation Agency.

## REFERENCES

1. J. Washington and J. King, Nucl. Eng. Des. **311**, 199 (2017).
2. B. Liu, K. Wang, J. Tu, F. Liu, L. Huang, and W. Hu, Ann. Nucl. Energy **64**, 86 (2014).
3. M.B. Setiawan and S. Kuntjoro, in J. Phys. Conf. Ser. (2018), p. 12004.
4. M.B. Setiawan, S. Kuntjoro, I. Husnayani, P.M. Udiyani, and T. Surbakti, Malaysian J. Fundam. Appl. Sci. **15**, 577 (2019).
5. R.A.P. Dwijayanto and M. Alfarisie, GANENDRA Maj. IPTEK Nukl. **21**, 85 (2021).
6. B. Liu, W. Hu, K. Wang, L. Huang, X. Ouyang, J. Tu, and Y. Zhu, J. Nucl. Mater. **437**, 95 (2013).
7. B. Liu, R. Jia, R. Han, X. Lyu, J. Han, and W. Li, Ann. Nucl. Energy **115**, 116 (2018).
8. W. Hu, B. Liu, X. Ouyang, J. Tu, F. Liu, L. Huang, J. Fu, and H. Meng, Ann. Nucl. Energy **77**, 74 (2015).
9. V.T. Tran, H.N. Tran, H.T. Nguyen, V.K. Hoang, and P.N.V. Ha, Sci. Technol. Nucl. Install. **2019**, (2019).
10. O. Ashraf and G. V. Tikhomirov, Ann. Nucl. Energy **148**, 107751 (2020).
11. O. Ashraf and G. V. Tikhomirov, Nucl. Eng. Des. **377**, 111128 (2021).
12. C.Y. Zou, X.Z. Cai, D.Z. Jiang, C.G. Yu, X.X. Li, Y.W. Ma, J.L. Han, and J.G. Chen, Nucl. Eng. Des. **281**, 114 (2015).
13. K. Allen and T. Knight, Prog. Nucl. Energy **52**, 387 (2010).
14. B. Liu, J. Han, F. Liu, J. Sheng, and Z. Li, Prog. Nucl. Energy **119**, (2020).
15. C. Yu, X. Li, X. Cai, C. Zou, Y. Ma, J. Wu, J. Han, and J. Chen, Ann. Nucl. Energy **99**, 335 (2017).
16. V. Ignatiev, O. Feynberg, I. Gnidoi, A. Merzlyakov, A. Surenkov, V. Uglov, A. Zagnitko, V. Subbotin, I. Sannikov, A. Toropov, V. Afonichkin, A. Bovet, V. Khokhlov, V. Shishkin, M. Kormilitsyn, A. Lizin, and A. Osipenko, Ann. Nucl. Energy **64**, 408 (2014).
17. T. Takeda, Ann. Nucl. Energy **95**, 48 (2016).
18. T. Kooyman, L. Buiron, and G. Rimpault, Nucl. Sci. Eng. **185**, 335 (2017).
19. X.X. Li, X.Z. Cai, D.Z. Jiang, Y.W. Ma, J.F. Huang, C.Y. Zou, C.G. Yu, J.L. Han, and J.G. Chen, Prog. Nucl. Energy **78**, 285 (2015).
20. J. Serp, M. Allibert, O. Beneš, S. Delpech, O. Feynberg, V. Ghetta, D. Heuer, D. Holcomb, V. Ignatiev, J.L. Kloosterman, L. Luzzi, E. Merle-Lucotte, J. Uhlif, R. Yoshioka, and D. Zhimin, Prog. Nucl. Energy **77**, 308 (2014).
21. J. Křepel, B. Hombourger, C. Fiorina, K. Mikityuk, U. Rohde, S. Kliem, and A. Pautz, Ann. Nucl. Energy **64**, (2014).
22. A.W. Harto, in AIP Conf. Proc. (2012), pp. 82–95.
23. R.A.P. Dwijayanto, M.R. Oktavian, M.Y.A. Putra, and A.W. Harto, Atom Indenes. **47**, (2021).
24. A.W. Harto, Int. J. Nucl. Energy Sci. Technol. **9**, 224 (2015).
25. S.Q. Jaradat and A.B. Alajo, Nucl. Eng. Des. **314**, 251 (2017).
26. J. Park, Y. Jeong, H. Lee, and D. Lee, Int. J. Energy Res. **39**, 1673 (2015).
27. A. Waris, V. Richardina, I.K. Aji, S. Permana, and Z. Su’ud, Energy Convers. Manag. **72**, 27 (2013).
28. A. Waris, I.K. Aji, S. Pramuditya, Novitrian, S. Permana, and Z. Su’ud, Energy Procedia **71**, 62 (2015).
29. I.K. Aji and A. Waris, in AIP Conf. Proc. (2014), pp. 57-60.
30. C. Wulandari, A. Waris, S. Permana, and S. Pramuditya, in J. Phys. Conf. Ser. (2019), p. 012132.
31. Zuhair, Suwoto, T. Setiadipura, and Z. Su’ud, Acta Polytech. **60**, 175 (2020).
32. C. Zou, G. Zhu, C. Yu, Y. Zou, and J. Chen, Nucl. Eng. Des. **339**, 75 (2018).
33. M. Hassanzadeh, S. Feghhi, and H. Khalafi, Ann. Nucl. Energy **59**, 188 (2013).
34. D. Hartanto, A. Alshamsi, A. Alsuwaidi, A. Bilkhair, H.A. Hukal, and M. Zubair, Atom Indenes. **46**, 177 (2020).
35. C. Zou, C. Yu, J. Wu, X. Cai, and J. Chen, Ann. Nucl. Energy **160**, 108325 (2021).
36. L. Mathieu, D. Heuer, R. Brissot, C. Garzenne, C. Le Brun, D. Lecarpentier, E. Liatard, J.M. Loiseaux, O. Méplan, E. Merle-Lucotte, A. Nuttin, E. Walle, and J. Wilson, Prog. Nucl. Energy **48**, 664 (2006).

