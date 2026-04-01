## Page 1

The benefits of flue gas recirculation in waste incineration

Giuseppe Liuzzo, Nicola Verdone *, Marco Bravi

Dipartimento di Ingegneria Chimica dei Materiali, delle Materie Prime e Metallurgia – Università degli Studi di Roma “La Sapienza”,
via Eudossiana, 18, 00184 Roma, Italy

Accepted 6 January 2006
Available online 3 March 2006

Abstract

Flue gas recirculation in the incinerator combustion chamber is an operative technique that offers substantial benefits in managing waste incineration. The advantages that can be obtained are both economic and environmental and are determined by the low flow rate of fumes actually emitted if compared to the flue gas released when recirculation is not conducted. Simulations of two incineration processes, with and without flue gas recirculation, have been carried out by using a commercial flowsheeting simulator. The results of the simulations demonstrate that, from an economic point of view, the proposed technique permits a greater level of energy recovery (up to +3%) and, at the same time, lower investment costs as far as the equipment and machinery constituting the air pollution control section of the plant are concerned. At equal treatment system efficiencies, the environmental benefits stem from the decrease in the emission of atmospheric pollutants. Throughout the paper reference is made to the EC legislation in the field of environmental protection, thus ensuring the general validity in the EU of the foundations laid and conclusions drawn henceforth. A numerical example concerning mercury emission quantifies the reported considerations and illustrates that flue gas recirculation reduces emission of this pollutant by 50%. © 2006 Elsevier Ltd. All rights reserved.

1. Introduction

Incineration processes featuring energy recovery and aimed at minimizing the emitted flue gas flow rate for a given load of waste material have well recognized benefits from both the economic and the environmental points of view (Urban, 1979, 1982; Liuzzo et al., 1992, 1995).

The economic benefit, in qualitative terms, derives essentially from the lower flow rate of the flue gas and is twofold: (1) the consequent larger attainable energy recovery, and (2) the lower capital costs associated with the smaller installed capacity of the downstream processing equipment. Environmental benefits stem from the decrease in atmospheric pollution resulting from the smaller flow rate of flue gas.

The most efficient process scheme is that featuring flue gas recirculation (FGR) in the combustion chamber. Usually, flue gas from the economizer outlet is used to partly replace secondary combustion air, thus reducing furnace temperature and oxygen concentration simultaneously. By contrast, in the analyzed configuration the flow rate of the re-circulated flue gas flow rate is used to control furnace temperature, while the air flow rate is used to control the oxygen content of the fumes leaving the combustion chamber to be as close to 6% as possible, i.e., the minimum allowed for existing plants to ensure completion of the combustion reactions, and determines the corresponding minimum flue gas flow rate. A reference process diagram of an incineration plant equipped with FGR is shown in Fig. 1. Although not frequently implemented in the thermal treatment of wastes, FGR can be applied to both new and existing incineration plants and is one of the most promising techniques to improve their performances (Brem, 2003). The application of FGR in new plants has allowed a reduction of the total amount of incineration air and flue gas in the range of 10–15%. It has also entailed a proportional reduction of the flue gas treatment system load and of the relevant emissions, while boosting the thermal efficiency of the plant by approximately 2–3%. In retrofit applications, however, FGR can be very expensive: new ducts, fans, dampers and control equipment may be

* Corresponding author. Tel.: +39 6 44585819; fax: +39 6 4827453.
E-mail address: n.verdone@ingchim.ing.uniroma1.it (N. Verdone).

## Page 2

required, while the increased gas flow may cause operational and maintenance problems (cleaning and even corrosion); furthermore, the effective reduction of oxygen may result in high levels of CO and other PICs.

An important environmental benefit of FGR is the reduction of nitrogen oxides of thermal origin entrained by the lowered flame temperature (Tillman et al., 1989) and oxygen and nitrogen partial pressures in the fumes. According to Bowman (1992), the kinetics of formation of thermal \(NO_x\), whose major constituent is NO, can be modeled combining the Zel'dovich mechanism equations and correcting for the presence of excess air:

\[\frac{d[y_{NO_x}]}{dt} = 1.45 \times 10^{17} T^{-1/2}\]

\[\times \exp \left( \frac{-69460}{T} \right) \left[ \frac{P}{RT} \right]^{1/2} [y_{N_2}][y_{O_2}]^{1/2} \quad (1)\]

where \(T\) (K) is the flame temperature, \(t\) the time, \(R\) the gas constant, \(P\) the system pressure, and \(y_{NO_x}\), \(y_{N_2}\) and \(y_{O_2}\) are mole fractions. The equation indicates that \(NO_x\) formation is an exponential function of temperature and a square root function of oxygen concentration and shows that, by manipulating temperature and oxygen concentration, FGR represents an effective, dilution-based combustion control technique reducing the formation of thermal \(NO_x\).

It is solely for the purpose of reducing nitrogen oxides emission that FGR was originally tried out in Japan (Hirayama, 1975), where the recirculation of 20–25% of the effluent fumes from the thermal recovery section led to a decrease of approximately 25% in the production of nitrogen oxides. It was also shown that an increase in the ratio of recirculation provided no further benefits in nitrogen oxides reduction. Recently, the potential of FGR in reducing \(NO_x\) formation was confirmed in a field applica-

### Nomenclature

| Nomenclature | Description |
|---------------|-------------|
| \(E_M\)       | measured emission concentration (mg N m\(^{-3}\) dry basis) |
| \(E_S\)       | calculated emission concentration corrected to 11% oxygen level (mg N m\(^{-3}\) dry basis) |
| \(F_O\)       | correction factor for oxygen content, dimensionless |
| \(F_T\)       | correction factor for temperature, dimensionless |
| \(F_U\)       | correction factor for moisture content, dimensionless |
| FGR          | flue gas recirculation |
| FGT          | flue gas treatment |
| LHV          | lower heating value (kJ kg\(^{-1}\)) |
| MSW          | municipal solid waste |
| \(O_M\)       | measured oxygen concentration (% v/v dry basis) |

### Subscripts

| Subscript | Description |
|------------|-------------|
| \(nr\)      | without FGR |
| \(r\)      | with FGR |

Fig. 1. Incineration plant with flue gas flow rate minimized by FGR.

## Page 3

tion of waste thermal treatment (NO\(_x\) reduced by 30–37%), allowing the plant to meet the emissions standards (Burnley and Aplin, 1999), while a theoretical study based on computational fluid dynamics (CFD) techniques, which referred to a coal-fired stoker furnace, predicts a 27% decrease in furnace exit NO\(_x\) (Valentine et al., 2003). Due to the high complexity of modeling thermal decomposition and combustion processes in solid biomass fuel beds, only a few references can be found in the literature expressly referring to CFD models of waste incinerators equipped with FGR. However, a CFD analysis of air staging and flue gas recirculation in biomass grate furnaces (Scharler et al., 2000) has demonstrated that an optimized FGR can control both CO emissions (decreasing concentrations to 40%) and temperature peaks, thus reducing the thermal NO\(_x\) formation rate.

Finally, industrial suppliers claim a NO\(_x\) reduction in the range 50–80% (Agrawal and Wood, 2002). Although the importance of thermal NO\(_x\) in nitrogen oxides emission from the incineration plants is limited if compared to the case of fossil fuel-fired plants, FGR helps in meeting the environmental regulation standards and will reduce the consumption of ammonia or urea if an SCR or SNCR system is fitted. Furthermore, since FGR is mostly targeted at flue gas minimization, the recirculation ratio will be pushed beyond the limits of effectiveness for NO\(_x\) reduction (Lacquaniti et al., 1996).

Decreasing the oxygen content of the fumes to treatment makes the compliance with emission limits easier; this latter is a useful benefit which assumes a great importance in view of the far more restrictive provisions laid down by Directive 2000/76/EC (EC, 2000), compliance with which is required both for existing facilities and in the planning of new ones.

With the current waste lower heating value (LHV), the temperature of the fumes in the combustion chamber could become excessive for the strength of the refractory materials employed. To avoid this effect, two possible alternatives are: (1) adopting an adiabatic combustion chamber and using as much excess air as necessary to maintain the desired temperature in the combustion chamber, and (2) withdrawing heat from the combustion chamber by providing water pipes in the chamber and producing steam.

The first alternative involves a greater output of fumes, and hence larger capital costs for processing of the fumes. At the same time, the utilization of the waste thermal energy is impaired by the larger flow rate of the emitted fumes and, hence, the greater amount of energy lost with the fumes themselves, which leave the thermal recovery section at 200–250 °C.

The system based on FGR finds its ideal application in the very case of an adiabatic combustion chamber (a configuration regarded as advisable by many designers) whose temperature is controlled with very large amounts of excess air. However, even in systems equipped with a radiant section in the combustion chamber, the recirculation of fumes improves controllability and helps in maximizing energy recovery in the presence of thermal power fluctuations deriving from fluctuations of the processed waste LHV.

Even though these systems process waste with a higher LHV, the heat subtracted in the radiant section permits the minimization of the air flow rate while ensuring the completion of combustion and meeting both the limit on the minimum free oxygen content of the fumes leaving the combustion section and the maximum temperature allowance therein (Liuzzo et al., 1992, 1995). However, given that the heat removal rate exhibits a limited variation over the entire operating condition range, controlling the combustion chamber temperature by manipulating the air flow rate may lead to under- or over-design value of the combustion chamber temperature in low- or high-load conditions, respectively; both of these problems (the first of which appears to be quite serious) could be avoided by adopting FGR in the combustion chamber and regulating it as shown in Fig. 1. With this configuration, the surface of the radiant section should be sized in such a way that the design temperature is obtained in the combustion chamber in conditions of minimum load and with practically no recirculated fumes; in this way, when the thermal load increases, the temperature in the combustion chamber can be controlled by increasing the flow rate of the re-circulated fumes and regulating air inlet so as to maintain the free oxygen content of the fumes leaving the combustion chamber at 6% v/v, simultaneously also minimizing the flow rate of fumes to be processed.

The major aim of this paper is to demonstrate and quantify the significant operative environmental benefit enjoyed by facilities adopting process schemes including FGR in ensuring the compliance with the emission limits. As FGR introduced a further accessory benefit in terms of efficiency, this latter benefit is also discussed.

2. Operative benefits and major drawbacks of FGR

The operative environmental benefit mentioned in Section 1 has recently gained a great deal of importance in Italy with the issue of a new environmental regulation which incorporates the relevant UE Directives on the incineration of non-hazardous waste (EC, 2000) and sets the emission limits for “new facilities” (and hence the requisites for the revamping of existing ones). While these limits are generally compatible with the currently available flue gas processing technologies, they could pose substantial problems for at least some pollutants, especially in the revamping of existing facilities.

One such case is mercury when MSW and hospital waste are treated together, for which compliance with the currently enforced limit (0.05 mg/N m\(^3\)) is a problem; for this case and the many more that may soon fall into this class, this paper aims at pointing out the benefit offered by the mentioned process schemes and, in particular, that involving the recirculation of fumes in the combustion chamber.

To understand the benefit, it is necessary to consider that a treatment system for the fumes discharges the

## Page 4

processed gas with a well determined pollutant(s) concentration at the outlet of the fumes treatment system and this determines the pollutant removal efficiency (and not vice versa). The pollutant concentration emitted into the environment depends upon the effectiveness of the treatment system, but is completely independent of the macro-composition of the fumes with respect to the main constituents (CO₂, N₂, H₂O and O₂) and of the initial concentration of the pollutant.

For the purposes of a comparison with the limits set by the law, the compliance monitoring for waste incinerators requires that the pollutant concentration measured in the combustion gas be corrected to 11% oxygen by applying the \( F_O \) factor defined by:

\[
E_S = \frac{21 - 11}{21 - O_M} \times E_M = F_O \times E_M \tag{2}
\]

where \( E_M \) is the pollutant concentration expressed on a dry volume basis, \( E_S \) is the concentration corrected to 11% \( O_2 \), \( O_M \) is the percent dry oxygen concentration in the actual conditions, and \( F_O \) is the correction factor defined by Eq. (2).

The correction factor \( F_O \) increases as \( O_M \) decreases (see Fig. 2), thus discouraging any attempt to comply with the limits on emissions by improperly diluting the fumes with air.

It is easy to verify that the application of the \( F_O \) correction factor represents a benefit for facilities with a smaller specific (i.e., relative to the processed waste) output of flue gas; indeed, a smaller output of flue gas can only be achieved with a lower specific utilization of total combustion air and is therefore associated with a lower oxygen content in the gas emissions. The lower the oxygen content of the fumes, the lower the correction factor \( F_O \), making a larger allowance for the effective pollutant concentration in the fumes \( E_M \).

In addition to the operative benefit previously discussed, FGR produces other environmental and energy-related advantages.

During the processes occurring on the grate, the combustible waste materials are transformed into a gaseous form consisting in a mixture of many volatile components. In order to assure a complete oxidation of these compounds, secondary air is injected into the furnace through multiple high velocity nozzles, obtaining at the mean time an improvement in the mixing and homogeneity of the flue gas. However, the use of more secondary air than necessary results in higher flue gas quantities, reducing the energy efficiency of the plant and leading to larger flue gas treatment units and, therefore, to higher costs. Furthermore, injection of air with normal oxygen content can produce a local increase of the temperature at the nozzle heads at values above 1400 °C, responsible for higher \( NO_x \) production.

By replacing part of the secondary air with re-circulated flue gases, the flue gas volume is reduced downstream of the extraction point and at the point of emission. The reductions in the fresh oxygen supply (from air) to the furnace may help to reduce \( NO_x \) emission. Thus, a reduction in reagent consumption for \( NO_x \) control is expected.

However, FGR introduces some drawbacks that should be properly corrected in order to ensure safe operation of the plant.

In general, the recirculation extraction point is downstream the flue gas treatment system (FGT) to limit corrosion and other operational problems caused by raw flue gas. This choice, however, involves some energy losses and the FGT system must be designed for a larger flow. On the contrary, if the flue gases are re-circulated from upstream of the FGT system, then the size of the related pieces of equipment can be reduced, although the system should be operated in order to treat more polluted flue gas.

## Page 5

gases because of the increased concentration. The risk of erosion, corrosion and fouling is higher; corrosion in the recirculation ducting actually has been reported. But, it is also reported that this drawback can be overcome by the elimination of joints and by using effective insulation of ducting to prevent cold spots where condensation of the flue gas and corrosion can rapidly occur. Corrosion may also occur in the boiler due to lower oxygen levels in the flue gas. Operators should be attentive, otherwise corrosion can be very rapid. In such cases the expected operational savings are quickly turned into higher repair costs and loss of plant availability. Corrosion risk is reduced if the hotter parts of the boiler are covered by special claddings. However, when this cladding is installed, the \(O_2\) excess concentration at the boiler exit can be reduced even without FGR; thus some benefits are accordingly reduced.

Finally, depending on furnace design details, the effective reduction of oxygen content induced by high rates of FGR may result in elevated CO (and other PIC) levels. Care must, therefore, be taken to ensure that replacement rates are optimized.

The FGR technique involves additional investments for new plants and significant cost for retrofitting existing plants; however, the attainable benefits may reduce and even compensate the supported costs.

3. Quantification of the operative benefit of FGR

In order to quantitatively illustrate the major FGR benefits, a simulation was carried out – for different operating conditions and different waste characteristics – of two energy-recovery incinerators, both characterized by the presence of an adiabatic combustion chamber, a dry processing section for acidic gases and a bag filter. Only one of them (shown in Fig. 1) used a system whereby the fumes from the boiler were re-circulated in the combustion chamber under the control of a regulation loop. Two control loops take care of the temperature in combustion chamber and of the free oxygen content in the gas produced by the combustion process (at the 6% v/v on wet basis concentration set point, according to the current legislation). The process scheme for the system not including the FGR and defined as standard scheme is shown in Fig. 3. In this latter case, just the temperature in the combustion chamber is controlled.

In both process schemes, power is generated by a power cycle with a two-bleed regenerative feed water heating. The gas cleaning section reduces the hydrogen chloride and sulphur dioxide content in the flue gas emitted to the values required by the EC regulation and modeling was limited to the extent required for pressure drop and pumping power estimation. Finally, the flue gas temperature at the boiler exit was set at 200 °C, in both cases, in accordance with the actual trend to increase the energy efficiency.

All of the simulations were performed by using the PRO/II-Provision v. 6.01 flowsheeting simulator (Simsci-Esscor, 2004). PRO/II is a comprehensive computer simulation system for process engineers in the chemical, petroleum, natural gas and power industries. It combines the data resources of a large chemical component library and extensive thermodynamic property prediction methods, with the most advanced and flexible unit operations techniques, providing the process engineer with the computational facilities to perform all mass and energy balance calculations needed to model most steady-state processes.

For all of the considered cases, the simulations were carried out assuming an identical value of thermal input (22 MW) with respect to three types of waste: municipal solid waste (MSW), refuse derived fuel (RDF) and plastic derived fuel (PDF) (Table 1) and varying the input waste flow rate accordingly. Furthermore, the simulations were repeated, adopting four different temperature values for the combustion chamber: 850 °C, the minimum value for the temperature in the combustion section of incinerators handling non-hazardous waste, and 1100 °C, set for incinerators handling hazardous waste for halogenated organic

Fig. 3. Standard incineration plant.

## Page 6

Table 1

Characteristics of waste used in simulations

| Waste          | MSW | RDF | PDF |
|----------------|-----|-----|-----|
| Proximate analysis (%wt) |     |     |     |
| Moisture        | 25.2| 19.6| 2.0 |
| Ash            | 24.4| 8.4 | 2.0 |
| Fixed carbon and volatile matter | 50.4 | 74.7 | 96.0 |
| Ultimate analysis dry ash free (%wt) |     |     |     |
| Carbon          | 50.8| 56.0| 74.1 |
| Hydrogen        | 6.8 | 7.9 | 9.2 |
| Oxygen          | 40.3| 33.4| 16.7 |
| Nitrogen        | 1.0 | 1.3 | -   |
| Chlorine        | 0.8 | 1.0 | -   |
| Sulfur          | 0.3 | 0.4 | -   |
| Lower heating value (kJ/kg) | 9570 | 16,700 | 31,750 |

substances content >1%, which are the values established by EU Regulation (EC, 2000). Two other temperatures, 950 and 1200 °C, were selected in order to refine the trend plots in the simulation results.

The characteristic operating parameters adopted in the simulations for the equipment and machinery present in the systems are shown in Table 2, and the main results of the simulations are given in Table 3 for each type of waste considered.

For the system not equipped with FGR, a downward trend can be noted for the flow rate of the fumes emitted (Table 3). Conversely, for the system equipped with FGR, the flue gas flow rate has a constant value throughout the temperature range corresponding to the excess air needed to obtain a 6% v/v concentration of oxygen in the fumes at the boiler exit. Furthermore, in the system without the recirculation of fumes, for each set of combustion temperature values, the simulations show an increase in the volume of fumes released in the atmosphere going from the lowest LHV waste (MSW) to the highest LHV (PDF), an effect explained by the lower specific enthalpy content associated with a lower water content of the waste itself. In controlling temperature, water acts as a thermal driving force both through its latent heat of vaporization and through the greater specific heat of steam with respect to that of the other gases making up the fumes. In the process scheme with fumes recirculation, the opposite is true: the flow rate of the released fumes decreases passing from the lowest LHV waste to the highest LHV waste as a result of the greater re-circulated volume required to control oxygen concentration and combustion temperature. As the waste LHV decreases, the fumes specific enthalpy also decreases following a corresponding drop in their moisture content.

The net overall efficiency \(\eta_c\) of the conversion of the waste energy content into electric energy can be written:

\[\eta_c = \eta_b \times \eta_e \tag{3}\]

where \(\eta_b\) is the boiler efficiency, i.e., the fraction of thermal energy in the fumes that is captured by the boiler, calculated as the ratio of the enthalpy difference of the produced steam and the boiler feedwater to the plant thermal input, and \(\eta_e\) is the net cycle efficiency of the conversion of thermal energy into electric energy, defined as the ratio of the net electric power production considering the plant electric loading to the power gained by the water into the boiler.

Efficiency results reported in Table 3 show that for systems equipped with FGR, the overall net efficiency vs. temperature in combustion chamber values assume a slight upward trend, while, for systems without fumes recirculation, a more marked upward trend is evident. Simulations also show the translation of the above trends to higher levels as the waste LHV increases, due to the lower water content of the waste and hence the smaller loss of enthalpy with the discharged fumes.

The highlighted behaviour can be explained considering apart the contribution of the boiler and cycle efficiencies as previously defined to the overall net efficiency. FGR heavily affects the boiler efficiency, as can be noted from the results reported in Fig. 4, as the great increase in boiler efficiency induced by the hot gas re-circulated in the combustion chamber with respect to the standard cases is evident, especially at the lower temperatures. As far as the temperature in the combustion chamber is increased, FGR decreases resulting in a lower and lower boiler efficiency. On the contrary, in the standard cases, an expected marked upward trend is observed as temperature increases.

The influence of the cycle efficiency is less marked and always assumes the same trend (Fig. 5), due to the decrease in pumping energy requirement for flue gas handling at higher combustion temperatures.

A deeper insight of the reasons why FGR increases the efficiency in power production can be derived considering the heat recovery temperature profiles reported in Fig. 6 as an example for the case of MSW processing at the combustion chamber temperature of 850 °C. In the process scheme featuring FGR, both the flue gas flow rate and water vapor content increase with respect to the values characteristic of the corresponding process scheme not equipped with FGR. The specific heat of water vapor is significantly greater than the specific heats of the other flue

## Page 7

Table 3 Simulation results

| Temperature (°C) | 850 | 950 | 1100 | 1200 |
|------------------|-----|-----|------|------|
| Waste - MSW       |     |     |      |      |
| Air (kg/h)        | 74,809 | 40,564 | 64,675 | 40,567 | 53,073 | 40,563 | 47,016 | 40,536 |
| FGR (kg/h)        | -    | 39,294 | -    | 26,761 | -    | 13,376 | -    | 6771  |
| Flue gas at the stack (kg/h) | 82,679 | 48,159 | 72,356 | 48,163 | 60,538 | 48,159 | 54,368 | 48,159 |
| Steam (kg/h)      | 22,674 | 25,119 | 23,314 | 25,032 | 24,047 | 24,934 | 24,430 | 24,887 |
| Power generated (kWₛ)ᵃ | 5231 | 5795 | 5379 | 5775 | 5548 | 5753 | 5637 | 5741 |
| Blower consumption (kWₛ)ᵇ | 481 | 490 | 420 | 423 | 350 | 350 | 314 | 314 |
| Pump consumption (kWₛ) | 47 | 52 | 48 | 52 | 50 | 52 | 51 | 52 |
| Aux. cond. consum. (kWₛ) | 118 | 130 | 121 | 130 | 125 | 129 | 127 | 129 |
| Net power (kWₛ) | 4586 | 5123 | 4790 | 5171 | 5023 | 5222 | 5146 | 5247 |
| Net overall efficiency (%) | 20.8 | 23.2 | 21.7 | 23.5 | 22.8 | 23.7 | 23.3 | 23.8 |
| H₂O in flue gas (stack) (%v raw) | 11.9 | 19.4 | 13.2 | 19.4 | 15.2 | 19.4 | 16.5 | 19.4 |
| O₂ in flue gas (stack) (%v raw) | 11.9 | 5.7 | 10.7 | 5.7 | 8.8 | 5.7 | 7.5 | 5.7 |

| Waste - RDF       |     |     |      |      |
| Air (kg/h)        | 78,842 | 38,872 | 68,625 | 38,874 | 56,940 | 38,872 | 50,843 | 38,872 |
| FGR (kg/h)        | -    | 46,721 | -    | 33,655 | -    | 19,692 | -    | 12,801 |
| Flue gas at the stack (kg/h) | 84,784 | 44,420 | 74,380 | 44,408 | 62,480 | 44,426 | 56,270 | 44,420 |
| Steam (kg/h)      | 22,899 | 25,757 | 23,546 | 25,664 | 24,285 | 25,564 | 24,670 | 25,517 |
| Power generated (kWₛ)ᵃ | 5283 | 5943 | 5432 | 5921 | 5603 | 5898 | 5692 | 5887 |
| Blower consumption (kWₛ)ᵇ | 494 | 507 | 433 | 437 | 363 | 362 | 326 | 325 |
| Pump consumption (kWₛ) | 47 | 53 | 49 | 53 | 50 | 53 | 51 | 53 |
| Aux. cond. consum. (kWₛ) | 119 | 134 | 122 | 133 | 126 | 133 | 128 | 132 |
| Net power (kWₛ) | 4623 | 5249 | 4829 | 5298 | 5064 | 5351 | 5187 | 5377 |
| Net overall efficiency (%) | 21.0 | 23.8 | 21.9 | 24.0 | 23.0 | 24.3 | 23.5 | 24.4 |
| H₂O in flue gas (stack) (%v raw) | 9.3 | 16.2 | 10.2 | 16.2 | 11.6 | 16.2 | 12.5 | 16.2 |
| O₂ in flue gas (stack) (%v raw) | 12.8 | 5.7 | 11.7 | 5.7 | 10.1 | 5.7 | 9.0 | 5.7 |

| Waste - PDF       |     |     |      |      |
| Air (kg/h)        | 83,882 | 37,408 | 73,455 | 37,407 | 61,546 | 37,412 | 55,337 | 37,410 |
| FGR (kg/h)        | -    | 55,540 | -    | 41,704 | -    | 26,921 | -    | 19,622 |
| Flue gas at the stack (kg/h) | 88,723 | 40,998 | 78,013 | 40,987 | 65,781 | 40,991 | 59,403 | 40,990 |
| Steam (kg/h)      | 23,396 | 26,720 | 24,055 | 26,623 | 24,807 | 26,520 | 25,200 | 26,470 |
| Power generated (kWₛ)ᵃ | 5398 | 6165 | 5550 | 6142 | 5723 | 6119 | 5814 | 6107 |
| Blower consumption (kWₛ)ᵇ | 519 | 530 | 455 | 457 | 383 | 379 | 345 | 340 |
| Pump consumption (kWₛ) | 48 | 55 | 50 | 55 | 51 | 55 | 52 | 55 |
| Aux. cond. consum. (kWₛ) | 121 | 139 | 125 | 138 | 129 | 138 | 131 | 137 |
| Net power (kWₛ) | 4709 | 5441 | 4920 | 5493 | 5161 | 5548 | 5286 | 5575 |
| Net overall efficiency (%) | 21.4 | 24.7 | 22.3 | 24.9 | 23.4 | 25.2 | 24.0 | 25.3 |
| H₂O in flue gas (stack) (%v raw) | 7.9 | 12.2 | 8.4 | 12.2 | 9.2 | 12.2 | 9.7 | 12.2 |
| O₂ in flue gas (stack) (%v raw) | 13.5 | 5.7 | 12.6 | 5.7 | 11.2 | 5.7 | 10.2 | 5.7 |

a kWₛ, mechanical power.  
b kWₛ, electric power.

gas components, so that the average specific heat of the fumes increases. These two conditions increase the heat transferred from the fumes per degree of cooling, which is proportional to the flue gas flow rate times the average specific heat. In the examined case, stepping from no FGR to FGR raises the water vapor content from 9.0% to 15.6% v/v, and the flue gas flow rate and the average specific heat increase by 6.2% and 4.3%, respectively. These combined effects increase the heat transferred from the flue gas per degree of cooling to the water side in the heat recovery section by 10.8%.

In the MSW thermal treatment, the increase in power production net efficiency obtained by the facilities equipped with FGR, with respect to the conventional ones, is in the range 11.7–2%, for the minimum (850 °C) and maximum (1200 °C) values of the temperature set in the combustion chamber, respectively. For RDF and PDF processing, the increase in power production efficiency lies in the range 11.3–1.6% and 15.5–5.5%, respectively, for the same extreme values of temperature (Table 3). These results were obtained with a power production cycle of a relatively low complexity, the level of power production (5 MWₛ) not justifying the adoption of more sophisticated and efficient power production schemes.

As far as the oxygen content of the fumes at the stack (dry basis) and the consequent correction factor \( F_O \) defined by Eq. (2) are concerned, these quantities assume in any case

## Page 8

The correction factor for the system with FGR, \( F_{O,r} \), measures the extent to which the recirculation of fumes eases compliance with the emission limits for all pollutants. FGR-equipped systems tolerate higher actual pollutant concentrations than systems without recirculation in compliance with the limits (or with the same deviation from them) by a figure equal to the ratio between the correction factor computed in the case where FGR is not operated, \( F_{O,nr} \), to the correction factor calculated where FGR is present, \( F_{O,r} \). This ratio scales up as temperature in the combustion chamber decreases, the other parameter being equal (Fig. 8). It is possible to verify that the ratio of the volume of fumes for the system without recirculation (\( V_{nr} \)) to the volume for the system with recirculation (\( V_r \)) is identical to the analogous ratio between the \( F_O \) correction factors shown in Fig. 8. It follows that the following equality is always verified:

\[
\left( \frac{V_r}{V_{nr}} \right)_T = \left( \frac{F_{O,r}}{F_{O,nr}} \right)_T
\]  

(4)

For an assigned thermal input, the incineration facilities that produce a lower volume of fumes, and hence a lower content of free oxygen in the fumes, are “rewarded” with a proportionally lower \( F_O \), thus allowing them to produce fumes with a greater effective concentration of all of the atmospheric pollutants compared to facilities not equipped with FGR while still meeting the same established limits.

In actual practice, however, there is absolutely no reason to assume that this will always happen. Indeed, it is very likely that FGR will bring about a reduction in the emis-

## Page 9

sions of all pollutants at significantly lower levels than those characterizing systems without recirculation. For a given thermal power, the adoption of operating conditions or processing systems making it possible to lower the volume of fumes and hence the correction factor \( F_O \) – the effective concentration of all the atmospheric pollutants being independent of the volume of fumes, treatment systems being equal – will certainly make compliance with the limits on emissions set by law easier. At the same time, and to the same extent, it will also permit a substantial reduction of emissions. Facilities will thus benefit to the extent that they produce a lower flow rate of fumes and hence enjoy a proportionally lower correction factor.

It can also be argued that, with the introduction of the \( F_O \) factor defined by Eq. (2), the technical legislation on emission limits assumed as reference (EC, 2000), while apparently setting limits on the concentrations (mg N m\(^{-3}\)) of the pollutants specified therein only, actually sets very precise limits on the mass emissions (mg h\(^{-1}\)) of these pollutants and, for a specific type of waste, also on the emission factors of the facility in relation to the unit mass of waste treated (mg kg\(^{-1}\)waste). In other words, for an incinerator designed to treat a specific type of waste, the \( F_O \) factor imposes, for each pollutant, a limit on the emission factor equal to that prescribed for a facility operated in such a way that the fumes had a free oxygen content equal to the reference value (11% vol.). Although no constraint is placed on the actual free oxygen content of the fumes emitted, a “moving” – with the oxygen content – “boundary” is implicitly established for each pollutant present in the fumes, which decreases in such a way to keep the maximum value of the product of the actual value of the volumetric

## Page 10

flow rates and the concentrations of the different pollutants constant, and hence the maximum value of their effective emissions.

As an example of the exposed considerations, let us consider mercury, one of the pollutants that pose substantial problems in regard to compliance with the set limits.

Consider the case of two facilities processing RDF with the temperature in the combustion chamber set at 850 °C, operated in such a way as to produce fumes characterized by equal values of flue temperature (160 °C, correction factor for temperature \( F_T = (273 + 160)/273 = 1.59 \)) but different values of free oxygen and moisture content (Table 3). Owing to the recirculation of fumes in the combustion chamber and the control loop introduced to set the \( O_2 \) concentration at the boiler outlet at 6% v/v, one facility can be assumed to produce fumes with [\( O_2 \)] equal to 6.9% v/v dry at the stack (\( F_O = 0.71 \)) and moisture content of 16.2% v/v (correction factor for moisture, \( F_U = 1/(1 - U) = 1.19 \)). Given the excess air required to keep the temperature in the combustion chamber at 850 °C, it can be assumed that the other, which is not equipped for recirculation, produces fumes with [\( O_2 \)] equal to 14.1% v/v dry at the stack (\( F_O = 1.45 \)) and moisture content of 9.3% v/v (\( F_U = 1.10 \)). In complying with the limit (0.05 mg N m\(^{-3}\)) set on mercury, the facility using recirculation is allowed to produce fumes which have an effective post-treatment mercury concentration equal to:

\[
\frac{[\text{Hg}]_{\text{lim}}}{F_U \times F_T \times F_O} = \frac{0.05}{1.19 \times 1.59 \times 0.71} = 0.04 \text{ mg N m}^{-3}
\]

while the facility without FGR is forced to stay within a much tighter limit:

\[
\frac{[\text{Hg}]_{\text{lim}}}{F_U \times F_T \times F_O} = \frac{0.05}{1.10 \times 1.59 \times 1.45} = 0.02 \text{ mg N m}^{-3}
\]

This benefit depends almost exclusively on the value of the ratio between the correction factors (\( F_{O,nr}/F_{O,r} = 1.45/0.71 = 2.05 \)), which remains quantitatively unchanged also for facilities that have been revamped to comply with the emission limits set by the legislation. This benefit can be enjoyed for all of the regulated atmospheric pollutants by facilities that adopt the recirculation of fumes in the combustion chamber and thus succeed in minimizing the free oxygen content of the fumes emitted together with their flow rate.

4. Conclusions

The recirculation of flue gas (FGR) in the combustion chamber of waste incinerators has been proven to be a promising technique to obtain both operative and environmental benefits by minimizing the flow rate of fumes emitted to the environment with lower oxygen content.

The simulations carried out on a commercial process simulator have quantified the effective decrease in the flue gas emitted, when FGR was operated and the free oxygen content in fumes at the boiler exit was set at 6% v/v. Compared to conventional plants, the reduction in flue gas flow rate at the stack is in the range 11–54% (Table 3), depending on the characteristics of waste processed and the temperature value set in the combustion chamber, and the efficiency in net power production increases in the range 1–15% (Table 3) under the same conditions and for a production of \(\sim 5 \text{ MW}_e\).

Waste incinerators equipped with FGR, from the environmental point of view, will be characterized by lower emission factors, the efficiency of the flue gas treatment units and the effective concentration of pollutants in the released flue gas being equal. Furthermore, from the point of view of facility management, easier compliance

## Page 11

with the limits on emissions set by the regulation will be obtained.

The extent of the gained benefit is given by the value of the correction factor applied to the concentrations of pollutants measured in the flue gas at the stack \([F_O = (21-11)/(21-O_M)]\), which, in the case of facilities employing FGR, is almost halved. As the correction factor \(F_O\) diminishes, the actual concentration of pollutants in the fumes effluent from the treatment section is allowed to reach proportionally higher values.

References

Agrawal, R.K., Wood, S.C., 2002. Innovative solutions for cost-effective NO_x control. Pollution Engineering 34 (6), 18–25.
Bowman, C.T., 1992. Control of combustion-generated nitrogen oxide emissions: technology driven by regulation. In: 24th Symposium (International) on Combustion, Proceedings, pp. 859–878.
Brem, G., 2003. Advanced grate furnaces for future waste incineration. ISWA Beacon Conference Waste to Energy: State of the Art and Latest News. Malmö (S). Available from: <www.iswa.ch/Info/Documents/WastetoEnergy03/Brem.pdf>.
Burnley, S.J., Aplin, P., 1999. Controlling oxides of nitrogen emissions from a municipal-waste incinerator by flue-gas recirculation. Journal of the Institute of Energy 72 (493), 165–169.
EC, 2000. Directive 2000/76/EC of the European Parliament and of the Council of 4th December 2000 on the incineration of waste. Official Journal of the European Communities. L. 332/91. Available from: <http://europa.en.int/comm/environment/wasteinc/newdir/2000-76_en.pdf>.
Hirayama, N., 1975. Control of NO_x emissions from municipal refuse incinerators. In: Convers. Refuse Energy, 1st Int. Conf. Tech. Exhibit., Montreaux (CH), pp. 197–201.
Lacquaniti, L., Liuzzo, G., Palitto, M., 1996. Incinerator with low output of fumes for combustible waste. Italian Patent IT1258402.
Liuzzo, G., Bemporad, E., Lacquaniti, L., Palitto, M., 1992. I prodotti di combustione negli impianti termici e negli inceneritori di rifiuti (Combustion products in thermal power plants and waste incinerators). In: Ingegneria Sanitaria-Ambientale 39 (5), 21–44.
Liuzzo, G., Verdone, N., Bemporad, E., Lacquaniti, L., Palitto, M., 1995. Rendimenti di conversione energetica mediante il trattamento dei fumi ad alta temperatura negli inceneritori di rifiuti (Energy conversion efficiencies through high temperature flue gas cleaning in waste incinerators). GEA 8 (2), 44–52.
Scharler, R., Obernberger, I., Längle, G., Heinzle, J., 2000. CFD analysis of air staging and flue gas recirculation in biomass grate furnace. In: 1st World Conference on Biomass for Energy and Industry, Sevilla (E), vol. 2, pp. 1935–1939.
Simsci-Esscor. 2004. Invensys Systems, Inc. Available from: <http://www.simsciesscorr.com>.
Tillman, D.A., Rossi, A.J., Vick, K.M., 1989. Incineration of Municipal and Hazardous Solid Wastes. Academic Press, Inc.
Urban, A.I., 1979. Experiments pertaining to the recirculation of flue gas in waste incinerator system. In: International Recycling Congress, Berlin (D), pp. 405–410.
Urban, A.I., 1982. Optimization of combustion by recirculation of flue gas. In: Recycl. Int.: Recovery Energy Mater. Residues Waste, Int. Recycl. Congr., Berlin (D), pp. 259–264.
Valentine, J.R., Davis, K.A., Denison, M.K., Cron, D., Morrow, R., Giaier, T., 2003. A computational model study of NO_x reduction strategies for a coal-fired stoker furnace. In: Int. Tech. Conf. on Coal Utilization and Fuel Systems, 28th, vol. 1, pp. 177–186. Available from: <http://www.reaction-eng.com/downloads/denison_clear- water_2003.pdf>.

