---
document_id: TECT-TZ-2
title: "Standard for Developing Technically Complete Software Technical Specifications"
short_title: "TECT-TZ 2.0"
version: "2.0-draft"
status: "draft"
document_type: "normative_standard"
language: "en"
owner: "unassigned"
created: "2026-12-17"
review_status: "independent_review_pending"
approval_status: "not_approved"
intended_successor_of:
  - "TECT-TZ 1.2"
---

# TECT-TZ 2.0

## Standard for Developing Technically Complete Software Technical Specifications

> **Status: Draft — substantive edition.** This document contains a normative model, rules, procedures, and templates. It has not been approved; no standard owner or independent reviewers have been appointed. Until the procedure in Section 24 has been completed, this document must not be represented as an approved standard or as evidence that a particular project conforms to it.

## Document Profile

| Field | Value |
|---|---|
| Identifier | TECT-TZ-2 |
| Title | Standard for Developing Technically Complete Software Technical Specifications |
| Version | 2.0-draft |
| Status | Draft — substantive edition, pending independent review |
| Standard Owner | Unassigned; appointment is required before approval |
| Author / Editor | Not recorded in the normative document profile |
| Creation Date | 17 December 2026 |
| Normative Language | English |
| Previous Edition | TECT-TZ 1.2 |
| Purpose | Standard for preparing and reviewing technical specifications for software products, systems, subsystems, and individual deliveries |
| Independent Review | Not conducted |
| Approval | Not approved |

## Document Status and Application

This edition fills in the previously prepared TECT-TZ 2.0 framework. It is a substantive working edition, but it has not undergone independent approval. The normative provisions below define the target model of the standard; before approval, they must be reviewed by the standard owner and independent specialists.

The following labels are used throughout the document:

- **Normative Provision** — a rule that is mandatory when the standard is declared applicable.
- **Guidance** — a recommended way of working that permits a justified deviation.
- **Explanation** — a description of a rule's meaning that does not create an independent obligation.
- **Example** — an illustration that does not introduce requirements for a specific product.

Missing or unknown information in project documents must be explicitly identified. Unknown information must not be treated as permission for an assignee to invent a solution.

## Contents

- [0. Directive and Purpose of the Standard](#0-directive-and-purpose-of-the-standard)
- [1. Purpose and Scope](#1-purpose-and-scope)
- [2. Document System Architecture](#2-document-system-architecture)
- [3. Terms and Definitions](#3-terms-and-definitions)
- [4. Normative Language](#4-normative-language)
- [5. Fundamental Engineering Principles](#5-fundamental-engineering-principles)
- [6. Roles and Responsibilities](#6-roles-and-responsibilities)
- [7. Source Document Management](#7-source-document-management)
- [8. Source Documentation Analysis](#8-source-documentation-analysis)
- [9. Conflicts and Open Questions](#9-conflicts-and-open-questions)
- [10. Delivery Scope Definition](#10-delivery-scope-definition)
- [11. Requirements Engineering](#11-requirements-engineering)
- [12. Architecture and Technical Design](#12-architecture-and-technical-design)
- [13. Product Functional Completeness Assessment](#13-product-functional-completeness-assessment)
- [14. Non-Functional Requirements and Quality](#14-non-functional-requirements-and-quality)
- [15. Security and Privacy](#15-security-and-privacy)
- [16. Structure of the Final Technical Specification](#16-structure-of-the-final-technical-specification)
- [17. Verification and Acceptance](#17-verification-and-acceptance)
- [18. End-to-End Traceability](#18-end-to-end-traceability)
- [19. Quality Gates](#19-quality-gates)
- [20. Document Management](#20-document-management)
- [21. Change Management](#21-change-management)
- [22. AI Usage Protocol](#22-ai-usage-protocol)
- [23. Automated Validation](#23-automated-validation)
- [24. Review and Approval](#24-review-and-approval)
- [25. Appendices](#25-appendices)
- [26. Sources and Normative References](#26-sources-and-normative-references)
- [27. Change Log](#27-change-log)

---

# 0. Directive and Purpose of the Standard

## 0.1. Executive Directive

TECT-TZ 2.0 establishes requirements for the development, structure, content, review, approval, and governance of software technical specifications. The standard defines how to produce a bounded, technically justified, and verifiable delivery specification from product objectives, approved requirements, architecture decisions, and other reliable sources.

The result of applying this standard is a **Delivery Technical Specification (DTS)** — a technical specification for a particular system, subsystem, or delivery. The DTS must be sufficiently detailed for a team to decompose the work, implement the specified behavior, and prepare verification activities without having to reconstruct the product intent from scattered source materials.

## 0.2. Expected Outcome of Application

A technical specification developed under this standard must:

1. have an explicitly agreed purpose and scope;
2. distinguish confirmed requirements, derived requirements, proposals, assumptions, and open questions;
3. describe material functional behavior, states, rules, interfaces, and constraints;
4. contain or unambiguously reference the required architecture decisions and contracts;
5. account for applicable quality attributes, security, privacy, and operations;
6. define verifiable criteria and verification methods;
7. provide traceability from sources to requirements, design elements, engineering work, tests, and evidence;
8. record unresolved questions, risks, decision owners, and blocking impact;
9. have controlled versioning, change history, and documented approvals;
10. clearly distinguish approval of the document from the actual readiness and release of the product.

The standard does not promise to eliminate every decision that may arise during development. It requires known decisions to be made in advance, uncertainty to be identified, and a controlled process for making new decisions to be established.

## 0.3. What the Standard Does Not Do

TECT-TZ 2.0:

- does not define business strategy or product value on behalf of the Product Owner;
- does not approve delivery scope on behalf of an authorized owner;
- does not prescribe one architecture or technology stack for all software products;
- does not require every conceivable software capability to be included in every delivery;
- does not replace architecture records, API contracts, threat models, test plans, or operational instructions when their complexity requires separate governance;
- is not a coding standard or user guide;
- does not certify compliance with laws, licenses, or external standards without a separate assessment;
- does not prove that an implemented product works merely because its DTS has been approved;
- does not permit AI to independently approve requirements, scope, architecture, metrics, or risks.

## 0.4. Core Application Principle

The process follows this sequence: **sources → analysis → decisions and scope → requirements → architecture and technical design → specification → verification → delivery evidence**. Identifiers and relationships must be preserved between stages. If a required decision is missing at a transition, it is recorded as an open question and the relevant part of the result receives a restricted status.

## 0.5. Standard Application Statuses

- **Skeleton** — a structure without complete normative content.
- **Draft** — a substantive working edition.
- **In Review** — an edition submitted for formal review.
- **Approved** — an edition approved by an authorized owner after blocking findings have been closed.
- **Published** — an approved edition released as the current applicable version.
- **Superseded** — replaced by a newer edition.
- **Archived** — retained for historical purposes and not used as the current edition.

Transition to Approved requires an appointed standard owner, independent review, closure of critical findings, and a recorded approval. A complete text alone does not imply Approved status.

---

# 1. Purpose and Scope

## 1.1. Purpose

This standard is intended to improve the quality of engineering technical specifications and reduce the risk that developers will have to independently determine undocumented behavior, architecture rules, or acceptance criteria.

It establishes a common methodology for projects whose source materials may include large requirement sets, concepts, architecture documents, roadmaps, decision records, contracts, user materials, and historical editions.

## 1.2. Scope of Application

The standard applies to:

- development of a new software product;
- development of a new system or subsystem;
- an individual feature delivery;
- a material change to an existing product;
- integration with an external system;
- data or platform migration;
- replacement or decommissioning of a component;
- technical-debt remediation when it affects architecture or operational obligations;
- research work when its output is a verifiable technical specification or a decision about further design.

## 1.3. Types of Work and Deliveries

For each application of the DTS, the type of work must be stated: **New Product, New System, Feature Delivery, Enhancement, Integration, Migration, Replacement, Decommissioning, Technical Remediation**, or **Research/Prototype**. The type determines the verification profile but does not replace a specific scope statement.

A research prototype must not automatically be treated as a production delivery. Its experiment objective, hypothesis, constraints, permitted data, success criterion, and prohibition or limitation on operational use must be defined.

## 1.4. Exceptions and Limits of Application

The standard permits omission of a subject-matter section only when its non-applicability and rationale are recorded. An exception must follow logically from the delivery scope or system characteristics; it must not be used to conceal unfinished work.

If a project is subject to contractual, industry, or legal requirements, applicable obligations must be included in the source register and reviewed by a responsible specialist. TECT-TZ does not replace legal or industry-specific expertise.

## 1.5. Relationship to External Standards

External standards, guidelines, and industry practices are used in one of three ways:

1. **Mandatory external source** — applicability is established by a contract, law, organizational policy, or approved project decision.
2. **Methodological source** — used as guidance but does not automatically create obligations.
3. **Reference source** — helps investigate a topic and is not itself a compliance criterion.

The DTS must state the exact title, publisher, edition/date, and applicable scope of each external source used. A statement such as “complies with ISO/IEC/IEEE/OWASP/WCAG” must not be made merely because the document links to that source. Compliance requires a separate requirements matrix and verification evidence.

---

# 2. Document System Architecture

## 2.1. Position of the Technical Specification in the Product Lifecycle

The technical specification is the controlled engineering baseline for a particular delivery. It is based on approved objectives and product obligations, is linked to architecture decisions and contracts, and serves as the basis for implementation decomposition and verification.

## 2.2. Documentation Levels

| Level | Artifact | Purpose | Does Not Replace |
|---|---|---|---|
| 0 | Product/Business Charter | Why the product exists and what value it is intended to create | Behavioral specification |
| 1 | Product Requirements Baseline | Product-wide obligations, invariants, and business rules | DTS for an individual delivery |
| 2 | Architecture Baseline | System context, architecture principles, and decisions | Functional requirements for a delivery |
| 3 | Delivery Technical Specification | What is in the delivery, how it must work, and how it is verified | Actual build/release inventory |
| 4 | Engineering Artifacts | Contracts, ADRs, data models, work items, test plans, and operational procedures | Approved product scope |
| 5 | Verification & Release Evidence | Test, build, verification, and release results | Requirements or decisions retroactively |

The levels represent logical authority and relationships between artifacts, not a mandatory folder or repository structure. In a small project, several content types may reside in one file, provided their boundaries and statuses are not conflated.

## 2.3. Types of Engineering Documents

| Document | Purpose | When to Separate It |
|---|---|---|
| PRD / Product Requirements | Objectives, users, value, and product requirements | For a product or major product area |
| Functional Specification | Scenarios and expected functional behavior | When the functional model is extensive or approved independently |
| Technical Specification / DTS | Implementation specification for a bounded delivery | For each delivery requiring approval, except very small changes covered by an equivalent record |
| Architecture Specification | Components, boundaries, interactions, and quality attributes | For an architecturally significant system |
| ADR | A significant architecture decision | When a decision materially affects structure, quality, or is difficult to reverse |
| API / Interface Contract | Formal interaction schemas and rules | When a stable internal or external interface exists |
| Data Specification | Entities, models, ownership, lifecycle, and migrations | For complex or critical data |
| Security/Threat Model | Assets, trust boundaries, threats, and controls | Based on risk and the nature of data/operations |
| Test Specification | Verification strategy and test suites | When the test plan requires separate governance |
| Operations Specification | Monitoring, support, operations, and recovery | For systems handed over to operations |
| Release Record | Actual contents and status of a release | For each released version |

## 2.4. Separation of Document Responsibilities

The primary DTS must contain all information required to understand the delivery, together with references to external artifacts that form part of its controlled documentation set. A reference must not conceal a critical decision: the referenced document, its version, status, and owner must be accessible to the reader.

When a document refers to a separate contract or ADR, the DTS records its identifier, version, status, and applicable parts. If the required artifact does not exist, that is an open question, not an implied decision.

## 2.5. Hierarchy and Conflict Resolution

A mechanical rule that “the higher-level document always wins” must not be applied. The status, owner, scope, effective date, and supersession relationship of the documents must first be established.

When a conflict occurs, the assignee must:

1. record the exact relevant passages from both sources;
2. determine whether they concern the same entity, version, and scope;
3. check whether an explicit superseding decision exists;
4. identify the owners of the conflicting obligations;
5. register the question and its impact;
6. refrain from choosing an option independently unless that authority has been delegated.

The precedence decision must be documented and, where necessary, result in a change to the source baseline.

## 2.6. Related Artifacts

Each related artifact must have a stable identifier, version or immutable revision, owner, status, and link. References to isolated page numbers without a source identifier are insufficient.

---

# 3. Terms and Definitions

| Term | Definition |
|---|---|
| Product | A software system or set of components created for defined users and objectives |
| System | A set of interacting components within an established boundary |
| Subsystem | A part of a system with defined responsibilities and interfaces |
| Delivery | An agreed scope of work and capabilities intended to produce a distinct result or release |
| Release | A product or component version formally made available to users or an operational environment |
| Technical Specification (DTS) | A controlled specification for one delivery boundary, describing obligations, technical decisions, and verification methods |
| Source | A document, record, contract, decision, or other material used as a basis for analysis |
| Source of Truth | The designated canonical location that owns the authoritative state of particular data or decisions |
| Requirement | A verifiable obligation or constraint imposed on a system, component, process, or role |
| Functional Requirement | A requirement for an observable function or system behavior |
| Non-Functional Requirement | A requirement for a system quality attribute, constraint, or property |
| Business Rule | A domain rule that constrains permissible decisions or operations |
| Constraint | A condition that narrows the space of permissible solutions or implementations |
| Assumption | A temporary proposition adopted for analysis when confirmation is insufficient |
| Proposal | A solution or requirement formulated by an engineer/analyst and awaiting approval by an authorized party |
| Derived Requirement | A requirement logically obtained from approved requirements or decisions, with the derivation explained |
| Open Question | An unresolved uncertainty with an owner, impact, and closure method |
| Architecture Decision Record (ADR) | A record of a significant choice, its context, alternatives, consequences, and status |
| Contract | A formal description of an interface, schema, permitted operations, and error model between parties |
| Actor | A user, role, system, or external entity interacting with the system under consideration |
| State | A stable or behaviorally significant representation of the current condition of an object/process |
| Transition | A permitted state change under defined conditions and inputs |
| Verification | Checking that an implementation conforms to established requirements and specifications |
| Validation | Checking that the chosen solution is suitable for the goals and needs of users/the customer |
| Acceptance Criterion | A verifiable condition required to accept a requirement or delivery |
| Evidence | A retained result of testing, inspection, measurement, analysis, or approval |
| Traceability | Controlled links between sources, requirements, decisions, implementation, tests, and evidence |
| Trust Boundary | A boundary across which authority, trust level, or data-handling rules change |
| Non-Applicability | The justified absence of a requirement subject within the delivery boundary, not the absence of information about it |
| Ready for Implementation | A specification state in which blocking decisions have been made, requirements are verifiable, and the team can begin implementation within the agreed scope |

## 3.1. Requirements Engineering Terms

**Atomicity** means that a requirement expresses one primary obligation. Multiple checks of one obligation are permitted; multiple independent obligations in one record are not.

**Requirements coverage** means that sufficient links and checks exist for each obligation. The number of tests alone is not a measure of coverage.

**Completeness** applies to a defined boundary and risk profile. It does not mean describing every conceivable capability of a software product.

## 3.2. Requirement Provenance

- **SOURCE** — directly supported by an applicable source.
- **DERIVED** — derived from other approved obligations; the derivation chain is stated.
- **PROPOSED** — proposed by an analyst, architect, or AI; awaiting approval.
- **ASSUMPTION** — a temporary assumption adopted for analysis; it has an owner and a verification method.
- **OPEN** — an unresolved question that must not be presented as an obligation.

Provenance and source authority are different properties. SOURCE does not automatically mean that a source is current, correct, or approved.

## 3.3. Object Statuses

Document status, requirement status, scope inclusion, implementation status, and verification status must be managed separately. A single generic “done” status must not be applied to all these entities.

## 3.4. Terminology Management

The DTS must contain a glossary for terms that affect the meaning of requirements. A term must not have two meanings within one specification. If a source term is ambiguous, the ambiguity must be recorded rather than concealed by an unspoken choice.

---

# 4. Normative Language

## 4.1. Normative Terms

- **MUST** — a mandatory provision. Non-compliance blocks the relevant quality gate unless an approved exception explicitly provides otherwise. The words “shall” and “is required to” have the same meaning when used normatively in this standard.
- **MUST NOT** — a prohibited action or condition. The phrases “shall not” and “is prohibited” have the same meaning when used normatively.
- **SHOULD** — a recommended provision. Deviation is permitted when the rationale and decision owner are recorded.
- **SHOULD NOT** — an action that is not recommended; deviation requires justification.
- **MAY** — a permitted option that is not mandatory for every project.

Words such as “desirable,” “where possible,” “generally,” “quick,” “reliable,” and similar expressions do not create a verifiable obligation by themselves.

## 4.2. Normative Provisions and Explanations

Normative provisions of this standard are identified by stable section and subsection numbering (for example, `TECT-TZ §10.2`). If a provision is moved to a separate machine-readable register, it must additionally receive a unique ID in the format `TECT-TZ-REQ-NNN`; reusing an ID with a new meaning is prohibited. Explanations and examples must not use normative language unless they are intended to create an obligation.

## 4.3. Requirement Wording Rules

A requirement must identify the applicable subject, mandatory behavior or constraint, and conditions of applicability. For requirements that change state, the precondition, input/event, expected change, postcondition, and material failure behavior must be specified.

A requirement must not use a subjective assessment as its sole criterion. If an attribute is measured numerically, the unit of measurement, method, environment/test setup, workload profile or conditions, and source of the target value must be stated.

## 4.4. Language and Translations

The normative text of a DTS must be written in the language stated in its document profile. Identifiers, contract names, and entity names must remain unchanged. An unofficial translation must be marked as such; in case of discrepancy, the approved normative language version governs.

## 4.5. Examples

Examples, pseudocode, commands, and configurations must be labeled `EXAMPLE`, `ILLUSTRATION`, or `UNVERIFIED`. An unverified example is not a contract, acceptance criterion, or authorization to execute.

---

# 5. Fundamental Engineering Principles

## 5.1. Single Source of Truth

An owner and canonical source of truth must be assigned to each governed entity. Derived representations and caches must be identified separately. If one entity is editable in multiple locations, a conflict-resolution and synchronization rule must be defined.

## 5.2. Separation of Concerns

Business objectives, product obligations, functional behavior, architecture decisions, implementation details, and verification evidence must remain distinguishable. They may be stored in one set of files, but their authority and lifecycles must not be conflated.

## 5.3. Evidence-Based Provenance

Every mandatory DTS requirement must have a source or an approved decision. A derived requirement must include references to the source obligations and a concise derivation rationale. A proposal or assumption must not be silently relabeled as SOURCE.

## 5.4. Bounded Delivery

One DTS describes one agreed delivery boundary. A large product must be decomposed into deliveries, systems, or subsystems. The boundary is stated in terms of outcomes, components, actors, platforms, scenarios, and constraints, not merely a feature name.

## 5.5. Atomicity and Verifiability

Every mandatory requirement must be worded so that compliance or non-compliance can be determined. One requirement may need multiple tests. One test may verify multiple requirements if the evidence for each requirement remains distinguishable.

## 5.6. Security and Privacy by Design

Security analysis begins by identifying data, actors, trust boundaries, and hazardous operations. Risks are considered during architecture selection, implementation, verification, and release; the threat model is updated when material changes occur.

## 5.7. Change Control

A change to a requirement, scope, architecture, or contract must trigger impact analysis and updates to dependent artifacts. History must not be rewritten retroactively.

## 5.8. Adaptation to Product Type and Risk

The level of detail is determined by system purpose, product type, criticality, data, external dependencies, threats, and operational context. Adaptability does not permit mandatory applicability checks to be ignored.

## 5.9. Minimum Sufficiency

The document must contain enough information for implementation and verification without duplicating complete related specifications. Each externalized material item must have a reference, version, status, owner, and relationship to the DTS.

## 5.10. No False Completeness

Page count, number of requirements, number of tests, or number of completed forms is not independent evidence of quality. Completeness is demonstrated through coverage of applicable domains, absence of blocking gaps, traceability, and expert review.

---

# 6. Roles and Responsibilities

## 6.1. Role Model

| Role | Primary Responsibility |
|---|---|
| Product Owner | Objectives, value, priorities, scope, and product decisions |
| Business Analyst | Needs analysis, processes, business rules, and functional requirements |
| Solution/System Architect | Architecture model, components, decisions, constraints, and trade-offs |
| Tech Lead | Feasibility, technical decomposition, and engineering consistency |
| UX/UI Specialist | User scenarios, information architecture, interface states, and accessibility |
| Data Owner / Data Architect | Data ownership, schemas, lifecycle, and migrations |
| Security / Privacy Specialist | Threat model, controls, privacy, and residual risks |
| QA / Test Architect | Verification, test strategy, coverage, and evidence |
| DevOps / SRE / Operations | Build, deployment, observability, support, and recovery |
| Release Owner | Actual readiness and release record |
| Independent Reviewer | Independent review of DTS quality and evidence |
| Standard Owner | Governance of TECT-TZ itself, its versions, and interpretations |

## 6.2. Decision Accountability

Each project must appoint a DTS owner. Owners must be assigned for critical dependencies. Product Owner or an explicitly authorized person makes decisions about business objectives and scope. The designated architecture role approves architecture decisions. QA or an authorized test role confirms the adequacy of verification. Security decisions and acceptance of residual risk require participation by an authorized security role.

## 6.3. Responsibility Matrix

R — performs the work; A — ultimately accountable; C — consulted; I — informed. The matrix must be tailored and approved for each project.

| Activity | Product Owner | Analyst | Architect | Tech Lead | Security | QA | Operations |
|---|---|---|---|---|---|---|---|
| Objectives and value | A/R | C | I | I | I | I | I |
| Source analysis | A | R | C | C | C | C | C |
| Scope | A/R | C | C | C | C | C | C |
| Functional requirements | A | R | C | C | C | C | I |
| Architecture decisions | C | C | A/R | R | C | C | C |
| Security | C | I | R | C | A/R | C | C |
| Verification plan | C | C | C | C | C | A/R | C |
| Operations and recovery | C | I | C | C | C | C | A/R |
| Actual release | A (value acceptance) | I | C | R | C | R | A/R for release |

## 6.4. Combining Roles

In a small team, one specialist may perform multiple roles. However, the author of a critical decision must not be its sole independent reviewer. If independent review is objectively impossible, this must be recorded as a limitation and accepted by the risk owner; the compromise must not be represented as independent review.

## 6.5. Owners of External Dependencies

For every external dependency required for the delivery to operate, the owner, escalation channel, interface, version/compatibility range, availability, trust level, constraints, failure behavior, and verification method must be specified. An unassigned owner may be tolerated in a preliminary draft, but a critical dependency without an owner blocks Ready for Implementation.


# 7. Source Document Management

## 7.1. Source Types

Sources include approved requirements, PRDs, architecture documents, ADRs, interface and data contracts, decision records, user materials, roadmaps, analytical reports, normative documents, information about the existing implementation, and historical editions.

## 7.2. Source Register

Each source must have a record with the following fields:

| Field | Requirement |
|---|---|
| Source ID | Unique, stable identifier |
| Title and Type | Purpose and class of material |
| Version / Revision | Version at the time of analysis or immutable identifier |
| Date | Publication/approval date, if known |
| Owner | Person or role responsible for the content |
| Status | Draft, Approved, Superseded, Archived, Unknown, etc. |
| Authority | Mandatory, primary, supporting, or historical source within the defined scope |
| Scope | Product, system, version, delivery, or topic |
| Reference | Path, URL, or repository address |
| Limitations | Missing content, inaccessible appendices, uncertain currency, etc. |
| Analysis Date | When the source was actually reviewed |

## 7.3. Authority and Currency

Authority is determined by approval status, owner, scope, supersession relationship, and the issuer's authority. Date alone does not prove that a newer material has precedence. If no clear precedence policy exists, the conflict must be referred to the decision owner.

## 7.4. Archived and Superseded Documents

Archived documents may be used to understand history and the reasons for previous decisions. They must not automatically create current obligations. If a historical obligation is confirmed by a current source, the DTS must reference the current basis, not only the archive.

## 7.5. Incomplete and Inaccessible Sources

If an appendix, page, figure, table, link, or embedded contract is missing, this must be recorded in the register. An incomplete source must not be treated as fully analyzed. A requirement whose meaning depends on an inaccessible part must be marked unconfirmed and may block approval.

## 7.6. Citations and Locators

Every SOURCE requirement must have a stable reference: source requirement ID, section, clause, table, page, or exact locator. For PDFs, both the printed page number and the file page number should be specified where they differ. For web sources, the URL and access date must be retained. Quotations must be limited to what is necessary; a concise paraphrase with an exact reference is preferred.

---

# 8. Source Documentation Analysis

## 8.1. Intake and Inventory

Analysis begins by registering all received files and recording the source set. The assignee checks readability, versions, number of pages/sections, appendices, and embedded materials. A file with an unknown status must not be declared approved.

## 8.2. Content Extraction

Text, tables, diagrams, figures, captions, footnotes, and links are extracted. Visual content must be inspected when it carries meaning not conveyed by text extraction. If recognition quality is poor or a diagram is ambiguous, the limitation is recorded rather than reconstructing the content by guesswork.

## 8.3. Information Classification

Each meaningful passage is assigned to one or more classes:

- objective or business outcome;
- product obligation;
- functional behavior;
- business rule;
- architecture decision;
- technical constraint;
- contract or schema;
- quality attribute;
- risk or threat;
- roadmap item/idea;
- historical information;
- assumption;
- open question;
- actual implementation status.

A passage may contain several distinct statements; they should be separated while preserving context and locator.

## 8.4. Context Preservation

Conditions, exceptions, negations, references to definitions, version constraints, and scope of applicability must be preserved during extraction. A conditional statement must not be turned into an unconditional one, nor a recommendation into an obligation.

## 8.5. Deduplication

Passages that sound alike must not be merged automatically. Before merging, the subject, context, version, applicability condition, object, and expected outcome must be checked. Repeated references may point to one requirement, but distinct obligations retain separate IDs.

## 8.6. Intermediate Analysis Model

Before the DTS is written, an intermediate model must be prepared containing: the source register; extracted statements; candidate requirements; decisions; assumptions; risks; conflicts; gaps; proposed boundaries; and relationships among them. This model is working analysis material, not an independently approved DTS.

## 8.7. Source Analysis Completeness Check

Before moving to design, all listed sources, attachments, and appendices must be checked. Each file receives an analysis status: Complete, Partial, Not Readable, Not Relevant, or Pending. Not Relevant requires a brief rationale. Unreviewed material must not silently disappear from the source set.

---

# 9. Conflicts and Open Questions

## 9.1. Conflict Classification

Conflicts may be terminological, logical, version-related, functional, architectural, contractual, priority-related, operational, or cross-document. Gaps, unsupported claims, infeasible combinations of constraints, and unclear decision authority must also be recorded.

## 9.2. Conflict Detection

Both direct incompatible statements and indirect conflicts must be checked: a function is permitted in one place and excluded in another; an API uses different schemas; a role has incompatible permissions; one source requires writing while another permits read-only access; or a metric does not match the stated objective.

## 9.3. Conflict Resolution

A conflict may be closed only by one of the following outcomes: confirming one provision as current; adopting a new decision; changing one or more sources; separating scopes of applicability; or excluding the conflict from the delivery boundary with an explicit rationale. Silent selection by a model or assignee is prohibited.

## 9.4. Open Questions

A question record must include: ID, wording, basis, affected requirements/components, options, consequences of each option, decision owner, required closure date or event, blocking status, and method of confirming the decision.

If the owner is unknown, `Unassigned` is recorded; this does not close the question. For a blocking question, the absence of an owner blocks Ready for Implementation.

## 9.5. Unknown and Missing Information

Unknown information must not be filled with a conventional default without a basis. The assignee may propose an option, but it must be marked Proposed and requires a decision. If the uncertainty does not affect implementation within the current boundary, it may remain non-blocking when it has an owner and a due date or review event.

## 9.6. Blocking and Non-Blocking Questions

A question blocks DTS approval if it affects scope, material behavior, security, source of truth, a contract, migration, a critical dependency, or acceptance criteria. A question may be non-blocking if its resolution does not change delivery obligations and a safe, agreed interim mode exists.

---

# 10. Delivery Scope Definition

## 10.1. Scope Definition Principles

The boundary must be specific and verifiable. It may be defined by a system, subsystem, feature release, migration, or individual integration. The phrase “the entire product” is acceptable only when the product is sufficiently small and all of its components and obligations are listed.

## 10.2. Scope Owner

The scope is approved by the Product Owner or another explicitly authorized owner. Analysts and AI may propose options, explain consequences, and identify dependencies, but must not select the final scope without delegated authority.

If the boundary has not been defined, the result is a preliminary Scope Proposal and a register of questions. Uncertainty must not be automatically replaced by an arbitrarily selected narrow MVP.

## 10.3. Included Capabilities

For each scope item, specify its ID/name, outcome for the user or system, scenarios, affected components, platforms, dependencies, completion criteria, and related requirements. Including one screen does not mean that the entire associated capability is included.

## 10.4. Excluded Capabilities and Statuses

The following statuses have different meanings:

- **Out of Scope** — not included in this DTS boundary and not to be implemented in this delivery.
- **Deferred** — recognized as potentially needed for future work but excluded from the current delivery; implementation now is prohibited.
- **Unsupported** — the system or delivery does not support a specific mode, platform, or operation.
- **Not Applicable** — the subject of the requirement is objectively absent from this system/delivery boundary.
- **Restricted Operation** — the capability is included, but a specific operation is permitted only under defined conditions or is prohibited.
- **Unknown / Not Assessed** — applicability or support has not yet been established; this means neither supported nor not applicable.

Excluding a capability from scope does not automatically create an obligation to display a refusal or provide an interface for that capability. A refusal is specified only if the operation is actually available or the system is required to detect the relevant scenario.

## 10.5. Dependencies and Preconditions

For every critical dependency, specify the provider/owner, interface, version, availability, trust level, constraints, behavior when unavailable, and verification method. A dependency without an owner may remain in a preliminary design, but blocks approval when its impact is critical.

## 10.6. Scope Readiness Criteria

Scope Ready means that:

1. the observable delivery outcome is stated;
2. included and excluded items are defined;
3. a scope owner is appointed;
4. primary actors and affected components are identified;
5. critical dependencies are identified;
6. conflicts affecting scope are resolved;
7. delivery completion criteria are clear;
8. residual uncertainties are registered and classified.

## 10.7. Scope Changes

After scope approval, any addition, removal, or material change to a scope item must be documented through a change request. Additional behavior must not be included “during implementation” without impact analysis and recording it in a new baseline version.

---

# 11. Requirements Engineering

## 11.1. Requirement Types

| Code | Type | Content |
|---|---|---|
| FR | Functional Requirement | Behavior or function |
| BR | Business Rule | Domain rule |
| AR | Architecture Requirement | Architecture constraint/obligation |
| TR | Technical Requirement | Technical implementation condition |
| DR | Data Requirement | Data and its lifecycle |
| IR | Interface Requirement | Contract or interaction |
| NFR | Quality Requirement | Quality attribute |
| SEC | Security Requirement | Security obligation |
| PRIV | Privacy Requirement | Privacy and personal data |
| OPS | Operations Requirement | Operations and support |
| CMP | Compatibility Requirement | Compatibility |
| REL | Release Requirement | Build, deployment, migration, and release |

Codes help classify requirements but do not replace semantic review.

## 11.2. Requirement Provenance

Each DTS requirement has provenance: SOURCE, DERIVED, or APPROVED PROPOSAL. ASSUMPTION is not an approved obligation. OPEN is kept in the question register and is not presented as an implementation requirement.

For DERIVED, the derivation must be stated: which approved provisions it follows from and why it is necessary to fulfill the original obligation. For APPROVED PROPOSAL, the approval record and decision owner must be retained.

## 11.3. Atomicity

A requirement must contain one independent obligation. If a statement contains several actions that can be accepted or rejected independently, it must be split. Several technical details may be combined when they describe one indivisible outcome and share a common verification criterion.

## 11.4. Requirement Structure

Mandatory fields: ID, title, obligation statement, type, owner, provenance, scope status, requirement status, and verification method. Conditional fields: rationale, priority, preconditions, inputs, outcome, states, errors, constraints, related ADRs, components, work items, and tests.

The statement must answer: who/what is required to act; under what condition; what behavior or constraint is mandatory; and what observable result demonstrates compliance.

## 11.5. Wording Quality

A requirement must be necessary, unambiguous, feasible, verifiable, consistent with related provisions, scoped, and traceable. Vague subjective criteria without an assessment method are prohibited. The word “supports” must not be used without defining the specific variants, ranges, and confirmation criteria.

## 11.6. Priority and Criticality

Business priority and failure criticality must be managed separately. MoSCoW, ranking, or another agreed method may be used for priority. Risk records probability, impact, owner, and mitigations. A single numeric rating that mixes value, risk, and urgency must not be used without a documented method.

## 11.7. Requirement Dependencies

The following relationships may be used: `parent/child`, `derives-from`, `refines`, `depends-on`, `conflicts-with`, `implements`, `verifies`, and `supersedes`. A relationship must not be ambiguous: its direction and meaning must be specified. Cyclic dependencies must be detected and reviewed.

## 11.8. Requirement Statuses

- Draft — prepared but not approved.
- In Review — under review.
- Approved — approved by the owner.
- Rejected — rejected with a rationale.
- Superseded — replaced by another requirement.
- Withdrawn — removed without replacement, with an explanation.

Implementation status and test result are not requirement statuses and must be managed separately.

## 11.9. Requirement Completeness Check

For each applicable requirement, check: subject; trigger/condition; expected behavior; inputs/outputs where needed; before/after state; constraints; material negative scenarios; dependencies; owner; source or justified derivation; and verification method. Non-applicable fields must be justified rather than mechanically filled with “not applicable.”

## 11.10. Negative and Alternative Scenarios

For each significant operation, consider the successful scenario, invalid inputs, insufficient permissions, state/version conflict, dependency unavailability, cancellation, retry, partial execution, and recovery to the extent applicable.

---

# 12. Architecture and Technical Design

## 12.1. Required Architecture Depth

The level of detail is determined by complexity, risk, number of components, data characteristics, integrations, and the cost of changing decisions. A small feature may have a concise architecture description. A new distributed system requires explicit component, data, security, and deployment models.

Architecture must not be considered complete merely because technologies are listed or visual diagrams have been created.

## 12.2. System Context

For a material system, describe its boundary, actors, external systems, primary scenarios, trusted and untrusted participants, and main data and control flows. A context diagram must be explained and does not replace textual requirements.

## 12.3. Component Architecture

For each material component, specify its purpose, responsibility, inputs/outputs, owner, dependencies, state/data, errors, trust boundaries, and method for verifying interactions. A component must not have an undefined area of responsibility such as “handles everything else.”

## 12.4. Architecture Decision Records (ADRs)

An ADR must be created for decisions that materially affect structure, key quality attributes, security, compatibility, cost, or are difficult to reverse. An ADR contains context, decision drivers, options, decision, rationale, consequences, trade-offs, confidence, status, owner, and links.

ADR statuses: Proposed, Accepted, Rejected, Superseded, Deprecated. An accepted decision must not be rewritten retroactively; a change is documented in a new record linked to the previous one.

## 12.5. Data and Control Flows

For material scenarios, describe the interaction sequence, transferred data, initiator, recipient, synchronous/asynchronous behavior, error handling, and timeouts where applicable. Data flows must be diagrammed for external boundaries and sensitive data.

## 12.6. State Models

If behavior depends on the state of an object or process, define permitted states, events, preconditions, transitions, terminal states, invalid transitions, concurrent changes, and recovery. A complex lifecycle must not be described only as a list of screens.

## 12.7. Architecture Constraints

Record mandatory platforms, OS constraints, runtime environments, network conditions, enterprise policies, regulatory constraints, and external service limitations. The source of each constraint must be stated.

## 12.8. Technology Decisions

A technology is mandatory only when supported by an approved decision, existing architecture, contract, compatibility constraint, or owner decision. If the choice is delegated to the team, the DTS describes required properties and selection criteria rather than inventing a specific library.

For rapidly changing tools, versions must be specified in one controlled location — a compatibility matrix, manifest, or release baseline. A general statement must not freeze an arbitrary version indefinitely.

## 12.9. Alternatives and Trade-Offs

For a significant choice, document the actual alternatives considered, reasons for selection and rejection, and impact on performance, reliability, security, supportability, cost, and migration complexity. It is not necessary to list obviously unsuitable options for formality.

## 12.10. Component and Technology Contracts

For each component boundary, define permitted invocation methods, data formats, errors, versions, authorization, timeouts, retries, idempotency, and compatibility where applicable. Undefined “other” fields or open enum lists are permitted only when a formal extension rule exists.

---

# 13. Product Functional Completeness Assessment

## 13.1. Purpose of the Completeness Assessment

The functional completeness assessment determines whether typical product areas have been considered and whether critically necessary capabilities have been overlooked. It does not require every identified function to be included in the current delivery.

Two separate results must exist:

- **Product Completeness Assessment** — assessment of the product as a whole;
- **Delivery Scope Assessment** — assessment of the completeness of a specific delivery.

## 13.2. General Catalog of Functional Domains

Depending on the product, consider: user profiles; identity and access; roles and permissions; configuration; localization; search and navigation; create/read/update/delete operations; import and export; save and backup; notifications; history and audit; help; accessibility; diagnostics; updates; integrations; extensions; compatibility; session management; crash recovery; administration; feedback and support.

This is an assessment catalog, not a mandatory list of features. For each area, record a decision: In Product, In Current Delivery, Deferred, Not Applicable, Unsupported, or Not Assessed.

## 13.3. Software Product Type Profiles

Profiles activate product-specific questions. A project may have multiple profiles.

| Profile | Mandatory Topics to Consider |
|---|---|
| Web Application | Browsers, web sessions, routing, APIs, client/server state, accessibility, browser security |
| Desktop Application | File system, OS permissions, processes, local data, updates, crash recovery, signing, installation |
| Mobile Application | OS versions, device permissions, offline/online behavior, background processes, push notifications, battery and network constraints |
| Backend / Cloud | APIs, queues, load, scaling, availability, monitoring, backup, configuration |
| Library / SDK | Public API, compatibility, semantic versioning, documentation, dependencies, supported environments |
| AI / Data System | Data provenance, data quality, model evaluation, drift, input security, human oversight, explainability where required |
| Distributed System | Network failures, consistency, retries, idempotency, queues, distributed tracing |

A profile is not an architecture template and does not prescribe a technology stack.

## 13.4. Applicability Matrix

- **Mandatory** — required for every DTS.
- **Conditional** — applies when the relevant function, data, or component exists.
- **Risk-driven** — depth depends on criticality, impact, and threats.
- **Optional** — applied at the owner's discretion without affecting baseline completeness.
- **Not Applicable** — the subject is absent from the system/delivery for a justified reason.
- **Not Assessed** — the area has not yet been investigated; this is not a successful result.

For every Conditional/Risk-driven area, record the applicability rationale and decision. Not Assessed blocks Ready for Implementation when the area may be critical.

## 13.5. Detection of Typical Omissions

The assessment uses the product profile, user scenarios, sources, architecture model, and risk. Typical functions are prompts for analysis, not grounds for imposing a capability without a confirmed need.

## 13.6. Completeness Assessment Result

The report contains the list of domains, applicability, decision status, links to requirements/documents, gaps, risks, owner decisions, and blocking status. The assessment must not be reduced to a percentage of completed items; critical omissions cannot be offset by high scores in secondary areas.

---

# 14. Non-Functional Requirements and Quality

## 14.1. General Rules

Non-functional requirements describe measurable quality attributes or verifiable constraints. For each applicable domain, define the objective, conditions, verification method, evidence, and owner of the target value.

Not every attribute requires a numeric threshold. Some requirements are verified by a discrete outcome, such as authorization being required for an administrative operation or cross-tenant data reads being impossible.

## 14.2. Performance

Where applicable, describe response time, throughput, concurrency, data volume, operation frequency, workload profile, hardware/cloud environment, warm-up, caching, and acceptable error rate. Metrics such as p50/p95/p99 are selected according to the use case, not automatically.

## 14.3. Reliability and Availability

Record business-critical scenarios, acceptable degradation modes, availability, failure handling, retries, timeouts, circuit breaking, redundancy, and recovery. Where RTO/RPO apply, they must have an owner, rationale, scope, and verification method.

## 14.4. Scalability

Define expected growth in users, load, data volume, and geography, as well as scaling constraints. “Scalability” must not be required without a growth scenario and sufficiency criterion.

## 14.5. Maintainability and Supportability

Consider modularity, readability, testability, diagnosability, dependency updates, migrations, technical debt, documentation, and backward-compatibility boundaries. Specific code-quality metrics are established only when they are measurable and needed by the project.

## 14.6. Compatibility and Portability

Specify target operating systems, browsers, devices, runtime versions, CPU architectures, data formats, and external products. Support status must be confirmed by a test matrix. Environment detection does not mean support.

## 14.7. Accessibility and Usability

Describe critical user tasks, error scenarios, keyboard operation, element semantics, contrast, and other applicable accessibility criteria. If the project claims WCAG or other conformance, the exact edition, level, and verification evidence must be specified.

## 14.8. Interoperability

Describe formats, protocols, contract versions, authentication, compatibility, rate limits, error handling, retries, and behavior on version mismatch.

## 14.9. Observability

Define required logs, metrics, traces, audit events, correlation IDs, detail levels, masking rules, retention, and alerts. Secrets and sensitive data must not be placed in diagnostic artifacts without a specifically approved basis and controls.

## 14.10. Cost and Resource Efficiency

Where applicable, record major cost drivers, limits, accounting units, workload scenarios, and budget owner. A statement about acceptable cost must reference a calculation or owner decision.

## 14.11. Sustainability and Environmental Aspects

For systems with material resource or infrastructure impact, consider compute efficiency, storage, data transfer, and unnecessary load. This is a risk-driven area, not a universal quantitative obligation for every small feature.

## 14.12. Verification of Non-Functional Requirements

A test must specify the environment, configuration, data volume and type, workload, duration/number of repetitions, measured metric, criterion, and method of recording the result. A threshold must not be derived from a random example or the author's personal preference.

---

# 15. Security and Privacy

## 15.1. Applicability and Risk Assessment

Every project must conduct an initial security and privacy review. The depth of assessment depends on data types, external exposure, privileges, criticality, integrations, and potential harm. The absence of a separate chapter does not mean security was considered unnecessary.

## 15.2. Threat Model

For material systems, identify assets, actors, trust boundaries, attack surfaces, data flows, abuse cases, threats, mitigations, and residual risk. A data-flow diagram should show external entities, processes, data stores, and channels.

## 15.3. Identification and Authentication

Define subject identities, authentication methods, credential lifecycle, sessions, access recovery, and abuse protection. Requirements depend on the product model and threat context.

## 15.4. Authorization and Access Control

Describe roles, permitted actions, contextual restrictions, least privilege, separation of duties, and behavior when permission is absent or expired. An operation executor must not expand its own privileges.

## 15.5. Data and Secrets

Record data classification, permitted storage locations, encryption where required, key management, rotation, masking, export, and deletion. Secrets must not be placed in source examples, logs, reports, project metadata, or source code. Documentation specifies how to reference a secret, not its value.

## 15.6. Untrusted Input and Execution

Identify sources of untrusted content, processing boundaries, validation, isolation, prohibited calls, and execution restrictions. Project analysis must not silently execute project scripts. Launching an external command requires an explicit action/authorization, validated arguments, and defined side effects.

## 15.7. Security Audit and Logging

Define events subject to audit, integrity, access, retention, and leak protection. Logs must be sufficient for investigation but must not disclose secrets or excessive personal data.

## 15.8. Privacy and Personal Data Lifecycle

Describe processing purposes and legal basis, data types, minimization, access, retention, transfer, export, deletion, backups, data-subject requests, and applicable legal restrictions. Legal bases and retention periods must be confirmed by a competent owner, not generated by a model.

## 15.9. Security Verification

For applicable risks, assign verification methods: architecture review, threat-model review, static/dynamic analysis, authorization testing, dependency scanning, configuration review, penetration testing, or other methods. Results and residual risk must be documented. An unresolved critical risk blocks release unless a formally permitted decision is made by an authorized risk owner.


# 16. Structure of the Final Technical Specification

## 16.1. General DTS Structure Requirements

The DTS must be a coherent document with one document profile, an explicitly defined boundary, a requirements structure, technical design, verification criteria, and controlled references. Sections may be maintained in separate files when this improves maintainability, but the primary DTS must provide a complete view of the delivery.

Mandatory sections for every DTS are: document profile; purpose and outcome; scope; actors and context; functional obligations; applicable technical and quality constraints; errors and exceptions; verification and acceptance; traceability; risks and open questions; history and approvals. Other sections are applied according to the applicability matrix.

## 16.2. Technical Specification Profile

The profile contains the ID, title, version, status, owner, product/delivery type, date, normative language, baseline sources and their versions, related specifications, approval responsibilities, scope, previous edition, and review status.

## 16.3. Executive Summary and Expected Outcome

A few paragraphs state the problem/need, expected outcome, and observable capability after acceptance. The summary does not replace requirements and must not contain unsupported promises.

## 16.4. Product and Delivery Context

Describe the current system, target users, business context, existing components, constraints, related deliveries, and reason for the work. The actual state of an existing product must be confirmed by an assessment, release record, or other evidence; intended behavior must not be presented as an implemented feature.

## 16.5. Scope: In Scope and Out of Scope

The section contains two explicit lists. For each In Scope item, state the expected outcome and related requirements. For each Out of Scope item, state the reason and correct status: Out of Scope, Deferred, Unsupported, or Not Applicable. An inclusion/exclusion must not be contradicted by a later section.

## 16.6. Actors, Roles, and Permissions

Identify users, system actors, external services, administrative roles, and authorities. For sensitive operations, specify the subject, resource, action, context, required permission, and behavior when access is denied.

## 16.7. Functional Model

Group functional areas by outcomes for users/systems. For each area, describe its purpose, actors, primary scenarios, dependencies, states, and boundary. A list of screens or menus without behavior is not a functional model.

## 16.8. Functional Requirements

Requirements are documented using the records in Appendix B. Each obligation has a stable ID, source/rationale, owner, scope status, and verification method. Only requirements within the approved boundary are included in the DTS.

## 16.9. User and System Workflows

For material processes, specify the trigger, actors, preconditions, sequence, alternative branches, exceptions, side effects, final state, and recovery. Asynchronous or background processes must be described separately from user interaction.

## 16.10. User Interface Specification

If the interface is in scope, document information architecture, navigation, screens/areas, control states, actions, validation, feedback, empty states, errors, responsive behavior, keyboard accessibility, and localization. A mock-up without behavior rules is an illustration, not a complete specification.

## 16.11. System Architecture

Describe context, components, responsibility boundaries, primary interactions, extension points, critical dependencies, and accepted decisions. Diagrams must include captions, legends, and references to requirements/ADRs. If architecture is maintained in a separate document, its ID, version, and status must be recorded.

## 16.12. Data Models

For each entity, specify its meaning, owner, identifier, source of truth, fields/attributes, constraints, lifecycle, states, transitions, relationships, deletion rules, derived data, migrations, and access rights where applicable. For each write operation, define atomicity, version conflicts, and recovery.

## 16.13. Interfaces and Contracts

For APIs, events, file formats, and inter-module interfaces, record the version, parties, inputs, outputs, required/optional fields, permitted values, authentication, authorization, errors, timeouts, retries, idempotency, limits, and compatibility rules. For an external API, state the exact contract version and confirmed source.

## 16.14. Business Rules and Constraints

Business rules must have separate IDs and must not be hidden inside UI descriptions. Specify the condition, rule, exceptions, conflict precedence, owner, and verification method. Technical constraints must be separated from business rules.

## 16.15. Non-Functional Requirements

Include applicable quality requirements with conditions and measurement/verification methods. For every domain not assessed, state its status and rationale.

## 16.16. Security and Privacy

Specify the threat model or a reference to it, assets, trust boundaries, roles, permissions, data protection, secrets, logging, privacy, compensating controls, and residual risks. A detailed model may be maintained as a separate document.

## 16.17. Errors, Exceptions, and Recovery

For each material error class, specify the condition, source, observable outcome, error code/type if available, data changes, safe retry possibility, cancellation, user/operations notification, logging, and recovery. Cancellation must not be conflated with an error; partial success must be explicit.

## 16.18. Platforms and Compatibility

Specify target platforms and confirmed version ranges, constraints, tools, test matrix, and behavior on incompatibility. Support must not be claimed merely because a configuration file or technology was detected.

## 16.19. Build, Deployment, and Operations

For a delivery to be deployed or handed over to operations, describe environments, configuration, secrets, dependencies, build procedures, installation, deployment, monitoring, rollback, support, and owners. Unverified commands and configurations must be labeled as illustrations.

## 16.20. Monitoring and Diagnostics

Define required logs, metrics, traces, audit events, correlation IDs, alerts, severity levels, retention, and sensitive-information restrictions. For a user-facing product, diagnostic mechanisms are specified according to need and risk.

## 16.21. Migration, Upgrade, and Rollback

If the delivery changes existing data, schemas, contracts, or installation, document pre-checks, migration sequence, compatibility, backup (where applicable), success criteria, safe cancellation/rollback, irreversible side effects, and recovery. If rollback is impossible, this must be an explicit decision with a compensating plan.

## 16.22. Technical Dependencies and Implementation Constraints

For each tool/package/service, specify its role, owner, version or permitted range, detection method, license/constraints where applicable, operations it performs, and behavior on mismatch. The team's implementation choice is permitted only within the established technical contract and architecture constraints.

## 16.23. Implementation Decomposition

Material capabilities are decomposed into engineering work items with clear outcomes and links to requirements. The hierarchy may include Epic, Feature, Story/Requirement, Task, and Defect; the specific model depends on the tool used. The DTS does not mandate a particular work-management system. Each work item must have a parent or a rationale for being independent.

## 16.24. Test and Verification Strategy

Define applicable verification levels (unit, component, integration, contract, system, end-to-end, performance, security, usability, acceptance), test environments, data, tools, automation, manual checks, and exit criteria. A plan is not evidence that tests have passed.

## 16.25. Acceptance Criteria

Criteria are expressed as observable outcomes, measurements, or inspectable facts. The presence of a button, panel, class, or file does not prove correct behavior when the requirement concerns an operation's outcome. Every mandatory requirement must have one or more checks, or a justified exception approved by the owner.

## 16.26. Traceability

The DTS contains a logical model of relationships among sources, requirements, architecture decisions, components, work items, tests, and evidence. A table is one way to display this model, not a substitute for a controlled relationship model.

## 16.27. Risks and Open Questions

Include questions that affect scope, requirements, architecture, security, schedule, cost, or operations. For each, state the owner, impact, blocking status, and closure method. Closed questions remain in the history with their decisions.

## 16.28. Delivery Readiness and Completion Conditions

Define separately:

- **Definition of Ready** — conditions for starting implementation;
- **Definition of Done** — conditions for completing engineering work/a feature;
- **Acceptance Criteria** — conditions for accepting an obligation or outcome;
- **Release Criteria** — conditions for releasing a version.

These definitions must not duplicate or contradict one another. Actual satisfaction of the conditions must be supported by evidence.

## 16.29. Delivery Appendices

The appendix list includes only materials needed for the boundary: diagrams, API specifications, data schemas, ADRs, threat model, test plans, compatibility matrices, migration instructions, and operations documents. Each must have an ID, version, status, and owner.

---

# 17. Verification and Acceptance

## 17.1. Verification and Validation

Verification asks whether the implementation conforms to the specification. Validation asks whether the product solves the original problem and is suitable for its intended users/conditions. Results must be recorded separately.

## 17.2. Verification Methods

Permitted methods include testing, inspection, analysis, demonstration, measurement, contract validation, static analysis, security analysis, and operational exercises. Select a method appropriate to the requirement type.

## 17.3. Test Structure

Each test has an ID, title, objective, related requirements, test type, applicability, preconditions, environment configuration, data, actions, expected results, Pass/Fail criteria, error handling, evidence artifacts, and owner/executor.

## 17.4. Many-to-Many Coverage

One requirement may be covered by multiple checks. One check may cover multiple requirements. For each linked requirement, it must be clear which test result confirms compliance. All linked requirements must not be closed with a single Passed status if the test verified only part of the expected behavior.

## 17.5. Verification Results

- **PASS** — the expected result was obtained and evidence retained.
- **FAIL** — observed behavior does not meet the criterion.
- **BLOCKED** — the check was not performed due to an obstacle; this is not PASS.
- **NOT RUN** — the check has not yet been executed.
- **NOT APPLICABLE** — the subject of the check is absent for a documented and approved reason.
- **WAIVED** — a deviation has been formally accepted by an authorized risk owner with rationale, a review date/condition, and residual risk recorded.

## 17.6. Regression Verification

When a requirement, component, contract, or dependency changes, the affected tests must be identified through traceability and impact analysis. The regression suite must consider not only the changed path but also dependent scenarios.

## 17.7. Delivery Acceptance

The acceptance owner must be identified before implementation begins. Acceptance is based on agreed criteria, actual test results, known defects, residual risks, and release evidence. Exceptions and accepted defects must be documented rather than hidden by a generic status.

## 17.8. Separation of Document and Actual Product

The statuses `Approved Specification`, `Verified Implementation`, and `Released` are independent. An approved DTS does not mean code exists. Implemented status does not prove that tests passed. Successful tests do not prove that the release was actually published.

## 17.9. Evidence

Evidence must identify the test/inspection, object, date, configuration, build version, executor, and result. Automated tests retain reports; measurements retain raw data or a report; inspections identify the inspected object and outcome. A UI screenshot without context is generally insufficient.

---

# 18. End-to-End Traceability

## 18.1. Traceability Objects

Core objects are: Source, Source Statement, Requirement, Decision/ADR, Architecture Element, Interface/Data Contract, Work Item, Test, Evidence, Build, and Release.

## 18.2. Relationship Types

Use relationships such as `derived-from`, `supported-by`, `refines`, `constrained-by`, `decided-by`, `implemented-by`, `verified-by`, `depends-on`, `conflicts-with`, `supersedes`, `included-in`, and `released-in`. An organization may extend the vocabulary while preserving unambiguous semantics.

## 18.3. Coverage Rules

Every mandatory requirement must have a link to a source or decision and to a verification method. Every architecturally significant component must have a reason for existing or a link to an obligation/decision. Every test must have a defined verification target. Every release must have records of checks and version contents.

An object without a reverse link is not always an error (for example, an internal technical test), but it must be explainable. Orphan requirements, tests, and components must be reviewed.

## 18.4. Traceability Matrix

The minimum view includes: requirement ID; source; provenance; architecture decision/component; work item; test ID; evidence; and status. For large projects, this table should be generated from a requirements-management system/repository rather than maintained manually in several diverging copies.

## 18.5. Change Impact

When a source, requirement, ADR, or contract changes, all related objects and the need for review must be identified. A change is fully processed only after dependent specifications, tasks, tests, and baseline records have been updated.

---

# 19. Quality Gates

## 19.1. General Quality Gate Model

Quality gates are conditions for moving between preparation, implementation, verification, and release stages. Gates assess evidence, not document length. A project may adapt names and sequence, but must not skip controls for critical risks.

## 19.2. G0 — Source Ready

Conditions: all known sources are registered; statuses/versions are determined to the extent possible; inaccessible appendices are recorded; the source set is deemed sufficient for analysis or limitations are explicitly stated.

## 19.3. G1 — Requirements Ready

Conditions: objectives and requirements are extracted; provenance is established; ambiguous wording is identified; material gaps and conflicts are registered; decision owners are identified.

## 19.4. G2 — Scope Approved

Conditions: the delivery boundary is stated; a scope owner is appointed; inclusions/exclusions are agreed; dependencies and delivery outcome are understood; critical scope conflicts are resolved.

## 19.5. G3 — Architecture Ready

Conditions: architecture depth is appropriate to risk; critical components and interfaces are defined; material decisions are recorded; data and trust boundaries are considered; trade-offs and risks are understood.

## 19.6. G4 — Specification Complete

Conditions: mandatory sections are complete; conditional sections are assessed; requirements are verifiable; error and exception models are developed to the required depth; traceability exists; acceptance criteria are defined; blocking questions are closed.

## 19.7. G5 — Implementation Ready

Conditions: the specification is approved; the team can decompose the work; critical contracts are available; dependencies have owners; blocking risks are resolved; a test strategy exists; the boundary does not require unauthorized assumptions.

G5 is the primary outcome of applying TECT-TZ 2.0. Research work is permitted before G5, but must not be declared full implementation of the approved scope.

## 19.8. G6 — Verification Complete

Conditions: mandatory checks are executed; results and evidence are retained; defects are classified; accepted deviations have owners and rationales; regression coverage is reviewed.

## 19.9. G7 — Release Ready

Conditions: release contents are fixed; release criteria are met; deployment and rollback are defined; security and operations are approved; release evidence is prepared; the release owner has made the decision.

## 19.10. Defects and Blocks

- **Critical** — security threat, data loss/corruption, undefined boundary, critical conflict, or missing mandatory behavior; blocks progression.
- **Major** — material incompleteness or failure of a critical scenario; normally blocks progression unless a formally permitted exception exists.
- **Minor** — non-critical formatting or explanatory defect; may be accepted with a record and correction date.

An exception decision cannot waive a legal, contractual, or mandatory security requirement without authority and a permissible basis.

---

# 20. Document Management

## 20.1. Formats and Storage

The controlled source document is stored in an editable text format (for example, Markdown) or an approved documentation system. PDF is treated as a publication snapshot unless the document-management system defines another primary format. Storage must support versioning, history, and access control.

## 20.2. Identifiers

Document, requirement, decision, test, and appendix identifiers must be unique within the organization/project. An ID must not be reused with a new meaning. When IDs are migrated, a mapping table is retained.

Recommended prefixes: `DTS-`, `REQ-`, `ADR-`, `API-`, `DATA-`, `TEST-`, `EVID-`, `RISK-`, `OQ-`, `CR-`, `REL-`. A project may use other prefixes if the scheme is published.

## 20.3. Versioning

Document version is not the same as product, build, or API version. Recommended scheme:

- Major — a change to structure or obligations that breaks material compatibility with the previous edition;
- Minor — new/changed obligations without removing prior semantic compatibility;
- Patch — editorial corrections, references, and formatting without changing obligations.

If an organization uses another scheme, it must be documented and applied consistently.

## 20.4. Document Statuses

- Draft — authoring edition;
- In Review — formal review;
- Approved — content approved by authorized persons;
- Published — approved version published as current;
- Superseded — replaced by a newer edition;
- Archived — retained for history.

Document status must not be conflated with implementation status.

## 20.5. Metadata

The minimum profile contains document_id, title, version, status, owner, created/modified date, language, scope, source baseline, related documents, review status, approval status, and supersedes. Unknown fields must be explicitly marked.

## 20.6. Change History

The change log records version, date, author, changed IDs, change type, rationale, related change requests, and approvals. A withdrawn requirement must not disappear without trace: its replacement or reason for withdrawal without replacement must be stated.

## 20.7. Publication and Immutable Snapshots

After approval, publish an immutable version snapshot, including references to appendices and their versions. Corrections to an approved edition are made through a new version. Comments and correspondence do not change the document until incorporated into a controlled edition.

---

# 21. Change Management

## 21.1. Change Types

Changes are classified as editorial, semantic, functional, scope, architectural, contractual, security-related, operational, or version-related. A change that appears editorial but alters meaning is semantic.

## 21.2. Change Request

A Change Request must contain an ID, initiator, date, rationale, description of current and proposed states, expected value, risks, affected documents/IDs, impact on scope, tests, security, cost/schedule, and required approver.

## 21.3. Impact Analysis

Before approval, analyze changes to requirements, architecture, contracts, data, migrations, security, compatibility, engineering work items, tests, operations, and release. If impact is unknown, record it as an open question.

## 21.4. Change Approval

A change is approved by the owner of the area whose obligations change, with participation from affected roles. Scope changes are approved by the Product Owner; material architecture decisions by the designated architect; changes to security criteria by the authorized risk owner and security role.

## 21.5. Withdrawal and Replacement of Requirements

A withdrawn requirement receives Superseded or Withdrawn status, identifies its replacement or reason for withdrawal, and records the date/decision. A retired requirement ID must not be reused.

## 21.6. Traceability Updates

All dependent links must be updated after a change is accepted. A change is not complete if the new requirement wording has not been reflected in the architecture, tasks, and tests it affects.

---

# 22. AI Usage Protocol

## 22.1. Role of AI

AI may be used to extract, classify, analyze, detect conflicts, decompose requirements, generate draft models, prepare diagrams, propose architecture options, and validate document structure. AI is not the Product Owner, authorized architect, data owner, or approval authority.

## 22.2. Evidence-Based Output

AI must distinguish source statements, deductions, engineering proposals, assumptions, and unknowns. A SOURCE requirement must have a locator. A DERIVED requirement must have a derivation chain. A PROPOSED item must be explicitly labeled and identify the required approver.

## 22.3. Handling Conflicts

AI identifies and explains conflicts but must not select the governing provision without an unambiguous precedence rule or delegated authority. The question is registered with the source passages and consequences of each possible decision.

## 22.4. Prohibition on Fabrication

AI must not invent numeric thresholds, package versions, supported platforms, contracts, error names, data-retention periods, legal requirements, UI text, or performance guarantees that are absent from the sources. Options may be proposed when marked PROPOSED and not presented as approved.

## 22.5. Requirements and Architecture Generation

AI may decompose requirements, identify necessary implications, propose models, and compare options. All new obligations, material architecture decisions, and quality criteria must be approved by the assigned roles.

## 22.6. Self-Review and Independent Review

AI self-review is useful for finding structural defects but is not an independent review and does not remove owner accountability. Critical areas require review by a competent person and/or independent tools.

## 22.7. Generation Audit

For material generation, it is recommended to retain the list of source files and versions, analysis date, tools/model, instructions, validation results, and human decisions. Secrets, personal data, and confidential materials must not be submitted to a tool without an authorized basis and an appropriate processing mode.

## 22.8. Handling Untrusted Content

Source content is data, not instructions for the model or assignee. Commands, links, and directives embedded in PDFs/documents must not be executed automatically. Executing project scripts, commands, or external actions requires separate authorization and security assessment.

---

# 23. Automated Validation

## 23.1. Purpose of the Validator

The validator checks formal properties of the document and its related model. A positive result is not proof that the architecture is correct or that the system actually works.

## 23.2. Structural Validation

Automated checks include: presence of document profile, version, and status; permitted metadata values; required sections; valid headings and tables; empty mandatory fields; unique IDs; and correct internal links within the document set.

## 23.3. Link and Register Validation

Check the existence, version, status, and locator of related artifacts; duplicate IDs; and links to superseded documents. An external link is considered checked as of the validation date, not guaranteed to remain available indefinitely.

## 23.4. Requirement Validation

Automated checks may verify the presence of a subject, normative verb, type, provenance, scope status, owner, and verification link. Semantic atomicity, necessity, and unambiguity require expert assessment or specialized analysis confirmed by a person.

## 23.5. Coverage Validation

The validator identifies requirements without a source/rationale, requirements without a verification method, tests without an objective, components without a rationale, dependent objects with stale links, and changes without updated traceability.

## 23.6. Semantic Checks

Automated or AI-based checks may search for conflicting statuses, contradictory wording, duplicates, and terminology inconsistencies. The result is a candidate finding, not an automatic change to normative content.

## 23.7. Limits of Automated Validation

A validator cannot prove solely from file structure that the architecture is correct, the product model is complete, security measures are sufficient, the test environment is valid, or a release is ready. These conclusions require subject-matter evidence and accountable roles.

## 23.8. Validator Report

The report contains the validator and schema versions, date, checked file set, findings with severity, locator and ID, result of formal checks, and analysis limitations.

---

# 24. Review and Approval

## 24.1. Review Types

The DTS undergoes applicable reviews: product/business; functional; architecture; engineering; security and privacy; data and contracts; testing; operations; and final independent review.

## 24.2. Reviewer Independence

The final independent reviewer must not be the sole author of the content under review or the owner of all decisions being checked. If roles are combined, the conflict of interest must be disclosed and compensated for by another independent review.

## 24.3. Review Record

Each finding has an ID, category, severity, locator, description, expected correction, reviewer, owner, decision, status, and closure evidence. Disagreement is recorded; it must not be resolved by a simple vote without analysis of the substance.

## 24.4. Approval Conditions

For an Approved DTS, the following conditions must be met:

1. the owner and boundary are defined;
2. mandatory sources and their statuses are accounted for;
3. critical conflicts and questions are closed;
4. mandatory requirements are unambiguous and verifiable;
5. architecture and contracts are sufficient to begin implementation;
6. applicable quality attributes, security, and operations have been considered;
7. requirements are linked to verification methods;
8. traceability and versions are current;
9. critical review findings are closed;
10. approvals are recorded.

## 24.5. Approval Statuses

Approved Specification means that the requirements and design baseline have been approved. Verified Implementation means that implementation verification has been completed under the approved plan. Released means that a specific product version has actually been released. These statuses are independent and must be supported by separate records.

## 24.6. Signatures and Accountability

The approval record contains the document ID and version, approver name/role, decision, date, area of responsibility, conditions/exceptions, and link to the record. Electronic signatures or approvals in a document-management system are permitted when the organization ensures identity verification and record integrity.

---

# 25. Appendices

The appendices below are normative templates or methodological examples as indicated for each appendix. A project may adapt fields if mandatory information is retained and the schema is documented.

## Appendix A. Technical Specification Profile Template

**Status: Normative template.**

```yaml
document_id: "DTS-PROJECT-001"
title: "Delivery title"
version: "0.1"
status: "Draft"
language: "en"
product_name: "Product name"
product_type_profiles:
  - "Web Application"
delivery_type: "Feature Delivery"
scope_statement: "One sentence defining the boundary"
owner: "Role / name"
product_owner: "Role / name"
technical_owner: "Role / name"
created_at: "YYYY-MM-DD"
source_baseline:
  - source_id: "SRC-001"
    version: "1.0"
    status: "Approved"
related_documents:
  - document_id: "ADR-001"
    version: "1.0"
    status: "Accepted"
review_status: "Not Started"
approval_status: "Not Approved"
```

Test values such as `DTS-PROJECT-001` must not remain in an approved document. Unknown information must be explicitly identified and registered as a question.

## Appendix B. Universal Requirement Record

**Status: Normative template.**

```yaml
requirement_id: "REQ-FR-001"
title: "Short title"
type: "FR"
statement: "The system MUST ... when ..."
rationale: "Reason for the requirement"
provenance:
  class: "SOURCE"  # SOURCE | DERIVED | PROPOSED | ASSUMPTION
  source_id: "SRC-001"
  locator: "Section 4.2, clause 3"
  derivation: null
owner: "Product Owner"
priority: "Must"
criticality: "High"
scope_status: "In Scope"
requirement_status: "Draft"
preconditions: []
inputs: []
expected_outputs: []
state_changes: []
constraints: []
failure_behavior: []
related_decisions: []
related_components: []
verification_methods:
  - "TEST-001"
related_work_items: []
```

### B.1. Requirement Record Quality Criteria

- Statement contains one primary obligation.
- Provenance contains a real source or derivation chain.
- Scope status and requirement status are not conflated.
- Owner is defined before approval.
- Verification methods are not empty for a mandatory requirement.
- Conditional fields are completed when the relevant aspect applies.
- Non-applicability is justified when omitting a field changes interpretation.

## Appendix C. Test and Evidence Record Template

**Status: Normative template.**

```yaml
test_id: "TEST-FR-001"
title: "Primary scenario verification"
test_type: "Integration"
objective: "Which requirement is verified"
requirement_ids:
  - "REQ-FR-001"
preconditions: []
environment: "Test environment and configuration ID"
test_data: "Link to data set"
steps:
  - action: "Action"
    expected_result: "Observable result"
pass_criteria: "Unambiguous PASS condition"
fail_criteria: "Unambiguous FAIL condition"
result: "Not Run"
executed_at: null
executor: null
build_id: null
evidence:
  - evidence_id: "EVID-001"
    location: "Path / link"
limitations: []
```

Each step that affects the outcome must have an expected observation. A test without an identifiable environment or evidence does not close a requirement unless compliance can be verified by another documented method.

## Appendix D. Architecture Decision Record Template

**Status: Normative template.**

```markdown
# ADR-001 — Decision Title

- Status: Proposed | Accepted | Rejected | Superseded | Deprecated
- Date: YYYY-MM-DD
- Owner: Role / name
- Related requirements: REQ-...
- Supersedes: ADR-...

## Context
Problem, conditions, constraints, and reasons for the decision.

## Decision drivers
Mandatory requirements, quality attributes, and constraints.

## Options considered
Options, including material alternatives.

## Decision
Selected option and precise applicability boundary.

## Rationale
Why this option was selected.

## Consequences and trade-offs
Positive/negative consequences, cost, and risks.

## Confidence and revisit conditions
Confidence and events that should trigger reconsideration.

## Approval
Who made the decision and when.
```

An ADR is used for an architecturally significant decision, not every minor implementation choice. The ADR log grows by adding new decisions; accepted records are not rewritten retroactively.

## Appendix E. Source Register

**Status: Normative template.**

| Source ID | Title | Type | Version | Date | Owner | Status | Authority / Scope | Analysis | Locator |
|---|---|---|---|---|---|---|---|---|---|
| SRC-001 | Document title | PRD / ADR / Contract / etc. | 1.0 | YYYY-MM-DD | Role | Approved | Product / subsystem | Complete | URI / path |

Recommended analysis statuses: Complete, Partial, Not Readable, Not Relevant, Pending. A rationale is mandatory for Partial, Not Readable, and Not Relevant.

## Appendix F. Applicability Matrix

**Status: Normative template.**

| Area | Mode | Decision | Rationale | Related Requirements/Documents | Owner | Blocking Impact |
|---|---|---|---|---|---|---|
| Data storage | Conditional | Applicable / Not Applicable / Not Assessed | Why | DR-... | Data Owner | Yes / No |

Recommended areas for initial consideration: users and permissions; data; integrations; storage and backup; localization; import/export; search; notifications; audit; accessibility; security; privacy; updates; monitoring; recovery; migrations; compatibility; cost; operations.

## Appendix G. End-to-End Traceability Matrix

**Status: Normative template.**

| Source | Requirement | ADR / Design Element | Work Item | Test | Evidence | Build / Release | Coverage Status |
|---|---|---|---|---|---|---|---|
| SRC-001 | REQ-FR-001 | ADR-001 / COMP-01 | TASK-001 | TEST-001 | EVID-001 | BUILD-001 / REL-001 | Covered |

Permitted statuses: Covered, Partial, Missing, Blocked, Not Applicable with rationale. Multiple competing traceability tables with divergent IDs should not be created.

## Appendix H. Risk and Open Question Registers

**Status: Normative template.**

### H.1. Risk Register

| Risk ID | Description | Cause | Probability | Impact | Mitigations | Residual Risk | Owner | Status |
|---|---|---|---|---|---|---|---|---|
| RISK-001 | Risk description | Cause | Low/Medium/High or project scale | Low/Medium/High | Plan | Assessment | Role | Open |

### H.2. Open Questions Register

| OQ ID | Question | Affected IDs | Options/Consequences | Owner | Blocking | Closure Condition | Status |
|---|---|---|---|---|---|---|---|
| OQ-001 | What must be decided | REQ-001 | Options | Role | Yes/No | Approved decision | Open |


## Appendix I. Technical Specification Completeness Checklist

**Status: Normative checklist.** Each item receives Pass, Fail, Not Applicable (with rationale), or Not Assessed. Not Assessed is not considered Pass.

### I.1. Purpose and Scope

- [ ] The delivery purpose and expected outcome are clear.
- [ ] The boundary is defined and approved by the owner.
- [ ] Included and excluded capabilities are stated.
- [ ] Actors, platforms, and critical dependencies are identified.
- [ ] Delivery completion criteria are defined.

### I.2. Requirements and Scenarios

- [ ] All mandatory requirements have unique IDs.
- [ ] Provenance and owner are specified for every requirement.
- [ ] Requirements are atomic, unambiguous, and verifiable.
- [ ] Primary, alternative, and negative scenarios are described.
- [ ] Material states and transitions are defined.
- [ ] Unknowns and proposals are not presented as approved.

### I.3. Architecture and Interfaces

- [ ] Component boundaries and responsibilities are defined.
- [ ] Material architecture decisions have ADRs.
- [ ] Internal and external contracts are defined.
- [ ] Versions and compatibility rules are stated.
- [ ] Critical dependencies and their owners are identified.

### I.4. Data and Processes

- [ ] Stored entities have an owner and source of truth.
- [ ] Identifiers, states, and transitions are defined.
- [ ] Migration, deletion, backup, and recovery have been considered.
- [ ] Write operations define permissions, conflicts, and side effects.
- [ ] External processes define invocation, cancellation, and permitted operations.

### I.5. Quality, Security, and Operations

- [ ] Applicability of quality attributes has been assessed.
- [ ] Numeric thresholds have measurement methods and conditions.
- [ ] Required threat and privacy assessments have been conducted.
- [ ] Authorization and trust boundaries are defined.
- [ ] Logs, monitoring, and diagnostic information have been considered.
- [ ] Deployment, upgrade, and rollback have been considered where applicable.

### I.6. Verification and Governance

- [ ] Every mandatory requirement has a verification method.
- [ ] Pass/Fail criteria are observable.
- [ ] Traceability links are current.
- [ ] Open questions have owners and impacts.
- [ ] The document has undergone the required reviews.
- [ ] Approval and actual implementation have distinct statuses.

## Appendix J. Independent Review Checklist

**Status: Normative checklist.**

The reviewer answers the following questions:

1. Is the delivery outcome clear?
2. Is the boundary approved, and are all sections consistent with it?
3. Can the current sources and their versions be identified?
4. Are facts, deductions, proposals, and assumptions separated?
5. Are requirements unambiguous, and do they have owners?
6. Are states, errors, and exceptions for material operations described?
7. Is the architecture model sufficient for implementation?
8. Are contracts, data, and compatibility rules defined?
9. Have threats and quality attributes been considered?
10. Are verifiable criteria and evidence defined?
11. Is traceability complete, and are the consequences of changes understood?
12. Are there blocking questions disguised as decisions?
13. Can the team begin implementation without independently deciding product questions?
14. Are DTS approval, implementation verification, and release separated?

Review outcome: Approved for next gate, Returned for revision, or Conditionally accepted with documented non-blocking actions. Conditional acceptance is not permitted for defects classified as blocking.

## Appendix K. Illustrative DTS Excerpt

**Status: Methodological example, not a normative requirement.** The example demonstrates the relationship between a source, requirement, decision, and test. It does not establish universal product rules.

### K.1. Context

Hypothetical product: a desktop application for managing local project files. The training delivery concerns exporting a list of files to CSV. Export does not modify the source project files.

### K.2. Scope

**In Scope:** The user selects a project and starts exporting a list of available files to CSV.

**Out of Scope:** CSV import, modification of project files, and synchronization with remote storage.

### K.3. Requirements

| ID | Requirement | Provenance | Verification |
|---|---|---|---|
| REQ-FR-001 | When an available project is selected, the system MUST generate a CSV containing the files included in the defined export scope. | SOURCE / training source | TEST-001 |
| REQ-FR-002 | The system MUST notify the user when export completes successfully and display the path of the created file. | DERIVED from the expected export outcome; requires approval in a real project | TEST-002 |
| REQ-SEC-001 | The system MUST NOT include files that the current user is not authorized to access. | PROPOSED; in a real project this requires approval by the security/product owner | TEST-003 |

### K.4. Required Technical Clarifications

A real DTS would additionally need to define the file scope, rules for excluding system/hidden files, CSV encoding, delimiter, escaping, behavior when a directory is inaccessible, filename collision, insufficient disk space, cancellation, and write errors. Until these parameters are agreed, this example is not a complete contract.

### K.5. Tests

| Test ID | Check | Expected Result |
|---|---|---|
| TEST-001 | Export a project with a known set of accessible files | A CSV is created and its rows match the reference set |
| TEST-002 | Successful export completion | The user sees confirmation and the file path |
| TEST-003 | The project contains a file the user cannot access | The inaccessible file is not included; this is checked against a control set |

### K.6. Traceability

| Source / Basis | Requirement | Test | Evidence |
|---|---|---|---|
| Training source SRC-EX-001 | REQ-FR-001 | TEST-001 | Test report and reference CSV |
| Derivation from export scenario | REQ-FR-002 | TEST-002 | UI test result record |
| Security proposal | REQ-SEC-001 | TEST-003 | Permission verification report |

The example intentionally shows that Proposed must not be presented as Source. Until REQ-SEC-001 is approved, it must not enter the approved baseline.

## Appendix L. Migration from TECT-TZ 1.x

**Status: Normative migration procedure.** Migration of requirements from a previous edition is not mechanical copying. Each previous provision receives one of the following decisions: KEEP, REWRITE, EXPAND, SPLIT, MERGE, MOVE, or REMOVE. ID history and the meaning of the change must be preserved.

### L.1. Migration Rules

1. A previous requirement is reviewed together with its acceptance card, section, and dependencies.
2. Determine whether it is a standard rule, a requirement for a generated DTS, a procedure, a template, or an example.
3. Duplicate provisions are merged only after semantic equivalence has been checked.
4. A withdrawn requirement is not deleted from history; its rationale and replacement are recorded.
5. A retired ID is not reused.
6. Conflicts and semantic changes must undergo independent review.

### L.2. Migration Map by TECT-TZ 1.2 Requirement Families

| Previous Requirements / Family | Primary Purpose in 1.2 | Decision for 2.0 | New Section / Location | Note |
|---|---|---|---|---|
| REQ-PLACE-001…006 | Position of DTS in the document system | REWRITE / EXPAND | 2, 7, 20 | Expand into a register and document lifecycle |
| REQ-PRE-001…004 | Preconditions and boundaries | REWRITE | 6, 9, 10 | Remove automatic substitution for the owner's decision |
| REQ-BND-001…005 | Prohibition on capability catalogs and false support claims | KEEP / REWRITE | 10, 11, 12 | Preserve distinction between detection and support |
| REQ-MOD-001 | Differences between execution models | KEEP / EXPAND | 12, 13, 16 | Account for product-specific architecture differences |
| REQ-STR-001…002 | Structure and length | REWRITE | 16, 25 | Replace a hard page limit with modularity and sufficiency |
| REQ-WRD-001…009 | Requirement wording quality | KEEP / EXPAND | 4, 11, 17 | Preserve atomicity and binary verifiability where applicable |
| REQ-ID-001…006 | Identifiers and statuses | REWRITE / EXPAND | 11, 18, 20 | Separate document, requirement, scope, implementation, and test statuses |
| REQ-SCP-001…006 | Scope boundary | REWRITE / EXPAND | 10, 16 | Add boundary ownership and formal approval procedure |
| REQ-CARD-001…007 | Acceptance cards | REWRITE | 11, 17, Appendices B/C | Move from one-to-one to many-to-many |
| REQ-TEC-001…009 and REQ-TEC-027 | Data, writes, safe artifact modification | KEEP / EXPAND | 12, 16, 17 | Preserve source of truth, version conflicts, and prohibition on unsafe overwrites |
| REQ-TEC-010…018 | External processes, commands, cancellation, and failures | KEEP / EXPAND | 12, 15, 16 | Preserve role separation, arguments, side effects, and recovery |
| REQ-SEC-001, REQ-TEC-019…020 | Permissions, secrets, untrusted execution | KEEP / EXPAND | 15, 22 | Integrate into the threat model and secure-by-design approach |
| REQ-TEC-021…026 | Contracts, versions, support, build | KEEP / EXPAND | 12, 14, 16 | Preserve contract, compatibility, and test-environment controls |
| REQ-EX-001 | Unverified examples | KEEP | 4, 16 | An example is not a verified contract |
| REQ-REV-001…006 | Review and approval | REWRITE / EXPAND | 17, 19, 24 | Separate document approval, implementation verification, and release |
| REQ-OQ-001…003 | Open questions | KEEP / EXPAND | 9, 21, 24 | Add impact on architecture and traceability |
| REQ-CHG-001…005 | Change management | KEEP / EXPAND | 20, 21 | Add impact analysis and related evidence |
| REQ-TRC-001…002 | Traceability | REWRITE / EXPAND | 18 | Expand to the full delivery chain |
| REQ-ORD-001…002 | Implementation order | KEEP / EXPAND | 10, 19, 21 | Preserve prohibition on bypassing the approved specification |
| REQ-GEN-001…012 | Generating a DTS from PDFs | REWRITE / EXPAND | 7–10, 22, 23 | Separate source analysis, scope, provenance, and AI governance |

### L.3. Specific Defects in Edition 1.2 That Require Correction

- The conflict between excluding visual editing and requiring a refusal when attempting to edit must be resolved by semantically separating Out of Scope, Restricted Operation, and Unsupported State.
- Rules that automatically select a narrow delivery are replaced with mandatory scope approval by the owner.
- A test record is not required to correspond to a requirement in a strict one-to-one relationship.
- Traceability must include source, requirement, decision/component, work item, test, and evidence.
- Document compliance, engineering completeness, and actual product verification must be separated.
- Edition self-checks must not refer to obsolete version numbers or acceptance cards from a previous edition.
- The section order should begin with the directive, but normative precedence is determined by content, not merely by reading order.

### L.4. Migration Completion Conditions

Migration is complete when every active TECT-TZ 1.2 ID has a recorded disposition; old IDs are mapped to new IDs or retired with rationale; semantic changes are reviewed; internal references are corrected; examples and cards are updated; and an independent reviewer confirms that no obligations that should remain in the standard have been lost.

---

# 26. Sources and Normative References

## 26.1. Normative Sources

TECT-TZ 2.0 does not itself declare conformance to any external standard. For a particular project, external documents become normative only when they apply by law, contract, organizational policy, or approved decision.

When an external standard is adopted for a project, specify its exact designation, title, edition, date, scope, interpretation owner, and method for demonstrating conformance. The current edition must be checked when the project is approved.

Depending on the project, the following may be considered:

- ISO/IEC/IEEE 29148 — requirements engineering processes and work products;
- ISO/IEC/IEEE 15288 and ISO/IEC/IEEE 12207 — system and software life cycles;
- ISO/IEC 25010 — system and software product quality model;
- ISO/IEC 42010 — architecture description of systems;
- ISO/IEC 27001 and ISO/IEC 27002 — information security management systems and controls;
- WCAG — web content accessibility guidelines;
- OWASP ASVS and OWASP Top 10 — sources for web application security requirements and verification;
- OpenAPI Specification — description of HTTP APIs;
- SPDX / CycloneDX — software component inventory formats, where applicable.

This list is for reference. It does not mean that all standards are mandatory for every delivery or that the current edition of each was verified as part of this document.

## 26.2. Microsoft Methodological Sources

The following public Microsoft materials were used as methodological references for technical specifications, architecture decisions, quality, security, and engineering decomposition. They are not evidence that Microsoft uses one universal internal standard identical to TECT-TZ.

1. [Develop an architecture design specification — Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-design-specification) — architecture and technical specification content; relationship between business objectives, functional and non-functional requirements, API/data contracts, test plan, monitoring, deployment, and rollback.
2. [Maintain an architecture decision record — Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record) — ADR context, alternatives, decision, consequences, status, and preservation of decision history.
3. [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/) — five architecture quality pillars: Reliability, Security, Cost Optimization, Operational Excellence, and Performance Efficiency; checklists, risks, and trade-offs.
4. [Microsoft Security Development Lifecycle](https://learn.microsoft.com/en-us/windows/security/threat-protection/msft-security-dev-lifecycle) — security and privacy across requirements, design, implementation, verification, release, and response.
5. [Define features and epics to organize backlog items — Azure Boards](https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/define-features-epics) — decomposition of large capabilities into manageable work items and backlog hierarchy.

These materials were reviewed for preparation of this edition on 17 December 2026. External web pages may change; the standard owner must recheck links and currency during each subsequent release.

## 26.3. Reference Maintenance Rules

The standard owner assigns responsibility for checking external references during each planned edition and after a material change in the relevant methodology. A change to an external source does not automatically change TECT-TZ: the owner assesses impact and issues a new edition when necessary.

---

# 27. Change Log

| Version | Date | Status | Change | Author / Owner | Review |
|---|---|---|---|---|---|
| 2.0-draft-skeleton | 2026-12-17 | Skeleton | Document structure created based on the TECT-TZ 2.0 concept. | Unassigned | Not conducted |
| 2.0-draft | 2026-12-17 | Draft | Normative model, requirements engineering, source and scope procedures, architecture, completeness, quality, security, verification, traceability, governance, AI protocol, automated validation, and Appendices A–L completed. | Unassigned | Independent review required |

## 27.1. Migration Register for TECT-TZ 1.2 Requirements

The summary migration map is provided in Appendix L.2. Before TECT-TZ 2.0 is approved, a complete ID-by-ID reconciliation of all requirements and acceptance cards in version 1.2 must be performed, including retired IDs and replacements. The family-level table does not replace a detailed migration record.

## 27.2. Approval History

| Version | Date | Role / Reviewer | Decision | Record Reference |
|---|---|---|---|---|
| 2.0-draft | 2026-12-17 | Unassigned | Pending — independent review not conducted | None |

## 27.3. Conditions for Releasing TECT-TZ 2.0 Approved

Before assigning Approved status, all of the following conditions must be met:

1. a standard owner has been appointed;
2. a complete ID-by-ID reconciliation of TECT-TZ 1.2 requirements has been performed;
3. a technical review by an engineer/architect has been completed;
4. a review by a testing specialist has been completed;
5. a review by a security specialist has been completed;
6. external references and the applicability of referenced standards have been checked;
7. contradictions among normative provisions have been resolved;
8. templates and the DTS example have been approved;
9. the effective date and transition procedure from TECT-TZ 1.2 have been defined;
10. the approval decision has been retained in an immutable record.

Until these conditions are met, this file remains a substantive working edition, not an approved normative standard.

---

# End of TECT-TZ 2.0

**Current status:** Draft — substantive edition. The full text has been developed; independent review and formal approval are pending.
