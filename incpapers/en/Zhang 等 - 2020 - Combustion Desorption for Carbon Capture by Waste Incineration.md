## Page 1

Combustion Desorption for Carbon Capture by Waste Incineration

Jingfeng Zhang, Chen Zhang, Yunsong Yu, \(^*\) Zaoxiao Zhang, and Geoff Wang

Cite This: Ind. Eng. Chem. Res. 2020, 59, 19657–19667

ACCESS | Metrics & More

ABSTRACT: Amine scrubbing is the benchmark technology for carbon capture. However, amine scrubbing requires elevated-temperature steam to promote \(CO_2\) desorption. In order to solve the problem of high energy consumption, a combustion desorption reaction system (CDRS) was proposed, which integrates an electrochemical process and waste incineration process. A CDRS model was developed. Experimental study and numerical simulations on the CDRS were conducted. The effects of the initial value of concentration, the position of the anode plate, the depth of the solution, and the size of the reactor on CDRS performance were studied. It is found that electron transfer occurs during the reaction and a voltage of 0.35 V is generated. In addition, it is shown that the maximum \(CO_2\) desorption temperature in the system is 88 °C, and its average value is around 63 °C. The energy consumption is determined as 1.4 GJ/t. The CDRS increases the \(CO_2\) desorption rate by 98% at 90 °C compared to the amine scrubbing technology.

1. INTRODUCTION

A large amount of \(CO_2\) emission triggers the greenhouse gas effect, which leads to sea level rise and extreme weather appearance. Thus, it is very urgent to control \(CO_2\) concentration. Carbon capture and storage (CCS) technology is considered as a viable technology to reduce \(CO_2\) emissions.

\(CO_2\) capture technologies include an oxy-combustion approach, precombustion approach, and postcombustion approach. As a typical postcombustion technology, chemical absorption is taken as an effective technology.

During the chemical absorption, amine scrubbing is the benchmark technology for carbon capture. However, the amine scrubbing technology needs high-temperature steam to promote \(CO_2\) desorption and amine regeneration, which leads to high energy consumption.

Electrochemical separation has attracted people's attention because of its low energy consumption. Ward first demonstrated the electrically mediated separations based on membranes impregnated with electrochemically active adsorbents. Soon after, Winnick et al. developed a membrane system using molten salts for the electrical separation of acid gases. The development of these systems was driven by NASA because these systems had the ability to remove \(CO_2\) in the atmosphere effectively and continuously. A continuous electrochemically modulated complexation process was designed to extract heterocyclic nitrogen compounds by Jemaa and his co-workers, which first revealed the potential application of this method in \(CO_2\), \(CO\), and \(H_2S\) transportation. Meanwhile, a \(CO_2\) capture process based on the Cu(I)/Cu(II) complex was proposed, but the occurrence of Cu(I) precipitation caused a rapid drop in current. Stern and Hatton studied the performance of electrochemically mediated amine regeneration and confirmed that the system was stable through several polarization reversals. In addition, \(CO_2\) capture and release were achieved using a quinacridone thin-film electrode. In a word, electrochemical separation is usually carried out at low temperature and atmospheric pressure, and \(CO_2\) desorption temperature is far lower than that of the amine scrubbing technology. However, the low reaction temperature results in low \(CO_2\) desorption rate and poor cycle performance. Thus, there are still some challenges in the application of electrochemical separation in industry.

Because of population growth and rapid urbanization, a large amount of municipal solid waste (MSW) is generated in urban areas. MSW incineration (MSWI) is being developed to tackle the MSW and simultaneously shows the probability to recycle energy. Adopting MSWI as an option for waste management requires the development of powerful technologies to reach the following goals: the volume reduction of MSW, the optimal recovery of heat and materials, and the flue gas generated to meet major emission limits. Currently, there are approximately 1179 MSWI plants around the world with a total capacity of over 700,000 metric tons per day. Early incinerators were divided into continuous feed, batch feed, ram feed, metal conical, and waste heat recovery incinerators. Today, MSWI technology is divided into three categories: moving

Received: May 28, 2020
Revised: October 10, 2020
Accepted: October 12, 2020
Published: October 27, 2020

## Page 2

grate, rotary kiln, and fluidized bed incinerators. The moving grate incinerator adopts a mass-feed method, which requires minimal pretreatment in the form of screening and pit fuzzing. It has been proved that the moving grate incinerator is superior to rotary kiln or fluidized bed incinerators, mainly because it can process large amounts of MSW without prior sorting or shredding. In addition, it has great operational stability to random changes in the waste composition and calorific value. The main disadvantage of the moving grate type is that it requires relatively high investment and maintenance capital expenditure compared to fluidized bed or rotary kiln incinerators. In order to reduce the cost, the energy recovery of waste incineration by the Rankine cycle is developed as a useful method. In the typical Rankine cycle, the energy efficiency is up to 60%. However, there is still room to recover the incineration energy to further reduce the cost.

In order to make full use of the incineration energy to further reduce the cost, a combustion desorption reaction system (CDRS) is developed here based on the thermal–electrochemical codrive system. The novelty is that the CDRS integrates an electrochemical process and waste incineration process, which can reduce \(\text{CO}_2\) desorption temperature below 90 °C and increase the \(\text{CO}_2\) desorption rate compared to traditional thermal amine scrubbing technologies. This shows great potential to reduce the energy consumption and capital costs. In addition, the CDRS can effectively utilize the waste heat of waste incineration, which can further reduce the energy consumption. Therefore, the CDRS has the characteristics of low desorption temperature, fast desorption rate, and low energy consumption. The main objective of this work is to verify the CDRS and study the unknown characteristics of the CDRS. Therefore, a series of experiments on the CDRS were conducted, including the power supply voltage experiment, \(\text{CO}_2\) desorption experiment, and so on. Subsequently, a COMSOL model was developed to determine the performance of the CDRS.

2. CDRS

During MEA absorption of \(\text{CO}_2\), the chemical equilibrium equations are described as follows.

Dissociation of carbon dioxide

\[\text{CO}_2 + \text{H}_2\text{O} \rightleftharpoons \text{HCO}_3^- + \text{H}^+\] (1)

Carbamate reversion to bicarbonate

\[\text{MEACO}\text{O}^- + \text{CO}_2 + 2\text{H}_2\text{O} \rightleftharpoons 2\text{HCO}_3^- + \text{MEAH}^+\] (2)

During the \(\text{CO}_2\) desorption process, the chemical equilibrium equations are determined

\[2\text{HCO}_3^- + \text{MEAH}^+ \rightleftharpoons \text{MEACO}\text{O}^- + \text{CO}_2 + 2\text{H}_2\text{O}\] (3)

\[2\text{HCO}_3^- \rightleftharpoons \text{CO}_2 + \text{H}_2\text{O} + \text{CO}_3^{2-}\] (4)

According to the chemical equilibrium equations, during the \(\text{CO}_2\) absorption process, electrically neutral \(\text{CO}_2\) molecules are converted to electronegative \(\text{HCO}_3^-\), \(\text{CO}_3^{2-}\), and \(\text{MEACO}\text{O}^-\). During the \(\text{CO}_2\) desorption process, electronegative \(\text{HCO}_3^-\), \(\text{CO}_3^{2-}\), and \(\text{MEACO}\text{O}^-\) are converted to neutral \(\text{CO}_2\) molecules. From the microscopic point of view, during the \(\text{CO}_2\) absorption process, there is electron transfer. Similarly, during the \(\text{CO}_2\) desorption process, electron transfer also occurs. Through the literature review, it was confirmed that in the process of \(\text{CO}_2\) capture with MEA, the double-bond character is reduced when the \(\text{N}-\text{C}\) bond is formed. The \(\pi\) conjugation in \(\text{CO}_2\) is suppressed, and the electron tends to be isolated at oxygen atoms. In other words, the electron is shifted from the nitrogen lone pair to the \(\text{CO}_2\) \(\pi^*\) orbital. Therefore, it can be known that even if there is no change in valence, the electron transfer still occurs. Therefore, the CDRS for carbon capture is constructed, which aims to generate voltage and current through the electron transfer in the two processes. Meanwhile, the \(\text{CO}_2\) desorption process is driven by the heat and energy.

Figure 1. Schematic diagram.

Figure 2. Combustion desorption reaction system.

Figure 3. Voltage between electrode plates vs time.

## Page 3

As shown in Figure 2, the CO₂ cylinder supplies CO₂ to the MEA solution and the MEA solution absorbs CO₂ in the absorption chamber. In the experiment, the gas was considered to be simulated flue gas and the influence of other purities in FG will be discussed in the following research. It is anticipated that the CDRS will be more suitable for the purity challenge because it has the electrochemical advantage. The O₂ cylinder supplies oxygen to the combustion chamber to promote the combustion of ethanol, and then, the combustion chamber supplies heat to promote the CO₂ desorption process. The electrode plates used in the experiment are all graphite plates. During the experiment, wires are attached to the graphite plates and then connected to a voltmeter to measure the voltage generated by the reactor system. The temperature of the solution is also measured using thermocouples.

In the experiment, 30 wt% MEA lean solution of 200 g is prepared. A total of 200 g of ethanol is filled in the combustion chamber.

The MEA lean solution is pumped into the absorption chamber, and the MEA-rich solution with 20 g of CO₂ is filled into the desorption chamber. The first step is to ignite the ethanol in the combustion chamber to supply energy to the MEA-rich solution to drive the CO₂ desorption reaction. After that, CO₂ is supplied to the MEA lean liquid to drive the CO₂ absorption reaction, and then, the electron transfer between the two reactions is used to form the primary cell (there will be voltage generation), which will further increase the reaction rate.

4. EXPERIMENTAL RESULTS

4.1. Voltage. By the experiment, the voltage between electrode plates is obtained in Figure 3. As shown in Figure 3,

## Page 4

again until it reached 0.33 V at about 400 s and then it began to stabilize at around 0.33 V with slight fluctuations. The reason why the voltage rose again at 300 s was that the temperature of the desorption chamber increased. This agrees with that fast electron transfer occurs at high temperature.29

It can be seen from the experiment results that the CDRS is reasonable. As the CO₂ absorption process and the CO₂ desorption process are carried out simultaneously in the reactor, there is electron transfer between the two processes. Otherwise, no power supply voltage will be generated. Meanwhile, the system can be basically stable as the voltage is able to reach a constant value, indicating that the power supply has the potential to be utilized. In addition, it can be seen from the experimental results that the voltage is affected by temperature, reaction rate, and so on.

In order to further verify the electron transfer, a 10 Ω resistor was connected to the system at a constant temperature. The results are shown in Figure 4.

It can be clearly seen from Figure 4 that there was a voltage output over a long time at the 10 Ω resistor connected to the system, which meant that there was a current output and further verified the electron transfer. In addition, through calculation, the average value of the voltage across the resistor was found to be 10.53 mV, and the average current was 1.053 mA. The voltage is a little low mainly because of the constant temperature operation. By considering the temperature gradient, the electron transfer is intensified, and thus, larger voltage is obtained in the experiment in Figure 3.

4.2. Relationship between the Power Supply and Temperature. The temperature influences the power supply greatly. The result is shown in Figure 5. As shown in Figure 5, the voltage is around 90 mV at a temperature of about 40 °C. Then, the voltage reaches around 204 mV at about 60 °C. After that, the voltage is obtained as around 350 mV at about 75 °C. Subsequently, the voltage is determined to be around 305 mV at about 85 °C.

As shown in Figure 5, the voltage increases as the temperature rises. However, the voltage and the temperature are not absolutely positively correlated because the voltage at 75 °C is slightly bigger than the voltage at 85 °C. The reason may be that more power has been consumed by CO₂ desorption at 85 °C. Through additional experiments, it is quite certain that the voltage has an overall upward trend with the temperature increasing. The reason is that the electron transfer proceeds faster as the temperature increases. This is also

Figure 6. Absorbed CO₂ mass and pH value.

Figure 7. Temperature vs time.

Figure 8. Reactor model.

Figure 9. Different domains in the model.

## Page 5

validated by the similar electron transfer mechanism in the literature.\(^{30}\)

4.3. CO\(_2\) Desorption Rate in MEA-Rich Solution. The CO\(_2\) desorption rate is also analyzed in detail. During the CO\(_2\) adsorption process, the pH value in the solution is determined by the mass of CO\(_2\) and the amine. At the known amine concentration in the solution, the pH value of the solution can be used to determine the mass of CO\(_2\) in the solution. In addition, the pH method has been validated against the NMR method and absolute average deviation is acceptable.\(^{31}\) At 200 g of MEA solution with the 30% of mass fraction, the corresponding results of the absorbed CO\(_2\) mass and the pH value are shown in Figure 6.

After obtaining the corresponding curves, experiments were carried out to measure the CO\(_2\) desorption rate. At the end of the experiment, measuring the pH value of the MEA-rich solution determined the CO\(_2\) mass in the solution (the initial value of the CO\(_2\) mass is already known), and then, the CO\(_2\) desorption rate can be determined. Through experiments, the CO\(_2\) desorption rate of the CDRS is found to be 0.41–0.44, which is larger than 0.375 in the conventional amine process.

4.4. Relationship between Temperature and Time in MEA-Rich Solution. In order to get the energy consumption of desorbing CO\(_2\), the relationship between the temperature and the CO\(_2\) desorption rate is very important. Thus, this section explores the change in the temperature in the MEA-rich solution. The result is shown in Figure 7.

It can be seen from Figure 7 that the temperature of the MEA-rich solution gradually increases with the combustion of ethanol. At the end of the combustion of 200 g of ethanol, the temperature reaches a maximum of 88 °C, and then, the temperature gradually decreases.

Figure 10. Result of grid independence analysis.

Figure 11. Temperature at different positions.

Figure 12. Temperature distribution.

## Page 6

Through a large number of experiments, it can be known that the maximum temperature of the MEA-rich solution is below 90 °C, and according to Figure 7, the temperature is mostly below 80 °C. It can be concluded that the average desorption temperature is 63.28 °C. That is to say, for the CDRS, the CO₂ desorption temperature is reduced significantly compared with that of the conventional amine scrubbing technology.32

4.5. Energy Consumption. Compared with results in Sections 4.3 and 4.4, it can be known that the CO₂ desorption rate reaches 0.41–0.44 at the average 63.28 °C. For the traditional amine scrubbing technology, the temperature is required to reach above 115 °C and the CO₂ desorption rate is 0.3971. In addition, in the traditional amine system, for 30 wt % MEA-rich solution at 103 °C (oil bath temperature is 130 °C) and at ambient pressure, CO₂ desorption time from 0.40 mol CO₂/mol MEA to 0.25 mol CO₂/mol MEA was 50 min (the desorption rate is 0.375).33 For the CDRS, the MEA-rich solution temperature is below 90 °C and the system is operated at ambient pressure, but CO₂ desorption time is about 40 min (the CO₂ desorption rate reaches 0.41–0.44). Therefore, it is concluded that the CDRS is superior to the traditional amine system. Apart from this, the CDRS can extremely lower the CO₂ desorption temperature and increase the CO₂ desorption rate by 98% at 90 °C compared to the amine scrubbing technology. In addition, the amine scrubbing technology generally uses high-temperature steam to drive the CO₂ desorption, which consumes substantial energy. However, for the CDRS, heat energy generated in waste incineration can meet the requirements. By calculation, the energy consumption is found to be 1.4–1.6 GJ/t. In industrial production, the heat energy generated by waste combustion is mainly used in the Rankine cycle. The

Figure 13. MEAH⁺ vs time curve.

Figure 14. MEAH⁺ vs time curve (the initial values at 2000 and 3000 mol/m³).

Figure 15. Temperature distribution at different positions of the anode plate.

## Page 7

In the combustion domain, the chemical reaction \(C_2H_5OH + 3O_2 = 2CO_2 + 3H_2O\) occurs. In the MEA-rich solution domain, the chemical reaction \(MEAH^+ + 2HCO_3^- = MEACOO^- + CO_2 + 2H_2O\) proceeds. In the MEA solution domain, the chemical reaction \(MEACOO^- + CO_2 + 2H_2O = MEAH^+ + 2HCO_3^-\) is determined.

According to the experiments and simulations, the governing equations of the reaction rate are expressed as follows. (For the Arrhenius equation \(k = A(T/T_{\text{ref}})^n e^{-E_a/RT}\) of the \(CO_2\) desorption reaction, \(A = 0.00046, n = 0, E_a = 32.5 \text{ kJ/mol}\).)

\[
R_j = \nu_j r
\]

\[
r_j = k_j^f \Pi c_j^{-v_j}
\]

\[
k^f = A^f (T/T_{\text{ref}})^n \exp(-E^f / (R_g T)), T_{\text{ref}} = 1 \text{ K}
\]

(7)

The governing equations of mass transfer are expressed as follows.

\[
\frac{\partial c_i}{\partial t} + \nabla \cdot J_i + u \cdot \nabla c_i = R_i
\]

(8)

\[
J_i = -D_i \nabla c_i
\]

(9)

The governing equations of fluid flow are expressed as follows.

\[
\rho \frac{\partial u}{\partial t} + \rho (u \cdot \nabla) u = \nabla \cdot [-pI + K] + F
\]

(10)

\[
\frac{\partial \rho}{\partial t} + \nabla \cdot (\rho u) = 0
\]

(11)

\[
K = \mu (\nabla u + (\nabla u)^T) - 2/3 \times \mu (\nabla \cdot u) I
\]

(12)

Figure 16. MEAH\(^+\) vs time at different positions of the anode plate.

energy utilization efficiency of the Rankine cycle is about 60%, which means that the heat energy generated by waste combustion cannot be fully utilized; thus, the rest of the energy from the waste combustion is used for \(CO_2\) desorption. Actually, in the experiment, the heat energy produced by ethanol combustion is about 5942 kJ and the energy consumed by \(CO_2\) desorption is about 11.2 kJ. The proportion of \(CO_2\) desorption energy is about 0.188%. However, this does not mean that 99% of the energy is wasted because heat energy is mainly used for the Rankine cycle. Compared with the traditional desorption process, energy consumption of the CDRS is greatly reduced. Thus, the CDRS can greatly save energy and reduce industrial investment, having an extremely bright application prospect.

5. CDRS MODEL

5.1. Reactor Model. The CDRS model is developed using COMSOL software, which is shown in Figure 8. In the model, the different domains are shown in Figure 9.

Figure 17. Temperature distribution (the solution height is 40 mm).

## Page 8

The government equations of heat transfer are expressed as follows.

\[
d_{\rho} C_p \frac{\partial T}{\partial t} + d_{\rho} C_p \mu \cdot \nabla T + \nabla \cdot q = d_{\rho} Q + q_0 \tag{13}
\]

\[
q = -d_{\rho} k \nabla T \tag{14}
\]

5.2. Grid Independence Analysis and Model Validation. In order to verify the grid independence, four sets of grid numbers 9280, 12,117, 18,795, and 43,803 are discussed. The point (101.45, 6.075) was selected and then, the MEAH+ concentration of this point at 10 min was obtained. The result is shown in Figure 10.

It can be seen from Figure 10 that as the grid number changes, the concentration of MEAH+ does not change much, indicating that the grid number 12,117 is precise enough for the simulation.

In order to test the model, the experiment is performed at the positions \( a \) (153, 16 mm), \( b \) (194, 20 mm), \( c \) (95, 17 mm). The temperature is monitored using the thermocouples set along the reactor. The initial concentration of MEA is 2500 mol/m\(^3\), and the simulated and experimental \( CO_2 \) and \( O_2 \) supply rates remain consistent. The results are provided in Figure 11.

It can be seen from Figure 11 that the simulated temperature fits the experimental data very well at the points \( a \), \( b \), and \( c \). Thus, it is concluded that the results validate well the model, which proves its accuracy.

5.3. Temperature Distribution. The temperature distribution is obtained by COMSOL simulation. The results are shown in Figure 12.

As shown in Figure 12, the simulation results are consistent with the experimental results. Comparing the results with the ethanol combustion in the literature, it can be seen that the temperature distribution of the combustion domain conforms to the actual situation and the heat transfer conforms to the law of thermodynamics. In addition, it can be seen that the maximum temperature in the combustion domain quickly reaches about 3000 K. However, the temperature of the MEA-rich solution rises slowly, and the maximum temperature of the MEA-rich solution does not exceed 90 °C, indicating that in industrial applications, the waste heat of waste incineration instead of high temperature steam can be used to meet the requirements of the CDRS.

5.4. MEAH+ Distribution. The MEAH+ concentration is also simulated. The results are provided in Figure 13.

It can be seen from Figure 13 that during the \( CO_2 \) desorption process, MEAH+ concentration drops from 2500 to 1500 mol/m\(^3\) and the \( CO_2 \) desorption rate is 0.4, which are basically consistent with the experimental results. Compared with typical thermal desorption at 393 K, the desorption temperature decreases by 25% at the almost unchanged \( CO_2 \) desorption rate.

![Figure 18. MEAH+ vs time curve (the solution height is 40 mm).](image)

![Figure 19. Temperature distribution (the solution height is 10 mm).](image)

## Page 9

5.5. Effect of the Initial Value of MEAH\(^+\) The MEAH\(^+\) concentration influences the CDRS. Here, the initial concentration of MEAH\(^+\) is considered to be 3000 and 2000 mol/m\(^3\). The results are shown in Figure 14. As shown in Figure 14, at the initial MEAH\(^+\) concentration of 3000 mol/m\(^3\), the concentration decreases to 1700 mol/m\(^3\) after 10 min. According to chemical reaction MEAH\(^+\) + 2HCO\(_3^-\) = MEACOO\(^-\) + CO\(_2\) + 2H\(_2\)O, the CO\(_2\) desorption rate is calculated as 0.43. Similarly, at the initial MEAH\(^+\) concentration of 2000 mol/m\(^3\), it is calculated as 0.375. Compared with Section 5.4, it can be seen that the higher initial concentration produces the higher CO\(_2\) desorption rate. This is due to the fact that higher concentration offers faster reaction rate.

5.6. Effect of the Position of the Anode Plate. In addition, the effect of the position of the anode plate is studied (the anode plate is placed in the middle of MEA-rich solution). The results are shown below.

As shown in Figure 15, as the position of the anode plate is changed, the maximum temperature of the combustion domain does not change compared with the results in Section 5.3. The temperature of the combustion domain still rises rapidly. However, the maximum temperature distribution area slightly shifts to the right. In addition, the temperature of MEA-rich solution also slightly rises. It can be seen that the change in the position of the anode plate improves the heat transfer in the combustion domain and MEA-rich solution. As shown in Figure 16, it can be seen that although the concentration curve has some slight changes, the CO\(_2\) desorption rate is still about 0.4. It is concluded that changing the position of the anode plate has some slight effects. The reason is that the anode plate is not big enough in the system. However, it is believed that the effects can be significant in the future industrial equipment.

5.7. Effect of the Solution Depth. The solution depths of 40 and 10 mm are also discussed and the results are shown below. Here, the solution concentration is kept constant.

For the solution depth of 40 mm, the results are shown in Figures 17 and 18. For the solution depth of 10 mm, the results are shown in Figures 19 and 20. As shown in Figures 17 and 19, as the solution depth is changed, the temperature of the combustion domain still rises rapidly and the maximum temperature is almost the same. In addition, it can be seen that the maximum temperature of the MEA-rich solution decreases by 11% as the solution depth increases. The reason is that the solution temperature decreases as the volume of the solution increases with heat supply being almost constant. This agrees with the solution heating mechanism in the literature.\(^{37}\) As shown in Figures 18 and 20, the CO\(_2\) desorption rate does not change much when the solution depth is changed. It indicates that the MEA solution volume can be slightly increased to increase the processing capacity as the temperature drop is not large.

Figure 20. MEAH\(^+\) vs time curve (the solution height is 10 mm).

Figure 21. Temperature distribution at different reactor structures.

## Page 10

5.8. Effect of the Reactor Structure. In addition, the effect of the length of the reactor is investigated. The length is reduced to half and the width remains unchanged. The results are shown below.

By comparing Figure 21 with Figure 12, the maximum temperature of the combustion domain is reduced by 81.6% as the length of the reactor is reduced by half. The reason is that ethanol in the combustion domain also decreases as the reactor length decreases. In addition, the maximum temperature of the MEA-rich solution increases by 21% as the length of the reactor is reduced by half. The reason is that the solution temperature will increase as the volume of the solution decreases with heat supply being almost constant. It indicates that a reasonable reactor size design can enhance the heat transfer effect. In addition, by comparing Figure 22 with Figure 13, it can be known that there is a 5% increase in the \(\text{CO}_2\) desorption rate as the temperature of the MEA-rich solution increases.

6. CONCLUSIONS

The CDRS was proven to be effective to reduce the \(\text{CO}_2\) desorption temperature and energy consumption in \(\text{CO}_2\) capture. Experiments and simulations verified the CDRS system. It was concluded that the average \(\text{CO}_2\) desorption temperature reached 63 °C. The energy consumption was obtained as low as 1.4 GJ/t. The CDRS increased the \(\text{CO}_2\) desorption rate by 98% at 90 °C compared to the amine scrubbing technology. COMSOL simulation on the CDRS was conducted, which concluded that by increasing the initial concentration to 3000 mol/m\(^3\), placing the anode plate in the middle of the MEA-rich solution, increasing the depth of the solution to 40 mm, and changing the length to half, the performance of the CDRS was improved.

AUTHOR INFORMATION

Corresponding Author
Yunsong Yu – School of Chemical Engineering and Technology, Xi'an Jiaotong University, Xi'an 710049, P. R. China; orcid.org/0000-0003-3368-8529; Email: cloud.pine02@mail.xjtu.edu.cn

Authors
Jingfeng Zhang – School of Chemical Engineering and Technology, Xi'an Jiaotong University, Xi'an 710049, P. R. China
Chen Zhang – School of Chemical Engineering and Technology, Xi'an Jiaotong University, Xi'an 710049, P. R. China
Zaoxiao Zhang – School of Chemical Engineering and Technology and State Key Laboratory of Multiphase Flow in Power Engineering, Xi'an Jiaotong University, Xi'an 710049, P. R. China; orcid.org/0000-0002-0960-4308
Geoff Wang – School of Chemical Engineering, The University of Queensland, St Lucia, Queensland 4072, Australia

Complete contact information is available at: https://pubs.acs.org/10.1021/acs.iecr.0c02667

Notes
The authors declare no competing financial interest.

ACKNOWLEDGMENTS

Financial support of the National Natural Science Foundation of China (nos. 51506165 and 21736008) is gratefully acknowledged. This work is also supported by the Natural Science Basic Research Plan in Shaanxi Province of China (no. 2019JM-052), Shaanxi Creative Talents Promotion Plan-Technological Innovation Team (2019TD-039), “Fundamental Research Funds for the Central Universities”, and Fundamental Research Funds for the Central Universities (Creative Team Plan No. cxtd2017004).

REFERENCES
(1) Arora, V.; Saran, R. K.; Kumar, R.; Yadav, S. Separation and sequestration of CO2 in geological formations. Mater. Sci. Energy Technol. 2019, 2, 647–656.
(2) Qu, Y.; Jevrejeva, S.; Jackson, L. P.; Moore, J. C. Coastal Sea level rise around the China Seas. Global Planet. Change 2019, 172, 454–463.
(3) Cai, W.; Santoso, A.; Wang, G.; Weller, E.; Wu, L.; Ashok, K.; Masumoto, Y.; Yamagata, T. Increased frequency of extreme Indian Ocean Dipole events due to greenhouse warming. Nature 2014, 510, 254–258.
(4) Wilberforce, T.; Baroutaji, A.; Soudan, B.; Al-Alami, A. H.; Olabi, A. G. Outlook of carbon capture technology and challenges. Sci. Total Environ. 2019, 657, 56–72.
(5) Yu, Y. S.; Li, Y.; Lu, H. F.; Yan, L. W.; Zhang, Z. X. Performance improvement for chemical absorption of CO2 by global field synergy optimization. Int. J. Greenhouse Gas Control 2011, 5, 649–658.
(6) Laribi, S.; Dubois, L.; De Weireld, G.; Thomas, D. Study of the post-combustion CO2 capture process by absorption-regeneration using amine solvents applied to cement plant flue gases with high CO2 contents. Int. J. Greenhouse Gas Control 2019, 90, 102799.
(7) Moser, P.; Schmidt, S.; Wallus, S.; Ginsberg, T.; Sieder, G.; Clausen, I.; Palacios, J. G.; Stoffregen, T.; Mihailowitsch, D. Enhancement and Long-Term Testing of Optimised Post-Combustion Capture Technology –Results of the Second Phase of the Testing Programme at the Niederaussem Pilot Plant. Energy Procedia 2013, 37, 2377–2388.
(8) Ward, W. J. Electrically Induced Carrier Transport. Nature 1970, 227, 162–163.
(9) Winnick, J.; Marshall, R. D.; Schubert, F. H. An Electrochemical Device for Carbon Dioxide Concentration. I. System Design and Performance. Ind. Eng. Chem. Process Des. Dev. 1974, 13, 59–63.
(10) Lin, C. H.; Winnick, J. An Electrochemical Device for Carbon Dioxide Concentration. II. Steady-State Analysis. CO2 Transfer. Ind. Eng. Chem. Process Des. Dev. 1974, 13, 63–70.
(11) Jemaa, N.; Walls, H. J.; Noble, R. D.; Wedman, D. E.; Koval, C. A. Continuous electrochemically modulated complexation separations process. AIChE J. 1993, 39, 867–875.
(12) Appel, A. M.; Newell, R.; DuBois, D. L.; Rakowski DuBois, M. Concentration of Carbon Dioxide by Electrochemically Modulated Complexation with a Binuclear Copper Complex. Inorg. Chem. 2005, 44, 3046–3056.
(13) Stern, M. C.; Hatton, T. A. Bench-scale demonstration of CO2 capture with electrochemically-mediated amine regeneration. RSC Adv. 2014, 4, 5906–5914.

## Page 11

(14) Apaydin, D. H.; Glowacki, E. D.; Portenkirchner, E.; Sariciftci, N. S. Direct Electrochemical Capture and Release of Carbon Dioxide Using an Industrial Organic Pigment: Quinacridone. Angew. Chem., Int. Ed. 2014, 53, 6819–6822.  
(15) Nagpure, A. S. Assessment of quantity and composition of illegal dumped municipal solid waste (MSW) in Delhi. Resour., Conserv. Recycl. 2019, 141, 54–60.  
(16) Cheng, J.; Shi, F.; Yi, J.; Fu, H. Analysis of the factors that affect the production of municipal solid waste in China. J. Cleaner Prod. 2020, 259, 120808.  
(17) Ren, M.; Lv, Z. Y.; Xu, L.; Lu, Q.; Zhang, X.; Yu, Y.; Fan, Y.; Gao, Y.; Chen, J.; Zhang, H. Partitioning and removal behaviors of PCDD/Fs, PCBs and PCNs in a modern municipal solid waste incineration system. Sci. Total Environ. 2020, 735, 139134.  
(18) Ashraf, M. S.; Ghouleh, Z.; Shao, Y. Production of eco-cemet exclusively from municipal solid waste incineration residues. Resour., Conserv. Recycl. 2019, 149, 332–342.  
(19) Lu, J.-W.; Zhang, S.; Hai, J.; Lei, M. Status and perspectives of municipal solid waste incineration in China: A comparison with developed regions. Waste Manage. 2017, 69, 170–186.  
(20) Istrate, I.-R.; Iribarren, D.; Gálvez-Martos, J.-L.; Dufour, J. Review of life-cycle environmental consequences of waste-to-energy solutions on the municipal solid waste management system. Resour., Conserv. Recycl. 2020, 157, 104778.  
(21) Lombardi, L.; Carnevale, E.; Corti, A. A review of technologies and performances of thermal treatment systems for energy recovery from waste. Waste Manage. 2015, 37, 26–44.  
(22) Leckner, B.; Lind, F. Combustion of municipal solid waste in fluidized bed or on grate – A comparison. Waste Manage. 2020, 109, 94–108.  
(23) Makarichi, L.; Jutidamrongphan, W.; Techato, K.-a. The evolution of waste-to-energy incineration: A review. Renewable Sustainable Energy Rev. 2018, 91, 812–821.  
(24) Di Maria, F.; Contini, S.; Bidini, G.; Boncompagni, A.; Lasagni, M.; Sisani, F. Energetic Efficiency of an Existing Waste to Energy Power Plant. Energy Procedia 2016, 101, 1175–1182.  
(25) Islam, K. M. N. Municipal solid waste to energy generation: An approach for enhancing climate co-benefits in the urban areas of Bangladesh. Renewable Sustainable Energy Rev. 2018, 81, 2472–2486.  
(26) Liu, G. X.; Yu, Y. S. Thermal-Electrochemical Co-drive System for Carbon Capture. Energy Procedia 2017, 114, 25–31.  
(27) Guo, C.; Chen, S.; Zhang, Y. A 13C NMR study of carbon dioxide absorption and desorption in pure and blended 2-(2-aminoethylamine)ethanol (AEEA) and 2-amino-2-methyl-1-propanol (AMP) solutions. Int. J. Greenhouse Gas Control 2014, 28, 88–95.  
(28) Iida, K.; Sato, H. Proton Transfer Step in the Carbon Dioxide Capture by Monoethanol Amine: A Theoretical Study at the Molecular Level. J. Phys. Chem. B 2012, 116, 2244–2248.  
(29) Besteiro, L. V.; Yu, P.; Wang, Z.; Holleitner, A. W.; Hartland, G. V.; Wiederrecht, G. P.; Govorov, A. O. The fast and the furious: Ultrafast hot electrons in plasmonic metastructures. Size and structure matter. Nano Today 2019, 27, 120–145.  
(30) Mac, M.; Danel, A.; Wisla, A.; Karocki, A.; Królicki, R. Electron transfer and intersystem crossing processes in new dyes based on 1H-pyrazolo[3,4-b]quinoxaline: Effect of temperature and solvent polarity on the CT fluorescence. J. Photochem. Photobiol., A 2006, 180, 88–100.  
(31) Liu, H.; Luo, X.; Liang, Z.; Tontiwachwuthikul, P. Determination of Vapor–Liquid Equilibrium (VLE) Plots of 1-Dimethylamino-2-propanol Solutions Using the pH Method. Ind. Eng. Chem. Res. 2015, 54, 4709–4716.  
(32) Wang, T.; Hovland, J.; Jens, K. J. Amine reclaiming technologies in post-combustion carbon dioxide capture. J. Environ. Sci. 2015, 27, 276–289.  
(33) Wang, T.; Yu, W.; Liu, F.; Fang, M.; Farooq, M.; Luo, Z. Enhanced CO2 Absorption and Desorption by Monoethanolamine (MEA)-Based Nanoparticle Suspensions. Ind. Eng. Chem. Res. 2016, 55, 7830–7838.  

(34) Liu, Y.; Ye, Q.; Shen, M.; Shi, J.; Chen, J.; Pan, H.; Shi, Y. Carbon Dioxide Capture by Functionalized Solid Amine Sorbents with Simulated Flue Gas Conditions. Environ. Sci. Technol. 2011, 45, 5710–5716.  
(35) Rahimi Boldaji, M.; Gainey, B.; Lawler, B. Thermally stratified compression ignition enabled by wet ethanol with a split injection strategy: A CFD simulation study. Appl. Energy 2019, 235, 813–826.  
(36) Schäffer, A.; Brechtel, K.; Scheffknecht, G. Comparative study on differently concentrated aqueous solutions of MEA and TETA for CO2 capture from flue gases. Fuel 2012, 101, 148–153.  
(37) Huang, S.; Lv, Z.; Zhang, X.; Liang, C. Experimental investigation on heat and mass transfer in heating tower solution regeneration using packing tower. Energy Build. 2018, 164, 77–86.

