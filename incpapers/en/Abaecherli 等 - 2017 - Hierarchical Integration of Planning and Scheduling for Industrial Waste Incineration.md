## Page 1

Hierarchical Integration of Planning and Scheduling for Industrial Waste Incineration

Matteo L. Abaecherli, \(^†\) Elisabet Capón-García, \(^§\) \(^†\) Philipp Steinleitner, \(^‡\) Oliver Weder, \(^†\) Andrej Szijjarto, \(^§\) and Konrad Hungerbühler \(^†\)

\(^†\)Institute of Chemical and Bioengineering, ETH Zürich, Vladimir-Prelog-Weg 1, 8093 Zürich, Switzerland
\(^‡\)Department of Chemistry, TU München, Lichtenbergstraße 4, 85748 Garching, Germany
\(^§\)Energy & Waste Management, Lonza AG, Rottenstr. 6, 3930 Visp, Switzerland

\(^§\) Supporting Information

ABSTRACT: This works aims to demonstrate that hierarchical integration of planning and scheduling of industrial waste incineration improves the energy efficiency of the process, compared to available scheduling approaches. Through the integration with planning models, scheduling models can rely on more far-sighted information; therefore, energy deficits and excesses can be better compensated in the long run. Subsequently, the auxiliary fuel consumption of the incineration process can be further reduced, which leads to an overall increase of the energy efficiency. Planning and scheduling models are formulated as mixed-integer linear programming (MILP) problems with discrete time representation, based on single, uniform grids. The considered waste incineration system consists of storage tanks, a complex piping network, tank wagons for waste transport, unloading stations, and firing lances of incineration units. The conducted industrial case studies reveal substantial improvement potential of daily empirically based waste incineration routines and show that systematic integration of planning and scheduling outperforms consecutive stand-alone scheduling of industrial waste incineration both economically and environmentally by reducing auxiliary fuel usage and \(CO_2\) emissions per ton of waste treated, by 16% and 1%, respectively.

1. INTRODUCTION

Hazardous waste incineration is an established waste-to-energy (WtE) technology encountered all over the process industry. \(^1\) Its advantages include (i) the significant reduction of waste volume, (ii) the elimination of hazardous substances, (iii) the thermal valorization of waste, and (iv) the possibility to treat waste close to its generation sites, thus reducing transport distances. \(^2,3\) Consequently, hazardous waste incineration is especially suited for energy-intensive sectors of the process industry with high waste production, such as the chemical one. In fact, major chemical sites often have their own in-house treatment units. Even though waste management has been identified to offer large opportunities for systematic optimization and process improvements, \(^4\) there have been only limited efforts to systematically support decision makers in industrial waste incineration management so far. Therefore, decision makers nowadays still rely on empirical approaches to define waste treatment strategies based on different and often conflicting criteria and targets. This is especially challenging in view of the problem complexity, as well as the limited time frame to make decisions and execute tasks, such as waste transfer from the production to the incineration sites, the allocation of waste to temporary storage and/or treatment units, the mixing of compatible waste streams, and the operation of the incineration ovens. Moreover, these tasks must be sequenced and organized such that holdups in the production are avoided, technical and legal constraints are always respected, and resources are deployed as efficiently as possible in the long run. \(^4,5\) Specifically, decision makers are responsible to derive waste generation forecasts, from a midterm production plan, which are further translated into incineration goals with corresponding inventory requirements. Based on these goals, they then assign and arrange tasks and resources to specific units and operations in detail for a shorter-time frame.

Similar courses of action can be found all over the process industry, where tactical planning is required to generate overall production, inventory, distribution or sales plans based on customer or market information and short-term planning, also known as scheduling, is carried out to allocate resources and tasks to different units at the production level according to imposed plans. \(^6-9\) Research efforts in process system engineering, focusing mainly on supply chain management as well as

Received: March 27, 2017
Revised: May 24, 2017
Accepted: June 9, 2017
Published: June 11, 2017

## Page 2

process and product planning, have shown that the combination of short-term scheduling with more far-sighted and aggregated planning allows one to (i) allocate resources more efficiently, increase production flexibility, provide detailed scheduling information for relative long planning horizons to decision makers, and (iv) substantially increase economic benefits. Still, because of different objective functions and resolutions, the integration of both planning and scheduling models remains often a challenging task and can lead to a significant increase in model size and, thus, excessive solution times. This is especially true in the case of large problems with strongly fluctuating demand and high equipment utility, such as waste incineration, as they require to find feasible solutions close to system limits. To our knowledge, industrial waste incineration scheduling and planning has been only attempted as an independent nonintegrated entities so far.

Heretofore, Wassick introduced a long-term scheduling model to systematically support decision-making in industry. The process scheduling problem was formulated as a discrete time resource-task-network and consisted of (i) resources, such as treatment units, pipes, storage tanks, waste streams, and (ii) tasks, such as material transfers from one unit to another and the operations of units. Tests in industry revealed potential economic benefits when using systematic modeling and optimization to schedule waste treatment. Furthermore, the importance of efficient waste treatment in order to avoid holdups in the production processes was emphasized. More recently, Abächerli et al. introduced a novel mathematical methodology able to optimize short-term waste incineration schedules in industry. The optimization model was formulated as a mixed-integer linear programming (MILP) model and had the objective of reducing the usage of auxiliary fuel, while respecting all technical and regulatory constraints imposed. The incineration was driven by rewarding waste treatment and penalizing excessive storage. The underlying system represented a typical industrial incineration site including a piping network as well as different incineration furnaces, firing lances, storage tanks, tank wagons for waste transport, and unloading pumps. Results in collaboration with an industrial partner indicated potential process cost reduction due to reduced usage of the auxiliary fuel, which lead further to (i) a reduction of the workload and thus to an increase of the flexibility of the incineration units; (ii) a reduction of fume production per ton of waste treated and, thus, to a workload reduction of the fumes cleaning units, as well as reduced \(CO_2\) emissions.

In view of the complex nature of industrial waste incineration problems, where logistics and inventory management, in addition to operational optimization, are key challenges that must be sequenced based on medium or long-term goals, while respecting all technical and legal constraints, and the lack of farsighted and high-resolution optimization tools in the field, this work aims to introduce and integration strategy for planning and scheduling able to support decision maker in industrial routines. In the literature, different methods of integrating scheduling and planning problems have been proposed, such as (i) full-space methods, (ii) hierarchical methods, or (iii) iterative methods. Full-space problems have the main disadvantage that they have a limited applicability for real-world problems if solved rigorously, as they scale poorly with model size. Although there are different techniques that allow one to cope with large-scale problems and such problems could also be solved unrigorously, the application of full-space methods on smaller problems with tight formulations remains the rule. For this reason, the full-space integration method is unsuitable for industrial waste incineration, which is a very complex and large problem, as seen in previously introduced scheduling approaches.

Alternatively, the hierarchical problem decomposition, performed in hierarchical and iterative integration methods, has proven to be a more suitable technique to tackle integrated planning and scheduling tasks in real-world problems. Thereby, the problems are decomposed in upper and lower subproblems, where targets or high-level decision are passed top-down. The difference between these two integration methods resides in the possibility to transfer information bottom-up during the solution process. In iterative methods, planning models obtain scheduling performance information during the solution process, thus allowing them to adapt their high-level decisions, based on scheduling performance information, and eventually obtain optimal solutions. Because of the feedback loop between planning and scheduling, iterative integration methods are considered to be quite promising; still, their application remains formulation-specific and, therefore, difficult to adapt to other problems. In contrast, in hierarchical methods, no bottom-up information transfer occurs during the solution process. The top-down information flow bears the risk that no feasible solution is found. To overcome this problematic, different techniques have been introduced to determine nearby feasible solutions, e.g., heuristics rules can be applied to derive feasible schedules from unfeasible solutions or approximated scheduling models can be applied in the upper level, thus providing more-realistic plans. Alternatively, a bilevel hierarchical decomposition algorithm, known as the rolling horizon approach, can be applied. In the rolling horizon approach, short-term schedules for all subhorizons of a finite or infinite planning horizon can be obtained iteratively, following an optimized long-term planning strategy, which is updated after each iteration. In every iteration step, only the most recent subhorizons are solved rigorously, while the remaining ones are kept in aggregate form. Consequently the problems can be solved with reasonable computational effort. Despite the iterative nature of the approach, the rolling horizon methodology cannot be classified as iterative integration methods, because there is no bottom-up information transfer during the solution process. Still, the two-way interplay between planning and scheduling in this approach allows one to implement detailed solutions of already-solved subhorizons in the planning level directly, thus influencing the definition of high-level decisions and targets for future subhorizons. Not surprisingly, various application of the rolling horizon in the process industry can be found in the literature, especially dealing with problems concerning transportation and logistics, supply chain, inventory management, energy supply as well as production, process and strategic planning. Contrary to iterative methods, hierarchical approaches are not strictly formulation-specific. Consequently, established rolling horizon strategies could be adopt in the industrial waste incineration problem, especially those dealing with operation planning and logistics and storage management, as these are key issues of the waste incineration problem.

In view of the above-mentioned benefits of the rolling horizon approach, which is an established integration method constituting good compromises between modeling accuracy and computational effort, as well as allowing for partial bottom-up information flow, in this work, we hierarchically integrate

## Page 3

planning and scheduling of industrial waste incineration, according to the rolling horizon approach. In doing so, we intend to provide systematic support to decision makers in industrial waste incineration routines in order to increase the process efficiency, which has been proven to increase the process profitability and sustainability.\(^{15}\)

The subsequent sections are structured as follows: First, a brief overview of the considered waste incineration system is provided and the problem is defined. Then, the rolling horizon framework is introduced and the planning and scheduling models are described. Next, an illustrative example and an industrial case study are assessed to demonstrate benefits and applicability of the introduced methodology. Finally, the obtained results are discussed and conclusions are drawn.

2. PROBLEM STATEMENT

The general liquid waste incineration system considered in this work has been described earlier by Abaeherli et al.\(^{15,22}\). It consists of waste storage tanks, a complex piping network, tank wagons for waste transport, unloading stations, and firing lances of the incineration units. The waste management and incineration problem considered in this work includes all tasks related to waste transfer, storage, mixing, and treatment, which occur after waste is generated and directly stored in tanks at different production facilities. Figure 1 provides a schematic overview of the waste incineration system considered in the scheduling and planning models. As it can be seen, unloading pumps are disregarded in the planning level. Therefore, the reason is that planning is sought to provide long-term strategic targets and not detailed, high-resolution schedules; therefore, waste transfer logistics in the planning model can be simplified, compared to the scheduling model.

Auxiliary fuel, such as natural gas, is used in case of energy deficits to reach and maintain the minimum required incineration temperature, which guarantees a continuous and complete combustion of the waste. Appropriate mixing and scheduling of waste with different energy content can prevent energy deficits or excesses during the incineration process, leading to reduced auxiliary fuels consumption. As a direct consequence, (i) the operating costs of the incineration process decrease, (ii) the workload of the incineration units decrease (and, thus, the flexibility of the operation and the treatment capacity increase), (iii) the amount of fumes to the cleaning units per ton of waste treated decreases (thereby reducing the use of water, electricity, and chemicals), and finally (iv) the emissions to the atmosphere per ton of treated waste are reduced.\(^{15}\)

The objective of this work is to hierarchically integrate planning and scheduling of liquid industrial waste incineration in order to improve the energy efficiency, which consequently reduces the costs and the environmental impact of the process. This is achieved by systematically minimizing the overall auxiliary fuel consumption, through smart management of logistics, mixing, and treatment policies of waste streams with different energy content.

Given the following:

- a finite planning and scheduling horizons with discrete time representation;
- a set of fully characterized waste streams including the elemental analysis, pollutant loads and key physicochemical characteristics, such as density, pH, and heat of combustion;
- waste production forecasts for both the scheduling and planning horizon;
- an incineration system including tank wagons for waste transfer and storage tanks with given material composition and capacity, a piping network with given pumping rates as well as unloading pumps and incineration lances with given volumetric throughputs;
- a set of compatibility constraints on waste mixing and storage;
- a set of connectivity constraints between all processing, storage, and transfer equipment;
- a set operational and technical constraints of the incineration units, including the size of the combustion chamber, the required temperature range as well as the maximal fume production rate and auxiliary fuel supply rate;
- a set of legal emissions constraints; and
- a set of economic data describing waste specific treatment as well as storage and auxiliary fuel consumption costs;

The objective is to provide (i) a plan, containing

- expected storage occupancy and incineration performance;
- short-term incineration targets;
- estimations on the economic performance;

where the consumption of auxiliary fuel is minimized through efficient mixing, storage and treatment of waste streams with different energy content and the incineration is triggered by

## Page 4

rewards waste treatment and penalizing excessive storage. AS an additional objective, we want to provide (ii) detailed short-term schedules for waste incineration, containing

- high-resolution incineration plans and expected incineration performance data, including temperature, auxiliary fuel consumption, fumes production, and pollution load;
- high-resolution waste transfer information including transfer type, source, destination, quantity, starting time, and duration;
- a detailed overview over the short-term economic performance;

These efforts are pursued so that the imposed treatment targets are met as closely as possible and the consumption of auxiliary fuel is minimized.

3. METHODOLOGY

In this work, planning and scheduling are integrated according to a bilevel hierarchical decomposition algorithm known as rolling horizon. However, since it has no bottom-up feedback in the solution process, the iterative nature of this approach allows only part of the planning horizon (a subhorizon) to be solved rigorously in each iteration step, while the rest is represented in an aggregated form. Furthermore, the iterative two-way interplay between planning and scheduling allows unaccomplished tasks to be carried over from a subhorizon to the next, thus allowing one to obtain planning and scheduling solutions, with reduced computational effort.\(^{18,17}\)

In the rolling horizon, short-term schedules for all subhorizons of a finite or infinite planning horizon are obtained iteratively, following an optimized long-term planning strategy, which is updated after each iteration. Thereby, the planning horizon can be divided into active, aggregated, and fixed subhorizons. Active subhorizons are subhorizons for which a detailed schedule is obtained in a given iteration step. With each iteration, they shift forward in time. Aggregated subhorizons are those subhorizons that follow the active ones. For them, in each iteration, only a less-detailed plan is obtained, which can vary from run to run. Finally, fixed subhorizons are former active subhorizons for which a detailed schedule is already available. Thus, no new schedule or plan needs to be calculated for them.\(^{14}\) Figure 2 illustrates the rolling horizon concept, based on an example of a finite planning horizon split into four subhorizons, where, in each iteration step, both planning and scheduling problems are solved sequentially and information is shared between the two temporal levels. It can be seen that active subhorizons shift in time with every iteration and the number of aggregate subhorizons decrease with every iteration step, while the number of fixed ones increases.

3.1. Hierarchical Integration of Planning and Scheduling. Planning and scheduling are integrated according to the rolling horizon approach described above. The long-term goal consists in minimizing the use of auxiliary fuel over the finite planning horizon, thus improving cost efficiency and sustainability of the incineration process and delivering detailed short-term schedules to support decision-making in daily routines. The detailed schedules are obtained consecutively, based on waste treatment targets imposed by the planning level, and by trying to minimize auxiliary fuel consumption. Throughout the introduced rolling horizon approach, the targets are adapted in every iteration step, according to the resulting schedules.

The iteration scheme of the rolling horizon approach is shown in Figure 3. At the beginning of every iteration step \(j\), the \(j\)th subhorizon (SH\(_j\)) is set as active subhorizon SH\(^{act}\). All remaining subhorizons [SH\(_{j+1}\)...SH\(_{end}\)] are set as aggregate subhorizons SH\(^{agg}\). Next, the planning model is solved for the horizon comprising the active subhorizon SH\(^{act}\) and all aggregated ones SH\(^{agg}\) with the objective being to minimize the auxiliary fuel consumption. As a result, incineration targets for the active subhorizon SH\(^{act}\) are obtained, which, in a next step, are set as objectives for the scheduling of the active subhorizon SH\(^{act}\). Then, trying to fulfill the imposed targets and minimizing auxiliary fuel consumption, the scheduling model is solved for the active subhorizon SH\(^{act}\) only. The obtained short-term schedule is used to calculate the initial waste stock at the production facilities \(V_w^0\) and the initial amount of waste stored in intermediate storage tanks \(V_w^0\) for the upcoming subhorizon.

## Page 5

to support decision-making in industry in the long run systematically.

The production facilities are modeled as waste inventories that provide the amount of waste stored locally at the end of each time period \(m_{w,t}^{\text{PF,plan}}\) of the planning horizon (eq 3). \(V_{w,t}^{\text{in,plan}}\) indicates the waste inflow for each period of the planning horizon \(\tau\), and \(V_{w}^{0}\) gives the initial waste stock. From the production facilities, waste can either be sent to intermediate storage tanks \(m_{w,t,\tau}^{\text{sto,plan}}\) or directly to the incineration units \(m_{w,t,\tau}^{\text{dir,plan}}\). The amount of waste that can be stored at the production facilities is limited by \(V_{w}^{\text{PF}}\) (see eq 4).

\[
m_{w,t}^{\text{PF,plan}} = V_{w}^{0} \rho_{w}^{1} \tau = 1 + m_{w,t-1}^{\text{PF,plan}} \tau > 1 + V_{w,t-1}^{\text{in,plan}} \rho_{w} - \sum_{l} \left( m_{w,t,\tau}^{\text{sto,plan}} \right) \\
- \sum_{l} \left( m_{w,t,\tau}^{\text{dir,plan}} \right) \quad \forall w, \tau
\]

\[
m_{w,t}^{\text{PF,plan}} \leq V_{w}^{\text{PF}} \quad \forall w, \tau
\]

(3)

In eq 5, the amount of waste that can be transferred from the production facilities to intermediate storage tanks \(m_{w,t,\tau}^{\text{sto,plan}}\) is limited by the tank volumes \(V_{i}^{t}\). Furthermore, waste that must be incinerated directly cannot be stored intermediately. Thus, \(m_{w,t,\tau}^{\text{sto,plan}}\) is zero for all waste streams (\(w \in w_{w}^{\text{direct}}\)). The binary variables \(b_{w,t,\tau}^{\text{sto,plan}}\) indicates whether or not waste stream \(w\) is being transferred to storage tank \(i\) in period \(\tau\). Every storage tank can receive up to \(N^{\text{sto,plan}}\) different waste streams (eq 6) and each waste stream can be sent to maximally \(N^{\text{sto,plan}}\) different intermediate storage tanks in any period (see eq 7).

\[
m_{w,t,\tau}^{\text{sto,plan}} \leq b_{w,t,\tau}^{\text{sto,plan}} \cdot V_{i}^{t} \quad \forall w, i, \tau((w, i) \in w_{w,i}^{\text{comp}} \cup w \notin w_{w}^{\text{direct}})
\]

\[
m_{w,t,\tau}^{\text{sto,plan}} = 0 \quad \forall w, i, \tau((w, i) \notin w_{w,i}^{\text{comp}} \cup w \in w_{w}^{\text{direct}})
\]

(5)

\[
\sum_{w \notin w_{w}^{\text{direct}}} b_{w,t,\tau}^{\text{sto,plan}} \leq N^{\text{sto,plan}} \quad \forall i, \tau i \in w_{w,i}^{\text{comp}}
\]

(6)

\[
\sum_{i} b_{w,t,\tau}^{\text{sto,plan}} \leq N^{\text{sto,plan}} \quad \forall w, \tau((w \in w_{w,i}^{\text{comp}} \cup w \notin w_{w}^{\text{direct}}))
\]

(7)

In eq 8, the amount of waste that can be transferred directly from the production facilities to incineration lanes \(m_{w,t,\tau}^{\text{dir,plan}}\) is limited by maximum lane throughput for every period \(V_{w}^{\text{in,plan}}\). The binary variables \(b_{w,t,\tau}^{\text{dir,plan}}\) indicate whether or not waste stream \(w\) is being transferred to incineration lane \(l\) in period \(\tau\). Every incineration lane can receive up to \(N^{\text{dir,plan}}\) different waste streams (eq 9) and each waste stream can be sent to maximally \(N^{\text{dir,plan}}\) different incineration lanes in any period (eq 10).

\[
m_{w,t,\tau}^{\text{dir,plan}} \leq b_{w,t,\tau}^{\text{dir,plan}} \cdot V_{l}^{\text{max,plan}} \quad \forall w, l, \tau((w, l) \in w_{w,l}^{\text{pipe}}
\]

\[
m_{w,t,\tau}^{\text{dir,plan}} = 0 \quad \forall w, l, \tau((w, l) \notin w_{w,l}^{\text{pipe}})
\]

(8)

\[
\sum_{w} b_{w,t,\tau}^{\text{dir,plan}} \leq N^{\text{dir,plan}} \quad \forall l, \tau l \in w_{w,l}^{\text{pipe}}
\]

(9)

\[
\sum_{l} b_{w,t,\tau}^{\text{dir,plan}} \leq N^{\text{dir,plan}} \quad \forall w, \tau l w \in w_{w,l}^{\text{pipe}}
\]

(10)

Figure 3. Iteration scheme of the rolling horizon approach. The dark gray box includes operations and outputs linked to planning, while the light gray box includes operations and outputs linked to scheduling. \(j\) is the iteration variable and \(j^{\text{end}}\) is the final iteration and correspond to the total number of subhorizons considered. \(\text{SH}_j\) represents the \(j\)th subhorizons, while \(\text{SH}^{\text{act}}\), \(\text{SH}^{\text{agg}}\), and \(\text{SH}^{\text{fix}}\) represent the active, aggregate, and fixed subhorizons, respectively.

\[
V_{w}^{0} \text{ is derived from the final stock level at the production facilities } m_{w,t}^{\text{PF}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and the density of waste streams } \rho_{w} \text{ (eq 1), while } V_{w}^{0} \text{ is derived from the final amount of waste stored in intermediate storage tanks } m_{w,t}^{\text{dir}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and } \rho_{w} \text{ (eq 2)}.
\]

\[
V_{w}^{10} \text{ is derived from the final stock level at the production facilities } m_{w,t}^{\text{PF}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and the density of waste streams } \rho_{w} \text{ (eq 1), while } V_{w}^{10} \text{ is derived from the final amount of waste stored in intermediate storage tanks } m_{w,t}^{\text{dir}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and } \rho_{w} \text{ (eq 2)}.
\]

\[
V_{w}^{10} \text{ is derived from the final stock level at the production facilities } m_{w,t}^{\text{PF}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and the density of waste streams } \rho_{w} \text{ (eq 1), while } V_{w}^{10} \text{ is derived from the final amount of waste stored in intermediate storage tanks } m_{w,t}^{\text{dir}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and } \rho_{w} \text{ (eq 2)}.
\]

\[
V_{w}^{10} \text{ is derived from the final stock level at the production facilities } m_{w,t}^{\text{PF}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and the density of waste streams } \rho_{w} \text{ (eq 1), while } V_{w}^{10} \text{ is derived from the final amount of waste stored in intermediate storage tanks } m_{w,t}^{\text{dir}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and } \rho_{w} \text{ (eq 2)}.
\]

\[
V_{w}^{10} \text{ is derived from the final stock level at the production facilities } m_{w,t}^{\text{PF}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and the density of waste streams } \rho_{w} \text{ (eq 1), while } V_{w}^{10} \text{ is derived from the final amount of waste stored in intermediate storage tanks } m_{w,t}^{\text{dir}} \text{ of the active subhorizon } \text{SH}^{\text{act}} \text{ and }

## Page 6

Similar to waste inventories at the production facilities described in eq 3, the waste inventories for intermediate storage tanks \(m_{w,i,\tau}^{\text{II,plan}}\) can be derived (eq 11), where \(V_{w,i}^{0}\) gives the initial waste stock and \(m_{w,i,\tau}^{\text{II,plan}}\) indicates the amount of waste being sent to incineration in each period.

\[
m_{w,i,\tau}^{\text{II,plan}} = V_{w,i}^{0} \rho_{w}^{1} \tau = 1 + m_{w,i,\tau-1}^{\text{II,plan}} \tau > 1 + m_{w,i,\tau}^{\text{sto,plan}} - \sum_{l} m_{w,i,l,\tau}^{\text{II,plan}}
\]

(11)

The total amount of waste stored in a tank is limited by the tank volume \(V_{i}^{l}\) (eq 12). Equation 13 is used to derive the binary variable \(m_{w,i,\tau}^{\text{WI,plan}}\), which indicates whether or not waste stream \(w\) is stored in tank \(i\) in any period \(\tau\). If waste stream \(w\) is not compatible with tank \(i\) (\((w,i) \notin w_{w,i}^{\text{comp}}\)), \(m_{w,i,\tau}^{\text{II,plan}} = 0\).

\[
\sum_{w} \left( \frac{m_{w,i,\tau}^{\text{II,plan}}}{\rho_{w}} \right) \leq V_{i}^{l} \quad \forall i, \tau
\]

(12)

\[
\frac{m_{w,i,\tau}^{\text{II,plan}}}{\rho_{w}} \leq b_{w,i,\tau}^{\text{WI,plan}} V_{i}^{l} \quad \forall w, i, \tau (w, i) \in w_{w,i}^{\text{comp}}
\]

\[
m_{w,i,\tau}^{\text{II,plan}} = 0 \quad \forall w, i, \tau (w, i) \notin w_{w,i}^{\text{comp}}
\]

(13)

Equation 14 determines the binary variable \(b_{f,i,\tau}^{\text{II,plan}}\), which indicates whether or not a waste family \(f\) is stored in tank \(i\) in period \(\tau\). Only one waste family \(f\) can be attributed to any intermediate storage tank in any period (eq 15). Nonmiscible waste streams (\(w \notin w_{w}^{\text{mix}}\)) cannot be stored with other waste streams in any period (eq 16).

\[
b_{w,i,\tau}^{\text{WI,plan}} \leq b_{f,i,\tau}^{\text{II,plan}} \quad \forall w, f, i, \tau (w, f) \in w_{w,f}^{\text{II}}
\]

(14)

\[
\sum_{f} b_{f,i,\tau}^{\text{II,plan}} \leq 1 \quad \forall i, \tau
\]

(15)

\[
\sum_{w \notin w_{w}^{\text{mix}}} b_{f,i,\tau}^{\text{II,plan}} \leq 1 \quad \forall i, \tau
\]

(16)

The binary variable \(b_{i,l,\tau}^{\text{II,plan}}\) indicates whether or not a waste stream \(w\) is being transferred from a tank \(i\) to an incineration lance \(l\) in period \(\tau\) (see eq 17). This is only possible if there is a pipe connection between tank \(i\) and lance \(l\) (\((i,l) \in i_{l,\tau}^{\text{pipe}}\)). If this is not the case, \(m_{w,i,\tau}^{\text{II,plan}} = 0\) at all times. In any period \(\tau\), every lance can only receive up to \(N^{\text{II,plan}}\) different waste streams (eq 18) and each waste stream can be sent maximally to \(N^{\text{II,plan}}\) different lances (eq 19).

\[
\sum_{w} m_{w,i,l,\tau}^{\text{II,plan}} \leq b_{i,l,\tau}^{\text{II,plan}} M \quad \forall i, l, \tau (i, l) \in i_{i,l}^{\text{pipe}}
\]

\[
m_{w,i,l,\tau}^{\text{II,plan}} = 0 \quad \forall i, l, \tau (i, l) \notin i_{i,l}^{\text{pipe}}
\]

(17)

\[
\sum_{l \in i_{i,l}^{\text{pipe}}} b_{w,i,l,\tau}^{\text{II,plan}} \leq N^{\text{II,plan}} \quad \forall i, \tau l \in i_{i,l}^{\text{pipe}}
\]

(18)

\[
\sum_{i \in i_{i,l}^{\text{pipe}}} b_{w,i,l,\tau}^{\text{II,plan}} \leq N^{\text{II,plan}} \quad \forall l, \tau l \in i_{i,l}^{\text{pipe}}
\]

(19)

The total amount of waste incinerated through a specific lance in any time period \(m_{w,i,\tau}^{\text{II,plan}}\) is constituted by waste originating directly from the production facilities \(m_{w,i,\tau}^{\text{II,plan}}\) and from intermediate storage tanks \(m_{w,i,\tau}^{\text{II,plan}}\) (eq 20). In eq 21, \(m_{w,i,\tau}^{\text{II,plan}}\) is limited by the minimum and maximum lance throughput per time period \((V_{i}^{\text{min,plan}}, V_{i}^{\text{max,plan}})\). The binary variable \(b_{i,\tau}^{\text{II,plan}}\) indicates whether or not a waste stream \(w\) an incineration lance \(l\) is used to incinerate waste in period \(\tau\). Furthermore, the pollution charge of the incinerated waste, obtained from \(m_{w,i,\tau}^{\text{II,plan}}\) and the waste-specific pollution load \(P_{w,x}\) should not exceed given thresholds \(P_{w,x}^{\text{max,plan}}\) (see eq 22).

\[
m_{w,i,\tau}^{\text{II,plan}} = m_{w,i,\tau}^{\text{II,plan}} + \sum_{i} (m_{w,i,l,\tau}^{\text{II,plan}}) \quad \forall w, l, \tau
\]

(20)

\[
b_{i,\tau}^{\text{inc,plan}} \cdot V_{i}^{\text{min,plan}} \leq \sum_{w} \left( \frac{m_{w,i,\tau}^{\text{II,plan}}}{\rho_{w}} \right) \leq b_{i,\tau}^{\text{inc,plan}} \cdot V_{i}^{\text{max,plan}} \quad \forall l, \tau
\]

(21)

\[
\sum_{w} \sum_{l \in i_{k,j}} (m_{w,i,\tau}^{\text{II,plan}} \cdot P_{w,x}) \leq P_{k,x}^{\text{max,plan}} \quad \forall k, x, \tau
\]

(22)

The amount of auxiliary fuel used to overcome energy deficits in each incineration unit \(m_{k,\tau}^{\text{II,plan}}\) is constrained by minimum and maximum lances throughput per time period \((M_{k}^{\text{min,plan}}, M_{k}^{\text{max,plan}})\).

\[
b_{k,\tau}^{\text{II,plan}} \cdot M_{k}^{\text{min,plan}} \leq m_{k,\tau}^{\text{II,plan}} \leq b_{k,\tau}^{\text{II,plan}} \cdot M_{k}^{\text{max,plan}} \quad \forall k, \tau
\]

(23)

From the amount of waste and auxiliary fuel combusted at a given time period \((m_{w,i,\tau}^{\text{II,plan}}, m_{k,\tau}^{\text{II,plan}})\), as well as from the waste- or fuel-specific fumes production \((Y_{w,y}, Y_{y}^{\text{G}})\), the amount of fume components produced in an incineration unit during a given time period \(m_{f,\tau}^{\text{II,plan}}\) is obtained using eq 24. A detailed description on deriving \(Y_{w,y}\) and \(Y_{y}^{\text{G}}\) can be found in the work of Abaeherli et al. The total amount of fumes produced in any time period is limited by \(V_{k}^{\text{II,plan}}\).

\[
m_{f,\tau}^{\text{II,plan}} = \sum_{w} \sum_{l \in i_{k,j}} (m_{w,i,\tau}^{\text{II,plan}} \cdot Y_{w,y}) + m_{k,\tau}^{\text{II,plan}} \cdot Y_{y}^{\text{G}} \quad \forall k, y, \tau
\]

(24)

\[
\sum_{y} \left( \frac{m_{k,\tau}^{\text{II,plan}}}{P_{k,y}^{\text{max}}} \right) \leq V_{k

## Page 7

The main objective of the planning model is to reduce the overall auxiliary fuel consumption over time, thus improving the energy efficiency and reducing the environmental impact of the incineration process. In addition, analogous to the work of Abaeherli et al., the incineration must be triggered by penalizing excessive storage at the production facilities and by rewarding waste treatment. All these elements can be included in one single objective function weighted by their financial impact, in order to have a common basis for comparison (see eq 30).

\[
z^{\text{plan}} = \cos^{\text{G,plan}} + \cos^{\text{S,plan}} - \text{rev}^{\text{plan}}
\]  

(30)

The total cost of auxiliary fuel consumption (cost\(^{\text{G,plan}}\)) can be derived by the amount of auxiliary fuel consumed in each period of the planning horizon \(m_{k,\tau}^{\text{G,plan}}\) and by considering the unit price of auxiliary fuel (C\(^{\text{G}}\)) (see eq 31).

\[
\cos^{\text{G,plan}} = \sum_k \sum_\tau (m_{k,\tau}^{\text{G,plan}} \cdot C^{\text{G}}
\]  

(31)

The costs for additional storage (cost\(^{\text{S,plan}}\)) are dependent on the waste-specific charges \(C_{w}^{\text{S,plan}}\) that occur in all periods of the planning horizon, depending on the amount of excess waste storage \(\sigma_{w,\tau}^{\text{plan}}\) (see eq 32). Excess waste storage \(\sigma_{w,\tau}^{\text{plan}}\) and the remaining free storage capacity \(\sigma_{w,\tau}^{\text{plan}}\) is obtained by evaluating the amount of waste stored at the production facilities \(m_{w,\tau}^{\text{P,plan}}\) exceeding the available free storage capacity \(V_{w}^{\text{free}}\) (see eq 33).

\[
\cos^{\text{S,plan}} = \sum_\tau \sum_w (C_{w}^{\text{S}} \cdot \sigma_{w,\tau}^{\text{plan}})
\]  

(32)

\[
V_{w}^{\text{free}} - \frac{m_{w,\tau}^{\text{P,plan}}}{\rho_w} = \sigma_{w,\tau}^{\text{+plan}} - \sigma_{w,\tau}^{\text{-plan}} \quad \forall w, \tau
\]  

(33)

The overall treatment revenues (rev\(^{\text{plan}}\)) are derived from the waste-specific treatment prices (C\(_{w}^{\text{inc}}\)) and the amount of waste treated over any incineration lance in any period of the planning horizon (see eq 34).

\[
\text{rev}^{\text{plan}} = \sum_w \sum_l \sum_{\tau} (m_{w,l,\tau}^{\text{L,plan}} \cdot C_{w}^{\text{inc}})
\]  

(34)

3.3. Scheduling Model. The scheduling model is adopted from the work of Abaeherli et al., except for the objective function, which is changed in order to integrate it with the planning model introduced above. In this work, the objective is to achieve the treatment targets imposed by the planning model for the active subhorizon as precisely as possible. Similar to that observed in the work of Li and Ierapetritou, where in the scheduling model, the objective is to minimize the difference between the results generated in the planning and the obtained feasible schedule, this is achieved by minimizing the positive and negative deviation from the imposed waste treatment target (\(\lambda_{w}^{+}, \lambda_{w}^{-}\)) and by penalizing excessive natural gas usage compared to the imposed plan \(\lambda^{\text{G-}}\) (see eq 35). The prioritization criterion is obtained by weighting the deviations according to the waste specific incineration costs (\(C_{w}^{\text{inc}}\)) or the auxiliary fuel costs (\(C^{\text{G}}\)), respectively.

\[
z = \sum_w C_{w}^{\text{inc}} \cdot (\lambda_w^{+} + \lambda_w^{-}) + C^{\text{G}} \cdot \lambda_w^{\text{G-}}
\]  

(35)

The deviations \(\lambda_{w}^{+}\) and \(\lambda_{w}^{-}\) are obtained in eq 36, where the scheduled amount of waste treated (\(m_{w,l,t}^{\text{L}}\)) is subtracted from the waste-specific treatment target imposed by the planning model \(m_{w}^{\text{goal}}\), which equals the total planned amount of waste treated \(m_{w,l,\tau}^{\text{L,plan}}\) over all periods of the active subhorizon \(\tau_{w}^{\text{act}}\) (see eq 37). In a similar way, the deviations \(\lambda_{w}^{+}\) and \(\lambda_{w}^{-}\) are obtained in eq 38 from the difference between the amount of auxiliary fuel used (\(m_{w,l}^{\text{G}}\)) and the target imposed by the planning model on auxiliary fuel consumption (\(m_{w}^{\text{G,plan}}\)), which equals the planned amount of auxiliary fuel used (\(m_{w}^{\text{G,plan}}\)) (see eq 39).

\[
m_{w}^{\text{goal}} - \sum_t \sum_l m_{w,l,t}^{\text{L}} = \lambda_{w}^{+} - \lambda_{w}^{-} \quad \forall w
\]  

(36)

\[
m_{w}^{\text{goal}} = \sum_{\tau \in \tau_{w}^{\text{act}}} \sum_l m_{w,l,\tau}^{\text{L,plan}} \quad \forall w
\]  

(37)

\[
m_{w}^{\text{G,plan}} - \sum_t \sum_k m_{k,t}^{\text{G}} = \lambda_{w}^{\text{G+}} - \lambda_{w}^{\text{G-}} \quad \forall w
\]  

(38)

## Page 8

Figure 4. Horizon length and resolution of planning and scheduling level. At the planning level, an operation plan at a resolution of 1 day is obtained for all nonfixed subhorizons of the 4-weeks planning horizon. At the scheduling level, a 7-day schedule at a resolution of 4 h is obtained only for the active subhorizon. The active subhorizon is shown in gray, the aggregated subhorizons are shown in white, and the fixed subhorizons are cross-hatched.

\[
m_{goal} = \sum_{\tau \in \tau_{c}^{act}} \sum_{k} m_{k,\tau}^{G,plan} \quad \forall w \tag{39}
\]

4. RESULTS

An illustrative example and a case study in industrial waste incineration management have been conducted in collaboration with an industrial partner to show the advantages of integrating planning and scheduling of industrial waste incineration, compared to stand-alone scheduling, in terms of energy efficiency and environmental impact of the process. Both the illustrative example and the case study were implemented in GAMS and solved using CPLEX 12.5 for MILP problems on a Dell Optiplex 9020 computer with an Intel Core i7-4790 processor (3.60 GHz CPU, 16 GB RAM).

In view of (i) the size and nature of industrial waste incineration problems, where logistics and inventory management, but also operational optimization, are key challenges; (ii) the lack of far-sighted and high-resolution optimization tools in the field of industrial waste incineration; and, (iii) the aforementioned potential benefits of hierarchical model integration; this works aims to integrate planning and scheduling of industrial waste incineration in order to systematically improve the energy efficiency and the environmental impact of the process.

4.1. System Description. The case study and the illustrative example of the work are based on a chemical plant located in Switzerland. The plant has 30 different production facilities, which generate \(\sim 65,000\) tons of combustible waste each year; this waste is treated in an in-house incineration facility, using two ovens. The incineration facility has been described in detail in the work by Abächerli et al. and consists of (i) two incineration units with 10 and 9 incineration lances, respectively, (ii) 17 intermediate storage tanks, (iii) 12 unloading pumps, (iv) a piping network, and (v) tank wagons for transferring waste from the different production facilities to the incineration site. Over 2000 different combustible waste streams have been fully characterized and can be attributed to one of 37 different waste families. On average, over 100 different waste streams are produced every week and must be disposed of using incineration.

4.2. Representation of Time. In this work, for both the planning and the scheduling models, time is discretized in periods of uniform duration, thus providing reference time grids for all tasks and operations to be planned or scheduled. Abächerli et al. identified the unloading of tank wagons as the key reference task in industrial waste incineration operations, which last 4 h, on average, in the case of the industrial partner. The scheduling horizon length was set to 7 days, since, at the industrial partner, waste production forecasts are updated weekly and short-term treatment strategies are set accordingly.

At the industrial partner, production plans with a 1 day resolution are updated on a monthly basis. From them, a first waste production forecast can be derived. Therefore, in this work, the planning horizon was set to 4 weeks and the resolution was set to 1 day. Figure 4 provides an overview of the horizon length and resolution of both planning and scheduling level considered in this work.

4.3. Illustrative Example. The purpose of the current illustrative example is to show the advantages of integrated planning and scheduling, compared to a stand-alone scheduling approach. For this purpose, a scenario of four consecutive operation weeks with alternate high and low average energy loads of waste supply has been set up, based on historic waste production data from the industrial partner (see Figure 5). The optimality gap was set to 0.01% for the planning and 0.50% for the scheduling models. As additional stopping criteria, the solving time for both scheduling and planning model was limited to 15,000 CPU s.

In a first step, the problem was solved for each of the 4 weeks consecutively, using the scheduling model introduced by Abächerli et al., which comprises the same objective function as the planning model in this work. Equation 40 provides a general formulation of such an objective function, where the goal is to minimize the overall auxiliary fuel costs, while

## Page 9

triggering waste incineration by penalizing excessive storage and by providing incentives for waste treatment.

objective function = auxiliary fuel costs + storage costs

- incineration revenues (40)

The amounts of waste stored at the production facilities and in intermediate storage at the end of each scheduling period were used as initial waste stocks for the subsequent week, similar to the case of integrated planning and scheduling (eqs 1 and 2). In a second step, the integrated planning and scheduling problem was solved, and in a third step, the performance of the two different approaches were compared. The waste forecast and the initial amount of waste stored (95 t of waste, with an average energy content of 4.5 MWh/t) were identical for both approaches.

Table 1 shows that, in the first case, with consecutive scheduling, no natural gas is required in weeks 1 and 3, which are the weeks with a high average energy supply through waste (see Figure 5). However, in both weeks with a low average energy supply through waste, the optimal solution of the scheduling problem requires the utilization of natural gas in order to overcome energy deficits in the incineration process and therefore to be able to properly incinerate the occurring waste. In contrast, when integrating planning and scheduling, no natural gas requirements are scheduled in any of the four weeks.

The average temperature profile of one of the incineration ovens (Figure 6) reveals that, in the case of consecutive scheduling, in Weeks 2 and 4, the temperatures is always at the lower limit, except in a few instances. These deviations are probably due to the stopping criteria imposed to the scheduling model, which allows one to terminate the optimization prematurely, leaving a certain optimality gap. Overall, the low energy input through waste in Weeks 2 and 4 drive the scheduling model to deliver a minimum temperature schedule, thus minimizing the use of natural gas. Still, according to the scheduling model, there is no way to avoid using natural gas to complete the process within the operational constraints. For Weeks 1 and 3, the temperatures had a tendency to be higher, sometimes even at the maximum allowed temperature, indicating that the energy supply is sufficient to treat the waste without the use of natural gas. Apparently, the given conditions pose no major problems to determine schedules, which avoid natural gas usage completely. This fact is also reflected in the running times given in Table 1. For Weeks 1 and 3, the solving time is much lower than in the case of the other two weeks, where apparently finding the schedule that minimizes natural gas consumption is more involved and requires much longer CPU processing times.

In the case of integrated planning and scheduling, in Weeks 2 and 4, the average temperatures are lower than in Weeks 1 and 3; however, contrary of the previous case, they often deviate from the minimum temperature, showing a more dispersed pattern. Furthermore, as already mentioned, no natural gas is required in any week in order to be able to treat the occurring waste. This implies that, in the case of integrated planning and scheduling, the energy shortages, which are forecasted ahead of the scheduling horizon, are taken into consideration on the planning level and waste treatment in Week 1 is targeted in such a way that energy-rich waste is held back for upcoming periods with low energy availability. In terms of running time, it can be observed that, with every week, the solving time increases (see Table 1). This is due to the fact that the solution-finding flexibility for the scheduling model is decreased with each iteration round. In the last week, it is no longer possible to postpone the incineration of some waste further back in time; as a result, it is more difficult to find a schedule that satisfies the targets imposed by the planning level, thereby making the task of finding an optimal solution more complex and, therefore, more time-intensive.

To better understand how the integration of planning and scheduling is able to outperform consecutive scheduling, Figure 7 provides insights on the amount and the average energy content of waste stored at the end of each subhorizon, and thus is transferred from one week to the next one. It can be seen that, in the case of integrated planning and scheduling, after the first week, less waste with higher energy content is saved for later, compared to the case of consecutive scheduling. Thereby, the energy deficits of the second week can be partially

### Table 1. Comparison of Consecutive Scheduling and Integrated Planning and Scheduling According to the Introduced Rolling Horizon Approach

|    | Consecutive Scheduling | Rolling Horizon |
|    | natural gas usage [t] | running time [CPU s] | natural gas usage [t] | running time [CPU s] |
| Week 1 | 0    | 62    | 0    | 268    |
| Week 2 | 28    | 15 473    | 0    | 501    |
| Week 3 | 0    | 373    | 0    | 5361    |
| Week 4 | 12    | 15 053    | 0    | 10 246    |

### Figure 6. Oven temperatures for incinerator 1. The two plots show the average incineration temperature for each period of the four weeks considered in Case Study 1. The plot on the left side shows the case of consecutive scheduling, and the plot on the right reflects the integration of planning and scheduling, according to the introduced rolling horizon approach. The lines indicate the limits of the allowed temperature range.

## Page 10

compensated. In the second week, less waste is treated in the case of integrated planning and scheduling; however, because of the higher average energy content of the treated waste, natural gas usage becomes dispensable. Similar trends can be observed for the last two weeks of the illustrative example. In Week 3, energy-rich waste is saved for Week 4 to compensate for the lack of energy content and finally, in Week 4 less waste with a higher energy content is treated when integrating planning and scheduling compared to consecutive scheduling.

Over the four weeks, in both cases, similar amounts of waste were treated: at the end of the fourth week, in both cases, there were \(\sim 60\) tons of waste left. In the case of integrated planning and scheduling, however, the average energy content of the remaining waste is \(\sim 25\%\) lower than in the case of consecutive scheduling. The total amount of waste treated in both cases and the average energy content are shown in Table 2. The difference in energy supplied to the incineration units between the integration of planning and scheduling and the sequential scheduling approach amounts to \(\sim 75\) MWh, which is equivalent to 5.2 tons of natural gas. However, in the case of consecutive scheduling, a total of 40 tons of natural gas were needed in order to guarantee proper combustion over the four weeks (see Table 1), corresponding to an average natural gas consumption of 0.14 MWh per ton of waste treated (see Table 2). Despite the fact that, in the case of integrated planning and scheduling, less energy-rich waste is left for future at the end of the four-week period, the overall performance is still more energy-efficient than in the case of consecutive scheduling. This is due to the fact that the energy saved through the complete avoidance of natural gas through the integration of planning and scheduling exceeds the reduced energy content of the remaining waste at the end of the fourth week, compared to the consecutive scheduling approach.

4.4. Case Study. The case study was conducted to show the potential benefits of using systematic planning and scheduling, integrated according to the introduced rolling horizon approach, compared to consecutive scheduling over a long time period. Similar to the illustrative example, the problem was first solved for each of the 52 weeks consecutively using the scheduling model introduced by Abaeherli et al., and in a second step, the methodology integrating planning and scheduling introduced above was applied to solve the waste incineration problem for the same year. Since the planning horizon spans four weeks, all results are presented as four-week averages. In a third step, the performance of the two

Figure 7. Amount and average energy content of stored waste at the end of each scheduling subhorizon. On the left side, the quantities of waste remaining at the end of each week in the case of consecutive scheduling are shown in light gray and their average energy content is shown in dark gray. On the right side, the same information is provided for the integration of planning and scheduling, according to the introduced rolling horizon approach. The initial conditions in both approaches were the same. The final waste stock shown includes both the waste stock at the production facility and the waste stored in the intermediate storage tanks at the end of each subhorizon.

Figure 8. Historic energy supply to the incineration units at the industrial site. The plot provides the four-week average energy supply per ton of waste treated from waste and natural gas for the year 2014. The dark gray part indicates the energy supply through natural gas, while the light gray part gives the average energy contained in the different waste streams that have been incinerated.

## Page 11

approaches was compared and put in reference to the actual historical performance of the industrial partner. The optimality gap was set to 0.01% for all models, and the solving time was limited to 2000 CPU s for the consecutive scheduling approach and to 1000 CPUs for both the planning and the scheduling model of the rolling horizon approach.

The actual waste incineration performance of the industrial partner for 2014 was used as a basis for the comparison. Figure 8 provides an overview of the four-week average energy content of incinerated waste and the energy requirement of auxiliary fuel—in this case, natural gas—in order to overcome energy deficiencies in the incineration process of the industrial partner in 2014. The annual average energy content of all waste streams in 2014 was 3.924 MWh/twaste and an average of 0.215 MWh/twaste of natural gas was required. Since no historic waste production forecasts for 2014 are available at the industrial partner, the forecasts used in this case study correspond to the actual historic waste production. Consequently, the initial conditions in this case study are not equal to those at the incineration site in 2014; therefore, comparisons between historic and modeled performance should be studied with caution.

Figure 9 shows the cumulated amount of waste treated in 2014 at the industrial partner as well as the modeled cumulated amounts for both the consecutive scheduling and the integration of planning and scheduling. The total annual modeled performance of both approaches deviate by <3.9% from the actual historical performance of the industrial partner. The proximity of the modeled performance to the historic one shows that both approaches do not seem to have difficulties in handling similar waste quantities as in real industrial situations. This is extremely valuable, especially considering the fact that the main purpose of industrial incinerators is to dispose of all occurring waste without causing holdups in production processes. Furthermore, it can be seen that there is only a small difference of 0.3% when comparing the performance of

Figure 9. Modeled and historic cumulated amount of waste treated. The plot shows the historical performance (HP) of the industrial site, in terms of total quantity of waste treated accumulated over each four-week block of 2014, as well as the modeled performance in the case of consecutive scheduling (CS) and in the case of integrated planning and scheduling, following the introduced rolling horizon approach (RH).

Figure 10. Modeled and historic cumulative natural gas consumption. The plot shows the historical performance (HP) of the industrial incineration plant, in terms of natural gas consumption accumulated over each four-week block of 2014, as well as the modeled performance in the case of consecutive scheduling (CS) and in the case of integrated planning and scheduling, following the introduced rolling horizon approach (RH).

Figure 11. Modeled and historic amount of natural gas consumption per ton of waste treated. The plot shows the historical performance (HP) of the industrial incineration plant in terms of total quantity of natural gas consumption per ton of waste treated for each four-week block of 2014, as well as the modeled performance in the case of consecutive scheduling (CS) and in the case of integrated planning and scheduling, following the introduced rolling horizon approach (RH).

## Page 12

consecutive scheduling and integrated planning and scheduling, in terms of total amount of waste treated.

In Figure 10, the cumulative natural gas consumption is shown. It can be clearly seen that systematic optimization of industrial waste incineration, independent of the used approach, bears substantial improvement potential to reduce industrial auxiliary fuel consumption. Furthermore, Figure 10 shows that, over the entire year, the integration of planning and scheduling outperforms consecutive scheduling by 15.9%, in terms of total natural gas consumption. This corresponds to an overall reduction of \(\sim 900\) MWh of natural gas for the year 2014. The comparison of the historical performance and the simulation results from the rolling horizon approach at the end of the year indicates a theoretical potential savings of auxiliary fuel consumption of \(>60\%\).

In Figure 11, the average natural gas consumption per ton of waste treated is shown for every four-week block of 2014. It can be seen that the modeled performance, obtained either through consecutive scheduling or by the integration of planning and scheduling, is always better than the actual historical performance of the industrial partner. A theoretical reduction of natural gas of \(>50\%\), compared to the actual industrial performance, is possible for any of the two approaches compared in this case study, with the exception of the four-week blocks including Weeks 1–4, 33–36, and 37–40. In the first block including Weeks 1–4, the extensive modeled natural gas consumption is probably due to the low average energy content of waste of 3.216 MWh/twaste occurring in this four-week period, as seen in Figure 8. Hence, not many options are left to systematically optimize the exploitation of energy contained in the waste to overcome the energy deficits, because there is simply not enough energy supply through waste, making extensive use of natural gas unavoidable. For the remaining two four-week blocks (Weeks 33–36 and 37–40), it seems that the waste production and other operational constraints would not allow one to improve the waste incineration performance significantly, compared to the actual historic waste management, despite average energy supply through waste.

When comparing the consecutive scheduling and the integration of planning and scheduling in terms of energy efficiency, the integration of planning and scheduling outperforms consecutive scheduling in most four-week blocks of 2014, in terms of natural gas consumption per ton of waste treated, as seen in Figure 11. The different four-week blocks can be divided in three groups: (i) blocks in which both approaches perform equally well, (ii) blocks in which the integration of planning and scheduling outperforms consecutive scheduling, and (iii) blocks in which consecutive scheduling outperforms the integration of planning and scheduling.

The blocks containing Weeks 5–8, 25–28, 37–40, and 49–52 can be attributed to the first group, where the performance of both approaches are similar. In these cases, the absolute difference between the performances of both approaches does not exceed 0.003 MWh/twaste treated. Such small differences are difficult to explain and are possibly a result of the stopping criteria regarding the optimality gap allowed when optimizing. Furthermore, in the illustrative example, it also could be seen that it is not unusual to have situations where both approaches perform equally well, especially in the cases where there is an abundance of energy-rich waste and the use of natural gas is completely avoided. Precisely this situation could be the case in the blocks including Weeks 25–28 and 49–52, where the average energy content of the available waste is quite high with 4.212 and 4.202 MWh/twaste of waste treated (Figure 8). For these four-week blocks, not surprisingly, the absolute quantities of natural gas used, which can be seen in Figure 11, also are very close and do not deviate by more than 10 MWh over the entire 4 weeks for each block.

All remaining blocks, except the one including Weeks 33–36, can be attributed to the second group, in which the integration of planning and scheduling seems to outperform consecutive scheduling, in terms of natural gas consumption per ton of waste treated. This agrees with the results of the illustrative example, which states that far-sighted approaches, in which planning and scheduling are integrated, outperform more narrow-sighted approaches of consecutive stand-alone scheduling. Also, in terms of total natural gas consumption, the same trends can be observed, with the exception of the block including Weeks 37–40. In this specific case, more natural gas is consumed (+1.8%) but also more waste is treated (+6.4%), therefore explaining the higher treatment efficiency, in terms of natural gas per ton of waste treated.

Finally, according to Figure 11, consecutive scheduling seems to outperform the integration of planning and scheduling, in terms of energy efficiency in the block including Weeks 33–36 and, therefore, requires a deeper analysis. The overall natural gas consumption is lower for integrated planning and scheduling (−7.6%) than for consecutive scheduling; this is also true for the total amount of incinerated waste (−16.1%). A look on the optimization statistics (see Supporting Information) reveals that, in the first week of this four-week block, the given time limitation is insufficient to determine an optimal solution (optimality gap of 27.0%) in the scheduling model of the rolling horizon approach; therefore, the imposed objective from the planning model cannot be achieved. To prove that the

## Page 13

apparently worse performance of the integration of planning and scheduling, compared to competitive scheduling, is an artifact of the imposed stopping criteria of the optimization, the simulation was repeated for this four-week block, increasing the available solution time. The results of this additional run showed that, when solved to optimality, the integration of planning and scheduling was able to provide a better performance, compared to the consecutive scheduling, in terms of natural gas consumption per ton of waste treated. Hence, the observations prove that the tight stopping criteria are responsible for the initial unfavorable result of the block containing Weeks 33–36 seen in Figure 11.

The reduction of the average natural gas consumptions is not only economically relevant in the incineration process but it also has a positive environmental impact. As a direct consequence, the amount of fume production per ton of waste treated is reduced and, with it, the workload of the incineration units, which leads to increased operation flexibility and higher treatment capacities. Furthermore, the workload of fume cleaning units is reduced, resulting in lower water, electricity, and scrubbing chemicals consumption per ton of waste treated, which is economically as well as environmentally beneficial. Finally, the emissions to the atmosphere per ton of waste treated are also reduced. As an example, Figure 12 shows the modeled and historic cumulative amount of \( \text{CO}_2 \) emitted to the atmosphere in 2014. The difference between the historical performance and the simulation results from the rolling horizon approach at the end of the year indicates a theoretical potential savings of \( 8.1\% \text{CO}_2 \) emissions, which could be achieved through optimal waste incineration management. Furthermore, integrated planning and scheduling outperforms consecutive stand-alone scheduling by \( 0.8\% \), in terms of total \( \text{CO}_2 \) emissions in 2014, which correspond to \( \sim 2600 \text{t of CO}_2 \).

As a consequence of the aforementioned difficulty to compare the systematic outcome of the rolling horizon approach to the actual performance, it could be difficult to reach a reduction of natural gas above \( 60\% \) and a reduction of \( \text{CO}_2 \) emission of \( 8\% \) through systematic optimization of industrial waste incineration. Nevertheless, the results of the case study emphasize that there is a substantial improvement potential in current industrial waste incineration routines. Furthermore, it proves that far-sighted integration of planning and scheduling provides better (or at least equally good) results than stand-alone scheduling.

5. CONCLUSION

Until now, waste incineration scheduling has been tackled as an independent entity, despite the fact that it has been repeatedly proven that the combination of both planning and scheduling can lead to more efficient solution with high resolution for a relatively long horizon. With this work, we introduce an integration approach for industrial waste incineration planning and scheduling with the objective of systematically supporting decision makers in daily routines by improving the energy efficiency of the incineration process, leading to a more economic and sustainable performance. The increase of the energy efficiency is achieved by finding optimized far-sighted and high-resolution storage, mixing and scheduling strategies of waste streams with different energy content, such that the auxiliary fuel consumption is minimized. Therefore, waste incineration is triggered by rewarding treatment and penalizing excessive storage.

The integrating strategy adopted in this work follows a bilevel hierarchical decomposition method, following a so-called “rolling horizon” approach. Therefore, high-resolution schedules can be obtained according to imposed targets by the planning level, which also consider future events laying beyond typical scheduling horizon lengths. Feasible schedules are obtained iteratively for all subhorizons of a planning horizon, and in a subsequent step, these schedules are fed back to the planning horizon, which re-evaluates the targets for the remaining subhorizons, taking into account the results of the already-obtained feasible schedules. The process is terminated when a feasible schedule is obtained for all subhorizons of the planning horizon. Both planning and scheduling models are formulated as mixed-integer linear programming (MILP) problems with a discrete time representation, based on single uniform grids.

Based on real industrial data, an illustrative example and a case study have been examined in order to show the benefits of using a rolling horizon approach, compared to consecutively solving stand-alone scheduling problems, and show the potential benefits of integrating planning and scheduling in industrial routines, compared to consecutive stand-alone scheduling. For this, a scenario of four consecutive operation weeks with alternating high and low average energy loads of waste supply has been set up. It could be shown that, in the case of integrated planning and scheduling, in the weeks with high-energy supply through waste, some energy-rich waste is saved for upcoming weeks with lower energy content, and thus auxiliary fuel usage can be reduced or even completely avoided. In contrast, in the case of consecutive scheduling, the system provides less far-sighted solutions, leading to the requirement of 0.14 MWh of auxiliary fuel—in this case, natural gas—per ton of waste treated, in order to overcome the energy shortages. The results suggest that, by applying more far-sighted approaches that integrate planning and scheduling, results that are better than (or, in the worst case, at least as good as) those observed in the case of consecutive scheduling can be obtained with similar computational effort.

In addition, a case study was constituted to show the potential benefits of using systematic planning and scheduling, integrated according to the introduced rolling horizon approach, compared to consecutive scheduling over one year and to put the results in reference to the actual historical performance at the industrial incineration plant. Results indicate that integrating planning and scheduling, compared to consecutive stand-alone scheduling, leads to significant improvements, in terms of auxiliary fuel usage (∼16% savings) and \( \text{CO}_2 \) emissions (∼1% reduction) per ton of waste treated. In addition, the findings of the illustrative example, indicating that integration of planning and scheduling leads to results that are better than, or at least as good as, the results observed in the case of consecutive scheduling, were confirmed. Furthermore, the results of the case study showed that there is a substantial improvement potential in the way waste is incinerated in the industry today, identifying potential auxiliary fuel savings of \( 60\% \) and \( \text{CO}_2 \) emission reduction of \( 8\% \) per ton of waste treated through systematic optimization of industrial waste incineration.

In the future, the methodology that has been introduced should be helpful for decision-makers, who must cope with nontrivial waste management, where empiric decision making is insufficient to optimally master the complex tasks, in terms of energy efficiency, e.g., in large chemical sites, with in-house

## Page 14

waste incineration units and a large variety on liquid waste. Therefore, long-term testing of the introduced integration approach in industry would be desirable. By doing so, the performance of the approach, compared to empiric decision-making, could be better evaluated, thus providing deeper analysis on how decision making in daily routines is systematically supported. Moreover, the effect of uncertainty in waste production forecasts and waste composition on the integrated planning and scheduling system should be analyzed in depth and eventually included in the integration method introduced in this work.

Nevertheless, at this stage of the project, the methodology introduced can help decision-makers to anticipate possible bottlenecks in waste incineration by providing valuable information on expected storage availability and incineration performance, thus allowing early precautionary measures to be taken, if needed. Moreover, the methodology that has been introduced can easily be used to evaluate different scenarios, such as new investments, or unforeseen events, such as unit breakdowns, or to sensitize people within a company on the importance of accurate waste generation forecasts.

### ASSOCIATED CONTENT

#### Supporting Information

The Supporting Information is available free of charge on the ACS Publications website at DOI: 10.1021/acs.icr.7b01250.

Optimization statistics for the planning model and scheduling model in the rolling horizon approach (PDF)

### AUTHOR INFORMATION

#### Corresponding Author

*Tel.: +41 44 633 44 86. E-mail: elisabet.capon@chem.ethz.ch.

#### ORCID

Elisabet Capón-García: 0000-0002-4469-7845

#### Funding

This work was supported by Lonza Group AG and the Swiss Commission for Technology and Innovation (CTI) [CTI-No. 15840.1 PFIW-IW].

#### Notes

The authors declare no competing financial interest.

### ACKNOWLEDGMENTS

Financial support received from the Swiss Commission for Technology and Innovation (CTI) and Lonza Group AG is appreciated. Special thanks go to the waste and energy management of Lonza AG Visp for the technical support and help received, as well as to Dr. Claudio Abächerli, Sara Badr, and Vasco Bolis for proofreading and contributions to the manuscript.

### ABBREVIATIONS

- EWO = enterprise-wide optimization
- MILP = mixed-integer linear programming
- MSW = municipal solid waste
- MU = monetary unit
- WtE = waste-to-energy

### NOMENCLATURE

#### Sets

- \(d = \text{set of days in a scheduling horizon}\)
- \(f = \text{set of waste families}\)
- \(i = \text{set of intermediate storage tanks}\)
- \(j = \text{set of subhorizons}\)
- \(k = \text{set of incinerator units}\)
- \(l = \text{set of lances}\)
- \(s = \text{set of fractions}\)
- \(t = \text{set of time periods of the scheduling model}\)
- \(u = \text{set of unloading pumps}\)
- \(w = \text{set of waste streams}\)
- \(x = \text{set of pollutants}\)
- \(y = \text{set of fume components}\)
- \(\tau = \text{set of time periods of the planning model}\)

#### Subsets

- \(il_{ij}^{\text{pipe}} = \text{subset of pipe connections between intermediate storage tank } i \text{ and incineration lance } l\)
- \(lk_{lk} = \text{subset of lances } l \text{ belonging to incinerator } k\)
- \(td_{id} = \text{subset of time periods } t \text{ belonging to day } d\)
- \(w_{w}^{\text{direct}} = \text{subset of waste streams } w \text{ that must be directly incinerated (no intermediate storage possible)}\)
- \(w_{w}^{\text{max}} = \text{subset of mixable waste streams } w\)
- \(wf_{wj} = \text{subset of waste streams } w \text{ belonging to waste family } f\)
- \(w_{i}^{\text{comp}} = \text{subset of compatible waste streams } w \text{ and tanks } i\)
- \(w_{i}^{\text{pipe}} = \text{subset of pipe connections between production facility of waste } w \text{ and tank } i\)
- \(\tau_{c}^{\text{set}} = \text{subset of periods } \tau \text{ belonging to the active subhorizon}\)

#### Parameters

- \(C^G = \text{cost of auxiliary fuel [MU/kg]}\)
- \(C_{w}^{\text{inc}} = \text{charged prices to production facilities for the treatment of a specific waste stream } w \text{ [MU/kg]}\)
- \(C_{w}^{S} = \text{cost of additional storage of waste } w \text{ per period [MU/kg]}\)
- \(C_{p}^{\text{H}_2\text{O}} = \text{specific heat capacity at constant volume of water at temperature } T^0 \text{ [kJ (kg K)^{-1}]}\)
- \(C_{p,k}^{T} = \text{specific heat capacity at constant volume of fume compound } y \text{ at temperature } T^0 \text{ [kJ (kg K)^{-1}]}\)
- \(C_{p,k}^{T_{max}} = \text{specific heat capacity at constant volume of fume compound } y \text{ at temperature } T^{\text{cond}} \text{ [kJ (kg K)^{-1}]}\)
- \(C_{p,k}^{T_{max}} = \text{specific heat capacity at constant volume of fume compound } y \text{ at temperature } T_{k}^{\text{max}} \text{ [kJ (kg K)^{-1}]}\)
- \(C_{p,k}^{T_{k}} = \text{specific heat capacity at constant volume of fume compound } y \text{ at } T_{k}^{\text{min}} \text{ [kJ (kg K)^{-1}]}\)
- \(D = \text{number of days of the scheduling horizon [days]}\)
- \(H_{w} = \text{higher heating value of waste stream } w \text{ [kJ/kg]}\)
- \(H^G = \text{higher heating value of auxiliary fuel [kJ/kg]}\)
- \(M = \text{large positive constant used in big } M \text{ constraints}\)
- \(M_{k}^{\text{comp,plan}} = \text{maximum auxiliary fuel inlet in incinerator } k \text{ per period in the planning model [kg]}\)
- \(M_{k}^{\text{Gmin,plan}} = \text{minimum auxiliary fuel inlet in incinerator } k \text{ per period in the planning model [kg]}\)
- \(N^{\text{dir1,plan}} = \text{maximum number of different waste streams } w \text{ that can be received by an incineration lance } l \text{ per period in the planning model [-]}\)
- \(N^{\text{dir2,plan}} = \text{maximum number of different incineration lances } l \text{ that can receive a waste stream } w \text{ per period in the planning model [-]}\)
- \(N^{\text{IL1,plan}} = \text{maximum number of different intermediate storage tanks } i \text{ that can send waste to an incineration lance } l \text{ per period in the planning model [-]}\)
- \(N^{\text{IL2,plan}} = \text{maximum number of different incineration lances } l \text{ that can receive waste from intermediate storage tanks } i \text{ per period in the planning model [-]}\)

## Page 15

\(N^{\text{stol,plan}} = \text{maximum number of different waste streams } w\) that can be received by an intermediate storage tank \(i\) per period in the planning model \([-]\) \(N^{\text{sto2,plan}} = \text{maximum number of different storage tanks } i\) that can receive a waste stream \(w\) per period in the planning model \([-]\) \(P_{w,x} = \text{amount of pollutant } x\) contained in waste stream \(w\) [kg/kg] \(P_{k,x}^{\text{max}} = \text{maximum allowed load of pollutant } x\) in incinerator \(k\) per period [kg] \(T^0 = \text{outside temperature [K]}\) \(T^{\text{cond}} = \text{condensing temperature of water [K]}\) \(P_k^{\text{max}} = \text{maximal temperature allowed in incinerator } k\) [K] \(T_k^{\text{min}} = \text{minimal temperature required in incinerator } k\) [K] \(V_w^0 = \text{initial volume of waste stream } w\) at production facility [m\(^3\)] \(V_{w,\text{ir,plan}}^{\text{dir,plan}} = \text{maximum allowed waste that can be transferred to an incineration lance } l\) per period in the planning model [m\(^3\)] \(V_k^{\text{fr}} = \text{maximum allowed fume volume for incinerator } k\) per period in the planning model [m\(^3\)] \(V_l^1 = \text{volume of storage tank } i\) [m\(^3\)] \(V_{w,l}^{10} = \text{start volume of waste stream } w\) contained in intermediate storage tank \(i\) [kg] \(V_{w,l}^{\text{in,plan}} = \text{forecasted volume of waste stream } w\) produce in period \(\tau\) in the planning model [m\(^3\)] \(V_{l}^{\text{max,plan}} = \text{maximum volumetric throughput of an incineration lance } l\) per period \(\tau\) in the planning model [m\(^3\)] \(V_{l}^{\text{min,plan}} = \text{minimum volumetric throughput of an incineration lance } l\) per period in the planning model [m\(^3\)] \(V^{\text{fr,plan}} = \text{maximum volumetric throughput of a pipe per period of the planning model [m\(^3\)]}\) \(V_{w}^{\text{fr}} = \text{maximum available storage volume for waste stream } w\) at production facility [m\(^3\)] \(V^{\text{sto,plan}} = \text{maximum allowed waste that can be transferred to an intermediate storage tank per period in the planning model [m\(^3\)]}\) \(V^{\text{TV}} = \text{volume of tank wagons [m\(^3\)]}\) \(Y_{w,y} = \text{amount of fume component } y\) occurring by the combustion of waste \(w\) [kg/kg] \(Y_l^c = \text{amount of fume component } y\) occurring by the combustion of auxiliary fuel [kg/kg] \(\Delta H^{\text{vap}} = \text{specific heat of vaporization of water [kJ/kg]}\) \(\rho_{w,\text{in}} = \text{density of waste stream } w\) [kg/m\(^3\)] \(\rho_{k,y}^{\text{fr}} = \text{density of incineration compound } y\) at \(T_k^{\text{max}} [\text{kg/m}^3]\)  

Variables \(\in R\) \(z^{\text{plan}} = \text{objective function of the planning model [MU]}\) \(z = \text{objective function of the scheduling model [-}]\)  

Variables \(\in R_0\)  

\(\text{cost}^{\text{G,plan}} = \text{total cost of auxiliary fuel in the planning model [MU/kg]}\) \(\text{cost}^{\text{S,plan}} = \text{total cost of additional storage of waste } w\) in the planning model [MU/kg] \(m_{w,l,\tau}^{\text{dir,plan}} = \text{mass of waste } w\) transferred from the production facility to incineration lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{k,y,\tau}^{\text{F,plan}} = \text{mass of fumes components } y\) produced in incinerator \(k\) in period \(\tau\) in the planning model [kg] \(m^{\text{G,goal}} = \text{targeted amount of auxiliary fuel to be treated in the scheduling model in the scheduling model [kg]}\) \(m_{k,\tau}^{\text{G,plan}} = \text{mass of auxiliary fuel combusted in incinerator } k\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{vo,plan}} = \text{targeted amount of waste } w\) to be treated in the scheduling model in the scheduling model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the scheduling model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg] \(m_{w,l,\tau}^{\text{lo,plan}} = \text{mass of waste } w\) incinerated over lance \(l\) in period \(\tau\) in the planning model [kg]

## Page 16

b<sub>w,h</sub><sup>sto,plan</sup> = binary variable indicating whether waste \(w\) is being transferred to an intermediate storage tank \(i\) in period \(\tau\) in the planning model  
b<sub>w,h</sub><sup>WL,plan</sup> = binary variable indicating whether waste stream \(w\) is stored in tank \(i\) in period \(\tau\) in the planning model  

**Rolling Horizon Flowsheet**  
\(j = \text{set of subhorizons, which is equivalent to the set of iterations in the rolling horizon approach}\)  
\(SH_j = \text{subhorizon } j\)  
\(SH^{act} = \text{active subhorizon}\)  
\(SH^{gg} = \text{aggregate subhorizon}\)  
\(SH^{fix} = \text{fixed subhorizon}\)  

## REFERENCES  

(1) Villar, A.; Arribas, J. J.; Parrondo, J. Waste-to-energy technologies in continuous process industries. *Clean Technol. Environ. Policy* 2012, 14 (1), 29–39.  
(2) Williams, P. T. *Waste Treatment and Disposal*, 2nd Edition; Wiley: Chichester, U.K., 2005.  
(3) Buekens, A. *Incineration Technologies*. In *Encyclopedia of Sustainability Science and Technology*; Meyers, R. A., Ed.; Springer: New York, 2012; pp 5235–5296.  
(4) Wassick, J. M. *Enterprise-wide optimization in an integrated chemical complex*. *Comput. Chem. Eng.* 2009, 33 (12), 1950–1963.  
(5) Achilles, C.; Moussiopoulos, N.; Karagiannidis, A.; Banias, G.; Perkoulidis, G. The use of multi-criteria decision analysis to tackle waste management problems: a literature review. *Waste Manage. Res.* 2013, 31 (2), 115–129.  
(6) Maravelias, C. T.; Sung, C. *Integration of production planning and scheduling: Overview, challenges and opportunities*. *Comput. Chem. Eng.* 2009, 33 (12), 1919–1930.  
(7) Kallrath, J. *Planning and scheduling in the process industry*. *OR Spectrum* 2002, 24 (3), 219–250.  
(8) Pinto, J. M.; Joly, M.; Moro, L. F. L. *Planning and scheduling models for refinery operations*. *Comput. Chem. Eng.* 2000, 24 (9–10), 2259–2276.  
(9) Phanden, R.; Jain, A.; Verma, R. Review on integration of process planning and scheduling. In *DAAAM International Scientific Book*; Katalinic, B., Ed.; DAAAM International: Vienna, Austria, 2011; Chapter 49, pp 593–619 (DOI: 10.2507/daaam.scibook.2011.49).  
(10) Kreipl, S.; Pinedo, M. *Planning and Scheduling in Supply Chains: An Overview of Issues in Practice*. *Prod. Oper. Manage.* 2004, 13 (1), 77–92.  
(11) Sung, C.; Maravelias, C. T. *Production Planning in Process Systems Engineering*. In *Process Systems Engineering*; Wiley–VCH Verlag GmbH & Co. KGaA: Weinheim, Germany, 2007; pp 269–284.  
(12) Verderame, P. M.; Elia, J. A.; Li, J.; Floudas, C. A. *Planning and Scheduling under Uncertainty: A Review Across Multiple Sectors*. *Ind. Eng. Chem. Res.* 2010, 49 (9), 3993–4017.  
(13) Shobrys, D. E.; White, D. C. *Planning, scheduling and control systems: Why cannot they work together*. *Comput. Chem. Eng.* 2002, 26 (2), 149–160.  
(14) Dimitriadis, A. D.; Shah, N.; Pantelides, C. C. *RTN-based rolling horizon algorithms for medium term scheduling of multi-purpose plants*. *Comput. Chem. Eng.* 1997, 21, S1061–S1066.  
(15) Abaeherli, M. L.; Capón-García, E.; Szijjarto, A.; Hungerbühler, K. *Optimized energy use through systematic short-term management of industrial waste incineration*. *Comput. Chem. Eng.* 2017, 104, 241–258.  
(16) Grossmann, I. E. *Advances in mathematical programming models for enterprise-wide optimization*. *Comput. Chem. Eng.* 2012, 47 (0), 2–18.  
(17) Li, Z.; Ierapetritou, M. G. *Rolling horizon based planning and scheduling integration with production capacity consideration*. *Chem. Eng. Sci.* 2010, 65 (22), 5887–5900.  

(18) Papadimitriou, D.; Fortz, B. A. *Rolling Horizon Heuristic for the Multiperiod Network Design and Routing Problem*. *Networks* 2015, 66 (4), 364–379.  
(19) Ciuwen, C.; Xingsheng, G.; Zhong, X. *A data-driven rolling-horizon online scheduling model for diesel production of a real-world refinery*. *AIChE J.* 2013, 59 (4), 1160–1174.  
(20) Zamarripa, M.; Marchetti, P. A.; Grossmann, I. E.; Singh, T.; Lotero, I.; Gopalakrishnan, A.; Besancon, B.; André, J. *Rolling Horizon Approach for Production–Distribution Coordination of Industrial Gases Supply Chains*. *Ind. Eng. Chem. Res.* 2016, 55 (9), 2646–2660.  
(21) Marquant, J. F.; Evins, R.; Carmeliet, J. *Reducing Computation Time with a Rolling Horizon Approach Applied to a MILP Formulation of Multiple Urban Energy Hub System*. *Procedia Comput. Sci.* 2015, 51, 2137–2146.  
(22) Abaeherli, M. L.; González, D. S.; Capón-García, E.; Hungerbühler, K. *In Mathematical Optimization of Real-time Waste Incineration Scheduling in the Industry, 26th European Symposium on Computer Aided Process Engineering: Parts A and B; Elsevier: Amsterdam, 2016; p 13.  
(23) Floudas, C. A.; Lin, X. *Continuous-time versus discrete-time approaches for scheduling of chemical processes: A review*. *Comput. Chem. Eng.* 2004, 28 (11), 2109–2129.

