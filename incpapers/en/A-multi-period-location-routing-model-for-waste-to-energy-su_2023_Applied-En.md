## Page 1

A multi-period location-routing model for waste-to-energy supply chain: A case study

Morteza Gafti, Fatemeh Sabouhi*, Ali Bozorgi-Amiri, Amin Jamili

School of Industrial Engineering, College of Engineering, University of Tehran, Tehran, Iran

H I G H L I G H T S

• Presenting a multi-period location-routing model for waste-to-energy supply chain.
• Implementing the concept of cross-docking in network design.
• Considering various bioenergy production technologies in conversion centers.
• Investigating the application of the model in an actual case study.
• Incorporating waste separation concept in the model.

A R T I C L E I N F O

Keywords:
Municipal solid waste
Location-routing
Cross-dock
Waste-to-energy supply chain
Biofuel

A B S T R A C T

Due to the importance of energy in human life as well as the global environmental conditions, societies aim to lower the use of fossil fuels and supply their energy needs using renewable resources such as wind, solar, and biomass instead. In this research, we investigate a bioenergy supply chain in which energy is generated from municipal solid waste (MSW) considering waste separation and various technologies that turn wastes to biofuels. In addition, a mixed integer linear programming model is developed to minimize cost of waste collection and transportation from MSW generation areas, cost of transportation of generated biofuels and installation cost of consumption points. The presented model also considers the effect of utilizing cross-dock centers on designing the network for collecting and transporting wastes from MSW generation areas to conversion centers. In addition to show the application and efficiency of the developed model, Khorasan Razavi province is regarded as the case problem to which the model is applied and the results are thoroughly analyzed.

1. Introduction

Energy is one of the most important prerequisites of industrial and commercial development [1]. In the foreseeable future, non-renewable resources and fossil fuels will come to an end. To this extent, we should come up with an appropriate alternative [2]. Additionally, consuming fossil fuels generate greenhouse gas emissions which consequently leads to global warming. Switching to clean energy sources such as solar, wind, biomass, geothermal and hydropower can reduce the amount of pollution generation [3,45]. Furthermore, the non-renewable nature of fossil fuels make them a threat to sustainable development, making them more attractive in particular for the countries lacking such resources [4].

As stated before, using fossil fuels cause numerous issues. These issues increasingly draw attentions to more environmentally-friendly fuels and energy resources (such as biomass, wind, solar, geothermal and hydropower) [5,6]. Amongst them, biomass as a non-fossil and renewable fuel plays an important role. Currently, rich biomass resources such as MSW, municipal woody waste and agricultural residues are available [7]. Final products include heat, electricity and bioenergy (in liquid, solid, and gas forms) [8]. Fig. 1 shows that producing electricity from biomass is increasing on a daily basis.

MSW includes items which are used and disposed such as boxes and packages, food waste, bottles, and home appliances, collected from residential areas, schools, hospitals, and industrial centers [10,11]. MSW are part of the second-generation biomass that includes food waste, paper, plastic, wood, cloth, metal, and glass [12]. Improper management and disposal of urban solid waste has caused serious

* Corresponding author.
E-mail address: fatemehsabouhi@ut.ac.ir (F. Sabouhi).

https://doi.org/10.1016/j.apenergy.2023.120802
Received 18 August 2022; Received in revised form 7 January 2023; Accepted 3 February 2023
Available online 27 February 2023
0306-2619/© 2023 Elsevier Ltd. All rights reserved.

## Page 2

problems such as the loss of biodiversity, the emission of greenhouse gases and carbon, as well as the spread of infectious diseases and creating exorbitant costs for city managers [13].

One common way of handling MSW is waste burial that results in severe air, land, and groundwater pollution due to the existence of bacteria and absorption of insects [14]. Other challenges include increasing area, and transportation efforts needed for handling MSW collection and burial due to ever-increasing population in urban areas [5,15]. Over the past decades, biomass supply chain (SC) management has drawn attention [16]. However, the main challenge is the high cost of investing in SC design, sourcing, and locating the production and distribution centers [17].

According to the reports, the amount of global solid waste generation is currently 17 billion tons and will reach 27 billion tons by 2050. In addition, in 2018 the amount of MSW generated with human origin was 1.3 billion tons and it is projected to increase to 2.2 billion tons by 2025 [18]. Consequently, appropriate MSW management is of vital importance. Producing energy, particularly in the form of biofuel is a popular approach in MSW management which requires proper management considering transportation and generation costs [1,19].

To produce biofuels from MSW, it is necessary to transfer wastes from MSW generation areas to consumption points, in which the wastes pass through various facilities such as cross-dock and conversion centers [20]. Cross-dock is a novel strategy to minimize unnecessary costs, particularly in terms of customer service level and inventory [21]. At the cross-dock centers, deconsolidation is done to break large shipments into small ones to facilitate their delivery [22]. Cross-docking eliminates or reduces the storage activities necessary for the warehousing system. Therefore, cross-dock is important for the efficient operation of a distribution network [23].

The concept of cross-dock doesn’t allow products to be stored at the cross-dock center. Instead, inventory is allowed whenever the inventory cost incurred is lower than the gains from consolidation or costs of delays in shipment [24]. In other words, integrating the concept of cross-dock in pickup and delivery problem is proved to lower total costs by at least 3.3% on average [25]. Given the above issues, appropriate cost management can solve influential challenges in biomass SC design [26].

In this research, a novel optimization model is developed to solve location-routing problems considering cross-docking for MSW management. The contributions of the article are as follows:

- Incorporating waste separation concept in the model
- Implementing the concept of cross-docking in network design

- Considering various bioenergy production technologies in conversion centers
- Considering different transportation fleet for wastes
- Presenting a multi-period location-routing model for waste-to-energy SC

The remainder of the article is organized as bellow. The literature focusing on biomass SC is reviewed in Section 2. Section 3 presents the problem description. The mathematical model is presented in Section 4. Section 5 analyzes the case study and sensitivity analysis. Ultimately, Section 6 shows the concluding remarks.

2. Literature review

In recent years, various studies have been done in the field of waste-to-energy SC design. For instance, Sharma et al. [27] discussed the models, decisions and approaches for the design of the biomass SC. Parker and Titman et al. [28] examined an optimization model to assess potential biofuel supply including energy crop, urban, forest, and agricultural biomass. Their proposed model determines the optimal locations, technology types and capacities of biorefineries to maximize total profit. A non-linear mixed integer model was proposed by Marufuzzaman and Eksioglu [29]. Their model aims to find the optimal route of the loads using the multi-modal transportation system to minimize the total cost. Marufuzzaman and Eksioglu [30] presented a cost-efficient and reliable network for biomass SC design. Their developed model aims to minimize the total cost and reduce risks due to disruptions and the seasonal nature of biomass supply. Boonmee, Armure et al. [31] proposed a mathematical model in order to select suitable locations for the post-disaster waste management system, including landfills, processing sites and collection and separation sites. An optimization model was formulated by Mohammadi and Harjunkoski [32] for waste SC network design. They focus on sustainable energy supply from the waste feedstock considering the relationship between operational, tactical, and strategic decisions. A two-stage stochastic model is presented by Saif et al. [33] to investigate the impacts of the supply-demand, and power price uncertainties in the MSW SC problem. The first stage decisions include capacity and technology selection while the second stage variables involve power production and transportation. Aboytes-Ojeda et al. [34] proposed a stochastic programming model for hub-and-spoke network design to minimize the costs of producing biofuels. The developed model captures the variability in the moisture and ash content in the biomass.

## Page 3

Table 1 Summary of the literature of waste-to-energy SC network.

| Authors                  | Decisions | Network components | Waste type | Fleet type | Vehicle's capacity | Time period | Waste separation | Conversion technology | Compatibility of biofuel with Consumption point | Case study |
|--------------------------|-----------|-------------------|------------|------------|-------------------|-------------|----------------|---------------------|------------------------------|------------|
| Parker and Titman et al. [28] | L, AP, AT | WA, CC | F | S | * | * | * | * | * |
| Maroufalfzaman et al. [35] | L, AP, AT, CL | WA, CC, CP | MSW | S | * | * | * | * | * |
| Marufuzzaman and Eksjoğlu [29] | L, AT, CL | WA, CC | F | M | * | * | * | * | * |
| Marufuzzaman and Eksjoğlu [30] | L, AP, IL, AT | WA, CC, CP | AG | LI | M | * | * | * | * |
| Saif et al. [33] | AP, AT, CL | WA, CC, CP | MSW | S | * | * | * | * | * |
| Aboytes-Ojeda et al. [34] | L, AT | WA, CC, | AG | S | * | * | * | * | * |
| Mohammad and Harjunkoski [32] | L, AP, AT, CL | WA, CC, CP | MSW | HO | LI | M | * | * | * |
| Cao, Zhang et al. [37] | L, R | WA, CC, CP | AG | HO | LI | S | * | * | * |
| Chavez, Costa et al. [38] | L, R, IL, AT | WA, CC, CP | AG | HO | LI | M | * | * | * |
| This paper | L, R, AL | WA, CC, CD, CP | MSW | HE | LI | M | * | * | * |

Notes: 1. Location; A: Allocation, R: Routing, AL: Amount of loading, AP: Amount of production, IL: Inventory level, CL: Capacity level, WA: Waste generation areas, CD: Cross-dock, CC: Conversion center, CP: Consumption point, MSW: Municipal solid waste, AG: Agricultural, F: Forest, LI: Limited, UL: Unlimited, HO: Homogenous, HE: Heterogenous, S: Single, M: Multi.

Fig. 2. Biofuel production network from MSW.

Considering multi-objective approach, Maroufalfzaman et al. [35] developed an optimization model for biomass SC design under biomass supply and technology development uncertainties. The proposed model seeks to minimize production and transportation costs and minimize the impacts of carbon on the environment. Their model determines location, transportation and production decisions. Mohammadi et al. [36] presented a multi-period model for energy production through anaerobic co-digestion based waste SC network design. Their first objective function seeks to maximize profits from the product sales. The second objective function focuses on maximizing the water decontamination.

Routing decision has an important role for efficient transportation in the energy SC [44]. Cao, Zhang et al. [37] investigated a two-echelon biomass resource location-routing problem in order to minimize logistics costs. The main entities of the logistics system involve the biomass processing site, the biomass transit site, and the biomass source site. Chavez, Costa et al. [38] developed a multi-objective stochastic non-linear model for the design of agricultural waste-based biofuel production under uncertainty of the supply capacity of the raw material. Their proposed model allows decision makers to determine the number and location of biorefineries and residue gathering centers, the routes by which a heterogeneous fleet of vehicles collect various agricultural waste, and the adequate material flow to meet the biofuel demand. Table 1 shows the classification of studies on waste-to-energy SC with location and routing decisions.

Based on Table 1 and the literature review on waste-to-energy SC, research gaps are summarized as follows. First, to the best of our knowledge few articles have simultaneously addressed the issue of vehicle routing and facility location for waste-to-energy SC design. Second, separation of different wastes in the network design problems have been rarely addressed because each waste requires a specific technology to convert into biofuels. Finally, the waste-to-energy SC was not investigated in the existing literature.

This paper focuses on the design of a waste-to-energy SC with respect to the routing, location, and allocation decisions. Therefore, an optimization model is introduced to minimize the total cost of the SC. The developed model considers waste separation as well as various technologies to turn wastes to biofuels. Also, this study investigates the effect of utilizing cross-dock centers on designing the network for collecting and transporting wastes from MSW generation areas to conversion centers. To represent the efficiency of the developed model, we apply the model to an actual case problem in Khorasan Razavi province and the results are thoroughly analyzed.

3. Problem description

The high amount of MSW generation in residential areas causes numerous issues such as environmental, economic and social problems. Therefore, efficient transportation of wastes from origin to biofuels conversion centers and then to the consumption points is of extreme importance in the waste management process [32]. According to Fig. 2, the waste generated in residential areas (i.e. MSW generation areas) is collected by special vehicles that start moving from a warehouse and transport the waste to a cross-dock. The operations performed in the cross-dock include separation, waste compaction and repackaging. At cross-dock, the collected waste is first separated and paper, plastic, glass and metal wastes are sorted. Separated wastes lead to problems in

## Page 4

Table 2The amount of waste production in Khorasan Razavi province in different periods (Kg) [41].  

<table><td rowspan="2">MSW generation areas<td colspan="4">Periods1234Mashhad7000735074107390Sabzevar6000620065006200Neyshabur5800610060006400Torbat-e-heydarieh5900585060706130Quchan4710470047204700Joghatai3640365036453643</table>  

transportation due to their large volume, so they are compressed in the cross- dock to make them to conversion centers easy and efficient. After compression, the separated waste is repackaged and sent to conversion centers. The biofuels produced in the conversion centers are sent to the consumption points. These biofuels include glycerin, bioethanol, bio- coal, biohydrogen, biogas, and biodiesel that can be used in consumption points, including sanitary detergent and petrochemical industries.  

In this study, our aim is to determine the following decisions:  

Routing vehicles from the warehouse to the conversion centers- Location of consumption points- Allocating conversion centers to the consumption points  

Furthermore, our main assumptions are as following:  

- Vehicles for transporting waste have a limited capacity.- Candidate locations to install consumption points are known.  

- Each conversion center has a special technology for converting waste into energy. As a result, no center can accept all types of MSW from cross-dock.- Each consumption point needs special biofuels. Therefore, no point can accept all types of biofuels from conversion centers.  

## 4. Mathematical model  

In this section, the problem is mathematically modeled.  

### 4.1. Sets and indices  

<table>WSet of MSW generation areas, w ∈ WRSet of conversion centers that convert waste to bioenergy, r ∈ RHSet of consumption points, h ∈ HVSet of vehicles for MSW transportation, v ∈ VOSet of vehicle depot (the beginning point of the trip for waste transportation), |O1Set of Cross-dock centers, |O1| = 1PSet of waste types, p ∈ PNSet of all MSW generation areas, cross-docks, and vehicle depot (O ∪ W ∪ O1), i, j ∈ NMSet of all conversion centers, cross-docks, and vehicle depot (O1 ∪ R ∪ O), e, d ∈ MTSet of periods, t ∈ T</table>  

### 4.2. Parameters  

<table>aNumber of consumption points needed for installation<br>(continued on next page)</table>  

<center>Fig. 3. MSW generation areas and cross-dock in Khorasan Razavi province. </center>

## Page 5

Table 3The transportation cost of the waste from MSW generation areas to cross-dock.

| Periods | MSW generation areas and Cross-dock | Mashhad | Sabzevar | Neyshabur | Torbat-e-heydarieh | Quchan | Joghatai | Binalud |
|---------|----------------------------------------|---------|----------|-----------|---------------------|-------|----------|--------|
| 1       | Mashhad                                 | -       | 50       | 42        | 41                 | 40    | 55       | 22     |
|         | Sabzevar                                | 50      | -        | 34        | 53                 | 37    | 21       | 52     |
|         | Neyshabur                               | 42      | 34       | -         | 32                 | 36    | 45       | 44     |
|         | Torbat-e-heydarieh                        | 41      | 53       | 32        | -                 | 45    | 50       | 40     |
|         | Quchan                                  | 40      | 37       | 36        | 45                 | -     | 35       | 40     |
|         | Joghatai                                | 55      | 21       | 45        | 50                 | 35    | -        | 52     |
|         | Mashhad                                 | -       | 48       | 45        | 39                 | 35    | 53       | 27     |
|         | Sabzevar                                | 48      | -        | 29        | 51                 | 35    | 50       | 50     |
| 2       | Neyshabur                                | 45      | 29       | -         | 55                 | 34    | 40       | 47     |
|         | Torbat-e-heydarieh                        | 39      | 51       | 55        | -                 | 38    | 43       | 38     |
|         | Quchan                                  | 35      | 35       | 34        | 38                 | -     | 31       | 35     |
|         | Joghatai                                | 53      | 50       | 40        | 43                 | 31    | -        | 50     |
|         | Mashhad                                 | -       | 51       | 46        | 37                 | 34    | 56       | 25     |
|         | Sabzevar                                | 51      | -        | 25        | 54                 | 51    | 48       | 53     |
| 3       | Neyshabur                                | 46      | 25       | -         | 54                 | 39    | 36       | 48     |
|         | Torbat-e-heydarieh                        | 37      | 54       | 54        | -                 | 47    | 50       | 36     |
|         | Quchan                                  | 34      | 51       | 39        | 47                 | -     | 40       | 34     |
|         | Joghatai                                | 56      | 48       | 36        | 50                 | 45    | -        | 53     |
|         | Mashhad                                 | -       | 50       | 40        | 45                 | 43    | 55       | 29     |
| 4       | Sabzevar                                | 50      | -        | 39        | 53                 | 39    | 15       | 53     |
|         | Neyshabur                                | 40      | 39       | -         | 26                 | 45    | 50       | 42     |
|         | Torbat-e-heydarieh                        | 45      | 53       | 26        | -                 | 50    | 45       | 44     |
|         | Quchan                                  | 43      | 39       | 45        | 50                 | -     | 30       | 43     |
|         | Joghatai                                | 55      | 15       | 50        | 45                 | 30    | -        | 52     |

Table 4Compatibility of conversion centers with different types of waste.

| Conversion centers | Types of wastes | Z<sub>rht</sub> | Equal to 1 if conversion center \( r \in R \) to consumption point \( h \in H \) is allocated, 0 otherwise |
|----------------------|-----------------|-------------|---------------------------------------------------------------|
|                      | Paper           | Plastic     | Glass & Metal                                                      |
| Damavand-Abali      | 1              | 0          | 1                                                                    |
| Shahr-rey           | 0              | 1          | 0                                                                    |
| kahrizak            | 1              | 0          | 0                                                                    |
| Mashhad            | 0              | 1          | 1                                                                    |
| Shiraz               | 1              | 0          | 1                                                                    |

Table 5Capacity of vehicles (Kg).

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 | 3 | 4 | 5 |
|-----------------|----|----|----|----|----|
| Capacity (Kg)   | 11,000 | 12,000 | 13,000 | 14,000 | 15,000 |

(continued)

| Vehicle number | 1 | 2 |

## Page 6

Table 6
The transfer cost of the separated waste from the cross-dock to the conversion centers.

| Periods | Cross-dock and Conversion centers | Binalud | Damavand-Abali | Shahr-rey | kahrizak | Mashhad | Shiraz | Mashhad municipality |
|---------|-------------------------------------|---------|----------------|-----------|----------|---------|-------|---------------------|
| 1       | Binalud                            | -       | 82            | 81        | 83       | 22      | 92    | 30                 |
|         | Damavand-Abali                      | 82      | -             | 13        | 10       | 80      | 89    | 70                 |
|         | Shahr-rey                          | 81      | 13            | -         | 10       | 83      | 85    | 72                 |
|         | kahrizak                          | 83      | 10            | 10        | 85       | 85      | 89    | 71                 |
|         | Mashhad                          | 22      | 80            | 85        | 89       | 94      | 22    | 90                 |
|         | Shiraz                            | 92      | 89            | 86        | 84       | 23      | 93    | 30                 |
| 2       | Binalud                            | -       | 83            | 10        | 11       | 81      | 88    | 73                 |
|         | Damavand-Abali                      | 83      | -             | 10        | 12       | 84      | 88    | 74                 |
|         | Shahr-rey                          | 86      | 11            | 12        | -        | 86      | 88    | 75                 |
|         | kahrizak                          | 84      | 11            | 12        | 86       | 95      | 95    | 23                 |
|         | Mashhad                          | 23      | 81            | 84        | 88       | 95      | -     | 95                 |
|         | Shiraz                            | 93      | 88            | 84        | 88       | 95      | 92    | 33                 |
| 3       | Binalud                            | -       | 82            | 84        | 83       | 22      | 92    | 33                 |
|         | Damavand-Abali                      | 82      | -             | 12        | 10       | 80      | 88    | 75                 |
|         | Shahr-rey                          | 84      | 12            | -         | 11       | 83      | 86    | 75                 |
|         | kahrizak                          | 83      | 10            | 83        | 84       | 86      | 78    | 78                 |
|         | Mashhad                          | 22      | 80            | 83        | 84       | -      | 94    | 25                 |
|         | Shiraz                            | 92      | 88            | 86        | 86       | 94      | -     | 96                 |
| 4       | Binalud                            | -       | 82            | 83        | 84       | 22      | 92    | 35                 |
|         | Damavand-Abali                      | 82      | -             | 11        | 11       | 80      | 87    | 76                 |
|         | Shahr-rey                          | 83      | 11            | -         | 10       | 84      | 89    | 78                 |
|         | kahrizak                          | 84      | 11            | 10        | -        | 87      | 89    | 80                 |
|         | Mashhad                          | 22      | 80            | 84        | 87       | -      | 96    | 29                 |
|         | Shiraz                            | 92      | 87            | 89        | 89       | 96      | -     | 90                 |

Table 7
The cost of allocating biofuels from conversion centers to consumption points.

| Periods | conversion centers | consumption points |
|---------|----------------------|---------------------|
|         | Yazd | Bushehr | Khuzestan | Kermanshah |
| 1       | Damavand-Abali | 158 | 173 | 193 | 180 |
|         | Shahr-rey | 156 | 171 | 190 | 182 |
|         | kahrizak | 157 | 172 | 191 | 181 |
|         | Mashhad | 195 | 220 | 240 | 210 |
|         | Shiraz | 259 | 270 | 300 | 230 |
|         | Damavand-Abali | 157 | 172 | 192 | 181 |
|         | Shahr-rey | 155 | 170 | 192 | 183 |
| 2       | kahrizak | 156 | 171 | 193 | 184 |
|         | Mashhad | 200 | 225 | 245 | 212 |
|         | Shiraz | 250 | 275 | 310 | 235 |
|         | Damavand-Abali | 159 | 171 | 191 | 180 |
|         | Shahr-rey | 157 | 170 | 191 | 180 |
| 3       | kahrizak | 158 | 171 | 192 | 183 |
|         | Mashhad | 210 | 222 | 241 | 215 |
|         | Shiraz | 250 | 280 | 320 | 240 |
|         | Damavand-Abali | 158 | 172 | 192 | 182 |
|         | Shahr-rey | 156 | 172 | 190 | 181 |
| 4       | kahrizak | 156 | 172 | 191 | 184 |
|         | Mashhad | 205 | 223 | 244 | 217 |
|         | Shiraz | 255 | 270 | 310 | 230 |

Table 8
Fixed install costs of consumption points ($).

| Candidate locations for installing of consumption points | Kermanshah | Khuzestan | Bushehr | Yazd |
|---------------------------------------------------------------|-------------|------------|----------|-------|
| Fixed installation cost ($) | 1050 | 1100 | 1070 | 1020 |

vehicle can arrive at and depart from every MSW generation area. Constraint (8) shows the flow balance in the MSW generation areas. Constraint (9) shows that the vehicles leave the warehouse. Constraint (10) states that the vehicles visit the cross-dock immediately after the last MSW generation area.

\[\sum_{i \in O, W, j \neq i} \sum_{v \in V} X_{ijvt} = 1 \quad \forall t \in T, j \in W \tag{6}\]

\[\sum_{i \in O, W, j \neq i} \sum_{v \in V} X_{ijvt} = 1 \quad \forall t \in T, i \in W \tag{7}\]

\[\sum_{i \in O, W, j \neq i} \sum_{v \in V} X_{ijvt} = 1 \quad \forall t \in T, l \in W, v \in V \tag{8}\]

\[\sum_{i \in O} \sum_{j \in W} X_{ijvt} \leq 1 \quad \forall t \in T, v \in V \tag{9}\]

\[\sum_{i \in W} \sum_{v \in O} X_{ijvt} \leq 1 \quad \forall t \in T, v \in V \tag{10}\]

Constraints (11) and (12) calculate the total amount of waste collected from MSW generation areas by each vehicle. When vehicles leave the MSW generation areas, the amount of waste collected cannot surpass the amount of waste produced in each MSW generation area as well as the capacity of the vehicle.

\[K_{jt} \geq K_{it} + w_{aj} - q_v + (q_v (X_{ijvt} + X_{jivt})) - (X_{jivt} (w_{aj} + w_{ait})) \quad \forall i \in W, j \in W, i \neq j \tag{11}\]

\[K_{jt} \leq X_{ijvt} w_{aj} + (1 - X_{ijvt}) q_v \quad \forall j \in W, v \in V, t \in T \tag{12}\]

Constraint (13) indicates that the waste collected by each vehicle can’t exceed the capacity of the vehicle.

\[w_{ait} \leq K_{it} \leq q_v \quad \forall i \in W, v \in V, t \in T \tag{13}\]

## Page 7

Constraints (14)–(19) are related to vehicle routing and flow balance. Constraint (14) shows the production of biofuels in each conversion center according to the type of waste and their compatibility with the conversion centers. The flow balance in the conversion centers is represented by Constraint (15). Constraints (16) and (17) show that only one vehicle can arrive at and depart from each conversion center. Constraint (18) shows that the vehicles leave the cross-dock. Constraint (19) represents that the vehicles visit the warehouse immediately after the last conversion center.

\[
\sum_{v \in V} Y_{dvpt} \leq s_{dp} \quad \forall e \in O \cup R, d \in R \\
t \in T, p \in P \tag{14}
\]

\[
\sum_{e \in O_1 \cup R, e \neq d} Y_{dvpt} - \sum_{e \in O_1 \cup R, e \neq d} Y_{dvpt} = 0 \quad \forall d \in R, p \in P, t \in T \\
v \in V \tag{15}
\]

\[
\sum_{e \in O_1 \cup R, e \neq d} \sum_{v \in V} Y_{dvpt} = 1 \quad \forall d \in R, t \in T \tag{16}
\]

\[
\sum_{d \in R, O, d \neq e} \sum_{v \in V} Y_{dvpt} = 1 \quad \forall e \in R, t \in T \tag{17}
\]

\[
\sum_{e \in O_1} \sum_{d \in R} Y_{dvpt} \leq 1 \quad \forall t \in T, v \in V, p \in P \tag{18}
\]

\[
\sum_{e \in R} \sum_{d \in O} Y_{dvpt} \leq 1 \quad \forall t \in T, v \in V, p \in P \tag{19}
\]

Constraints (20) and (21) calculate the total amount of waste delivered to the conversion center by each vehicle at the time each vehicle leaves the conversion center, provided that the waste delivered cannot exceed maximum amount of waste deliverable to each

Fig. 4. Locations of candidate consumption points and conversion centers in the case study.

Fig. 5. Breakdown of the total cost in the Waste-to-energy SC.

## Page 8

Table 10
Vehicles' route from MSW generation areas to the cross-dock in different periods.

| Period | Vehicle number | Vehicle route | Loading rate of each vehicle (Kg) | Loading rate percentage of each vehicle (%) |
|--------|----------------|---------------|----------------------------------|---------------------------------------------|
| 1      | 1              | Mashhad municipality- | 0-5900                            | 0-51                                      |
|        |                | Torbat-e-Heydariyeh- |                                  |                                             |
|        |                | Binalud Mashhad municipality- | 0-6000-3640                     | 0-50-31                                 |
|        |                | Sabzevar-Joghatai- |                                  |                                             |
|        |                | Binalud Mashhad municipality- | 0-5800-4710                     | 0-45-37                                 |
|        |                | Neyshabur-Quchan- |                                  |                                             |
|        |                | Binalud Mashhad municipality- | 0-7000                            | 0-47                                  |
|        |                | Mashhad Binalud municipality- |                                  |                                             |
|        |                | Neyshabur-Quchan- |                                  |                                             |
|        |                | Binalud Mashhad municipality- | 0-6100-4700                     | 0-56-43                                 |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Torbat-e-Heydariyeh- |                                  |                                             |
|        |                | Binalud Mashhad municipality- | 0-5850                            | 0-49                                  |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Joghatai-Sabzevar- |                                  | 0-3650-6200                     | 0-29-48                                 |
|        |                | Binalud Mashhad municipality- |                                  |                                             |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Torbat-e-Heydariyeh- |                                  |                                             |
|        |                | Binalud Mashhad municipality- | 0-7350                            | 0-53                                  |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Sabzevar-Binalud Mashhad |                                  | 0-6500                            | 0-60                                  |
|        |                | municipality- |                                  |                                             |
|        |                | Torbat-e-Heydariyeh- |                                  | 0-6070                            | 0-51                                  |
|        |                | Binalud Mashhad municipality- |                                  |                                             |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Torbat-e-Mashhad- |                                  | 0-7410                            | 0-57                                  |
|        |                | Binalud Mashhad municipality- |                                  |                                             |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Quchan-Binalud Mashhad |                                  | 0-4720                            | 0-34                                  |
|        |                | municipality- |                                  |                                             |
|        |                | Torbat-e-Mashhad- |                                  | 0-3645-6000                     | 0-25-40                                 |
|        |                | Binalud Mashhad municipality- |                                  |                                             |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Torbat-e-Mashhad- |                                  | 0-4700                            | 0-43                                  |
|        |                | Binalud Mashhad municipality- |                                  |                                             |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Torbat-e-Mashhad- |                                  | 0-6200-3643                     | 0-52-31                                 |
|        |                | Binalud Mashhad municipality- |                                  |                                             |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Torbat-e-Heydariyeh- |                                  | 0-6130                            | 0-48                                  |
|        |                | Binalud Mashhad municipality- |                                  |                                             |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Torbat-e-Mashhad- |                                  | 0-7390                            | 0-53                                  |
|        |                | Binalud Mashhad municipality- |                                  |                                             |
|        |                | Mashhad municipality- |                                  |                                             |
|        |                | Torbat-e-Neyshabur- |                                  | 0-6400                            | 0-51                                  |

Table 11
Vehicle's route from the cross-dock to conversion centers in different periods.

| Period | Vehicle number | Waste type | Vehicle route |
|--------|----------------|------------|----------------|
| 1      | 1              | Glass & Metal | Binalud-Mashhad-Shiraz-Mashhad municipality |
| 1      | 3              | Plastic     | Binalud-Shahr-rey-Mashhad municipality |
| 5      | 2              | Paper       | Binalud-Damavand-Abali-kahrizak-Mashhad municipality |
| 2      | 3              | Plastic     | Binalud-Mashhad-Shahr-rey-Mashhad municipality |
| 5      | 2              | Paper       | Binalud-Damavand-Abali-kahrizak-Mashhad municipality |
| 1      | 5              | Glass & Metal | Binalud-Shiraz-Mashhad municipality |
| 1      | 3              | Plastic     | Binalud-Shiraz-Mashhad municipality |
| 3      | 2              | Plastic     | Binalud-Mashhad-Shahr-rey-Mashhad municipality |
| 3      | 3              | Paper       | Binalud-Damavand-Abali-kahrizak-Mashhad municipality |
| 2      | 5              | Glass & Metal | Binalud-Shiraz-Mashhad municipality |
| 2      | 4              | Plastic     | Binalud-Shiraz-Mashhad municipality |
| 4      | 3              | Paper       | Binalud-Mashhad-Shahr-rey-Mashhad municipality |
| 2      | 4              | Plastic     | Binalud-Mashhad-Zamavand-Abali-Kahrizak-Mashhad municipality |
| 2      | 4              | Paper       | Binalud-Mashhad-Zamavand-Abali-Kahrizak-Mashhad municipality |

conversion center and it cannot exceed the capacity of the vehicle.

\[
\begin{align*}
K_{dpt} &\geq K_{epi} + ra_{dpt} - q_v + (q_v \cdot (Y_{edpv} + Y_{depvi})) - (Y_{depvi}(ra_{dpt} + ra_{epi})) \\
&\quad \forall e \in R, d \in R, e \neq d \\
&\quad v \in V, p \in P, t \in T
\end{align*}
\]

(20)

\[
K_{dpt} \leq Y_{edpv} ra_{dpt} + (1 - Y_{edpv}) q_v \quad \forall e \in O_i, d \in R, v \in V \\
\quad p \in P, t \in T
\]

(21)

Constraint (22) states that the waste delivered by each vehicle can't exceed the capacity of the vehicle.

\[
ra_{dpt} \leq K_{dpt} \leq q_v \quad \forall d \in R, p \in P, v \in V \\
\quad t \in T
\]

(22)

Constraints (23)-(26) are related to the location of consumption points and their allocation to conversion centers. Constraint (23) shows the use of products in each consumption point based on the type of biofuel produced in conversion centers and its compatibility with consumption point. Constraint (24) indicates that each conversion center should be allocated to only one consumption point. Constraints (25) and (26) represent the establishment of consumption points and the allocation of conversion centers to consumption points in case of construction.

\[
Z_{hit} \leq b_{th} \quad \forall r \in R, h \in H, t \in T
\]

(23)

\[
\sum_{h \in H} Z_{hit} = 1 \quad \forall t \in T, r \in R
\]

(24)

\[
\sum_{r \in R} Z_{hit} \leq E_h M_{big} \quad \forall t \in T, h \in H
\]

(25)

\[
\sum_{h \in H} E_h = a
\]

(26)

Finally, constraint (27) specifies the type of variables.

\[
\begin{align*}
X_{jiv}, Y_{edpiv}, Z_{hit}, E_h \in \{01\} \\
&\quad \forall j, i \in N, v \in V, t \in T \\
&\quad \forall e, d \in M, p \in P \\
&\quad \forall h \in H, \forall r \in R
\end{align

## Page 9

5. Implementation and discussion

5.1. Case study

As the urban life technologies improve, the amount of generated waste increases on a daily basis. Iran is amongst the world's largest waste generators, producing 58,000,000 Kg of municipal waste, of which 75% is unhygienically buried, leading to vital issues [39]. Khorasan Razavi province is located in the eastern part of Iran with a population of approximately 6,500,000 people and an area of 118,851 km².

Fig. 6. Allocation of conversion centers to consumption points under each period

Fig. 7. Impact of the capacity of vehicles on the total cost.

## Page 10

Table 12  
Vehicle's route from MSW generation areas to the cross-dock in different periods assuming 20% increase in capacity.

| Period | Vehicle number | Vehicle route |
|--------|----------------|---------------|
| 1      | 1              | Mashhad municipality- Quchan- Binalud |
| 2      | 2              | Mashhad municipality- Mashhad - Binalud |
| 1      | 4              | Mashhad municipality- Sabzevar- Joghatai- Binalud |
| 5      | 5              | Mashhad municipality- Neyshabur- Torbat-e- Heydariyeh - Binalud |
| 1      | 1              | Mashhad municipality- Mashhad - Binalud |
| 2      | 2              | Mashhad municipality- Torbat-e-Heydariyeh - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai- Sabzevar- Binalud |
| 5      | 5              | Mashhad municipality- Neyshabur- Quchan - Binalud |
| 2      | 3              | Mashhad municipality- Sabzevar- Neyshabur - Binalud |
| 3      | 4              | Mashhad municipality- Torbat-e-Heydariyeh - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Quchan- Binalud |
| 2      | 2              | Mashhad municipality- Sabzevar- Joghatai- Binalud |
| 4      | 3              | Mashhad municipality- Mashhad - Binalud |
| 4      | 4              | Mashhad municipality - Torbat-e-Heydariyeh- Neyshabur - Binalud |

Table 13  
Vehicle's route from MSW generation areas to the cross-dock in different periods assuming 20% decrease in capacity.

| Period | Vehicle number | Vehicle route |
|--------|----------------|---------------|
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 1      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabzevar - Binalud |
| 4      | 4              | Mashhad municipality- Joghatai - Quchan - Binalud |
| 5      | 5              | Mashhad municipality- Mashhad - Binalud |
| 1      | 1              | Mashhad municipality- Neyshabur- Binalud |
| 2      | 2              | Mashhad municipality - Torbat-e-Heydariyeh - Binalud |
| 3      | 3              | Mashhad municipality- Sabze

## Page 11

biofuels are currently operating in Iran, which are located in Shiraz, Mashhad, Shahr-rey, Kahrizak and Damavand-Abali. Each conversion center has a set of facilities and technologies for converting waste into biofuels [43]. In other words, each conversion center is compatible with specific types of waste. Compatible types of waste for each facility are shown in Table 4. Furthermore, Table 5 represents the capacity of vehicles. Table 6 also represents the transportation cost of the separated waste from the cross-dock to the conversion centers.

Biofuels are used in detergent industry, petrochemical industry (to be combined with oil-gas). For this purpose, in this article, 4 locations are considered as biofuel consumption points in the cities of Kermanshah, Khuzestan, Bushehr and Yazd. Table 7 shows the cost of allocating biofuels generated in conversion centers to consumption points.

Candidate locations for biofuel consumption have fixed setup costs and are presented in Table 8. It should be noted that each consumption point needs a special biofuel. Compatibility of generated biofuels in conversion centers with consumption points are shown in Table 9. In addition, conversion centers and candidate consumption points are shown in Fig. 4.

6. Results

The proposed model in Section 4 was implemented using GAMS 24.1.2 software (using CPLEX solver) on a laptop with Intel® Core™ i5 processor running at 2.20 GHz up to 3.20 GHz and with 6 GB of RAM and solved in 10.23 s. The optimal value of the objective function was equal

## Page 12

to 8288 U.S. Dollars.

Fig. 5 shows the breakdown of the cost of the entire waste-to-energy SC. This cost includes the cost of collecting waste from production areas and transferring it to the cross-dock, the cost of transferring the separated waste from the cross-dock to conversion centers, and the cost of allocating biofuels to consumption points as well as the cost of installing consumption points.

By comparing the costs in Fig. 5, we find that the cost of allocating biofuels to consumption points constitutes a large part (i.e., 46.44%) of the total costs of the SC. This suggests that SC should focus more on the cost of biofuel allocation to consumption points. This high share is due to the large distance between conversion centers and consumption points. A plausible cost reduction approach would be to install consumption points in the vicinity of conversion centers if possible. The second cost component is the installation of consumption points includes with 24.98% share of the total costs. Transfer of separated waste from cross-dock to conversion centers includes 17.98% of total costs, and collection of waste from MSW generation areas constitutes 10.6% of total costs. Hence, solutions for reducing these cost components are investigated in the following sections.

The route of each vehicle from MSW generation areas to cross-dock and the amount of waste in each MSW generation area collected and delivered to cross-dock by each vehicle are shown in Table 10. Table 11 shows the route of each vehicle for transferring wastes from the cross-dock to conversion centers.

As shown in Table 10, each vehicle starts its route from Mashhad municipality as the vehicle depot and ends its trip to Binalud as the cross-dock. For instance, in the first period, Vehicle 1 collects 5900 Kg of waste produced in Torbat-e-Heydariyeh and transports it to Binalud. Additionally, Vehicle 2 is responsible for collecting the waste generated in Sabzevar and Joghtai with 6000 and 3640 Kg, respectively. Vehicle 3 collects 5800 Kg of waste produced in Neishabour and 4710 Kg in Qochan and transports it to Binalud. Finally, Vehicle 5 collects 7000 Kg of waste generated in Mashhad and transports it to the cross-dock.

As shown in Table 11, each vehicle starts its route from Binalud as cross-dock and ends its trip in Mashhad municipality as the vehicle depot. For example, in the first period, Vehicle 1 delivers Glass & Metal waste to Mashhad and Shiraz, respectively and then returns to Mashhad Municipality. Additionally, Vehicle 3 is responsible for delivering Plastic waste to Shahr-rey. Finally, Vehicle 5 delivers the Paper waste to Damavand-Abali and Kahrizak, respectively and returns to the depot (Mashhad municipality).

It is worth mentioning that Kermanshah and Yazd have been installed as consumption points due to their lower fixed installation costs compared to other consumption points such as Khuzestan and Bushehr. Furthermore, according to Table 8, the installation of these two consumption points in Kermanshah and Yazd can provide full coverage of all the conversion centers and have the ability to consume the biofuels produced in the conversion centers. Fig. 6 represents the allocation of conversion centers to consumption points for different periods.

6.1. Impact of capacity of vehicles on total cost and optimal route

In today's world, one of the major challenges of waste management is minimizing costs. These costs include collection, transportation, burial, separation and recycling and conversion into biofuels. The cost of waste transportation is a major part of these costs and is one of the main concerns of city managers. Fig. 7 represents the impact of changing the capacity of waste transport vehicles on total costs.

As shown in Fig. 7, when the capacity of the vehicle increases, the total cost decreases. The reason is that increasing vehicle capacity leads to decreasing number of vehicles so more routes are allocated to one vehicle. As can be seen in this figure, as vehicle capacity increases from 10% to 30%, total cost decreases while increasing from 35% to 50% doesn't change the total cost. In other words, by increasing the capacity of the vehicle from 35% to 50%, the reduction of total costs has remained constant. For example, Tables 12 and 14 show the vehicle's route with an increase a 20% in capacity. Also, Tables 13 and 15 indicate the vehicle's route with a decrease a 20% in capacity.

According to Table 12, it can be seen that with a 20% increase in the capacity of vehicles, the number of vehicles used and the routes traveled will be decreased in most courses. For example, in Period 4, the number of vehicles used decreased from 5 to 4, and according to Table 10, Vehicle 5, which transfers the waste produced in Neyshabur to Binalud, was no longer needed and is replaced by Vehicle 4 which travels to Torbat-e-Heydariyeh and then Neishabur to collect waste.

## Page 13

It can be seen from Table 13 that with a 20% reduction in the capacity of vehicles, the number of vehicles used and the routes traveled will be increased in most periods. For example, in Period 2, the number of vehicles used has increased from 4 to 5.

According to Tables 14 and 15, increasing and decreasing the capacity of vehicles by 20% to transfer separated waste from Binalud to conversion centers (Shahr-rey, Kahrizak, Damavand-Abali, Mashhad, Shiraz) do not have a significant impact on the number of vehicles used and the routes traveled. This is due to the existence of means of transportation with different capacities and the reduction of waste volume due to their separation into different types.

Fig. 8 shows the effect of changing the capacity of vehicles on costs of the waste-to-energy SC.

According to this figure, as the capacity of vehicles increases, the share of waste collection and transportation costs from the total costs of the SC decreases, because the number of vehicles used and the routes traveled decrease. However, on the contrary, the share of the costs of allocating biofuels and installing consumption points increases with the increase in the capacity of vehicles. The noteworthy point is that increasing the capacity of vehicles from about 35% to 50%, does not change the share of the cost components of the SC. Therefore, due to the importance of cost reduction for city managers in the waste management sector, it's recommended to increase the capacity of the vehicles.

6.2. Impact of the amount of waste generation on total cost

Waste generation is increasing because of urbanization and industrialization processes, particularly in Iran. Presenting different strategies such as proper waste collection methods and educating households on how to properly manage waste has become a major concern for city managers. Fig. 9, shows the impact of the amount of generated waste on the total cost. According to Fig. 9, reducing waste generation decreases the total cost. The reason for this is that as the amount of waste generation at MSW generation areas decreases, the number of routes traveled by each vehicle and the necessary manpower and locations required for collection and separation operations decrease. On the other hand, with the increase in waste generation from 10% to 30%, the total cost has not changed much because the vehicles have different capacities and can cover the transportation of the increased volume. In other words, with the increase in waste generation, the number of vehicles and the routes traveled do not change significantly.

For further analysis of the impact of waste generation in MSW generation areas on the cost of waste-to-energy SC components (waste collection, waste transfer, allocation of biofuel, installing consumption points) and its changes, refer to Fig. 10.

As can be seen in Fig. 10, with the an up to 30% increase in the amount of waste produced in MSW generation areas, the share of waste collection cost from the total costs will increased and also the percentage of waste transfer cost will also be increased. An up to 30% reduction in the amount of waste produced in MSW generation areas, the percentage of the total cost of waste collection and waste transfer will be decreased.

According to this matter, a recommended strategy for city managers to deal with the increase in costs due to increases in the amount of waste is to use a sufficiently large transport fleet with various capacities.

7. Conclusion

Today, the need to supply renewable and clean energy sources for the communities has increased dramatically. Also, with the development of countries and as a result of increasing production and consumption of products/services, the volume of municipal waste is increasing day by day. The generated waste has a high potential for biofuel production, using various processes such as compost, anaerobic digestion and aerobic digestion. Biofuels are a good alternative to fossil fuels due to their low carbon monoxide emissions and high heat production capacity.

In this article, a multi-period location-routing model was presented for a biomass SC based on MSW. This network contains vehicle depot, MSW generation areas, cross-dock, conversion centers, and consumption points. In the cross-dock, separating and pre-processing operations are performed on the collected wastes and after repackaging, they are sent to the conversion centers. We investigated the application of the developed model on a case problem in Khorasan Razavi province located in the eastern part of Iran. We also demonstrated that the amount of generated waste in MSW generation areas and also the capacity of vehicles for waste collection has a notable impact on total cost and the routes of the vehicles.

This research can be followed and improved in the following directions:

- Incorporating uncertain parameters such as amount of waste generated in production centers and applying an appropriate approach to deal with it,
- Taking into account other dimensions of sustainability such as environmental and social aspect in suggested model and
- Considering the concepts of disruptions and risk reduction in waste transportation on environmental pollution.

**CRediT authorship contribution statement**

Morteza Gafti: Methodology, Software, Investigation, Data curation, Formal analysis, Writing - original draft. Fatemeh Sabouhi: Conceptualization, Methodology, Supervision, Writing - review & editing. Ali Bozorgi-Amiri: Conceptualization, Methodology. Amin Jamili: Conceptualization, Methodology.

**Declaration of Competing Interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

The authors do not have permission to share data.

**Acknowledgments**

The authors would like to thank the Editor and re-viewers for their valuable comments and suggestions which helped to improve the paper. Moreover, we would like to express our gratitude to Iran's National Elites Foundation for its collaboration.

**References**

[1] Cambero C, Sowlati T. Assessment and optimization of forest biomass supply chains from economic, social and environmental perspectives—a review of literature. Renew Sustain Energy Rev 2014;36:62–73.
[2] Khan I, Kabir Z. Waste-to-energy generation technologies and the developing economies: a multi-criteria analysis for sustainability assessment. Renew Energy 2020;150:320–33.
[3] Üster H, Memişoğlu G. Biomass logistics network design under price-based supply and yield uncertainty. Transp Sci 2018;52(2):474–92.
[4] Raychaudhuri A, Ghosh SK. Biomass supply chain in Asian and European countries. Proc Environ Sci 2016;35:914–24.
[5] Cao JX, Zhang Z, Zhou Y. A location-routing problem for biomass supply chains. Comput Ind Eng 2021;152:107017.
[6] Durmaz YG, Bilgen B. Multi-objective optimization of sustainable biomass supply chain network design. Appl Energy 2020;272:115259.
[7] Murillo-Alvarado PE, Ponce-Ortega JM. An optimization approach to increase the human development index through a biogas supply chain in a developing region. Renew Energy 2022;190:347–57.
[8] Zahraee SM, Shiwakoti N, Stasinopoulos P. Biomass supply chain environmental and socio-economic analysis: 40-years comprehensive review of methods, decision issues, sustainability challenges, and the way forward. Biomass Bioenergy 2020;142:105777.
[9] International Energy Agency. Available from: https://www.iea.org/fuels-and-technologies/renewables; 2022.

## Page 14

[10] Nunes L, Causer T, Ciolkosz D. Biomass for energy: a review on supply chain management models. Renew Sustain Energy Rev 2020;120:109658. [11] Hu C, Liu X, Lu J, Wang C-H. Distributionally robust optimization for power trading of waste-to-energy plants under uncertainty. Appl Energy 2020;276: 115509. [12] Asadi E, Habibi F, Nickel S, Sahebi H. A bi-objective stochastic location-inventory-routing model for microalgae-based biofuel supply chain. Appl Energy 2018;228: 2235-61. [13] Iqbal MW, Kang Y. Waste-to-energy supply chain management with energy feasibility condition. J Clean Prod 2021;291:125231. [14] Rahimi T, Babazadeh R, Doniavi A. Designing and planning the animal waste-to-energy supply chains: a case study. Renew Energy Focus 2021;39:37-48. [15] Mohtashami Z, Bozorgi-Amiri A, Tavakkoli-Moghaddam R. A two-stage multi-objective second generation biodiesel supply chain design considering social sustainability: a case study. Energy 2021;233:121020. [16] Ghaderi H, Moini A, Pishvaee MS. A multi-objective robust possibilistic programming approach to sustainable switchgrass-based bioethanol supply chain network design. J Clean Prod 2018;179:368-406. [17] Malav LC, Yadav KK, Gupta N, Kumar S, Sharma GK, Krishnan S, et al. A review on municipal solid waste as a renewable source for waste-to-energy project in India: current practices, challenges, and future opportunities. J Clean Prod 2020;277: 123227. [18] The World Bank. Available from: https://openknowledge.worldbank.org /handle/10986/30317; 2018. [19] Martinez-Valencia L, Camenzind D, Wigmosta M, Garcia-Perez M, Wolcott M. Biomass supply chain equipment for renewable fuels production: a review. Biomass Bioenergy 2021;148:106054. [20] Aranguren M, Castillo-Villar KK, Aboytes-Ojeda M. A two-stage stochastic model for co-firing biomass supply chain networks. J Clean Prod 2021;319:128582. [21] Apte UM, Viswanathan S. Effective cross docking for improving distribution efficiencies. Int J Logist 2000;3(3):291-302. [22] Vincent FY, Jewpanya P, Redi AP. Open vehicle routing problem with cross-docking. Comput Ind Eng 2016;94:6-17. [23] Agustina D, Lee C, Piplani R. A review: mathematical models for cross docking planning. Int J Eng Bus Manag 2010;2(2):47-54. [24] Vahdani B, Soltani R, Zandieh M. Scheduling the truck holdover recurrent dock cross-dock problem using robust meta-heuristics. Int J Adv Manuf Technol 2010;46 (5):769-83. [25] Santos FA, Mateus GR, Da Cunha AS. The pickup and delivery problem with cross-docking. Comput Operat Res 2013;40(4):1085-93. [26] Mungodla SG, Linganiso LZ, Mlambo S, Motaug T. Economic and technical feasibility studies: technologies for second generation biofuels. J Eng Design Technol 2019;17(4):670-704. [27] Sharma B, Ingalls RG, Jones CL, Khanchi A. Biomass supply chain design and analysis: basis, overview, modeling, challenges, and future. Renew Sustain Energy Rev 2013;24:608-27.  

[28] Parker N, Tittmann P, Hart Q, Nelson R, Skog K, Schmidt A, et al. Development of a biorefinery optimized biofuel supply curve for the Western United States. Biomass Bioenergy 2010;34(11):1597-607. [29] Marufuzzaman M, Eksigolu SD. Managing congestion in supply chains via dynamic freight routing: an application in the biomass supply chain. Transp Res Part E Logist Transp Rev 2017;99:54-76. [30] Marufuzzaman M, Eksigolu SD. Designing a reliable and dynamic multimodal transportation network for biofuel supply chains. Transp Sci 2017;51(2):494-517. [31] Boonmee C, Arimura M, Asada T. Location and allocation optimization for integrated decisions on post-disaster waste supply chain management: on-site and off-site separation for recyclable materials. Int J Disast Risk Reduct 2018;31: 902-17. [32] Mohammadi M, Harjunkoski I. Performance analysis of waste-to-energy technologies for sustainable energy generation in integrated supply chains. Comput Chem Eng 2020;140:106905. [33] Saif Y, Rizwan M, Almansoori A, Elkamel A. Municipality solid waste supply chain optimization to power production under uncertainty. Comput Chem Eng 2019;121: 338-53. [34] Aboytes-Ojeda M, Castillo-Villar KK, Eksigolu SD. Modeling and optimization of biomass quality variability for decision support systems in biomass supply chains. Ann Operat Res 2019:1-28. [35] Marufuzzaman M, Eksigolu SD, Huang YE. Two-stage stochastic programming supply chain model for biodiesel production via wastewater treatment. Comput Operat Res 2014;49:1-17. [36] Mohammadi F, Sahebi H, Abdali H. Biofuel production from sewage sludge network under disruption condition: studying energy-water nexus. Biomass Convers Biorefin 2021;1-11. [37] Cao JX, Wang X, Gao J. A two-echelon location-routing problem for biomass logistics systems. Biosyst Eng 2021;202:106-18. [38] Chavez MMM, Costa Y, Sarache W. A three-objective stochastic location-inventory- routing model for agricultural waste-based biofuel supply chain. Comput Ind Eng 2021;162:107759. [39] Pasmand Iran. Available from: https://pasmandiran.ir/; 2022. [40] Razavi Khorasan province Information Site. Available from: http://amar.khorasan. ir/; 2021. [41] Mashhad City Waste Management Organization (WMO). Available from: http s://wmo.mashhad.ir/; 2022. [42] Osmani A, Zhang J. Multi-period stochastic optimization of a sustainable multi- feedstock second generation bioethanol supply chain - a logistic case study in Midwestern United States. Land Use Policy 2017;61:420-50. [43] Organization of Renewable Energy and Electricity Energy Efficiency. Available from: http://www.satba.gov.ir/; 2021. [44] Sabouhi F, Bozorgi-Amiri A, Vaez P. Stochastic optimization for transportation planning in disaster relief under disruption and uncertainty. Kybernetes 2021;50 (9):2632-50. [45] Bayatloo F, Bozorgi-Amiri A, Sabouhi F. Optimal energy distribution and storage in a wind-based renewable electricity supply chain. J Ind Syst Eng 2017;10(4): 110-22.

