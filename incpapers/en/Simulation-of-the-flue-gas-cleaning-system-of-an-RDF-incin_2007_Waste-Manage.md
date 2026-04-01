## Page 1

Simulation of the flue gas cleaning system of an RDF incineration power plant

E. Jannelli, M. Minutillo *

Department of Industrial Engineering, University of Cassino, Via G. Di Biasio, 43, 03043 Cassino (FR), Italy

Accepted 21 March 2006
Available online 5 June 2006

Abstract

Because of the stringent pollutant emission standards introduced with the European Union guidelines for waste incineration, it is very important to optimize the flue gas cleaning systems which are able to result in a low environmental impact according to the emission limits.

In this paper a thermochemical model has been proposed for the simulation of the flue gas cleaning system of an RDF incineration plant. The model simulates the operation of the flue-gas treatment section and the combustion section by using a simplified approach. The combustion includes the grate incinerator and the post-combustion chamber, while the cleaning section includes the \(NO_x\) reduction process (urea injection) and the scrubbing of \(SO_2\) and \(HCl\) (\(Ca(OH)_2\) as sorbent).

The modelling has been conducted by means of ASPEN PLUS code. The simulation results have been validated with the operating data. The model proposed by the authors can be a useful tool in both evaluating the efficiency of the gas cleaning system by verifying the environmental pollution of an incinerator power plant in nominal operating conditions and in forecasting the efficiency of the cleaning system in off-design operating conditions.

© 2006 Elsevier Ltd. All rights reserved.

1. Introduction

Power generation from municipal solid wastes (MSW) is an attractive technology in the areas of renewable energy utilization. MSW can be converted into energy both by the direct burning of MSW to produce electricity and by indirect burning by converting MSW into refuse derived fuel (RDF). RDF, prepared by drying and reducing the size of the waste and separating metals, glass, and other quantities of inorganic materials, can be combusted in an appropriate incineration plant. The main purpose of this paper is to study the flue gas cleaning systems used to reduce the environmental impact caused by waste incineration; in fact, incineration represents a complex chemical process in which many harmful products are generated (\(SO_x\), \(NO_x\), \(HCl\), \(CO\), \(HF\), dioxin, furans, Hg, etc.). For this reason, the choice and the efficiency of the flue gas cleaning systems plays a very important role in the design and operation of an incinerator plant.

New European regulations have been issued regarding the production, recycling and disposal of packaging materials and waste in order to promote and encourage the production of electrical energy from renewable sources.

The Italian Legislative Decree, concerning the implementation of the European Directive 96/92/EC (European Directive 96/92/EC of Parliament, 1996), defines that “renewable energy sources are the sun, wind, hydraulic sources, geothermal sources, tides, wave motion and the transformation into electric energy of energy crops or of organic and inorganic wastes. In order to encourage the use of renewable energy, energy saving, the reduction of carbon dioxide emissions and the utilization of national energy resources, since 2001 importers and those in charge of power plants which in any year import or generate energy from non-renewable sources, are required to provide the network in the following year with a share gener-

## Page 2

ated from a renewable source plant coming into operation or repowered, compared to the additional output only, at a date following the coming into effect of this present decree."

The energy recovery plant from the incineration of municipal solid waste can be considered a renewable energy plant.

2. Plant description

The RDF power plant examined in this paper consists of various sections:

- RDF combustion section: it consists of a moving grate incinerator and an additional burner system to maintain the required minimum temperature (950 °C) in the post-combustion chamber;
- heat recovery section: the steam generator has three vertical radiant passes and a horizontal convection pass with surfaces of the evaporators, superheaters and economizers;
- flue-gas treatment section: it consists of a SNCR system, a spray absorber system and a baghouse filter;
- power generation section: it consists of a condensing turbine unit, coupled directly with the generator.

The main design parameters and performance of the plant are listed in Table 1. The plant was built by Lurgi Energie und Umwelt GmbH (Solmaz and Junghahn, 1992); therefore the sewage and waste treatment technology and the flue gas cleaning systems are owned by Lurgi Engineering.

The combustion system is a counter-reciprocating grate. The air supply is divided into two streams: the primary air is used for stoichiometric combustion and forced draught compartments of the grate system and the secondary air, which is mixed with the combustion off-gases to improve the burnout of the combustible material and to assure the excess of air (minimum percentage of \(O_2\) in the exhaust gases), according to the limits imposed by regulation. The secondary air is injected into the post-combustion chamber where some pollutants are reduced (Piao et al., 2000).

Furthermore, dioxins/furans are generated during the combustion. These pollutants must be controlled in order to reduce the environmental impact. Generally, activated carbon is used to reduce heavy metals and dioxin/furan concentrations according to stringent European discharge standards.

The removal of \(NO_x\) from the flue gas can be performed using two processes: selective catalytic reduction (SCR) and selective non-catalytic reduction (SNCR). In the SNCR process, \(NO_x\) in the flue gas is reduced to \(N_2\) by reaction with urea (CO(NH\(_2\))\(_2\)) in water solution at high temperatures (900–1000 °C). The increase of the temperature, in fact, results in the occurring of the reaction without using a catalyst. The efficiency of the SNCR process depends upon several factors, including temperature, \(NO_x\) level, reagent–flue gas mixing, etc. Generally, \(NO_x\) reduction efficiencies of 30–70% have been reported, but efficiencies as high as 80% can be obtained (Radojevic, 1998).

The capture of acid gas can be carried out by absorption methods using two main alkaline sorbents, namely lime Ca(OH)\(_2\) (more rarely CaO) and sodium bicarbonate NaHCO\(_3\), resulting in flue gas cleaning residues composed of Ca-based salts and Na-based salts, respectively (Bodénan and Deniard, 2003).

Lime processing can be carried out during liquid–gas interactions (wet process), solid–gas interactions (dry process), or both successively (semi-dry process) (Bodénan and Deniard, 2003). In this plant, the removal of the \(NO_x\) and acid gases is obtained by SNCR and the semi-dry absorption process, respectively. The SNCR system is located in the post-combustion chamber.

The flue gas, after leaving the post-combustion chamber for the \(NO_x\) reduction, is conveyed into the heat recovery section of the plant for the steam generation (superheated steam). From the steam generator the flue gas passes through the acid gas capturing system (semi-dry process with Ca(OH)\(_2\) as sorbent). The separation of the solid products takes place by means of the baghouse filter. After these cleaning processes, the flue gas is induced to the exhaust stack.

Additional captures of dioxins and mercury can be achieved by the addition of powder activated carbon.

3. The thermochemical model

In this paper a thermochemical model has been proposed for the simulation of the flue gas cleaning systems of an RDF power plant. The flowsheet used to model the flue gas cleaning systems is shown in Fig. 1. The flowsheet of the plant, modelled by means of Aspen Plus code (Aspen Plus 12.1 User Guide, 2000), is based on blocks corresponding to unit operations, as well as chemical reactors. By interconnecting the blocks using material and energy streams, a complete process flowsheet can be realized.

## Page 3

The code is able to evaluate many different chemical processes (Minutillo and Jannelli, 2005) and estimate energy and mass balances. The model consists of various sections:

- the RDF combustion section, including both the incineration grate and the post-combustion chamber;
- the flue-gas treatment section, including the SNCR reactor (located in the post-combustion zone), steam generator, spray absorber and baghouse filter.

A brief description of the main blocks is listed in Table 2.

3.1. RDF combustion

Since RDF combustion is quite complex, only the major steps of RDF combustion are estimated by the model by considering some simplified hypotheses (Desroches-Ducarne et al., 1998; Soutudeh-Gharebaagh et al., 1998). RDF combustion (or coal combustion) can be studied assuming that the reaction mechanism occurs in different steps, such as devolatilization, volatile combustion and fixed carbon combustion (Yang et al., 2002).

The model assumes that the first steps of the main combustion mechanism (devolatilization, volatile combustion) occur in a single reactor (REACTOR1) according to a simplified numerical approach (Cimini et al., 2005), while a specific stoichiometric reactor (B4) has been used to simulate the subsequent step of the combustion mechanism concerning the fixed carbon oxidation.

The REACTOR1 models chemical equilibrium by minimizing Gibbs free energy (Aspen Plus 12.1 User Guide, 2000). The assumption of chemical equilibrium is generally adequate for most species at high temperatures produced during combustion (Adams Bradley et al., 2000). In this way, the stoichiometric reaction does not have to be defined and the possible products are identified (Aspen Plus 12.1 User Guide, 2000).

The Gibbs free energy of RDF cannot be directly calculated using Aspen Plus code because RDF is a non-conventional fuel. Before feeding the RDF to the Gibbs reactor, the RDF must be decomposed into its constituent elements. This is done in the RYield reactor (DECOMP) where the yield distribution is specified according to the ultimate analysis of the fuel (Table 3).

The heat of the reaction, associated with the decomposition of RDF, must be considered in the RDF combustion. A heat stream (HEAT) is used to carry the reaction from the DECOMP reactor to the Gibbs reactor (REACTOR1). In the Gibbs reactor the constituent elements of RDF (RDF1) and the primary air (AIR1) are converted into exhaust gas.

As stated above, the model includes a specific stoichiometric reactor (B4) to simulate the subsequent step of the combustion mechanism concerning the fixed carbon oxidation. In this reactor the fixed carbon oxidation produces a mixture of CO and \( \text{CO}_2 \) according to stoichiometric reactions and a carbon conversion factor. The unburnt carbon remains in the flue gas.

## Page 4

Table 2  
Aspen Plus main blocks description

| Phenomena | Block | Name |
|-----------|-------|------|
| RDF combustion | RYIELD | DECOMP |
|           | RGIBBS | REACTOR1 |
|           | RSTOIC | B4 |
|           | HEATX | B1 |
|           | RCSTR | REACTOR2 |
|           | RSTOIC | SNCR |
| Ash separation | FSPLIT | SEPAR1 |
| Heat recovery – steam generation | HEATX | B3 |
| Acid gas recapturing | RSTOIC | ABSORBER |
| Solid separation | FABFI | FILTER |

In order to limit thermal stress on the grate, a cooling system is used. For this reason the reactor (B4) is also used to simulate the cooling of the grate by means of an out heat stream (HEATOUT). The thermal energy from the incineration grate is recovered by using a heat exchanger (B1) in order to produce hot water at 90°C (this temperature is the maximum value imposed by the manufacturer operating specifications).

Therefore, as shown in Fig. 1, the global combustion mechanism on the incinerator grate is modelled by using three reactors (DECOMP, REACTOR1, B4). The combustion section of the model is able to estimate the exhaust gas composition: NO\(_x\) (combination of the thermal generation process and fuel nitrogen oxidation), CO, SO\(_2\), etc. (Table 5, stream 2).

3.2. Post-combustion

In the post-combustion section, the secondary air is injected in order to improve the burnout of the combustible material and to assure the excess of air (minimum percentage of O\(_2\) in the exhaust gases), according to the limits imposed by regulation. In this section, the removal of NO\(_x\) from the flue gas is also performed. The NO\(_x\) removal is performed by using a SNCR system.

The post-combustion chamber has been modelled using a CSTR reactor (REACTOR2) and a stoichiometric reactor (SNCR), as shown in Fig. 1.

3.2.1. CO oxidation

In this study, the CO oxidation kinetic parameters proposed by Adams Bradley et al. (2000) have been adopted. The exhaust gas (Table 5, stream 2) from the grate is mixed with secondary air (AIR2) in the post-combustion chamber (REACTOR2) where the CO oxidation occurs:

\[
\text{CO} + \frac{1}{2} \text{O}_2 \rightarrow \text{CO}_2
\]

The rate of CO oxidation based on the global mechanism is:

\[
\frac{d[\text{CO}]}{dt} = A[\text{CO}]^a[\text{H}_2\text{O}]^b[\text{O}_2]^c \exp \left( -\frac{E_a}{RT} \right)
\]

where [CO], [H\(_2\)O] and [O\(_2\)] are the CO, H\(_2\)O and O\(_2\) mole fractions, respectively. These molar fraction values have been estimated previously (Table 5, stream 2). In Eq. 1, A is the pre-exponential factor; \(E_a\) is the activation energy; R is the universal gas constant; T is the gas temperature and a, b and c are constants, respectively. As shown in Eq. 1, CO oxidation literature on the subject gives several kinetic laws in which H\(_2\)O concentration is present.

The assumed rate of CO oxidation depends on the local gas temperature; the kinetic parameters have been chosen as shown in Table 4. The unburnt components (S, C, ash) are separated by a filter (SEPAR1).

3.2.2. NO\(_x\) removal

The NO formation/reduction mechanism has been assumed to occur (Soutudeh-Gharebaagh et al., 1998) in: (i) REACTOR1 (thermal generation process); (ii) B4 (fuel

## Page 5

Table 4
CO oxidation kinetics parameters (Adams Bradley et al., 2000)

| Parameter | \( T < 1150 \, \text{K} \) | \( T > 1150 \, \text{K} \) |
|-----------|----------------------|----------------------|
| \( A \)    | \( 2.61E + 12 \)    | \( 6.25E + 6 \)      |
| \( E_a \) (cal/mol) | \( 45,566 \) | \( 15,968 \) |
| \( a \)    | \( 1.0 \)           | \( 1.0 \)           |
| \( b \)    | \( 0.5 \)           | \( 0.5 \)           |
| \( c \)    | \( 0.25 \)          | \( 0.25 \)          |

nitrogen oxidation); and (iii) REACTOR2 (where a lower temperature modifies the equilibrium of the reaction).

The \( \text{NO}_x \) is thermally unstable at high temperatures (above \( 1300 \, ^\circ \text{C} \)); therefore, when the secondary air is injected into the post-combustion chamber, due to a decrease in temperature, the equilibrium reaction is moved to \( \text{N}_2 \) and \( \text{O}_2 \), thus reducing the \( \text{NO}_x \) concentration.

The NO formation/reduction mechanism is quite complicated and a detailed analysis can be performed by using the Zeldovich expression for the NO production rate (kinetic modelling) and by using CFD codes. In fact, this mechanism depends on many parameters, such as temperature, local air/fuel mixing and furnace geometry, thus 3D simulation must be considered. However, in this study a 0-dimensional code has been used according to the technical literature (Soutudeh-Gharebaagh et al., 1998).

The \( \text{NO}_x \) removal is calculated using a stoichiometric reactor (SNCR) in which the following reaction occurs:

\[
\text{CO}(\text{NH}_2)_2 + 2\text{NO} + 0.5\text{O}_2 \rightarrow \text{CO}_2 + 2\text{N}_2 + 2\text{H}_2\text{O}
\]

The percentage of urea in water solution is fixed at 9.3% (to avoid \( \text{NH}_3 \) slip that occurs if the percentage of urea in water solution is too high). This percentage depends on the concentration of \( \text{NO}_x \) in the exhaust gas (GAS2) and has been fixed considering the value indicated by the manufacturer. If the combustion conditions are different (RDF quality), this percentage is modified in order to obtain a better \( \text{NO}_x \) reduction efficiency (the model can assist the plant management during its operation but, obviously, the feedback of the experimental data is always necessary).

3.3. Acid gas capture and baghouse filter

The spray absorber process offers an efficient HCl and \( \text{SO}_2 \) removal by absorption of these species into a finely atomized aqueous mist of \( \text{Ca(OH)}_2 \).

A stoichiometric reactor (ABSORBER) is used to model the absorption of \( \text{SO}_x \) and HCl. The formation of \( \text{SO}_2 \) to \( \text{SO}_3 \) is assumed to be instantaneous. The maximum concentration of \( \text{SO}_3 \) is governed by thermodynamic and kinetic considerations. Equilibrium conditions predict a certain conversion of \( \text{SO}_2 \) to \( \text{SO}_3 \) (Bodénan and Deniard, 2003). The acid gas capturing reactions are described as follows:

\[
\text{SO}_2 + \text{Ca(OH)}_2 \rightarrow \text{CaSO}_3 + \text{H}_2\text{O}
\]

\[
\text{SO}_2 + 0.5\text{O}_2 + \text{Ca(OH)}_2 \rightarrow \text{CaSO}_4 + \text{H}_2\text{O}
\]

\[
2\text{HCl} + \text{Ca(OH)}_2 \rightarrow \text{CaCl}_2 + \text{H}_2\text{O}
\]

The \( \text{SO}_2 \) and HCl within the flue gas react with \( \text{Ca(OH)}_2 \) to form calcium sulphite, calcium sulphate and calcium chloride. After leaving the reactor, the mixture of flue gas and solid products enters into a fabric filter where the separation takes place by filtration. A standard particle size distribution has been assigned to simulate the gas-solid separation process in the filter (Aspen Plus 12.1 User Guide, 2000).

4. Results and discussion

The thermochemical model has been used to evaluate the RDF combustion process and the flue gas cleaning processes in design operating conditions by using a simplified approach. Table 3 depicts the ultimate and proximate analysis of RDF used as input data. Details of the mass balance, chemical composition and temperatures of the main streams (Fig. 1) are listed in Table 5.

The values of chemical composition and temperature estimated by the model have been compared with the available design data (Tables 6–8) and experimental data (Table 9). In Table 6, the composition and temperature of the stream EXHAUST1 (exit of SNCR reactor) are shown. In Tables 7 and 8, the compositions and temperatures of the stream EXHAUST2 (exit of absorber reactor) and of the stream SOLIDS (exit of baghouse filter) are shown, respectively.

4.1. Emission levels

The pollutant sources that must be controlled in order to reduce the environmental impact are CO, \( \text{NO}_x \), \( \text{SO}_x \) and HCl. Dioxins/furans are also generated during the combustion of RDF, but in this preliminary analysis these pollutants are not considered.

In the post-combustion chamber the CO removal process occurs and the removal efficiency is higher than 90%. The \( \text{SO}_2 \) removal efficiency is 86%. The reactions of HCl with \( \text{Ca(OH)}_2 \) are similar to the \( \text{SO}_2 \) removal reaction but much faster. For this reason, only a small excess of \( \text{Ca(OH)}_2 \) is needed to convert HCl into \( \text{CaCl}_2 \) (Kaiser et al., 2000). The HCl removal efficiency is 99%.

According to the technical literature, the \( \text{NO}_x \) removal efficiency is 87% (Radojevic, 1998). The values of \( \text{NO}_x \) emissions have been calculated considering the design percentage of urea injection (9.3%). It is possible to improve the efficiency of the \( \text{NO}_x \) removal process by varying the percentage of urea in water solution, as shown in Fig. 2. But this percentage cannot be higher than 14% because of the \( \text{NH}_3 \) slip phenomena (urea in the exhaust gas).

In Table 9, the pollutant concentrations in the exhaust gas are compared both to the experimental data and to the emission limits established by European regulations. These values are the main pollutants produced during the plant operation. Other pollutants, such as dioxins or heavy metals, whose concentrations are very low, have not been considered in this study.

## Page 6

Table 5
Stream composition and temperature estimated by the model

| Mass flow (kg/s) | CDR | AIR1 | 2 | AIR2 | GAS2 | UREA + H₂O | EXHAUST1 | HYDROXID | EXHAUST2 |
|------------------|-----|------|----|------|------|---------------|-----------|----------|-----------|
| Substream: MIXED |     |      |    |      |      |               |           |          |           |
| H₂O             | -   | 0.13 | 1.904 | 0.08 | 1.99 | 0.19 | 2.239 | 1.47 | 3.724 |
| N₂              | -   | 15.27| 15.28| 10.18| 25.47| - | 25.47 | - | 25.47 |
| O₂              | -   | 4.68 | 7.8E-01| 3.12| 3.91| - | 3.913 | - | 3.913 |
| NO              | -   | -    | 4.7E-02| - | 2.3E-02| - | 3.1E-03| - | 3.1E-03 |
| SO₂             | -   | -    | 8.9E-03| - | 8.9E-03| - | 8.9E-03| - | 1.2E-03 |
| Cl₂             | -   | -    | 8.8E-03| - | 8.8E-03| - | - | - | 0 |
| HCl             | -   | -    | 2.3E-02| - | 2.3E-02| - | 2.3E-02| - | 2.3E-04 |
| CO              | -   | -    | 7.5E-03| - | 3.8E-04| - | 3.9E-05| - | 3.9E-05 |
| CO₂             | -   | 1.0E-02| 5.092| 6.8E-03| 5.11| - | 5.11 | - | 5.11 |
| UREA            | -   | -    | -    | - | 0.019| - | - | - | 0.428 |
| AR              | -   | 0.256| 0.256| 0.171| 0.427| - | 0.428| - | 0.428 |
| Ca(OH)₂        | -   | -    | -    | - | -    | - | - | 0.074| 0.042 |
| Substream: CIPSD |     |      |    |      |      |               |           |          |           |
| S               | -   | -    | 1.7E-02| - | 1.7E-02| - | - | - | - |
| C               | -   | -    | 8.4E-03| - | 8.4E-03| - | - | - | - |
| CaSO₃           | -   | -    | -    | - | 0    | - | - | - | 9.8E-03 |
| CaSO₄           | -   | -    | -    | - | 0    | - | - | - | 5.2E-03 |
| CaCl₂           | -   | -    | -    | - | 0    | - | - | - | 3.5E-02 |
| Substream: NCPSD |     |      |    |      |      |               |           |          |           |
| RDF             | 3.48| -    | -    | - | -    | - | - | - | - |
| ASH             | -   | -    | 0.384| - | 0.384| - | - | - | - |
| Temperature (°C) | 20 | 20 | 1595 | 20 | 1132 | 20 | 1121 | 20 | 146 |

Substream: MIXED: conventional components.
Substream CIPSD: conventional solids.
Substream NCPSD: non-conventional solids.
Aspen Plus 12.1 User Guide (2000).

Table 6
Comparison between numerical results and the design data

| LHV: | 15 MJ/kg |
|------|----------|
| Stream EXHAUST1 | Numerical result | Design data (Lurgi Energie) |
| Mass flow | kg/h | kg/h |
| H₂O | 8061 | 8054 |
| N₂ | 91,877 | 91,881 |
| O₂ | 14,088 | 14,126 |
| SO₂ | 32 | 30 |
| HCl | 84 | 81 |
| CO₂ | 18,447 | 18,406 |
| Ar | 1539 | 1536 |
| Temperature (°C) | 1121 | 1145 |

Table 7
Comparison between numerical results and the design data

| LHV: | 15 MJ/kg |
|------|----------|
| Stream EXHAUST2 | Numerical result | Design data (Lurgi Energie) |
| Mass flow | kg/h | kg/h |
| H₂O | 13,405 | 13,348 |
| N₂ | 91,877 | 91,881 |
| O₂ | 14,086 | 14,126 |
| SO₂ | 4.35 | 4.83 |
| HCl | 0.84 | 0.97 |
| CO₂ | 18,447 | 18,406 |
| Ar | 1539 | 1536 |
| Temperature (°C) | 146 | 140 |

Table 8
Comparison between numerical results and the design data

| LHV: | 15 MJ/kg |
|------|----------|
| Stream SOLID | Numerical result | Design data (Lurgi Energie) |
| Mass flow | kg/h | kg/h |
| Ca(OH)₂ | 151 | 148 |
| CaSO₃ | 35 | 39 |
| CaSO₄ | 19 | 19 |
| CaCl₂ | 126 | 123 |

Table 9
Pollutant concentrations in the exhaust gas

| LHV: | 15 MJ/ (mg/Nm³)(dry) | Experimental data¹ | Numerical result | European regulation (limit measured at 11% O₂) (mg/Nm³) |
|------|-----------------------|---------------------|------------------|-----------------------------------------------|
| Emission concentration | Minimum | Maximum | Mean | (mg/Nm³) | (dry) | (dry) |
| NOx | 96 | 128 | 118 | 116 | 200 |
| CO | 1.2 | 9 | 4 | 1.5 | 50 |
| SOx | 30 | 44 | 38 | 46 | 50 |
| HCl | 4 | 12 | 6 | 8.8 | 10 |

¹ During 2 months.

The pollutant emissions concentrations emphasize that an RDF incinerator power plant can observe emissions limits established by European regulations (UE 2000/76, 2001/77).

## Page 7

The pollutant emission values of a plant that was built using Lurgi's technology (Solmaz and Junghahn, 1992) agree with the calculated emission values (NO: 1–50 mg/Nm\(^3\); CO: 1–10 mg/Nm\(^3\); SO\(_x\): 1–50 mg/Nm\(^3\); HCl: 0.5–10 mg/Nm\(^3\); all emission values are related to 11% O\(_2\), dry and standard temperature and pressure).

The efficiencies of the each flue gas cleaning system have been calculated by using the model. These values can be obtained in the nominal operating conditions (design operation mode), but different results can be expected in off-design mode.

5. Conclusion

In this paper a thermochemical model has been proposed for the modelling of the flue gas cleaning system of an RDF incineration power plant. The model can be a useful tool in both evaluating the efficiency of the gas cleaning system by verifying the environmental pollution of an incinerator power plant in nominal operating conditions and in forecasting the efficiency of the cleaning system in off-design operating conditions.

The model has been developed according to the design data (mass flows, RDF composition and plant components) of the plant manufacturer. The simulation results have been validated with the experimental data available.

Three unit operation models have been used to simulate a single piece of equipment: the RDF incineration grate. In this way, it has been possible to simulate both the combustion of a solid fuel and the grate cooling system. RDF combustion has been studied assuming that the reaction mechanism occurs in different steps, such as devolatilization, volatile combustion and fixed carbon combustion. A simplified approach has been used to model the RDF combustion mechanism.

Kinetic and stoichiometric reactors have been used to simulate the gas cleaning systems, by considering the main plant equipment: a post-combustion reactor (secondary air injection), a selective non-catalytic reduction reactor (urea injection) and an acid gas capturing reactor (calcium hydroxide injection). The calculated pollutant emissions are similar to the experimental data.

The model can be considered a useful tool both because it allowed verification of the environmental pollution of an incinerator power plant in nominal operating conditions and because it could allow forcasting of the emissions in off-design operating conditions when the refuse composition or other parameters are variable.

References

Adams Bradley, R., Cremer Marc, A., Wang Dave, H., 2000. Modeling non-equilibrium CO oxidation in combustion systems. In: International Mechanical Engineering Congress & Exposition, Orlando, FL, November 5–10, 2000.

Aspen Plus 12.1, 2000. User Guide, Aspen Technology Inc.

Bodénan, F., Deniard, Ph., 2003. Characterization of the flue gas cleaning residues from European solid waste incinerators: assessment of various Ca-based sorbent processes. Chemosphere (51), 335–347.

Cimini, S., Prisciandaro, M., Barba, D., 2005. Simulation of a waste incineration process with flue-gas cleaning and heat recovery sections using Aspen Plus. Waste Management 25, 171–175.

Desroches-Ducarne, E., Dolignier, J.C., Marty, E., Martin, G., Delfosse, L., 1998. Modelling of gaseous pollutants emissions in circulating fluidized bed combustion of municipal refuse. Fuel 77 (13), 1399–1410.

Directive 96/92/EC of the European Parliament and of the Council of 19 December 1996 concerning common rules for the internal market in electricity.

Italian Legislative Decree No. 79, 16 March 1999 concerning the implementation of Directive 96/92/EC.

Kaiser, S., Spiess-Knafl, K., Aichernig, C., Friedl, A., 2000. Modeling a dry-scabbing flue gas cleaning process. Chemical Engineering and Processing (39), 425–432.

Minutillo, M., Jannelli, E., 2005. Thermochemical modeling and analysis of a compact reforming system for PEM FC application, FUELCELL2005. In: Third International Conference on Fuel Cell Science, Engineering and Technology, MI, USA.

Piao, G., Aono, S., Kondoh, M., Yamaguchi, M., Mori, S., 2000. Combustion test of refuse derived fuel in a fluidized bed. Waste Management 20, 443–447.

Radojevic, M., 1998. Reduction of nitrogen oxides in the flue gas. Environmental Pollution (102), 685–689.

Solmaz, S., Junghahn, L., 1992. Incineration of sludge and waste from the pulp and paper Industry, Environment 93, presentation Stockholm March 18, 1992.

Soutudeh-Gharebaagh, R., Legros, R., Chaouki, J., Paris, J., 1998. Simulation of circulating fluidized bed reactors using ASPEN PLUS. Fuel 77 (4), 327–337.

Yang, Y.B., Goh, Y.R., Zakaria, R., Nasserzadeh, V., Swithenbank, J., 2002. Mathematical modelling of MSW incineration on a travelling bed. Waste Management 22, 369–380.

