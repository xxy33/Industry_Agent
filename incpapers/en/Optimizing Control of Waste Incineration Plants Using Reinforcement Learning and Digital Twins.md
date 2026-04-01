## Page 1

Optimizing Control of Waste Incineration Plants Using Reinforcement Learning and Digital Twins

Martin Schlappa, Jonas Hegemann, and Stefan Spinner

Abstract—More than 60 waste incineration plants (WIPs) are active across Germany. WIPs have various levels of automation, but they still rely on manual operations by human operators. Human operators tend to rely on a few operational levers and infrequent interventions to manage the complex combustion process. Consequently, the combustion process is managed rather inefficiently, and steam outputs and emission levels are not optimal. This article investigates how reinforcement learning (RL) can help enhance process automation and, thus, optimize the combustion process, e.g., by making more frequent and diverse interventions. An RL agent is trained via trial and error with a reward function that includes the optimization criteria. Since the actual equipment, i.e., the real WIP, cannot be used as the training environment, a digital twin is built using original plant data and a neural network. The RL agent is then trained in this offline environment with the deep Q-network algorithm. First, our work demonstrates that a digital twin of a WIP can be built in a data-driven way. Second, we show that the RL agent outperforms the human operator. Thus, the application of RL might benefit the plant operator in financial terms and the environment in terms of reduced emission levels.

Index Terms—Combustion optimization, data-driven simulation, deep reinforcement learning, digital twin, optimal control, power plants, waste incineration nonlinear optimization.

I. INTRODUCTION

A S OF today, 66 waste incineration plants (WIPs) are active across Germany [1], accounting for 3.7% of Germany’s end energy consumption [2]. Despite the transition to renewable energy sources such as solar and wind, WIPs are here to stay for the foreseeable future because they offer predictable energy outputs, help meet consumers’ electricity and heating needs, and mitigate the environmental impact of landfills. Whereas other “conventional” power sources such as lignite, coal, or nuclear have experienced a steady decline [3] or have remained constant [4], the output from WIPs has increased slightly, mainly due to efficiency gains [5].

Yet, it has been argued that WIPs can be operated even more efficiently since many WIPs are at least in part operated manually by human operators [6]. Managing the combustion process is a complex task [7], [8], and thus, highly skilled and experienced personnel are required [9]. Such personnel will likely be harder to find [10], and even today, major performance differences can be seen between human operators.

Various automation systems exist and are already applied to industrial systems such as WIPs. For instance, rule-based process automation is usually used to avoid or mitigate major breakdowns (e.g., shutdowns due to temperature or pressure), and proportional-integral-derivative (PID) controllers help adjust parameters around a specific set point [11]. Unlike a human operator, these systems operate 24/7 with no breaks, but they tend to only work well in simple, linear environments [6], [12]. Unfortunately, the combustion process within a WIP is more complex, so frequent human intervention is needed to improve performance [13].

More advanced controls such as model predictive control (MPC) can also be applied [14]. But these systems have their limitations: They usually require significant amounts of engineering and finetuning, a model of the process is needed, the computation time is online, and it can be long, applications of MPC in nonlinear, dynamic processes are rare, and in general, MPC is not very flexible [15], [16], [17], [18], [19], [20], [21]. Thus, MPC, which originated in the realm of industrial chemistry [18], is only rarely (if at all) used in power plant environments [19].

Reinforcement learning (RL) provides a new approach to automate and optimize the WIP using “learning by doing” and, thus, overcoming many of the issues mentioned previously. An agent is trained via “trial and error”, given a reward function that considers the operational tradeoffs of maximizing steam output while keeping emission levels low. This way, performance levels can be reached that exceed human performance. Since training within the real environment is neither possible nor desirable [22], [23], a data-driven simulation (“digital twin”) of the WIP is built using a neural network architecture.

Thus, this article contributes to the application of RL in complex, industrial systems, an area that is still vastly under-researched compared to more classic approaches such as MPC, especially in the energy sector [24]. It uses a significant amount of original plant data, proposes a highly data-driven process to build a digital twin of the WIP, and discusses a procedure for training an RL model in an offline mode. Thus, it helps bridge the gap between theoretical research on control problems and real-life industrial issues, demonstrating that RL can be used to operate and optimize a WIP.

## Page 2

The rest of this article is organized as follows. Section II discusses applications of RL in industrial systems such WIPs. Section III presents the setup of the digital twin of the WIP, the RL agent’s design, and the RL agent’s interaction with the digital twin. Section IV demonstrates the quantitative and qualitative performance of the RL agent and the limitations of this approach. Finally, Section V concludes this article.

II. RELATED WORKS

RL has been researched for decades [25], [26], [27], [28], [29], and recently, it has experienced a significant increase in interest due to “benefiting from big data, powerful computation, new algorithmic techniques, mature software packages and architectures, and strong financial support” [28, p. 5]. The interest has been amplified by the superhuman performance in Atari Games [30], [31] and the victory of Google DeepMind’s AlphaGo against Lee Sedol in March 2016 [26], [32]. For a more detailed timeline, see [20]. Outside the realm of video games, RL has been applied to learn various tasks: for instance, Behnke and Bennewitz [33] taught a robot to play soccer, Arel et al. [34] used RL for traffic light control, whereas Grissom et al. [35] used it for simultaneous machine translation, Zhou et al. [36] optimized chemical reaction with RL and Zheng et al. [37] trained a model to provide personalized online news. Generally, most real-life applications seem to come from the area of robotics [38], [39], [40], autonomous driving [41], system control [42], and related problems.

A. Reinforcement Learning in Thermal Power Plants

Relative to the research of RL in games and robotics, the research on RL in industrial applications is more limited since “generally, academic research groups have only limited access to real industrial data and applications” [43, p. 1]. Nonetheless, thermal power plants present a great use case for the application of RL because lots of data are logged for regulatory and safety reasons, plant operations and the combustion dynamics tend to be very complex, thus overwhelming other automation systems such as PID controllers or MPC, and efficiency gains can have a significant impact on the environment simply due to the sheer amount of power plants worldwide.

As an early example, Stephan et al. [13] applied multiagent RL to control a hard-coal power plant. Four agents, represented by neural function approximators, are used to manipulate 12 controls with an action space of \([-1, 0, 1]\). They show that the efficiency factor (inversely related to the air consumption) can be increased and NOx-emissions reduced while satisfying several limits such as steam and gas temperatures. More recently, Cheng et al. [44] used the deep Q-network algorithm (DQN) to optimize flue gas emissions, boiler efficiency, and coal consumption of a coal-fired boiler. The boiler is simulated using data from the distributed control system (DCS) and a combination of a long short-term memory (LSTM) module with a convolutional neural network. Four controls are manipulated with an action space of \([-1, 1]\). The results show a reduction in flue gas emissions of \(\sim 25\%\), an increase in boiler efficiency of \(\sim 0.2\%\), and a reduction in coal consumption of \(\sim 5\%\) compared to the baseline.

Zou et al. [45] followed a similar approach to Cheng et al. [44] to optimize the control of a thermal power plant with a combination of simulator and optimizer. However, they use a dense neural network architecture for their simulator and the deep deterministic policy gradient (DDPG) as their RL optimizer, showing that DDPG outperforms the genetic algorithm. Fu et al. [46] focused on denitrification efficiency. They use LSTM to predict the efficiency of selective catalytic reduction and an asynchronous advantage actor-critic (A3C) model to optimize the control using six controls. The results show that the A3C model enables a denitrification efficiency above the target level in \(>96\%\) of the time. In the most recent studies, Adams et al. [7] used an advantage actor-critic model to optimize a commercial circulating fluidized bed (CFB) power plant for a good balance between steam output and emission levels. The CFB power plant is simulated using deep neural networks. They show that electricity generation can be increased by \(\sim 2\%\) while reducing emissions by \(\sim 1.5\%\). Zhan et al. [6] introduced DeepThermal, a data-driven system that increases combustion efficiency, reduces pollutant emission, and controls operational risks (e.g., safety constraints). To simulate the power plant, they propose several deep recurrent neural networks (RNN) for each stage of the combustion process. They develop a new RL algorithm called “model-based offline RL with restrictive exploration”, essentially an actor-critic approach with restrictive exploration during training. In contrast to the research mentioned before, Zhan et al. [6] implemented the solution in “4 coal-fired thermal power plants in China” after offline training, showing that DeepThermal can improve the combustion efficiency by up to \(\sim 0.5\%\).

While impressive progress has been made primarily on coal-fired plants, coal-fired plants and WIPs differ in fuel and boiler design, affecting the problem’s complexity. WIPs usually use untreated, heterogeneous waste, and thus, the energetic value of this fuel varies a lot [47]. In contrast, the energetic value of coal is stipulated in the procurement contract according to the needs of a specific coal-fired plant. Next, waste is burned straight on a grate firing system, whereas in coal-fired plants, the coal is first pulverized and then sprayed into the boiler to ensure consistent combustion. These differences mean that there is more uncertainty in the combustion process of a WIP. Thus, the control problem is significantly more complex since, for instance, varying energetic fuel value affects the temperature within the boiler, which needs to be adjusted to meet regulatory limits and optimal combustion levels.

B. Reinforcement Learning in Waste Incineration Plants

Research on applications of RL in WIPs is minimal: Only two research papers can be found from 2004 and 2010. However, research in this field is necessary since, in contrast to coal-fired plants, WIPs are here to stay for the following decades, and thus, optimized control using RL can provide significant upside in the long run.

Stephan et al. [48] used action dependent heuristic dynamic programming (ADHDP) to control the airflow in a WIP to avoid high CO emissions. The controller is pretrained to mimic the

## Page 3

To test the digital twin further than we did in our research, one could ask a human operator to operate the digital twin and give feedback on the “feel” of the model (see Fig. 1, option B). And finally, the trained RL agent could be implemented in the real environment to prove the performance (see Fig. 1, option C). However, options B and C are not part of this work and remain aspects for future research. The comprehensive implementation process is described in Fig. 2.

A. Data

This article is supported by Uniper Technologies GmbH, which has collected the data at a WIP in Germany. Data come from the plant’s DCS and is available from multiple days across three years, approximately 330 h of operations in 30-s frequency, resulting in over 40 000 data points. In total, 32 variables are measured, clustered in 3 categories (similar to [44], [45]): 12 control variables, 2 performance variables, and 18 observation variables (see Table VIII for further details). The control variables are used to influence the combustion process, more specifically, the performance variables steam output and oxygen levels: Steam output is crucial for the plant operator to produce electricity and heat. Yet, too much steam is bad since it negatively affects the machinery. The oxygen level indicates the “quality” of the combustion: As a general rule, the lower the oxygen level, the better the combustion, and the lower the emissions.

No fuel or oxygen is left in perfect, stoichiometric combustion because their amounts exactly match. However, in an actual boiler, things are not perfect: local fires occur, fuel is not homogeneous, and the air is not moving in perfect planar currents. Having less oxygen than needed leads to emissions of CO. Therefore, typically, more oxygen is required than the optimal stoichiometric amount to compensate for all inhomogeneities. On the other hand, too much air in the system reduces its efficiency since the used air needs to be moved and prewarmed. Thus, there is an optimal amount of oxygen in the system. The observation variables help describe the state of the boiler (e.g., various pressure and temperature measurements).

The data of the human operator itself reveal some of the critical operational issues: 1) human operators only use a few of the control levers; 2) human operators act only infrequently, leading to a long time of inactivity followed by rather “big interventions”; 3) the performance is rarely optimal nor even close to it.

1) Control Levers: In total, 12 control levers are available in the process. Table I shows how many times a control lever was adjusted on average per hour. Given the 30-s frequency of data collection, a maximum of 120 actions per hour can be logged. Three control levers are never used, and four more are rarely used (i.e., <5 actions per hour). Of the remaining five control levers, the secondary air flaps are not controlled manually but automatically by a conventional controller, explaining why they are changed more than 80 times per hour. Thus, the human operators mainly operate the power plant with only three levers (the two air flaps at the end of the grate (air flap 4 and air flap 5) and the load factor), which are adjusted on average 6–11 times per hour. Note that these three levers are “fast” levers,

## Page 4

Fig. 2. Design of the implementation approach.

| Control variables | Average actions per hour (max = 120) |
|-------------------|----------------------------------------|
| Secondary air flap (front) | 88                                 |
| Secondary air flap (back) | 80                                 |
| Air flap 4          | 11                                 |
| Air flap 5          | 8                                  |
| Load factor        | 6                                  |
| Swirl flap primary airflow 1 | 4                                 |
| Swirl flap primary airflow 2 | 4                                 |
| Air flap 3          | 2                                  |
| Load regulator      | 1                                  |
| O2 controller       | -                                  |
| Air flap 1          | -                                  |
| Air flap 2          | -                                  |

i.e., they directly impact the combustion process without long delays, which is why human operators prefer them.

In theory, the RL approach could help overcome this shortfall since all control levers could be given to the RL agent as possible actions. Unfortunately, this is not possible in our setup since the digital twin is built upon this data. Thus, these seven control levers cannot be adequately simulated because only too little (or no) data are available for them. Therefore, the RL agent will only be trained to use the three control levers that the human operators use the most (air flap 4, air flap 5, and the load factor).

2) Infrequent Actions: Table I already shows how limited human operators intervene in the process. To put it differently: On average, human operators change one of the control levers 36 times per hour, usually changing multiple controls simultaneously. Thus, they effectively only intervene 23 times per hour. Interestingly, these actions are not equally spread over time but rather happen in intervals. The human operator operates the plant for several minutes, followed by periods of inactivity (breaks between such intervention periods last, on average, 16 min). Fig. 3 shows this typical behavior. The fact that actions are performed rarely entails that the actions tend to be rather significant interventions even though more frequent but smaller interventions would be preferred from a process perspective. Performing an optimal action would mean that the process is in an optimal state after the action has been propagated through the system. The more time passes after an optimal action has been performed, the more the system has potentially drifted away from the optimal state. Thus, continuous optimal actions are necessary to maintain an optimal state in the system.

3) Suboptimal Performance: A closer look at the two performance variables (i.e., steam output [t/h] and oxygen level [%]) shows that the combustion is volatile and that the targets are rarely met (see Fig. 4). The oxygen target (+/−5%) is only met during 3% of plant operations, while the steam target (+/−5%) is met during 25%. Meeting both targets simultaneously is even rarer (1% of plant operations), revealing a general problem: The operational goals for the performance variables do not necessarily fall within a process regime that is perfectly suitable for steady operation. Often, operational goals are formulated based on economic or political interests. In a second stage, the goals are then adjusted by process engineers to meet the technical requirements of the plant, respectively, the process. Naturally, the final conditions are not in perfect agreement with the plant’s design, which typically leads to problems in operations.

Before the data are used for the digital twin or the RL agent, all pressure variables are filtered using 2-min rolling averages to smoothen short-term fluctuations. For each control variable, an action variable is added, representing the delta between the respective control variable in \( t_0 \) versus \( t_{-1} \). This is needed since the RL agent outputs an action and not the target value of the control variable. Additional data features are engineered and added, such as averages over various periods in the past and past data points. The values are normalized using min-max-scaling to [0, 1] to facilitate the training process, a commonly used

## Page 5

technique in machine learning [50]. Since this increases the dimensionality of the input vector from \([1 \times 32]\) to \([1 \times 2156]\), the vector is reduced using principal component analysis (PCA) transformation to \([1 \times 253]\). This way, the relevant information in the data is kept while the overall amount of the data is reduced to facilitate the computation. After the data preparation, the full data set consists of \(\sim 36000\) data points, which are randomly split into training (70%), validation (10%), and test set (20%). The training set is used to train the models, the validation set to optimize the models, and the test set to provide the accuracy of the optimized, final model.

B. Digital Twin of the Waste Incineration Plant

A digital twin is needed to simulate the WIP since the real plant cannot be used for the training of the RL agent for safety reasons. This approach is prevalent in RL research on vital infrastructure, such as power plants [41], facilitating cheap and fast data collection.

In some areas, specialized digital twins are deployed when the relationships in the environments can be properly modeled, and information is fully available, e.g., virtual image synthesis and transformation for autonomy (VISTA) for autonomous driving [51], simulation of urban mobility (SUMO) for traffic simulation [52], vinyl acetate monomer (VAM) plant model for chemical plants [15], or Shadow Dexterous Hand for robotic manipulation [53], to name a few. Unfortunately, the combustion process of the WIP is nonlinear. Thus, it can only be approximated since many dynamics are too complex, and not all information can be collected [54], [55]. In such cases, neural networks have shown good performances as basis for digital twins [12], [21], [61], [62], [44], [45], [46], [56], [57], [58], [59], [60].

Our digital twin is designed in a way that it takes the current values of the variables (i.e., the “current state”) and an action (i.e., a change of the control variables) to simulate the following values of the variables (i.e., the “next state”) (see Fig. 5). This reflects well what is happening during real-world operations: the human operator observes the data (i.e., the current state) and acts accordingly (i.e., action). The action influences the combustion process, and new data can be observed (i.e., next state). Since data are collected every 30 s, we also think in 30-s intervals for our digital twin. Notably, the digital twin only predicts the performance and observation variables since the control variables can be computed directly (control variable \(t_0 + \text{action} = \text{control variable}_{t_1}\)).

For the training, the training set of \(\sim 25000\) data points is used and validated with \(\sim 3500\) data points using 5-fold cross-validation. Mean-squared error (MSE) is used as the loss function, and the training process is terminated as soon as the performance in terms of MSE of the validation set stalls (“early stopping”). To determine the best-performing model, a manual grid search tests several architectures of fully connected dense neural networks, the number of input variables, and some hyperparameters, e.g., learning rate or batch size.

We observe that complex architectures (in terms of the number of layers and neurons) outperform simple structures in terms of MSE. However, this comes at the cost of increasingly higher computation times and overfitting. Thus, a balanced network architecture with 3 hidden layers and 1500 neurons each is chosen. The final network architecture is described in Fig. 10.

Regarding the number of input variables, i.e., history needed to predict the future state, discussions with the human operators indicate that it takes up to 30 min for an operator’s action to translate into visible changes since the system dynamics are relatively slow due to large spatial scales. Thus, various input vectors are tested, from using no past data to using the last 60 data points (i.e., 30 min of operations). On top of that, averages of different periods (e.g., final 3 data points, last 10 data points) are added since it is known that momentum (as represented by the averages) is critical in the combustion process. Overall, \(>30\) scenarios are tested, and the final digital twin is built using the last 60 data points and six averages.

## Page 6

Finally, other hyperparameters such as batch size and learning rate are tuned to determine the best-working setup. The detailed settings of the digital twin can be found in Table VI.

An accurate digital twin is quintessential for the RL agent to ensure that the policies learned within the digital twin can be transferred to the real environment. Fig. 6 shows that the digital twin predicts the data well (as measured by the MSE) but also generalizes well (as seen by the difference in the two loss curves). This best-performing model shows an MSE of 1.7e-5 in the training and 7.6e-5 in the test set.

For a final check, the model is put to the test by comparing real to simulated data (similar to [44], [46]). A random data point from the test set is used as the starting point of a simulation. Then, only the actions of the human operator in the following hour are copied and input into the digital twin. Fig. 7 shows that the simulated data are very close to the original data, meaning that the digital twin does a good job processing the actions of the human operator.

C. Implementation of DQN

With the digital twin in place, the RL agent can be implemented. For this application, DQN [31] is chosen since the action space is small and discrete, the state space continuous, and it is known to offer better sample efficiency [26], [63]. Apart from fitting with the properties of the problem at hand, DQN is also chosen because it is more widely researched (compared to other RL algorithms), and it is used in other automation problems [44], [64].

The RL algorithm enables the agent (i.e., the artificial operator of the WIP) to make sequential decisions to control the power plant, optimizing steam output while keeping emissions low. To do so, the RL agent receives a state and outputs an action that maximizes the reward function.

The state space represents what the RL agent “sees”. Similar to previous work [30], [44], not only the current values of the 32 variables are fed into the RL agent, but also the last 3 points in time (so-called “stacking”). Other stacks sizes, e.g., 2 or 8, show worse performance. Thus, the RL agent works with a stack of 4 points in time (4×32), representing the last 1:30 min. The values are again normalized using min-max-scaling to [0, 1] to facilitate the training process.

The action space describes what the RL agent can “do”. As described previously, only three control levers are used. In real life, the action space for each control variable is continuous since each lever can be moved within a range of [0, 100], 0 being fully closed and 100 fully opened. Yet, to keep the action space size as small as possible, the action space is discretized and limited to \(\{-1, 0, 1\}\), similar to, e.g., Stephan et al. [13]. The three control variables are changed simultaneously, and thus, the action space has a size of \(3^3 = 27\). The remaining nine control variables are kept at their respective levels from the beginning of the episode.

The goal of the RL agent is to maximize steam output while keeping emission levels low. The target value for the steam output is set at \(S_T = 28\) t/h, and both less or more steam is bad since less steam means lower revenues, and more steam means there is a higher risk of exceeding the plant’s design limit. For that reason, it is also beneficial to reduce fluctuations because this allows for increasing the set point in a subsequent step. The oxygen level is used as a proxy for the emission levels since the oxygen level illustrates the combustion quality. The target value is \(O_T = 6\%\). For both elements, the reward is the negative quadratic distance to the respective target value, and thus, the range of rewards is \([-\infty, 0]\). On top of that, several constraints are introduced as “punishments” to ensure that the RL agent only performs “legal” actions (similar to [21]) since the control variables, i.e., air flaps (AF) and load factor (LF), are generally only defined within \(AF_1 = AF_2 = LF = [0, 100]\). Punishments are introduced to actively discourage bad behaviors, whereas rewards encourage good ones [26]. Thus, if the air flap \(AF_1\) is already at 100 and the RL agent suggests opening it further, this action (a) is not executed, and the RL agent is punished with \(P = -100\). The overall reward function \(r\) is given as (1) shown at the bottom of this page.

An episode consists of a 60-min time window of the WIP and actions executed every 30 s, totaling 120 actions (“steps”) per episode. The RL agent receives a reward after each action. Thus, the optimal cumulative reward over the 60 min would be 0 if an episode started on an optimal level and the RL agent kept this level during the whole episode, which is virtually impossible.

The training is conducted in Python using the Stable Baselines package [65]. An episode starts with an initial state, a random data point from the training set. The three previous data points are added, and this stack is fed to the RL agent to make a step. An action is selected based on an epsilon-greedy policy, i.e.,

\[
r = \begin{cases} 
-(S_T - S_{t0})^2 - (O_T - O_{t0})^2 & \text{if } 0 < (AF_1 + a_{AF1}), (AF_2 + a_{AF2}), (LF + a_{LF}) < 100 \\
-(S_T - S_{t0})^2 - (O_T - O_{t0})^2 - 1P & \text{if } 1 \text{ control lever is outside } [0, 100] \\
-(S_T - S_{t0})^2 - (O_T - O_{t0})^2 - 2P & \text{if } 2 \text{ control lever are outside } [0, 100] \\
-(S_T - S_{t0})^2 - (O_T - O_{t0})^2 - 3P & \text{if } 3 \text{ control lever are outside } [0, 100].
\end{cases}
\]

## Page 7

some actions are chosen based on the trained policy ("greedy"), and some are random. This action is paired with the current state (t₀) and its additional features and then fed into the digital twin, which simulates the next state (t₁). Then, the values of the control variables in t₁ are computed and added to create the full next state (t₁). The step rewards are calculated, and the tuple (current state, action, next state, reward) is stored in the replay buffer (see Fig. 8). The next state serves as the current state for the next step. After 120 steps, the episode ends, and the total episode reward is computed. The next episode starts with another random starting point, and this process is repeated for as many episodes as required to train the RL agent.

Similar to the training of the neural network, the network structure and various hyperparameters of the DQN algorithm are tuned. For the DQN network, a dense neural network with 3 hidden layers, 1500 neurons each, is chosen, confirming Cheng et al.'s [44] observation that deeper networks show better performance. The best-performing set of hyperparameters (in terms of rewards) can be found in Table VII.

IV. RESULTS AND DISCUSSION

The performance of the RL agent can be determined based on the reward function. With the reward function described previously, the rewards for each step can be calculated and accumulated to determine the episode rewards (1 episode equals 120 steps in 30-s increments).

The RL agent is trained for various numbers of episodes (see Table II). In total, 334 episodes are chosen as the optimal training

## Page 8

TABLE II MEAN EPISODE RESULTS (FOR 100 EPISODES FROM THE TEST SET) AFTER TRAINING A SELECTED NUMBER OF EPISODES

| Training period (episodes) | Training period (steps) | Training time | Mean episode reward | Number of punish- ments |
|-----------------------------|------------------------|---------------|---------------------|----------------------|
| 167                         | ~20,000                 | 1:58h         | 3,017               | 177                  |
| 334                         | ~40,000                 | 3:54h         | 2,268               | 2                    |
| 500                         | 60,000                 | 5:48h         | 2,313               | 65                   |
| 667                         | ~80,000                 | 7:46h         | 2,175               | 67                   |
| 833                         | ~100,000                | 9:43h         | 2,666               | 226                  |

TABLE III MEAN EPISODE REWARDS (FOR 100 EPISODES FROM THE TEST SET)

| Mean episode reward (Human) | Mean episode reward (RL) | Difference |
|-----------------------------|---------------------------|-------------|
| Count                       | 100                       | 100        |
| Mean                       | -3,325                   | -2,268      |
| Standard Dev.               | 2,288                    | 1,484       |
| Min.                       | -9,398                   | -5,758      |
| Max.                       | -465                     | -307        |

period since, at this point, the episode rewards seem to have converged, the agent has learned not to go outside the set limits, and the risk of catastrophic forgetting [66] due to "too much training" is limited.

To judge the RL agent's performance, the RL agent's rewards are compared to the human operator (see Table III). On average, the RL agent outperforms the human operator by \(-32\%\). Table III also shows that perfect performance (i.e., rewards \(\approx 0\)) cannot be achieved since this would imply that first, an episode starts with steam and oxygen levels at their respective target levels, and second, this level can be maintained with no deviation for an extended period, which is unlikely due to the combustion processes. In fact, the best total reward for the RL agent and the human operator in the test set are \(-307\) and \(-465\), respectively.

To better understand the actual performance difference, it is helpful to look at the underlying values, i.e., the actual oxygen and steam levels. Using 100 random episodes from the test set, we see that the RL agent achieves a reduction of oxygen levels by \(3.6\%\) and an increase of steam levels by \(7.4\%\) (see Table IV). Overall, the mean steam output is relatively close to the target level (\(S_T = 28\)). The mean oxygen level, while improved, is still further away (relatively and absolutely) from its target (\(O_T = 6\)). There might be several reasons for this result: The oxygen target might be generally more ambitious, explaining why we rarely see performance close to the target level in the original data (see Fig. 4). Alternatively, the design of the reward structure might have led the RL agent to optimize the steam first, given the, on average, bigger (squared) distance of steam levels from their target. Nonetheless, even with this potential focus on optimizing steam output, performance in both metrics is better.

The performance of the RL agent can also be analyzed qualitatively by comparing the actions of the human operator to the suggestions of the RL agent in a given episode. This implies that the actions of the human operator are reasonable in that specific situation. This approach is very tedious and time-consuming, yet it helps spark a conversation with the engineers on-site who are used to looking at charts of various variables instead of the reward function.

In Fig. 9, air flap 4 is analyzed within a 2-h timeframe. In the first \(1.5 \text{ h}\), the RL agent suggests closing the air flap 4, whereas the human operator keeps it at a constant level. Unfortunately, we cannot tell from the RL agent's suggestion what absolute level it was expecting for the air flap 4, only that it should be lower. After \(1.5 \text{ h}\), we see that the human operator does close the air flap 4 significantly, and in turn, the RL agent changes the recommendation suggesting that it was closed too much. After around \(3:05 \text{ h}\), the oxygen level rises, and the steam output sinks. In turn, the RL agent suggests closing the air flap 4, which the human operator does several minutes later. Again, the RL agent perceives the level as too low, and it suggests opening the air flap 4, and the human operator follows only a few minutes later. Overall, this episode indicates that the RL agent suggests the correct movements. But, the comparison is challenging because the RL agent can only open or close the air flaps in increments of 1. Thus, it needs to plan well ahead to reach certain levels in time, whereas the human operator usually makes bigger changes but less frequently so.

A. Limitations

While certainly some challenges exist, these are very much in line with previous research in the field of RL applications in the real world [67], [68].

For instance, the digital twin of the WIP is fully data-driven, and thus, it cannot perfectly capture the real-life combustion process, leading to a simulation bias. A bottom-up approach, e.g., based on fluid dynamics, physics, and chemical reactions, might alleviate this issue. Yet this would defy the purpose of a generalizable, data-driven modeling approach [8]. Moreover, we see in other fields that even after putting tremendous effort into a simulation environment such as CARLA, "a simulation gap still exists" [51, p. 1147]. Nonetheless, the digital twin could be improved using more data (e.g., the composition and quality of the waste, which introduces a lot of uncertainty into the process) or different modeling approaches (e.g., "semiphysical simulation" [69] or "hybrid learning methods" [21], [70]).

Second, the performance benchmark might be unfair in two ways: First, a WIP is complex, and the reward function (as described previously) might not capture everything the human operator is trying to balance. Whereas the human operators certainly follow target levels for steam production and emission levels, it also remains unclear to what extent they try to achieve them given that, e.g., there are no performance-based incentives in place. Second, the performance comparison itself is not entirely fair since the rewards for the RL agent are derived from the digital twin (see Fig. 1, option D), whereas the rewards from the human operator come from the real machinery (see Fig. 1, option A). Even though the digital twin is shown to work quite well, for a better comparison, the RL agent would need to prove itself in a WIP (see Fig. 1, option C),

## Page 9

TABLE IV
MEAN OXYGEN AND STEAM LEVELS (FOR 100 EPISODES FROM THE TEST SET).

| Oxygen (Human) | Oxygen (RL) | Oxygen Difference | Steam (Human) | Steam (RL) | Steam Difference |
|------------------|-------------|-------------------|---------------|-----------|------------------|
| Count            | 100         | 100                | 100           | 100       | 100               |
| Mean             | 8.26        | 7.96               | -3.6%         | 25.35     | 27.24             |
| Standard Dev.    | 0.93        | 1.09               | 17.1%         | 2.67      | 2.65              |
| Min.             | 5.66        | 5.82               | 2.9%          | 20.24     | 22.08             |
| 25%              | 7.54        | 7.13               | -5.4%         | 23.57     | 25.23             |
| 50%              | 8.19        | 7.80               | -4.7%         | 25.34     | 27.10             |
| 75%              | 8.76        | 8.93               | 2.0%          | 26.96     | 29.47             |
| Max.             | 11.28       | 10.10              | -10.4%        | 33.91     | 33.36             |

Air flap 4
Air flap 5
Load factor
Action of RL agent
Steam output
O2 level
Temperature
CO level
Total air volume
Zone pressure

RL agent suggests reducing air flap 4; HO follows eventually
RL agent suggests reducing air flap 4; HO follows
RL agent suggests increasing air flap 4; HO follows but not enough for the RL agent to change the suggested action

Fig. 9. Comparison of the original behavior of the human operator and the suggested behavior by the RL agent for 1 episode and 1 control lever (air flap 4).

or the human operator in the digital twin (see Fig. 1, option B) to avoid the simulation bias. Unfortunately, this could not be done given the current technical limitations of the WIP.

And finally, this approach is computation-heavy due to the iterative approach of RL in general. Specialized IT knowledge and hardware would be needed to speed up the training process. However, this applies to the training phase only, and when fully trained and implemented, the RL agent decides in a matter of a fraction of a second.

V. CONCLUSION

Waste incineration plants are highly complex yet lack state-of-art control and optimization. Whereas expert systems exist, they tend to be very specialized, requiring accurate models of the process or expert knowledge [13]. Thus, only limited control systems are used in practice, leading to shortfalls in performance.

This article suggests significant upside potentials for WIPs due to the application of RL, benefitting the plant operator in financial terms and the environment in terms of reduced emission levels, which are two relevant factors for the continuing acceptance of WIPs [71]. This approach might be extended to tackle further operational challenges in the future. For instance, the temperature of the boiler might be controlled to reduce cleaning costs caused by slagging and fouling or costs for oil to boost temperatures or efficiency in terms of overall airflow increased. Since more of the operations can be automated this way, the engineers can focus on different tasks at the plant where they can provide greater value. We are convinced that the upside potential can be even expanded when new RL algorithms are tested, the action space of the RL agent is extended to give a greater degree

## Page 10

of freedom, and the reward function is finetuned to include other targets and balance the respective reward components.

Moreover, this article shows that a digital twin of a WIP can be built using only original plant data, which is readily available, and neural networks, where off-the-shelf models yield good results, as demonstrated in this article. This approach reduces the burden for future research on WIPs since the digital twin of the underlying environment usually is the main deterrent. In the future, this approach can be improved as suggested in the Limitations section or by including additional hardware to collect novel data, e.g., video footage [10] of the waste or the inside of the combustion chamber.

RL technology paired with digital twins can be applied beyond power plants. Ideal areas for applications are fields in which digital twins of the real environments (machinery and processes) are readily available, i.e., industries with high degrees of digitization. There, RL can be applied for complex, nonlinear control problems that are not well covered by today’s automation and control mechanisms.

### APPENDIX

See Table V, Fig. 10, and Table VI–VIII.

## Page 11

TABLE VIII VARIABLES IN THE DATA SET AND THEIR RANGES

| Variables                  | Mean | Min | Max | Unit |
|---------------------------|------|-----|-----|------|
| **Control Variables**     |      |     |     |      |
| Air flap 1                | 45.2 | 1.3 | 47.3| %    |
| Air flap 2                | 65.5 | 1.2 | 81.9| %    |
| Air flap 3                | 83.6 | 28.9| 100| %    |
| Air flap 4                | 40.4 | 1.1 | 100| %    |
| Air flap 5                | 20.5 | 0.9 | 100| %    |
| Secondary air flap (front)| 5,100| 4,431| 8,432| |
| Secondary air flap (back)| 3,144| 2,736| 5,328| |
| Swirl flap primary airflow 1| 38.1 | 14.9| 61.1| %    |
| Swirl flap primary airflow 2| 38.1 | 14.9| 61.1| %    |
| Load factor              | 58.4 | 0  | 94.0| %    |
| Load regulator           | 10.4 | 8.9 | 11.6| %    |
| O2 controller            | 49.7 | 49.7| 50.0| %    |
| **Performance Variables**|      |     |     |      |
| O2 level                 | 8.3  | 3.7 | 14.2| %    |
| Steam output             | 25.6 | 10.8| 39.6| t/h   |
| **Observation Variables**|      |     |     |      |
| Primary air volume       | 40,025| 26,788| 50,139| m³/h |
| Secondary air volume (front)| 5,114| 0  | 8,659| m³/h |
| Secondary air volume (back)| 3,151| 0  | 5,422| m³/h |
| Primary air pressure     | 3.3  | -0.4| 6.6 | mbar  |
| Secondary air pressure   | 79.3 | 2.3 | 99.2 | mbar  |
| Drum pressure           | 41.9 | 39.4| 45.0 | bar   |
| Dynamic pressure         | -0.6 | -1.7| 1.1 | mbar  |
| Air pressure roller 1    | -0.5 | -2.0| 1.1 | mbar  |
| Air pressure roller 2    | 1.1  | -1.4| 5.0 | mbar  |
| Air pressure roller 3    | 1.0  | -1.1| 5.0 | mbar  |
| Air pressure roller 4    | -0.7 | -2.5| 4.2 | mbar  |
| Air pressure roller 5    | -1.5 | -2.5| 2.6 | mbar  |
| Boiler temperature       | 981  | 826 | 1,091| °C    |
| O2 in boiler            | 10.0 | 0.2| 15.2| %    |
| CO in boiler             | 15.9 | 0  | 675 | mg/m³ |

REFERENCES

[1] S. Flamme, J. Hanewinkel, P. Quicker, and K. Weber, “Energieerzeugung aus Abfällen,” Umweltbundesamt, 2018. [Online]. Available: https://www.umweltbundesamt.de/publikationen/energieerzeugung-aus-abfaellen-stand-potenziale-in

[2] K. Weber, P. Quicker, J. Hanewinkel, and S. Flamme, “Status of waste-to-energy in Germany, part I – waste treatment facilities,” Waste Manage. Res., vol. 38, pp. 23–44, 2020.

[3] K. Appunn, Y. Haas, and J. Wettengel, “Germany’s energy consumption and power mix in charts,” Clean Energy Wire, 2021. Accessed: Sep. 27 2021. [Online]. Available: https://www.cleanenergywire.org/factsheets/germanys-energy-consumption-and-power-mix-charts

[4] H. Elhegazy and M. Kamal, “Implementing nuclear power plants (NPPs): State of the art, challenges, and opportunities,” Innov. Infrastructure Solutions, vol. 7, no. 1, pp. 1–14, Feb. 2022.

[5] NABU, “Müllverbrennung in deutschland.” Accessed: Sep. 27, 2021. [Online]. Available: https://www.nabu.de/umwelt-und-ressourcen/abfall-und-recycling/verbrennung/index.html

[6] X. Zhan et al., “DeepThermal: Combustion optimization for thermal power generating units using offline reinforcement learning,” in Proc. AAAI Conf. Artif. Intell., 2021, vol. 36, pp. 4680–4688.

[7] D. Adams, D. H. Oh, D. W. Kim, C. H. Lee, and M. Oh, “Deep reinforcement learning optimization framework for a power generation plant considering performance and environmental issues,” J. Cleaner Prod., vol. 291, 2021, Art. no. 125915.

[8] D. Flynn, “Thermal power plant simulation and control,” Institution of Engineering and Technology, 2003.

[9] L. J. Zhang, Z. Shan, and Z. H. Mao, “An optimal-control-based decision-making model and consulting methodology for service enterprises,” IEEE Trans. Eng. Manage., vol. 57, no. 4, pp. 607–619, Nov. 2010.

[10] T. Kaneko et al., “Learning deep dynamical models of a waste incineration plant from in-furnace images and process data,” in Proc. IEEE 15th Int. Conf. Automat. Sci. Eng., 2019, pp. 873–878.

[11] S. M. Takaghaj, C. J. B. MacNab, D. Westwick, and I. Boiko, “Neural-adaptive control of waste-to-energy steam generators,” IEEE Trans. Control Syst. Technol., vol. 22, no. 5, pp. 1920–1926, Sep. 2014.

[12] Z. Zhuang, Z. Sun, Y. Cheng, R. Yao, and W. Zhang, “Modeling and optimization of paper-making wastewater treatment based on reinforcement learning,” in Proc. 37th Chin. Control Conf., 2018, pp. 8342–8346.

[13] V. Stephan, K. Debes, H.-M. Gross, F. Wintrich, and H. Wintrich, “A new control scheme for combustion processes using reinforcement learning based on neural networks,” Int. J. Comput. Intell. Appl., vol. 1, no. 2, pp. 121–136, Jun. 2001.

[14] Y. Majanne, “Model predictive pressure control of steam networks,” Control Eng. Pract., vol. 13, no. 12, pp. 1499–1505, Dec. 2005.

[15] S. Kubosawa, T. Onishi, and Y. Tsuruoka, “Synthesizing chemical plant operation procedures using knowledge, dynamic simulation and deep reinforcement learning,” 2019. [Online]. Available: http://arxiv.org/abs/1903.02183

[16] M. G. Forbes, R. S. Patwardhan, H. Hamadah, and R. B. Gopaluni, “Model predictive control in industry: Challenges and opportunities,” IFAC-PapersOnLine, vol. 28, no. 8, pp. 531–538, 2015.

[17] D. Q. Mayne, “Model predictive control: Recent developments and future promise,” Automatica, vol. 50, no. 12, pp. 2967–2986, 2014.

[18] S. Di Cairano, “An industry perspective on MPC in large volumes applications: Potential benefits and open challenges,” IFAC Proc., vol. 45, no. 17, pp. 52–59, 2012.

[19] S. J. Qin and T. A. Badgwell, “A survey of industrial model predictive control technology,” Control Eng. Pract., vol. 11, pp. 733–764, 2003.

[20] R. Nian, J. Liu, and B. Huang, “A review on reinforcement learning: Introduction and applications in industrial process control,” Comput. Chem. Eng., vol. 139, 2020, Art. no. 106886.

[21] B. Schubnel, R. E. Carrillo, P.-J.

## Page 12

[22] F.-F. Steege, A. Hartmann, E. Schaffernicht, and H.-M. Gross, "Reinforcement learning based neural controllers for dynamic processes without exploration," in Proc. Int. Conf. Artif. Neural Netw., Berlin, Germany, 2010, pp. 222-227. [23] K. H. Roberts and D. M. Rousseau, "Research in nearly failure-free, high-reliability organizations: Having the bubble," IEEE Trans. Eng. Manage., vol. 36, no. 2, pp. 132-139, May 1989. [24] A. T. D. Perera and P. Kamalaruban, "Applications of reinforcement learning in energy systems," Renewable Sustain. Energy Rev., vol. 137, 2021, Art. no. 110618. [25] J. Schmidhuber, "Deep learning in neural networks: An overview," Neural Netw., vol. 61, pp. 85-117, 2015. [26] R. S. Sutton and A. G. Barto, Reinforcement Learning: An Introduction. Cambridge, MA, USA: A Bradford Book, 2018. [27] G. Tesauro, "TD-Gammon, a self-teaching Backgammon program, achieves master-level play," Neural Comput., vol. 6, no. 2, pp. 215-219, 1994. [28] Y. Li, "Deep reinforcement learning," 2018. [Online]. Available: http://arxiv.org/abs/1810.06339 [29] A. Gosavi, "Reinforcement learning: A tutorial survey and recent advances," INFORMS J. Comput., vol. 21, no. 2, pp. 178-192, 2009. [30] V. Mnih et al., "Playing Atari with deep reinforcement learning," 2013. [Online]. Available: http://arxiv.org/abs/1312.5602 [31] V. Mnih et al., "Human-level control through deep reinforcement learning," Nature, vol. 518, no. 7540, pp. 529-533, 2015. [32] D. Silver et al., "Mastering the game of go with deep neural networks and tree search," Nature, vol. 529, no. 7587, pp. 484-489, 2016. [33] S. Behnke and M. Bennewitz, "Learning to play soccer using imitative reinforcement," in Proc. ICRA Workshop Social Aspects Robot Program. Demonstration, Barcelona, Spain, 2005, pp. 1-3. [Online]. Available: http://www.ais.uni-bonn.de/nimbro/papers/ICRA05ws_behnke_bennewitz.pdf [34] I. Arel, C. Liu, T. Urbanik, and A. G. Kohls, "Reinforcement learning-based multi-agent system for network traffic signal control," IET Intell. Transp. Syst., vol. 4, no. 2, pp. 128-135, 2010. [35] A. C. Grissom, J. Boyd-Graber, H. He, J. Morgan, and H. Daumé, "Don't until the final verb wait: Reinforcement learning for simultaneous machine translation," in Proc. Conf. Empirical Methods Natural Lang. Process., 2014, pp. 1342-1352. [36] Z. Zhou, X. Li, and R. N. Zare, "Optimizing chemical reactions with deep reinforcement learning," ACS Cent. Sci., vol. 3, no. 12, pp. 1337-1344, 2017. [37] G. Zheng et al., "DRN: A deep reinforcement learning framework for news recommendation," in Proc. World Wide Web Conf., 2018, pp. 167-176. [38] J. Kober, J. A. Bagnell, and J. Peters, "Reinforcement learning in robotics: A survey," Int. J. Robot. Res., vol. 32, no. 11, pp. 1238-1274, 2013. [39] S. Gu, E. Holly, T. Lillicrap, and S. Levine, "Deep reinforcement learning for robotic manipulation with asynchronous off-policy updates," in Proc. IEEE Int. Conf. Robot. Automat., 2017, pp. 3389-3396. [40] Y. Duan et al., "One-shot imitation learning," in Proc. the 31st Int. Conf. Neural Inf. Process. Syst., 2017, pp. 1087-1098. [41] B. R. Kiran et al., "Deep reinforcement learning for autonomous driving: A survey," IEEE Trans. Intell. Transp. Syst., vol. 23, no. 6, pp. 4909-4926, Jun. 2022. [42] M. Glavic, "(Deep) reinforcement learning for electric power system control and related problems: A short review and perspectives," Annu. Rev. Control, vol. 48, pp. 22-35, 2019. [43] D. Hein et al., "A benchmark environment motivated by industrial control problems," in Proc. IEEE Symp. Ser. Comput. Intell., 2017, pp. 1-8. [44] Y. Cheng, Y. Huang, B. Pang, and W. Zhang, "ThermalNet: A deep reinforcement learning-based combustion optimization system for coal-fired boiler," Eng. Appl. Artif. Intell., vol. 74, pp. 303-311, 2018. [45] L. Zou, Y. Cheng, Z. Zhuang, Z. Sun, and W. Zhang, "An optimization control of thermal power combustion based on reinforcement learning," in Proc. 37th Chin. Control Conf., 2018, pp. 3553-3558. [46] J. Fu, H. Xiao, H. Wang, and J. Zhou, "Control strategy for denitrification efficiency of coal-fired power plant based on deep reinforcement learning," IEEE Access, vol. 8, pp. 65127-65136, 2020. [47] H. Sasaki, T. Hirabayashi, K. Kawabata, Y. Onuki, and T. Matsubara, "Bayesian policy optimization for waste crane with garbage inhomogeneity," IEEE Robot. Automat. Lett., vol. 5, no. 3, pp. 4533-4540, Jul. 2020.  

[48] V. Stephan, F. Wintrich, A. König, and K. Debes, "Application of action dependent heuristic dynamic programming to control an industrial waste incineration plant," Fortschrittberichte VDI, vol. 743, pp. 262-270, 2004. [49] Y. Li, Y. Wen, D. Tao, and K. Guan, "Transforming cooling optimization for green data center via deep reinforcement learning," IEEE Trans. Cybern., vol. 50, no. 5, pp. 2002-2013, May 2020. [50] D. Chakraborty, H. Elzarka, and R. Bhatnagar, "Generation of accurate weather files using a hybrid machine learning methodology for design and analysis of sustainable and resilient buildings," Sustain. Cities Soc., vol. 24, pp. 33-41, 2016. [51] A. Amini et al., "Learning robust control policies for End-to-End autonomous driving from data-driven simulation," IEEE Robot. Automat. Lett., vol. 5, no. 2, pp. 1143-1150, Apr. 2020. [52] P. A. Lopez et al., "Microscopic traffic simulation using SUMO," in Proc. 21st Int. Conf. Intell. Transp. Syst., 2018, pp. 2575-2582. [53] O. A. M. Andrychowicz et al., "Learning dexterous in-hand manipulation," Int. J. Robot. Res., vol. 39, no. 1, pp. 3-20, 2020. [54] L. Zhou, Y. Song, W. Ji, and H. Wei, "Machine learning for combustion," Energy AI, vol. 7, 2022, Art. no. 100128. [55] Z.-H. Zheng et al., "Progress in the application of machine learning in combustion studies," ES Energy Environ., vol. 9, no. 2, pp. 1-14, 2020. [56] S. Shin, Y. Lee, M. Kim, J. Park, S. Lee, and K. Min, "Deep neural network model with Bayesian hyperparameter optimization for prediction of NOx at transient conditions in a diesel engine," Eng. Appl. Artif. Intell., vol. 94, 2020, Art. no. 103761. [57] T. T. Chow, G. Q. Zhang, Z. Lin, and C. L. Song, "Global optimization of absorption chiller system by genetic algorithm and neural network," Energy Building, vol. 34, no. 1, pp. 103-109, 2002. [58] Y. Lv and X. Ren,

