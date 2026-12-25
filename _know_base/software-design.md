# Software Design & Engineering Knowledge Framework

**Document type:** Technology-agnostic engineering reference
**Status:** Consolidated reference edition
**Last reviewed:** 25 December 2026
**Primary file:** `software-design.md`

---

## Introduction

This document is a consolidated body of knowledge for the analysis, design, implementation, verification, delivery, operation, and continuous improvement of software systems. It brings together engineering principles, architectural approaches, methods, practices, standards, quality attributes, and management disciplines that contribute to professional software development.

Its purpose is to provide a common reference for the whole software lifecycle. It begins with understanding a problem and its users, continues through requirements and domain modelling, architecture, code, data, testing, security, and release engineering, and extends into production operations, maintenance, governance, and responsible retirement of software.

The document is **declarative rather than procedural**. It explains what a concept means, which engineering responsibility it addresses, why it exists, and—where useful—when it is applicable or what trade-offs it introduces. It is not a tutorial, a project-specific technical specification, a vendor catalogue, or a mandatory process model. A project should select and tailor the concepts that fit its risks, scale, domain, constraints, and intended service life.

The framework is technology-agnostic. Programming languages, frameworks, cloud providers, databases, build systems, and individual tools are implementation choices and are not prescribed here. Established standards and reference models are named where they provide a useful shared basis for engineering work.

### What this document includes

- Principles for readable, maintainable, secure, and reliable implementation.
- Architectural approaches and methods for structuring systems and managing dependencies.
- Requirements, domain modelling, data management, testing, and quality assurance.
- Security, privacy, resilience, performance, and operational reliability.
- Development workflows, collaboration, build and release engineering, and maintenance.
- User experience, accessibility, documentation, governance, and professional responsibility.
- References to recognized standards and authoritative guidance where they clarify or formalize a discipline.

### What this document deliberately excludes

This is not a catalogue of individual software design patterns. It does not enumerate object-oriented, enterprise application, integration, distributed-systems, or user-interface solution patterns. It also avoids prescribing a particular programming language, framework, infrastructure vendor, toolchain, or project-management product. System-level architecture styles and broad architectural approaches are included where they help explain structural choices; individual solution patterns remain outside the scope.

### How to read the entries

Each concept is presented in a consistent form:

- **Name and category** identify the recognized concept and its general type.
- **Definition** explains what the concept means.
- **Responsibility** explains which engineering concern it addresses.
- **Application note**, where included, identifies conditions, limits, or trade-offs that prevent the concept from being treated as a universal rule.

The entries are intentionally concise, but foundational concepts receive additional explanation. Related concepts are cross-referenced rather than repeatedly redefined.

### Concept categories

The concepts in this framework are not all the same kind of thing. Correct classification matters because a principle, method, standard, and quality attribute should not be treated as interchangeable.

| Category | Meaning | Typical role |
|---|---|---|
| **Principle** | A general rule or guideline for engineering decisions. | Guides choices across implementations. |
| **Architectural approach or style** | A way of organizing a system, its boundaries, or major responsibilities. | Shapes the structure of a solution. |
| **Method or methodology** | A defined way of carrying out an engineering activity. | Organizes analysis, design, implementation, or verification. |
| **Practice or technique** | A repeatable activity or implementation technique. | Helps apply principles and methods in daily work. |
| **Standard or specification** | A formally or publicly defined set of requirements, terms, or interface rules. | Provides a basis for conformance or interoperability. |
| **Framework or reference model** | An organized body of guidance, controls, or concepts. | Supports assessment, planning, or adoption. |
| **Quality attribute** | A property describing how well a system or component performs a relevant function. | Provides a basis for requirements and evaluation. |
| **Metric or indicator** | A defined measurement used to understand a system or process. | Supplies evidence for decisions and improvement. |
| **Property** | A behavioural characteristic an operation or component is expected to preserve. | Defines correctness or safety expectations. |

---

## Contents

1. [Requirements & Domain Understanding](#1-requirements--domain-understanding) — identifies the problem, users, business rules, constraints, and verifiable expectations.
2. [Architecture & System Design](#2-architecture--system-design) — defines system structure, boundaries, dependencies, interfaces, and architectural decisions.
3. [Code Quality & Implementation](#3-code-quality--implementation) — establishes practices for clear, consistent, maintainable, and robust source code.
4. [Data Management & Integrity](#4-data-management--integrity) — governs data modelling, quality, persistence, consistency, evolution, retention, and recovery.
5. [Testing & Verification](#5-testing--verification) — provides evidence that requirements and quality expectations are satisfied and remain satisfied after change.
6. [Security & Privacy](#6-security--privacy) — protects identities, systems, information, and software supply chains throughout the lifecycle.
7. [Performance, Scalability & Resilience](#7-performance-scalability--resilience) — addresses responsiveness, capacity, resource efficiency, fault tolerance, and recovery.
8. [Development Process & Software Delivery](#8-development-process--software-delivery) — covers lifecycle methods, collaboration, change control, automation, builds, and releases.
9. [Operations, Reliability & Maintenance](#9-operations-reliability--maintenance) — governs production operation, service objectives, observability, incident response, and maintenance.
10. [User Experience & Accessibility](#10-user-experience--accessibility) — makes software useful, understandable, inclusive, and suitable for its users and environments.
11. [Documentation & Engineering Knowledge](#11-documentation--engineering-knowledge) — preserves information needed to understand, develop, operate, and evolve the system.
12. [Engineering Governance, Risk & Professional Responsibility](#12-engineering-governance-risk--professional-responsibility) — addresses accountability, risk, compliance, licensing, ethics, and sustainable engineering.
13. [Cross-Cutting Engineering Principles & Quality Attributes](#13-cross-cutting-engineering-principles--quality-attributes) — connects concerns that influence several disciplines and explains how to apply the framework.
14. [Glossary](#14-glossary) — provides concise explanations of frequently used terms and distinctions.
15. [References & Further Reading](#15-references--further-reading) — identifies authoritative standards, specifications, and guidance relevant to the framework.

---

## 1. Requirements & Domain Understanding

**Purpose:** Ensure that software solves the intended problem, represents the relevant domain accurately, and has clear, testable expectations before and throughout implementation.

Requirements and domain understanding are the foundation for later engineering decisions. Unclear or incorrect requirements cannot be repaired merely by writing cleaner code or selecting a better architecture. Requirements should evolve as knowledge improves, but changes must remain visible, reasoned, and traceable.

### 1.1 Product Problem and Stakeholder Understanding

- **Problem Definition** *(analysis practice)* — a precise statement of the problem, unmet need, or opportunity the software is intended to address. **Responsibility:** Prevents confusing a requested feature with the underlying problem.
- **Stakeholder Analysis** *(analysis practice)* — identification of people, groups, organizations, and systems affected by the product or able to influence its requirements. **Responsibility:** Makes interests, authority, expectations, and potential conflicts visible.
- **User Research** *(research practice)* — structured investigation of user goals, contexts, behaviours, needs, and constraints. **Responsibility:** Replaces unsupported assumptions with evidence about real users.
- **Product Vision and Outcomes** *(product-management concept)* — a concise description of the intended product direction and the outcomes it should create. **Responsibility:** Connects individual features to a coherent purpose.
- **Feasibility Analysis** *(analysis method)* — assessment of technical, operational, economic, legal, and schedule feasibility. **Responsibility:** Identifies material constraints and risks before substantial investment.
- **Scope Definition** *(planning practice)* — explicit identification of what the system or delivery increment will and will not include. **Responsibility:** Controls expectations and prevents uncontrolled expansion.
- **Assumptions and Constraints** *(requirements artefacts)* — documented beliefs that influence the solution and limits the solution must respect. **Responsibility:** Makes hidden dependencies and boundaries reviewable.
- **Outcome Measures** *(measurement practice)* — indicators that show whether the product achieves its intended user or business outcomes. **Responsibility:** Distinguishes delivery of features from delivery of value.

### 1.2 Requirements Engineering

- **Requirements Engineering** *(engineering discipline)* — systematic discovery, analysis, specification, validation, prioritization, and management of requirements throughout the software lifecycle. **Responsibility:** Maintains a shared, controlled understanding of what the system must achieve.
- **Requirements Elicitation** *(method)* — gathering requirements through interviews, workshops, observation, document analysis, prototypes, and other techniques. **Responsibility:** Discovers needs that may not be expressed in initial requests.
- **Functional Requirements** *(requirement type)* — statements describing functions, services, workflows, and behaviours the software must provide. **Responsibility:** Defines what the system must do.
- **Non-Functional Requirements (NFRs)** *(requirement type)* — statements describing quality attributes and constraints such as performance, security, availability, accessibility, maintainability, and interoperability. **Responsibility:** Defines how well the system must operate and under which conditions.
- **Requirements Quality** *(quality discipline)* — making requirements necessary, clear, unambiguous, feasible, consistent, verifiable, and traceable. **Responsibility:** Reduces implementation disputes and acceptance ambiguity.
- **Requirements Prioritization** *(decision practice)* — ranking requirements by value, urgency, risk, dependency, cost, and constraint. **Responsibility:** Directs limited delivery capacity toward the most important outcomes.
- **Acceptance Criteria** *(verification specification)* — explicit conditions a feature or requirement must satisfy to be accepted. **Responsibility:** Converts expectations into observable checks.
- **Requirements Traceability** *(control practice)* — connecting requirements to architecture, implementation, tests, risks, and releases. **Responsibility:** Supports coverage analysis and change-impact assessment.
- **Requirements Change Management** *(governance practice)* — evaluation, approval, communication, and tracking of requirement changes. **Responsibility:** Prevents changes from silently invalidating design or test assumptions.
- **Requirements Baseline** *(configuration-control concept)* — an agreed, identifiable set of requirements used as a reference for a defined stage or release. **Responsibility:** Makes the scope of a decision or verification effort explicit.
- **Use Cases** *(requirements technique)* — structured descriptions of interactions through which an actor achieves a goal using the system. **Responsibility:** Clarifies behaviour across complete user goals.
- **User Stories** *(agile requirements format)* — concise descriptions of a user need or capability, normally accompanied by acceptance criteria. **Responsibility:** Keeps feature discussion focused on user value; a story is not a substitute for detailed constraints where those are required.
- **Specification by Example** *(requirements and testing technique)* — use of concrete examples and expected outcomes to clarify rules and behaviour. **Responsibility:** Reduces ambiguity and bridges requirements and automated verification.

### 1.3 Domain Analysis and Modelling

- **Domain Analysis** *(analysis discipline)* — investigation of concepts, processes, terminology, policies, and constraints in the problem domain. **Responsibility:** Ensures that software reflects the real subject matter rather than accidental assumptions.
- **Domain Model** *(model)* — structured representation of relevant domain concepts, relationships, states, and rules. **Responsibility:** Provides a coherent basis for domain logic and communication.
- **Domain-Driven Design (DDD)** *(design approach)* — an approach that places the domain model and domain language at the centre of software design, especially where business rules are complex. **Responsibility:** Aligns software boundaries and models with meaningful domain distinctions. **Application note:** DDD is not required for every application; its value depends on domain complexity and the cost of modelling.
- **Ubiquitous Language** *(domain-design practice)* — a consistent vocabulary shared by domain experts and the engineering team and reflected in models and code. **Responsibility:** Reduces translation errors between business language and implementation.
- **Bounded Context** *(domain boundary)* — an explicit boundary within which a domain model and its terms have a specific, consistent meaning. **Responsibility:** Prevents different meanings of the same term from being mixed in one model.
- **Business Rules** *(domain knowledge)* — policies, calculations, eligibility conditions, and constraints that determine valid business behaviour. **Responsibility:** Keeps domain decisions explicit and consistently enforced.
- **State and Lifecycle Modelling** *(modelling technique)* — description of valid states, transitions, events, and terminal conditions for domain entities or processes. **Responsibility:** Prevents invalid transitions and undefined lifecycle behaviour.
- **Context Mapping** *(domain analysis technique)* — documentation of relationships, dependencies, and translation boundaries between domain contexts. **Responsibility:** Makes cross-domain integration and ownership explicit.

### 1.4 Contracts, Formalization, and Validation

- **Design by Contract (DbC)** *(design principle)* — definition of preconditions, postconditions, and invariants that specify component obligations and guarantees. **Responsibility:** Makes valid use and expected behaviour explicit.
- **Precondition** *(contract element)* — a condition that must hold before an operation is invoked. **Responsibility:** Defines the caller's obligations.
- **Postcondition** *(contract element)* — a condition guaranteed after an operation completes successfully. **Responsibility:** Defines the operation's promised result.
- **Invariant** *(correctness property)* — a condition that must remain true for an object, component, or system in all relevant valid states. **Responsibility:** Protects consistency across state changes.
- **Formal Specification** *(formal method)* — a mathematically precise description of expected system properties or behaviour. **Responsibility:** Removes ambiguity for critical or mathematically complex requirements.
- **Model Checking** *(formal verification technique)* — automated exploration of a formal model to determine whether specified properties hold across possible states. **Responsibility:** Finds classes of state and concurrency defects that ordinary example-based tests may miss.
- **Verification and Validation (V&V)** *(quality disciplines)* — verification evaluates whether specified requirements have been met; validation evaluates whether the resulting product satisfies stakeholder needs and intended use. **Responsibility:** Separates conformance to specification from fitness for purpose.
- **Requirements Validation** *(review practice)* — confirmation that requirements represent real needs and are suitable for implementation and evaluation. **Responsibility:** Detects wrong, missing, contradictory, or impractical requirements before they propagate.

---

## 2. Architecture & System Design

**Purpose:** Define a coherent structure for the system, allocate responsibilities, establish boundaries and contracts, manage dependencies, and make significant design trade-offs explicit.

Architecture is the set of fundamental structures and decisions that shape a system. It is not limited to diagrams or technology choices. It includes relationships between elements, the constraints that govern them, and the reasons important decisions were made. Good architecture supports required qualities without imposing unnecessary complexity.

### 2.1 Architectural Drivers and Quality Attributes

- **Software Architecture** *(engineering discipline)* — the fundamental organization of a software system, including its elements, relationships, externally visible properties, and governing decisions. **Responsibility:** Provides the structural basis for meeting functional and quality requirements.
- **Architectural Drivers** *(decision inputs)* — the most influential requirements, constraints, risks, and quality attributes that shape architectural decisions. **Responsibility:** Keeps design effort focused on what materially affects the solution.
- **Quality Attribute Scenarios** *(architecture analysis technique)* — structured statements describing a stimulus, operating context, expected response, and response measure for a quality attribute. **Responsibility:** Turns vague goals such as "fast" or "reliable" into evaluable expectations.
- **Architecture Trade-off Analysis** *(evaluation method)* — structured comparison of architectural alternatives against competing qualities, costs, and risks. **Responsibility:** Makes consequences visible rather than assuming one structure is best in every dimension.
- **Architecture Evaluation** *(review practice)* — assessment of architecture against requirements, risks, constraints, and quality scenarios. **Responsibility:** Detects structural problems before they become expensive implementation dependencies.
- **Architecture Fitness Functions** *(automated or repeatable checks)* — checks that provide evidence that architectural rules or quality expectations continue to hold as a system evolves. **Responsibility:** Prevents architecture from deteriorating unnoticed.

### 2.2 Architectural Approaches and System Styles

- **Clean Architecture** *(architectural approach)* — an approach that separates core business rules from delivery mechanisms and infrastructure, with dependencies directed toward stable policies and abstractions. **Responsibility:** Keeps important business logic less dependent on user interfaces, databases, frameworks, and external services.
- **Layered Architecture** *(architectural style)* — organization of a system into layers with defined responsibilities and dependency rules. **Responsibility:** Separates concerns such as presentation, application coordination, domain logic, and infrastructure.
- **Modular Architecture** *(architectural approach)* — organization of a system into cohesive modules with explicit responsibilities and controlled dependencies. **Responsibility:** Limits the spread of change and supports local reasoning.
- **Modular Monolith** *(system style)* — a single deployable application internally divided into well-defined modules. **Responsibility:** Combines simple deployment and operation with meaningful internal boundaries.
- **Microservices Architecture** *(distributed system style)* — a system composed of independently deployable services organized around explicit capabilities or domain boundaries. **Responsibility:** Enables independent deployment and scaling where organizational and operational maturity support it. **Application note:** It introduces network, observability, deployment, data-consistency, and operational complexity; it should not be selected solely because it is fashionable.
- **Service-Oriented Architecture (SOA)** *(architectural approach)* — organization of capabilities as interoperable services with explicit contracts. **Responsibility:** Supports integration and reuse across independently managed systems.
- **Event-Driven Architecture** *(architectural style)* — organization of interactions around the production, publication, and consumption of events. **Responsibility:** Supports asynchronous communication and temporal decoupling. **Application note:** Eventual consistency, event ordering, replay, duplicate delivery, and failure handling require explicit treatment.
- **Client-Server Architecture** *(architectural style)* — separation between clients that request capabilities and servers that provide them. **Responsibility:** Defines a clear interaction model across a network or process boundary.
- **Distributed Architecture** *(system structure)* — a system whose components execute across multiple processes or machines and communicate through a network. **Responsibility:** Supports distribution of workload and ownership, while requiring explicit handling of partial failure, latency, and consistency.
- **Evolutionary Architecture** *(design approach)* — architecture designed to change safely as requirements, technology, and organizational constraints evolve. **Responsibility:** Supports adaptation through deliberate boundaries, feedback, and continuous evaluation.

Architecture styles describe broad system organization. They are not a recommendation to use every style, and they do not replace project-specific analysis.

### 2.3 Structural Design Principles

- **SOLID** *(principle set)* — five object-oriented design principles that help create components with clear responsibilities and manageable dependencies:
  - **Single Responsibility Principle (SRP)** — a component should have one coherent responsibility and one primary reason to change. **Responsibility:** Prevents unrelated concerns from accumulating in one component.
  - **Open/Closed Principle (OCP)** — stable software entities should be extensible without repeated modification of established behaviour. **Responsibility:** Supports controlled evolution. **Application note:** Extension points should be introduced where change is expected, not speculatively everywhere.
  - **Liskov Substitution Principle (LSP)** — a subtype or implementation used through an abstraction must preserve the behavioural expectations of that abstraction. **Responsibility:** Protects substitutability and contract correctness.
  - **Interface Segregation Principle (ISP)** — clients should not be forced to depend on operations they do not use. **Responsibility:** Keeps interfaces focused and reduces unnecessary coupling.
  - **Dependency Inversion Principle (DIP)** — high-level policies should not depend directly on low-level implementation details; both should depend on stable abstractions. **Responsibility:** Keeps core policy independent from replaceable technical details.
- **Separation of Concerns (SoC)** *(design principle)* — division of a system into parts that address distinct responsibilities. **Responsibility:** Prevents unrelated concerns from becoming entangled.
- **High Cohesion** *(structural quality)* — the degree to which responsibilities within a module or component belong together. **Responsibility:** Makes components easier to understand, test, and change.
- **Low Coupling** *(structural quality)* — minimization of unnecessary dependencies between components. **Responsibility:** Reduces the impact of local changes on the rest of the system.
- **Encapsulation** *(design principle)* — protection of internal state and implementation behind a defined public interface. **Responsibility:** Prevents external code from relying on unstable internal details.
- **Information Hiding** *(design principle)* — concealment of design decisions that callers do not need to know. **Responsibility:** Allows internal implementation to change without forcing unrelated changes elsewhere.
- **Law of Demeter** *(design guideline)* — a component should communicate through immediate interfaces it owns or is given rather than depend on long chains of another component's internals. **Responsibility:** Reduces knowledge of unrelated internal structures.
- **Dependency Injection (DI)** *(implementation technique)* — provision of a component's dependencies from an external composition point rather than constructing all dependencies internally. **Responsibility:** Supports replaceability, configuration, and isolated testing.
- **Explicit Boundaries** *(architecture principle)* — clear definition of ownership and permitted interaction between components, domains, and systems. **Responsibility:** Prevents hidden dependencies and uncontrolled access to internal state.

### 2.4 Interfaces, APIs, and Contracts

- **API-First Design** *(design approach)* — defining an API's purpose, operations, data structures, errors, and behavioural expectations before or alongside implementation. **Responsibility:** Makes integration contracts visible early and enables parallel work.
- **Contract-Driven Design** *(design approach)* — treating explicit interface contracts as the agreement between providers and consumers. **Responsibility:** Reduces assumptions about input, output, errors, compatibility, and behaviour.
- **Interface Definition** *(engineering artefact)* — a machine-readable or human-readable description of how a component or service can be used. **Responsibility:** Enables consistent implementation, testing, and integration.
- **OpenAPI** *(interface specification)* — a language-agnostic specification for describing HTTP APIs. **Responsibility:** Provides a machine-readable contract for API documentation, tooling, and validation. **Application note:** Use the specification version supported by the project ecosystem; the current published reference checked for this edition is OpenAPI 3.2.0.
- **API Versioning** *(compatibility practice)* — controlled evolution of externally consumed interfaces. **Responsibility:** Allows change while managing the impact on existing consumers.
- **Backward Compatibility** *(compatibility property)* — preservation of previously supported behaviour or interfaces for existing consumers. **Responsibility:** Prevents upgrades from unexpectedly breaking integrations. **Application note:** Compatibility is a deliberate contract, not a guarantee that every change can be made without migration.
- **Interoperability** *(quality attribute)* — the ability of systems or components to exchange information and use the information exchanged correctly. **Responsibility:** Supports reliable collaboration across boundaries.
- **Idempotency** *(operation property)* — the property that repeating an operation with the same intended request does not create additional unintended effects. **Responsibility:** Makes retry and duplicate-request handling safer in distributed interactions.

### 2.5 Architecture Description and Decisions

- **Architecture Description** *(documentation artefact)* — a structured representation of architecture, concerns, viewpoints, models, and relationships. **Responsibility:** Communicates system structure to stakeholders with different needs.
- **Architecture Viewpoint and View** *(architecture documentation concepts)* — a viewpoint defines conventions for addressing a concern; a view presents the architecture from that viewpoint. **Responsibility:** Keeps architecture communication relevant to each stakeholder concern.
- **Architecture Decision Record (ADR)** *(decision record)* — a concise record of a significant architectural decision, its context, considered alternatives, consequences, and status. **Responsibility:** Preserves decision rationale and prevents repeated rediscovery.
- **Architecture Governance** *(engineering governance practice)* — review and management of architectural principles, boundaries, exceptions, and material decisions. **Responsibility:** Maintains consistency without blocking justified evolution.
- **Technical Debt** *(engineering concept)* — future change cost or risk created by shortcuts, deferred work, obsolete assumptions, or design compromises. **Responsibility:** Makes the long-term consequences of expedient decisions visible. **Application note:** Not every compromise is irresponsible; debt should be recorded, understood, and managed according to risk.

---

## 3. Code Quality & Implementation

**Purpose:** Produce source code that expresses intent clearly, behaves predictably, is safe to modify, and remains understandable over time.

Code quality is not a matter of formatting alone. It includes correctness, clarity, consistency, bounded complexity, error handling, state management, and adherence to architecture. Clean code does not compensate for poor requirements or unsuitable system design, but it reduces the cost and risk of implementation changes.

### 3.1 Readability and Simplicity

- **Clean Code** *(implementation approach)* — source code that communicates intent clearly through meaningful names, coherent structure, focused operations, and limited unnecessary complexity. **Responsibility:** Reduces the effort required to understand, debug, and modify implementation.
- **DRY — Don't Repeat Yourself** *(principle)* — avoid unnecessary duplication of knowledge, rules, or logic. **Responsibility:** Reduces the chance that one business rule will be changed inconsistently in multiple places. **Application note:** Similar-looking code is not always the same knowledge; abstraction should not combine concepts that change for different reasons.
- **KISS — Keep It Simple** *(principle)* — prefer the simplest solution that adequately meets verified requirements. **Responsibility:** Controls accidental complexity and makes behaviour easier to reason about.
- **YAGNI — You Aren't Gonna Need It** *(principle)* — do not implement speculative functionality or abstractions without a current, justified need. **Responsibility:** Prevents premature complexity and unused maintenance obligations.
- **Meaningful Naming** *(coding practice)* — names should communicate purpose, domain meaning, and intent at the level of abstraction where they are used. **Responsibility:** Makes code self-explanatory and reduces misleading assumptions.
- **Small, Focused Functions and Modules** *(design practice)* — operations and modules should remain understandable units with coherent responsibilities. **Responsibility:** Limits the unrelated context required to understand a change. **Application note:** There is no universally correct line count; cohesion and clarity matter more than arbitrary size limits.
- **Consistent Coding Standards** *(team practice)* — agreed naming, formatting, file organization, language usage, and documentation conventions. **Responsibility:** Reduces incidental differences and review noise.
- **Comments and Code Documentation** *(communication practice)* — comments should explain intent, constraints, non-obvious decisions, or external contracts rather than restate code. **Responsibility:** Preserves knowledge that cannot be made clear through implementation alone.

### 3.2 Correctness, State, and Type Safety

- **Type Safety** *(correctness property)* — use of a type system and type checks to prevent invalid operations and incompatible values. **Responsibility:** Detects certain classes of errors before or during execution.
- **Immutability** *(state-management principle)* — preference for values that do not change after creation where practical. **Responsibility:** Reduces hidden state transitions, accidental mutation, and side effects.
- **Explicit State Management** *(implementation practice)* — clear representation of valid states and transitions rather than reliance on scattered or implicit flags. **Responsibility:** Makes behaviour predictable and invalid states harder to express.
- **Error Handling** *(implementation discipline)* — definition of how expected failures, exceptional conditions, and unrecoverable faults are represented, propagated, logged, and communicated. **Responsibility:** Prevents failures from being silently ignored or transformed into misleading success.
- **Fail Fast** *(implementation principle)* — detection of invalid input, configuration, and state as close as possible to their origin. **Responsibility:** Prevents defects from propagating and makes diagnosis easier. **Application note:** Fail-fast behaviour must not expose sensitive information or create unsafe partial updates.
- **Defensive Programming** *(implementation practice)* — validation of assumptions at boundaries and protection of critical invariants against unexpected conditions. **Responsibility:** Prevents invalid data and states from entering important components. **Application note:** Excessive defensive checks can obscure logic; validate at meaningful trust and ownership boundaries.
- **Concurrency Safety** *(correctness discipline)* — prevention of race conditions, lost updates, deadlocks, and inconsistent state in concurrent operations. **Responsibility:** Preserves correctness under simultaneous execution.
- **Resource Lifecycle Management** *(implementation discipline)* — controlled acquisition, use, release, and recovery of resources such as files, memory, locks, connections, and handles. **Responsibility:** Prevents leaks, contention, and resource exhaustion.
- **Input and Output Boundaries** *(implementation discipline)* — validation and conversion of external data at system boundaries and serialization according to the receiving context. **Responsibility:** Keeps untrusted representations from leaking into internal domain assumptions or unsafe output contexts.

### 3.3 Structural and Dependency Quality

- **Encapsulation** *(design principle)* — exposing only the operations and state required by callers. **Responsibility:** Protects internal implementation from uncontrolled access.
- **High Cohesion and Low Coupling** *(structural qualities)* — keeping related responsibilities together and unnecessary dependencies apart. **Responsibility:** Makes changes more local and modules easier to test.
- **Separation of Concerns** *(design principle)* — keeping distinct responsibilities from being mixed in one implementation unit. **Responsibility:** Reduces conceptual entanglement. **Primary architectural treatment:** Chapter 2.
- **Dependency Management** *(engineering practice)* — deliberate declaration, constraint, update, and removal of external and internal dependencies. **Responsibility:** Controls compatibility, security, licensing, reproducibility, and maintenance risks.
- **Abstraction Discipline** *(design practice)* — introducing abstractions to express meaningful variation or isolate a real boundary, not merely to add layers. **Responsibility:** Keeps flexibility proportionate to actual change needs.

### 3.4 Static Quality and Refactoring

- **Static Analysis** *(verification technique)* — examination of source code or other artefacts without executing the application. **Responsibility:** Finds potential defects, unsafe constructs, complexity, and violations of agreed rules early.
- **Linting** *(automated practice)* — automated detection of suspicious constructs and style or convention violations. **Responsibility:** Provides fast, repeatable feedback on source quality.
- **Automated Formatting** *(automated practice)* — consistent application of formatting rules. **Responsibility:** Removes avoidable formatting variation from code review.
- **Refactoring** *(maintenance technique)* — restructuring implementation without intentionally changing externally observable behaviour. **Responsibility:** Improves internal design while preserving functionality; tests provide evidence that behaviour remains intact.
- **Code Smells** *(review vocabulary)* — recognizable symptoms that may indicate deeper structural problems. **Responsibility:** Helps reviewers identify areas that merit investigation; a smell is a prompt for analysis, not proof of a defect.
- **Complexity Management** *(quality practice)* — monitoring and reduction of unnecessary cognitive, structural, and control-flow complexity. **Responsibility:** Keeps implementation understandable and changeable.
- **Code Quality Metrics** *(measurement practice)* — measures such as complexity, duplication, churn, dependency health, and defect trends. **Responsibility:** Provides indicators for investigation and improvement. **Application note:** Metrics are proxies, not direct measures of developer value or correctness; they must not be used as isolated performance targets.

---
## 4. Data Management & Integrity

**Purpose:** Ensure that data is correctly modelled, validated, stored, accessed, changed, protected, retained, and recoverable throughout its lifecycle.

Data is both an implementation concern and a long-term product asset. Decisions about data shape, ownership, consistency, retention, and migration often outlive individual application versions. Data quality and lifecycle responsibilities must therefore be designed into the system rather than left to database configuration alone.

### 4.1 Data Modelling and Representation

- **Data Architecture** *(architecture discipline)* — organization of data assets, stores, flows, ownership, integration, and governance across a system. **Responsibility:** Ensures that data structures and movement support system requirements.
- **Data Modelling** *(design discipline)* — definition of entities, attributes, relationships, constraints, and semantics. **Responsibility:** Creates a coherent representation of the information the system must manage.
- **Conceptual, Logical, and Physical Data Models** *(model levels)* — conceptual models describe domain information; logical models define structures and relationships independently of a specific storage engine; physical models express implementation-specific storage. **Responsibility:** Separates business meaning from storage decisions.
- **Data Normalization** *(relational design technique)* — structuring relational data to reduce unintended duplication and update anomalies. **Responsibility:** Protects consistency in relational models. **Application note:** Denormalization may be justified by measured performance or read requirements, but introduces synchronization responsibilities.
- **Data Constraints** *(integrity controls)* — rules such as required values, uniqueness, referential integrity, ranges, and domain restrictions enforced at appropriate boundaries. **Responsibility:** Prevents invalid or contradictory data from being stored.
- **Data Dictionary and Metadata** *(documentation practices)* — definitions of fields, units, formats, ownership, sensitivity, and meaning. **Responsibility:** Makes data understandable and consistently interpreted.

### 4.2 Data Quality and Integrity

- **Data Integrity** *(quality property)* — preservation of data accuracy, consistency, validity, and completeness across operations and storage. **Responsibility:** Ensures that information remains trustworthy.
- **Data Quality** *(quality discipline)* — assessment of dimensions such as accuracy, completeness, consistency, uniqueness, validity, and timeliness. **Responsibility:** Identifies whether data is fit for its intended use.
- **Data Validation** *(verification practice)* — checking incoming and transformed data against structural, semantic, and business rules. **Responsibility:** Rejects or flags invalid information before it affects important processes.
- **Data Provenance and Lineage** *(governance practices)* — recording where data originated, how it was transformed, and where it is used. **Responsibility:** Supports trust, troubleshooting, audit, and impact analysis.
- **Data Ownership and Stewardship** *(governance responsibilities)* — assignment of responsibility for data definitions, quality, access, and lifecycle decisions. **Responsibility:** Prevents critical data assets from becoming unmanaged.
- **Master and Reference Data Management** *(data-management discipline)* — controlled management of shared identifiers, classifications, and authoritative records. **Responsibility:** Reduces conflicting definitions across systems.

### 4.3 Persistence and Consistency

- **Persistence** *(system capability)* — storage of data beyond the lifetime of a process or session. **Responsibility:** Preserves information for later retrieval and processing.
- **Transaction Management** *(data correctness discipline)* — coordination of related data operations so that they satisfy defined success, failure, and consistency rules. **Responsibility:** Prevents partially applied business changes.
- **ACID Properties** *(transaction guarantees)* — atomicity, consistency, isolation, and durability as properties of database transactions. **Responsibility:** Define important guarantees for transactional operations. **Application note:** Actual guarantees depend on the database, isolation level, and transaction scope.
- **Isolation Levels** *(transaction property)* — defined degrees of interaction between concurrent transactions. **Responsibility:** Clarifies which anomalies may or may not occur under concurrent access.
- **Consistency Model** *(distributed-data concept)* — rules describing when updates become visible to readers and what ordering or freshness guarantees are provided. **Responsibility:** Makes data behaviour across replicas and services explicit.
- **Eventual Consistency** *(consistency model)* — a model in which replicas may temporarily differ but converge when updates stop and propagation succeeds. **Responsibility:** Allows some distributed systems to trade immediate consistency for availability or decoupling. **Application note:** It requires clear handling of stale reads, conflicts, and user-visible delay.
- **Data Contracts** *(integration contract)* — explicit expectations for data schemas, semantics, quality, ownership, and change compatibility between producers and consumers. **Responsibility:** Reduces breakage in data exchange.

### 4.4 Data Evolution and Lifecycle

- **Schema Evolution** *(maintenance discipline)* — controlled evolution of data structures while managing compatibility with existing code, records, and consumers. **Responsibility:** Enables system change without unmanaged data breakage.
- **Database Migration** *(change process)* — a versioned, repeatable change to database structures or data. **Responsibility:** Makes data changes traceable and reproducible across environments.
- **Migration Safety** *(engineering practice)* — planning changes to account for deployment order, old and new application versions, data volume, rollback limits, and recovery. **Responsibility:** Reduces the risk of data loss or prolonged downtime.
- **Data Retention** *(governance policy)* — definition of how long data is retained and under what conditions it is archived or deleted. **Responsibility:** Balances business, operational, privacy, and legal needs.
- **Data Archiving** *(lifecycle practice)* — transfer of inactive data to controlled long-term storage. **Responsibility:** Preserves information that must remain available while managing operational storage.
- **Data Disposal and Deletion** *(lifecycle practice)* — controlled removal of data when it is no longer needed or must be deleted. **Responsibility:** Prevents indefinite accumulation and supports privacy and compliance obligations.
- **Backup and Restore** *(recovery practice)* — creation and verification of recoverable copies of data and required configuration. **Responsibility:** Restores information after loss, corruption, or operational failure.
- **Data Recovery Testing** *(assurance practice)* — periodic restoration exercises that verify backup usability, completeness, and recovery time. **Responsibility:** Confirms that backups are operationally meaningful, not merely present.

---

## 5. Testing & Verification

**Purpose:** Provide evidence that software satisfies requirements, behaves correctly at boundaries, meets quality expectations, and remains stable as it changes.

Testing reduces uncertainty but cannot prove the absence of all defects. A good quality strategy combines preventive design, static checks, automated tests, exploratory evaluation, operational feedback, and risk-based review. Test depth should be proportional to business impact and technical risk.

### 5.1 Quality Assurance and Test Strategy

- **Quality Assurance (QA)** *(process discipline)* — planned activities that establish and improve the processes used to produce quality software. **Responsibility:** Prevents recurring defects by improving the way work is performed.
- **Quality Control (QC)** *(verification discipline)* — activities that inspect or test specific deliverables to determine whether they meet defined criteria. **Responsibility:** Detects defects in products and outputs.
- **Test Strategy** *(planning artefact)* — the overall approach to test scope, levels, types, environments, data, automation, responsibilities, and exit criteria. **Responsibility:** Makes verification deliberate and aligned with risk.
- **Risk-Based Testing** *(prioritization method)* — allocation of testing effort according to the likelihood and impact of failure. **Responsibility:** Focuses limited test effort on the most consequential risks.
- **Test Pyramid** *(testing portfolio guideline)* — a guideline favouring a broad base of fast, focused tests with a smaller number of slower, broader end-to-end tests. **Responsibility:** Balances feedback speed and integration confidence. **Application note:** It is a heuristic, not a mandatory ratio.
- **Testability** *(quality attribute)* — the degree to which a system can be tested effectively and efficiently. **Responsibility:** Influences architecture, interfaces, observability, controllability, and test setup.
- **Test Oracle** *(testing concept)* — a source of expected results against which observed behaviour can be compared. **Responsibility:** Makes pass/fail decisions meaningful.
- **Test Coverage** *(measurement)* — a measure of which requirements, code paths, conditions, or behaviours are exercised by tests. **Responsibility:** Identifies areas that may be unverified. **Application note:** High coverage does not prove that assertions are meaningful or that the system is correct.

### 5.2 Test-Driven and Behaviour-Oriented Methods

- **Test-Driven Development (TDD)** *(development method)* — an iterative method in which a failing test is written first, the minimum implementation is added to pass it, and the code is then refactored. **Responsibility:** Uses executable expectations to guide design and implementation.
- **Behavior-Driven Development (BDD)** *(collaboration and specification approach)* — expression of expected behaviour through examples and scenarios understandable to both business and technical participants. **Responsibility:** Creates a shared understanding of observable behaviour.
- **Acceptance Test-Driven Development (ATDD)** *(collaborative method)* — agreement on acceptance tests before implementation begins. **Responsibility:** Aligns developers, testers, and stakeholders on what constitutes acceptable delivery.
- **Specification by Example** *(specification technique)* — use of representative examples, edge cases, and outcomes to define rules. **Responsibility:** Makes requirements concrete and verifiable.
- **Continuous Testing** *(delivery practice)* — execution of relevant automated checks throughout development and integration. **Responsibility:** Provides rapid feedback while changes are still small.

### 5.3 Testing Levels

- **Static Testing** *(verification level)* — review and analysis of requirements, models, code, configuration, and other artefacts without executing the system. **Responsibility:** Finds defects early in the lifecycle.
- **Unit Testing** *(test level)* — tests of small units of behaviour in relative isolation. **Responsibility:** Detects local logic defects quickly.
- **Component Testing** *(test level)* — tests of a larger component and its immediate responsibilities, often with controlled dependencies. **Responsibility:** Verifies a cohesive component boundary.
- **Integration Testing** *(test level)* — tests of interactions between components, services, data stores, or external systems. **Responsibility:** Finds boundary, protocol, and integration defects.
- **Contract Testing** *(test level)* — verification that a provider and consumer agree on an interface contract. **Responsibility:** Detects incompatible changes between independently developed components.
- **System Testing** *(test level)* — verification of the complete integrated system against system requirements. **Responsibility:** Evaluates end-to-end system behaviour at the system boundary.
- **End-to-End Testing (E2E)** *(test level)* — verification of complete user or business workflows through the system. **Responsibility:** Confirms that critical journeys work across multiple integrated parts.
- **Acceptance Testing** *(test level)* — verification that a delivered capability meets agreed acceptance criteria and intended use. **Responsibility:** Supports acceptance and release decisions.
- **Regression Testing** *(test purpose)* — re-execution of tests after changes to detect unintended changes in previously working behaviour. **Responsibility:** Protects established functionality.

### 5.4 Testing Types and Advanced Techniques

- **Functional Testing** *(test type)* — checks that features and operations behave according to functional requirements. **Responsibility:** Verifies required system behaviour.
- **Non-Functional Testing** *(test type)* — checks quality attributes such as performance, security, accessibility, reliability, compatibility, and usability. **Responsibility:** Verifies how well the system performs under relevant conditions.
- **Exploratory Testing** *(test approach)* — simultaneous learning, test design, and investigation based on observations. **Responsibility:** Finds unexpected defects and gaps in predefined scenarios.
- **Property-Based Testing** *(test technique)* — tests general properties across generated ranges of inputs rather than relying only on hand-picked examples. **Responsibility:** Exposes edge cases and unexpected input combinations.
- **Fuzz Testing** *(test technique)* — supplies malformed, unexpected, or semi-random inputs to discover crashes, security defects, and robustness problems. **Responsibility:** Tests how software handles hostile or unusual data.
- **Mutation Testing** *(test-suite assessment technique)* — introduces small artificial changes to code to evaluate whether the test suite detects them. **Responsibility:** Assesses test effectiveness beyond simple line coverage.
- **Model-Based Testing** *(test technique)* — derives test cases from a model of valid states, transitions, or interactions. **Responsibility:** Systematically covers complex behavioural spaces.
- **Performance Testing** *(test type)* — measures latency, throughput, resource use, and behaviour under defined workloads. **Responsibility:** Verifies performance expectations.
- **Security Testing** *(test type)* — evaluates security controls and searches for weaknesses through manual and automated techniques. **Responsibility:** Provides evidence about security posture.
- **Accessibility Testing** *(test type)* — checks whether interfaces satisfy accessibility requirements using automated tools and human evaluation. **Responsibility:** Detects barriers for people using different interaction methods or assistive technologies.
- **Compatibility Testing** *(test type)* — checks operation across supported environments, platforms, browsers, devices, versions, and integrations. **Responsibility:** Reduces environment-specific failures.
- **Migration and Upgrade Testing** *(test type)* — verifies data and behaviour during installation, upgrade, rollback, and version transition. **Responsibility:** Protects existing users and stored information during change.

### 5.5 Test Reliability and Evidence

- **Test Isolation** *(test design principle)* — tests should control or explicitly manage dependencies and shared state that could affect outcomes. **Responsibility:** Reduces order-dependent and environment-dependent failures.
- **Deterministic Testing** *(test quality)* — the same test under the same controlled conditions should produce a consistent result. **Responsibility:** Makes failures reproducible and feedback trustworthy.
- **Flaky Tests** *(quality problem)* — tests that pass and fail inconsistently without a relevant code change. **Responsibility:** Their identification and removal protect confidence in automation.
- **Test Data Management** *(test practice)* — controlled creation, masking, reset, and disposal of data used in verification. **Responsibility:** Keeps tests repeatable and protects sensitive information.
- **Test Environment Management** *(test practice)* — controlled provisioning and configuration of systems used for testing. **Responsibility:** Reduces environment drift and unexplained failures.
- **Defect Management** *(quality process)* — recording, triage, prioritization, assignment, resolution, and verification of defects. **Responsibility:** Makes quality issues traceable and manageable.
- **Quality Gates** *(release control)* — explicit conditions that must be satisfied before a change proceeds to a later stage or release. **Responsibility:** Prevents known critical quality failures from being passed downstream.

---

## 6. Security & Privacy

**Purpose:** Protect systems, people, data, and infrastructure from unauthorized access, misuse, disclosure, alteration, and disruption.

Security and privacy are lifecycle responsibilities. They must influence requirements, architecture, implementation, testing, deployment, and operations. Security controls should be selected according to threat exposure, business impact, data sensitivity, and applicable obligations; no single control or framework makes a system secure by itself.

### 6.1 Security Foundations

- **Security by Design** *(principle)* — integration of security objectives and controls into requirements, architecture, implementation, verification, and operation from the beginning. **Responsibility:** Prevents security from becoming a late-stage addition.
- **Secure by Default** *(principle)* — choice of safe initial settings and restrictive defaults. **Responsibility:** Reduces exposure caused by insecure configuration or user oversight.
- **Least Privilege / Principle of Least Privilege (PoLP)** *(principle)* — granting each user, process, service, and component only the access needed for its defined task. **Responsibility:** Limits the impact of compromise or misuse.
- **Defense in Depth** *(principle)* — combining complementary preventive, detective, and responsive controls. **Responsibility:** Avoids reliance on a single point of protection.
- **Zero Trust** *(security model)* — an approach that does not grant implicit trust solely because a user or component is inside a network or previously authenticated. **Responsibility:** Requires explicit, context-aware verification and authorization.
- **Fail Secure** *(security principle)* — when a security-relevant operation fails, the system should avoid granting access or exposing protected resources by default. **Responsibility:** Prevents failure paths from becoming security bypasses.
- **Attack Surface Management** *(security practice)* — identification and reduction of exposed interfaces, permissions, services, dependencies, and entry points. **Responsibility:** Limits opportunities for exploitation.
- **Threat Modeling** *(analysis method)* — structured identification of assets, trust boundaries, threat actors, attack paths, and possible mitigations. **Responsibility:** Makes security risks visible before implementation and guides control selection.
- **Security Risk Assessment** *(risk method)* — evaluation of threat likelihood, impact, exposure, and control effectiveness. **Responsibility:** Prioritizes security work according to risk.

### 6.2 Identity and Access Control

- **Authentication** *(security process)* — verification of the identity of a user, device, or service. **Responsibility:** Establishes who or what is requesting access.
- **Authorization** *(security process)* — determination of which resources and operations an authenticated identity may access. **Responsibility:** Enforces permissions and business access rules.
- **Identity and Access Management (IAM)** *(security discipline)* — governance of identities, credentials, roles, permissions, and access lifecycle. **Responsibility:** Ensures that access is granted, reviewed, changed, and revoked appropriately.
- **Multi-Factor Authentication (MFA)** *(authentication control)* — use of more than one independent factor to verify an identity. **Responsibility:** Reduces dependence on a single compromised credential.
- **Session Management** *(security practice)* — controlled creation, renewal, expiry, invalidation, and protection of authenticated sessions. **Responsibility:** Prevents unauthorized reuse or extension of access.
- **Privileged Access Management (PAM)** *(security discipline)* — controlled management of high-impact accounts and credentials. **Responsibility:** Reduces risk from powerful or administrative access.

### 6.3 Secure Input, Output, and Data Handling

- **Input Validation** *(secure coding practice)* — checking input type, structure, range, length, format, and business constraints at trust boundaries. **Responsibility:** Prevents invalid or malicious data from being accepted as trusted input.
- **Output Encoding** *(secure coding practice)* — encoding data for its specific output context before it is interpreted by a browser, shell, query language, or other consumer. **Responsibility:** Prevents data from being interpreted as executable instructions.
- **Parameterized Queries** *(secure data-access practice)* — separating data values from query instructions rather than building executable queries through unsafe string concatenation. **Responsibility:** Reduces injection risk in data access.
- **Safe File Handling** *(secure coding practice)* — validating file type, size, content, storage location, and access permissions when accepting or serving files. **Responsibility:** Reduces risks from hostile files and unsafe storage paths.
- **Password Storage** *(security practice)* — storing passwords using appropriately configured salted, adaptive password-hashing functions rather than reversible encryption or plain text. **Responsibility:** Reduces harm caused by credential database exposure.
- **Encryption in Transit** *(security control)* — protection of data while moving between components, typically using authenticated, modern transport encryption. **Responsibility:** Reduces interception and tampering risk.
- **Encryption at Rest** *(security control)* — protection of stored data through encryption and controlled key access. **Responsibility:** Reduces disclosure risk from exposed storage media or backups.
- **Cryptographic Key Management** *(security discipline)* — secure generation, storage, access, rotation, backup, and revocation of cryptographic keys. **Responsibility:** Ensures encryption remains meaningful over the key lifecycle.
- **Secrets Management** *(security practice)* — controlled storage, delivery, rotation, and revocation of passwords, API keys, tokens, certificates, and other secrets. **Responsibility:** Prevents credentials from being embedded in source code, images, or logs.
- **Secure Error Handling** *(security practice)* — returning safe external errors while preserving restricted diagnostic detail for authorized operators. **Responsibility:** Prevents information leakage and supports troubleshooting.
- **Security Logging and Audit Trails** *(security practice)* — recording security-relevant events with appropriate integrity, access control, and retention. **Responsibility:** Supports detection, accountability, and investigation without unnecessarily collecting sensitive data.

### 6.4 Privacy and Data Protection

- **Privacy by Design** *(principle)* — integration of privacy requirements and safeguards throughout system design and operation. **Responsibility:** Protects personal information by architecture and process, not only by user notices.
- **Data Minimization** *(principle)* — collecting, using, and retaining only personal or sensitive data necessary for a defined purpose. **Responsibility:** Limits exposure and unnecessary processing.
- **Purpose Limitation** *(privacy principle)* — using data only for purposes that are defined, legitimate, and communicated as required. **Responsibility:** Prevents uncontrolled secondary use.
- **Data Classification** *(information governance practice)* — categorization of information by sensitivity, criticality, or handling requirements. **Responsibility:** Applies appropriate access, storage, retention, and protection controls.
- **Consent and Lawful Processing** *(privacy governance concepts)* — ensuring that personal-data processing has an appropriate legal basis and that consent is used only where applicable and valid. **Responsibility:** Aligns data handling with relevant privacy obligations.
- **Data Subject Rights Management** *(privacy process)* — mechanisms for handling applicable requests such as access, correction, portability, restriction, or deletion. **Responsibility:** Enables organizations to meet privacy obligations.
- **Privacy Impact Assessment** *(risk assessment method)* — structured analysis of how a system may affect individuals' privacy and what mitigations are required. **Responsibility:** Identifies privacy risk before processing becomes difficult to change.

### 6.5 Secure Development Lifecycle and Assurance

- **Secure Software Development Lifecycle (Secure SDLC)** *(lifecycle approach)* — integration of security activities into planning, requirements, architecture, implementation, testing, release, and maintenance. **Responsibility:** Makes security continuous rather than a final gate.
- **Secure Coding Standards** *(engineering guidance)* — agreed rules for preventing common implementation weaknesses. **Responsibility:** Gives developers consistent guidance for security-sensitive code.
- **Static Application Security Testing (SAST)** *(testing technique)* — analysis of source code or compiled artefacts for potential security weaknesses without executing the application. **Responsibility:** Detects issues early in development.
- **Dynamic Application Security Testing (DAST)** *(testing technique)* — assessment of a running application from the outside. **Responsibility:** Finds vulnerabilities observable through deployed behaviour.
- **Interactive Application Security Testing (IAST)** *(testing technique)* — security analysis performed while an application executes under instrumented testing. **Responsibility:** Connects runtime observations with relevant code locations.
- **Software Composition Analysis (SCA)** *(supply-chain practice)* — identification and assessment of third-party dependencies for known vulnerabilities, licensing conditions, and maintenance status. **Responsibility:** Makes external component risk visible.
- **Software Bill of Materials (SBOM)** *(supply-chain artefact)* — a machine-readable inventory of software components and their relationships. **Responsibility:** Supports dependency transparency, vulnerability response, and licensing review.
- **Build Provenance** *(supply-chain evidence)* — verifiable information about how, where, and from which inputs a software artefact was produced. **Responsibility:** Supports confidence that delivered artefacts came from an expected build process.
- **OWASP Top 10** *(awareness resource)* — a periodically updated awareness document describing prominent web application security risk categories. **Responsibility:** Helps teams recognize common risk areas. **Application note:** It is not a complete security standard or substitute for application-specific verification.
- **OWASP Application Security Verification Standard (ASVS)** *(verification standard)* — a catalogue of verifiable security requirements for web applications and services. **Responsibility:** Provides a structured basis for security requirements and testing.
- **NIST Secure Software Development Framework (SSDF)** *(secure-development framework)* — high-level practices that can be integrated into different software development lifecycles. **Responsibility:** Helps software producers reduce vulnerabilities and improve secure development practices.
- **Vulnerability Management** *(security process)* — identification, prioritization, remediation, and tracking of vulnerabilities across code, dependencies, infrastructure, and deployed systems. **Responsibility:** Reduces exposure over time.
- **Security Incident Response** *(operational security process)* — preparation, detection, containment, eradication, recovery, and learning related to security incidents. **Responsibility:** Limits damage and supports coordinated response.
- **Responsible Vulnerability Disclosure** *(coordination practice)* — a controlled process for reporting, validating, coordinating, and communicating vulnerabilities. **Responsibility:** Helps affected parties remediate issues while reducing avoidable harm.

---

## 7. Performance, Scalability & Resilience

**Purpose:** Ensure that software meets responsiveness and capacity requirements, uses resources effectively, and remains useful or recovers safely when components fail or conditions deteriorate.

Performance concerns the efficiency of a system under defined conditions. Scalability concerns how capacity changes as workload or resources change. Resilience concerns the ability to withstand, adapt to, and recover from disruption.

### 7.1 Performance Engineering

- **Performance Engineering** *(engineering discipline)* — systematic specification, measurement, analysis, and improvement of software performance. **Responsibility:** Treats performance as an engineering requirement throughout the lifecycle.
- **Latency** *(performance metric)* — time required to complete an operation or respond to a request. **Responsibility:** Measures delay experienced by users or dependent systems.
- **Throughput** *(performance metric)* — amount of work completed in a defined period. **Responsibility:** Measures processing capacity under a specified workload.
- **Concurrency** *(workload property)* — number of operations or users active at the same time. **Responsibility:** Defines an important dimension of operating load.
- **Resource Utilization** *(performance metric)* — consumption of CPU, memory, storage, network, database connections, and other resources. **Responsibility:** Reveals efficiency constraints and saturation risk.
- **Percentile Measurement** *(measurement technique)* — use of distributions such as median, 95th, or 99th percentile to describe response times and other variable measurements. **Responsibility:** Exposes tail behaviour that averages can hide.
- **Performance Budget** *(engineering constraint)* — an agreed limit for latency, resource use, payload size, startup time, or another performance measure. **Responsibility:** Makes performance expectations actionable.
- **Benchmarking** *(measurement technique)* — repeatable measurement under defined conditions to compare performance. **Responsibility:** Provides evidence for evaluating changes and alternatives.
- **Profiling** *(diagnostic technique)* — measurement of runtime behaviour to identify where time or resources are spent. **Responsibility:** Locates actual bottlenecks before optimization.
- **Evidence-Based Optimization** *(engineering principle)* — optimization guided by measurements and a stated performance objective. **Responsibility:** Prevents speculative changes that add complexity without meaningful benefit.

### 7.2 Load, Capacity, and Scalability

- **Load Testing** *(test type)* — evaluation under expected or forecast workload. **Responsibility:** Verifies normal operating capacity and response times.
- **Stress Testing** *(test type)* — evaluation beyond expected operating limits. **Responsibility:** Identifies breaking points and failure behaviour.
- **Spike Testing** *(test type)* — evaluation under sudden workload increases or decreases. **Responsibility:** Checks response to abrupt traffic changes.
- **Soak Testing** *(test type)* — evaluation under sustained load over time. **Responsibility:** Reveals leaks, gradual degradation, and long-running instability.
- **Capacity Planning** *(planning practice)* — estimation of resources required to meet current and future workload. **Responsibility:** Reduces resource shortages and unnecessary overprovisioning.
- **Scalability** *(quality attribute)* — ability to handle increased workload by changing available resources or system capacity while maintaining acceptable behaviour. **Responsibility:** Supports growth in users, transactions, or data volume.
- **Vertical Scaling** *(capacity approach)* — increasing resources available to an individual execution unit or machine. **Responsibility:** Increases capacity within a single resource boundary.
- **Horizontal Scaling** *(capacity approach)* — increasing capacity by adding execution units or machines. **Responsibility:** Distributes workload and may improve availability, at the cost of coordination and distributed-system complexity.
- **Elasticity** *(operational capability)* — ability to adjust capacity as workload changes. **Responsibility:** Aligns resource consumption with demand where the environment supports it.
- **Resource Efficiency** *(quality concern)* — achieving required outcomes with appropriate CPU, memory, storage, network, and energy consumption. **Responsibility:** Controls operating cost and environmental impact.

### 7.3 Resilience and Fault Handling

- **Reliability** *(quality attribute)* — ability of a system to perform required functions under stated conditions for a stated period. **Responsibility:** Describes consistency of service over time.
- **Resilience** *(quality attribute)* — ability to withstand disruption, adapt, and restore acceptable service. **Responsibility:** Limits the effect and duration of failures.
- **Fault Tolerance** *(system capability)* — ability to continue providing specified service when some components or operations fail. **Responsibility:** Prevents a local fault from necessarily becoming a total outage.
- **Graceful Degradation** *(resilience principle)* — preservation of essential capabilities when optional components or supporting services are unavailable. **Responsibility:** Maintains useful service during partial failure.
- **Fault Isolation** *(reliability practice)* — containment of a failure so it does not unnecessarily propagate across the system. **Responsibility:** Limits the scope of an incident.
- **Redundancy** *(availability technique)* — provision of additional capacity or components so service can continue after a failure. **Responsibility:** Reduces dependence on a single component. **Application note:** Redundancy must be tested and operated; unused or unsynchronized redundancy may not provide real protection.
- **Failover** *(recovery capability)* — transition to an alternate component, instance, or site when the current one becomes unavailable. **Responsibility:** Restores service after defined failures.
- **Timeout Management** *(distributed-systems practice)* — explicit limits on how long an operation waits for a response. **Responsibility:** Prevents indefinite waits and resource retention.
- **Bounded Retry** *(reliability practice)* — controlled re-attempts with limits and suitable delay after transient failures. **Responsibility:** Handles temporary faults without creating unbounded work or amplifying overload.
- **Backpressure** *(flow-control technique)* — communication of capacity limits to upstream producers so incoming work does not exceed the system's processing capacity. **Responsibility:** Protects components from overload.
- **Idempotent Operations** *(operation property)* — operations designed so that safe repetition does not create duplicate unintended effects. **Responsibility:** Supports retry and recovery in unreliable communication environments.
- **Chaos and Resilience Experiments** *(validation practice)* — controlled tests that introduce defined failures to observe system behaviour and recovery. **Responsibility:** Verifies resilience assumptions under safe, bounded conditions.

### 7.4 Recovery and Continuity

- **Disaster Recovery (DR)** *(continuity discipline)* — preparation and procedures for restoring systems after major disruption. **Responsibility:** Limits outage duration and business impact.
- **Recovery Time Objective (RTO)** *(recovery target)* — maximum acceptable time to restore a service after a disruption. **Responsibility:** Defines the time target for recovery.
- **Recovery Point Objective (RPO)** *(recovery target)* — maximum acceptable amount of data loss measured in time. **Responsibility:** Defines the data restoration point the business can tolerate.
- **Business Continuity** *(organizational discipline)* — planning to maintain or restore essential business functions during disruption. **Responsibility:** Connects technical recovery with business priorities.
- **Recovery Exercise** *(assurance practice)* — rehearsal of recovery procedures using realistic scenarios. **Responsibility:** Verifies that people, systems, and procedures can meet recovery objectives.

---
## 8. Development Process & Software Delivery

**Purpose:** Organize engineering work so teams can collaborate, manage change, integrate software safely, produce trustworthy artefacts, and release value predictably.

No single lifecycle method is suitable for every project. Process should be selected according to uncertainty, risk, regulation, team structure, delivery cadence, and the cost of change. Process ceremonies or tools do not guarantee engineering quality; they must support clear responsibilities, fast feedback, and reliable delivery.

### 8.1 Software Lifecycle and Work Management

- **Software Development Life Cycle (SDLC)** *(lifecycle model)* — the activities through which software is conceived, specified, designed, implemented, verified, deployed, maintained, and retired. **Responsibility:** Provides an overall view of software work from initiation through end of life.
- **Plan-Driven Development** *(process approach)* — work organized around defined stages, plans, approvals, and baselines. **Responsibility:** Supports predictability and traceability where scope, risk, or regulation requires them.
- **Iterative Development** *(process approach)* — development through repeated cycles that refine the solution using feedback. **Responsibility:** Reduces uncertainty progressively.
- **Incremental Development** *(process approach)* — delivery of capabilities in small, usable portions. **Responsibility:** Produces value before the entire system is complete.
- **Agile Development** *(umbrella approach)* — iterative and adaptive development emphasizing collaboration, feedback, working software, and response to change. **Responsibility:** Supports learning and adaptation under evolving requirements. **Application note:** Agile is not a single method and does not remove the need for architecture, documentation, planning, or control.
- **Lean Software Development** *(management approach)* — application of Lean principles to reduce waste, improve flow, and optimize value delivery. **Responsibility:** Encourages efficient work systems and continuous improvement.
- **Scrum** *(framework)* — an iterative framework that organizes work around defined accountabilities, events, and artefacts. **Responsibility:** Provides a structure for planning and inspecting work in short cycles.
- **Kanban** *(flow-management method)* — a method for visualizing work, limiting work in progress, and improving flow. **Responsibility:** Makes bottlenecks and delivery capacity visible.
- **Hybrid Lifecycle** *(process approach)* — deliberate combination of plan-driven controls and iterative delivery practices. **Responsibility:** Adapts process to mixed constraints without pretending that one method fits all work.
- **Work Prioritization** *(management practice)* — ordering work by value, risk, urgency, dependency, and cost. **Responsibility:** Focuses effort on the most important outcomes.
- **Estimation and Forecasting** *(planning practices)* — prediction of effort, duration, cost, or delivery range using available evidence. **Responsibility:** Supports planning while acknowledging uncertainty; estimates should not be treated as guarantees.
- **Risk Management** *(management discipline)* — identification, analysis, treatment, monitoring, and communication of risks. **Responsibility:** Makes uncertainty and potential impact manageable throughout delivery.
- **Definition of Ready and Definition of Done** *(team agreements)* — shared criteria for when work is sufficiently understood to begin and sufficiently complete to be accepted. **Responsibility:** Reduces hidden expectations and inconsistent completion decisions.

### 8.2 Collaboration and Change Control

- **Version Control** *(engineering practice)* — recording and managing changes to source code and related artefacts over time. **Responsibility:** Supports collaboration, traceability, comparison, and recovery.
- **Branch and Integration Strategy** *(workflow practice)* — agreed rules for how changes are isolated, reviewed, and integrated. **Responsibility:** Controls integration risk and supports a predictable shared codebase.
- **Trunk-Based Development** *(collaboration practice)* — frequent integration of small changes into a shared mainline, using short-lived branches where needed. **Responsibility:** Reduces long-running divergence and integration surprises. **Application note:** It requires reliable automated checks and appropriate release controls.
- **Code Review** *(quality practice)* — review of proposed code changes by another contributor or qualified reviewer. **Responsibility:** Detects defects, spreads knowledge, and checks consistency with requirements and architecture.
- **Peer Review** *(quality practice)* — structured review of requirements, designs, documentation, tests, and other engineering artefacts. **Responsibility:** Introduces independent scrutiny before decisions become expensive to reverse.
- **Change Management** *(governance practice)* — controlled assessment, approval, implementation, communication, and verification of significant changes. **Responsibility:** Manages technical and organizational impact.
- **Configuration Management** *(engineering discipline)* — identification, control, status tracking, and audit of configuration items and their versions. **Responsibility:** Preserves consistency between source, configuration, environments, and releases.
- **Engineering Collaboration** *(team practice)* — shared ownership of goals, transparent work, explicit interfaces, timely feedback, and constructive technical discussion. **Responsibility:** Reduces coordination failures and dependence on undocumented individual knowledge.

### 8.3 Continuous Integration and Automation

- **Automation** *(engineering principle)* — use of repeatable automated activities for build, test, validation, deployment, and routine maintenance. **Responsibility:** Reduces manual error and makes work more consistent.
- **Continuous Integration (CI)** *(development practice)* — frequent integration of changes into a shared codebase, with automated build and verification. **Responsibility:** Detects integration failures while changes are small.
- **Continuous Delivery (CD)** *(delivery practice)* — maintaining software in a state where it can be released reliably through an automated, repeatable process, with release authorization where required. **Responsibility:** Reduces the risk and cost of preparing a release.
- **Continuous Deployment** *(delivery practice)* — automatic release of every qualifying change that passes established delivery controls. **Responsibility:** Shortens the path from verified change to production. **Distinction:** Continuous delivery ensures release readiness; continuous deployment automatically performs the production release.
- **Build Engineering** *(engineering discipline)* — management of compilation, packaging, dependency resolution, build inputs, and artefact generation. **Responsibility:** Produces predictable outputs from controlled inputs.
- **Reproducible Builds** *(build property)* — ability to produce equivalent build artefacts from the same controlled source and build inputs. **Responsibility:** Supports integrity, debugging, and supply-chain assurance.
- **Build Provenance** *(supply-chain evidence)* — recorded information about source revisions, dependencies, build process, and environment used to create an artefact. **Responsibility:** Makes the origin of released software verifiable.
- **Artifact Management** *(delivery practice)* — versioned storage, retention, distribution, and traceability of build outputs. **Responsibility:** Ensures that deployed software can be identified and retrieved.
- **Infrastructure as Code (IaC)** *(infrastructure practice)* — definition and management of infrastructure through version-controlled, reviewable code or declarative configuration. **Responsibility:** Makes environments repeatable and auditable.
- **Environment Parity** *(delivery principle)* — reduction of unintended differences between development, test, staging, and production environments. **Responsibility:** Reduces environment-specific defects.
- **Configuration Separation** *(design and delivery practice)* — keeping environment-specific settings outside application logic and managing them securely. **Responsibility:** Allows the same application artefact to operate in different environments without source changes.
- **Dependency Locking and Version Control** *(build practice)* — controlled specification of dependency versions and resolution inputs. **Responsibility:** Reduces unexpected build variation and dependency drift.

### 8.4 Release and Deployment Management

- **Release Management** *(delivery discipline)* — planning, coordination, approval, publication, and tracking of software releases. **Responsibility:** Ensures that changes are introduced with known scope and ownership.
- **Deployment Management** *(operations interface)* — controlled installation or activation of a software version in a target environment. **Responsibility:** Ensures that deployment is repeatable, observable, and recoverable.
- **Progressive Delivery** *(release approach)* — gradual exposure of a change to a limited or increasing portion of users or traffic. **Responsibility:** Limits impact while validating production behaviour.
- **Feature Flags** *(release technique)* — configuration-controlled activation or deactivation of capabilities independently of deployment. **Responsibility:** Separates deployment timing from user exposure. **Application note:** Flags require ownership, access control, testing, and removal of obsolete conditions.
- **Rollback Strategy** *(recovery plan)* — a defined way to return to a known-good release or configuration when a change causes unacceptable impact. **Responsibility:** Reduces recovery time after release failure. **Application note:** Database and data migrations may not be safely reversible; forward recovery may be required.
- **Semantic Versioning (SemVer)** *(versioning specification)* — a versioning scheme using major, minor, and patch components to communicate defined compatibility changes. **Responsibility:** Helps consumers understand the compatibility intent of a release.
- **Release Notes and Changelogs** *(communication artefacts)* — descriptions of changes, fixes, migrations, and known limitations in a release. **Responsibility:** Informs users, operators, and integrators about impact.
- **Release Readiness Review** *(quality control)* — assessment of required tests, unresolved defects, security status, operational readiness, documentation, and recovery options before release. **Responsibility:** Makes release decisions evidence-based.

### 8.5 Delivery Measurement

- **Delivery Flow Metrics** *(measurement practice)* — measurement of work-item flow, change lead time, deployment frequency, rework, and waiting time. **Responsibility:** Reveals bottlenecks and delivery-system behaviour.
- **Change Failure Rate** *(delivery metric)* — proportion of changes that cause a production failure or require remediation, according to a defined measurement method. **Responsibility:** Indicates delivery stability.
- **Failed Deployment Recovery Time** *(delivery metric)* — time needed to recover service after a failed change, using a consistently defined event and endpoint. **Responsibility:** Indicates the recovery capability of the delivery system.
- **DORA Research and Metrics** *(reference model)* — research and measurement guidance for understanding software delivery performance and its relationship with organizational outcomes. **Responsibility:** Provides a basis for evaluating delivery capabilities. **Application note:** Metrics must be interpreted in context and used to improve systems of work, not to rank individuals or encourage metric manipulation.

---

## 9. Operations, Reliability & Maintenance

**Purpose:** Keep deployed software observable, supportable, secure, available, and recoverable while managing its ongoing cost and lifecycle.

A software system is not complete when it is first deployed. Production introduces real workloads, external dependencies, changing data, security threats, and failure conditions that cannot all be simulated in development. Operations must feed evidence back into product and engineering decisions.

### 9.1 Operating Models and Reliability Engineering

- **DevOps** *(engineering culture and operating approach)* — shared responsibility and collaboration between development and operations, supported by automation and feedback. **Responsibility:** Reduces barriers between creating software and running it reliably.
- **Site Reliability Engineering (SRE)** *(engineering discipline)* — application of software and systems engineering methods to service operation and reliability. **Responsibility:** Makes reliability measurable and improves it through engineering.
- **Service Level Indicator (SLI)** *(metric)* — a quantitative measure of a service characteristic, such as availability, latency, correctness, or freshness. **Responsibility:** Describes observed service performance.
- **Service Level Objective (SLO)** *(target)* — a target value or range for an SLI over a defined measurement window. **Responsibility:** Defines the reliability level the service aims to provide.
- **Service Level Agreement (SLA)** *(external commitment)* — an agreement defining service commitments, responsibilities, and potentially remedies when commitments are not met. **Responsibility:** Establishes expectations between provider and consumer.
- **Error Budget** *(SRE management concept)* — the allowed unreliability implied by an SLO over its measurement period. **Responsibility:** Balances release velocity and reliability investment using an explicit tolerance.
- **Operational Readiness** *(release condition)* — confirmation that support, monitoring, alerting, access, capacity, documentation, and recovery arrangements are ready for production. **Responsibility:** Prevents delivery from transferring an unsupported system into operations.
- **On-Call Responsibility** *(operational practice)* — defined responsibility for responding to service alerts and incidents. **Responsibility:** Ensures that urgent operational signals reach an accountable responder.

### 9.2 Observability and Monitoring

- **Observability** *(system and engineering quality)* — ability to infer internal system behaviour from emitted telemetry and externally observable outcomes. **Responsibility:** Makes diagnosis possible without relying only on reproducing a failure locally.
- **Logging** *(telemetry practice)* — recording of discrete events with useful context, severity, and correlation information. **Responsibility:** Supports debugging, audit, and incident investigation.
- **Metrics** *(telemetry practice)* — numerical measurements collected over time. **Responsibility:** Reveal trends, saturation, error rates, and service-level behaviour.
- **Distributed Tracing** *(telemetry practice)* — recording the path of a request across services or components. **Responsibility:** Helps locate latency and failures across system boundaries.
- **Monitoring** *(operations practice)* — continuous collection and evaluation of defined indicators and conditions. **Responsibility:** Detects known failure modes and deviations from expected operation.
- **Alerting** *(operations practice)* — notification of conditions that require human or automated action. **Responsibility:** Directs attention to actionable service risks rather than generating noise.
- **Telemetry Correlation** *(diagnostic practice)* — use of shared context such as trace identifiers, service identity, release version, and request metadata to connect signals. **Responsibility:** Reduces investigation time across distributed components.
- **OpenTelemetry** *(observability framework and specification ecosystem)* — an open set of APIs, SDKs, and conventions for collecting and exporting telemetry. **Responsibility:** Supports interoperable instrumentation and telemetry pipelines.
- **Observability Hygiene** *(operational practice)* — control of sensitive fields, cardinality, retention, sampling, cost, and access in telemetry systems. **Responsibility:** Keeps observability useful, safe, and economically sustainable.

### 9.3 Incident and Problem Management

- **Incident Management** *(operational process)* — detection, triage, communication, mitigation, resolution, and closure of unplanned service-impacting events. **Responsibility:** Restores service and coordinates response.
- **Incident Severity Classification** *(response practice)* — classification of incidents by impact, urgency, and scope. **Responsibility:** Guides escalation and resource allocation.
- **Incident Command and Communication** *(coordination practice)* — clear assignment of response roles and communication channels during major incidents. **Responsibility:** Reduces confusion and duplicated effort under pressure.
- **Root Cause Analysis (RCA)** *(analysis method)* — investigation of underlying causes and contributing conditions rather than stopping at the visible symptom. **Responsibility:** Identifies opportunities to prevent recurrence.
- **Blameless Post-Incident Review** *(learning practice)* — review focused on system conditions, decisions, and improvements rather than personal blame. **Responsibility:** Encourages honest learning and systemic correction.
- **Problem Management** *(operations discipline)* — investigation of recurring or systemic incidents and management of permanent corrective actions. **Responsibility:** Reduces repeated operational failures.
- **Runbooks** *(operational documentation)* — step-by-step instructions for known operational tasks and failure conditions. **Responsibility:** Makes routine operations and response more consistent.
- **Operational Playbooks** *(coordination documentation)* — guidance for multi-step operational activities involving people, systems, and decision points. **Responsibility:** Supports coordinated handling of complex scenarios.

### 9.4 Maintenance and Service Lifecycle

- **Corrective Maintenance** *(maintenance type)* — modification intended to repair discovered faults. **Responsibility:** Restores required behaviour.
- **Adaptive Maintenance** *(maintenance type)* — modification required by changes in operating environments, dependencies, platforms, or external conditions. **Responsibility:** Keeps software compatible with its environment.
- **Perfective Maintenance** *(maintenance type)* — modification intended to improve performance, usability, maintainability, or other qualities. **Responsibility:** Improves the product beyond defect correction.
- **Preventive Maintenance** *(maintenance type)* — work intended to reduce the likelihood of future defects or service deterioration. **Responsibility:** Controls future risk and maintenance cost.
- **Dependency and Runtime Maintenance** *(maintenance practice)* — review and updating of frameworks, libraries, language runtimes, operating environments, and infrastructure components. **Responsibility:** Maintains supportability, compatibility, and security.
- **Deprecation Management** *(lifecycle practice)* — planned communication and removal of obsolete features, interfaces, and dependencies. **Responsibility:** Allows consumers to migrate before support ends.
- **End-of-Life Management** *(lifecycle practice)* — controlled retirement of software, services, and dependencies that are no longer supported or required. **Responsibility:** Prevents abandoned systems from remaining unsupported and exposed.
- **Capacity and Cost Monitoring** *(operations practice)* — observation of resource use and operational spending over time. **Responsibility:** Keeps service levels and cost within agreed limits.

---

## 10. User Experience & Accessibility

**Purpose:** Ensure that software is useful, understandable, efficient, inclusive, and appropriate for the people and contexts in which it is used.

User experience is a system quality, not merely a visual styling concern. It includes whether people can discover capabilities, understand the interface, complete tasks, recover from mistakes, and use the product with different devices, abilities, languages, and assistive technologies.

### 10.1 User-Centred Product Design

- **User-Centered Design (UCD)** *(design approach)* — use of users, their tasks, and their contexts as central inputs throughout development. **Responsibility:** Keeps product decisions grounded in actual needs.
- **User Experience (UX)** *(quality domain)* — the overall experience created by a person's interactions with a product or service. **Responsibility:** Covers usability, usefulness, accessibility, clarity, and perceived quality.
- **Usability** *(quality attribute)* — the degree to which specified users can achieve specified goals effectively, efficiently, and satisfactorily in a defined context. **Responsibility:** Reduces friction and user error.
- **Interaction Design** *(design discipline)* — design of controls, feedback, workflows, states, and user-system interaction. **Responsibility:** Makes system behaviour understandable and controllable.
- **Information Architecture** *(design discipline)* — organization, labelling, and navigation of information and functions. **Responsibility:** Helps users find and understand what they need.
- **Content Design** *(design practice)* — creation and organization of interface language, instructions, messages, and information. **Responsibility:** Makes communication clear and actionable.
- **Design System** *(product design system)* — maintained collection of design principles, reusable interface guidance, components, and usage rules. **Responsibility:** Supports consistency and efficient design and implementation.
- **Consistency** *(usability principle)* — predictable terminology, interaction behaviour, layout conventions, and feedback across the product. **Responsibility:** Reduces the learning burden and unexpected behaviour.
- **User Research and Usability Evaluation** *(research and validation practices)* — investigation and testing of how people understand and use the product. **Responsibility:** Validates assumptions and reveals barriers.
- **User Feedback** *(product feedback practice)* — collection and analysis of user observations, support requests, and product feedback. **Responsibility:** Provides evidence for continuous product improvement.

### 10.2 Accessibility and Inclusive Design

- **Accessibility (A11y)** *(quality domain)* — design and implementation of software so people with disabilities can perceive, understand, navigate, and operate it. **Responsibility:** Removes barriers to participation and independent use.
- **Inclusive Design** *(design approach)* — consideration of a wide range of abilities, situations, devices, languages, and user contexts. **Responsibility:** Prevents a product from being designed only for an assumed average user.
- **Web Content Accessibility Guidelines (WCAG)** *(accessibility standard)* — technology-independent success criteria and guidance for making web content more accessible. **Responsibility:** Provides a testable basis for web accessibility work. **Reference note:** WCAG 2.2 is a W3C Recommendation and has also been published as ISO/IEC 40500:2025.
- **Semantic Structure** *(implementation practice)* — use of meaningful document and interface semantics so content and controls can be interpreted by browsers and assistive technologies. **Responsibility:** Makes interface meaning available beyond visual presentation.
- **Keyboard Accessibility** *(accessibility requirement)* — ensuring that functionality can be operated without a pointing device. **Responsibility:** Supports users who navigate by keyboard or alternative input.
- **Assistive Technology Compatibility** *(accessibility practice)* — support for screen readers, magnifiers, voice input, switch devices, and other assistive technologies. **Responsibility:** Enables different interaction methods.
- **Accessible Error and Status Feedback** *(interface practice)* — presentation of errors, instructions, state changes, and success messages in ways that can be perceived and understood. **Responsibility:** Prevents critical information from being available only visually or temporarily.
- **Accessibility Testing** *(verification practice)* — combination of automated checks, manual inspection, keyboard testing, assistive-technology evaluation, and user testing. **Responsibility:** Verifies accessibility beyond visual appearance.

### 10.3 Responsive and Cross-Platform Experience

- **Responsive Design** *(design approach)* — adaptation of layout and interaction to screen size, orientation, input method, and device capabilities. **Responsibility:** Preserves usability across different form factors.
- **Progressive Enhancement** *(web-design approach)* — delivery of essential content and functionality in a robust baseline, with enhancements where capabilities permit. **Responsibility:** Improves resilience across varied environments.
- **Cross-Platform Consistency** *(quality concern)* — preservation of recognizable behaviour and product intent across supported platforms while respecting platform conventions. **Responsibility:** Reduces user confusion across devices.
- **Performance Perception** *(UX concern)* — effect of response time, loading feedback, and interaction delay on perceived product quality. **Responsibility:** Connects technical performance with user experience.

### 10.4 Internationalization and Localization

- **Internationalization (i18n)** *(engineering preparation)* — designing software to support multiple languages, regions, scripts, formats, and cultural conventions without structural redesign. **Responsibility:** Makes localization feasible.
- **Localization (l10n)** *(adaptation process)* — adapting text, formats, assets, and relevant behaviour for a particular language or region. **Responsibility:** Makes the product appropriate for a target locale.
- **Unicode and Text Handling** *(implementation concern)* — correct support for character encoding, scripts, combining characters, and text direction. **Responsibility:** Prevents corruption and layout or input failures across languages.
- **Locale-Aware Formatting** *(implementation practice)* — use of appropriate date, time, number, currency, address, and measurement formats. **Responsibility:** Avoids culturally incorrect or ambiguous data presentation.
- **Right-to-Left (RTL) Support** *(interface capability)* — support for languages and scripts whose primary direction is right-to-left. **Responsibility:** Keeps layout and reading order correct for RTL users.

---
## 11. Documentation & Engineering Knowledge

**Purpose:** Preserve the information required to understand, build, verify, operate, change, and transfer responsibility for a software system.

Documentation is an engineering deliverable. It should be accurate, discoverable, versioned where appropriate, owned, and updated when the system or its assumptions change. The objective is not to document everything indiscriminately; it is to preserve the information that users, engineers, operators, auditors, and maintainers need.

### 11.1 Documentation Types

- **Product Documentation** *(documentation type)* — explanation of product purpose, capabilities, constraints, and user-facing behaviour. **Responsibility:** Helps stakeholders understand what the product is intended to do.
- **Requirements Documentation** *(documentation type)* — maintained record of goals, requirements, assumptions, acceptance criteria, and constraints. **Responsibility:** Provides a reference for design and verification.
- **Architecture Documentation** *(documentation type)* — description of system boundaries, components, relationships, deployment context, quality attributes, and significant decisions. **Responsibility:** Supports system understanding and change-impact analysis.
- **API Documentation** *(documentation type)* — description of operations, schemas, authentication expectations, errors, limits, and examples. **Responsibility:** Enables consumers to integrate correctly.
- **Developer Documentation** *(documentation type)* — instructions for setup, local development, build, test, contribution, and troubleshooting. **Responsibility:** Reduces onboarding and maintenance friction.
- **Code Documentation** *(documentation type)* — documentation of public interfaces and non-obvious behaviour, constraints, or decisions. **Responsibility:** Supplements readable implementation where the code alone is insufficient.
- **User Documentation** *(documentation type)* — guidance for installing, configuring, and using the product. **Responsibility:** Helps users complete tasks and understand limitations.
- **Operational Documentation** *(documentation type)* — information required to deploy, monitor, support, secure, and recover the system. **Responsibility:** Makes production responsibilities repeatable.
- **Security and Compliance Documentation** *(documentation type)* — records of relevant security controls, data flows, risk decisions, evidence, and compliance obligations. **Responsibility:** Supports assurance, accountability, and audit.

### 11.2 Decision and Change Knowledge

- **Architecture Decision Records (ADRs)** *(decision artefact)* — concise records of significant architecture decisions and their rationale. **Responsibility:** Preserves why a system is structured as it is. **Primary ownership:** Chapter 2.
- **Technical Decision Records** *(decision artefact)* — records of material technical choices that may not change overall architecture. **Responsibility:** Preserves context for implementation decisions.
- **Runbooks and Playbooks** *(operational artefacts)* — instructions for routine tasks and coordinated incident procedures. **Responsibility:** Preserves actionable operational knowledge. **Primary ownership:** Chapter 9.
- **Changelogs and Release Notes** *(release artefacts)* — records of changes between releases and their known impact. **Responsibility:** Communicates change to users and maintainers. **Primary ownership:** Chapter 8.
- **Knowledge Transfer** *(team practice)* — deliberate transfer of system context, responsibilities, and operational knowledge between people and teams. **Responsibility:** Reduces single-person dependency.
- **Onboarding Documentation** *(team artefact)* — a guided entry point for new contributors, operators, or maintainers. **Responsibility:** Shortens time to effective participation.

### 11.3 Documentation Quality and Lifecycle

- **Documentation as Code (Docs as Code)** *(documentation approach)* — management of documentation using version control, review, validation, and release practices similar to source code. **Responsibility:** Keeps documentation changes traceable and close to implementation.
- **Documentation Ownership** *(governance practice)* — assignment of responsibility for accuracy, review, and maintenance of each documentation area. **Responsibility:** Prevents important documents from becoming ownerless.
- **Documentation Traceability** *(quality practice)* — links between requirements, design decisions, implementation, tests, releases, and operational procedures. **Responsibility:** Makes it easier to identify which documentation is affected by a change.
- **Living Documentation** *(maintenance approach)* — documentation maintained as part of normal engineering change rather than as a separate, infrequent activity. **Responsibility:** Reduces divergence between written descriptions and the actual system.
- **Diagram and Model Governance** *(documentation practice)* — selection, naming, versioning, and maintenance of diagrams and models according to their purpose and audience. **Responsibility:** Prevents ambiguous or obsolete visual representations.
- **Documentation Review** *(quality practice)* — checking technical accuracy, clarity, completeness, and usability of documentation. **Responsibility:** Keeps documentation trustworthy and useful.
- **Documentation Debt** *(maintenance concept)* — cost and risk caused by missing, inaccurate, outdated, or undiscoverable documentation. **Responsibility:** Makes knowledge gaps visible as a maintainability concern.

---

## 12. Engineering Governance, Risk & Professional Responsibility

**Purpose:** Establish accountability for engineering decisions, manage organizational and product risks, meet applicable obligations, and ensure that software is developed and operated responsibly.

This chapter addresses responsibilities that cross individual technical disciplines. It does not replace specialist security, legal, privacy, safety, or regulatory advice. Projects must identify the obligations applicable to their jurisdiction, sector, users, and intended use.

### 12.1 Engineering Governance and Quality Management

- **Engineering Governance** *(management discipline)* — definition of decision rights, responsibilities, standards, review mechanisms, and accountability for engineering work. **Responsibility:** Ensures that important technical decisions have clear ownership.
- **Engineering Principles and Policies** *(governance artefacts)* — documented constraints and expectations that guide engineering decisions across teams and systems. **Responsibility:** Creates consistency while allowing justified exceptions.
- **Software Quality Management** *(management discipline)* — planning, assurance, measurement, review, and improvement of software quality. **Responsibility:** Makes quality an explicit organizational objective.
- **Quality Objectives** *(management artefacts)* — measurable or verifiable targets for product and process quality. **Responsibility:** Connects quality intent to engineering evidence.
- **Engineering Review and Approval** *(governance practice)* — defined review or approval for decisions whose impact, risk, or reversibility warrants independent scrutiny. **Responsibility:** Ensures high-impact decisions receive appropriate attention.
- **Exception Management** *(governance practice)* — documented handling of deviations from standards, policies, or architectural constraints, including rationale, risk acceptance, owner, and review date. **Responsibility:** Prevents temporary exceptions from becoming invisible permanent behaviour.
- **Continuous Process Improvement** *(management practice)* — regular evaluation and improvement of engineering workflows based on evidence and feedback. **Responsibility:** Improves the system of work rather than treating process as static.

### 12.2 Risk, Compliance, and Assurance

- **Enterprise and Product Risk Management** *(management discipline)* — identification, analysis, treatment, monitoring, and communication of risks affecting the product and its delivery. **Responsibility:** Connects technical uncertainty with business impact and accountability.
- **Risk Register** *(management artefact)* — maintained record of identified risks, their owners, likelihood, impact, treatment, and status. **Responsibility:** Makes risk decisions visible and trackable.
- **Compliance Management** *(governance discipline)* — identification and management of applicable laws, regulations, contractual requirements, and standards. **Responsibility:** Ensures that obligations are translated into requirements, controls, and evidence.
- **Regulatory and Legal Review** *(specialist process)* — assessment by qualified specialists of legal, regulatory, sector-specific, and jurisdictional requirements. **Responsibility:** Prevents engineering teams from relying on informal assumptions about legal obligations.
- **Auditability** *(quality attribute)* — ability to reconstruct relevant decisions, actions, data changes, and control operation from reliable evidence. **Responsibility:** Supports accountability, investigation, and assurance.
- **Control Evidence** *(assurance artefact)* — records demonstrating that a defined control or process has been performed and is effective. **Responsibility:** Makes compliance and assurance verifiable.
- **Third-Party and Supplier Risk Management** *(governance practice)* — assessment and ongoing oversight of external services, suppliers, libraries, and providers. **Responsibility:** Extends risk management beyond internally developed code.
- **Software Asset Inventory** *(governance practice)* — maintained inventory of applications, services, dependencies, owners, and lifecycle status. **Responsibility:** Prevents unknown or unmanaged software from remaining in use.

### 12.3 Intellectual Property and Open-Source Responsibility

- **Intellectual Property (IP) Management** *(governance discipline)* — identification and management of ownership, permissions, and rights related to software, documentation, data, and other assets. **Responsibility:** Clarifies who may use, distribute, modify, or commercialize an artefact.
- **Open-Source License Compliance** *(compliance practice)* — identification and fulfilment of obligations imposed by open-source licenses. **Responsibility:** Prevents license terms from being ignored when software is copied, modified, linked, or distributed.
- **License Compatibility Review** *(review practice)* — assessment of whether selected dependencies and licenses are compatible with the intended distribution and use. **Responsibility:** Reduces legal and distribution risk.
- **Attribution and Notices** *(compliance artefacts)* — preservation of required notices, acknowledgements, and license texts. **Responsibility:** Meets applicable attribution obligations.
- **Third-Party Code Provenance** *(governance practice)* — recording the origin and approved use of imported code and packages. **Responsibility:** Supports license review, security response, and supply-chain traceability.

### 12.4 Responsible and Ethical Engineering

- **Professional Responsibility** *(professional principle)* — obligation to consider the safety, privacy, rights, and legitimate interests of people affected by software. **Responsibility:** Extends engineering decisions beyond technical feasibility.
- **Ethical Design** *(design approach)* — consideration of fairness, transparency, user autonomy, potential harm, and unintended consequences in product decisions. **Responsibility:** Reduces harmful or manipulative product behaviour.
- **Human Oversight** *(governance principle)* — retention of meaningful human responsibility for decisions with significant consequences, especially where automated systems affect people. **Responsibility:** Prevents inappropriate delegation of consequential decisions to opaque systems.
- **Responsible AI-Assisted Development** *(emerging engineering practice)* — governed use of AI tools for analysis, code generation, testing, documentation, and review. **Responsibility:** Ensures generated outputs are reviewed, tested, secure, license-aware, and consistent with project requirements. **Application note:** AI-generated content is untrusted until verified; confidential data and proprietary code must not be supplied to tools without authorization.
- **AI System Risk and Evaluation** *(specialist discipline)* — assessment of model limitations, data provenance, bias, robustness, explainability, security, and human impact where software includes AI capabilities. **Responsibility:** Ensures AI-specific risks are addressed rather than treated as ordinary deterministic software behaviour.
- **Accessibility and Non-Discrimination** *(professional obligation)* — consideration of whether system behaviour unfairly excludes or disadvantages users. **Responsibility:** Connects inclusive design with professional and organizational accountability.
- **Sustainable Software Engineering** *(engineering discipline)* — consideration of energy, resource use, hardware lifecycle, operating cost, and long-term maintainability. **Responsibility:** Reduces avoidable environmental and economic impact.
- **Responsible Data Use** *(governance principle)* — collection and use of information in ways that are justified, transparent, secure, and proportionate. **Responsibility:** Protects individuals and preserves trust.

---

## 13. Cross-Cutting Engineering Principles & Quality Attributes

**Purpose:** Connect the disciplines in this framework, explain qualities that must be considered across the lifecycle, and provide rules for applying engineering guidance proportionately.

Cross-cutting principles should not become duplicate chapter definitions. Their role is to explain why multiple engineering areas must consider the same concern and to point to the chapter that owns the detailed treatment.

### 13.1 Core Software Quality Attributes

- **Functional Suitability** — the degree to which provided functions meet stated and implied needs. **Primary coverage:** Chapters 1, 2, and 5.
- **Performance Efficiency** — performance relative to resources used under defined conditions. **Primary coverage:** Chapters 1 and 7.
- **Compatibility** — ability of a system to exchange information or perform required functions while sharing an environment with other systems. **Primary coverage:** Chapters 2, 4, 8, and 9.
- **Interaction Capability and Usability** — degree to which users can interact with the system effectively and understand its behaviour. **Primary coverage:** Chapter 10.
- **Reliability** — ability to perform required functions under stated conditions for a stated period. **Primary coverage:** Chapters 7 and 9.
- **Security** — degree to which a system protects information and data so that access is appropriate to authorization. **Primary coverage:** Chapter 6.
- **Maintainability** — degree to which a system can be modified effectively and efficiently. **Primary coverage:** Chapters 2, 3, 9, and 11.
- **Flexibility** — degree to which a system can adapt to changes in requirements, use, or environment. **Primary coverage:** Chapters 2, 3, and 8.
- **Safety** — degree to which a system avoids creating unacceptable risk of harm to people, property, or the environment. **Primary coverage:** Chapters 1, 2, 6, and 12.

These descriptions are high-level summaries, not substitutes for the detailed characteristics and subcharacteristics in ISO/IEC 25010:2023. The exact quality model and terminology should be checked against the standard when a project adopts it formally.

### 13.2 General Engineering Principles

- **Correctness** — the system behaves according to its requirements, contracts, and valid domain rules. Correctness is supported by requirements quality, design, tests, and production feedback.
- **Simplicity and Proportionality** — engineering complexity should be justified by actual requirements, risks, and expected change. More abstraction, process, or infrastructure is not automatically better.
- **Separation of Responsibility** — each component and team should have clear responsibilities and explicit interfaces. This connects architecture, code structure, ownership, and operations.
- **Traceability** — important requirements, decisions, changes, tests, releases, and operational events should be linked where risk and lifecycle justify it. Traceability supports impact analysis and accountability.
- **Repeatability and Reproducibility** — important engineering activities should produce consistent results from controlled inputs. This applies to builds, tests, deployments, and recovery.
- **Evidence-Based Decision-Making** — architecture, performance, reliability, quality, and delivery decisions should be informed by measurable evidence and clearly stated assumptions.
- **Changeability and Evolvability** — software should be structured and documented so justified changes can be made without disproportionate risk or cost.
- **Compatibility and Interoperability** — interfaces and data formats should evolve with explicit consideration of existing consumers and dependent systems.
- **Observability** — the system should emit sufficient, safe, and useful evidence to understand its behaviour in operation.
- **Risk-Based Prioritization** — attention and controls should be proportionate to probability, impact, exposure, and reversibility.
- **Continuous Feedback** — user feedback, test results, production telemetry, incidents, and maintenance experience should inform future requirements and design.
- **Continuous Improvement** — engineering practices and system quality should be reviewed and improved as evidence and conditions change.
- **Sustainability** — engineering choices should consider long-term maintenance, resource use, operating cost, and environmental effects of software.

### 13.3 Relationships Between Engineering Disciplines

| Relationship | Why it matters |
|---|---|
| Requirements ↔ Architecture | Requirements and quality attributes drive structural decisions; architecture exposes constraints and requirement trade-offs. |
| Domain Model ↔ Code | Implementation should preserve domain meaning and enforce business rules consistently. |
| Architecture ↔ Testing | Boundaries, dependencies, and observability determine what can be tested and how reliably. |
| Architecture ↔ Security | Trust boundaries, identity, data flows, and privilege allocation are architectural concerns. |
| Data ↔ Privacy and Security | Data classification, minimization, retention, and access rules determine protection needs. |
| Performance ↔ Cost and Sustainability | Resource use influences responsiveness, operating cost, and environmental impact. |
| Development Workflow ↔ Quality | CI, code review, and release controls make quality practices repeatable. |
| Delivery ↔ Operations | Build provenance, deployment controls, monitoring, and rollback connect development to production. |
| Operations ↔ Architecture | Incidents, load, and reliability evidence reveal architectural weaknesses and changing constraints. |
| UX ↔ Requirements and Testing | User research shapes requirements; usability and accessibility need explicit verification. |
| Documentation ↔ All Disciplines | Requirements, decisions, contracts, tests, and operations depend on accurate shared knowledge. |
| Governance ↔ All Disciplines | Risk, compliance, accountability, and professional obligations influence every lifecycle stage. |

### 13.4 Applying the Framework to a Project

The framework is a reference, not a mandate to apply every concept with equal depth. A project should create a tailored engineering plan that identifies which concepts are mandatory, recommended, optional, or not applicable.

| Applicability level | Meaning | Expected treatment |
|---|---|---|
| **Mandatory** | Required by law, contract, safety, security policy, architecture, or an explicit project decision. | Assign an owner and define verification evidence. |
| **Recommended** | Strongly beneficial for the project's risk, complexity, or expected lifecycle. | Apply unless a documented reason justifies a different approach. |
| **Optional** | Useful in some contexts but not necessary for the current system. | Apply when there is a clear benefit. |
| **Not applicable** | The concept does not meaningfully apply to the system or its context. | Record the reasoning where traceability is important. |

A project-specific engineering plan should record:

1. applicable engineering disciplines and concepts;
2. quality goals and measurable acceptance thresholds;
3. architecture and implementation decisions;
4. security, privacy, safety, and compliance obligations;
5. test strategy and release gates;
6. operational ownership and recovery objectives;
7. documentation responsibilities;
8. accepted risks, exceptions, and deferred work.

### 13.5 Selecting the Appropriate Level of Engineering

Engineering rigor should be scaled to the system's consequences and complexity. A small internal utility and a safety-critical service do not require identical governance, but both require correctness, clear ownership, and proportionate controls.

| Project characteristic | Engineering emphasis |
|---|---|
| Small, low-risk internal tool | Simplicity, clear requirements, basic tests, secure configuration, maintainable code, and documented ownership. |
| Business-critical application | Strong requirements traceability, clear architecture, integration and regression testing, backup and recovery, observability, and release controls. |
| Public-facing service | Security, privacy, accessibility, performance, scalability, operational monitoring, incident response, and compatibility. |
| Distributed or multi-team platform | Explicit service contracts, domain boundaries, data ownership, integration testing, observability, deployment automation, and architecture governance. |
| Regulated or safety-relevant system | Formal requirements, traceability, documented verification, risk management, independent review, audit evidence, and applicable standards. |
| Data-intensive system | Data quality, lineage, ownership, privacy, consistency, retention, scalability, and recovery. |

### 13.6 Limits of the Framework

This document is a general engineering reference. It does not certify a system, establish legal compliance, guarantee security, or replace domain-specific professional judgement. Standards and regulations may impose additional or different requirements. Where formal conformance is required, consult the applicable standard's current edition and obtain qualified review.

---

## 14. Glossary

- **Architecture** — the fundamental structures and decisions that shape a system.
- **Artifact** — a versioned output or engineering item, such as source code, build output, schema, report, or document.
- **Availability** — the degree to which a service is operational and accessible when required.
- **Boundary** — an explicit separation between responsibilities, trust zones, domains, modules, or systems.
- **Build** — the process of transforming controlled source and dependencies into a software artefact.
- **Component** — a cohesive part of a system with defined responsibilities and interfaces.
- **Configuration** — parameters and settings that determine how software operates in a particular context.
- **Dependency** — another component, service, library, or resource required by a software element.
- **Deployment** — the act of installing, activating, or making a software version available in an environment.
- **Domain** — the subject area, business context, or problem space the software is intended to address.
- **Environment** — a defined set of infrastructure, configuration, and external services in which software is developed, tested, staged, or operated.
- **Failure** — inability of a component or system to perform a required function.
- **Fault** — an underlying defect or abnormal condition that may cause an error or failure.
- **Interface** — a defined boundary through which components, services, or users interact.
- **Latency** — time taken for an operation or response to complete.
- **Maintainability** — ease and effectiveness with which software can be understood, corrected, and changed.
- **Module** — a cohesive unit of implementation or design with a defined responsibility.
- **Quality Attribute** — a measurable or assessable property describing how well a system performs or is experienced.
- **Release** — a version of software made available for use or deployment.
- **Reliability** — ability to perform required functions under stated conditions for a stated period.
- **Risk** — the effect of uncertainty on objectives, expressed through possible outcomes and their likelihood or impact.
- **Scalability** — ability to handle increased workload by changing system capacity while maintaining acceptable behaviour.
- **Service** — a capability made available to users or other systems through a defined interface or operational commitment.
- **Technical Debt** — future cost or risk caused by expedient or deferred engineering decisions.
- **Telemetry** — data emitted by software or infrastructure to describe events, measurements, and execution paths.
- **Throughput** — amount of work completed within a defined period.
- **Traceability** — ability to follow relationships between requirements, decisions, implementation, tests, releases, and operational evidence.
- **Verification** — checking whether specified requirements and conditions have been met.
- **Validation** — checking whether the product satisfies stakeholder needs and intended use.

---

## 15. References & Further Reading

The following references provide recognized foundations for the disciplines described in this document. They are not all mandatory for every project. A reference may be a formal standard, a technical specification, a framework, or an official body of guidance; its status should be checked before it is used as a compliance basis.

**Reference status checked:** 25 December 2026. Standards and specifications may be amended, replaced, or supplemented after this date. Confirm the current edition before adopting formal requirements.

### 15.1 Software Lifecycle, Requirements, Architecture, and Quality

1. **ISO/IEC/IEEE 12207:2026 — Systems and software engineering: Software life cycle processes.** A lifecycle process framework covering conception, development, operation, maintenance, support, acquisition, supply, and retirement of software. Published in April 2026. [ISO publication page](https://www.iso.org/standard/90219.html) · [IEEE Standards Association](https://standards.ieee.org/ieee/12207/11416/)
2. **ISO/IEC/IEEE 29148:2018 — Requirements engineering.** Published requirements-engineering standard describing requirements processes and information items. The third-edition DIS was under development in 2026; it should not be treated as a published replacement until formally approved and published. [Published 2018 edition](https://www.iso.org/standard/72089.html) · [2026 draft status](https://www.iso.org/standard/94091.html)
3. **ISO/IEC/IEEE 42010:2022 — Architecture description.** Specifies requirements for the structure and expression of architecture descriptions, including viewpoints and model kinds. [ISO publication page](https://www.iso.org/standard/74393.html)
4. **ISO/IEC 25010:2023 — Product quality model.** Provides a reference model of product quality characteristics and subcharacteristics for specification and evaluation. [ISO publication page](https://www.iso.org/standard/25010)
5. **OpenAPI Specification 3.2.0.** Language-agnostic interface description specification for HTTP APIs. [Official specification](https://spec.openapis.org/oas/v3.2.0.html)
6. **Semantic Versioning 2.0.0.** Specification for communicating compatibility intent through MAJOR, MINOR, and PATCH version components. [Official specification](https://semver.org/spec/v2.0.0.html)

### 15.2 Security, Privacy, and Software Supply Chain

7. **ISO/IEC 27001:2022 — Information security management systems.** Requirements for establishing, operating, maintaining, and improving an information security management system. [ISO publication page](https://www.iso.org/standard/27001)
8. **NIST SP 800-218, Secure Software Development Framework (SSDF), Version 1.1.** High-level secure software development practices that can be integrated into different lifecycle models. [NIST publication](https://csrc.nist.gov/pubs/sp/800/218/final)
9. **NIST Cybersecurity Framework (CSF) 2.0.** Guidance for understanding, assessing, prioritizing, and communicating cybersecurity risk. [NIST publication](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20)
10. **OWASP Top 10: 2025.** Awareness resource describing prominent web application security risk categories; it is not a complete security verification standard. [OWASP project](https://owasp.org/projects/Top-ten)
11. **OWASP Application Security Verification Standard (ASVS) 5.0.0.** Structured, verifiable security requirements for modern web applications and services; stable release published in May 2025. [Official project](https://asvs.owasp.org/)
12. **OWASP Software Assurance Maturity Model (SAMM).** Risk-driven model for assessing and improving software security practices across the lifecycle. [OWASP project](https://owasp.org/projects/samm)
13. **SLSA Framework 1.2.** Framework for improving software artefact and source provenance and protecting software supply-chain integrity. [Official specification](https://slsa.dev/spec/v1.2/)
14. **CycloneDX Software Bill of Materials.** Specification for representing software component inventories and dependency relationships. [Official SBOM overview](https://cyclonedx.org/capabilities/sbom/)

### 15.3 Accessibility, Observability, and Operational Engineering

15. **Web Content Accessibility Guidelines (WCAG) 2.2.** W3C Recommendation providing testable accessibility success criteria for web content. WCAG 2.2 was also approved as ISO/IEC 40500:2025. [W3C Recommendation](https://www.w3.org/TR/WCAG/) · [W3C announcement of ISO adoption](https://www.w3.org/press-releases/2025/wcag22-iso-pas/)
16. **OpenTelemetry Concepts and Signals.** Open framework and specification ecosystem for telemetry collection and export, including traces, metrics, and logs. [Official documentation](https://opentelemetry.io/docs/concepts/signals/)
17. **Google Site Reliability Engineering.** Reference material on service reliability, SLOs, error budgets, monitoring, and incident response. [SRE book](https://sre.google/sre-book/table-of-contents/) · [SRE Workbook](https://sre.google/workbook/table-of-contents/)

### 15.4 Applying References Correctly

- Use the published standard or official specification when exact definitions or conformance requirements matter.
- Distinguish a final standard from a draft, proposal, working document, or awareness resource.
- Do not infer legal compliance from the mere presence of a framework or control in a project document.
- Record the edition, publication date, scope, and applicability when a project formally adopts a reference.
- Re-check standards and external guidance before audits, major releases, or material changes in regulatory context.

---

## Closing Statement

Effective software engineering is a coordinated discipline, not a collection of isolated rules. Requirements determine what must be achieved; domain understanding explains what the software represents; architecture organizes responsibilities and dependencies; implementation turns decisions into executable behaviour; testing provides evidence; security and privacy protect people and systems; data engineering preserves information; performance and resilience support real operating conditions; delivery and operations sustain the service; user experience makes it usable; documentation preserves knowledge; and governance ensures accountability.

The principles and practices in this framework should be applied deliberately and proportionately. The objective is not maximum process, maximum abstraction, or maximum tooling. It is software that is fit for purpose, understandable, secure, testable, maintainable, accessible where required, operationally reliable, and capable of evolving responsibly throughout its useful life.
