## Page 1

A new approach in treating industrial hazardous wastes for energy generation and thermochemical hydrogen production

H. Ishaq *, I. Dincer

Clean Energy Research Laboratory (CERL), Faculty of Engineering and Applied Science, Ontario Tech. Technology, 2000 Simcoe Street North, Oshawa, Ontario, L1H 7K4, Canada

ABSTRACT

A new configuration of using hazardous industrial waste incineration system for energy generation and hydrogen production is proposed in this study. A heat recovery steam generator is used to generate steam for the double-stage Rankine cycle for electrical power generation. The additional heat from the incineration unit exhaust gas are employed to generate steam for the thermochemical Cu-Cl cycle. The CO₂ emissions carried by the incineration reactor exhaust gases are captured using aqueous ammonia-based carbon capturing system. The Aspen Plus V9 software is employed for the designed system simulation. Numerous sensitivity studies are undertaken to investigate each subsystem of the proposed hazardous industrial waste incineration system. The proposed system generates 7.08 MW of electrical output and hydrogen production flowrate of 12.6 kmol/h. The exergetic and energetic efficiencies of the designed system are found to be 43.3% and 39.1%. Furthermore, the sensitivity analysis results are presented and discussed. The incineration plants treating the waste and converting waste into energy can be substituted for conventional energy production and this proposed environmentally benign integrated system will resolve environmental problems by employing the hazardous industrial waste to the new configuration of the incineration process for producing hydrogen and power with zero CO₂ emissions.

Keywords: Hazardous industrial wastes Incineration Heat recovery steam generation Thermochemical hydrogen production CO₂ capturing Power generation

1. Introduction

The drastic increase in the key societal trajectories, such as population energy and demand is directly dependent on conventional fossil fuels and other energy production sectors which causes global warming (Dincer, 2010). Hydrogen is produced using numerous traditional methods namely; ammonia cracking (Wang et al., 2013), natural gas reforming (Ishaq and Dincer, 2020), biomass gasification (Shayan et al., 2018), coal gasification (Gai et al., 2017), industrial waste heat recovery (Ishaq et al., 2019) and other traditional plants that emit CO₂ emissions resulting in global warming (Longren and Bai, 2008). The CO₂ emissions emitted globally can be divided into different sectors and shown in Fig. 1. According to the sector distribution, the maximum CO₂ emissions are released by the electricity and heat generation sector followed by the transportation and industrial sector. The emissions emitted by each section from 1990 to 2015 are divided into different leading sectors and displayed in Fig. 1. The industrial sector releases hazardous industrial waste (HIW) that is harmful to the environment and carries adverse effects if used for landfilling. The HIW comprises of solid or sludge wastes, liquid and gas that possess substantial threats to the environment (Committee on Health Effects of Waste Incineration, 2000). The HIW has the potential to produce exhaust gases after processing through combustion which can be used for power generation and other useful applications. In this study, a hazardous waste incineration is targeted for combustion under the influence of two significant objectives of reducing substantial threats to human health and to use the hazardous waste incineration to produce useful commodities of hydrogen and electrical power. Hydrogen is employed as energy carrier in fuel cells which carries zero harmful emissions when combusted (Gupta, 2009). The waste incineration processes emit great energy amount that can be effectively employed for multiple purposes such as steam generation, power production and cogeneration (Buekens, 2013). Due to the increased environmental limits, efficient energy utilization and heat recovery are becoming substantial.

Pavlas and Tous (2009) undertook a study on the clean

## Page 2

technologies contribution and problems in energy utilization for efficient waste-to-energy systems. This study considered an existing incineration plant to conduct the analysis and to present and discuss the process methodology and results. They investigated the effects of dissimilar operational parameters such as combustion temperature, incinerated waste type and air-preheating on the performance of the incineration plant and heat recovery system layout. This study revealed that economical energy utilization is a thoughtful problem to run the incineration plant effectively and also discussed integration options with existing energy systems. Blahuskova et al. (2019) performed a research study on the connective competencies of solid residues from waste incineration. The Portland cement compositions considered in their study were 65% CaO, 5–8% Al₂O₃, 18–24% SiO₂, 1.5–4% Fe₂O₃, 0.1–1.5%, 0.5–4% MgO and 0.1–1% Na₂O. Ohm et al. (2018) performed a study on the double-swirr combustor characteristics for waste thermal destruction. Reinhardt et al. (2008) published a research article on hazardous industrial waste incineration in terms of CO₂ emissions. The hazardous waste incineration was considered the main source of CO₂ emissions in the waste management sector in Europe. The study focused on the CO₂ emissions caused by the hazardous waste incineration and considered the waste incineration plant located in Biebesheim, Germany for analysis and CO₂ emissions estimation. Subsequently, they also reported the renewable materials proportion determination in hazardous waste incineration using the radiocarbon method. In the analysed case study, the CO₂ emissions were found to be 9.2 vol% while 12 Mg CO₂ was emitted on the hour basis. Approximately 203 kg carbon was entered to the plant on average with 1000 kg waste while around 196 kg carbon was found to exit with exhaust gases as CO₂. Luo et al. (2019) conducted a review study on the solid waste incineration ash leaching behavior. This review specifically summarized pollutants generated municipal solid waste leaching and treatments for reducing leaching.

Löthgren and Van Bavel (2005) conducted a research study on the dioxin emissions in hazardous waste incineration unit using the polishing wet scrubber. It was revealed that the dioxin emissions levels were elevated after start-up periods. Moreover, the change in homologues was found using a multivariate model. Trindade et al. (2018) conducted the progressive exergy and environmental analyses on the energy recovery from municipal solid waste incineration for steam cycle and electrical power generation. This study reduced the exergy destruction of the plant by 8.4% by improving the efficiency by employing best operating parameters. Their results revealed that a reduction in exergy destruction helps decrease the emissions from 531 to 224 kg CO₂eq/MWh.

Intrakamhaeng et al. (2020) investigated the toxicity characteristic list for the implications of hazardous waste characterization. They examined the potential implications of solid waste incineration toxicity characteristics and risk thresholds and analysed the two most affected wastes of batteries and municipal solid waste incineration.

Simon and Holm (2016) performed an exergetic analysis on the waste based metal recovery. Lin et al. (2016) studied a number of size and mass distributions of HIW incineration plant and particulates released at five significant operations. They explored the exhaustive emitted particulates characteristics of each significant operation in the rotary kiln employed for the HIW incineration plant. Dust size analyzer and scanning particle sizer (SPS) were employed to quantify the mass and size distribution and mass concentration at five significant operations and fly ash discharge was revealed to be the highest measured concentration unit. This study revealed that size distributions and mass concentrations of particulates emitted from the incineration unit were different which can be beneficial for strategic planning. The energy consumption values for three different scrap quality cases (for lowest, average and highest) considered in this study were found to be 4.45 GJ/Mg, 20.15 GJ/Mg and 49.16 GJ/Mg including 25%–35% Cu content and elemental Fe and Al accounted for higher than 80% total exergy.

Dellepiane et al. (2003) published a research study on clean energy production from sugarcane waste. They investigated the integration of biomass derived syngas with molten-carbonate fuel cells. They employed Aspen Plus for system simulation and also presented the substantial environmental and economic advantages that can be obtained by employing the proposed technical Peruvian energy scenario solution. Onwudili and Williams (2006) achieved

## Page 3

the supercritical water incineration of the aromatic hydrocarbons in the flames. The oxidation reaction in aqueous phase occurred below the conditions that exceeded water critical temperature of 374 °C and critical pressure of 21.9 MPa. Mao et al. (2020) conducted pre-treatment of the solid waste incineration, analysed the solid waste preparation and fly ash from sulphoaluminate cementitious material. They investigated the cementitious material effect on the firing temperature and tested the characteristics of heavy metal leaching of corresponding materials. Furthermore, they revealed that sulphoaluminate cementitious material effectively solidified raw materials containing heavy metals. The municipal waste that was utilized as raw material, the sulphoaluminate material holding maximum dicalcium silicate and calcium sulphoaluminate could be treated at 1270 °C and fly ash amount was found to be 35%.

This research article presents a novel configuration of using hazardous industrial waste incineration for power generation and hydrogen production. The incineration plants treating the waste can be substituted with the proposed system for conventional energy production and it will not only subsidize resolving environmental problems but will also reduce the industrial waste and will make the utilization of the industrial waste possible to produce the useful commodities of hydrogen and power. The only disadvantage will be the cost of developing the new hazardous industrial waste.

## Page 4

Table 1

| Analysis | Parameter | Value |
|----------|-----------|-------|
| Ultimate analysis | Carbon | 32.2% |
|          | Oxygen | 5.34% |
|          | Chlorine | 0.76% |
|          | Hydrogen | 5.0% |
|          | Fluorine | 0.01% |
|          | Sulfur | 2.08% |
|          | Nitrogen | 1.6% |
|          | Sum of the elements | 46.99% |
| Proximate analysis | Combustible (volatile and fixed carbon) | 47% |
|          | Ash | 24.1% |
|          | Moisture | 28.9% |
|          | Net waste calorific value | 14 MJ/kg |

Incineration technique that can be covered with the surplus generated with the plant operational period. The incineration plant employed in the proposed system resolves the environmental problems by employing the hazardous industrial waste to produce hydrogen and power. The proposed incineration system also incorporates a \( \text{CO}_2 \) capturing unit to capture carbon emissions. A novel integration of hazardous industrial waste incineration with heat recovery steam generator (HRSG) for power generation and thermochemical cycle for hydrogen production is proposed. The specific objectives are (i) to develop a novel configuration of using hazardous industrial waste incineration for power generation and hydrogen production (ii) to produce power through double-stage Rankine cycle employing HRSG (iii) to employ the additional heat for hydrogen production through thermochemical Cu-Cl cycle and (iv) to capture the \( \text{CO}_2 \) emissions released by the incineration exhaust gas using aqueous ammonia.

2. System description

A novel configuration of using hazardous industrial waste incineration for power generation and hydrogen production is proposed in this study. A heat recovery steam generator is used to generate the steam for double-stage Rankine cycle for power production. The IDEAL property method can be employed for processing solids where vapor-liquid equilibrium is insignificant such as coal processing. The SOLIDS property method is recommended for these which is employed to simulate the proposed system. This study develops a new model for the hazardous waste incineration employing Aspen Plus software and also performs numerous sensitivity analysis to explore the newly developed system.

Fig. 2 displays the system schematic of the methodology.

## Page 5

adopted for the system simulation while Fig. 3 shows the Aspen Plus simulation flowsheet integrating each component. This section describes the proposed system in detail. The hazardous industrial waste is processed through steam separation process before reaching the incinerator and steam is separated through the separator C2 via stream SP5 using hot air. The HIW then reaches the incineration reactor C4 and combustion air reaches the reactor through stream SP6. The product from the HIW incineration reactor reaches the cyclone C5 through stream SP8 which separates ash from the incineration output stream from SP9 and leads the exhaust gases to the heat recovery steam generator.

The exhaust gas reaches the heat recovery steam generator through stream SP10 and leaves through stream SP11 and convert the water coming through stream SP13 into steam via SP14. The pump C6 is used to pump the steam at high pressure of 50 bar and heat recovery steam generator is used to convert water into superheated steam to generate work using turbines. The first turbine C8 operates at the discharge pressure of 10 bar and generates electrical output and second turbine C9 operates at the discharge pressure of 0.5 bar and generates further electrical power and turbine output passes through the condenser to circulate in the closed-loop. A part of electrical work generated through these turbines covers the electrical work required by the electrolyser and remaining power serves as a useful commodity. The additional heat is recovered from the exhaust gas to feed the thermochemical Cu-Cl cycle with steam. The high temperature exhaust gas reaches the heat recovery heat exchanger C11 through stream SP11 and leaves through stream SP17 and convert the water coming through stream SP18 into steam at 500 °C via SP19. The produced steam reaches the hydrolysis reactor C12 being operated at 400 °C which produces copper oxychloride (Cu₂OCl₂). This Cu₂OCl₂ reaches the decomposition reactor C15 being operated at 500 °C and decomposes into

Fig. 4. Step-by-step system flow chart for design and analysis.

## Page 6

oxygen and cuprous chloride. The produced cuprous chloride reaches the heat recovery heat exchanger C17 where additional heat is recovered and cooled down to 25 °C and reaches the electrolysis reactor C19 being operated at 25 °C and reacts which HCl produced in the hydrolysis reactor. The electrolysis reactor produces aqueous cupric chloride and hydrogen. Hydrogen is separated using separator C20 and aqueous cupric chloride reaches the heater C21 where the aqueous solution is heated up to 100 °C and steam is separated through SP36 stream. The separated cupric chloride is then recycled to the hydrolysis reactor to continue the cycle. The following reactions are treated as the main steps involved in the thermochemical Cu-Cl cycle:

\[
\text{H}_2\text{O(g)} + 2\text{CuCl}_2(\text{s}) + \frac{400^\circ\text{C}}{2}\text{HCl(g)} + \text{Cu}_2\text{OCl}_2(\text{s}) \tag{1}
\]

\[
\text{Cu}_2\text{OCl}_2(\text{s}) \xrightarrow{500^\circ\text{C}} 0.5\text{O}_2(\text{g}) + 2\text{CuCl(l)} \tag{2}
\]

\[
2\text{HCl(aq)} + 2\text{CuCl(aq)} \xrightarrow{25^\circ\text{C}} \text{H}_2(\text{g}) + 2\text{CuCl}_2(\text{aq}) \tag{3}
\]

\[
\text{CuCl}_2(\text{aq}) \xrightarrow{100^\circ\text{C}} \text{CuCl}_2(\text{s}) \tag{4}
\]

Table 1 arranges the ultimate and proximate analysis of hazardous industrial waste and net calorific value. The exhaust gas carries \(\text{CO}_2\) emissions which are captured through carbon-capturing unit using aqueous ammonia solution. The pure ammonia is mixed with water to prepare an aqueous \(\text{NH}_3\) solution which works as an absorbent for \(\text{CO}_2\) and captures \(\text{CO}_2\) emissions. The exhaust gas reaches the absorber C25 through stream SP17 and aqueous ammonia solution entered through SP41 stream. The absorbent absorbs \(\text{CO}_2\) gas entailed in exhaust gas and passes through a stripper C26 which separates the ammonia. A number of chemical reactions occur in the aqueous ammonia based \(\text{CO}_2\) capturing unit and are described as follows:

\[
\text{NH}_3 + \text{H}_2\text{O} \leftrightarrow \text{NH}_4^+ + \text{OH}^- \tag{5}
\]

\[
\text{NH}_4\text{CO}_3(\text{s}) + \text{H}_2\text{O} \leftrightarrow \text{NH}_4^+ + \text{HCO}_3^- + \text{OH}^- \tag{6}
\]

\[
\text{HCO}_3^- + \text{H}_2\text{O} \leftrightarrow \text{CO}_3^{2-} + \text{H}_3\text{O}^+ \tag{7}
\]

\[
2\text{H}_2\text{O} \leftrightarrow \text{H}_3\text{O}^+ + \text{OH}^- \tag{8}
\]

\[
\text{CO}_2 + 2\text{NH}_3 + \text{H}_2\text{O} \leftrightarrow (\text{NH}_4)_2\text{CO}_3 \tag{9}
\]

\[
\text{CO}_2 + \text{OH}^- \leftrightarrow \text{HCO}_3^- \tag{10}
\]

\[
\text{NH}_3 + \text{CO}_2 + \text{H}_2\text{O} \leftrightarrow \text{NH}_2\text{COO}^- + \text{H}_3\text{O}^+ \tag{11}
\]

\[
\text{HCO}_3^- \leftrightarrow \text{CO}_2 + \text{OH}^- \tag{12}
\]

3. System analysis

The proposed system employs hazardous industrial waste incineration for power generation and hydrogen production. A heat recovery steam generator is used to generate the steam for double-stage Rankine cycle for power production. The separation system components C1 and C2 are employed to separate steam from the hazardous waste and to feed the incineration unit with dry hazardous waste. The cyclone separator integrated with the incineration reactor separates the solid ash from the exhaust gas which is employed for power generation and hydrogen production. Aspen Plus V9 simulation software is used for the modeling of the proposed system with the SOLIDS property method. This section describes the design equations of each component of the proposed system.

3.1. Hazardous industrial waste incineration unit

The industrial waste incineration unit consists of several steps and components. In the first step, steam is separated from the hazardous waste and dried waste leads to the incineration unit. A cyclone separator is integrated to separate the ash from the incineration output and exhaust gas is processed through the heat recovery steam generator to generate steam and also used to provide thermal energy to the thermochemical Cu-Cl cycle. Following are the design equations for each component of the Industrial waste incineration unit:

3.1.1. Waste treatment C1

\[
m_{\text{SP1}} h_{\text{SP1}} + m_{\text{SP2}} h_{\text{SP2}} = m_{\text{SP3}} h_{\text{SP3}} \tag{13}
\]

\[
m_{\text{SP1}} e_{\text{SP1}} + m_{\text{SP2}} e_{\text{SP2}} = m_{\text{SP3}} e_{\text{SP3}} + \dot{E}_{\text{Xd}} \tag{14}
\]

3.1.2. Steam separator C2

\[
m_{\text{SP3}} h_{\text{SP3}} + m_{\text{SP4}} h_{\text{SP4}} = m_{\text{SP5}} h_{\text{SP5}} \tag{15}
\]

\[
m_{\text{SP3}} e_{\text{SP3}} + m_{\text{SP4}} e_{\text{SP4}} = m_{\text{SP5}} e_{\text{SP5}} + \dot{E}_{\text{Xd}} \tag{16}
\]

3.1.3. Combustion reactor C4

\[
m_{\text{SP6}} h_{\text{SP6}} + m_{\text{SP7}} h_{\text{SP7}} = m_{\text{SP8}} h_{\text{SP8}} + \dot{Q}_{\text{out}} \tag{17}
\]

\[
m_{\text{SP6}} e_{\text{SP6}} + m_{\text{SP7}} e_{\text{SP7}} = m_{\text{SP8}} e_{\text{SP8}} + \dot{Q}_{\text{out}} \left( 1 - \frac{T_0}{T} \right) + \dot{E}_{\text{Xd}} \tag{18}
\]

3.1.4. Cyclone separator C5

\[
m_{\text{SP8}} h_{\text{SP8}} = m_{\text{SP9}} h_{\text{SP9}} + m_{\text{SP10}} h_{\text{SP10}} \tag{19}\]

\[
m_{\text{SP8}} e_{\text{SP8}} = m_{\text{SP9}} e_{\text{SP9}} + m_{\text{SP10}} e_{\text{SP10}} + \dot{E}_{\text{Xd}} \tag{20}
\]

3.2. Double-stage Rankine cycle

A heat recovery steam generator is used to recover the thermal energy from the incineration unit exhaust gas to generate electrical power using double-stage Rankine cycle. Following are the design equations for each component of the Industrial waste incineration unit:

## Page 7

### 3.2.1. Pump C6

\[\dot{m}_{SP12}h_{SP12} + \dot{W}_{in} = \dot{m}_{SP13}h_{SP13} \tag{21}\]

\[\dot{m}_{SP12}e_{SP12} + \dot{W}_{in} = \dot{m}_{SP13}e_{SP13} + \dot{E}_{Xd} \tag{22}\]

### 3.2.2. Heat recovery steam generator C7

\[\dot{m}_{SP10}h_{SP10} + \dot{m}_{SP13}h_{SP13} = \dot{m}_{SP11}h_{SP11} + \dot{m}_{SP14}h_{SP14} \tag{23}\]

\[\dot{m}_{SP10}e_{SP10} + \dot{m}_{SP13}e_{SP13} = \dot{m}_{SP11}e_{SP11} + \dot{m}_{SP14}e_{SP14} + \dot{E}_{Xd} \tag{24}\]

### 3.2.3. Steam turbine C8

\[\dot{m}_{SP14}h_{SP14} = \dot{m}_{SP15}h_{SP15} + \dot{W}_{out} \tag{25}\]

\[\dot{m}_{SP14}e_{SP14} = \dot{m}_{SP15}e_{SP15} + \dot{W}_{out} + \dot{E}_{Xd} \tag{26}\]

### 3.2.4. Steam turbine C9

\[\dot{m}_{SP15}h_{SP15} = \dot{m}_{SP16}h_{SP16} + \dot{W}_{out} \tag{27}\]

\[\dot{m}_{SP15}e_{SP15} = \dot{m}_{SP16}e_{SP16} + \dot{W}_{out} + \dot{E}_{Xd} \tag{28}\]

### 3.3. Thermochemical copper-chlorine cycle

The additional heat is recovered from the exhaust gas to feed the thermochemical Cu-Cl cycle with steam. The high temperature exhaust gas reaches the heat recovery heat exchanger C11 through stream SP11 and leaves through stream SP17 and convert the water coming through stream SP18 into steam at 500 °C via SP19. Fig. 4 displays the step-by-step system flow chart followed for design and analysis.

### 3.3.1. Hydrolysis reactor C12

\[\dot{m}_{SP19}h_{SP19} + \dot{m}_{SP38}h_{SP38} + \dot{Q}_{in} = \dot{m}_{SP20}h_{SP20} \tag{29}\]

\[\dot{m}_{SP19}e_{SP19} + \dot{m}_{SP38}e_{SP38} + \dot{Q}_{in}\left(1 - \frac{T_0}{T}\right) = \dot{m}_{SP20}e_{SP20} + \dot{E}_{Xd} \tag{30}\]

### 3.3.2. Copper oxychloride separator C13

\[\dot{m}_{SP20}h_{SP20} = \dot{m}_{SP21}h_{SP21} + \dot{m}_{SP22}h_{SP22} \tag{31}\]

\[\dot{m}_{SP20}e_{SP20} = \dot{m}_{SP21}e_{SP21} + \dot{m}_{SP22}e_{SP22} + \dot{E}_{Xd} \tag{32}\]

### 3.3.3. Heater C14

\[\dot{m}_{SP21}h_{SP21} + \dot{Q}_{in} = \dot{m}_{SP23}h_{SP23} \tag{33}\]

\[\dot{m}_{SP21}e_{SP21} + \dot{Q}_{in}\left(1 - \frac{T_0}{T}\right) = \dot{m}_{SP23}e_{SP23} + \dot{E}_{Xd} \tag{34}\]

### 3.3.4. Thermolysis reactor C15

\[\dot{m}_{SP23}h_{SP23} + \dot{Q}_{in} = \dot{m}_{SP24}h_{SP24} \tag{35}\]

\[\dot{m}_{SP23}e_{SP23} + \dot{Q}_{in}\left(1 - \frac{T_0}{T}\right) = \dot{m}_{SP24}e_{SP24} + \dot{E}_{Xd} \tag{36}\]

### 3.3.5. Oxygen separator C16

\[\dot{m}_{SP24}h_{SP24} = \dot{m}_{SP25}h_{SP25} + \dot{m}_{SP26}h_{SP26} \tag{37}\]

\[\dot{m}_{SP24}e_{SP24} = \dot{m}_{SP25}e_{SP25} + \dot{m}_{SP26}e_{SP26} + \dot{E}_{Xd} \tag{38}\]

### 3.3.6. Heat exchanger C17

\[\dot{m}_{SP26}h_{SP26} + \dot{m}_{SP28}h_{SP28} = \dot{m}_{SP27}h_{SP27} + \dot{m}_{SP29}h_{SP29} \tag{39}\]

\[\dot{m}_{SP26}e_{SP26} + \dot{m}_{SP28}e_{SP28} = \dot{m}_{SP27}e_{SP27} + \dot{m}_{SP29}e_{SP29} + \dot{E}_{Xd} \tag{40}\]

### 3.3.7. Heater C18

\[\dot{m}_{SP22}h_{SP22} = \dot{m}_{SP31}h_{SP31} + \dot{Q}_{out} \tag{41}\]

\[\dot{m}_{SP22}e_{SP22} = \dot{m}_{SP31}e_{SP31} + \dot{Q}_{out}\left(1 - \frac{T_0}{T}\right) + \dot{E}_{Xd} \tag{42}\]

### 3.3.8. Electrolysis reactor C19

\[\dot{m}_{SP27}h_{SP27} + \dot{m}_{SP31}h_{SP31} + \dot{W}_{in} = \dot{m}_{SP32}h_{SP32} \tag{43}\]

\[\dot{m}_{SP27}e_{SP27} + \dot{m}_{SP31}e_{SP31} + \dot{W}_{in} = \dot{m}_{SP32}e_{SP32} + \dot{E}_{Xd} \tag{44}\]

### 3.3.9. Heater C21

## Page 8

\[\dot{m}_{SP34}h_{SP34} + \dot{Q}_{in} = \dot{m}_{SP35}h_{SP35} \quad (45)\]

\[\dot{m}_{SP34}e_{SP34} + \dot{Q}_{in}\left(1 - \frac{T_0}{T}\right) = \dot{m}_{SP35}e_{SP35} + \dot{E}_{Xd} \quad (46)\]

3.3.10. Dryer C22

\[\dot{m}_{SP35}h_{SP35} + \dot{Q}_{in} = \dot{m}_{SP36}h_{SP36} + \dot{m}_{SP37}h_{SP37} \quad (47)\]

\[\dot{m}_{SP35}e_{SP35} + \dot{Q}_{in}\left(1 - \frac{T_0}{T}\right) = \dot{m}_{SP36}e_{SP36} + \dot{m}_{SP37}e_{SP37} + \dot{E}_{Xd} \quad (48)\]

3.3.11. Heater C23

\[\dot{m}_{SP37}h_{SP37} + \dot{Q}_{in} = \dot{m}_{SP38}h_{SP38} \quad (49)\]

\[\dot{m}_{SP37}e_{SP37} + \dot{Q}_{in}\left(1 - \frac{T_0}{T}\right) = \dot{m}_{SP38}e_{SP38} + \dot{E}_{Xd} \quad (50)\]

3.4. CO₂ capturing

The CO₂ emissions released by the industrial waste incineration unit is capturing in the CO₂ carbon-capturing unit using aqueous ammonia. Following are the design equations for each component of the CO₂ capturing unit:

3.4.1. Absorber C25

\[\dot{m}_{SP17}h_{SP17} + \dot{m}_{SP41}h_{SP41} = \dot{m}_{SP42}h_{SP42} + \dot{m}_{SP43}h_{SP43} + \dot{Q}_{out} \quad (51)\]

\[\dot{m}_{SP17}e_{SP17} + \dot{m}_{SP41}e_{SP41} = \dot{m}_{SP42}e_{SP42} + \dot{m}_{SP43}e_{SP43} + \dot{Q}_{out}\left(1 - \frac{T_0}{T}\right) + \dot{E}_{Xd} \quad (52)\]

3.4.2. Stripper C25

\[\dot{m}_{SP43}h_{SP43} + \dot{Q}_{in} = \dot{m}_{SP44}h_{SP44} + \dot{m}_{SP45}h_{SP45} \quad (53)\]

\[\dot{m}_{SP43}e_{SP43} + \dot{Q}_{in}\left(1 - \frac{T_0}{T}\right) = \dot{m}_{SP44}e_{SP44} + \dot{m}_{SP45}e_{SP45} + \dot{E}_{Xd} \quad (54)\]

3.5. Performance assessment

The performance assessment of the designed system is defined in terms of energetic and exergetic efficiencies.

\[\dot{W}_{net} = \dot{W}_{turbine1} + \dot{W}_{turbine2} + \dot{W}_{Electrolyser} \quad (55)\]

The overall energetic and exergetic efficiency equations are as follows:

\[\eta_{ov} = \frac{\dot{m}_{H2}LH_{VH_2} + \dot{W}_{net} + \dot{m}_{28}(h_{SP29} - h_{SP28})}{\dot{Q}_{incineration} + \dot{m}_{NH_3}LH_{VNH_3} + \dot{m}_{air}h_{air}} \quad (56)\]

\[\eta_{ov} = \frac{\dot{m}_{H2}e_{XH_2} + \dot{W}_{net} + \dot{m}_{28}(e_{XSP29} - e_{XSP28})}{\dot{Q}_{incineration}\left(1 - \frac{T_0}{T}\right) + \dot{m}_{NH_3}e_{XNH_3} + \dot{m}_{air}h_{air}} \quad (57)\]

4. Results and discussion

The proposed system employs hazardous industrial waste incineration for power generation and hydrogen production. A heat recovery steam generator is used to generate the steam for double-stage Rankine cycle for power production. Several sensitivity analyses are conducted on each subsystem of hazardous industrial waste incineration unit, double-stage Rankine cycle, thermochemical Cu-Cl cycle and CO₂ capturing unit. In the Aspen Plus program, the process characteristics such as pressures, temperatures, properties, flowrates and compositions are designated employing the analysis techniques together with mathematical models, empirical correlations and Aspen Plus simulation tool. This study develops a new model to employ the hazardous waste incineration using Aspen Plus software and also performs numerous sensitivity analyses to explore the newly developed system.

4.1. Hazardous industrial waste incineration unit

The hazardous industrial waste incineration unit consists of several steps and components. In the first step, steam is separated from the hazardous waste and dried waste leads to the incineration unit. A cyclone separator is integrated to separate the ash from the incineration output and exhaust gas leaving the cycle is used to generate steam for double-stage Rankine cycle and thermochemical Cu-Cl cycle. It is significant to explore the composition of this exhaust gas coming from hazardous industrial waste incineration unit. Fig. 5 exhibits the effect of hazardous industrial waste input and combustion air input on the flowrate of carbon dioxide in the

## Page 9

incineration exhaust stream. The set point of the hazardous industrial waste input is 1 kg/s (3600 kg/h) which is taken in the range of 0.1–2 kg/s (360–7200 kg/h) and combustion air input is taken in the range of 1–10 kg/s (3600–36000 kg/h). This set point and range is applicable and used for analysis of carbon dioxide, carbon monoxide, nitric oxide and hydrogen. It can be depicted that carbon dioxide flowrate increases gradually with the rise in the hazardous industrial waste input and combustion air input flowrates and starts decreasing with the rise in combustion air input flowrate. The incineration process is dependent on the three significant inputs of hazardous waste with air and steam. This sensitivity study presented in Fig. 5 employs a fixed flow rate of steam and flow rates of waste input and air are increased. The CO₂ emissions increase until the steam input is sufficient to carry out the reaction and starts decreasing after that certain limit. Each point in this figure follows different waste and air input flowrates corresponding to the x-axis and legends; thus, CO₂ flowrate increases with the rise in input flowrates of waste and air inputs and starts decreasing for each case as system requires higher waste input flowrates to continue the reaction.

Fig. 6 displays the effect of hazardous industrial waste input and combustion air input on the flowrate of carbon monoxide in the incineration exhaust stream. The HIW incineration unit does not show the steady-state behavior as Gibbs reactor is employed in Aspen Plus which shows reaction results according to the input operating conditions. It can be depicted that carbon monoxide flowrate increases gradually with the rise in the hazardous industrial waste input in the beginning and starts decreasing gradually. As the incineration process is dependent on both steam and air input flow rates in addition to the hazardous waste, both carbon monoxide and carbon dioxide follow the same trend against the input flow rates of air and hazardous waste. This sensitivity analysis displayed in Fig. 6 employs a fixed steam flow rate while flow rates of waste input and air are increased. The carbon monoxide flow rate increases until the steam input is sufficient to carry out the reaction and starts decreasing after that certain limit.

It is significant to explore the composition of this exhaust gas coming from hazardous industrial waste incineration unit. Fig. 7 shows the effect of hazardous industrial waste input and combustion air input on the flowrate of nitric oxide in the incineration exhaust stream. The set point of the hazardous industrial waste input is 1 kg/s (3600 kg/h) which is taken in the range of 0.1–2 kg/s (360–7200 kg/h) and combustion air input is taken in the range of 1–10 kg/s (3600–36000 kg/h). It can be depicted that the nitric oxide flow rate increases until a peak value at a particular waste input reaches and decreases again as the waste input increases further. The incineration process depends primarily on both steam and air input flow rates in addition to the hazardous waste, the hydrogen flow rate increases until the steam input is sufficient to carry out the reaction and starts decreasing after that certain limit. Table 2 displays the state point data from the Aspen Plus simulation flowsheet displayed in Fig. 3.

It is significant to explore the composition of this exhaust gas coming from hazardous industrial waste incineration unit. Fig. 8 exhibits the effect of hazardous industrial waste input and combustion air input on the flowrate of hydrogen in the incineration exhaust stream. It can be depicted that hydrogen flowrate increases gradually with the rise in the hazardous industrial waste input and hydrogen flow rate level decreases with the rise in combustion air input flowrates.

4.2. Double-stage Rankine cycle

A heat recovery steam generator is used to recover the thermal energy from the incineration unit exhaust gas to generate electrical power using double-stage Rankine cycle. It is significant to conduct some sensitivity analysis on the double-stage Rankine cycle and to investigate the power generation system. Fig. 9 shows the effect of pump input flowrate on the power generated by the low-pressure and high-pressure pumps (C8 and C9) employed to the double-stage Rankine cycle and turbine input stream SP14 temperature. The pump input flowrate ranged from 5 to 6 kg/s. Fig. 9 shows that an increase in the double-stage Rankine cycle operating flowrate causes the turbine input temperature to decrease and this decreased temperature reduces the power generated by the turbines. The rise in the pump input flowrate from 5 to 6 kg/s causes turbine input temperature to decrease from 639.7 to 351.3 °C and high-pressure and low-pressure turbine power decreases from 2582.2090.2 kW and 5517.1–4211.3 kW respectively.

It is significant to investigate the same parameters of double-stage Rankine cycle and power generation system against the pump discharge pressure as well. Fig. 10 shows the effect of pump discharge pressure on the power generated by the low-pressure and high-pressure pumps (C8 and C9) employed to the double-stage Rankine cycle and turbine input stream SP14 temperature. The pump discharge pressure ranged 40–80 bar. Fig. 10 shows that

![Fig. 6. Effect of hazardous industrial waste and combustion air on carbon monoxide flowrate.](image.png)

![Fig. 7. Effect of hazardous industrial waste and combustion air on nitric oxide flowrate.](image.png)

## Page 10

Table 2

State point data from the Aspen Plus simulation flowsheet displayed in Fig. 3.

| Stream | From | To | T (°C) | P (bar) | h (kJ/mol) | s (kJ/kmolK) | m (kg/s) | ex (kW) |
|--------|------|----|-------|--------|-----------|-------------|---------|---------|
| SP1    | C1   | 25 | 1.01  | 3.13   | 9.03       | 1.00        |         |         |
| SP2    | C1   | 132.2 | 1.01  | -11.14 | 1.66       | 5.22        | 82.38   |         |
| SP3    | C1   | 42.7 | 1.01  | -11.14 | 1.66       | 5.22        | 6.74    |         |
| SP4    | C2   | 47.7 | 1.01  | -11.14 | 1.66       | 5.22        | 6.74    |         |
| SP5    | C2   | 47.7 | 1.01  | 0.00   | 4.27       | 11.34       | 0.27    |         |
| SP6    | C4   | 25  | 1.01  | -45.03 | -17.73     | 0.26        | 0.02    |         |
| SP7    | C3   | 25  | 1.01  | -6.33  | 62.37      | 12.10       | 9310.58 |         |
| SP8    | C4   | 1372.9 | 1.01  | -6.33  | 62.37      | 12.10       | 9310.58 |         |
| SP9    | C5   | 1372.9 | 1.01  | -6.33  | 62.37      | 12.10       | 9310.58 |         |
| SP10   | C5   | 1372.9 | 1.01  | -51.16 | 11.62      | 12.10       | 109.51  |         |
| SP11   | C7   | 11  | 1.01  | -285.80 | -163.14    | 5.50        | 0.00    |         |
| SP12   | C10  | 25  | 0.5   | -285.80 | -163.14    | 5.50        | 0.00    |         |
| SP13   | C6   | 26.0 | 50   | -225.40 | -43.89     | 5.50        | 7585.22 |         |
| SP14   | C7   | 48.7 | 50   | -233.08 | -42.31     | 5.50        | 5097.43 |         |
| SP15   | C8   | 29  | 10   | -248.99 | -81.05     | 5.50        | 3766.83 |         |
| SP16   | C9   | 40  | 0.5   | -51.46 | 10.81      | 12.10       | 86.30   |         |
| SP17   | C11  | 90.3 | 1.01  | -285.80 | -163.14    | 0.04        | 0.00    |         |
| SP18   | C11  | 25  | 1    | -224.85 | -10.65     | 0.04        | 30.97   |         |
| SP19   | C11  | 500 | 1    | -193.55 | 334.01     | 1.07        | 67.39   |         |
| SP20   | C12  | 13  | 400  | 1    | -382.95    | 1268.04    | 0.75    | -2.04   |
| SP21   | C13  | 14  | 400  | 1    | -130.41    | 22.67      | 0.32    | 57.55   |
| SP22   | C13  | 18  | 400  | 1    | -383.40    | 1267.43    | 0.75    | -2.95   |
| SP23   | C14  | 15  | 500  | 1    | 44.47      | 99.32      | 0.75    | 283.32  |
| SP24   | C15  | 16  | 500  | 1    | 14.93      | 29.72      | 0.06    | 10.62   |
| SP25   | C16  | 17  | 500  | 1    | 51.80      | 116.65     | 0.69    | 272.44  |
| SP26   | C16  | 25  | 1    | 20.00   | 140.53     | 0.69       | 0.00    |         |
| SP27   | C17  | 25  | 1    | -285.80 | -163.18    | 0.04       | 0.00    |         |
| SP28   | C17  | 25  | 1    | -174.51 | 28.80      | 0.04       | 108.12  |         |
| SP29   | C17  | 69.0 | 1    | -155.93 | -44.47     | 0.32       | -0.23   |         |
| SP31   | C18  | 25  | 1    | -50.54  | 240.96     | 1.01       | -0.12   |         |
| SP32   | C19  | 25  | 1    | 0.00   | 0.11       | 0.01       | -0.11   |         |
| SP33   | C20  | 25  | 1    | -67.79  | 319.84     | 1.00       | 0.00    |         |
| SP34   | C20  | 25  | 1    | -59.50  | 451.97     | 1.00       | -326.62 |         |
| SP35   | C21  | 22  | 100  | 1    | -239.28   | -36.74     | 0.06    | 30.87   |
| SP36   | C22  | 100 | 1    | 50.81   | 743.18     | 0.94       | -328.86 |         |
| SP37   | C22  | 23  | 100  | 1    | 91.98     | 1098.29    | 0.94    | -781.83 |
| SP38   | C23  | 26.7 | 1.01  | -293.39 | -176.70    | 45.36      | -2.02   |         |
| SP41   | C25  | 15.6 | 1.01  | -18.29  | 0.12       | 6.35       | 1.01    |         |
| SP42   | C25  | 15.6 | 1.01  | -311.50 | -190.32    | 46.57      | 51.93   |         |
| SP43   | C25  | 60  | 1.01  | -340.70 | -2.40      | 1.56       | 46.08   |         |
| SP44   | C26  | 60  | 1.01  | -290.97 | -168.91    | 45.02      | 261.13  |         |
| SP45   | C26  | 60  | 1.01  | -290.97 | -168.91    | 45.02      | 261.13  |         |

Fig. 8. Effect of hazardous industrial waste and combustion air on hydrogen flowrate.

Fig. 9. Pump input flowrate effect on turbine work rate and input temperature.

an increase in the pump discharge pressure causes the turbine input temperature to increase and this increased temperature increases the power generated by the high-pressure turbine and the power generated by the low-pressure turbine decreases because of the discharge pressure for the turbines is kept constant. The rise in the pump discharge pressure from 40 to 80 bar causes the turbine input temperature to increase slightly from 485.3 to 486

## Page 11

4.3. Thermochemical copper-chlorine cycle

The additional heat is recovered from the exhaust gas to feed the thermochemical Cu-Cl cycle with steam. The high temperature exhaust gas converts the water coming through stream SP18 into steam at 500 °C via SP19. It is significant to conduct some sensitivity analysis on the thermochemical Cu-Cl cycle and to investigate the hydrogen production system. Fig. 11 shows the steam input flowrate effect on heat rate of the heaters (C14, C18 and C21) in the Cu-Cl cycle. The heater C14 and C21 absorb heat while heater C18 releases heat. The steam input flowrate ranged from 3.6 to 36 kmol/h. Three different Y-axis are used to plot the heat rate of the heaters C14, C18 and C21. Fig. 11 displays that an increase in the steam input flowrate causes an increase in the heat rate of the heater employed to the thermochemical Cu-Cl cycle.

Fig. 12 displays the steam and CuCl₂ input flowrates effect on the output flowrate of oxygen from the thermolysis reactor and hydrogen output flowrate from the electrolysis reactor. The steam input flowrate ranged 1–6 kmol/h and CuCl₂ input flowrate ranged 1–10 kmol/h. The output flowrate of hydrogen is double the oxygen flowrate. The two consecutive bars show the oxygen and hydrogen output flowrates and the double hydrogen flowrate can be depicted from the figure and it displays the gradual rise in oxygen and hydrogen output flowrates with an increase in input flowrates.

Fig. 13 exhibits the steam and cupric chloride input flowrates effect on the heat rate of the thermolysis reactor C15. The steam input flowrate ranged 1–10 kmol/h and CuCl₂ input flowrate ranged 1–20 kmol/h. The steam flowrate is plotted on the x-axis, the cupric chloride flowrate is plotted on the y-axis and heat rate of the thermolysis reactor is plotted on the z-axis. Fig. 13 exhibits the gradual rise in the heat rate of the thermolysis reactor with the rise in input steam and cupric chloride flowrates.

Fig. 14 shows the effect of cupric chloride input flowrate on output oxygen flowrate from the thermolysis reactor, hydrogen output flowrate from the electrolysis reactor and decomposition

![Fig. 10. Pump discharge pressure effect on turbine work rate and input temperature.](image)

![Fig. 11. Steam input flowrate effect on heat rate of the heat exchangers in Cu-Cl cycle.](image)

![Fig. 12. Steam and CuCl₂ input flowrate effect on hydrogen and oxygen output flowrates.](image)

## Page 12

reactor heat rate. The cupric chloride input flowrate ranged from 1 to 10 kmol/h. The output flowrates of hydrogen and oxygen are displayed on the primary y-axis while heat rate of the thermolysis reactor is displayed on the secondary y-axis. Figure displays the gradual rise in oxygen and hydrogen output flowrates and heat rate of the thermolysis reactor with an increase in input cupric oxide flowrate. The rise in cupric chloride input flowrate from 1 to 10 kmol/h causes the rise in oxygen and hydrogen flowrates from 0.25 to 2.5 kmol/h and 0.5–5 kmol/h respectively and heat rate of the thermolysis reactor increases from 68.69 to 686.9 kW.

5. Conclusions

In this study, a novel hazardous industrial waste incineration system is proposed for energy generation and hydrogen production. The incineration plants treating the waste and converting waste into energy can be substituted for conventional energy production and will also subsidize resolving environmental problems. The incineration unit exhaust gas is processed through the heat recovery steam generator to generate power through double-stage Rankine cycle. The additional heat is employed for hydrogen production through the thermochemical Cu-Cl cycle and to capture the \( \text{CO}_2 \) emissions released by the incineration exhaust gas, aqueous ammonia-based system is employed. This study employs the Aspen Plus V9 software for the designed system simulation. A number of sensitivity analyses are conducted to investigate each subsystem of the proposed hazardous industrial waste incineration system. Following are the significant conclusions of the present study:

- The proposed system generates 7.08 MW of electrical power output using the double-stage Rankine cycle.
- The thermochemical cycle hydrogen production flowrate achieved by the designed system is 12.6 kmol/h.
- The designed system also produces 7.2 kmol/h of hot water.
- The performance assessment is measured in terms of energy and exergy efficiencies and efficiencies are found to be 39.1% and 43.3% respectively.
- A comprehensive economic analysis is recommended to be investigated in future studies.
- Conventional plants can incorporate the hazardous waste incineration plant to resolve the environmental problems by employing the hazardous industrial waste to produce useful commodities of hydrogen and power and \( \text{CO}_2 \) capturing unit to capture carbon emissions.

**CRediT authorship contribution statement**

H. Ishaq: Formal analysis, Data curation, Writing - original draft. 
I. Dincer: Writing - review & editing, Project administration,

## Page 13

Validation, Supervision.Declaration of competing interestThe authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.Nomenclatureen specific energy (kW)Exdest exergy destruction (kW)ex specific exergy (kJ/kg)h specific enthalpy (kJ/kg)m mass flowrate, kg/sLHV lower heating value (kJ/kg)T temperature (°C)Q heat rate (kW)W work rate (kW)Greek lettersηen energy efficiencyηex exergy efficiencySubscriptsC# component namedest destructionHEX heat exchangerin inputout outputRC Rankine cycleSP State pointAcronymsAACC Aqueous ammonia CO₂ capturingAHU Ash handling unitCu-Cl Copper-chlorineHEX heat exchangerHIW Hazardous industrial wasteHPP high-pressure pumpHRSG Heat recovery steam generatorHRU Heat recovery unitLPP low-pressure pumpPEM Proton exchange membraneST Steam turbineWIU Waste incineration unitReferencesBlahuskova, V., Vlček, J., Jancar, D., 2019. Study connective capabilities of solid residues from the waste incineration. J. Environ. Manag. 231, 1048–1055. https://doi.org/10.1016/j.jenvman.2018.10.112. October 2018.Buekens, A., 2013. In: Meyers, R. (Ed.), Incineration Technologies. https://doi.org/10.1007/978-1-4614-5752-7. Committee on Health Effects of Waste Incineration, 2000. Waste incineration and public health. In: Waste Incineration and Public Health. https://doi.org/10.17226/5803.

