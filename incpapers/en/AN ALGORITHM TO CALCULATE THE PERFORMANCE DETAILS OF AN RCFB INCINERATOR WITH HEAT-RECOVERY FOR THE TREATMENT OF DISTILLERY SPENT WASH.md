## Page 1

# AN ALGORITHM TO CALCULATE THE PERFORMANCE DETAILS OF AN RCFB INCINERATOR WITH HEAT RECOVERY FOR THE TREATMENT OF DISTILLERY SPENT WASH

BABU J. ALAPPA† AND V. C. RANE

Centre for Environmental Science and Engineering, Indian Institute of Technology, Powai, Bombay 400 076, India

## SUMMARY

Incineration has become an acceptable and economically justifiable method of waste treatment. In the incineration of distillery spent wash, evaporation of the raw dilute waste to higher concentration to make it autogenous is the most difficult and costly part. A recirculating fluidized-bed incineration system is suggested in this regard which is expected to reduce the load on the external evaporators considerably. An algorithm, based on iteration is presented to calculate the performance details of the proposed incineration system.

KEY WORDS incineration; recirculating fluidized-bed; distillery wastes; energy recovery

## INTRODUCTION

Disposal of distillery spent wash is one of the serious pollution problems of concern in the countries producing alcohol from molasses. A number of treatment technologies, such as anaerobic digestion, anaerobic filtration, anaerobic lagooning, diphasic anaerobic digestion, rotating biological contactors and upflow anaerobic sludge blanket treatment, have been tried, but only incineration could solve this problem completely. Though it is costly, incineration is capable of burning spent wash to sterile ash which is rich in potash (Chakrabarty, 1964).

Dry spent wash solids have a heating value of approximately 13 954 kJ/kg (6000 Btu/lb). Usually raw spent wash is of approximately 10% solids content at which SFC (specific feed characteristic) is only 1551 kJ/kg of water present (667 Btu/lb) which is subautogenous according to Mullen (1992). To make it autogenous in cold wind box operation, it has to be concentrated to more than 40% solids content, at which SFC is 9302 kJ/kg (4000 Btu/lb).

Existing incineration systems evaporate raw distillery spent wash to approximately 60% solids content in external evaporators using either steam or hot flue gas from the furnace. The concentrated waste is sprayed into the furnace and is burnt in the suspension mode without any auxiliary fuel (Basargekar, 1985; Inamdar, 1989).

The most difficult and costly part of incinerating spent wash is the evaporation to be achieved in the external evaporator. This is because of the tricky properties of spent wash—stickiness, increase in volume while evaporating, high sulfate content, etc. If external evaporation can be minimized incineration can be made much cheaper and acceptable than the present situation. A recirculating fluidized-bed system proposed in this regard (Alappat and Rane, 1993) is shown in Figure 1. Its operation and an algorithm to calculate its performance details are described here.

## OPERATION OF THE RCFB INCINERATION SYSTEM

The proposed RCFB incinerator is a spout-fluid bed type system with a central riser tube in which the bed materials move upwards by an air jet. At the top of the riser tube the solids rain all over the annular

CCC 0363-907X/95/040329-08  
© 1995 by John Wiley & Sons, Ltd.

Received 4 August 1993  
Revised 17 February 1994

## Page 2

region, called the downcomer, and will move downward. The downcomer can be fluidized separately to control the recirculation rate. At the bottom of the downcomer, solids circulate back to the riser tube and will be carried upwards. This is a continuous cyclic operation.

Concentrated waste from the external evaporator is sprayed to the downcomer of the RCFB. Hot sand particles emerging out of the riser tube (with temperature \(\Theta_T\)) will be coated with the waste and will move down in the downcomer. While moving down, heat from the sand will evaporate water in the waste coating. Waste solids coating formed on the sand will be heated up further to \(T'\) °C when the sand (of

## Page 3

temperature \(\Theta'\) circulates to the mixing zone where solids are mixed with combustion air of temperature \(T_a\). Combustion air along with the dry solids coating will be heated up to the ignition temperature of waste solids (\(T_i\)) when the sand (of temperature \(\Theta_i\)) circulate to the combustion zone in the riser tube. Now combustion of hot waste solids coating takes place on the sand surface heating up the sand to \(\Theta_T\) °C. At the top of the riser tube this hot sand rains over the downcomer receiving a fresh shower of waste.

Ash is expected to go out along with the flue gas, owing to the high velocity and attrition effect in the central riser tube.

Hot flue gas from the incinerator can be used to concentrate the raw dilute waste to the required concentration to be sprayed into the downcomer of the RCFB.

**ITERATIVE CALCULATIONS (ALGORITHM) ON THE RCFB INCINERATOR**

The algorithm for calculating the performance details of the RCFB incinerator is based on the heat and mass balances considering different systems within the incinerator. It is an iterative operation as described below. RCFB dimensions, waste composition (ultimate analysis), sand recirculation rate, heat transfer rates in various zones, excess air requirements, etc. should be known to begin the computation.

**Steps**

1. Decide the combustion temperature (\(T_c\)) such that 
   \[   T_i \ll T_c < T_f\]

2. Assume surface area available for heat transfer in the combustion zone (\(A_i\)). To begin with it may be assumed that combustion zone begins from the riser tube bottom.

3. Assume \(\Theta_T = T_c\) or few degrees less than \(T_c\).

4. Calculate \(\Theta_i\) from the following relationship 
   \[   W_s C_s (\Theta_T - \Theta_i) = U_1 A_1 \{ (\Theta_T - \Theta_i) / \ln[(T_c - \Theta_i) / (T_c - \Theta_T)]\}\]

\(U_1\) is the overall heat transfer coefficient (unsteady state conduction heat transfer from the sand surface to the interior of the sand) that is to be experimentally determined.

5. Calculate \(\Delta T = (\Theta_T - \Theta_i)\)

6. Express the combustion air requirement, combustion products (both dry flue gas and moisture), heat release, etc. in terms of waste solids flow rate (\(q_s\)) for the known waste composition as reported by Lee and Huffman (1989) and Brunner (1980) using combustion equations. 
   \[   \begin{array}{ccc}
   C + O_2 & \rightarrow & CO_2 \\
   (12) & (32) & (44) \\
   S + O_2 & \rightarrow & SO_2 \\
   (32) & (32) & (64) \\
   2H_2 + O_2 & \rightarrow & 2H_2O \\
   (4) & (32) & (36)
   \end{array}\]

Total oxygen requirement per kilogram of volatile solids = \([2.67(C) + 8(H_2) + (S) - \text{Oxygen in fuel}]\). Assuming 0.2315 kg of oxygen/kg of air, the air requirement for stoichiometric combustion (per kilogram of volatile solids) = \([4.32 \text{Oxygen requirement}]\)

Total combustion air (\(q_a\)) = [Stoichiometric air requirement \((1 + \text{Excess air fraction})]\).

Products of combustion (per kilogram of volatile solids):
- Moisture = \(9(H_2)_{\text{stoichiometric}} + \text{Moisture in } q_a\)

## Page 4

Dry flue gas = [(3·67 (C) + 2(S) + (0·7685 Stoichiometric air requirement) + Nitrogen in fuel]stoichiometric + excess air]

Values of C, H₂, N, S and O₂ are the fractional weights of each of these elements in the fuel/wastes. The total of these five values must equal unity.

Heat release on combustion = [Heat of combustion × qₛ]

Heat loss = 3–4% of the heat released depending upon the presence of heat recuperator. Usually 3% loss from the furnace and 1% loss for the heat recuperator is assumed (Brunner, 1980).

7. Balance the heat flow in the combustion zone (shown in Figure 2) to find the waste solids flowrate qₛ using the expressions developed in step 6:

\[ [(qₛCₐ,Tₗ) + (qₛCₐ,Tₗ) + Heat released] \]

= (3% Heat loss + (W₅CₐΔT) + (Combustion dry flue gas × CₐₑTₗ) + (Combustion moisture × iₑ))

8. Using the value of qₛ calculate qₐ, combustion products, heat release, etc.

9. In the downcomer region, assume a value for Θ', and calculate corresponding T'ₗ from the following relationship:

\[ W₅Cₐ(Θₗ - Θ') = U₂A₂[(Θₗ - tₗ) - (Θ'ₗ - T'ₗ)]/ln[(Θₗ - tₗ)/(Θ'ₗ - T'ₗ)] \]

where U₂ is the rate of heat transfer from the hot sand to its surface coating to evaporate the water content and to heat up the solids coating and the fluidization air in the downcomer.

10. Find out a new value for Θ, from the equation for the mixing zone using Θ', and T'ₗ from step 9.

\[ W₅Cₐ(Θ'ₗ - Θₗ) = qₛCₐ(Tₗ - Tₗ) + qₛCₐₑ(Tₗ - T'ₗ) \]

11. Compare this value of Θ, with that calculated in step 4. If they are not equal repeat steps 9 and 10 with new values for Θ', until the calculated Θ, and that of step 4, are the same. Use those final values of Θ', and T'ₗ for the ensuing calculations.

Figure 2. Combustion zone

## Page 5

12. Calculate \( A_3 \) from the following relationship for mixing zone.

\[
W_s C_s (\Theta'_t - \Theta_t) = U_3 A_3 \left[ \left[ (\Theta'_t - T'_t) - (\Theta_t - T_t) \right] / \ln[(\Theta'_t - T'_t) / (\Theta_t - T_t)] \right]
\]

where \( U_3 \) is the rate of heat transfer from the sand to the combustion air in the mixing zone.

13. Calculate \( A_1 \) by substracting \( A_3 \) from the total heat transfer area of combustion and mixing zones (i.e. central riser tube + space between perforation plate and riser tube bottom).

14. Compare this \( A_1 \) with the assumed value of \( A_1 \) in step 2. If they are not equal use this new value of \( A_1 \) (from step 13) in step 4 and proceed. This iteration is carried out until there is no further change in the value of \( A_1 \).

Iteration ends here. Use the value of \( \Theta_t \), \( \Theta'_t \), \( T'_t \), \( q_s \), etc. of the last cycle for the following calculations.

15. Balance the heat flow in the evaporation zone (i.e. the downcomer shown in Figure 3) to calculate the quantity of water (\( q_w \)) evaporated at temperature of vapour air mixture \( t \) °C such that 100 °C < \( t \) < \( T'_t \). Heat transferred from the sand in the downcomer is used to evaporate water in waste sprayed, then to heat the waste solids coating to \( T'_t \) and to heat the fluidizing air and evaporated water to \( t \).

\[
W_s C_s (\Theta_T - \Theta'_t) = \{ q_w i_t - (q_w C_{w,s} t_s) + q_s C_{s,t} (T'_t - t_s) + q_f a C_a (t - T_a) \}
\]

16. Compute the temperature of the mixed flue gas from the incinerator by trial and error, assuming different values for \( T_m \) and taking corresponding values of \( C_{a,m} \) and \( i_m \) from tables and substituting in the following equation

\[
\left[ \text{(Dry flue gas} + q_f a) C_{a,m} T_m \right] + \left[ (q_w + \text{Combustion moisture}) i_m \right] = \text{Total heat of flue gas}
\]

17. Calculate the quantity of water (\( x \)) that can be evaporated in the external evaporator with the heat available in the mixed flue gas by balancing heat flow as follows (Figure 4).

Figure 3. Evaporation zone

## Page 6

B.J. ALAPPAT AND V.C. RANE

\[
\begin{array}{c}
\text{(WASTE FLUE GAS + x)} \\
\text{(230°C)} \\
\text{MIXED FLUE GAS (T_m)} \\
\text{q_0 (95°C)} \\
\text{q (t_s)}
\end{array}
\]

Figure 4. External evaporator

\[
\text{(Total heat of mixed flue gas + [95 (q_w + x) C_w .95] + (95 q_s C_w s)) = (1% heat loss + (q_w C_w .5 t_s) + (q_s C_w s) + [230 (Dry flue gas + q_f a) C_a .230] + (q_w + x + Combustion moisture) i_{230})}
\]

Waste flue gas from the external evaporator may be assumed to be at a temperature of 230 °C to avoid the acid dew-point corrosion problems (Dunn, 1975). Raw dilute spent wash may be assumed to be at 95 °C.

18. Calculate \( q = (q_w + q_s) \), \( q_o = (q + x) \), concentration to be achieved in the external evaporator (i.e. the concentration of \( q \)) = 100 \( (q_s / q) \) and concentration of raw dilute waste that can be treated in the system (i.e. concentration of \( q_o \)) = 100 \( (q_s / q_o) \)

DISCUSSION

1. The height of the central riser tube and the velocity of sand particles may be such that combustion of dry solids coating takes place completely in the riser tube itself. Knowledge of the kinetics of the burning of waste solids and of the residence time requirement will help in selecting the dimensions of the riser tube.

2. The level of the waste spray above the downcomer in the freeboard is also an important criterion as evaporation of water and volatilization of waste can take place in the freeboard. In the case of bubbling fluidized-bed incinerators, wastes which are highly inflammable and contain a large percentage of volatile solids are released directly into the combustion bed, whereas wastes containing a lot of water and less volatiles are sprayed over the bed at a height, as reported by Hodgkinson and Thurlow (1977). Because of the water content, spent wash may be preferably sprayed at a height above the downcomer of the RCFB incinerator.

However, in the calculations here it is assumed that all evaporation takes place on the sand surface in the downcomer.

3. Spent wash may cause stickiness in the downcomer during evaporation and subsequent heating. This is expected to be overcome by increasing the sand-waste ratio. This increased sand-waste ratio also ensures that the temperature in the mixing zone will not fall below \( T_i \).

4. The combustion air requirement may be higher than the jet air requirement. In that case jet air is provided as the primary air from the bottom and excess air required to meet the complete combustion requirement shall be provided as secondary air into the riser tube at a height, as reported by Heinschel (1987).

## Page 7

5. The ash fusion temperature of waste solids limits the maximum temperature of combustion, especially when sodium sulfate, carbonates, chlorides, etc. are present in the waste. Ash fusion temperature can be increased considerably by the use of certain additives such as kaolin clay, as reported by Becker and Wall (1975) and Wall et al. (1975).

6. Because of high combustion efficiency and the evaporation of water of the waste in the downcomer, the load on the external evaporator is expected to be reduced considerably. Since the evaporation of water in the waste and the combustion of dry solids take place separately at different regions of the RCFB, combustion will be complete and the release of pollutant gases will be at a minimum.

7. Instead of using flue gas to concentrate the raw dilute spent wash, it may be used to preheat the combustion air (a process called hot wind box operation) and then used to concentrate the raw waste if any heat is left. But the high ash and moisture contents of spent wash make air preheating with flue gas infeasible and unreliable. So auxiliary fuel may be required to preheat the combustion air. However, hot wind box operations may further decrease the load on the external evaporator considerably and increase the quantity of waste that can be treated in the system.

NOMENCLATURE

\(A_1, A_2, A_3\) = sand surface area for heat transfer in the combustion zone, evaporation zone and mixing zone respectively, m\(^2\)

\(C_a\) = average specific heat of air between two temperatures, kJ/kg K

\(C_{a-c}, C_{a-i}\) = specific heat of air at \(T_c, T_i, T_m\) and 230 °C respectively, kJ/kg K

\(C_{a-m}, C_{a-230}\) = specific heat of sand, kJ/kg K

\(C_w\) = specific heat of waste solids, kJ/kg K

\(C_{w-s}, C_{w-95}\) = specific heat of water at \(t_s\) and 95 °C respectively, kJ/kg K

\(i_c, i_m\) = enthalpy of water vapour at \(T_c, T_m, t\) and 230 °C respectively, kJ/kg

\(q\) = concentrated spent wash from the external evaporator to be sprayed into the downcomer, kg/h

\(q_a\) = total combustion air requirement, kg/h

\(q_{fa}\) = air required for fluidizing the downcomer, kg/h

\(q_o\) = raw dilute spent wash that can be treated in the system, kg/h

\(q_s\) = solids in the spent wash feed, kg/h

\(q_w\) = water of spent wash feed that is evaporated in the downcomer, kg/h

\(RCFB\) = recirculating fluidized bed

\(SFC\) = specific feed characteristic

\(t\) = temperature of mixed water vapour and fluidizing air coming out of downcomer, °C

\(t_s\) = spent wash spray temperature, °C

\(T_a\) = temperature of the combustion and fluidizing air, °C

\(T_c\) = combustion temperature, °C

\(T_f\) = ash fusion temperature of waste solids, °C

\(T_i\) = ignition temperature of waste solids, °C

\(T_i'\) = temperature of the waste coating on the sand particles when it enters the mixing zone, °C

\(T_m\) = temperature of mixed flue gas exiting the incinerator, °C

\(U_1, U_2, U_3\) = overall heat transfer coefficients per unit surface area of sand in combustion zone, evaporation zone and mixing zone respectively, kW/m\(^2\) K

\(W_s\) = sand recirculation rate, kg/h

## Page 8

336    B.J. ALAPPAT AND V.C. RANE

x = water evaporated in the external evaporator, kg/h
θ_t = temperature of sand particles entering the combustion zone, °C
θ'_t = temperature of sand particles entering the mixing zone from downcomer, °C
θ_T = temperature of hot sand particles going out of combustion zone, °C
ΔT = temperature difference (θ_T - θ_t), °C

REFERENCES

Alappat, B.J. and Rane, V.C. (1993). 'Recirculating fluidized bed incineration of distillery spentwash', J. Institution of Public Health Engineers, India, April-June, 47-55.
Basargekar, S.S. (1985). 'Incineration—technology for effective disposal of industrial wastes', Chem. Age of India, 36(2), 231-241.
Becker, K.P. and Wall, C.J. (1976). 'Fluid bed incineration of wastes', Chem. Engg Progress, 72(10), 61-68.
Brunner, C. (1980). Design of sewage sludge incineration systems, Noyes Data Corporation, New Jersey.
Chakrabarty, R.N. (1964). 'Potash recovery—a method of disposal of distillery wastes and saving foreign exchange', Chem. Age of India, 15(1), 93-96.
Dunn, K.S. (1975). 'Incineration's role in ultimate disposal of process wastes', Chem. Engg, 6 October, 338-347.
Heinschel, K.J. (1987). 'Circulating fluidized bed technology applied to life extension program of Nucla generating station', in Sheahan, R.T. (Ed.), 5th National Conference—Evaluating the fluidized bed combustion option, Maryland, Government Institute, Inc., XII.1-XII.6.
Hodgkinson, N. and Thurlow, G.G. (1977). 'Combustion of low-grade material in fluidized beds', AIChE Symp. Series, 73(161), 108-114.
Inamdar, S.N. (1989). 'Sprannihilator a zero pollution system for treatment of distillery spent wash', Process and Plant Engg, VII(3), 91-92.
Lee, C.C. and Huffman, G.L. (1989). 'Incineration of solid wastes', Enu. Progress, 8(3), 143-151.
Mullen, J.F. (1992). 'Consider fluid-bed incineration for hazardous waste destruction', Chem. Engg Progress, 88(6), 50-58.
Wall, C.J., Graves, J.T. and Roberts, E.J. (1975). 'How to burn salty sludges', Chem. Engg, 14 April, 77-82.

