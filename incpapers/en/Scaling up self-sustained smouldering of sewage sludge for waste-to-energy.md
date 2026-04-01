## Page 1

Open Research Online

Citation

Rashwan, Tarek L.; Fournie, Taryn; Torero, José L.; Grant, Gavin P. and Gerhard, Jason I. (2021). Scaling up self-sustained smouldering of sewage sludge for waste-to-energy. Waste Management, 135 pp. 298–308.

URL

https://oro.open.ac.uk/86181/

License

(CC-BY-NC-ND 4.0) Creative Commons: Attribution-Noncommercial-No Derivative Works 4.0

https://creativecommons.org/licenses/by-nc-nd/4.0/

Policy

This document has been downloaded from Open Research Online, The Open University's repository of research publications. This version is being made available in accordance with Open Research Online policies available from Open Research Online (ORO) Policies

Versions

If this document is identified as the Author Accepted Manuscript it is the version after peer review but before type setting, copy editing or publisher branding

## Page 2

SCALING UP SELF-SUSTAINED SMOULDERING OF SEWAGE SLUDGE FOR

WASTE-TO-ENERGY

Tarek L. Rashwan<sup>a, b\*</sup>, Taryn Fournie<sup>a</sup>, José L. Torero<sup>c</sup>, Gavin P. Grant<sup>d</sup>, Jason I. Gerhard<sup>a</sup>

<sup>a</sup> Department of Civil and Environmental Engineering, The University of Western Ontario, London, Ontario, N6A 5B9, Canada. E-mail addresses: trashwan@yorku.ca (T. L. Rashwan), tfourni4@uwo.ca (T. Fournie), jgerhard@uwo.ca (J. I. Gerhard).

<sup>b</sup> Department of Civil Engineering, Lassonde School of Engineering, York University, Toronto, Ontario, M3J 1P3, Canada<sup>1</sup>

<sup>c</sup> Department of Civil, Environmental and Geomatic Engineering, University College London, London, WC1E 6BT, UK. E-mail address: j.torero@ucl.ac.uk (J. L. Torero).

<sup>d</sup> Savron, Etobicoke, Ontario, M8X 1Y9, Canada. E-mail address: ggrant@savronsolutions.com (G. P. Grant).

<sup>*</sup> Corresponding author at: Department of Civil Engineering, Lassonde School of Engineering, York University, Toronto, Ontario, M3J 1P3, Canada.

<sup>1</sup> Present address

Word count: 6674/6500 words

One file containing supplementary material is available.

## Page 3

Abstract: Self-sustained smouldering combustion presents strong potential as a green waste-to-energy technique for a range of wastes, especially those with high moisture content like wastewater sewage sludge. While well demonstrated in laboratory experiments, there is little known about scaling up this process to larger, pilot commercial reactors. This paper addresses this knowledge gap by systematically conducting and analyzing experiments in a variety of reactors extending beyond the laboratory scale. This work reveals a robust treatment regime. However, it also identifies potential complications associated with perimeter heat losses at scale. Two key impacts, on the smouldering reactions and the air flux flow patterns, are shown to potentially degrade treatment if not properly understood and managed. Altogether, this study provides novel insight and guidance for scaling up smouldering science into practical, waste-to-energy systems.

Key words: Smoldering combustion, Local thermal non-equilibrium, Wastewater treatment, Sewage sludge, Process scale-up, Heat losses

## Page 4

Abbreviations
CEMS Continuous emissions monitoring system
DRUM Oil-drum sized reactor
IPM Inert porous media
LAB Laboratory reactor
LTNE Local thermal non-equilibrium
MC Wet mass basis moisture content
NDT Non-dimensional time
TC Thermocouple
WWTP Wastewater treatment plant

Latin Letters
\(a_{sg}\) Specific surface area, m\(^{-1}\)
\(C_p\) Specific heat capacity, J kg\(^{-1}\) K\(^{-1}\)
\(d_p\) Particle diameter, m
\(h_{sg}\) Interfacial heat transfer coefficient, W m\(^{-2}\) K\(^{-1}\)
\(k\) Thermal conductivity, W m\(^{-1}\) K\(^{-1}\)
\(\dot{m}\) Mass flux, kg m\(^{-2}\) s\(^{-1}\)
\(\dot{m}\) Effective mass flux, kg m\(^{-2}\) s\(^{-1}\)
\(Nu\) Nusselt number, -
\(Pr\) Prandtl number, -
\(r_o\) Outer radius, m
\(Re\) Reynold's number, -
\(t_c\) Characteristic time, s
\(t_{ig}\) Ignition time, s
\(t_f\) Final time, s
\(T_{peak}\) Maximum temperature, K
\(T_{amb}\) Ambient temperature, K
\(u_g\) Darcy flux, m s\(^{-1}\)
\(v_{oxid}\) Smouldering propagation velocity, m s\(^{-1}\)
\(v_{cool}\) Cooling velocity, m s\(^{-1}\)
\(x_c\) Characteristic distance, m

Greek Symbols
\(\delta\) Small dimensionless parameter, -
\(\mu\) Dynamic viscosity, Pa·s
\(\xi\) Dimensionless distance, -
\(\rho\) Density, kg m\(^{-3}\)
\(\sigma\) Stephan Boltzmann constant, W m\(^{-2}\) K\(^{-4}\)
\(\tau\) Dimensionless time, -
\(\phi\) Porosity, -
\(\Delta T\) Temperature difference, K
\(\Delta \theta\) Dimensionless difference between gas and solid temperatures, -

## Page 5

Constant, - 

Initial
Ambient
Approximate
Volume averaged
Characteristic
Cooling
Effective
Final
Fitted
Gas/air
Ignition
Injected
Radial
Solid/sand
Surface
Axial

## Page 6

1. Introduction

Smouldering combustion is emerging as a viable waste-to-energy approach (Gianfelice et al., 2019; Serrano et al., 2020; Wyn et al., 2020; Yermán, 2016). Across disciplines, smouldering is being used for environmentally beneficial purposes: to treat stockpiles of hazardous organic waste (Thomas et al., 2020; Zhao et al., 2021), clean contaminated land (Grant et al., 2016; Vidonish et al., 2016), provide off-grid solutions for sanitation challenges (Saberi et al., 2020; Somorin, 2020; Yermán, 2016), and recover resources from a variety of waste streams (Feng et al., 2020; Manelis et al., 2016; Wyn et al., 2020). Smouldering presents especially strong potential in managing the sludge by-product from wastewater treatment plants (WWTPs), hereafter termed sewage sludge.

Sewage sludge is notoriously difficult to treat in WWTPs and its management is often responsible for more than 50% of a WWTP’s operating expenses (Spinosa and Vesilind, 2001). These high expenditures reflect the high-energy intensity of common sludge processing (e.g., thickening, dewatering, chemical treatment) and end-use techniques (e.g., incineration, land application, landfilling) (Metcalf and Eddy, 2003; Oleszkiewicz and Mavinic, 2002; Shannon et al., 2008). Currently, WWTPs are evolving to minimize their energy consumption, aiming to become net energy positive (McCarty et al., 2011; Tyagi and Lo, 2013). At the same time, WWTPs are retooling to better recover valuable resources (Harder et al., 2019; Peccia and Westerhoff, 2015). Smouldering combustion is emerging as a promising method to support both of these objectives (Torero et al., 2020; Wyn et al., 2020; Yermán, 2016).

Smouldering is a flameless form of combustion, typically observed as the red, glowing surface of charcoal in a traditional barbecue (Ohlemiller, 1985; Torero et al., 2020).

## Page 7

Smouldering is sustained as oxygen in the air directly reacts with the surface of a condensed phase fuel (solid or liquid) comprising or embedded within a porous medium. In most cases, smouldering is limited by oxygen diffusion from the bulk pore space to the reacting surface of the fuel (Ohlemiller, 1985; Williams, 1977). Consequently, the smouldering heat release rate is often controlled by the porous media properties and results in low temperatures and slow spread rates compared to other combustion processes (e.g., incineration) (Ohlemiller, 2008; Torero et al., 2020). These properties can lead to persistent, dangerous smouldering fires that are difficult to detect in porous solid fuels, e.g., home furniture (Rein, 2016), peatlands (Rein, 2013), coal fields (Song and Kuenzer, 2014), and stored biomass (Fernandez-Anez et al., 2020). However, smouldering may also be harnessed for engineered applications (Deng et al., 2020; Gerhard et al., 2020; Shi et al., 2017; Torero et al., 2020; Wyn et al., 2020; Yermán, 2016).

Emerging applications of smouldering use the energy embedded within otherwise problematic wastes to drive “self-sustaining” thermal treatment; that is, only a small amount of external energy is required for ignition, and then subsequent smouldering is sustained by the energy released by the exothermic reactions (Gerhard et al., 2020; Torero et al., 2020). Therefore, no external energy is required after ignition. The process is self-sustaining as long as the rate of heat released from smouldering exceeds the rate of heat lost near the reactions. To achieve these desirable “green” operating conditions, many applications mix the wastes within inert porous media, e.g., sand (Gianfelice et al., 2019; Pironi et al., 2009; Rashwan et al., 2016; Serrano et al., 2020; Yermán et al., 2015), soil (Sabadell et al., 2019; Sabadell et al., 2018; Salman et al., 2015), zirconium oxide beads (Saberi et al., 2020). These mixtures have been shown to foster self-sustaining

## Page 8

smouldering with high moisture content (MC, wet mass basis) wastes that are otherwise challenging to manage, e.g., > 70% MC faeces (Yermán, 2016; Yermán et al., 2015; Yermán et al., 2016), 80% MC sewage sludge (Rashwan et al., 2016), and 85% MC anaerobic digestate mixed with coco coir (fibre) (Serrano et al., 2020). There are multiple reasons to mix the fuel with inert porous media: (i) good airflow permeability can be achieved to deliver the oxidant to the reacting fuel surface and promote forward convective heat transfer, (ii) the exposed specific surface area of the fuel may be increased to promote high reactivity, and (iii) the heat evolved from smouldering may be recycled within the porous material (Pironi et al., 2009; Rashwan et al., 2016; Serrano et al., 2020; Torero et al., 2020) (much like a porous burner (Ellzey et al., 2019)), which provides a buffer against extinction and thereby improves the robustness of the smouldering system (Torero et al., 2020; Zanoni et al., 2019a, b).

The smouldering front, which propagates through space with a measurable velocity, is comprised of a series of zones, each of which are characterized by dominant physical and chemical processes (Fig. 1). When smouldering propagates in the direction of air flow (i.e., forward smouldering (Ohlemiller and Lucca, 1983; Williams, 1977)) the zones common to many smouldering systems are the: inert heating zone, reaction zone, and cooling zone. The inert heating zone is reactionless and characterized by endothermic physical processes like fuel preheating and phase changes (e.g., water boiling/evaporation). Exothermic reactions (primarily fuel oxidation) and endothermic reactions (primarily pyrolysis) compete within the reaction zone (Hadden et al., 2013; Zanoni et al., 2020a), though pyrolysis generally progresses ahead of oxidation in forward smouldering (Moussa et al., 1977; Williams, 1977). In most smouldering applications, the

## Page 9

reaction zone is quite thin, [O(0.001-0.01 m)] (Baud et al., 2015; Martins et al., 2010; Pozzobon et al., 2017; Zanoni et al., 2019a). Like the inert heating zone, the cooling zone is also reactionless and is characterized by convective cooling and perimeter heat losses to the environment. This is because most smouldering applications consume all fuel within the reaction zone and drive fuel-limited propagation (Fatehi and Kaviany, 1994; Rashwan, 2020; Torero et al., 2020). Heat transfer within the cooling zone fundamentally results from the exchange between the hot porous media and incoming cool air (i.e., local thermal non-equilibrium, LTNE) (Rashwan et al., 2021b; Zanoni et al., 2017, 2019c). In most smouldering applications using inert porous media, the cooling zone grows throughout propagation as much of the energy released from smouldering is stored here (Rashwan et al., 2021b; Zanoni et al., 2019a, b). Therefore, the cooling zone is much larger than the reaction zone [> O(0.1 m)] and highly susceptible to perimeter heat losses (Rashwan et al., 2021b). All three zones evolve with time, and therefore lead to a highly dynamic system (Torero et al., 2020).

Engineers are scaling up applied smouldering systems out of the laboratory to solve challenging environmental problems, primarily for land remediation and hazardous waste management (e.g., (Gerhard et al., 2020; Sabadell et al., 2019; Sabadell et al., 2018; Scholes et al., 2015; Solinger et al., 2020; Thomas et al., 2020)). However, like all novel technologies, there are new, previously unforeseen phenomena that emerge through scaling up. Though smouldering high MC biomass wastes like WWTP sewage sludge has shown strong promise in laboratory studies (e.g., (Feng et al., 2020; Rashwan et al., 2016; Serrano et al., 2020; Yermán et al., 2015)), only one study has smouldered these wastes in larger, prototype-sized reactors (Feng et al., 2021). These high MC wastes can

## Page 10

foster a weaker form of smouldering than most remediation or hazardous applications because of the large water fractions and lower calorific values (Torero et al., 2020). Therefore, smouldering systems for these high MC wastes need to be designed to operate robustly to avoid localized extinction that can negatively impact treatment success (Zanoni et al., 2019a, b, 2020b).

As the lateral length scale of the smouldering reactor increases, the influence of the perimeter heat losses on the global (i.e., whole system) energy balance decreases. Indeed, for smouldering granular activated carbon mixed in sand, the system energy efficiency increased from 65 ± 3% to 86 ± 5% when increasing reactor radius from 0.08 m to 0.3 m because of the improved heat retention (Rashwan et al., 2021b, c). This suggests that larger reactors may be ideal for encouraging more robust self-sustained smouldering conditions.

However, perimeter heat losses may also negatively influence the smouldering front by changing the distribution of air flux (i.e., temperature gradients in the cooling zone can lead to non-uniform air flux) (Rashwan et al., 2021a) and/or form an unreacted crust near the wall (i.e., temperature gradients in the reaction zone ca lead to non-uniform reactions) (Pironi et al., 2009; Rashwan et al., 2021a; Zanoni et al., 2020b). These potential negative effects – and the balance between the positive and negative effects at scale – are not well understood. Prototype-sized experimental studies are therefore necessary to clarify how these effects may emerge and impact larger smouldering systems, particularly for high MC wastes like sewage sludge.

This study explores use of self-sustained smouldering for treating sewage sludge in large reactors beyond typical laboratory sizes towards more practical scales. A main objective

## Page 11

of this study is to integrate, synthesize, compare, and obtain trends and conclusions from a wide range of experiments with different conditions. In doing so, a robust treatment regime was identified. However, new challenges were uncovered that can occur due to perimeter heat losses. By combining detailed experimental analysis and analytical modelling, the potential for such heat losses to cause non-uniform air flux and non-uniform reactions in certain systems, and thereby impair overall performance, were demonstrated. This new understanding now provides insights that are critical to scaling up towards successful commercial applications. Altogether, this study provides new guidance for commercial scale waste-to-energy smouldering systems so that that can operate robustly for a wider range of wastes.

## Page 12

2. Methodology

20 forward smouldering experiments were conducted following published smouldering methods, including using a constant injected air flux in highly instrumented reactors (Table 1). While these experiments used varying methodologies (e.g., ignition procedures) over a wide range of operational conditions, the results targeted are quite general and unaffected by these methodology differences. Moreover, all experiments were self-sustaining and experienced good smouldering through the centre of the column; though, all high MC (> 70%) DRUM experiments exhibited slow smouldering velocities due to channelling around the unburned crust near the reactor wall (noted in Table 1 and explored in detail in Section 3). The reactors were either 0.08 m radius (LAB) or 0.30 m in radius (DRUM). These experiments included continuous measurement of axial and radial temperatures, mass loss, and emissions (CO, CO₂, and O₂). The instrumentation for every experiment is detailed in the Supplementary Materials, Section S.1. The fixed beds comprised of sewage sludge mechanically mixed with coarse grain and lightly packed into the reactors. The dry fuel/sand fractions varied between 36 – 60 g dry fuel kg⁻¹ sand in all experiments, which is a consistent range with similar studies (e.g., (Feng et al., 2021; Rashwan et al., 2016; Yermán et al., 2015)). After ignition at the base of the reactor, the heater was turned off and all experiments supported self-sustained smouldering propagation. All high MC experiments (> 70% MC) used virgin sludge directly from the WWTP. All low MC experiments (< 70% MC) dried the sludge to the desired MC and were used to better understand the sensitivity to MC. Additional details on the established experimental methods are available in (Pironi et al., 2011; Pironi et al., 2009; Rashwan et al., 2016; Rashwan et al., 2021a; Switzer et al., 2009; Switzer et al.,

## Page 13

2014), and the experimental setups, sewage sludge properties, and methodologies used are further detailed in the Supplementary Materials, Section S.1.

Table 1 summarizes key experimental conditions and results. The experiments used varying fuel fractions, moisture content, and air fluxes, and therefore fostered a broad spectrum of robustness behaviour. The methodology from (Rashwan et al., 2021a) was used to analyze the heat transfer within the cooling zone affected by non-uniform air flux, where a summary of that methodology is included in the Supplementary Materials, Section S.2. Section S.2 also identifies the characteristic heat transfer time scales, which are discussed later in Section 3.2.

## Page 14

3. Results and discussion

3.1. Experimental results highlighting the effects of perimeter heat losses on applied smouldering performance

Figure 2 presents the centreline and wall temperature histories from DRUM S7. The centreline results show characteristic smouldering temperatures that indicate the reaction is self-sustaining there (Rashwan et al., 2016; Torero et al., 2020; Yermán et al., 2015). Conversely, the wall temperatures show smouldering did not occur there as the temperatures were well below 200°C. This behaviour was characteristic of all sewage sludge DRUM experiments with ≥ 72% MC at the same air flux (i.e., DRUM S6-S9, see the Supplementary Materials, Figs. S.5 and S.8).

Figure 3 presents the centreline temperature histories from DRUM S9 and S10, which decreased the sand dilution by increasing the fuel concentration to 222 from 153 gfuel kg<sup>-1</sup>sand used in DRUM S7 (see Table 1). Like Fig. 2(a), the centreline results in Fig. 3 show characteristic smouldering temperatures that indicate the reaction was self-sustaining. However, by decreasing the sand dilution, DRUM S9 and S10 became more sensitive to non-uniform air flux. This sensitivity to sand dilution is observed in multiple applied smouldering studies and is a combination of factors affecting the local energy balance near the smouldering reactions (e.g., surface area for combustion, local air velocities) and global energy balance around the whole system (e.g., physical integrity of the mixture, heat and mass transfer surrounding combustion) (Gianfelice et al., 2019; Rashwan et al., 2016; Serrano et al., 2020; Torero et al., 2020; Yermán et al., 2015).

## Page 15

Figure 3 shows severe air channeling in both DRUM S9 and S10; this is observed by centreline TCs in the air above the fuel bed (i.e., TCs 8-11 at 0.6-0.9 m) heating before the front reached the top of the fuel bed (just above TC 5 at 0.5 m). This shows that hot air short-circuited the smouldering region in the centre of the reactor, flowing instead near the wall. Air channelling was most pronounced in DRUM S9 and S10; only minor air channeling was observed in DRUM S4-S8 (Figs. 2 and S.5). Moreover, air channelling was more severe in DRUM S10 (Fig. 3(b)) than in DRUM S9 (Fig. 3(a)), as the hot air exited the reactor approximately 150 and 75 minutes before the smouldering front reached 0.5 m, respectively.

However, unlike DRUM S6-S9, DRUM S10 experienced combustion near the walls and exhibited a thinner crust formation (see the Supplementary Materials, Fig. S.9). This thin crust resulted because the effect of non-uniform reactions was minimized in DRUM S10 with the high applied air flux (which supported sufficiently robust smouldering near the wall to resist extinction), but the effect of non-uniform air flux was maximized. Therefore, even though DRUM S10 experienced more robust combustion near the walls, the temperatures near the walls were still cooler than the centre because of perimeter heat losses in the cooling zone. This lateral temperature difference and high air flux facilitated more severe non-uniform air flux that caused a highly distorted smouldering front (further discussed below in Section 3.2). Therefore, air channelling in DRUM S10 primarily occurred after the highly distorted smouldering front reached the top of fuel bed near the wall \~40 min after turning off the heater (\~150 min in Fig. 3, when the air temperatures above the fuel bed, TCs 8-11, began to rise). See an expanded discussion on DRUM S10 in the Supplementary Materials, Figs. S.9 and S.10.

## Page 16

Figure 4 collects the centreline temperatures behind the smouldering front (i.e., in the cooling zone, Fig. 1) measured near the end of propagation (when the last TC in the fuel bed peaked) from select DRUM experiments with relatively short ignition periods. The following analysis targets the key evidence that most clearly shows the presence of non-uniform air flux in the reaction-less cooling zone, following the methodology developed by Rashwan et al. (2021a) (see extra details in the Supplementary Materials, Section S.2).

The experimental results in Fig. 4 are compared to modelled curves using Eqs. (S.11-S.13) with the values from Tables 1 and S.1. Figure 4 shows the results from two modelled curves per experiment that used either (i) the injected air flux \(\left(\dot{m}_{g,inj}^{\prime\prime}\right)\), which assumed non-uniform air flux did not occur, and (ii) the fitted effective air flux \(\left(\dot{m}_{g,fit}^{\prime\prime}\right)\), which assumed non-uniform air flux did occur. The \(\dot{m}_{g,fit}^{\prime\prime}\) fitting minimized the difference between the modelled curve (ii) and experimental data at the beginning of the cooling front from 0 to 0.1 m in DRUM S5-S9 and 0 to 0.2 m in DRUM S10 (because the cooling front travelled further in DRUM S10 with the higher applied air flux, see Table 1).

Figure 4 shows that flow divergences due to non-uniform air flux lowered the effective axial convection along the reactor centreline. This is because the centreline was the hottest region in the reactor and had the greatest resistance to flow (with the highest air densities and lowest air viscosities) (Lutsenko, 2018; Rashwan et al., 2021a; Zanoni et al., 2021). This is shown by comparing the black and grey curves in Fig. 4, which show the effective axial mass fluxes were less than the applied air fluxes in all frames. Furthermore, the \(\dot{m}_{g,fit}^{\prime\prime}/\dot{m}_{g,inj}^{\prime\prime}\) values in Fig. 4 show that cooling in DRUM S5-S9 was similarly impacted by non-uniform air flux as all values are between 0.462-0.565. These

## Page 17

results align with the findings from Rashwan et al. (2021a), who showed a similar degree of non-uniform air flux in experiments with sand and granular activated carbon in the same DRUM experimental setup and similar applied air fluxes. However, DRUM S10 exhibited the slowest cooling along the centreline with a very high applied air flux, resulting in \(\tilde{m}_{g,fit}' / \tilde{m}_{g,inj}' = 0.270\) (which aligns with the discussion around Fig. 3 and below in Section 3.2). Furthermore, the grey line in Fig. 4(f) shows that, by assuming \(\tilde{m}_{g,inj}'\), cooling along the centreline was so fast that the whole domain was predicted to cool to ambient temperatures by the end of propagation. This comparison is the strongest contrast in Fig. 4, as the observed cooling shown in the data points in Fig. 4(f) was much slower. Altogether, Fig. 4 visualizes the effects of non-uniform air flux on the cooling zone, which impacted all experiments compared (DRUM S5-S10). However, the extent of flow non-uniformity was sensitive to the applied air flux, as it was highest in DRUM S10 with the highest applied air flux.

Figure 5 collects the mean centreline smouldering velocities from all sewage sludge experiments with an injected air flux less than 10 cm s\(^{-1}\) and highlights their key trends within the context of other applied smouldering results. Like many other studies (e.g., (Baud et al., 2015; Pironi et al., 2009; Rein, 2016; Switzer et al., 2014; Yermán et al., 2015; Yermán et al., 2016; Yermán et al., 2017; Zanoni et al., 2019a)), Fig. 5 shows the linear relationship between \(v_{oxid}\) and injected air flux, which signals that increased air flow increased forward heat transfer and oxygen supply and promoted faster smouldering propagation. As seen in Fig. 5, the propagation velocity in all DRUM experiments with sewage sludge were characteristically lower than all other examples. The reasons governing this behaviour are discussed below.

## Page 18

Robust smouldering velocities from experiments mixing coarse grain sand with: (i) sewage sludge in the LAB reactor (by Rashwan et al. (2016) and new experiments detailed in Table 1), (ii) coal tar in multiple sized reactors by Switzer et al. (2014), and (iii) granular activated carbon in the LAB reactor by Duchesne et al. (2020) all illustrate the harmonized behaviour of robust smouldering under a range of experimental conditions (e.g., fuel type, fuel concentrations, fuel MC, reactor size/type, ignition procedure). These robust experiments scatter around the linear best fit line from (Rashwan et al., 2016) and indicate similar, approximately one-dimensional, fuel-limited smouldering propagation (Torero et al., 2020). In other words, the injected air flux governed the smouldering propagation velocity under these robust conditions.

Weak smouldering velocities are also highlighted in Fig. 5, which scatter around the linear best line from (Rashwan et al., 2016). The smouldering velocities in LAB experiments were lowered as water boiling/evaporation interacted with the reaction zone, either due high MC (i.e., 79%) sewage sludge (Rashwan et al., 2016) or because of poor mixing (LAB S5(2)). In both cases, smouldering robustness decreased from a diminished local energy balance. This is because high MC fuel did not dry completely ahead of smouldering and poorly mixed wet fuel/sand had: (i) a lower surface area available for smouldering and (ii) a slower drying rate due to more water being bound in large, unmixed fuel particles, which also may have not completely dried ahead of smouldering (see a picture of the LAB S5(2) mixture and discussion in the Supplementary Materials, Fig. S.4). Therefore, both high MC fuel and poorly mixed wet fuel/sand are expected to decrease smouldering robustness by dropping the effective heat of smouldering, resulting in lower peak temperatures and propagation velocities (Rashwan et al., 2016). If either effect is

## Page 19

sufficiently severe, extinction will occur. Yermán et al. (2017) provides detailed discussion and results on this type of transition to non-robust smouldering due to increasing MC, which aligns with many other experimental studies (e.g., Rashwan et al., 2016; Serrano et al., 2020; Wyn et al., 2020; Yermán et al., 2015; Yermán et al., 2016)).

Most importantly, Fig. 5 shows the smouldering velocities in all DRUM sewage sludge experiments were characteristically slow (roughly 50% of robust smouldering at the same injected air flux). These results align with the findings from Feng et al. (2021). Unlike the cooling characteristics in Fig. 4, Fig. 5 shows the unburned crust had a strong impact on the smouldering velocities. These slow velocities in experiments using high MC sewage sludge (> 70% in DRUM S1-S3 and S6-S9) are hypothesized because air channelled through the unburned crust (formed from non-uniform reactions, seen in the photos in Fig. 5). The crust was roughly 0.01-0.1 m thick and contained ~1-6% of the smoulderable sludge mass. This shows the combination of non-uniform air flux and non-uniform reactions severely slowing smouldering propagation. This phenomenon is similar to differences in permeabilities leading to airflow distortions and air channelling in other combustion systems using porous media (e.g., (Glazov et al., 2017; Solinger et al., 2020; Taira, 2020; Wang et al., 2021)). However, the air channelling here is expected to be driven by differences in air thermophysical properties. This is hypothesized because some LAB experiments experienced a similar crust formation as those seen in the DRUM experiments in Fig. 5, but did not experience the same severe drop in propagation velocities as the DRUM experiments (examples are shown in the Supplementary Materials, Fig. S.3 and discussed in Section S.3).

## Page 20

As seen in the photos from Fig. 5, the low MC DRUM experiments (i.e., DRUM S4 and S5 with 3.2% and 40% MC, respectively) did not develop a significant crust like in the high MC DRUM experiments (i.e., \(\geq 72\%\) MC in DRUM S6-S9). As the sewage sludge MC increased in the DRUM experiments, the resulting velocities significantly decreased below the weak smouldering velocities from (Rashwan et al., 2016) (highlighted on Fig. 5 with the downward arrow showing the transition from the low MC experiments [DRUM S4 and S5] to high MC experiments [DRUM S6-S9]). These lower velocities in the DRUM experiments also coincided with decreased centreline peak temperatures and heating rates, which did not occur in the LAB experiments at the same experimental conditions (Supplementary Materials, Figs. S.6 and S.7). Therefore, these results show the smouldering robustness of DRUM experiments were more susceptible than the LAB experiments to the channelling from non-uniform reactions and non-uniform air flux. The other high MC DRUM experiments in Fig. 5 (DRUM S1-S3) show the persistence of channelling at low injected air fluxes (< 5 cm s\(^{-1}\)).

From another perspective, the effect of air channelling on smouldering controllability is highlighted in the non-dimensional mass loss rates in Fig. 6 from select experiments with minimal initial experimental effects and physical perturbations. The mass was made non-dimensional with the combustible mass in the system and the time was made non-dimensional with the ignition time (identified from the inflection in the mass loss curve) and end of propagation time assuming robust propagation (identified from dividing the pack height by the expected robust smouldering velocity empirical equation from (Rashwan et al., 2016) at the applied air flux). See additional details on this methodology in the Supplementary Materials, Section S.4.

## Page 21

Figure 6 isolates the consequence of non-uniform air flux on mass loss behaviour. No mass loss curve in Fig. 6 extends completely to -1, as some sewage sludge remained unburned along the edges in all experiments (common to many smouldering systems, e.g., (Pironi, 2009; Pironi et al., 2009; Rashwan, 2015; Zanoni et al., 2020b)). However, Fig. 6 shows that LAB S7 and S8 were least affected by non-uniform air flux and air channelling as \(\sim 96\%\) and \(\sim 95\%\) of the mass was lost steadily from the reactor, respectively, as the smouldering front propagated nearly uniformly up the reactor and concluded abruptly near non-dimensional time (NDT) = 1 (where the minimum masses in LAB S7 and S8 are plotted at NDT = 1.2 and 1.4, respectively). This aligns with their robust smouldering behaviour observed in Fig. 5. However, DRUM S9 and S10 were both strongly affected by non-uniform air flux, as their mass loss curves plateaued far beyond NDT = 1 (i.e., their minimum masses were reached at NDT = 4.6 and 7.4, respectively). In the context of applied smouldering, these tailing mass loss curves represent a process inefficiency, as it lengthens the overall processing time. Agreeing with the hot air breakthroughs observed in Fig. 3, this inefficiency grew the most in DRUM S10, which took the longest to finish propagating relative to its applied air flux.

3.2. The fundamental drivers of non-uniform air flux: A hypothesis to harmonize results

Figures 2-6 highlight the complicated behaviour observed in the DRUM experiments due to perimeter heat losses, which is hypothesized to have resulted from the combined effects of non-uniform air flux and non-uniform reactions. These interacting phenomena are shown in Fig. 7, which summarizes new insights from the experiments presented in this manuscript. The problem is simplified in Fig. 7, as radial flow vectors in the cooling

## Page 22

zone will ultimately lead to non-uniform air flux in the cooling zone (Lutsenko, 2018; Rashwan, 2020; Rashwan et al., 2021a). Figure 7 shows the key impact of non-uniform air flux on the axial component of the air vectors driving concave front distortions on both the smouldering and cooling fronts when the system is: adiabatic (Fig. 7(a)), non-adiabatic and affected by non-uniform air flux but minimally affected by non-uniform reactions – as robust smouldering occurs across the whole cross section (Fig. 7(b)), and affected by both non-uniform reactions and non-uniform air flux (Fig. 7(c)). As described above, non-uniform reactions may lead to the formation of an unburned crust near the reactor walls (Fig. 7(c)). These unburned sections effectively reduce the net energy generated at the smouldering front. Moreover, these unburned edges may be much cooler than the smouldered region (as seen in Fig. 2) and provide a preferential conduit for air flow. Therefore, the effect of non-uniform air flux may be exacerbated and lead to air channelling through the unreactive crust, which will reduce the air flux into the reaction zone driving smouldering in Fig. 7. In other words, air bypasses smouldering reactions entirely along the cooler, unreactive regions near the wall in Fig. 7(c). However, non-uniform air flux still outcompetes non-uniform reactions within the smouldering region and drives a concave distortion in the centre of the reactor (which aligns with observations and theory from Rashwan et al. (2021a) and experiments here using multi-point TCs that are discussed in the Supplementary Materials, Fig. S.2). Altogether, these unburned edges can reduce the oxygen supply to the reaction zone, inhibit forward heat transfer, and lower the net energy generated at the front. Figure 7(c) shows decreased smouldering robustness, which will manifest as slower smouldering velocities (as seen in

## Page 23

Fig. 5), lower peak temperatures and heating rates (as seen in Figs. S.6 and S.7), and in critical cases lead to non-self-sustaining smouldering.

Figures 5 and 6 show that the effects of non-uniform air flux driving air channelling were more severe in the DRUM experiments than the LAB experiments (though both showed crust formations from non-uniform reactions). Therefore, the extra sensitivity observed in the DRUM experiments is hypothesized to result from scale-related differences in the radial and axial heat transfer. In other words, the radial temperature differences in the cooling zone, which led to non-uniform air flux and air channelling, persisted longer in the DRUM than LAB experiments. This is because radial temperature differences in the cooling zone, and associated air thermophysical differences, dissipate primarily from radial diffusion out of the reactor (Pozzobon et al., 2017; Rashwan et al., 2021b). As the reactor radius increased, so did the characteristic radial heat transfer time \(\left(t_{c,r} = \left(\rho C_p\right)_{bulk} r_0^2 / k_{bulk}\right)\). However, the characteristic bulk axial heat transfer time \(\left(t_{c,x} = \left(\rho C_p\right)_{bulk} k_{bulk} / \left(\dot{m}_{g,inj}' C_{pg}\right)^2\right)\) was unaffected by reactor radius (see Eqs. (S.8) and (S.10), where the injected mass flux, \(\dot{m}_{g,inj}'\), governs bulk axial heat transfer). It is hypothesized that the degree of non-uniform air flux scales qualitatively with the ratio of these time scales, i.e., non-uniform air flux increases with \(t_{c,r} / t_{c,x} = \left(r_0 \dot{m}_{g,inj}' C_{pg} / k_{bulk}\right)^2\). This ratio appears to explain many of the results reported in this work and the results from Rashwan et al. (2021a). This includes the differences observed between the LAB and DRUM experiments' smouldering velocities, and the increasing severity of non-uniform air flux from DRUM S9 to S10 also qualitatively scales with \(t_{c,r} / t_{c,x}\), as \(t_{c,r} / t_{c,x}\) also

## Page 24

increases with applied air flux. Therefore, the high injected air flux in DRUM S10 led to a large \( t_{c,r}/t_{c,x} \), which drove an extremely distorted smouldering front, like in Fig. 7(b).

While there have so far been few efforts to minimize or even understand the challenges associated with lateral heat losses on applied smouldering systems, the hypothesis above provides some novel insight in overcoming these challenges. That is, because lateral temperature differences in the cooling zone led to flow divergences and channelling through the unreacted crust, it would be best to dissipate these temperatures quickly throughout the cooling zone by minimizing \( t_{c,r}/t_{c,x} \). However, the full complexity of this problem is not yet understood; therefore, a multi-dimensional numerical model would be highly beneficial towards understanding the interactions between non-uniform reactions and non-uniform air flux. Here, novel experimental evidence, analyses, and hypotheses are provided to guide that future work.

## Page 25

4. Conclusions

Though applied smouldering has been shown to be a viable waste-to-energy strategy for high moisture content wastes like wastewater sewage sludge, nearly all research has focused on laboratory experiments. However, the systems needed to manage these wastes will need to be much larger. This study addressed this knowledge gap by conducting a series of sewage sludge smouldering experiments in oil-drum sized reactors. Though smouldering reactors with increased footprints benefit from improved heat retention, they can suffer from other challenges due to the combined impacts of non-uniform air flux and non-uniform reactions, both from perimeter heat losses. These challenges were studied in detail across a wide range of experimental conditions and the new understanding provides insights to overcome them. Altogether, this study provides novel guidance towards designing future waste-to-energy smouldering systems that can operate robustly using a wider range of wastes.

Heat losses within the cooling zone was shown to lead to non-uniform air flux (observed as slow cooling along the reactor centreline) and heat loses within the reaction zone led to non-uniform reactions (observed as a significant crust formation in high MC experiments). The combination of these two phenomena lead to a problematic scenario, as air channelled through the cooler unburned sections and reduced both (i) the forward heat transfer in the smouldering region and (ii) the oxygen supply to the reaction zone. As a result, smouldering systems most impacted by the combination of these two phenomena resulted in less robust smouldering with cooler peak temperatures, lower heating rates, slower propagation velocities, and reduced controllability. Moreover, increased air flux exacerbated this problem, as the smouldering front became highly

## Page 26

distorted and facilitated severe air channeling without a significant crust formation. Non-uniform air flux, leading to air channelling, was hypothesized to roughly scale with the ratio of the characteristic radial and axial heat transfer times. In qualitative agreement with this hypothesis, channelling was shown most severe in sewage sludge experiments in the large (oil-drum sized) reactor with high air flux.

Though simplified analyses have been used here to highlight the effect of perimeter heat losses on smouldering sewage sludge, the full complexity of this problem has not been resolved. A multi-dimensional numerical model would therefore be highly valuable in better understanding the interactions between non-uniform reactions and non-uniform air flux to confidently predict smouldering performance at a commercial scale. Here, unique experimental evidence (especially beyond the laboratory scale) and integrated analyses are provided to inform that future work.

## Page 27

5. Acknowledgements

Funding was provided by the Ontario Ministry of Research, Innovation, and Science; the Government of Canada through the Federal Economic Development Agency for Ontario through the Ontario Water Consortium’s Advancing Water Technologies Program (Grant SUB02392) with in-kind support from: 1) the Ontario Ministry of the Environment, Conservation and Parks and 2) Savron (a wholly owned subdivision of Geosyntec Consultants Ltd); the Water Environment Association of Ontario’s Residuals and Biosolids Research Fund Award (2018 and 2019); the Natural Sciences and Engineering Research Council of Canada (Graduate Scholarship PGSD3 - 489978 - 2016 and Grant Nos. CREATE 449311-14, RGPIN 2018-06464, and RGPAS-2018-522602); and a travel stipend to the first author from the Remediation Education Network Program. We gratefully acknowledge helpful conversations with Zia Miry and additional project support from Gudgeon Thermfire International (especially from Justin Barfett and Randy Adamski), London Ontario’s Greenway Wastewater Treatment Centre (especially from Randy Bartholomew, Michael Wemyss, and Anthony Van Rossum), Cody Murray, Megan Green, Dr. Marco Zanoni, Jiahao Wang, Joshua Brown, Brendan Evers, Thomas Mathias, Dillon Mclntyre, Jordan Teeple, Jad Choujaa, Maxwell Servos, Reid Clementino, Kia Barrow, Nick Rogowski, and Christopher Kwan.

## Page 28

486 6. References

487 Baud, G., Salvador, S., Debennest, G., Thovert, J.-F., 2015. New Granular Model
488 Medium To Investigate Smoldering Fronts Propagation—Experiments. Energ. Fuel. 29,
489 6780-6792.
490 Deng, J., Zhou, F., Shi, B., Torero, J.L., Qi, H., Liu, P., Ge, S., Wang, Z., Chen, C.,
491 2020. Waste heat recovery, utilization and evaluation of coalfield fire applying heat pipe
492 combined thermoelectric generator in Xinjiang, China. Energy 207, 118303.
493 Duchesne, A.L., Brown, J.K., Patch, D.J., Major, D., Weber, K.P., Gerhard, J.I., 2020.
494 Remediation of PFAS-Contaminated Soil and Granular Activated Carbon by Smoldering
495 Combustion. Environ. Sci. Technol. 54, 12631-12640.
496 Ellzey, J.L., Belmont, E.L., Smith, C.H., 2019. Heat recirculating reactors: Fundamental
497 research and applications. Prog. Energy Combust. Sci. 72, 32-58.
498 Fatehi, M., Kaviany, M., 1994. Adiabatic reverse combustion in a packed bed. Combust.
499 Flame 99, 1-17.
500 Feng, C., Cheng, M., Gao, X., Qiao, Y., Xu, M., 2020. Occurrence forms and
501 leachability of inorganic species in ash residues from self-sustaining smouldering
502 combustion of sewage sludge. Proc. Combust. Inst.,
503 https://doi.org/10.1016/j.proci.2020.1006.1008.
504 Feng, C., Huang, J., Yang, C., Li, C., Luo, X., Gao, X., Qiao, Y., 2021. Smouldering
505 combustion of sewage sludge: Volumetric scale-up, product characterization, and
506 economic analysis. Fuel 305, 121485.
507 Fernandez-Anez, N., Castells Somoza, B., Amez Arenillas, I., Garcia-Torrent, J., 2020.
508 Risk in Handling Solid Fuels, in: Fernandez-Anez, N., Castells Somoza, B., Amez
509 Arenillas, I., Garcia-Torrent, J. (Eds.), Explosion Risk of Solid Biofuels. Springer
510 International Publishing, Cham, pp. 15-25.
511 Gerhard, J.I., Grant, G.P., Torero, J.L., 2020. Chapter 9 - Star: a uniquely sustainable
512 in situ and ex situ remediation process, in: Hou, D. (Ed.), Sustainable Remediation of
513 Contaminated Soil and Groundwater. Butterworth-Heinemann, pp. 221-246.
514 Gianfelice, G., Della Zassa, M., Biasin, A., Canu, P., 2019. Onset and propagation of
515 smouldering in pine bark controlled by addition of inert solids. Renew. Energ. 132, 596-
516 614.
517 Glazov, S.V., Kislov, V.M., Salgansky, E.A., Rabinovich, O.S., Malinouski, A.I.,
518 Salganskaya, M.V., Pilipenko, E.N., Kolesnikova, Y.Y., 2017. Effect of local
519 rearrangements in the particle bed on the stability of filtration combustion of solid fuel.
520 Int. J. Heat Mass Transfer 108, 1602-1609.
521 Grant, G.P., Major, D., Scholes, G.C., Horst, J., Hill, S., Klemmer, M.R., Couch, J.N.,
522 2016. Smoldering Combustion (STAR) for the Treatment of Contaminated Soils:
523 Examining Limitations and Defining Success. Rem. J. 26, 27-51.
524 Hadden, R.M., Rein, G., Belcher, C.M., 2013. Study of the competing chemical
525 reactions in the initiation and spread of smouldering combustion in peat. Proc. Combust.
526 Inst. 34, 2547-2553.
527 Harder, R., Wielemaker, R., Larsen, T.A., Zeeman, G., Öberg, G., 2019. Recycling
528 nutrients contained in human excreta to agriculture: Pathways, processes, and
529 products. Crit. Rev. Environ. Sci. Technol., 1-49.

## Page 29

Kinsman, L., Torero, J.L., Gerhard, J.I., 2017. Organic liquid mobility induced by smoldering remediation. J. Hazard. Mater. 325, 101-112. Lutsenko, N.A., 2018. Numerical model of two-dimensional heterogeneous combustion in porous media under natural convection or forced filtration. Combust. Theor. Model. 22, 359-377. Manelis, G.B., Glazov, S.V., Salgansky, E.A., Lempert, D.B., Gudkova, I.Y., Domashnev, I.A., Kolesnikova, A.M., Kislov, V.M., Kolesnikova, Y.Y., 2016. Extraction of molybdenum-containing species from heavy oil residues using the filtration combustion method. Int. J. Heat Mass Transfer 92, 744-750. Martins, M.F., Salvador, S., Thovert, J.F., Debienest, G., 2010. Co-current combustion of oil shale – Part 2: Structure of the combustion front. Fuel 89, 133-143. McCarty, P.L., Bae, J., Kim, J., 2011. Domestic wastewater treatment as a net energy producer–can this be achieved? Environ. Sci. Technol. 45, 7100-7106. Metcalf and Eddy, 2003. Wastewater Engineering: Treatment and Reuse, fourth ed. McGraw-Hill Inc., New York. Moussa, N.A., Toong, T.Y., Garris, C.A., 1977. Mechanism of smoldering of cellulosic materials. Symp. (Int.) Combust. 16, 1447-1457. Ohlemiller, T., Lucca, D., 1983. An experimental comparison of forward and reverse smolder propagation in permeable fuel beds. Combust. Flame 54, 131-147. Ohlemiller, T.J., 1985. Modeling of smoldering combustion propagation. Prog. Energy Combust. Sci. 11, 277-310. Ohlemiller, T.J., 2008. Smoldering Combustion, in: DiNenno, P.J., Drysdale, D., Beyler, C.L., Walton, W.D. (Eds.), SFPE Handbook of Fire Protection Engineering, fourth ed. National Fire Protection Association, Quincy, MA, pp. 2-229-222-240. Oleszkiewicz, J., Mavinic, D.S., 2002. Wastewater biosolids: an overview of processing, treatment, and management. J. Environ. Eng. Sci. 1, 75-88. Peccia, J., Westerhoff, P., 2015. We Should Expect More out of Our Sewage Sludge. Environ. Sci. Technol. 49, 8271-8276. Pironi, P., 2009. Smouldering combustion of liquids in porous media for remediating NAPL-contaminated soils. The University of Edinburgh, Edinburgh, UK, p. 159. Pironi, P., Switzer, C., Gerhard, J.I., Rein, G., Torero, J.L., 2011. Self-sustaining smoldering combustion for NAPL remediation: laboratory evaluation of process sensitivity to key parameters. Environ. Sci. Technol. 45, 2980-2986. Pironi, P., Switzer, C., Rein, G., Fuentes, A., Gerhard, J.I., Torero, J.L., 2009. Small-scale forward smouldering experiments for remediation of coal tar in inert media. Proc. Combust. Inst. 32, 1957-1964. Pozzobon, V., Baud, G., Salvador, S., Debienest, G., 2017. Darcy Scale Modeling of Smoldering: Impact of Heat Loss. Combust. Sci. Technol. 189, 340-365. Rashwan, T.L., 2015. Self-Sustaining Smouldering Combustion as a Novel Disposal Destruction Method for Waste Water Biosolids. The University of Western Ontario, London, Canada, p. 145. Rashwan, T.L., 2020. Sustainable Smouldering for Waste-to-Energy: Scale, Heat Losses, and Energy Efficiency. The University of Western Ontario, London, Canada, p. 315.

## Page 30

Rashwan, T.L., Gerhard, J.I., Grant, G.P., 2016. Application of self-sustaining smouldering combustion for the destruction of wastewater biosolids. Waste Manage. 50, 201-212. Rashwan, T.L., Torero, J.L., Gerhard, J.I., 2021a. Heat losses in a smouldering system: The key role of non-uniform air flux. Combust. Flame 227, 309-321. Rashwan, T.L., Torero, J.L., Gerhard, J.I., 2021b. Heat losses in applied smouldering systems: Sensitivity analysis via analytical modelling. Int. J. Heat Mass Transfer 172, 121150. Rashwan, T.L., Torero, J.L., Gerhard, J.I., 2021c. The improved energy efficiency of applied smouldering systems with increasing scale. Int. J. Heat Mass Transfer 177, 121548. Rein, G., 2013. Smouldering Fires and Natural Fuels, in: Belcher, C.M. (Ed.), Fire Phenomena and the Earth System. John Wiley & Sons, pp. 15-33. Rein, G., 2016. Smoldering Combustion, in: Hurley, M.J., Gottuk, D.T., Hall Jr, J.R., Harada, K., Kuligowski, E.D., Puchovsky, M., Torero, J.L., Watts Jr, J.M., Wieczorek, C.J. (Eds.), SFPE Handbook of Fire Protection Engineering. Springer New York, New York, NY, pp. 581-603. Sabadell, G., Scholes, G., Thomas, D., Murray, C., Bireta, P., Grant, G., Major, D., 2019. Ex situ treatment of organic wastes or oil-impacted soil using a smoldering process. WIT Trans. Ecol. Environ. 231, 367-376. Sabadell, G., Thomas, D., Bireta, P., Scholes, G., Murray, C., Boulay, B., Grant, G., Major, D., 2018. Treatment of Oil-Impacted Soil and Oily Waste: Overview of Two Field Demonstration Projects, SPE International Conference and Exhibition on Health, Safety, Security, Environment, and Social Responsibility. Society of Petroleum Engineers, Abu Dhabi, UAE, pp. SPE-190566-MS. Saberi, S., Samiei, K., Iwaneh, E., Vohra, S., Farkhondehkavaki, M., Cheng, Y.-L., 2020. Treatment of fecal matter by smoldering and catalytic oxidation. J. Water Sanit. Hyg. Dev. 10, 219-226. Salman, M., Gerhard, J.I., Major, D.W., Pironi, P., Hadden, R., 2015. Remediation of trichloroethylene-contaminated soils by star technology using vegetable oil smoldering. J. Hazard. Mater. 285, 346-355. Scholes, G.C., Gerhard, J.I., Grant, G.P., Major, D.W., Vidumsky, J.E., Switzer, C., Torero, J.L., 2015. Smoldering Remediation of Coal-Tar-Contaminated Soil: Pilot Field Tests of STAR. Environ. Sci. Technol. 49, 14334-14342. Serrano, A., Wyn, H., Dupont, L., Villa-Gomez, D.K., Yermán, L., 2020. Self-sustaining treatment as a novel alternative for the stabilization of anaerobic digestate. J. Environ. Manage. 264, 110544. Shannon, M.A., Bohn, P.W., Elimelech, M., Georgiadis, J.G., Mariñas, B.J., Mayes, A.M., 2008. Science and technology for water purification in the coming decades. Nature 452, 301-310. Shi, B., Su, H., Li, J., Qi, H., Zhou, F., Torero, J.L., Chen, Z., 2017. Clean Power Generation from the Intractable Natural Coalfield Fires: Turn Harm into Benefit. Sci. Rep. 7, 5302. Solinger, R., Grant, G.P., Scholes, G.C., Murray, C., Gerhard, J.I., 2020. STARx Hottpad for smoldering treatment of waste oil sludge: Proof of concept and sensitivity to key design parameters. Waste Manage. Res. 38, 554-566.

## Page 31

Solinger, R.L., 2016. STARx Technology for Waste Oil Sludge Treatment Investigated with Numerical Modelling. The University of Western Ontario, London, Ontario. Somorin, T.O., 2020. Valorisation of Human Excreta for Recovery of Energy and High-Value Products: A Mini-Review, in: Daramola, M.O., Ayeni, A.O. (Eds.), Valorization of Biomass to Value-Added Commodities: Current Trends, Challenges, and Future Prospects. Springer International Publishing, Cham, pp. 341-370. Song, Z., Kuenzer, C., 2014. Coal fires in China over the last decade: A comprehensive review. Int. J. Coal Geol. 133, 72-99. Spinosa, L., Vesilind, P.A., 2001. Sludge into biosolids: processing, disposal, utilization. IWA publishing, London. Switzer, C., Pironi, P., Gerhard, J., Rein, G., Torero, J., 2009. Self-sustaining smoldering combustion: a novel remediation process for non-aqueous-phase liquids in porous media. Environ. Sci. Technol. 43, 5871-5877. Switzer, C., Pironi, P., Gerhard, J.I., Rein, G., Torero, J.L., 2014. Volumetric scale-up of smouldering remediation of contaminated materials. J. Hazard. Mater. 268, 51-60. Taira, K., 2020. Two-dimensional temperature distribution in a fixed bed at high spatial resolution visualized by in-situ measurement of iron-ore sintering during combustion. Fuel 272, 117735. Thomas, D., Bireta, P., McVey, K., Segal, D., Hudson, M., Sami, B.-H., Gabriel, S., 2020. A Novel, Cost Effective and Easily Scaled Solution for On-Site Treatment of Oily Wastes, International Petroleum Technology Conference. International Petroleum Technology Conference, Dhahran, Kingdom of Saudi Arabia, pp. IPTC-19951-MS. Torero, J.L., Gerhard, J.I., Martins, M.F., Zanoni, M.A.B., Rashwan, T.L., Brown, J.K., 2020. Processes defining smouldering combustion: Integrated review and synthesis. Prog. Energy Combust. Sci. 81, 100869. Tyagi, V.K., Lo, S.-L., 2013. Sludge: A waste or renewable source for energy and resources recovery? Renew. Sust. Energ. Rev. 25, 708-728. Vidonish, J.E., Zygourakis, K., Masiello, C.A., Sabadell, G., Alvarez, P.J.J., 2016. Thermal Treatment of Hydrocarbon-Impacted Soils: A Review of Technology Innovation for Sustainable Remediation. Engineering 2, 426-437. Wang, J., Grant, G.P., Gerhard, J.I., 2021. The influence of porous media heterogeneity on smouldering remediation. J. Contam. Hydrol. 237, 103756. Williams, F.A., 1977. Mechanisms of fire spread. Symp. (Int.) Combust. 16, 1281-1294. Wyn, H.K., Konarova, M., Beltramini, J., Perkins, G., Yermán, L., 2020. Self-sustaining smouldering combustion of waste: A review on applications, key parameters and potential resource recovery. Fuel Process. Technol. 205, 106425. Yermán, L., 2016. Self-sustaining Smouldering Combustion as a Waste Treatment Process, in: Kyprianidis, K.G., Skvaril, J. (Eds.), Developments in Combustion Technology. InTech, Rijeka, pp. 143-166. Yermán, L., Hadden, R.M., Carrascal, J., Fabris, I., Cormier, D., Torero, J.L., Gerhard, J.I., Krajcovic, M., Pironi, P., Cheng, Y.-L., 2015. Smouldering combustion as a treatment technology for faeces: Exploring the parameter space. Fuel 147, 108-116. Yermán, L., Wall, H., Torero, J., Gerhard, J.I., Cheng, Y.L., 2016. Smoldering Combustion as a Treatment Technology for Feces: Sensitivity to Key Parameters. Combust. Sci. Technol. 188, 968-981.

## Page 32

Yermán, L., Wall, H., Torero, J.L., 2017. Experimental investigation on the destruction rates of organic waste with high moisture content by means of self-sustained smoldering combustion. Proc. Combust. Inst. 36, 4419-4426. Zanoni, M.A.B., Rein, G., Yermán, L., Gerhard, J.I., 2020a. Thermal and oxidative decomposition of bitumen at the Microscale: Kinetic inverse modelling. Fuel 264, 116704. Zanoni, M.A.B., Torero, J.L., Gerhard, J.I., 2017. Determination of the interfacial heat transfer coefficient between forced air and sand at Reynold's numbers relevant to smouldering combustion. Int. J. Heat Mass Transfer 114, 90-104. Zanoni, M.A.B., Torero, J.L., Gerhard, J.I., 2019a. Delineating and explaining the limits of self-sustained smouldering combustion. Combust. Flame 201, 78-92. Zanoni, M.A.B., Torero, J.L., Gerhard, J.I., 2019b. Determining the conditions that lead to self-sustained smouldering combustion by means of numerical modelling. Proc. Combust. Inst. 37, 4043-4051. Zanoni, M.A.B., Torero, J.L., Gerhard, J.I., 2019c. The role of local thermal non-equilibrium in modelling smouldering combustion of organic liquids. Proc. Combust. Inst. 37, 3109-3117. Zanoni, M.A.B., Torero, J.L., Gerhard, J.I., 2020b. Experimental and numerical investigation of weak, self-sustained conditions in engineered smouldering combustion. Combust. Flame 222, 27-35. Zanoni, M.A.B., Wang, J., Gerhard, J.I., 2021. Understanding pressure changes in smouldering thermal porous media reactors. Chem. Eng. J. 412, 128642. Zhao, C., Li, Y., Gan, Z., Nie, M., 2021. Method of smoldering combustion for refinery oil sludge treatment. J. Hazard. Mater. 409, 124995.

## Page 33

Fig. 1. The characteristic temperature profile in a forward smouldering system, highlighting the 3 key zones: Inert Heating Zone, Reaction Zone, and Cooling Zone. The smouldering and cooling velocities ( \(v_{cool}\) and \(v_{oxid}\) , respectively) approximately bound these zones and the \(|dT/dx|\) profiles (dashed grey lines) highlight the temperature changes at ends of the smouldering temperature profile. Like in most applied smouldering systems, the fuel is completely consumed in the reaction zone; therefore, only ash and inert porous media (IPM) remain in the cooling zone. Example photos show (a) sewage sludge and sand mixture (DRUM S6) (b) remaining sand and ash (DRUM S7).

## Page 34

Table 1. Experimental Conditions and Key Smouldering Front Results

| Experimental Conditions | 2 Fuel/Sand [gfuel kgs⁻¹] | 3 Darcy air flux [cm s⁻¹] | Initial fuel bed height [m] ± 0.003 m | Self-sustaining? (Y/N) | Evidence of channelling? (Y/N) | Mean centreline propagation velocity [cm min⁻¹] | Mean centreline peak temperature [°C] | 4 Mean $f_{r_{CO}}$ = $CO(\%)$ + $CO_2(\%)$ | LAB ± 10% DRUM ± 2% |
|-----------------------|-----------------------------|-----------------------------|---------------------------------|-------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|
|                       | DRUM ± 2%                | DRUM ± 2%                 | DRUM ± 2%                      | DRUM ± 10%             | DRUM ± 10%                     | DRUM ± 4%                      | DRUM ± 4%                      | DRUM ± 2%                      |
| 1 Experiment          |                           |                             |                                 |                         |                                 |                                 |                                 |                                 |
| DRUM S1               | 222 | 73, 22                  | 3.0                          | 0.542                     | Y                             | Y                                 | 0.14                             | 482                              |
| DRUM S2               | 222 | 75, -a                   | 3.0                          | 0.485                     | Y                             | Y                                 | 0.15                             | -b                                 |
| 5 DRUM S3              | 222 | 75, -a                   | 1.0                          | 0.522                     | Y                             | Y                                 | 0.09                             | 436                              |
| DRUM S4               | 41.7| 3.2, 28                 | 5.0                          | 0.529                     | Y                             | N                                 | 0.38                             | 533                              |
| DRUM S5               | 60.2| 40, 24                 | 5.0                          | 0.382                     | Y                             | N                                 | 0.40                             | 512                              |
| DRUM S6               | 153 | 72, 23                 | 5.0                          | 0.621                     | Y                             | Y                                 | 0.27                             | 500                              |
| DRUM S7               | 153 | 72, 27                 | 5.0                          | 0.610                     | Y                             | Y                                 | 0.23                             | 475                              |
| DRUM S8               | 153 | 74, 22                 | 5.0                          | 0.592                     | Y                             | Y                                 | 0.24                             | 481                              |
| 6 DRUM S9              | 222 | 73, 24                 | 5.0                          | 0.641                     | Y                             | Y                                 | 0.20                             | 528                              |
| DRUM S10             | 222 | 74, 25                 | 15                         | 0.612                     | Y                             | Y                                 | 0.25                             | 459                              |
| 7 LAB S4              | 41.7| 3.2, 28                 | 5.0                          | 0.283                     | Y                             | N                                 | 0.58                             | 519                              |
| LAB S5(1)            | 60.2| 40, 24                 | 5.0                          | 0.330                     | Y                             | N                                 | 0.54                             | 533                              |
| 8 LAB S5(2)           | 153 | 71, 24                 | 5.0                          | 0.555                     | Y                             | N                                 | 0.40                             | 493                              |
| LAB S6               | 153 | 72, 23                 | 5.0                          | 0.410                     | Y                             | N                                 | 0.46                             | 519                              |
| LAB S7               | 153 | 72, 27                 | 5.0                          | 0.448                     | Y                             | N                                 | 0.48                             | 525                              |
| 9 LAB S8              | 153 | 74, 22                 | 5.0                          | 0.440                     | Y                             | N                                 | 0.49                             | 524                              |
| LAB S11(1)           | 62.9| 37, 28                 | 3.3                          | 0.320                     | Y                             | N                                 | 0.47                             | 573                              |
| LAB S11(2)           | 41.3| 3.2, 28                 | 3.3                          | 0.285                     | Y                             | N                                 | 0.41                             | 535                              |
| 7,10 LAB S12(1)       | 43.5| 3.2, 29                 | 5.0                          | 0.340                     | Y                             | N                                 | 0.53                             | 516                              |
| 5,7 LAB S12(2)        | 43.5| 3.2, 29                 | 4.6                          | 0.283                     | Y                             | N                                 | 0.46                             | 569                              |

## Page 35

Experimental Conditions' errors are estimates of experimental equipment error. Smouldering Front Results' errors estimate experimental variability as the normalized standard deviations from three DRUM and LAB repeat experiments. These errors align with similar experimental studies (Duchesne et al., 2020; Kinsman et al., 2017; Rashwan et al., 2016; Salman et al., 2015; Wang et al., 2021; Zanoni et al., 2019c).

1 The results represent averages after the heater was turned off to avoid capturing initial effects (when the front was ≥ 0.1 m from the heater) until the last TC in the fuel bed peaked (which approximately indicated the end of propagation, when the smouldering front was ≥ 0.01 m from the end of the fuel bed).

2 The total fuel mass to sand is presented, though the MC% and ash% (EPA Method 1684) varied between each sewage sludge experiment.

3 At standard temperature and pressure (21.1°C at 1 atm).

4 The percentages represent vol.% values.

5 Briefly turned off the air to collect grab samples, so the time-averaged air flux is presented; DRUM S3 used a manual rotameter to control low air flow (0-0.010 m\(^3\) s\(^{-1}\), King Instrument Company).

6 The median propagation velocity is presented, as it is most representative of overall propagation in this experiment due to abnormal centreline behaviour.

7 Mass balance results were spurious because the instrumentation caused erratic physical vibrations.

8 Weak smouldering resulted from mixture heterogeneity due to poor mixing to investigate the sensitivity to mixture quality.

9 The centreline results were approximated from TCs that were 0.003 m offset from the centre.

10 The propagation velocity was estimated with centreline and half-radius TCs and captured minor ignition effects.

a The ash content was not measured.

b CEMS-DRUM/LAB was not operational.

## Page 36

Fig. 2: The (a) centreline and (b) wall temperature histories from DRUM S7. Note that \(P_{1air}\) and \(P_{2air}\) indicate plenum temperatures from the thermocouples (TCs) in the air space below the fuel bed, see Fig. S.1.

## Page 37

Fig. 3: Centreline temperature histories from (a) DRUM S9 and (b) DRUM S10 with similar MC and fuel concentrations and air fluxes of 5.0 and 15 cm s⁻¹, respectively (further detailed in Table 1). The legend is common to (a) and (b) and the onset of hot air channelling out of the reactor is approximately noted by stars and the thermocouples (TCs) in the air above the fuel bed are bolded. Note that P1air and P2air indicate plenum temperatures from the thermocouples (TCs) in the air space below the fuel bed, see Fig. S.1.

## Page 38

Fig. 4. Centreline temperature data from (a-f) DRUM S5-S10, respectively, showing axial cooling behind the smouldering front at the end of propagation compared to the modelled sand and air temperatures from Eqs. (S.11- S.13) using either the fitted air flux \((\dot{m}_{g,fit}'', black)\) or the injected air flux \((\dot{m}_{g,inj}'', grey)\). The modelled temperatures consider the cooling time after the heater was turned off, which modelled the cooling after (a) 4 366 s, (b) 8 824 s, (c) 8 881 s, (d) 9 717 s, (e) 14 180 s, and (f) 12 578 s. The numbers beside the frame letter indicate \(\dot{m}_{g,fit}'' / \dot{m}_{g,inj}'''\). The plenum air temperature measured 0.05 m below the fuel bed was used as the 0 m temperature (see the experimental setup in Fig S.1).

## Page 39

Fig. 5: Smouldering velocity as a function of air flux in various smouldering systems using a range of fuels mixed with coarse grain sand. The error bars represent the 95% confidence interval from three repeats from (Rashwan et al., 2016). The numbered pictures show the unburned crust after excavating select sewage sludge experiments (DRUM S4-S9) and the numbers and percentages near the markers note the sewage sludge experiment number and sewage sludge moisture content (MC), respectively, where the bolded labels indicate DRUM experiments. The downward arrow highlights the decreased velocity with increased MC in the DRUM experiments. All experimental conditions are detailed in Table 1 (adapted from (Solinger, 2016)).

## Page 40

Fig. 6: Comparing non-dimensional mass loss curves between LAB S7, LAB S8, DRUM S9, and DRUM S10 sewage sludge experiments.

## Page 41

Constant $P_{\text{atm}}$ at the end of the reactor

Flat smouldering front
Curved smouldering front
Curved, slower smouldering front
(a)
(b)
(c)
Constant air flux applied at $T_{\text{amb}}, P_{\text{in}}$ increasing throughout propagation

Fig. 7. Conceptual model of the smouldering front shape: (a) flat without perimeter heat losses, (b) concaved because of non-uniform air flux, and (c) concaved because of non-uniform air flux but also slower and cooler because of air channelling through unburned sections near the wall because of non-uniform reactions. The approximate cooling front distortions are shown in blue below the smouldering front. The (i) Inert Heating Zone, (ii) Reaction Zone, and (iii) Cooling Zone are highlighted. Common pressure and temperature results are highlighted from constant air mass flux smouldering experiments.

