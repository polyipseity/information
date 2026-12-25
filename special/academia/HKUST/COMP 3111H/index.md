---
aliases:
  - COMP 3111H
  - COMP 3111H index
  - COMP3111H
  - COMP3111H index
  - HKUST COMP 3111H
  - HKUST COMP 3111H index
  - HKUST COMP3111H
  - HKUST COMP3111H index
  - Honors Software Engineering
  - Honors Software Engineering index
tags:
  - flashcard/active/special/academia/HKUST/COMP_3111H
  - function/index
  - language/in/English
---

# index

- HKUST COMP 3111H
- name: Honors Software Engineering

The content is in teaching order.

- grading
    - scheme
        - pre-lecture quizzes: 5%
        - in-class practice, exercises, assignments: 5%
        - labs: 10%
        - project: 20%
        - midterm examination \(midterm quiz\): 20%
        - final examination: 40%

## children

- [UML](UML.md)
- [assignments](assignments/index.md)
- [`hkust-comp-3111h-labs.git.7z`](attachments/hkust-comp-3111h-labs.git.7z)
    - source: <https://github.com/polyipseity/hkust-comp-3111h-labs.git>
- [questions](questions.md)
- [software design patterns](software%20design%20patterns.md)
- [software project management](software%20project%20management.md)
- [software quality assurance](software%20quality%20assurance.md)

## week 1 pre-lecture

- topic: introduction; complexity of software development; handling complexity; software engineering
- [software engineering](../../../../general/software%20engineering.md) ::@:: It is a branch of both computer science and engineering focused on designing, developing, testing, and maintaining software applications. It involves applying engineering principles and computer programming expertise to develop software systems that meet user needs. <!--SR:!fsrs,2029-09-26T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-08-23T00:00:00.000Z!fsrs,2029-12-07T00:00:00.000Z,1187,1187.45608877,1,2,9,0,0,2026-09-07T00:00:00.000Z-->
- [source lines of code](../../../../general/source%20lines%20of%20code.md) \(SLOC\) ::@:: It is a software metric used to measure the size of a computer program by counting the number of lines in the text of the program's source code. <!--SR:!fsrs,2029-07-18T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-08-03T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-09-09T00:00:00.000Z-->
    - source lines of code / acronyms ::@:: - LLOC: logical lines of code; logical SLOC <br/> - LOC: lines of code; physical SLOC <br/> - MLOC: million lines of code <br/> - SLOC: source lines of code <!--SR:!fsrs,2029-05-28T00:00:00.000Z,1041,1041.37962848,1,2,9,0,0,2026-07-22T00:00:00.000Z!fsrs,2029-11-12T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-09-01T00:00:00.000Z-->
    - source lines of code / examples ::@:: \(less\) <br/> 1. Rome: Total War <br/> 2. Boeing 787 &lt; F-35 Fighter Jet <br/> 3. Windows 7 &lt; Windows 10 <br/> 4. Facebook <br/> 5. Mac OS X <br/> 6. luxury passenger car <br/> \(more\) <!--SR:!2027-08-02,507,310!2027-01-12,326,270-->
    - source lines of code / effort ::@:: Effort is not _linearly_ proportional to source lines of code!! <!--SR:!fsrs,2029-12-14T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-09-10T00:00:00.000Z!fsrs,2029-12-23T00:00:00.000Z,1199,1198.87680538,1,2,9,0,0,2026-09-11T00:00:00.000Z-->
- [software maintenance](../../../../general/software%20maintenance.md) ::@:: It is the modification of software after delivery. <p> It is often considered lower skilled and less rewarding than new development. As such, it is a common target for outsourcing or offshoring. <!--SR:!2028-04-19,706,330!fsrs,2029-12-18T00:00:00.000Z,1195,1195.07164214,1,2,9,0,0,2026-09-10T00:00:00.000Z-->
    - software maintenance / complexity ::@:: It can be complex. Indeed, given the large amount of existing software, it uses the most time of most developers. <!--SR:!fsrs,2029-09-19T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-08-20T00:00:00.000Z!fsrs,2029-09-16T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-08-17T00:00:00.000Z-->
- [programming complexity](../../../../general/programming%20complexity.md) ::@:: It is a term that includes software properties that affect internal interactions. <!--SR:!fsrs,2029-10-04T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-08-23T00:00:00.000Z!fsrs,2029-07-28T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-08-05T00:00:00.000Z-->
    - programming complexity / sources ::@:: application domain, communication, management, tools <!--SR:!fsrs,2028-04-10T00:00:00.000Z,575,574.78368135,5.00637887,2,9,0,0,2026-09-13T00:00:00.000Z!fsrs,2029-11-13T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-09-02T00:00:00.000Z-->
        - programming complexity / sources / application domain ::@:: A problem is often _complex_ and outside the domain of most developers \(i.e. not _domain experts_\). <!--SR:!fsrs,2030-02-17T00:00:00.000Z,1241,1240.62340626,1,2,9,0,0,2026-09-25T00:00:00.000Z!fsrs,2030-03-09T00:00:00.000Z,1256,1255.75476993,1,2,9,0,0,2026-09-30T00:00:00.000Z-->
        - programming complexity / sources / communication ::@:: Clients and developers have different _background_, _vocabulary_, etc. which is made worse by _ambiguity_ of human languages. <!--SR:!fsrs,2029-09-23T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-08-20T00:00:00.000Z!fsrs,2029-11-17T00:00:00.000Z,1172,1172.20432607,1,2,9,0,0,2026-09-02T00:00:00.000Z-->
        - programming complexity / sources / management ::@:: _Dividing_ a project and _reassembling_ it is difficult. _Coordination_ between different _parts_ and _people_ is also difficult. <!--SR:!fsrs,2030-03-18T00:00:00.000Z,1263,1263.3108468,1,2,9,0,0,2026-10-02T00:00:00.000Z!2028-03-12,687,330-->
        - programming complexity / sources / tools ::@:: Creating useful _tools_ for software development is also complex. Indeed, creating the tools themselves also require software engineering. <!--SR:!2028-03-03,681,330!fsrs,2029-10-03T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-08-22T00:00:00.000Z-->
    - programming complexity / problems ::@:: development, quality <!--SR:!fsrs,2029-09-11T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-08-16T00:00:00.000Z!fsrs,2029-11-25T00:00:00.000Z,1176,1176.0199518,1,2,9,0,0,2026-09-06T00:00:00.000Z-->
        - programming complexity / problems / quality ::@:: - abandonment: London Stock Exchange; after 5 years of development <br/> - inflexible <br/> - unreliable: Ariane 5 \(rocket\) <br/> - unsafe: London Ambulance Service; fell twice in 1992 <br/> - _etc._ <!--SR:!2027-08-30,517,310!fsrs,2028-08-23T03:28:48.120Z,809,808.60960363,1,2,9,0,0,2026-06-06T03:28:48.120Z-->
            - programming complexity / problems / quality / examples ::@:: A small software update to Amazon, a large and complex website, caused \$2.8 million in lost revenue. <!--SR:!2028-06-01,751,330!fsrs,2030-02-27T00:00:00.000Z,1248,1248.19227538,1,2,9,0,0,2026-09-28T00:00:00.000Z-->
- [Ariane 5](../../../../general/Ariane%205.md) ::@:: It is a retired European heavy-lift space launch vehicle operated by Arianespace for the European Space Agency \(ESA\). <!--SR:!fsrs,2028-09-07T05:07:14.655Z,824,824.07707827,1,2,9,0,0,2026-06-06T05:07:14.655Z!fsrs,2029-12-13T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-09-09T00:00:00.000Z-->
    - Ariane 5 / notable launches
        - Ariane 5 / notable launches / first test flight ::@:: Ariane 5's first test flight \(Ariane 5 Flight 501\) on 4 June 1996 failed, with the rocket self-destructing 37 seconds after launch because of a malfunction in the control software. <!--SR:!2028-06-25,771,330!fsrs,2029-06-23T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-07-28T00:00:00.000Z-->
            - Ariane 5 / notable launches / first test flight / cause ::@:: A data conversion from 64-bit floating-point value to 16-bit signed integer value to be stored in a variable representing horizontal bias caused a processor trap \(operand error\) because the floating-point value was too large to be represented by a 16-bit signed integer. <!--SR:!fsrs,2029-07-02T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-07-30T00:00:00.000Z!fsrs,2028-08-21T05:20:15.731Z,807,807.21828879,1,2,8,0,0,2026-06-06T05:20:15.731Z-->
- programming complexity
    - programming complexity / problems
        - programming complexity / problems / development ::@:: does not meet user requirements, difficult to measure progress, over budget, over time, etc. <!--SR:!fsrs,2029-09-29T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-08-22T00:00:00.000Z!fsrs,2028-08-26T03:57:44.954Z,812,811.65143182,1,2,8,0,0,2026-06-06T03:57:44.954Z-->
            - programming complexity / problems / development / statistics ::@:: \(2012\) For _large_ software projects in _decreasing_ proportion: <p> 1. deliver less value <br/> 2. over budget <br/> 3. company threatening <br/> 4. over time <br/> 5. etc. <!--SR:!2027-04-07,341,250!fsrs,2028-08-26T05:07:16.392Z,812,812.10364938,1,2,9,0,0,2026-06-06T05:07:16.392Z-->
    - programming complexity / mitigations ::@:: There are many desirable _characteristics_ considered part of quality. It is impossible and unnecessary to achieve all of them. <p> Instead, we should under the client's _goals_ and _prioritize_ certain characteristics. This reduces complexity somewhat. <!--SR:!2028-06-13,762,330!2028-02-27,676,330-->
        - programming complexity / mitigations / characteristics ::@:: correct, efficient, evolvable, interoperable, maintainable, portable, productive, reliable, repairable, reusable, robust, timely, usable, verifiable, visible, etc. <!--SR:!2028-05-06,726,330!fsrs,2028-08-27T04:41:44.802Z,813,813.11799576,1,2,9,0,0,2026-06-06T04:41:44.802Z-->
- [modular programming](../../../../general/modular%20programming.md) ::@:: It is a programming paradigm that emphasizes organizing the functions of a codebase into independent modules — each providing an aspect of a computer program in its entirety without providing other aspects. <!--SR:!fsrs,2029-09-18T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-08-19T00:00:00.000Z!fsrs,2029-05-09T00:00:00.000Z,1026,1025.83973773,1,2,9,0,0,2026-07-18T00:00:00.000Z-->
    - modular programming / motivation ::@:: Humans cannot understand things that are too _complex_. Often, we break down a complex systems into _modules_, parts of a system that makes sense to _consider separately_ and interact with other modules. This is known as _divide and conquer_. <!--SR:!fsrs,2028-09-24T00:00:00.000Z,750,750.31695556,2.49272837,2,9,0,0,2026-09-05T00:00:00.000Z!2028-03-11,686,330-->
    - modular programming / module ::@:: It is a part of a system that can be _considered separately_. To model _interactions_ with other modules, they are limited to _interfaces_, which _abstracts_ and _encapsulates_ a module via _information hiding_. <!--SR:!fsrs,2029-11-18T00:00:00.000Z,1172,1172.20432607,1,2,9,0,0,2026-09-03T00:00:00.000Z!fsrs,2029-08-12T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-08-09T00:00:00.000Z-->
        - modular programming / module / abstraction ::@:: The internals of a module are hidden away. Interaction is defined via its interface only. The usage of the module by other modules can be understood by looking at its interface only \(ideally\). This reduces complexity of _understanding_ the system. <!--SR:!fsrs,2029-09-07T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-08-15T00:00:00.000Z!fsrs,2029-10-08T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-08-23T00:00:00.000Z-->
        - modular programming / module / encapsulation ::@:: When we want to modify a module, we only need to modify the module without changing other modules \(ideally\). The internals of a module can be changed without affecting other modules \(ideally\). This reduces _maintenance_ burden. <!--SR:!fsrs,2029-08-22T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-08-11T00:00:00.000Z!fsrs,2029-09-24T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-08-21T00:00:00.000Z-->
    - modular programming / advantages ::@:: bug reduction, _incremental_ development, maintainability, productive teams, reusability <p> This makes software development _more predictable_, leading to better cost and time estimation. <!--SR:!fsrs,2029-12-28T00:00:00.000Z,1203,1202.68030072,1,2,9,0,0,2026-09-12T00:00:00.000Z!fsrs,2028-12-15T00:00:00.000Z,886,886.12402424,1,2,9,0,0,2026-07-13T00:00:00.000Z-->
- [engineer](../../../../general/engineer.md) ::@:: It is a practitioner of engineering. <p> They apply ingenuity, mathematics, and scientific knowledge to develop _solutions_ \(e.g. materials, structures, _systems_\) for specific _problems_. They need consider _limitations_ from cost, practicality, regulation, and safety. <!--SR:!fsrs,2028-09-02T05:03:47.804Z,819,819.07204284,1,2,9,0,0,2026-06-06T05:03:47.804Z!fsrs,2029-10-28T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-08-28T00:00:00.000Z-->
    - engineer / vs. scientist ::@:: The former builds things for _quality_ \(e.g. avoiding engineering failures\) while the latter builds things for discovering _new_ things \(e.g. scientific breakthroughs\). <!--SR:!fsrs,2028-11-06T00:00:00.000Z,857,856.67667985,1,2,9,0,0,2026-07-03T00:00:00.000Z!fsrs,2029-09-17T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-08-18T00:00:00.000Z-->
- software engineering
    - software engineering / vs. computer scientist ::@:: The former studies practices and principles for building _quality_ systems while the latter studies _algorithms_ and _foundations_ of computing. <p> The former considers the _context_ to use the appropriate technologies \(e.g. frameworks\) according to their _characteristics_, while the latter focuses on _basic_ technologies, i.e. algorithms and foundations of computing. <!--SR:!fsrs,2029-08-08T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-08-08T00:00:00.000Z!fsrs,2028-08-29T03:15:02.302Z,815,814.57903154,1,2,9,0,0,2026-06-06T03:15:02.302Z-->
    - software engineering / jobs ::@:: Coding or programming is only "programming-in-the-small", which includes implementation, validating user inputs, etc. <p> Software engineering is "programming-in-the-large", which includes communication, execution, etc. <!--SR:!fsrs,2029-09-28T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-08-21T00:00:00.000Z!fsrs,2029-08-19T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-08-12T00:00:00.000Z-->
        - software engineering / jobs / communication ::@:: communication, documentation, teamwork, translating user requirements, etc. <!--SR:!fsrs,2029-09-02T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-08-14T00:00:00.000Z!fsrs,2029-11-03T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-08-30T00:00:00.000Z-->
        - software engineering / jobs / execution ::@:: choose design alternatives, modeling \(at different abstraction levels\), use and apply, etc. <!--SR:!fsrs,2029-06-28T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-07-29T00:00:00.000Z!fsrs,2028-11-14T00:00:00.000Z,785,785.28000147,2.49272837,2,9,0,0,2026-09-21T00:00:00.000Z-->
    - software engineering / characteristics ::@:: disciplined \(engineering principles\), multi-person, multi-version, problem solving \(solves real user problems\), quality \(e.g. economic, efficient, reliable, etc.\) <!--SR:!fsrs,2029-10-01T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-08-24T00:00:00.000Z!2028-02-18,667,330-->
    - software engineering / activities ::@:: knowledge acquisition, modeling, problem solving, rationale management, etc. <!--SR:!fsrs,2028-11-03T00:00:00.000Z,778,777.80280131,2.49272837,2,9,0,0,2026-09-17T00:00:00.000Z!fsrs,2029-12-12T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-09-08T00:00:00.000Z-->
        - software engineering / activities / modeling ::@:: Model user requirement. Model the system to be built. <!--SR:!fsrs,2029-12-03T00:00:00.000Z,1184,1183.64577796,1,2,9,0,0,2026-09-06T00:00:00.000Z!2028-03-06,681,330-->
        - software engineering / activities / problem solving ::@:: _Systematically_ \(but not _algorithmically_ as there are changes\) find an appropriate solution according to the user requirement. Note that user requirements can _change_ or be clarified over time. <!--SR:!fsrs,2028-11-18T00:00:00.000Z,788,787.77065617,2.49272837,2,9,0,0,2026-09-22T00:00:00.000Z!fsrs,2029-08-03T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-08-07T00:00:00.000Z-->
        - software engineering / activities / knowledge acquisition ::@:: Knowledge about the problem needs to be learnt on the go. It may also need to be _unlearnt_ due to changing requirements or misunderstandings. You may even need to _start over_. <!--SR:!fsrs,2029-07-23T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-08-04T00:00:00.000Z!fsrs,2028-07-24T04:56:05.451Z,779,778.81278188,1,2,8,0,0,2026-06-06T04:56:05.451Z-->
        - software engineering / activities / rationale management ::@:: As acquired knowledge, solutions \(new technologies\), user requirements _change_, we need to _revisit_ decisions and their rationale. <!--SR:!fsrs,2029-12-13T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-09-09T00:00:00.000Z!fsrs,2029-10-29T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-08-29T00:00:00.000Z-->
- quiz: [quiz 1](questions/quiz%201.md)

## week 1 lecture 1

- datetime: 2025-09-03T12:30:00+08:00/2025-09-03T14:20:00+08:00, PT1H50M
- topic: logistics; introduction
- COMP 3111H
    - COMP 3111H / logistics
    - COMP 3111H / textbook ::@:: _Object-Oriented Software Engineering: Using UML, Patterns, and Java, 3/E_, B. Bruegge and A.H. Dutoit, Pearson Education, Inc., 2010. <!--SR:!fsrs,2029-06-18T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-07-27T00:00:00.000Z!fsrs,2029-05-19T00:00:00.000Z,1034,1033.61384781,1,2,9,0,0,2026-07-20T00:00:00.000Z-->
    - COMP 3111H / tools ::@:: Git, GitHub, Java, <https://app.diagrams.net/>; lab notes, web resources <!--SR:!fsrs,2029-11-28T00:00:00.000Z,1180,1179.83367202,1,2,9,0,0,2026-09-05T00:00:00.000Z!fsrs,2029-08-17T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-08-10T00:00:00.000Z-->
    - COMP 3111H / grading
    - COMP 3111H / objectives ::@:: _disciplined_ approach to software development, theoretical and practical aspects of software engineering <!--SR:!fsrs,2029-05-14T00:00:00.000Z,1030,1029.72783972,1,2,9,0,0,2026-07-19T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-09-09T00:00:00.000Z-->
    - COMP 3111H / course intended learning outcomes \(CILO\)
    - COMP 3111H / motivation ::@:: communication, design, leadership, modeling, project management, etc. <!--SR:!fsrs,2030-03-04T00:00:00.000Z,1252,1251.97430334,1,2,9,0,0,2026-09-29T00:00:00.000Z!fsrs,2030-03-23T00:00:00.000Z,1267,1267.08647061,1,2,9,0,0,2026-10-03T00:00:00.000Z-->
    - COMP 3111H / syllabus ::@:: introduction → modeling language → development approaches → development activities → project management <!--SR:!fsrs,2028-11-06T00:00:00.000Z,780,780.29610418,2.49272837,2,9,0,0,2026-09-18T00:00:00.000Z!fsrs,2030-04-02T00:00:00.000Z,1275,1274.63302429,1,2,9,0,0,2026-10-05T00:00:00.000Z-->
    - COMP 3111H / rules
    - COMP 3111H / project ::@:: specification \(from system requirements\) → implementation and testing <!--SR:!2028-12-09,938,458!fsrs,2028-12-01T03:50:14.945Z,909,908.59437321,1,2,8,0,0,2026-06-06T03:50:14.945Z-->
- [§ week 1 pre-lecture](#week%201%20pre-lecture)
- [questions § week 1 lecture 1](questions/index.md#week%201%20lecture%201)

## week 1 lab 1

- datetime: 2025-09-04T18:00:00+08:00/2025-09-04T19:50:00+08:00, PT1H50M
- status: unscheduled

---

> Dear COMP3111 Students,
>
> Welcome aboard! The Canvas page for COMP3111 is now available here: <br/>
> 👉 \[redacted\]
>
> Just a quick reminder: there will be __no lab in Week 1__. I look forward to seeing you all in the lecture tomorrow.
>
> To stay connected and receive quick updates, please also join our course Telegram group: <br/>
> 👉 \[redacted\]
>
> Cheers, <br/>
> \[redacted\]

## week 1 extra lab

- topic: LLM assistant in IntelliJ IDEA
- status: optional
- COMP 3111H
    - COMP 3111H / lab extra ::@:: LLM assistant in IntelliJ IDEA <!--SR:!2028-03-15,727,422!2028-02-21,708,422-->
        - COMP 3111H / lab extra / objectives ::@:: Students are expected to become comfortable using the "Continue" plugin in IntelliJ IDEA alongside the Groq LLM service. <!--SR:!2028-03-26,736,422!2028-05-01,767,422-->
        - COMP 3111H / lab extra / tools ::@:: The development stack is a modern Java SE environment \(JDK 21\) running on IntelliJ IDEA 2024, with access to the free Llama-based models hosted at Groq \(<https://groq.com/>\) and the Continue API for code generation and understanding. <!--SR:!2028-03-26,737,422!2028-04-18,756,422-->
        - COMP 3111H / lab extra / exercises ::@:: setup Groq & Continue; generate login screen in JavaFX; understand generated code, generate test <!--SR:!2028-03-24,735,422!2027-08-10,539,402-->
        - COMP 3111H / lab extra / Groq API keys ::@:: Create a Groq account, explore available models in the Playground, then generate an API key from "API Keys". This key is one-time visible; store it securely. <p> As of 2025, Groq is unavailable in Hong Kong. <!--SR:!2028-04-20,757,422!2028-04-25,761,422-->
        - COMP 3111H / lab extra / models ::@:: examples: Llama3.1 70b Chat, etc. <!--SR:!2028-04-07,746,422!2028-04-17,755,422-->
        - COMP 3111H / lab extra / prompts ::@:: You can prompt it to edit code, explain code, generate docs, generate tests, and etc. Take care to use it with some _human oversight_! <!--SR:!2028-04-10,748,422!2028-02-19,708,422-->
            - COMP 3111H / lab extra / prompts / edit ::@:: examples: <p> - Change the GUI to a login screen that requires the user to input 'Username' and 'Password', and there should only be one button 'Login'. <br/> - Change login to successful only when the username is equal to the password, and fail in another case. <!--SR:!2028-03-31,742,422!2028-04-05,745,422-->
            - COMP 3111H / lab extra / prompts / explain ::@:: examples: <p> Carefully read and understand the code, clearly describe the functionality of both classes and explain the method of each class. <!--SR:!2028-03-11,725,422!2028-02-12,701,422-->
            - COMP 3111H / lab extra / prompts / docs ::@:: Add Javadoc descriptions to the classes and methods. Also add comments to the implementation details for high-level explanation. <!--SR:!2028-03-29,740,422!2028-03-05,719,422-->

## week 2 pre-lecture

- topic: modeling; unified modeling language; class diagram; association; aggregation; association class; generalization; UML summary
- [Unified Modeling Language](../../../../general/Unified%20Modeling%20Language.md) \(UML\) ::@:: It is a general-purpose, object-oriented, visual modeling language that provides a way to visualize the architecture and design of a system; like a blueprint. <p> It makes us think about the world in a certain way. <!--SR:!2027-04-29,456,391!2027-04-22,451,391-->
    - Unified Model Language / characteristics ::@:: current best practices, independent of software development methodology, industry standard \(especially for object-oriented systems, but can be used for non-OO systems as well\), visual modeling language <!--SR:!fsrs,2030-11-15T00:00:00.000Z,1465,1464.71464173,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2029-01-09T02:14:14.138Z,940,939.75875539,1,2,9,0,0,2026-06-14T02:14:14.138Z-->
    - Unified Model Language / idea ::@:: A \(software\) system can modeled as a _collection_ of _collaborating_ objects. <!--SR:!2027-06-04,486,391!2027-04-08,437,383-->
    - Unified Model Language / building blocks ::@:: diagrams, relations, things, etc. <!--SR:!2027-07-10,518,398!fsrs,2030-10-10T00:00:00.000Z,1430,1429.91943077,1,2,9,0,0,2026-11-10T00:00:00.000Z-->
    - Unified Model Language / mechanisms ::@:: adornments, division, extension, specification, etc. <!--SR:!fsrs,2031-02-09T00:00:00.000Z,1530,1529.50161092,1,2,9,0,0,2026-12-02T00:00:00.000Z!2027-07-18,525,398-->
    - Unified Model Language / architectures ::@:: They are perspectives to build a requirement model and solution model: deployment view, implementation view, logical view, process view, use-case view, etc. <!--SR:!2027-04-30,457,391!2027-04-25,454,391-->
    - Unified Model Language / motivation ::@:: Models can describe the _essential_ details of reality only. This facilitates better communication \(e.g. ensure the system idea is the same\) among different stakeholders, e.g. clients, developers, etc. This also allows focusing on the _big picture_ without excess details \(e.g. programming-in-the-large, etc.\). <p> By reducing _complexity_, user requirements are better _understood_, architectures/designs are _cleaner_, and implementations are more _maintainable_. <!--SR:!2027-06-14,496,398!fsrs,2028-10-30T03:58:51.190Z,877,876.6364112,1,2,8,0,0,2026-06-06T03:58:51.190Z-->
    - Unified Model Language / object orientation ::@:: Many application domains can be modeled easily using _objects_. The _semantic gap_ is smaller. This is also how most people view reality. <!--SR:!2027-06-08,490,391!2027-07-06,515,398-->
    - Unified Model Language / abstraction levels ::@:: - requirements: A _requirement model_ is constructed. Objects and their relations in the _application domain_ are identified. Their _implementation_ details are omitted. <br/> - analysis, design: A _solution model_ is constructed. On top of the _requirement model_, _interface_ implementation details are considered, but no _internal_ implementation details. <br/> - implementation: A _solution model_ is _implemented_. Even _internal_ implementation details are considered. <!--SR:!2027-01-24,374,378!fsrs,2031-07-04T00:00:00.000Z,1653,1652.9296658,1,2,9,0,0,2026-12-24T00:00:00.000Z-->
- [UML](UML.md)
    - [§ classes](UML.md#classes)
    - [§ attributes](UML.md#attributes)
    - [§ operations](UML.md#operations)
    - [§ why classes](UML.md#why%20classes)
    - [§ associations](UML.md#associations)
    - [§ association degree](UML.md#association%20degree)
    - [§ association multiplicity](UML.md#association%20multiplicity)
    - [§ association roles](UML.md#association%20roles)
    - [§ association with additional semantics](UML.md#association%20with%20additional%20semantics)
    - [§ association aggregations](UML.md#association%20aggregations)
    - [§ association compositions](UML.md#association%20compositions)
- quiz: [quiz 2](questions/quiz%202.md)
- UML
    - [§ association classes](UML.md#association%20classes)
    - [§ association generalizations](UML.md#association%20generalizations)
    - [§ generalization and inheritance](UML.md#generalization%20and%20inheritance)
    - [§ abstract entities](UML.md#abstract-entities)
    - [§ generalization properties](UML.md#generalization%20properties)
    - [§ constraints](UML.md#constraints)
    - [§ dependencies](UML.md#dependencies)
    - [§ realizations](UML.md#realizations)
- Unified Model Language
    - Unified Model Language / static modeling ::@:: It is for modeling data. <!--SR:!2027-05-10,461,383!fsrs,2030-07-20T00:00:00.000Z,1392,1392.13648795,1,2,9,0,0,2026-09-27T00:00:00.000Z-->
    - Unified Model Language / dynamic modeling ::@:: It is for modeling programs \(program behavior\). <!--SR:!2027-05-02,461,391!2027-05-30,481,391-->
- quiz: [quiz 3](questions/quiz%203.md)
- [questions § week 2 pre-lecture](questions/index.md#week%202%20pre-lecture)

## week 2 lecture 1

- datetime: 2025-09-10T12:30:00+08:00/2025-09-10T14:20:00+08:00, PT1H50M
- topic: modeling; unified modeling language; class diagram; association; aggregation; association class; generalization; UML summary
- [UML](UML.md)
    - [§ common mistakes](UML.md#common%20mistakes)
    - [§ common mistakes: bad name](UML.md#common%20mistakes%20bad%20name)
    - [§ common mistakes: "has" relation](UML.md#common%20mistakes%20"has"%20relation)
    - [§ common mistakes: ER model](UML.md#common%20mistakes%20ER%20model)
    - [§ common mistakes: unary association roles](UML.md#common%20mistakes%20unary%20association%20roles)
    - [§ common mistakes: implementation details](UML.md#common%20mistakes%20implementation%20details)
    - [§ common mistakes: association class](UML.md#common%20mistakes%20association%20class)
    - [§ common mistakes: uniqueness of names](UML.md#common%20mistakes%20uniqueness%20of%20names)
    - [§ common mistakes: XOR associations](UML.md#common%20mistakes%20XOR%20associations)
    - [§ common mistakes: operations as associations](UML.md#common%20mistakes%20operations%20as%20associations)
    - [§ common mistakes: redundant associations](UML.md#common%20mistakes%20redundant%20associations)
    - [§ common mistakes: real world knowledge](UML.md#common%20mistakes%20real%20world%20knowledge)
    - [§ common mistakes: misusing modeling elements](UML.md#common%20mistakes%20misusing%20modeling%20elements)
- [§ week 2 pre-lecture](#week%202%20pre-lecture)
- [questions § week 2 lecture 1](questions/index.md#week%202%20lecture%201)

## week 2 lab 1

- datetime: 2025-09-11T18:00:00+08:00/2025-09-11T19:50:00+08:00, PT1H50M
- topic: IntelliJ IDEA; Git; GitHub
- COMP 3111H
    - COMP 3111H / labs ::@:: The lab series has an assessment weight of 10%. It is split into two distinct phases: a _tool-based_ phase \(Git, Java basics, JavaFX, project briefing & UML\) and an _implementation_ phase \(GitHub, debugger, unit testing, conflict resolution\). Both phases assist in working on the group project. <!--SR:!2027-08-03,533,402!2027-09-30,553,402-->
    - COMP 3111H / grading
    - COMP 3111H / lab 1 ::@:: IntelliJ IDEA; Git; GitHub <!--SR:!2028-03-19,731,422!2028-03-11,724,422-->
        - COMP 3111H / lab 1 / Git ::@:: It is the most widely used tool for _version control_. <!--SR:!2028-04-12,751,422!2026-12-28,336,402-->
        - COMP 3111H / lab 1 / GitHub ::@:: It is the largest _web-based_ source code hosting service \(software _forge_\) integrated with version control. <!--SR:!2028-02-04,694,422!2028-04-08,748,422-->
        - COMP 3111H / lab 1 / exercises ::@:: create Java project in IntelliJ IDEA; setup Git; setup repository on GitHub <!--SR:!2027-02-09,388,402!2028-02-20,709,422-->
        - COMP 3111H / lab 1 / Git setup ::@:: Students create a local Git repository from an IntelliJ Maven project, then commit changes to the repository. <!--SR:!2028-04-06,745,422!2028-03-01,716,422-->
        - COMP 3111H / lab 1 / GitHub tokens ::@:: Personal Access Tokens \(PATs\) are generated in the GitHub settings under _Developer settings → Personal access tokens_ to authenticate command-line operations. The token should have a custom expiry of more than six months, include the `repo` scope, and be stored securely. <!--SR:!2028-04-24,761,422!2027-08-11,540,402-->
        - COMP 3111H / lab 1 / readme ::@:: Within the Maven project created in IntelliJ, a `readme.md` file is added. The README must contain comments or remarks describing the project's purpose, then embed a screenshot of IntelliJ IDEA, showing project folder with `.idea` and `src/main/java/Lab1` expanded, Git log, and file editor opening any of the two Java files. <!--SR:!2028-02-03,693,422!2028-04-22,759,422-->
        - COMP 3111H / lab 1 / commits ::@:: You can use IntelliJ IDEA to add files and commit them. This adds an entry to the Git log. The commits are stored locally, and still needs to be pushed to a GitHub repository to be public. <!--SR:!2028-04-27,764,422!2028-03-25,737,422-->
        - COMP 3111H / lab 1 / GitHub repository ::@:: The local repository is pushed to a remote GitHub account. Both Java source files and the README are pushed to GitHub; the repository should be publicly accessible so that its URL can be shared on Canvas. <!--SR:!2028-02-06,696,422!2028-04-01,741,422-->
        - COMP 3111H / lab 1 / requirements ::@:: `readme.md`, 2 Java files, 3 or more commits, screenshot <!--SR:!2028-04-29,765,422!2028-04-02,742,422-->
    - COMP 3111H / communication ::@:: Students may email the instructor or TAs, ask questions during lecture or lab sessions, attend TA office hours, or post on a dedicated Telegram group to seek peer support. <!--SR:!2028-02-16,705,422!2028-04-04,744,422-->
- assignment: [lab 1](assignments/lab%201/index.md)

## week 3 pre-lecture

- topic: software development; project risks; project planning; software development process; agile; unified process
- [software](../../../../general/software.md) ::@:: It consists of computer programs that instruct the execution of a computer. It also includes design documents and specifications. <!--SR:!2027-04-13,442,383!2027-06-03,485,391-->
    - software / nature ::@:: does not wear out, easy to create and modify, easy to mass produce, intangible, labor-intensive <!--SR:!2027-05-08,459,383!2027-05-06,463,391-->
        - software / nature / intangible ::@:: hard to appreciate its development effort, assess its quality, visualize <!--SR:!fsrs,2030-12-14T00:00:00.000Z,1490,1490.20347213,1,2,9,0,0,2026-11-15T00:00:00.000Z!fsrs,2030-10-09T00:00:00.000Z,1435,1434.89511388,1,2,9,0,0,2026-11-04T00:00:00.000Z-->
        - software / nature / easy to mass produce ::@:: It is easy to copy and distribute software. The main cost is development, not manufacture. <!--SR:!2027-05-01,458,391!2027-06-02,484,391-->
        - software / nature / labor-intensive ::@:: Design and programming is hard to automate. <!--SR:!2027-06-22,504,398!2027-07-14,522,398-->
        - software / nature / easy to create and modify ::@:: While easy to create and modify, it is also easy to create and modify software _badly_, creating _defects_ or decreasing _maintainability_. <!--SR:!2027-06-11,493,398!2027-07-13,521,398-->
        - software / nature / does not wear out ::@:: Unlike physically assets, software do not wear out. However, the codebase do "wear out" in the sense of usually getting worse when modified, creating _defects_ or decreasing _maintainability_. <!--SR:!2027-06-19,501,398!fsrs,2031-02-22T00:00:00.000Z,1545,1545.21227012,1,2,9,0,0,2026-11-30T00:00:00.000Z-->
    - software / types ::@:: social aspects, timeliness, uses <!--SR:!2027-07-07,516,398!2027-04-14,443,383-->
        - software / types / uses ::@:: custom, embedded, generic <p> They can be characterized by copies in use, development effort, and source of user requirements. <!--SR:!2027-05-16,473,398!2027-04-08,437,383-->
            - software / types / uses / generic ::@:: - copies in use: medium \(relative to embedded\) <br/> - development effort: medium \(relative to custom\) <br/> - source of user requirements: market research <!--SR:!2027-06-16,498,398!2027-06-16,498,398-->
            - software / types / uses / custom ::@:: - copies in use: low <br/> - development effort: high \(due to having to capture requirements from the client\) <br/> - source of user requirements: client needs <!--SR:!fsrs,2030-11-18T00:00:00.000Z,1469,1468.96726526,1,2,9,0,0,2026-11-10T00:00:00.000Z!2027-04-11,440,383-->
            - software / types / uses / embedded ::@:: - copies in use: high \(there are _many_ embedded devices...\) <br/> - development effort: low \(due to knowing all requirements already and less functionalities\) <br/> - source of user requirements: client needs, hardware needs <!--SR:!fsrs,2031-04-10T00:00:00.000Z,1583,1583.12734361,1,2,9,0,0,2026-12-09T00:00:00.000Z!2027-06-13,495,398-->
        - software / types / timeliness ::@:: data processing, real-time processing <!--SR:!2027-06-12,494,398!2027-07-10,518,398-->
            - software / types / timeliness / data processing ::@:: organize and store _business data_, which may not be _real time_ <!--SR:!2027-06-19,501,398!2027-07-05,514,398-->
            - software / types / timeliness / real-time processing ::@::  control devices or processes in _real time_ <!--SR:!2027-04-06,435,383!fsrs,2030-08-02T00:00:00.000Z,1376,1375.55822919,1,2,9,0,0,2026-10-26T00:00:00.000Z-->
        - software / types / social aspects ::@:: technical, social-technical <!--SR:!2027-05-13,464,383!fsrs,2029-01-28T00:00:00.000Z,860,860.48655363,1,2,9,0,0,2026-09-21T00:00:00.000Z-->
            - software types / social aspects / technical ::@:: does not include _knowledge_ of _work procedures and processes_ <p> This is the main focus of software engineering. <!--SR:!2027-06-15,497,398!2027-06-17,498,398-->
            - software types / social aspects / social-technical ::@:: includes _knowledge_ of _work procedures and processes_ <p> This is less _emphasized_ by software engineering. <!--SR:!2027-06-18,500,398!fsrs,2030-12-09T00:00:00.000Z,1486,1485.95975269,1,2,9,0,0,2026-11-14T00:00:00.000Z-->
- [software development](../../../../general/software%20development.md) ::@:: It is the process of designing and implementing a software solution to satisfy a user. The process is more encompassing than programming, writing code, in that it includes conceiving the goal, evaluating feasibility, analyzing requirements, design, testing and release. <!--SR:!2027-04-07,436,383!2027-05-01,458,391-->
    - software development / types ::@:: green field projects, evolutionary projects \(most common\), component or framework projects <!--SR:!2027-07-15,523,398!2027-06-10,492,398-->
        - software development / types / green field projects ::@:: Develop a _new_ software from scratch. <!--SR:!2027-07-12,520,398!fsrs,2029-01-28T00:00:00.000Z,860,860.48655363,1,2,9,0,0,2026-09-21T00:00:00.000Z-->
        - software development / types / evolutionary projects ::@:: _Maintain_ an existing software, to _adapt_ for new environment, _correct_ detects, _enhance_ features, or _re-engineering_ \(_perfect_\) for maintainability. <!--SR:!2027-07-11,519,398!2027-06-11,493,398-->
        - software development / types / component or framework projects ::@:: _Reuse_ an existing component or framework to create a new software. The existing component or framework is designed for reuse in new software but needs to be _adapted_ for _specific requirements_. <!--SR:!fsrs,2029-05-09T00:00:00.000Z,1039,1038.86502706,1,2,9,0,0,2026-07-05T00:00:00.000Z!2027-05-03,460,391-->
- [systems development life cycle](../../../../general/systems%20development%20life%20cycle.md) \(SDLC\) ::@:: It describes the typical phases and progression between phases during the development of a computer-based system; from inception to retirement. At base, there is just one life cycle even though there are different ways to describe it; using differing numbers of and names for the phases. <p> It is still often used for large complex systems. <!--SR:!2027-06-26,506,398!2027-04-21,450,391-->
    - systems development life cycle / name ::@:: \(__this course__: use "software development life cycle"\) <!--SR:!fsrs,2029-05-23T00:00:00.000Z,1042,1042.06505436,1,2,9,0,0,2026-07-16T00:00:00.000Z!2027-04-10,439,383-->
    - systems development life cycle / lifecycle ::@:: A software from its _inception_ to _retirement_ consist of many groups of 4 phases \(see below\). <!--SR:!fsrs,2030-07-15T00:00:00.000Z,1388,1387.85006419,1,2,9,0,0,2026-09-26T00:00:00.000Z!2027-06-05,487,391-->
    - systems development life cycle / phases ::@:: definition \(what\) → design \(how\) → development \(build\) → operation \(use\) <p> After each phase is a _major milestone_. <!--SR:!2027-07-12,520,398!fsrs,2029-05-26T00:00:00.000Z,1052,1051.74022222,1,2,9,0,0,2026-07-09T00:00:00.000Z-->
    - systems development life cycle / motivation ::@:: It _structures_ software development. The phases allows for _control_ and _management_, e.g. deliverables, _milestones_. <!--SR:!2027-06-01,483,391!2027-06-24,504,398-->
    - systems development life cycle / milestone ::@:: It is a management _decision point_, where the management can make major decisions. <!--SR:!fsrs,2030-03-23T00:00:00.000Z,1291,1291.30299288,1,2,9,0,0,2026-09-09T00:00:00.000Z!fsrs,2030-10-28T00:00:00.000Z,1452,1451.94584468,1,2,9,0,0,2026-11-06T00:00:00.000Z-->
- [project management](../../../../general/project%20management.md) ::@:: It is the process of supervising the work of a team to achieve all project goals within the given constraints. <!--SR:!2027-04-06,435,383!2027-04-30,459,391-->
    - project management / 4Ps ::@:: A _project_ \(center\) involves _people_ \(input\) using _processes_ \(input\) to produce _products_ \(output\) according to requirements from the application domain \(input\). <!--SR:!fsrs,2031-02-20T00:00:00.000Z,1545,1545.21227012,1,2,9,0,0,2026-11-28T00:00:00.000Z!2027-01-19,367,378-->
        - project management / 4Ps / process ::@:: set of activities: tools \(support\), workflows, etc. <!--SR:!2027-06-01,483,391!2027-06-06,488,391-->
        - project management / 4Ps / people ::@:: stakeholders: clients, developers, end users, etc. <!--SR:!2027-04-23,452,391!2027-06-23,504,398-->
        - project management / 4Ps / product ::@:: set of artifacts: code, manuals, models, etc. <!--SR:!fsrs,2030-10-04T00:00:00.000Z,1431,1430.62774345,1,2,9,0,0,2026-11-03T00:00:00.000Z!2027-04-21,450,391-->
        - project management / 4Ps / project ::@:: It requires _planning_, _management_, and _control_. It involves a _project plan_. <!--SR:!fsrs,2028-12-22T00:00:00.000Z,829,828.84556274,1.25646587,2,9,0,0,2026-09-15T00:00:00.000Z!2027-04-12,441,383-->
            - project management / 4Ps / project / plan ::@:: activities & tasks, monitoring & reporting, organization, resources, risks, schedule, scope \(i.e. constraints and objectives; e.g. budget, time, etc.\) <!--SR:!fsrs,2030-11-20T00:00:00.000Z,1469,1468.96726526,1,2,9,0,0,2026-11-12T00:00:00.000Z!2028-07-02,778,363-->
- [software development process](../../../../general/software%20development%20process.md) ::@:: It prescribes a process for developing software. It typically divides an overall effort into smaller steps or sub-processes that are intended to ensure high-quality results. The process may describe specific deliverables — artifacts to be created and completed. <p> \(__this course__: It is a process _template_ that is _adaptable_ for different application domains. It aids in _dividing_ work.\) <!--SR:!2027-05-19,476,398!2027-01-27,375,378-->
- project management
    - project management / scope ::@:: The _first_ task when planning a project: understand scope, i.e. constraints and objectives. <p> 1. define problem \(e.g. design goals\) <br/> 2. analyze requirements \(e.g. estimate system size\) <br/> 3. make top-level diagrams \(i.e. estimate the system; e.g. class diagrams, use case diagrams\) <br/> 4. estimate effort and time \(i.e. prepare the rest of the project plan\) <!--SR:!fsrs,2031-02-27T00:00:00.000Z,1549,1549.43172643,1,2,9,0,0,2026-12-01T00:00:00.000Z!2028-05-13,731,371-->
    - project management / steps ::@:: scope → risks → schedule \(e.g. deliverables\) → implement <!--SR:!fsrs,2031-04-21T00:00:00.000Z,1592,1591.53468932,1,2,9,0,0,2026-12-11T00:00:00.000Z!2027-01-28,376,378-->
- [project risk management](../../../../general/project%20risk%20management.md) ::@:: Within project management, it refers to activities for minimizing project risks, and thereby ensuring that a project is completed within time and budget, as well as fulfilling its goals. <!--SR:!2027-04-11,440,383!fsrs,2031-01-17T00:00:00.000Z,1516,1515.62842919,1,2,9,0,0,2026-11-23T00:00:00.000Z-->
    - project risk management / risk ::@:: Anything that can go wrong in a project, which endangers project success. <!--SR:!fsrs,2030-12-21T00:00:00.000Z,1494,1494.44535948,1,2,9,0,0,2026-11-18T00:00:00.000Z!2027-06-20,502,398-->
        - project risk management / risk / types ::@:: estimation, organization, people, requirements, technology, tools, etc. <!--SR:!2027-05-14,471,398!2027-05-11,462,383-->
    - project risk management / mitigations ::@:: avoid before it happens, confine in case it happens, mitigate after it happens, monitor to know when it happens <!--SR:!2027-05-15,472,398!2027-07-17,524,398-->
    - project risk management / risk
        - project risk management / risk / characteristics ::@:: accuracy of estimates of characteristics \(e.g. rationale, etc.\), consequences \(e.g. nature, scope, timing, etc.\), likelihood \(e.g. boolean, probabilities, subjective, etc.\) <p> Use these to _prioritize_ tasks by _perceived impact_ on the project. <!--SR:!2027-01-17,367,378!2027-05-05,462,391-->
    - project risk management / mitigations
        - project risk management / mitigations / characteristics ::@:: benefit, cost <p> We should perform cost—benefit analysis, e.g. letting the risk happen if its impact is very small, etc. <!--SR:!fsrs,2029-01-17T00:00:00.000Z,852,852.20346373,1,2,9,0,0,2026-09-18T00:00:00.000Z!2026-12-29,346,378-->
- [Pareto principle](../../../../general/Pareto%20principle.md) ::@:: It states that, for many outcomes, roughly 80% of consequences come from 20% of causes \(the "vital few"\). <!--SR:!2027-07-04,513,398!2027-07-11,519,398-->
- project risk management
    - project risk management / Pareto principle ::@:: 80% of risk _impact_ is roughly accounted by 20% of identified risks \(in numbers\). <!--SR:!2027-01-23,371,378!2027-07-24,530,398-->
- project management
    - project management / organization ::@:: number of people, roles and responsibilities, teams, etc. <!--SR:!2027-05-05,456,383!2027-04-04,433,383-->
        - project management / organization / good practices ::@:: experience, modularity, person in charge \(PIC\), etc. <!--SR:!2027-09-18,561,421!2028-06-25,795,441-->
            - project management / organization / good practices / experience ::@:: We should assign people with _experience relevant_ to their tasks. <!--SR:!2028-08-18,840,441!2028-07-03,803,441-->
            - project management / organization / good practices / modularity ::@:: Teams should be modular \(not too few or many people\) and have clear responsibilities, e.g. a team corresponds to one or more identified parts of the system \(divide and conquer\). This helps with having the _right level of communication_. <!--SR:!2028-07-05,805,441!2028-06-30,800,441-->
            - project management / organization / good practices / person in charge \(PIC\) ::@:: Identify a person in charge \(PIC\) for each part and the system as a whole, so you can talk to them when the relevant parts go wrong. <!--SR:!2027-01-19,369,378!2027-01-19,367,378-->
    - project management / activities & tasks ::@:: A _task_ is a _well-defined_ work assignment for a role. An _activity_ is a group of _related_ tasks. <!--SR:!2027-06-05,487,398!2027-06-21,502,398-->
        - project management / activities & tasks / principles ::@:: - agile-driven: details are _incrementally_ planned as the project progresses <br/> - plan-driven: details are planned at project _start_ <p> Which one to use highly depends on the project. Often, a combination is the best. <!--SR:!2027-07-06,515,398!2027-05-12,463,383-->
    - project management / schedule ::@:: deliverables \(outputs\), milestones \(_important_ management decision points\), resources assignment, time estimates, ordering \(dependency\) <!--SR:!2027-06-04,486,391!2027-01-21,369,378-->
        - project management / schedule / levels ::@:: \(high level, rigid\) <br/> - master: client, management <br/> - macro: day-to-day management; e.g. Gantt chart, burndown chart <br/> - micro: team management <br/> \(low level, flexible\) <!--SR:!fsrs,2028-10-25T03:53:40.064Z,872,871.56531267,1,2,8,0,0,2026-06-06T03:53:40.064Z!fsrs,2029-08-13T00:00:00.000Z,1113,1113.48961531,1,2,9,0,0,2026-07-27T00:00:00.000Z-->
        - project management / schedule / tools ::@:: charts \(Gantt charts, burndown charts, etc.\), graphs \(dependency graphs, etc.\) <!--SR:!2027-07-23,529,398!2027-06-16,498,398-->
    - project management / estimates ::@:: Quantify something before it occurs. It carries inherent _risk_. Ideally, you should have someone with _experience_ on similar projects to estimate them. <p> For a project, things to estimate include cost, duration, effort, productivity, size, etc. <!--SR:!2027-01-18,368,378!2027-07-11,519,398-->
        - project management / estimates / skills ::@:: _courage_, experience, historical data, model <!--SR:!2027-06-18,499,398!2027-04-05,434,383-->
        - project management / estimates / tips ::@:: better project scoping, divide and conquer the thing to be estimated, expertise of estimators, more historical data, etc. <!--SR:!fsrs,2030-08-30T00:00:00.000Z,1397,1396.50289084,1,2,9,0,0,2026-11-02T00:00:00.000Z!2027-07-16,523,398-->
    - project management / process ::@:: A _sequence_ of _activities_ \(i.e. _workflows_\) to _transform_ user requirements into products. <!--SR:!2027-06-09,491,398!2027-06-13,495,398-->
        - project management / process / elements ::@:: guiding principles, major activities, subprocesses, etc. <!--SR:!2027-07-24,530,398!2027-06-14,496,398-->
        - project management / process / details ::@:: A process uses _resources_ to transform _inputs_ to _outputs_ \(including _intermediates_\) under some _constraints_ \(or _controls_\). There are _entry_ and _exit_ criteria for each activity. <p> A process may have _subprocesses_. <!--SR:!2027-05-01,460,391!2027-06-18,500,398-->
        - project management / process / importance ::@:: communication is better, consistency, division of labor, eases project management, eases training, expertise are reused \(by reusing processes that have proven to be successful\), productivity is higher, products are better, structure, etc. <!--SR:!fsrs,2031-02-25T00:00:00.000Z,1549,1549.43172643,1,2,9,0,0,2026-11-29T00:00:00.000Z!2027-01-12,362,378-->
- quiz: [quiz 4](questions/quiz%204.md)
- software development process
    - software development process / common steps ::@:: gather _requirements_ → _analyze_ and _design_ → _implement_ → _test_ <!--SR:!fsrs,2030-07-20T00:00:00.000Z,1392,1392.13648795,1,2,9,0,0,2026-09-27T00:00:00.000Z!2026-12-31,350,378-->
    - software development process / differences ::@:: The major differences are: carrying out the steps, combining the steps, and emphasizing the steps. These lead to different strengths and weaknesses. <!--SR:!2027-06-11,493,398!2027-07-16,523,398-->
    - software development process / types ::@:: monolithic, iterative and incremental \(these two are _slightly different_ things\) <!--SR:!2027-01-05,353,378!2027-05-07,458,383-->
    - software development process / monolithic ::@:: 1+ items: waterfall, etc. <!--SR:!2027-01-18,366,378!2027-06-21,503,398-->
        - software development process / monolithic / characteristics ::@:: All functionalities are planned and the entire system is implemented at once. <!--SR:!2027-06-17,499,398!2027-07-22,529,398-->
    - software development process / iterative and incremental ::@:: 6+ items: agile, code and fix, phased release, prototyping, spiral, unified process \(UP\) <!--SR:!2027-06-14,496,398!2027-06-27,507,398-->
        - software development process / iterative and incremental / properties ::@:: - incremental: Separate functions are implemented one-by-one. <br/> - iterative: A function is implemented and refined over time. <br/> - both: Possible with various degrees. <!--SR:!fsrs,2030-09-14T00:00:00.000Z,1409,1409.04758913,1,2,9,0,0,2026-11-05T00:00:00.000Z!2026-12-28,345,371-->
- [waterfall model](../../../../general/waterfall%20model.md) ::@:: It is the process of performing the typical software development life cycle \(SDLC\) phases in sequential order. Each phase is completed before the next is started, and the result of each phase drives subsequent phases. <!--SR:!2027-04-16,445,383!2027-07-04,513,398-->
    - waterfall model / steps ::@:: gather requirements \(requirements specification document\) → analysis & design \(design specification document\) → implement \(modules\) → test \(tested modules\) → maintain  <p> After each step except for the final step, comprehensive docs are created. Going back is _costly_, so you will want to check the docs for any errors before entering the next step. <!--SR:!2027-01-16,364,378!fsrs,2031-02-11T00:00:00.000Z,1530,1529.50161092,1,2,9,0,0,2026-12-04T00:00:00.000Z-->
    - waterfall model / the waterfall ::@:: By placing the next step below the previous step, it looks like we are following a "waterfall" along the steps. <!--SR:!2027-08-11,546,406!2027-07-07,517,406-->
    - waterfall model / additional steps ::@:: other deliverables \(e.g. code, docs, training materials, etc.\), review \(for correctness and standards\) <!--SR:!2027-07-14,522,398!fsrs,2029-05-14T00:00:00.000Z,1043,1043.15928148,1,2,9,0,0,2026-07-06T00:00:00.000Z-->
    - waterfall model / use cases ::@:: Requirements are well-defined, well-understood, and very unlikely to change. <p> This is because going back is _costly_. <!--SR:!2027-07-20,527,398!2027-06-11,493,398-->
    - waterfall model / comparison ::@:: Compared to alternative SDLC methodologies such as Agile, it is among the least iterative and flexible, as progress flows largely in one direction \(like a waterfall\) through the phases of conception, requirements analysis, design, construction, testing, deployment, and maintenance. <!--SR:!fsrs,2030-07-15T00:00:00.000Z,1388,1387.85006419,1,2,9,0,0,2026-09-26T00:00:00.000Z!fsrs,2030-07-15T00:00:00.000Z,1388,1387.85006419,1,2,9,0,0,2026-09-26T00:00:00.000Z-->
    - waterfall model / advantages ::@:: discipline \(formality, rigor\), docs are approved and standardized, easy and predictable development, suitable as well for non-software engineering processes \(e.g. hardware development\) <!--SR:!2027-06-10,492,398!2027-01-26,374,378-->
    - waterfall model / disadvantages ::@:: assumes sequentiality and linearity, different languages in different phases, rigid as it freezes results of each phase, user feedback cannot be incorporated on the fly <!--SR:!2027-06-15,497,398!2027-04-14,443,383-->
- software development process
    - software development process / code and fix ::@:: Gather _requirements_ \(and usually store in the developer's mind only\). Based on the requirements, _implement_. _Test_ if it meets all requirements. If yes, you are done! If not, go back to implement to fix the errors. <!--SR:!2027-08-08,543,406!2027-08-15,551,406-->
        - software development process / code and fix / characteristics ::@:: changing requirements \(due to undocumented requirements\), many changes, messy code structure, unsuitable for large systems <!--SR:!2027-02-06,387,386!2027-08-07,542,406-->
        - software development process / code and fix / disadvantages ::@:: fail to meet expectations, over budget, over schedule, uncontrollable, unpredictable <!--SR:!2027-08-16,551,406!2027-08-16,551,406-->
- [software prototyping](../../../../general/software%20prototyping.md) ::@:: It is the activity of creating prototypes of software applications, i.e., incomplete versions of the software program being developed. <!--SR:!2027-08-07,542,406!2027-02-08,387,386-->
    - software prototyping / steps ::@:: gather and refine requirements → design → prototype \(not the entire system\) → evaluate → EITHER refine prototype \(→ design\) OR engineer product \(which may or may not be the final product\) <!--SR:!2028-04-28,718,366!fsrs,2030-12-25T00:00:00.000Z,1499,1498.68542159,1,2,9,0,0,2026-11-17T00:00:00.000Z-->
    - software prototyping / comparison ::@:: Similar to code and fix, but there is slightly more discipline and incorporates user feedback. <!--SR:!2027-08-10,545,406!2027-08-09,544,406-->
    - software prototyping / characteristics ::@:: exploratory \(e.g. functionalities, user interfaces, etc.\), good for unknown or vague requirements <!--SR:!fsrs,2030-12-14T00:00:00.000Z,1490,1490.20347213,1,2,9,0,0,2026-11-15T00:00:00.000Z!2027-06-01,487,406-->
    - software prototyping / advantages ::@:: explore multiple different solutions, explore user requirements, incorporates user feedback <!--SR:!2027-08-15,550,406!2027-08-14,549,406-->
    - software prototyping / disadvantages ::@:: incomplete process \(engineering the final product may need a separate process\), invisible to management \(e.g. the number of prototypes needed\), missing or sparse docs <!--SR:!2027-02-02,381,386!2027-08-06,541,406-->
- [spiral model](../../../../general/spiral%20model.md) ::@:: It is a risk-driven software development process model. Based on the unique risk patterns of a given project, the spiral model guides a team to adopt elements of one or more process models, such as incremental, waterfall, or evolutionary prototyping. <!--SR:!2027-08-09,544,406!fsrs,2029-07-23T00:00:00.000Z,1104,1104.41901108,1,2,9,0,0,2026-07-15T00:00:00.000Z-->
    - spiral model / steps ::@:: plan → risk analysis → \(EITHER go OR no go\) → engineer → evaluate → \(repeat until we have a complete system\) <!--SR:!2027-02-07,388,386!2027-01-24,372,386-->
    - spiral model / the spiral ::@:: The 4 quadrants of a 2D plane are respectively the 4 steps \(clockwise from the _x_-axis between quadrant II and III\), and the process is represented by arrowheads spiraling outwards. <!--SR:!2027-08-12,547,406!2027-08-10,545,406-->
    - spiral model / advantages ::@:: incorporates risk evaluation, incorporates user feedback to better meet expectations \(from evaluate and plan\), iterative and incremental <!--SR:!fsrs,2029-07-23T00:00:00.000Z,1104,1104.41901108,1,2,9,0,0,2026-07-15T00:00:00.000Z!2027-08-13,549,406-->
    - spiral model / disadvantages ::@:: expertise on risk evaluation required, for internal development rather than contract development as you know all the requirements, phases are not elaborated \(a separate process may be used\) <!--SR:!2027-01-20,368,386!2027-01-30,380,386-->
- [software release life cycle](../../../../general/software%20release%20life%20cycle)
    - software release life cycle / name ::@:: \(__this course__: use _phased release_\) <!--SR:!2027-07-23,530,398!2027-06-12,494,398-->
    - software release life cycle / motivation ::@:: Since change is inevitable \(by user requirements\), so produce releases over time and make changes accordingly. <!--SR:!2027-07-16,523,398!2027-04-07,436,383-->
    - software release life cycle / flow ::@:: Developers release multiple _development releases_ over time. _Concurrently_, users make _use/production releases_ out of each development release. <!--SR:!fsrs,2029-09-16T00:00:00.000Z,1008,1008.05848463,1,2,9,0,0,2026-12-13T00:00:00.000Z!2027-06-08,490,398-->
    - software release life cycle / incremental and iterative ::@:: Releases can be incremental or iterative or both. Often both are used in practice. <p> - incremental: Separate functions of a system are implemented one-by-one \(partial system\). If used alone, each function is fully implemented at once \(full functionality\). <br/> - iterative: Functions are implemented and refined over time \(partial functionality\). If used alone, all functions begin implementation at once \(full system\). <!--SR:!fsrs,2030-11-18T00:00:00.000Z,1463,1463.22241879,1,2,9,0,0,2026-11-16T00:00:00.000Z!2027-05-17,468,383-->
    - software release life cycle / advantages ::@:: apply appropriate expertise, early training, early user feedback, frequent releases, promote modularity, reduce risk <!--SR:!fsrs,2029-05-04T00:00:00.000Z,1035,1034.56802707,1,2,9,0,0,2026-07-04T00:00:00.000Z!2027-04-10,439,383-->
    - software release life cycle / disadvantages ::@:: common facilities for all functions are hard to identify, each function \(part\) needs to be small <!--SR:!2027-05-20,477,398!2027-07-10,519,398-->
- [agile software development](../../../../general/agile%20software%20development.md) ::@:: It is an umbrella term for approaches to developing software that reflect the values and principles agreed upon by _The Agile Alliance_, a group of 17 software practitioners, in 2001. <!--SR:!2027-04-09,438,383!2027-03-04,389,378-->
    - agile software development / principles ::@:: - emphasized: client involvement, individuals and interactions, responsive to change, working software <br/> - deemphasized \(but not completely ignored\): comprehensive docs, contract negotiation, plan following, processes and tools <!--SR:!2027-01-14,364,378!2027-01-06,354,378-->
    - agile software development / methods ::@:: continuous integration \(CI\), extreme programming \(XP\), scrum, etc. <!--SR:!2027-01-13,363,378!2027-05-14,465,383-->
    - agile software development / practices ::@:: - pair programming: implement a feature with another person checking to reduce mistakes <br/> - planning poker: estimate implementation time <br/> - test-driven development \(TDD\): think of tests before implementing <br/> - etc. <!--SR:!2027-01-22,370,378!2027-05-21,478,398-->
- [extreme programming](../../../../general/extreme%20programming.md) \(XP\) ::@:: It is a software development methodology intended to improve software quality and responsiveness to changing customer requirements. As a type of agile software development, it advocates frequent releases in short development cycles, intended to improve productivity and introduce checkpoints at which new customer requirements can be adopted. <!--SR:!2027-05-08,467,398!2027-05-14,469,383-->
    - extreme programming / steps ::@:: gather and analyze requirements → implement → \(repeat _quickly_\) <!--SR:!2027-05-04,461,391!2027-06-15,497,398-->
    - extreme programming / gather and analyze requirements ::@:: The developer determines features needed and estimate cost and time. Then the client selects features for each _iteration_. <!--SR:!2027-07-16,524,398!2027-06-12,494,398-->
    - extreme programming / implement ::@:: Each _iteration_ has many tasks. The developer implement features using _pair programming_ and design test cases using _TDD_. <!--SR:!fsrs,2029-06-29T00:00:00.000Z,950,949.74796934,1,2,9,0,0,2026-11-22T00:00:00.000Z!2027-04-12,441,383-->
- [continuous integration](../../../../general/continuous%20integration.md) \(CI\) ::@:: It is the practice of integrating source code changes frequently and ensuring that the integrated codebase is in a workable state. <!--SR:!2027-07-19,526,398!2027-07-22,529,398-->
    - continuous integration / mechanism ::@:: Typically, developers merge changes to an integration branch, and an automated system \(__this course__: CI server\) builds and tests the software system. Often, the automated process runs on each commit or runs on a schedule such as once a day. <p> \(__this course__: Work is submitted daily and/or as soon as possible to the main repository. Whenever that happens, CI servers run build and test scripts, and notify if there are failures.\) <!--SR:!2027-01-18,366,378!2027-06-07,489,391-->
    - continuous integration / advantages ::@:: automate build and test, catch build-breaking bugs early, check progress, integrate and test early, reduce integration conflicts <!--SR:!2027-05-18,469,383!2027-04-20,449,391-->
- [scrum](../../../../general/scrum.md) ::@:: It is an agile team collaboration framework commonly used in software development and other industries. <!--SR:!2027-04-02,431,383!2027-06-09,491,398-->
    - scrum / overview ::@:: It specifies what to do to develop a software product. But the detailed specifics \(how to do\) are decided by teams. <p> Requirements are items in a _product backlog_. The _product owner_ \(the client\) sets _priorities_. Then, the software is developed in _sprints_. Teams _self-organize_ to determine the best way to deliver the product. <!--SR:!fsrs,2030-10-25T00:00:00.000Z,1442,1442.42116521,1,2,9,0,0,2026-11-13T00:00:00.000Z!2027-01-23,373,378-->
    - scrum / sprint ::@:: Scrum prescribes for teams to break work into goals to be completed within time-boxed iterations, called _sprints_. Each sprint is no longer than one month and commonly lasts two weeks. <p> The scrum team assesses progress in time-boxed, stand-up meetings of up to 15 minutes, called _daily scrums_. <p> At the end of the sprint, the team holds two further meetings: one sprint review to demonstrate the work for stakeholders and solicit feedback, and one internal sprint retrospective. <!--SR:!fsrs,2031-04-29T00:00:00.000Z,1600,1599.93573586,1,2,9,0,0,2026-12-11T00:00:00.000Z!2027-04-09,438,383-->
        - scrum / sprint / activities ::@:: In a sprint, the software is designed, implemented, and tested. The requirements are not allowed to change. <!--SR:!2027-06-07,489,398!2027-06-14,496,398-->
    - scrum / release ::@:: A release should have 4 to 12 sprints. The shorter the release cycle, the shorter the duration of each sprint. <p> It may be associated with a _release backlog_. <!--SR:!2027-06-04,491,406!2027-06-03,490,406-->
    - scrum / framework ::@:: artifacts, meetings, roles <!--SR:!2027-07-21,528,398!2027-05-31,482,391-->
    - scrum / roles ::@:: product owner, scrum master, team <!--SR:!2027-04-22,451,391!2027-04-23,452,391-->
    - scrum / meetings ::@:: sprint planning → daily scrum meeting → sprint review \(external-oriented\), sprint retrospective \(internal-oriented\) <!--SR:!2027-07-05,514,398!2026-12-27,346,378-->
    - scrum / artifacts ::@:: - burndown charts, product backlog, sprint backlog <br/> - additional: defect backlog, release backlog <!--SR:!2027-04-03,432,383!2027-05-06,457,383-->
    - scrum / roles
        - scrum / roles / product owner ::@:: The key stakeholder represents the client or end users. It defines and prioritize requirements, and adjusts both every iteration. It decides on content and timing. It accepts or rejects results. <!--SR:!2027-07-17,524,398!fsrs,2031-04-13T00:00:00.000Z,1587,1587.3317908,1,2,9,0,0,2026-12-08T00:00:00.000Z-->
        - scrum / roles / scrum master ::@:: enable close cooperation, enact scrum values and practices, ensure functional and productive teams, remove progress obstacles, shield external interferences <!--SR:!fsrs,2029-01-21T00:00:00.000Z,855,854.96553968,1,2,9,0,0,2026-09-19T00:00:00.000Z!fsrs,2030-12-04T00:00:00.000Z,1482,1481.7143167,1,2,9,0,0,2026-11-13T00:00:00.000Z-->
        - scrum / roles / team ::@:: Apart from the scrum master, the other roles are similar to those in other development processes, e.g. developers, testers, etc. <!--SR:!2027-01-29,377,386!2027-08-13,548,406-->
    - scrum / meetings
        - scrum / meetings / sprint planning ::@:: Considers business conditions, current product, product backlog, team capacity, technology, etc. Prioritize product backlog to select _sprint goal_. Then, plan to achieve the sprint goal, and create a _sprint backlog_ from product backlog and estimate time \(ideally by subject matter experts\). <!--SR:!2027-01-17,365,378!fsrs,2031-05-27T00:00:00.000Z,1621,1620.90991696,1,2,9,0,0,2026-12-18T00:00:00.000Z-->
        - scrum / meetings / daily scrum meeting ::@:: They are stand-up \(no sitting down\) meetings up to 15 minutes. This is great for less experienced teams, but may hurt _morale_ in more experienced teams. They focus on review, plan, and obstacles. <!--SR:!2028-06-19,789,441!2027-11-11,606,421-->
            - scrum / meetings / daily scrum meeting / questions ::@:: - review: What did you do yesterday? <br/> - plan: What will you do today? <br/> - obstacles: Is anything in your way? <!--SR:!2027-05-09,460,383!2027-05-07,464,391-->
    - scrum / artifacts
        - scrum / artifacts / product backlog ::@:: Requirements, which have values to the client or end users. Prioritized by the product owner and re-prioritized before each sprint. <p> This backlog may be further split into multiple _release backlogs_. <!--SR:!fsrs,2028-12-22T00:00:00.000Z,829,828.84556274,1.25646587,2,9,0,0,2026-09-15T00:00:00.000Z!2027-04-13,442,383-->
        - scrum / artifacts / sprint backlog ::@:: Selected items from the product backlog based on item priority and team capacity. Some product backlog items may become multiple sprint backlog items. During the sprint, team members select items to work on. <!--SR:!2027-07-09,518,398!fsrs,2030-11-23T00:00:00.000Z,1473,1473.21814142,1,2,9,0,0,2026-11-11T00:00:00.000Z-->
        - scrum / artifacts / burndown chart ::@:: For each task, we _estimate_ the hours remaining to complete it. Then, the chart sums them up and plot them as a line chart, which shows the _estimated_ total hours remaining to complete the sprint. <p> It may _fluctuate_, but should _tend to zero_, otherwise you have problems in your sprint.  <p> The slope of the line chart is the _burndown velocity_. <!--SR:!2027-07-15,523,398!fsrs,2030-07-15T00:00:00.000Z,1388,1387.85006419,1,2,9,0,0,2026-09-26T00:00:00.000Z-->
        - scrum / artifacts / defect backlog ::@:: Try to avoid defects, but they are inevitable. When you encounter them, track them separately in this backlog to avoid mixing up items with the product or sprint backlog. The backlog may persists across sprints. Any defects related to a feature should be fixed before marking the feature as complete. <!--SR:!2027-07-01,512,406!2027-06-02,488,406-->
- agile software development
    - agile software development / advantages ::@:: adaptable/flexible to changing requirements, faster speed-to-market, fewer defects, immediate user feedback <!--SR:!2027-07-23,530,398!2027-05-18,475,398-->
    - agile software development / disadvantages ::@:: close collaboration between developers and product owner required, daily meetings may be costly, docs are often missing, scope creep due to adding requirements <!--SR:!fsrs,2030-11-18T00:00:00.000Z,1469,1468.96726526,1,2,9,0,0,2026-11-10T00:00:00.000Z!2027-04-29,456,391-->
- software development process
    - software development process / characteristics ::@:: abstraction or generality \(of process\), adaptable to changes, discipline \(formal, rigor\), incremental, risk assessment, separation of concerns \(modularity\) <!--SR:!2027-01-23,371,378!fsrs,2030-07-20T00:00:00.000Z,1392,1392.13648795,1,2,9,0,0,2026-09-27T00:00:00.000Z-->
    - software development process / discipline ::@:: - spiral: The 4 phases must be followed in a spiral without backtracking. <br/> - waterfall: SDLC is followed sequentially without possibility of backtracking. <!--SR:!fsrs,2030-07-20T00:00:00.000Z,1392,1392.13648795,1,2,9,0,0,2026-09-27T00:00:00.000Z!2027-01-17,365,378-->
    - software development process / separation of concerns ::@:: - phased release: Development and release is separate. <br/> - spiral: Planning, risk analysis, engineering, and evaluation are separate. <br/> - waterfall: Each phase of SDLC is separate. <!--SR:!2027-01-25,373,378!2027-04-26,455,391-->
    - software development process / abstraction or generality ::@:: - spiral: Allows using other processes for the actual development and testing. <br/> - waterfall: As a direct implementation of the general SDLC. <!--SR:!2027-04-15,444,383!2027-06-10,492,398-->
    - software development process / adaptable to changes ::@:: - agile: By its nature. <br/> - phased release: Releases happen over time. <br/> - spiral: Planning happens periodically. <!--SR:!2027-04-24,453,391!fsrs,2029-05-10T00:00:00.000Z,915,915.46927194,1,2,9,0,0,2026-11-07T00:00:00.000Z-->
    - software development process / incremental ::@:: - agile: Many sprints are needed. <br/> - phased release: Many releases are needed. <br/> - prototyping: Many prototypes are needed. <br/> - spiral: Many spirals are needed. <!--SR:!fsrs,2031-06-09T00:00:00.000Z,1633,1633.47554674,1,2,9,0,0,2026-12-19T00:00:00.000Z!fsrs,2030-11-30T00:00:00.000Z,1477,1477.46715622,1,2,9,0,0,2026-11-14T00:00:00.000Z-->
    - software development process / risk assessment ::@:: - spiral: The only process to explicitly integrate risk analysis. <!--SR:!2027-07-22,528,398!2027-05-31,482,391-->
- [unified process](../../../../general/unified%20process.md) ::@:: It is an iterative and incremental software development process framework. <p> It is not simply a process, but rather an extensible framework which should be customized for specific organizations or projects. <!--SR:!2027-06-22,503,398!fsrs,2030-07-20T00:00:00.000Z,1392,1392.13648795,1,2,9,0,0,2026-09-27T00:00:00.000Z-->
    - unified process / cycle ::@:: inception → elaboration → construction → transition <!--SR:!2027-04-20,449,391!2027-06-06,488,391-->
        - unified process / cycle / inception ::@:: Gather requirements. See if the requirements are feasible. Decide if to continue with the project or not. <!--SR:!2027-06-30,511,406!2027-01-30,378,386-->
        - unified process / cycle / elaboration ::@:: Based on the gathered requirements, come up with a design to be implemented. <!--SR:!2027-08-01,538,406!fsrs,2030-12-27T00:00:00.000Z,1499,1498.68542159,1,2,9,0,0,2026-11-19T00:00:00.000Z-->
        - unified process / cycle / construction ::@:: Based on the gathered requirements and elaborated design, implement the system. <!--SR:!2027-08-08,543,406!2027-08-14,550,406-->
        - unified process / cycle / transition ::@:: Deploy and maintain the system. <!--SR:!2027-05-28,485,406!2027-08-04,539,406-->
    - unified process / phase ::@:: It may be divided into a series of timeboxed _iterations_. Each iteration results in an _increment_, which is a release of the system that contains added or improved functionality compared with the previous release. <!--SR:!2027-04-28,455,391!fsrs,2031-01-01T00:00:00.000Z,1503,1502.92378942,1,2,9,0,0,2026-11-20T00:00:00.000Z-->
        - unified process / phase / iteration & increment ::@:: \(__this course__: Each iteration produces a _working product_. Each increment establishes a _system baseline_.\) <!--SR:!2027-06-12,494,398!2027-05-15,466,383-->
    - unified process / activities ::@:: The activities _vary_, but can usually be categorized into engineering activities and management activities <!--SR:!2027-06-28,508,398!2027-06-17,499,398-->
        - unified process / activities / engineering ::@:: for reference; requirements capture → analysis → design → implement → test → \(management\) <!--SR:!2027-06-13,495,398!fsrs,2029-05-09T00:00:00.000Z,1039,1038.86502706,1,2,9,0,0,2026-07-05T00:00:00.000Z-->
        - unified process / activities / management ::@:: for reference; \(engineering\) → software quality assurance → project management <!--SR:!fsrs,2031-07-02T00:00:00.000Z,1651,1651.46961025,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2031-04-26T00:00:00.000Z,1596,1595.73604602,1,2,9,0,0,2026-12-12T00:00:00.000Z-->
    - unified process / diagram ::@:: The diagram charts phases and iterations on the _x_-axis \(time axis\), and activities on the _y_-axis \(dimension axis\). <p> For each activity, there is an area chart that varies over time \(and can be zero\), showing how the relative emphasis of different disciplines changes over the course of the project. <!--SR:!2027-07-08,517,398!2027-01-24,372,378-->
    - unified process / features ::@:: - defines activities: workflows to transform user requirements to a system <br/> - defines models: abstract or concrete entities that are transformed by workflows; e.g. artifacts <br/> - generic: a generic process _framework_ needing to be _specialized_ to use <!--SR:!2027-01-20,368,378!fsrs,2031-04-05T00:00:00.000Z,1579,1578.92108048,1,2,9,0,0,2026-12-08T00:00:00.000Z-->
- software development process
    - software development process / considerations ::@:: people \(e.g. expertise, skills\), project \(e.g. novelty, size, vagueness\), organization \(e.g. accessibility, formality, size\) <!--SR:!2027-05-17,474,398!fsrs,2029-01-25T00:00:00.000Z,858,857.72656793,1,2,9,0,0,2026-09-20T00:00:00.000Z-->
- unified process
    - unified process / advantages ::@:: It incorporates _best practices_ from all the previous software development processes and provides a _generic framework_. <!--SR:!2027-05-16,467,383!2027-07-08,517,398-->
- quiz: [quiz 5](questions/quiz%205.md)
- [questions § week 3 pre-lecture](questions/index.md#week%203%20pre-lecture)

## week 3 lecture 1

- datetime: 2025-09-17T12:30:00+08:00/2025-09-17T14:20:00+08:00, PT1H50M
- topic: modeling; unified modeling language; class diagram; association; aggregation; association class; generalization; UML summary
- [UML](UML.md)
    - [§ common mistakes: modeling out-of-scope entities](UML.md#common%20mistakes%20modeling%20out-of-scope%20entities)
    - [§ common mistakes: not using notes](UML.md#common%20mistakes%20not%20using%20notes)
    - [§ common mistakes: multiple links between the same pair of objects](UML.md#common%20mistakes%20multiple%20links%20between%20the%20same%20pair%20of%20objects)
    - [§ common mistakes: generalization and multiplicity](UML.md#common%20mistakes%20generalization%20and%20multiplicity)
    - [§ common mistakes: missing generalization coverage](UML.md#common%20mistakes%20missing%20generalization%20coverage)
    - [§ common mistakes: missing association constraints](UML.md#common%20mistakes%20missing%20association%20constraints)
    - [§ common mistakes: not using specialized associations](UML.md#common%20mistakes%20not%20using%20specialized%20associations)
- [§ week 2 pre-lecture](#week%202%20pre-lecture)
- [questions § week 3 lecture 1](questions/index.md#week%203%20lecture%201)

## week 3 lab 1

- datetime: 2025-09-18T18:00:00+08:00/2025-09-18T19:50:00+08:00, PT1H50M
- topic: Java basics; object; class; attribute; constructor; method; access modifier; inheritance; interface
- COMP 3111H
    - COMP 3111H / lab 2 ::@:: Java basics; object; class; attribute; constructor; method; access modifier; inheritance; interface <!--SR:!2028-04-26,762,422!2028-04-30,766,422-->
        - COMP 3111H / lab 2 / exercise ::@:: write, compile, and run Java programs; inheritance, interface <!--SR:!2028-04-06,746,422!2028-03-31,740,422-->
        - COMP 3111H / lab 2 / Java basics ::@:: Design a small application that showcases the use of classes, objects, constructors, attributes, and methods. Pay attention to how each component interacts: constructors create and initialize objects; attributes hold state; methods define behavior. <!--SR:!2028-04-19,756,422!2027-07-19,521,402-->
        - COMP 3111H / lab 2 / class ::@:: In Java everything revolves around classes and objects, which contain both data \(attributes\) and code \(methods\). <!--SR:!2028-02-19,708,422!2028-02-17,706,422-->
        - COMP 3111H / lab 2 / attribute ::@:: It is a field inside a class that represents the characteristics or state of an object. It can be accessed or modified via getter and setter methods. <!--SR:!2027-08-08,537,402!2028-02-13,702,422-->
        - COMP 3111H / lab 2 / constructor ::@:: It is a special method invoked automatically when a new instance of a class is created; its main job is to allocate memory and initialize fields. <!--SR:!2028-04-09,748,422!2028-03-20,732,422-->
        - COMP 3111H / lab 2 / method ::@:: They are functions defined within a class that describe what the class can do. They may accept parameters, perform operations, and return values. <!--SR:!2028-03-28,739,422!2028-03-22,733,422-->
        - COMP 3111H / lab 2 / package ::@:: If you create an additional package \(e.g., `Lab2b` under `src`\) you can still use classes from another package \(`Score` in `Lab2a`\). This is possible because Java projects allow packages to reference each other, provided the necessary imports and access modifiers are set correctly. <p> This also allows creating classes of the same name in different packages. <!--SR:!2028-03-17,730,422!2028-04-14,752,422-->
        - COMP 3111H / lab 2 / object ::@:: Use `new <class name>(<args>)` to create an new object. Afterwards, you can invoke methods and access attributes on it, provided the access modifiers allow it. <!--SR:!2028-03-19,731,422!2028-03-29,738,422-->
        - COMP 3111H / lab 2 / access modifier ::@:: They work differently for classes \(class-level visibility\) and members \(member-level visibility\). <!--SR:!2028-03-17,729,422!2028-04-06,745,422-->
            - COMP 3111H / lab 2 / access modifier / class-level visibility ::@:: When you declare a class at the top level \(outside any other class\), Java allows only two modifiers: <p> - `public`: the class can be referenced from any package; it must reside in a file whose name matches the class name. <br/> - _default_ \(no modifier\): the class is __package-private__ — it can be used only by classes that live in the same package. <!--SR:!2027-06-13,495,402!2028-02-22,709,422-->
            - COMP 3111H / lab 2 / access modifier / member-level visibility ::@:: They apply to attributes, methods, and constructors in a class. <p> - `public`: the member can be accessed from any other class in any package. <br/> - `protected`: visible within its own package and by subclasses even if they are in different packages. <br/> - `private`: accessible only inside the class that declares it. <br/> - _default_ \(no modifier\): visible to all classes in the same package, but invisible outside of it. <!--SR:!2027-08-09,538,402!2028-04-25,762,422-->
        - COMP 3111H / lab 2 / `final` keyword ::@:: It can be applied to a variable \(e.g. attributes, local variables, etc.\): once assigned it becomes read-only; this is useful for constants \(e.g. `public static final int MAX_SIZE = 10;`\) or configuration values that must not change after initialization. It can still have any visibility modifier. <!--SR:!2028-03-18,730,422!2027-08-06,535,402-->
        - COMP 3111H / lab 2 / printing arrays ::@:: Learn to use `java.util.Arrays.toString()` to display array contents easily. Compare this with manual printing \(e.g., looping over elements\) to see the convenience of the utility method. <!--SR:!2028-03-23,734,422!2028-04-08,746,422-->
        - COMP 3111H / lab 2 / inheritance ::@:: It lets one class \(the subclass/child\) inherit fields and methods from another \(the superclass/parent\). <p> In Java, use the `extends` keyword for classes inheriting other classes or interfaces inheriting other interfaces. Use the `implements` keyword for classes inheriting interfaces. Interfaces cannot inherit classes. <p> A class can extend at most one other class. Both classes and interfaces can extend multiple other interfaces. <!--SR:!2028-03-04,718,422!2028-04-08,747,422-->
        - COMP 3111H / lab 2 / `@Override` annotation ::@:: It tells the compiler you intend to override a base-class method; it helps catch mistakes that make the method not actually overriding any base-class method, e.g. forget to inherit, wrong method signature, etc. <!--SR:!2028-03-16,728,422!2028-04-19,757,422-->
        - COMP 3111H / lab 2 / interface ::@:: They provide a way to "hide" implementation details while exposing only essential operations \(security\), and they enable multiple inheritance of type \(a class can implement many interfaces but only extend at most one class\). <p> They cannot contain non-`static` attributes. <!--SR:!2028-03-24,736,422!2028-04-24,760,422-->
- assignment: [lab 2](assignments/lab%202/index.md)

## week 4 pre-lecture

- topic: requirements capture; domain model; modeling classes; modeling associations; modeling attributes; use case model; actor; use case diagram
- unified process
    - unified process / activities
        - unified process / activities / engineering
- [requirement](../../../../general/requirement.md) ::@:: It is a _condition_ that must be satisfied for the output of a work effort to be _acceptable_. It is an explicit, _objective_, clear and often quantitative description of a condition to be satisfied by a material, design, product, or service. <!--SR:!2028-04-27,763,422!2027-02-03,382,402-->
    - requirement / nots ::@:: It states _what_ the system does, but not _how_ it does. <!--SR:!2028-04-07,747,422!2028-03-20,732,422-->
    - requirement / formality ::@:: It could range from high-level abstract statement to detailed mathematical description. <!--SR:!2028-04-13,752,422!2028-02-07,697,422-->
    - requirement / types ::@:: system requirements, user requirements <!--SR:!2028-04-22,759,422!2028-03-26,737,422-->
    - requirement / user requirements ::@:: For _clients_. Usually in _natural language_ or _diagrams_. It describes _user_ operations and constraints. <!--SR:!2028-02-09,699,422!2028-05-03,769,422-->
    - requirement / system requirements ::@:: For both _clients_ and _developers_. Usually _structured documents_. It describes _detailed_ functions, operational constraints, services, etc. It defines _things to implement_ as part of a _contract_. <!--SR:!2028-03-27,738,422!2028-02-08,698,422-->
- [requirements elicitation](../../../../general/requirements%20elicitation.md) ::@:: It is the practice of researching and discovering the requirements of a system from users, customers, and other stakeholders. <!--SR:!2028-02-05,695,422!2027-02-28,409,402-->
    - requirements elicitation / names ::@:: The practice is also sometimes referred to as "requirement gathering". \(__this course__: use _requirements capture_\) <!--SR:!2028-03-25,735,422!2028-04-14,752,422-->
    - requirements elicitation / goals ::@:: Learn about the problem that needs a solution. Specify the required features and constraints that the client understands and can approve. <!--SR:!2028-03-18,731,422!2028-04-23,760,422-->
    - requirements elicitation / non-goals ::@:: It specifies the _problem_, not the solution. While it does specifies behaviors of the final software system, it does not _specify_ how the system do them. <!--SR:!2028-03-12,725,422!2027-01-31,381,402-->
    - requirements elicitation / importance ::@:: We are overly optimistic. If we do not research requirements, we may think we know every detail, until when we actually develop the system at which point you discover ambiguous, forgotten, or undefined details. <p> This increases error. So researching requirements _reduces error_. <!--SR:!2028-05-03,769,422!2028-04-03,743,422-->
        - requirements elicitation / importance / failures ::@:: Major causes of software development failures or problems: <p> - changing requirements <br/> - incomplete requirements <br/> - unneeded system <br/> - unrealistic expectations <br/> - user involvement lacking <br/> - etc. <!--SR:!2028-03-31,741,422!2027-01-18,357,402-->
        - requirements elicitation / importance / cost ::@:: Whenever there is a defect, the later we discover it, the higher the cost it takes to fix it \(usually grows exponentially\). This is the cheapest when we are specifying the requirements, being the first step. <!--SR:!2028-05-04,770,422!2028-02-20,709,422-->
    - requirements elicitation / difficulty ::@:: It requires the collaboration of stakeholders with different background, resulting in _knowledge gap_. We need to bridge this gap, which is difficult. <!--SR:!fsrs,2030-05-22T00:00:00.000Z,1323,1323.31527541,1,2,9,0,0,2026-10-07T00:00:00.000Z!2027-01-12,362,402-->
        - requirements elicitation / difficulty / solution ::@:: Developers need to learn about the _application domain_ and its requirements. They need to transform said _vague_ requirements to _precise_ specifications. They also need to _represent_ the specifications that can be understood by clients. <p> They may even need to give _feedback_ on the requirements given by the clients and ask them to _revise_ \(i.e. "_educate_" the clients\), e.g. unrealistic requirements, etc. <!--SR:!2027-08-07,536,402!2028-04-21,758,422-->
    - requirements elicitation / activities ::@:: understand application domain and user needs, determine risks, capture system requirements, validate system requirements <!--SR:!2028-03-27,737,422!2027-01-19,356,402-->
        - requirements / elicitation / activities / understand ::@:: collect system _requirements_ and _constraints_, and determine _development scope_ and _design goals_ \(for reducing design _complexity_\) <!--SR:!2028-04-03,743,422!2028-03-09,722,422-->
        - requirements / elicitation / activities / risks ::@:: economic, legal, operational, organizational, technical, etc. <!--SR:!2028-04-12,750,422!2028-04-20,758,422-->
        - requirements / elicitation / activities / capture ::@:: - data requirements → _domain model_ <br/> - functional requirements → _use-case model_ <br/> - nonfunctional requirements → _supplementary text_ <!--SR:!2028-03-23,733,422!2028-05-02,768,422-->
        - requirements / elicitation / activities / validate ::@:: verify _correctness_ and _completeness_ \(all important requirements\) of system requirements; use a checklist of questions to examine each requirement <!--SR:!2028-02-02,692,422!2028-03-30,740,422-->
- [software requirements specification](../../../../general/software%20requirements%20specification.md) \(SRS\) ::@:: It is a description of a software system to be developed. It is modeled after the business requirements specification \(CONOPS\). It lays out functional and non-functional requirements, and it may include a set of use cases that describe user interactions that the software must provide to the user for perfect interaction. <!--SR:!fsrs,2030-11-13T00:00:00.000Z,1465,1464.71464173,1,2,9,0,0,2026-11-09T00:00:00.000Z!2028-03-10,724,422-->
    - software requirements specification / name ::@:: \(__this course__: use _system requirements specification_\) <!--SR:!2028-03-03,718,422!2028-04-05,744,422-->
    - software requirements specification / elements ::@:: definition of user requirements, specification of system requirements <!--SR:!2028-04-10,749,422!2028-02-18,707,422-->
    - software requirements specification / not ::@:: Like requirements \(which it contains\), it states _what_ the system does, but not _how_ the system does. It is not a _design document_. <!--SR:!2028-04-21,759,422!2028-04-14,753,422-->
    - software requirements specification / agile software development ::@:: They argue producing such a thing is a waste of time when requirements change quickly. However, even they are using some aspects, albeit reduced, of SRS, e.g. product backlog, etc. <!--SR:!2028-04-11,749,422!2028-03-16,729,422-->
    - software requirements specification / languages :: - design description language: most restricted, like programming languages <br/> - graphical notations: + text annotations <br/> - mathematical specifications <br/> - natural language: + diagrams, tables, etc. <br/> - structured natural language: restricted, follows fixed template
        - software requirements specification / languages / UML ::@:: UML is a kind of _graphical notation_. It can be accompanied by _structured text_, a kind of _structured natural language_. <!--SR:!2028-04-11,750,422!2028-04-07,746,422-->
- [domain model](../../../../general/domain%20model.md) ::@:: It is a conceptual model of the domain that incorporates both behavior \(__this course__: associations\) and data \(__this course__: classes\). <p> \(__this course__: They are things for which _data_ must be stored.\) <!--SR:!2028-04-21,759,422!2028-04-28,764,422-->
    - domain model / sources ::@:: domain experts \(includes users\), requirement statements <!--SR:!2027-03-02,409,402!2028-04-09,747,422-->
    - domain model / classes ::@:: They provide a _glossary of terms_ \(_nouns_\) and are described in _class diagrams_. <!--SR:!2028-03-24,734,422!2028-05-02,768,422-->
        - domain model / classes / sources ::@:: They are _naturally occurring_ things and concepts in the _user requirements_. They should be _relevant_, _essential_, and _persistent_ \(always exist\). They should be _nouns_. <p> examples: business objects, events, real-world concepts and objects, etc. <!--SR:!2028-02-29,715,422!2027-03-16,393,382-->
        - domain model / classes / names ::@:: The _nouns_ should be in _singular form_. <!--SR:!2028-02-11,701,422!2028-03-29,739,422-->
    - domain model / associations ::@:: They provide a _glossary of terms_ \(_verbs_\) and are described by _associations_. <!--SR:!2027-01-11,361,402!2028-04-26,763,422-->
        - domain model / associations / sources ::@:: They are _naturally occurring_ things and concepts in the _user requirements_. They should be _relevant_, _essential_, and _persistent_ \(always exist\). They should be _verbs_. <p> examples: business objects, events, real-world concepts and objects, etc. <!--SR:!2027-02-28,407,402!fsrs,2029-09-03T00:00:00.000Z,1140,1140.01978295,1,2,9,0,0,2026-07-21T00:00:00.000Z-->
        - domain model / associations / names ::@:: The _verbs_ should be in _active voice_. <!--SR:!2028-05-01,767,422!2028-03-27,737,422-->
    - domain model / stable system ::@:: By modeling _relevant_, _essential_, and _persistent_ classes and associations, the system is _stable_. We do not need to _modify_ the system very frequently. <!--SR:!2028-03-02,717,422!2028-03-30,739,422-->
    - domain model / decomposition ::@:: Converting user requirements into classes and associations depends on _experience_, problem _nature_, and _judgement_. There are usually multiple _good_ \("correct"\) decompositions. <!--SR:!2028-03-21,731,422!2027-08-05,535,402-->
- UML
    - [§ domain models](UML.md#domain%20models)
    - [§ modeling classes](UML.md#modeling%20classes)
    - [§ modeling associations](UML.md#modeling%20associations)
    - [§ modeling attributes](UML.md#modeling%20attributes)
- quiz: [quiz 6](questions/quiz%206.md)
- [use case diagram](../../../../general/use%20case%20diagram.md) ::@:: It is a graphical depiction of a user's possible interactions with a system. A use case diagram shows various use cases and different types of users the system has and will often be accompanied by other types of diagrams as well. <!--SR:!2028-03-13,726,422!2028-03-07,721,422-->
    - use case diagram / elements ::@:: The use cases are represented by either circles or ellipses. The actors are often shown as stick figures. <!--SR:!2028-03-25,736,422!2028-03-23,735,422-->
    - use case diagram / actor ::@:: It is something _outside_ the system that interacts with the system _directly_. Interact means providing _input_ or receiving _output_. It should have a single _role_. <p> It can be persons, systems, etc. Note that a person may have multiple roles, hence represented by multiple actors; or multiple people play a single role, hence represented by a single actor. <!--SR:!2028-04-23,759,422!2027-07-03,506,402-->
        - use case diagram / actor / motivation ::@:: It is a _source_ to discover use cases. <!--SR:!2028-04-01,742,422!2028-04-18,755,422-->
        - use case diagram / actor / classification ::@:: Like how classes _classify_ collections of objects and associations _classify_ collections of links, actors \(a _classifier_\) _classify_ collections of systems or users \(_instances_\). <!--SR:!2028-02-28,715,422!2028-02-10,700,422-->
    - use case diagram / use case ::@:: A _specific way_ to use the system by an actor. It may only use _part_ of the system's functionality. <!--SR:!2028-04-04,743,422!2028-04-27,764,422-->
        - use case diagram / use case / scenario ::@:: A concrete and focused _single use_ of the system by a _single_ actor. <!--SR:!2028-03-30,741,422!2028-03-28,738,422-->
        - use case diagram / use case / classification ::@:: Like how classes _classify_ collections of objects and associations _classify_ collections of links, use cases \(a _classifier_\) _classify_ collections of scenarios \(_instances_\). <!--SR:!2027-06-27,501,402!2028-03-10,723,422-->
- UML
    - [§ use case models](UML.md#use%20case%20models)
    - [§ modeling actors](UML.md#modeling%20actors)
    - [§ modeling use cases](UML.md#modeling%20use%20cases)
    - [§ use case diagrams](UML.md#use%20case%20diagrams)
- quiz: [quiz 7](questions/quiz%207.md)
- [questions § week 4 pre-lecture](questions/index.md#week%204%20pre-lecture)

## week 4 lecture 1

- datetime: 2025-09-24T12:30:00+08:00/2025-09-24T14:20:00+08:00, PT1H50M
- status: canceled
- [§ week 4 pre-lecture](#week%204%20pre-lecture)
- [questions § week 4 lecture 1](questions/index.md#week%204%20lecture%201)

---

> Dear COMP3111 Students,
>
> Pre-emptive Actions for Typhoon \(颱風超前部署\):
>
> As Super Typhoon Ragasa is approaching, the Hong Kong Observatory has issued warnings of worsening weather on 23—24 September.
>
> I have decided to cancel Lecture L1 on Wednesday and Lecture L2 on Thursday \(L2 is also cancelled to keep progress synchronized across sections\). Since COMP3111 is blended, the online content will continue as usual — please follow the current deadlines for quizzes on Canvas. However, we will extend the deadline for this week’s exercises, and likely adjust some future exercise deadlines as well. Don’t worry — we are slightly ahead of schedule, so there will still be enough time to cover all required exercises this semester.
>
> All labs will still be conducted on Thursday and Friday. If road conditions are not good on Thursday, I recommend students attend the Friday section instead, or watch the Zoom recording.
>
> B.t.w., HKUST students are always hard working \(they are definitely not lazy at all\)! Please stay safe, and make good use of this little "typhoon break" during the busy Fall semester. If possible, we will also release the project description and sign-up form, so you guys can spend some time on it during the break =\)
>
> Best regards,
>
> \[redacted\]

## week 4 lab 1

- datetime: 2025-09-25T18:00:00+08:00/2025-09-25T19:50:00+08:00, PT1H50M
- topic: JavaFX; scene builder
- COMP 3111H
    - COMP 3111H / lab 3 ::@:: Lab 3 focuses on creating JavaFX UIs using Scene Builder and integrating them into an IntelliJ Maven project. <!--SR:!2028-08-05,833,441!2028-06-20,790,441-->
        - COMP 3111H / lab 3 / objectives ::@:: Build a simple UI, link it to Java code, use JDK 21, IntelliJ 2022+, and Scene Builder 19+. <!--SR:!2028-09-11,864,441!2028-06-23,793,441-->
        - COMP 3111H / lab 3 / tools ::@:: Install _Java SE Development Kit_ 21 for the compiler and runtime. Use _IntelliJ IDEA_ version 2022 or newer as the IDE. Download and install _Scene Builder_ 19+ (recommended 22.0.0 for Java 17+). <!--SR:!2028-07-02,802,441!2028-06-15,785,441-->
        - COMP 3111H / lab 3 / JavaFX ::@:: A framework built on Java that supplies libraries for building graphical user interfaces (GUIs). It provides standard controls—buttons, menus, text fields—and supports custom components. <!--SR:!2028-06-06,773,441!2028-08-22,844,441-->
        - COMP 3111H / lab 3 / scene builder ::@:: Visual design tool where you drag and drop _JavaFX_ UI elements onto a canvas. It generates an _.fxml_ file that describes the layout in XML; JavaFX reads this at runtime to construct the interface. <p> Many apps encode GUIs in markup (XML, HTML); writing them by hand can be error-prone and tedious. Scene Builder visualises the structure, making it easier to understand and modify complex layouts quickly. <!--SR:!2028-07-08,808,441!2028-08-24,846,441-->
            - COMP 3111H / lab 3 / scene builder / drag-and-drop ::@:: Select a component from the library panel. Drag it onto the design surface; drop where you want it positioned. The tool automatically creates the corresponding XML tags in the _.fxml_ file. <!--SR:!2028-06-16,786,441!2028-06-28,798,441-->
        - COMP 3111H / lab 3 / linking Java and JavaFX ::@:: Design your UI in Scene Builder and export the _.fxml_ file to `src/main/resources`. <p> In the controller class (e.g., _HelloController_), annotate fields and methods mentioned by the _.fxml_ file with `@FXML` and implement event handlers. Link the controller in the FXML header: `fx:controller="your.package.HelloController"`. <!--SR:!2027-11-12,607,421!2027-09-01,549,421-->
        - COMP 3111H / lab 3 / running ::@:: Use IntelliJ's "Run" configuration for a JavaFX Application. Verify that clicking the button invokes the controller method and updates the UI as expected. If problems occur, check the console output for stack traces and confirm that the `fx:controller` path matches the package of your controller class. <!--SR:!2028-08-02,833,441!2028-07-04,804,441-->
<!-- - assignment: [lab 3](assignments/lab%203/index.md) -->

## week 5 pre-lecture

- topic: use case specification; basic flow; extension point; alternative flow; subflow; non-functional requirement; validation
- requirements elicitation
- UML
    - [§ use case specification](UML.md#use%20case%20specification)
    - [§ use case preconditions](UML.md#use%20case%20preconditions)
    - [§ use case postconditions](UML.md#use%20case%20postconditions)
    - [§ use case flow of events](UML.md#use%20case%20flow%20of%20events)
    - [§ use case extension points](UML.md#use%20case%20extension%20points)
    - [§ use case alternative flows](UML.md#use%20case%20alternative%20flows)
    - [§ use case subflows](UML.md#use%20case%20subflows)
    - [§ use case detail level](UML.md#use%20case%20detal%20level)
- quiz: [quiz 8](questions/quiz%208.md)
- [non-functional requirement](../../../../general/non-functional%20requirement.md) ::@:: It is a requirement that specifies criteria that can be used to judge the operation of a system, rather than specific behaviours. They are contrasted with functional requirements that define specific behavior or functions. <p> It places _constraints_ on use cases or the system. <!--SR:!2027-11-24,618,421!2028-06-25,795,441-->
    - non-functional requirement / discovery ::@:: A key challenge highlighted was that non-functional requirements often remain implicit until they surface during validation. <p> To mitigate this, read each requirement statement line-by-line, identify the hidden constraint, and classify it into one of the NFR categories. <!--SR:!2028-07-14,811,441!2027-08-30,542,421-->
    - non-functional requirement / categories ::@:: design quality, documentation, hardware, implementation, interface \(user, system\), management, performance, physical environment, security <!--SR:!2027-11-19,613,421!2028-08-17,839,441-->
        - non-functional requirement / categories / design quality ::@:: maintainability, reliability, supportability; e.g., "No software faults should require a user reset." <!--SR:!2028-07-13,810,441!2027-11-20,609,421-->
        - non-functional requirement / categories / documentation ::@:: who the docs are for and what they contain; e.g., "User manuals must be written in plain English." <!--SR:!2028-07-30,827,441!2028-07-02,802,441-->
        - non-functional requirement / categories / hardware ::@:: platform constraints, e.g. implementation platform, memory size, storage size, etc. <!--SR:!2028-06-15,785,441!2028-07-16,813,441-->
        - non-functional requirement / categories / implementation ::@:: language choices, error handling standards, etc. <!--SR:!fsrs,2029-01-09T00:00:00.000Z,916,915.82894508,1,2,8,0,0,2026-07-08T00:00:00.000Z!fsrs,2029-01-11T00:00:00.000Z,916,915.82894508,1,2,8,0,0,2026-07-10T00:00:00.000Z-->
        - non-functional requirement / categories / interface ::@:: UI learnability/usability and external system formats/timing; e.g., "Any user who knows how to read a digital watch and understand international time should be able to use our watch." <!--SR:!2028-09-03,856,441!2028-08-03,831,441-->
        - non-functional requirement / categories / management ::@:: backup, installation, maintenance procedures <!--SR:!2028-08-25,847,441!2028-07-23,820,441-->
        - non-functional requirement / categories / performance ::@:: accuracy, response time, speed, throughput <br/> e.g., "Display must update within 5 min after GPS blackout." <!--SR:!2028-06-23,793,441!2028-08-16,838,441-->
        - non-functional requirement / categories / physical environment ::@:: abnormal conditions, distributed operations, etc. <!--SR:!2028-07-20,820,441!2028-07-22,819,441-->
        - non-functional requirement / categories / security ::@:: access control, data access, physical access, system access, etc. <!--SR:!2028-09-07,860,441!2028-08-11,839,441-->
    - non-functional requirement / specification ::@:: Record them either as supplementary constraints on top of use cases or as system-wide constraints. <p> _Operational_ NFRs can be attached to _administration_ use cases (e.g., "Login" for security) or expressed at the system level when they affect overall architecture. Administration use cases address operational concerns such as system start-up, shutdown, backup, and security policies. <!--SR:!2028-05-30,769,441!2027-10-18,585,421-->
- [software verification and validation](../../../../general/software%20verification%20and%20validation.md) ::@:: It is the process of checking that a software system meets specifications and requirements so that it fulfills its intended purpose. It may also be referred to as software quality control. It is normally the responsibility of software testers as part of the software development lifecycle. <!--SR:!2028-06-14,784,441!2028-06-21,791,441-->
    - software verification and validation / simple definition ::@:: In simple terms, software verification is: "Assuming we should build X, does our software achieve its goals without any bugs or gaps?" On the other hand, software validation is: "Was X what we should have built? Does X meet the high-level requirements?" <!--SR:!2027-11-05,601,421!2028-08-24,846,441-->
    - software verification and validation / characteristics ::@:: clarity, completeness, consistency, correctness, realism <!--SR:!2027-09-03,545,421!2028-06-20,790,441-->
        - software verification and validation / characteristics / completeness ::@:: every feature and exception must be described; the SRS should cover all stakeholder interests <p> example: Missing boundary behaviour near GPS accuracy limits → add a rule that zone changes only after five minutes. <!--SR:!2028-06-07,774,441!2028-07-09,809,441-->
        - software verification and validation / characteristics / consistency ::@:: no internal contradictions; requirements must align logically with each other <p> example: Contradictory upgrade requirements → revise one to resolve conflict. <!--SR:!2028-08-14,842,441!2028-07-08,808,441-->
        - software verification and validation / characteristics / clarity ::@:: unambiguous language that yields a single interpretation for any reader <p> example: Ambiguity about daylight-saving handling → explicitly state the policy in the spec, e.g. explicitly requiring DST support. <!--SR:!2028-09-17,870,441!2028-06-17,787,441-->
        - software verification and validation / characteristics / correctness ::@:: faithfully reflects what the client actually wants <p> Claim of only 24 time zones when half-hour offsets exist → broaden requirement to cover all legal zones. <!--SR:!2028-07-04,804,441!2028-09-08,861,441-->
        - software verification and validation / characteristics / realism ::@:: feasible within time, cost, and technical constraints <!--SR:!2028-08-11,839,441!2028-09-10,863,441-->
    - software verification and validation / methods ::@:: Acceptance tests are the primary means to validate a system _implementation_ satisfies the requirements. They are prescribed later in the _testing_ phase. <p> They are conducted with clients or end users, who confirm that implemented features satisfy the written requirements. <!--SR:!2028-09-02,855,441!2027-08-31,548,421-->
- requirements elicitation
    - requirements elicitation / workflow ::@:: 1. Capture data requirements → domain model / class diagram. <br/> 2. Capture functional requirements → use case model, diagram and specifications. <br/> 3. Capture non-functional constraints as described above. <br/> 4. Validate the entire SRS against completeness, consistency, clarity, correctness, and realism. <br/> 5. Refine through iterative cycles: add test cases, produce analysis and design models, then implement. <!--SR:!2027-03-22,406,401!2027-11-10,605,421-->
- UML
    - [§ domain models](UML.md#domain%20models) ::@:: Use class diagrams to depict entities, attributes, and associations; this informs data persistence and object interactions. <!--SR:!2028-06-27,797,441!2028-07-21,821,441-->
    - [§ use case models](UML.md#use%20case%20models) ::@:: The use-case diagram lists actors and system functions; each use case is further detailed by a flow of events that sequences actions and decision points. <!--SR:!2028-05-29,768,441!2028-07-26,826,441-->
- software verification and validation
- software requirements specification
    - software requirements specification / iteration ::@:: The SRS is a living artifact that evolves with stakeholder feedback, forming the foundation for all later phases (analysis, design, implementation). <p> Early iterations produce high-level _domain_, _use-case_ models, and _nonfunctional_ requirements; subsequent passes add detail, test cases to the _test model_, matching use case realizations to the _analysis model_ and _design model_. <p> We can see use cases _drive_ subsequent development. <!--SR:!2027-10-17,580,421!fsrs,2031-02-02T00:00:00.000Z,1520,1519.8598451,1,2,9,0,0,2026-12-05T00:00:00.000Z-->
- quiz: [quiz 9](questions/quiz%209.md)
- [questions § week 5 pre-lecture](questions/index.md#week%205%20pre-lecture)

## week 5 lecture 1

- datetime: 2025-10-01T12:30:00+08:00/2025-10-01T14:20:00+08:00, PT1H50M
- status: unscheduled; public holiday: National Day
- [§ week 5 pre-lecture](#week%205%20pre-lecture)
- [questions § week 5 lecture 1](questions/index.md#week%205%20lecture%201)

---

> Dear Comp3111/H Students,
>
> To synchronize the progress of L1 and L2, we will not have lecture for both L1 and L2 this week. But please make sure to complete all the necessary quizzes online before the deadlines : \)
>
> Regards,
>
> \[redacted\]

## week 5 lab 1

- datetime: 2025-10-02T18:00:00+08:00/2025-10-02T19:50:00+08:00, PT1H50M
- topic: UML modeling; draw.io; project demonstration
- COMP 3111H
    - COMP 3111H / lab 4 ::@:: UML data modeling (class & use-case diagrams) <!--SR:!2028-07-11,808,441!2028-08-23,845,441-->
        - COMP 3111H / lab 4 / objectives ::@:: - Gain hands-on experience drawing _UML Class Diagrams_ and _Use-Case Diagrams_. <br/> - Learn to model relationships, cardinalities, inheritance, and associations accurately. <br/> - Practice using an online diagramming tool (draw.io) integrated with Google Drive for collaborative work. <!--SR:!2027-09-07,552,421!2028-06-16,783,441-->
        - COMP 3111H / lab 4 / draw.io ::@:: Web-based application that supports flowcharts, ER diagrams, UML diagrams, etc. Fully integrated with Google Workspace; diagrams can be auto-saved to a Google Drive folder or Gmail account. Offers editing options for color, line type, and connector points directly on each shape. <!--SR:!2028-08-27,849,441!2028-06-19,789,441-->
        - COMP 3111H / lab 4 / multiple generalization ::@:: It is possible to model _multiple inheritance_. For example, in a UNO game, the following cards may be modeled like below: <p> - `PlusTwoCard` ⟶ `SkipCard` <br/> - `PlusFourWildCard` ⟶ `SkipCard` and `WildCard`. <!--SR:!2028-09-04,857,441!2028-08-06,834,441-->
    - COMP 3111H / project
        - COMP 3111H / project / demonstration
<!-- - assignment: [lab 4](assignments/lab%204/index.md) -->

---

> Dear Students,
>
> Please note the lab 4 schedule change:
>
> Old schedule:
> Lab 4           Week \# 6
>
> New schedule:
> Lab 4               Week \# 5 \(2nd October and 3rd October\)
>
> The schedule is updated on Canvas as well.
>
> Reminder: In lab 4 I will present the project demo, and discuss the project requirements \(available on Canvas as well\). Furthermore, if you got any questions regarding project requirements you can feel free to email me or attend the lab 4 session.
>
> Thanks.
>
> Regards,
> COMP3111 Teaching Team

## week 6 pre-lecture

- topic: implementation; defensive programming; code review; refactoring; debugging; configuration management
- [implementation](../../../../general/implementation.md) ::@:: It is the realization of an application, execution of a plan, idea, model, design, specification, standard, algorithm, policy, or the administration or management of a process or objective. <!--SR:!2028-07-17,814,441!2028-06-24,791,441-->
- systems development life cycle
    - systems development life cycle / implementation ::@:: It occurs after design, before testing — the "Construction" phase of the engineering workflow. <p> It Involves turning design artifacts into executable _modules_ (classes, binaries, scripts) and _subsystems_. It requires a clear integration plan and disciplined version-control usage. <!--SR:!2028-07-23,820,441!2028-07-06,803,441-->
- implementation
    - implementation / module ::@:: It is a replaceable component that implements specific interfaces, e.g. auth module, user module. <!--SR:!2028-09-15,868,441!2028-09-01,854,441-->
    - implementation / subsystem ::@:: They group related modules for manageability, e.g. login subsystem = auth module + user module. <!--SR:!2028-08-05,833,441!2028-08-14,836,441-->
    - implementation / examples ::@:: source files (`.java`/`.cs`), compiled binaries (DLL/EXE), shell scripts, configuration bundles, etc. <!--SR:!2028-09-03,856,441!2028-08-01,829,441-->
- modular programming
- implementation
    - implementation / activities ::@:: generation → modularization → packaging → deployment <!--SR:!2028-08-28,850,441!2028-09-10,863,441-->
        - implementation / activities / generation ::@:: Generate source code for each class using suitable algorithms and data structures. <!--SR:!2028-06-25,792,441!2028-07-04,804,441-->
        - implementation / activities / modularization ::@:: Assign classes to language-specific modules; this decision is often guided by encapsulation rules and package boundaries. <!--SR:!2028-06-27,797,441!2028-09-01,854,441-->
        - implementation / activities / packaging ::@:: Compile and link modules into a coherent _executable module_, requiring _version control_ to track changes across builds, and also _integration plan_. <!--SR:!2028-08-15,843,441!2028-06-30,800,441-->
        - implementation / activities / deployment ::@:: Deploy the final binaries onto target nodes or runtime environments. <!--SR:!2028-06-17,784,441!2028-07-16,813,441-->
- [defensive programming](../../../../general/defensive%20programming.md) ::@:: It is a form of defensive design intended to develop programs that are capable of detecting potential security abnormalities and make predetermined responses. It ensures the continuing function of a piece of software under unforeseen circumstances. <!--SR:!2028-08-10,838,441!2028-08-20,842,441-->
    - defensive programming / simple definition ::@:: Protect yourself at all times! Never trust anyone! <p> Check all data from external sources. Check all input parameters. Handle bad inputs. <!--SR:!2028-06-28,798,441!2028-08-03,831,441-->
    - defensive programming / scenarios ::@:: Defensive programming practices are often used where high availability, safety, or security is needed. <!--SR:!2028-05-30,769,441!2028-06-13,783,441-->
    - defensive programming / techniques ::@:: assertion, code refactoring, code review, validation, etc. <!--SR:!2028-08-23,845,441!2028-09-01,854,441-->
    - defensive programming / validation ::@:: Separate code into two layers: _validation classes_ that cleanse input, and _internal classes_ that assume clean data. <p> Example: a student registration system checks IDs and emails before storing them. <!--SR:!2028-06-22,792,441!2027-08-25,543,421-->
        - defensive programming / validation / validation ::@:: Validation converts raw user input (GUI, CLI, files, streams) to the proper types before any business logic runs. These are like "barricade" classes. <!--SR:!2028-09-05,858,441!2028-08-11,839,441-->
        - defensive programming / validation / internal ::@:: Internal code can be written faster because it does not need to re-check every assumption. <!--SR:!2028-06-27,797,441!2028-07-28,825,441-->
- [assertion](../../../../general/assertion%20(software%20development).md) ::@:: In computer programming, specifically when using the imperative programming paradigm, an assertion is a predicate (a Boolean-valued function over the state space, usually expressed as a logical proposition using the variables of a program) connected to a point in the program, that always should evaluate to true at that point in code execution. <!--SR:!2028-08-24,846,441!2028-08-12,840,441-->
    - assertion / uses ::@:: Assertions can help a programmer read the code, help a compiler compile it, or help the program detect its own defects. <!--SR:!2028-08-15,843,441!2028-07-20,820,441-->
    - assertion / conditions ::@:: Precondition assertions check inputs before a routine executes; postcondition assertions verify outputs after execution. <!--SR:!2028-06-18,788,441!2028-08-04,832,441-->
    - assertion / reasoning ::@:: Forward reasoning (pre → post; what will happen) is intuitive but may introduce irrelevant facts that increase in number hopelessly; backward reasoning (post → pre; what should happen) guides test case creation and bug reproduction. <!--SR:!2028-08-09,837,441!2028-07-06,806,441-->
        - assertion / reasoning / forward ::@:: Simulate the program's execution step-by-step starting from a known _precondition_ to predict the resulting _postcondition_. <p> _Example:_ Given `x` is even, after executing `x = x + 3; y = 2 * x;`, forward reasoning tells us `y = 2*(x+3)` and that `y` will be even (since adding 3 to an even number yields odd, then doubling makes it even again). <!--SR:!2028-06-18,788,441!2028-06-24,794,441-->
        - assertion / reasoning / backward ::@:: Work backwards from a desired _postcondition_ to deduce the necessary _preconditions_ that must hold before execution. It may also be used to _deduce_ the required inputs to achieve a _goal_ or reproduce a _bug_. <p> _Example:_ To guarantee after running `x = x + 3; y = 2 * x;` that `y > x`, backward reasoning solves `2*(x+3) > x` → `x > -6`. Thus, the precondition needed is "`x` is an integer larger than `-6`." <!--SR:!2028-08-27,849,441!2027-09-15,558,421-->
    - assertion / uses
        - assertion / uses / typical ::@:: verifying array bounds, non-null pointers, expected file states, invariant maintenance across method calls, etc. <!--SR:!2028-07-07,807,441!2028-08-17,839,441-->
    - assertion / documentation ::@:: Document and verify contract conditions—use them to express both _what should happen_ and _what must never happen_. <!--SR:!2028-09-12,865,441!2028-09-11,864,441-->
    - assertion / vs. error handling ::@:: Reserve error-handling mechanisms for recoverable faults; assertions are for impossible or programmer errors that should crash the program. <!--SR:!2027-09-08,553,421!2028-07-03,803,441-->
    - assertion / side effects ::@:: Avoid embedding side effects in assertions because some runtimes may strip them out in release builds. <!--SR:!2028-07-24,821,441!2027-11-12,602,421-->
    - assertion / examples ::@:: The assertion guards against division-by-zero errors during debugging but can be removed in release builds without affecting performance. <p> Example in C\#: <p> `// Precondition: denominator != 0` <br/> `Debug.Assert(denominator != 0, "Denominator is unexpectedly equal to 0.");` <br/> `double result = numerator / denominator;` <!--SR:!2028-07-11,811,441!2028-07-28,825,441-->
- [code review](../../../../general/code%20review.md) ::@:: It is a software quality assurance activity in which one or more people examine the source code of a computer program, either after implementation or during the development process. <p> It is kinda like an _offline_ version of _pair programming_. <!--SR:!2028-07-14,814,441!2028-07-16,816,441-->
    - code review / uses ::@:: Peer reviews catch bugs early, expose design flaws \(articulate decisions\), and enforce coding standards before integration. Juniors can also learn without hurting code quality. <p> While it holds both authors and reviewers _accountable_, it is _not_ for assessing performance. Reviewers should find faults in code (but not in people). Reviewers should be voluntary. <!--SR:!2028-08-21,843,441!2028-06-19,786,441-->
    - code review / artifacts ::@:: coherent module \(sometimes called "inspection"\), completed code \("incremental review"\), design document, spec, etc. <!--SR:!2028-07-09,809,441!2028-08-05,833,441-->
    - code review / participants ::@:: It should involve at least one other developer not writing the code. It can be a group of developers. <!--SR:!2028-07-04,801,441!2028-07-04,804,441-->
    - code review / format ::@:: The review process can be formal (in-person meeting) or informal (email/instant chat). Best to prepare by distributing the artifacts in advance. Often discovery happens during preparation instead of meeting. <!--SR:!2028-09-19,872,441!2028-07-17,817,441-->
    - code review / goals ::@:: ensuring incremental code quality, inspecting coherent modules, verifying specifications, etc. <!--SR:!2028-06-20,790,441!2028-06-11,781,441-->
    - code review / focuses ::@:: coding standards \(automated tools can be better\), common problem types, error-prone code, security <!--SR:!2028-09-07,860,441!2028-08-14,836,441-->
    - code review / techniques ::@:: - walkthroughs where the author presents the artifact <br/> - defect discovery only or fix brainstorming <br/> - targeted checks for known defect patterns <br/> - use of checklists (e.g., "Are all public methods documented?"). <!--SR:!2028-09-02,855,441!2027-03-17,385,401-->
    - code review / vs. testing ::@:: Reviews or inspections can be considered as part of testing, as they both detect faults to improve quality. <!--SR:!2028-07-01,801,441!2028-07-03,803,441-->
- [code refactoring](../../../../general/code%20refactoring.md) ::@:: In computer programming and software design, it is the process of restructuring existing source code—changing the _factoring_—without changing its external behavior. <!--SR:!2028-07-12,812,441!2028-09-06,859,441-->
    - code refactoring / uses ::@:: Refactoring is intended to improve the design, structure, and/or implementation of the software (its non-functional attributes), while preserving its functionality. <!--SR:!2028-09-03,856,441!2028-08-28,850,441-->
    - code refactoring / motivation ::@:: Good code should be _executable_, _maintainable_ \(allow change\), and _clear_ \(communicate well to readers\). <p> Unchecked growth turns code into "code rot". <!--SR:!2028-06-22,789,441!2028-08-02,830,441-->
    - code refactoring / low-level ::@:: It targets code readability: renaming variables/methods, extracting constants, moving duplicated logic into helper methods, inlining small routines, or reordering statements for cohesion. <!--SR:!2028-09-06,859,441!2027-11-10,600,421-->
    - code refactoring / high-level ::@:: It aims at architectural improvement: replacing unsafe idioms with safer constructs, clarifying ambiguous logic, optimizing performance hotspots, and applying design patterns where appropriate. <p> They are often not well-supported by tools but are much more _important_. <!--SR:!2028-07-01,801,441!2028-08-16,838,441-->
    - code refactoring / IDE support ::@:: IDE support \(e.g. Eclipse, IntelliJ IDEA, Visual Studio\) offers automated renaming, extraction, inlining, and signature changes; however, high-level refactoring, while more important, still requires manual judgment. <!--SR:!2028-06-09,779,441!2028-06-18,788,441-->
    - code refactoring / examples ::@:: For example, refactoring a "_god_ class" into several classes by looking for "_natural_ homes" for each functionality: <p> 1. Identify clusters of related attributes and operations (e.g., `AddItem`, `CheckOutItem`). <br/> 2. Move these groups into cohesive classes (e.g., `Catalog`, `Person`) to reduce cross-cutting concerns. <br/> 3. Replace transient associations with explicit attribute and method arguments, thereby clarifying data ownership and lifecycle. <!--SR:!2027-11-18,607,421!2028-07-10,807,441-->
    - code refactoring / refactoring plan ::@:: Assuming you have enough time: <p> 1. First, write unit tests that capture the current external behavior of the existing system. <br/> 2. Refactor the code base to remove obvious smells (duplicate logic, magic numbers) while preserving functionality. <br/> 3. Finally, add the new feature incrementally, verifying against the established test suite. <!--SR:!2028-07-27,824,441!2028-06-22,792,441-->
    - code refactoring / timing ::@:: Ideally performed continuously during development—like how unit tests are written—to maintain a clean codebase that supports rapid feature addition. <!--SR:!2028-08-26,848,441!2028-06-13,780,441-->
        - code refactoring / timing / late vs. early ::@:: Late-project refactoring is risky because it can introduce regressions and delays delivery; early investment pays off with higher developer morale and lower maintenance costs (ROI estimates up to 500%). <!--SR:!2028-07-05,802,441!2028-09-13,866,441-->
    - code refactoring / effort ::@:: Although refactoring incurs _upfront_ effort, it pays dividends in reduced defect rates, easier feature integration, and higher team productivity. The _overall_ effort becomes lower. <!--SR:!2028-07-03,803,441!2028-07-18,818,441-->
    - code refactoring / culture ::@:: Adopt a culture of continuous improvement: write tests first, refactor as you go, and review code regularly to keep the system maintainable. <!--SR:!2028-09-16,869,441!2028-07-05,805,441-->
- quiz: [quiz 10](questions/quiz%2010.md)
- defensive programming
    - defensive programming / principles ::@:: avoiding bugs before they are written, failing fast to make bugs observable, making bugs impossible by design; debugging is _last resort_ <!--SR:!2028-09-14,867,441!2028-06-05,775,441-->
    - defensive programming / making bugs impossible ::@:: discipline, language guarantees, self-imposed restrictions, well-tested protocols or libraries <!--SR:!2028-07-05,805,441!2028-08-02,830,441-->
        - defensive programming / making bugs impossible / language guarantees ::@:: Treat the language as a safety net: Java, for instance, prevents memory-overwrite bugs by using managed arrays and bounds checks. <!--SR:!2028-07-06,806,441!2028-08-09,837,441-->
        - defensive programming / making bugs impossible / well-tested protocols or libraries ::@:: Rely on well-tested protocols or libraries to guarantee correctness—TCP/IP guarantees packet order; Java `BigInteger` throws on overflow instead of silently wrapping. <!--SR:!2028-07-22,822,441!2028-06-03,773,441-->
        - defensive programming / making bugs impossible / self-imposed restrictions ::@:: Adopt self-imposed conventions that eliminate whole classes of defects, e.g.: <p> - hierarchical locking eliminates deadlocks <br/> - banning recursion removes infinite-recursion stack overflows <br/> - immutable collections guarantee behavioral equality across threads <!--SR:!2028-07-10,807,441!2027-03-25,408,401-->
        - defensive programming / making bugs impossible / discipline ::@:: Discipline is essential; once you "make it impossible", you must keep the rules in force—forgetting a lock order can re-introduce a deadlock you thought was gone. <!--SR:!2028-08-04,832,441!2028-09-13,866,441-->
    - defensive programming / avoiding bugs ::@:: simple and modular, think before code <!--SR:!2028-06-07,777,441!2028-07-25,825,441-->
        - defensive programming / avoiding bugs / think before code ::@:: Think first: plan the data flow and error handling, then code. "If you're writing lots of trivial bugs, you're also probably creating hard-to-track ones." <!--SR:!2028-07-07,807,441!2028-08-26,848,441-->
        - defensive programming / avoiding bugs / don'ts ::@:: Don't rely on the compiler to catch everything—especially in concurrency or time-sensitive systems where race conditions can slip through. Don't rely on debugging, especially when deadlines are tight. <!--SR:!2028-06-18,785,441!2028-09-05,858,441-->
        - defensive programming / avoiding bugs / simple and modular ::@:: Keep code simple and modular with well-documented specs; a flat monolith is harder to reason about than a collection of well-encapsulated modules. <!--SR:!2028-08-21,843,441!2028-08-03,831,441-->
    - defensive programming / failing fast ::@:: Use assertions to capture invariants as soon as they are violated: `assert(i < a.length): "Value not found in a[]"` aborts the program right where the assumption fails. <p> Insert precondition checks and consistency checks early; if a check fails, halt execution rather than letting the error propagate. <!--SR:!2028-08-13,841,441!2028-06-25,795,441-->
    - defensive programming / bug observability ::@:: A loop to find  `k` that assumes `k` is present in an array \(`while(true)`\) will throw an out-of-bounds exception if the guarantee is broken—this makes the failure obvious. <p> Making the loop "safe" by adding `i < a.length` hides the root cause: you no longer know whether `k` was actually missing or whether another bug caused it. Adding an assertion \(`assert(i < a.length): "Value not found in a[]"`\) restores visibility and documents the invariant, turning silent failures into explicit errors. <!--SR:!2027-09-14,558,421!2027-05-27,440,401-->
- [debugging](../../../../general/debugging.md) ::@:: It is the process of finding the root cause, workarounds, and possible fixes for bugs. <!--SR:!2028-08-22,844,441!2028-07-12,809,441-->
    - debugging / "the first bug" ::@:: The first recorded "bug" was a moth stuck in a relay on the Harvard Mark 1 computer \(1947\); it shows how small hardware errors can cascade into system failures. <!--SR:!2028-07-09,809,441!2028-06-18,788,441-->
    - debugging / localization ::@:: binary-search debugging, modularity, etc. <!--SR:!2028-08-28,850,441!2028-07-10,810,441-->
        - debugging / localization / modularity ::@:: Modularity allows one to add or remove modules one-by-one and locate the module the bug appears in. It also helps with reasoning, as you can easily inspect intermediate values across interfaces between modules. <!--SR:!2028-07-08,808,441!2028-07-15,815,441-->
        - debugging / localization / binary-search debugging ::@:: Binary-search debugging helps isolate faults quickly: divide the code into halves, test each half, repeat until you find the offending segment. <!--SR:!2028-06-16,786,441!2028-06-21,791,441-->
    - debugging / techniques ::@:: common mistakes, exclusion, stale binaries <!--SR:!2028-06-26,796,441!2028-06-01,768,441-->
    - debugging / exclusion ::@:: Start by asking "where can't it be?"—e.g., a typo in an identifier will never affect runtime logic, but a swapped argument order will. <!--SR:!2028-07-30,827,441!2028-06-24,794,441-->
    - debugging / common mistakes ::@:: Look for common mistakes: reversed arguments (`Collection.copy(src, dest)`), `==` vs. `.equals()`, uninitialized variables, deep vs. shallow copy errors. <!--SR:!2028-06-30,800,441!2028-09-12,865,441-->
    - debugging / stale binaries ::@:: Always recompile and verify you are debugging the current source; stale binaries can mislead. <!--SR:!2028-08-02,830,441!2028-06-19,789,441-->
- assertion
    - assertion / production ::@:: The goal of placing assertions in production: to stop execution as close to the defect as possible; a debugger will stop at the check, and you can explore nearby only to locate the problem. <!--SR:!2028-08-13,841,441!2028-08-18,840,441-->
        - assertion / production / inclusion ::@:: Production inclusion depends on context: if a failure would corrupt data, abort immediately; if the error is benign, you might allow continued operation with a warning. <!--SR:!2028-06-20,790,441!2028-08-21,843,441-->
- [regression testing](../../../../general/regression%20testing.md) ::@:: It is re-running functional and non-functional tests to ensure that previously developed and tested software still performs as expected after a change. If not, that would be called a _regression_. <!--SR:!2028-06-21,791,441!2028-09-07,860,441-->
    - regression testing / workflow ::@:: After finding a bug \(but before fixing\), add a test that reproduces it \(with _triggering_ input and _correct_ output\), fix it, and run the full suite to verify the fix. Thereafter, rerunning the full suite guards against regressions. <p> This can generate _good tests_ and protect against _bug reintroduction_. <!--SR:!fsrs,2028-11-02T04:41:44.047Z,880,880.19553397,1,2,8,0,0,2026-06-06T04:41:44.047Z!fsrs,2028-11-07T04:50:59.163Z,885,885.20123534,1,2,8,0,0,2026-06-06T04:50:59.163Z-->
    - regression testing / benefits ::@:: Frequent regression testing cycles catch newly introduced bugs early and build confidence in the code base. <!--SR:!2028-07-31,828,441!2028-06-17,787,441-->
    - regression testing / automation ::@:: Regression suites can be automated to run after each build, catching side effects early in the development cycle. <!--SR:!fsrs,2028-11-04T04:27:30.261Z,882,882.03643348,1,2,8,0,0,2026-06-06T04:27:30.261Z!fsrs,2028-11-05T03:53:30.219Z,883,883.42293105,1,2,8,0,0,2026-06-06T03:53:30.219Z-->
    - regression testing / maintenance ::@:: Keep tests focused on _public behavior_. Keep them _concise_: remove redundant or obsolete tests to reduce noise and regression testing time.  <p> Use version control tags or snapshots to compare regression results across releases. This helps identify subtle regressions. <!--SR:!2028-06-29,799,441!2028-06-17,787,441-->
- debugging
    - debugging / vs. testing ::@:: The latter reveals a problem exist. The former further pinpoints its location and cause. <!--SR:!2028-07-27,824,441!2028-07-02,802,441-->
    - debugging / occurrences ::@:: Typical industry defect rate ≈ 10 bugs per 1,000 lines; many surface only after integration or from real user reports. <!--SR:!2028-07-01,801,441!2028-07-29,826,441-->
    - debugging / steps ::@:: (1) clarify the symptom, (2) reproduce it deterministically and create a test case, (3) debug to find root cause and fix, (4) re-run all tests. <!--SR:!2028-06-26,796,441!2028-07-22,819,441-->
    - debugging / getting unstuck ::@:: When debugging fails, consider whether external assumptions have changed (OS updates, disk space), document the system anew, seek help from peers \(see your own blind spots\), or walk away \(prefer efficiency over latency\). <!--SR:!2027-05-04,417,401!2028-06-17,787,441-->
- [configuration management](../../../../general/configuration%20management.md) \(CM\) ::@:: It is a management process for establishing and maintaining consistency of a product's performance, functional, and physical attributes with its requirements, design, and operational information throughout its life. <!--SR:!2028-07-10,810,441!2028-06-15,785,441-->
    - configuration management / simple definition ::@:: It manages, controls, and monitor _changes_ to lifecycle _artifacts_, so that cost-effective or urgent changes are prioritized and changes are traceable. <!--SR:!2028-08-19,841,441!2028-06-10,780,441-->
    - configuration management / components ::@:: change management, version management, system building, release management <!--SR:!2028-08-31,853,441!2028-07-01,801,441-->
- [change management](../../../../general/change%20management%20(engineering).md) \(CM\) ::@:: It in systems engineering is the process of requesting, determining attainability, planning, implementing, and evaluating of changes to a system. Its main goals are to support the processing and traceability of changes to an interconnected set of factors. <!--SR:!2028-05-28,767,441!2028-06-23,793,441-->
    - change management / simple definition ::@:: It ensues system evolution is _managed_. <!--SR:!2028-07-13,813,441!2028-08-30,852,441-->
    - change management / configuration items ::@:: They are artifacts for which we want to control changes: datadata, documents, plans, procedures, programs, specifications, etc. <!--SR:!2028-06-24,794,441!2028-07-07,804,441-->
    - change management / activities ::@:: It supports many activities: audit, control, identify, report, support, etc. <!--SR:!2028-08-09,837,441!2028-07-09,806,441-->
    - change management / software library ::@:: To support change management, the library provides facilities to store, label, and identify versions, and tracks status of configuration items. <!--SR:!2028-09-18,871,441!2028-06-15,785,441-->
        - change management / software library / hierarchy ::@:: \(local\) <br/> - developer's workspace: everyday development; check-in/check-out configuration items to/from master directory <br/> - master directory: stores and tracks promotions for other developers; after software QA, they are uploaded to software repository <br/> - software repository: stores and tracks releases for users <br/> \(remote\) <!--SR:!2028-08-30,852,441!2027-10-27,588,421-->
- [change control](../../../../general/change%20control.md) ::@:: Within quality management systems (QMS) and information technology (IT) systems, it is a process—either formal or informal—used to ensure that changes to a product or system are introduced in a controlled and coordinated manner. <!--SR:!2028-08-07,835,441!2028-08-08,836,441-->
    - change control / baseline ::@:: It is a snapshot of the system; any modification must pass review before becoming part of the baseline. <p> \(__this course__: It may also refer to a time/phase after which any changes must be _formalized_ and _controlled_.\) <!--SR:!2028-07-08,805,441!2028-08-12,840,441-->
        - change control / baseline / addition ::@:: To add configuration items, it needs to pass a set of _formal_ review procedures, usually at a _milestone_. Then it becomes part of the software library and is checked-in to the master directory. <!--SR:!2028-06-23,790,441!2028-07-06,806,441-->
        - change control / baseline / modification ::@:: To modify configuration items, the configuration item to replace the old one needs to pass a set of _formal_ review procedures, similar to addition. _Version management_ is needed. <!--SR:!2028-06-16,786,441!2028-09-02,855,441-->
    - change control / simple definition ::@:: It is a \(__this course__: _formal_\) process to make changes to a project. <!--SR:!2028-08-10,838,441!2028-08-08,836,441-->
    - change control / workflow ::@:: request → evaluate → implement & quality assurance → promote & release <!--SR:!2028-08-07,835,441!2027-11-11,601,421-->
        - change control / workflow / request ::@:: user \(external request\) or developer \(internal request\) submits change request <!--SR:!2028-06-08,778,441!2028-08-16,844,441-->
        - change control / workflow / evaluate ::@:: authority assesses merit, cost, impact; may queue, approve, or deny <!--SR:!2028-06-27,797,441!2028-07-07,807,441-->
        - change control / workflow / implement & quality assurance ::@:: item is checked out, modified, then checked in after QA; this establishes a new _baseline_ for further QA and testing <!--SR:!2028-08-29,851,441!2028-06-14,784,441-->
        - change control / workflow / promote & release ::@:: approved changes are released to developers \(promotion\); and users \(release\) after auditing all changes again <!--SR:!2028-07-05,805,441!2028-08-15,837,441-->
    - change control / audits ::@:: They verify that each step of the change process was followed correctly; usually performed by a Quality Assurance team. <p> This is done by a QA group if there is one in the organization. <!--SR:!2028-06-30,797,441!2028-07-11,811,441-->
    - change control / status reports ::@:: They keep all stakeholders informed about who made which changes and why—critical for coordination, accountability, and governance. <!--SR:!2028-09-15,868,441!2028-06-28,798,441-->
- [version control](../../../../general/version%20control.md) ::@:: It is the software engineering practice of controlling, organizing, and tracking different versions in history of computer files; primarily source code text files, but generally any type of file. <!--SR:!2028-06-29,796,441!2028-09-09,862,441-->
    - version control / names ::@:: revision control, source control, source code management \(__this course__: use _version management_\) <!--SR:!2028-09-04,857,441!2028-08-14,842,441-->
    - version control / concepts ::@:: branch, codeline, variant, version, evolution graph, etc. <!--SR:!2028-08-13,841,441!2028-07-29,826,441-->
        - version control / concepts / codeline ::@:: It is a linear history of an item where every new revision directly supersedes its predecessor; think of it as the "main" trunk that evolves over time with each commit creating a newer version. <p> There is a separate codeline for each branch. <!--SR:!2028-08-15,837,441!2028-08-16,844,441-->
        - version control / concepts / version ::@:: It is a specific, immutable snapshot of a configuration item (e.g., `v2.1.4`); once created it never changes, and all modifications produce a distinct new version rather than overwriting the old one. <!--SR:!2028-07-14,814,441!2027-07-16,509,421-->
        - version control / concepts / branch ::@:: It is a diverging path off the main codeline that allows _parallel_  or experimentation; branches can be merged back later, enabling isolated feature work without disrupting the stable trunk. <!--SR:!2028-06-29,799,441!2028-07-12,812,441-->
        - version control / concepts / variant ::@:: It is a _co-existing_ configuration of an item tailored for different environments or use cases (e.g., Windows builds vs. Linux builds), each variant may follow its own codeline and versioning scheme while sharing common core code. <!--SR:!2028-08-25,847,441!2028-06-13,783,441-->
        - version control / concepts / evolution graph ::@:: It visualizes the history: nodes represent versions, edges indicate derivations or merges. <!--SR:!2028-07-07,804,441!2028-06-22,792,441-->
- implementation
    - implementation / summary ::@:: Implement classes (operations) in modules, then group modules into subsystems. Integrate all subsystems into a final system and assign executable modules to processing nodes (in distributed contexts). <!--SR:!2028-09-09,862,441!2028-07-26,826,441-->
    - implementation / quality ::@:: It depends on _continuous improvement_ via defensive programming, rigorous code review, refactoring practices, effective debugging, and robust configuration management. <!--SR:!2028-08-25,847,441!2027-11-06,602,421-->
- quiz: [quiz 11](questions/quiz%2011.md)
- [questions § week 6 pre-lecture](questions/index.md#week%206%20pre-lecture)

## week 6 lecture 1

- datetime: 2025-10-08T12:30:00+08:00/2025-10-08T14:20:00+08:00, PT1H50M
- topic: software development; project risks; project planning; software development process; agile; unified process; requirements capture; domain model; modeling classes; modeling associations; modeling attributes; use case model; actor; use case diagram
- [UML](UML.md)
    - [§ common mistakes](UML.md#common%20mistakes)
    - [§ common mistakes: use case scope](UML.md#common%20mistakes%20use%20case%20scope)
    - [§ common mistakes: misusing use case generalization](UML.md#common%20mistakes%20misusing%20use%20case%20generalization)
- [§ week 3 pre-lecture](#week%203%20pre-lecture)
- [§ week 4 pre-lecture](#week%204%20pre-lecture)
- [questions § week 6 lecture 1](questions/index.md#week%206%20lecture%201)

## week 6 lab 1

- datetime: 2025-10-09T18:00:00+08:00/2025-10-09T19:50:00+08:00, PT1H50M
- topic: Git; GitHub
- COMP 3111H
    - COMP 3111H / lab 5 ::@:: team development on GitHub <!--SR:!2028-07-23,823,441!2028-09-05,858,441-->
        - COMP 3111H / lab 5 / summary ::@:: The lab lets teams practice real-world collaboration using GitHub: create a team repo, clone it locally, experiment with branching, submit pull requests (PRs), and review code. <!--SR:!2027-09-04,551,421!2028-07-17,814,441-->
        - COMP 3111H / lab 5 / GitHub import ::@:: One designated person (ideally the leader) imports the project's GitHub repo as a new "Lab 5" repo to keep it separate from the main project. <!--SR:!2028-06-28,795,441!2028-06-19,789,441-->
        - COMP 3111H / lab 5 / clone ::@:: Every member clones the newly created team repo onto their machine: `git clone <repo-url>`. Alternatively, you may use command line or IntelliJ's VCS integration; consistency is key so that all branches are tracked correctly. <!--SR:!2028-06-04,774,441!2028-07-15,812,441-->
        - COMP 3111H / lab 5 / new branch ::@:: Create a new branch: `git checkout -b <feature-name>`. It automatically switches to it. <!--SR:!2028-08-16,844,441!2028-08-19,841,441-->
        - COMP 3111H / lab 5 / commit ::@:: Edit files, stage (`git add .`), and commit (`git commit -m "..."`). <!--SR:!2028-06-26,793,441!2028-07-11,808,441-->
        - COMP 3111H / lab 5 / push ::@:: Push the branch to GitHub: `git push --set-upstream origin <feature-name>`. <!--SR:!2028-07-31,828,441!2028-09-08,861,441-->
        - COMP 3111H / lab 5 / GitHub pull requests \(PRs\) ::@:: 1. On GitHub, click "New pull request" and choose your feature branch against `main`. <br/> 2. Fill in a descriptive title and optional checklist or template. <br/> 3. Add assignee\(s\) and reviewers (e.g., teammates, TA). <br/> 4. Submit the PR; the reviewer(s) will comment, approve, or request changes. <br/> 5. Once approved, merge into `main` (either via "Merge pull request" button or command line). <!--SR:!2027-09-03,550,421!2028-08-06,834,441-->
        - COMP 3111H / lab 5 / GitHub issues ::@:: Write an issue before starting a branch: "Issue \#1 — server-connection feature". Name the corresponding branch, e.g. `issue-1_server-connection`. Link PRs to issues; GitHub will auto-close the issue when the PR is merged. <!--SR:!2028-08-20,842,441!2028-08-26,848,441-->
        - COMP 3111H / lab 5 / GitHub projects ::@:: Use GitHub's Project board to track tasks, assign labels, and move cards through columns (e.g., "To Do → In Progress → Done"). This visual aid keeps everyone aware of ongoing work and deadlines. <!--SR:!2028-06-29,799,441!2028-06-26,796,441-->
        - COMP 3111H / lab 5 / GitHub templates ::@:: Create markdown templates in the `.github/ISSUE_TEMPLATE` and `.github/PULL_REQUEST_TEMPLATE` folders. Templates standardise information (e.g., steps to reproduce, test coverage) and reduce review overhead. <!--SR:!2028-07-02,802,441!2028-08-01,829,441-->
        - COMP 3111H / lab 5 / GitHub network ::@:: The "Network" view shows how branches diverge and merge, helping you spot conflicts or orphaned commits early. <!--SR:!2028-08-14,842,441!2028-08-04,832,441-->
        - COMP 3111H / lab 5 / GitHub wiki ::@:: Use the repository Wiki to maintain design docs, setup guides, or any shared knowledge that evolves during the course. <!--SR:!2028-08-31,853,441!2028-08-01,829,441-->
        - COMP 3111H / lab 5 / GitHub Actions ::@:: Configure actions in `.github/workflows/`, e.g. run tests on every PR (`push` and `pull_request`), auto-deploy a staging environment after merging into `main`, etc. Actions keep code quality high by catching bugs before they hit the main branch. <!--SR:!2028-08-15,843,441!2027-11-19,608,421-->
- assignment: [lab 5](assignments/lab%205/index.md)

## week 7 pre-lecture

- topic: testing; test design; basis path testing
- __Course objectives__
    - Grasp why testing is essential for software quality.
    - Identify three fundamental test case types (equivalence, boundary, random) and how to generate them.
    - Understand component-level vs system-level testing principles.
    - Learn practical strategies for designing unit, integration, and system tests.
- unified process
    - unified process / testing ::@:: Testing happens throughout the 4 phases of UP: inception → elaboration → construction → transition. <p> It is more emphasized during the middle two phases: elaboration and construction. <!--SR:!fsrs,2028-11-24T04:49:46.245Z,902,901.72057262,1,2,8,0,0,2026-06-06T04:49:46.245Z!2028-11-29,928,460-->
        - unified process / testing / inception ::@:: Set up initial test strategy; focus on early architecture validation. <!--SR:!fsrs,2028-11-19T05:17:22.011Z,897,896.5430528,1,2,8,0,0,2026-06-06T05:17:22.011Z!2028-11-21,921,460-->
        - unified process / testing / elaboration ::@:: Run executable architectural baseline tests to confirm core design choices. <!--SR:!2028-11-11,912,460!2028-11-05,906,458-->
        - unified process / testing / construction ::@:: Perform heavy _integration/system testing_ for each incremental build. <!--SR:!2028-10-05,878,460!2028-11-03,905,460-->
        - unified process / testing / transition ::@:: Emphasize _defect correction_ and _regression testing_; reuse existing cases as regressions. <!--SR:!2028-11-29,927,458!2028-09-25,868,458-->
        - unified process / testing / test cases ::@:: Remove obsolete test cases. Refine some test cases into regression test cases. Add new test cases for each new build. <!--SR:!fsrs,2028-11-19T03:47:16.014Z,897,896.5430528,1,2,8,0,0,2026-06-06T03:47:16.014Z!fsrs,2028-11-17T03:53:33.008Z,895,895.25311202,1,2,8,0,0,2026-06-06T03:53:33.008Z-->
- [software testing](../../../../general/software%20testing.md) ::@:: It is the act of checking whether software satisfies expectations. <!--SR:!2028-11-14,915,460!fsrs,2028-11-22T04:24:51.190Z,900,900.11593116,1,2,8,0,0,2026-06-06T04:24:51.190Z-->
    - software testing / failures ::@:: Skipping testing can lead to \(catastrophic\) failures: Mars polar lander crash, Vancouver Stock Exchange, rocket self-destruct, etc. <!--SR:!fsrs,2028-11-21T04:48:33.613Z,899,898.50319017,1,2,8,0,0,2026-06-06T04:48:33.613Z!fsrs,2028-11-17T03:30:38.776Z,895,894.88971557,1,2,8,0,0,2026-06-06T03:30:38.776Z-->
        - software testing / failures / rocket self-destruct ::@:: Ariane 5 rocket: 16-bit conversion error, disabled exception handler, crashed program, exploded rocket → 1 billion USD loss <!--SR:!2028-10-02,875,458!fsrs,2028-11-25T05:03:48.609Z,903,903.31724925,1,2,8,0,0,2026-06-06T05:03:48.609Z-->
        - software testing / failures / Mars polar lander crash ::@:: sensor logic bug caused premature engine shutdown 130 feet above the surface → 120 million USD loss <!--SR:!fsrs,2028-11-25T04:27:23.008Z,903,903.31724925,1,2,8,0,0,2026-06-06T04:27:23.008Z!2028-09-30,873,460-->
        - software testing / failures / Vancouver Stock Exchange ::@:: truncation instead of rounding led to a drastic index drop in the long-term due to repeated truncation; illustrates subtle software bugs can have huge economic impact <!--SR:!2028-10-02,875,458!fsrs,2028-11-21T04:24:51.922Z,899,898.50319017,1,2,8,0,0,2026-06-06T04:24:51.922Z-->
    - software testing / goals ::@:: Find discrepancies between _expected_ and _actual_ behavior, e.g. finding bugs. <p> There are 2 aspects: _validation_ and _verification_. <!--SR:!2028-09-23,866,458!2028-09-29,872,460-->
        - software testing / goals / validation ::@:: Does the product meet user requirements? Perform _acceptance tests_. <!--SR:!fsrs,2028-11-22T03:28:49.977Z,900,900.11593116,1,2,8,0,0,2026-06-06T03:28:49.977Z!2028-09-28,871,458-->
        - software testing / goals / verification ::@:: Is the implementation correct? Most _unit/integration tests_ focus here. <!--SR:!fsrs,2028-11-22T03:15:00.108Z,900,900.11593116,1,2,8,0,0,2026-06-06T03:15:00.108Z!fsrs,2028-11-24T03:53:37.686Z,902,901.72057262,1,2,8,0,0,2026-06-06T03:53:37.686Z-->
    - software testing / non-goals ::@:: It cannot show the _absence_ of software errors, e.g. ensuring no bugs. <!--SR:!2028-10-09,882,460!2028-11-14,913,458-->
    - software testing / constraints ::@:: Exhaustive testing is infeasible; sometimes, a trillion runs would be required for a small example. <p> Further, testing is inherently destructive — you deliberately try to make the system fail, but developers often lack incentive to test their own code because they do not want to make it fail. <!--SR:!2028-02-27,673,438!2028-11-12,912,458-->
    - software testing / planning ::@:: It consists of a _testing strategy_ \(what? how? coverage?\), _schedule_ \(when\), and resource estimate \(human, system, etc.\). <!--SR:!2028-11-07,908,458!fsrs,2028-11-24T05:19:18.763Z,902,901.72057262,1,2,8,0,0,2026-06-06T05:19:18.763Z-->
        - software testing / planning / goals ::@:: Without planning, attempting all inputs (e.g., $1 \le x,y,z \le 10\,000$) is impossible. A well-designed test suite balances _coverage_ against _cost_. It should be _small enough_ to _finish quickly_, but also _large enough_ to properly _validate and verify_ the software. <!-- Up to 40% of project effort can be spent on testing; planning saves time and money. --> <!--SR:!fsrs,2028-11-17T03:53:42.583Z,895,894.88971557,1,2,8,0,0,2026-06-06T03:53:42.583Z!2028-02-09,676,440-->
    - software testing / input partitioning ::@:: An important aspect of test planning is to partition all possible valid and invalid inputs. 3 important concepts: _ideal partitioning_, _execution equivalence_, and _revealing subdomains_. <!--SR:!2028-11-02,904,460!fsrs,2028-11-16T03:30:55.276Z,894,893.61545649,1,2,8,0,0,2026-06-06T03:30:55.276Z-->
        - software testing / input partitioning / ideal partitioning ::@:: Split inputs into equivalence classes where the program has the _same behavior_. <p> However, this requires a precise definition of "_same behavior_" to be translated into practice. <!--SR:!2028-09-27,870,458!2028-10-01,874,460-->
        - software testing / input partitioning / execution equivalence ::@:: A _naive_ definition of "_same behavior_". Inputs are equivalent if the program _takes the same sequence of steps_. <p> However, it is highly dependent on the actual implementation \(as we are considering the _steps_ a program takes\), which may be buggy itself. <!--SR:!2028-09-24,867,460!2028-09-26,869,458-->
        - software testing / input partitioning / revealing subdomains ::@:: A _better_ definition of "_same behavior_". Inputs are equivalent if the program _either_ runs correctly _or_ incorrectly on all of them. <p> A _subdomain_ is a _subset_ of the set of all possible inputs. It is _revealing_ for a particular error _E_ if inputs in the subdomain are equivalent \(using the above definition\) and if the program has error _E_, it is revealed by testing. <p> This improves upon _execution equivalence_ by relying _less_ on the actual implementation. <!--SR:!fsrs,2028-11-22T03:58:40.105Z,900,900.11593116,1,2,8,0,0,2026-06-06T03:58:40.105Z!fsrs,2028-11-19T04:24:48.018Z,897,896.5430528,1,2,8,0,0,2026-06-06T04:24:48.018Z-->
        - software testing / input partitioning / heuristics ::@:: Use _program-dependent_ information (compiler diagnostics, control flow, data structures). Combine with _program-independent_ cues (algorithms, domain knowledge, specifications). _Multiple heuristics_ are combined in practice, e.g. mixing execution equivalence and revealing subdomains. <p> A good heuristic yields _few subdomains_ yet _high probability_ of revealing errors \(in some class of errors _E_\). <!--SR:!2027-11-25,607,438!2028-02-12,661,438-->
- [test case](../../../../general/test%20case%20(software).md) ::@:: It is a specification of the inputs, execution conditions, testing procedure, and expected results that define a single test to be executed to achieve a particular software testing objective, such as to exercise a particular program path or to verify compliance with a specific requirement. <!--SR:!2027-12-25,632,438!2028-01-30,666,438-->
    - test case / properties ::@:: what to test, what conditions, how to test, expected result <!--SR:!2028-11-02,903,458!fsrs,2028-11-24T03:53:33.469Z,902,901.72057262,1,2,8,0,0,2026-06-06T03:53:33.469Z-->
    - test case / simple definition ::@:: It is one way to test the system: <p> 1. Select input data or configuration. <br/> 2. Specify the expected outcome (including error codes). <br/> 3. Execute and record actual result. <br/> 4. Compare against expectation. <!--SR:!2028-10-06,879,460!2028-10-06,879,460-->
    - test case / taxonomy ::@:: black-box testing, regression testing \(mix\), white-box testing <!--SR:!fsrs,2028-11-19T05:17:22.776Z,897,896.88235005,1,2,8,0,0,2026-06-06T05:17:22.776Z!2028-10-05,878,460-->
        - test case / taxonomy / white-box ::@:: "_Testing-in-the-small_": Uses internal knowledge; verifies component logic, requires source code. <!--SR:!fsrs,2028-11-21T05:19:16.711Z,899,898.50319017,1,2,8,0,0,2026-06-06T05:19:16.711Z!2028-11-03,904,458-->
        - test case / taxonomy / black-box ::@:: "_Testing-in-the-large_": Tests based on specification; no source access needed. <!--SR:!2028-10-13,886,460!fsrs,2028-11-21T05:19:26.081Z,899,898.50319017,1,2,8,0,0,2026-06-06T05:19:26.081Z-->
        - test case / taxonomy / regression ::@:: Re-tests after _changes_ to ensure _no new defects appear_; mixes white and black box techniques, with more emphasized on white box. <!--SR:!fsrs,2028-11-17T04:24:52.597Z,895,894.88971557,1,2,8,0,0,2026-06-06T04:24:52.597Z!2028-11-06,907,458-->
    - test case / documentation ::@:: recommended fields: name, description → target component, target operation → test type, test value\(s\) → verification \(expected result\), notes on verification <p> It takes a lot of time and effort to generate these information!! <!--SR:!2028-01-23,655,438!2028-01-15,648,438-->
        - test case / documentation / test type ::@:: black/white box; valid/invalid input/output; etc. <!--SR:!fsrs,2028-11-19T05:20:22.190Z,897,896.88235005,1,2,8,0,0,2026-06-06T05:20:22.190Z!2028-09-17,860,458-->
- [white-box testing](../../../../general/white-box%20testing.md) ::@:: It is a method of software testing that tests internal structures or workings of an application, as opposed to its functionality (i.e. black-box testing). <!--SR:!2028-10-01,874,458!fsrs,2028-11-21T05:20:25.929Z,899,898.50319017,1,2,8,0,0,2026-06-06T05:20:25.929Z-->
    - white-box testing / strategies ::@:: basis path testing, condition testing, data flow testing, loop testing, etc. <!--SR:!fsrs,2028-11-25T04:56:08.717Z,903,903.31724925,1,2,8,0,0,2026-06-06T04:56:08.717Z!fsrs,2028-11-24T03:47:25.047Z,902,901.72057262,1,2,8,0,0,2026-06-06T03:47:25.047Z-->
        - white-box testing / strategies / basis path testing ::@:: Cover every _independent path_ at least once. <!--SR:!fsrs,2028-11-25T03:30:39.503Z,903,903.31724925,1,2,8,0,0,2026-06-06T03:30:39.503Z!2028-11-26,925,460-->
        - white-box testing / strategies / condition testing ::@:: Exercise each _decision_'s true/false branches. <!--SR:!2028-10-31,902,460!2028-11-09,909,458-->
        - white-box testing / strategies / loop testing ::@:: Hit loop _boundaries_ \(e.g. starting values, ending values\) and _interior_ iterations. <!--SR:!fsrs,2028-11-16T04:41:49.832Z,894,893.61545649,1,2,8,0,0,2026-06-06T04:41:49.832Z!2028-11-09,910,458-->
        - white-box testing / strategies / data flow testing ::@:: Ensure all internal data structures are validated. <!--SR:!2028-12-03,931,460!2028-10-23,894,458-->
- [basis path testing](../../../../general/basis%20path%20testing.md) ::@:: It is a white box method for designing test cases. The method analyzes the control-flow graph of a program to find a set of linearly independent paths of execution. <!--SR:!2028-09-20,863,458!2028-11-04,905,458-->
    - basis path testing / motivation ::@:: Running every statement is insufficient. Some errors only appear when a particular branch is _not taken_. <!--SR:!fsrs,2028-11-22T05:20:35.572Z,900,900.11593116,1,2,8,0,0,2026-06-06T05:20:35.572Z!fsrs,2028-11-21T03:15:01.391Z,899,898.50319017,1,2,8,0,0,2026-06-06T03:15:01.391Z-->
    - basis path testing / steps ::@:: 1. Draw the _statement graph_: a node for each statement \(_short-circuiting operators_ are considered multiple statements\), edges for control flow. Label "T" \(true\) and "F" \(false\) for branching. <br/> 2. Draw the _flow graph_: collapse blocks of consecutive statements that are always executed together. <br/> 3. Compute _cyclomatic complexity_ $V(G)$ via any of formulas below. <br/> 4. Identify a _basis set_ consisting of _at most_ $V(G)$ _independent paths_; the basis paths should traverse all _edges_ \(not all _nodes_\), and each path must traverse at least _one new edge_. <br/> 5. Create test cases that exercise each path; guarantee every statement runs at least once. <!--SR:!2027-12-24,631,440!fsrs,2030-12-09T00:00:00.000Z,1460,1460.46026267,1,2,9,0,0,2026-12-10T00:00:00.000Z-->
- [control-flow graph](../../../../general/control-flow%20graph.md) \(CFG\) ::@:: It is a representation, using graph notation, of all paths that might be traversed through a function during its execution. <!--SR:!2028-09-30,873,460!fsrs,2028-11-22T04:05:07.063Z,900,900.11593116,1,2,8,0,0,2026-06-06T04:05:07.063Z-->
    - control-flow graph / definition ::@:: It is the directed graph of the basic blocks of the function (the nodes of the graph) and the control flow between them (the edges of the graph). <!--SR:!fsrs,2028-11-22T04:56:08.086Z,900,900.11593116,1,2,8,0,0,2026-06-06T04:56:08.086Z!2028-09-28,871,458-->
    - control-flow graph / basic block ::@:: It is a straight-line code sequence with no branches in except to the entry and no branches out except at the exit. <!--SR:!fsrs,2028-11-17T03:47:26.421Z,895,895.25311202,1,2,8,0,0,2026-06-06T03:47:26.421Z!2028-11-10,910,458-->
    - control-flow graph / construction ::@:: First, draw the _statement graph_ _line-by-line_, including _starting_ and _ending_ statements. Use _statement number_. Label "T" \(true\) and "F" \(false\) for branching. Note _short-circuiting operators_ are considered _separate statements_ even if they appear in line. <p> Then, collapse blocks of consecutive statements that are always executed together. These blocks are _basic blocks_. Reassign _flow graph number_. Still label "T" \(true\) and "F" \(false\) for branching. Also, add a _flow graph number_ to _statement number_ mapping \(__this course__: __important__\). <!--SR:!2028-10-07,880,460!2028-11-11,911,458-->
- [cyclomatic complexity](../../../../general/cyclomatic%20complexity.md) ::@:: It is a software metric used to indicate the complexity of a program. It is a quantitative measure of the number of linearly independent paths through a program's source code. It was developed by Thomas J. McCabe, Sr. in 1976. <!--SR:!2028-11-22,921,460!2028-11-30,928,458-->
    - cyclomatic complexity / basis set ::@:: It consists of _at most_ $V(G)$ _independent paths_; the basis paths should traverse all _edges_ \(not all _nodes_\), and each path must traverse at least _one new edge_. <p> It is _not unique_. It is the _minimum_ number of test cases required. <p> \(__this course__: When writing a independent path, use _statement number_, not _flow graph number_.\) <!--SR:!fsrs,2028-11-21T03:35:05.837Z,899,898.50319017,1,2,8,0,0,2026-06-06T03:35:05.837Z!fsrs,2028-11-24T03:47:29.005Z,902,901.72057262,1,2,8,0,0,2026-06-06T03:47:29.005Z-->
    - cyclomatic complexity / formulas ::@:: edges & nodes, decision points, regions <!--SR:!2028-11-13,914,460!2028-09-18,861,458-->
        - cyclomatic complexity / formulas / edges & nodes ::@:: $$E - N + 2P\,,$$ where $E$ is the number of edges, $N$ is the number of nodes, and $P$ is the number of connected components \(CCs\). <p> For a single program \(1 CC\), it simplifies to $E - N + 2$. <!--SR:!2028-02-19,649,438!2028-11-08,909,460-->
        - cyclomatic complexity / formulas / decision points ::@:: $$\pi - s + 2\,,$$ where $\pi$ is the number of _binary_ decision points \(predicates\) and $s$ is the number of exit points. <p> For a single-exit program, it simplifies to $\pi + 1$. <!--SR:!2028-02-24,654,440!2028-11-28,926,458-->
        - cyclomatic complexity / formulas / regions ::@:: Assuming there is a single program \(1 CC\). It is the number of regions partitioned by the flow graph, including the _outside_ "region". <!--SR:!2028-11-05,907,460!fsrs,2028-11-24T05:17:11.672Z,902,901.72057262,1,2,8,0,0,2026-06-06T05:17:11.672Z-->
    - cyclomatic complexity / interpretation ::@:: The value reflects the logical richness of the procedure; _internally_, higher values mean more _testing effort_ or less _maintainability_; _externally_, higher values means less _safety_ \(how likely it is to be error free\). <!--SR:!fsrs,2028-11-17T03:53:31.805Z,895,894.88971557,1,2,8,0,0,2026-06-06T03:53:31.805Z!2028-10-28,899,460-->
        - cyclomatic complexity / interpretation / too high ::@:: If too high \(__this course__: say &gt;10\), then consider additionally strategies: branch reduction, basis path generation, modularization, etc. <!--SR:!fsrs,2028-11-22T04:05:05.065Z,900,900.11593116,1,2,8,0,0,2026-06-06T04:05:05.065Z!fsrs,2028-11-22T03:53:31.306Z,900,900.11593116,1,2,8,0,0,2026-06-06T03:53:31.306Z-->
- basis path testing
    - basis path testing / basis set ::@:: It can be used to prepare test cases that tests _every edge_ at least once \(_not every path_ at least once\). <p> Note that the number of independent paths in a basis set \(hence, the _minimum_ number of necessary test cases\) can be less than $V(G)$ because some paths may overlap in executed statements. <!--SR:!2028-02-19,668,440!2028-11-12,913,460-->
    - basis path testing / scope ::@:: It should _always_ be applied to _critical components_, and ideally should apply to _all components_. <!--SR:!2028-12-02,930,460!2028-10-24,895,458-->
    - basis path testing / benefits ::@:: Every statement executes at least once. Both sides of control flow decisions are taken at least once. All of these are done without enumerating every possible input combination. <p> Thus, it helps uncover defects tied to specific branches or loop conditions. <!--SR:!2028-09-27,870,458!fsrs,2028-11-21T05:19:56.080Z,899,898.50319017,1,2,8,0,0,2026-06-06T05:19:56.080Z-->
    - basis path testing / limitations ::@:: It is _systematic_ but still limited to _control-flow coverage_, not data-space or interaction coverage, thus not _exhaustive_. <!--SR:!2028-10-11,884,460!2028-11-19,919,460-->
- quiz: [quiz 12](questions/quiz%2012.md)
- [questions § week 7 pre-lecture](questions/index.md#week%207%20pre-lecture)

## week 7 lecture 1

- datetime: 2025-10-15T12:30:00+08:00/2025-10-15T14:20:00+08:00, PT1H50M
- topic: use case diagram; use case specification; basic flow; extension point; alternative flow; subflow
- [UML](UML.md)
    - [§ common mistakes](UML.md#common%20mistakes)
    - [§ common mistakes: redundant associations](UML.md#common%20mistakes%20redundant%20associations)
    - [§ common mistakes: IO as actors](UML.md#common%20mistakes%20IO%20as%20actors)
    - [§ common mistakes: nonfunctional requirements as use case](UML.md#common%20mistakes%20nonfunctional%20requirements%20as%20use%20case)
- [§ week 5 pre-lecture](#week%205%20pre-lecture)
- [questions § week 7 lecture 1](questions/index.md#week%207%20lecture%201)

## week 7 lab 1

- datetime: 2025-10-16T18:00:00+08:00/2025-10-16T19:50:00+08:00, PT1H50M
- topic: debugging in IntelliJ IDEA
- COMP 3111H
    - COMP 3111H / lab 6 ::@:: clone → run to see error → set breakpoint → identify bug → fix bug <!--SR:!2028-09-28,871,460!fsrs,2028-11-22T03:47:22.328Z,900,900.11593116,1,2,8,0,0,2026-06-06T03:47:22.328Z-->
        - COMP 3111H / lab 6 / breakpoint ::@:: In IntelliJ IDEA, click in the left gutter to toggle a red dot, marking a breakpoint. <p> Start debugging with "Debug" (`Shift+F9`) so execution pauses at this spot. Use the "Resume Program" button (`F9`) to continue execution until the next breakpoint. <!--SR:!2027-10-26,586,438!fsrs,2028-11-21T05:05:48.057Z,899,898.50319017,1,2,8,0,0,2026-06-06T05:05:48.057Z-->
        - COMP 3111H / lab 6 / code step-through ::@:: Use "Step Over" (`F8`) and "Step Into" (`F7`) to respectively traverse over and into method calls, watching the state evolve line by line. <!--SR:!2028-09-19,862,458!fsrs,2028-11-21T03:58:36.169Z,899,898.50319017,1,2,8,0,0,2026-06-06T03:58:36.169Z-->
        - COMP 3111H / lab 6 / state debugging ::@:: While stopped at a breakpoint, examine the current state in the "Variables" pane. <!--SR:!2028-09-29,872,460!fsrs,2028-11-22T03:47:18.804Z,900,900.11593116,1,2,8,0,0,2026-06-06T03:47:18.804Z-->
        - COMP 3111H / lab 6 / stacktrace ::@:: Trace the call stack to understand why an exception is thrown or a value is incorrect. <!--SR:!fsrs,2028-11-24T03:47:06.251Z,902,901.72057262,1,2,8,0,0,2026-06-06T03:47:06.251Z!fsrs,2028-11-25T04:27:19.488Z,903,903.31724925,1,2,8,0,0,2026-06-06T04:27:19.488Z-->
- assignment: [lab 6](assignments/lab%206/index.md)

## week 8 pre-lecture

- topic: \(none\)
- status: unscheduled
- [questions § week 8 pre-lecture](questions/index.md#week%208%20pre-lecture)

## week 8 lecture 1

- datetime: 2025-10-22T12:30:00+08:00/2025-10-22T14:20:00+08:00, PT1H50M
- topic: use case diagram; non-functional requirement; validation; implementation; defensive programming; code review; refactoring; debugging; configuration management; midterm examination review
- [UML](UML.md)
    - [§ common mistakes](UML.md#common%20mistakes)
    - [§ common mistakes: wrong initiating actors](UML.md#common%20mistakes%20wrong%20initiating%20actors)
    - [§ common mistakes: not using actor generalization](UML.md#common%20mistakes%20not%20using%20actor%20generalization)
    - [§ common mistakes: use case without initiating actors](UML.md#common%20mistakes%20use%20case%20without%20initiating%20actors)
    - [§ common mistakes: missing nonfunctional requirements](UML.md#common%20mistakes%20missing%20nonfunctional%20requirements)
- basis path testing
    - basis path testing / redundant paths ::@:: In practice, redundant paths are added \(i.e. more test cases\) for safety, especially when boundary or error conditions might be missed otherwise. <p> \(__this course__: In examinations, do _not_ add redundant paths when asked for independent paths.\) <!--SR:!2028-10-16,889,460!fsrs,2028-11-25T05:20:07.814Z,903,903.31724925,1,2,8,0,0,2026-06-06T05:20:07.814Z-->
- COMP 3111H
    - COMP 3111H / midterm examination ::@:: The midterm will be a one-hour quiz that tests the basics of software engineering concepts (e.g., use-case diagrams, class diagrams, testing). It is designed to confirm whether you have grasped the fundamental material from the first part of the course; nothing trickier than last year's format. <p> Historically the average score has hovered around 78—79%, so students who attend lectures and study regularly tend to perform well. <!--SR:!2028-11-28,927,460!2028-12-01,929,460-->
        - COMP 3111H / midterm examination / multiple choice questions ::@:: Roughly 10—20% of marks, usually three options per question. These questions will be straightforward and test recognition of concepts \(e.g., "What is a functional requirement?"\). <!--SR:!2028-10-15,888,460!2028-09-28,871,460-->
        - COMP 3111H / midterm examination / short questions ::@:: Questions that ask you to match items or fill in blanks; e.g., map UML symbols to their meanings, list functional vs non-functional requirements. No _precise_ memorization required — just recall the core definitions and relationships. <!--SR:!2028-01-16,649,438!fsrs,2028-11-17T03:53:41.397Z,895,894.88971557,1,2,8,0,0,2026-06-06T03:53:41.397Z-->
        - COMP 3111H / midterm examination / class diagrams ::@:: You may be asked to draw missing parts of a class diagram \(multiplicities, composition/aggregation diamonds\). Pay special attention to "contain" vs "compose"; only composition uses a filled diamond. <!--SR:!2028-11-18,918,458!2028-09-21,864,458-->
        - COMP 3111H / midterm examination / use case diagrams ::@:: Given a short scenario, first list all functionalities \(operations\), then group them into use cases. The instructor will give you a paragraph and expect you to extract the relevant operations before sketching a use-case diagram. <p> If the question only asks for _functionalities_, simply list all functionalities; no need to group them into use cases. <!--SR:!fsrs,2028-11-25T03:53:43.998Z,903,903.31724925,1,2,8,0,0,2026-06-06T03:53:43.998Z!2027-11-08,598,438-->
- [§ week 6 pre-lecture](#week%206%20pre-lecture)
- [§ week 7 pre-lecture](#week%207%20pre-lecture)
- [§ midterm examination](#midterm%20examination)
- [questions § week 8 lecture 1](questions/index.md#week%208%20lecture%201)
- assignment: [activity 1](assignments/activity%201/index.md)

---

- MC
- Short term questions Mapping questions Fill up the missing words tell him the exact.notations for UML or functional and non functional requiremetns
    - Understand the software engineering skills: What is software engineering? What is programming in the large? What do we do in programming in the large? No need to list one by one, but need to know some of them. He will give one software engineering skill and ask what it does in mapping.
    - UML notations: What is a triangle? What is a diamond? What is a filled diamond? What is an association class?
    - What is related Transactions.  He will show you something wrong, and you need to fix it.  Once you’re related you’re related.
- Different software Development methods
    - Example: Waterfall, AGILE, phase release, DLCs
    - He will give you different situations and you need to link the methods up
- The first 3 types of  questions are quite simple
- Class diagram (keep this as your last)
    - Read 1 or 2 paragraphs
    - He gives you a class diagram and many things missing, and help him fill up some things like diamonds multiplicity (if he as a triangle you need to have that)
    - Think if a diamond is necessary or not
    - Look at words like contain or compose (could be wrong)
- Use case diagram (simple he said)
    - He will give 1 or 2 paragraphs
    - Help him identify the functionality
    - Get the functionality first, then gather them as use cases
    - In Inheritance, you will need to add some curly brackets.
    - See if he wants functionality (he was operations and list them out) or he wants use case
    - Unless he says based on the functionality, make a use case diagram
        - Example: You enter a meeting, you process then you get the build
- The exam is not tricky! Very straightforward
- Understand non-functional and functional!
- No need to remember a lot of the words, just think in general; expected finish time is 45 mins

## week 8 lab 1

- datetime: 2025-10-23T18:00:00+08:00/2025-10-23T19:50:00+08:00, PT1H50M
- topic: unit testing; JUnit 5
- COMP 3111H
    - COMP 3111H / lab 7 ::@:: unit testing using JUnit 5 <!--SR:!fsrs,2028-11-24T03:35:01.794Z,902,901.72057262,1,2,8,0,0,2026-06-06T03:35:01.794Z!2028-10-03,876,460-->
        - COMP 3111H / lab 7 / unit test ::@:: - _Define Input_ — Choose values that exercise the target function. <br/> - _Specify Expected Outcome_ — Know what the correct result should be. <br/> - _Invoke Function_ — Call the method with your chosen input. <br/> - _Assert Equality_ — Compare the actual output to the expected outcome using JUnit assertions. <!--SR:!fsrs,2028-11-22T05:20:38.224Z,900,900.11593116,1,2,8,0,0,2026-06-06T05:20:38.224Z!2028-11-01,903,460-->
        - COMP 3111H / lab 7 / inputs ::@:: Include common cases as well as edge or boundary values. Aim for a minimal set of tests that still covers all logical branches. <p> Ideally, the developer who wrote the function should write its tests because they best understand the intended behavior. <!--SR:!fsrs,2028-11-21T03:58:25.497Z,899,898.50319017,1,2,8,0,0,2026-06-06T03:58:25.497Z!2028-11-04,906,460-->
        - COMP 3111H / lab 7 / test framework ::@:: Uses JUnit 5; students must migrate any existing JUnit 4 code to version 5. <!--SR:!2028-11-25,924,458!fsrs,2028-11-25T05:20:34.854Z,903,903.31724925,1,2,8,0,0,2026-06-06T05:20:34.854Z-->
        - COMP 3111H / lab 7 / run tests ::@:: Execute all tests via IntelliJ's built-in runner or the command line. Review the test report to confirm that every test passes (100% success). Generate a coverage report; at least 10% of lines should be covered by your tests. <!--SR:!2028-11-25,924,458!2028-10-31,902,460-->
        - COMP 3111H / lab 7 / test-driven development \(TDD\) ::@:: Tests are written before implementing the corresponding code. <p> Benefits include fewer bugs, improved collaboration, and tests that double as documentation. <!--SR:!fsrs,2028-11-25T03:50:14.220Z,903,903.31724925,1,2,8,0,0,2026-06-06T03:50:14.220Z!fsrs,2027-12-12T03:30:37.603Z,554,554.30999529,1,2,8,0,0,2026-06-06T03:30:37.603Z-->
            - COMP 3111H / lab 7 / test-driven development / steps ::@:: 1. Write a test first. <br/> 2. Implement minimal logic to make the test pass. <br/> 3. Refactor both code and test for clarity while ensuring all tests remain green. <!--SR:!2028-01-26,658,440!2028-10-30,901,460-->
- assignment: [lab 7](assignments/lab%207/index.md)

## week 9 pre-lecture

- topic: white-box testing; black-box testing; regression testing; testing; unit testing; software testing; integration testing; system testing; acceptance testing
- white-box testing
    - white-box testing / condition testing ::@:: Focuses on exercising every possible truth value of logical conditions; a condition can be a simple condition, compound condition, relational expression, boolean expression, etc. <!--SR:!fsrs,2028-11-13T05:17:21.236Z,891,891.43830483,1,2,8,0,0,2026-06-06T05:17:21.236Z!fsrs,2028-10-28T03:58:31.609Z,875,875.29076976,1,2,8,0,0,2026-06-06T03:58:31.609Z-->
        - white-box testing / condition testing / detected errors ::@:: Errors arise from wrong relational operators, missing Boolean operators, incorrect arithmetic expressions, or misplaced parentheses. <!--SR:!fsrs,2028-11-12T05:19:20.822Z,890,889.89029334,1,2,8,0,0,2026-06-06T05:19:20.822Z!fsrs,2028-11-13T03:47:04.823Z,891,891.46172775,1,2,8,0,0,2026-06-06T03:47:04.823Z-->
        - white-box testing / condition testing / types ::@:: branch testing \(covered by _basis path testing_\), domain testing, etc. <!--SR:!fsrs,2028-11-13T05:19:57.655Z,891,891.43830483,1,2,8,0,0,2026-06-06T05:19:57.655Z!fsrs,2028-11-10T03:53:35.208Z,888,888.40063837,1,2,8,0,0,2026-06-06T03:53:35.208Z-->
        - white-box testing / condition testing / branch testing ::@:: For a _compound condition_ $C$, test the overall truth/false outcome plus the true/false value of every simple condition (e.g., for `C = (a>b) AND (c<d)` test all of `C`, `a>b`, and `c<d`, setting each of them to both `true` and `false`). <p> Already covered by _basis path testing_. <!--SR:!fsrs,2028-11-07T04:41:46.030Z,885,885.02425412,1,2,8,0,0,2026-06-06T04:41:46.030Z!fsrs,2028-12-22T02:14:11.428Z,922,921.85137855,1,2,8,0,0,2026-06-14T02:14:11.428Z-->
        - white-box testing / condition testing / domain testing ::@:: When checking a relational expression `E1 rel-op E2`, use values that make `E1` greater than, equal to, and less than `E2`; this ensures detection of operator errors while also stressing the arithmetic parts. <p> The _absolute difference_ between `E1` and `E2` for the two unequal cases should be _as small as possible_. <!--SR:!fsrs,2028-11-26T02:06:27.799Z,902,902.13098518,1,2,8,0,0,2026-06-08T02:06:27.799Z!fsrs,2028-11-25T02:06:19.211Z,901,900.61225117,1,2,8,0,0,2026-06-08T02:06:19.211Z-->
    - white-box testing / loop testing ::@:: For a \(large\) loop with _n_ iterations, execute loops for 0, 1, 2 passes; then test _m_ passes for some _m &lt; n_, and finally _n−1_, _n_, _n+1_ passes to cover boundary behavior. So a loop in general requires at least _7 minimum test cases_. <!--SR:!fsrs,2028-12-22T02:14:12.742Z,922,921.85137855,1,2,8,0,0,2026-06-14T02:14:12.742Z!fsrs,2028-11-10T03:50:27.482Z,888,888.33485478,1,2,8,0,0,2026-06-06T03:50:27.482Z-->
        - white-box testing / loop testing / nested ::@:: Start with the innermost loop using _simple loop test_, then incrementally move outward, testing each loop level while keeping \(already tested\) inner loops and outer loops fixed at their _minima_; this strategy makes test count grow _geometrically_ with the level of _nesting_. <!--SR:!fsrs,2028-11-10T05:19:25.281Z,888,888.33485478,1,2,8,0,0,2026-06-06T05:19:25.281Z!fsrs,2028-11-12T03:47:14.682Z,890,889.89029334,1,2,8,0,0,2026-06-06T03:47:14.682Z-->
        - white-box testing / loop testing / independent ::@:: _Independent concatenated_ loops can be tested individually (simple loop testing). <!--SR:!fsrs,2028-10-30T05:19:55.437Z,877,876.93437297,1,2,8,0,0,2026-06-06T05:19:55.437Z!fsrs,2028-11-25T02:06:19.920Z,901,900.61225117,1,2,8,0,0,2026-06-08T02:06:19.920Z-->
        - white-box testing / loop testing / dependent ::@:: _Dependent concatenated_ loops \(the latter loop depends on a variable set in the former loop\) require techniques similar to those for nested loops \(e.g. using _minima_\) because the latter loop behavior changes with the former loop variables. <!--SR:!fsrs,2028-11-13T05:19:21.720Z,891,891.46172775,1,2,8,0,0,2026-06-06T05:19:21.720Z!fsrs,2028-11-12T04:27:32.865Z,890,889.89029334,1,2,8,0,0,2026-06-06T04:27:32.865Z-->
        - white-box testing / loop testing / unstructured ::@:: If loops cannot be easily expressed in a structured form, _refactor_ the code; such loops are especially prone to bugs and often reveal errors early when re-tested after restructuring. <!--SR:!fsrs,2028-11-04T03:53:35.855Z,882,881.81341453,1,2,8,0,0,2026-06-06T03:53:35.855Z!fsrs,2028-11-09T05:16:53.804Z,887,886.77187613,1,2,8,0,0,2026-06-06T05:16:53.804Z-->
        - white-box testing / loop testing / effort ::@:: By following these rules for _simple_, _nested_, _independent_, and _dependent_ loops, they are _likely_ to uncover errors with _minimum effort_ and _test overlap_. <!--SR:!fsrs,2028-11-05T03:47:07.907Z,883,883.42293105,1,2,8,0,0,2026-06-06T03:47:07.907Z!fsrs,2028-11-10T05:17:13.062Z,888,888.33485478,1,2,8,0,0,2026-06-06T05:17:13.062Z-->
    - white-box testing / data flow testing ::@:: Verify that each variable's value is correct at every use point by cover each _definition use \(DU\) chain_ at least once. <p> It may be combined with basis path testing. <!--SR:!fsrs,2028-11-04T04:27:31.299Z,882,881.81341453,1,2,8,0,0,2026-06-06T04:27:31.299Z!fsrs,2028-11-15T03:28:52.210Z,893,892.98157493,1,2,8,0,0,2026-06-06T03:28:52.210Z-->
        - white-box testing / data flow testing / definition use chain ::@:: It is the set of the tuple `(var, stmt1, stmt2)`, where `var` is not _redefined_ between `stmt1` and `stmt2`. `stmt1` is a _definition_ of `var` while `stmt2` is a _use_ of `var`. <!--SR:!fsrs,2028-11-09T05:20:37.220Z,887,886.77187613,1,2,8,0,0,2026-06-06T05:20:37.220Z!fsrs,2028-11-10T05:06:35.650Z,888,888.40063837,1,2,8,0,0,2026-06-06T05:06:35.650Z-->
- [black-box testing](../../../../general/black-box%20testing.md) ::@:: It is a method of software testing that examines the functionality of an application without peering into its internal structures or workings. <!--SR:!fsrs,2028-11-13T04:41:50.388Z,891,891.43830483,1,2,8,0,0,2026-06-06T04:41:50.388Z!fsrs,2028-11-10T03:58:27.263Z,888,888.40063837,1,2,8,0,0,2026-06-06T03:58:27.263Z-->
    - black-box testing / detected errors ::@:: Detect missing or incorrect functions, interface mismatches, database access errors, performance bottlenecks, improper initialization/termination, etc. <!--SR:!fsrs,2028-11-10T03:28:51.256Z,888,888.33485478,1,2,8,0,0,2026-06-06T03:28:51.256Z!fsrs,2028-11-13T05:20:30.618Z,891,891.43830483,1,2,8,0,0,2026-06-06T05:20:30.618Z-->
    - black-box testing / inputs ::@:: They should be a range of input and output values, not just a single value, so that it can probabilistically tell if a _class of errors_ is present or not. <!--SR:!fsrs,2028-11-10T03:28:48.973Z,888,888.40063837,1,2,8,0,0,2026-06-06T03:28:48.973Z!fsrs,2028-11-13T05:06:33.584Z,891,891.43830483,1,2,8,0,0,2026-06-06T05:06:33.584Z-->
- [equivalence partitioning](../../../../general/equivalence%20partitioning.md) \(EP\) ::@:: It is a software testing technique that divides the input data of a software unit into partitions of equivalent data from which test cases can be derived. <!--SR:!fsrs,2028-12-22T02:14:12.010Z,922,921.85137855,1,2,8,0,0,2026-06-14T02:14:12.010Z!fsrs,2028-12-22T02:14:13.586Z,922,921.85137855,1,2,8,0,0,2026-06-14T02:14:13.586Z-->
    - equivalence partitioning / benefits ::@:: In principle, test cases are designed to cover each partition at least once. This technique tries to define test cases that uncover classes of errors, thereby reducing the total number of test cases that must be developed. An advantage of this approach is reduction in the time required for testing software due to lesser number of test cases. <!--SR:!2028-01-22,658,445!fsrs,2028-11-07T05:17:07.657Z,885,885.02425412,1,2,8,0,0,2026-06-06T05:17:07.657Z-->
    - equivalence partitioning / subdomain selection ::@:: Select subdomains based on _valid_ and _invalid_ inputs and outputs. <p> - range, value \(_ordered_\): 1 valid subdomain; 2 invalid subdomains: less than, greater than; e.g. array indices, decimals, integers, etc. <br/> - set, type \(_unordered_\): 1 valid subdomain; 1 invalid subdomain: not of the set or type; e.g. boolean, enumeration, etc. <p> Note whether an input is ordered or not depends on the _context_. <!--SR:!fsrs,2028-11-15T03:35:02.767Z,893,892.98157493,1,2,8,0,0,2026-06-06T03:35:02.767Z!fsrs,2028-11-10T04:11:57.538Z,888,888.33485478,1,2,8,0,0,2026-06-06T04:11:57.538Z-->
    - equivalence partitioning / boundary values ::@:: Test values just inside, on, and just outside the limits of each partition because off-by-one errors, null handling, overflows, and aliasing are _most likely_ near boundaries rather than the interior. <!--SR:!fsrs,2028-11-07T05:20:36.178Z,885,885.20123534,1,2,8,0,0,2026-06-06T05:20:36.178Z!fsrs,2028-11-04T03:53:41.989Z,882,881.81341453,1,2,8,0,0,2026-06-06T03:53:41.989Z-->
        - equivalence partitioning / boundary values / ordered ::@:: For a range or a number of discrete value \(ordered\), identify minimum and maximum. Test _minimum_, _maximum_, and the _4 values_ just below or above the minimum or maximum. Examples: array indices, decimals, integers, etc. <p> Note whether an input is ordered or not depends on the _context_. <!--SR:!fsrs,2028-11-07T03:35:06.642Z,885,885.20123534,1,2,8,0,0,2026-06-06T03:35:06.642Z!fsrs,2028-11-26T02:06:30.912Z,902,902.13098518,1,2,8,0,0,2026-06-08T02:06:30.912Z-->
        - equivalence partitioning / boundary values / unordered ::@:: For a set of values or a specific type \(unordered\), test _all valid values_ \(if possible\) and at least _one invalid value_. Examples: boolean, enumeration, etc. <p> Note whether an input is ordered or not depends on the _context_. <!--SR:!fsrs,2028-11-06T05:20:08.808Z,884,883.62280123,1,2,8,0,0,2026-06-06T05:20:08.808Z!fsrs,2028-11-02T04:27:29.419Z,880,880.19553397,1,2,8,0,0,2026-06-06T04:27:29.419Z-->
        - equivalence partitioning / boundary values / examples ::@:: - _`abs(int x)`_: _Typical values_ test inputs include `-1`, `0`, `1`; _boundary values_ might use `Integer.MIN_VALUE`, `Integer.MIN_VALUE + 1`, `Integer.MAX_VALUE`, and `Integer.MAX_VALUE - 1` to check overflow handling. <br/> - _student record search_ — Valid IDs range from 1&nbsp;000&nbsp;000 to 9&nbsp;999&nbsp;999; test cases include minimum/maximum valid IDs \(_boundary_\), just-outside limits \(_boundary_\), mid-range existing/non-existing records \(_typical_\), and non-numeric strings to confirm error handling \(_other_\). <!--SR:!fsrs,2028-11-02T05:20:19.827Z,880,880.19553397,1,2,8,0,0,2026-06-06T05:20:19.827Z!fsrs,2028-11-26T02:06:28.773Z,902,902.13098518,1,2,8,0,0,2026-06-08T02:06:28.773Z-->
    - equivalence partitioning / value types ::@:: boundary, typical, other <!--SR:!fsrs,2028-11-25T02:06:30.219Z,901,900.61225117,1,2,8,0,0,2026-06-08T02:06:30.219Z!fsrs,2028-11-07T03:28:56.679Z,885,885.20123534,1,2,8,0,0,2026-06-06T03:28:56.679Z-->
        - equivalence partitioning / value types / boundary ::@:: Values at and near boundaries of domains. <!--SR:!fsrs,2028-11-13T03:35:03.709Z,891,891.46172775,1,2,8,0,0,2026-06-06T03:35:03.709Z!fsrs,2028-10-30T04:41:47.706Z,877,876.93437297,1,2,8,0,0,2026-06-06T04:41:47.706Z-->
        - equivalence partitioning / value types / typical ::@:: Values in the interior of domains, including valid domains and invalid domains. <!--SR:!fsrs,2028-11-15T03:47:16.590Z,893,892.98157493,1,2,8,0,0,2026-06-06T03:47:16.590Z!fsrs,2028-11-04T03:58:33.221Z,882,882.03643348,1,2,8,0,0,2026-06-06T03:58:33.221Z-->
        - equivalence partitioning / value types / other ::@:: Values that are neither boundary nor typical, e.g. wrong type. <!--SR:!fsrs,2028-10-28T03:58:48.618Z,875,875.29076976,1,2,8,0,0,2026-06-06T03:58:48.618Z!fsrs,2028-11-13T03:47:19.404Z,891,891.43830483,1,2,8,0,0,2026-06-06T03:47:19.404Z-->
- black-box testing
    - black-box testing / advanced techniques ::@:: They help uncover integration or concurrency bugs that surface only when objects interact in realistic sequences. <!--SR:!fsrs,2028-11-02T03:53:29.511Z,880,880.19553397,1,2,8,0,0,2026-06-06T03:53:29.511Z!fsrs,2028-11-07T03:53:40.852Z,885,885.02425412,1,2,8,0,0,2026-06-06T03:53:40.852Z-->
    - black-box testing / thread testing ::@:: It is an _event-based approach_ where tests are based on _event triggers_, which is particularly suitable for _object-oriented systems_. <!--SR:!fsrs,2028-11-26T02:06:29.500Z,902,902.13098518,1,2,8,0,0,2026-06-08T02:06:29.500Z!fsrs,2028-11-26T02:06:16.039Z,902,902.13098518,1,2,8,0,0,2026-06-08T02:06:16.039Z-->
        - black-box testing / thread testing / workflow ::@:: After unit testing, _identify_ and _execute_ each possible event thread (sequence of object interactions or _call chain_) in a use case; focus on the most frequently executed threads \(similar to _basic flow_ in _use case diagram_\) because exhaustive coverage is impractical. <!--SR:!2028-03-13,688,445!fsrs,2028-11-07T05:20:32.862Z,885,885.20123534,1,2,8,0,0,2026-06-06T05:20:32.862Z-->
        - black-box testing / thread testing / types ::@:: - single thread: only at most one object is involved at every interaction <br/> - multiple thread: parallel or interleaved chain; multiple objects may be involved in a single interaction <br/> - multi-input thread: several inputs are fed to the same object to start a thread <!--SR:!fsrs,2028-11-13T03:53:36.461Z,891,891.43830483,1,2,8,0,0,2026-06-06T03:53:36.461Z!fsrs,2028-11-15T03:47:23.164Z,893,892.98157493,1,2,8,0,0,2026-06-06T03:47:23.164Z-->
    - black-box testing / state-based testing ::@:: It verifies that _a class_ reaches the _correct state_ after each event by comparing its actual _attributes_ and _relationships_ with those specified in the expected state. <!--SR:!fsrs,2028-11-07T04:56:04.041Z,885,885.02425412,1,2,8,0,0,2026-06-06T04:56:04.041Z!fsrs,2028-11-05T05:19:47.311Z,883,883.42293105,1,2,8,0,0,2026-06-06T05:19:47.311Z-->
        - black-box testing / state-based testing / workflow ::@:: For a class, use a _state-machine diagram_ to derive test cases. For each _transition_, derive a _representative set_ of _events_ \("stimuli"\) that cause the transition. <p> Before each event, set an object of the class to the desired state. Apply the event. Verify that the actual state matches the expected state, ensuring correct state progression. <p> This is similar to equivalence testing but on _transitions_. <!--SR:!fsrs,2028-11-10T03:14:56.732Z,888,888.33485478,1,2,8,0,0,2026-06-06T03:14:56.732Z!fsrs,2028-11-15T03:57:47.705Z,893,892.98157493,1,2,8,0,0,2026-06-06T03:57:47.705Z-->
    - black-box testing / workflow ::@:: 1. Start with _equivalence partitioning_ and _boundary value_ analysis \(BVA\) to write test cases. <br/> 2. Add special test cases \(e.g. wrong input type\). <br/> 3. Then add _thread tests_ for _critical_ interaction paths. <br/> 4. Finally, add _state-based tests_ to verify internal transitions or transitions due to external event triggers. <!--SR:!fsrs,2028-12-22T02:14:10.270Z,922,921.85137855,1,2,8,0,0,2026-06-14T02:14:10.270Z!fsrs,2028-11-04T05:03:46.534Z,882,881.81341453,1,2,8,0,0,2026-06-06T05:03:46.534Z-->
- regression testing
    - regression testing / workflow
    - regression testing / benefits
    - regression testing / maintenance
- software testing
    - software testing / white-box vs. black box ::@:: Both approaches are complementary; white-box is often used for unit tests, while black-box is favored for integration, system, and acceptance testing. <p> Combine black-box, data-flow, branch, loop, and state tests with regression checks to form a comprehensive suite that balances coverage and effort while minimizing overlap. <!--SR:!fsrs,2028-11-09T03:50:26.636Z,887,886.77187613,1,2,8,0,0,2026-06-06T03:50:26.636Z!fsrs,2028-11-10T04:27:32.104Z,888,888.33485478,1,2,8,0,0,2026-06-06T04:27:32.104Z-->
- quiz: [quiz 13](questions/quiz%2013.md)
- software testing
    - software testing / goals
    - software testing / benefits ::@:: It aims to detect defects early, reduce maintenance costs, and increase user confidence. A systematic process helps ensure reliability, safety, and compliance with requirements. <!--SR:!fsrs,2028-11-13T03:53:38.887Z,891,891.46172775,1,2,8,0,0,2026-06-06T03:53:38.887Z!fsrs,2028-11-02T03:50:13.370Z,880,880.19553397,1,2,8,0,0,2026-06-06T03:50:13.370Z-->
    - software testing / automation ::@:: Running tests manually is tedious and time consuming, as there are many possible inputs and states. <p> A _test component_ automates some test procedures. Tools are available to record actions \(like macros\) and parameterize them to accept varying inputs. <!--SR:!fsrs,2028-11-07T05:07:14.171Z,885,885.02425412,1,2,8,0,0,2026-06-06T05:07:14.171Z!fsrs,2028-10-28T05:19:51.013Z,875,875.29076976,1,2,8,0,0,2026-06-06T05:19:51.013Z-->
        - software testing / automation / storage ::@:: _Spreadsheets_ or _databases_ can be used to store _inputs_ and _actual outputs_ of each test. It may also keep track of test _history_. <!--SR:!fsrs,2028-11-09T03:28:55.872Z,887,886.77187613,1,2,8,0,0,2026-06-06T03:28:55.872Z!fsrs,2028-11-13T03:50:16.411Z,891,891.43830483,1,2,8,0,0,2026-06-06T03:50:16.411Z-->
        - software testing / automation / tools ::@:: JUnit, Selenium, etc. <!--SR:!fsrs,2028-11-04T04:41:47.201Z,882,882.03643348,1,2,8,0,0,2026-06-06T04:41:47.201Z!fsrs,2028-11-25T02:06:26.087Z,901,900.61225117,1,2,8,0,0,2026-06-08T02:06:26.087Z-->
    - software testing / evaluation ::@:: test \(software config, test config\) → evaluate → done \(if no errors\), debug \(if errors; later, → test\), and always update _reliability and quality model_ using new _error rate_ data <!--SR:!fsrs,2028-11-05T05:20:21.227Z,883,883.42293105,1,2,8,0,0,2026-06-06T05:20:21.227Z!fsrs,2028-11-12T03:58:28.052Z,890,889.93475249,1,2,8,0,0,2026-06-06T03:58:28.052Z-->
    - software testing / testing strategy ::@:: A _testing strategy_ outlines which techniques—such as white-box or black-box—are suitable at each stage of development, integrating test cases into a structured sequence of _steps_ that define _what_ to test, _when_ it will occur, and the required _effort, time, and resources_. <!--SR:!fsrs,2028-11-05T03:53:32.445Z,883,883.42293105,1,2,8,0,0,2026-06-06T03:53:32.445Z!fsrs,2028-11-07T05:20:36.696Z,885,885.02425412,1,2,8,0,0,2026-06-06T05:20:36.696Z-->
        - software testing / testing strategy / tradeoff ::@:: Because _debugging_ introduces _unpredictable delays_, the strategy must balance _flexibility and creativity_ with disciplined _planning and management_. <p> Testing typically intensifies under _tight deadlines_, so progress needs to be _measurable_ and issues _uncovered_ as early as possible. <!--SR:!fsrs,2028-11-07T04:21:21.450Z,885,885.02425412,1,2,8,0,0,2026-06-06T04:21:21.450Z!fsrs,2028-11-07T03:35:01.056Z,885,885.20123534,1,2,8,0,0,2026-06-06T03:35:01.056Z-->
        - software testing / testing strategy / typical ::@:: - design system _outside in_: requirements capture → analysis → design → implement <br/> - test system _inside out_: unit testing → integration testing → system testing \(developer\) → acceptance testing \(client\) <!--SR:!fsrs,2028-11-12T04:56:09.888Z,890,889.93475249,1,2,8,0,0,2026-06-06T04:56:09.888Z!fsrs,2028-11-10T05:19:56.985Z,888,888.33485478,1,2,8,0,0,2026-06-06T05:19:56.985Z-->
- [unit testing](../../../../general/unit%20testing.md) ::@:: It is a form of software testing by which isolated source code is tested to validate expected behavior. <!--SR:!fsrs,2028-11-13T05:06:36.329Z,891,891.46172775,1,2,8,0,0,2026-06-06T05:06:36.329Z!fsrs,2028-10-30T05:19:46.211Z,877,876.93437297,1,2,8,0,0,2026-06-06T05:19:46.211Z-->
    - unit testing / nature ::@:: white-box \(emphasized\) and black-box, run by developers <!--SR:!fsrs,2028-11-10T04:41:45.441Z,888,888.40063837,1,2,8,0,0,2026-06-06T04:41:45.441Z!fsrs,2028-11-12T05:19:17.684Z,890,889.93475249,1,2,8,0,0,2026-06-06T05:19:17.684Z-->
- [integration testing](../../../../general/integration%20testing.md) ::@:: It is a form of software testing in which multiple software components, modules, or services are tested together to verify they work as expected when combined. <!--SR:!fsrs,2028-11-01T05:19:23.702Z,879,878.56925064,1,2,8,0,0,2026-06-06T05:19:23.702Z!fsrs,2028-11-01T03:50:12.531Z,879,878.56925064,1,2,8,0,0,2026-06-06T03:50:12.531Z-->
    - integration testing / nature ::@:: white-box and black-box, run by developers or independent test group <!--SR:!fsrs,2028-11-15T03:53:39.481Z,893,892.98157493,1,2,8,0,0,2026-06-06T03:53:39.481Z!fsrs,2028-10-28T03:53:34.028Z,875,875.29076976,1,2,8,0,0,2026-06-06T03:53:34.028Z-->
- [system testing](../../../../general/system%20testing.md) ::@:: It  is testing conducted on a complete software system. It describes testing at the system level to contrast to testing at the system integration, integration or unit level. <!--SR:!fsrs,2028-11-02T05:17:17.153Z,880,880.19553397,1,2,8,0,0,2026-06-06T05:17:17.153Z!fsrs,2028-11-12T04:27:24.910Z,890,889.89029334,1,2,8,0,0,2026-06-06T04:27:24.910Z-->
    - system testing / nature ::@:: black-box, run by independent test group <!--SR:!fsrs,2028-11-13T03:58:26.479Z,891,891.43830483,1,2,8,0,0,2026-06-06T03:58:26.479Z!fsrs,2028-11-01T03:50:11.795Z,879,878.56925064,1,2,8,0,0,2026-06-06T03:50:11.795Z-->
- [acceptance testing](../../../../general/acceptance%20testing.md) ::@:: It is a test conducted to determine if the requirements of a specification or contract are met. It may involve chemical tests, physical tests, or performance tests. <!--SR:!fsrs,2028-11-12T03:53:25.310Z,890,889.93475249,1,2,8,0,0,2026-06-06T03:53:25.310Z!fsrs,2028-11-10T03:47:24.451Z,888,888.40063837,1,2,8,0,0,2026-06-06T03:47:24.451Z-->
    - acceptance testing / nature ::@:: black-box, run by client or user <!--SR:!fsrs,2028-11-02T05:19:19.415Z,880,880.19553397,1,2,8,0,0,2026-06-06T05:19:19.415Z!fsrs,2028-11-05T04:56:07.415Z,883,883.42293105,1,2,8,0,0,2026-06-06T04:56:07.415Z-->
- unit testing
    - unit testing / aspects ::@:: boundary values, exception handling, independent paths, interfaces, internal data structures, etc. <!--SR:!fsrs,2028-11-13T05:20:25.061Z,891,891.46172775,1,2,8,0,0,2026-06-06T05:20:25.061Z!fsrs,2028-10-30T03:28:45.783Z,877,876.93437297,1,2,8,0,0,2026-06-06T03:28:45.783Z-->
    - unit testing / techniques ::@:: Each unit (typically a class or method) is tested individually using _drivers_ and _stubs_ to isolate dependencies. <p> - _driver_: a component to call the component under testing <br/> - _stub_: a component called by the component under testing <!--SR:!fsrs,2028-11-09T03:14:57.928Z,887,886.77187613,1,2,8,0,0,2026-06-06T03:14:57.928Z!fsrs,2028-11-01T05:17:10.690Z,879,878.56925064,1,2,8,0,0,2026-06-06T05:17:10.690Z-->
        - unit testing / techniques / drivers ::@:: A driver supplies values to a function or method being tested. Drivers also capture and verify output against known correct outcomes. <p> _Example_: testing an `abs()` routine — the driver sends positive, negative, and zero inputs, then checks that the returned absolute value matches the expected result. <!--SR:!fsrs,2028-11-09T05:17:09.648Z,887,886.77187613,1,2,8,0,0,2026-06-06T05:17:09.648Z!fsrs,2028-11-09T05:19:59.485Z,887,886.77187613,1,2,8,0,0,2026-06-06T05:19:59.485Z-->
        - unit testing / techniques / stubs ::@:: When the unit calls another class that isn't implemented yet, a stub mimics that collaborator's behavior. Stubs provide deterministic, repeatable responses so tests are not affected by external systems. <p> _Example_: a student info request is answered by a stub that always returns a fixed record, allowing the unit to finish its execution path without real data access. <!--SR:!fsrs,2028-12-22T02:14:15.018Z,922,921.85137855,1,2,8,0,0,2026-06-14T02:14:15.018Z!fsrs,2028-11-13T03:30:40.232Z,891,891.46172775,1,2,8,0,0,2026-06-06T03:30:40.232Z-->
        - unit testing / techniques / object orientation ::@:: Object-oriented tests must cover at least a class \(not simply a field or method\). <p> Check all possible states of an object. For subclasses, test both _inherited_ and _overridden_ methods due to dynamic binding and substitutability \(Liskov substitution principle\). <!--SR:!2028-03-17,695,445!fsrs,2028-11-02T03:47:20.017Z,880,880.19553397,1,2,8,0,0,2026-06-06T03:47:20.017Z-->
        - unit testing / techniques / bypassing encapsulation ::@:: Encapsulation can be addressed by providing test-only accessors that expose internal state for verification. <!--SR:!fsrs,2028-11-02T04:27:33.683Z,880,880.19553397,1,2,8,0,0,2026-06-06T04:27:33.683Z!fsrs,2028-11-12T04:27:34.378Z,890,889.89029334,1,2,8,0,0,2026-06-06T04:27:34.378Z-->
- integration testing
    - integration testing / detected errors ::@:: _interaction errors_, e.g. interface misunderstanding, interface misuse, timing errors, etc. <!--SR:!fsrs,2028-11-10T05:17:30.609Z,888,888.33485478,1,2,8,0,0,2026-06-06T05:17:30.609Z!fsrs,2028-11-04T05:19:24.398Z,882,882.03643348,1,2,8,0,0,2026-06-06T05:19:24.398Z-->
    - integration testing / approaches ::@:: These approaches uses _incremental construction_, _incremental builds_, and _regression testing_: bottom-up, top-down, sandwich \(hybrid\). <!--SR:!fsrs,2028-11-25T02:06:26.900Z,901,900.61225117,1,2,8,0,0,2026-06-08T02:06:26.900Z!fsrs,2028-11-06T03:58:30.020Z,884,883.62280123,1,2,8,0,0,2026-06-06T03:58:30.020Z-->
    - integration testing / top-down ::@:: Start from high-level components, use stubs for lower modules, and integrate progressively: replace lower modules _depth-first_ or _breadth-first_, and use _regression testing_. <p> Useful when the UI is critical early on. <!--SR:!fsrs,2027-11-29T05:17:25.072Z,541,541.33629699,1,2,8,0,0,2026-06-06T05:17:25.072Z!fsrs,2028-11-07T03:58:24.656Z,885,885.02425412,1,2,8,0,0,2026-06-06T03:58:24.656Z-->
        - integration testing / top-down / advantages ::@:: - Allows early _validation_ of user interface components, enabling quick demonstration of core system functionality. <br/> - Facilitates immediate detection of UI-related defects. <!--SR:!fsrs,2028-11-07T04:21:22.521Z,885,885.02425412,1,2,8,0,0,2026-06-06T04:21:22.521Z!fsrs,2028-11-12T03:53:28.625Z,890,889.89029334,1,2,8,0,0,2026-06-06T03:53:28.625Z-->
        - integration testing / top-down / disadvantages ::@:: - Delays testing of deeper, low-level processing until later stages because those modules cannot be exercised without stubs. <br/> - Requires the creation and maintenance of stub components to simulate lower layers. <!--SR:!fsrs,2028-11-15T05:20:44.161Z,893,892.98157493,1,2,8,0,0,2026-06-06T05:20:44.161Z!fsrs,2028-11-05T05:17:16.448Z,883,883.42293105,1,2,8,0,0,2026-06-06T05:17:16.448Z-->
    - integration testing / bottom-up ::@:: Begin with low-level units \(which are grouped into _builds_\), replace drivers gradually: replace upper modules _depth-first_ \(not _breadth-first_\). <p> Easier to detect interface faults but delays user-interface testing. <!--SR:!fsrs,2028-11-04T05:17:31.593Z,882,881.81341453,1,2,8,0,0,2026-06-06T05:17:31.593Z!fsrs,2028-10-28T03:58:49.373Z,875,875.29076976,1,2,8,0,0,2026-06-06T03:58:49.373Z-->
        - integration testing / bottom-up / advantages ::@:: - Makes it simpler to uncover interaction faults because lower-level modules are integrated first. <br/> - Test case design is straightforward and does not rely on stub components \(only drivers\). <!--SR:!fsrs,2028-11-12T05:20:02.774Z,890,889.89029334,1,2,8,0,0,2026-06-06T05:20:02.774Z!fsrs,2028-11-06T05:20:27.887Z,884,883.62280123,1,2,8,0,0,2026-06-06T05:20:27.887Z-->
        - integration testing / bottom-up / disadvantages ::@:: - The user interface is only examined after all underlying layers have been tested, delaying UI _validation_. <!--SR:!fsrs,2028-11-09T03:47:17.878Z,887,886.77187613,1,2,8,0,0,2026-06-06T03:47:17.878Z!fsrs,2028-11-07T03:47:14.037Z,885,885.20123534,1,2,8,0,0,2026-06-06T03:47:14.037Z-->
    - integration testing / sandwich ::@:: Combine top-down and bottom-up to test upper and lower modules simultaneously, and merge them at the end for a complete integration test; can reduce overall test time. <!--SR:!fsrs,2028-11-01T03:58:34.653Z,879,878.56925064,1,2,8,0,0,2026-06-06T03:58:34.653Z!fsrs,2028-11-12T05:07:15.615Z,890,889.93475249,1,2,8,0,0,2026-06-06T05:07:15.615Z-->
        - integration testing / sandwich / advantages ::@:: - _parallel testing_: By building lower-level subsystems first with real drivers while simultaneously testing higher-level modules through stubs, the overall testing cycle can be compressed considerably. <!--SR:!fsrs,2028-10-30T04:27:25.791Z,877,876.93437297,1,2,8,0,0,2026-06-06T04:27:25.791Z!fsrs,2028-11-02T03:47:09.499Z,880,880.19553397,1,2,8,0,0,2026-06-06T03:47:09.499Z-->
        - integration testing / sandwich / disadvantages ::@:: - The need to manage both driver and stub layers for different parts of the system adds complexity to test setup. <br/> - Coordination between the two "sides" of the integration may require additional effort to ensure consistency. <!--SR:!fsrs,2028-11-01T03:14:59.060Z,879,878.56925064,1,2,8,0,0,2026-06-06T03:14:59.060Z!fsrs,2028-11-12T05:20:43.270Z,890,889.89029334,1,2,8,0,0,2026-06-06T05:20:43.270Z-->
    - integration testing / critical subsystems ::@:: Identify components with high _risk_, multiple _use-case coverage_, high _control level_, high _complexity_, or _performance constraints_ as critical. <p> Test these subsystems early and repeatedly. Must apply _regression tests_ after each change to maintain stability. <!--SR:!fsrs,2028-11-09T04:56:06.138Z,887,886.77187613,1,2,8,0,0,2026-06-06T04:56:06.138Z!fsrs,2028-11-07T05:17:13.740Z,885,885.02425412,1,2,8,0,0,2026-06-06T05:17:13.740Z-->
- system testing
    - system testing / types ::@:: functional, performance, pilot \(alpha, beta\), acceptance, installation <!--SR:!fsrs,2028-11-12T03:58:21.819Z,890,889.89029334,1,2,8,0,0,2026-06-06T03:58:21.819Z!fsrs,2028-11-13T03:47:21.555Z,891,891.46172775,1,2,8,0,0,2026-06-06T03:47:21.555Z-->
    - system testing / functional ::@:: Test the whole system to verify that all user operations work per the _system requirements specification_ \(SRS\). <!--SR:!fsrs,2028-11-10T05:07:15.266Z,888,888.33485478,1,2,8,0,0,2026-06-06T05:07:15.266Z!fsrs,2028-10-30T05:06:34.349Z,877,876.93437297,1,2,8,0,0,2026-06-06T05:06:34.349Z-->
    - system testing / performance ::@:: Assess stress (max concurrent users), volume (large data sets), security (access controls), timing (real-time constraints), recovery (fail-over scenarios), etc. <!--SR:!fsrs,2028-11-04T05:17:14.360Z,882,881.81341453,1,2,8,0,0,2026-06-06T05:17:14.360Z!2028-02-29,678,445-->
    - system testing / pilot ::@:: Conduct controlled or real-world tests with a subset of users to uncover environment-specific defects in common _functionality_. <!--SR:!fsrs,2028-11-06T04:50:59.889Z,884,883.62280123,1,2,8,0,0,2026-06-06T04:50:59.889Z!fsrs,2028-11-01T03:53:37.090Z,879,878.56925064,1,2,8,0,0,2026-06-06T03:53:37.090Z-->
    - system testing / acceptance ::@:: The end-user or client _verifies_ that the system is _usable_ and _validates_ that all _functional_ and _non-functional_ specifications meet the documented requirements \(SRS\). <!--SR:!fsrs,2028-11-05T03:47:17.268Z,883,883.42293105,1,2,8,0,0,2026-06-06T03:47:17.268Z!fsrs,2028-11-07T03:47:23.850Z,885,885.02425412,1,2,8,0,0,2026-06-06T03:47:23.850Z-->
    - system testing / installation ::@:: The user _verifies_ _usability_ and _validates_ that both _functional_ and _nonfunctional_ criteria are satisfied when the software runs in its intended _production environment_. <!--SR:!fsrs,2028-11-12T05:17:12.373Z,890,889.89029334,1,2,8,0,0,2026-06-06T05:17:12.373Z!fsrs,2028-11-26T02:06:17.139Z,902,902.13098518,1,2,8,0,0,2026-06-08T02:06:17.139Z-->
    - system testing / pilot
        - system testing / pilot / alpha ::@:: Conducted in a _controlled setting_ (typically at the developer's site) where users perform tests under observation, allowing developers to monitor usage and gather immediate feedback. <!--SR:!fsrs,2028-11-07T05:17:32.982Z,885,885.20123534,1,2,8,0,0,2026-06-06T05:17:32.982Z!fsrs,2028-11-04T05:19:45.183Z,882,881.81341453,1,2,8,0,0,2026-06-06T05:19:45.183Z-->
        - system testing / pilot / beta ::@:: Executed in the _user's own environment_; participants run the software during normal operations, identify defects from everyday use, and report issues back to the development team. <!--SR:!fsrs,2028-11-10T03:47:10.404Z,888,888.40063837,1,2,8,0,0,2026-06-06T03:47:10.404Z!fsrs,2028-11-15T04:27:20.307Z,893,892.98157493,1,2,8,0,0,2026-06-06T04:27:20.307Z-->
- acceptance testing
    - acceptance testing / aspects ::@:: We confirm three key aspects and an additional aspect: <p> - _functional validity_, ensuring the software actually performs the features it promises <br/> - _interface validity_, verifying that each user interface accepts the correct inputs and delivers the expected outputs while conforming to design guidelines <br/> - _information content_, checking that stored data are accurate, correctly formatted, and respect all constraints. <br/> - _performance_: Additionally, we evaluate whether the system satisfies its performance targets. <!--SR:!2028-02-28,677,445!fsrs,2028-11-10T03:58:43.356Z,888,888.33485478,1,2,8,0,0,2026-06-06T03:58:43.356Z-->
    - acceptance testing / workflow ::@:: restatement → addition → scenarios <!--SR:!fsrs,2028-11-13T05:17:27.287Z,891,891.46172775,1,2,8,0,0,2026-06-06T05:17:27.287Z!fsrs,2028-11-07T05:19:58.268Z,885,885.20123534,1,2,8,0,0,2026-06-06T05:19:58.268Z-->
        - acceptance testing / workflow / restatement ::@:: Translate written requirements into _concise_, _precise_, and _testable_ criteria by _grouping_ related items and _eliminating_ non-testable statements \(e.g. decisions made by users\). <!--SR:!fsrs,2028-11-04T03:28:54.357Z,882,881.81341453,1,2,8,0,0,2026-06-06T03:28:54.357Z!fsrs,2028-11-26T02:06:21.403Z,902,902.13098518,1,2,8,0,0,2026-06-08T02:06:21.403Z-->
        - acceptance testing / workflow / addition ::@:: Include any extra user-derived requirements by examining the _use cases_ to uncover missing _functional_ and _interface_ needs, consulting the _domain model_ to identify _information-content_ constraints, and reviewing the _non-functional_ specifications for _performance_ expectations. <!--SR:!2028-01-29,664,445!fsrs,2028-10-30T05:07:16.012Z,877,876.93437297,1,2,8,0,0,2026-06-06T05:07:16.012Z-->
        - acceptance testing / workflow / scenarios ::@:: For each requirement, create an _evaluation scenario_ that demonstrate to the client the _requirement is met_. The set of scenarios should be _run by the client_ to confirm _system readiness_, so the language should be _client-friendly_. <!--SR:!2028-03-22,700,445!fsrs,2028-11-09T05:19:22.951Z,887,886.77187613,1,2,8,0,0,2026-06-06T05:19:22.951Z-->
            - acceptance testing / workflow / scenarios / format ::@:: Scenarios should be written such that it tests the system, not the client or user. Thus, most if not all scenarios should start with the keyword "_demonstrate that_". <p> Scenarios can be _grouped_. <!--SR:!fsrs,2028-11-25T02:06:20.625Z,901,900.61225117,1,2,8,0,0,2026-06-08T02:06:20.625Z!fsrs,2028-11-12T04:05:08.238Z,890,889.93475249,1,2,8,0,0,2026-06-06T04:05:08.238Z-->
- software testing
    - software testing / evaluation ::@:: _Compare_ outcomes against planned _test goals_ and measure _metrics_ to determine software _quality_. Also know when to _stop testing_. <!--SR:!fsrs,2028-11-12T03:47:25.680Z,890,889.93475249,1,2,8,0,0,2026-06-06T03:47:25.680Z!fsrs,2028-11-01T04:41:46.657Z,879,878.56925064,1,2,8,0,0,2026-06-06T04:41:46.657Z-->
        - software testing / evaluation / metrics ::@:: - completeness/coverage: % of tests cases run, % of code tested <br/> - reliability: based on testing error rates compared to previous projects <!--SR:!fsrs,2028-11-04T05:17:15.073Z,882,881.81341453,1,2,8,0,0,2026-06-06T05:17:15.073Z!fsrs,2028-11-06T05:20:23.911Z,884,883.62280123,1,2,8,0,0,2026-06-06T05:20:23.911Z-->
        - software testing / evaluation / historical data ::@:: Use historical data to predict expected failure rates, e.g. plotting _failures per test hour_ against _testing time_. <p> If _actual failure rate_ is too high compared to expected, _additional testing_ may be needed or criteria should be _relaxed_. Alternatively, deliver  _acceptance parts_ of the system only for now \(_incremental release_\). <!--SR:!2027-06-01,454,425!fsrs,2028-11-06T04:27:27.194Z,884,883.62280123,1,2,8,0,0,2026-06-06T04:27:27.194Z-->
        - software testing / evaluation / readiness ::@:: Establish clear stop-criteria: when coverage meets thresholds and the error rate falls below acceptable limits \(e.g. 99% pass rate\), consider the build ready for release. <!--SR:!fsrs,2028-11-05T05:19:49.596Z,883,883.42293105,1,2,8,0,0,2026-06-06T05:19:49.596Z!fsrs,2028-11-05T05:19:27.365Z,883,883.42293105,1,2,8,0,0,2026-06-06T05:19:27.365Z-->
    - software testing / prioritization ::@:: Prioritize tests that validate _core_ functionality \(black-box testing\), _legacy_ features, and _typical_ usage scenarios over, respectively, system components \(white-box testing\), new features, or boundary cases. <p> These focus on preventing _user-impacting defects_; functional completeness outweighs exhaustive corner-case coverage when deadlines loom. <!--SR:!fsrs,2028-10-28T03:53:38.233Z,875,875.29076976,1,2,8,0,0,2026-06-06T03:53:38.233Z!fsrs,2028-10-28T03:57:45.838Z,875,875.29076976,1,2,8,0,0,2026-06-06T03:57:45.838Z-->
- quiz: [quiz 14](questions/quiz%2014.md)
- [questions § week 9 pre-lecture](questions/index.md#week%209%20pre-lecture)

## week 9 lecture 1

- datetime: 2025-10-29T12:30:00+08:00/2025-10-22T14:20:00+08:00, PT1H50M
- status: unscheduled; public holiday: Chung Yeung Festival
- [§ week 9 pre-lecture](#week%209%20pre-lecture)
- [questions § week 9 lecture 1](questions/index.md#week%209%20lecture%201)

---

> Dear Comp3111 Students,
>
> We don't have class today in order to synchronize the progress with L1 \(public holiday yesterday\). Thanks.
>
> Regards,
>
> \[redacted\]

## midterm examination

- datetime: 2025-10-29T12:00:00+08:00/2025-10-29T13:00:00+08:00, PT1H
- venue: Lecture Theater A, Academic Building
- format
    - calculator: no
    - cheatsheet: no
    - referencing: closed book, closed notes
    - provided: \(none\)
    - questions: question ×5 \(with subquestions\)
- grades: 95/100 → 96/100
    - statistics
        - timestamps: 2025-10-30T14:52:04+08:00 → 2025-10-31T12:50:24+08:00
        - mean: 79.68 \(provided: 80.13872832\) → 80.95
        - standard deviation: ? → ?
        - low: 0 \(provided: 37\) → 0
        - lower quartile: 75 → 76
        - median: 81.5 → 83.75
        - upper quartile: 87.38 → 89
        - high: 96 \(provided: 96\) → 97
        - data: ? → ?
        - graph: ? → ?
    - breakdown
        - question 1 \(multiple choice questions ×15\): 14/15 → 14/15
        - question 2 \(short questions\): 24/25 → 24/25
        - question 3 \(software development process matching ×10\): 8/10 → 8/10
        - question 4 \(UML diagram\): 34/35 → 35/35
        - question 5 \(use case functionalities\): 15/15 → 15/15
- report
    - What do quality design goals help _most_ in reducing the complexity of? \(–1\) ::@:: _Designing_ the system, not _building_ the system. <!--SR:!2028-10-29,900,460!2028-09-22,865,458-->
    - software development complexity matching \(0\) ::@:: - application domain: often complex problems <br/> - communication between stakeholders: different background, different vocabularies, inherent ambiguity <br/> - managing large projects: requires division of labor and coordination; both difficult <br/> - coding: complicated engineering process <!--SR:!2028-02-25,674,440!fsrs,2028-11-24T05:06:36.961Z,902,901.72057262,1,2,8,0,0,2026-06-06T05:06:36.961Z-->
    - software engineer skills \(0\) ::@:: - communication: Because software projects are often large and require a team to work on them, so communication with other developers is important. <br/> - project management: Because software projects are often large, they require planning and division of labor, which requires project management skills. <br/> - etc. <!--SR:!fsrs,2028-11-19T05:17:15.733Z,897,896.5430528,1,2,8,0,0,2026-06-06T05:17:15.733Z!fsrs,2028-11-22T04:41:48.457Z,900,900.11593116,1,2,8,0,0,2026-06-06T04:41:48.457Z-->
    - attribute multiplicity notation \(–1\) ::@:: `name: type [min..max]`. Wrote `[3]` instead. <!--SR:!2028-10-04,877,460!fsrs,2028-11-21T05:20:11.148Z,899,898.50319017,1,2,8,0,0,2026-06-06T05:20:11.148Z-->
    - software development process matching \(–2\) ::@:: Correct \(got them swapped\): <p> - waterfall: rigorous and formalized process <br/> - spiral: planning helps meet user expectations <!--SR:!fsrs,2028-11-19T05:19:41.861Z,897,896.5430528,1,2,8,0,0,2026-06-06T05:19:41.861Z!2028-09-26,869,458-->
    - UML diagram \(–1\) ::@:: No one knows why a point was deducted... Rectified \(see below\). <!--SR:!fsrs,2028-11-21T05:07:17.143Z,899,898.50319017,1,2,8,0,0,2026-06-06T05:07:17.143Z!2028-11-20,920,460-->
    - use case functionalities \(0\) ::@:: When asked for "use case _functionalities_" rather than "use case _diagram_", you should simply list out the functionalities required by each actor. Do not include implementation details in the functionalities, e.g. the medium through which communication happens, etc. <!--SR:!2028-11-24,923,458!fsrs,2028-11-25T04:27:38.248Z,903,903.31724925,1,2,8,0,0,2026-06-06T04:27:38.248Z-->
- check
    - datetime: 2025-10-30T18:00:00+08:00/2025-10-30T19:30:00+08:00, PT1H30M
    - venue: Room 2465, Academic Building
    - report
        - UML diagram \(+1\) ::@:: No one knows why a point was deducted... <!--SR:!fsrs,2028-11-17T04:56:06.774Z,895,894.88971557,1,2,8,0,0,2026-06-06T04:56:06.774Z!2028-11-13,912,458-->

---

> Dear COMP3111 Students,
>
> Just a reminder about the midterm quiz on Oct29 \(12nn-1pm\) in LTA \(H, L1, L2 altogether in LTA\). It's a closed book exam, and it covers the following topics L01-L09:
>
> \#1 - Introduction <br/>
> \#2 - Modeling Software Systems using UML <br/>
> \#3 - Software Development <br/>
> \#4 - Domain Modeling and Use Case Modeling <br/>
> \#5 - Use Case Specification and Non-Functional Requirements
>
> Regards, <br/>
> Kenneth
>
> Regards,
>
> \[redacted\]

---

Q1 (Max:15) = 14 ; Q2 (Max: 25) = 24 ; Q3 (Max: 10) = 8 ; Q4 (Max: 35) = 34 ; Q5 (Max: 15) = 15 ; Total (Max: 100) = 95 ;

---

> Dear Students,
>
> __Lab 8 and paper checking session arrangements are as follows:__
>
> Lab 8: <br/>
> The first LA1 session for lab 8 will be used/replaced by a paper checking session \(more details in this email\). <br/>
> We will have only one session for Lab 8 tomorrow \(Friday\) from 10:30 am to 12:20 pm in Room 2465. A Zoom recording will be available for this lab in case you are unable to join the session. And that will be our last lab. There will be no lab sessions after that \(unless required or announced\).
>
> __Paper Checking:__ <br/>
> We will have our paper checking session today \(30-October-2025, Thursday\) from 06:00-07:30 pm in Room 2465
>
> __Things to consider when you come for a paper checking session:__ <br/>
> 1\) Please bring your student ID and give it to the TA to get your exam. Return the exam paper to get your student ID back <br/>
> 2\) Please don't take pictures/videos of your exam and exam solution \(if we find that, we will take strict action\) <br/>
> 3\) Please don't leave the exam checking venue with the exam or the exam solution <br/>
> 4\) We will have a limited number of exam solutions available in the venue (10 copies only), so you have to share the solution with others. <br/>
> 5\) If you cannot join today's paper checking session, you can ask your friend to check the exam on your behalf. <br/>
> 6\) There will be no other paper checking session after today.
>
> Regards, <br/>
> COMP3111 Teaching Team

---

Q1 (Max:15) = 14 ; Q2 (Max: 25) = 24 ; Q3 (Max: 10) = 8 ; Q4 (Max: 35) = 35 ; Q5 (Max: 15) = 15 ; Total (Max: 100) = 96 ;

## week 9 lab 1

- datetime: 2025-10-30T18:00:00+08:00/2025-10-30T19:50:00+08:00, PT1H50M
- status: rescheduled
- topic: merge conflict; Javadoc
- COMP 3111H
    - COMP 3111H / lab 8 ::@:: Resolve merge conflict in Git. Write Javadoc. <!--SR:!fsrs,2028-11-04T05:20:12.438Z,882,882.03643348,1,2,8,0,0,2026-06-06T05:20:12.438Z!fsrs,2028-10-30T03:47:08.653Z,877,876.93437297,1,2,8,0,0,2026-06-06T03:47:08.653Z-->
        - COMP 3111H / lab 8 / merge conflict ::@:: Merge conflicts arise when two branches modify the same line or file differently; Git cannot decide automatically. <p> Common scenarios: parallel edits on a single line, one branch deletes while another edits the same file. <!--SR:!2028-01-29,647,445!fsrs,2028-11-10T04:27:21.810Z,888,888.40063837,1,2,8,0,0,2026-06-06T04:27:21.810Z-->
        - COMP 3111H / lab 8 / resolve merge conflict ::@:: - _GitHub_ \(rarely used\): Use the online conflict editor when creating or merging a pull request. Select which version of the conflicting lines to keep and mark the conflict as resolved before committing. <br/> - _Locally_ \(recommended\): Pull the latest changes from the remote branch into your local clone. Merge the target branch into your working branch using IntelliJ or the command line. Resolve conflicts by choosing left/right/combined code in the IDE's conflict dialog, then commit the merge. <!--SR:!fsrs,2028-11-12T05:07:13.645Z,890,889.93475249,1,2,8,0,0,2026-06-06T05:07:13.645Z!fsrs,2028-11-12T04:05:06.285Z,890,889.93475249,1,2,8,0,0,2026-06-06T04:05:06.285Z-->
        - COMP 3111H / lab 8 / Javadoc ::@:: Placed immediately above a class, method or field declaration. Provides a description plus metadata tags such as `@param`, `@return`, `@throws`, etc. <!--SR:!fsrs,2028-11-04T05:19:53.158Z,882,881.81341453,1,2,8,0,0,2026-06-06T05:19:53.158Z!fsrs,2028-11-07T03:47:15.295Z,885,885.20123534,1,2,8,0,0,2026-06-06T03:47:15.295Z-->
        - COMP 3111H / lab 8 / Javadoc template ::@:: Type `/**` before the declaration and press Enter; the IDE inserts a template with placeholders for summary and tags. <p> Alternatively, place the caret on the declaration, hit `Alt`+`Enter` (Windows) or `Option`+`Enter` (macOS). Select "Add Javadoc" from the quick-fix menu; the IDE generates a ready-to-edit comment block. <!--SR:!fsrs,2028-11-25T02:06:18.314Z,901,900.61225117,1,2,8,0,0,2026-06-08T02:06:18.314Z!fsrs,2028-11-02T04:56:10.535Z,880,880.19553397,1,2,8,0,0,2026-06-06T04:56:10.535Z-->

---

> Dear Students,
>
> __Lab 8 and paper checking session arrangements are as follows:__
>
> Lab 8: <br/>
> The first LA1 session for lab 8 will be used/replaced by a paper checking session \(more details in this email\). <br/>
> We will have only one session for Lab 8 tomorrow \(Friday\) from 10:30 am to 12:20 pm in Room 2465. A Zoom recording will be available for this lab in case you are unable to join the session. And that will be our last lab. There will be no lab sessions after that \(unless required or announced\).
>
> __Paper Checking:__ <br/>
> We will have our paper checking session today \(30-October-2025, Thursday\) from 06:00-07:30 pm in Room 2465
>
> __Things to consider when you come for a paper checking session:__ <br/>
> 1\) Please bring your student ID and give it to the TA to get your exam. Return the exam paper to get your student ID back <br/>
> 2\) Please don't take pictures/videos of your exam and exam solution \(if we find that, we will take strict action\) <br/>
> 3\) Please don't leave the exam checking venue with the exam or the exam solution <br/>
> 4\) We will have a limited number of exam solutions available in the venue (10 copies only), so you have to share the solution with others. <br/>
> 5\) If you cannot join today's paper checking session, you can ask your friend to check the exam on your behalf. <br/>
> 6\) There will be no other paper checking session after today.
>
> Regards, <br/>
> COMP3111 Teaching Team

## week 10 pre-lecture

- topic: systems design; systems analysis; use case analysis; analysis class; design class; cohesion; coupling; SOLID principles; state machine diagram
- unified process
    - unified process / analysis & design ::@:: Like testing, fits within all 4 phases \(inception → elaboration → construction → transition\) of the unified process. with emphasis on elaboration and construction. <!--SR:!fsrs,2029-01-22T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-12T00:00:00.000Z!fsrs,2028-06-22T05:19:54.704Z,747,746.96516676,1,2,8,0,0,2026-06-06T05:19:54.704Z-->
        - unified process / analysis & design / workflow ::@:: The process first constructs a _system skeleton_ — essentially the _software architecture_ that brings the fundamental components together into a stable base. <p> Once this core is in place, the system is _expanded_ by layering additional parts around it through iterative analysis and design activities, _refining_ the overall structure until it meets functional needs; these enhancements are guided by technical solutions drawn from the relevant solution domain. <!--SR:!fsrs,2028-06-17T03:53:43.113Z,742,741.84549885,1,2,8,0,0,2026-06-06T03:53:43.113Z!fsrs,2028-06-19T05:20:40.328Z,744,744.23844977,1,2,8,0,0,2026-06-06T05:20:40.328Z-->
- [systems analysis](../../../../genera/systems%20analysis.md) ::@:: It is "the process of studying a procedure or business to identify its goal and purposes and create systems and procedures that will efficiently achieve them". <!--SR:!fsrs,2028-12-29T00:00:00.000Z,907,906.70040157,1,2,8,0,0,2026-07-06T00:00:00.000Z!fsrs,2029-01-20T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-10T00:00:00.000Z-->
    - systems analysis / from use case model ::@:: A structured process that transforms a use case model into a robust, maintainable blueprint _almost_ ready for coding \(_analysis model_\). <p> It bridges the gap between user requirements (expressed in natural language) and concrete code artifacts. It also reduces _costly changes_ later in implementation. <!--SR:!fsrs,2029-01-22T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-12T00:00:00.000Z!2027-09-02,495,437-->
- [systems design](../../../../general/systems%20design.md) ::@:: It is the understanding of component parts and their subsequent interaction with one another. <!--SR:!fsrs,2028-12-25T00:00:00.000Z,902,902.13098518,1,2,8,0,0,2026-07-07T00:00:00.000Z!fsrs,2029-01-11T00:00:00.000Z,916,915.82894508,1,2,8,0,0,2026-07-10T00:00:00.000Z-->
    - systems design / from analysis model ::@:: A structured process that transforms an analysis model into a robust, maintainable blueprint ready for coding \(_design model_\). <p> It bridges the gap between user requirements (expressed in natural language) and concrete code artifacts. It also reduces _costly changes_ later in implementation. <!--SR:!fsrs,2029-01-16T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-11T00:00:00.000Z!fsrs,2028-06-17T03:58:52.091Z,742,741.84549885,1,2,8,0,0,2026-06-06T03:58:52.091Z-->
- systems design
    - systems design / motivation ::@:: Use case models are informal; _ambiguities_, _redundancies_, or missing _nonfunctional_ and _implementation environment_ concerns remain. A formal design removes those issues and yields a _precise_ and _detailed_ view of system boundaries, data flows, and interfaces. <!--SR:!fsrs,2028-06-24T03:47:20.614Z,749,748.64881018,1,2,8,0,0,2026-06-06T03:47:20.614Z!fsrs,2029-01-20T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-10T00:00:00.000Z-->
        - systems design / motivation / bridge ::@:: Both items below must be free of contradictions; the design phase resolves inconsistencies. <p> - _External_: use cases (client language) — contract between user and developer. <br/> - _Internal_: classes/subsystems (developer language) — blueprint for implementation. <!--SR:!fsrs,2029-01-05T00:00:00.000Z,911,911.26637911,1,2,8,0,0,2026-07-09T00:00:00.000Z!fsrs,2029-01-05T00:00:00.000Z,911,911.26637911,1,2,8,0,0,2026-07-09T00:00:00.000Z-->
    - systems design / design goals ::@:: Identify them _early_. They originate mainly from non-functional requirements, e.g. cost, dependability, end user, maintenance, performance, etc. <p> Only a subset can usually be optimized simultaneously; trade-offs (e.g., space vs speed) must be balanced against schedule and budget. <!--SR:!fsrs,2029-01-14T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-09T00:00:00.000Z!fsrs,2029-01-03T00:00:00.000Z,911,911.26637911,1,2,8,0,0,2026-07-07T00:00:00.000Z-->
        - systems design / design goals / categories ::@:: cost, dependability, end user, maintenance, performance <!--SR:!fsrs,2028-12-31T00:00:00.000Z,907,906.70040157,1,2,8,0,0,2026-07-08T00:00:00.000Z!2028-05-03,718,457-->
        - systems design / design goals / dependability ::@:: availability, fault tolerance, reliability, robustness, safety, security, etc. <!--SR:!fsrs,2029-01-22T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-12T00:00:00.000Z!fsrs,2028-12-23T00:00:00.000Z,902,902.13098518,1,2,8,0,0,2026-07-05T00:00:00.000Z-->
        - systems design / design goals / performance ::@:: memory, response time, throughput, etc. <!--SR:!fsrs,2029-01-16T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-11T00:00:00.000Z!2028-05-06,720,457-->
        - systems design / design goals / maintenance ::@:: adaptability, extensibility, modifiability, portability, readability, traceability, etc. <!--SR:!fsrs,2029-01-09T00:00:00.000Z,916,915.82894508,1,2,8,0,0,2026-07-08T00:00:00.000Z!fsrs,2028-06-07T04:27:21.094Z,732,732.42029231,1,2,8,0,0,2026-06-06T04:27:21.094Z-->
        - systems design / design goals / end user ::@:: usability, utility, etc. <!--SR:!fsrs,2028-01-21T00:00:00.000Z,564,563.81349862,1,2,8,0,0,2026-07-06T00:00:00.000Z!fsrs,2029-01-11T00:00:00.000Z,916,915.82894508,1,2,8,0,0,2026-07-10T00:00:00.000Z-->
        - systems design / design goals / cost ::@:: administration, deployment, development, maintenance, upgrade, etc. <!--SR:!fsrs,2029-01-20T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-10T00:00:00.000Z!fsrs,2028-06-19T05:17:26.170Z,744,743.56371623,1,2,8,0,0,2026-06-06T05:17:26.170Z-->
    - systems design / implementation environment ::@:: To manage technical differences in the deployment platform, use a design strategy that _encapsulates_ and _isolates_ the implementation environment. This is achieved by using the _bridge design pattern_. <!--SR:!fsrs,2028-08-13T00:00:00.000Z,690,689.99888109,1,2,9,0,0,2026-09-23T00:00:00.000Z!fsrs,2029-11-04T00:00:00.000Z,1131,1131.18668078,1,2,9,0,0,2026-09-30T00:00:00.000Z-->
        - systems design / implementation environment / bridge ::@:: Concrete occurrences of environmental components are modeled by "bridge" classes—for example, a `FileManager` "bridge" class handling file access across Windows, Unix, and Mac systems. By defining these intermediary classes, developers can add many specific implementations without cluttering the core application logic, thereby simplifying maintenance and keeping the system adaptable to new platforms. <!--SR:!2027-09-18,511,437!fsrs,2028-06-18T04:05:11.679Z,743,742.58396283,1,2,8,0,0,2026-06-06T04:05:11.679Z-->
- systems analysis
    - systems analysis / architectural analysis ::@:: It focuses on _understanding_ and _designing_ the overall structure. It defines _subsystems_, their _interfaces_ providing _services_, and how they hide internal details \(_information hiding_\). <p> _Nonfunctional requirements_ are highly dependent on this. <!--SR:!fsrs,2029-01-14T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-09T00:00:00.000Z!fsrs,2029-01-09T00:00:00.000Z,916,915.82894508,1,2,8,0,0,2026-07-08T00:00:00.000Z-->
        - systems analysis / architectural analysis / subsystems ::@:: _Divide-and-conquer_ splits the system into many _subsystems_, which can be worked on independently and in parallel with others. <p> They are then organized in _layers_. In a layer, subsystems may be further divided into _partitions_. This create a _subsystem hierarchy_. <!--SR:!fsrs,2029-01-05T00:00:00.000Z,911,911.26637911,1,2,8,0,0,2026-07-09T00:00:00.000Z!fsrs,2029-01-03T00:00:00.000Z,911,911.26637911,1,2,8,0,0,2026-07-07T00:00:00.000Z-->
        - system analysis / architectural analysis / layers ::@:: Subsystems are _typically_ arranged in a stack of 3—5 layers where each layer can depend only on the one _directly_ below it (_closed_; lower coupling, higher overhead) or on any lower layer (_open_; higher coupling, lower overhead), trading off coupling for overhead. <!--SR:!fsrs,2029-01-22T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-12T00:00:00.000Z!fsrs,2028-06-09T05:19:42.867Z,734,734.14350068,1,2,8,0,0,2026-06-06T05:19:42.867Z-->
            - system analysis / architectural analysis / layers / example ::@:: typical: \(top\) application-specific &gt; application-general &gt; middleware &gt; system-software \(bottom\) <!--SR:!fsrs,2028-06-25T03:57:46.721Z,750,750.321303,1,2,8,0,0,2026-06-06T03:57:46.721Z!fsrs,2029-01-16T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-11T00:00:00.000Z-->
        - system analysis / architectural analysis / partitions ::@:: Within a single layer, subsystems are split into distinct _services_. <!--SR:!fsrs,2029-01-22T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-12T00:00:00.000Z!fsrs,2029-01-09T00:00:00.000Z,916,915.82894508,1,2,8,0,0,2026-07-08T00:00:00.000Z-->
    - systems analysis / architectural decisions ::@:: They are driven primarily by _nonfunctional requirements_: _availability_ (redundant subsystems), _maintainability_ \(small self-contained subsystems\), _performance_ (less subsystems), and _safety_ and _security_ (use closed layering; the innermost layer to encapsulate critical subsystems). <!--SR:!fsrs,2029-01-14T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-09T00:00:00.000Z!fsrs,2028-06-20T04:41:49.171Z,745,745.27022976,1,2,8,0,0,2026-06-06T04:41:49.171Z-->
    - systems analysis / architectural patterns ::@:: It is a reusable _blueprint_ that dictates how software components are organized and connected within a system. It prescribes the overall _decomposition_ of the system, governs _global control flow_, defines _error-handling policies_, and specifies inter-module or component _communication protocols_. <!--SR:!fsrs,2028-06-16T03:50:11.118Z,741,740.91855381,1,2,8,0,0,2026-06-06T03:50:11.118Z!fsrs,2029-01-16T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-11T00:00:00.000Z-->
        - systems analysis / architectural patterns / examples ::@:: broker, client—server \(three-tier, peer-to-peer\), model—view—controller \(MVC\), multilayer, pipe-and-filter, repository, transaction processing, etc. <!--SR:!fsrs,2028-02-07T00:00:00.000Z,575,575.41853392,1,2,8,0,0,2026-07-12T00:00:00.000Z!2028-05-05,719,457-->
        - systems analysis / architectural patterns / multilayer ::@:: For example, top layer for presentation \(UI\), middle for business logic, bottom for services; essentially subsystem layers, with each exposing a clean API. <!--SR:!fsrs,2028-06-19T03:53:34.616Z,744,744.23844977,1,2,8,0,0,2026-06-06T03:53:34.616Z!fsrs,2028-12-20T00:00:00.000Z,898,897.55802685,1,2,8,0,0,2026-07-06T00:00:00.000Z-->
        - systems analysis / architectural patterns / repository ::@:: To _centralize data management_ using repository-dictated triggers or subsystem-dictated locks. <p> High coupling, and risk of performance bottleneck or tight coupling if not designed carefully. <!--SR:!2027-08-17,482,437!fsrs,2029-01-22T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-12T00:00:00.000Z-->
        - systems analysis / architectural patterns / client—server ::@:: To _separate_ and _distribute_ system functionalities. <p> - peer-to-peer: Each subsystem can both be a client or server. Control flow is independent except synchronization. <br/> - three-tier: A server communicates with clients \(internet\) and a database \(intranet\). <!--SR:!fsrs,2029-01-20T00:00:00.000Z,925,924.94387217,1,2,8,0,0,2026-07-10T00:00:00.000Z!fsrs,2028-06-19T05:20:42.236Z,744,744.23844977,1,2,8,0,0,2026-06-06T05:20:42.236Z-->
        - systems analysis / architectural patterns / broker ::@:: It _distributes_ system responsibilities _transparently_ across multiple nodes, acting as an intermediary that mediates requests between clients and servers. It is often implemented with the _proxy design pattern_, which hides the complexity of remote communication from the caller. <!--SR:!fsrs,2028-06-24T04:24:50.504Z,749,748.64881018,1,2,8,0,0,2026-06-06T04:24:50.504Z!2028-05-04,719,457-->
            - systems analysis / architectural patterns / broker / examples ::@:: Classic instances include CORBA's Common Object Request Broker Architecture and Microsoft's COM (Component Object Model), both of which provide a broker-based mechanism for locating and invoking distributed objects. <!--SR:!fsrs,2029-07-11T00:00:00.000Z,1038,1037.79738813,1,2,9,0,0,2026-09-07T00:00:00.000Z!fsrs,2028-10-09T00:00:00.000Z,819,819.26084998,1,2,8,0,0,2026-07-13T00:00:00.000Z-->
        - systems analysis / architectural patterns / transaction processing ::@:: It focuses on routing each incoming request to the appropriate specialized subsystem, called a _handler_. A central _transaction dispatcher_ examines the input transaction and dispatches it—either as a procedure call or a message—to the handler that is equipped to process that specific type of work. <!--SR:!2028-04-27,712,457!fsrs,2028-06-07T04:24:49.157Z,732,732.42029231,1,2,8,0,0,2026-06-06T04:24:49.157Z-->
            - systems analysis / architectural patterns / transaction processing / examples ::@:: This approach is common in database engines, where the dispatcher routes SQL commands to dedicated handlers for query execution, transaction logging, or concurrency control. <!--SR:!fsrs,2029-07-22T00:00:00.000Z,1047,1046.74410303,1,2,9,0,0,2026-09-09T00:00:00.000Z!fsrs,2029-11-11T00:00:00.000Z,1136,1135.60456823,1,2,9,0,0,2026-10-02T00:00:00.000Z-->
        - systems analysis / architectural patterns / pipe-and-filter ::@:: It promotes _flexibility_, _modifiability_ and _reusability_ by arranging subsystems as a _pipeline_ of independent filters that each transform a data stream. An input flows through the chain, with each filter executing concurrently to produce an output for the next stage; the overall system can be assembled or extended simply by adding, removing or rearranging filters. <!--SR:!fsrs,2028-06-13T05:17:18.889Z,738,737.55414905,1,2,8,0,0,2026-06-06T05:17:18.889Z!2028-04-18,705,457-->
            - systems analysis architectural patterns / pipe-and-filter / examples ::@:: Classic examples include UNIX shells, where commands are linked via pipes to form complex processing pipelines, e.g. `cat file | grep pattern | sort`. <!--SR:!fsrs,2029-11-09T00:00:00.000Z,1134,1134.11056476,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2029-07-16T00:00:00.000Z,1042,1042.27212162,1,2,9,0,0,2026-09-08T00:00:00.000Z-->
        - systems analysis / architectural patterns / model—view—controller \(MVC\) ::@:: It is a design pattern that separates the user interface from the underlying data and business logic. The _model_ holds the core data structures and state; the _view_ renders this data to the screen and presents controls for interaction; the _controller_ mediates between the two, handling user actions, updating the model, and refreshing the view. The _observer design pattern_ is typically used to update the view when the model changes. <p> This decoupling improves _maintainability_ and allows _independent_ evolution of presentation \(_user interface_\), data, and control logic. <!--SR:!fsrs,2028-06-25T05:20:29.556Z,750,750.321303,1,2,8,0,0,2026-06-06T05:20:29.556Z!fsrs,2028-06-09T05:17:20.376Z,734,734.14350068,1,2,8,0,0,2026-06-06T05:17:20.376Z-->
        - systems analysis / architectural patterns / design patterns ::@:: - broker: uses _proxy_ <br/> - model—view—controller \(MVC\): uses _observer_ <br/> - others: uses _factory_, _singleton_, _strategy_, etc. <!--SR:!fsrs,2028-12-31T00:00:00.000Z,907,906.70040157,1,2,8,0,0,2026-07-08T00:00:00.000Z!fsrs,2029-01-16T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-11T00:00:00.000Z-->
        - systems analysis / architectural patterns / decisions ::@:: Choose patterns that satisfy the dominant non-functional goals (e.g., performance or maintainability). Combine patterns when necessary (e.g., multilayer + repository). <p> Because real-world systems are complex, large projects typically combine several patterns—each applied to different subsystems—to achieve the desired structure and behavior. <!--SR:!fsrs,2029-01-16T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-11T00:00:00.000Z!fsrs,2028-06-14T05:19:28.269Z,739,739.24202281,1,2,8,0,0,2026-06-06T05:19:28.269Z-->
- [UML](UML.md)
    - [§ analysis models](UML.md#analysis%20models)
    - [§ analysis classes](UML.md#analysis%20classes)
    - [§ boundary classes](UML.md#boundary%20classes)
    - [§ entity classes](UML.md#entity%20classes)
    - [§ control classes](UML.md#control%20classes)
    - [§ design models](UML.md#design%20models)
    - [§ design classes](UML.md#design%20classes)
    - [§ active classes](UML.md#active%20classes)
    - [§ cohesion and coupling](UML.md#cohesion%20and%20coupling)
    - [§ cohesion](UML.md#cohesion)
    - [§ coupling](UML.md#coupling)
    - [§ SOLID principles](UML.md#SOLID%20principles)
- quiz: [quiz 15](questions/quiz%2015.md)
- [UML](UML.md)
    - [§ state machine diagrams](UML.md#state%20machine%20diagrams)
    - [§ states](UML.md#states)
    - [§ initial and final states](UML.md#initial%20and%20final%20states)
    - [§ transitions](UML.md#transitions)
    - [§ events](UML.md#events)
    - [§ actions and activities](UML.md#actions%20and%20activities)
    - [§ composite states](UML.md#composite%20states)
    - [§ sequential composite states](UML.md#sequential%20composite%20states)
    - [§ concurrent composite states](UML.md#concurrent%20composite%20states)
- quiz: [quiz 16](questions/quiz%2016.md)
- [questions § week 10 pre-lecture](questions/index.md#week%2010%20pre-lecture)

## week 10 lecture 1

- datetime: 2025-11-05T12:30:00+08:00/2025-11-05T14:20:00+08:00, PT1H50M
- topic: white-box testing; black-box testing; regression testing; testing; unit testing; software testing; integration testing; system testing; acceptance testing
- [§ week 9 pre-lecture](#week%209%20pre-lecture)
- [questions § week 10 lecture 1](questions/index.md#week%2010%20lecture%201)

## week 10 lab 1

- datetime: 2025-11-06T18:00:00+08:00/2025-11-06T19:50:00+08:00, PT1H50M
- status: unscheduled

## week 11 pre-lecture

- topic: software design pattern; strategy pattern; observer pattern; mediator pattern; proxy pattern; bridge pattern; singleton pattern; factory pattern; anti-pattern; spaghetti code; god class
- [software design patterns](software%20design%20patterns.md)
    - [§ application](software%20design%20patterns.md#application)
    - [§ problems with inheritance](software%20design%20patterns.md#problems%20with%20inheritance)
    - [§ principles](software%20design%20patterns.md#principles)
    - [§ strategy pattern](software%20design%20patterns.md#strategy%20pattern)
    - [§ categories](software%20design%20patterns.md#categories)
    - [§ documentation](software%20design%20patterns.md#documentation)
    - [§ observer pattern](software%20design%20patterns.md#observer%20pattern)
- quiz: [quiz 17](questions/quiz%2017.md)
- [software design patterns](software%20design%20patterns.md)
    - [§ mediator pattern](software%20design%20patterns.md#mediator%20pattern)
    - [§ proxy pattern](software%20design%20patterns.md#proxy%20pattern)
    - [§ bridge pattern](software%20design%20patterns.md#bridge%20pattern)
    - [§ singleton pattern](software%20design%20patterns.md#singleton%20pattern)
    - [§ factory pattern](software%20design%20patterns.md#factory%20pattern)
    - [§ usage](software%20design%20patterns.md#usage)
    - [§ advantages](software%20design%20patterns.md#advantages)
    - [§ disadvantages](software%20design%20patterns.md#disadvantages)
    - [§ anti-patterns](software%20design%20patterns.md#anti-patterns)
    - [§ spaghetti code](software%20design%20patterns.md#spaghetti%20code)
    - [§ god class](software%20design%20patterns.md#god%20class)
- quiz: [quiz 18](questions/quiz%2018.md)
- [questions § week 11 pre-lecture](questions/index.md#week%2011%20pre-lecture)

## week 11 lecture 1

- datetime: 2025-11-12T12:30:00+08:00/2025-11-12T14:20:00+08:00, PT1H50M
- topic: systems design; systems analysis; use case analysis; analysis class; design class; cohesion; coupling; SOLID principles; state machine diagram
- [§ week 10 pre-lecture](#week%2010%20pre-lecture)
- [questions § week 11 lecture 1](questions/index.md#week%2011%20lecture%201)

## week 11 lab 1

- datetime: 2025-11-13T18:00:00+08:00/2025-11-13T19:50:00+08:00, PT1H50M
- status: unscheduled

## week 12 pre-lecture

- topic: software quality assurance; product quality; project quality; process quality; people quality; software project management; software development plan; project tracking and control
- [software quality assurance](software%20quality%20assurance.md)
    - [§ overview](software%20quality%20assurance.md#overview)
    - [§ purpose and importance](software%20quality%20assurance.md#purpose%20and%20importance)
    - [§ aspects](software%20quality%20assurance.md#aspects)
    - [§ activities](software%20quality%20assurance.md#activities)
    - [§ standards](software%20quality%20assurance.md#standards)
    - [§ metrics](software%20quality%20assurance.md#metrics)
    - [§ product quality](software%20quality%20assurance.md#product%20quality)
    - [§ design goals](software%20quality%20assurance.md#design%20goals)
    - [§ system design metrics](software%20quality%20assurance.md#system%20design%20metrics)
    - [§ implementation metrics](software%20quality%20assurance.md#implementation%20metrics)
    - [§ reliability approaches](software%20quality%20assurance.md#reliability%20approaches)
    - [§ project quality](software%20quality%20assurance.md#project%20quality)
    - [§ formal technical reviews](software%20quality%20assurance.md#formal%20technical%20reviews)
    - [§ software configuration management](software%20quality%20assurance.md#software%20configuration%20management)
    - [§ process quality](software%20quality%20assurance.md#process%20quality)
    - [§ ISO 9000-3](software%20quality%20assurance.md#ISO%209000-3)
    - [§ SEI Capability Maturity Model](software%20quality%20assurance.md#SEI%20Capability%20Maturity%20Model)
    - [§ people quality](software%20quality%20assurance.md#people%20quality)
    - [§ People Capability Maturity Model](software%20quality%20assurance.md#People%20Capability%20Maturity%20Model)
- quiz: [quiz 19](questions/quiz%2019.md)
- [software project management](software%20project%20management.md)
    - [§ purpose](software%20project%20management.md#purpose)
    - [§ software development plan](software%20project%20management.md#software%20development%20plan)
    - [§ deliverables](software%20project%20management.md#deliverables)
    - [§ development environment](software%20project%20management.md#development%20environment)
    - [§ work-breakdown structure](software%20project%20management.md#work-breakdown%20structure)
    - [§ staffing and organization](software%20project%20management.md#staffing%20and%20organization)
    - [§ schedules](software%20project%20management.md#schedules)
    - [§ Gantt chart](software%20project%20management.md#Gantt%20chart)
    - [§ PERT chart](software%20project%20management.md#PERT%20chart)
    - [§ estimates](software%20project%20management.md#estimates)
    - [§ function-point counting](software%20project%20management.md#function-point%20counting)
    - [§ PERT estimation](software%20project%20management.md#PERT%20estimation)
    - [§ planning poker](software%20project%20management.md#planning%20poker)
    - [§ parametric models](software%20project%20management.md#parametric%20models)
    - [§ estimation risk mitigation](software%20project%20management.md#estimation%20risk%20mitigation)
    - [§ metrics plan](software%20project%20management.md#metrics%20plan)
    - [§ risk planning](software%20project%20management.md#risk%20planning)
    - [§ time-phased budget](software%20project%20management.md#time-phased%20budget)
    - [§ project tracking and control](software%20project%20management.md#project%20tracking%20and%20control)
    - [§ project tracking and control methods](software%20project%20management.md#project%20tracking%20and%20control%20methods)
- quiz: [quiz 20](questions/quiz%2020.md)
- [questions § week 12 pre-lecture](questions/index.md#week%2012%20pre-lecture)

## week 12 lecture 1

- datetime: 2025-11-19T12:30:00+08:00/2025-11-19T14:20:00+08:00, PT1H50M
- topic: software design pattern; strategy pattern; observer pattern; mediator pattern; proxy pattern; bridge pattern; singleton pattern; factory pattern; anti-pattern; spaghetti code; god class
- [§ week 11 pre-lecture](#week%2011%20pre-lecture)
- [questions § week 12 lecture 1](questions/index.md#week%2012%20lecture%201)
- assignment: [activity 2 - documentation](assignments/activity%202%20-%20documentation/index.md)
- assignment: [activity 2 - source code](assignments/activity%202%20-%20source%20code/index.md)

## week 12 lab 1

- datetime: 2025-11-20T18:00:00+08:00/2025-11-20T19:50:00+08:00, PT1H50M
- status: unscheduled

## week 13 pre-lecture

- topic: \(none\)
- [questions § week 13 pre-lecture](questions/index.md#week%2013%20pre-lecture)

## week 13 lecture 1

- datetime: 2025-11-26T12:30:00+08:00/2025-11-26T14:20:00+08:00, PT1H50M
- topic: final examination review
- [§ week 12 pre-lecture](#week%2012%20pre-lecture)
- [§ final examination](#final%20examination)
- [questions § week 13 lecture 1](questions/index.md#week%2013%20lecture%201)

---

- multiple choice questions (1+2: 20~30%)
- short-answer questions (1+2: 20~30%)
- class diagram (20~30%; difficult)
- basis path testing (10~15%)
- state machine diagram (10%; difficult)
- design patterns: design principles (10%)
- black-box testing (10%)

## week 13 lab 1

- datetime: 2025-11-27T18:00:00+08:00/2025-11-27T19:50:00+08:00, PT1H50M
- status: unscheduled

## final examination

- datetime: 2025-12-09T08:30:00+08:00/2025-12-09T10:30:00+08:00, PT2H
- venue: LG4 Multi-purpose Room (Lift 6), Academic Building
- format
    - calculator: no
    - cheatsheet: no
    - referencing: closed book, closed notes
    - provided: \(none\)
    - questions: question ×8 \(with subquestions\)
- grades: 84/100 → 89/100
    - statistics
        - timestamps: 2025-12-09T21:09:28+08:00 → 2025-12-11T19:49:30+08:00
        - mean: 62.77 (provided: 62.77298851) → 65.21
        - standard deviation: ? (provided: 11.07796413) → ?
        - low: 29.5 (provided: 29.5) → 29.5
        - lower quartile: 56 → 58.31
        - median: 63 → 66.25
        - upper quartile: 71.19 → 73.5
        - high: 86.5 (provided: 86.5) → 89
        - data: ? → ?
        - graph: ? → ?
    - breakdown
        - question 1 \(multiple choice questions ×12\): 6/6 → 6/6
        - question 2 \(true-or-false questions ×10\): 5/5 → 5/5
        - question 3 \(short questions\): 24/24 → 24/24
        - question 4 \(UML diagram\): 28/30 → 28/30
        - question 5 \(basis path testing\): 5/15 → 10/15
        - question 6 \(state machine diagram\): 9/9 → 9/9
        - question 7 \(software design patter principles ×4\): 4/4 → 4/4
        - question 8 \(boundary value testing ×2\): 4/7 → 4/7
- report
    - software development process / prototyping (–1) ::@:: It is part of the _definition_ lifecycle phase, not the _elaboration_ lifecycle phase. <!--SR:!fsrs,2028-07-23T00:00:00.000Z,673,672.96957377,1,2,9,0,0,2026-09-19T00:00:00.000Z!fsrs,2029-10-07T00:00:00.000Z,1109,1109.05879859,1,2,9,0,0,2026-09-24T00:00:00.000Z-->
    - UML diagram / long paragraphs (0) ::@:: 5 very long paragraphs in 3 pages. Many information are useless or already provided in the given initial attributes or the UML diagram. Only very few attributes and several UML elements need to be added. <!--SR:!fsrs,2028-07-09T00:00:00.000Z,664,664.43525732,1,2,9,0,0,2026-09-14T00:00:00.000Z!fsrs,2029-11-10T00:00:00.000Z,1136,1135.60456823,1,2,9,0,0,2026-10-01T00:00:00.000Z-->
    - UML diagram / XOR constraints (–2) ::@:: Missing `{xor}` constraint between two schedule associations. The two associations connect the same two objects. They both have a multiplicity of `1` on one side and `*` on the other. <p> Originally I wanted to add it, but then decided to remove it because I thought then the object that can be linked to `*` number of the other object can only have one of the associations. Turns out it is okay to add in this case. <p> And some research online reveals that the semantics of the `{xor}` constraint is not that clear anyway... see ["Opposing views on the UML {xor} constraint"](https://stuartgunter.wordpress.com/2011/04/03/opposing-views-on-the-uml-xor-constraint/) ([archived](https://web.archive.org/web/20251211140959/https://stuartgunter.wordpress.com/2011/04/03/opposing-views-on-the-uml-xor-constraint/)). <!--SR:!fsrs,2028-08-03T00:00:00.000Z,681,681.49070063,1,2,9,0,0,2026-09-22T00:00:00.000Z!fsrs,2028-07-31T00:00:00.000Z,679,678.65176459,1,2,9,0,0,2026-09-21T00:00:00.000Z-->
    - basis path testing / VBA `Raise` (–5) ::@:: `Raise` should be throwing an exception, so it should exit the function early. But the official solution treats it as a normal statement. Hmm... I should ask if I remember this. <!--SR:!fsrs,2029-10-09T00:00:00.000Z,1109,1109.05879859,1,2,9,0,0,2026-09-26T00:00:00.000Z!fsrs,2029-11-11T00:00:00.000Z,1136,1135.60456823,1,2,9,0,0,2026-10-02T00:00:00.000Z-->
    - basis path testing / test value format (–5; +5) ::@:: The test value format the solution wants looks like `(field) = (value) AND (field) = (value)`, but I did not write it that way. And the example test value it provides do not provide any clue of this. <!--SR:!fsrs,2029-10-30T00:00:00.000Z,1127,1126.76629501,1,2,9,0,0,2026-09-29T00:00:00.000Z!fsrs,2028-07-27T00:00:00.000Z,676,675.81135981,1,2,9,0,0,2026-09-20T00:00:00.000Z-->
    - boundary value testing / multiple conditions (–3) ::@:: The problem defines a valid input by three conditions: at least six characters, the first character is restricted, and the second and third characters are also restricted. <p> For each condition, define a domain for violating at least that condition. Finally add a "everything-else" domain, which are the valid inputs. <p> For boundary value tests, a minimum of 3 (instead of 5 that I wrote) test values are enough. The 3 test values comes from n−1, n, and n+1 boundary tests to test for at least six characters. Then make the n−1 test value to also violate the other two conditions to reuse it. <!--SR:!fsrs,2028-11-21T00:00:00.000Z,847,847.01881638,1,2,8,0,0,2026-07-28T00:00:00.000Z!fsrs,2028-08-07T00:00:00.000Z,684,684.3281766,1,2,9,0,0,2026-09-23T00:00:00.000Z-->
- check
    - datetime: 2025-12-10T11:30:00+08:00/2025-12-10T12:30:00+08:00, PT1H
    - venue: Lecture Theater G, Academic Building
    - report
        - basis path testing / test value format (+5) ::@:: Luckily I wrote down my test value format... Regraded for everyone in the end. <!--SR:!fsrs,2029-11-11T00:00:00.000Z,1136,1135.60456823,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2029-10-04T00:00:00.000Z,1105,1104.62540439,1,2,9,0,0,2026-09-25T00:00:00.000Z-->

---

> Dear COMP3111 Students,
>
> Just a reminder about the final exam next week (09 Dec, TUE, 08:30-10:30). The exam is only 2hrs long. Please arrive the exam venue (LG4 Multi-purpose Room, Lift 6) at around 08:20. The exam is only __2hrs long__. It’s a __closed-book exam__, and it will cover __all the topics__ in COMP3111.
>
> \[redacted\]
>
> Regards, <br/>
> \[redacted\]

---

Q1 (Max: 6) = 6 ; Q2 (Max: 5) = 5 ; Q3 (Max: 24) = 23 ; Q4 (Max: 30) = 28 ; Q5 (Max: 15) = 5 ; Q6 (Max: 9) = 9 ; Q7 (Max: 4) = 4 ; Q8 (Max: 7) = 4 ; Total (Max: 100) = 84 ;

---

> Dear Students,
>
> The final exam marks have been released on Canvas. You can also check the question-wise scores in the comments.
>
> The final exam stats  are as follows:
>
> Max                          86.5 <br/>
> Min                          29.5 <br/>
> Average               62.77298851 <br/>
> Standard deviation    11.07796413
>
> We will have our paper checking session tomorrow. See the details below:
>
> <u>COMP3111 Exam appeal session</u>
>
> &emsp; Date: 10 Dec 2025 (Wed)
>
> &emsp; Time: 11:30 am - 12:30 pm (1 hour duration)
>
> &emsp; Venue:__LTG__
>
> __Things to consider when you come for the paper checking session:__
>
> 1) Please bring your student ID and give it to the TA to get your exam. Return the exam paper to get your student ID back
> 2) Please don't take pictures/videos of your exam and exam solution (if we catch someone taking pictures/videos, we will take strict action)
> 3) Please don't leave the exam checking venue with the exam or the exam solution
> 4) We will have a limited number of exam solutions available in the venue (10 copies only), so you have to share the solution with others.
> 5) If you cannot join tomorrow's paper checking session, you can ask your friend to check the exam on your behalf. One student can get and check one paper at a time.
> 6) There will be no other paper checking session after tomorrow.
> 7) If any mark changes in any question, please mention it to TA so that TA can mark down the changes for you on a seprate sheet.
>
> Regards, <br/>
> COMP3111 Teaching Team

---

Q1 (Max: 6) = 6 ; Q2 (Max: 5) = 5 ; Q3 (Max: 24) = 23 ; Q4 (Max: 30) = 28 ; Q5 (Max: 15) = 10 ; Q6 (Max: 9) = 9 ; Q7 (Max: 4) = 4 ; Q8 (Max: 7) = 4 ; Total (Max: 100) = 89 ;

## aftermath

### total

- grades: 94.8/100
    - statistics: ?
