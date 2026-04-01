## Page 1

Advanced modeling of plastic recycling supply chain networks for emission reduction and sustainability

Jaepil Cheon, Yuchan Ahn

Department of Chemical Engineering, Keimyung University, Daegu, 34134, Republic of Korea

A B S T R A C T

Handling Editor: Cecilia Maria Villas Bôas de Almeida

Keywords:
Plastic waste management
Recycling supply chain
Greenhouse gas emissions
Sustainable waste management
Multi-period model

Plastic products are rising in demand due to their beneficial properties, increasing plastic waste emissions. Historically, China imported plastic waste; however, stringent bans after 2018 have shifted the burden to producing countries like Korea. International agreements such as the United Nations Framework Convention on Climate Change, Kyoto Protocol, Paris Agreement, and Intergovernmental Panel on Climate Change guidelines emphasize greenhouse gas emission reduction. By 2030, Korea aims to cut emissions by over 35% and achieve a plastic waste recycling rate of 70%. Limited land area necessitates sustainable waste management beyond landfills and incineration. Effective management can reduce environmental impact and generate carbon credits. Thus, this study constructs an optimal supply chain network for recycling plastic waste in Korea using a multi-period model based on the Organization for Economic Co-operation and Development statistics. The model integrates collection, sorting, transportation, and recycling, focusing on material recycling, chemical recycling, and energy recovery. It addresses Korea’s waste management challenges while targeting national emission reduction and recycling rate goals. Expected outcomes include optimal recycling strategies, policy recommendations, and industry practices to implement this supply chain network, contributing to Korea’s environmental goals and global efforts to mitigate plastic waste impacts. The proposed model provides a scalable, adaptable framework for sustainable waste management globally.

1. Introduction

The demand for plastic products has been increasing due to their valuable physical properties, such as durability, low cost, and excellent environmental resistance (Bahij et al., 2020). The raw materials of plastic products are obtained through the Naphtha Cracking Center process from naphtha extracted from crude oil (Jung et al., 2022). The production of petroleum-based naphtha has increased due to crude oil extraction, refining, and manufacturing innovations (Pena dos Reis and Pimentel, 2021). However, this increased production has led to a substantial rise in plastic waste emissions. According to the global plastic outlook reported by the Organization for Economic Co-operation and Development, the global plastic waste discharge was 353 million tons in 2019, which is predicted to increase by about three times to approximately 1014 million tons by 2060(OECD, 2023). This plastic waste discharge can serve as a recycling resource. Historically, China was a major plastic waste importer, providing an outlet for excess waste. In 2016, China imported 51% of the global plastic waste. However, with the implementation of stringent import bans in China after 2018, the burden of managing and disposing of plastic waste has shifted back to the exporting countries, including Korea (de León Besolí, 2021). The global community, particularly the United Nations Framework Convention on Climate Change (UNFCCC), has recognized various environmental challenges and has established multiple international agreements to address them(Dominic et al., 2021). Key international agreements such as the United Nations Framework Convention on Climate Change, the Kyoto Protocol, the Paris Agreement, and the Intergovernmental Panel on Climate Change guidelines have underscored the urgency of reducing greenhouse gas (GHG) emissions (Mohammed et al., 2024; Preet and Smith, 2024; Shrestha, 2024). Aligning with international conventions, South Korea’s “Framework Act on Carbon Neutrality and Green Growth” aims for a 35% reduction in

Abbreviations: PWRSCN, Plastic Waste Recycling Supply Chain Network; GHG, greenhouse gas; PET, Polyethylene terephthalate; NIR, near-infrared; PVC, polyvinyl chloride.

This article is part of a special issue entitled: SCM Innovation Practices published in Journal of Cleaner Production.

* Corresponding author.
E-mail address: yuchan.ahn@kmu.ac.kr (Y. Ahn).

https://doi.org/10.1016/j.jclepro.2025.145231

Received 19 September 2024; Received in revised form 23 February 2025; Accepted 6 March 2025

Available online 7 March 2025

0959-6526/ © 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

GHG emissions by 2030 compared to the 2018 levels (Xu et al., 2023). A critical component of achieving this strategy is managing plastic waste, with a national goal to achieve a recycling rate of over 70% for all plastic waste by 2030 (Lee et al., 2021).

Korea is one of the highest consumers of plastic products globally. In 2018, domestic plastic demand was approximately 6.5 million tons, which continues to increase (Jang et al., 2020). However, South Korea faces waste management challenges due to its limited land area and high population (Min and Rhee, 2013). Unlike larger countries, Korea cannot rely solely on landfilling or incineration for waste disposal due to spatial constraints and environmental considerations (Yi, 2019). Due to the complexity of waste treatment networks, the Proximity Principle has been established as a treatment method (Mehta et al., 2018). Similarly, Korea addresses transportation-related issues by limiting its waste network through the waste generation site treatment principle. However, such network restrictions may not be viable as a long-term solution. These waste treatment limitations necessitate the development of more sustainable and efficient waste management systems for a clean energy society.

Therefore, this study aims to construct an optimal supply chain network for recycling plastic waste in South Korea. We propose a comprehensive multi-period model encompassing the entire supply chain network from sorting to recycling and disposal by analyzing the projected increase in domestic plastic waste emissions based on OECD statistics. The study focuses on three primary recycling methods to ensure the formation of an efficient and sustainable recycling network: (1) material recycling, (2) chemical recycling, and (3) energy recovery (Ghodrat et al., 2019; Jung et al., 2024; Shagiakhmetova et al., 2020). The model integrates various supply chain components—collection, sorting, transportation and recycling—in a multi-period model to simulate the dynamics of plastic waste management (Sadeghi Ahangar et al., 2021). By incorporating these methods, the optimal plastic waste supply chain network model aims to identify the most effective strategies for maximizing recycling rates and minimizing environmental impact.

This research is crucial for several reasons. Firstly, it addresses a major pressing issue of plastic waste management in Korea, which is due to its high consumption of plastic products and limited disposal options (Hao and Jiang, 2023). Secondly, it contributes to Korea's goals of reducing GHG emissions and increasing plastic waste recycling rates (Hwang et al., 2017). This study provides actionable insights for policymakers, industry stakeholders, and environmental organizations by developing an optimized supply chain network for plastic waste recycling (Munir et al., 2023). Moreover, the study's findings can serve as a model for other countries grappling with similar waste management challenges. The proposed multi-period model offers a scalable and adaptable framework that can be customized to the specific needs and constraints of different regions. This adaptability makes it valuable for advancing global efforts towards sustainable plastic waste management and environmental conservation. The expected outcomes of this study include identifying optimal plastic waste recycling strategies that maximize efficiency and sustainability. The model reveals the most effective combinations of collection, sorting, transportation, and recycling processes that can help achieve Korea's recycling policy goals. Additionally, we aim to provide quantitative data for policy interventions and industry practices that can facilitate the implementation of the proposed plastic waste supply chain network. This research seeks to deliver a robust and practical solution for plastic waste management in Korea, leveraging advanced modeling techniques and comprehensive data analysis. The insights gained from this study will help Korea meet its environmental goals and contribute to the global effort to mitigate the adverse impacts of plastic waste on the environment.

2. Literature analysis

Much research has been done on the economic and environmental aspects of supply chain networks and recycling. In this section, we review previous research to assess the potential of plastic waste recycling supply chain networks in contributing to economic and environmental improvements in South Korea.

2.1. Supply chain networks in South Korea

Kwon and Han formulated a mathematical model for producing bioethanol from organic waste to determine clean energy production in South Korea, considering the limited land area (Kwon and Han, 2021b). Ahn et al. constructed a multi-period biodiesel production model using microalgae biomass, considering various bio-refinery plants, treatment processes, and carbon capture and storage systems (Ahn et al., 2015). Seo et al. designed a hydrogen supply chain model considering various product forms, transportation modes, and storage types (Seo et al., 2020). These mathematical models were optimized for multi-period energy demand, considering various feedstocks, manufacturing processes, and transportation modes in a limited area, demonstrating the potential of optimized supply chains for reducing environmental impact. Based on examples of increasing energy independence and implementing sustainable energy networks, energy production through recycling of plastic waste can also be a new solution for implementing these sustainable networks.

2.2. Carbon markets in plastic recycling

Carbon markets offer a promising mechanism to incentivize plastic recycling by assigning economic value to the reduction of greenhouse gas emissions. Plastic waste contributes substantially to GHG emissions from production and disposal processes, such as incineration and landfilling (Sevigne-Itoiz et al., 2015). Korea can significantly lower its carbon footprint by improving recycling rates and reducing reliance on landfills and incineration (Cha et al., 2020). Furthermore, effective waste management and recycling can generate tradable carbon credits, which can be exchanged in carbon markets to support sustainable practices. This implies that Korea gains a competitive edge globally through carbon credits. This competitiveness is a viable approach to preparing for future environmental challenges, as carbon emissions are expected to fluctuate due to evolving carbon neutrality policies (Lee et al., 2023). Biakhmetov et al. investigated the \(\text{CO}_2\) emissions of pyrolysis systems that convert mixed plastic waste to diesel or hydrogen (Biakhmetov et al., 2024). Liu et al. determined that recycling medical plastic waste in China in 2019 generated an economic benefit of 2708.6 yuan per ton and reduced total emissions by approximately 0.76 tons (Liu et al., 2022). Kulas et al. discovered economic and environmental benefits by comparing pyrolysis oil produced through chemically recycling polyethylene and polypropylene with fossil fuel-based naphtha (Kulas et al., 2023). Vlasopoulos et al. emphasized the possibility of energy recovery by evaluating the treatment and recycling of 2.2 tons of plastic waste via life cycle assessment (Vlasopoulos et al., 2023).

While much research has been done on the economic and environmental impact of plastic waste recycling, comprehensive studies on optimizing plastic waste recycling supply chain networks using multi-period models to determine recycling facility locations and capacities are still lacking. In particular, research integrating various recycling methods and considering long-term sustainability while specifying facility locations and capacities is lacking (Bing et al., 2015; Huysman et al., 2017). Addressing this gap through comprehensive optimization models is crucial for enabling South Korea to achieve its sustainability goals and effectively manage its growing plastic waste stream.

3. Problem statement

In this model, plastic waste is gathered from 16 inland areas. The collected waste is separated into different types based on the physical properties in the sorting phase. This sorted waste is then directed to

## Page 3

appropriate recycling facilities and undergoes further processing depending on the chosen recycling method (Lim et al., 2023). Fig. 1 reveals a comprehensive plastic waste sorting and recycling system, leveraging near-infrared (NIR) sensor technology to optimize plastic waste recycling while facilitating energy recovery from other non-recyclable plastics. The integrated model considers the physical properties of plastic in the NIR spectrum and identifies efficient recycling methods in material recycling, chemical recycling, and energy recovery (Ghodrat et al., 2019; Jung et al., 2024; Nakatani et al., 2017; Shagiakhmetova et al., 2020). This system can contribute considerably to Korea's efforts to achieve its ambitious recycling and GHG reduction targets.

The Plastic Waste Recycling Supply Chain Network (PWRSCN) model involves four critical components: sorting, transportation, recycling, and environment. This model creates an efficient, sustainable, and environmentally friendly system for managing plastic waste in Korea. Each component addresses specific challenges and objectives, ensuring the effective processing and recycling of plastic waste while minimizing environmental impact. The main decisions this model must make involve creating a comprehensive network by determining the number and capacity of additional sorting facilities needed to treat all generated plastic waste, and establishing the capacity and location of recycling facilities while considering environmental impacts.

3.1. Technology overview

3.1.1. Sorting

Sorting is pivotal in the PWRSCN model because it categorizes and prepares plastic waste for recycling. Current sorting facilities are used to their maximum capacity. However, additional automatic sorting facilities are installed because the volume of plastic waste increases and surpasses the processing capabilities of these facilities. The feedstock of the sorting facility consists of seven types of mixed plastic waste, including low-density polyethylene, high-density polyethylene, polypropylene, polystyrene, PET, polyvinyl chloride (PVC), and OTHER. These new automatic sorting facilities use NIR-based sorting technology, enabling precise and efficient separation of plastic materials (Nakatani et al., 2017). Additionally, recent research has explored AI-based visual screening methods, particularly using object detection models, to enhance the capabilities of NIR-sensor-based sorting systems (Son and Ahn, 2025). The decision-making process for installing these facilities is guided by a mathematical model for waste plastic management, ensuring that quantitative factors, including the plastic recycling method and environmental impact, are considered for optimal performance and capacity planning (Lee et al., 2022; Lim et al., 2022, 2023). The key advantage of NIR technology is its ability to dynamically adjust the sorting sequence in response to external variables (Cheon et al., 2024). This adaptability allows our model to respond to changing conditions over time, such as variations in waste composition or market demands.

3.1.2. Transportation

The transportation component addresses the logistics of moving plastic waste between various supply chain stages. This includes transporting plastic waste from the generation region to sorting facilities and, subsequently, to recycling plants and treatment facilities (Jang et al., 2020; Wiman et al., 2023). Regular trucks are used for transportation, prioritizing waste processing within the same region to reduce transportation costs and the environmental impact. The transportation cost between sorting and recycling facilities is based on distance, emphasizing the need for efficient routing and logistics management to minimize costs and emissions (Kim and Jeong, 2017).

3.1.3. Recycling

Recycling facilities are integral to the PWRSCN model, using three primary recycling methods: material recycling, chemical recycling, and energy recovery. Each method addresses different types of plastic waste and offers distinct benefits.

(1) Material Recycling: This method processes PET bottles through a series of steps, including plastic selection and sorting, washing and cleaning, and crushing and granulating. This method involves the pelletization of plastic waste, converting it into reusable plastic pellets, and retaining the material value of the plastics. This allows for the production of new plastic products (Shagiakhmetova et al., 2020).

(2) Chemical Recycling: This method uses pyrolysis to thermally decompose plastic waste in the absence of oxygen. This process, conducted at 400°C–800 °C, breaks down complex polymer chains into smaller molecules, producing pyrolysis oil. The pyrolysis oil can be used as a fuel or refined into other petrochemical products (Ghodrat et al., 2019). Additionally, the process generates byproducts such as gases (including carbon dioxide and hydrogen) and solid residue (char). These byproducts are utilized as energy sources for reactors and distillers, effectively integrating them back into the process.

(3) Energy Recovery: This involves converting synthetic resins and other non-recyclable plastic wastes into energy through a Waste-to-Energy process using incineration. This process generates heat by burning plastic waste, which is used to produce steam that drives turbines to generate electricity. Using plastic waste as fuel also enhances energy efficiency by generating additional electricity. Energy recovery reduces the volume of waste and produces valuable energy resources (Jung et al., 2024).

South Korea has a high level of energy consumption and heavy reliance on imports for its energy use (Park and Bae, 2021). Energy production by recycling waste to reduce this energy dependence is a

## Page 4

good alternative to meeting both waste disposal and energy production economically and environmentally. Therefore, the recycling method implemented in this network focuses primarily on energy production.

3.1.4. Environment

Environmental considerations are crucial in the design and operation of the PWRSCN model. The model accounts for three major pollutants: sulfur oxides (SO\(_x\)), nitrogen oxides (NO\(_x\)), and carbon dioxide (CO\(_2\)) (Lee et al., 2022). These pollutants adversely affect human health and the atmosphere (global warming) (Hadidi et al., 2016). The model incorporates regional limits on these pollutants to mitigate these effects, ensuring that the environmental impact of plastic waste processing and recycling is minimized (Kshirsagar and Shah, 2022). In particular, SO\(_x\) and NO\(_x\) are treated as both environmental and economic factors. Their emissions are constrained to comply with Korean air environmental standards (Trnka, 2020). The processing costs for these pollutants are included in the objective function, serving as a key constraint for the network. In the case of CO\(_2\), although its global warming potential (GWP) is relatively low, it contributes significantly to air pollution due to its high emission levels (Moro et al., 2022). This approach balances economic priorities with environmental sustainability, ensuring that the installation and operation of recycling facilities do not compromise air quality and public health.

The PWRSCN model creates a robust and sustainable network for managing plastic waste in Korea by addressing these four components. The model's comprehensive approach ensures that sorting, transportation, recycling, and environmental impacts are effectively managed, contributing to the country's goals of increased recycling rates and reduced GHG emissions. This integrated system enhances the efficiency of plastic waste management and supports Korea's commitment to environmental conservation and sustainability.

4. Model formulation

The PWRSCN model covers 16 inland areas of South Korea, all of which generate plastic waste. The base status includes sorting, landfill, and incineration facilities. Over time, new automatic sorting and recycling facilities have been constructed because of the limited land area, air quality index, and increasing plastic waste (Kim and Jeong, 2017; Kwon and Han, 2021a, 2021b). Discharged mixed plastic waste is transported to local sorting facilities, and the sorted plastic waste is transported to recycling facilities in the potential regions determined by the model's objective function. The model considers the location, region, method, and volume of recycling facilities to minimize costs and maximize profit. This mathematical model is constructed using mixed-integer linear programming.

4.1. Objective function

The PWRSCN model aims to minimize the total cost (C\(^{Total}\)) and involves four stages of the plastic waste management process: sorting, transportation, treatment and recycling, and environmental impact. The objective function also includes the revenue generated from recycling methods and is mathematically expressed as:

\[
C^{Total} = C^{Sorting} + C^{Transport} + C^{Treatment} + C^{Recycling} + C^{Environment} - p^{Revenue}
\]

(1)

C\(^{Total}\) is determined from the sorting (C\(^{Sorting}\)), transport (C\(^{Transport}\)), treatment (C\(^{Treatment}\)), recycling (C\(^{Recycling}\)), and environment (C\(^{Environment}\)) costs and revenue of recycling products (P\(^{Revenue}\)). Detailed nomenclature, parameters, variables, and other equations are provided in the electronic supplemental information (ESI).

4.2. Constraints

The constraint on allocating plastic waste from each region to recycling methods in potential regions is calculated using the following formula:

\[
\sum_{m} S_{r,j,m,t} \leq 1. \quad \forall r, j, t, m \geq 3
\]

(2)

Constraints require one of the three recycling facilities to be built in the potential area (Ahn et al., 2015). S\(_{r,j,m,t}\) is a binary variable with a value of 1 or 0, indicating whether plastic waste is transported from region r to potential region j for treatment method m during the time t. In the treatment method set m, 3, 4, and 5 represent material recycling, chemical recycling, and energy recovery, respectively. The symbol \(\forall\) means for all in mathematical notation. It is used to indicate that a condition applies to all elements within a specified set.

The constraint on transporting plastic waste to potential regions is calculated using the following formula:

\[
\sum_{j} S_{r,j,m,t} = 1. \quad \forall r, m, t
\]

(3)

This constraint selects the type of recycling facility m and the route from the waste generation region r to the potential recycling region j during the time t.

The constraint on the total allocation of plastic waste to different treatment facilities across all regions is calculated using the following formula:

\[
\sum_{r} \sum_{j} S_{r,j,m,t} = 16. \quad \forall m, t
\]

(4)

According to the constraints in Eqs. (3) and (4), the number of route combinations from waste generation region r to potential region p is 16 for each recycling method m during time t.

This study considers the land area available in each region of South Korea to build recycling facilities in potential regions (Kwon and Han, 2021b). The sum of the required land sizes does not exceed the available area. The ESI presents each land area and the required facility sizes.

\[
\sum_{r} RA_{3} \times NR_{r,j,t}^{Material} + \sum_{r} RA_{4} \times NR_{r,j,t}^{Chemical} + \sum_{r} RA_{5} \times NR_{r,j,t}^{Energy} \leq AA_{j}. \quad \forall j, v, t
\]

(5)

This equation represents the sum of the required area for recycling facilities in potential region j during time t. RA\(_{3}\), RA\(_{4}\), and RA\(_{5}\) represent the area per unit required for the material recycling, chemical recycling, and energy recovery facilities, respectively. NR\(_{r,j,t}^{Material}\), NR\(_{r,j,t}^{Chemical}\), and NR\(_{r,j,t}^{Energy}\) denote the number of units of volume v required for the recycling facilities in region j during time t. AA\(_{j}\) represents the available area in potential region j.

4.3. Sorting

The cost of sorting (C\(^{Sorting}\)) is calculated by summing the investment (IC\(_{r,j,t}^{Sorting}\)) and operating (OC\(_{r,j,t}^{Sorting}\)) costs for each region r, facility volume v, and time t. Additionally, it includes the PVC treatment cost (PC\(_{r,t}^{Sorting}\)) for each region r during time t using the following formula:

\[
C^{Sorting} = \sum_{r} \sum_{v} \sum_{t} \left( IC_{r,j,t}^{Sorting} + OC_{r,j,t}^{Sorting} \right) + \sum_{r} \sum_{t} PC_{r,t}^{Sorting}
\]

(6)

The number of sorting facilities is the sum of new and existing ones.

\[
NSF_{r,t} = NESF_{r} + \sum_{v} NSF_{r,j,t}.
\]

(7)

NSF\(_{r,t}\) represents the total number of sorting facilities in each region r at time t, while NESF\(_{r}\) denotes the number of existing facilities in region r. NSF\(_{r,j,t}\) represents the number of new sorting facilities in region r with volume v during time t.

The capacity of new facilities and the number of sorting facilities are

## Page 5

calculated when the increased plastic waste exceeds the capacity of existing sorting facilities.

\[
(W_{t,r} - ESC_r) \leq \sum_v NSFN_{r,v,t} \times Cap_{v}^{sorting} \quad \forall r, t \tag{8}
\]

\(W_{t,r}\) denotes the total volume of plastic waste in region \(r\) at time \(t\). \(ESC_r\) denotes the existing sorting capacity in region \(r\). \(NSFN_{r,v,t}\) denotes the number of new sorting facilities with volume \(v\) in region \(r\) at time \(t\). \(Cap_{v}^{sorting}\) represents the sorting capacity for volume \(v\).

New sorting facilities added to region \(r\) are not shut down after being built:

\[
NSFN_{r,v,t} \geq NSFN_{r,v,t-1} \quad \forall r, v, t \geq 2 \tag{9}
\]

Suppose that new sorting facilities with volume \(v\) are built in region \(r\) at time \(t-1\); in that case, they should remain operational after time \(t\).

The investment cost of new sorting facilities is calculated by multiplying the number of sorting facilities by the cost parameter per volume \(v\).

\[
IC_{r,v,t}^{sorting} = IVC_{v}^{sorting} \times NSFN_{r,v,t} \quad \forall r, v, t = 1 \tag{10}
\]

\(IVC_{v}^{sorting}\) represents the investment cost of new sorting facilities with volume \(v\). \(NSFN_{r,v,t}\) denotes the number of new sorting facilities built in region \(r\) with volume \(v\) at time \(t\).

The investment costs at time \(t\) are calculated using Eq. (9) to avoid duplicates as follows:

\[
IC_{r,v,t}^{sorting} = IVC_{v}^{sorting} \times (NSFN_{r,v,t} - NSFN_{r,v,t-1}) \quad \forall r, v, t \geq 2 \tag{11}
\]

The operating cost for new sorting facilities is obtained by multiplying the operating days by the hours, machine cost, number of sorting facilities, power consumption, and electricity cost.

\[
OC_{r,v,t}^{sorting} = Day \times T^{Operating} \times Ma \times NSFN_{r,v,t} \times E \times EP \quad \forall r, v, t \tag{12}
\]

Day denotes the operating days, \(T^{Operating}\) represents the operating hours, \(Ma\) indicates the machine cost, \(E\) denotes the power consumption, and \(EP\) indicates the electricity price.

The disposal cost for PVC is determined by multiplying the quantity of sorted PVC by the disposal cost.

\[
PC_{r,t}^{sorting} = PVC_{r,t} \times PVC^{Disposal} \quad \forall r, t \tag{13}
\]

PVC produces chlorine in the recycling process, which harms humans and the environment. Therefore, PVC is disposed of separately in this study (Nakatani et al., 2017). \(PVC_{r,t}\) denotes the quantity of sorted PVC in region \(r\) at time \(t\). \(PVC^{Disposal}\) is the disposal cost of PVC.

4.4. Transportation

Transportation cost refers to the expense of moving waste from the generation region to the sorting facility and eventually to the treatment and recycling facility.

\[
C^{Transport} = \sum_r \sum_t TC_{1,r,t} + \sum_j \sum_t TC_{2,r,t} \tag{14}
\]

\(TC_{1,r,t}\) is the transportation cost in the waste generation region \(r\) at time \(t\). \(TC_{2,r,t}\) denotes the transportation cost from the sorting facility \(r\) to the potential region \(j\) at time \(t\).

Transport cost in the waste generation region is determined using the following formula:

\[
TC_{1,r,t} = \sum_v (NVS_{r,v,t} \times LC_v) \quad \forall r, t \tag{15}
\]

\(NVS_{r,v,t}\) denotes the number of trucks in the waste generation region \(r\) with volume \(v\) at time \(t\). \(LC_v\) is the loading cost per truck for volume \(v\).

The number of trucks for the sorting facilities is obtained using the following formula:

\[
W_{r,t} \leq \sum_v (NVS_{r,v,t} \times VC_v \times DAY) \quad \forall r, t \tag{16}
\]

\(NVS_{r,v,t}\) represents the number of trucks required to transport waste to sorting facilities. This variable takes into account the truck's volume \(v\) (\(VC_v\)) and the operating days (\(DAY\)).

The cost of transportation from the sorting to the treatment facility is determined using the following formula:

\[
TC_{2,r,t} = TC_{2,r,t}^{Incineration} + TC_{2,r,t}^{Landfill} + TC_{2,r,t}^{Material} + TC_{2,r,t}^{Chemical} + TC_{2,r,t}^{Energ} \quad \forall r, j, t \tag{17}
\]

The total transportation cost is the sum of transportation costs for incineration, landfilling, material recycling, chemical processing, and energy recovery.

The transportation cost to the incineration facility is calculated using the following formula (Kim and Jeong, 2017):

\[
TC_{2,r,t}^{Incineration} = \sum_v (NVT_{r,j,v,t}^{Incineration} \times LC_v \times d_{r,j} \times TCS_{r,j}) \quad \forall r, j, t \tag{18}
\]

\[
TC_{2,r,t}^{Landfill} = \sum_v (NVT_{r,j,v,t}^{Landfill} \times LC_v \times d_{r,j} \times TCS_{r,j}) \quad \forall r, j, t \tag{19}
\]

\[
TC_{2,r,t}^{Incineration} \quad \text{and} \quad TC_{2,r,t}^{Landfill} \quad \text{denote the transportation cost from the sorting facility \(r\) to the incineration and landfilling facility in the potential region \(j\) at time \(t\).} \quad NVT_{r,j,v,t}^{Incineration} \quad \text{and} \quad NVT_{r,j,v,t}^{Landfill} \quad \text{represent the number of trucks with volume \(v\) that transport waste from region \(r\) to the incineration and landfilling facility in the potential region \(j\) at time \(t\).} \quad d_{r,j} \quad \text{is the round-trip distance between the waste generation region \(r\) and the potential region \(j\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\).} \quad d_{r,j} \quad \text{is the round-trip distance between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).} \quad TCS_{r,j} \quad \text{is the transportation unit price between the waste generation region \(r\) and the potential region \(j\) at time \(t\).

## Page 6

method from the sorting facility \( r \) to the recycling facility \( j \) with volume \( v \) at time \( t \).

Binary variables alongside the amount of feedstock are used to calculate the volume capacity for recycling transport trucks and the optimal route for each recycling method.

\[
PET_{r,t} \times S_{r,j,3,t} \leq \sum_v \left( NVT_{r,j,v,t}^{\text{Material}} \times VC_v \times DAY \right) \quad \forall r,j,t \tag{25}
\]

\[
\text{Chemical}_{r,t} \times S_{r,j,4,t} \leq \sum_v \left( NVT_{r,j,v,t}^{\text{Chemical}} \times VC_v \times DAY \right) \quad \forall r,j,t \tag{26}
\]

\[
RRO_t \times \text{OTHER}_{r,t} \times S_{r,j,5,t} \leq \sum_v \left( NVT_{r,j,v,t}^{\text{Energy}} \times VC_v \times DAY \right) \quad \forall r,j,t \tag{27}
\]

\[
PET_{r,t}, \text{Chemical}_{r,t}, \text{and} \text{OTHER}_{r,t} \text{are the feedstock quantity sorted from the sorting facility in region } r \text{ at time } t \text{ for each recycling method.}
\]

\[
NVT_{r,j,v,t}^{\text{Material}}, NVT_{r,j,v,t}^{\text{Chemical}} \text{and} NVT_{r,j,v,t}^{\text{Energy}} \text{denote the number of trucks for each recycling method from the sorting facility in region } r \text{ to the potential region } j \text{ with volume } v \text{ at time } t.
\]

4.5. Treatment and recycling

The total treatment and recycling cost is calculated using the operating and investment costs, as in the following formulas:

\[
C^{\text{Treatment}} = \sum_r \sum_t \left( OC_{r,t}^{\text{Incineration}} + OC_{r,t}^{\text{Landfill}} \right) \tag{28}
\]

\[
C^{\text{Recycling}} = \sum_j \sum_v \left( IC_{j,v,t}^{\text{Material}} + IC_{j,v,t}^{\text{Chemical}} + IC_{j,v,t}^{\text{Energy}} + OC_{j,v,t}^{\text{Material}} + OC_{j,v,t}^{\text{Chemical}} + OC_{j,v,t}^{\text{Energy}} \right) \tag{29}
\]

Incineration and landfill operating costs in the waste generation region \( r \) at time \( t \) are included in the treatment cost. In the recycling cost, the investment and operating costs of the recycling method in the potential region \( j \) with volume \( v \) at time \( t \) are calculated.

The operating costs for treatment facilities are calculated using the following formulas:

\[
OC_{r,t}^{\text{Incineration}} = \text{NETF}_{r,1} \times ETO_{r,1} \quad \forall r,t \tag{30}
\]

\[
OC_{r,t}^{\text{Landfill}} = \text{NETF}_{r,2} \times ETO_{r,2} \quad \forall r,t \tag{31}
\]

\[
OC_{r,t}^{\text{Incineration and OC}_{r,t}^{\text{Landfill}}} \text{denote the operating costs for the treatment facilities in region } r \text{ at time } t. \text{ NETF}_{r,1} \text{ and NETF}_{r,2} \text{ represent the number of incineration and landfilling facilities in region } r, \text{ respectively. } ETO_{r,1} \text{ and ETO}_{r,2} \text{ represent the operating costs for treatment facilities in region } r.
\]

The capacity and potential region of each recycling facility is determined using the following formulas:

\[
\sum_r (PET_{r,t} \times S_{r,j,3,t}) \leq \sum_v \left( NR_{j,v,t}^{\text{Material}} \times Cap_{3,v}^{\text{Recycling}} \right) \quad \forall j,t \tag{32}
\]

\[
\sum_r (\text{Chemical}_{r,t} \times S_{r,j,4,t}) \leq \sum_v \left( NR_{j,v,t}^{\text{Chemical}} \times Cap_{4,v}^{\text{Recycling}} \right) \quad \forall j,t \tag{33}
\]

\[
\sum_r (RRO_t \times \text{OTHER}_{r,t} \times S_{r,j,5,t}) \leq \sum_v \left( NR_{j,v,t}^{\text{Energy}} \times Cap_{5,v}^{\text{Recycling}} \right) \quad \forall j,t \tag{34}
\]

\[
NR_{j,v,t}^{\text{Material}}, NR_{j,v,t}^{\text{Chemical}} \text{and} NR_{j,v,t}^{\text{Energy}} \text{represent the number of recycling facilities in potential region } j \text{ with volume } v \text{ at time } t. C \text{ Cap}_{3,v}^{\text{Recycling}},
\]

\[
Cap_{4,v}^{\text{Recycling}}, \text{ and} Cap_{5,v}^{\text{Recycling}} \text{are the capacity of each recycling facility with volume } v.
\]

The number of recycling facilities should not decrease compared to the previous period.

\[
NR_{j,v,t}^{\text{Material}} \geq NR_{j,v,t-1}^{\text{Material}} \quad \forall j,v,t \geq 2 \tag{35}
\]

\[
NR_{j,v,t}^{\text{Chemical}} \geq NR_{j,v,t-1}^{\text{Chemical}} \quad \forall j,v,t \geq 2 \tag{36}
\]

\[
NR_{j,v,t}^{\text{Energy}} \geq NR_{j,v,t-1}^{\text{Energy}} \quad \forall j,v,t \geq 2 \tag{37}
\]

These constraints ensure that recycling facilities remain in place after the previous period when constructed in the potential region \( j \) with volume \( v \) at time \( t \).

The initial investment cost for recycling facilities includes the cost of the land.

\[
IC_{j,v,t}^{\text{Material}} = NR_{j,v,t}^{\text{Material}} \times IVC_{3,v}^{\text{Recycling}} \times TAC_{3,j} \quad \forall j,v,t = 1 \tag{38}
\]

\[
IC_{j,v,t}^{\text{Chemical}} = NR_{j,v,t}^{\text{Chemical}} \times IVC_{4,v}^{\text{Recycling}} \times TAC_{4,j} \quad \forall j,v,t = 1 \tag{39}
\]

\[
IC_{j,v,t}^{\text{Energy}} = NR_{j,v,t}^{\text{Energy}} \times IVC_{5,v}^{\text{Recycling}} \times TAC_{5,j} \quad \forall j,v,t = 1 \tag{40}
\]

\[
IC_{j,v,t}^{\text{Material, IC}_{j,v,t}^{\text{Chemical}}} \text{and} IC_{j,v,t}^{\text{Energy}} \text{are the investment costs of recycling facilities in the potential region } j \text{ with volume } v \text{ at time } t. IVC_{3,v}^{\text{Recycling}}, IVC_{4,v}^{\text{Recycling}} \text{and} IVC_{5,v}^{\text{Recycling}} \text{denote the construction costs of each recycling facility with volume } v. TAC_{3,j}, TAC_{4,j} \text{and} TAC_{5,j} \text{represent the land costs of each recycling facility in the potential region } j.
\]

The investment cost for adding recycling facilities over time is calculated using the following formulas:

\[
IC_{j,v,t}^{\text{Material}} = \left( NR_{j,v,t-1}^{\text{Material}} - NR_{j,v,t-1}^{\text{Material}} \right) \times IVC_{3,v}^{\text{Recycling}} \times TAC_{3,j} \quad \forall j,v,t \geq 2 \tag{41}
\]

\[
IC_{j,v,t}^{\text{Chemical}} = \left( NR_{j,v,t-1}^{\text{Chemical}} - NR_{j,v,t-1}^{\text{Chemical}} \right) \times IVC_{4,v}^{\text{Recycling}} \times TAC_{4,j} \quad \forall j,v,t \geq 2 \tag{42}
\]

\[
IC_{j,v,t}^{\text{Energy}} = \left( NR_{j,v,t-1}^{\text{Energy}} - NR_{j,v,t-1}^{\text{Energy}} \right) \times IVC_{5,v}^{\text{Recycling}} \times TAC_{5,j} \quad \forall j,v,t \geq 2 \tag{43}
\]

Over time, after the initial period, recycling facilities are added (Eq. (35), (36), and (37)). Suppose that some facilities become redundant; in that case, the number of new facilities at time \( t \) is

## Page 7

By integrating Eqs. (25)–(27) and (32)–(34), the number of trucks with volume \(v\) is chosen to transport waste to recycling facilities in region \(j\) with volume \(v\). These integrated equations establish the relationship between the trucks from the waste region \(r\) and the facilities in the recycling region \(j\).

The operating cost for recycling facilities is calculated considering the number of facilities and their volume.

\[
OC_{j,v,t}^{\text{Material}} = NR_{j,v,t}^{\text{Material}} \times OP_{3,v}^{\text{Recycling}} \quad \forall j, v, t \tag{47}
\]

\[
OC_{j,v,t}^{\text{Chemical}} = NR_{j,v,t}^{\text{Chemical}} \times OP_{4,v}^{\text{Recycling}} \quad \forall j, v, t \tag{48}
\]

\[
OC_{j,v,t}^{\text{Energy}} = NR_{j,v,t}^{\text{Energy}} \times OP_{5,v}^{\text{Recycling}} \quad \forall j, v, t \tag{49}
\]

\[
OC_{j,v,t}^{\text{Material}}, OC_{j,v,t}^{\text{Chemical}}, \text{ and } OC_{j,v,t}^{\text{Energy}} \text{ denote the operating costs of each recycling method in the potential region } j \text{ with volume } v \text{ at time } t.
\]

\[
OP_{3,v}^{\text{Recycling}}, OP_{4,v}^{\text{Recycling}}, \text{ and } OP_{5,v}^{\text{Recycling}} \text{ represent the operating cost of each recycling method with volume } v.
\]

The revenue from the recycling facilities is calculated considering the feedstock quantity and their efficiency.

\[
P_{j,t}^{\text{Material}} = \sum_r (S_{r,j,3,t} \times PET_{r,t} \times PF_3) \quad \forall j, t \tag{50}
\]

\[
P_{j,t}^{\text{Chemical}} = \sum_r (S_{r,j,4,t} \times \text{Chemical}_{r,t} \times PF_4) \quad \forall j, t \tag{51}
\]

\[
P_{j,t}^{\text{Energy}} = \sum_r (S_{r,j,5,t} \times \text{RRO}_t \times \text{OTHER}_{r,t} \times PF_5) \quad \forall j, t \tag{52}
\]

\[
P_{j,t}^{\text{Material}}, P_{j,t}^{\text{Chemical}}, \text{ and } P_{j,t}^{\text{Energy}} \text{ represent the revenue of each recycling facility in the potential region } j \text{ at time } t. \text{ However, } PF_3, PF_4, \text{ and } PF_5 \text{ denote the profit from each method. Binary variables are used to match potential region } j \text{ at time } t.
\]

Total revenue is calculated using the following formula:

\[
P^{\text{Revenue}} = \sum_j \left( P_{j,t}^{\text{Material}} + P_{j,t}^{\text{Chemical}} + P_{j,t}^{\text{Energy}} \right), \tag{53}
\]

4.6. Environment

This model evaluates environmental impact by considering \(\text{SO}_x, \text{NO}_x, \text{ and } \text{CO}_2\), which are critical factors in air pollution. These environmental factors are discharged during recycling and must comply with Korean air environmental standards (Trnka, 2020). Consequently, thresholds are suggested for each potential region when constructing recycling facilities.

\[
C^{\text{Environment}} = \sum_{j,t} \left\{ \left( CO_{j,t}^{\text{Material}} + CO_{j,t}^{\text{Chemical}} + CO_{j,t}^{\text{Energy}} \right) \times CC + \left( SO_{x,t}^{\text{Material}} + SO_{x,t}^{\text{Chemical}} + SO_{x,t}^{\text{Energy}} \right) \times SC + \left( NO_{x,t}^{\text{Material}} + NO_{x,t}^{\text{Chemical}} + NO_{x,t}^{\text{Energy}} \right) \times NC \right\} \tag{54}
\]

\[
CO_{j,t}^{\text{Material}}, CO_{j,t}^{\text{Chemical}}, \text{ and } CO_{j,t}^{\text{Energy}} \text{ represent the total } \text{CO}_2 \text{ emissions from each recycling facility in the potential region } j \text{ at time } t.
\]

\[
SO_{x,t}^{\text{Material}}, SO_{x,t}^{\text{Chemical}}, \text{ and } SO_{x,t}^{\text{Energy}} \text{ denote the total } \text{SO}_x \text{ emissions from each recycling facility in the potential region } j \text{ at time } t.
\]

\[
NO_{x,t}^{\text{Material}}, NO_{x,t}^{\text{Chemical}}, \text{ and } NO_{x,t}^{\text{Energy}} \text{ represent the total } \text{NO}_x \text{ emissions from each recycling facility in the potential region } j \text{ at time } t.
\]

\[
CC, SC, \text{ and } NC \text{ represent the carbon credit cost for } \text{CO}_2 \text{ and the environmental cost for } \text{SO}_x \text{ and } \text{NO}_x.
\]

\[
CO_2 \text{ emissions from the recycling facilities are calculated by considering each factor } (CO_2, CO_2, \text{ and } CO_2):
\]

\[
CO2_{j,t}^{\text{Material}} = \sum_r (S_{r,j,3,t} \times PET_{r,t} \times CO_2) \quad \forall j, t \tag{55}
\]

\[
CO2_{j,t}^{\text{Chemical}} = \sum_r (S_{r,j,4,t} \times \text{Chemical}_{r,t} \times CO_2) \quad \forall j, t \tag{56}
\]

\[
CO2_{j,t}^{\text{Energy}} = \sum_r (S_{r,j,5,t} \times \text{RRO}_t \times \text{OTHER}_{r,t} \times CO_2) \quad \forall j, t \tag{57}
\]

\[
SO_x \text{ emissions from the recycling facilities are calculated by considering each factor } (SO_x, SO_x, \text{ and } SO_x):
\]

\[
SO_x_{j,t}^{\text{Material}} = \sum_r (S_{r,j,3,t} \times PET_{r,t} \times SO_x) \quad \forall j, t \tag{58}
\]

\[
SO_x_{j,t}^{\text{Chemical}} = \sum_r (S_{r,j,4,t} \times \text{Chemical}_{r,t} \times SO_x) \quad \forall j, t \tag{59}
\]

\[
SO_x_{j,t}^{\text{Energy}} = \sum_r (S_{r,j,5,t} \times \text{RRO}_t \times \text{OTHER}_{r,t} \times SO_x) \quad \forall j, t \tag{60}
\]

\[
NO_x \text{ emissions from the recycling facilities are calculated using the following formulas:}
\]

\[
NO_x_{j,t}^{\text{Material}} = \sum_r (S_{r,j,3,t} \times PET_{r,t} \times NO_x) \quad \forall j, t \tag{61}
\]

\[
NO_x_{j,t}^{\text{Chemical}} = \sum_r (S_{r,j,4,t} \times \text{Chemical}_{r,t} \times NO_x) \quad \forall j, t \tag{62}
\]

\[
NO_x_{j,t}^{\text{Energy}} = \sum_r (S_{r,j,5,t} \times \text{RRO}_t \times \text{OTHER}_{r,t} \times NO_x) \quad \forall j, t \tag{63a}
\]

\[
NO_x, NO_x, \text{ and } NO_x \text{ are the } \text{NO}_x \text{ emission factors for each recycling facility.}
\]

\[
SO_x \text{ and } NO_x \text{ have a critical impact on air pollution. Therefore, these emissions from recycling facilities are limited for each potential region to comply with Korean air environmental standards in this study (Trnka, 2020).}
\]

\[
pSO_x_{j,t}^{\text{Material}} + pSO_x_{j,t}^{\text{Chemical}} + pSO_x_{j,t}^{\text{Energy}} \leq L^{SO_x} \quad \forall j, t \tag{63b}
\]

\[
pNO_x_{j,t}^{\text{Material}} + pNO_x_{j,t}^{\text{Chemical}} + pNO_x_{j,t}^{\text{Energy}} \leq L^{NO_x} \quad \forall j, t \tag{64}
\]

\[
pSO_x_{j,t}^{\text{Material}}, pSO_x_{j,t}^{\

## Page 8

5.1. Optimal facility design

Fig. 2 presents the optimal design of the PWRSCN model for 2025–2060. S, M, and L represent small, medium, and large facilities, respectively, with the numbers indicating the quantity of each facility. The PWRSCN includes material recycling, chemical recycling, energy recovery, and sorting facilities. The red line represents new facilities added in each period.

Two large material recycling facilities will be constructed in region R10 starting in 2025. Five large chemical recycling facilities will be constructed in region R15. A large energy recovery facility will be constructed in regions R12 and R13. In 2042, the multi-period model suggests that one material recycling facility each is added in R10 (large) and R15 (medium). One large chemical recycling facility is built in R10 and R15 each. A medium energy recovery facility is added in region R14. However, there is a new medium sorting facility in region R5. Only R5 has excess plastic waste from the existing sorting facility’s capacity. Chemical recycling and energy recovery facilities will be constructed in the final supply chain network design in 2060. The chemical recycling facilities are built in regions R10 (small) and R15 (large and medium). A large energy recovery facility is built in region R14. These designs consider limited area size and environmental factors such as \(SO_x\), \(NO_x\), and \(CO_2\).

## Page 9

and CO\(_2\).  

Fig. 3 illustrates the optimal design for plastic waste recycling across Korea, comparing multi-period (left) and single-period (right) models. The single-period model has fewer and smaller recycling and sorting facilities than the multi-period model. In the single-period model, region R12 has no recycling facility, unlike in the multi-period model. The multi-period model requires five regions for plastic waste recycling, whereas the single-period model only requires four. The total volume of plastic waste is the same in both models; however, the multi-period model requires a larger capacity because waste generation increases over time, with the final period’s waste being 30% greater than in the single period. The multi-period model has a more distributed and dynamic allocation of facilities over time, optimizing capacity and processing efficiency. In contrast, the single-period model presents a static allocation, highlighting the potential benefits of a multi-period approach in adapting to waste generation and processing changes over time.

5.2. Optimal transportation route

Fig. 4 illustrates the optimal transportation routes for material recycling in Korea between 2025 and 2060, highlighting three time periods and revealing how the transportation network evolves to accommodate changing recycling needs. Each map displays the locations of recycling facilities and the optimal routes connecting them. The routes are represented by red dashed lines, which indicate service to region R15. The regions highlighted in green represent areas with material recycling. The first map depicts the initial setup in 2025, presenting the key region constructing a material recycling route in R10 from the entire region. The second map illustrates the expanded network by 2042, with additional routes to and from R15, enhancing connectivity and efficiency. The third map presents the optimized 2060 network, demonstrating a comprehensive and well-integrated transportation system that maximizes material recycling efficiency across the country, considering the increase in waste generation. Specifically, region R10 waste is transported to R15 because R1 generates substantial waste. The waste from region R10 is directed to R15 to optimize transportation costs and the capacity of material recycling facilities.

Fig. 5 illustrates the optimal transportation routes for chemical recycling in Korea between 2025 and 2060. The red dashed lines indicate routes serving region R10, while the other routes serve region R15. The regions highlighted in blue represent areas with chemical recycling. The first map reveals the initial setup in 2025, with chemical recycling facilities constructed in region R15. The second map illustrates the expanded 2042 network, with additional routes to and from R10. The third map presents the optimized network for chemical recycling routes.

## Page 10

Table 1Optimal cost of the multi-period and single-period (US\$).

|                      | Multi-period | Single-period |
|----------------------|--------------|--------------|
| Total cost            | 2.46E+13     | 1.90E+13     |
| Investment cost of sorting facility | 1.26E+07 | 1.20E+07 |
| Operating cost of sorting facility | 5.53E+07 | 6.16E+07 |
| Transportation cost   | 5.11E+10     | 5.24E+10     |
| Investment cost of recycling facility | 2.46E+13 | 1.89E+13 |
| Operating cost of recycling facility | 5.75E+08 | 5.56E+08 |
| Operating cost of treatment facility | 3.76E+10 | 3.76E+10 |
| Environmental cost of all process | 8.63E+08 | 8.83E+08 |
| Profit from all recycling facilities | 4.20E+10 | 4.31E+10 |

in 2060. Compared to the other periods, waste from region R7 is transported to R10 in 2060. Similar to the material recycling network, waste from the southern region is directed to R15. A large facility is not constructed in the southern region to minimize total costs. Instead, waste is routed to region R10.

Fig. 6 illustrates the optimal transportation routes for energy recovery facilities in Korea between 2025 and 2060. The red lines indicate routes serving region R14; however, the blue dashed lines indicate routes serving region R12, and the other routes serve region R13. The regions highlighted in red represent areas with energy recovery facilities. The first map presents the initial setup in 2025, with energy recovery facilities constructed in regions R14 and R13. The second map illustrates the expanded 2042 network, with additional facilities constructed in region R12; hence, the blue dashed lines indicate additional routes. The third map presents the optimized network for energy recovery routes in 2060. Compared to the other periods, waste from region R1 is transported to region R14 in 2060. Similar to the material and chemical recycling networks, this network minimizes total costs while considering increasing waste and environmental impact. This is because the energy recovery method discharges more environmental pollutants than other recycling methods.

5.3. Economic assessment and sensitivity analysis

Table 1 presents the optimal cost analysis for the multi- and single-period models across various cost categories, comparing the costs incurred under both modeling approaches and highlighting differences in expenditure and efficiency. The investment cost of sorting facilities is slightly higher in the multi-period model (1.26E+07) than in the single-period model (1.20E+07), suggesting that, over multiple periods, region R5 requires more large facilities. Conversely, the operating cost of sorting facilities is higher in the single-period model (6.16E+07) than in the multi-period model (5.53E+07), indicating that operational efficiency improves when planning is spread across multiple periods, allowing for better resource allocation. In the single-period model, the higher cost is attributed to the immediate installation of sorting facilities in the R5 region from the start of the model, resulting in higher upfront costs. In contrast, the multi-period model allows for a phased and strategic facility installation, spreading out the costs and optimizing resource allocation over time, ultimately reducing overall operating costs. Both models have similar transportation costs, with the multi- and single-period models at 5.11E+10 and 5.24E+10, respectively. This difference, such as the sorting facility's operating cost, is evident despite the multi-period model only slightly optimizing the transportation routes. This is because the multi-period model offers route flexibility over time. The investment cost of recycling facilities is significantly lower in the single-period model (1.89E+13) than in the multi-period model (2.46E+13), indicating that the latter requires more facilities than the former. The difference in recycling operational costs is marginal, with the multi-period model at 5.75E+08 and the single-period model at 5.56E+08. Similarly, no difference exists in the operational costs of the treatment facility in the multi- and single-period models at 3.76E+10, and neither scenario requires additional treatment facilities.

Fig. 7. Results of sensitivity analysis.

## Page 11

The environmental costs are also similar, with the multi- and single-period models at 8.63E+08 and 8.83E+08, respectively. This suggests that environmental costs remain relatively stable regardless of the period considered, though the multi-period approach slightly improves. Finally, the revenue generated is higher in the single-period model (4.31E+10) than in the multi-period model (4.20E+10), likely due to immediate revenue recognition in the former. In contrast, the multi-period model may delay revenue realization across the planning horizon. These two comparisons illustrate both the development of long-term strategies and the realization of immediate revenue for recycling plastic waste. The application of Korea's own waste treatment approach resulted in recycling facilities being installed in all regions. While this scenario drastically reduced transportation costs, the overall cost actually increased to 2.33E+15. These results demonstrate that organizing Korea into a single, integrated network could significantly reduce the total cost required for waste treatment.

Economic changes due to external factors can indeed affect business operations and introduce uncertainties that impact sustainability. To address these issues and assess the reliability of our model's results, we conducted sensitivity analyses on key economic factors (Jung, S. and Ahn, Y., 2025). Based on the results of the optimal cost analysis, four key factors were identified as influential to the economic feasibility of the recycling facility: sales price, investment cost, land price, and waste generation. To assess the sensitivity of the model to these parameters, each was subjected to a ±20% variation in value (Jung, H. and Ahn, Y., 2025).

As shown in Fig. 7, a ±20% variation in these parameters revealed differing levels of influence on the total cost. Among the analyzed factors, the amount of plastic waste had the greatest impact on total cost, with a 20% increase leading to a rise of +23.55% (+0.58E+13) and a 20% decrease resulting in a reduction of -22.42% (-0.55E+13). Both the investment cost of recycling facilities and land cost showed identical effects, with a ±20% variation causing a ±19.96% change in total cost (±0.49E+13). In contrast, the recycling product cost exhibited minimal influence, with only a ±0.03% change (±0.0008E+13) for the same variation. These results highlight that the amount of plastic waste is the most critical factor affecting total costs, emphasizing its importance in economic assessments and decision-making. Conversely, recycling product costs has negligible effects on overall economics, indicating lower sensitivity to price fluctuations. This sensitivity analysis provides valuable insights into the uncertainties within the recycling network and supports the development of strategies to enhance its economic stability and efficiency.

### Table 2
Total SO\(_x\) and NO\(_x\) emission (kg).

| Material Recycling | Multi-period | Single-period | Multi-period | Single-period |
|---------------------|--------------|--------------|--------------|--------------|
| Chemical Recycling | 87,959.3     | 90,472.3     | 270,644      | 278,376      |
| Energy Recovery     | 227,885      | 227,278      | 9,297.71     | 9,322.58     |

### 5.4. Environmental impact

Fig. 8 presents a comparative analysis of the environmental impacts, specifically focusing on CO\(_2\) emissions, under multi- and single-period models across three recycling methods: material recycling, chemical recycling, and energy recovery. The multi-period model results in lower CO\(_2\) emissions from material recycling compared to the single-period model, indicating that multi-period planning can optimize processes to reduce carbon emissions. Regarding chemical recycling, CO\(_2\) emissions are higher in the single-period model than in the multi-period model. This suggests that the multi-period model's phased approach allows for better management and reduction of CO\(_2\) emissions over time. Both models have similar CO\(_2\) emissions levels in energy recovery, with a slight reduction in the multi-period model, emphasizing the consistent nature of emissions from energy recovery processes. The comparative analysis of environmental impacts between the single- and multi-period models reveals the advantages of extended planning horizons in reducing emissions. Applying these three recycling methods leads to an approximately 78% decrease in total CO\(_2\) emissions compared to the general incineration method.

Table 2 presents a comparative analysis of the environmental impacts, focusing on NO\(_x\) and SO\(_x\) emissions, under multi- and single-period models across three recycling methods. The SO\(_x\) and NO\(_x\) emissions are lower in the multi-period model than in the single-period model. These environmental and CO\(_2\) emission results indicate that the multi-period strategy is better than the single-period approach when considering environmental impact.

### 6. Conclusions

This study optimized the plastic waste supply chain for recycling in South Korea. The optimal model results reveal that the multi-period model for plastic waste recycling is superior to the single-period model in terms of environmental impact, facility requirements, and overall sustainability. Specifically, both models reduce CO\(_2\) emissions substantially (approximately 78%) than general incineration, with the multi-period model also resulting in lower SO\(_x\) and NO\(_x\) emissions compared to the single-period model. The multi-period model required a more dynamic and distributed allocation of recycling facilities over time. Consequently, various changes in transportation routes affected by the location of recycling facilities are considered with respect to economic and environmental impacts. The multi-period model incurs higher total costs ($2.27E+13) than the single-period model ($1.74E+13); nonetheless, its operating costs are optimized over time, resulting in improved efficiency. Additionally, the multi-period model demands a more complex and optimized transportation network, which considers managing the increasing waste and changing facility locations, thereby enhancing transportation efficiency. The multi-period model is ultimately more effective in reducing environmental impacts and optimizing resources over time despite the higher initial investments and planning complexity. The application of Korea's waste generation site treatment principle resulted in a total cost of 2.33E+15, as recycling facilities were installed at all sites. However, these results indicate that organizing Korea into a single, integrated network would lead to more effective outcomes. To effectively implement this network,

## Page 12

the model can be adapted to various regions by adjusting input parameters such as land availability, waste composition, and generation rates, providing quantitative insights for optimized waste treatment strategies. While increasing the number of input parameters and dimensions may enhance model complexity, it also improves scalability, allowing the model to flexibly adapt to diverse scenarios and regional contexts. The results of this multi-period network analysis demonstrate that organizing waste treatment into a single network across 16 inland areas of Korea can lead to an economically and environmentally sustainable society. This network, analyzed through this study, provides quantitatively evaluated strategic data for achieving long-term sustainability in Korea's waste management goals and can be utilized in constructing future long-term waste treatment strategies.

**CRediT authorship contribution statement**

Jaepil Cheon: Writing – original draft, Software, Methodology, Funding acquisition, Data curation. Yuchan Ahn: Writing – review & editing, Supervision, Funding acquisition, Conceptualization.

**Funding**

This research was supported by the National Research Foundation of Korea grant funded by the Korean government (MIST) (No. 2021R1G1A1093355), the Daegu Green Environment Center in 2024 (24-04-01-50-54), and the Basic Science Research Program through the National Research Foundation of Korea founded by the Ministry of Education (No. RS-2024-00357800).

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2025.145231.

**Data availability**

The authors do not have permission to share data.

**References**

Ahn, Y.-C., Lee, I.-B., Lee, K.-H., Han, J.-H., 2015. Strategic planning design of microalgae biomass-to-biodiesel supply chain network: multi-period deterministic model. Appl. Energy 154, 528–542. Bahji, S., Omary, S., Feugeas, F., Faqiri, A., 2020. Fresh and hardened properties of concrete containing different forms of plastic waste-A review. Waste Management 113, 157–175. Biakhmetov, B., Li, Y., Zhao, Q., Ok, Y.S., Dostiyarov, A., Park, Y.-K., Flynn, D., You, S., 2024. Comparing carbon-saving potential of the pyrolysis of non-recycled municipal plastic waste: influences of system scales and end products. J. Clean. Prod., 143140 Bing, X., Bloemhof-Ruwaard, J., Chaabane, A., Van Der Vorst, J., 2015. Global reverse supply chain redesign for household plastic waste under the emission trading scheme. J. Clean. Prod. 103, 28–39. Cha, G.-W., Moon, H.J., Kim, Y.-C., Hong, W.-H., Jeon, G.-Y., Yoon, Y.R., Hwang, C., Hwang, J.-H., 2020. Evaluating recycling potential of demolition waste considering building structure types: a study in South Korea. J. Clean. Prod. 256, 120385. Cheon, J., Son, J., Ahn, Y., 2024. Economic and environmental factor-integrated optimal model for plastic-waste sorting. J. Ind. Eng. Chem. 139, 162–174. de León Besolí, E., 2021. MFA OF BELGIUM'S PLASTIC WASTE EXPORTS. Ghent University. Dominic, O.E., Nwagbo, S., Ibekaku, U.K., 2021. CLIMATE CHANGE AND CHALLENGES OF GLOBAL INTERVENTIONS: A CRITICAL ANALYSIS OF KYOTO PROTOCOL AND PARIS AGREEMENT. Ghodrat, M., Abascall Alonso, J., Hagare, D., Yang, R., Samali, B., 2019. Economic feasibility of energy recovery from waste plastic using pyrolysis technology: an Australian perspective. Int. J. Environ. Sci. Technol. 16, 3721–3734.  

Haddil, L.A., AlDosary, A.S., Al-Matar, A.K., Mudallah, O.A., 2016. An optimization model to improve gas emission mitigation in oil refineries. J. Clean. Prod. 118, 29–36. Hao, H., Jiang, C., 2023. The path of transboundary marine plastic waste management in China, Japan, and South Korea from the perspective of the blue economy. Front. Mar. Sci. 9, 1075667. Huysman, S., De Schaepmeester, J., Ragaert, K., Dewulf, J., De Meester, S., 2017. Performance indicators for a circular economy: a case study on post-industrial plastic waste. Resour. Conserv. Recycl. 120, 46–54. Hwang, K.-L., Choi, S.-M., Kim, M.-K., Heo, J.-B., Zoh, K.-D., 2017. Emission of greenhouse gases from waste incineration in Korea. J. Environ. Manag. 196, 710–718. Jang, Y.-C., Lee, G., Kwon, Y., Lim, J.-h., Jeong, J.-h., 2020. Recycling and management practices of plastic packaging waste towards a circular economy in South Korea. Resour. Conserv. Recycl. 158, 104798. Jung, H., Ahn, Y., 2025a. Process design for plastic waste pyrolysis: yield analysis and economic assessment. Comput. Chem. Eng. 194, 109001. Jung, S., Ahn, Y., 2025b. Enhancing profitability in p-xylene production via toluene methylation. Comput. Chem. Eng. 194, 108951. Jung, S., Jung, H., Ahn, Y., 2022. Optimal economic-environmental design of heat exchanger network in naphtha cracking center considering fuel type and CO2 emissions. Energies 15 (24), 9538. Jung, S., Jung, H., Ahn, Y., 2024. Plastic-to-energy: process and economic-environmental assessment of a recycling technology. Process Saf. Environ. Prot. 183, 1051–1058. Kim, J., Jeong, S., 2017. Economic and environmental cost analysis of incineration and recovery alternatives for flammable industrial waste: the case of South Korea. Sustainability 9 (9), 1638. Kshirsagar, A., Shah, M., 2022. Anatomization of air quality prediction using neural networks, regression and hybrid models. J. Clean. Prod. 369, 133383. Kulas, D.G., Zolghadr, A., Chaudhari, U.S., Shonnard, D.R., 2023. Economic and environmental analysis of plastics pyrolysis after secondary sorption of mixed plastic waste. J. Clean. Prod. 384, 135542. Kwon, O., Han, J., 2021a. Organic-waste-derived butyric acid-to-biodiesel supply-chain network: strategic planning design using a deterministic snapshot model. J. Environ. Manag. 293, 112848. Kwon, O., Han, J., 2021b. Waste-to-bioethanol supply chain network: a deterministic model. Appl. Energy 300, 117381. Lee, J., Lim, J., Joo, C., Ahn, Y., Cho, H., Kim, J., 2022. Multiobjective optimization of plastic waste sorting and recycling processes considering economic profit and CO2 emissions using nondominated sorting genetic algorithm II. ACS Sustain. Chem. Eng. 10 (40), 13325–13334. Lee, J.S., Chun, W., Roh, K., Heo, S., Lee, J.H., 2023. Applying real options with reinforcement learning to assess commercial CCU deployment. J. CO2 Util. 77, 102613. Lee, M.-Y., Cho, N.-H., Lee, S.-J., Um, N., Jeon, T.-W., Kang, Y.-Y., 2021. Application of material flow analysis for plastic waste management in the Republic of Korea. J. Environ. Manag. 299, 113625. Lim, J., Ahn, Y., Cho, H., Kim, J., 2022. Optimal strategy to sort plastic waste considering economic feasibility to increase recycling efficiency. Process Saf. Environ. Prot. 165, 420–430. Lim, J., Ahn, Y., Kim, J., 2023. Optimal sorting and recycling of plastic waste as a renewable energy resource considering economic feasibility and environmental pollution. Process Saf. Environ. Prot. 169, 685–696. Liu, M., Wen, J., Feng, Y., Zhang, L., Wu, J., Wang, J., Yang, X., 2022. A benefit evaluation for recycling medical plastic waste in China based on material flow analysis and life cycle assessment. J. Clean. Prod. 368, 133033. Mehta, D., Paliwal, D., Tege, S., Sankhla, V., 2018. Sustainable waste management: an approach towards sustainability. Journal of emerging technologies and innovative research 5 (9), 101–104. Min, D.-K., Rhee, S.-W., 2013. Management of municipal solid waste in korea,

## Page 13

J. Chen and Y. Ahn

