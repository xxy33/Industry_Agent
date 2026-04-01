## Page 1

Modeling of energy consumption and environmental life cycle assessment for incineration and landfill systems of municipal solid waste management - A case study in Tehran Metropolis of Iran

Ashkan Nabavi-Pelesaraei<sup>a, b, *</sup>, 1, 2, 3, Reza Bayat<sup>c, d</sup>, Homa Hosseinzadeh-Bandbafha<sup>a</sup>, Hadi Afrasyabi<sup>d</sup>, Kwok-wing Chau<sup>e</sup>

<sup>a</sup> Department of Agricultural Machinery Engineering, Faculty of Agricultural Engineering and Technology, University of Tehran, Karaj, Iran  
<sup>b</sup> Control & Assessment Expert, Management of Fruit and Vegetables Organizations, Tehran Municipality, Tehran, Iran  
<sup>c</sup> Department of Environmental Engineering-Air Pollution, Graduate Faculty of Environment, University of Tehran, Tehran, Iran  
<sup>d</sup> Management of Municipal Services and Environmental Studies and Planning, Tehran Urban Research & Planning Center, Tehran Municipality, Tehran, Iran  
<sup>e</sup> Department of Civil and Environmental Engineering, Hong Kong Polytechnic University, Hung Hom, Kowloon, Hong Kong

ARTICLE INFO

Article history:
Received 1 December 2016
Received in revised form 29 January 2017
Accepted 30 January 2017
Available online 3 February 2017

Keywords:
Artificial Neural Network
Incineration
Landfill
Life cycle assessment
MSW

ABSTRACT

As the economy has improved in Iran, residents have produced more municipal solid wastes in recent decades. The various scenarios for municipal solid waste management are projected with the main purpose for reduction of environmental impact and energy production. The aim of this study is to evaluate the energy consumption and environmental impacts of incineration and landfill scenarios. The data used in this study are supplied by Waste Management Organization of Tehran Municipality, Iran. Results of the energy analysis show that 406.08 GJ (8500 t MSW)<sup>-1</sup> of energy is consumed in the process of incineration and landfill with transportation system. Most energy consumption is related to transportation. Life cycle assessment indicates that incineration leads to the reduction of detrimental factors related to toxicity as the results of electricity generation and the production of phosphate fertilizers. Besides, the rates of daily greenhouse gas emissions from incineration and landfill are estimated at 4499.07 and 92,170.30 kg CO<sub>2 eq</sub>, respectively. In this study, feed-forward back-propagation models based on Levenberg-Marquardt training algorithm are developed for predicting electricity and environmental factors against energy consumption for municipal solid waste management. An Artificial Neural Network model with 4-5-5-11 structure is selected as the best structure. Results show that, in the selected model, the amount of R<sup>2</sup> varies in the ranges of 0.948–0.999 for training, testing and validation, demonstrating excellent performance in predicting all outputs based on the input factors. Sensitivity analysis for Artificial Neural Network model indicates that transportation has the highest sensitivity in four impact categories including eutrophication, marine aquatic ecotoxicity, human toxicity and terrestrial ecotoxicity.

© 2017 Elsevier Ltd. All rights reserved.

1. Introduction

The growing waste production as a result of the increase of population, the change in social lifestyle, the development and use of products that are less biodegradable, are causing various challenges for management of Municipal Solid Waste (MSW) in different cities worldwide (Asase et al., 2009). Ruling governments and citizens have become especially conscious and apprehensive about how wastes were managed, during the past few decades (Assamoi and Lawryshyn, 2012). Apart from concerns about health and security, because of significant effects of waste management on the environment, systems of management of MSW having less universal and zonal environmental impacts are favorable (Mendes et al., 2004). A method of management of MSW especially for waste

## Page 2

that cannot be recycled is incineration. Incineration has been widely used for MSW disposal because it enables large reduction in the mass of waste and the recovery of energy. According to this point, incineration of MSW has been taken into consideration in many countries with limited space of landfill (Yang et al., 2012). Besides, ash resulting from the incineration can be used as soil coverage. The pathogens are all burned to death, and the perishable organics that produce damaging gases are completely oxidized, during the process of incineration (Li et al., 2015). The incineration power plant needs a smaller area compared with landfill sites, and thus the site selection is easier (Liu et al., 2006). On the other hand, the incineration of MSW releases ash to the atmosphere, containing a large amount of toxic heavy metal materials, such as mercury, lead, cadmium, chromium, copper, zinc, and highly toxic substances such as dioxin that pollute water, soil and air, and also leads to acid rain (Shim et al., 2003). As such, despite the evolution in technology, there are still concerns about incineration contaminating the environment and public health.

Nowadays, there is a growing interest in the simultaneous utilization of different options for source and waste management with design strategies for management policies of integrated and sustainable resource and waste. The landfill site is for the disposal of MSW by burial and is the oldest form of MSW treatment and stays so in many locations around the world. Regular landfilling is based on anaerobic demolition of waste (consisting of a set of biological processes in which organic matter is converted into biogas and dig estate by micro-organisms in the absence of oxygen (Appels et al., 2011)), uses bottom liner, top soil cover, gas and leachate collection and treatment systems. Though new systems of MSW landfill help to control harmful gases emissions and leachate from the landfill significantly, landfill system of MSW is still a serious threat to the environment due to lack of complete control of systems and the impact of these threats will remain in the environment for many years (Cherubini et al., 2009). To solve the issues caused by the landfill and for better management at the same time, landfilling can be used with other methods of waste management such as recycling, composting and incineration, etc. These methods decrease the amount of waste entering the landfill and prevent adverse effects of the use of landfills (as contaminated soil and water) that can be very profitable in terms of new materials and energy production. The energy efficiency is a major factor in the energy recovery. In order to avoid the increase of the adverse effects of incineration, the efficiency in the recovery of energy should be increased in incineration power plant. In addition to environmental hazards, improper recovery of energy will convert an incineration power plant to an energy-inefficient producer rather than becoming an alternative source for energy supply. Though improvements in combustion technology have created favorable conditions for the construction of many new MSW incineration power plants in various countries, complete analysis of the energy cycle in incineration should be performed to points of recognized high energy consumption and efforts should be made to reduce it. Energy efficiency in landfills should also be taken into consideration, whether in landfills where the gas is produced (similar to those mentioned for incineration) or landfills that are used only for burial of MSW. A general evaluation of the environmental impacts that are derived from the processes of incineration and landfilling is necessary in both qualitative and quantitative terms, while the advantages and disadvantages of incineration should be noted simultaneously. One of the most useful methods for the evaluation of potential environmental impacts is the Life Cycle Assessment (LCA), which is standardized by the international standard ISO (ISO, 2006). The LCA is a powerful tool to assess environmental aspects related to a product, process, or service by recognizing energy and materials used and emissions released to the environment. It is also an opportunity to identify ways to improve the environmental impacts (Consoli et al., 1993). Numerous studies have been published in recent years in which this tool was applied for the environmental evaluation of incineration and landfilling scenarios of MSW in different countries. For example, Tang et al. (2013) evaluated the total life cycle of a MSW incineration power plant by using the method of LCA. Besides, the sensitivity analysis was carried out to recognize the most significant impact source. The study investigated the amount of global warming, acidification, nutrient enrichment, photochemical ozone formation, soot and ashes. Allegrini et al. (2015) reviewed and assessed the environmental impacts of the MSW incineration management system with LCA and identified vital aspects thereof and they provided an improved basis to address environmental assessment of waste-to-energy systems. Borders system with the incineration plant only was included in that study and six impact categories were evaluated. Wassermann et al. (2005) studied the environmental impacts of existing landfills in comparison to landfills for incineration residues (MSWI landfills) and future landfills for residues after mechanical biological treatment (MBP landfills) based on environmental impact categories. Despite the importance of marine aquatic ecotoxicity that was stemming from landfill leachate, the pertinent factors were not examined in that study. Turconi et al. (2011) provided a quantitative evaluation from environmental performance of MSW incinerator in Italy and Denmark, using two LCA modeling tools (SimaPro and EASEWASTE). The system boundaries were extended from the entrance to the incineration plant until the final disposal of all solid residues. Their LCA results were evaluated on the basis of the important differences in the composition of waste, the operation of power plant, the management of residues and the substitution of energy.

For the cycle analysis of energy and environment, it is required to provide a model to estimate the amount of energy output and environmental impacts based on energy inputs. One of the most common modeling methods is the use of Artificial Neural Networks (ANNs). In relation to the forecasted rate of waste production by using ANN, researches were also conducted. For example: Ordóñez-Ponce et al. (2006) applied ANNs to forecast long-term generation rate of MSW and results showed high power of ANNs in the accurate prediction by taking various input variables. Dong et al. (2003) employed an ANN model to forecast the lower heating value (LHV) of MSW. Abbasi and El Hanandeh (2016) forecasted rate of MSW production by ANN for better management of MSW. Besides, Xiao et al. (2009) indicated that the modeling by ANN was suitable to forecast gasification characteristics of MSW.

About 8500 t of waste is produced in Tehran Metropolis daily, which is a serious threat to the environment and people's health. Because incineration can reduce the volume of MSW that is landfilled and thus leading to reduction of the negative impact of the landfill, incineration is a favorable treatment for MSW management in Tehran. Besides, incineration is an ideal opportunity for energy supply according to fossil energy crisis and the daily availability of MSW.

Although so far several studies in relation to LCA of incineration and landfill process have been conducted, yet energy consumption and energy efficiency in these studies were rarely investigated. Moreover, in most studies, emphases were only made on a few environmental factors. Since it is not possible to compare the results and to generalize it to different regions with differences in system boundaries, it is necessary to assess the amount of pollution emission for each area according to the system boundary and area conditions to provide a model to help to make better decisions. The aim of this study is to develop an ANN for forecasting and modeling energy cycle and the life cycle of incineration and landfilling of MSW with consideration of energy consumption in the Metropolis

## Page 3

of Tehran, Iran to provide a clear picture from MSW management for incineration and landfilling scenarios.

2. Materials and methods

2.1. Background information about the case study

Tehran Metropolis is located in 35°7'N and 51°4'E (Bidokhti and Shariepour, 2010). The annual temperature is between -10°C and 40°C, with average of 150 mm of rainfall per year and average elevation of 1200 m above sea level (Amini et al., 2014). The location of the studied area is given in Fig. 1.

8500 t of MSW are entered into the Arad Kuh center for collecting and processing daily so that 2105 t of MSW are sent for anaerobic digestion process (production of compost and electricity). 200 t of dry recyclable waste such as paper, glass, metal, etc. are separated and sorted and recycled. 200 t of MSW are burned according to the capacity of the incinerator and 5105 t of MSW are directly landfilled. The Arad Kuh incineration power plant is located at 24 km distance from the southern part of Tehran with an area of 22,600 m². The incineration power plant consists of two parallel lines of electricity generation so that the capacity of MSW consumption in this power plant is 2 t per d in total. The capacity of the power plant equals to 3 MW. The air pollution cleaning and control systems are designed in accordance with the latest standard levels and the test of pollution is carried out based on EPA 2006 standards. Since 1960, the MSW produced in Tehran have been disposed of at Arad Kuh landfill. In 2008, new trenches were excavated over the older parts of the site at depths of 12-15 m with capacity of 600,000 t of waste and the volume of 350,000 m³ (Nasrollah-Sarvaghaji, 2016). The MSW composition of Tehran is categorized as organic, paper, plastic, glass, metals, and others. These six categories are usually sufficient for general solid waste planning purposes. Waste composition is very important to decide on the selection of different MSW treatment scenarios. The MSW composition of Tehran, as compared to other regions of the world, is shown in Table 1. According to Table 1, the majority of wastes produced around the world (excluding Organization for Economic Co-operation and Development (OECD) countries) belong to organic matter. This rate in Tehran is more than the rest of the world, the reason being that MSW of Tehran is mixed and collected concurrently. But in recent years attempt has been made to separate recyclable waste such as paper, metal and plastic in some areas of Tehran, but there is still a significant difference compared to the amount of recyclable waste in the OECD countries. Thus it is significant to choose a suitable option for the treatment of waste incineration and burial in Tehran, and combined incineration and landfill is a suitable option for the treatment of wastes in Tehran.

The initial information obtained from the Recycling and Waste Management Organization of Tehran Municipality that is belonged to 90 days of Spring 2016 (March to June).

2.2. Energy flow in incineration and landfilling MSW

The evaluation of the energy cycle is the first step to obtain the amount of energy outputs and inputs relating to the review system. They are determined by multiplying the amount in standardized coefficients of energy for inputs and outputs that are involved in the incineration and landfilling process energy cycle, as presented in Table 2. The data are calculated, converted and expressed in GJ (8500 t MSW)⁻¹, eventually. In incineration and landfilling process, diesel fuel, electricity, human labor and transportation are inputs and electricity is considered as output (landfill gas is not extracted in this system).

Besides, for better analyzing energy flow in incineration and landfilling processes of MSW, energy indicators are applied. These

Fig. 1. Study region location in Iran (Tehran metropolis and its regions).

## Page 4

Table 1
The percentage composition of MSW in different parts of the world.

| Waste composition by region | Organic (%) | Paper (%) | Plastic (%) | Glass (%) | Metal (%) | Other (%) | Reference |
|-----------------------------|------------|-----------|------------|----------|----------|----------|-----------|
| Middle East and North Africa | 61         | 14        | 9          | 3        | 3        | 10       | (Daniel and Perinaz, 2012) |
| Latin American              | 54         | 16        | 12         | 4        | 2        | 12       | (Daniel and Perinaz, 2012) |
| Organization for Economic Co-operation and Development | 27 | 32 | 11 | 7 | 6 | 17 | (Daniel and Perinaz, 2012) |
| East Asia and the Pacific     | 62         | 10        | 13        | 3        | 2        | 10       | (Daniel and Perinaz, 2012) |
| South Asia                  | 50         | 4         | 7         | 1        | 1        | 37       | (Daniel and Perinaz, 2012) |
| Africa                      | 57         | 9         | 13        | 4        | 4        | 13       | (Daniel and Perinaz, 2012) |
| Eastern Europe and Central Asia | 47 | 14 | 8 | 7 | 5 | 19 | (Daniel and Perinaz, 2012) |
| Tehran                      | 73         | 8         | 5         | 3        | 1        | 10       | (Nasrollahi-Sarvaghaji, 2016) |

indicators are listed and given as follows: energy use efficiency (energy ratio), energy productivity, specific energy and net energy (Nabavi-Pelesaraei et al., 2016a):

\[
\text{Energy use efficiency} = \frac{\text{Output energy} \left( \text{GJ} (8,500 \text{ t MSW})^{-1} \right)}{\text{Total input energy} \left( \text{GJ} (8,500 \text{ t MSW})^{-1} \right)}
\]

(1)

\[
\text{Energy productivity} = \frac{\text{Electricity} \left( \text{kWh} (8,500 \text{ t MSW})^{-1} \right)}{\text{Total input energy} \left( \text{GJ} (8,500 \text{ t MSW})^{-1} \right)}
\]

(2)

\[
\text{Total input energy} \left( \text{GJ} (8,500 \text{ t MSW})^{-1} \right) = \frac{\text{Total input energy} \left( \text{GJ} (8,500 \text{ t MSW})^{-1} \right)}{\text{Electricity} \left( \text{kWh} (8,500 \text{ t MSW})^{-1} \right)}
\]

(3)

\[
\text{Net energy} = \text{Output energy} \left( \text{GJ} (8,500 \text{ t MSW})^{-1} \right) - \text{Total input energy} \left( \text{GJ} (8,500 \text{ t MSW})^{-1} \right)
\]

(4)

2.3. LCA methodology

LCA is a valuable tool for assessing and studying the performance of MSW management systems (Liamsanguan and Gheewala, 2008). ISO (2006) defines LCA as an assessment and evaluation of the inputs, outputs and the potential environmental impacts of a product system through its life cycle. The amicability of the use of LCA in the review and assessment MSW management systems can be illustrated in numerous studies (Cleary, 2009). The structure of LCA includes four separate stages that contribute to a unified approach (ISO, 2006):

(1) Goal and scope definition; (2) Life cycle inventory (LCI); (3) Life cycle impact assessment or LCIA; (4) Interpretation.

2.3.1. Goals, functional unit, and system boundary

To define the aim and scope of the study, the recommendations based on the International Reference Life Cycle Data System (ILCD) Handbook (European Commission, 2010) are applied. Accordingly, the objective of this study is to assess the environmental performance of incineration and landfilling of MSW. The goal and scope definition of LCA present the explanation of the product system in terms of the system boundaries and a functional unit (FU) (Rebitzer et al., 2004). The definition of FU is a particular problem for LCA studies of waste management options because LCA for waste management is different from LCA for other products. Whilst FU is usually defined in terms of the system's output, yet in a LCA for management of waste, FU is defined in terms of system's input. FU can be defined as the total waste generated in the defined geographical region in certain times (e.g. 1 y) (Cherubini et al., 2009). In this study, FU is chosen based on 8500 t of daily produced MSW in Tehran. The system boundary of the study (Fig. 2) covers transport of MSW to incineration power plants and landfills. Direct emissions resulting from the operations (incineration and landfilling) and indirect emissions from the process of procuring diesel fuels and electricity (produced and consumed) are both included. Emissions from the distribution of electricity from waste incineration power plants are not considered. The landfill is considered as the end of the system boundary.

2.3.2. Life cycle inventory

Each part of the process of incineration and landfill within the boundaries of the system has its specific inventory which should be created through collecting inventory data with different steps. Data for determining emissions of landfilling and leachate are obtained from the Waste Management Organization of Tehran Municipality and Ecoinvent 2.2 database. Because incineration is a new management method which is recently exploited in Iran, there is no detailed information about emissions of incineration process and generation of fly ash in incineration. But since the incinerators are built according to international standards and thus work under standard conditions, data for this part (emissions of incineration process and generation of fly ash in incineration) are extracted from the BREF Document on Waste Incineration (IPCC, 2006). The diesel consumption of trucks for collection and transportation are measured to be in average 1866.45 L daily including collection and

Table 2
Energy equivalent of inputs and output in waste management systems.

| Items | Unit | Energy equivalent (GJ unit⁻¹) | Reference |
|-------|------|-------------------------------|------------|
| A. Inputs |      |                               |            |
| 1. Human labor | h | 1.96 × 10⁻³ | (Qasemi-Kordkheili and Nabavi-Pelesaraei, 2014) |
| 2. Diesel fuel | L | 56.31 × 10⁻³ | (Singh, 2002) |
| 3. Transportation | t.km | 4.5 × 10⁻³ | (Tabatabaefar et al., 2009) |
| 4. Electricity | kWh | 11.93 × 10⁻³ | (Nabavi-Pelesaraei et al., 2014a) |
| B. Output |      |                               |            |
| 1. Electricity | kWh | 11.93 × 10⁻³ | (Nabavi-Pelesaraei et al., 2014a) |

## Page 5

Fig. 2. System boundaries of incineration and landfill scenarios of MSW management.

## Page 6

driving to the landfill located 24 km at the south of the city. The observed diesel consumption equals 0.22 L per t of waste collected and transported to the landfill. Also, the exhausting emissions from the trucks are considered. Transport, freight, lorry> 32 t is chosen from the Ecolnvent 2.2. According to the official announcement, at least 92.6% of the electricity production in Iran is fossil-fuel oriented (Rajaefiar et al., 2016). Among the fossil fuels, natural gas is the most widely used one contributing to 78% of fossil fuels used for the generation of electricity in the country (Kouchaki-Penchah et al., 2016). Data related to the lifecycle of electricity production from natural gas are extracted from the Ecolnvent 2.2 database. In the process of incineration and landfilling, diesel fuel is used by tractors, grinders, front end loaders, trucks, ignition and compression surface landfill. Direct emissions from the combustion of diesel fuel into the air from all phases (transportation, incineration and landfill) are calculated by the amount of the consumed energy of diesel fuel based on Ecolnvent 2.2 database. Values of different emission factors applied in this study are taken from data provided by Khoshnevisan et al. (2014), as presented in Table 3.

2.3.3. Life cycle impact assessment

LCIA is processed and interpreted with results of LCI in terms of environmental impacts. Several methods are developed for impact assessment, such as Eco-indicator 99, EPS2000 method, and CML method. CML 2 baseline 2000 V2/world, developed by the Centre for Environmental Studies (Guineé et al., 2001), is chosen and ten environmental impact categories are included in this study. The impact categories and their measurement units are listed as follows: Abiotic depletion (AD) potential, acidification (AC) potential, eutrophication (EP) potential, global warming potential (GWP) for time horizon of 100 y, ozone layer depletion (OLD) potential, human toxicity (HT) potential, freshwater aquatic ecotoxicity (FE) potential, marine aquatic ecotoxicity (ME) potential, terrestrial ecotoxicity (TE) potential and photochemical oxidation (PO) potential.

2.4. Cumulative exergy demand (CExD)

Exergy is defined as the maximum work (i.e., useful energy) that can be gained when a system is brought into balance with the reference environment. It has the same unit as energy, viz., Joules. Exergy is used in the entire real activities in proportion to the entropy being produced. Exergy applies to both energy carriers and non-energetic materials. The exergy of a source expresses the minimal work required to form the source.

The CExD expresses the sum of exergy of all the natural sources needed to offer a product. It can be assessed by the natural resources exergy values. The definition of CExD is the same as that of the cumulative energy demand. However, exergy represents both quantity and quality, instead of energy which is applied to determine depletion of natural resource (Sun et al., 2015). In many cases, methods of exergy analysis are from the viewpoint of life-cycle, quantifying the cumulated exergy utilization of a product or process from “cradle to grave”. It is alike LCA. In fact, analysis of exergy can be part of LCA, representing a way for LCIA of the consumption of resources (Dewulf et al., 2007).

2.5. Artificial Neural Networks

In this study, ANNs with Levenberg–Marquardt learning algorithm is used to model and predict the amount of electricity generated and the rate of emissions of environmental indicators. The feed-forward back-propagation algorithm is employed to speed up the condition of convergence.

70% of the total data is selected as the training data and the remaining data are selected for testing and validation. Human labor, electricity, diesel fuel, and transportation are selected as model inputs and the amount of ten environmental impact categories and the generated electricity are considered as model outputs. The trial-and-error approach is applied. All input and output data are normalized in the range of 0–1.

The error function in the neural network is defined by the following equation (Kiani et al., 2010):

\[
E = \frac{1}{p} \sum_p \sum_k \left( t_{pk} - z_{pk} \right)^2 \tag{5}
\]

where ‘p’ is the index of the p training pairs of vectors, ‘k’ is the index of element in the output vector, ‘\(z_{pk}\)’ is the kth element of the output vector when pattern p represents input to the network and ‘\(t_{pk}\)’ is the kth element of the pth desired pattern vector.

The root mean square error (RMSE), coefficient of determination (R²) and mean absolute percentage error (MAPE) between the ANN predicted data and the real data are used for evaluation of the quality of the developed models (Nabavi-Pelesaraei et al., 2014b):

\[
\text{RMSE} = \sqrt{\frac{1}{n} \sum_i^1 (t_i - z_i)^2} \tag{6}
\]

\[
R^2 = 1 - \left( \frac{\sum_{i=1}^n (t_i - z_i)^2}{\sum_{i=1}^n t_i^2} \right) \tag{7}
\]

\[
\text{MAPE} = \frac{1}{n} \sum_{t=1}^n \left( \frac{|(t_i - z_i)|}{z_i} \times 100 \right) \tag{8}
\]

where ‘\(t_i\)’ and ‘\(z_i\)’ are the predicted and actual output, and ‘\(n\)’ is the number of points in the data set.

Inputs for the selected ANN are chosen and ranked by a sensitivity analysis with equations as shown in the following (Nabavi-Pelesaraei et al., 2016b):

## Page 7

Table 5 Amounts of energy inputs and output in incineration and landfill scenarios of waste management for 8500 t MSW.

| Items                  | Incineration and landfill systems | Landfill (GJ) |
|-----------------------|----------------------------------|--------------|
|                       | Transportation (GJ)                  |              |
| A. Inputs             |                                  |              |
| 1. Human labor        | 0.19                              | 0.88         |
| 2. Diesel fuel        | 105.10                             | 4.53         |
| 3. Transportation     | 121.73                             | 1.76         |
| 4. Electricity        | —                                | 5.04         |
| Total energy input    | 227.02                            | 12.21        |
| B. Output             |                                  |              |
| 1. Electricity        | —                                | 45.66        |

3. Results and discussion

3.1. Input-output energy flow

Before analyzing the energy flow, it is necessary to determine the amount of consumption of each input and the subsequent production rate of each output. In this study, inputs on the three sectors of transport, incineration and landfill are consumed, as shown in Table 4 for the amount of consumption of each input per 8500 t of daily produced MSW.

By multiplying the amount of consumption inputs in standardized coefficients of energy (Table 2), the amount of energy equivalent to each input in each section is calculated and is shown in Table 5. For this amount of the consumption energy, electrical energy is generated in the incineration process.

Based on results obtained in the strategy of incineration and landfill together 406.08 GJ (8500 t MSW)\(^{-1}\) of energy is consumed and that 80.27% is related to transportation of waste to incineration and landfill sites and transportation of waste inside site. This result shows that for energy efficiency in this process, attention should be focused on providing solutions that will lead to a reduction in fuel consumption in the transportation process, especially. The total value of energy inputs in within the site of the incineration and landfill is 179.06 GJ (8500 t MSW)\(^{-1}\) and the share of incineration is about 6.82%. Moreover, the energy consumption in the total process leads to the production of 45.66 GJ (8500 t MSW)\(^{-1}\) energy output.

Fig. 3 shows the share of each energy input in incineration and landfill processes. In carrying out both processes, the lowest energy input belongs to human labor which indicates that MSW management system in this scenario is largely mechanized so that additional saving in human labor energy can prevent from damage that may be caused to the health of human labor. In the incineration, electricity (41%) is the largest share and diesel fuel (37%) is in second place. However, in landfills, more than half of the energy consumed is owned by the transport (58%) and electricity is the next in the rank (29%). In general, in incineration and landfill processes for waste management, electricity consumption has an important place. With some consumption electricity generated in incineration power plant for this scenario, energy losses in transmission and distribution sectors can be greatly reduced and as a result energy efficiency can be higher.

Energy indicators for incineration scenario under more detailed analysis of the flow of energy are shown in Table 6. The ratio of energy in the process is calculated to be 3.77, which indicates that the production of electricity from the incineration is efficient in terms of energy flow. Yet, with the increase in the production of electricity with prospective modern and efficient systems and methods, this ratio can be further increased. Based on results listed in Table 6, currently, for each 1.99 t of production output in the incineration, 1 GJ of energy is consumed and, as mentioned, by using better methods and systems, the rate of production can be increased.

3.2. Interpretation of LCA results

Results of LCA carried out by SimaPro V8.0.3.14 software are presented in Table 7 for this study in two parts, namely, incineration and landfill for 10 impact categories based on 8500 t of MSW. Besides, the contribution of inputs to environmental impact categories based on incineration and landfill scenarios of the MSW management in Tehran Municipality, Iran are shown in Fig. 4. Analysis of impact categories are as follows.

3.2.1. Indicators related to toxicity

Toxicity assessment with LCA method is widely used to evaluate landfill leachate toxicity. The leachate can help to increase the potential toxic compounds in groundwater and surface water (Kjeldsen et al., 2002). LCA results show that 18,451,896.9 kg 1,4-DB eq. ME, 32,598.03 kg 1,4-DB eq. HT, 6112.23 kg 1,4-DB eq. FE and 88.55 kg 1,4-DB eq. TE are generated by the incineration and landfill

## Page 8

Table 6
Energy indices of incineration scenario of waste management in Tehran Municipality, Iran.

| Items                  | Unit | Incineration system |
|------------------------|------|---------------------|
| Energy use efficiency | -    | 3.77                |
| Energy productivity    | t GJ⁻¹ | 1.99                |
| Specific energy       | GJ t⁻¹ | 0.51                |
| Net energy gain        | GJ (8500 t MSW)⁻¹ | 33.45 |

Table 7
Values of the environmental impact of incineration and landfill scenarios per 8500 MSW daily.

| Impact categories | Measurement units | Incineration system | Landfill system |
|---------------------|-------------------|----------------------|----------------|
| AD                  | kg Sb eq.         | 51.25                | 927.99          |
| AC                  | kg SO₂ eq.        | 56.81                | 927.18          |
| EP                  | kg PO⁻³ ⁴ eq.     | 21.43                | 327.91          |
| GWP                 | kg CO₂ eq.        | 4499.07               | 92,170.30        |
| OLD                 | kg CFC11 eq.     | 0.00063              | 0.00891         |
| HT                  | kg 1,4-DB eq.    | 1310.43              | 31,287.6        |
| FE                  | kg 1,4-DB eq.    | 188.03               | 5924.20         |
| ME                  | kg 1,4-DB eq.    | 646,531.17           | 17,805,365.73   |
| TE                  | kg 1,4-DB eq.    | 2.02                 | 86.53           |
| PO                  | kg C₂H₄ eq.     | 0.47                 | 13.63           |

in total according to system boundaries and FU. As seen in Fig. 4, the most important factors in creating this index are transportation and diesel fuel consumption, according to the border defined for the system. For this reason, attempt should be made to avoid this as much as possible from landfill or other scenarios combined with the landfill for reduction from toxic effects. Furthermore, Fig. 4 shows incineration results in preventing the release of toxic factors partly, mainly because of electricity generation and phosphate fertilizer.

3.2.2. Global warming
In this study, the rate of greenhouse gas (GHG) produced daily from incineration and landfill is estimated at 4499.07 and 92,170.30 kg CO₂ eq. In the incineration and landfill scenarios, transportation is the most effective factor. It should be noted that contributing factor in GHG emissions is associated with landfill gas emissions. As mentioned, GHG emissions from landfill is unstoppable even with advances in technology, yet the release of methane into the atmosphere can be halted via the extraction of methane gas. However, in the center for Waste Management under study, landfill gas extraction is not performed and landfill gas is directly released into the environment. It is recommended that landfill is equipped with gas extraction equipment in order to reduce GHG emissions, thus increasing energy efficiency in this waste management system for the significant production of energy. In a similar study, Mendes et al. (2004) reported that landfilling (with 50% methane recovery) led to the release of 900 kg CO₂ eq. t⁻¹ MSW in Sao Paulo city, Brazil. Also, Hong et al. (2010) reported landfilling accompanied with 12.2% recovery of methane gas for production of electricity led to release of 1520 kg CO₂ eq. t⁻¹ MSW in China. Yay (2015) showed that incineration and landfill scenario led to the release of 346 kg CO₂ eq. t⁻¹ MSW while the landfill scenario without recovery of methane gas caused the release of 1840 kg CO₂ eq. t⁻¹ MSW in Sakarya, Turkey. Though modern landfills can enthrall some of their methane emissions, yet considerable quantities are fleeing into the atmosphere. Besides, despite new waste incineration technologies are defined as 'clean and green', they have considerable GHG emissions.

3.2.3. Abiotic depletion
The rate of AD impact category is 51.25 kg Sb eq. for incineration system and 927.99 kg Sb eq. for landfill system and the main contribution belongs to diesel fuel (more than 50%) for both systems. In another study, this indicator was calculated to be 9.93E-6 kg Sb eq. per t of MSW in incineration and landfill scenarios (Yay, 2015). Comparison between the present study and Yay (2015)'s research shows that, in the MSW management in Iran, enough attention is not paid to the use of fossil fuels and too much fossil resources is discharged (due to the oil-rich country and lack of pattern of energy in the MSW management process).

3.2.4. Eutrophication
Given that leaching in landfills can carry waste nutrients such as phosphate, and can then transfer them to water resources, landfilling in common scenarios of waste management, can be one of the most risk management practices in terms of the increase in this index. In Fig. 4, it is shown that, in incineration power plants, incineration processes has the greatest impact on the generation of EP, because of the production of phosphate fertilizer, and the prevention from emissions can change to a certain extent (10%). Preventing leachate with different methods and also avoiding incomplete combustion and NOₓ emissions to a large extent can control the index on incineration and landfill scenarios.

## Page 9

### 3.2.5. Acidification

This index is considered as the indicator of climate change. The main acidifying contaminants are \(SO_2\), \(NO_x\), HCl and \(NH_3\). These combinations may be oxidized and then reshaped in acids (sulfuric acids, nitric acid). As shown in Table 7, the values of AC of MSW are 56.81 kg \(SO_2\) eq. for incineration and 927.18 kg \(SO_2\) eq. for landfill, respectively per 8500 t of MSW. In this scenario, the extraction of electricity from MSW leads to the prevention of about 10% in the release of this environmental indicator, because of electricity production and phosphate fertilizer. Yay (2015) calculated AC for incineration and landfill scenario to be 0.414 kg \(SO_2\) eq. per t of MSW.

### 3.2.6. Ozone layer depletion

Ozone layer depletion is one of the most environmental problems and one of the prime reasons of global warming. The most important reason for ozone layer depletion is the production and emission of chlorofluorocarbons (CFCs). OLD was calculated to be 0.00063 kg CFC11 eq. for incineration and 0.00891 kg CFC11 eq. for landfill per 8500 t MSW and diesel fuel had the most impact (Fahey and Hegglin, 2010). Yay (2015) indicated that, in the incineration and landfill process, the corresponding value was 5.4E-7 kg CFC11 eq. per t of MSW.

### 3.2.7. Photochemical oxidation

Photochemical oxidation is secondary in air pollution. The amount of PO are calculated to be 0.47 kg \(C_2H_4\) eq. for incineration and 13.63 kg \(C_2H_4\) eq. for landfill, respectively per 8500 t of MSW. Diesel fuel has the greatest impact on photochemical oxidation in both sections of scenarios (40% in incineration and 80% in landfill). This is due to incomplete combustion, and emissions of \(NO_x\) and volatile organic compounds (VOCs). Besides, landfilling process is effective on PO as results of methane emissions. This is because of the existence of PO factors in air pollution resulting from the incomplete combustion of diesel fuel. Electricity and phosphate fertilizer generated from incineration result in the reduction of the spread PO impact category (40%).

It can be observed that, in order to reduce emissions of this factor, consideration should be made to reduce the use of diesel fuel, to increase the efficiency of electricity generation and to attain more extraction of phosphate fertilizer simultaneously.

Besides, a general comparison is carried out to compare results of the environmental assessment of incinerator in Tehran and elsewhere in the world. Energy recovery in Denmark has a huge

## Page 10

Table 8The results of energy forms calculated by CExD method of LCA.

| Items                                                                 | Measurement units                  | Incineration system | Landfill system |
|------------------------------------------------------------------------|-----------------------------------|----------------------|----------------|
| 1. Non-renewable, fossil                                    | MJ (8500 t MSW)⁻¹                   | 117,411.77           | 2,001,444.66   |
| 2. Renewable, potential                                    | MJ (8500 t MSW)⁻¹                   | 0.72                 | 6.88            |
| 3. Renewable, water                                        | MJ (8500 t MSW)⁻¹                   | 40.89                | 392.17          |
| 4. Non-renewable, metals                                   | MJ (8500 t MSW)⁻¹                   | 639.01               | 15,446.7        |
| 5. Non-renewable, minerals                                 | MJ (8500 t MSW)⁻¹                   | -2966.32             | 4996.485        |

impact on the reduction of GWP. The rate of decline was about 2.5 times the amount of carbon dioxide equivalent released from incinerators (Turconi et al., 2011). In Italy, the reduction in GWP caused by the recovery of energy was about equal to GWP caused by incineration process (emissions from stack) (Turconi et al., 2011). In Turkey, the amount of reduction in carbon dioxide equivalent caused by incineration and landfill (346 kg \( \text{CO}_2 \text{ eq} \)) compared to landfill (1840 kg \( \text{CO}_2 \text{ eq} \)) was very high (Yay, 2015). In this study, incineration leads to a reduction in carbon dioxide equivalent but compared to the abovementioned studies, the amount of this reduction is relatively less (20% reduction). OLD in Denmark (Turconi et al., 2011), Italy (Turconi et al., 2011) and Turkey (Yay, 2015) are drastically reduced resulting from energy recovery while the reduction of OLD resulting from energy recovery in Tehran is very low. The main reason for these differences can be attributed to different technologies for energy recovery, geographical conditions and the variations in the types of material and moisture of MSW. Changes in the design of the incinerator

Incineration system

Landfill system

Fig. 5. Contribution of inputs to consumption of energy forms in incineration and landfill scenarios based on CExD.

## Page 11

Table 9The results of different arrangement of models.

| Topologies | Items | Statistics indices | Electricity | AD | AC | EP | GWP | OLD | HT | FE | ME | TE | PO |
|-------------|-------|-------------------|------------|----|----|----|-----|-----|-----|-----|-----|-----|-----|
| 4-5-5-11    | Train | \(R^2\) | 0.992 | 0.968 | 0.998 | 0.961 | 0.999 | 0.971 | 0.962 | 0.972 | 0.949 | 0.962 | 0.950 |
|             |       | RMSE | 0.175 | 0.181 | 0.201 | 0.122 | 0.161 | 0.195 | 0.194 | 0.191 | 0.132 | 0.094 | 0.135 |
|             |       | MAPE | 0.010 | 0.009 | 0.009 | 0.007 | 0.008 | 0.008 | 0.007 | 0.006 | 0.007 | 0.003 | 0.008 |
| Test        | \(R^2\) | 0.948 | 1.000 | 0.973 | 0.948 | 0.987 | 0.982 | 0.950 | 0.956 | 0.959 | 0.973 | 0.968 |
|             |       | RMSE | 0.169 | 0.219 | 0.213 | 0.194 | 0.098 | 0.202 | 0.186 | 0.198 | 0.102 | 0.184 | 0.192 |
|             |       | MAPE | 0.004 | 0.004 | 0.008 | 0.009 | 0.006 | 0.006 | 0.009 | 0.007 | 0.006 | 0.004 | 0.009 |
| Validation   | \(R^2\) | 0.976 | 0.979 | 0.948 | 0.989 | 0.975 | 1.000 | 0.988 | 0.999 | 0.978 | 0.998 | 0.999 | 0.996 |
|             |       | RMSE | 0.212 | 0.213 | 0.195 | 0.197 | 0.104 | 0.220 | 0.129 | 0.150 | 0.221 | 0.093 | 0.107 |
|             |       | MAPE | 0.004 | 0.007 | 0.007 | 0.007 | 0.007 | 0.006 | 0.008 | 0.003 | 0.010 | 0.008 | 0.010 |
| 4-7-5-11    | Train | \(R^2\) | 0.818 | 0.813 | 0.772 | 0.779 | 0.897 | 0.886 | 0.792 | 0.805 | 0.836 | 0.759 | 0.871 |
|             |       | RMSE | 0.231 | 0.185 | 0.410 | 0.236 | 0.193 | 0.308 | 0.253 | 0.255 | 0.392 | 0.226 | 0.301 |
|             |       | MAPE | 0.021 | 0.019 | 0.014 | 0.011 | 0.015 | 0.010 | 0.017 | 0.019 | 0.018 | 0.014 | 0.014 |
| Test        | \(R^2\) | 0.893 | 0.798 | 0.812 | 0.820 | 0.868 | 0.774 | 0.816 | 0.766 | 0.830 | 0.833 | 0.815 |
|             |       | RMSE | 0.174 | 0.244 | 0.183 | 0.223 | 0.238 | 0.311 | 0.276 | 0.253 | 0.419 | 0.251 | 0.273 |
|             |       | MAPE | 0.009 | 0.013 | 0.011 | 0.013 | 0.020 | 0.017 | 0.012 | 0.019 | 0.010 | 0.014 |
| Validation   | \(R^2\) | 0.798 | 0.878 | 0.866 | 0.782 | 0.785 | 0.767 | 0.773 | 0.829 | 0.822 | 0.808 | 0.780 |
|             |       | RMSE | 0.210 | 0.220 | 0.236 | 0.203 | 0.191 | 0.178 | 0.289 | 0.170 | 0.243 | 0.274 | 0.369 |
|             |       | MAPE | 0.020 | 0.019 | 0.014 | 0.012 | 0.014 | 0.021 | 0.018 | 0.018 | 0.019 | 0.012 | 0.014 |
| 4-10-11     | Train | \(R^2\) | 0.881 | 0.780 | 0.870 | 0.847 | 0.887 | 0.888 | 0.827 | 0.811 | 0.807 | 0.801 | 0.756 |
|             |       | RMSE | 0.255 | 0.276 | 0.293 | 0.283 | 0.306 | 0.161 | 0.256 | 0.374 | 0.210 | 0.248 | 0.238 |
|             |       | MAPE | 0.019 | 0.019 | 0.017 | 0.014 | 0.009 | 0.017 | 0.015 | 0.019 | 0.012 | 0.018 | 0.013 |
| Test        | \(R^2\) | 0.875 | 0.805 | 0.809 | 0.869 | 0.813 | 0.779 | 0.871 | 0.867 | 0.809 | 0.811 | 0.804 |
|             |       | RMSE | 0.230 | 0.209 | 0.354 | 0.161 | 0.404 | 0.232 | 0.264 | 0.169 | 0.386 | 0.419 | 0.407 |
|             |       | MAPE | 0.011 | 0.013 | 0.010 | 0.011 | 0.021 | 0.009 | 0.012 | 0.009 | 0.013 | 0.018 | 0.019 |
| Validation   | \(R^2\) | 0.854 | 0.817 | 0.806 | 0.862 | 0.865 | 0.856 | 0.895 | 0.857 | 0.874 | 0.891 | 0.873 |
|             |       | RMSE | 0.227 | 0.374 | 0.230 | 0.321 | 0.219 | 0.198 | 0.407 | 0.365 | 0.250 | 0.316 | 0.214 |
|             |       | MAPE | 0.017 | 0.018 | 0.017 | 0.013 | 0.009 | 0.019 | 0.014 | 0.021 | 0.013 | 0.019 | 0.018 |
| 4-6-6-11    | Train | \(R^2\) | 0.879 | 0.866 | 0.890 | 0.870 | 0.891 | 0.854 | 0.882 | 0.776 | 0.839 | 0.812 | 0.779 |
|             |       | RMSE | 0.169 | 0.166 | 0.300 | 0.243 | 0.381 | 0.258 | 0.229 | 0.161 | 0.299 | 0.167 | 0.294 |
|             |       | MAPE | 0.019 | 0.020 | 0.015 | 0.009 | 0.009 | 0.018 | 0.011 | 0.021 | 0.021 | 0.015 | 0.012 |
| Test        | \(R^2\) | 0.765 | 0.825 | 0.786 | 0.791 |

## Page 12

selected model, \( R^2 \) and mean absolute relative error (MARE) for testing was 0.648 and 2.17%. The structure of the selected ANN was (13-16-1). Pandey et al. (2016) indicated that the predictive performance of ANN models matched well with the actual data. Statistical indices were estimated to be excellent for the trained ANN models (with \( R^2 = 98\% \) for single layer and \( R^2 = 99\% \) for double layer and MSE was also found to be small enough).

3.5. Sensitivity analysis

The effects of input parameters on the outputs are studied by using sensitivity analysis. The sensitivity factors for input parameters are given in Table 10. Results of sensitivity analysis demonstrate that human labor has less impacts on electricity generation while the greatest impact for this output belongs to the consumption of electricity. Moreover, human labor has the least effect on ME and diesel fuel has the greatest impact on GWP. Transportation has the highest sensitivity amongst the four impact categories (EP, ME, HT and TE), while electricity has the least rate sensitivity amongst the four impact categories (AC, EP, GWP and PO).

4. Discussions and conclusions

This study is carried out to assess the life cycle and energy cycle process of incineration and landfill of MSW in the metropolis of Tehran in Iran. Based on results, the total energy consumption from transportation of waste to the site until the end of landfill step is 406.08 GJ (8500 t MSW) \(^{-1}\). The largest share in the energy consumption belongs to transportation before incineration and landfill processes. As such, it is necessary to review the process of transportation, both off-site and within the site. The use of less fuel, the use of fuel-efficient trucks and machines for transportation, the selection of shorter distances and also the use of alternative systems of transport trucks can reduce energy consumption in this sector. With this amount of energy consumption, 45.66 GJ (8500 t

## Page 13

MSW) \(^{-1}\) of energy in the form of electricity is generated from incineration power plants. The ratio of energy in incineration power plants is estimated to be 3.77, which demonstrates energy efficiency in the production of electricity from incineration.

Although comparison of LCA studies is quite difficult because of different selection system boundaries as well as functions, yet this study is compared with previous studies for more environmental performance evaluations, and can provide more complete results than previous studies. LCA results indicate that the production of electricity from MSW results in the reduction of the release of the majority of impact categories, especially FE and ME. In addition to electricity generation, incineration leads to the production of phosphate fertilizer, and by generating this material, the release of TE and FE can be reduced in a corresponding manner. It can be concluded that the incineration process can be of assistance in reducing the release of toxic factors, resulting from the prevention of leaching of the buried or abandoned toxic wastes. Factors affecting the emissions from landfill scenario are mainly transportation, fossil fuels and landfill. This problem can be largely overcome via the extraction of methane generated from the waste since methane gas is an important factor causing environmental pollution, global warming and acidification, etc. Besides, the extraction of this gas can be used as an alternative fuel to fossil fuel, leading to the reduction of adverse effects of the use of fossil fuels and combustion problems. Evaluation results indicate that, although the use of the incineration of MSW can lead to the reduction of the volume of wastes and also some of the environmental indicators, yet landfilling all wastes are preferred financially. On the other hand, Tehran's landfill technology does not totally prevent leachate percolation to water and soil. So municipalities have to follow better landfill design and also implement gas extraction from landfill, along with providing patterns to reduce costs in the construction of waste incineration power plants as well as reducing the cost of extracting electricity from waste incineration. Another important point is to determine the composition of the waste. The types of waste to be burned have a major role in the emission amount. By identifying wastes, the burning of which will lead to increased environmental pollution, and then separating them can be an environmentally friendly approach for incineration power plants. The changes should be included in future studies to improve the completeness of the analysis. Furthermore, this study considers electricity as the only form of energy recovery for simplification purpose. However, the effects of other forms of energy recovery systems, such as combined heat and power, should be further explored. Besides, landfill capacity is a significant parameter that is not included in this study, but should be considered in future studies. It is assumed that the landfill is able to handle all the remaining generated waste irrespective of the residential and industrial waste generation volume. In reality, an increase in waste generation will reduce the life of the landfill dramatically and will cause additional financial expenditure. Under this scenario, the incineration can become an economical and practical option. In this study, an ANN model is developed to predict the generation of electricity and environmental indicators for better management of wastes. An ANN model with 4-5-5-11 structure is chosen as the best model for the prediction. The performance of the model is determined to be very good as evidenced by very good statistical indicators ( \(R^2\) is in the ranges of 0.949-0.999 for training, 0.948 to 1 for testing and 0.948 to 1 for validation; RMSE is in the ranges of 0.094-0.201 for training, 0.098 to 0.219 for testing and 0.093 to 0.221 for validation).

**Acknowledgment**

The authors would like to express their gratitude to staff of Recycling and Waste Management Organization of Tehran Municipality to cooperate in collecting data.

**References**

Abbasi, M., El Hanandeh, A., 2016. Forecasting municipal solid waste generation using artificial intelligence modelling approaches. Waste Manag. 56, 13-22.  
Allegrini, E., Vadenbo, C., Boldrin, A., Astrup, T.F., 2015. Life cycle assessment of resource recovery from municipal solid waste incineration bottom ash. J. Environ. Manag. 151, 132-143.  
Amini, H., Taghavi-Shahri, S.M., Henderson, S.B., Naddafi, K., Nabizadeh, R., Yunesian, M., 2014. Land use regression models to estimate the annual and seasonal spatial variability of sulfur dioxide and particulate matter in Tehran. Iran. Sci. Total Environ. 488, 343-353.  
Appels, L., Lauwers, J., Degrève, J., Helsen, L., Lievens, B., Willems, K., Dewil, R., 2011. Anaerobic digestion in global bio-energy production: potential and research challenges. Renew. Sust. Energy Rev. 15 (9), 4295-4301.  
Asase, M., Yanful, E.K., Mensah, M., Stanford, J., Amponsah, S., 2009. Comparison of municipal solid waste management systems in Canada and Ghana: a case study of the cities of London, Ontario, and Kumasi, Ghana. Waste Manag. 29 (10), 2779-2786.  
Assamoi, B., Lawryshyn, Y., 2012. The environmental comparison of landfilling vs. incineration of MSW accounting for waste diversion. Waste Manag. 32 (5), 1019-1030.  
Bidokhti, A., Shariepour, Z., 2010. Upper air meteorological conditions of acute air pollution episodes (case study: Tehran). J. Environ. Stud. 35 (52), 1-3.  
Cherubini, F., Bargigli, S., Ulgiati, S., 2009. Life cycle assessment (LCA) of waste management strategies: landfilling, sorting plant and incineration. Energy 34 (12), 2116-2123.  
Cleary, J., 2009. Life cycle assessments of municipal solid waste management systems: a comparative analysis of selected peer-reviewed literature. Environ. Int. 35 (8), 1256-1266.  
Consoli, F., Boustead, I., Fava, J., Franklin, W., Jensen, A., de Oude, N., Parish, R., Postlethwaite, D., Quay, B., Seguin, J., Vignon, B., 1993. Guidelines for Life-cycle Assessment: a Code of Practice. SETAC, Portugal.  
Daniel, H., Perinaz, B.T., 2012. What a waste: a global review of solid waste management. In: Urban Development Series Knowledge Paper. The world Bank, Washington, USA.  
Dewulf, J., Bosch, M.E., Meester, B.D., Vorst, G.V.D., Langenhove, H.V., Hellweg, S., Huijbregts, M.A., 2007. Cumulative exergy extraction from the natural environment (CEENE): a comprehensive life cycle impact assessment method for resource accounting. Environ. Sci. Technol. 41 (24), 8477-8483.  
Dong, C., Jin, B., Li, D., 2003. Predicting the heating value of MSW with a feed forward neural network. Waste Manag. 23 (2), 103-106.  
European Commission, 2010. In: International Reference Life Cycle Data System (ILCD) Handbook. General Guide for Life Cycle Assessment—detailed Guidance, first ed. European Commission—Joint Research Centre—Institute for Environment and Sustainability, Italy.  
Fahey, D.W., Hegglin, M.I., 2010. Twenty Questions and Answers about the Ozone Layer: 2010 Update. Scientific Assessment of Ozone Depletion, Geneva, Switzerland.  
Guinée, J.B., Huppes, G., Heijungs, R., 2001. Developing an LCA guide for decision support. Environ. Manag. Health 12 (3), 301-311.  
Hong, J., Li, X., Zhaojie, C., 2010. Life cycle assessment of four municipal solid waste management scenarios in China. Waste Manag. 30 (11), 2362-2369.  
IPCC, 2006. Reference Document on Waste Incineration. European Commission, Hungary.  
ISO, 2006. ISO 14044: Environmental Management -Life Cycle Assessment- Requirements and Guidelines. International Organisation for Standardisation, Geneva, Switzerland.  
Khoshevisan, B., Rafiee, S., Omid, M., Mousazadeh, H., Clark, S., 2014. Environmental impact assessment of tomato and cucumber cultivation in greenhouses using life cycle assessment and adaptive neuro-fuzzy inference system. J. Clean. Prod. 73, 183-192.  
Kiani, M.K.D., Ghobadian, B., Tavakoli, T., Nikbakht, A.M., Najafi, G., 2010. Application of artificial neural networks for the prediction of performance and exhaust emissions in SI engine using ethanol-gasoline blends. Energy 35 (1), 65-69.  
Kjeldsen, P., Barlaz, M.A., Rooker, A.P., Baun, A., Ledin, A., Christensen, T.H., 2002. Present and long-term composition of MSW landfill leachate: a review. Crit. Rev. Environ. Sci. Tecnol. 32 (4), 297-336.  
Kouchaki

## Page 14

impact of incineration and landfilling in São Paulo City as determined by LCA. 
Resour. Conserv. Recycl 41 (1), 47–63. 
Nabavi-Pelesaraei, A., Abdi, R., Rafiee, S., Mobtaker, H.G., 2014a. Optimization of energy required and greenhouse gas emissions analysis for orange producers using data envelopment analysis approach. J. Clean. Prod. 65, 311–317. 
Nabavi-Pelesaraei, A., Kouchaki-Penchah, H., Amid, S., 2014b. Modeling and optimization of CO₂ emissions for tangerine production using artificial neural networks and data envelopment analysis. Int. J. Biosci. 4 (7), 148–158. 
Nabavi-Pelesaraei, A., Hosseinzadeh-Bandbafha, H., Qasemi-Kordkheili, P., Kouchaki-Penchah, H., Riahi-Dorcheh, F., 2016a. Applying optimization techniques to improve of energy efficiency and GHG (greenhouse gas) emissions of wheat production. Energy 103, 672–678. 
Nabavi-Pelesaraei, A., Rafiee, S., Hosseinzadeh-Bandbafha, H., Shamshirband, S., 2016b. Modeling energy consumption and greenhouse gas emissions for kiwifruit production using artificial neural networks. J. Clean. Prod. 133, 924–931. 
Nasrollahi-Sarvaghaji, S., 2016. Feasibility and Study to Estimate the Minimum Cost and Emission of Environmental Pollutants from Disposal of Municipal Solid Waste with Composting Method by Using Operations Research Techniques in Tehran. M.Sc. thesis. Faculty of Agricultural Engineering and Technology, University of Tehran, Karaj, Iran. 
Ordónez-Ponce, E., Samarasinghe, S., Torgerson, L., 2006. Artificial neural networks for assessing waste generation factors and forecasting waste generation: a case study of Chile. J. Solid Waste Tec. Manag. 32 (3), 167–184. 
Pandey, D.S., Das, S., Pan, I., Leahy, J.J., Kwapinski, W., 2016. Artificial neural network based modelling approach for municipal solid waste gasification in a fluidized bed reactor. Waste Manag. 58, 202–213. 
Qasemi-Kordkheili, P., Nabavi-Pelesaraei, A., 2014. Optimization of energy required and potential of greenhouse gas emissions reductions for nectarine production using data envelopment analysis approach. Int. J. Energy. Environ. 5 (2), 207–218. 
Rajaefar, M.A., Akram, A., Ghobadian, B., Rafiee, S., Heijungs, R., Tabatabaei, M., 2016. Environmental impact assessment of olive pomace oil biodiesel production and consumption: a comparative lifecycle assessment. Energy 106, 87–102. 
Rebitzer, G., Ekvall, T., Frischknecht, R., Hunkeler, D., Norris, G., Rydberg, T., Pennington, D.W., 2004. Life cycle assessment: Part 1: framework, goal and scope definition, inventory analysis, and applications. Environ. Int. 30 (5), 701–720. 
Shahabi, H., Khezri, S., Ahmad, B.B., Zabihi, H., 2012. Application of artificial neural network in prediction of municipal solid waste generation (Case study: Saqqez City in Kurdistan Province). World Appl. Sci. J. 20 (2), 336–343. 
Shim, Y.S., Kim, Y.K., Kong, S.H., Rhee, S.W., Lee, W.K., 2003. The adsorption characteristics of heavy metals by various particle sizes of MSWI bottom ash. Waste Manag. 23 (9), 851–857. 
Singh, J.M., 2002. On Farm Energy Use Pattern in Different Cropping Systems in Haryana, India. Master of Science. International Institute of Management, University of Flensburg, Germany. 
Sun, B., Nie, Z., Gao, F., Liu, Y., Wang, Z., Gong, X., 2015. Cumulative energy demand analysis of the primary aluminum produced in China and its natural resource-saving potential in transportation. Int. J. Life Cycle Assess. 20 (8), 1048–1060. 
Tabatabaeefar, A., Emamzadeh, H., Varnamkhatsi, M.G., Rahimizadeh, R., Karimi, M., 2009. Comparison of energy of tillage systems in wheat production. Energy 34 (1), 41–45. 
Tang, Y., Ma, X., Lai, Z., Chen, Y., 2013. Energy analysis and environmental impacts of a MSW oxy-fuel incineration power plant in China. Energy Pol. 60, 132–141. 
Turconi, R., Butera, S., Boldrin, A., Grosso, M., Rigamonti, L., Astrup, T., 2011. Life cycle assessment of waste incineration in Denmark and Italy using two LCA models. Waste Manag. 29, 78–90. 
Wassermann, G., Binner, E., Mostbauer, P., Salhofer, S., 2005. Environmental relevance of landfills depending on different waste management strategies. In: Proceedings of Sardinia 2005, Tenth International Waste Management and Landfill Symposium. CISA, Cagliari, Sardinia, Italy. 
Xiao, G., Ni, M.J., Chi, Y., Jin, B.S., Xiao, R., Zhong, Z.P., Huang, Y.J., 2009. Gasification characteristics of MSW and an ANN prediction model. Waste Manag. 29 (1), 240–244. 
Yang, N., Zhang, H., Chen, M., Shao, L.M., He, P.J., 2012. Greenhouse gas emissions from MSW incineration in China: impacts of waste characteristics and energy recovery. Waste Manag. 32 (12), 2552–2560. 
Yay, A.S.E., 2015. Application of life cycle assessment (LCA) for municipal solid waste management: a case study of Sakarya. J. Clean. Prod. 94, 284–293.

