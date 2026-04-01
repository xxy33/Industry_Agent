## Page 1

Article

Applications of the 3T Method and the R1 Formula as Efficiency Assessment Tools for Comparing Waste-to-Energy and Landfilling

Stergios Vakalis 1,2, * and Konstantinos Moustakas 2

1 Faculty of Science and Technology, Free University of Bolzano, Piazza Università 5, 39100 Bolzano, Italy
2 School of Chemical Engineering, National Technical University of Athens, 9 Iroon Polytechniou Str., Zographou Campus, GR-15780 Athens, Greece; konmoust@central.ntua.gr
* Correspondence: stergios.vakalis@outlook.com

Received: 1 March 2019; Accepted: 18 March 2019; Published: 20 March 2019

Abstract: The assessment of novel waste-to-energy technologies has several drawbacks due to the nature of the R1 formula. The 3T method, which aims to cover this gap, combines thermodynamic parameters in a radar graph and the overall efficiency is calculated from the area of the trapezoid. The present study expands the application of the 3T method in order to make it suitable for utilization in other energy-from-waste technologies. In the framework of this study, a 3T specialized solution is developed for the case of landfilling plus landfill gas recovery, with the potential inclusion of landfill mining. Numerical applications have been performed for waste-to-energy and landfilling by using both the R1 formula and the 3T method. The model Land GEM was used for the calculation of the total landfill gas. The Combined Heat and Power (CHP) efficiency of the landfill gas CHP efficiency was 16.6%–33.1%, and for the waste-to-energy plant, the CHP efficiency was over 70%. The full range of parameters, like metal recovery and quality of CHP, were not fully reflected by the R1 formula, which returned values of 1.07 for waste-to-energy and from 0.37 to 0.63 for different landfilling scenarios. Contrary to that, the 3T method calculated values between 0.091 and 0.307 for the waste-to-energy plant and values between 0.011 and 0.121 for the various landfilling scenarios. The 3T method is able to account for the recovery of materials like metals and assess the quality of the output flows. The 3T method was able to successfully provide a solution for the case of landfilling plus landfill gas recovery, with the potential inclusion of landfill mining, and directly compares the results with the conventional case of waste-to-energy.

Keywords: waste-to-energy; energy efficiency; energy-from-waste; landfill gas; landfilling mining

1. Introduction

The European legislative framework categorizes the waste management strategies by separating them into two categories, recovery operations and disposal operations. This categorization was initially introduced in the Directive 2008/98/EU of the European parliament [1], where Annex I included the recovery operations and Annex II, the disposal operations. This categorization has been very useful because it highlights the valorization ability of each management strategy. Nevertheless, at the same, it creates a little bit of confusion for the case of “energy-from-waste” management strategies that can fit in both categories. The most common case by far among all “energy-from-waste” management strategies is the case of waste-to-energy technologies. The term “waste-to-energy” is being used loosely, but the strict definition refers to technologies that thermally treat municipal solid waste, with combustion of municipal solid waste being the most representative case.

The specific issue with waste-to-energy technologies can be condensed in the following argument; waste-to-energy technologies have the scope of producing energy, and thus it is considered to belong

## Page 2

into category 1 of the recovery operations (R1). At the same time, the residues from this energy production process tend to be treated as waste and usually end up in the landfills and, for this reason, waste-to-energy belongs into category 10 of the disposal operations (D10). The crucial question is "How much energy production is sufficient in order to consider a waste-to-energy plant as an energy producing operation, and not as a waste destruction/disposal operation?" The European Commission tried to solve this issue with the introduction of the R1 formula, which assessed if a waste-to-energy plant can be considered a recovery operation and can fit in the category R1 [1,2]. The R1 formula has been a significant step towards the efficiency assessment of waste-to-energy plants and this aspect should be denoted. Although the R1 formula was a significant first step, the introduction of the formula has been met with some criticism because it is not thermodynamically consistent. The energy flows are defined ambiguously and the produced electricity and heat are multiplied by questionable factors (i.e., 2.6 and 1.1, respectively). In addition, the formula multiplies the denominator with a factor of 0.97, in order to account for energy losses from radiation, and this is not thermodynamically correct [3]. The utilization of the formula needs several clarifications that fortunately have been provided by means of a targeted legislative document [4].

This is a significant drawback because the formula is "specialized" for the case of waste combustion and not for other emerging technologies, like pyrolysis and gasification that—except producing electricity and heat—produce gaseous, liquid and solid biofuels. Although incineration plants have been dominating the market, novel waste-to-energy technologies are developing and are becoming commercial [5–7]. Vakalis et al., 2018 [8] developed the 3T method which provided a solution to this problem. In addition to the combined heat and power (CHP) efficiency, exergy analysis is used for the different output flows. In particular, the 3T method takes into consideration the output materials (i.e., the chemical exergy efficiency of the products and chemical exergy efficiency of the metals).

In addition to comparing different waste-to-energy technologies, the aspect of thermodynamic inconsistency does not allow any comparisons with other "energy-from-waste" strategies outside the strict conventional "waste-to-energy" niche. Such energy-from-waste strategies can be found across the board in respect to the available waste management strategies. For the conventional landfilling, Intharathirat and Abdul Salam (2016) highlighted the case of landfill gas [9]. This scenario is an interesting one for the case of developing countries that still utilize landfilling as a primer waste management strategy. Bourka et al. (2015) mentioned the case of anaerobic digestion, which—except from the production of biogas—produces the additional stream of digestate/compost, and thus it is a strategy with increased complexity [10]. In this case, the nature of the waste should be taken into consideration; in anaerobic digestion, the feedstock is primarily bio-waste that are usually separated at source. Finally, Clausen and Pretz (2016), present the mechanical-biological Treatment (MBT) as the other integrated waste management alternative to thermal treatment [11]. MBT is a strategy of even higher complexity than anaerobic digestion. Grando et al., (2017), have also highlighted these management strategies [12]. Although all these waste management strategies have interesting potentials and applications, the primer waste management strategy that should be compared with waste-to-energy is landfilling. The reason is that these two strategies compete for the mixed municipal solid waste. In addition, the enhancement of landfilling by recovering the landfill gas and valuable materials (landfill mining) have made these two strategies competitive on multiple levels.

The scope of this study is to propose a method for directly comparing waste-to-energy and landfilling, and this is the unique and novel contribution of this study. The use of the R1 formula would not be an ideal solution since the aspect of thermodynamic inconsistency does not allow any comparisons between different strategies. In addition, the recovery of the materials is not considered. Contrary to the case of the R1 formula, the use of the 3T method showed that it has the potential to be expanded for other waste management strategies beyond waste-to-energy [13]. The scope of this study is to investigate the ability of the R1 and 3T methods to analyze landfilling as a management strategy. The ultimate goal is to investigate the possibility that the 3T method becomes a universal efficiency tool that will compare not only waste-to-energy technologies but also all the other energy-from-waste

## Page 3

technologies, including complex facilities like biorefineries. The critical parameters that should be considered in respect to the range of applicability of the 3T method in actual real cases, where waste management is not a one-step solution but a combination of several steps.

2. Materials and Methods

2.1. Energy Efficiency Tools

Two efficiency tools are presented and utilized in this study, the R1 formula and the 3T method. Their applicability was tested by using them for the assessment of a waste-to-energy plant and for the case of landfilling with landfill gas recovery. The main scope of the R1 formula was to separate the facilities that should be regarded as recovery operators from the facilities that should be regarded as disposal operators. In order to be considered energy producers (i.e., recovery operators), older facilities should have R1 values higher than 0.6 and newer facilities should have an R1 value of 0.65. The operation parameters of the facility were inserted in Equation (1) for this purpose:

\[
\text{R1} = (\text{E}_{\text{p}} - \text{E}_{\text{f}} - \text{E}_{\text{l}}) / 0.97 * (\text{E}_{\text{w}} + \text{E}_{\text{f}}) \tag{1}
\]

Vakalis et al., 2018 [8] developed the 3T method, which takes into consideration the physical exergy efficiency of CHP, the chemical exergy efficiency of the products and chemical exergy efficiency of the metals. On the one hand, the use of exergy analysis has been a very useful tool in the analysis of advance thermal treatments like gasification [14–17]. On the other hand, the use of a radar graph is also used for other efficiency calculations, as presented in previous studies, and the calculation of exergy analysis is presented in detail [18]. The combination of these parameters have allowed for the development of the 3T method and the direct comparison of all the waste-to-energy technologies (i.e., combustion, pyrolysis, and gasification), which is a task that was not feasible with the R1 formula, which only accounts for electricity, heat, and auxiliary fuels that assist the initiation of the incineration process [19].

The Equations (2)–(5) show the calculation of these parameters. These four parameters were plotted in a radar graph and the area of the trapezoid was calculated as shown in Equation (6). The calculated area of the developed trapezoid provides a unique value that is representative of each technology. As presented by Vakalis et al. (2018), the abbreviations that are used are the following “CHP\textsubscript{eff}: The net combined heat and power efficiency; Prod-Bch\textsubscript{eff}: The chemical exergy efficiency of the products of thermochemical conversion; Bph\textsubscript{eff}: The physical exergy efficiency of produced heat and power; Bch\textsubscript{eff} [m]: The chemical exergy efficiency of the recovered metals” [8]. It has to be denoted that for the case of waste incineration, the 3T method uses a specialized solution, where the trapezoid is simplified into a triangle since the exergy of output materials/products is effectively zero. This solution is presented in Equation (7). For the case of technologies with more output streams, the more complicated trapezoid solution should be applied.

\[
\eta_{\text{el}} = (\text{P}_{\text{el}} - \text{P}_{\text{aux}}) / (\Phi_{\text{waste}} \times \text{LHV}_{\text{waste}}) \tag{2}
\]

\[
\eta_{\text{th}} = (\text{P}_{\text{th}}) / (\Phi_{\text{waste}} \times \text{LHV}_{\text{waste}}) \tag{3}
\]

\[
\text{B} = \text{h} - \text{h}_0 - \text{T}_0 (\text{s} - \text{s}_0) \tag{4}
\]

\[
\text{Bch} = \beta \times \text{LHV} \tag{5}
\]

\[
\sin \left( \frac{\pi}{2} \right) / 2 \times \left[ (\text{Prod-Bch}_{\text{eff}} \times \text{Bph}_{\text{eff}}) + (\text{Bph}_{\text{eff}} \times \text{CHP}_{\text{eff}}) + (\text{CHP}_{\text{eff}} \times \text{Bch}_{\text{eff}[\text{m}]}) + \ldots \right] \tag{6}
\]

\[
[(\text{Bph}_{\text{eff}} + \text{Bch}_{\text{eff}[\text{m}]}) * \text{CHP}_{\text{eff}})] / 2 \tag{7}
\]

\[
(\text{Bpheff} \times \text{CHP}_{\text{eff}})/2 \tag{8}
\]

## Page 4

Figure 1 shows the novel 3T specific solution that is proposed in this study for the case of landfilling. The first individual solution that is presented is the recovery of landfill gas with CHP. This is the simplest method to be analyzed with the recovery of the landfill gas, being the only valuable stream that is produced. In this case, the utilization of landfill gas for CHP production can be directly assessed from the Equation (8). As shown in Figure 1, the chemical exergy efficiencies of products and metals was zero. The flexibility of the 3T method was reflected from the aspect that the scenario of landfill mining can be examined individually, or also added to the previous case of landfill gas recovery. The values that were used in Figure 1 did not represent any specific energy-from-waste facility and were used only for exhibiting the method. Nonetheless, in the framework of providing a comparison basis for the different technologies, a range of metal recovery percentages were used. The percentage of metal recovery relates to the percentage of exergy efficiency of the recovered materials (i.e., from landfill mining or separation from bottom ash) and is always calculated in respect to the specific exergy input.

**Figure 1.** Specific solution of the 3T method for landfilling and landfill gas recovery.

**2.2. Landfill Gas Modeling and Application Parameters**

The projection of the estimated landfill gas has been performed by means of the landfill gas emissions model (LandGEM), which is a tool for the estimation of landfill emissions and has been introduced by the Environmental Protection Agency (EPA) [20]. The model operated on an Microsoft Excel interface and the user can insert several parameters, like the number of years of the landfill operation, the potential methane generation capacity, the methane generation rate, the mass of input waste per year, and the year time increment. The user can freely decide the methane content of the landfill gas, although a standardized 50% by volume is set as initial value, which is similar to the value that most of the other available models are using [21]. In addition, the user can pick custom values for several of the above-mentioned parameters (e.g., methane generation rate) and this aspect provides

## Page 5

additional flexibility on the model. The main purpose of this tool is the estimation of the generated total landfill gas from municipal solid waste landfills, which includes methane, carbon dioxide, other organic compounds, and other individual air pollutants. The main scope of LandGEM is the estimation of the annual generated methane emissions and it uses a first-order decomposition rate equation in order to perform this estimation. This methane production estimation is presented in Equation (9).

\[
\text{QCH}_4 = \sum_{i=1}^{n} \sum_{j=0.1}^{n} \text{k} \text{Lo} \left( \frac{\text{Mi}}{10} \right) \text{e}^{-kt}
\]

(9)

The tools that are provided above (i.e., the R1 formula, the 3T method, and the LandGEM model) were applied for the operating parameters that are presented in Table 1. The operational parameters of the waste-to-energy plant were used from Vakalis et al. (2018) [8]. A Jenbacher CHP landfill gas engine (JMS 320 GS-BL) was chosen for this scenario, as presented by Chacartegui et al., 2015 [22]. A range of different percentages of metal recovery were considered, both for the cases of waste-to-energy and landfilling plus landfill mining. The estimated landfill gas production was calculated by means of LandGEM and is presented in the results section.

**Table 1.** Parameters of representative plants for the calculation of the R1 formula and 3T method for the comparison of waste-to-energy and landfilling.

|                        | Waste-to-Energy Plant | (Landfill) \( \text{Lo} = 100/\text{k} = 0.05 \) | (Landfill) \( \text{Lo} = 170/\text{k} = 0.05 \) |
|------------------------|-------------------------|----------------------------------------|----------------------------------------|
| Electrical efficiency (%) | 17                      | 40.8                                    | 40.8                                    |
| Thermal efficiency (%) | 55                      | 41.7                                    | 41.7                                    |
| Temperature of output heat (°C) | 85                      | 90                                      | 90                                      |
| Exergy efficiency of metals (%) | 0%–60%                 | 0%–40%                                  | 0%–40%                                  |

**3. Results**

The 3T method and the R1 formula were applied for the case of a waste-to-energy plant and the results are presented in Figure 2. The R1 formula returned the constant result of 1.07 independently of the percentage of metal recovery. Contrary to that, the 3T method provided a range of results and the percentage of metal recovery was reflected significantly on the final 3T value.

**Figure 2.** Results of applying the R1 formula and the 3T method for a waste-to-energy plant.

Figure 3 shows the annual production of total landfill gas, methane, and carbon dioxide as calculated by LandGEM. It should be pointed out that, although the volumetric contents of methane

## Page 6

and carbon dioxide were 50%, the molecular weight of carbon dioxide was significantly higher, and thus the annual produced mass of the two gases varied by a large margin. The production of total landfill gas increased annually and reached a maximum at the fiftieth year of landfill operation. From this point on, the production declined but still remained significant for at least twenty more years. The simulated curves were similar to the curves that are calculated by other studies (e.g., Fallahizadeh et al., (2019) [23]).

Figure 3. Simulated landfill gas production by using the model LandGEM.

A significant aspect of this analysis was the energy recovery potential from the operation of landfill gas CHP, and this answer was not a straightforward one. As seen in Figure 3, the produced amounts of total landfill gas varied, and at the same time the time span of landfill emission was far too long (i.e., around 80–90 years). A possible strategy is the selection of a time range with the maximum potential energy recovery. For our analysis, we considered that the years 20 to 60 were the optimal range because, during this period, the annual production of methane exceed the level of 100,000 Mg. The results from the energy analysis for the two different scenarios of potential methane generation capacity are presented in Table 2.

Table 2 shows the calculation of two different energy efficiency values:

- The net energy efficiency, which is the energy produced in years 20 to 60, divided by the input waste for the years 20 to 60.
- The gross energy efficiency, which is the energy produced in years 20 to 60, divided by the input waste for the years 0 to 60.

Although both parameters were significant, the real value was the gross energy efficiency, since the waste that were dumped in the landfill in years 0–20 were acting synergistically with the waste that were being disposed during the years under consideration (i.e., years 20–60). Nonetheless, we included both energy efficiencies for the analysis with the R1 formula and the 3T method. Figure 4 shows the calculation of the R1 values by applying the calculated parameters of Table 2 in the R1 formula. The results show that, for the case of potential methane generation capacity 170 m³ Mg⁻¹ and for the case of net energy efficiency, the R1 value exceeded the level of 0.6, which was the limit for old plants, and was very close to the 0.65 limit, which was set for new facilities. For the other cases, the values were lower, but still the case of landfilling with landfill gas recovery seems appealing if we use the R1

## Page 7

value as the metric. It should be stated that the R1 formula has a different purpose and has not been used for assessing landfill operations, but one of the scopes of this study is to assess its suitability.

Table 2. Results from the energy recovery of landfill gas, as returned by the model LandGEM.

| Parameters of Analysis | Lo = 100 | Lo = 170 |
|------------------------|---------|---------|
| Total energy input (waste, PJ) | 12,000  | 12,000  |
| Energy input years 20–60 (waste, PJ) | 4800    | 4800    |
| Energy in landfill Gas Years (Y) 20–60 (PJ) | 1455.01 | 1926.37 |
| Recovered energy in Landfill Gas (LG) (total) (%) | 22.99   | 24.67   |
| Recovered energy in LG (Y 20–60) (%) | 12.13   | 16.05   |
| Gross recovered energy in LG Y 0–60 (%) | 20.21   | 26.76   |
| Net recovered energy in LG Y 20–60 (%) | 30.31   | 40.13   |
| Net/gross electrical efficiency (%) | 12.37/8.25 | 16.37/10.92 |
| Net/gross thermal efficiency (%) | 12.64/8.43 | 16.74/11.16 |
| Net/gross Combined Heat and Power efficiency (%) | 25.01/16.67 | 33.11/22.07 |
| Total energy efficiency net/gross (%) | 14.63/11.23 | 19.37/14.87 |

Figure 4. R1 values for CHP from the simulated landfill gas.

The analysis of the landfilling plus landfill gas recovery by means of the R1 formula returned values that were clearly lower than the values calculated for the case of an average waste-to-energy plant. However, the values were still comparable between the two cases, and this was a counterintuitive result. At the same time, the assessment of the metals was not considered and cannot be considered with the existing formula. Figure 5, presents the analysis of the landfill plus landfill gas recovery operation by means of the 3T method. In this case, the efficiency of landfilling in comparison with waste-to-energy was an order of magnitude lower. At the same time, the recovery of metals (and potentially other materials) increased significantly the 3T value of the operation. This aspect highlights the importance of resource efficiency and that landfill mining could increase the value of future landfilling operations that would be closer to the concept of circular economy [24].

## Page 8

4. Discussion

Although the advantages of the study were presented and analyzed, the limitations should also be acknowledged. The composition of municipal solid waste may fluctuate significantly and the real-time assessment of the input is a challenge. The numerous types of metals and other products from the different processes (e.g., biooil, char, etc.) require the development of specific guidelines. Specifically, the assessment of exergy inputs is not a straightforward task and a standardized methodology should be decided upon. A possible future expansion of the method could include several other waste management strategies. The case of anaerobic digestion would be a possibility. Except from the recovered biogas, a by-product of the process is the digestate/compost that has (usually) carbon contents around 20%, and thus a noticeable amount of chemical exergy. Therefore, in this case an additional value was added for the calculation of the 3T value, which is the chemical exergy efficiency of the products. The feedstock that is used for anaerobic digestion should be biodegradable, thus it is usually presorted or gathered separately. The main strategy is the separation at source by the end users, but further separation may be necessary in some circumstances. This case needs to be further analyzed in order to assess the energy demands of such a separation task in addition to other onsite energy demanding tasks, like the operation of pumps. The correlation between the fuel quality and efficiency of waste-to-energy processes cannot be overstated [25]. Nonetheless, organic waste has center of attention [26] and an expansion of the method would be an interesting future pathway. Another case for consideration could be MBT, which is by far the most complex and integrated solution. MBT primarily focuses on the separation/recovery of the materials and the stabilization of the biodegradable fraction. The recovery operation translates to final recovered materials of significant chemical exergy, thus the chemical exergy efficiency of the products and of the metals (as a separate stream) is very high. Kourkoumpas et al. (2015) also presented the recovery aspects of the MBT, where the authors mentioned the recovery of metals and the production of Refuse Derived Fuel (RDF) [27]. At the same time, MBT is an energy consuming technology and this should be reflected in the radar graph. Thanopoulos et al., (2018) presented the possibility of combining MBT with anaerobic digestion in order to increase efficiency [28]. On the opposite side of the spectrum, a limitation of the method is that it is only applicable to waste management strategies that recover energy and materials, and not for cases of simple disposal like conventional landfilling. In addition, the method stays within the boundaries of an energy efficiency tool and does not provide any information about the environmental impact of waste management strategies [29]. The role of each waste management strategy should be eventually evaluated in accordance to the compatibility with circular economy principles [30].

## Page 9

An interesting future use of the 3T method could be the correlation of the 3T values with the loops, formats, and the intrinsic performance C-indicators. Nonetheless, the 3T method can only be part of the solution since the evaluation of circular economy is done in a much broader framework, which includes also indicators that provide perspective and usage scenarios.

5. Conclusions

This study presented a standardized efficiency method in order to compare directly different energy-from-waste strategies. A previous work by the authors had introduced the 3T method, which is a technique to compare the efficiency of waste-to-energy plants by taking into consideration not only the CHP efficiency but also the produced fuels and the recovered metals. This study extended the use of the 3T method in order to compare waste-to-energy with the case of landfilling plus landfill gas and potentially landfill mining. The 3T method was compared with the R1 formula for both waste-to-energy and landfilling scenarios. The R1 formula returns results of 1.07 for waste-to-energy and from 0.37 to 0.63 for different cases of landfilling. The 3T method returned values from 0.091 to 0.307 for waste-to-energy and from 0.011 to 0121 for landfilling. The two methods evaluate the different waste management strategies differently and 3T method favors more waste-to-energy operations in comparison to the R1 formula. An interesting parameter is that the 3T method takes into consideration the recovery of materials. Therefore, the final 3T value can be significantly altered in accordance to the degree of material recovery and this aspect enhances resource efficiency and the concept of "circular economy".

Author Contributions: Conceptualization, S.V. and K.M.; methodology, S.V. and K.M.; software, S.V. and K.M.; formal analysis, S.V. and K.M.; investigation, S.V. and K.M.; data curation, S.V. and K.M.; writing—original draft preparation, S.V. and K.M.; writing—review and editing, S.V. and K.M.; visualization, S.V. and K.M.; project administration, S.V. and K.M.

Funding: This research received no external funding.

Conflicts of Interest: The authors declare no conflicts of interest.

Nomenclature

\[\begin{align*}
\beta & \quad \text{chemical exergy factor} \\
\Phi_{\text{waste}} & \quad \text{waste mass flow rate (kg/s)} \\
B, B_{\text{ph}}, B_{\text{ch}} & \quad \text{exergy, physical exergy, chemical exergy (MJ)} \\
E_{\text{p}} & \quad \text{annual energy produced as heat or electricity} \\
E_{\text{f}} & \quad \text{annual energy from fuels contributing to the production of steam (GJ/year)} \\
E_{\text{w}} & \quad \text{annual energy contained in the treated waste (GJ/year)} \\
E_{\text{i}} & \quad \text{annual energy imported excluding } E_{\text{w}} \text{ and } E_{\text{f}} \text{ (GJ/Year)} \\
i & \quad \text{1-year time increment} \\
j & \quad \text{0.1-year time increment} \\
k & \quad \text{methane generation rate (y}^{-1}\text{)} \\
L_0 & \quad \text{potential methane generation capacity (m}^3 \text{ Mg}^{-1}\text{)} \\
\text{LHV} & \quad \text{lower heating value (MJ/kg)} \\
M_i & \quad \text{mass of solid waste disposed in the ith year (Mg or ton)} \\
n & \quad \text{year of the calculation—initial year of waste acceptance} \\
\eta_{\text{el}} & \quad \text{net electric efficiency} \\
\eta_{\text{th}} & \quad \text{net thermal efficiency} \\
P_{\text{el}} & \quad \text{electric power} \\
P_{\text{aux}} & \quad \text{electric self-consumption of the auxiliary equipment} \\
P_{\text{th}} & \quad \text{thermal power} \\
\text{QCH}_4 & \quad \text{estimated methane generation flow rate (m}^3 \text{ y}^{-1}\text{)} \\
S, s & \quad \text{entropy, specific entropy (J K}^{-1}, \text{J K}^{-1} \text{ kg}^{-1}) \\
T, T_0 & \quad \text{temperature, temperature of environment (K)} \\
t_{\text{ij}} & \quad \text{age of the jth section of waste mass disposed in the ith year}
\end{align*}\]

## Page 10

References

1. European Commission. Directive 2008/98/EC of the European Parliament and of the Council of 19 November 2008 on Waste and Repealing Certain Directives; European Commission: Brussels, Belgium, 2008.
2. European Commission. COMMISSION DIRECTIVE (EU) 2015/1127 (2008). 10 July 2015 Amending Annex II to Directive 2008/98/EC of the European Parliament and of the Council on Waste and Repealing Certain Directives; European Commission: Brussels, Belgium, 2015.
3. Tebert, C. The Energy Efficiency Formula of ANNEX II of the Waste Framework Directive a Critical Review Formula Proposed by the EU Commission on 21st December 2005 in Waste Framework Directive COM 2005/667—ANNEX II; Technical Briefing for EEB; Ökopol GmbH, Institute for Environmental Strategies: Hamburg, Germany, 2006.
4. European Commission, DG (Directorate-General) Environment. Guidelines on the Interpretation of the R1 Energy Efficiency Formula for Incineration Facilities Dedicated to the Processing of Municipal Solid Waste according to Annex II of Directive 2008/98/EC on Waste; European Commission: Brussels, Belgium, 2011.
5. Vakalis, S.; Baratieri, M. State-of-the-Art of Small Scale Biomass Gasifiers in the Region of South Tyrol. Waste Biomass Valorization 2015, 6, 817–829. [CrossRef]
6. Ciuta, S.; Tsiamis, D.; Castaldi, M.J. Gasification of Waste Materials: Technologies for Generating Energy, Gas, and Chemicals from Municipal Solid Waste, Biomass, Nonrecycled Plastics, Sludges, and Wet Solid Wastes, 1st ed.; Academic Press: Cambridge, MA, USA, 2017; ISBN 9780128127179.
7. Castaldi, M.J.; Themelis, N.J. The Case for Increasing the Global Capacity for Waste to Energy (WTE). Waste Biomass Valorization 2010, 1, 91–105. [CrossRef]
8. Vakalis, S.; Moustakas, K.; Loizidou, M. Introduction of the trapezoidal thermodynamic technique method for measuring and mapping the efficiency of waste-to-energy plants: A potential replacement to the R1 formula. Waste Manag. Res. 2018, 36, 810–817. [CrossRef]
9. Intharathirat, R.; Abdul Salam, P. Valorization of MSW-to-Energy in Thailand: Status, Challenges and Prospects. Waste Biomass Valorization 2016, 7, 31–55. [CrossRef]
10. Bourka, A.; Malamis, D.; Venetis, C.; Moustakas, K.; Konstantzos, G.E.; Skiadi, O.; Loizidou, M. Athens-Biowaste Model: Cost and Carbon Footprint Calculation of the Collection at Source and Treatment of Biowaste. Waste Biomass Valorization 2015, 6, 685–698. [CrossRef]
11. Clausen, A.; Pretz, T. The Relevance of Framework Conditions for Modelling GHG Emissions from rMSW Treatment Systems in EU. Waste Biomass Valorization 2016, 6, 175–191. [CrossRef]
12. Grando, R.L.; De Souza Antune, A.M.; Da Fonseca, F.V.; Sánchez, A.; Barrena, R.; Font, X. Technology overview of biogas production in anaerobic digestion plants: A European evaluation of research and development. Renew. Sustain. Energy Rev. 2017, 80, 44–53. [CrossRef]
13. Vakalis, S. Applications of the 3T Method as an efficiency assessment tool for Waste-to-Energy facilities and numerical comparisons with the R1 Formula. In Proceedings of the 2018 EEC/WTERT Bi-Annual Conference, New York, NY, USA, 4–5 October 2018.
14. Sues, A.; Jurasck, M.; Ptasinski, K. Exergetic evaluation of 5 biowastes-to-biofuels routes via gasification. Energy 2010, 35, 996–1007. [CrossRef]
15. Vakalis, S.; Prando, D.; Patuzzi, F.; Baratieri, M. Measuring the performance of biomass small-scale gasification plants by implementing mass and energy balances. In Proceedings of the 4th Central European Biomass Conference, Graz, Austria, 15–18 January 2014.
16. Jurasck, M.; Sues, A.; Ptasinski, K. Exergy analysis of synthetic natural gas production method from biomass. Energy 2010, 35, 880–888.
17. Dewulf, J.; Van Langenhove, H. Thermodynamic optimization of the life cycle of plastics by exergy analysis. Int. J. Energy Res. 2004, 28, 969–976. [CrossRef]
18. Vakalis, S.; Patuzzi, F.; Baratieri, M. Introduction of an energy efficiency tool for small-scale biomass gasifiers—a thermodynamic approach. Energy Convers. Manag. 2017, 131, 1–9. [CrossRef]
19. Reimann, D. CEWEP Energy Report III (Status 2007–2010). Results of Specific Data for Energy, R1 Plant Efficiency Factor and NCV of 314 European Waste-to-Energy (WTE) Plants; Technical Report; Confederation of European Waste-to-Energy Plants: Brussels, Belgium, 2012.
20. Kamalan, H.; Sabour, M.; Shariatmadari, N. A Review on Available Landfill Gas Models. Environ. Sci. Technol. 2011, 4, 79–92. [CrossRef]

## Page 11

21. Alexander, A.; Burklin, C.; Singleton, A. Landfill Gas Emissions Model (LandGEM) Version 3.02 User's Guide (Eastern Research Group, Purchase Order No. 3C-R127-NALX); U.S. Environmental Protection Agency, Office of Research and Development: Washington, DC, USA, 2005. Available online: https://www3.epa.gov/ttn/cat/dir1/landgem-v302-guide.pdf (accessed on 22 September 2018).

22. Chacartegui, R.; Carvalho, M.; Abrahão, R.; Becerra, J. Analysis of a CHP plant in a municipal solid waste landfill in the South of Spain. Appl. Therm. Eng. 2015, 91, 706–717. [CrossRef]

23. Fallahizadeh, S.; Rahmatinia, M.; Mohammadi, Z.; Vaezzadeh, M.; Tajamiri, A.; Soleimani, H. Estimation of methane gas by LandGEM model from Yasuj municipal solid waste landfill, Iran. MethodsX 2019. [CrossRef]

24. European Commission. Communication from the Commission to the European Parliament, the Council, the European Economic and Social Committee and the Committee of the Regions; Towards a Circular Economy: A Zero Waste Programme for Europe. Act. Communication (2014) 398 Final; European Commission: Brussels, Belgium, 2014.

25. Eriksson, O.; Finnveden, G. Energy Recovery from Waste Incineration—The Importance of Technology Data and System Boundaries on CO₂ Emissions. Energies 2017, 10, 539. [CrossRef]

26. Di Matteo, U.; Nastasi, B.; Albo, A.; Garcia, D.A. Energy Contribution of OFMSW (Organic Fraction of Municipal Solid Waste) to Energy-Environmental Sustainability in Urban Areas at Small Scale. Energies 2017, 10, 229. [CrossRef]

27. Kourkoumpas, D.S.; Karellas, S.; Kouloumondras, S.; Koufodimos, G.; Grammelis, P.; Kakaras, E. Comparison of Waste-to-Energy Processes by Means of Life Cycle Analysis Principles regarding the Global Warming Potential Impact: Applied Case Studies in Greece, France and Germany. Waste Biomass Valorization 2015, 6, 605–621. [CrossRef]

28. Thanopoulos, S.; Karellas, S.; Kavrakos, M.; Konstantellos, G.; Tzempelikos, D.; Kourkoumpas, D. Analysis of Alternative MSW Treatment Technologies with the Aim of Energy Recovery in the Municipality of Vari-Voula-Vouliagmeni. Waste Biomass Valorization 2018. [CrossRef]

29. Ramos, A.; Teixeira, C.A.; Rouboa, A. Environmental Analysis of Waste-to-Energy—A Portuguese Case Study. Energies 2018, 11, 548. [CrossRef]

30. Saidani, M.; Yannou, B.; Leroy, Y.; Cluzel, F. Alissa Kendall, A taxonomy of circular economy indicators. J. Clean. Prod. 2019, 207, 542–559. [CrossRef]

© 2019 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (http://creativecommons.org/licenses/by/4.0/).

