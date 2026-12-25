# Software Design & Engineering Knowledge Framework

## Introduction

This document is a consolidated reference framework for the knowledge, principles, methods, practices, standards, and engineering disciplines used to develop, design, deliver, and maintain software systems.

Its purpose is to provide a common knowledge base for the full software lifecycle: understanding a problem, defining requirements, modelling a domain, designing an architecture, implementing code, managing data, verifying quality, protecting the system, delivering releases, operating services, and improving the product over time.

The document is intentionally declarative. It identifies relevant concepts, briefly explains what each one means, and states the responsibility or purpose it serves. It is not a step-by-step development process, a technology stack specification, or a catalogue of design patterns. The listed concepts are not all the same type: some are principles, some are architectural approaches, methods, standards, quality attributes, or operational practices. They are grouped by the primary engineering responsibility they support.

The framework is intended to be technology-agnostic. Specific languages, frameworks, vendors, tools, and implementation choices should be selected separately according to the needs and constraints of each project.

## Contents

1. **Requirements & Domain Understanding** — defines the problem, expected system behaviour, constraints, and the domain concepts the software must represent.
2. **Architecture & System Design** — defines the system's structure, boundaries, dependencies, interfaces, and major design decisions.
3. **Code Quality & Implementation** — establishes practices for readable, maintainable, consistent, and robust source code.
4. **Testing & Verification** — defines how requirements, behaviour, integrations, and changes are verified.
5. **Security & Privacy** — establishes how systems, users, data, and infrastructure are protected throughout the lifecycle.
6. **Data Management & Integrity** — governs data structures, consistency, persistence, evolution, retention, and recovery.
7. **Performance, Scalability & Resilience** — addresses responsiveness, capacity, resource use, and continuity under failure or load.
8. **Development Workflow & Software Delivery** — covers collaboration, source control, automation, builds, releases, and delivery practices.
9. **Operations, Reliability & Maintenance** — addresses production operation, service reliability, monitoring, incidents, and ongoing maintenance.
10. **User Experience & Accessibility** — focuses on usability, inclusive access, responsive interfaces, and localization.
11. **Documentation & Engineering Knowledge** — preserves requirements, design rationale, technical knowledge, and operational instructions.

---

## 1. Requirements & Domain Understanding

**Purpose:** To ensure that the software solves the intended problem, reflects the real domain, and has clear, verifiable expectations before and during implementation.

### 1.1 Requirements Engineering
- **Requirements Engineering** — the discipline of discovering, analysing, documenting, validating, and managing software requirements. It ensures that the system is built against an agreed understanding of the problem and its constraints.
- **Functional Requirements** — statements describing the functions, services, workflows, and behaviours the system must provide. They define what the software must do.
- **Non-Functional Requirements (NFRs)** — requirements describing quality attributes and operating constraints, such as performance, availability, security, maintainability, and scalability. They define how well the system must operate.
- **Acceptance Criteria** — specific conditions that a feature or requirement must satisfy to be considered complete and acceptable. They make expected outcomes verifiable.
- **Requirements Traceability** — the ability to connect requirements to design elements, implementation, tests, and releases. It helps assess change impact and verify coverage.

### 1.2 Domain Analysis and Modelling
- **Domain-Driven Design (DDD)** — an approach to software design that gives priority to the business or problem domain and its rules. It aligns the software model with the concepts and language of the domain.
- **Domain Modeling** — the representation of domain concepts, relationships, rules, and constraints. It creates a shared model for analysis and implementation.
- **Ubiquitous Language** — a consistent vocabulary shared by domain experts and the engineering team. It reduces misunderstandings between business concepts and software models.
- **Bounded Context** — an explicit boundary within which a particular domain model and its terminology have a defined meaning. It prevents unrelated models from being mixed together.
- **Business Rules** — domain-specific constraints and decision logic that determine valid behaviour. They preserve the rules the software exists to enforce.

### 1.3 Specification and Contracts
- **Design by Contract (DbC)** — the definition of preconditions, postconditions, and invariants for software components. It makes responsibilities and valid states explicit.
- **Use Cases and User Stories** — descriptions of user goals and interactions with the system. They connect requirements to observable user or business outcomes.
- **Specification by Example** — the use of concrete examples to clarify expected system behaviour. It reduces ambiguity and supports acceptance testing.

---

## 2. Architecture & System Design

**Purpose:** To define a coherent system structure that separates responsibilities, controls dependencies, supports change, and keeps business rules independent from replaceable technical details where practical.

### 2.1 Architectural Approaches
- **Clean Architecture** — an architectural approach that separates core business rules from delivery mechanisms and infrastructure. Its purpose is to keep important policies independent of frameworks, user interfaces, databases, and external services.
- **Layered Architecture** — an organization of software into layers with defined responsibilities and dependency rules. It helps separate presentation, application, domain, and infrastructure concerns.
- **Hexagonal Architecture (Ports and Adapters)** — an approach that isolates application logic behind ports and connects external systems through adapters. It makes external dependencies easier to replace and test.
- **Modular Architecture** — the organization of a system into modules with explicit responsibilities and boundaries. It limits the spread of change and improves independent understanding.
- **Evolutionary Architecture** — an approach that treats architecture as something that can change safely as requirements and constraints evolve. It supports continuous adaptation rather than relying on a permanently fixed design.

### 2.2 Design Principles and Structural Qualities
- **SOLID** — a group of five object-oriented design principles that encourage clear responsibilities and manageable dependencies:
  - **Single Responsibility Principle (SRP)** — a component should have one well-defined reason to change. It limits unrelated responsibilities within the same component.
  - **Open/Closed Principle (OCP)** — software entities should allow appropriate extension without requiring repeated modification of stable code. It supports controlled evolution.
  - **Liskov Substitution Principle (LSP)** — implementations used through an abstraction should preserve the behavioural expectations of that abstraction. It protects substitutability.
  - **Interface Segregation Principle (ISP)** — clients should not be forced to depend on interfaces they do not use. It keeps contracts focused.
  - **Dependency Inversion Principle (DIP)** — high-level policies should not depend directly on low-level implementation details; both should depend on abstractions. It reduces architectural coupling.
- **Separation of Concerns (SoC)** — the division of a system into parts that address distinct responsibilities. It reduces conceptual overlap and makes changes more local.
- **High Cohesion** — the degree to which the responsibilities within a module belong together. High cohesion makes modules easier to understand and maintain.
- **Low Coupling** — the minimization of unnecessary dependencies between modules. Low coupling reduces the impact of change across the system.
- **Encapsulation** — the protection of internal state and implementation behind a defined public interface. It prevents external code from relying on internal details.
- **Law of Demeter** — a guideline that limits how much one component knows about the internal structure of other components. It reduces fragile chains of dependencies.
- **Dependency Injection (DI)** — a technique in which dependencies are supplied to a component rather than constructed directly inside it. It supports replaceability, configuration, and testing.

### 2.3 Interfaces and Architectural Decisions
- **API-First Design** — the practice of defining service or component contracts before implementing their internals. It enables parallel development and clearer integration boundaries.
- **Contract-Driven Design** — the use of explicit interface contracts to define expected inputs, outputs, and behaviour between components. It reduces integration ambiguity.
- **Backward Compatibility** — the preservation of existing behaviour or interfaces when changes are introduced. It protects existing clients and integrations.
- **Architecture Decision Records (ADRs)** — concise records of significant architectural decisions, their context, alternatives, and rationale. They preserve the reasoning behind the system's structure.

---

## 3. Code Quality & Implementation

**Purpose:** To make implementation understandable, consistent, safe to change, and free from avoidable complexity.

### 3.1 Code Readability and Simplicity
- **Clean Code** — an approach to writing source code that is clear, expressive, consistent, and maintainable. It reduces the effort required to understand and modify implementation.
- **DRY (Don't Repeat Yourself)** — the principle of avoiding unnecessary duplication of knowledge or logic. It reduces the risk of inconsistent changes.
- **KISS (Keep It Simple)** — the principle of preferring the simplest solution that adequately meets the requirements. It controls unnecessary complexity.
- **YAGNI (You Aren't Gonna Need It)** — the principle of avoiding functionality and abstraction that current requirements do not justify. It prevents speculative complexity.
- **Coding Standards** — shared rules for naming, formatting, file organization, and implementation conventions. They make code consistent across contributors.
- **Naming and Expressiveness** — the use of meaningful names and clear structure to communicate intent. It reduces the need for external explanation.

### 3.2 Implementation Safety and Maintainability
- **Type Safety** — the use of type rules and checks to prevent invalid operations and incompatible values. It catches classes of errors early.
- **Immutability** — the practice of avoiding changes to data after it has been created, where appropriate. It makes state changes more predictable and reduces side effects.
- **Fail Fast** — the practice of detecting invalid states and errors as close as possible to their origin. It prevents faults from spreading silently.
- **Static Analysis** — automated examination of source code without executing the application. It identifies potential defects, risky constructs, and style violations.
- **Linting and Formatting** — automated enforcement of code-style and formatting rules. It reduces avoidable review discussions and keeps source code consistent.
- **Refactoring** — the restructuring of existing code without intentionally changing its externally observable behaviour. It improves internal design while preserving functionality.
- **Technical Debt Awareness** — the recognition of shortcuts and design compromises that increase future maintenance cost. It supports informed decisions about when to improve implementation.

---

## 4. Testing & Verification

**Purpose:** To provide evidence that the software meets its requirements, behaves correctly, integrates as intended, and remains stable as it changes.

### 4.1 Test Design and Development Methods
- **Test-Driven Development (TDD)** — an iterative method in which a failing test is written before the implementation that makes it pass. It helps define expected behaviour and encourages testable design.
- **Behavior-Driven Development (BDD)** — an approach that expresses expected behaviour through examples and scenarios understandable to technical and non-technical stakeholders. It aligns implementation with shared expectations.
- **Testability-First Design** — the practice of designing components so their behaviour and dependencies can be tested independently. It reduces the cost of verification.
- **Test Pyramid** — a guideline for balancing fast, focused tests with broader integration and end-to-end tests. It encourages a maintainable and efficient test suite.

### 4.2 Testing Levels and Types
- **Unit Testing** — verification of small, isolated units of code. It detects local logic defects quickly.
- **Integration Testing** — verification that multiple components or systems work together correctly. It detects boundary and interaction defects.
- **Contract Testing** — verification that a provider and consumer satisfy an agreed interface contract. It reduces integration failures between independently developed components.
- **End-to-End (E2E) Testing** — verification of complete workflows through the system from an external user's or client's perspective. It confirms that major user journeys work as a whole.
- **Regression Testing** — re-execution of tests to confirm that changes have not broken previously working behaviour. It protects established functionality.
- **Acceptance Testing** — verification that the delivered system or feature satisfies its acceptance criteria. It supports release and stakeholder decisions.
- **Performance Testing** — measurement of responsiveness, throughput, resource use, and behaviour under load. It verifies performance requirements.
- **Exploratory Testing** — structured investigation of software behaviour without relying only on predefined test scripts. It helps discover unexpected defects and usability issues.

### 4.3 Quality Assurance and Coverage
- **Test Coverage** — measurement of which code, requirements, or behaviours are exercised by tests. It helps identify unverified areas but does not prove correctness by itself.
- **Continuous Testing** — the execution of automated checks throughout the development and delivery workflow. It provides fast feedback on changes.
- **Defect Management** — the recording, prioritization, investigation, and resolution of discovered defects. It makes quality issues traceable and manageable.

---

## 5. Security & Privacy

**Purpose:** To protect the system, its users, data, and infrastructure against unauthorized access, misuse, disclosure, alteration, and disruption.

### 5.1 Security Foundations
- **Security by Design** — the integration of security requirements and controls into system design from the beginning. It prevents security from becoming a late-stage addition.
- **Secure by Default** — the use of safe default configurations and restrictive initial settings. It reduces exposure caused by insecure configuration.
- **Least Privilege (PoLP)** — granting each user, process, and component only the permissions required for its role. It limits the impact of misuse or compromise.
- **Defense in Depth** — the use of multiple complementary security controls. It avoids reliance on a single protective mechanism.
- **Zero Trust** — an approach that does not grant implicit trust based only on network location or prior access. It requires explicit verification and authorization.
- **Threat Modeling** — the structured identification of assets, trust boundaries, threats, and potential attack paths. It helps prioritize security controls before implementation.

### 5.2 Identity, Access, and Data Protection
- **Authentication** — the process of verifying the identity of a user, device, or service. It establishes who or what is requesting access.
- **Authorization** — the process of determining which actions an authenticated identity is permitted to perform. It enforces access rules.
- **Input Validation** — the verification that incoming data conforms to expected types, formats, ranges, and business constraints. It prevents malformed or malicious input from being accepted unchecked.
- **Output Encoding** — the context-appropriate encoding of data before it is rendered or interpreted by another system. It helps prevent injection vulnerabilities such as cross-site scripting.
- **Encryption in Transit and at Rest** — the protection of data while it moves between components and while it is stored. It reduces the risk of disclosure if communication channels or storage are exposed.
- **Secrets Management** — the controlled storage, distribution, rotation, and revocation of passwords, tokens, keys, and other credentials. It prevents secrets from being exposed in source code or logs.
- **Privacy by Design** — the integration of privacy safeguards into system architecture and development. It protects personal information throughout its lifecycle.
- **Data Minimization** — collecting, processing, and retaining only the data necessary for a defined purpose. It reduces privacy and security exposure.

### 5.3 Secure Development and Verification
- **Secure SDLC** — the integration of security activities into requirements, design, implementation, testing, release, and maintenance. It makes security a continuous responsibility.
- **Dependency and Supply Chain Security** — the assessment and protection of third-party packages, build tools, registries, and delivery components. It reduces risks introduced through external dependencies.
- **Security Testing** — the verification of security controls and the search for vulnerabilities through appropriate testing techniques.
- **SAST (Static Application Security Testing)** — automated analysis of source code or binaries to identify potential security weaknesses without executing the application.
- **DAST (Dynamic Application Security Testing)** — testing of a running application from the outside to identify exploitable weaknesses in its behaviour.
- **Software Composition Analysis (SCA)** — the identification and assessment of third-party components and their known vulnerabilities or licensing constraints.
- **OWASP Guidance** — security guidance and resources, including the OWASP Top 10, used to identify and mitigate common application security risks.
- **Secure Error Handling** — the handling of failures without exposing secrets, sensitive data, or unnecessary internal details to users or external systems.
- **Audit Logging** — the recording of security-relevant actions and events in a controlled, reviewable manner. It supports investigation and accountability.

---

## 6. Data Management & Integrity

**Purpose:** To ensure that data is modelled, stored, processed, changed, retained, and recovered accurately and consistently.

### 6.1 Data Structure and Quality
- **Data Modeling** — the definition of data entities, attributes, relationships, and constraints. It provides a coherent structure for information.
- **Data Integrity** — the preservation of data accuracy, validity, and consistency throughout its lifecycle. It prevents corrupted or contradictory information.
- **Data Validation** — the verification that data satisfies structural, semantic, and business rules before it is accepted or changed.
- **Data Normalization** — the organization of relational data to reduce unnecessary duplication and update anomalies. It supports consistent data storage.
- **Data Governance** — the definition of ownership, standards, quality responsibilities, and access rules for data. It establishes accountability for information assets.

### 6.2 Persistence and Consistency
- **ACID Transactions** — transaction properties of atomicity, consistency, isolation, and durability. They help preserve reliable database updates.
- **Data Consistency** — the maintenance of agreed rules and valid relationships across data stores and system components.
- **Concurrency Control** — the coordination of simultaneous operations to prevent conflicting or invalid updates.
- **Schema Evolution** — the controlled adaptation of data structures as application requirements change. It supports system evolution without unmanaged data incompatibility.
- **Database Migrations** — versioned and repeatable changes to database schemas or data. They make database evolution traceable and deployable.
- **Idempotent Operations** — operations that can be repeated with the same intended result without producing unintended duplicate effects. They are especially important for retries, APIs, and asynchronous processing.

### 6.3 Data Lifecycle and Recovery
- **Data Lifecycle Management** — the governance of data from creation and active use through retention, archival, and deletion.
- **Backup and Recovery** — the creation and restoration of protected copies of data. It supports recovery from accidental deletion, corruption, and infrastructure failure.
- **Retention and Disposal** — the controlled retention and secure deletion of data according to operational, legal, and business requirements.
- **Data Portability and Export** — the ability to retrieve or transfer data in documented, usable formats. It reduces unnecessary dependence on a single implementation.

---

## 7. Performance, Scalability & Resilience

**Purpose:** To ensure that the system remains responsive, uses resources efficiently, handles expected growth, and behaves predictably during partial or complete failures.

### 7.1 Performance and Resource Efficiency
- **Performance Engineering** — the measurement and improvement of system responsiveness, throughput, and resource consumption throughout development.
- **Profiling** — the measurement of runtime behaviour to locate actual performance bottlenecks. It replaces guesswork with evidence.
- **Performance Budgets** — explicit limits for metrics such as response time, memory use, startup time, and payload size. They prevent performance degradation from becoming invisible.
- **Resource Management** — the controlled use of CPU, memory, storage, threads, connections, and other finite resources.
- **Caching Strategy** — the deliberate use of cached results to reduce repeated computation or data retrieval. It improves performance when freshness and invalidation rules are understood.

### 7.2 Scale and Capacity
- **Scalability** — the ability of a system to handle increased demand by adding or using resources effectively.
- **Horizontal and Vertical Scaling** — increasing capacity by adding more instances or by increasing the resources of an existing instance. These approaches address different workload and infrastructure constraints.
- **Capacity Planning** — the estimation of resources required for current and expected workloads. It helps prevent resource shortages and unnecessary over-provisioning.
- **Load Testing** — the measurement of system behaviour under expected and elevated workloads. It verifies capacity assumptions.
- **Rate Limiting** — the restriction of request frequency or volume. It protects services and dependencies from overload and abuse.

### 7.3 Resilience and Recovery
- **Fault Tolerance** — the ability to continue providing an acceptable level of service when components fail.
- **Graceful Degradation** — the preservation of essential functionality when optional features or dependencies become unavailable.
- **Resilience Engineering** — the design and operation of systems to anticipate, withstand, recover from, and adapt to disruptions.
- **Timeouts and Controlled Retries** — explicit limits on waiting and carefully managed repeated attempts. They prevent stalled operations and uncontrolled retry amplification.
- **Disaster Recovery** — documented capabilities and procedures for restoring systems after major disruptions. It supports continuity following severe incidents.

---

## 8. Development Workflow & Software Delivery

**Purpose:** To make software changes traceable, collaborative, repeatable, verifiable, and deliverable through a controlled engineering workflow.

### 8.1 Collaboration and Change Control
- **Version Control** — the tracking of source-code and configuration changes over time. It supports collaboration, history, branching, and recovery.
- **Code Review** — the examination of proposed changes by other contributors. It improves correctness, maintainability, consistency, and shared understanding.
- **Branching Strategy** — the agreed method for organizing parallel work and integrating changes. It helps coordinate development and releases.
- **Semantic Versioning (SemVer)** — a versioning convention that communicates the compatibility impact of releases through major, minor, and patch numbers.
- **Change Management** — the controlled assessment, approval, communication, and tracking of changes that may affect a system or its users.

### 8.2 Automation and Build Engineering
- **Continuous Integration (CI)** — the frequent integration of changes into a shared codebase with automated build and verification steps. It detects integration problems early.
- **Continuous Delivery (CD)** — the automation of build, test, and release preparation so that software can be deployed reliably when approved.
- **Continuous Deployment** — the automatic release of changes to production after they pass the required checks. It is an optional delivery model, not a requirement for every project.
- **Infrastructure as Code (IaC)** — the definition and management of infrastructure through version-controlled declarative or programmatic configuration.
- **Reproducible Builds** — the ability to produce equivalent build outputs from the same source and controlled inputs. It improves traceability and confidence in artifacts.
- **Environment Parity** — the reduction of differences between development, testing, staging, and production environments. It lowers environment-specific failures.
- **Configuration Management** — the controlled handling of environment-specific settings and application configuration. It separates configuration from implementation.

### 8.3 Release and Delivery Control
- **Release Management** — the planning, coordination, approval, and tracking of software releases.
- **Rollback Strategy** — the ability to return to a previously known-good release or configuration when an update causes problems.
- **Deployment Strategies** — controlled methods of introducing changes, such as staged or progressive rollout. They limit the impact of release defects.
- **Artifact Management** — the storage, identification, retention, and distribution of versioned build outputs. It preserves the relationship between source, build, and release.
- **Technical Debt Management** — the recording, prioritization, and planned reduction of implementation and design compromises that increase future cost or risk.

---

## 9. Operations, Reliability & Maintenance

**Purpose:** To keep software services observable, available, supportable, and recoverable after deployment.

### 9.1 Operating Model and Reliability Engineering
- **DevOps** — an engineering culture and set of practices that connect software development and IT operations through collaboration, automation, and shared responsibility.
- **Site Reliability Engineering (SRE)** — an engineering discipline that applies software and systems engineering to service operation and reliability.
- **Service Level Indicator (SLI)** — a quantitative measurement of a service characteristic, such as availability, latency, or error rate.
- **Service Level Objective (SLO)** — a target value or range for an SLI. It expresses the intended reliability level of a service.
- **Service Level Agreement (SLA)** — a formal agreement defining service commitments and, where applicable, consequences for failing to meet them.

### 9.2 Observability and Monitoring
- **Observability** — the ability to understand internal system state from its external outputs. It is commonly supported by logs, metrics, and distributed traces.
- **Logging** — the recording of relevant events and context. It supports debugging, auditing, and incident investigation.
- **Metrics** — numerical measurements collected over time. They reveal trends, resource use, and service health.
- **Distributed Tracing** — the tracking of a request across multiple services or components. It helps locate latency and failures across system boundaries.
- **Monitoring and Alerting** — the continuous evaluation of system indicators and notification of conditions requiring attention.

### 9.3 Incident Response and Maintenance
- **Incident Management** — the coordinated detection, triage, communication, mitigation, and resolution of service incidents.
- **Root Cause Analysis (RCA)** — the investigation of underlying causes and contributing conditions rather than only visible symptoms.
- **Post-Incident Review** — a structured review of an incident, its impact, response, and preventive actions. It supports organizational learning.
- **Runbooks** — documented operational procedures for diagnosing and handling known situations. They make routine response more consistent.
- **Preventive Maintenance** — planned work that reduces the likelihood of defects, outages, and operational deterioration.
- **Lifecycle and Dependency Maintenance** — the ongoing review and updating of runtimes, frameworks, libraries, and infrastructure components to maintain supportability and security.

---

## 10. User Experience & Accessibility

**Purpose:** To make software understandable, efficient, inclusive, and appropriate for the people and environments in which it is used.

### 10.1 User-Centred Design
- **User-Centered Design (UCD)** — a design approach that uses user needs, tasks, and feedback as central inputs to product decisions.
- **User Experience (UX)** — the overall experience a person has when interacting with a product or service. It includes usability, clarity, accessibility, and perceived quality.
- **Usability** — the degree to which users can achieve goals effectively, efficiently, and satisfactorily. It reduces friction and avoidable errors.
- **Consistency** — the use of predictable terminology, layouts, and interaction behaviour across the product. It reduces the learning burden.
- **User Feedback and Usability Testing** — the observation and assessment of real user interactions. It helps validate design assumptions and identify barriers.

### 10.2 Accessibility and Responsive Design
- **Accessibility (A11y)** — the design and implementation of software so that people with different abilities can use it.
- **Web Content Accessibility Guidelines (WCAG)** — internationally recognized recommendations for making web content more accessible.
- **Responsive Design** — the adaptation of interfaces to different screen sizes, orientations, and device capabilities.
- **Assistive Technology Compatibility** — support for tools such as screen readers, keyboard navigation, magnification, and voice input.

### 10.3 Internationalization and Localization
- **Internationalization (i18n)** — the preparation of software to support multiple languages, regions, formats, and cultural conventions without redesigning its core implementation.
- **Localization (l10n)** — the adaptation of software content and behaviour for a particular language or region.
- **Cultural and Regional Adaptation** — consideration of dates, numbers, currencies, units, text direction, symbols, and local expectations.

---

## 11. Documentation & Engineering Knowledge

**Purpose:** To preserve the information needed to understand, build, operate, change, and transfer responsibility for a software system.

### 11.1 Product and Technical Documentation
- **Requirements Documentation** — the maintained record of system goals, functional requirements, constraints, and acceptance criteria. It provides a reference for implementation and verification.
- **Architecture Documentation** — the description of system structure, components, boundaries, dependencies, and important design constraints. It supports system understanding and change analysis.
- **API Documentation** — the description of interfaces, operations, schemas, errors, and usage expectations. It supports correct integration by consumers.
- **Code Documentation** — explanatory material for non-obvious behaviour, public interfaces, and important implementation decisions. It supplements clear code rather than repeating it.
- **README and Developer Guides** — entry-point documentation explaining the project, setup, development workflow, and common tasks.

### 11.2 Decision and Operational Knowledge
- **Architecture Decision Records (ADRs)** — concise records of significant technical decisions and their rationale. They preserve design context over time.
- **Runbooks and Playbooks** — operational instructions for routine procedures and incident response. They make operational knowledge actionable.
- **Changelogs and Release Notes** — records of changes between versions. They communicate updates and their impact to users and maintainers.
- **Knowledge Management** — the structured preservation and sharing of technical knowledge, lessons learned, and project context. It reduces dependence on undocumented individual knowledge.
- **Documentation as Code (Docs as Code)** — the management of documentation using version control and review practices similar to source code. It keeps documentation changes traceable and close to implementation.

---

## Cross-Cutting Engineering Principles

The following principles apply across multiple chapters and should be considered wherever relevant:

- **Maintainability** — the degree to which a system can be understood, corrected, adapted, and improved. It influences architecture, code, tests, and documentation.
- **Reusability** — the ability to use a component or capability in more than one context without unsafe duplication or excessive generalization.
- **Portability** — the ability to move software between environments or platforms with limited modification.
- **Interoperability** — the ability of systems and components to exchange information and use each other's capabilities correctly.
- **Extensibility** — the ability to add capabilities without disproportionate changes to existing functionality.
- **Compatibility** — the ability to work with existing interfaces, data formats, platforms, and dependent systems.
- **Automation** — the use of repeatable automated processes to reduce manual error and improve consistency.
- **Measurability** — the use of observable indicators and explicit criteria to evaluate quality and engineering outcomes.
- **Sustainability** — the consideration of long-term operational cost, resource use, maintainability, and responsible technology choices.

## Scope and Application

This framework is a knowledge map, not a requirement to apply every item to every project. The relevance and depth of each concept depend on system size, risk, domain, regulatory context, team structure, and operational needs.

Project-specific documentation should identify:

- which principles, methods, standards, and practices are applicable;
- which are mandatory, recommended, optional, or out of scope;
- how compliance or implementation will be verified;
- who is responsible for each engineering area;
- where project-specific decisions and exceptions are documented.

The framework should evolve with the software, the organization, and the engineering environment. Its central objective is to support deliberate, understandable, secure, testable, maintainable, and reliable software throughout its lifecycle.
