## Page 1

Integrated decision-support methodology for combined centralized-decentralized waste-to-energy management systems design

Elizaveta Kuznetsova<sup>a, c</sup>, Michel-Alexandre Cardin<sup>b, *</sup>, Mingzhen Diao<sup>a</sup>, Sizhe Zhang<sup>a</sup>

<sup>a</sup> Department of Industrial Systems Engineering and Management, National University of Singapore, Singapore  
<sup>b</sup> Dyson School of Design Engineering, Imperial College London, United Kingdom  
<sup>c</sup> GERAD at Department of Mathematics and Industrial Engineering, École Polytechnique Montréal, Canada

ABSTRACT

The rapid expansion of urban populations and concomitant increase in the generation of municipal solid waste (MSW) exert considerable pressure on the conventional centralized MSW management system and are beginning to exceed disposal capacities. To tackle this issue, the conventional centralized MSW management system is more likely to evolve toward a more decentralized system with smaller capacity waste treatment facilities that are integrated at different levels of the urban environment, e.g., buildings, districts, and municipalities. In addition, MSW can become an important urban resource to address the rising energy consumption through waste-to-energy (WTE) technologies capable of generating electricity, heat, and biogas. This shift toward the combined centralized-decentralized waste-to-energy management system (WtEMS) requires an adapted decision-support methodology (DSM) that can assist decision-makers in analyzing MSW generation across large urban territories and designing optimal long-term WtEMS.

The proposed integrated DSM for WtEMS planning relies on: i) an MSW segregation and prediction methodology, ii) an optimization methodology for the deployment of multi-level urban waste infrastructure combining centralized and decentralized facilities, and iii) a multi-criterion sustainability framework for WtEMS assessment. The proposed DSM was tested on a case study that was located in Singapore. The proposed WtEMS not only reduced the total operational expenses by about 50%, but also increased revenues from electricity recovery by two times in comparison with the conventional MSW management system. It also allowed more optimal land use (capacity-land fragmentation was reduced by 74.8%) and reduced the size of the required transportation fleet by 15.3% in comparison with the conventional MSW system. The Global Warming Potential (GWP) was improved by about 18.7%.

1. Introduction

Over the past decades, the global urban population increased significantly, has reached 3.9 billion residents, and is projected to increase 66% by 2050 [1]. The disparity between urban and rural populations will become drastic for some regions, with about 90% of the population living in cities and driving the creation of large mega-cities [1]. Continuous urbanization amplifies challenges related to the adequate delivery of basic services and infrastructure to ensure a minimum quality of life for the residents [2]. One of these challenges concerns the efficient management of municipal solid waste (MSW), the amount of which is expected to increase from 1.3 billion tons per year in 2012 to almost 2.2 billion tons per year in 2025 [3].

Classical strategies for MSW management rely on incineration, sanitary landfills, and open dumps. For Organisation for Economic Cooperation and Development (OECD) countries, incineration covered 21% of waste, whereas sanitary landfills hosted more than 42% of MSW generated in 2012 [3]. In AFR countries, 78% was sent to open dumps and 88% was landfilled [3].

More recently, several countries started their journeys toward more responsible MSW management, with an emphasis on increasing resource recovery and decreasing waste disposal. Countries with modest land territories showed exemplary results in achieving waste management goals by transforming their disposal space shortage bottleneck into a driver for the deployment of sustainable MSW management. Japan went under an 11% threshold of MSW disposal rates by promoting new waste management incentives starting in 1970 [4]. South Korea decreased its landfill rate from over 90% in the 1980s to under 10%, while its recycling rate increased to 80% [5]. Germany reduced the number of landfill sites from 50,000 in 1950–300 in 2016, and is planning to recommission all remaining landfills by 2022 [6]. Belgium is regarded as one of the top performers in waste

## Page 2

<table>Nomenclature

## Page 3

relieve the pressure on existing centralized landfill infrastructures. This new combined waste management system will become integral to the city metabolism that is aimed at eliminating waste and pollution resulting from residents, municipal activities, and businesses. An urban-integrated MSW management framework will further contribute to mitigating climate change. A relatively modest effort toward waste source segregation and recovery can lead to a considerable environmental improvement [16] and even conversion of the waste management system into a carbon sink [17].

While a wide range of waste management planning tools [18] and, more specifically, decision-support tools [19] exists, they are not adapted for current planning conditions and may not always accommodate planners' concerns. Indeed, a better understanding of the factors related to multi-level centralized and decentralized waste treatment, resource recovery, and associated economic outcomes are required in modern planning tools. Additional considerations include extended environmental, social, and urban planning constraints (e.g., available land and transportation limitations) and clear solution benchmarking. This is confirmed by the ongoing international initiatives for the development of digital and data-driven management systems, e.g., in Amsterdam [20] and Singapore [21].

A decision-support methodology (DSM) is required to establish a more systematic long-term system planning approach that capitalizes on the examples of the foremost countries in terms of implementing MSW management strategies. The DSM must allow a successful transfer of MSW management practices between counties, while considering local peculiarities and constraints. Extensive work is still required for the development of coherent MSW management solutions in an urban context in the presence of multiple stakeholders and decision factors [16]. Thus, the focus of this paper is on the development of a novel DSM for MSW recycling that is consistent with this analysis and the hierarchy of MSW management measures defined by DIRECTIVE 2008/98/EC [22].

A detailed review of these recent advancements and their bottlenecks is provided in Section 2. In response to these bottlenecks, the paper addresses the issue of establishing a sustainable WtEMS urban architecture based on MSW source territorial distribution. It does so by developing a novel integrated DSM with a demonstration application.

## Page 4

|Case study|Turbidity divided in 81 provinces|Beijing, China|Syrrha region, Austria|Logan city, Australia|4.0 countries (OECD and non-OECD countries)|Singapore|
|---|---|---|---|---|---|---|
|Expansion variable|Population density, higher regulation ratio, infant mortality rate, number of facilities in small organized industrial districts, agricultural property, adult education, average temperature, and rural area, manpower, and average population density|Activation, manpower, population, and average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average population density, average

## Page 5

and contributions along the following three pillars:

(i) It makes an important advancement toward segregation of MSW sources and modeling of their distribution across large urban territories. The proposed approach explicitly defines the relationship between MSW generation and explanatory variables based on different urban activities and their intensity across large urban territories. This approach requires neither the collection of large data amounts nor extended surveys. In addition, it provides MSW estimations depending on the evolution of the urban landscape defined by urban planners.

(ii) It proposes a methodology for WtEMS design optimization that considers multi-level candidate locations (e.g., at the level of buildings, districts, and global cities) for facilities combining various treatment technologies of different capacities. In addition, it takes into account not only specific urban-planning constraints in transportation flows (when waste can be transported only to one treatment site) but also limitations in land-space occupation. The proposed methodology provides the optimization schedule for MSW treatment facilities deployment over a large planning horizon, alongside optimal waste assignment (i.e., transportation schedule) for different time periods.

(iii) It provides an extended multi-criteria framework as an additional filter to evaluate the compliance of the WtEMS design with economic, environmental, and social indicators. This evaluation method avoids the complexity arising from multi-objective optimization accounting for these factors.

The proposed integrated methodology provides guidance to decision-makers to identify WtEMS with an optimal balance between centralized and decentralized facilities by selecting optimal technologies, their locations, capacities, and waste assignment. A tractable optimization model provides an optimal solution for decision-makers in a reasonable time and illustrates the trade-off between economic, environmental, and social factors.

The remaining sections of the paper are organized as follows. Section 2 provides an extensive literature review related to the three key research pillars for sustainable WtEMS and analyses existing bottlenecks. Section 3 outlines an integrated DSM for sustainable planning of combined centralized-decentralized WtEMS. In Section 4, the methodology is applied to the analysis of a Singapore case study as an illustration. In Section 5, a critical analysis of the proposed methodology is provided and future research directions are identified. Section 5 also concludes with a synthesis and discussion of the main research outputs.

2. Expanded literature review

This section summarizes the main research contributions presented in the introduction by enumerating the major bottlenecks and challenges for each. The analysis relies on the findings of the previously conducted extensive review of existing DSM, such as [19]. It also integrates recent bibliographical references in the area of MSW modeling and prediction, management system optimization, and solution assessment.

The major challenges related to MSW modeling concern the prediction of MSW output based on either the statistics of MSW generation or construction of complex prediction models relying on an available (although extended) number of input parameters (Table 1). The first group of these type of models, such as the one proposed in [23], struggles to capture changes in future MSW trends since their estimations are based on MSW historical data. They also do not account for the impact of other explanatory variables, such as taxes. The second group of prediction techniques involves big data analytics and implementation of extended surveys to perform spatially-distributed predictions [24], or reliance on advanced prediction models that integrate a large number of explanatory variables [25]. However, the relationship between MSW generation and explanatory variables is not usually explicitly identified. In view of this, additional data collection [24-26] and model training [23] may be required to perform MSW estimations for predictions over different time horizons. In addition, only a limited number of studies, such as [24], have attempted to provide global

## Page 6

|Objective function and additional assessment indicators|Objective function|Medium - 5 year planning horizon|Medium - 20 year planning horizon|Short-term - 1 year planning horizon|Long-term - 20 year planning horizon|Medium - 5 year planning horizon|Short-term - 1 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium - 5 year planning horizon|Medium -

## Page 7

estimations of MSW outputs or other subcategories, or to model MSW distribution for urban territories.

The major recent developments involved solving the problems of facility allocation, technology selection, and capacity expansion (Table 2). By extension, these studies can be naturally connected to MSW modeling since optimization models require inputs related to the amounts and location of generated wastes and to assessments of the sustainability of MSW management strategies. However, current optimization approaches usually rely on statistical data related to a specific case study.

Table 3 summarizes the key details of the reviewed optimization approaches for MSW management system deployment.

In most of the papers reviewed, except [32], the optimization models did not include a selection of waste treatment technology for each candidate site. Each candidate site was predefined for the

### I. Waste modelling and prediction

- Waste categorization and distribution across urban territory
- Waste output prediction
- Explanatory variables and operational conditions modelling (e.g., demographic and economic)

- Waste geographical distribution & output prediction
- Operational conditions

- Abstract models of waste treatment technologies:
  - Technical parameters: unit capacity, used resources, conversion efficiency;
  - Economic parameters: unit Capex, O&M etc.;
  - Candidate locations.

- Benchmark:
  - Modelling and evaluation of current MSW(1) strategy

- Operational variables (e.g., resources prices)

- Objectives:
  - Minimizes WtEMS(2) expenses: (CAPEX + OPEX) – Revenues

- III. Multi-dimensional assessment

- Additional sustainability KPI:
  - Deployed treatment capacities and over-deployment rate
  - Reserved land and capacity-land fragmentation factors
  - Pressure on the transportation network: transportation fleet size
  - Global Warming Potential

- Decision variables:
  - decentralized and centralized locations of waste treatment sites;
  - technologies types and number of units to be deployed;
  - time schedule for waste treatment capacities deployment;
  - transportation schedule for different time periods.

- Specific constraints

- Selection of optimal WtEMS(2) design & deployment schedule

(1) MSW – Municipal Solid Waste
(2) WtEMS – Waste-to-Energy Management System

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning
- Optimization

### Time intervals (~year)

- Current (nominal) operational conditions
- Prediction & planning


## Page 8

deployment of a specific waste treatment technology, e.g., incineration or biomass treatment. Although this can be explained by specific urban constraints and requirements, it restricted exploration of the types of technologies considered for deployment at each site. In addition, many studies [32,34,35], did not distinguish between centralized and decentralized waste treatment facilities. This oversight is of note because the maximum treatment capacity for decentralized facilities can be considerably different (e.g., up to \(10^6\) times smaller) than the maximum capacity of centralized facilities. Therefore, decentralized deployment implies different company sizes and business models, which generate different investments and operation costs per ton of waste treated in comparison with the more sizeable centralized facilities.

Another bottleneck is related to the way environmental and social impacts of MSW management systems are integrated as part of the DSM. To avoid compromising computational tractability, multi-objective optimization may require aggregating several objectives into one function, either by converting environmental impacts into an economic unit of global optimization objective [32] or by using a weighting approach to aggregate social risk [30]. Despite allowing easy aggregation, this method may underestimate the weights or prices of different objectives and “hide” their effects on optimization results. Another way to illustrate the optimization trade-off is to perform a classical multi-objective optimization. This may imply greater complexity for the optimization model and can drastically increase the computational burden in comparison with single-objective optimization. This requires a range of assumptions or simplifications to deal with the computational complexity that arises, e.g., by adopting a reference point [29] or obtaining Pareto fronts through optimization of individual objectives [31]. In this view, the attempt to incorporate LCA, or social oriented criteria, into the optimization model poses additional challenges to it, such as the introduction of a greater complexity into the problem, tractability, and the difficulty of aggregating different objectives into one term. To date, no multi-criteria assessment framework based on economic, environmental, and social indicators exists to assess the sustainability of an MSW management system.

3. Integrated Decision Support Methodology (DSM)

The paper proposes an integrated DSM by addressing the aforementioned challenges. In addition, a promising solution to overcome the limitations of individual approaches lies in the combination of modeling, optimization, and assessment frameworks for the development of the extended models. Fig. 2(a) depicts the DSM flowchart composed of three main modules: (1) the waste modeling and prediction, (2) optimization of WtEMS, and (3) a multi-dimensional assessment. In Step 1, the MSW sources are categorized and their distribution across the urban territory is modelled. By relying on the projections for explanatory variables, e.g.,

## Page 9

demographic and economic conditions, this module provides MSW source predictions and helps quantify uncertainties in MSW generation for all planning horizon durations (Fig. 2(b)). These MSW output scenarios, as well as data related to the abstract models of waste treatment technologies, are used as input data in Step 2 focusing on WtEMS optimization. The optimization module encompasses all related technical and cost parameters and, guided by the optimization objective, aims at finding the optimal configuration for the WtEMS. After the optimization module yields an optimal deployment plan, Step 3 evaluates it using a multi-criterion assessment framework. The assessment module uses the base line MSW treatment strategy typically represented by the current MSW treatment with incineration. The waste treatment strategy assessment can be done under projections of future operational conditions, e.g., resource costs or specific urban planning conditions, and can lead to the update of the specific optimization model constraints. In this view, projections of economic conditions and urban planning strategies may lead to adjustments of the optimization constraints related to maximum available local space for waste technology deployment in order to improve the final sustainability key performance indicator (KPI) of the global WtEMS solution. Eventually, after multi-criteria assessment of different WtEMS and comparison with benchmark scenario is done, optimal WtEMS designs with the associated deployment schedule can be selected.

3.1. MSW distribution across urban territories

Several attempts have been made to narrow waste quantification by categories. These attempts are mainly based on long-term campaigns of waste sampling covering large territories and interviews at various stages of the existing MSW management systems. The general tendency of MSW segregation by category is summarized in [3] that discussed similar waste proportions in different regions across the globe.

However, the waste management system is a spatial problem requiring not only knowledge of the global amounts of MSW generated in a territory, but also an understanding of the distribution of these sources across this territory, which is also referred as the “geography of waste”. Indeed, WGS quantification and distribution impact not only the choice of waste treatment technologies, but also waste collection and transportation, e.g., fixed routines for regularly produced waste of large amounts, infrequent schedules for seasonal waste, and upon request collection for irregular and bulky waste types [36]. The waste management system of each territory is defined by its administrative subdivision responsible for performing, organizing (e.g., hiring private companies) and supervising waste management profiles. For example, waste management profiles have been found to differ by metropolitan areas regrouped into regions in Turkey [37], by municipalities in the Metropolitan Region of São Paulo (Brazil) [38], and by urban districts or communes in the municipality of Bamako (Mali) [39]. In this view, the waste management follows the municipal ordinances for collecting waste management taxes and prescribing collection routes, frequency, bin systems, etc. [36].

However, WGS are usually non-uniformly distributed across urban territories depending on residential, commercial, office, industrial and mixed activities subzones, illustrated in Fig. 3(a), with different waste distribution proportions for each waste category. The MSW is broken down into categories and analyzed to determine its sources (i.e., activities subzones) and associated factors affecting its waste generation and distribution (Fig. 3(b)). Subsequently, the activities subzones are analyzed and linked to specific datasets characterizing those subzones. Apart from industry data and population census, historical data on waste generation and distributions will be required for modeling and validation purposes. Another reason to model the waste distribution by administrative subzones lies in the typical availability of datasets by these administrative subdivisions.

The first step to determine the MSW distribution starts with profiling the subzones and waste types for a better understanding of associated explanatory variables. This information can then be used for a weight calculation for each waste type in each subzone. In this view, it is ideal to identify the breakdown of activities in each subzone for accurate modeling of waste distributions, e.g., on manufacturing, retail and construction, and their intensity. However, since such specific information is usually unavailable, more generalized methods and assumptions can be used to obtain waste distributions (Fig. 4).

The procedure for waste distribution modeling across territories is as follows:

1. MSW profiling. Following the example of MSW profiling in Fig. 3(c), MSW must be analyzed and split into categories defined by scenario, s. These categories can be related to the global MSW categories identified and quantified for the whole urban area. The possible activities, responsible for the generation of each of the waste categories in urban territory, along with explanatory variables, must be identified.

2. Activities subzones. The urban territory of interest must be split into the activities subzones, n. This split can be supported by the data issued from urban development strategies (Fig. 3(a)).

3. Administrative subzones. The division of the same urban territory into administrative subzones, i, according to urban governance structure, e.g., by districts (Fig. 3(b)), must be performed.

4. Administrative subzones classification. Each administrative

## Page 10

subzone must be classified by the occupation fraction of each urban activity. The framework proposes the classification into residential, industrial, commercial, natural, mixed, and other types of activities groups.

5. Weight factors calculation. The subzone layer calculates the weightage of each relevant land occupation by different urban activities. For example, under domestic waste, the relevant subzones are residential subzones. In this view, the residential population in each subzone will be weighed against the total residential subzone population to obtain a weight or fraction of the domestic waste generated in each subzone. The sum of all subzones weights is equal to 1.

3.1.1. Domestic waste

Domestic waste is generated from only residential areas and the population is chosen as the weightage factor. The domestic subzone weightage (DSW) for domestic waste is calculated based on its residential population:

\[
DSW_i = \frac{Population_i}{\sum_i Population_i}, \text{ for } i \in C
\]  

(1)

where \(C\) is the set of subzones \(i\) with residential classification.

Subzones that do not have residential occupations have been assigned with a zero weightage for domestic waste.

3.1.2. Non-domestic waste

For non-domestic waste, the intensity of activities has been assumed to be proportional to the territory occupied by this activity, i.e., more land space leads to greater intensity of the activity or business transactions. In this view, the land area is used as the weightage factor. However, commercial spaces are likely to be denser in terms of their activities and, thus, in specific waste generation per land area than the mixed land categories. To take this into account, a modifier matrix is introduced to calculate the effective area matrix (EAM) as a weightage factor appropriately:

\[
EAM_{i,s} = M_{s,n} \cdot A_{i,n} \]
(2)

where \(s\) is the scenario defining MWS categories under consideration, \(n\) is the number of activities/purpose selected for subzone \(i\) classification. The land area matrix, \(A_{i,n}\), is calculated by multiplying an occupation fraction by the land area of the corresponding subzone. In case additional data is available for the explanatory variables influencing MSW generation, the waste output can be adjusted through the Modifier matrix, \(M_{s,n}\). This possibility is discussed further in Section 4.1.

The non-domestic subzone weightage (NDSW) for scenario, \(s\), in subzone, \(i\), is calculated as:

\[
NDSW_{s,j} = \frac{EAM_{i,s}}{\sum_i EAM_{i,s}} \]
(3)

6. Waste distribution. By using global records on the amounts of MSW categories and weight factors for domestic and non-domestic MSW, the actual waste distribution across urban territories is calculated.

3.2. Optimization of waste management

3.2.1. Overview and assumptions for the optimization model

Fig. 5 presents the conceptual superstructure for WtEMS deployment including WGS, energy, and material flows exchanged in the urban territory and surrogate model of waste treatment technology.

The assumptions underlying the optimization model are as follows:

- The term “on-site machine” refers to the decentralized facilities (DF)

---

### Waste-to-Energy Management System flows

- **City infrastructure (e.g., electricity grid & water networks)**
- **Waste-to-Energy Management System flows**
- **City infrastructure (e.g., electricity grid & water networks)**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy Management System flows**
- **Waste-to-Energy

## Page 11

of smaller capacity located in the proximity of each waste source. Conversely, the term "off-site machine" refers to the centralized facility (CF) of larger capacity treating waste flows transported from different WGS.

- Each WGS, as well as the candidate site for deployment, is abstracted as a geographical (waste generation and treatment) node. The distance between a WGS and a candidate site (DF or CF) is calculated based on the longitude and latitude coordinates by applying the triangle location algorithm [40].

- All candidate locations can host various waste treatment technologies targeted by the decision-maker. The on-site installed capacity has to be such that the on-site installed machine can process all waste generated locally without transportation of any outstanding waste to off-site facilities to limit transportation flows.

- The capacities of on-site and off-site Waste Treatment Facility (WTF) cannot be reduced upon deployment.

- The optimization model has been developed using global planning perspectives and does not account for economic relationships between WEMS stakeholders. In this view, no disposal cost or tipping fees have been considered in the model.

- The optimization model for deployment of MSW treatment infrastructure has been formulated conceptually and independently from the MSW source type considered for infrastructure deployment. In this view, the theoretical framework can deal with various types of MSW, e.g., paper and cardboard, horticultural waste and plastic, and associated treatment technologies as model inputs.

3.2.2. Optimization model formulation

The optimization model has been formulated as a mixed integer linear programming (MILP). The objective is to minimize the "absolute" expenses over the long-term period, \( T \), represented as the differences between the total costs (Eq. (6)) and the revenues, \( P_{RV} \), obtained from the resources recovery (Eq. (5)):

\[
\min_{x,y} \left( C_T - P_{RV} \right)
\]

\[
P_{RV} = \sum_{t=0}^{T} \frac{1}{(1+r)^t} \sum_{I} \sum_{A} P_r^0 \cdot \lambda_{a,r}^0 \cdot q_{i,t}
\]

(4)

By taking into account the aforementioned installation cost, \( C_{CAPEX} \), and operation cost, \( C_{OPEX} \), the total WEMS cost, \( C_T \), over a period, \( T \), is defined as the summation of all relevant costs discounted over lifecycle period, \( T \), to obtain the net present value of future cash flows:

\[
C_T = \sum_{t=0}^{T} \frac{1}{(1+r)^t} \left[ C_{CAPEX} + C_{OPEX} \right]
\]

(5)

The optimization problem accounts for the installation cost of WTF for which capacity can be progressively deployed during a long-term planning horizon (from several years up to decades). For more convenience, the investment cost has been divided into two terms: (i) initial investment cost at time \( t = 0 \) and (ii) deployment cost for the remaining future planning horizon for \( t = 1, \ldots, T \):

\[
C_{CAPEX} = \sum_{J} \sum_{L} \sum_{A} c_{a,l}^0 \cdot x_{a,j,l,t}, \quad t = 0
\]

\[
C_{CAPEX} = \sum_{J} \sum_{L} \sum_{A} c_{a,l}^0 \cdot z_{a,l} \cdot (x_{a,j,l,t} - x_{a,j,l,t-1}), \quad t = 1, \ldots, T
\]

(6)

where

\[
z_{a,l} = l^{EoS_a} - (l-1)^{EoS_a}
\]

(7)

The EoS factor has been also integrated in Eqs. (9)–(11) to account for the reduction in variable costs. It is of note that the EoS factors for different costs can vary for different industries and types of plants. However, it has been concluded that many plants exhibit substantial savings due to their increased capacities [41]. For the purpose of this study, the same formulation of EoS based on the capacity expansion has been assumed for fixed and variables costs.

The operational cost, \( C_{OPEX} \), encompasses transportation, \( C_{TRS} \), land use, \( C_{LD} \), operation and maintenance, \( O_{KM} \), \( C_{OM} \), manpower, \( C_{MP} \), cost of additional resources required for waste recovery (e.g., water and electricity inputs), \( C_{RC} \), and pollution cost \( C_{PL} \):

\[
C_{OPEX} = C_{TRS} + C_{OM} + C_{LD} + C_{MP} + C_{PL} + C_{RC}, \quad t \in T
\]

(10)

The transportation cost, \( C_{TRS} \), is proportional to the transportation distances and the amount of waste allocated to each technology installed at candidate site, \( j \):

\[
C_{TRS} = 365 \cdot c^1 \sum_{I} \sum_{J} D_{i,j} \lambda_{a,i,j,t} \cdot \frac{q_{i,t}}{k^2}, \quad t \in T
\]

(11)

Expenditures involving O&M, land use, and manpower are calculated by using Eq. (12), Eq. (13), and Eq. (14), respectively. For simplicity, the EoS factor for these variable costs has been expressed as a function of installed capacity:

\[
C_{OM} = \sum_{A} z_{a,l} \cdot c_a^2 \sum_{L} \sum_{J} x_{a,j,l,t}, \quad t \in T
\]

(12)

\[
C_{LD} = \sum_{L} \sum_{J} \sum_{A} z_{a,l} \cdot c_{a,j}^2 \cdot x_{a,j,l,t}, \quad t \in T
\]

(13)

\[
C_{MP} = \sum_{L} \sum_{A} z_{a,l} \cdot c_{a,l}^2 \sum_{J} x_{a,j,l,t}, \quad t \in T
\]

(14)

The pollution cost \( C_{PL} \) Eq. (15) consists of two parts: (i) the amount of waste transported from the WGS to WTF and (ii) the emissions generated by the waste treatment activities:

\[
C_{PL} = c^5 \left( 365 \cdot e^1 \sum_{I} \sum_{J} \sum_{A} D_{i,j} \lambda_{a,i,j,t} \cdot \frac{q_{i,t}}{k^2} \right) + e^0 \sum_{I} \sum_{J} \sum_{A} \lambda_{a,i,j,t} \cdot (q_{i,t} - u_i^+), \quad t \in T
\]

(15)

It is of note that the pollution cost integrated in the \( C_{OPEX} \) can account for the specific economic measures for the reduction in \( CO_2 \) emissions adopted in different countries.

Finally, during waste recovery, WTF consumes energy and materials (e.g., electricity and water). The expense for the consumption of these resources is monetized with \( C_{RC} \) and is proportional to the quantity of treated waste:

\[
C_{RC} = \sum_{R} p_r^0 \sum_{I} \sum_{J} \sum_{A} m_{a,r}^0 \cdot \lambda_{a,i,j,t} \cdot (q_{i,t} - u_i^+), \quad t \in T
\]

(16)

Eqs. (15) and (16) define the costs of pollution and resource consumption and introduce non-linearity into the optimization model. To linearize it, additional variables \( u_i^+ \) and \( u_i^- \) that are introduced in Eqs. (18) and (19) are used to determine which of the quantity of generated waste, \( q_{i,t} \), or the capacity of the system, \( x_{j,l,t} \), is smaller. The constraint in Eq. (17) ensures that the waste from WGS, \( i \), assigned and transported to technology, \( a \), at candidate site, \( j \), at period, \( t \), cannot be greater than the capacity of this technology, i.e., \( \sum_{i} q_{i,t} - \sum_{j} \sum_{L} x_{j,l,t} \) is equal to zero when \( q_{i,t} > x_{j,l,t} \):

\[
\sum_{i} q_{i,t} - \sum_{j} \sum_{L} x_{j,l,t} = u_i^+ - u_i^-, \quad t \in T
\]

(17)

\[
0 \le u_i^+ \le Mv, \quad t \in T
\]

(18)

\[
0 \le u_i^- \le M(1 - v_i), \quad t \in T
\]

(19)

In addition, the amount of waste sent to a given treatment facility cannot be greater than the installed capacity:

\[
\sum_{I} \lambda_{a,i,j,t} q_{i,t} \le k_a^0 \sum_{L} x_{a,j,l,t}, \quad a \in A

## Page 12

where the WTF has not been installed yet Eq. (21). Also, to limit the number of transportation flows, the waste from one WGS, \(i\), can be transported to one and only one candidate site Eq. (22):

\[
y_{a,i,j,t} \leq x_{a,j,t}, \quad l = 0, a \in A, i \in I, j \in J, t \in T \tag{21}
\]

\[
\sum_j y_{a,i,j,t} = 1, a \in A, i \in I, j \in J, t \in T \tag{22}
\]

Eq. (23) shows that the capacity deployment of technology, \(a\), at each candidate site, \(j\), is progressive. Eq. (24) ensures that the installed capacity cannot be reduced throughout the time:

\[
x_{a,j,l-1,t} \leq x_{a,j,l,t}, \quad a \in A, j \in J, l \in L, t \in T \tag{23}
\]

\[
x_{a,j,l,t-1} \leq x_{a,j,l,t}, \quad a \in A, j \in J, l \in L, t = 1, \ldots, T \tag{24}
\]

It should be noted that the land surface available in each candidate site and its price can be defined by the decision maker in the input parameters as the function of maximum possible installed capacity. For each technology type, \(a\), and at each time step, \(t\), the total installed capacity cannot exceed the limitation of land space reflected by the total number of possible waste treatment units which can be hosted by each candidate site, \(j\):

\[
\sum_l x_{a,j,l,t} \leq K_{a,j}, \quad a \in A, j \in J, t \in T \tag{25}
\]

3.3. Multi-dimension assessment of WtEMS

Although the economic performance remains dominant for WtEMS design optimization, other key performance indicators (KPI) must be taken into consideration in the selection of the optimal WtEMS architecture. Until now, the amount of \(CO_2\) emissions generated by the new waste treatment strategy played the role of this additional non-economic KPI able to evaluate WtEMS sustainability. However, with the progressive shift toward the combined centralized-decentralized strategy, WtEMS becomes an inherent part of the urban environment and warrants a more extended multi-dimensional assessment framework.

The proposed multi-dimensional framework supports the decision-maker in evaluating the WtEMS optimality from the point of view of:

- Deployed capacity. The technological specifications of waste treatment technologies allow their deployment by unit blocks of predefined capacities. In this regard, large centralized facilities are typically composed of "building blocks" of several dozens or hundreds of tons per day capacities. Under some conditions, the optimization model can lead to an important capacity over-deployment to cover the total MSW generation. This over-deployment can create undesirable "lock-in" effects, when the large capital investments but relatively low capital and operating costs can push higher-valued mechanisms of waste recycling (e.g., DF) out of the market [42]. The effectiveness of capacity usage can be quantified through the capacity utilization rate [43] or over-deployment rate as follows:

\[
u = 1 - \frac{\sum_i \sum_j q_{i,l,t}}{K^z} \tag{26}
\]

where \(K^z\) is the total deployed waste treatment capacity. The parameter, \(u\), takes its value from the range of \([0 - 1]\) and tends to zero with increasing capacity usage effectiveness. It is noteworthy that, at the same time, the over-deployment rate represents a reserve capacity that can be useful to deal with uncertainties in waste generation.

- Reserved land. Land use required for the waste treatment facilities deployment can become a critical asset not only in the context of land-constrained territories, such as Singapore and Hong Kong, but also large mega-cities. Indeed, efficient land allocation between municipal activities represents a major challenge in the context of rapidly growing cities [44]. In this regard, the decision-maker must be able to select WtEMS in order to avoid large land occupation at one candidate location and ensure the optimal dispersion of waste treatment capacities across urban territories. Indeed, the capacity dispersion can offer important advantages. The spatial spread of WTF can minimize potential risks due to facility failures, ensure a presence of WTF in different urban districts, and provide a uniform waste distribution across all urban territories. To evaluate this capacity dispersion, the indicator of urban fragmentation index [45] is converted into a capacity-land fragmentation factor as follows:

\[
F = \frac{\sum_j \sum_A \sum_{l,k} k_{a,j}^z s_{j,a,l}^2}{K^z \cdot S^2} \tag{27}
\]

where \(s_{j,a,l}\) is the land surface occupied by unit, \(l\), of technology, \(a\), at candidate site, \(j\). Variable \(k_{a,j}^z\) is the total waste treatment capacity of technology, \(a\), deployed at candidate site, \(j\), and \(S\) is the total surface of case study. Variable \(F\) takes its value from the range of \([0 - 1]\) and tends to zero in case of high capacity-land fragmentation across urban territories.

Of note, this KPI equips the decision-maker with information regarding land occupation required for WtEMS deployment. Its values must be analyzed individually for each particular urban territory, since the decision-maker can aim for low or high capacity-land fragmentation for different urban situations. For example, for dense or land-constrained areas, it can be assumed that a big land portion, i.e., for CF, can be inconvenient. The more feasible alternative is instead to have more dispersed land occupation, i.e., with DF, when the KPI of land-capacity fragmentation will decrease. However, a small KPI may nonetheless generate urban planning challenges since it will imply the need to earmark numerous lots of small land parcels in the city. In this view, the final analysis about the suitability of the WtEMS design based on this KPI must involve urban planners.

- Pressure on the transportation network. Another important KPI concerns the pressure exerted by the WtEMS on the existing urban transportation system. Indeed, detailed evaluation and optimization of the waste transportation routine is typically performed after the problem of WtEMS capacity allocation. The transportation cost is considered in the WtEMS capacity allocation problem; however, this does not enable evaluating the pressure applied by the waste transportation fleet on the urban mobility network. In this view, the additional KPI on the waste transportation fleet has been included in the multi-dimensional assessment framework. The pressure on the transportation network is evaluated through an average number of trucks per day required to transport the MSW from generation source, \(i\), to candidate site, \(j\). It has been calculated based on the results from the optimization model regarding the waste assigned from WGS to WtE facility by using Eq. (11). This indicator gives a first approximation about the fleet size required for waste transportation; however, the number of trucks can be further optimized with geographical information system models for waste collection.

- Global Warming Potential. A carbon emission tax is included in the optimization OPEX for the process and transportation impact. However, pollutant emissions may originate from other waste treatment related processes, e.g., electricity and material consumption, which are not considered in the economic model. In addition, carbon value can be defined based on different economic mechanisms and different criteria across countries. Indeed, one of the major bottlenecks of a carbon tax is related to the difficulty of estimating the real costs of carbon emissions for the environment. The amount of equivalent pollutants from different MSW management strategies was evaluated in terms of their global warming potential in tons of \(CO_2\) equivalent emitted throughout the system lifecycle under consideration:

\[
\begin{align*}
GW_P &= 365 \cdot \sum_j \sum_A \sum_{k,l} k_{a,j,l} \cdot GW_{P}^{great} \\
&\quad + \sum_j \sum_A \sum_{l,k} \sum_{i,a,l} \frac{|a_{i,j,a,l}|}{k^2} \cdot DW_{i,j} \cdot GW_{P}^{transp} \tag{28}
\end{align*}
\]

where \(k_{a,j,l}\) is the waste treatment capacity of technology, \(a\), deployed at candidate site, \(j\), at time period, \(t\). Variable \(a_{i,j,a,l}\) is the amount of waste transported from WGS, \(i\), to the technology, \(a\), located at

## Page 13

candidate site, \( j \), per time period, \( t \). Variables \( GW_{j}^{draft} \) and \( GW_{j}^{transp} \) are the amounts of equivalent \( CO_2 \) emissions associated with operation of waste treatment technology, \( a \), and waste transportation, respectively.

As mentioned in Section 3.2, these factors are already indirectly accounted for in the optimization model through cost functions, i.e., the technology unit, land rental, transportation and emission costs. However, the associated prices cannot fully reflect the importance of these factors. For example, land rental reflects the actual land value but does not allow the direct evaluation of land scarcity. The transportation cost provides estimations of transportation fleet maintenance and fuel cost but does not provide estimations of the pressure exerted by the waste transportation fleet on urban mobility. Therefore, in assessing the WtEMS optimality, the decision-maker needs to assess these additional factors independently from the purely economic-based optimization. To this end, this paper proposes a multi-dimensional assessment framework for the decision-maker after the optimization model has identified the economically-optimal solution.

4. WtEMS in Singapore – waste distribution modeling, system deployment optimization, and design evaluation

This section provides a demonstration of the complex integrated methodology presented in Section 3. It mirrors each subsection to present the outputs and analysis for Singapore based on publicly available information for MSW distribution modeling, WtEMS optimization, and multi-criterion assessment.

4.1. MSW distribution modeling

4.1.1. Urban area profiling and MSW distribution results

By relying on Singapore's 2011 land-use plan [46] that shows subzone activities with the administrative subdivisions of Singapore, the island activities have been classified into five different categories: Residential (R), Nature (N), Commercial (C), Industrial (I), and Other (O) (Fig. 6). The "Other" category consists of special use, infrastructure and areas reserved for further development. As shown in Fig. 6, certain subzones can fall into more than one category due to their diverse land use; such subzones are labeled as Mixed (M).

The assignment of land subzones to specific categories (e.g., residential, industrial) has been done based on a detailed review of all subzone activities, in addition to the [46] map that gives a broad and simplified view and the particular assumptions of the land space these activities occupy. In other words, to some extent, all subzones will include residences, parks, infrastructure installations, and businesses, which makes all subzones mixed by default. However, the goal of this paper is to make a first step toward a "geography of waste" concept and to model waste distributions only from the major waste contributors in each subzone. To identify dominant activities in each subzone, an occupation threshold has been fixed. If land space occupied by an activity in the specific subzone exceeds this threshold, this activity is qualified to be one of the major ones in this subzone. If the subzone accounts for two or more dominant activities, it is qualified as mixed; otherwise, it is qualified according to its major dominant activity. Fig. 6 has been generated with the threshold of 20% of land occupation by activity by subzone.

Table 4 shows the MSW profiling based on its possible sources.

Following this waste profiling, Table 5 identifies the type of waste based on its possible sources, depending on the subzone classification.

The above tables offer insights into the assignment of waste to the different subzones. The classification of the areas was done using qualitative online research and analysis of the land use plan. Categories of land activities present in the administrative subzones are given a score of 1 while those absent are given 0. Based on this analysis, mixed subzones involving more than one activity have been assigned a score between 0 and 1 based on the land space percentage occupied by each activity in each administrative subzone. For this purpose, Singapore's land development plan has been used. Attention should be drawn to the possibility that these scores can be adjusted to reflect different activity densities, e.g., the population density in the respective residential sectors and intensity of commercial activities.

Fig. 7 gives an overview of the available statistical data for waste generation in Singapore from 2003 to 2015. The available data was used to obtain a fixed percentage ratio for waste types falling in both categories. The percentages of domestic and of non-domestic wastes for mixed waste types were estimated to be 60.85% and 39.15%, respectively.

Fig. 8 depicts the example of food waste distribution across Singapore in 2015.

The major sources of food waste generation have been estimated to be Bedok, Woodlands, and Jurong West with 5.9%, 5.1%, and 4.8% of the total Singapore food waste output, respectively. The highly dense residential areas involve a high number of markets, food centers, and restaurants responsible for the considerable food waste generation.

## Page 14

4.1.2. MSW model analysisWhile the calculation based on land area and population may be logical for domestic and non-domestic waste generation, it may present some drawbacks.Firstly, the MSW distribution model considers only basic geographical and demographic attributes. However, more accurate MSW distribution modeling requires more data related to different subzones activities. By considering this, subzones situated remotely from residential areas could be less frequented and may generate less MSW than remote areas holding attraction elements. Accordingly, hotspot places such as Tampines with many conveniently located shopping malls or Geylang with nightlife activities could hold an increased human traffic and, thus, increased waste generation. In addition, the types of waste generated during day and night times can vary. Accordingly, a modifier matrix becomes important to encompass such social and economic parameters in the MSW distribution model. A possible contribution could be in the MSW modeling distribution and urban development areas in order to quantify the attractiveness of different urban areas and, thus, model their MSW distribution. The modifier matrix can be established based on the centrality index quantifying the centrality of a given location by combining the number of people attracted to locations and the range of their activities engaged at these locations [48].Secondly, the MSW distribution uses 12 years of statistical data to obtain the fixed percentage ratios for waste types falling simultaneously in categories of domestic and non-domestic waste. However, for accurate waste profiling, a more detailed analysis is required of the waste categories and activities sources. This work can be done in collaboration with local authorities by holding survey campaigns for waste generation and collection.Moreover, MSW distribution modeling is based on fixed 2015 population census data and land area subzones for weight calculations. In this view, the weights for each subzone will be constant and not change over time. One possible improvement would be to link the MSW distribution model to the prediction of explanatory variables to determine the evolution in domestic and non-domestic MSW. For example, the growth of a subzone population based on projects for development of residential areas or the extent of industrial development based on the opening of new industrial sites could be considered.

4.2. WtEMS design optimization

4.2.1. Optimization model inputThe optimization model can exploit the output of the MSW distribution modeling (Section 4.1) or the specific information of MSW generation provided by a decision-maker. For simplicity, the proposed methodology has been illustrated here through one stream of food waste representing an important portion of the world MSW [49]. The disposal rate of food waste reaches almost 86% for Singapore [47].For the purpose of this study, the WGS have been represented by the nodes of food waste generation in 111 food courts, hawker centers, and markets across Singapore. To estimate the amount of food waste produced daily by each hawker center, waste generation data have been collected in several targeted sources. By using this data, as well as WGS area estimation from the GIS software, the average food waste per unit area has been estimated to be 1.409 kg/m² per day. Under the assumption that the same food waste amount, \( q_{i,t} \), is generated per unit area, the waste output for 111 WGS was estimated (Fig. 9). The amount of waste generated at each WGS, \( i \), has been assumed to grow linearly over the considered lifecycle with a constant increase of 2% per year.Table 4.1 in Appendix A. Table A1 summarizes the data related to possible technologies to be deployed at candidate locations. The first prototype of micro-scale AD technology, considered here for the on-site deployment, was built in 2013 in London (UK) to process urban food waste and continues to operate to date [50]. Currently, three similar pilot plants have been established, with two in Central London [51]. The equivalent large scale AD plant has been considered for the off-site deployment [51]. Although, current waste treatment in Singapore mainly relies on incineration, the technical specifications of the benchmark technology have been defined based on open source data for waste-to-energy technology from [52].Two candidate sites have been preselected for the off-site facilities locations: the reserved construction area in Seletar subzone and the area near the water reclamation plant in Changi. At each candidate site, five AD units can be deployed, subjected to the limitation of available land space. The transportation distances have been calculated between the WGS and these candidate sites, i.e., the average distances from the WGS to candidate sites at Seletar and at Changi are 11.6 km and 17.6 km, respectively.The candidate sites for on-site DF coincide with WGS coordinates. In this view, no specific transportation efforts are needed to ensure the supply of food waste from the WGS to the DF equipped with micro-scale AD. The land cost is assumed to be \( \$15/m^2 \) per year for the industrial areas and \( \$25/m^2 \) per year for residential areas [53]. The \( \text{CO}_2 \) emission tax has been assumed to be \( \$10 \) per ton of \( \text{CO}_2 \) equivalent [54]. The \( \text{CO}_2 \) emissions for food waste transportation has been defined to represent on average 600 g \( \text{CO}_2 \) per kilometer travelled [55]. The electricity price has been fixed to \( \$0.15/kWh \) [56]. The discount rate, EoS factor, and lifecycle duration have been set up to 0.01, 0.8, and 15 year, respectively. The convergence gap has been fixed to 1%.

4.2.2. WtEMS deploymentThe following figures illustrate a progressive deployment of waste treatment infrastructure for Year 1 (Fig. 10(a)), Year 10 (Fig. 10(b)), and Year 15 (Fig. 10(c)) across Singapore. In addition, they depict the

Table 4
Waste type profiles.

| Waste type | Examples | Possible sources | Classification |
|------------|----------|-----------------|---------------|
| Construction Debris | Unwanted material from constructions | Construction Sites | Non-Domestic |
| Used Slag | Waste matter from smelting | Steel Mills | Non-Domestic |
| Ferrous Metals | Steel Cans, Aluminum | Households, Factories | Mixed |
| Wood/Timber | Pallets, Furniture, Crates | Households, Factories | Mixed |
| Horticultural Waste | Tree trunks, Branches | Maintenance of trees | Non-Domestic |
| Paper/Cardboard | Books, Boxes | Households, Offices, Factories | Mixed |
| Food Waste | Meat, Fish, Vegetables | Households, Restaurants | Mixed |
| Plastics | Plastic bottles, Plastic bags | Households, Offices | Mixed |
| Others | - | - | Mixed |

## Page 15

evolution of food waste assignment from the WGS to different WtE CF. The optimization starts with the deployment of AD at Year 1 at both off-site candidate sites of 250 and 200 t/day capacity, respectively. The capacity at site 2 is expanded at Year 3 up to 250 t/day. The DF are deployed progressively throughout the lifecycle to treat food waste exceeding the WtE CF capacity.

The deployment strategy is visible from the detailed cash flows distribution for the entire lifecycle (Fig. 11(a)). The main CAPEX investment for CF deployment is done in Year 1 and another additional CF unit is deployed in Year 3. The DF starts its deployment in Year 2 to deal with waste exceeding the capacity of the WtE CF. Following the increase in the food waste generation, a progressive addition of DF

Fig. 7. Statistical data overview for MSW generation evolution and recycling rates in Singapore from 2003 to 2015 [47].

Fig. 8. Food waste distribution across Singapore in 2015.

## Page 16

treatment capacities continues to be observed in the optimization. The installed capacity proportion of DF/CF reaches about 84% for CF and 16% for DF in the final Year 15.

The discounted cash flow distribution of the total lifecycle is illustrated in Fig. 11(b). It shows that the major expenses are shared by CAPEX, O&M, and manpower costs representing 17.5%, 31%, and 31%, respectively. Resource consumption and transportation expenses occupy around 11.8% and 6.8% of the total lifecycle investment, respectively. At the current levels of carbon price and rent cost, pollution tax and land cost represent 0.4% and 1.4%, respectively, and are not significant in the decision-making.

4.2.3. Sensitivity analysis

4.2.3.1. EoS impact. Fig. 12(a)–(c) illustrates the WtEMS deployment for different EoS factors. The CF is used to treat the majority of the waste generation whereas the DF are used to adjust the installed treatment capacity to tackle the increase in the waste generation.

This deployment is in line with observations done in [57] for the addition of new capacities under the constant growth of demand and a non-zero discount factor. While decreasing the EoS factor (or reinforcement of EoS) and maintaining the same discount factor, it is preferable to build a large capacity earlier in the planning period, even though operators need to pay immediately for capacity that will only be used later. This is confirmed by the evolution of the over-deployment of the total WtEMS capacity for different EoS factors, as illustrated in Fig. 13. The over-deployment peaks are situated in order from EoS = 0.6 to EoS = 1 during the planning lifecycle.

4.2.3.2. Initial capacity input. An important consideration concerns the selection of parameters used by a decision-maker as input to the optimization model. Such inputs will define an optimized WtEMS configuration regarding the sizes of waste treatment vertexes, such as the WTF capacity and edges length that involves the transportation distance. Indeed, the decision-maker must specify the input parameters related to the capacities of waste treatment units, number of units allowed to be deployed, and candidate sites locations that define the distances between the WGS and WTF.

As shown in Section 4.2.2, transportation expenses have a moderate contribution to the total NPV for the case study under consideration. As a consequence, the distance does not exert a significant influence on the deployment results for the case study size similar to Singapore (i.e., several dozens of km) at a similar transportation price. In this regard, the decision-maker has the freedom to predefine candidate sites in this perimeter without considerably affecting the final WtEMS configuration. The analysis below focuses on the impact of the initial waste treatment capacities, preselected for deployment by the decision-maker, on the optimized WtEMS configuration. Indeed, even if the producers of the technologies could offer various waste treatment capacities, the decision-maker's input is required to be more specific. A large range of preselected capacities can lead to waste treatment technologies of various capacity sizes in the deployment solution, resulting in customized and costly WtEMS. Moreover, some capacity sizes selected for deployment can lead to the decreased effectiveness in capacity usage.

The following analysis shows the influence of the initial CF capacities (defined as inputs by decision-maker) on the proportion of CF- and DF-deployed capacities for EoS = 0.8 (Fig. 14).

The WtEMS configuration or CF- or DF-deployed capacities proportions can be affected by the initial input of the CF capacity unit. By minimizing the objective function, the optimization model identifies the optimal WtEMS configurations under different initial input of CF capacities. In this context, for the initial input of CF capacities is equal to 50, 100, and 250 t/day, and the total deployed capacity is composed of about 84% of CF and 16% of DF facilities. For the initial input of CF capacity equal to 150 t/day, the deployed DF portion is reduced to about 1%, whereas for the initial input of CF capacity equal to 200, 300, and 350 t/day, no DF facilities have been deployed.

One possible explanation is related to the fact that the optimization problem searches for the best combination of CF and DF units to address the total waste generation at the most optimal cost. In this view, when the total waste generation exceeds the CF capacity but is insufficient to activate the deployment of another centralized unit, the optimization model deploys a DF to cover this outstanding waste generation. Also, with an increase of the initial input to the CF unit capacity, the EoS influence increases as well. This leads to a situation where the optimization model attempts to rely entirely on the centralized deployment. However, this output can change with the

## Page 17

Fig. 10. Progressive WtEMS deployment over the lifecycle: a) Year 1, b) Year 10, and c) Year 15.

## Page 18

modification of costs associated with CF and DF deployment and operation. In this view, the deployment mechanism for the combined centralized-decentralized WtEMS must be further analyzed in detail. Moreover, this mechanism must be accounted by the decision-makers at the early stage prior to the optimization to achieve the optimal balance between centralized and decentralized capacities suitable for the specific urban territory.

The influence of DF capacities on the deployment results for the combined centralized-decentralized WtEMS has been found to be minor and are therefore not discussed in this paper.

4.3. Multi-dimensional assessment

To assess the performance of the optimized deployment strategy integrating both the CF and DF, the combined WtEMS has been compared with the pure centralized WtE and decentralized MSW management strategies (Table 6). The metrics for the benchmark case, if all generated waste has been processed in the conventional incineration facility, have also been calculated. It was assumed that this conventional treatment is done in the existing facility, which does not require CAPEX investment.

The inputs for the global warming potential (GWP) assessment of different MSW strategies were retrieved from the LCA study by [58] conducted for Singapore. The incineration used for the benchmark was associated with \( 11310^6 \) g CO\(_2\) equivalent/ton of treated waste and the AD with \( 83 \times 10^6 \) g CO\(_2\) equivalent/ton of treated waste. These values were calculated by taking into account the avoidance factor of electricity generation during waste treatment. The GWP input for transportation activities was estimated to be \( 1014 \times 10^6 \) g CO\(_2\) equivalent/km for a six-ton load truck [58].

Table 6 summarizes the core economic indicators from the optimization (Section 4.2) and the multi-dimensional assessment for different MSW management strategies based on i) combined centralized-decentralized WtE facilities, ii) centralized WtE facilities, iii) decentralized WtE facilities integrated in the urban environment, and iv) conventional waste treatment by incineration.

The centralized WtEMS shows good performance in the economic KPI. It requires the lowest CAPEX and OPEX over the planning horizon. In comparison, the deployment of the combined WtEMS incurs more expenses and, as a result, the Total NPV more than doubled in comparison with that of the centralized waste management strategy. The decentralized WtEMS requires important Total NPV related to the deployment of multiple stand-alone facilities and associated infrastructures for local waste treatment. However, it shows slightly higher revenues than the centralized and combined cases due to its slightly better transformation efficiency. All three strategies based on the AD technology perform better than the conventional incineration. More specifically, the proposed combined WtEMS reduces OPEX by half.

## Page 19

Fig. 12. Progressive WtEMS deployment for a) EoS = 0.6, b) EoS = 0.8, and c) EoS = 1.

Fig. 13. Total WtEMS capacity over-deployment for different EoS factors.

and more than doubles revenues in comparison with conventional MSW treatment.

The combined centralized-decentralized case outperforms other waste management strategies in terms of over-deployment of the average capacity, total land surface reserved for treatment facilities, and environmental impact. Indeed, the combined WtEMS allows the optimal combination of large centralized units with micro-scale decentralized facilities. This desirably leads to the minimum rate of the total capacity of over-deployment and land occupation. In addition, the combined WtEMS reduces GWP by about 18.7% in comparison with the conventional strategy and performs slightly better than the purely centralized and decentralized strategies due to the minor over-deployment in capacity.

Although a decentralized WtEMS achieves the least capacity-land fragmentation, the combined WtEMS allows an important decrease in capacity-land fragmentation. The capacity-land fragmentation was reduced by 74.8% in comparison with centralized and conventional waste

## Page 20

global city levels) for facilities combining various treatment technologies of different capacities. The proposed methodology provides the optimization schedule for waste treatment capacity deployment over a large planning horizon together with optimal waste allocation schedule for different time periods. It provides a multi-criteria evaluation framework helping to assess optimal WtEMS design using not only economic criteria, but also environmental and social aspects important for urban planning.

The proposed DSM was tested using a case study for food waste management in Singapore using publicly available information and considering the deployment of a combined centralized-decentralized WtEMS. To identify a sustainable food waste management strategy, the promising technologies of micro- and large-scale AD were successfully tested under real urban conditions and have been considered for deployment. The scale effect for different installations was accounted for in two ways. On the one hand, the optimization methodology explicitly defines models for the decentralized (on-site) technologies of small capacities and the equivalent centralized (off-site) technologies of large treatment capacity. The economic and technical parameters for the technology were established based on the peculiarities of the real installations of different capacities ranges. On the other hand, the decrease in the installation cost with the increase of treatment unit capacities was accounted for through the economy of scale (EoS) for both decentralized and centralized facilities. The capacity utilization was indirectly accounted for in the objective function through the costs and revenues formulation. In this view, the optimization model naturally tends to maximize the capacity utilization of each installation in order to increase their revenues from electricity recovery and to avoid investments for new facilities deployment. The performance of the proposed combined WtEMS was compared with purely centralized, decentralized, and conventional MSM management strategies. The results show that the combined WtEMS reduced total operational expenses by about 50% and increased revenues from electricity recovery almost two-fold in comparison with conventional MSW management. It also allowed more optimal land use (i.e., capacity-land fragmentation was reduced by 74.8%) and reduced the required transportation fleet by 15.3% in comparison with conventional MSW systems. The global warming potential (GWP) was improved by about 18.7%.

Future developments were discussed around major topics related to MSW modeling, optimization of WtEMS deployment, and assessment. The design of cost-efficient and sustainable waste treatment infrastructure requires clear segregation of MSW into categories (e.g., food waste, paper/cardboard, horticultural waste, etc.), estimation of their generation amounts, and distribution across large urban territories. The MSW generation depends on various demographic and economic variables. Moreover, MSW amounts, categories, and generation schedules in different urban subzones can be influenced by various factors, e.g., social attractiveness of urban subzones. A possible axis for future research will be devoted to the development of an explicit MSW generation meta-model by connecting MSW categories with specific

### Table 6
Comparison of MSW management strategies.

| MSW management strategies/parameters | Combined | Centralized | Decentralized | Conventional treatment (existing incineration) | Best |
|----------------------------------------|----------|-------------|---------------|--------------------------------------------|------|
| Total NPV, M$/lifecycle                | -20.82   | -8.82       | -47.57        | -                                        | Centralized |
| Total NPV CAPEX, M$/lifecycle          | -22.18   | -15.66      | -55.02        | -                                        | Centralized |
| Total NPV OPEX, M$/lifecycle           | -100.64  | -94.9       | -98.55        | -202.8                                 | Centralized |
| Total NPV Revenues, M$/lifecycle        | 102      | 101.74      | 106           | 50.87                                    | Decentralized |
| Average capacity over-deployment rate    | 0.022    | 0.055       | 0.11          | -<sup>a</sup>                                   | Combined |
| Total reserved land, m<sup>2b</sup>         | 11,860   | (84.32% for CF and 15.68% for DF) | 12,000 | 12,800 | 12,000 | Combined |
| Land-capacity fragmentation             | 4.09×10<sup>-12</sup> | 1.62×10<sup>-11</sup> | 1.98×10<sup>-13</sup> | 1.62×10<sup>-11</sup> | Decentralized/Combined |
| Average transportation fleet, trucks      | 72       | 85           | -            | 85                                        | Decentralized |
| Global Warming Potential, Mtons CO<sub>2</sub>/lifecycle | 238 | 245.4 | 254.8 | 292.75 | Combined |

<sup>a</sup> Capacity over-deployment for the conventional treatment could appear if currently installed capacity is insufficient to handle the increase in food waste generation and will depend on the capacity of incineration unit assumed for plant expansion.  
<sup>b</sup> Average land use does not take into account the land use by auxiliary installations and equipment (e.g., warehouse, office).

## Page 21

optimization objectives. Under current incentives for high recycling rates, the major factor selecting appropriate type of waste treatment technology remains the type of MSW sources. Indeed, to ensure coverage of the major recycling pathways, the appropriate technology must be identified for each MSW source. Furthermore, to improve the recycling outcomes, different symbiotic cross-relations (i.e., closed material loops) can be considered between major pathways when the resource recovered from treatment of one WMS source can be used in another MSW source technology or urban activity [61]. In this view, DF enables treating MSW locally and closer to final consumers of the recovered resources. However, urban symbiosis brings not only opportunities but also bottlenecks. One of them is that it requires involvement from various stakeholders possibly holding conflicting objectives, which makes the overall decision-making process less straightforward and more complex [16]. In this view, other techniques like graph theory [62] or agent-based modeling [63] may be required to model complex decisions in a multi-stakeholder setting.

However, under current incentives for high recycling rates the major factor for this selection remains number and type of MSW sources identified in the territory. Indeed, to ensure the major recycling pathways, the appropriate technology must be identified for each MSW source. Further, to improve recycling outcomes, different symbiotic cross-relations can be considered between major pathways when the resource recovered from treatment of one WMS source can be used in another MSW source technology or urban activity [61]. This joins the above conclusion on the need of deeper exploration of urban symbiotic relations applied to MSW treatment.

The integration of decentralized technologies into an urban environment leads to reconsideration of urban planning strategies and the increased importance of social cohesion and acceptance [64]. To ensure the sustainability of WtEMS, a proper design approach integrate different perspectives, including environmental and social considerations [65]. In this view, one of the future developments relates to the expansion of the multi-criteria assessment framework in order to include indicators related to social safety. Despite the attempt of [30] to address social risk issues, the proposed methodology still contains some bottlenecks (e.g., equal weighting factors to economic and risk objectives that made the cost dominant and social risk effect approaching zero in the decision framework). In this view, the consideration of social factors requires an appropriate analysis before a more adequate evaluation framework can be proposed.

A more detailed analysis of the empirical deployment strategy and on field diagnostic test can be done through the application of the developed DSM for an MSW management pilot project. Such a pilot project, selected to play the role of the representative urban context on the restricted territory perimeter, enables simultaneous development, test, and implementation of the technological developments for waste treatment and data-driven decision-support methodologies. This work is foreseen for the next phase of the current research project.

Acknowledgements

This research was funded by the National Research Foundation and the Prime Minister's Office of Singapore under its Campus for Research Excellence and Technological Enterprise (CREATE) programme. The authors acknowledge the valuable inputs from Yeo Teck Kian on MSW modelling and Tong Huanhuan for sharing her expertise on waste treatment processes. The authors also wish to thank anonymous referees for their scrupulous review of the work and for the comments provided, which have helped improving the paper significantly.

## Page 22

The output is a table with the following columns:
- **Parameter**: The parameter being tested.
- **Value**: The value of the parameter.
- **Error**: The error in the measurement.
- **Notes**: Any additional notes or comments.

The table is sorted by the parameter, with the highest value at the top. The first column contains the parameter names, the second column contains the values, and the third column contains the error. The table is enclosed in a box with the following text: "Renewable and Sustainable Energy Reviews 103 (2019) 477-500".

The image is a screenshot of a table in a document. The table is surrounded by a border, and there is a caption at the top of the image that reads "Renewable and Sustainable Energy Reviews 103 (2019) 477-500". The table is divided into two columns. The first column contains the parameter names, and the second column contains the values. The values in the second column are separated by commas. The table is surrounded by a border, and there is a caption at the top of the image that reads "Renewable and Sustainable Energy Reviews 103 (2019) 477-500". The image is in a cartoon style, and the characters are drawn in a simple, cartoonish way. The characters are all smiling and happy, and they are all looking at the viewer. The image is conveying a sense of happiness and optimism.

## Page 23

References[1] UN. World Urbanization Prospectives, United Nations; 2014. [2] UN Habitat. Urbanization and development. Emerging Futures, UN Habitat; 2016. [3] Hoornweg D, Bhada-Tata P. What a waste: a global review of solid waste management. The World Bank; 2012. [4] JESC. History and current state of waste management in Japan. [Online]; 2014. Available: <https://www.env.go.jp/en/recycle/smcs/attach/hcswm.pdf>. [5] WMR. South Korea legislates towards a zero waste society, waste management review. [Online]; 2015. Available: <http://wastemanagementreview.com.au/south-korea-legislates-towards-a-zero-waste-society/> [Accessed 26 February 2018]. [6] Greentumble. Countries with the most sofisticated waste management, Greentumble. [Online]; 2016. Available: <https://greentumble.com/countries-with-the-most-sophisticated-waste-management/> [Accessed 26 February 2018]. [7] Yukalang N, Clarke B, Ross K. Barriers to effective municipal solid waste management in a rapidly urbanizing area in Thailand. Environ Res Public Heal 2017;14. [8] Ejaz N, Akhtar N, Nisar H, Naeem UA. Environmental impacts of improper solid waste management in developing countries: a case study of Rawalpindi City. Trans Ecol Environ 2010;142:379-87. [9] UN. Shanghai manual - a guide for sustainable urban development of the 21st century, Shanghai, China; 2011. [10] Yadav V, Bhurjee AK, Karmakar S, Dikshit AK. A facility location model for municipal solid waste management system under uncertain environment. Sci Total Environ 2017;1-12. [11] Xiong J, Sheng T, Ng A, Wang S. An optimization model for economic feasibility analysis and design of decentralized waste-to-energy systems. Energy 2016;101:239-51. [12] Wen Z, Wang Y, Clercq D De. What is the true value of food waste? A case study of technology integration in urban food waste treatment in Suzhou City, China. J Clean Prod 2016;118:88-96. [13] Wei Y, Li J, Shi D, Liu G, Zhao Y, Shimaoka T. Environmental challenges impeding the composting of biodegradable municipal solid waste: a critical review. Resour Conserv Recycl 2017;122:51-65. [14] Korai MS, Mahar RB, Uqaili MA. The feasibility of municipal solid waste for energy generation and its existing management practices in Pakistan. Renew Sustain Energy Rev 2017;72:338-53. [no. December 2016]. [15] Halder PK, Paul N, Joardder MUH, Sarker M. Energy scarcity and potential of renewable energy in Bangladesh. Renew Sustain Energy Rev 2015;51:1636-49. [16] Kayakutlu G, Daim T, Kunt M, Altay A, Suharto Y. Scenarios for regional waste management. Renew Sustain Energy Rev 2017;74:1323-35. [no. April 2016]. [17] Menikpura SNM, Sang-Arun J, Bengtsson M. Integrated solid waste management: an approach for enhancing climate co-benefits through resource recovery. J Clean Prod 2013;58:34-42. [18] Morrissey AJ, Browne J. Waste management models and their application to sustainable waste management. Waste Manag 2004;24:297-308. [19] Vitorino de Souza Melaré A, Montenegro González S, Faceli K, Casadei V. Technologies and decision support systems to aid solid-waste management: a systematic review. Waste Manag 2017;59:567-84. [20] Fitzgerald M. Data-driven City Management. A Close Look at Amsterdam's Smart City Initiative, MITSLoan Management Review. [Online]; 2016. Available: <https://sloanreview.mit.edu/case-study/data-driven-city-management/> [Accessed 28 February 2018]. [21] Bhunia P. S$10.8 million Environmental Robotics Programme and Closing the Waste Loop research funding initiative from NEA Singapore, OpenGovAsia. [Online]; 2018. Available: <https://www.opengovasia.com/s10-8-million-environmental-robotics-programme-and-closing-the-waste-loop-research-funding-initiative-from-nea-singapore/> [Accessed 27 February 2018]. [22] Directive 2008/98/EC. Waste and repealing certain directives. Brussels: The European Parliament and the Council; 2008. p. 3-30. [23] Abbasi M, Hanandeh A El. Forecasting municipal solid waste generation using artificial intelligence modelling approaches. Waste Manag 2016;56:13-22. [24] Keser S, Duzgun S, Aksoy A. Application of spatial and non-spatial data analysis in determination of the factors that impact municipal solid waste generation rates in Turkey. Waste Manag 2012;32(3):359-71. [25] Li ZS, Fu HZ, Qu XY. Estimating municipal solid waste generation by different activities and various resident groups: a case study of Beijing. Sci Total Environ 2011;409(20):4406-14. [26] Lebersorger S, Beigl P. Municipal solid waste generation in municipalities: quantifying impacts of household structure, commercial waste and domestic fuel. Waste Manag 2011;31(9-10):1907-15. [27] Adamovic VM, Antanasijevic DZ, Ristic M, Peric-Grujic AA, Pocajt VV. Prediction of municipal solid waste generation using artificial neural network approach enhanced by structural break analysis. Environ Sci Pollut Res 2017;24:299-311. [28] Chen M, Giannis A, Wang J-Y. Application of system dynamics model for municipal solid waste generation and landfill capacity evaluation in Singapore. Macrotheme Rev 2012;1:101-14. [29] Minciardi R, Paolucci M, Robba M, Sacile R. Multi-objective optimization of solid waste flows: environmentally sustainable strategies for municipalities. Waste Manag 2008;28(11):2202-12. [30] Yu H, Solvang WD, Yuan S. A multi-objective decision support system for simulation and optimization of municipal solid waste management system. In: Proceedings of the 3rd IEEE international conference on cognitive infocommunications; 2012. p. 193-199. [31] Santibanze-Aguilar JE, Martinez-Gomez J, Ponce-Ortega JM, Napoles-Revera F, Serna-Gonzalez M, Gonzalez-Campos JB, et al. Optimal planning for the reuse of municipal solid waste considering economic, environmental, and safety objectives. Am Inst Chem Eng J 2015;61(6):1881-99. [32] Mirdar Harijani A, Mansour S, Karimi B, Lee C-G. Multi-period sustainable and integrated recycling network for municipal solid waste - a case study in Tehran. J Clean Prod 2017;151:96-108. [33] Lee CKM, Yeung CL, Xiong ZR, Chung SH. A mathematical model for municipal solid waste management - a case study in Hong Kong. Waste Manag 2016;58:430-41. [34] Rentzielas AA, Tolis AI, Tatsiopoulos IP. Combined municipal solid waste and biomass system optimization for district energy applications. Waste Manag 2014;34(1):36-48. [35] Dai C, Li YP, Huang GH. A two-stage support-vector-regression optimization model for municipal solid waste management - a case study of Beijing, China. J Environ Manag 2011;92(12):3023-37. [36] Nilsson P, Christensen TH. Waste collection: systems and organization. In: Christensen TH, editor. Solid waste technology & management. Blackwell Publishing Ltd; 2011. p. 277-95. [37] Goren S, Ozdemir F. Regulation of waste and waste management in Turkey. Waste Manag Res 2010;29(4):433-41. [38] Jacobi PR, Besen GR. Solid waste management in Sao Paulo: the challenges of sustainability. Estud Avancados 2011;25(71):135-58. [39] M. Kéita, Building partnerships for urban waste management in Bamako. In: "Making Decentralisation Work" programme (MDW), Drylands Programme, IED; 2001. p. 1-21. [40] Ivis F. Calculating geographic distance: concepts and methods. NEGUS 2006:1-10. [41] Haldi J, Whitcomb D. Economics of scale in industrial plants. J Polit Econ 1967;75(4):373-85. [42] WEP. The new plastics economy rethinking the future of plastics. Switzerland: Cologny/Geneva; 2016. [43] Mahadevan B. Operations management: theory and practice. vol. 1. 2007. [44] Ichimura M. Urbanization, urban environment and land use: challenges and opportunities an issue paper,

## Page 24

[64] Adil AM, Ko Y. Socio-technical evolution of decentralized energy systems: a critical review and implications for urban planning and policy. Renew Sustain Energy Rev 2016;57:1025–37. [65] Chong YT, Teo KM, Tang LC. A lifecycle-based sustainability indicator framework for waste-to-energy systems and a proposed metric of sustainability. Renew Sustain Energy Rev 2016;56:797–809. [66] Sanscartier D, Maclean HL, Saville B. Electricity production from anaerobic digestion of household organic waste in Ontario: techno-economic and GHG emission analyses. Environ Sci Technol 2012;46:1233–42. [67] Leffertstra H. Anaerobic digestion - turning organic waste into energy and fertilizer. Spain: Zaragoza; 2003. [68] Yaman R, Bywater A, Murcott J, Blanch G, Neylan D, Poggio D, et al. Optimising urban micro AD networks. UK: Banbury; 2013. [69] Khoo HH, Lim TZ, Tan RBH. Food waste conversion options in Singapore: environmental impacts based on an LCA perspective. Sci Total Environ 2010;408(6):1367–73. [70] IPCC. Direct global warming potentials, Intergovernmental Panel on Climate Change. [Online]; 2007. Available: <https://www.ipcc.ch/publications_and_data/ar4/wg1/en/ch2s2-10-2.html> [Accessed 07 August 2017].

