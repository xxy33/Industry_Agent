## Page 1

Combining waste-to-energy steam cycle with gas turbine units

Michele Bianchi \(^a\), Lisa Branchini \(^b,^*\), Andrea De Pascale \(^a\)

\(^a\)Università di Bologna – DIN, Viale del Risorgimento 2, 40136 Bologna, Italy
\(^b\)Università di Bologna – CIRI ENA, via Angherà, 22, Rimini 47900, Italy

HIGHLIGHTS

• Guidelines for waste to energy–gas turbine integrated power plants are presented.
• Modifications to the WTE cycle and resulting enhancement performance are presented.
• Parametric analysis on GT discharged heat on steam mass flow rate is carried out.
• Optimum plant match condition in terms of plants capacity ratio is identified.
• Performance indexes to quantify efficiency and power output allocation are presented.

ARTICLE INFO

Article history:
Received 30 October 2013
Received in revised form 28 February 2014
Accepted 16 March 2014
Available online 6 April 2014

Keywords:
Waste-To-Energy (WTE)
Municipal Solid Waste (MSW)
Gas Turbine (GT)
Thermodynamic analysis
Parametric analysis

ABSTRACT

In recent years, interest has been growing in developing new possibilities to maximize the conversion of waste into energy. Technologies allowing for efficient Waste-To-Energy (WTE) conversion are supported in the EU, by the European Waste Framework Directive, suggesting an efficiency criteria aimed at introducing a reference quality standard. Nevertheless, current state-of-the-art WTE plants are typically characterized by low efficiency values, compared to conventional steam power plants using fossil fuels. This is mainly due to limitations in the WTE steam cycle design parameters, in comparison with large fossil fuelled power plants.

This paper focuses on an innovative and promising strategy to improve waste conversion through integration of a conventional WTE power plant with a Gas Turbine (GT). The resulting WTE–GT integrated plant requires to conceive a redesign and an optimization of the steam-gas cycle. In particular, this study investigates the feasibility of utilizing the hot gases leaving the GT to superheat the steam leaving the WTE steam generator, as well as heating the feed water returning to the steam generator of the WTE condenser. Parametric analysis of the effect of the GT discharged heat on the steam mass flow production is carried out and the optimum plant match condition in terms of plants capacity ratio is identified. Detailed modifications to the WTE cycle and the resulting enhancement of its performance are presented.

Numerical results for a representative WTE plant integrated with different GT commercial units are shown and discussed. The carried out analysis shows that combining WTE and GTs provides power output increase up to 80% and a steam turbine mass flow increase up to 50%, compared to a mid-size reference WTE with efficiency of 27%. A First Law Efficiency increase in the range of 8–15% points can occur, depending on the GT model and layout selection. Results of the study suggest issues and useful guidelines to: (i) create new advanced WTE–GT integrated power plants or to (ii) repower existing low-performing WTE power plants, in order to increase waste conversion into energy.

© 2014 Elsevier Ltd. All rights reserved.

1. Introduction

In the past, incineration plants were only aimed at reducing Municipal Solid Waste (MSW) volume and hygienic issues; nowadays, generation of useful energy from MSW conversion is a required outcome of incineration, recognized as important as MSW treatment. MSW energy conversion in Waste-To-Energy (WTE) power plants is one of the main strategies of an integrated waste management system, in most of the industrialized countries [1–3].

1.1. Brief overview of European scenario on WTE

The potential of WTE conversion is increasing throughout Europe, both in terms of plants number and capacity, furthered by legislative directives [1]. Differences from country to country

## Page 2

still exist, focusing on integrated waste management, but with a general decreasing trend of MSW disposal with landfilling: at Community level, 40% of generated MSW is recycled or composted, 20% incinerated and the reaming landfilled; in some countries, like Germany, Austria, the Netherlands, Denmark, Belgium and Sweden, recycling and energy recovery prevail. Outside the EU, Switzerland has already met the objectives of complete elimination of the landfills. Overall, in the 30 countries, there are 446 municipal waste incineration plants (398 in the EU27), which treated 69.7 million tons in 2009 (65.1 million tons in the EU27) [4].

1.1.1. WTE efficiency in a representative national scenario

Focusing on Italy, as representative case, latest recorded data (2010) [5] show 50 operating incinerators, with a total capacity equal to 7.12 Mtons/year, corresponding to 2925 MWt, thermal capacity and to 782 MWt electric power output. Energy recovery is obtained in almost all plants (49 out of 50): in all cases, electricity production is performed, while only 11 plants are Combined Heat and Power (CHP) systems. Fig. 1 shows the distribution of WTE nominal gross electric size and thermal capacity. It is interesting to note that 34 out of 50 plants have a capacity equal or below 50 MWt (mainly old generation), while only few new plants exceed 100 MWt. Fig. 1 also shows different values of gross electric efficiency, depending on the technology level, size and age of the plant. In most of the cases it is between 18% and 25%, while only in few cases gross efficiency is above 30%.

Fig. 2 shows the total amount of electric and thermal energy generated by WTE power plants in Italy between 2004 and 2010 [5]. A growing trend of generated energy is evident, with an increase of more than 1450 GWt, and 650 GWt, respectively for electric and thermal energy. A further significant increase in capacity is expected in the Italian scenario, by the end of 2014.

1.1.2. EU regulation framework oriented to WTE efficiency

The Waste Framework Directive (WFD) 2008/98/EC promotes production of energy from MSW introducing an energy efficiency

Fig. 1. Typical WTE electric power output and input thermal capacity (Italian scenario [5]). 

Fig. 2. Electrical and thermal energy generated in WTE power plants, per year, in Italy [5].

## Page 3

criteria (the so-called "R1 formula" [1]) for WTE plants, to obtain the "recovery" or "waste disposal" status under certain conditions. The aim of the WFD is to drive WTE facilities to maximize energy recovery and utilization of waste heat, in order to substitute energy produced with conventional fossil fuelled power plants. The R1 ratio is a modified efficiency index, including in its expression all energy input/output of the WTE, i.e. electricity and thermal production, losses, input waste, imported electricity and additional fuels. The "R1" formula [1] is defined as:

\[
R1 = \frac{E_{\text{prod}} - (E_f + I_{\text{imp}})}{f_b \cdot (E_f + E_w)}
\]  

(1)

where:

- \(E_{\text{prod}}\) is the annual energy produced as heat or electricity. It is calculated with energy in the form of electricity being multiplied by 2.6 and heat produced for commercial use multiplied by 1.1. So, \(E_{\text{prod}}\) can be regarded as an "equivalent primary energy": the energy input, with conventional fossil fuels, to generate the same amount of electricity and heat as the WTE power plant. It is important to understand that equivalence values are not exact coefficients or conversion factors. They provide an estimation of the energy required to produce the same amount of energy output externally.
- \(E_f\) is the annual energy input to the system from fuels contributing to the production of steam (e.g. natural gas used, if necessary, as an additional fuel to increase post combustion temperature).
- \(E_w\) is the annual energy contained in the waste, calculated using the net calorific value of the waste.
- \(I_{\text{imp}}\) is the annual energy imported, excluding \(E_f\) and \(E_w\).
- \(f_b\) is a factor accounting for energy losses due to bottom ash and radiation (assumed equal to 0.97).

A minimum value of R1 is required for WTE facilities to achieve the status (R1 = 0.60 for existing plants, R1 = 0.65 for new plants). This poses no problem for few large, new and most advanced WTE plants to achieve the "energy recovery" status; on the contrary, for the diffused, small and old facilities, only the less performing "waste disposal" status can be achieved. The reason is linked to the limited thermodynamic conversion efficiency of typical WTE power plants: as described also in [6,7], low steam cycle parameters and small capacity of WTE facilities negatively affect efficiency of MSW energy conversion.

Figs. 3 and 4 show the maximum, minimum and average R1 values for existing European WTE plants [8] and the thresholds for energy recovery status. In particular, Fig. 3 shows the effects of the plant capacity on the achieved R1 values; Fig. 4 shows instead a comparison of the achieved R1 values by WTE producing only electricity, or by the plants providing only heat, or by CHP plants. On average, R1 is higher for WTE with highest capacity (>250 Mton/y) and working in CHP mode.

The described scenario justifies a design trend towards large WTE and with CHP arrangement, in order to achieve the energy recovery status. Moreover, even if R1 threshold values can be satisfied, this does not imply that high conversion efficiency is achieved in conventional WTE plants. Indeed, the current technological limits of conventional WTE plants, based on a superheated steam thermodynamic cycle, still penalize the electric energy efficiency of existing WTE (Fig. 1).

Improved electric efficiency of MSW-fired steam units can be achieved only by tolerating higher corrosive rates for increased superheating temperatures, and consequently higher maintenance costs [6].

Thus, especially for small, inefficient but diffused WTE plants, new strategies to maximize the MSW energy conversion are currently under investigation. This calls for novel approaches and possibilities. In particular, the idea of an integrated configuration made up of a WTE and a Gas Turbine (GT) originates, driven by the desire to eliminate or, at least, mitigate limitations of the thermodynamic cycle affecting the WTE conversion process.

2. Mid size WTE reference steam cycle

In order to perform a thermodynamic parametric investigation on the potential of a WTE-GT integrated power plant, a reference stand-alone WTE has been defined. This standard state-of-the-art plant represents the starting point for the implementation of the proposed integration with GT. The following aspects have been taken into account and fixed, to characterize the reference WTE: (i) a given size in terms of MSW input capacity, (ii) a given thermodynamic arrangement in terms of layout and (iii) a standard level of steam cycle parameters of the WTE. The stand-alone WTE size and performance data are collected in Table 1, a schematic layout of the reference WTE steam cycle is shown in Fig. 5 and the steam cycle thermodynamic parameters are summarized in Table 2.

## Page 4

Table 1Main data of the reference stand-alone WTE plant.

| Reference WTE size & capacity data |  |
|-----------------------------------|--|
| Daily capacity (t/d)                | 400 |
| Annual capacity (t/y)              | 135000 |
| MSW mean LHV (MJ/kg)             | 11.9 |
| Thermal capacity (MWt)             | 55   |
| Number of lines                   | 2    |
| Combustion system                 | Grate |
| Gross output power (MW)           | 15.7 |
| Net Electric power output (MW)    | 14.9 |
| Net Electric efficiency (%)       | 27.3 |

Corrosion is the most important problem in a waste boiler; unfortunately corrosion processes have a multiple nature, they change over time according to MSW composition and are strictly related to the characteristic of the produced steam.

Corrosion problems bind the inlet turbine temperature to be between 370°C and 450°C. Low superheating temperatures also imply moderate evaporation pressure, in order to limit the liquid fraction at the steam turbine outlet: typically between 40 and 50 bar. Besides, high values of the evaporation pressure (above 50 bar) require a protection of the combustion chamber with a noble metal layer, to avoid corrosion problems. Typical flue gases outlet temperatures range from 180°C to 250°C, significantly higher than those typical for fossil fuel power plants. Values equal or below 160°C can only be achieved in advanced plants. The typical size of an incineration plant is smaller than that of a conventional fossil plant. The electric power generated from the combustion of waste (usually between a few MW up to a maximum of 70-80 MW) is one or two order less than that of a conventional power plant. Moreover, the layout of the plant must be as simple as possible to reduce the investment costs. Surface condenser with air cooling towers or air cooler condenser are generally used for steam condensation, implying high condensation pressure (i.e., 0.2-0.1 bar), while 0.05 bar is the value for conventional power plant using surface condenser with open cycle. The net electric efficiency is also negatively influenced by the high air excess necessary for the waste combustion and, as a consequence, by the high volume of combustion products. Thus, considerable amount of exhaust flue gases are discharged raising the auxiliary power consumptions and the discharged heat. Because of these reasons the conversion efficiency of the steam cycle for a WTE power plant hardly exceeds 30%, while average net electric efficiency is usually around 25% [6].

The assumed capacity, equal to 400 t/day of input MSW, is typical for a medium-size WTE plant and it is in line with the average values of data presented in Fig. 1.

A superheated steam cycle without reheating and with steam extractions has been considered. This adopted cycle layout arrangement is also quite common for medium-size WTE power plants [9].

As shown in Fig. 5, the superheated steam generated inside the WTE boiler, coming from the SuperHeater (SH) bank located in the convective section of the boiler, is sent to the Steam Turbine (ST), featuring two ST bleeds: one bleed (at higher pressure) is used to feed the Deaerator (DEA) and to complete the primary air preheating, before combustion; the second bleed (at lower pressure) is used in the Feed Water (FW) heat exchanger. Water cooling with closed loop is used for combustion grate; after passing through the grate, the hot water is used to preheat the primary and secondary inlet air streams. The Economizer (ECO) is located at the end of the WTE boiler convective section, while the Evaporator (EVA) is split in different heat exchanger banks, located in both the radiating and the convective sections of the boiler.

The steam cycle thermodynamic arrangement, the fluid properties and the overall performance of this reference WTE plant have been fully reproduced, simulating it by means of a commercial software [10], based on a lumped parameter modeling approach, used in conventional power plant industry for complex energy system characterization and performance prediction. The software basically solves mass and energy balance equations in steady state conditions for each component (heat exchangers, expanders, compressors, pumps, etc.), providing flows, thermodynamic states, exchanged heat and power between the system components.

Thermodynamic input for the WTE simulation, collected in Table 2, have been selected considering statistical data distribution.

![Fig. 5. Schematic layout of the reference stand-alone WTE plant.](image)

## Page 5

Table 2 Steam cycle thermodynamic parameters of the reference stand-alone WTE plant.

| Steam turbine data |  |
|-------------------|----|
| Steam mass flow rate (kg/s) | 18.9 |
| Turbine inlet temperature (°C) | 390 |
| Turbine inlet pressure (bar) | 43 |
| Turbine isentropic efficiency (−) | 0.9 |
| ST high pressure bleed (bar) | 3.5 |
| ST low pressure bleed (bar) | 1.35 |
| Condenser pressure (bar) | 0.1 |

| WTE boiler data |  |
|-------------------|----|
| Evaporation pressure (bar) | 49 |
| Steam superheated temperature (°C) | 395 |
| Primary air inlet temperature (°C) | 120 |
| Secondary air inlet temperature (°C) | 50 |
| Oxygen vol. dry fraction in exhaust gases (%) | 7.5 |
| FW outlet temperature (°C) | 100 |
| DEA pressure (bar) | 3 |
| Exhaust gas temperature (°C) | 164 |
| Recirculated exhaust gas rate (%) | 15 |
| Recirculated exhaust gas temperature (°C) | 150 |
| Steam cycle auxiliary consumption (MW) | 0.9 |
| Pressure losses in each heat exchanger (%) | 2 |

![Fig. 6. Superheated steam temperature and pressure for steam cycles of existing WTE plants (Italy, 2010 [5]).](image)

of steam cycle parameters for existing WTE plants. In particular, Fig. 6 shows superheated steam temperature and pressure of available plants, with reference to the Italian scenario. Data shown in this figure, collected in [5], have been here averaged, to identify the main characteristics of the reference WTE power plant at the end of 2010 (see Table 1). Other input data required to simulate the WTE steam cycle e.g., steam pressure losses and heat losses into boiler drum and distribution pipes, have been assumed in line with typical WTE steam cycle power plants.

3. Hybrid combined cycles for WTE–GT integration

This study proposes the integration of a WTE plant with a GT, obtaining a particular Hybrid Combined Cycle (HCC). The HCC concept basically involves a thermal connection between a Topping Cycle (TC) and a Bottoming Cycle (BC). The term Hybrid denotes specifically “dual-fuel” systems, where different input fuels for the TC and BC or different energy sources are used [11–14]. A big advantage of the HCC is the possibility to utilize low-grade fuels (e.g., MSW, biomass [15]) in the BC, while exploiting the full potential of high-grade fuels (gaseous or liquid) in the TC. The BC, then, has its own individual combustion chamber, in which the bottoming fuel is fired.

Generally speaking, two basic types of HCC arrangements are possible, depending on TC purpose [16]:

1. **Steam/water side integration**, where heat at the TC exhaust is used in a HRSG, to increase steam cycle properties, contributing to the BC power output.
2. **Windbox repowering**, where the TC exhaust is supplied to the BC boiler and used as pre-heated combustion air for firing the BC fuel.

The two HCC layouts, obtained with a WTE as BC and a GT as TC, are simply shown in Fig. 7. **Steam/water side integration** (Fig. 7a) represents a cost-effective method to increase the electric efficiency in comparison with a reference WTE (Fig. 5), without new expensive materials; indeed, a further superheating of the steam is performed in a separated HRSG, by means of a high grade fuel, not able to cause corrosion problems in the SH bank. The **Windbox repowering** (Fig. 7b), instead, due to a considerable increase in terms of combustion gas volumetric flow rate, requires a significant redesign of combustion, convective and gas cleaning sections.

3.1. State of the art on integrated WTE–GT

HCC with MSW as BC fuel has become a very attractive topic for scientific and industrial research, during the last 15 years [17–27]. Several authors investigated possible arrangements of HCC plants with WTE. Eber et al. [17] firstly proposed external superheating of steam, coming from MSW boiler, in a simple natural gas burner. The study, where natural gas has been limited to 25% of the total energy input, highlighted thermodynamic and economic feasibility of this solution.

The idea of integrating a WTE with a topping GT has been put forward by Lowry and Martin [18] and Wiekmeijer [19]. Lowry and Martin evaluated a simplified arrangement in which the GT exhaust gas superheats the MSW generated steam. Wiekmeijer's study focuses on a more complicated steam/water side integration arrangement with ECO and final SH in a HRSG [19].

Terasawa and Ogura [20] mentioned the HCC alternative for rationalization of MSW incineration practices. Ito et al. [21] evaluated the economic and energy characteristics of a MSW boiler integrated with a topping GT in CHP mode. Sue [22] suggested application of a steam-injected GT as TC in a MSW fired power unit. Otoma et al. [23] performed LCA for a WTE with low steam parameters and electric efficiency of 15%. Then, they evaluated options for topping this base-case boiler with a GT. Holmgren [24] focused on a thermodynamic and sensitivity analysis of the overall performance of three different HCC configurations of a WTE–GT in CHP mode. Results highlighted the advantages of the HCC in comparison with separate plants (existing MSW-fired WTE, CHP plant and GTCC plant). Korobitsyn et al. [25], examined different WTE–GT HCC configurations, featuring final steam superheating by the GT exhaust gas. Their results showed an increase in the HCC electric efficiency compared to the average efficiency of the individual single-fuel plants (one simple MSW-fired steam cycle with efficiency close to 25% and one GTCC). Moreover, this study suggested definitions to evaluate, within the HCC, the separated contribution of MSW to the electric efficiency. Finally,

## Page 6

Udomsri et al. [26] investigated economic performance of WTE–GT, showing that HCC is a viable solution in comparison with conventional WTE.

Despite this large literature, the actual diffusion of integrated WTE–GT plants is really poor [27], confirming that this is a still new and under development solution. To the Authors knowledge, only two WTE–GT plants are located in the EU (Zabalgarbi, Spain [28–30] and Moerdijk, the Netherlands [31]) and one in Japan (Takahama [32]). By the way, only the first one has been designed as new WTE–GT integrated plant, while the others are retrofit of WTE. The limited diffusion of the integration concept can be mainly linked with regulation lacking concerning multiple fuel and renewable incentive allocation, rather than technical issues.

The most promising, short term HCC solution, not requiring a complete redesign of the MSW boiler, is the steam/water side integration, investigated in the following paragraphs. One important aim of this study, not covered in the above cited references, is to find out the optimal GT size, for the proposed WTE–GT integrated configurations.

4. WTE integration with GT units: investigated layout cases and results

The first proposed WTE steam/water side integration layout is shown in Fig. 8. A one pressure level (1PL) arrangement with HRSG has been considered. In this layout (named Case A), the MSW boiler has the task of producing saturated steam, while water preheating (occurring in ECO) and steam superheating (in SH) are incorporated into the HRSG. Indeed, in this proposed arrangement, in order to eliminate corrosion problems into the original SH of the WTE, the steam superheating process is moved inside the HRSG. Inside the WTE convective section, a small Dryer bank replaces the original SH of Fig. 5. The Dryer is used only to slightly increase the saturated steam temperature (of about 5°C) to avoid steam condensation in the distribution pipes towards SH.

A preliminary parametric analysis on this integrated WTE–GT base configuration was carried out in [6]. The additional steam mass flow rate generated in the MSW boiler caused by the integration was highlighted. This previous investigation showed

![Fig. 7. HCC with WTE and GT: (I) steam/water side integration; (II) Windbox repowering.](image)

![Fig. 8. WTE–GT integrated layout Case A.](image)

## Page 7

a link between the steam mass flow ( \(m_s\) ) and the GT size. Results of the study suggested that two key factors for the WTE-GT HCC optimal design are: the GT discharged thermal power ( \(Q_{EXH}\) ) and the MSW input power ( \(F_{W}\) ). An optimum condition in terms of ratio between \(Q_{EXH}\) and \(F_{W}\) had been identified to maximize steam generation and steam superheated temperature and to minimize exhaust gases temperature. This optimum depends on the steam cycle pressure and SH temperature.

In this study, a first thermodynamic analysis of the WTE-GT plant is carried out by means of a numerical calculation code [10], in order to define the optimal WTE-GT matching, i.e. the optimal GT sizing, given the steam cycle parameters (max pressure and temperature). Fig. 9 shows the steam production versus \(Q_{EXH}/F_{W}\) for the WTE-GT plant featuring the above described Case A layout (continuous line). This line is obtained, according to the analysis performed in [7], by simulating the GT exhaust as a variable heat source and for fixed steam cycle parameters. In particular the \(p-T\) values at the ST inlet are initially set equal to \(p_{ST} = 80\) bar, \(T_{ST} = 480^\circ C\); these values are compatible with conventional GT exhaust temperature values (typically around 500–550 \(^\circ C\)), considering a min approach of 20 \(^\circ C\).

A maximum value of the generated \(m_s\) can be identified; beyond this value, an increase in the HRSG thermal input (\(Q_{EXH}\)), does not lead to additional benefits, as the GT would be thermally oversized, causing higher HRSG outlet gas temperature, i.e. the GT discharged heat is not fully exploited (see [7]). The max calculated \(m_s\) values of the WTE-GT plant are, in this \(p-T\) set case, 150% higher than values of the steam mass flow in the reference WTE.

In order to further improve the WTE-GT integrated thermodynamic performance, an advanced configuration (Case B), shown in Fig. 10, has been also considered. The possibility to share the economizer section between WTE boiler and HRSG is proposed with a parallel arrangement. Water flow downstream DEA is split into two streams: a fraction (\(f\)) goes into ECO2, the economizer section inside the HRSG, while the remaining part (\(1-f\)) is sent to ECO1, inside the WTE boiler. A Mixer is introduced before EVA, to mix the two ECOs outlet streams. The split factor \(f\) has been set in order to equalize the mixer inlets temperatures.

The reduction in the amount of heat necessary for water economization inside the HRSG, due to the parallel ECO configuration of Case B, leads to a decrease in the optimal \(Q_{EXH}/F_{W}\) value, as shown in Fig. 9 (dotted line). Instead, the max generated \(m_s\) is the same for both layouts, for a given \(p-T\) set. Thus, this investigation suggests that Case B can be more convenient, allowing to produce the same steam amount of Case A, but using a smaller GT.

4.1. Gas turbine units selection

In order to evaluate more accurately the effect of specific GT machines on the WTE-GT integrated plant performance, a new

![Fig. 9. \(m_s\) vs \(Q_{EXH}/F_{W}\) for three steam cycle \(p-T\) sets – Case A & Case B layouts; commercial GT units are shown.](image)

![Fig. 10. WTE-GT integrated layout with parallel economizers – Case B.](image)

## Page 8

numerical investigation has been performed, by introducing in the full WTE-GT thermodynamic model, a model-library commercial GT machine [10], with specified nominal data of the exhaust mass flow and temperature.

Different commercial units have been selected in this study, namely: GE 5251M (GTO), Rolls Royce RB211 (GT1), GE LM2500 PJ (GT2) and GE LM2500 PH (GT3). Design data of GTs @ ISO full load condition are reported in Table 3 [10], while the corresponding points are shown in Fig. 9. The GT discharged thermal power is also given in Table 3.

As shown in Fig. 9, GT1 unit has been selected close to the optimum \(Q_{EXH}\) value (i.e. min \(Q_{EXH}\) granting max \(m_s\)) for Case A; in a similar way, GT2 is close to the optimum point for Case B; finally, GT3 is characterized by an undersized thermal power and GTO is oversized for both layouts. As shown in Table 3, the electric efficiency of the GTs, ranging between 25% and 36%, is a key factor which strongly affects the value of \(Q_{EXH}\). Indeed, GTO is the smallest electric size unit, but it results oversized in terms of \(Q_{EXH}\) because of the lowest \(η_{GT}\) value.

4.2. WTE-GT integrated plant numerical results

Numerical results of WTE steam cycle integration with GT units are shown in Table 4, for both Case A and Case B layouts. A performance assessment has been carried out, depending on the selected GT unit and WTE-GT integrated configuration. In particular, due to the multi-fuel configuration of the investigated HCC plants, the conversion efficiency quantification is not a simple task [32,33]. For this reason, different key performance indicators have been taken into account in this paper, namely:

(i) Steam cycle mass flow rate, \(m_s\). (ii) HRSG effectiveness, \((T_{O,GT} - T_{O,HRSG})/(T_{O,GT} - T_{amb})\). (iii) ST power increase vs. WTE stand-alone. (iv) First Law Efficiency, \((P_{WTE+GT})/(F_{NG} + F_{W})\). (v) Waste Synergy Index, \((P_{WTE+GT} - 0.41 \cdot F_{NG})/F_{W}\). (vi) Natural Gas Synergy Index, \((P_{WTE+GT} - P_{WTE})/F_{NG}\). (vii) Multi Fuel Synergy Index, \((P_{WTE+GT} - P_{WTE} - P_{GT})/(P_{WTE} + P_{GT})\).

Among the above listed performance indicators, the First Law Efficiency (iv) is a basic well known index, which considers both fuels (NG and MSW) with equal importance. Using a different approach, the extra power, generated as a consequence of WTE-GT integration, can be assigned to NG or MSW input [32,33]. If the benefit is assigned to NG, the Natural Gas Synergy Index (vi) can be used to measure the WTE-GT incremental performance and it can be compared with the GT unit efficiency; on the other side, the Waste Synergy Index (v) can be used to measure the WTE-GT incremental performance compared to the WTE stand alone;

Table 3
Nameplate data of selected GT units at ISO cond.

| GT0 5251M | GT1 RB211 | GT2 LM2500 PJ | GT3 LM2500 PH |
|----------|-----------|----------------|----------------|
| \(P_{GT}\) (MW\(_e\)) | 17.8 | 27.1 | 22.6 | 20.8 |
| \(T_{O,GT}\) (°C) | 510 | 506 | 544 | 533 |
| Air flow (kg/s) | 96.0 | 90.6 | 64.7 | 63.6 |
| Exh. flow (kg/s) | 97.5 | 92.3 | 68.3 | 64.2 |
| \(η_{GT}\) (%) | 24.9 | 35.2 | 35.7 | 35.7 |
| \(F_{NG}\) (MW\(_e\)) | 71.3 | 77.3 | 63.4 | 58.4 |
| \(Q_{EXH}\) (MW\(_t\)) | 57.5 | 54.1 | 43.2 | 39.8 |
| \(Q_{EXH}/F_{W}\) (-) | 1.04 | 0.98 | 0.79 | 0.72 |

Table 4
Key thermodynamic variables and Performance results of (in bold) WTE-GTs integrated systems.

| WTE stand-alone | GT0 GE 5251M | GT1 RB 211 | GT2 LM2500 PJ | GT3 LM2500 PH |
|------------------|--------------|--------------|--------------|--------------|
|                  | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case B | Case A | Case

## Page 9

in this case, a reference constant conversion efficiency, equal to 41%, of a reference 1PL Combined Cycle [34,35] has been taken into account. Finally, the Multi Fuel Synergy Index (vii) can be used to measure the actual WTE-GT marginal performance in comparison with the separated reference WTE and GT power plants.

According to the carried out investigation, the following performance results can be highlighted:

- Steam mass flow rate increases significantly in all the layout configurations and GT units cases, ranging from 34% up to 50% of the original WTE stand-alone value (18.9 kg/s).
- For fixed steam cycle \(p-T\) set (\(p_{ST} = 80\) bar, \(T_{ST} = 480^\circ C\)), the points of max steam mass flow rate leads to max values of ST power increase vs. WTE stand-alone. The values of extracted steam mass flows are also reported in Table 4 along with the calculated values of regeneration ratio.
- In order to additionally improve the WTE-GT integrated plant design, as the GT2 and GT3 approach temperature difference is significantly higher than typical values, a further optimization has been carried out for Case B, increasing the steam superheating temperature at SH outlet (taking into account a minimum allowed approach equal to 20°C). In these steam cycle enhanced conditions (Case B-opt), the steam mass flow rate slightly decreases, but all the other performance indicators increase, demonstrating the possibility to optimize the thermodynamic design of the steam cycle for GTs with high value of \(T_{O,GT}\). On the contrary, for both GTO and GT1, \(T_{O,GT}\) does not allow a further increase of steam superheated temperature: indeed approach temperature difference is already close to minimum typical values (it is equal to 26°C and 22°C for GTO and GT1 respectively).
- Nevertheless, all the investigated WTE-GT integrated configurations provide a gain in power output in comparison with the separate stand-alone WTE and GT systems. The ST power increase vs. WTE stand-alone ranges between 9 and 12 MW, with a gain of 60-80%. The achieved \(P_{WTE+GT}\) values are 45-54 MW, i.e. about 3 times more than the reference WTE.
- The obtained values of First Law Efficiency are in the range 35-43%, depending on the case, with a maximum for GT2 Case B-opt. In all WTE-GT cases, the First Law Efficiency is higher than the conversion efficiency of both the stand-alone reference WTE and the used GT unit. This is due to the synergic effect derived by integration. It follows that, for all configurations, positive values of MF Synergy Index are obtained.
- The Natural Gas Synergy Index is relevant (reaching values up to about 0.55 in the best case), showing that if the benefit of integration is attributed to NG, the resulting performance index is higher than the efficiency of GT units and of reference 1PL CC (with assumed mean efficiency equal to 41% [34,35]).
- Also the calculated Waste Synergy Index values are positive and Case B layout provides higher values for GT2 and GT3. The values of this index are higher than the WTE reference efficiency, if the Case B with GT2 is considered.
- The highest HRSG effectiveness values (and lowest HRSG outlet temperature) are achieved in Case A, with most of the examined GT units. On the other side, Case B provides the minimum WTE exhaust temperature values, allowing to exploit better the MSW energy content.
- Finally, as a minor result, the decrease in GTs power output in the integrated configurations, compared to nominal value reported in Table 3 is due to the presence of the HRSG additional pressure losses, causing an increase in GT backpressure and output power.

- The application of the "R1 formula", as defined in [1], in the case of integrated WTE-GT configurations, appears questionable. The difficult task in defining a performance index for a multi-fuel energy systems lies in quantifying the contribution of each input fuel to the total output energy and, up to now, the problem is still open. For the sake of completeness, results for a "modified" R1 formula have been included in Table 4, for each integrated configuration, assuming: (i) a plant capacity factor equal to 0.9 (7800 h/year operating at full load), (ii) as the annual energy produced, only the ST electrical output from WTE section and (ii) as WTE annual "imported" energy, the electric equivalent of GT discharged energy recovered in the HRSG section. It should be noted that, with this adapted definition, the R1 value increases in comparison with the reference case and it will allow all the WTE-GT integrated configurations to be classified as recovery facilities. This result suggests that the benefit of GT integration could be useful also in cases of existing, old and low performance WTE plants not satisfying R1 threshold in stand-alone configuration.

- A final global comparison of all the analyzed cases shows that the best performing configuration in terms of almost all the indexes is WTE-GT2 Case B (and in particular the B-opt optimized steam cycle settings), confirming that a guideline for the WTE-GT design optimization is to select the GT unit providing the min \(Q_{EXH}\), but at the same time, allowing to achieve the max \(m_s\) (Fig. 9).

The case of an existing WTE repowered with GT will call for additional and specific evaluations; nevertheless some general considerations can be made:

- In order to accommodate the steam mass flow rate and steam cycle parameters (temperature and pressure) increase due to GT integration, a replacement of the original ST, condenser and generator is necessary.
- In order to avoid original steam cycle components replacement, only an increase up to 10% of the nominal electric power can be supported by the system working continuously in normal operating condition. One major design challenge, when repowering an existing plant, is to match the steam production capability of the topper cycle and HRSG with the steam needs of the existing steam turbine. Thus, the GT optimal size, in case of a limited ST power output increase, is expected to be significantly reduced compared to the selected commercial units of Table 3.
- As a general remark, repowering an existing WTE plant, GT optimal size must be chosen strictly connected to the bottomer cycle size, in order to achieve optimum plants match condition.

Despite the increased costs in comparison with the reference WTE, due to ST enlargement, GT installation and operational costs, economic benefits occur both for the additional energy production incomes and for the removed corrosion problems in the WTE convective SH section. These economic aspects have not been quantified in this study, but according to field data coming from the only existing WTE-GT plant in Europe [28-30] the planned maintenance intervals for corrosion problems can be reduced to a third in comparison with stand-alone WTE.

Finally, the resulting cost of electricity generated by the integrated plant is mainly linked to the method used to allocate the power output to each input fuel [32]. The First Law Efficiency can be used, to allocate to waste and NG the generated power output in proportional way. For example, in GT2 case B-opt,

## Page 10

P_{NG} = [P_{WTE+GT}/(F_{NG} + F_{W})]F_{NG} = 27.1 MW and P_{W} = [P_{WTE+GT}/(F_{NG} + F_{W})]F_{W} = 25.1 MW. Thus, a fraction of the steam turbine power output increase is allocated to NG contribution according to this method. The result of electricity allocation affects, as a consequence, the cost of electricity.

5. Conclusions

A detailed numerical analysis of the achievable performance by means of a WTE power plant integrated with different existing GT units have been presented. The resulting performance enhancement in comparison with a reference stand-alone WTE have been quantified, considering two different layout configurations of the pant, both with 1PL arrangement of the HRSG.

Combining WTE with GTs in a hybrid combined cycle provides an increase in steam turbine power output up to 80%. This is a significant increase compared to typical mid stand-alone WTE power plants. The steam cycle mass flow rate generation is increased up to 50%.

By the way, numerical results of WTE repowering shows that, the best GT size to match maximum performance (maximum steam generation, steam turbine power output and minimum exhaust gas temperature) varies, depending on the layout configuration and the specific selected GT unit.

This study shows that by integrating a WTE with a commercial GT, a substantial increase in First Law Efficiency occurs, in comparison with the separated reference WTE and GT. Moreover, a considerable synergic effect is shown by our numerical evaluation for a mid-size conventional WTE.

It must be noted that, due to high exhaust temperature values of commercial GT units, an increase of the steam cycle parameters (i.e., steam superheated temperature and evaporation pressure) in comparison with the \(p-T\) set of the reference WTE, must be pursued in the design of the WTE-GT integrated plant. As a consequence, a significant power output increase can be achieved.

Finally, this study provides useful guidelines and performance benchmark for the optimal design of future advanced WTE power plants integrated with GTs. Instead, the additional issues due to repowering of existing stand-alone WTE plants, should be further investigated.

References

[1] Directive 2008/98/EC of the European Parliament and of the Council of 19 November 2008 on waste. Official Journal of the European Union OJ L 312/3, 22.11.2008.
[2] US EPA. Municipal solid waste generation, recycling, and disposal in the United States: facts and figures for 2010, December 2011.
[3] <http://www.epa.gov/epawaste/nonhaz/municipal/msw99.htm>.
[4] 3R Knowledge Hub. <www.3rkh.net>.
[5] ENEA-Federambiente. Report on energy recovery from municipal solid waste in Italy, 3rd ed., March 2012 [in Italian].
[6] Bianchi M, Branchini L, Melino F, Peretto A. Cycle upgrade for waste-to-energy power plants. ASME-ATI-UIT 2010 Conference on Thermal and Environmental Issues in Energy Systems 16–19 May, 2010, Sorrento, Italy.
[7] Bianchi M, Branchini L. Advanced Waste-To-Energy Power Plant: Integration With Gas Turbine. In: International conference on applied energy ICAE2012, July 5–8, 2012, Suzhou, China Paper ID: ICAE2012-A10330.
[8] CEWEP Energy Report II (status 2004–2007): results of specific data for Energy R1 Plant Efficiency factor and Net Calorific Value of 231 European Waste to Energy plants; D.O. Reimann.
[9] Martin GmbH. Waste-to-Energy Plant KHKW Zürich-Hagenholz, Swizerland. <http://www.martingmbh.de>.
[10] Thermoflow inc., v. 22, 2012.
[11] Petrov MP, Martin AR, Hunyadi L. Hybrid dual-fuel combined cycles: general performance analysis. In: ASME international joint power generation conference, Phoenix AZ, USA, June 2002.
[12] Yazawa K, Rui Koh Y, Shakouri A. Optimization of thermoelectric topping combined steam turbine cycles for energy economy. Appl Energy 2013;109(September):1–9. <http://dx.doi.org/10.1016/j.apenergy.2013.03.050>.
[13] Clemente S, Micheli D, Reini M, Taccani R. Bottoming organic Rankine cycle for a small scale gas turbine: a comparison of different solutions. Appl Energy 2013;106:355–64. <http://dx.doi.org/10.1016/j.apenergy.2013.02.004>.
[14] Branchini L, Perez-Blanco H. Handling wind variability using gas turbines. Proc ASME Turbo Expo 2012;6:727–34. <http://dx.doi.org/10.1115/GT2012-68045>.
[15] Chen Q, Rao A, Samuelsen S. H2 coproduction in IGCC with CCS via coal and biomass mixture using advanced technologies. Appl Energy 2014;118:258–70. <http://dx.doi.org/10.1016/j.apenergy.2013.12.051>.
[16] Branchini L. Advanced waste-to-energy cycles. University of Bologna, PhD thesis; 2012.
[17] Eber SM, Kettler DJ, Worsley CR, Fedele G. Gas Fired superheaters in a resource recovery installation. In: Proceedings of the American power conference, vol. 51, Chicago, IL, April 1989. pp. 858–864.
[18] Lowry WL, Martin CA. Economics of combined cycle waste-to-energy. In: Proceedings of the international joint power generation conference, Boston MA, USA, October 1990. pp. 31–37.
[19] Wiekemeijer IT. Improvements in incinerators by means of gas turbine based cogen systems. ASME Paper 90-GT-180, Presented at the International Aeroengine Congress and Exposition, Brussels, Belgium, June 1990.
[20] Terasawa H, Ogura M. System to rationalize energy utilisation at waste incineration plants. In: Proceedings of JSME – ASME international conference on power engineering, vol. 2, Tokyo, September 1993. pp. 591–594.
[21] Ito K, Yokoyama R, Shimoda M. Optimal planning of a super waste incineration cogeneration plant. ASME Paper 96-GT-384, Proceedings of the International Gas Turbine and Aeroengine Congress and Exposition, Birmingham, UK, June 1996.
[22] Sue M. Performance characteristics of waste-to-energy system utilising steam-injected gas turbine. Trans Jpn Soc Mech Eng, Part B 1996;62(597):2013–20.
[23] Otoma S, Mori Y, Terazono A, Aso T, Sameshima R. Estimation of energy recovery and reduction of \(CO_2\) emissions in municipal solid waste power generation. Resources Conserv Recycl 1997;20(2):95–117.
[24] Holmgren R. Hybridkraftverk för avfallsledning, M.Sc. Thesis, report Nr.1998:228 CIV, ISSN: 1402-1617, ISRN: LTU-EX-98/228-SE, Division of Energy Technology, Luleå University of Technology, Luleå, Sweden, August 1998.
[25] Korobitsyn MA, Jellema P, Hirs GG. Possibilities for Gas turbine and waste incinerator integration. Energy 1999;24(9):783–93.
[26] Udomsri S, Martin AR, Fransson TH. Economic assessment and energy model scenarios of municipal solid waste incineration and gas turbine hybrid dual-fueled cycles in Thailand. Waste Manage 2010;30:1414–22.
[27] Petrov MP, Hunyadi L. Municipal solid waste boiler and gas turbine hybrid combined cycles performance analysis. In: 1st international conference on sustainable energy technologies 12–14 June 2002, Porto, Portugal paper n. EES6.
[28] CNIM and SENER. Bizkaia waste to energy plant project, summary report, 2005. Contract No BM 80/96 ES-PO.
[29] SENER Ingeniería y Sistemas, S.A. High efficiency technologies applied for waste to energy (WTE).
[30] AZN and EPZ. Combination of a waste incineration plant and a combined cycle power plant. Project No BM/349/93/NL.
[31] Japanese National Team. First Japanese waste incinerator and combined cycle power plant repowered with a gas turbine. Cadet Energy Efficiency, Waste and Biogas, Newsletter No 2; 1997.
[32] Bianchi M, Branchini L, De Pascale A. Performance indexes and output allocation for multi-fuel energy systems. Energy Proc 2014;45:32–41. <http://dx.doi.org/10.1016/j.egypro.2014.01.005>.
[33] Bianchi M, Branchini L, De Pascale A, Falchetti M, Fiore P. Advanced waste-to-energy steam cycles. Energy Proc 2014;45:1205–14

