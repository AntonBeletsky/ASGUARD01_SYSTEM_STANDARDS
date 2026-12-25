# V-Model Software Development Methodology

> **Final reference edition — Version 1.1.0**

**Document type:** Software Development Lifecycle (SDLC) Methodology  
**Document status:** Final reference edition; ready for controlled project adoption  
**Version:** 1.1.0  
**Last reviewed:** 2026-12-25  
**Language:** English  
**Recommended filename:** `v-model-software-development-methodology.md`

---

## Document Purpose and Usage

### 1. Purpose

This document defines a comprehensive, practical reference methodology for planning, engineering, verifying, validating, delivering, operating, maintaining, and retiring software systems using a **V-Model lifecycle** (Verification and Validation Model). It combines the V-shaped relationship between definition/design and corresponding test levels with the governance, configuration, risk, security, and operational controls needed to apply the model in real software projects.

It establishes a common lifecycle, phase objectives, required activities, decision gates, expected deliverables, testing relationships, governance rules, and minimum quality controls. It is intended to make development work repeatable, auditable, and traceable from the original business need to the released software and its operational evidence.

The methodology is designed to answer five questions throughout a project:

1. **What problem must the software solve?**
2. **What must the system do, and under what constraints?**
3. **How will the system be designed and implemented?**
4. **How will each requirement and design decision be verified?**
5. **What evidence proves that the delivered system is fit for its intended use?**

### 2. Why the V-Model Is Used

The V-Model makes verification and validation an integral part of development rather than activities postponed until coding is complete. Requirements and design decisions on the left side of the V are paired with corresponding test levels on the right side.

This relationship provides the following benefits:

- Early planning of test objectives, methods, environments, data, and acceptance criteria.
- Clear links between stakeholder needs, system requirements, architecture, detailed design, implementation, and test evidence.
- Earlier discovery of ambiguity, inconsistency, omissions, and design risks.
- Defined review and approval points before work proceeds to dependent phases.
- Evidence-based release decisions and improved auditability.
- Better control of complex, safety-relevant, regulated, security-sensitive, or contractually constrained projects.

The V-Model is especially useful when requirements can be baselined and when the cost of defects, uncontrolled change, or undocumented decisions is high.

### 3. Scope

This methodology covers the software lifecycle from project initiation and stakeholder needs through requirements engineering, system and software design, implementation, verification, validation, release, operation, maintenance, and retirement planning.

The central V-shaped lifecycle has four principal definition/design levels on the left, one realization point at the bottom, and four corresponding verification/validation levels on the right:

| Left side: definition and design | Bottom: realization | Right side: verification and validation |
|---|---|---|
| Stakeholder / user requirements | Implementation | Acceptance testing |
| System requirements and system design | Implementation | System testing |
| Architecture / high-level design | Implementation | Integration testing |
| Detailed design | Implementation | Unit / component testing |

Project governance, deployment, operations, maintenance, and retirement surround and extend this core lifecycle. They are included here so the methodology can be applied to a complete product lifecycle rather than to coding and testing alone.

### 4. Intended Audience

This methodology is intended for:

- Product owners, business analysts, and customer representatives.
- Project managers, delivery managers, and engineering leads.
- System architects, software architects, and technical leads.
- Developers and configuration/build engineers.
- Quality assurance engineers and test managers.
- Security, reliability, usability, performance, and other specialist engineers.
- Operations, site reliability, deployment, and support teams.
- Auditors, reviewers, and stakeholders who approve project outcomes.

### 5. How to Use This Document

Use this document as a project-level lifecycle standard. At project initiation, the responsible team must tailor it to the product's size, criticality, delivery model, regulatory obligations, technology, and risk profile.

A project may simplify or combine activities, but it must not silently remove necessary controls. Any omitted, combined, or replaced activity must be justified in the **Project Tailoring Record**. The project must retain sufficient evidence to show that requirements were understood, design decisions were reviewed, risks were controlled, tests were completed, and release criteria were met.

This methodology does not prescribe a specific programming language, framework, architecture style, project-management method, test automation tool, or deployment platform.

### 5.1 Document Authority and Project Conformance

This document is an engineering methodology and reference baseline. It becomes a project requirement only when adopted by an organization, contract, project charter, quality plan, or other authorized governance record. The project must identify the adopted version and approved tailoring decisions.

Conformance means that the project has applied the relevant practices and retained the required evidence for its declared scope. It does **not** mean that the project is automatically certified against an ISO, IEC, IEEE, regulatory, or industry standard. Where an external obligation applies, the project must create an explicit compliance or assurance mapping to the authoritative source and retain evidence for each applicable obligation.

### 5.2 Tailoring and Proportionality

The methodology defines a complete reference lifecycle, not a requirement to produce every possible document on every project. A small product may use concise records and automated evidence; a safety-critical or regulated product may require formal specifications, independent reviews, configuration audits, and stronger verification independence. Tailoring may reduce ceremony, combine artifacts, or automate checks, but it must not remove a control needed to manage an identified risk or satisfy an external obligation.

### 5.3 Normative Language

The terms **must** and **shall** identify mandatory controls when this methodology is adopted as the project baseline. **Should** identifies a recommended practice that may be tailored with rationale. **May** identifies an allowed option. These words do not override applicable law, regulation, contract, or a formally adopted higher-level organizational policy.

### 6. Terminology

| Term | Definition |
|---|---|
| Acceptance criteria | Observable conditions or thresholds used by an authorized stakeholder to decide whether a requirement, increment, or product outcome is acceptable. |
| Baseline | An approved, identified, and version-controlled work product or set of work products that may be changed only through controlled change management. |
| Change request | A formally recorded proposal to modify a requirement, design, implementation, test, configuration item, or release baseline. |
| Configuration item | A work product or resource selected for configuration control because its identity, version, or relationships must be managed. |
| Entry criteria | Conditions that must be satisfied before a phase, review, test cycle, or gate may begin. |
| Exit criteria | Conditions and evidence that must be satisfied before a phase, review, test cycle, or gate may be considered complete. |
| Quality gate | A documented decision point at which defined entry/exit criteria, evidence, risks, and unresolved findings are evaluated by an authorized decision-maker. |
| Release candidate | A uniquely identified build or package proposed for release and subject to final verification, validation, and authorization. |
| Requirement | A documented, necessary, clear, feasible, traceable, and verifiable statement of a capability, quality, constraint, or condition. |
| SBOM | Software Bill of Materials: a structured inventory of software components and dependencies included in a product or release. |
| Stakeholder need | A capability, outcome, concern, or constraint that a stakeholder expects the system or service to address. |
| Technical debt | A recorded consequence of a design or implementation choice that may increase future change cost, complexity, or risk. |
| Test case | A documented set of preconditions, inputs, actions, and expected results used to assess a specified behavior or property. |
| Test level | A grouping of test activities by the scope of the test object, such as component/unit, integration, system, or acceptance. |
| Test oracle | A source or method used to determine whether an observed test result is correct, such as a specification, invariant, independent calculation, reference implementation, or approved threshold. |
| Test type | A grouping by test objective or quality characteristic, such as functional, performance, security, usability, accessibility, or reliability testing. A test type may be applied at multiple test levels. |
| Traceability | A documented relationship between stakeholder needs, requirements, design elements, implementation items, tests, defects, and release evidence. |
| Validation | Evaluation, using objective evidence, that a product or system fulfils stakeholder needs and intended use in its actual or representative context. |
| Verification | Evaluation, using objective evidence, that a work product or system conforms to specified requirements, design definitions, or other approved criteria. |
| V-Model | A lifecycle model that pairs definition/design levels with corresponding verification and validation activities. |
| Work product | Any project artifact, including requirements, models, architecture decisions, source code, test scripts, reports, and release records. |

---

## 7. Core Philosophy and Principles

### 7.1 Requirements and Tests Must Be Connected

Every approved requirement must have an identifiable verification or validation method. A requirement without a means of checking it is not sufficiently defined. A test without a requirement, risk, design decision, or explicitly approved exploratory objective has unclear coverage value.

### 7.2 Quality Is Designed In

Quality is not created by testing alone. It is supported by clear requirements, sound architecture, detailed design, coding standards, reviews, automated checks, controlled integration, and operational readiness.

### 7.3 Test Planning Starts Early

Test strategy and test design begin while requirements and architecture are being developed. The team identifies what must be tested, how it can be tested, which environments and data are needed, and what evidence will be required.

### 7.4 Each Phase Produces Reviewable Evidence

A phase is complete only when its required outputs exist, have been reviewed, and meet their acceptance criteria. Completion is not defined solely by elapsed time or by the assertion that the work is finished.

### 7.5 Changes Must Be Controlled, Not Prohibited

The V-Model does not require requirements to remain unchanged forever. It requires changes to be assessed for impact, approved by the appropriate authority, reflected in affected artifacts, and retested where necessary.

### 7.6 Risk Determines Rigor

The depth of analysis, independence of review, level of documentation, test coverage, and approval authority must be proportional to product risk and consequence of failure.

### 7.7 Iteration Is Permitted Within a Controlled Lifecycle

The V-Model is often presented as a sequential structure, but teams may iterate within or between phases. Prototypes, incremental builds, sprint-based implementation, continuous integration, and repeated test cycles are compatible with the model when baselines, traceability, and decision gates remain controlled.

### 7.8 Evidence Must Be Reproducible

Important results must be reproducible from identified versions of source code, build tools, dependencies, configuration, test data, and environments. Test conclusions must reference the build and conditions under which they were obtained.

### 7.9 Independence Must Match Risk

The independence of reviews, tests, and approval decisions must be proportionate to the consequence of failure and applicable obligations. Independence may range from peer review within a small team to a separate verification team or an external assessor. The project must document the rationale where independence is a material assurance control.

### 7.10 Operational Quality Is Product Quality

The product is not complete merely because it passes pre-release tests. Deployability, observability, recoverability, maintainability, supportability, and controlled retirement must be designed and assessed as lifecycle concerns.

### 7.11 No Evidence, No Claim

A project must not claim that a requirement is satisfied, a test has passed, a control is implemented, or a release is approved without identifiable evidence and an accountable decision. Verbal assurance may support a discussion, but it does not replace required project records.

---

## Document Navigation

| Part | Content | Primary question answered |
|---|---|---|
| Front matter | Purpose, scope, terms, and principles | Why does this methodology exist and how is it governed? |
| I | Lifecycle structure | How does the V-Model work and how are its levels paired? |
| II | Definition and design (P0–P4) | What is needed and how is the solution specified? |
| III | Realization (P5) | How is the approved design implemented and built? |
| IV | Verification and validation (P6–P9) | What evidence shows conformance and fitness for use? |
| V | Release and product lifecycle (P10–P11) | How is the product deployed, operated, maintained, and retired? |
| VI | Cross-cutting engineering controls | Which controls preserve quality, security, risk management, and traceability? |
| VII | Governance, metrics, and tailoring | Who decides, how is progress measured, and how is the method adapted? |
| VIII | Project artifacts | Which records and engineering artifacts should be maintained? |
| IX | Practical execution procedure | How is the lifecycle applied from initiation to operation? |
| X | Checklists and templates | What reusable controls and record structures are available? |
| XI | Misinterpretations, standards, and completion | What must be avoided, and when is a release complete? |

# Part I — Lifecycle Structure

## 8. Overview of the V-Model

The V-Model has a left branch, a realization point, and a right branch.

- **Left branch — definition and decomposition:** establish stakeholder needs, derive system requirements, define the architecture, and specify detailed component behavior.
- **Bottom — implementation:** translate the approved design into source code, configuration, data structures, and deployable software components.
- **Right branch — integration, verification, and validation:** progressively verify components, their interactions, the complete system, and finally the product's suitability for its intended use.

The exact names and number of engineering levels may vary by organization. This methodology uses four principal definition/design levels and four corresponding test levels.

### 8.1 Phase-to-Test-Level Mapping

| Definition / design activity | Primary corresponding test level | Main question answered |
|---|---|---|
| Stakeholder and user requirements | Acceptance testing | Does the delivered product meet stakeholder needs and intended use? |
| System requirements and system design | System testing | Does the complete system satisfy its specified functional and non-functional requirements? |
| Architecture and high-level design | Integration testing | Do the components and subsystems interact according to their interfaces and architectural contracts? |
| Detailed design | Unit / component testing | Does each implemented unit behave according to its detailed design and local contracts? |
| Implementation | Code review, static analysis, build checks, and developer tests | Is the implementation internally consistent, buildable, maintainable, and compliant with engineering standards? |

The mapping is not a claim that each test level can prove every aspect of its paired artifact. Reviews, analysis, inspection, simulation, and operational evidence may also be required.

### 8.1.1 Test Levels and Test Types Are Different Concepts

The V-shaped right branch describes **test levels**: component/unit, integration, system, and acceptance. Test **types** describe what is being evaluated. Functional, performance, security, usability, compatibility, reliability, resilience, accessibility, and recovery tests can be performed at one or more levels where meaningful. For example, security testing may include component-level input validation, integration-level trust-boundary tests, system-level penetration testing, and operational security validation.

A project must not treat every test type as a separate V-Model phase. The test strategy identifies the levels, types, techniques, coverage objectives, and evidence needed for the product's risks.

### 8.1.2 Verification and Validation Are Related but Not Interchangeable

Verification asks whether a specified work product or system conforms to its specification. Validation asks whether the product fulfils stakeholder needs and intended use. Requirements and design artifacts should themselves be validated before they are baselined; software validation should not be postponed until the final acceptance event. Acceptance testing is an important validation activity, but it is not the only possible validation method.

### 8.1.3 The Implementation Point Is Not a Testing Level

Implementation sits at the bottom of the V. Code review, static analysis, build checks, and developer tests provide implementation assurance and feed component verification. They do not replace formal component, integration, system, or acceptance evidence where those levels are applicable.

### 8.2 The V-Model Is a Traceability Structure, Not Just a Diagram

The practical value of the V-Model comes from maintaining links across the lifecycle. At minimum, the project should be able to navigate from:

**Stakeholder need → stakeholder requirement → system requirement → architecture element → detailed design element → code / configuration item → test case → test result → release decision.**

A link may be one-to-many or many-to-many. The project must record justified exceptions, such as requirements verified through analysis or code generated from a model.

## 9. Lifecycle Phases at a Glance

| ID | Phase | Position | Primary outcome |
|---|---|---|---|
| P0 | Initiation, feasibility, and governance | Lifecycle foundation | Authorized project, scope, risk approach, and delivery controls |
| P1 | Stakeholder needs and requirements | Upper-left | Approved statement of user and business needs |
| P2 | System requirements and system definition | Left | Complete, verifiable system requirement baseline |
| P3 | Architecture and high-level design | Left | Approved system structure, subsystem boundaries, and interface definitions |
| P4 | Detailed design | Lower-left | Implementation-ready component and interface specifications |
| P5 | Implementation and build | Bottom | Versioned, reproducible software components and build artifacts |
| P6 | Unit / component verification | Lower-right | Evidence that individual units satisfy detailed design and local requirements |
| P7 | Integration verification | Right | Evidence that integrated components satisfy interface and interaction contracts |
| P8 | System verification | Upper-right | Evidence that the complete system satisfies system requirements |
| P9 | Acceptance and validation | Upper-right / completion | Evidence that the product meets stakeholder needs and is fit for intended use |
| P10 | Release and deployment | Post-V / lifecycle transition | Approved, deployable release installed in the target environment |
| P11 | Operation, maintenance, and retirement | Product lifecycle | Controlled operation, change, support, and end-of-life handling |

P0 and P10–P11 are lifecycle governance and operations activities that surround or extend the central V. They are included to support end-to-end delivery.

### 9.1 Lifecycle Execution Rules

1. **Use increments when useful.** A product may pass through the V-model repeatedly for releases, increments, major features, or changed subsystems. Each increment must have an identifiable scope and evidence set.
2. **Allow justified concurrency.** Architecture, requirements refinement, test design, implementation of independent components, and operational planning may overlap when dependencies are understood and provisional decisions are controlled.
3. **Maintain baselines at useful boundaries.** A baseline may cover a whole product, a subsystem, an interface, or an increment. The scope and approval state must be clear.
4. **Re-enter affected phases after change.** A change is not automatically required to restart the entire lifecycle. Impact analysis determines which upstream decisions and downstream evidence must be revisited.
5. **Separate progress from approval.** Completion of tasks does not itself authorize progression through a gate. A designated authority records the gate decision.
6. **Keep the evidence chain intact.** Every release candidate must be linked to the source revision, build process, dependencies, configuration, test evidence, accepted deviations, and release decision.

### 9.2 Lifecycle Variants and Applicability

The V-Model can be applied to greenfield development, product enhancement, replacement systems, embedded software, software-intensive systems, platform engineering, and maintenance. For systems containing hardware, cloud infrastructure, third-party services, or operational procedures, the software V must be coordinated with the broader system lifecycle. The project must identify system-level dependencies that cannot be verified by software tests alone.

A V-model diagram is a planning and traceability aid; it must not be interpreted as proof that all work is strictly sequential or that a single fixed sequence is suitable for every project.

---

# Part II — Definition and Design (Left Side)

## 10. P0 — Initiation, Feasibility, and Governance

### 10.1 Purpose

Establish why the project exists, who is accountable for it, what boundaries apply, which risks matter, and how decisions and evidence will be managed. This phase prevents development from beginning without an agreed problem statement, realistic constraints, or clear authority.

#### Entry Criteria

- A business request, opportunity, incident, contractual obligation, regulatory trigger, or other documented reason for considering the work exists.
- A requester, sponsor, or interim decision owner is identified, or the organization's intake process assigns one.
- Any immediately known constraints, deadlines, or dependencies are made available for initial assessment.

#### Accountable Role and Contributors

The Sponsor or authorized Portfolio/Business Owner is accountable for project initiation. The Product Owner, Project/Delivery Manager, architecture, engineering, finance, security, privacy, legal, and operations representatives contribute as relevant.

### 10.2 Required Activities

1. Identify the business problem, opportunity, or operational need.
2. Identify stakeholders, users, sponsors, system owners, and affected external parties.
3. Define preliminary scope, exclusions, assumptions, dependencies, and constraints.
4. Assess technical, commercial, schedule, operational, security, privacy, and compliance feasibility.
5. Identify the applicable legal, contractual, regulatory, accessibility, and industry obligations.
6. Establish project roles, decision rights, escalation paths, and approval authorities.
7. Select the delivery strategy and define how the V-Model will be tailored.
8. Establish configuration management, document control, issue management, and change control.
9. Create an initial risk register and quality strategy.
10. Define the initial release concept, target environments, support expectations, and lifecycle ownership.

### 10.3 Expected Inputs

- Business case or request for change.
- Existing product and system documentation.
- Known business, technical, legal, and operational constraints.
- Preliminary budget, schedule, resource, and dependency information.

### 10.4 Required Outputs

- Project charter or initiation record.
- Problem statement and preliminary scope.
- Stakeholder register and responsibility assignment.
- Feasibility and high-level risk assessment.
- Project quality plan or quality approach.
- Tailoring record for this methodology.
- Initial configuration and change-management plan.
- Preliminary verification and validation strategy.
- Initial milestone plan and decision-gate schedule.

### 10.5 Exit Criteria / Quality Gate G0

Proceed when the project has an authorized sponsor or owner, a sufficiently clear purpose and scope, identified key stakeholders, an initial feasibility assessment, named decision authorities, and an approved plan for requirements and quality management.

### 10.6 Common Failure Modes

- Starting implementation before the problem and intended users are understood.
- Treating a proposed solution as though it were a confirmed requirement.
- Omitting operational ownership, support, security, or data responsibilities.
- Failing to record assumptions and external dependencies.

---

## 11. P1 — Stakeholder Needs and Requirements

### 11.1 Purpose

Discover, reconcile, and document what stakeholders need from the product and the outcomes they expect. This phase defines **why** the product is needed and **what success means** from the stakeholder perspective.

#### Entry Criteria

- G0 is approved, or the project has an explicitly authorized equivalent initiation decision.
- The problem statement, preliminary scope, key stakeholders, and relevant constraints are available.
- Stakeholder discovery authority and access to representative users or proxies are established.

#### Accountable Role and Contributors

The Product Owner or designated stakeholder representative is accountable for the needs baseline. Business Analysts, user representatives, architects, operations, security/privacy specialists, and accessibility specialists contribute as relevant.

### 11.2 Required Activities

1. Identify stakeholder groups and representative users.
2. Elicit needs through interviews, workshops, observation, existing-system analysis, surveys, prototypes, and relevant documents.
3. Identify user goals, business processes, operational scenarios, and system context.
4. Record functional needs, quality expectations, business rules, constraints, and external interfaces at an appropriate level.
5. Identify accessibility, usability, security, privacy, safety, resilience, performance, and maintainability expectations where applicable.
6. Define normal, alternative, exceptional, and failure scenarios.
7. Resolve conflicts and prioritize needs using an agreed method.
8. Define measurable acceptance criteria for each important need.
9. Review the requirements with stakeholders and obtain approval.
10. Identify needs that require further analysis, prototypes, experiments, or feasibility proof.

### 11.3 Requirement Quality Rules

Each stakeholder requirement should be:

- **Necessary:** supports a real stakeholder or business need.
- **Clear:** expressed without avoidable ambiguity.
- **Singular:** describes one primary need or outcome where practical.
- **Consistent:** does not contradict other approved requirements.
- **Feasible:** achievable within known technical and project constraints.
- **Prioritized:** has an agreed importance or release target.
- **Verifiable:** has an observable means of determining whether it is satisfied.
- **Traceable:** has an identifier and a known source or rationale.

Use measurable values where possible. Avoid vague terms such as *fast*, *easy*, *secure*, *intuitive*, or *highly available* unless they are further defined by measurable or reviewable criteria.

### 11.4 Expected Inputs

- Project charter, scope, and business case.
- Stakeholder and user information.
- Existing process, policy, product, and system documentation.
- Legal, contractual, and regulatory obligations.

### 11.5 Required Outputs

- Stakeholder needs specification.
- User personas or user-role definitions, when useful.
- Use cases, user journeys, scenarios, or operational concepts.
- Business rules and high-level constraints.
- Stakeholder acceptance criteria.
- Prioritized requirements list or backlog.
- Stakeholder review and approval record.
- Initial stakeholder-to-requirement traceability links.

### 11.6 Exit Criteria / Quality Gate G1

Proceed when the relevant stakeholders agree that the needs are sufficiently understood, scope and priorities are clear, material conflicts are resolved or explicitly tracked, and acceptance criteria exist for the needs that govern project success.

### 11.7 Verification and Validation Preparation

Acceptance test planning begins in this phase. Define candidate acceptance scenarios, user representatives, operational conditions, required data, success thresholds, and the evidence required for acceptance. Do not wait until the end of development to discover that a requirement cannot be tested in a realistic environment.

---

## 12. P2 — System Requirements and System Definition

### 12.1 Purpose

Translate stakeholder needs into a structured, complete, and verifiable specification of what the system must do and the conditions under which it must operate. This phase establishes the system-level contract used by architecture, implementation, system testing, and acceptance planning.

#### Entry Criteria

- Stakeholder needs have been reviewed and baselined or are controlled as an approved evolving set.
- Scope boundaries, key user scenarios, constraints, and acceptance intent are sufficiently understood.

#### Accountable Role and Contributors

The Requirements Lead or System Engineer is accountable for the system requirements baseline. Product, architecture, development, test, security, privacy, data, and operations representatives contribute.

### 12.2 Required Activities

1. Define system boundaries, external actors, interfaces, and operating environments.
2. Decompose stakeholder needs into functional and non-functional system requirements.
3. Specify inputs, outputs, state changes, business rules, data requirements, and error behavior.
4. Define measurable performance, capacity, availability, reliability, security, privacy, safety, usability, accessibility, compatibility, and maintainability requirements as applicable.
5. Define interface requirements for external systems, devices, users, networks, and services.
6. Define data ownership, retention, integrity, migration, backup, recovery, and audit requirements where applicable.
7. Identify threat scenarios, trust boundaries, and security requirements.
8. Define system modes, degraded behavior, recovery behavior, and operational constraints.
9. Allocate requirements to system elements where possible, without prematurely fixing design details.
10. Define verification methods and objective pass/fail criteria for each requirement.
11. Analyze requirements for completeness, consistency, feasibility, and testability.
12. Review and baseline the system requirements specification.

### 12.3 Requirement Classification

A project may use its own taxonomy. A practical classification includes:

- Functional requirements.
- Performance and capacity requirements.
- Interface and interoperability requirements.
- Security and privacy requirements.
- Reliability, availability, and resilience requirements.
- Data and information-management requirements.
- Usability and accessibility requirements.
- Maintainability, portability, and supportability requirements.
- Regulatory, contractual, and other constraints.

### 12.4 Expected Inputs

- Approved stakeholder needs and acceptance criteria.
- Project scope and constraints.
- Existing architecture and interface information.
- Threat, risk, compliance, and operational context.

### 12.5 Required Outputs

- System Requirements Specification (SyRS or equivalent).
- System context and boundary diagrams.
- External interface requirements.
- Data and information requirements.
- Quality attribute requirements and measurable thresholds.
- System requirement verification matrix.
- Updated risk and assumptions registers.
- System requirements review and baseline record.

### 12.6 Exit Criteria / Quality Gate G2

Proceed when every in-scope stakeholder need is addressed by one or more system requirements, system requirements are individually identifiable and verifiable, interfaces and major constraints are documented, conflicts are resolved or dispositioned, and the requirements baseline is approved.

### 12.7 System Test Preparation

System test planning begins here. Define system-level test conditions, coverage objectives, performance and security test needs, representative environments, test data needs, external service dependencies, and the mapping from system requirements to planned system tests.

---

## 13. P3 — Architecture and High-Level Design

### 13.1 Purpose

Define the system's major structural elements and their relationships. Architecture explains how the system will satisfy its system requirements by organizing responsibilities, boundaries, dependencies, communication, deployment, and key technical decisions.

#### Entry Criteria

- The system requirements baseline is approved or the project has explicitly identified the provisional requirements on which architecture work depends.
- Major quality attributes, external interfaces, constraints, and high-risk scenarios are known.

#### Accountable Role and Contributors

The System or Software Architect is accountable for the architecture baseline. Technical leads, requirements, development, test, security, data, infrastructure, and operations specialists contribute.

### 13.2 Required Activities

1. Identify architectural drivers, constraints, quality attributes, and trade-offs.
2. Select and justify the architecture style and major technologies.
3. Decompose the system into subsystems, services, modules, processes, or other major components.
4. Define responsibilities, dependencies, ownership boundaries, and allowed interactions.
5. Specify internal and external interfaces, protocols, schemas, contracts, and error semantics.
6. Define data flow, persistence, consistency, and integration patterns.
7. Define deployment topology, trust boundaries, identity boundaries, and infrastructure dependencies.
8. Address scalability, performance, availability, resilience, security, privacy, observability, and maintainability.
9. Assess architectural risks and evaluate important alternatives.
10. Define architectural decisions and record their rationale.
11. Review architecture against system requirements and representative scenarios.
12. Baseline the architecture and interface contracts.

### 13.3 Architecture Quality Considerations

Architecture must be evaluated against explicit quality scenarios rather than broad claims. For example, a performance scenario should identify the initiating condition, workload, environment, expected system response, and measurable threshold.

The architecture review should also assess:

- Separation of concerns and cohesion of component responsibilities.
- Coupling and dependency direction.
- Failure isolation and fault containment.
- Authentication, authorization, and trust boundaries.
- Data protection and secrets management.
- Logging, monitoring, tracing, and auditability.
- Deployment, rollback, migration, and recovery strategy.
- Testability and ability to isolate components.

### 13.4 Expected Inputs

- Approved system requirements baseline.
- System context and interface requirements.
- Quality attribute scenarios and risk register.
- Technology, infrastructure, and organizational constraints.

### 13.5 Required Outputs

- Architecture Description Document (ADD) or equivalent.
- Component, subsystem, deployment, and interaction diagrams.
- Interface Control Documents (ICDs) or interface specifications.
- Data architecture and key data-flow descriptions.
- Security architecture and trust-boundary descriptions, as applicable.
- Architecture Decision Records (ADRs).
- Architecture risk assessment.
- Architecture-to-system-requirement traceability links.
- Integration test strategy and high-level integration scenarios.
- Architecture review and baseline record.

### 13.6 Exit Criteria / Quality Gate G3

Proceed when the architecture covers all major system requirements, component responsibilities and interfaces are sufficiently defined, significant risks and trade-offs are documented, and the architecture has passed an appropriate technical and security review.

### 13.7 Integration Test Preparation

Integration test planning begins during architecture design. Identify component boundaries, interface behaviors, message and data contracts, sequencing constraints, failure cases, compatibility conditions, and required test doubles or simulators. Define how integration will be built up and how interface conformance will be demonstrated.

---

## 14. P4 — Detailed Design

### 14.1 Purpose

Translate the approved architecture into precise, implementation-ready specifications for individual components, modules, classes, functions, data structures, algorithms, and local interfaces.

#### Entry Criteria

- The relevant architecture and interface contracts are approved or explicitly marked as controlled provisional baselines.
- Requirements allocated to the component or increment are identifiable.
- Technology, coding, security, and integration constraints are available.

#### Accountable Role and Contributors

The Technical Lead or Component Designer is accountable for detailed design. Developers, testers, architects, security specialists, and data specialists contribute as needed.

### 14.2 Required Activities

1. Specify component responsibilities and public and internal interfaces.
2. Define algorithms, control flow, state transitions, validation rules, and error handling.
3. Define data structures, schemas, persistence details, and serialization behavior as appropriate.
4. Define concurrency, synchronization, resource management, and lifecycle behavior where relevant.
5. Specify boundary conditions, invalid inputs, exceptional cases, and recovery behavior.
6. Define component-level security controls and sensitive-data handling.
7. Define logging, diagnostics, and observability behavior required by the design.
8. Identify reusable components, libraries, dependencies, and generated code.
9. Define unit-test cases or test conditions for each component requirement and important branch or state.
10. Review the design for correctness, consistency, complexity, security, maintainability, and testability.
11. Baseline the detailed design or the relevant implementation-ready specifications.

### 14.3 Expected Inputs

- Approved architecture and interface specifications.
- Allocated system requirements.
- Coding standards, technology constraints, and security requirements.
- Integration strategy and relevant design patterns.

### 14.4 Required Outputs

- Detailed Design Specification (DDS) or equivalent.
- Component and module specifications.
- API and internal interface definitions.
- Data models, schemas, algorithms, and state descriptions.
- Error-handling and boundary-condition specifications.
- Unit-test design or component test conditions.
- Detailed-design review record.
- Traceability from architecture elements and allocated requirements to detailed design.

### 14.5 Exit Criteria / Quality Gate G4

Proceed when the design is sufficiently precise for implementation, all component interfaces and important behaviors are defined, design risks are addressed or accepted, component verification can be planned, and required reviews are complete.

### 14.6 Unit Test Preparation

Unit and component test design is completed or brought to an implementation-ready state during this phase. Tests should cover expected behavior, boundary values, invalid inputs, error paths, state transitions, security-relevant conditions, and other risk-based cases.

---

# Part III — Realization (Bottom of the V)

## 15. P5 — Implementation and Build

### 15.1 Purpose

Implement the approved design as working software while preserving traceability, code quality, security, reproducibility, and integration readiness.

#### Entry Criteria

- The required detailed design is implementation-ready, or unresolved design questions are explicitly tracked and authorized for iterative resolution.
- Repository access, toolchain, coding standards, dependency policy, and relevant test expectations are established.
- Work items are linked to approved requirements or controlled change records.

#### Accountable Role and Contributors

The Technical Lead is accountable for implementation integrity. Developers, build/release engineers, reviewers, security specialists, and test engineers contribute.

### 15.2 Required Activities

1. Establish or confirm source repositories, branching strategy, permissions, and configuration controls.
2. Configure the development environment and supported toolchain.
3. Implement components in accordance with approved design, coding standards, and secure-development practices.
4. Create or update automated unit tests alongside implementation.
5. Perform peer reviews and required specialist reviews.
6. Run static analysis, formatting, linting, dependency checks, secret scanning, and other applicable automated controls.
7. Build software using controlled and documented dependencies.
8. Record build identifiers, source revisions, toolchain versions, and relevant configuration.
9. Package versioned components and publish build artifacts to the designated repository.
10. Maintain links between implementation items and their requirements or design elements.
11. Fix defects and update affected design or requirement artifacts when implementation reveals a legitimate need for change.
12. Prepare components for controlled integration.

### 15.3 Implementation Rules

- Code must follow an approved style and engineering standard.
- Critical logic must be understandable, reviewable, and testable.
- Secrets must not be embedded in source code or committed to repositories.
- Dependencies must be identified, versioned, and assessed for relevant risk.
- Generated code and configuration must have clear ownership and reproducible generation steps.
- Workarounds and deviations must be documented and approved at the appropriate level.
- A successful build must be distinguishable from a tested or releasable build.

### 15.3.1 Repository and Change Workflow

The project must define a source-control workflow appropriate to team size and release risk. At minimum:

- All production source code, build definitions, infrastructure-as-code, tests, and relevant configuration must be version-controlled.
- Each change must be attributable to an author, a work item or change request, and a reviewed source revision.
- Branching and merge rules must define protected branches, required checks, review requirements, and release-tagging conventions.
- Direct changes to protected release branches must be restricted to authorized exceptional procedures.
- Merge requests or pull requests must include scope, rationale, test evidence, risk notes, and linked work items.
- The review must consider correctness, readability, security, maintainability, performance implications, and test adequacy.
- Emergency changes must be recorded retrospectively within the organization's defined emergency-change window and must receive required verification.

The methodology does not mandate trunk-based development, Git Flow, release branches, or a particular platform. The selected workflow must support controlled integration and reproducible release identification.

### 15.3.2 Coding and Component Engineering

The project must maintain language- and platform-specific engineering standards. The standards should cover naming, formatting, modularity, error handling, resource lifecycle, concurrency, logging, input validation, API compatibility, deprecation, documentation, and prohibited practices.

Implementation should favor clear responsibilities, low unnecessary coupling, explicit interfaces, manageable complexity, and testable behavior. Design patterns and abstractions must be used to solve identified problems, not applied mechanically. Critical algorithms, security-sensitive code, concurrency logic, and complex state transitions require additional review and targeted tests.

### 15.3.3 Dependency and Supply-Chain Control

The project must identify direct and transitive dependencies, approved sources, license obligations, support status, known vulnerabilities, and update policy. Dependency versions must be controlled; lockfiles or equivalent resolution records should be committed where supported. High-risk dependencies require review before adoption. A release should include an SBOM when required by contract, regulation, customer expectation, or the project's risk policy.

Build and package processes must not silently download unpinned, untrusted, or mutable dependencies. Secrets must be injected through an approved secret-management mechanism and must not be stored in source repositories, build logs, or artifacts.

### 15.3.4 Continuous Integration and Build Integrity

Every integration to a protected branch should trigger a repeatable pipeline that performs the checks appropriate to the change. Typical checks include compilation, formatting, linting, unit tests, static analysis, dependency scanning, secret scanning, license checks, and selected contract/integration tests. The pipeline must publish identifiable results and fail or block progression when a mandatory check fails.

Build records should identify at least the source revision, build pipeline/version, toolchain, dependency resolution, build parameters, and produced artifact digest. Release artifacts should be immutable after approval. Where the product risk warrants it, use signed commits or tags, signed artifacts, provenance attestations, and controlled artifact repositories.

A reproducible build is preferred. Where full bit-for-bit reproducibility is not practical, the project must document the known sources of variability and retain enough information to reconstruct the build process and verify artifact integrity.

### 15.3.5 Implementation Definition of Ready

A work item is ready for implementation when its intent, acceptance criteria, relevant dependencies, affected interfaces, design direction, security/privacy implications, and test approach are understood to a level appropriate for its risk. Any intentionally unresolved design details must have an owner and a decision deadline.

### 15.4 Expected Inputs

- Approved detailed design and architecture baselines.
- Coding standards and secure-development requirements.
- Development toolchain and repository configuration.
- Unit-test design and integration contracts.

### 15.5 Required Outputs

- Source code and configuration under version control.
- Automated unit/component tests.
- Peer-review records.
- Static-analysis and dependency-analysis results.
- Reproducible build instructions and build artifacts.
- Software Bill of Materials (SBOM), where required or appropriate.
- Implementation-to-design and implementation-to-requirement links.
- Known-issue and deviation records.

### 15.6 Exit Criteria / Quality Gate G5

A component is ready for formal component verification when it builds successfully, required reviews and automated checks have passed or have approved dispositions, unit tests are available, dependencies are controlled, and the component can be identified by a unique version or build identifier.

---

# Part IV — Verification and Validation (Right Side)

## 16. P6 — Unit / Component Verification

### 16.1 Purpose

Verify that individual units or components behave according to their detailed design, local requirements, and interface contracts. This is the first formal test level on the right side of the V.

#### Entry Criteria

- The component build and source revision are uniquely identified.
- Required code reviews, static checks, and test prerequisites are complete or have authorized dispositions.
- The unit/component test specification, test data, and execution environment are available.

#### Accountable Role and Contributors

The Component Owner and designated Test Lead are accountable for component verification evidence. Developers and independent reviewers contribute; independence is selected according to risk.

### 16.2 Required Activities

1. Execute unit tests against identified code and build revisions.
2. Verify normal behavior, boundary conditions, invalid inputs, and error paths.
3. Verify state transitions, algorithms, calculations, and data transformations.
4. Check local security behavior and input-validation rules where applicable.
5. Use mocks, stubs, fakes, or other test doubles when dependencies must be isolated.
6. Measure coverage using the project's chosen criteria and interpret it alongside risk and test quality.
7. Record failures, create defect records, correct defects, and rerun affected tests.
8. Perform targeted regression tests after changes.
9. Review test completeness against detailed-design traceability.

### 16.3 Test Design Expectations

A component test suite should normally include:

- Representative nominal cases.
- Boundary and equivalence-class cases.
- Invalid and malformed input cases.
- Error and exception handling.
- State and transition cases.
- Relevant security and robustness cases.
- Regression cases for previously detected defects.

Coverage percentages alone do not prove correctness. The project must select coverage measures appropriate to the language, system risk, and test strategy, and must not treat a numeric threshold as a substitute for test quality.

### 16.4 Expected Inputs

- Versioned implementation components.
- Approved detailed design.
- Unit-test specifications and test data.
- Configured test tools and execution environment.

### 16.5 Required Outputs

- Unit/component test cases and scripts.
- Execution logs and test reports.
- Coverage and static-analysis evidence, as applicable.
- Defect records and retest results.
- Updated traceability links from detailed design to unit tests and results.
- Component verification summary.

### 16.6 Exit Criteria / Quality Gate G6

A component passes when all mandatory component tests pass, failures are resolved or formally accepted, required coverage and review criteria are met, and the tested component version is recorded. Open defects must have documented severity, impact, owner, and disposition.

---

## 17. P7 — Integration Verification

### 17.1 Purpose

Verify that integrated components and subsystems interact correctly and conform to their defined interfaces, protocols, data contracts, sequencing rules, and architectural responsibilities.

#### Entry Criteria

- Required component versions have passed the applicable component checks or have an approved, documented exception.
- The integration baseline, interface contracts, integration order, environment, and test data are identified.

#### Accountable Role and Contributors

The Integration Lead is accountable for integration verification. Component owners, developers, test engineers, architects, infrastructure, and security specialists contribute.

### 17.2 Required Activities

1. Define and control the integration sequence and configuration.
2. Integrate components incrementally where practical.
3. Verify interface compatibility, schemas, protocols, and contract behavior.
4. Verify data exchange, event handling, sequencing, synchronization, and state consistency.
5. Test normal, invalid, delayed, duplicated, missing, and out-of-order interactions where relevant.
6. Test dependency failures, timeouts, retries, partial failures, and recovery behavior.
7. Verify authentication, authorization, trust boundaries, and secure communications between components.
8. Verify integration with databases, external services, devices, and infrastructure dependencies.
9. Record environment, configuration, versions, test data, and external dependency conditions.
10. Log defects, correct them, and perform targeted and regression testing.
11. Review integration coverage against architecture and interface traceability.

### 17.3 Integration Strategy

Select an integration strategy appropriate to system structure and risk. Common approaches include:

- **Top-down:** integrate from higher-level orchestrating components toward lower-level services.
- **Bottom-up:** integrate lower-level services and utilities before higher-level components.
- **Vertical slices:** integrate an end-to-end capability across layers.
- **Incremental / risk-based:** prioritize the interfaces and interactions with the greatest uncertainty or consequence of failure.

A project may combine these approaches. The chosen strategy and rationale must be documented.

### 17.4 Expected Inputs

- Components that have passed required unit/component checks.
- Approved architecture and interface baselines.
- Integration test plan and test environment.
- Test doubles, simulators, external service access, and integration data as required.

### 17.5 Required Outputs

- Integration test cases and scripts.
- Integration configuration and environment record.
- Interface and interaction test results.
- Defect and retest records.
- Integration coverage and traceability updates.
- Integration verification summary.

### 17.6 Exit Criteria / Quality Gate G7

Proceed when mandatory integration scenarios pass, critical interfaces and data contracts are verified, high-severity integration defects are resolved or formally accepted, and the integrated build and environment are uniquely identified.

---

## 18. P8 — System Verification

### 18.1 Purpose

Verify the complete integrated system against the approved system requirements and system-level constraints. System testing evaluates the behavior and quality of the product as a whole, not merely the correctness of individual components.

#### Entry Criteria

- The integrated system baseline is stable and uniquely identified.
- System test plans, requirement coverage, test data, environment, and acceptance thresholds are approved.
- Critical dependencies and known integration limitations are understood.

#### Accountable Role and Contributors

The QA/Test Lead is accountable for system verification evidence. Developers, product, operations, security, performance, accessibility, and specialist test teams contribute as required.

### 18.2 Required Activities

1. Execute end-to-end functional tests against system requirements.
2. Verify business rules, workflows, roles, permissions, and system states.
3. Verify external interfaces and complete data flows.
4. Execute performance, load, stress, scalability, and capacity tests where required.
5. Execute reliability, availability, resilience, recovery, backup, and restore tests where required.
6. Execute security testing appropriate to risk, including vulnerability assessment and penetration testing where authorized and applicable.
7. Verify privacy, auditability, logging, monitoring, and data-retention behavior.
8. Test usability, accessibility, compatibility, and supported platforms where required.
9. Test installation, configuration, upgrade, migration, and rollback behavior when these are part of the system requirements.
10. Verify degraded operation and failure handling.
11. Execute regression tests after fixes and configuration changes.
12. Analyze coverage against the system requirements verification matrix.
13. Record residual risks, limitations, and unresolved defects.

### 18.3 Expected Inputs

- Integrated system build.
- Approved system requirements baseline.
- System test plan, cases, and acceptance thresholds.
- Representative test environment, data, and external dependencies.

### 18.4 Required Outputs

- System test cases, scripts, and data definitions.
- Functional and non-functional test reports.
- Security, performance, reliability, accessibility, and compatibility reports as applicable.
- Defect, retest, and regression records.
- Requirements coverage and traceability report.
- System verification summary.
- Updated risk and known-issue registers.

### 18.5 Exit Criteria / Quality Gate G8

System verification is complete when all mandatory system tests have been executed, required acceptance thresholds are met, all critical defects are closed or have an explicitly approved disposition, residual risks are documented, and system requirement coverage is demonstrated.

A system may pass verification and still fail stakeholder validation. The project must not equate technical conformance with fitness for intended use.

---

## 19. P9 — Acceptance Testing and Validation

### 19.1 Purpose

Confirm that the product satisfies stakeholder needs, business outcomes, and intended use in the target or a representative operational context. Acceptance testing is the principal validation activity at the end of the V.

#### Entry Criteria

- System verification has met G8 or any remaining deviations have a documented, authorized disposition.
- Acceptance criteria, representative users, decision authority, environment, and acceptance scope are agreed.
- The release candidate and known issues are available for review.

#### Accountable Role and Contributors

The authorized Acceptance Authority is accountable for the acceptance decision. Product Owner, representative users, operations, QA, support, and relevant compliance stakeholders participate.

### 19.2 Required Activities

1. Confirm the acceptance scope, participants, authority, and decision criteria.
2. Prepare a representative acceptance environment and realistic data.
3. Execute stakeholder-approved scenarios and acceptance tests.
4. Evaluate operational workflows, user roles, usability, and business outcomes.
5. Confirm that contractual, regulatory, and release-specific obligations are met.
6. Evaluate training, documentation, support, migration, and operational readiness.
7. Record user observations, deviations, issues, and improvement requests.
8. Resolve acceptance-blocking defects or obtain a formal, authorized waiver.
9. Confirm that residual risks and known limitations are understood by the accepting authority.
10. Obtain a formal acceptance, conditional acceptance, or rejection decision.

### 19.3 Validation Methods

Validation may include formal acceptance testing, user acceptance testing (UAT), operational trials, pilot deployments, field evaluations, usability evaluations, workflow simulations, or other methods appropriate to the product.

Acceptance testing is not merely a repeat of system testing. It focuses on whether the product solves the stakeholder problem and supports real work under realistic conditions.

### 19.4 Expected Inputs

- Approved stakeholder needs and acceptance criteria.
- System verification summary and tested release candidate.
- Acceptance plan, scenarios, environment, and data.
- User and operational documentation.
- Known issues, deviations, and residual risk records.

### 19.5 Required Outputs

- Acceptance test cases and execution evidence.
- User acceptance feedback and issue records.
- Operational readiness assessment.
- Acceptance decision record, including conditions or waivers.
- Final traceability and coverage report.
- Release recommendation.

### 19.6 Exit Criteria / Quality Gate G9

The product may be recommended for release when agreed acceptance criteria are satisfied, the authorized accepting party has recorded its decision, blocking issues are resolved or formally dispositioned, and operational readiness and residual risks are understood.

---

# Part V — Release and Product Lifecycle

## 20. P10 — Release and Deployment

### 20.1 Purpose

Move an accepted and release-approved software version into its target environment in a controlled, secure, supportable, and reversible manner where practical.

#### Entry Criteria

- G9 acceptance/validation is recorded where acceptance is required for release.
- The release candidate, release scope, intended environments, and required approvals are identified.
- Deployment, rollback, support, monitoring, and communication arrangements are ready.

#### Accountable Role and Contributors

The Release Manager or designated Release Authority is accountable for release control. Operations/SRE, QA, development, security, product, and configuration management contribute.

### 20.2 Required Activities

1. Confirm that release entry criteria and approval authorities are satisfied.
2. Identify the exact source revision, build, package, dependencies, configuration, and release notes.
3. Confirm required test evidence and acceptance records.
4. Review open defects, known limitations, vulnerabilities, and residual risks.
5. Verify deployment scripts, infrastructure definitions, secrets handling, and access controls.
6. Confirm backup, migration, rollback, and recovery procedures where applicable.
7. Approve the deployment window, communication plan, and responsible operators.
8. Deploy using a controlled procedure.
9. Perform smoke tests and post-deployment verification.
10. Monitor initial operation and compare observed behavior with release expectations.
11. Record deployment outcome and any deviations.

### 20.2.1 Deployment Strategy and Rollback Triggers

Select a deployment method appropriate to system risk and operational constraints. Options may include in-place, rolling, blue/green, canary, phased, feature-flagged, or offline deployment. The selected strategy must define compatibility requirements, migration ordering, health checks, traffic shifting, monitoring, rollback or roll-forward conditions, and decision authority.

Rollback must not be treated as a universal substitute for safe migration. Database or data-format changes may be irreversible; where rollback is not technically safe, define forward-recovery, backup restoration, compatibility windows, and data reconciliation procedures.

### 20.3 Required Outputs

- Approved release package and release manifest.
- Release notes and deployment instructions.
- Deployment and rollback plans.
- Release approval record.
- Deployment logs and post-deployment test evidence.
- Updated configuration and asset records.
- Handover to operations and support.

### 20.4 Exit Criteria / Quality Gate G10

The release is complete when the approved version is deployed or made available through the intended distribution channel, post-deployment checks pass, operations accepts ownership, and the release record is complete.

---

## 21. P11 — Operation, Maintenance, and Retirement

### 21.1 Purpose

Maintain the product's security, reliability, usefulness, and compliance throughout its operational life, while ensuring that changes remain traceable and verifiable. Plan controlled retirement when the product or a component reaches end of life.

#### Entry Criteria

- Operational ownership, support channels, system access, monitoring, backup/recovery, and maintenance responsibilities are assigned.
- The deployed configuration and release documentation are available to the operating organization.

#### Accountable Role and Contributors

The Product/Service Owner is accountable for lifecycle continuity. Operations/SRE, support, engineering, security, data governance, and business owners contribute.

### 21.2 Required Activities

- Monitor service health, performance, capacity, security, and user-impact indicators.
- Manage incidents, problems, support requests, and service-level obligations.
- Analyze defects and operational feedback.
- Assess patches, upgrades, configuration changes, and new requirements through change control.
- Maintain dependency, vulnerability, license, and compatibility information.
- Perform backup, restore, disaster-recovery, and continuity exercises as required.
- Keep operational documentation, runbooks, architecture records, and support knowledge current.
- Re-enter the appropriate V-Model phases when a change affects requirements, architecture, design, code, or test baselines.
- Plan migration, data export, archival, access revocation, and secure disposal during retirement.

### 21.3 Required Outputs

- Operational monitoring and service reports.
- Incident, problem, and maintenance records.
- Approved change requests and updated baselines.
- Regression and re-verification evidence.
- Updated release and configuration records.
- Retirement and data-disposition plan when applicable.

### 21.4 Operational Quality and Service Objectives

For services with ongoing operational responsibilities, define service-level indicators (SLIs) and service-level objectives (SLOs) where appropriate. Examples include availability, request latency, error rate, successful job completion, data freshness, recovery time, and support responsiveness. Thresholds must be derived from stakeholder and operational needs, not copied without context. Alerting should be actionable and linked to operational ownership and runbooks.

### 21.5 Maintenance Rule

A maintenance change must receive impact analysis proportionate to its risk. A small code change may still affect system behavior, security, interfaces, performance, data integrity, or acceptance criteria. The project must select the affected V-Model levels and document why unaffected levels do not require repetition.

### 21.6 Retirement Completion Criteria

Retirement is complete only when the authorized service or product owner has approved the retirement outcome and the applicable obligations below have been addressed:

- Users, customers, dependent teams, and other affected stakeholders have been notified and provided with a transition path where required.
- Replacement, migration, export, archival, or transfer of data has been completed and verified where applicable.
- Data retention, legal hold, privacy, and secure-disposal requirements have been satisfied and evidenced.
- Access rights, credentials, certificates, tokens, secrets, integrations, scheduled jobs, and service accounts that are no longer needed have been revoked or decommissioned.
- Infrastructure, hosting, subscriptions, licenses, third-party services, and contractual dependencies have been closed, transferred, or retained under an approved plan.
- Monitoring, alerting, support routes, and public endpoints have been disabled or redirected safely.
- Required source, build, configuration, test, release, and operational records have been archived for the defined retention period.
- Residual risks, unresolved obligations, and ownership of retained assets or data have been formally assigned.
- A retirement report and final authorization record have been stored under configuration control.

The project must not treat service shutdown alone as evidence that retirement is complete.

---

# Part VI — Cross-Cutting Engineering Controls

## 22. Requirements Traceability Management

### 22.1 Purpose

Traceability demonstrates that requirements have been allocated, implemented, tested, and supported by evidence. It also reveals orphaned requirements, untested design elements, and tests that no longer correspond to an approved need.

### 22.2 Minimum Traceability Links

Maintain links, as applicable, between:

1. Stakeholder needs and stakeholder requirements.
2. Stakeholder requirements and system requirements.
3. System requirements and architecture elements.
4. Architecture elements and detailed design elements.
5. Design elements and implementation items.
6. Requirements and verification / validation cases.
7. Test cases and execution results.
8. Defects and affected requirements, design items, code, and tests.
9. Release versions and the evidence used to approve them.

### 22.3 Traceability Rules

- Every requirement must have a unique identifier.
- Every in-scope requirement must have an approved verification or validation approach.
- Every test case must identify its objective and the requirement, risk, interface, or design element it covers.
- Every failed test must link to a defect or documented test-environment issue.
- Changes to baselined items must trigger traceability and impact review.
- Coverage reports must distinguish tested, not tested, not applicable, blocked, and waived items.

### 22.4 Example Traceability Chain

| ID | Artifact | Example |
|---|---|---|
| NEED-014 | Stakeholder need | A user must be able to recover access after losing a credential. |
| REQ-SYS-032 | System requirement | The system shall support the approved account-recovery flow. |
| ARCH-SEC-05 | Architecture element | Identity and recovery service. |
| DD-AUTH-021 | Detailed design | Recovery-token validation component. |
| SRC-AUTH-118 | Implementation item | Recovery token validation module. |
| UT-AUTH-044 | Unit test | Reject expired recovery tokens. |
| IT-ID-012 | Integration test | Validate recovery flow across identity and notification services. |
| ST-SEC-008 | System test | Verify end-to-end account recovery and audit behavior. |
| UAT-REC-003 | Acceptance test | Confirm that a representative user can recover access. |

The identifiers above are illustrative only.

---

## 23. Verification and Validation Strategy

### 23.1 Verification Methods

Verification is not limited to executing software tests. Depending on the artifact and risk, use:

- Reviews and inspections.
- Static analysis and formal analysis.
- Requirements analysis and consistency checks.
- Model checking or simulation.
- Unit, integration, and system tests.
- Interface conformance tests.
- Security analysis and security testing.
- Performance, reliability, and resilience testing.
- Build, installation, and configuration checks.

### 23.2 Validation Methods

Validation determines whether the product is suitable for stakeholder needs and intended use. Methods may include:

- User acceptance testing.
- Operational acceptance testing.
- Representative user trials and pilots.
- Field testing or controlled deployment.
- Workflow simulation.
- Usability and accessibility evaluation.
- Review of business outcomes and operational objectives.

### 23.3 Test Case Quality

A test case should include, where applicable:

- Unique identifier and title.
- Objective and traceability references.
- Preconditions and required configuration.
- Test data and data sensitivity classification.
- Steps or actions.
- Expected results and measurable acceptance thresholds.
- Actual results and execution status.
- Evidence references, such as logs, screenshots, reports, or measurements.
- Environment, software version, and execution date.
- Author, reviewer, and any deviation record.

### 23.3.1 Test Levels, Test Types, and Test Techniques

The project test strategy must make three concepts explicit:

- **Level:** the scope of the object under test (component/unit, integration, system, acceptance).
- **Type:** the objective or quality characteristic being evaluated (functional, performance, security, usability, accessibility, reliability, resilience, compatibility, recovery, installation, or other applicable type).
- **Technique:** the method used to design or execute tests (equivalence partitioning, boundary-value analysis, decision tables, state-transition testing, exploratory testing, property-based testing, fuzzing, model-based testing, fault injection, or other suitable technique).

A test suite may cover multiple types at multiple levels. The test plan must identify which types are required at which levels and why.

### 23.3.2 Test Design and Coverage Principles

- Derive tests from requirements, architecture, detailed design, risks, interfaces, and failure modes.
- Define expected results before execution. An oracle may be a specification, invariant, independent calculation, reference implementation, approved user observation, or measurable threshold.
- Cover normal, boundary, invalid, exceptional, failure, recovery, and security-relevant behavior according to risk.
- Use risk-based prioritization when exhaustive testing is impossible; document residual coverage gaps.
- Distinguish code coverage from requirement coverage, risk coverage, interface coverage, and scenario coverage.
- Do not treat a coverage percentage as proof that the test suite is effective.
- Include regression tests for defects whose recurrence would matter.
- Keep test data, expected results, and environment definitions under appropriate control.

### 23.3.3 Test Independence and Witnessing

The project must define who designs, executes, reviews, and approves tests. For low-risk work, developer testing and peer review may be sufficient. For high-risk, safety-related, security-critical, regulated, or contractually constrained work, a more independent test role, witnessed execution, or external assessment may be required. The required level of independence and its rationale must be recorded.

### 23.3.4 Test Pyramid and Automation Balance

Automation should provide fast, reliable feedback at the lowest practical level, while preserving enough end-to-end testing to demonstrate integrated behavior. A project may use a test pyramid, trophy, or other distribution model; no single shape is mandatory. The strategy must avoid both extremes: an excessive number of brittle end-to-end tests and an abundance of isolated unit tests that fail to exercise important system interactions.

Automated tests must be maintained as software assets. Flaky tests must be triaged, repaired, quarantined under controlled rules, or retired with rationale; they must not be silently ignored. Test automation code should receive appropriate review, version control, and reliability checks.

### 23.4 Test Status Definitions

Use consistent status definitions throughout the project:

- **Not Run:** no execution evidence exists.
- **Passed:** actual results satisfy the defined expected results.
- **Failed:** actual results do not satisfy the expected results.
- **Blocked:** execution could not proceed because of an identified dependency or environment condition.
- **Not Applicable:** an authorized decision establishes that the test does not apply, with rationale.
- **Waived:** an authorized decision permits a known deviation from the test or acceptance criterion, with risk recorded.

A blocked, waived, or not-applicable test must not be counted as passed. Reports must show these statuses separately and identify any approval supporting a waiver or not-applicable decision.

### 23.5 Test Execution Control

Before a formal execution cycle, the test lead must confirm the approved test scope, build identifier, environment, data set, dependencies, access, execution procedure, defect workflow, and evidence repository. During execution, results must be recorded against the actual tested version and configuration. When a test is repeated after a fix, the record must identify the new build or component version and preserve the original failure history.

A test cycle is not complete until results are reconciled, blocked and not-run tests are explained, defects are linked, coverage is updated, and a test summary is approved by the designated authority.

---

## 24. Quality Assurance and Review Controls

### 24.1 Review Types

Select reviews based on artifact type and risk:

- Stakeholder requirements review.
- System requirements review.
- Architecture review.
- Detailed design review.
- Code review.
- Test design review.
- Security and privacy review.
- Operational readiness review.
- Release readiness review.

### 24.2 Review Procedure

1. Define review scope, objectives, participants, and approval authority.
2. Distribute a version-controlled artifact before the review.
3. Check the artifact against explicit criteria.
4. Record findings with severity, owner, and due date.
5. Correct findings or document an approved disposition.
6. Confirm closure of blocking findings.
7. Record the review outcome and baseline decision.

### 24.3 Finding Severity

A project may define its own severity scale. A practical scale is:

- **Critical:** creates unacceptable safety, security, legal, data-integrity, or core-function risk; blocks progression or release.
- **Major:** materially violates a requirement or creates significant operational or quality risk.
- **Minor:** limited defect or inconsistency that does not prevent the artifact from being used, subject to approval.
- **Observation:** improvement opportunity or non-blocking concern.

Severity and priority are different. Severity describes impact; priority describes the order or urgency of resolution.

### 24.4 Quality Assurance and Quality Control

**Quality assurance (QA)** provides confidence that appropriate processes and controls are defined and followed. **Quality control (QC)** evaluates actual work products and product behavior against criteria. Testing is a QC activity; test process audits, process reviews, and quality planning are QA activities. A project may combine roles in a small team, but it must understand and perform both functions.

### 24.5 Review Exit Conditions

A review is closed only when its findings are corrected, accepted with documented rationale by an authorized owner, or transferred into a controlled action register with owner and due date. A review marked complete without a disposition for blocking findings is not an acceptable gate input.

---

## 25. Risk Management

### 25.1 Purpose

Identify and manage uncertainty that could affect product quality, delivery, security, safety, compliance, cost, schedule, or operational success.

### 25.2 Required Practice

- Maintain a risk register from project initiation through retirement.
- Record risk cause, event, consequence, likelihood, impact, owner, mitigation, and residual exposure.
- Reassess risks at phase gates and after significant changes or incidents.
- Derive test priorities and review rigor from risk.
- Escalate risks that exceed approved tolerance.
- Record acceptance of residual risk by an authorized person.

### 25.3 Risk-Based Testing

Prioritize test effort based on factors such as consequence of failure, likelihood, complexity, novelty, dependency count, exposure, data sensitivity, and history of defects. High-risk functions require stronger test design, more independent review, and more persuasive evidence.

### 25.4 Risk Treatment Workflow

For each material risk, the owner must:

1. Describe the cause, uncertain event, and potential consequence.
2. Assess likelihood and impact using the project's defined scale.
3. Identify the affected requirements, architecture, components, users, operations, and releases.
4. Select a treatment: avoid, reduce, transfer/share, or accept.
5. Define actions, owners, due dates, and evidence of completion.
6. Reassess residual risk after treatment.
7. Obtain acceptance from an authority with suitable accountability when residual risk remains above normal tolerance.

Risk scores are decision aids, not objective truth. The project must preserve the rationale for decisions involving severe consequences even when a numerical score appears low.

### 25.5 Risk Triggers and Escalation

The project must define triggers for escalation, such as a critical vulnerability, suspected data exposure, loss of a key supplier, repeated build instability, failure of a safety-related control, missed acceptance threshold, or risk exposure above tolerance. Escalation must identify the decision required, the deadline, and the authority empowered to decide.

---

## 26. Change and Configuration Management

### 26.1 Configuration Management

The project must identify and control the versions of artifacts needed to reproduce a decision, build, test, or release. These may include:

- Requirements and design documents.
- Source code and generated code.
- Build scripts, pipelines, and toolchain versions.
- Third-party dependencies and package lockfiles.
- Infrastructure and deployment configuration.
- Test scripts, test data definitions, and environments.
- Release packages, manifests, and operational instructions.

### 26.1.1 Configuration Identification and Baseline Control

Each controlled item must have a unique identifier or unambiguous repository reference, version/status, owner, and relationship to the product or increment. Baseline records must identify exactly which versions are approved. A mutable branch name or unqualified "latest" reference is not sufficient evidence for a release or formal test result.

The configuration record should cover source code, generated code, requirements, design, interfaces, build definitions, test assets, dependencies, deployment manifests, infrastructure definitions, feature flags, and release documentation as applicable.

### 26.1.2 Baseline Audits and Release Integrity

For significant releases, perform a configuration audit to confirm that the package contents match the approved release manifest, required changes are included, unauthorized items are absent, and the tested artifact is the artifact being released. Record artifact digests or equivalent integrity identifiers where supported.

### 26.2 Change Request Procedure

Every change to a baselined item must follow a controlled procedure:

1. Record the requested change, reason, source, and desired outcome.
2. Identify affected requirements, architecture, design, code, tests, documentation, operations, and releases.
3. Assess technical, security, privacy, safety, compliance, cost, schedule, and operational impact.
4. Identify affected traceability links and regression scope.
5. Obtain approval from the designated authority.
6. Update and version affected artifacts.
7. Implement the change and perform selected verification and validation activities.
8. Update release evidence and close the request after confirmation.

### 26.3 Change Control Principle

No baselined requirement or design decision should be changed solely through an informal conversation or an undocumented code modification. Lightweight projects may use a lightweight workflow, but the decision, impact, and approval must remain discoverable.

---

## 27. Security, Privacy, and Compliance by Design

Security, privacy, and compliance must be considered throughout the lifecycle, not added only during final testing.

Minimum expectations include:

- Identify applicable legal, contractual, regulatory, and policy obligations during initiation.
- Identify assets, trust boundaries, threats, abuse cases, and sensitive data during requirements and architecture work.
- Allocate security and privacy requirements to system elements and components.
- Apply secure coding, peer review, dependency management, secret handling, and least-privilege principles during implementation.
- Perform security verification at component, integration, and system levels as appropriate.
- Confirm operational controls, logging, monitoring, vulnerability response, and access management before release.
- Record deviations, residual risks, and formally approved exceptions.

A successful functional test suite does not establish that a system is secure or compliant. Those claims require their own defined criteria and evidence.

### 27.1 Security and Privacy Lifecycle Activities

| Lifecycle point | Minimum consideration | Typical evidence |
|---|---|---|
| P0 | Applicable obligations, data classification, security ownership, risk tolerance | Compliance applicability record, initial risk register |
| P1–P2 | Security/privacy needs, misuse cases, data purpose and retention, identity and access expectations | Security/privacy requirements and acceptance criteria |
| P3 | Threat model, trust boundaries, security architecture, privacy controls, resilience | Threat model, security architecture, decision records |
| P4–P5 | Secure design, input validation, authorization, secret handling, dependency control, secure coding | Design review, code review, SAST/SCA/secret scan results |
| P6–P8 | Component, interface, system, vulnerability, and abuse-case testing | Security test cases and assessment reports |
| P9–P10 | Residual-risk acceptance, release vulnerability status, secure deployment and operational readiness | Security release assessment, approval record |
| P11 | Monitoring, vulnerability response, patching, incident handling, access review, secure disposal | Incident records, patch evidence, operational security reports |

### 27.2 Threat Modeling and Secure Design

The project should conduct threat modeling at a level proportionate to exposure and consequence. The model should identify assets, actors, trust boundaries, entry points, data flows, misuse/abuse cases, threat scenarios, controls, and residual risks. Threat models must be revisited when architecture, interfaces, dependencies, deployment topology, or threat exposure changes materially.

### 27.3 Vulnerability and Dependency Response

Define how vulnerabilities are identified, triaged, prioritized, remediated, verified, disclosed where required, and monitored after release. The policy must identify severity criteria, remediation targets, exceptions, escalation, and the authority that may accept residual exposure. Dependency scanning is a supporting control; it does not replace assessment of exploitability, reachability, compensating controls, or vendor advisories.

### 27.4 Privacy and Sensitive Data

When personal or otherwise sensitive data is involved, identify purpose, lawful basis or other applicable authority, data minimization, access, retention, deletion, transfer, logging, and incident obligations with the relevant privacy/legal specialists. Test environments must use synthetic or appropriately protected data wherever feasible.

---

## 28. Test Environments and Test Data

### 28.1 Environment Management

Each formal test level must use an identified environment suitable for its purpose. Record relevant hardware, operating system, runtime, network, database, service versions, configuration, feature flags, and external dependencies.

Environments should be reproducible where practical. Differences between test and production environments must be understood and assessed for their impact on evidence.

### 28.2 Test Data Management

- Define data requirements and ownership before execution.
- Use synthetic or appropriately anonymized data where possible.
- Protect personal, confidential, regulated, and security-sensitive data.
- Control data creation, access, retention, refresh, and deletion.
- Make test data repeatable for regression tests where feasible.
- Record data versions or fixtures needed to reproduce important results.

### 28.3 Environment Readiness

Before test execution, confirm that the environment is available, configured, monitored, access-controlled, sufficiently isolated, and populated with the required data and dependencies.

### 28.4 Environment Configuration and Parity

Record the differences between test, staging, and production environments, including runtime versions, infrastructure sizing, network rules, identity providers, feature flags, external services, and data characteristics. Where exact parity is not feasible, assess which test conclusions may be affected and add compensating tests or production safeguards.

### 28.5 Ephemeral and Containerized Environments

Ephemeral, containerized, virtualized, and infrastructure-as-code environments may be used to improve repeatability. Their definitions, images, templates, and configuration must be version-controlled and scanned where appropriate. The project must not assume that containerization alone guarantees isolation, security, or production equivalence.

### 28.6 Test Data Lifecycle

The test data owner must define creation or acquisition, classification, authorization, masking/anonymization, access logging, refresh, retention, archival, and disposal. Test data must not contain real secrets or production credentials. Any approved use of production-derived data requires a documented assessment and protective controls.

---

## 29. Defect and Nonconformity Management

### 29.1 Defect Record

A defect record should include:

- Unique identifier.
- Summary and detailed description.
- Steps to reproduce, where applicable.
- Expected and actual results.
- Affected build, environment, component, and configuration.
- Severity, priority, and business or operational impact.
- Supporting evidence.
- Suspected or confirmed root cause, when known.
- Owner, status, resolution, and retest result.
- Links to affected requirements, design items, code, and tests.

### 29.2 Defect Workflow

A typical workflow is:

**New → Triaged → Assigned → In Progress → Resolved → Retest → Closed**

A defect may be reopened if the correction fails retesting or causes a regression. A known issue may be accepted only by an authorized decision-maker with documented impact and residual risk.

### 29.3 Root Cause and Prevention

For significant or recurring defects, analyze why the defect was introduced and why earlier controls did not detect it. Corrective action may involve clarifying requirements, revising design, improving coding standards, adding automated tests, changing reviews, or improving environments and tooling.

### 29.4 Defect Severity and Priority

Projects must define their own severity and priority scales. Severity should consider user impact, data integrity, security, safety, legal exposure, service availability, and recoverability. Priority should consider business urgency, release timing, workaround availability, and dependencies. The two values must not be conflated.

### 29.5 Defect Closure Rules

A defect may be closed as fixed only after the correction is verified on an identified build and the relevant regression scope is considered. It may be closed as duplicate, not reproducible, not a defect, deferred, or accepted only with a recorded rationale and approval. Deferred or accepted defects must remain visible in release notes or known-issue records when they affect users or operations.

---

# Part VII — Governance, Metrics, and Tailoring

## 30. Roles and Responsibilities

Small teams may assign several roles to one person, but decision authority and review independence must remain clear for high-risk work.

| Role | Primary responsibilities |
|---|---|
| Sponsor / Product Owner | Owns business outcomes, priorities, scope decisions, and acceptance authority or delegation. |
| Project / Delivery Manager | Coordinates plan, resources, dependencies, risks, decisions, and phase gates. |
| Business Analyst | Elicits, structures, analyzes, and traces stakeholder and business requirements. |
| System Engineer / Requirements Lead | Defines system requirements, interfaces, constraints, and requirement verification strategy. |
| System / Software Architect | Owns architecture, technical decisions, subsystem boundaries, and architectural quality. |
| Technical Lead | Guides detailed design, implementation practices, code quality, and technical coordination. |
| Developer | Implements, documents, reviews, and tests software components. |
| Test Manager / QA Lead | Defines test strategy, test governance, coverage reporting, and quality evidence. |
| Test Engineer | Designs and executes tests, records results, and verifies defect corrections. |
| Security / Privacy Specialist | Advises on threat models, controls, assessments, and security/privacy evidence. |
| Operations / SRE | Defines operational requirements, deployment controls, monitoring, support, and recovery readiness. |
| Configuration Manager | Controls baselines, versions, build/release identification, and configuration records. |
| Acceptance Authority | Makes and records the formal acceptance decision. |

### 30.1.1 Responsibility Assignment Principles

Every major artifact, phase output, and gate decision must have one clearly accountable owner, even where several people contribute. Responsibility assignment must be explicit for requirement approval, architecture approval, code review, test approval, risk acceptance, release authorization, and operational acceptance.

A lightweight RACI model may be used:

- **R — Responsible:** performs the work.
- **A — Accountable:** owns the outcome and makes or authorizes the decision. There should normally be one accountable role per decision.
- **C — Consulted:** provides input before the decision.
- **I — Informed:** receives the outcome.

The project must maintain a project-specific responsibility matrix. A generic role table in this methodology does not assign actual people or authority.

### 30.1.2 Suggested Decision Ownership

| Decision / artifact | Accountable role (typical) | Required consultation (typical) |
|---|---|---|
| Project charter and scope | Sponsor / Product Owner | Project Manager, Architecture, Operations |
| Stakeholder needs baseline | Product Owner / Acceptance Authority | Business Analysis, users, QA |
| System requirements baseline | Requirements Lead / System Owner | Product, Architecture, Development, QA, Security |
| Architecture baseline | System / Software Architect | Technical Lead, Security, Operations, QA |
| Detailed design | Technical Lead / Component Owner | Architecture, Development, QA, Security |
| Code merge | Designated code owner / Technical Lead | Peer reviewers, security as applicable |
| Test strategy and test summary | QA / Test Lead | Product, Development, Operations, Security |
| Residual risk acceptance | Authorized Risk Owner / Sponsor | Security, Legal, Product, Operations |
| Stakeholder acceptance | Acceptance Authority | Representative users, Product, QA, Operations |
| Production release | Release Authority | Operations, QA, Security, Product |
| Operational ownership | Service / Operations Owner | Product, Engineering, Support |

### 30.1 Separation of Duties

For high-risk systems, the person who implements a critical function should not be the sole authority declaring that function independently verified. The required level of independence should be determined by risk, contractual needs, and applicable standards.

---

## 31. Phase Gates and Decision Governance

A gate is a formal decision to proceed, rework, hold, or stop. It is not merely a status meeting.

| Gate | Review point | Minimum decision evidence |
|---|---|---|
| G0 | Project authorization | Charter, scope, feasibility, stakeholders, risk and quality approach |
| G1 | Stakeholder needs baseline | Reviewed needs, priorities, acceptance criteria, stakeholder approval |
| G2 | System requirements baseline | Verifiable system requirements, interfaces, coverage and review record |
| G3 | Architecture baseline | Architecture, decisions, risk assessment, interface contracts, review record |
| G4 | Detailed design baseline | Implementation-ready specifications, component test design, review record |
| G5 | Build readiness | Identified build, code review, automated checks, dependencies, unit tests |
| G6 | Component verification | Unit test evidence, coverage assessment, defect disposition |
| G7 | Integration verification | Interface and integration evidence, defect disposition |
| G8 | System verification | System test evidence, requirement coverage, residual risk assessment |
| G9 | Acceptance / validation | Acceptance results, operational readiness, formal acceptance decision |
| G10 | Release completion | Release approval, deployment evidence, post-deployment checks, operations handover |

### 31.1 Gate Review Procedure

For each gate, the phase owner prepares a gate package containing the applicable baseline identifiers, required deliverables, review findings, traceability/coverage status, open defects, risks, deviations, and proposed decision. The gate authority checks the evidence against the phase-specific exit criteria and records the decision.

A gate review must answer:

1. Are all required outputs present and identifiable?
2. Have required reviews and tests been performed?
3. Are findings and defects resolved or formally dispositioned?
4. Are traceability links and coverage current?
5. Are risks, assumptions, dependencies, and deviations understood?
6. Is the next phase ready to begin without relying on undocumented assumptions?

### 31.2 Gate Outcomes

Each gate must have one recorded outcome:

- **Approved:** entry criteria for the next phase are met.
- **Approved with actions:** progression is permitted with explicitly assigned, non-blocking actions and due dates.
- **Rework required:** specified outputs must be corrected and resubmitted.
- **On hold:** a dependency, risk, or decision prevents safe progression.
- **Rejected / stopped:** the project or proposed approach is not authorized to proceed.

A gate outcome must identify the approver, date, baseline version, unresolved actions, and any accepted risk. An "approved with actions" decision must specify which actions are non-blocking, who owns them, when they are due, and what condition would revoke approval. Blocking criteria must not be waived by relabeling them as actions.

### 31.3 Gate Re-entry and Reversal

A gate may be reopened when new evidence invalidates an earlier decision, a significant defect or risk is discovered, a baseline changes materially, or an external obligation is found to be unmet. The gate authority must determine which prior decisions and downstream evidence are affected. Reopening a gate does not necessarily invalidate the whole project; the impact must be assessed and recorded.

---

## 32. Metrics and Reporting

Metrics should support decisions and improvement, not reward superficial activity. Establish definitions, data sources, reporting cadence, and owners before using metrics for comparison.

Useful measures include:

### Requirements and Design

- Number and percentage of requirements reviewed and baselined.
- Requirement ambiguity, volatility, and change rate.
- Percentage of requirements with verification methods and acceptance criteria.
- Traceability completeness and orphan-item count.
- Number and severity of open design review findings.

### Implementation

- Build success rate and reproducibility.
- Code review completion and findings by severity.
- Static-analysis and dependency-risk trends.
- Defect discovery and rework trends.
- Automated test execution reliability.

### Testing

- Requirements and risk coverage by test level.
- Test pass, fail, blocked, and not-run rates.
- Defect density and severity distribution, interpreted in context.
- Defect age and time to resolution.
- Regression failure rate.
- Escaped defects discovered after release.
- Performance, reliability, security, and recovery results against thresholds.

### Delivery and Operations

- Gate approval and rework trends.
- Release success and rollback frequency.
- Deployment lead time and change failure rate, where relevant.
- Incident frequency, impact, and time to restore service.
- Availability, latency, and other service-level indicators.

Do not use code coverage, test pass rate, defect count, or velocity as standalone proof of product quality. Every metric requires context and interpretation.

---

## 33. Tailoring the Methodology

### 33.1 Purpose

Tailoring makes the methodology proportionate to the project while preserving its essential controls. The goal is not to maximize documentation; the goal is to create the minimum sufficient set of artifacts and evidence needed to manage risk and demonstrate correctness.

### 33.2 Tailoring Factors

Consider:

- System size, complexity, and architectural novelty.
- Consequence of failure and safety/security criticality.
- Regulatory, contractual, and audit obligations.
- Number of teams, vendors, components, and external interfaces.
- Requirement stability and stakeholder availability.
- Delivery cadence and deployment model.
- Reuse of existing platforms, components, and verified services.
- Availability of representative environments and test automation.

### 33.3 Permitted Tailoring Examples

- Combine system and software architecture reviews for a small, low-risk product.
- Use concise requirement records rather than a large formal specification when traceability remains clear.
- Automate repeated gate evidence collection in a CI/CD pipeline.
- Execute unit, integration, and system tests continuously across iterations.
- Use risk-based sampling for low-consequence requirements when justified.
- Reuse previously verified components when version, configuration, context, and evidence remain applicable.

### 33.4 Non-Negotiable Controls

Unless a documented, authorized exception applies, the project must retain:

- A clear statement of stakeholder need and intended use.
- Identifiable and reviewable requirements.
- Design decisions sufficient to guide implementation.
- Verification and validation planning.
- Traceability appropriate to project risk.
- Controlled versions of important work products.
- Recorded test results and defect dispositions.
- An evidence-based release and acceptance decision.

### 33.5 Project Tailoring Record

The tailoring record must state:

- Which phases, activities, and artifacts are used.
- Which activities are combined, simplified, or omitted.
- The reason for each tailoring decision.
- The substitute control or evidence, if any.
- The person approving the decision.
- The date and applicable project baseline.
- The risks introduced by the tailoring and the compensating controls.
- The date or event that triggers reconsideration of the tailoring decision.

---

## 34. Applying the V-Model in Agile and CI/CD Environments

The V-Model describes relationships between engineering definition and test evidence. It does not require a single large delivery at the end of a long sequential project.

An organization may apply the model incrementally:

1. Define and baseline a coherent set of stakeholder needs and system requirements for a product increment.
2. Refine architecture and detailed design to the level needed for that increment.
3. Implement in small, version-controlled changes.
4. Run automated unit, integration, and applicable system tests continuously.
5. Conduct stakeholder validation and acceptance at agreed increments or release points.
6. Maintain traceability and evidence across the increments.
7. Revisit affected definition and design artifacts when feedback or a change request modifies the product.

### 34.1 CI/CD Controls

A pipeline may automate selected V-Model controls, such as:

- Build and package validation.
- Unit and component tests.
- Static analysis and code-quality checks.
- Dependency and vulnerability scanning.
- Interface and contract tests.
- Integration tests.
- Selected system and regression tests.
- Artifact signing and provenance generation.
- Deployment policy checks and smoke tests.

Pipeline success is evidence only for the checks actually executed. A green pipeline does not automatically prove acceptance, usability, legal compliance, or fitness for intended use.

### 34.2 Incremental Baselines

For iterative delivery, baseline requirements and design at a controlled level of granularity. Each increment must identify the scope it changes, the tests that cover it, the evidence produced, and the release or deployment to which that evidence applies.

### 34.3 Definition of Ready and Definition of Done

A team may use a Definition of Ready (DoR) to determine whether a work item is sufficiently understood for implementation and a Definition of Done (DoD) to define the evidence required before work is considered complete. These team-level criteria supplement, but do not replace, phase exit criteria or release approval. The DoD should include linked acceptance criteria, review, automated checks, tests, documentation, security checks, and traceability as applicable.

### 34.4 Continuous Delivery Does Not Remove Governance

A continuous delivery pipeline may automate approvals for low-risk, pre-authorized changes, but the authorization model, policy, and evidence must remain explicit. Production deployment must be blocked when mandatory controls fail or required risk/acceptance decisions are missing. Automated policy decisions must be version-controlled and auditable.

---

# Part VIII — Required Project Artifacts

## 35. Artifact Register

The following register defines a recommended minimum set. A project may use different names or combine artifacts, provided the required information remains available and controlled.

| ID | Artifact | Purpose | Primary owner | Typical phase |
|---|---|---|---|---|
| A-01 | Project Charter / Initiation Record | Authorizes the work and defines initial boundaries | Project Manager / Sponsor | P0 |
| A-02 | Stakeholder Register | Identifies interested and affected parties | Business Analyst | P0–P1 |
| A-03 | Project Risk Register | Tracks delivery and product risks | Project Manager / Risk Owner | All phases |
| A-04 | Project Tailoring Record | Explains how this methodology is adapted | Project Manager / Quality Lead | P0 |
| A-05 | Stakeholder Needs Specification | Records stakeholder outcomes and needs | Product Owner / Business Analyst | P1 |
| A-06 | Acceptance Criteria and Plan | Defines validation conditions and acceptance authority | Product Owner / QA Lead | P1, P9 |
| A-07 | System Requirements Specification | Defines verifiable system requirements | Requirements Lead | P2 |
| A-08 | System Requirements Verification Matrix | Maps system requirements to verification methods and tests | QA / Requirements Lead | P2 onward |
| A-09 | Architecture Description | Defines system structure and major technical decisions | Architect | P3 |
| A-10 | Interface Specifications / ICDs | Defines component and external interface contracts | Architect / Technical Lead | P3 onward |
| A-11 | Architecture Decision Records | Preserves rationale for significant decisions | Architect | P3 onward |
| A-12 | Detailed Design Specification | Defines implementation-ready component behavior | Technical Lead | P4 |
| A-13 | Unit Test Specification / Suite | Defines component verification | Developers / QA | P4–P6 |
| A-14 | Source and Build Records | Identifies implementation and reproducible builds | Development / Build Engineer | P5 onward |
| A-15 | Integration Test Plan and Reports | Demonstrates interface and interaction correctness | QA / Integration Lead | P3, P7 |
| A-16 | System Test Plan and Reports | Demonstrates system requirement conformance | QA Lead | P2, P8 |
| A-17 | Acceptance Test Plan and Report | Demonstrates stakeholder validation and acceptance | Product Owner / QA | P1, P9 |
| A-18 | Defect and Deviation Register | Tracks failures, nonconformities, and waivers | QA / Project Team | All phases |
| A-19 | Traceability Matrix | Connects needs, requirements, design, code, tests, and evidence | Requirements / QA Lead | All phases |
| A-20 | Release Package and Manifest | Identifies the exact release contents | Release Manager / Build Engineer | P10 |
| A-21 | Deployment and Rollback Plan | Controls deployment and recovery | Operations / Release Manager | P10 |
| A-22 | Operational Readiness and Handover Record | Confirms support and operational ownership | Operations Lead | P9–P10 |
| A-23 | Maintenance and Retirement Records | Controls ongoing changes and end-of-life actions | Product / Operations Owner | P11 |
| A-24 | Verification and Validation Strategy | Defines test levels, test types, independence, coverage, and evidence principles | QA / Test Lead | P0–P2 |
| A-25 | Security / Privacy Requirements and Threat Model | Records security/privacy obligations, threats, controls, and residual risk | Security / Privacy Lead | P1–P3 onward |
| A-26 | Test Environment and Test Data Specification | Defines controlled environments, data, dependencies, and readiness | Test / Environment Lead | P2 onward |
| A-27 | CI/CD and Build Pipeline Definition | Records automated build, test, security, and release controls | Build / DevOps Lead | P5 onward |
| A-28 | Software Bill of Materials (SBOM) | Identifies release components and dependencies where required | Build / Security Lead | P5, P10 |
| A-29 | Operational Service Specification / Runbook | Defines support, monitoring, recovery, and operational procedures | Operations / SRE | P3, P9–P11 |
| A-30 | Release Verification and Configuration Audit | Confirms release contents match approved and tested baselines | Release / Configuration Manager | P10 |
| A-31 | Risk Acceptance and Deviation Records | Makes exceptions and residual risk explicit and authorized | Risk Owner / Sponsor | All phases |
| A-32 | Requirements Change / Impact Assessment | Records impact of changes across lifecycle artifacts and evidence | Requirements / Change Lead | All phases |

---

## 36. Recommended Document Structure for Project Artifacts

Each formal project artifact should contain, where relevant:

1. **Document control:** title, identifier, version, status, owner, author, reviewers, approvers, and dates.
2. **Purpose:** why the document exists.
3. **Scope:** what is and is not covered.
4. **References:** related requirements, standards, decisions, and documents.
5. **Definitions:** terminology and abbreviations.
6. **Main content:** information appropriate to the artifact type.
7. **Assumptions and constraints:** known limitations and dependencies.
8. **Traceability:** links to upstream and downstream artifacts.
9. **Review and approval:** review outcome and approval record.
10. **Change history:** version, date, author, and summary of change.

Not every lightweight artifact needs every heading. The project must retain enough metadata to identify its owner, version, status, and approval state.

---

# Part IX — Practical Execution Procedure

## 37. End-to-End Project Procedure

The following procedure provides an operational sequence for applying the methodology.

### Step 1 — Authorize and Frame the Project

Create the initiation record, identify stakeholders, define the problem and scope, assess feasibility and risk, assign roles, and approve the tailoring and quality approach.

**Completion evidence:** approved G0 record.

### Step 2 — Discover and Approve Stakeholder Needs

Elicit user and business needs, model important workflows, document constraints, define acceptance criteria, resolve conflicts, and obtain stakeholder approval.

**Completion evidence:** stakeholder needs baseline and G1 record.

### Step 3 — Specify the System

Translate needs into functional and non-functional system requirements. Define interfaces, data, operational conditions, constraints, verification methods, and measurable pass/fail criteria.

**Completion evidence:** approved system requirements baseline, verification matrix, and G2 record.

### Step 4 — Design the Architecture

Decompose the system, define component boundaries and interfaces, evaluate quality attributes and risks, record major decisions, and plan integration verification.

**Completion evidence:** approved architecture baseline, interface specifications, and G3 record.

### Step 5 — Complete Detailed Design

Define component behavior, algorithms, data structures, state transitions, errors, and local interfaces. Prepare component test design and review implementation readiness.

**Completion evidence:** approved detailed design and G4 record.

### Step 6 — Implement and Build

Implement version-controlled code, write unit tests, review changes, run automated checks, control dependencies, and create reproducible build artifacts.

**Completion evidence:** identified build, implementation records, and G5 record.

### Step 7 — Verify Components

Execute unit/component tests, record coverage and results, resolve defects, and confirm that components conform to detailed design.

**Completion evidence:** component verification report and G6 record.

### Step 8 — Verify Integration

Integrate components according to the approved strategy, test interfaces and interactions, exercise failure paths, resolve defects, and confirm architectural conformance.

**Completion evidence:** integration verification report and G7 record.

### Step 9 — Verify the Complete System

Execute functional and non-functional system tests, assess requirement coverage, resolve or disposition defects, and evaluate residual risk.

**Completion evidence:** system verification report and G8 record.

### Step 10 — Validate and Obtain Acceptance

Run representative stakeholder and operational scenarios, assess intended-use suitability, resolve acceptance blockers, and record the formal acceptance decision.

**Completion evidence:** acceptance report and G9 record.

### Step 11 — Release and Deploy

Approve the exact release, confirm deployment and rollback readiness, deploy, run post-deployment checks, and transfer operational ownership.

**Completion evidence:** release manifest, deployment record, and G10 record.

### Step 12 — Operate, Improve, and Maintain

Monitor the product, manage incidents and changes, preserve configuration and traceability, perform regression testing, and plan retirement when required.

**Completion evidence:** operational, maintenance, and change records.

---

# Part X — Checklists and Templates

## 38. Phase Completion Checklist

Before closing any phase, confirm:

- [ ] The phase objective has been met.
- [ ] Required inputs and dependencies are identified.
- [ ] Required outputs exist and are version-controlled.
- [ ] Outputs have been reviewed by appropriate people.
- [ ] Findings have been corrected or formally dispositioned.
- [ ] Upstream and downstream traceability links are updated.
- [ ] Risks, assumptions, and decisions are current.
- [ ] Changes are recorded and approved.
- [ ] Exit criteria are satisfied.
- [ ] The gate decision, approver, date, and baseline are recorded.

## 39. Requirement Quality Checklist

For each requirement, ask:

- [ ] Does it have a unique identifier?
- [ ] Is its source or rationale known?
- [ ] Does it describe one clear and necessary condition or capability?
- [ ] Is it unambiguous and internally consistent?
- [ ] Is it feasible within known constraints?
- [ ] Is it prioritized or assigned to a release?
- [ ] Is it measurable or otherwise objectively verifiable?
- [ ] Are its verification method and acceptance criteria defined?
- [ ] Are dependencies and interfaces identified?
- [ ] Is it linked to the relevant stakeholder need?

## 40. Architecture Review Checklist

- [ ] Are all major system requirements addressed?
- [ ] Are component responsibilities and boundaries clear?
- [ ] Are interfaces and contracts defined?
- [ ] Are dependencies and data flows understood?
- [ ] Are security and trust boundaries explicit?
- [ ] Are performance, resilience, scalability, and maintainability addressed?
- [ ] Are failure modes and recovery behavior considered?
- [ ] Is the architecture testable and observable?
- [ ] Are important technical decisions and trade-offs recorded?
- [ ] Are major risks assigned and dispositioned?

## 41. Implementation Readiness Checklist

- [ ] Is the approved design available to implementers?
- [ ] Are interfaces, data contracts, and error behavior defined?
- [ ] Are coding and secure-development standards known?
- [ ] Are dependencies and versions controlled?
- [ ] Are unit-test expectations understood?
- [ ] Are repository and build controls available?
- [ ] Are unresolved design questions recorded and assigned?

## 42. Test Readiness Checklist

- [ ] Is the test objective and scope clear?
- [ ] Are applicable requirements, risks, and design elements linked?
- [ ] Are expected results and pass/fail criteria defined?
- [ ] Is the build or component version identified?
- [ ] Is the environment suitable and recorded?
- [ ] Is test data available and appropriately protected?
- [ ] Are dependencies and test doubles ready?
- [ ] Are execution and evidence-recording procedures defined?
- [ ] Are defect handling and retest responsibilities clear?

## 43. Release Readiness Checklist

- [ ] Has the required system verification passed?
- [ ] Has stakeholder acceptance or the required approval been recorded?
- [ ] Are critical and major defects resolved or formally dispositioned?
- [ ] Are residual risks documented and accepted by the correct authority?
- [ ] Is the release package uniquely identified and reproducible?
- [ ] Are dependencies, licenses, and security findings reviewed?
- [ ] Are deployment, migration, backup, and rollback procedures ready?
- [ ] Are monitoring, alerting, support, and incident procedures ready?
- [ ] Are release notes and user/operational documentation complete?
- [ ] Is the release approval recorded?

---

## 44. Reusable Templates

### 44.1 Phase Gate Record

```markdown
# Phase Gate Record

- Project:
- Gate ID:
- Phase:
- Review date:
- Baseline / version reviewed:
- Decision authority:
- Participants:

## Required Evidence
- [ ] Required artifacts are available.
- [ ] Reviews are complete.
- [ ] Traceability is updated.
- [ ] Risks and defects are dispositioned.
- [ ] Exit criteria are satisfied.

## Findings and Actions
| ID | Finding / Action | Severity | Owner | Due Date | Status |
|---|---|---|---|---|---|

## Decision
- [ ] Approved
- [ ] Approved with actions
- [ ] Rework required
- [ ] On hold
- [ ] Rejected / stopped

## Rationale and Accepted Risks

## Approval
- Name:
- Role:
- Date:
```

### 44.2 Requirement Record

```markdown
## REQ-[ID] — [Short Requirement Name]

- Type: Functional / Performance / Security / Interface / Data / Other
- Source:
- Priority:
- Status: Draft / In Review / Approved / Changed / Retired
- Owner:

### Requirement
The system shall [specific, verifiable statement].

### Rationale
[Why this requirement is necessary.]

### Acceptance / Verification Criteria
[Observable, measurable pass/fail conditions.]

### Dependencies and Constraints
[Related requirements, interfaces, standards, or assumptions.]

### Traceability
- Parent stakeholder need:
- Allocated architecture element:
- Design element:
- Verification / validation cases:

### Change History
[Version, date, change, approver.]
```

### 44.3 Test Case Record

```markdown
## TEST-[ID] — [Test Name]

- Test level: Unit / Integration / System / Acceptance
- Objective:
- Requirement / risk / design references:
- Priority:
- Test type:
- Build / version:
- Environment:

### Preconditions
[Required state and configuration.]

### Test Data
[Data set, fixture, classification, and preparation.]

### Steps
1. [Action]
2. [Action]

### Expected Results
[Observable expected behavior and thresholds.]

### Execution Results
- Status: Not Run / Passed / Failed / Blocked / Not Applicable / Waived
- Actual result:
- Evidence links:
- Executed by:
- Execution date:

### Defects / Deviations
[Links and disposition.]
```

### 44.4 Architecture Decision Record

```markdown
# ADR-[ID] — [Decision Title]

- Status: Proposed / Accepted / Superseded / Rejected
- Date:
- Decision owner:

## Context
[Problem, constraints, requirements, and quality attributes.]

## Decision
[Selected approach.]

## Alternatives Considered
[Alternatives and why they were accepted or rejected.]

## Consequences
[Benefits, costs, risks, and follow-up actions.]

## Traceability
[Related requirements, architecture elements, interfaces, and tests.]
```

### 44.5 Change Request Record

```markdown
# CR-[ID] — [Change Title]

- Requester:
- Date:
- Status: New / Under Analysis / Approved / Rejected / Implemented / Verified / Closed
- Reason:

## Proposed Change
[What should change and why.]

## Impact Analysis
- Requirements:
- Architecture / interfaces:
- Detailed design:
- Code / dependencies:
- Tests / regression scope:
- Security / privacy / compliance:
- Operations / deployment:
- Cost / schedule:

## Decision
[Approval, rejection, or deferral with rationale.]

## Verification Evidence
[Tests, reviews, and results.]
```


### 44.6 Test Plan Record

```markdown
# TEST-PLAN-[ID] — [Test Level / Scope]

- Product / increment:
- Test level:
- Test owner:
- Version / status:
- Related requirements / risks / design baselines:

## Objectives and Scope
[What is included and excluded.]

## Test Types and Techniques
[Functional, performance, security, usability, reliability, etc.; methods selected.]

## Entry and Exit Criteria
[Conditions for starting and completing the test cycle.]

## Environment and Data
[Versions, configuration, dependencies, datasets, protection.]

## Test Items and Approach
[Components, interfaces, scenarios, automation, manual activities.]

## Coverage and Prioritization
[Requirement, risk, interface, scenario, and code coverage goals.]

## Roles and Independence
[Design, execution, review, approval.]

## Defect and Retest Process
[Workflow and severity/priority rules.]

## Evidence and Reporting
[Required logs, reports, approvals, and repositories.]

## Risks, Assumptions, and Dependencies
[Known limitations and mitigations.]
```

### 44.7 Defect Record

```markdown
# DEF-[ID] — [Defect Summary]

- Status: New / Triaged / Assigned / In Progress / Resolved / Retest / Closed / Deferred
- Severity:
- Priority:
- Reported by / date:
- Owner:
- Build / source revision:
- Environment / configuration:
- Related requirement / design / test:

## Description and Impact
[Observed problem and affected users or operations.]

## Preconditions and Reproduction Steps
[Repeatable steps, where applicable.]

## Expected Result
[Specified behavior.]

## Actual Result
[Observed behavior.]

## Evidence
[Logs, screenshots, traces, dumps, or measurements.]

## Root Cause / Resolution
[Cause, code or configuration change, and rationale.]

## Retest and Regression Evidence
[Build, tests executed, results.]

## Disposition / Closure Approval
[Fixed, duplicate, not a defect, deferred, accepted, or other approved state.]
```

### 44.8 Risk Record

```markdown
# RISK-[ID] — [Risk Title]

- Owner:
- Date identified / last reviewed:
- Status: Open / Treating / Accepted / Closed
- Likelihood:
- Impact:
- Exposure / rating:

## Cause, Uncertain Event, and Consequence
[Describe the complete risk statement.]

## Affected Scope
[Requirements, architecture, components, users, releases, operations.]

## Treatment Decision
[Avoid / Reduce / Transfer or Share / Accept.]

## Actions
| Action | Owner | Due date | Evidence | Status |
|---|---|---|---|---|

## Residual Risk and Approval
[Remaining exposure and authorized acceptance.]
```

### 44.9 Release Record

```markdown
# RELEASE-[ID] — [Release Name]

- Product / version:
- Release authority:
- Date / deployment window:
- Source revision / tag:
- Build identifier / artifact digest:
- Environment(s):

## Release Scope
[Included changes and known exclusions.]

## Verification and Acceptance Evidence
[Links to test summaries, acceptance decisions, coverage, and approvals.]

## Defects, Deviations, and Residual Risks
[Open items, waivers, owners, and approvals.]

## Security and Dependency Status
[Vulnerability review, SBOM, licenses, security approval as applicable.]

## Deployment and Rollback
[Procedure, backup/migration, rollback trigger, owner.]

## Operational Readiness
[Monitoring, alerting, runbooks, support, recovery, communications.]

## Approval and Outcome
[Approved / Rejected / Deferred; approver and date.]
```

### 44.10 Operational Readiness Record

```markdown
# OPS-READY-[ID] — [Product / Service]

- Service owner:
- Operations owner:
- Target environment:
- Release / configuration baseline:

## Readiness Checks
- [ ] Monitoring, logging, tracing, and alerting are configured.
- [ ] Service dashboards and service objectives are defined where applicable.
- [ ] Support ownership, escalation, and incident procedures are active.
- [ ] Backup, restore, recovery, and continuity procedures are tested as required.
- [ ] Access, secrets, certificates, and privileged operations are controlled.
- [ ] Capacity, performance, and dependency limits are understood.
- [ ] Runbooks, architecture, and known issues are available.
- [ ] Deployment, rollback, and emergency-change procedures are approved.
- [ ] Data retention, privacy, and audit obligations are addressed.

## Open Actions and Accepted Risks
[Owner, due date, approval, and review condition.]

## Handover Decision
[Accepted / Conditional / Rejected; name, role, date.]
```

### 44.11 Traceability and Coverage Record

```markdown
# TRACE-[ID] — [Product / Increment]

- Baseline date:
- Source baseline:
- Owner:

| Upstream item | Derived / allocated item | Implementation item | Test case | Result / evidence | Status |
|---|---|---|---|---|---|

## Coverage Summary
- Covered:
- Not covered:
- Not applicable (with rationale):
- Waived (with approval):
- Blocked / not run:

## Orphan and Change Analysis
[Unlinked requirements, tests, code, and impacted items.]
```

---

# Part XI — Common Misinterpretations and Anti-Patterns

## 45. What the V-Model Does Not Mean

The V-Model is often misunderstood. The following interpretations are incorrect:

1. **“Testing starts only after coding.”** Test strategy, acceptance criteria, and test design begin during requirements and design.
2. **“The process must be strictly linear.”** Controlled iteration and incremental delivery are permitted.
3. **“A completed document proves the phase is complete.”** A document must be reviewed, coherent, approved where required, and supported by evidence.
4. **“Passing tests proves the product is useful.”** Verification proves conformance to specified criteria; validation establishes suitability for intended use.
5. **“Every project needs the same volume of documentation.”** Documentation is tailored to risk and complexity, while essential traceability and evidence remain.
6. **“The right side can compensate for poor requirements.”** Testing cannot reliably prove an unstated, ambiguous, or incorrectly understood need.
7. **“A high test pass rate guarantees quality.”** Coverage, test design quality, environment relevance, defect severity, and residual risk also matter.
8. **“A release is approved because the code runs.”** Release requires defined evidence, acceptance, security and operational readiness, and authorized approval.

## 46. Anti-Patterns to Avoid

- Coding directly from informal requests without requirements analysis.
- Writing requirements that cannot be objectively tested.
- Designing interfaces only after implementation has begun.
- Treating architecture diagrams as substitutes for interface and behavior specifications.
- Creating tests with no traceability or clear expected results.
- Testing only successful paths and ignoring failure behavior.
- Using production-sensitive data in test environments without authorization and protection.
- Allowing unreviewed changes to baselined requirements or interfaces.
- Treating a mock or simulator result as proof of real integration without validating the gap.
- Closing defects without retest evidence.
- Accepting exceptions without named authority and residual-risk documentation.
- Deploying a build that cannot be tied to the test evidence used for release approval.

---

## 47. Standards and Further Alignment

This methodology is a practical V-Model reference. It is not itself an ISO, IEC, IEEE, regulatory, or certification standard. A project subject to external obligations must identify applicable clauses, determine applicability, map each obligation to lifecycle activities and evidence, and obtain approval from the appropriate compliance or assurance authority. Naming a standard does not establish conformity.

ISO/IEC/IEEE 12207:2026 defines a framework of software life-cycle processes but does not prescribe one specific life-cycle model or development methodology. It allows processes to be applied concurrently, iteratively, recursively, and incrementally, including in agile approaches. The organization or project remains responsible for selecting its life-cycle model and mapping applicable processes into it. This document is therefore a V-Model-oriented method for organizing project work and evidence; it is not a substitute for ISO/IEC/IEEE 12207 or a claim of conformity with it.

The following publications are useful references. The status shown below reflects the official ISO catalogue information checked for this edition on **2026-12-25**. Projects must re-check the official catalogue before contractual or regulatory use because standards can be amended, revised, or withdrawn.

| Reference | Relevant subject | Status / use in this methodology |
|---|---|---|
| [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html) | Software life-cycle processes | Published second edition (2026-04). Principal reference for software lifecycle processes; replaces the withdrawn 2017 edition. |
| [ISO/IEC/IEEE 15288:2023](https://www.iso.org/standard/81702.html) | System life-cycle processes | Published second edition (2023-05). Relevant when software is part of a broader system, product, or system-of-systems context. |
| [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) | Requirements engineering | Published edition; at the review date, the third-edition DIS was under development. Use the published edition unless an organization explicitly authorizes draft material as guidance. |
| [ISO/IEC/IEEE 29119-1:2022](https://www.iso.org/standard/81291.html) | Software testing — general concepts | Published second edition (2022-01). Useful for consistent testing terminology and concepts. |
| [ISO/IEC/IEEE 29119-2:2021](https://www.iso.org/standard/79428.html) | Software testing — test processes | Published second edition (2021-10). Useful for test governance, management, and implementation processes. |
| [ISO/IEC/25010:2023](https://www.iso.org/standard/25010) | Product quality model | Published second edition (2023-11). Useful for identifying and structuring product quality characteristics and evaluation criteria. |
| [ISO/IEC/IEEE 15289:2019](https://www.iso.org/standard/74909.html) | Life-cycle information items and documentation | Published fourth edition (2019-07); the fifth-edition DIS was under development at the review date. Useful when defining the purpose and content of lifecycle records and documents. |
| [ISO/IEC 27001:2022](https://www.iso.org/standard/27001) and [Amd 1:2024](https://www.iso.org/standard/88435.html) | Information security management systems | Published third edition (2022-10), with Amendment 1:2024. Relevant where an ISMS or contractual security-management obligation applies. |

Additional references may include OWASP application-security guidance, domain-specific safety and assurance standards, accessibility standards, privacy and data-protection law, cloud and operational frameworks, and organization-specific secure-development policies. Their applicability must be determined by the project; no universal list can replace legal, regulatory, contractual, or domain analysis.

### 47.1 Standards Mapping and Compliance Evidence

For each applicable external obligation, maintain a mapping with at least:

- Standard, regulation, contract, or policy identifier and edition.
- Clause or requirement reference.
- Applicability decision and rationale.
- Responsible process, phase, role, or control.
- Required work product or evidence.
- Verification or audit method.
- Compliance status, gap, corrective action, owner, and due date.

Draft International Standards (DIS), Committee Drafts, working drafts, and other materials under development are not published International Standards. They may inform planning, but must not be represented as mandatory published requirements unless separately incorporated by a contract or authorized policy.

---

## 48. Definition of Done for the Overall Project

A project using this methodology may be considered complete for a defined release when all applicable conditions below are satisfied:

- Stakeholder needs and intended use are documented and approved.
- System requirements are baselined, verifiable, and traceable.
- Architecture and detailed design are reviewed and controlled.
- The release build is uniquely identified and reproducible.
- Required code reviews and automated engineering checks are complete.
- Unit, integration, and system verification have met their defined exit criteria.
- Acceptance and validation have produced an authorized decision.
- Defects and deviations are resolved or formally accepted.
- Security, privacy, compliance, and operational obligations have been assessed.
- Release, deployment, rollback, monitoring, and support arrangements are ready.
- Required documentation, traceability, and evidence are stored and accessible.
- Ownership for operation and maintenance is assigned.
- Residual risks and known limitations are communicated to the appropriate stakeholders.

A project may declare a controlled exception only through the defined approval process. An exception must identify the unmet condition, reason, impact, compensating control, residual risk, approver, and review or expiration condition.

The Definition of Done is release-scoped. A product may continue to evolve after one release is complete; completion of a release does not mean that the product has reached the end of its lifecycle. The project must distinguish release completion, project closure, service transition, and final product retirement.

---

## 49. Final Philosophy

The V-Model is founded on a simple but demanding idea: **every important design decision must be connected to a way of proving that it was implemented correctly, and every delivered capability must be validated against the need that justified it.**

The left side establishes intent and turns that intent into progressively more precise engineering definitions. The bottom converts those definitions into a controlled implementation. The right side produces evidence—from individual components to the complete product—that the implementation conforms to its specifications and serves its intended purpose.

The model therefore treats development and testing as complementary parts of one engineering process. Requirements are not merely written; they are made verifiable. Design is not merely drawn; it is reviewed against constraints and quality attributes. Code is not merely completed; it is built, checked, and traced. Testing is not merely performed; it produces reproducible evidence. Release is not merely scheduled; it is authorized on the basis of verified results, validated needs, and understood residual risk.

**The governing principle is:** define before building, design for verification, verify at every level, validate against real needs, control every significant change, and release only when the evidence supports the decision.

In practical terms, the V-Model is a discipline of connected decisions and proof. It asks the team to make intent explicit, turn intent into testable commitments, make design decisions reviewable, build from controlled inputs, test the product at the right levels, learn from operational feedback, and preserve the evidence needed to explain why a release was considered acceptable. Its strength is not bureaucracy or the shape of the diagram; its strength is the unbroken connection between **need, requirement, design, implementation, verification, validation, and operational outcome**.

---

## Document Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 1.0.0 | 2026-12-25 | OpenAI | Initial comprehensive methodology baseline. |
| 1.1.0 | 2026-12-25 | OpenAI | Finalized edition: clarified lifecycle and test concepts; added phase entry criteria and accountability; expanded implementation, CI/CD, test governance, security, risk, configuration, gates, operational readiness, templates, and current standards references. |


---

## Document Maintenance Notice

The document owner should review this methodology at least annually and after material changes to lifecycle standards, security requirements, regulatory obligations, engineering platforms, or organizational governance. Updates must be versioned, reviewed, and approved. Projects already using a prior approved version must assess whether changes in a new edition affect their baselines, contractual commitments, or required evidence.
