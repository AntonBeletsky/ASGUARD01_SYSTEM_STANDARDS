# SOFTWARE DESIGN PATTERNS — SELF-CONTAINED REFERENCE

**Document ID:** SDP-REFERENCE  
**Document Version:** 1.0.0  
**Language:** English  
**Embedded notation:** OOP-JSON Standard 1.0.0  
**Implementation languages:** C#, C++, Python, TypeScript, JavaScript  
**Status:** Final self-contained reference edition

## Document Purpose

This document is a self-contained reference for object-oriented design patterns and related software architecture and engineering patterns. It combines a formal JSON notation, a categorized pattern catalogue, a uniform article template, and implementation requirements for five programming languages.

The document deliberately distinguishes classic object-oriented design patterns from architectural styles, integration patterns, security principles, operational resilience techniques, and testing practices. These categories are related, but they are not interchangeable.

## Table of Contents

- Part 0 — OOP-JSON Standard (normative service information)
- Part 1 — Catalogue Methodology and Five-Language Implementation Rules
- Part 2 — Pattern Catalogue
- Part 3 — Standard Pattern Article Template
- Part 4 — Pattern Relationships and Selection Guidance
- Part 5 — Validation and Quality Requirements
- Appendix A — Language-Specific Implementation Guidance
- Part 6 — Expanded Pattern Specifications
- Part 7 — Cross-Language Implementation Guide
- Part 8 — Embedded JSON Schema and Semantic Validator
- Part 9 — Engineering Selection, Testing, and Governance
- Appendix B — Release Validation and Scope

======================================================================
PART 0 — OOP-JSON STANDARD (NORMATIVE SERVICE INFORMATION)
======================================================================

The following specification is embedded in full. This document does not require a separate copy of the OOP-JSON Standard to understand its modeling rules.

# OOP JSON Standard
## A JSON-Based Notation for Object-Oriented Models, Class Diagrams, Relationships, and Design Patterns

**Document ID:** OOP-JSON  
**Version:** 1.0.0  
**Status:** Initial specification  
**File:** `_oop_jsonstandanrt.md`

---

## 1. Purpose

The **OOP JSON Standard (OOP-JSON)** defines a compact, tool-independent JSON format for describing object-oriented software structures and design patterns.

It is intended to serve as a shared description language that can be:

- written and reviewed by developers;
- generated or interpreted by AI systems;
- validated by software tools;
- converted into class diagrams and other visual representations;
- used as structured documentation for design patterns, libraries, and application architectures;
- exchanged independently of a programming language, IDE, diagramming tool, or framework.

OOP-JSON is inspired by established object-oriented modeling concepts and familiar class-diagram conventions. It is **not UML serialization** and does not attempt to reproduce the complete UML metamodel. It defines a smaller, predictable vocabulary focused on practical software design.

The JSON document is the canonical source. A diagram is a visual projection of that document; it must not introduce structural information that is absent from the JSON model.

## 2. Design Principles

1. **Language independence.** A model describes concepts and contracts, not language-specific source syntax.
2. **Explicit structure.** Classes, members, relationships, pattern roles, and comments have separate fields.
3. **Stable identity.** Every model element has a unique, stable ID so comments, relationships, and diagrams can refer to it reliably.
4. **Unambiguous relationships.** Relationship kinds and endpoint semantics are explicit.
5. **Readable JSON.** Names and types should be understandable without requiring a proprietary renderer.
6. **Extensibility.** Custom tags and renderer metadata are allowed without changing the meaning of core fields.
7. **Separation of meaning and presentation.** The model describes what exists; diagram settings describe how it is displayed.
8. **Pattern-aware documentation.** The format describes not only classes, but also pattern intent, participant roles, collaboration, trade-offs, and constraints.

## 3. Conformance and Normative Language

A document conforms to OOP-JSON when it follows the structural and semantic rules in this specification.

The words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT**, and **MAY** are normative:

- **MUST / MUST NOT:** required for conformance.
- **SHOULD / SHOULD NOT:** recommended unless there is a documented reason not to follow the rule.
- **MAY:** optional.

### 3.1 Conformance profiles

| Profile | Required capability |
|---|---|
| **Core Model** | Metadata, classifiers, members, relationships, and comments. |
| **Pattern Model** | Core Model plus pattern metadata, participant roles, scenarios, and constraints. |
| **Diagram Model** | Core Model plus one or more diagram definitions and presentation hints. |
| **Full Model** | Core Model, Pattern Model, Diagram Model, and optional state or interaction models. |

A parser that supports only Core Model data MUST preserve unknown optional fields when possible. A renderer MAY ignore fields it does not understand, but MUST NOT silently reinterpret them.

## 4. Top-Level Document Structure

An OOP-JSON document MUST be a single valid JSON object.

```json
{
  "standard": {
    "name": "OOP JSON Standard",
    "version": "1.0.0"
  },
  "document": {},
  "model": {},
  "diagrams": [],
  "comments": []
}
```

### 4.1 Root fields

| Field | Type | Required | Purpose |
|---|---|---:|---|
| `standard` | object | Yes | Identifies the notation and its version. |
| `document` | object | Yes | Describes the document itself. |
| `model` | object | Yes | Contains the object-oriented model. |
| `diagrams` | array | No | Defines visual projections of the model. |
| `comments` | array | No | Stores comments anchored to model or diagram elements. |
| `extensions` | object | No | Holds vendor- or project-specific data that does not alter core semantics. |

### 4.2 Standard metadata

`standard` MUST contain:

| Field | Type | Description |
|---|---|---|
| `name` | string | Must identify the format as `OOP JSON Standard`. |
| `version` | string | Version of this specification, using `MAJOR.MINOR.PATCH`. |

A document MAY include `schemaUri` when a published JSON Schema is available.

### 4.3 Document metadata

Recommended fields:

| Field | Type | Description |
|---|---|---|
| `id` | string | Stable document identifier. |
| `title` | string | Human-readable title. |
| `description` | string | Short document summary. |
| `language` | string | Natural-language code for descriptions and comments, preferably BCP 47 such as `en` or `en-US`. |
| `kind` | string | `class_model`, `design_pattern`, `component_model`, `domain_model`, or `architecture_model`. |
| `version` | string | Version of the described model, if applicable. |
| `status` | string | `draft`, `review`, `approved`, `deprecated`, or `archived`. |
| `authors` | array | Optional author or organization names. |
| `tags` | array | Search and classification tags. |
| `createdAt` / `updatedAt` | string | Optional ISO 8601 timestamps. |

## 5. Model Structure

`model` is the semantic core of the document.

```json
{
  "model": {
    "packages": [],
    "classifiers": [],
    "relationships": [],
    "constraints": [],
    "scenarios": [],
    "stateMachines": [],
    "externalActors": []
  }
}
```

All arrays except `classifiers` and `relationships` MAY be omitted when unused. `classifiers` and `relationships` MAY be empty only when the document is a valid non-structural draft; a completed class or pattern model SHOULD define at least one classifier.

### 5.1 Packages and namespaces

Packages group related classifiers and provide logical namespaces.

```json
{
  "id": "pkg.payment",
  "name": "payment",
  "namespace": "Commerce.Payment",
  "parentId": "pkg.commerce",
  "description": "Payment processing domain."
}
```

| Field | Type | Required | Description |
|---|---|---:|---|
| `id` | string | Yes | Unique package ID. |
| `name` | string | Yes | Package name. |
| `namespace` | string | No | Fully qualified logical namespace. |
| `parentId` | string | No | ID of the containing package. |
| `description` | string | No | Package responsibility. |

A classifier MAY refer to a package using `packageId`. Package containment does not, by itself, imply runtime ownership or a class relationship.

## 6. Classifiers: Classes, Interfaces, and Other Types

A **classifier** is a named type or object-oriented element. All classifiers MUST have a unique `id`, a `name`, and a `kind`.

### 6.1 Supported classifier kinds

| `kind` | Meaning |
|---|---|
| `class` | A normal instantiable class. |
| `abstract_class` | A class intended to be specialized; it cannot be instantiated directly in the model. |
| `interface` | A contract that implementing classifiers must satisfy. |
| `trait` | A reusable set of behavior or member declarations intended to be composed into other types. |
| `mixin` | A reusable behavior unit that can be combined with a class or another type. |
| `enum` | A finite set of named values. |
| `struct` | A value-oriented composite type. |
| `record` | A data-focused type whose identity is commonly based on its values. |
| `object` | A specific object or singleton-like runtime participant rather than a type declaration. |
| `external_type` | A type referenced by the model but defined outside the described scope. |

A language may implement these concepts differently. The `kind` describes the model's meaning, not a required source-language keyword.

### 6.2 Classifier structure

```json
{
  "id": "class.order-service",
  "name": "OrderService",
  "kind": "class",
  "packageId": "pkg.application",
  "visibility": "public",
  "modifiers": ["final"],
  "stereotypes": ["service"],
  "typeParameters": [],
  "responsibility": "Coordinates order creation and persistence.",
  "description": "Application service for order use cases.",
  "properties": [],
  "methods": [],
  "enumValues": [],
  "invariants": [],
  "annotations": []
}
```

| Field | Type | Required | Description |
|---|---|---:|---|
| `id` | string | Yes | Unique, stable classifier ID. |
| `name` | string | Yes | Classifier name. |
| `kind` | string | Yes | One of the supported classifier kinds. |
| `packageId` | string | No | ID of the containing package. |
| `visibility` | string | No | `public`, `protected`, `private`, or `package`. |
| `modifiers` | array | No | Classifier-level modifiers. |
| `stereotypes` | array | No | Semantic roles such as `entity` or `repository`. |
| `typeParameters` | array | No | Generic type parameters. |
| `responsibility` | string | No | Short statement of the classifier's primary responsibility. |
| `description` | string | No | Detailed explanation. |
| `properties` | array | No | Properties or fields. |
| `methods` | array | No | Operations, constructors, and accessors. |
| `enumValues` | array | No | Values for `enum` classifiers. |
| `invariants` | array | No | Rules that must remain true for instances. |
| `annotations` | array | No | Structured metadata. |

### 6.3 Visibility notation

The standard uses the familiar visibility symbols below when rendering class diagrams:

| JSON value | Diagram symbol | Meaning |
|---|---:|---|
| `public` | `+` | Accessible to all permitted clients. |
| `private` | `-` | Accessible only within the declaring classifier. |
| `protected` | `#` | Accessible within the classifier and its permitted subclasses. |
| `package` | `~` | Accessible within the same logical package or module. |

If `visibility` is omitted, the renderer MUST display no visibility symbol. It MUST NOT assume that the source-language default is public.

### 6.4 Classifier modifiers

Recommended core values:

- `abstract`
- `final`
- `sealed`
- `static`
- `partial`
- `readonly`
- `immutable`

The array MAY contain language- or project-specific values. A custom modifier SHOULD be documented through an annotation or extension definition.

## 7. Properties and Fields

A **property** represents stored or computed state belonging to a classifier.

### 7.1 Property structure

```json
{
  "id": "prop.order.status",
  "name": "status",
  "visibility": "private",
  "type": "OrderStatus",
  "modifiers": ["readonly"],
  "defaultValue": "pending",
  "description": "Current lifecycle status of the order."
}
```

| Field | Type | Required | Description |
|---|---|---:|---|
| `id` | string | Yes | Unique ID within the document. |
| `name` | string | Yes | Property name. |
| `visibility` | string | No | Visibility level. |
| `type` | string | Yes | Type expression defined in Section 10. |
| `modifiers` | array | No | Property modifiers. |
| `defaultValue` | any JSON value | No | Literal initial or default value. |
| `defaultExpression` | string | No | Language-neutral or source-like initialization expression. |
| `description` | string | No | Meaning and purpose of the property. |
| `annotations` | array | No | Additional structured metadata. |

`defaultValue` and `defaultExpression` SHOULD NOT both be used for the same property. A renderer MUST distinguish an omitted default from an explicit JSON `null`.

### 7.2 Property modifiers

Recommended values:

| Modifier | Meaning |
|---|---|
| `static` | Belongs to the classifier rather than to an instance. |
| `readonly` | Cannot be reassigned after its permitted initialization phase. |
| `constant` | Represents a constant value. |
| `immutable` | The value or referenced state cannot be modified under the model's rules. |
| `abstract` | Declares a property contract without a concrete implementation. |
| `computed` | Derived from other state rather than directly stored. |
| `lazy` | Initialized only when first required. |
| `transient` | Not intended for durable persistence or serialization. |
| `volatile` | May change outside ordinary local control, subject to language/runtime semantics. |

A modifier's exact runtime behavior may differ by programming language. The model SHOULD document language-specific interpretation where relevant.

## 8. Methods and Operations

A **method** describes behavior exposed or implemented by a classifier.

### 8.1 Method structure

```json
{
  "id": "method.order.create",
  "name": "createOrder",
  "kind": "method",
  "visibility": "public",
  "modifiers": [],
  "parameters": [
    {
      "id": "param.create.customer",
      "name": "customerId",
      "type": "CustomerId",
      "required": true
    }
  ],
  "returnType": "Order",
  "throws": ["OrderCreationError"],
  "description": "Creates a new order for the specified customer."
}
```

| Field | Type | Required | Description |
|---|---|---:|---|
| `id` | string | Yes | Unique method ID. |
| `name` | string | Yes | Method or operation name. |
| `kind` | string | No | `method`, `constructor`, `getter`, `setter`, `operator`, or `factory`. Defaults to `method`. |
| `visibility` | string | No | Visibility level. |
| `modifiers` | array | No | Method modifiers. |
| `parameters` | array | No | Ordered parameter definitions. |
| `returnType` | string | Yes | Return type; use `void` if there is no return value. |
| `throws` | array | No | Declared errors or exception types. |
| `preconditions` | array | No | Conditions required before invocation. |
| `postconditions` | array | No | Conditions guaranteed after successful completion. |
| `description` | string | No | Method purpose and behavior. |
| `annotations` | array | No | Structured metadata. |

### 8.2 Method modifiers

Recommended values:

- `static`
- `abstract`
- `final`
- `virtual`
- `override`
- `async`
- `synchronized`
- `pure`
- `deprecated`
- `extension`

A method with `abstract` MUST NOT claim a concrete implementation in the same classifier declaration. A method with `override` SHOULD have a corresponding inherited or implemented operation.

### 8.3 Parameters

```json
{
  "id": "param.search.limit",
  "name": "limit",
  "type": "integer",
  "required": false,
  "defaultValue": 20,
  "direction": "in",
  "description": "Maximum number of results."
}
```

| Field | Type | Required | Description |
|---|---|---:|---|
| `id` | string | Yes | Unique parameter ID. |
| `name` | string | Yes | Parameter name. |
| `type` | string | Yes | Parameter type expression. |
| `required` | boolean | No | Whether the caller must provide a value; defaults to `true`. |
| `defaultValue` | any JSON value | No | Literal default value. |
| `direction` | string | No | `in`, `out`, or `inout`; defaults to `in`. |
| `variadic` | boolean | No | Whether the parameter accepts a variable number of values. |
| `description` | string | No | Parameter purpose. |

Parameters MUST be stored in invocation order. Parameter IDs MUST be unique within the document.

## 9. Enums, Invariants, and Annotations

### 9.1 Enum values

For an `enum` classifier, `enumValues` defines its allowed named values.

```json
{
  "id": "class.order-status",
  "name": "OrderStatus",
  "kind": "enum",
  "enumValues": [
    { "id": "enum.pending", "name": "PENDING", "value": "pending" },
    { "id": "enum.paid", "name": "PAID", "value": "paid" },
    { "id": "enum.cancelled", "name": "CANCELLED", "value": "cancelled" }
  ]
}
```

Each enum value MUST have an `id` and `name`. `value` is optional and may be a string, number, boolean, or null.

### 9.2 Invariants

An invariant is a rule that must remain true for a classifier or its instances.

```json
{
  "id": "inv.order.total",
  "description": "The order total must not be negative.",
  "expression": "total >= 0",
  "severity": "error"
}
```

Fields:

- `id` — unique identifier;
- `description` — human-readable rule;
- `expression` — optional machine-readable or source-like condition;
- `severity` — `info`, `warning`, or `error`.

An expression is informative unless the document explicitly declares the expression language and a validator supports it. A renderer MUST NOT pretend to have evaluated an expression that it has not evaluated.

### 9.3 Annotations

Annotations provide structured metadata without changing the core meaning of the classifier or member.

```json
{
  "name": "persistence",
  "values": {
    "table": "orders",
    "aggregateRoot": true
  }
}
```

An annotation MUST contain `name`; `values` is an optional JSON object. Unknown annotations MUST be preserved when possible.

## 10. Type Expression Rules

OOP-JSON uses a language-neutral type expression string. It is not intended to reproduce every programming language's type system.

### 10.1 Primitive and common built-in types

Recommended names:

- `string`
- `integer`
- `number`
- `float`
- `decimal`
- `boolean`
- `char`
- `byte`
- `date`
- `datetime`
- `time`
- `uuid`
- `object`
- `any`
- `unknown`
- `never`
- `void`
- `null`

Names are case-sensitive. A model MAY define its own types through classifiers.

### 10.2 Generic and compound types

Recommended forms:

| Form | Example | Meaning |
|---|---|---|
| Named type | `Customer` | A classifier or external type. |
| Qualified type | `Sales.Customer` | A type in a namespace. |
| Generic type | `List<Customer>` | A generic type with one argument. |
| Multiple generic arguments | `Map<string, Order>` | A generic type with several arguments. |
| Nullable type | `Customer?` | A value that may also be null. |
| Array type | `Order[]` | An array or sequence of values. |
| Union type | `CardPayment \| CashPayment` | A value compatible with one of the alternatives. |
| Intersection type | `Readable & Serializable` | A value that satisfies all listed types. |

Type expressions SHOULD avoid language-specific syntax unless the model is explicitly language-specific. Generic argument order MUST be preserved.

### 10.3 Generic type parameters

A classifier or method MAY declare type parameters:

```json
"typeParameters": [
  {
    "name": "T",
    "constraints": ["Serializable"],
    "variance": "invariant"
  }
]
```

`variance` MAY be `in`, `out`, or `invariant`. `constraints` is an array of type expressions.

## 11. Relationships Between Classifiers

Relationships are first-class model elements. They MUST be declared in `model.relationships`, not inferred only from text labels or diagram appearance.

Each relationship MUST have a unique `id`, a `kind`, and valid endpoint references.

### 11.1 Relationship kinds and notation

| `kind` | Meaning | Standard diagram notation |
|---|---|---|
| `inheritance` | A class extends a base class. | Solid line, hollow triangle pointing to the parent. |
| `realization` | A classifier implements or satisfies an interface contract. | Dashed line, hollow triangle pointing to the interface. |
| `association` | A structural link between classifiers. | Solid line; optional navigability arrow. |
| `aggregation` | A weak whole–part relationship; the part can exist independently of the whole. | Hollow diamond at the whole end. |
| `composition` | A strong whole–part relationship with lifecycle ownership by the whole. | Filled diamond at the whole end. |
| `dependency` | One classifier depends on another to perform its work. | Dashed arrow from client to supplier. |
| `usage` | A specific dependency where the source uses the target's capability. | Dashed arrow with `«use»`. |
| `creation` | The source creates instances of the target. | Dashed arrow with `«create»`. |
| `call` | The source invokes an operation of the target. | Directed line with `«call»`. |
| `delegation` | The source forwards responsibility or work to the target. | Directed line with `«delegate»`. |
| `publishes` | The source publishes events consumed by other elements. | Directed line with `«publish»`. |
| `subscribes` | The source subscribes to events published by another element. | Directed dependency with `«subscribe»`. |

The first six are structural or type-level relationships commonly used in class models. The remaining kinds describe behavioral or collaboration dependencies. A class diagram MAY hide behavioral relationships when the diagram is intended to show only static structure.

### 11.2 Relationship structure

```json
{
  "id": "rel.service-repository",
  "kind": "dependency",
  "from": "class.order-service",
  "to": "interface.order-repository",
  "label": "persists orders",
  "stereotype": "uses",
  "navigability": "from_to",
  "description": "OrderService depends on the repository contract."
}
```

| Field | Type | Required | Description |
|---|---|---:|---|
| `id` | string | Yes | Unique relationship ID. |
| `kind` | string | Yes | Supported relationship kind. |
| `from` | string | Yes | Source classifier ID. |
| `to` | string | Yes | Target classifier ID. |
| `label` | string | No | Short relationship label. |
| `stereotype` | string | No | Optional qualifier such as `uses` or `creates`. |
| `navigability` | string | No | `from_to`, `to_from`, `both`, or `none`. |
| `fromEnd` | object | No | Source-end role, multiplicity, or qualifier. |
| `toEnd` | object | No | Target-end role, multiplicity, or qualifier. |
| `description` | string | No | Explanation of the relationship. |
| `annotations` | array | No | Additional metadata. |

### 11.3 Relationship direction

Direction MUST be interpreted consistently:

- `inheritance`: `from` is the derived class; `to` is the base class.
- `realization`: `from` is the implementing classifier; `to` is the interface or contract.
- `dependency`, `usage`, `creation`, `call`, `delegation`, and `publishes`: `from` is the dependent or initiating element; `to` is the dependency or recipient.
- `aggregation` and `composition`: `from` is the whole/owner; `to` is the part.
- `association`: `from` and `to` identify the two ends; direction is controlled by `navigability`.

A renderer MUST NOT reverse an edge merely to improve layout.

### 11.4 Multiplicity and association ends

An endpoint MAY contain:

```json
{
  "role": "orders",
  "multiplicity": {
    "min": 0,
    "max": null
  },
  "navigable": true,
  "qualifier": "customerId"
}
```

| Field | Type | Description |
|---|---|---|
| `role` | string | Role name at this end of the relationship. |
| `multiplicity.min` | integer | Minimum cardinality; MUST be zero or greater. |
| `multiplicity.max` | integer or null | Maximum cardinality; `null` means unbounded. |
| `navigable` | boolean | Whether navigation to this end is supported. |
| `qualifier` | string | Optional key or qualifier used to select related objects. |

**Multiplicity rule:** the multiplicity written on an endpoint describes how many instances at that endpoint may be associated with one instance at the opposite endpoint.

Common values:

| JSON | Display |
|---|---|
| `{"min": 1, "max": 1}` | `1` |
| `{"min": 0, "max": 1}` | `0..1` |
| `{"min": 0, "max": null}` | `0..*` |
| `{"min": 1, "max": null}` | `1..*` |
| `{"min": 2, "max": 5}` | `2..5` |

`max` MUST be greater than or equal to `min`, unless `max` is `null`.

### 11.5 Aggregation versus composition

These terms MUST be used deliberately:

- **Aggregation** indicates a whole–part relationship without exclusive lifecycle ownership. The part may outlive the whole or be shared.
- **Composition** indicates strong ownership. The whole controls the lifecycle of the part in the model's domain semantics.

A renderer MUST use a hollow diamond for aggregation and a filled diamond for composition. A composition relationship SHOULD NOT model a part as simultaneously owned by multiple wholes unless the domain explicitly defines such semantics.

## 12. Pattern Description Model

A design pattern is not merely a class diagram. OOP-JSON represents a pattern as a named solution with context, participants, collaboration, and trade-offs.

The `document.kind` SHOULD be `design_pattern` for a pattern document. The `model.pattern` object SHOULD include the following fields.

```json
{
  "pattern": {
    "name": "Strategy",
    "category": "behavioral",
    "intent": "Define a family of interchangeable algorithms.",
    "problem": "A client must support several variants of an operation.",
    "solution": "Encapsulate each algorithm behind a common strategy contract.",
    "applicability": [],
    "consequences": {
      "benefits": [],
      "tradeoffs": []
    },
    "participants": []
  }
}
```

### 12.1 Pattern categories

Recommended values:

- `creational`
- `structural`
- `behavioral`
- `architectural`
- `integration`
- `concurrency`
- `data_access`
- `security`
- `resilience`
- `testing`
- `domain_specific`
- `other`

### 12.2 Pattern fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Pattern name. |
| `category` | string | Pattern category. |
| `intent` | string | The essential purpose of the pattern. |
| `problem` | string | The recurring design problem or context. |
| `forces` | array | Requirements or competing pressures the pattern addresses. |
| `solution` | string | High-level explanation of the solution. |
| `applicability` | array | Conditions under which the pattern is useful. |
| `consequences.benefits` | array | Advantages and effects. |
| `consequences.tradeoffs` | array | Costs, limitations, and risks. |
| `variants` | array | Known variations of the pattern. |
| `relatedPatterns` | array | Names or document references for related patterns. |
| `participants` | array | Mapping of classifiers to their roles in the pattern. |
| `implementationNotes` | array | Practical implementation guidance. |
| `knownUses` | array | Optional examples of use. |

### 12.3 Pattern participants

```json
{
  "classifierId": "class.concrete-strategy",
  "role": "ConcreteStrategy",
  "responsibility": "Implements one concrete algorithm.",
  "collaboratesWith": ["class.context"]
}
```

A participant MUST reference an existing classifier through `classifierId`. `role` is the pattern-level role name and does not need to match the classifier's programming-language name.

## 13. Scenarios and Collaboration Flows

A scenario describes a meaningful sequence of interactions. It supplements the static class diagram and is useful when explaining how a pattern operates at runtime.

```json
{
  "id": "scenario.apply-discount",
  "name": "Apply selected discount strategy",
  "goal": "Calculate the final price using the selected strategy.",
  "steps": [
    {
      "order": 1,
      "actor": "class.checkout",
      "action": "call",
      "target": "interface.discount-strategy",
      "methodId": "method.discount.calculate",
      "message": "calculate(subtotal)",
      "result": "discountAmount"
    }
  ]
}
```

### 13.1 Supported actions

Recommended `action` values:

- `create`
- `call`
- `return`
- `read`
- `write`
- `publish`
- `subscribe`
- `send`
- `receive`
- `validate`
- `throw`
- `state_change`
- `delegate`
- `start`
- `end`

Each step SHOULD include:

| Field | Type | Description |
|---|---|---|
| `order` | integer | Execution order within the scenario. |
| `actor` | string | Classifier or external actor initiating the action. |
| `action` | string | Action kind. |
| `target` | string | Target classifier, external actor, or resource ID. |
| `methodId` | string | Optional method ID associated with the action. |
| `message` | string | Human-readable call or event description. |
| `condition` | string | Optional guard condition. |
| `result` | string | Optional result or returned value description. |
| `comment` | string | Optional step-specific note. |

A scenario MAY reference an `externalActor` when an interaction involves a human, external service, device, or other entity outside the modeled classifiers.

## 14. State Machines (Optional)

State machines describe lifecycle states and transitions for a classifier or object.

```json
{
  "id": "state.order-lifecycle",
  "name": "Order lifecycle",
  "ownerId": "class.order",
  "initialState": "created",
  "states": [
    { "id": "created", "name": "Created", "kind": "normal" },
    { "id": "paid", "name": "Paid", "kind": "normal" },
    { "id": "cancelled", "name": "Cancelled", "kind": "final" }
  ],
  "transitions": [
    {
      "id": "transition.pay",
      "from": "created",
      "to": "paid",
      "trigger": "paymentConfirmed",
      "guard": "paymentIsValid"
    }
  ]
}
```

A state machine MUST define a unique ID, an owner, states, and transitions. Each transition MUST reference existing state IDs. Recommended state `kind` values are `initial`, `normal`, `final`, and `choice`.

## 15. External Actors

External actors represent people, systems, devices, or services outside the modeled set of classifiers.

```json
{
  "id": "actor.payment-provider",
  "name": "Payment Provider",
  "kind": "external_system",
  "description": "External payment processing service."
}
```

Recommended `kind` values: `person`, `external_system`, `device`, `database`, `message_bus`, and `other`.

An actor MUST have a unique ID and name. Scenarios MAY reference actor IDs.

## 16. Comments and Documentation Notes

Comments are first-class objects, separate from descriptions. This allows tools to attach notes to a class, member, relationship, diagram, or individual scenario step without changing the modeled element.

### 16.1 Comment structure

```json
{
  "id": "comment.strategy-interface",
  "target": {
    "elementId": "interface.discount-strategy"
  },
  "kind": "design_rationale",
  "severity": "info",
  "text": "The interface keeps the context independent from concrete discount algorithms.",
  "format": "plain",
  "language": "en"
}
```

### 16.2 Comment fields

| Field | Type | Required | Description |
|---|---|---:|---|
| `id` | string | Yes | Unique comment ID. |
| `target` | object | Yes | Anchor identifying the element being discussed. |
| `kind` | string | Yes | Comment classification. |
| `severity` | string | No | `info`, `warning`, `error`, or `critical`. |
| `text` | string | Yes | Comment content. |
| `format` | string | No | `plain` or `markdown`; defaults to `plain`. |
| `language` | string | No | BCP 47 language code. |
| `author` | string | No | Author or role. |
| `tags` | array | No | Search or filtering labels. |
| `createdAt` | string | No | Optional ISO 8601 timestamp. |

### 16.3 Comment kinds

| `kind` | Purpose |
|---|---|
| `general` | General explanatory note. |
| `definition` | Clarifies the meaning of a model element. |
| `design_rationale` | Explains why a design decision was made. |
| `implementation_note` | Provides implementation guidance. |
| `constraint` | States a rule or limitation. |
| `warning` | Highlights a risk or potential misuse. |
| `todo` | Marks unresolved work. |
| `question` | Records an open design question. |
| `example` | Provides an illustrative example. |
| `review` | Records a review observation. |

### 16.4 Comment targets

`target` MUST contain an `elementId` for a classifier, package, relationship, constraint, scenario, or state machine. It MAY additionally contain:

- `memberId` — a property, method, parameter, or enum value ID within a classifier;
- `stepOrder` — a scenario step number when the comment targets a step;
- `diagramId` — a diagram ID when the comment is attached to a diagram;
- `field` — an optional field name to which the comment specifically applies.

A comment MUST resolve to a valid target. When the target is a method parameter, `elementId` identifies the classifier and `memberId` identifies the parameter. Implementations SHOULD avoid ambiguous target combinations.

### 16.5 Diagram notes

A diagram MAY contain visual note objects for comments that need a specific position or connector. These notes are presentation objects; the canonical comment text remains in the top-level `comments` array.

## 17. Diagrams and Rendering Instructions

The `diagrams` array describes one or more visual projections of the model. A diagram references model elements by ID; it does not redefine them.

### 17.1 Diagram structure

```json
{
  "id": "diagram.class-overview",
  "type": "class",
  "title": "Class overview",
  "notation": "oop-json",
  "elements": [
    { "ref": "class.order-service" },
    { "ref": "interface.order-repository" }
  ],
  "relationships": ["rel.service-repository"],
  "layout": {
    "direction": "left_to_right",
    "mode": "auto"
  },
  "display": {
    "showProperties": true,
    "showMethods": true,
    "showVisibility": true,
    "showTypes": true,
    "showRelationshipLabels": true,
    "showMultiplicities": true,
    "showComments": true
  },
  "notes": []
}
```

### 17.2 Diagram fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique diagram ID. |
| `type` | string | `class`, `package`, `object`, `component`, `sequence`, `state`, or `overview`. |
| `title` | string | Diagram title. |
| `notation` | string | Rendering profile; use `oop-json` for the standard profile. |
| `elements` | array | Classifier or model-element references included in the diagram. |
| `relationships` | array | Relationship IDs included in the diagram. |
| `layout` | object | Layout direction and layout mode. |
| `display` | object | Visibility options for diagram details. |
| `notes` | array | Positioned note references or diagram-only notes. |

### 17.3 Layout options

Recommended `layout.direction` values:

- `top_to_bottom`
- `bottom_to_top`
- `left_to_right`
- `right_to_left`
- `radial`
- `free`

Recommended `layout.mode` values:

- `auto`
- `manual`

In manual mode, an element presentation MAY define `position: {"x": 120, "y": 80}`. Coordinates are renderer units and have no semantic meaning.

### 17.4 Display options

Recommended Boolean options:

- `showProperties`
- `showMethods`
- `showVisibility`
- `showTypes`
- `showRelationshipLabels`
- `showMultiplicities`
- `showStereotypes`
- `showComments`
- `showExternalActors`

Missing options SHOULD be treated as renderer defaults. A renderer SHOULD provide a readable default rather than requiring every flag to be specified.

## 18. Standard Class-Box Notation

A class box is rendered in up to three semantic compartments:

```text
«stereotype»
ClassName
------------------------------
- propertyName: Type
+ readonly id: UUID
------------------------------
+ methodName(value: Type): ReturnType
# calculate(): decimal
```

### 18.1 Classifier header

The header SHOULD show, in order:

1. classifier stereotype(s), if any;
2. classifier name;
3. generic parameters, if any;
4. relevant classifier modifiers such as `abstract` or `sealed`.

Examples:

```text
«interface»
PaymentStrategy
```

```text
abstract class BaseHandler<T>
```

### 18.2 Property row

Recommended rendering order:

`[visibility] [modifiers] name: Type [= default]`

Example:

```text
- readonly id: UUID
+ static DEFAULT_LIMIT: integer = 100
```

### 18.3 Method row

Recommended rendering order:

`[visibility] [modifiers] name(parameter: Type, ...): ReturnType`

Example:

```text
+ async execute(command: Command): Promise<Result>
# calculateTax(amount: decimal): decimal
```

A renderer MAY abbreviate long signatures, but MUST retain access to the complete model data. If a classifier has no properties or methods, the renderer MAY omit the corresponding empty compartment.

### 18.4 Visual modifier conventions

Recommended class-diagram conventions:

| Meaning | Rendering |
|---|---|
| Public member | `+` prefix |
| Private member | `-` prefix |
| Protected member | `#` prefix |
| Package member | `~` prefix |
| Static member | Underlined name or `{static}` |
| Abstract classifier/member | Italic name or `{abstract}` |
| Read-only property | `{readonly}` |
| Final member | `{final}` |
| Deprecated member | `{deprecated}` |

Textual markers SHOULD be used when the renderer cannot guarantee typography such as italics or underlining.

## 19. Relationship Rendering Rules

The standard renderer SHOULD use these conventions consistently:

| Relationship | Line | Arrowhead / marker | Direction |
|---|---|---|---|
| Inheritance | Solid | Hollow triangle | Derived → Base |
| Realization | Dashed | Hollow triangle | Implementor → Interface |
| Association | Solid | Optional open arrow | Navigability direction |
| Aggregation | Solid | Hollow diamond at whole | Whole → Part |
| Composition | Solid | Filled diamond at whole | Whole → Part |
| Dependency | Dashed | Open arrow | Client → Supplier |
| Usage | Dashed | Open arrow, `«use»` | User → Used element |
| Creation | Dashed | Open arrow, `«create»` | Creator → Created type |
| Call | Solid or dashed | Open arrow, `«call»` | Caller → Callee |
| Delegation | Solid | Open arrow, `«delegate»` | Delegator → Delegate |
| Publish | Solid | Open arrow, `«publish»` | Publisher → Event target |
| Subscribe | Dashed | Open arrow, `«subscribe»` | Subscriber → Publisher/event source |

Relationship labels MUST NOT replace the relationship's `kind`. A renderer MUST use the explicit `kind` to determine its line and marker.

## 20. IDs, References, and Naming Rules

1. Every `id` MUST be unique across the entire document, not merely within its local array.
2. IDs SHOULD be stable across revisions. Renaming an element SHOULD NOT require changing its ID.
3. IDs SHOULD use lowercase, dot-separated names such as `class.order-service`, `method.order.create`, and `rel.order-invoice`.
4. Names are human-readable labels and MAY change independently of IDs.
5. All references MUST resolve to an existing element of the expected kind.
6. A deleted element's ID MUST NOT be silently reused for a different semantic element.
7. Names SHOULD use the naming convention of the modeled project, while IDs SHOULD remain predictable and tool-friendly.

## 21. Validation Rules

A conforming validator SHOULD check the following:

- The root is a valid JSON object and `standard.version` is supported.
- Required root, classifier, member, relationship, and comment fields exist.
- IDs are unique throughout the document.
- Every `packageId`, relationship endpoint, diagram reference, pattern participant, scenario participant, and comment target resolves.
- `kind`, `visibility`, `modifiers`, and action values use supported values or are explicitly treated as extensions.
- `returnType` is present for every method; methods without a return value use `void`.
- Every property and parameter has a type expression.
- Relationship endpoints are compatible with the relationship kind.
- Inheritance does not create a cycle.
- Multiplicity values are valid and `max` is not lower than `min`.
- A composition relationship does not introduce contradictory ownership in the same model unless explicitly documented.
- Scenario steps have unique, ordered positions within their scenario.
- State transitions reference existing states.
- Comments resolve to valid targets.
- Diagram references point to model elements and relationships that exist.

A validator SHOULD report errors with a JSON path, for example:

```text
/model/relationships/2/to:
  Reference "interface.payment-gateway" does not resolve to a classifier.
```

Unknown extension fields SHOULD produce warnings only when they conflict with a known field or violate a declared extension contract.

## 22. Extension Mechanism

Projects MAY define custom metadata, stereotypes, relationship kinds, or rendering hints. Extensions MUST NOT redefine the semantics of a core field.

Recommended extension locations:

- `extensions` at the document root for vendor or project metadata;
- `annotations` on classifiers and members for local semantic metadata;
- `extensions` within a diagram for renderer-specific presentation settings.

Custom values SHOULD be namespaced to avoid collisions, for example:

```json
{
  "name": "com.example.persistence",
  "values": {
    "table": "orders",
    "aggregateRoot": true
  }
}
```

A tool that does not understand an extension SHOULD preserve it when possible and MUST NOT interpret it as a core OOP-JSON feature.

## 23. Complete Example: Strategy Design Pattern

The following example is a complete compact OOP-JSON document. It describes a Strategy pattern, its participants, types, operations, relationships, scenario, comments, and class diagram.

```json
{
  "standard": {
    "name": "OOP JSON Standard",
    "version": "1.0.0"
  },
  "document": {
    "id": "pattern.strategy",
    "title": "Strategy Design Pattern",
    "description": "Interchangeable algorithms behind a common contract.",
    "language": "en",
    "kind": "design_pattern",
    "status": "approved"
  },
  "model": {
    "packages": [
      {
        "id": "pkg.strategy",
        "name": "strategy",
        "namespace": "Patterns.Strategy",
        "description": "Strategy pattern example."
      }
    ],
    "pattern": {
      "name": "Strategy",
      "category": "behavioral",
      "intent": "Define a family of interchangeable algorithms, encapsulate each one, and make them interchangeable.",
      "problem": "A context must perform an operation using one of several algorithm variants without being coupled to their concrete implementations.",
      "solution": "Define a common strategy interface, implement each algorithm as a concrete strategy, and let the context delegate the operation to the selected strategy.",
      "applicability": [
        "Several algorithm variants are required.",
        "The algorithm should be replaceable at runtime.",
        "The context should not contain conditional logic for every algorithm."
      ],
      "consequences": {
        "benefits": [
          "Algorithms can be added or changed independently.",
          "The context depends on an abstraction rather than concrete implementations.",
          "Each algorithm can be tested independently."
        ],
        "tradeoffs": [
          "The model introduces additional types and indirection.",
          "A client or configuration mechanism must select the strategy."
        ]
      },
      "participants": [
        {
          "classifierId": "class.context",
          "role": "Context",
          "responsibility": "Maintains a strategy reference and delegates algorithm execution."
        },
        {
          "classifierId": "interface.strategy",
          "role": "Strategy",
          "responsibility": "Defines the common algorithm contract."
        },
        {
          "classifierId": "class.concrete-a",
          "role": "ConcreteStrategyA",
          "responsibility": "Implements the first algorithm variant."
        },
        {
          "classifierId": "class.concrete-b",
          "role": "ConcreteStrategyB",
          "responsibility": "Implements the second algorithm variant."
        }
      ]
    },
    "classifiers": [
      {
        "id": "class.context",
        "name": "Context",
        "kind": "class",
        "packageId": "pkg.strategy",
        "visibility": "public",
        "stereotypes": ["context"],
        "responsibility": "Delegates work to the currently selected strategy.",
        "properties": [
          {
            "id": "prop.context.strategy",
            "name": "strategy",
            "visibility": "private",
            "type": "Strategy",
            "description": "The strategy selected for the current operation."
          }
        ],
        "methods": [
          {
            "id": "method.context.set-strategy",
            "name": "setStrategy",
            "kind": "method",
            "visibility": "public",
            "parameters": [
              {
                "id": "param.context.strategy",
                "name": "strategy",
                "type": "Strategy",
                "required": true
              }
            ],
            "returnType": "void"
          },
          {
            "id": "method.context.execute",
            "name": "execute",
            "kind": "method",
            "visibility": "public",
            "parameters": [
              {
                "id": "param.context.input",
                "name": "input",
                "type": "string",
                "required": true
              }
            ],
            "returnType": "string"
          }
        ]
      },
      {
        "id": "interface.strategy",
        "name": "Strategy",
        "kind": "interface",
        "packageId": "pkg.strategy",
        "visibility": "public",
        "responsibility": "Defines an interchangeable algorithm.",
        "methods": [
          {
            "id": "method.strategy.execute",
            "name": "execute",
            "kind": "method",
            "visibility": "public",
            "parameters": [
              {
                "id": "param.strategy.input",
                "name": "input",
                "type": "string",
                "required": true
              }
            ],
            "returnType": "string",
            "description": "Executes the algorithm using the supplied input."
          }
        ]
      },
      {
        "id": "class.concrete-a",
        "name": "ConcreteStrategyA",
        "kind": "class",
        "packageId": "pkg.strategy",
        "visibility": "public",
        "methods": [
          {
            "id": "method.concrete-a.execute",
            "name": "execute",
            "kind": "method",
            "visibility": "public",
            "modifiers": ["override"],
            "parameters": [
              {
                "id": "param.concrete-a.input",
                "name": "input",
                "type": "string",
                "required": true
              }
            ],
            "returnType": "string"
          }
        ]
      },
      {
        "id": "class.concrete-b",
        "name": "ConcreteStrategyB",
        "kind": "class",
        "packageId": "pkg.strategy",
        "visibility": "public",
        "methods": [
          {
            "id": "method.concrete-b.execute",
            "name": "execute",
            "kind": "method",
            "visibility": "public",
            "modifiers": ["override"],
            "parameters": [
              {
                "id": "param.concrete-b.input",
                "name": "input",
                "type": "string",
                "required": true
              }
            ],
            "returnType": "string"
          }
        ]
      }
    ],
    "relationships": [
      {
        "id": "rel.context-strategy",
        "kind": "association",
        "from": "class.context",
        "to": "interface.strategy",
        "fromEnd": {
          "role": "context",
          "multiplicity": { "min": 1, "max": 1 }
        },
        "toEnd": {
          "role": "strategy",
          "multiplicity": { "min": 1, "max": 1 },
          "navigable": true
        },
        "navigability": "from_to",
        "description": "The context holds one strategy reference."
      },
      {
        "id": "rel-a-realizes-strategy",
        "kind": "realization",
        "from": "class.concrete-a",
        "to": "interface.strategy"
      },
      {
        "id": "rel-b-realizes-strategy",
        "kind": "realization",
        "from": "class.concrete-b",
        "to": "interface.strategy"
      }
    ],
    "scenarios": [
      {
        "id": "scenario.execute-strategy",
        "name": "Execute selected strategy",
        "goal": "Run the currently selected algorithm.",
        "steps": [
          {
            "order": 1,
            "actor": "class.context",
            "action": "call",
            "target": "interface.strategy",
            "methodId": "method.strategy.execute",
            "message": "execute(input)",
            "result": "strategyResult"
          },
          {
            "order": 2,
            "actor": "interface.strategy",
            "action": "return",
            "target": "class.context",
            "message": "Return the algorithm result."
          }
        ]
      }
    ]
  },
  "diagrams": [
    {
      "id": "diagram.strategy.class",
      "type": "class",
      "title": "Strategy Pattern — Class Diagram",
      "notation": "oop-json",
      "elements": [
        { "ref": "class.context" },
        { "ref": "interface.strategy" },
        { "ref": "class.concrete-a" },
        { "ref": "class.concrete-b" }
      ],
      "relationships": [
        "rel.context-strategy",
        "rel-a-realizes-strategy",
        "rel-b-realizes-strategy"
      ],
      "layout": {
        "direction": "top_to_bottom",
        "mode": "auto"
      },
      "display": {
        "showProperties": true,
        "showMethods": true,
        "showVisibility": true,
        "showTypes": true,
        "showRelationshipLabels": true,
        "showMultiplicities": true,
        "showComments": true
      }
    }
  ],
  "comments": [
    {
      "id": "comment.strategy.abstraction",
      "target": {
        "elementId": "interface.strategy",
        "memberId": "method.strategy.execute"
      },
      "kind": "design_rationale",
      "severity": "info",
      "text": "The context calls the interface contract and does not need to know which concrete strategy is active.",
      "format": "plain",
      "language": "en"
    },
    {
      "id": "comment.strategy.extension",
      "target": {
        "elementId": "class.context"
      },
      "kind": "implementation_note",
      "severity": "info",
      "text": "A new algorithm can be added by implementing Strategy; the Context does not need to be modified.",
      "format": "plain",
      "language": "en"
    }
  ]
}
```

## 24. Recommended Authoring Workflow

When creating an OOP-JSON document, follow this order:

1. **Define document metadata.** Set the title, kind, language, and document status.
2. **Define packages.** Establish logical namespaces before adding classifiers.
3. **Define classifiers.** Add classes, interfaces, enums, and external types with stable IDs.
4. **Define members.** Describe properties, methods, parameters, types, and modifiers.
5. **Define relationships.** Add inheritance, realization, composition, association, and dependencies using explicit endpoint IDs.
6. **Describe the pattern.** For a pattern document, define its intent, problem, solution, participants, consequences, and applicability.
7. **Describe collaboration.** Add scenarios or state machines when static structure is insufficient.
8. **Add comments.** Attach rationale, constraints, warnings, and implementation notes to precise targets.
9. **Define diagrams.** Select the elements and relationships to show and set presentation preferences.
10. **Validate references and semantics.** Check IDs, references, relationship direction, multiplicities, and required fields before rendering or sharing.

## 25. Scope Boundaries

OOP-JSON 1.0.0 is intended for object-oriented class and pattern descriptions. It does not define:

- a programming language or executable runtime;
- a complete UML replacement;
- a database schema language;
- a source-code serialization format;
- a formal behavioral verification language;
- a mandatory visual layout algorithm;
- a mandatory implementation mapping for every programming language.

These capabilities may be added through future versions or namespaced extensions.

## 26. Versioning and Compatibility

The standard version uses `MAJOR.MINOR.PATCH`:

- **MAJOR:** incompatible changes to core structure or semantics;
- **MINOR:** backward-compatible additions to the standard;
- **PATCH:** clarifications and corrections that do not change the data model.

A document MUST declare the version it targets. Tools SHOULD reject unsupported major versions, MAY accept newer minor versions when unknown fields can be preserved, and SHOULD report unsupported features rather than silently discarding them.

---

## 27. Quick Reference

| Need | OOP-JSON location |
|---|---|
| Describe a class or interface | `model.classifiers[]` |
| Describe a property | `classifier.properties[]` |
| Describe a method | `classifier.methods[]` |
| Describe a method parameter | `method.parameters[]` |
| Describe a generic type | `typeParameters[]` and type expression |
| Describe inheritance | `model.relationships[]` with `kind: inheritance` |
| Describe interface implementation | `kind: realization` |
| Describe association / aggregation / composition | `kind: association`, `aggregation`, or `composition` |
| Describe dependency or usage | `kind: dependency` or `usage` |
| Describe a pattern's purpose and participants | `model.pattern` |
| Describe runtime collaboration | `model.scenarios[]` |
| Describe lifecycle states | `model.stateMachines[]` |
| Describe an explanatory comment | Root `comments[]` |
| Describe a class diagram | Root `diagrams[]` with `type: class` |
| Add custom metadata | `annotations[]` or `extensions` |

**Core rule:** the model is the source of truth. Diagrams, rendered comments, and generated documentation are views derived from the structured JSON model.

======================================================================
PART 1 — CATALOGUE METHODOLOGY AND FIVE-LANGUAGE RULES
======================================================================

## 1.1 Classification Model

| Category | Scope | Typical model |
|---|---|---|
| Creational | Object creation and lifecycle control. | Factories, builders, prototypes, instances. |
| Structural | Composition and relationships among types and objects. | Adapters, wrappers, trees, facades. |
| Behavioral | Collaboration, responsibility, and algorithm selection. | Strategies, handlers, commands, observers. |
| Architectural | High-level organization of an application or system. | Layers, modules, services, ports and adapters. |
| Integration | Communication and coordination across boundaries. | Gateways, brokers, messages, sagas. |
| Concurrency | Parallel execution and synchronization. | Queues, pools, actors, locks, event loops. |
| Data Access | Persistence, querying, mapping, and caching. | Repositories, mappers, units of work. |
| Security | Identity, access, trust, and protection controls. | Authentication, authorization, policy models. |
| Resilience | Fault containment, recovery, and overload management. | Circuit breakers, retries, failover. |
| Testing | Test isolation, structure, and verification. | Doubles, fixtures, contracts, page objects. |

The classic GoF catalogue consists of exactly 23 object-oriented design patterns in the Creational, Structural, and Behavioral categories. Other entries in this document are broader architecture or engineering patterns, styles, principles, or practices. They are retained because they are important in practical software design, not because all belong to the original GoF taxonomy.

## 1.2 Five-Language Implementation Standard

Every fully expanded pattern article MUST provide examples in all five languages when a meaningful implementation in that language exists.

| Language | Required idiomatic considerations |
|---|---|
| C# | Interfaces, abstract classes, records, generics, delegates, events, nullable reference types, async/await, dependency injection, and .NET lifetime semantics. |
| C++ | RAII, value semantics, virtual dispatch, templates/concepts, smart pointers, move semantics, const-correctness, ownership, and object lifetime. |
| Python | Duck typing, protocols, ABCs, dataclasses, generators, context managers, type hints, and explicit resource management. |
| TypeScript | Structural typing, interfaces, classes, generics, discriminated unions, strict null checking, module boundaries, and async/await. |
| JavaScript | Prototypes, classes as prototype-based syntax, closures, modules, functions as values, promises, event-loop behavior, and runtime validation. |

Cross-language examples MUST preserve the same essential intent and observable behavior, but MUST NOT force identical syntax or artificial class hierarchies across languages.

For architecture and infrastructure patterns, examples SHOULD demonstrate the language's practical role in the system (for example, a service boundary, adapter, message handler, worker, or policy evaluator). They MUST NOT fabricate an object-oriented class diagram when the concept is more accurately represented as components, processes, messages, or deployment units.

## 1.3 OOP-JSON Application Rules

Every fully expanded pattern model SHOULD use the following elements from Part 0:

- `document.kind` SHOULD be `design_pattern`.
- `model.pattern` MUST define the intent, problem, solution, and category.
- `model.classifiers` MUST identify the principal participants when the pattern is object-oriented.
- `model.relationships` MUST define inheritance, realization, association, aggregation, composition, and dependencies explicitly where applicable.
- `model.scenarios` SHOULD describe interaction order when collaboration is essential.
- `model.stateMachines` SHOULD be used when lifecycle state is central to the pattern.
- `comments` SHOULD explain design rationale, constraints, and non-obvious responsibilities.
- `diagrams` MUST reference the exact IDs in the model and MUST NOT invent relationships.

For system-level patterns, use packages, components, external actors, scenarios, message flows, and state machines as appropriate. A class diagram is not mandatory when another model better represents the concept.

## 1.4 Code Example Quality Rules

Examples MUST be focused and understandable. Before an example is marked verified, it MUST be compiled or executed in a declared toolchain.

Examples SHOULD:

- Include the relevant contracts and concrete participants.
- Show how the pattern is instantiated or composed.
- Include a usage example and expected behavior where practical.
- Define resource ownership and disposal where relevant.
- Address thread safety for shared mutable state.
- Address cancellation, deadlines, and failure semantics in asynchronous examples.
- Avoid hard-coded credentials, secrets, cryptographic keys, or production tokens.
- Include tests for normal and important edge cases.

A code excerpt MUST NOT be described as production-ready merely because it demonstrates the central mechanism.


======================================================================
PART 2 — PATTERN CATALOGUE
======================================================================

# Software Design Patterns

## Overview

Software design patterns are reusable, proven approaches to recurring
problems in software design. They provide a shared vocabulary for
discussing object creation, component structure, behavior, system
architecture, integration, concurrency, data access, security,
resilience, and testing.

This reference groups commonly used patterns by their primary purpose.
Some patterns appear in more than one category because they solve
related problems at different levels of a system.

------------------------------------------------------------------------

## 1. Creational Patterns

**Purpose:** Creational patterns govern how objects are created. They
separate object construction from object usage, reduce coupling to
concrete implementations, and make object creation easier to configure
and extend.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **Singleton**                       Ensures that a class has only one
                                      instance and provides a shared
                                      access point to it.

  **Factory Method**                  Defines an interface for creating
                                      an object while allowing subclasses
                                      or specialized implementations to
                                      decide which concrete type to
                                      instantiate.

  **Abstract Factory**                Creates families of related objects
                                      without exposing their concrete
                                      classes.

  **Builder**                         Constructs complex objects step by
                                      step, allowing different
                                      configurations or representations.

  **Prototype**                       Creates new objects by copying
                                      existing instances rather than
                                      constructing them from scratch.
  -----------------------------------------------------------------------

## 2. Structural Patterns

**Purpose:** Structural patterns describe how classes, objects, and
components are composed. They help build larger structures from smaller
parts while keeping interfaces compatible and dependencies manageable.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **Adapter**                         Converts one interface into another
                                      interface expected by a client,
                                      allowing otherwise incompatible
                                      components to work together.

  **Bridge**                          Separates an abstraction from its
                                      implementation so that both can
                                      evolve independently.

  **Composite**                       Organizes objects into tree
                                      structures and lets clients treat
                                      individual objects and compositions
                                      uniformly.

  **Decorator**                       Adds responsibilities to an object
                                      dynamically without modifying its
                                      original class.

  **Facade**                          Provides a simplified interface to
                                      a complex subsystem.

  **Flyweight**                       Reduces memory usage by sharing
                                      common, reusable state across many
                                      fine-grained objects.

  **Proxy**                           Provides a substitute or
                                      intermediary that controls access
                                      to another object, for example for
                                      lazy loading, access control,
                                      caching, or remote access.
  -----------------------------------------------------------------------

## 3. Behavioral Patterns

**Purpose:** Behavioral patterns define how objects communicate,
distribute responsibilities, and implement algorithms. They help reduce
direct dependencies and make interactions and business logic easier to
change.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **Chain of Responsibility**         Passes a request through a sequence
                                      of handlers until one of them
                                      handles it or the chain ends.

  **Command**                         Encapsulates an operation as an
                                      object, making it possible to
                                      queue, log, schedule, parameterize,
                                      or undo actions.

  **Interpreter**                     Defines a representation of a
                                      language grammar and an interpreter
                                      for evaluating expressions in that
                                      language.

  **Iterator**                        Provides sequential access to
                                      elements of a collection without
                                      exposing its internal
                                      representation.

  **Mediator**                        Centralizes communication between
                                      components so they do not need to
                                      depend directly on one another.

  **Memento**                         Captures and restores an object's
                                      internal state without exposing its
                                      implementation details.

  **Observer**                        Notifies dependent objects when the
                                      state of a subject changes.

  **State**                           Changes an object's behavior when
                                      its internal state changes.

  **Strategy**                        Encapsulates interchangeable
                                      algorithms and allows the algorithm
                                      used by a client to be selected or
                                      changed independently.

  **Template Method**                 Defines the skeleton of an
                                      algorithm in a base class while
                                      allowing subclasses to implement or
                                      override individual steps.

  **Visitor**                         Adds operations to a set of object
                                      types without changing the classes
                                      that make up the object structure.
  -----------------------------------------------------------------------

## 4. Architectural Patterns

**Purpose:** Architectural patterns define the high-level organization
of an application or system. They establish major components,
responsibility boundaries, dependency direction, and the way large parts
of a system collaborate.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **Model--View--Controller (MVC)**   Separates application data and
                                      domain behavior (Model), user
                                      interface (View), and input
                                      coordination (Controller).

  **Model--View--Presenter (MVP)**    Separates the view from
                                      presentation logic by placing that
                                      logic in a Presenter that
                                      coordinates the view and model.

  **Model--View--ViewModel (MVVM)**   Separates UI presentation state
                                      into a ViewModel, often using data
                                      binding between the View and
                                      ViewModel.

  **Layered Architecture**            Organizes an application into
                                      layers with distinct
                                      responsibilities, such as
                                      presentation, application, domain,
                                      and infrastructure.

  **Clean Architecture**              Separates business rules from
                                      delivery mechanisms and
                                      infrastructure, with dependencies
                                      directed toward the inner business
                                      layers.

  **Hexagonal Architecture (Ports and Adapters)**
                                      Isolates the application core
                                      behind ports and uses adapters to
                                      connect external systems,
                                      frameworks, and interfaces.

  **Onion Architecture**              Places domain logic at the center
                                      of concentric layers, keeping
                                      infrastructure and external
                                      concerns on the outside.

  **Modular Monolith**                Structures a single deployable
                                      application as separate,
                                      well-bounded modules with explicit
                                      interfaces and controlled
                                      dependencies.

  **Microservices Architecture**      Splits a system into independently
                                      deployable services organized
                                      around business capabilities or
                                      bounded contexts.

  **Event-Driven Architecture**       Coordinates components through the
                                      production, publication, and
                                      consumption of events.

  **Pipe and Filter**                 Processes data through a sequence
                                      of independent stages, where each
                                      filter transforms input and passes
                                      output to the next stage.

  **Command Query Responsibility
  Segregation (CQRS)**                Separates operations that change
                                      state (commands) from operations
                                      that read state (queries).

  **Event Sourcing**                  Stores state changes as an
                                      append-only sequence of events from
                                      which current or historical state
                                      can be reconstructed.

  **Serverless Architecture**         Builds application capabilities
                                      using managed, event-triggered
                                      execution environments without
                                      directly managing the underlying
                                      servers.

  **Plugin Architecture**             Allows an application to be
                                      extended through independently
                                      developed and loaded plugins that
                                      integrate through defined extension
                                      points.
  -----------------------------------------------------------------------

## 5. Integration and Communication Patterns

**Purpose:** Integration patterns define how independent applications,
services, and subsystems exchange information and coordinate work. They
help manage differences in interfaces, communication styles,
reliability, and deployment boundaries.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **API Gateway**                     Provides a unified entry point for
                                      clients and routes requests to the
                                      appropriate backend services.

  **Backend for Frontend (BFF)**      Provides a backend interface
                                      tailored to the needs of a
                                      particular client application or
                                      user experience.

  **Message Broker**                  Routes and delivers messages
                                      between independent producers and
                                      consumers.

  **Publish--Subscribe**              Allows publishers to emit messages
                                      or events without knowing which
                                      subscribers will receive them.

  **Request--Reply**                  Implements a communication exchange
                                      in which a requester sends a
                                      message and receives a correlated
                                      response.

  **Saga**                            Coordinates a distributed business
                                      transaction as a sequence of local
                                      transactions, with compensating
                                      actions for failures.

  **Strangler Fig**                   Replaces a legacy system
                                      incrementally by routing selected
                                      functionality to a new
                                      implementation over time.

  **Anti-Corruption Layer**           Translates between an external
                                      system's model and the
                                      application's own domain model,
                                      preventing external concepts from
                                      leaking into the domain.

  **Bulkhead**                        Cross-reference: see the canonical
                                      Resilience / Bulkhead specification
                                      in Part 6.5.2. This integration
                                      catalogue entry is not a second
                                      definition.

  **Circuit Breaker**                 Cross-reference: see the canonical
                                      Resilience / Circuit Breaker
                                      specification in Part 6.5.2. This
                                      entry is not a second definition.

  **Retry**                           Cross-reference: see Resilience /
                                      Retry with Backoff in Part 6.5.6.
                                      Backoff, jitter, and retry budgets
                                      are covered there.

  **Timeout**                         Places an upper bound on how long
                                      an operation or remote call may
                                      wait for completion.

  **Idempotency**                     Ensures that repeating an operation
                                      has the same intended effect as
                                      performing it once, preventing
                                      duplicate side effects.
  -----------------------------------------------------------------------

## 6. Concurrency Patterns

**Purpose:** Concurrency patterns organize parallel and asynchronous
work, coordinate access to shared state, and manage execution resources.
They help systems use available resources efficiently while avoiding
race conditions and excessive contention.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **Producer--Consumer**              Decouples the creation of work from
                                      its processing through a shared
                                      queue or buffer.

  **Thread Pool**                     Reuses a bounded set of worker
                                      threads to execute multiple tasks
                                      without creating a new thread for
                                      every task.

  **Worker Pool**                     Distributes tasks among a group of
                                      workers that process work
                                      independently.

  **Fork--Join**                      Splits a task into smaller subtasks
                                      that can run concurrently and
                                      combines their results.

  **Read--Write Lock**                Allows multiple concurrent readers
                                      while coordinating exclusive access
                                      for writers.

  **Monitor**                         Combines shared state, mutual
                                      exclusion, and condition-based
                                      coordination to control concurrent
                                      access.

  **Future / Promise**                Represents a value that may become
                                      available after an asynchronous
                                      operation completes.

  **Reactor**                         Uses an event loop to dispatch
                                      readiness events to handlers,
                                      supporting scalable event-driven
                                      I/O.

  **Proactor**                        Dispatches completion events after
                                      asynchronous I/O operations have
                                      finished.

  **Actor Model**                     Structures computation as isolated
                                      actors that communicate by
                                      exchanging messages rather than
                                      directly sharing mutable state.

  **Semaphore**                       Limits the number of concurrent
                                      operations that can access a
                                      resource or enter a critical
                                      section.

  **Double-Checked Locking**          Reduces synchronization overhead
                                      during lazy initialization by
                                      checking initialization state
                                      before and after acquiring a lock;
                                      it must be implemented with correct
                                      memory-model guarantees.
  -----------------------------------------------------------------------

## 7. Data Access and Persistence Patterns

**Purpose:** Data access patterns standardize how application code
reads, writes, queries, maps, and caches persistent data. They separate
domain logic from storage details and help control transaction
boundaries and performance.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **Repository**                      Provides a collection-like
                                      interface for accessing domain
                                      objects while encapsulating
                                      persistence operations.

  **Unit of Work**                    Tracks changes made during a
                                      business operation and coordinates
                                      their persistence, commonly within
                                      a transaction.

  **Data Mapper**                     Separates in-memory domain objects
                                      from the database schema by mapping
                                      between the two.

  **Active Record**                   Combines a data object's state with
                                      methods for querying and persisting
                                      the corresponding database record.

  **Table Data Gateway**              Provides an object that
                                      encapsulates database operations
                                      for a particular table or data
                                      source.

  **Identity Map**                    Ensures that a given database
                                      identity maps to a single in-memory
                                      object instance within a defined
                                      context.

  **Lazy Loading**                    Defers loading related data until
                                      the application actually accesses
                                      it.

  **Eager Loading**                   Loads required related data in
                                      advance, often reducing repeated
                                      database round trips.

  **Data Transfer Object (DTO)**      Carries data between layers or
                                      services without exposing domain
                                      behavior or persistence details.

  **Specification**                   Encapsulates a reusable business
                                      rule or selection criterion that
                                      can be combined and evaluated.

  **Query Object**                    Represents a query as a separate
                                      object, keeping query construction
                                      and execution distinct from
                                      business logic.

  **Cache-Aside**                     Checks the cache first, loads data
                                      from the source when it is missing,
                                      and then populates the cache.

  **Write-Through Cache**             Writes data to the cache and the
                                      backing store as part of the same
                                      logical write operation.

  **Write-Behind Cache**              Acknowledges writes to the cache
                                      first and persists them to the
                                      backing store asynchronously later.
  -----------------------------------------------------------------------

## 8. Security Patterns

**Purpose:** Security patterns establish consistent mechanisms for
identity verification, access decisions, privilege management, and
layered protection. They help ensure that users and system components
can access only the resources and operations they are permitted to use.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **Authentication**                  Verifies the identity of a user,
                                      service, or other system
                                      participant.

  **Authorization**                   Determines which actions an
                                      authenticated identity is allowed
                                      to perform on particular resources.

  **Role-Based Access Control         Assigns permissions to roles and
  (RBAC)**                            grants users access through their
                                      assigned roles.

  **Attribute-Based Access Control    Makes access decisions using
  (ABAC)**                            attributes of the subject,
                                      resource, action, and environment.

  **Policy-Based Access Control**     Centralizes access rules in
                                      policies that can be evaluated
                                      consistently across an application.

  **Least Privilege**                 Gives each user, process, or
                                      component only the permissions
                                      required to perform its
                                      responsibilities.

  **Defense in Depth**                Uses multiple independent security
                                      controls so that failure of one
                                      control does not expose the entire
                                      system.

  **Zero Trust**                      Requires explicit verification and
                                      context-aware authorization rather
                                      than trusting users or components
                                      solely because of their network
                                      location.

  **Secure Proxy**                    Mediates access to protected
                                      resources and applies security
                                      checks or filtering before
                                      forwarding requests.

  **Token-Based Authentication**      Uses security tokens to represent
                                      authenticated identity or delegated
                                      authority when accessing services.
  -----------------------------------------------------------------------

## 9. Resilience and Fault-Tolerance Patterns

**Purpose:** Resilience patterns help software remain available and
recover gracefully when dependencies fail, resources become overloaded,
or operations encounter transient errors.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **Circuit Breaker**                 Stops repeated calls to an
                                      unhealthy dependency, reducing
                                      cascading failures and allowing
                                      recovery.

  **Retry with Backoff**              Repeats transiently failing
                                      operations with increasing delays,
                                      often including jitter to avoid
                                      synchronized retry bursts.

  **Fallback**                        Uses an alternative response or
                                      execution path when the primary
                                      operation cannot complete.

  **Bulkhead**                        Isolates resource pools or
                                      workloads to contain failures and
                                      prevent resource exhaustion from
                                      spreading.

  **Rate Limiting**                   Restricts the number of requests
                                      accepted within a defined time
                                      interval.

  **Load Shedding**                   Rejects or discards selected work
                                      during overload to preserve the
                                      system's ability to handle critical
                                      requests.

  **Health Check**                    Exposes or evaluates component
                                      health so that operators and
                                      orchestration systems can detect
                                      failures.

  **Graceful Degradation**            Preserves essential functionality
                                      while reducing or disabling
                                      non-critical capabilities during
                                      partial failure or overload.

  **Failover**                        Switches operation to a standby or
                                      alternate component when the
                                      primary component fails.

  **Watchdog**                        Monitors a component for hangs or
                                      lack of progress and triggers a
                                      recovery action when necessary.
  -----------------------------------------------------------------------

## 10. Testing Patterns

**Purpose:** Testing patterns organize test setup, isolate dependencies,
verify component behavior, and make software easier to validate. They
support reliable unit, integration, contract, and user-interface
testing.

  -----------------------------------------------------------------------
  Pattern                             Purpose
  ----------------------------------- -----------------------------------
  **Test Double**                     Replaces a real dependency with a
                                      test-specific substitute.

  **Mock Object**                     Simulates a dependency and records
                                      interactions so that a test can
                                      verify expected calls and
                                      arguments.

  **Stub**                            Supplies predetermined responses to
                                      calls made during a test.

  **Fake**                            Provides a simplified but working
                                      implementation of a dependency,
                                      such as an in-memory repository.

  **Dependency Injection**            Supplies dependencies from outside
                                      a component, making implementations
                                      easier to replace in tests.

  **Test Fixture**                    Establishes the data and
                                      environment required for a test or
                                      group of tests.

  **Arrange--Act--Assert (AAA)**      Structures a test into setup,
                                      execution of the behavior, and
                                      verification of the result.

  **Page Object Model**               Encapsulates page elements and user
                                      actions in page objects to make UI
                                      automation more maintainable.

  **Contract Testing**                Verifies that communicating
                                      services or components conform to
                                      an agreed interface and interaction
                                      contract.

  **Golden Master**                   Compares current output with a
                                      previously captured reference
                                      output to detect unintended
                                      changes.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## Practical Notes

-   Patterns are tools, not mandatory rules. Apply them when they solve
    a real design or operational problem.
-   A pattern should not be introduced solely because it is familiar or
    popular; unnecessary abstractions increase complexity.
-   Several patterns can be combined. For example, a service may use
    Repository and Unit of Work for persistence, Strategy for business
    rules, and Circuit Breaker for remote dependencies.
-   The GoF classification consists of the 23 patterns in the
    Creational, Structural, and Behavioral groups. The additional groups
    in this document cover broader architectural and engineering
    practices; they are not all part of the original GoF catalog.
-   Some entries, such as Dependency Injection, DTO, Retry, Timeout, and
    Authentication, are widely used design or engineering
    patterns/practices, although they are not all formal GoF design
    patterns.
======================================================================
PART 3 — STANDARD PATTERN ARTICLE TEMPLATE
======================================================================

Every fully expanded pattern article SHOULD follow this structure. A section MAY be marked “Not applicable” only when the reason is explained.

```text
PATTERN NAME
│
├── 1. Identity
│   ├── Name
│   ├── Category
│   ├── Pattern type
│   ├── Aliases
│   └── Status / references
│
├── 2. Intent
├── 3. Problem
├── 4. Context and Motivation
├── 5. Solution
├── 6. Participants and Responsibilities
├── 7. OOP-JSON Model
│   ├── Classifiers / Components
│   ├── Properties
│   ├── Methods / Contracts
│   ├── Relationships
│   ├── Scenarios
│   └── Comments / Constraints
├── 8. Diagram Specification
├── 9. Collaboration or Lifecycle Flow
├── 10. Implementations
│   ├── C#
│   ├── C++
│   ├── Python
│   ├── TypeScript
│   └── JavaScript
├── 11. Usage Example and Expected Result
├── 12. Applicability
├── 13. When Not to Use
├── 14. Benefits
├── 15. Trade-Offs
├── 16. Common Mistakes
└── 17. Related Patterns
```

## 3.1 Required Identity Fields

| Field | Meaning |
|---|---|
| Pattern name | Canonical name used throughout the catalogue. |
| Category | One of the defined catalogue groups. |
| Pattern type | GoF design pattern, architectural pattern, architectural style, integration pattern, concurrency pattern, data access pattern, security principle, resilience pattern, testing pattern, or engineering practice. |
| Intent | One-sentence statement of the pattern's purpose. |
| Primary scope | Object, class hierarchy, module, process, service boundary, system, or test. |

## 3.2 Required Model Content

For a class-oriented pattern, the OOP-JSON model MUST identify:

- Each participant class and interface.
- The responsibility of each participant.
- Publicly relevant properties and methods.
- Method parameters and return types.
- Inheritance and interface realization.
- Associations and dependencies.
- Multiplicity and navigability where meaningful.
- Comments explaining important design decisions.

For a system-oriented pattern, the model SHOULD identify:

- Packages and components.
- External actors and systems.
- Ports, adapters, channels, or service contracts.
- Message or request direction.
- Collaboration scenarios.
- State transitions and failure paths where relevant.

## 3.3 Diagram Requirements

The diagram MUST be a projection of the OOP-JSON model.

Use the following visual representations as appropriate:

- Class diagram for class structure and object relationships.
- Package or component diagram for module and system boundaries.
- Sequence or interaction diagram for collaboration order.
- State diagram for lifecycle transitions.
- Deployment or topology view for distributed systems.

The notation MUST remain consistent with Part 0. A visual label cannot override the semantic relationship kind in JSON.


======================================================================
PART 4 — PATTERN RELATIONSHIPS AND SELECTION GUIDANCE
======================================================================

## 4.1 Common Pattern Compositions

| Composition | Why It Is Used | Main Caution |
|---|---|---|
| Factory Method + Strategy | A factory selects and constructs an algorithm implementation. | Do not hide strategy selection in an opaque global factory. |
| Abstract Factory + Dependency Injection | A composition root selects a compatible product family. | Keep family selection outside domain logic. |
| Decorator + Strategy | A selected behavior is wrapped with logging, caching, or validation. | Preserve the component contract and wrapper ordering. |
| Composite + Iterator | Tree structures are traversed uniformly. | Define mutation behavior during iteration. |
| Command + Memento | Commands and snapshots support undo/redo. | Define reversibility and history limits. |
| Observer + Event-Driven Architecture | Subscribers react to published changes. | Manage subscriptions, delivery guarantees, and duplicate events. |
| Repository + Unit of Work | Domain access and transaction persistence are coordinated. | Avoid redundant abstraction over a trivial data layer. |
| Adapter + Anti-Corruption Layer | External protocols and models are translated at a boundary. | Do not leak external types into the domain. |
| Retry + Circuit Breaker | Transient failures are retried while persistent failures are contained. | Use deadlines, jitter, budgets, and idempotency. |
| Bulkhead + Rate Limiting | Resource isolation and admission control protect capacity. | Monitor rejected work and tune limits from observed load. |
| CQRS + Event Sourcing | Write-side events and read-side projections are separated. | Adds operational complexity and eventual consistency. |

## 4.2 Common Confusions

| Similar Concepts | Distinction |
|---|---|
| Adapter vs Facade | Adapter changes an interface; Facade simplifies access to a subsystem. |
| Decorator vs Proxy | Decorator adds responsibilities; Proxy controls access or lifecycle. |
| Strategy vs State | Strategy selects an algorithm; State changes behavior as lifecycle state changes. |
| Factory Method vs Abstract Factory | Factory Method creates one product through an overridable operation; Abstract Factory creates a family of related products. |
| Aggregation vs Composition | Aggregation is weak whole-part association; composition implies lifecycle ownership. |
| Observer vs Publish-Subscribe | Observer often has direct subject-to-observer links; Publish-Subscribe usually introduces a broker/topic boundary. |
| Retry vs Circuit Breaker | Retry repeats an operation; Circuit Breaker stops calls when a dependency is unhealthy. |
| Microservices vs Modular Monolith | Microservices are independently deployable processes; a modular monolith has one deployment unit. |
| CQRS vs Event Sourcing | CQRS separates read and write models; Event Sourcing stores changes as events. They may be used independently. |

## 4.3 Selection Questions

Before choosing a pattern, answer:

1. What concrete design pressure or recurring problem exists?
2. Is the problem local to an object, a module, a service boundary, or the whole system?
3. Which responsibilities must change independently?
4. Which dependency direction should be enforced?
5. What lifecycle, ownership, consistency, concurrency, or failure rules matter?
6. Does the pattern reduce total complexity compared with a direct implementation?
7. Can the pattern be tested and observed clearly?

A pattern SHOULD NOT be selected because it is fashionable or appears in a catalogue. A simpler direct design is preferable when it satisfies the requirements with fewer concepts.


======================================================================
PART 5 — VALIDATION AND QUALITY REQUIREMENTS
======================================================================

## 5.1 Model Validation

- [ ] JSON is syntactically valid.
- [ ] Root metadata and standard version are declared.
- [ ] Every ID is unique throughout the document.
- [ ] All references resolve to valid elements.
- [ ] Types, visibility, modifiers, and relationship kinds are valid.
- [ ] Relationship directions match the standard.
- [ ] Multiplicities are internally consistent.
- [ ] Inheritance is acyclic.
- [ ] Composition ownership is consistent.
- [ ] Comments target real model elements.
- [ ] Diagrams reference existing model elements and relationships.
- [ ] Scenario steps are ordered and valid.
- [ ] State transitions reference existing states.

## 5.2 Pattern Validation

- [ ] Intent describes one clear design purpose.
- [ ] Problem explains the design pressure that makes the pattern useful.
- [ ] Solution maps to the named participants.
- [ ] Benefits and trade-offs are both present.
- [ ] Contraindications and common mistakes are documented.
- [ ] Related patterns are distinguished, not merely listed.
- [ ] The classification correctly distinguishes patterns, styles, principles, and practices.

## 5.3 Implementation Validation

- [ ] All five language versions express the same core behavior.
- [ ] Examples use idiomatic language features.
- [ ] Ownership and lifecycle are explicit.
- [ ] Async examples define cancellation and failure behavior.
- [ ] Concurrency examples define synchronization and memory visibility.
- [ ] Security examples use safe abstractions and no embedded secrets.
- [ ] Code has been compiled or executed in the declared toolchain before being labeled verified.

## 5.4 Duplicate and Overlap Policy

| Earlier overlap | Canonical entry | Cross-reference |
|---|---|---|
| Circuit Breaker in Integration and Resilience | Resilience / Circuit Breaker | Integration failure handling. |
| Bulkhead in Integration and Resilience | Resilience / Bulkhead | Service dependency isolation. |
| Retry and Retry with Backoff | Resilience / Retry | Backoff is a variant. |
| Dependency Injection in Testing | Design technique / Dependency Injection | Testing enabler, not exclusively a testing pattern. |
| Zero Trust, Least Privilege, Defense in Depth | Security principles / approaches | Not GoF object patterns. |
| Serverless, Microservices | Architectural styles | Not class-level design patterns. |

## 5.5 Versioning Policy

The embedded OOP-JSON Standard is version 1.0.0. The catalogue document is version 2.0.0. These versions are independent.

A change to the catalogue text or code examples does not automatically change the OOP-JSON standard version. A change to OOP-JSON core structure or semantics requires a standard version update.


======================================================================
APPENDIX A — LANGUAGE-SPECIFIC IMPLEMENTATION GUIDANCE
======================================================================

## A.1 C#

Use interfaces for stable contracts, sealed classes when inheritance is not intended, records for value-like data, and dependency injection at composition boundaries. Consider nullable reference types and cancellation tokens for asynchronous APIs. Avoid static global access unless singleton lifetime is genuinely part of the requirement.

## A.2 C++

Prefer value semantics when practical. Use RAII for resource acquisition and release. Express ownership through values, references, `std::unique_ptr`, or `std::shared_ptr` deliberately. Virtual interfaces require virtual destructors when deletion through a base pointer is possible. Templates and concepts can provide compile-time polymorphism where runtime polymorphism is unnecessary.

## A.3 Python

Use protocols for structural contracts where appropriate and ABCs when runtime-enforced abstract behavior is useful. Use dataclasses for data-focused types. Prefer context managers for resource lifetime and generators for lazy traversal. Keep monkey-patching and metaprogramming out of basic examples unless they are central to the pattern.

## A.4 TypeScript

Enable strict type checking. Use interfaces and type aliases for contracts, generics for reusable algorithms, discriminated unions for explicit states, and modules to protect boundaries. Remember that TypeScript types are erased at runtime: validate untrusted input explicitly.

## A.5 JavaScript

Use modules to control dependencies and closures or classes according to the abstraction required. Classes remain prototype-based under the language model. Validate external data at runtime. Distinguish event-loop concurrency from parallel CPU work, and define subscription cleanup and async error handling.


======================================================================
PART 6 — EXPANDED PATTERN SPECIFICATIONS
======================================================================

## 6.1 How to Read the Specifications

Each entry distinguishes the problem, the mechanism, the collaboration model, applicability, costs, failure modes, and verification approach. The 23 entries in Sections 6.2–6.4 are the canonical Gang of Four (GoF) object-oriented patterns. The broader catalogue in Section 6.5 preserves the remaining architecture and engineering topics while classifying them correctly.

A pattern is not a recipe that must be applied. It is a named design option with forces, consequences, and a context. Choose the smallest design that satisfies the actual requirement. A simple function, module, data structure, or direct dependency is often better than a pattern-shaped abstraction.

The GoF catalogue has 23 patterns across Creational, Structural, and Behavioral groups. The canonical source is Gamma, Helm, Johnson, and Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software* (1994). This reference uses independent explanations and examples; it does not reproduce the book's text. [Publisher overview](https://www.pearson.com/en-us/subject-catalog/p/design-patterns-elements-of-reusable-object-oriented-software/P200000009480).

### Common specification fields

- **Intent:** the stable purpose of the pattern.
- **Problem and forces:** the recurring design tension.
- **Participants:** the roles required by the pattern, not mandatory class names.
- **Collaboration:** how participants interact at runtime.
- **Applicability:** observable conditions that justify the pattern.
- **Do not use when:** conditions in which complexity exceeds benefit.
- **Consequences:** benefits and liabilities introduced by the pattern.
- **Implementation notes:** language-neutral decisions and language-specific concerns.
- **Verification:** behaviors and edge cases that should be tested.
- **Related patterns:** alternatives or complementary designs.

The compact OOP-JSON fragments below are role-level model excerpts. The complete canonical example and full OOP-JSON grammar remain in Part 0. IDs are illustrative and must be unique within the containing OOP-JSON document.

------------------------------------------------------------------------

## 6.2 Creational Patterns

### 6.2.1 Singleton

**Intent.** Ensure one instance per defined scope and provide controlled access to it.

**Problem and forces.** Several callers need access to the same coordinated resource or process-wide service. Creation must be controlled, but global access creates hidden coupling and lifetime ambiguity.

**Participants.** `Singleton` (instance owner), client, and optionally a composition root or lifecycle manager.

**Mechanism.** Restrict construction; publish an instance through a thread-safe initialization path; define the lifetime scope explicitly. “One instance” must mean one per process, container, tenant, application host, or another precise boundary.

**Applicability.** The resource genuinely represents shared identity or coordinated state; creating multiple instances would violate an invariant; lifecycle and concurrency can be controlled.

**Do not use when.** The object is stateless, ordinary dependency injection is sufficient, tests need independent instances, multiple tenants require isolation, or global access would conceal dependencies.

**Consequences.** Simplifies access and coordinates a unique resource; introduces global state, lifecycle coupling, test interference, and possible contention.

**Implementation notes.** C#: prefer a DI container singleton lifetime or `Lazy<T>` when a true process singleton is needed. C++: use a function-local static or an explicit owner; account for destruction order. Python: module-level instance or a carefully synchronized factory. TypeScript/JavaScript: module caching gives module-scoped identity, not necessarily cross-worker or cross-process identity.

**OOP-JSON model.**
```json
{
  "pattern": {"name":"Singleton","category":"creational","intent":"Control construction so the defined scope has one shared instance."},
  "classifiers": [
    {"id":"class.singleton","name":"Registry","kind":"class","methods":[{"id":"method.instance","name":"instance","kind":"method","visibility":"public","modifiers":["static"],"returnType":"Registry"}]}
  ],
  "relationships": []
}
```

**Verification.** Concurrent first access returns the same reference; initialization happens once; shutdown behavior is defined; tests can replace or reset the dependency without contaminating other tests.

**Related.** Dependency Injection, Multiton (specialized alternative), Object Pool (different lifecycle goal).

### 6.2.2 Factory Method

**Intent.** Define a creation operation in a creator abstraction and let a concrete creator decide which product implementation is instantiated.

**Problem and forces.** Client logic needs products behind a stable contract, but construction varies by configuration, environment, or extension point.

**Participants.** `Product`, `ConcreteProduct`, `Creator`, and `ConcreteCreator`.

**Mechanism.** Client calls a creation hook on the creator abstraction. A concrete creator returns a product satisfying the product contract. The creator may perform additional workflow around creation.

**Applicability.** Subclasses or plug-ins must select product types; construction is part of an extensible workflow; callers should not depend on concrete product types.

**Do not use when.** A simple constructor or injected delegate is enough; the hierarchy exists solely to select one class; product creation does not vary.

**Consequences.** Moves concrete construction out of clients and supports extension; can create parallel creator/product hierarchies and increase type count.

**OOP-JSON model.**
```json
{
  "pattern":{"name":"Factory Method","category":"creational","intent":"Delegate product selection to a creator specialization."},
  "classifiers":[
    {"id":"interface.product","name":"Product","kind":"interface"},
    {"id":"class.concrete-product","name":"ConcreteProduct","kind":"class"},
    {"id":"class.creator","name":"Creator","kind":"abstract_class","methods":[{"id":"method.factory","name":"createProduct","kind":"method","visibility":"protected","returnType":"Product"}]},
    {"id":"class.concrete-creator","name":"ConcreteCreator","kind":"class"}
  ],
  "relationships":[
    {"id":"rel.realizes","kind":"realization","from":"class.concrete-product","to":"interface.product"},
    {"id":"rel.creator-inheritance","kind":"inheritance","from":"class.concrete-creator","to":"class.creator"}
  ]
}
```

**Verification.** Each concrete creator returns a valid product; client behavior is independent of concrete product type; creation failures propagate or are represented consistently.

**Related.** Abstract Factory, Builder, Prototype, Dependency Injection.

### 6.2.3 Abstract Factory

**Intent.** Create families of related products without exposing their concrete classes.

**Problem and forces.** Components must be mutually compatible (for example, controls from one UI theme or clients for one storage provider). Mixing products from different families must be prevented.

**Participants.** `AbstractFactory`, `ConcreteFactoryA/B`, abstract product interfaces, and concrete products.

**Mechanism.** A factory exposes one creation method per product role. Each concrete factory returns a consistent family. The client consumes only abstract product contracts.

**Applicability.** Multiple product families exist; family consistency is an invariant; new families are more common than new product kinds.

**Do not use when.** There is only one family, product types change more often than families, or the methods merely wrap trivial constructors.

**Consequences.** Guarantees family compatibility and isolates concrete types; adding a new product kind requires changes to every factory.

**Verification.** A family produces compatible products; no family leaks concrete types to clients; invalid mixed configurations are impossible or rejected.

**Related.** Factory Method, Builder, Dependency Injection, Bridge.

### 6.2.4 Builder

**Intent.** Construct a complex object in controlled steps while separating construction from the final representation.

**Problem and forces.** Many optional parameters, ordering constraints, validation rules, or multiple representations make constructors difficult to read and maintain.

**Participants.** `Builder`, `ConcreteBuilder` (optional), `Director` (optional), and `Product`.

**Mechanism.** The caller supplies required values and invokes named steps; the builder validates accumulated state and produces an immutable or finalized product. A director is useful only when a repeatable construction sequence exists.

**Applicability.** Objects have several construction steps; invalid intermediate states must not escape; multiple representations share a construction process.

**Do not use when.** A small immutable object has only two or three required fields; named arguments or a record initializer are clearer.

**Consequences.** Improves readability and validation; adds a builder API and may duplicate product fields.

**Verification.** Required fields are enforced; invalid combinations fail early; `build()` cannot produce an invalid object; builder reuse semantics are explicit.

**Related.** Factory Method, Abstract Factory, Fluent Interface, Prototype.

### 6.2.5 Prototype

**Intent.** Create objects by copying an existing configured instance.

**Problem and forces.** Construction is expensive or configuration-rich, and callers need another instance with the same baseline state.

**Participants.** `Prototype`, `ConcretePrototype`, and clone requester/registry.

**Mechanism.** A prototype exposes an explicit copy operation. The copy contract states whether nested mutable members are shared, shallow-copied, or deep-copied.

**Applicability.** Existing instances encode reusable configuration; concrete types are discovered dynamically; object setup is more expensive than copying.

**Do not use when.** Object graphs contain unclear ownership, external handles, locks, file descriptors, or resources that cannot be safely copied.

**Consequences.** Avoids repeated setup and hides concrete constructors; cloning semantics and identity can be subtle.

**Verification.** Mutating a clone does not mutate the source where isolation is promised; immutable members may be shared; resource ownership is never duplicated unsafely.

**Related.** Builder, Factory Method, Copy Constructor, Serialization.

------------------------------------------------------------------------

## 6.3 Structural Patterns

### 6.3.1 Adapter

**Intent.** Make an existing component usable through the interface expected by a client.

**Problem and forces.** Two APIs have incompatible method names, data shapes, protocols, or error semantics.

**Participants.** `Target`, `Adaptee`, `Adapter`, and `Client`.

**Mechanism.** The adapter implements the target contract and translates calls, values, errors, units, and lifecycle semantics to the adaptee.

**Applicability.** Integrating legacy or third-party APIs; isolating vendor-specific SDKs; translating a protocol at a boundary.

**Do not use when.** The underlying contract is unsafe or semantically incompatible and translation would conceal data loss; a direct API migration is cheaper.

**Consequences.** Protects clients from external changes; creates an additional translation layer that can lose information or obscure failures.

**OOP-JSON model.**
```json
{"pattern":{"name":"Adapter","category":"structural","intent":"Translate the target contract to an adaptee API."},"classifiers":[{"id":"interface.target","name":"Target","kind":"interface"},{"id":"class.adaptee","name":"LegacyService","kind":"class"},{"id":"class.adapter","name":"LegacyAdapter","kind":"class"}],"relationships":[{"id":"rel.adapter-target","kind":"realization","from":"class.adapter","to":"interface.target"},{"id":"rel.adapter-adaptee","kind":"association","from":"class.adapter","to":"class.adaptee"}]}
```

**Verification.** Contract mapping is complete; error, timeout, cancellation, and null semantics are preserved; translation is tested with representative legacy responses.

**Related.** Facade, Bridge, Decorator, Anti-Corruption Layer.

### 6.3.2 Bridge

**Intent.** Separate an abstraction from its implementation so both dimensions can vary independently.

**Problem and forces.** Two independent axes of variation would otherwise create a combinatorial inheritance hierarchy.

**Participants.** `Abstraction`, `RefinedAbstraction`, `Implementor`, and `ConcreteImplementor`.

**Mechanism.** The abstraction holds an implementor contract and delegates low-level work. Each axis evolves through composition rather than subclass multiplication.

**Applicability.** UI abstraction differs from rendering backend; device commands vary independently from remote control abstraction; multiple platform implementations are expected.

**Do not use when.** There is only one dimension of variation or the indirection has no practical extension value.

**Consequences.** Reduces subclass explosion and supports independent evolution; can increase conceptual indirection.

**Verification.** All abstraction variants work with all compatible implementors; abstraction logic does not depend on a concrete backend.

**Related.** Adapter, Strategy, Abstract Factory, Dependency Injection.

### 6.3.3 Composite

**Intent.** Treat individual objects and compositions uniformly through a common component contract.

**Problem and forces.** Clients need to operate on tree-shaped structures without branching on leaf versus container.

**Participants.** `Component`, `Leaf`, `Composite`, and `Client`.

**Mechanism.** Composite nodes hold children and delegate or aggregate operations recursively. Tree ownership, cycle prevention, and mutation semantics must be explicit.

**Applicability.** File systems, UI trees, organizational hierarchies, expression trees, nested menus.

**Do not use when.** The domain is a graph rather than a tree, node roles have incompatible semantics, or recursive calls risk unbounded traversal.

**Consequences.** Simplifies recursive clients; may over-generalize leaf interfaces and requires cycle/depth safeguards.

**Verification.** Empty composite behavior is defined; leaf and composite contracts are consistent; cycles are prevented or detected; deep trees are handled safely.

**Related.** Visitor, Iterator, Decorator, Interpreter.

### 6.3.4 Decorator

**Intent.** Add responsibilities to an object by wrapping it while preserving its interface.

**Problem and forces.** Optional behaviors must be combined without creating a subclass for every combination.

**Participants.** `Component`, `ConcreteComponent`, `Decorator`, and `ConcreteDecorator`.

**Mechanism.** Each decorator implements the same component contract, holds another component, and adds behavior before or after delegation.

**Applicability.** Streams, middleware, notification pipelines, instrumentation, compression, authorization wrappers.

**Do not use when.** Ordering is unclear, wrappers are invisible to debugging, or a simple composition pipeline is sufficient.

**Consequences.** Behavior composes at runtime; wrapper order affects semantics and object identity can become obscured.

**Verification.** Each wrapper delegates exactly as specified; disposal/cancellation pass through; ordering and exception behavior are tested.

**Related.** Proxy, Adapter, Chain of Responsibility, Middleware.

### 6.3.5 Facade

**Intent.** Provide a simpler, cohesive entry point to a complex subsystem.

**Problem and forces.** Clients must coordinate many subsystem types and understand internal sequencing.

**Participants.** `Facade`, `SubsystemA/B/...`, and `Client`.

**Mechanism.** The facade exposes task-oriented operations and delegates to subsystem services. It should not absorb the subsystem's entire domain model.

**Applicability.** Legacy subsystem integration, application service boundary, simplifying a complex SDK.

**Do not use when.** It becomes a universal god object or merely duplicates every subsystem method.

**Consequences.** Reduces client coupling; risks concentrating too much responsibility in one class.

**Verification.** Facade operations preserve subsystem invariants; failures are reported without hiding partial side effects; tests cover orchestration boundaries.

**Related.** Adapter, Mediator, API Gateway, Service Layer.

### 6.3.6 Flyweight

**Intent.** Reduce memory by sharing intrinsic state among many logical objects and keeping extrinsic state outside shared instances.

**Problem and forces.** Very large populations of similar objects repeat immutable data.

**Participants.** `Flyweight`, `ConcreteFlyweight`, `FlyweightFactory`, and client-held extrinsic state.

**Mechanism.** The factory interns or caches immutable shared objects by a stable key. Per-use state is passed into operations or stored by the client.

**Applicability.** Glyphs, map tiles, syntax tokens, repeated immutable metadata.

**Do not use when.** Object population is small, shared objects contain mutable contextual state, or synchronization cost outweighs memory savings.

**Consequences.** Saves memory; introduces key design, cache lifetime, and immutability requirements.

**Verification.** Shared state is immutable; cache keys cover all intrinsic properties; per-use state never leaks between clients.

**Related.** Immutable Object, Object Pool, Prototype, Cache.

### 6.3.7 Proxy

**Intent.** Provide a surrogate that controls access to another object.

**Problem and forces.** Access needs lazy initialization, authorization, caching, remote transport, logging, or lifecycle control.

**Participants.** `Subject`, `RealSubject`, `Proxy`, and `Client`.

**Mechanism.** Proxy and real subject satisfy the same contract. The proxy applies the relevant policy and delegates when permitted.

**Applicability.** Lazy expensive objects, remote references, protected resources, caching, instrumentation.

**Do not use when.** The proxy alters semantics invisibly, causes re-entrant calls, or hides latency and failure behavior.

**Consequences.** Centralizes access policy and defers work; introduces an extra hop and can mislead callers about latency or availability.

**Verification.** Authorization is checked on every relevant path; cache invalidation is correct; remote errors/timeouts are visible; lazy construction happens once where promised.

**Related.** Decorator, Adapter, Secure Proxy, Virtual Proxy, Remote Proxy.

------------------------------------------------------------------------

## 6.4 Behavioral Patterns

### 6.4.1 Chain of Responsibility

**Intent.** Pass a request through an ordered sequence of handlers until one or more handlers process it.

**Problem and forces.** Sender should not know the concrete receiver; routing depends on runtime conditions or layered policies.

**Participants.** `Handler`, `ConcreteHandler`, `Successor`, and `Client`.

**Mechanism.** Each handler decides to handle, reject, or forward. The contract must specify whether processing stops at the first handler or continues through the chain.

**Applicability.** Validation pipelines, middleware, approval flows, event filters.

**Do not use when.** Deterministic routing is better represented by a direct dispatcher or a switch with a closed set of cases.

**Consequences.** Decouples sender and receiver; request handling can be difficult to trace and may fall through unhandled.

**Verification.** Order is deterministic; terminal behavior is defined; errors and cancellation stop or continue according to policy.

**Related.** Decorator, Command, Mediator, Middleware.

### 6.4.2 Command

**Intent.** Encapsulate a request as an object so it can be queued, logged, retried, scheduled, or undone.

**Problem and forces.** The invoker should not depend on a receiver's details; operations need history or deferred execution.

**Participants.** `Command`, `ConcreteCommand`, `Receiver`, `Invoker`, and optionally `History`.

**Mechanism.** A concrete command stores the receiver and immutable operation arguments. `execute` invokes the receiver. Undo requires an explicit compensation or captured prior state.

**Applicability.** Undo/redo, job queues, menu actions, audit logs, transaction orchestration.

**Do not use when.** A direct function call is enough or command objects are never stored, inspected, queued, or composed.

**Consequences.** Decouples execution from invocation; adds types and forces precise failure/undo semantics.

**Verification.** Commands are deterministic where possible; retries do not duplicate side effects; undo is tested against partial failure.

**Related.** Memento, Strategy, Queue-Based Load Leveling, Saga.

### 6.4.3 Interpreter

**Intent.** Represent a small language grammar as a structure and evaluate sentences in that language.

**Problem and forces.** A domain-specific language has a small, stable grammar and expressions need evaluation.

**Participants.** `AbstractExpression`, `TerminalExpression`, `NonterminalExpression`, `Context`, and parser/builder.

**Mechanism.** Parse or construct an expression tree, then evaluate it against an explicit context. For larger or evolving grammars, use a parser generator or compiler architecture instead.

**Applicability.** Small query languages, rule expressions, filters, policy DSLs.

**Do not use when.** Grammar is large, ambiguous, security-sensitive without strict validation, or requires sophisticated diagnostics and optimization.

**Consequences.** Grammar rules are explicit and composable; one class per grammar rule may become unwieldy.

**Verification.** Grammar precedence, invalid input, resource limits, and evaluation determinism are tested.

**Related.** Composite, Visitor, Specification, Parser/AST.

### 6.4.4 Iterator

**Intent.** Traverse a collection without exposing its internal representation.

**Problem and forces.** Clients need a consistent traversal protocol for different collection structures.

**Participants.** `Iterator`, `ConcreteIterator`, `Aggregate`, and `ConcreteAggregate`.

**Mechanism.** Iterator tracks traversal state and exposes a next/current protocol. Fail-fast, snapshot, or weakly consistent mutation semantics must be chosen.

**Applicability.** Custom collections, lazy sequences, tree traversal, external data streams.

**Do not use when.** The language's native iteration protocol already solves the problem or a simple index is enough.

**Consequences.** Separates traversal from storage; mutation behavior and iterator lifetime can be subtle.

**Verification.** Empty collection, exhaustion, nested iteration, mutation during traversal, and resource disposal are tested.

**Related.** Composite, Visitor, Generator, Cursor.

### 6.4.5 Mediator

**Intent.** Centralize complex communication among a set of collaborating objects.

**Problem and forces.** Peer-to-peer dependencies create a dense network of references and coordination logic.

**Participants.** `Mediator`, `ConcreteMediator`, and `Colleague` objects.

**Mechanism.** Colleagues report events to the mediator, which coordinates reactions. The mediator should orchestrate, not become the owner of every business rule.

**Applicability.** UI widget coordination, workflow orchestration, chat room coordination.

**Do not use when.** The mediator becomes a god object or a simple event bus is enough.

**Consequences.** Reduces peer coupling; centralizes complexity and can become a bottleneck.

**Verification.** Event loops and re-entrancy are controlled; all relevant colleague states are covered; mediator responsibilities remain bounded.

**Related.** Observer, Facade, Command, Event Bus.

### 6.4.6 Memento

**Intent.** Capture and restore an object's state without exposing internal representation.

**Problem and forces.** The system needs undo, snapshots, checkpoints, or rollback while preserving encapsulation.

**Participants.** `Originator`, `Memento`, and `Caretaker`.

**Mechanism.** Originator creates an opaque immutable snapshot and later restores from it. Caretaker stores snapshots but does not inspect their contents.

**Applicability.** Undo/redo, editor history, workflow checkpoints, local rollback.

**Do not use when.** State is huge, external side effects cannot be reversed, or a durable event log is more suitable.

**Consequences.** Preserves encapsulation; snapshots may consume memory and require versioning.

**Verification.** Restoring a snapshot recreates the expected state; snapshots do not alias mutable internals; schema evolution is addressed for persisted snapshots.

**Related.** Command, Event Sourcing, Snapshot, Prototype.

### 6.4.7 Observer

**Intent.** Notify interested dependents when a subject changes state or emits an event.

**Problem and forces.** Producers should not depend on concrete consumers, and consumers may subscribe dynamically.

**Participants.** `Subject`/`Publisher`, `Observer`/`Subscriber`, and subscription token/registry.

**Mechanism.** Subscribers register and receive notifications. Delivery may be synchronous or asynchronous; ordering, back-pressure, exceptions, and unsubscribe behavior must be specified.

**Applicability.** UI events, domain notifications, in-process event distribution.

**Do not use when.** A direct call is clearer, delivery guarantees must be durable, or there is no safe lifecycle for subscriptions.

**Consequences.** Reduces coupling; creates hidden control flow and potential memory leaks or event storms.

**Verification.** Unsubscribe works; observer exceptions do not corrupt the publisher; ordering and re-entrancy are defined; subscriber lifetime is bounded.

**Related.** Mediator, Publish–Subscribe, Event-Driven Architecture, Reactive Streams.

### 6.4.8 State

**Intent.** Allow an object's behavior to vary with its internal state by delegating state-specific behavior to state objects.

**Problem and forces.** Conditional branches over a state variable are repeated across operations and state transitions are difficult to validate.

**Participants.** `Context`, `State`, and `ConcreteState` objects.

**Mechanism.** Context delegates operations to the current state; state objects define legal behavior and may request transitions. A transition table can be clearer for simple finite state machines.

**Applicability.** Protocols, order lifecycles, connection states, workflow entities.

**Do not use when.** There are only two simple branches or state changes are not behaviorally meaningful.

**Consequences.** Localizes state behavior and transitions; increases type count and can make transitions implicit.

**Verification.** Every allowed transition is tested; invalid transitions are rejected; terminal states and re-entry are defined.

**Related.** Strategy, State Machine, Template Method.

### 6.4.9 Strategy

**Intent.** Encapsulate interchangeable algorithms behind a common contract.

**Problem and forces.** A context contains multiple algorithm branches, and algorithms should vary independently from the caller.

**Participants.** `Context`, `Strategy`, and `ConcreteStrategy` implementations.

**Mechanism.** Context delegates to an injected strategy. Selection belongs at a composition/configuration boundary, not in the strategy itself.

**Applicability.** Pricing, sorting, routing, serialization, validation, and policy evaluation variants.

**Do not use when.** There is one stable algorithm or a small local conditional is more readable.

**Consequences.** Supports extension and independent tests; adds an abstraction and requires strategy selection.

**Verification.** Each strategy obeys the same contract; edge conditions and equivalence expectations are tested; context does not inspect concrete types.

**Related.** State, Template Method, Factory Method, Policy Object.

### 6.4.10 Template Method

**Intent.** Define an algorithm skeleton in a base abstraction while allowing selected steps to vary in subclasses.

**Problem and forces.** Several algorithms share an invariant sequence but differ at controlled steps.

**Participants.** `AbstractClass`, `ConcreteClass`, template operation, and primitive operations/hooks.

**Mechanism.** Base class owns the invariant ordering and calls overridable steps. Hooks should be narrow and documented.

**Applicability.** Stable processing pipelines, framework lifecycle hooks, common import/export flow.

**Do not use when.** Composition or a Strategy object would be easier to vary or the inheritance hierarchy is already constrained.

**Consequences.** Enforces a common sequence; creates inheritance coupling and risks fragile base classes.

**Verification.** Required step ordering cannot be bypassed; overrides respect pre/postconditions; hook defaults are safe.

**Related.** Strategy, Factory Method, Chain of Responsibility.

### 6.4.11 Visitor

**Intent.** Add operations to an object structure without changing the element classes, using element-specific dispatch.

**Problem and forces.** The element hierarchy is stable but new operations are frequently added.

**Participants.** `Visitor`, `ConcreteVisitor`, `Element`, `ConcreteElement`, and object structure.

**Mechanism.** Each element accepts a visitor and dispatches to its matching visitor method. This is commonly double dispatch.

**Applicability.** Compilers/ASTs, document trees, stable domain object hierarchies with many external operations.

**Do not use when.** New element types are frequent, data ownership is unstable, or simple pattern matching is clearer in the language.

**Consequences.** Makes new operations easy to add; adding a new element type changes every visitor contract.

**Verification.** Every element/visitor combination is handled; default behavior for unknown types is explicit; traversal order is tested.

**Related.** Interpreter, Composite, Iterator, Pattern Matching.

------------------------------------------------------------------------

## 6.5 Extended Architecture and Engineering Pattern Specifications

The following entries are part of the reference catalogue but are not presented as GoF class patterns. Their canonical models are component, message, state, policy, data-flow, or test-structure models as appropriate. Repeated entries such as `Bulkhead`, `Circuit Breaker`, and `Retry` are defined once here and cross-referenced in the catalogue.

### 6.5.1 Presentation and Application Architecture

#### Model–View–Controller (MVC)

**Intent.** Separate domain/application state, presentation, and input coordination. **Model:** domain state and operations; **View:** renders output; **Controller:** translates user input into application actions. The exact ownership varies by framework; avoid placing domain invariants exclusively in controllers. Use for request/response or UI flows with meaningful separation. Avoid introducing three layers for a trivial screen. Test domain rules independently, controller mapping separately, and rendered behavior at integration level. Common risk: duplicated state and controllers that become business-logic containers.

#### Model–View–Presenter (MVP)

The Presenter owns presentation coordination and communicates through a view interface, making the view comparatively passive and testable. Use where the UI framework makes direct view testing difficult. Avoid when the framework's native state/binding model already provides a simpler architecture. Test Presenter behavior with a fake view and separately verify actual UI binding.

#### Model–View–ViewModel (MVVM)

The ViewModel exposes presentation state and commands to a View, often via data binding/reactivity. Use for stateful UIs with clear binding support. Avoid duplicating domain models or treating ViewModels as persistence entities. Test state transitions, validation, asynchronous loading, cancellation, and stale response handling.

#### Layered Architecture

Organize the system into layers such as presentation, application, domain, and infrastructure. Dependencies should follow explicit direction rules; a layer must not bypass another without a documented reason. Use when responsibility separation and team ownership benefit from stable layers. Avoid excessive pass-through layers and cyclic dependencies. Validate allowed dependency direction in build tooling where possible.

#### Clean Architecture

Keep business rules independent of delivery mechanisms and infrastructure. Source-code dependencies point inward toward policy/domain abstractions; outer adapters implement interfaces owned by inner policies. Use when business rules must survive framework, database, or transport changes. Avoid interpreting it as a requirement for a large number of interfaces or folders. Verify dependency direction, domain isolation, and use-case boundary tests.

#### Hexagonal Architecture (Ports and Adapters)

Model the application core behind ports; inbound adapters invoke application use cases and outbound adapters implement ports needed by the core. Use when external systems or delivery mechanisms vary. Avoid creating ports for every trivial call. Contract-test adapters and test the core without infrastructure.

#### Onion Architecture

Place domain model and domain services at the center, with application services and infrastructure on outer rings. Dependencies point inward. Use where rich domain rules should remain independent. Avoid treating ring count as a goal; use a clear dependency policy instead. Validate that domain packages do not import infrastructure frameworks.

#### Modular Monolith

Deploy one application while enforcing independent modules, explicit APIs, data ownership, and dependency rules. Use when operational simplicity is valuable but domain boundaries need protection. Avoid shared mutable tables and unrestricted cross-module imports. Test module contracts and enforce boundaries in CI.

#### Microservices Architecture

Decompose a system into independently deployable services aligned to business capabilities or bounded contexts, each with explicit ownership and communication contracts. Use only when independent deployment, scaling, fault isolation, or team autonomy justifies distributed-system cost. Avoid premature decomposition, shared databases, and synchronous call chains with unbounded depth. Verify service contracts, operational readiness, security, observability, and failure behavior.

#### Event-Driven Architecture

Producers publish events representing facts; consumers react asynchronously through event channels or brokers. Define event ownership, schema evolution, delivery guarantees, ordering, duplicate handling, and replay policy. Use for temporal decoupling and fan-out. Avoid eventing when a direct synchronous operation is simpler. Test idempotent consumers, poison-message handling, and eventual consistency.

#### Pipe and Filter

Compose independent transformation stages connected by well-defined data contracts. Use for streaming, ETL, compiler pipelines, and media processing. Specify framing, back-pressure, error channels, ordering, and resource lifetime. Avoid when global coordination or transactional behavior spans every stage. Test each filter and end-to-end composition.

#### Command Query Responsibility Segregation (CQRS)

Separate state-changing commands from read queries, with distinct models where their needs differ. CQRS does not require event sourcing or microservices. Use when read/write workloads or model semantics diverge materially. Avoid on ordinary CRUD systems where separate models add synchronization complexity without benefit. Verify consistency windows, command validation, projection rebuilds, and read-after-write expectations.

#### Event Sourcing

Persist accepted state changes as an append-only event stream; derive current state by folding events and optionally snapshots. Define event versioning, ordering, concurrency control, retention, privacy, and projection rebuild strategy. Use when history and temporal reconstruction are core requirements. Avoid when current-state persistence is sufficient or event migration cost is unacceptable. Test deterministic replay, upcasting, duplicate handling, and snapshot compatibility.

#### Serverless Architecture

Use managed, event-triggered or request-triggered compute with provider-managed infrastructure. Design for stateless execution, bounded duration, retries, cold starts, idempotency, observability, and vendor-specific limits. Use for bursty workloads or independently triggered jobs. Avoid when persistent low-latency workloads or portability constraints dominate. Test local contract behavior and deployed integration behavior separately.

#### Plugin Architecture

Expose versioned extension points and load independently developed modules through a defined discovery, permission, lifecycle, and compatibility model. Use when third parties or separately owned modules must extend a host. Avoid loading untrusted native code in-process without a sandbox. Verify API compatibility, capability permissions, failure isolation, and unload/reload semantics.

### 6.5.2 Integration and Communication

#### API Gateway

A client-facing entry point routes requests to services and may enforce authentication, throttling, protocol translation, and aggregation. Keep business rules in domain services. Avoid a gateway that becomes a monolithic workflow engine. Test routing, identity propagation, timeout budgets, payload limits, and partial failures.

#### Backend for Frontend (BFF)

Create a backend API tailored to a specific frontend's composition, latency, and data needs. Use when client experiences materially differ. Avoid a BFF per screen or duplicating domain rules. Test client contract compatibility and authorization equivalence across BFFs.

#### Message Broker

A broker mediates message routing, buffering, and delivery between producers and consumers. Define delivery semantics (at-most-once, at-least-once, or effectively-once through idempotency), ordering scope, retention, dead-letter handling, and schema governance. Avoid adding a broker to simple in-process communication. Test duplicate delivery and broker outage recovery.

#### Publish–Subscribe

Publishers emit messages to a topic/channel without addressing individual subscribers. Unlike in-process Observer, this is commonly distributed and may be durable. Define topic ownership, delivery guarantees, consumer groups, filtering, ordering, and subscription lifecycle. Test consumer idempotency and replay.

#### Request–Reply

A requester sends a message with a correlation identifier and receives a correlated response, often through a reply channel. Define timeout, cancellation, correlation, late response, duplicate response, and error envelope. Avoid for long-running work where asynchronous completion events are better. Test timeout and out-of-order response behavior.

#### Saga

Coordinate a distributed business transaction as local transactions with compensating actions. Choose choreography (events) or orchestration (central coordinator) deliberately. Compensation is a new business action, not a true rollback. Use when a transaction spans independent services. Avoid when a single local transaction suffices. Test failures at every step, duplicate messages, compensation failure, and manual recovery.

#### Strangler Fig

Incrementally replace legacy functionality by routing selected capabilities to a new system while the old system remains available. Define routing, data synchronization, rollback, observability, and retirement criteria. Use for gradual migration. Avoid when the migration boundary cannot be isolated or data ownership is ambiguous. Test old/new parity and fallback behavior.

#### Anti-Corruption Layer

Translate an external or legacy model into the application's own domain language at a boundary. Use when an external system's concepts should not contaminate domain rules. Avoid duplicating a simple stable contract. Test translation, lossiness, error mapping, and semantic differences.

#### Idempotency

Make repeated processing of the same logical operation produce one intended business effect. Usually requires a client-supplied or generated idempotency key, durable deduplication record, atomic association with the result, and a retention policy. Use for retryable commands and message consumers. Do not claim exactly-once transport. Test concurrent duplicate requests and crash windows.

#### Timeout

Set a deadline or upper bound for an operation. Propagate remaining deadline across downstream calls and cancel work when possible. Avoid independent nested timeouts that exceed the caller's budget. Test slow dependencies, cancellation propagation, and cleanup.

#### Retry

Repeat an operation only when failure is plausibly transient and repeating is safe. Use bounded attempts, exponential backoff, jitter, a deadline, and an explicit retryable-error classifier. Avoid retrying permanent validation/authentication failures or non-idempotent writes without deduplication. Test retry exhaustion and retry storms.

#### Bulkhead

Isolate workload or dependency resource pools so overload in one area cannot exhaust the entire service. Use bounded concurrency, queue sizes, and per-dependency budgets. Avoid unlimited pools disguised as bulkheads. Test saturation and verify unrelated workloads remain healthy.

#### Circuit Breaker

Track failures and temporarily reject calls to a failing dependency; typical states are Closed, Open, and Half-Open. Define failure thresholds, rolling window, open duration, probes, and exceptions that count. Use for remote dependencies with meaningful failure periods. Avoid as a replacement for timeouts or correct retry policy. Test state transitions and concurrent probes. Microsoft guidance describes the pattern as preventing repeated calls to a dependency likely to fail. [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker).

### 6.5.3 Concurrency and Parallelism

#### Producer–Consumer

Producers enqueue work and consumers process it independently. Define bounded capacity, blocking/rejection policy, shutdown, fairness, ordering, and error handling. Use when production and processing rates differ. Test full/empty queue behavior and graceful shutdown.

#### Thread Pool

Reuse a bounded set of threads to execute tasks. Separate CPU-bound and blocking-I/O workloads where appropriate; define queue capacity and rejection policy. Avoid unbounded queues. Test saturation, shutdown, task exceptions, and context propagation.

#### Worker Pool

Distribute tasks among workers, which may be threads, processes, actors, or remote agents. Define task ownership, cancellation, retry and poison-task handling. Test worker crash recovery and fairness.

#### Fork–Join

Split a computation into independent subtasks and combine results. Use when the task decomposes with manageable overhead and a clear reduction. Avoid for tasks too small to amortize scheduling. Test determinism, cancellation, and bounded recursion.

#### Read–Write Lock

Permit concurrent readers while serializing writers. Specify fairness and writer starvation policy. Use when reads substantially outnumber writes and critical sections are short. Avoid when contention or copy-on-write alternatives are better. Test upgrade/downgrade behavior and starvation.

#### Monitor

Coordinate access to shared state with mutual exclusion and condition predicates. Always wait in a predicate loop, notify after state changes, and avoid invoking unknown callbacks while holding the lock. Test spurious wakeups, missed notifications, deadlocks, and invariants.

#### Future / Promise

Represent a value or error that will become available asynchronously. Define single/multiple completion semantics, chaining, cancellation, exception propagation, and executor behavior. Test completion races and unobserved errors.

#### Reactor

Use an event loop to dispatch readiness events to handlers, commonly for scalable non-blocking I/O. Keep handlers short and prevent blocking the event loop. Define back-pressure and fairness. Test slow consumers and event-loop stalls.

#### Proactor

Initiate asynchronous operations and dispatch completion notifications when operations finish. Use where the OS/runtime offers completion-based I/O. Specify buffer lifetime and cancellation races. Test completion after cancellation and resource cleanup.

#### Actor Model

Encapsulate state inside actors; communicate via asynchronous messages. Define mailbox ordering, supervision, back-pressure, and message serialization. Use for isolated concurrent state machines. Avoid when shared-memory parallel algorithms are simpler. Test actor restart and message replay semantics.

#### Semaphore

Limit concurrent access to a resource or enforce a count of available permits. Use permits with exception-safe release and cancellation-aware acquisition. Do not use as a substitute for protecting compound invariants. Test permit leakage and starvation.

#### Double-Checked Locking

Avoid repeated locking during lazy initialization only when the language memory model guarantees safe publication. In C++ use correct atomics or function-local static initialization; in .NET use `Lazy<T>`/appropriate synchronization; in JS single-threaded event-loop code generally does not need this technique absent shared-memory workers. Prefer a simpler safe primitive. Incorrect memory ordering can expose partially initialized state.

### 6.5.4 Data Access and Persistence

#### Repository

Expose domain-oriented collection operations while hiding persistence details. Keep the contract in the domain/application layer and implementation at the infrastructure boundary. Avoid one generic repository that merely mirrors every ORM method. Test query semantics and persistence integration.

#### Unit of Work

Track changes in a business transaction and commit them atomically where the underlying store supports it. Define transaction boundary, optimistic concurrency, rollback, and commit failures. Avoid spanning independent distributed services with a database transaction. Test conflicting updates and partial failure.

#### Data Mapper

Translate between domain objects and relational/document storage representation. Use when domain and persistence models have different concerns. Avoid when a simple record mapping adds no value. Test null handling, value conversions, identity, and schema migration.

#### Active Record

Combine row data and persistence operations on the record object. Suitable for simple CRUD domains and frameworks with strong Active Record support. Avoid for complex domain rules or multiple persistence backends. Test persistence side effects and query behavior.

#### Table Data Gateway

Centralize SQL/data-source operations for a table or data resource. Use for straightforward data-centric applications. Avoid duplicating domain policy in multiple gateways. Test SQL parameterization and transaction handling.

#### Identity Map

Maintain one in-memory object instance per persistent identity within a defined unit of work. Define key scope, invalidation, transaction isolation, and memory bounds. Test repeated load, stale state, and cross-tenant key isolation.

#### Lazy Loading

Fetch related data on access. Use when related data is rarely needed. Avoid hidden database calls in serializers, loops, or UI rendering; prevent N+1 queries. Test query counts and detached-context behavior.

#### Eager Loading

Fetch known-needed relations in the initial query or bounded batch. Use to prevent N+1 access when the relation is reliably needed. Avoid loading large unused graphs. Test query size, cardinality, and pagination.

#### Data Transfer Object (DTO)

Carry data across boundaries without exposing domain entities or persistence state. Define schema/version and validation rules. Use for API or process boundaries. Avoid using DTOs as the domain model. Test mapping and backward-compatible field evolution.

#### Specification

Encapsulate a business predicate or query criterion as a reusable object/expression. Define composition rules and ensure in-memory and database evaluation have consistent semantics. Avoid turning trivial predicates into a class hierarchy. Test logical composition and translation.

#### Query Object

Represent query criteria, sorting, pagination, projection, and filters as a distinct object. Keep query execution separate. Validate allowed fields and limits to avoid expensive or unsafe requests. Test stable ordering and pagination.

#### Cache-Aside

Read from cache; on miss load source and populate cache. Define key, TTL, invalidation, stampede protection, stale-data policy, and cache failure behavior. Use for read-heavy data. Avoid caching highly volatile or authorization-sensitive data without careful keying. Test concurrent misses and invalidation.

#### Write-Through Cache

Write to cache and backing store in a coordinated path. Define atomicity and source-of-truth behavior; a cache/store dual write is not automatically atomic. Use when read freshness after write matters. Test store failure after cache mutation and recovery.

#### Write-Behind Cache

Acknowledge cached writes and persist asynchronously later. Requires durable queue/log, ordering, retry, idempotency, and loss recovery. Use only when delayed persistence is acceptable. Avoid for financial, safety-critical, or strongly consistent data without a proven durability design. Test process crash and drain behavior.

### 6.5.5 Security Patterns and Principles

Security entries are control patterns and principles, not all GoF-style class patterns. Apply defense-in-depth and verify the entire authorization path; never rely solely on UI visibility.

#### Authentication

Verify an identity using appropriate credentials or factors, then establish a session or token with defined issuer, audience, expiry, rotation, and revocation semantics. Avoid custom cryptography and password storage. Test account recovery, brute-force controls, session invalidation, and authentication bypass paths.

#### Authorization

Evaluate whether an authenticated subject may perform an action on a resource under current context. Apply deny-by-default and check authorization at the server/resource boundary. Test horizontal and vertical privilege escalation and object-level access.

#### Role-Based Access Control (RBAC)

Associate permissions with roles and users with roles. Use when job functions map cleanly to permission sets. Avoid role explosion and direct user-specific exceptions. Test role inheritance, separation of duties, and default-deny behavior.

#### Attribute-Based Access Control (ABAC)

Evaluate policy using subject, resource, action, and environment attributes. Use when decisions require contextual attributes. Validate attribute provenance and freshness; avoid policies that are too complex to reason about. Test policy combinations and missing attributes.

#### Policy-Based Access Control

Externalize access rules into versioned policies evaluated by a policy engine or bounded policy module. Separate policy decision from policy enforcement. Test policy rollout, fail-open/fail-closed behavior, and decision auditability.

#### Least Privilege

Grant only the permissions necessary for a role, process, or service and only for the required duration. Review privilege escalation and secret access. Test that removing unnecessary privileges does not silently disable required workflows.

#### Defense in Depth

Use multiple independent controls across identity, application, network, data, monitoring, and recovery layers. Controls must be complementary and independently fail-safe. Avoid counting duplicated controls as layered protection. Test control failure scenarios.

#### Zero Trust

Do not grant implicit trust based only on network location or ownership; authenticate and authorize access to resources with context-aware policies. This is an architecture/security model, not a single product or class pattern. NIST SP 800-207 provides the formal architecture framing. [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final).

#### Secure Proxy

Mediate resource access and enforce authentication, authorization, validation, and audit policy before forwarding. Avoid assuming that a proxy alone secures the resource; direct paths must be closed. Test bypass paths and identity propagation.

#### Token-Based Authentication

Use signed or opaque tokens to represent authenticated sessions or delegated authority. Validate issuer, audience, signature/introspection, expiry, not-before, scopes, and key rotation. Do not store long-lived bearer tokens in unsafe browser storage by default. Test replay and token theft assumptions.

### 6.5.6 Resilience and Fault Tolerance

#### Retry with Backoff

Use bounded exponential backoff with jitter and an overall deadline for transient failures. Retrying must be safe or deduplicated. Avoid multiplying retries across layers. Test retry storm behavior and attempt exhaustion.

#### Fallback

Return a safe alternative when the primary operation fails, such as cached data or a reduced feature. Fallback must be semantically honest and must not mask security or data-integrity failures. Test stale and degraded responses.

#### Rate Limiting

Bound request rate or concurrency by client, tenant, endpoint, or resource. Choose token bucket, leaky bucket, fixed window, or sliding window based on burst/fairness requirements. Return clear retry guidance. Test clock boundaries and distributed consistency.

#### Load Shedding

Reject or discard lower-priority work during overload to preserve critical operations. Define priority classes and explicit rejection response; do not silently lose business events. Test overload behavior before saturation.

#### Health Check

Expose liveness and readiness separately. Liveness indicates whether process recovery is needed; readiness indicates whether the instance should receive traffic. Do not make liveness depend on every optional downstream system. Test dependency degradation and startup states.

#### Graceful Degradation

Preserve core user value while disabling non-critical features under partial failure. Communicate reduced functionality and define restoration. Avoid inconsistent business outcomes. Test each degraded mode.

#### Failover

Switch from a primary component to a standby/alternate after a defined failure signal. Define split-brain prevention, state replication, recovery/failback, and RTO/RPO objectives. Test failover and failback, not just detection.

#### Watchdog

Monitor progress or heartbeat and trigger restart, failover, or alert when a component stalls. Define healthy progress, false-positive tolerance, and escalation policy. Test deadlock/hang behavior and recovery loops.

### 6.5.7 Testing Patterns

#### Test Double

A test double is any replacement used to isolate a test subject. Select a stub, fake, mock, or spy according to the verification goal. Avoid over-mocking implementation details.

#### Mock Object

Record or verify interactions with a dependency. Use for externally observable collaboration contracts, not every internal method call. Test behavior rather than incidental call order.

#### Stub

Return predetermined values or failures. Use to drive a test through a specific branch. Keep it simple and deterministic; avoid hidden logic that duplicates production code.

#### Fake

Provide a lightweight working implementation, such as an in-memory repository. Ensure the fake preserves the relevant production contract. Run contract tests against fake and real implementations when feasible.

#### Dependency Injection

Supply dependencies from a composition root rather than constructing hidden concrete dependencies inside the subject. Use constructor injection for required dependencies. Avoid service locator patterns and over-injection of trivial values.

#### Test Fixture

Create repeatable test data and environment. Keep fixtures minimal and explicit; avoid shared mutable fixture state between tests. Test teardown and isolation.

#### Arrange–Act–Assert (AAA)

Structure each test as setup, one behavior execution, and assertions. Avoid multiple unrelated acts or vague assertions. Parameterize repeated cases when it improves clarity.

#### Page Object Model

Encapsulate UI page structure and user actions behind page objects. Expose business-level operations rather than raw selectors. Keep assertions in tests unless the page invariant itself belongs to the object. Test selector resilience.

#### Contract Testing

Verify that providers and consumers agree on request/response or message contracts. Separate consumer-driven contracts from provider verification; version schemas and test compatibility. Contract tests do not replace end-to-end tests.

#### Golden Master

Capture stable reference output and compare future output against it. Review intentional changes instead of blindly updating snapshots. Normalize nondeterministic fields and avoid snapshots that obscure semantics.

------------------------------------------------------------------------

## 6.6 Canonical Model and Diagram Conventions for Extended Patterns

Not every pattern should be represented as a class diagram. Use the most faithful model:

| Pattern family | Canonical model | Suitable diagram |
|---|---|---|
| Object-oriented GoF | Classifiers, members, relationships | Class + sequence |
| MVC/MVP/MVVM | UI/application components and dependencies | Component/flow diagram |
| Layered/Clean/Hexagonal/Onion | Modules, boundaries, dependency direction | Component/dependency diagram |
| Microservices/Event-driven | Services, topics, schemas, ownership | Container/deployment + sequence |
| Saga | Local transactions, compensations, coordinator | State/sequence diagram |
| Concurrency | Tasks, queues, workers, shared resources | Activity/state/sequence diagram |
| Data access | Domain ports, mappings, storage and transactions | Component/sequence diagram |
| Security | Subjects, resources, policies, enforcement points | Trust-boundary/data-flow diagram |
| Resilience | Dependency, states, thresholds, fallback paths | State/sequence diagram |
| Testing | Subject, collaborators, fixtures, assertions | Test interaction diagram |

### Example: Circuit Breaker state model

```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open: failure threshold reached
    Open --> HalfOpen: reset timeout elapsed
    HalfOpen --> Closed: probe succeeds
    HalfOpen --> Open: probe fails
```

### Example: Hexagonal Architecture

```mermaid
flowchart LR
    UI[Inbound UI Adapter] --> P1[Inbound Port]
    API[HTTP Adapter] --> P1
    P1 --> APP[Application Core]
    APP --> P2[Outbound Port]
    APP --> P3[Outbound Port]
    P2 --> DB[Database Adapter]
    P3 --> MSG[Message Adapter]
```

### Example: Saga orchestration

```mermaid
sequenceDiagram
    participant C as Coordinator
    participant O as Order Service
    participant P as Payment Service
    participant I as Inventory Service
    C->>O: Create order
    O-->>C: OrderCreated
    C->>P: Authorize payment
    P-->>C: PaymentAuthorized
    C->>I: Reserve inventory
    I-->>C: ReservationFailed
    C->>P: Compensate payment
    P-->>C: PaymentVoided
    C->>O: Cancel order
```

======================================================================
PART 7 — CROSS-LANGUAGE IMPLEMENTATION GUIDE
======================================================================

## 7.1 Language-neutral implementation contract

For every implementation, preserve the pattern's observable contract rather than its surface syntax. The same pattern may use inheritance in one language and composition, closures, protocols, or functions in another. Do not manufacture an interface solely to imitate another language.

The following five complete reference implementations demonstrate the Strategy pattern. They are small, independent examples and use the same discount calculation behavior: percentage discount over a non-negative subtotal. The API rejects negative input and the context depends only on the strategy contract.

### C#

```csharp
using System;

public interface IDiscountStrategy
{
    decimal Calculate(decimal subtotal);
}

public sealed class PercentageDiscount : IDiscountStrategy
{
    private readonly decimal _rate;
    public PercentageDiscount(decimal rate)
    {
        if (rate < 0m || rate > 1m) throw new ArgumentOutOfRangeException(nameof(rate));
        _rate = rate;
    }
    public decimal Calculate(decimal subtotal)
    {
        if (subtotal < 0m) throw new ArgumentOutOfRangeException(nameof(subtotal));
        return subtotal * _rate;
    }
}

public sealed class Checkout
{
    private readonly IDiscountStrategy _strategy;
    public Checkout(IDiscountStrategy strategy) => _strategy = strategy;
    public decimal FinalPrice(decimal subtotal) => subtotal - _strategy.Calculate(subtotal);
}
```

### C++20

```cpp
#include <stdexcept>

struct DiscountStrategy {
    virtual ~DiscountStrategy() = default;
    virtual double calculate(double subtotal) const = 0;
};

class PercentageDiscount final : public DiscountStrategy {
    double rate_;
public:
    explicit PercentageDiscount(double rate) : rate_(rate) {
        if (rate < 0.0 || rate > 1.0) throw std::invalid_argument("rate");
    }
    double calculate(double subtotal) const override {
        if (subtotal < 0.0) throw std::invalid_argument("subtotal");
        return subtotal * rate_;
    }
};

class Checkout {
    const DiscountStrategy& strategy_;
public:
    explicit Checkout(const DiscountStrategy& strategy) : strategy_(strategy) {}
    double final_price(double subtotal) const { return subtotal - strategy_.calculate(subtotal); }
};
```

### Python 3.11+

```python
from dataclasses import dataclass
from typing import Protocol

class DiscountStrategy(Protocol):
    def calculate(self, subtotal: float) -> float: ...

@dataclass(frozen=True)
class PercentageDiscount:
    rate: float
    def __post_init__(self) -> None:
        if not 0.0 <= self.rate <= 1.0:
            raise ValueError("rate must be between 0 and 1")
    def calculate(self, subtotal: float) -> float:
        if subtotal < 0:
            raise ValueError("subtotal must be non-negative")
        return subtotal * self.rate

@dataclass
class Checkout:
    strategy: DiscountStrategy
    def final_price(self, subtotal: float) -> float:
        return subtotal - self.strategy.calculate(subtotal)
```

### TypeScript

```typescript
export interface DiscountStrategy {
  calculate(subtotal: number): number;
}

export class PercentageDiscount implements DiscountStrategy {
  constructor(private readonly rate: number) {
    if (!Number.isFinite(rate) || rate < 0 || rate > 1) throw new RangeError("rate");
  }
  calculate(subtotal: number): number {
    if (!Number.isFinite(subtotal) || subtotal < 0) throw new RangeError("subtotal");
    return subtotal * this.rate;
  }
}

export class Checkout {
  constructor(private readonly strategy: DiscountStrategy) {}
  finalPrice(subtotal: number): number {
    return subtotal - this.strategy.calculate(subtotal);
  }
}
```

### JavaScript (ES2022+)

```javascript
export class PercentageDiscount {
  constructor(rate) {
    if (!Number.isFinite(rate) || rate < 0 || rate > 1) throw new RangeError("rate");
    this.rate = rate;
  }
  calculate(subtotal) {
    if (!Number.isFinite(subtotal) || subtotal < 0) throw new RangeError("subtotal");
    return subtotal * this.rate;
  }
}

export class Checkout {
  constructor(strategy) {
    if (!strategy || typeof strategy.calculate !== "function") throw new TypeError("strategy contract required");
    this.strategy = strategy;
  }
  finalPrice(subtotal) {
    return subtotal - this.strategy.calculate(subtotal);
  }
}
```

**Contract test matrix:** rate `0` yields no discount; rate `1` yields zero final price; a fractional rate yields the expected result; negative subtotal and invalid rate are rejected; a replacement strategy can be supplied without changing `Checkout`.

## 7.2 Idiomatic mappings by language

| Concern | C# | C++ | Python | TypeScript | JavaScript |
|---|---|---|---|---|---|
| Contract | interface / abstract class / delegate | abstract base / concept / callable | Protocol / ABC / callable | interface / type / function | object protocol / function |
| Composition | constructor injection / DI container | references / values / smart pointers | constructor injection / composition | constructor injection / modules | constructor injection / closures |
| Ownership | GC + IDisposable/IAsyncDisposable | RAII / value / unique_ptr/shared_ptr | context manager / GC | GC + explicit resource API | GC + explicit dispose/close |
| Events | events / IObservable | callbacks / signals | callbacks / async iterator | typed events / Observable | EventTarget / EventEmitter / async iterator |
| Async | Task / ValueTask | futures / coroutines / executors | asyncio / futures | Promise / async-await | Promise / async-await |
| State | enum / sealed types / state classes | enum / variant / state objects | Enum / dataclass / state objects | discriminated union / classes | tagged objects / classes |
| Validation | nullable types / validators | constructors / strong types | typing + runtime checks | strict types + runtime schemas | runtime validators |
| Error model | exceptions / Result | exceptions / expected | exceptions / result types | exceptions / Result unions | exceptions / Result objects |

## 7.3 Implementation rules for each category

- **Creational:** define ownership, scope, construction failure, and lifecycle. Avoid hidden global state.
- **Structural:** preserve the wrapped/adapted contract and explicitly define resource disposal and error translation.
- **Behavioral:** define ordering, re-entrancy, cancellation, and failure propagation between collaborators.
- **Architectural:** show module ownership, dependency direction, data ownership, and runtime boundaries; code examples are adapters/use cases, not artificial class trees.
- **Integration:** define timeout budget, correlation, versioned contracts, idempotency, delivery guarantees, and observability.
- **Concurrency:** define synchronization, memory visibility, cancellation, bounded queues, shutdown, and ownership.
- **Data access:** define transaction semantics, identity, mapping, cache invalidation, and consistency.
- **Security:** define trust boundaries, fail-closed behavior, audit, secret lifecycle, and object-level authorization.
- **Resilience:** define failure classification, retry budget, fallback correctness, and recovery signals.
- **Testing:** isolate behavior and assert externally observable contracts; avoid coupling tests to incidental implementation details.

======================================================================
PART 8 — EMBEDDED JSON SCHEMA AND SEMANTIC VALIDATOR
======================================================================

## 8.1 Schema profile and scope

The OOP-JSON Standard in Part 0 defines the full conceptual vocabulary. This embedded schema defines a practical validation profile for completed class and pattern models. It uses JSON Schema Draft 2020-12. JSON Schema validates the structure and field types; cross-reference integrity and domain constraints require semantic validation in addition. See the [JSON Schema 2020-12 validation specification](https://json-schema.org/draft/2020-12/json-schema-validation).

The schema is intentionally permissive for extension fields. Unknown extension data must not silently alter core semantics. A stricter project profile may narrow fields, but should be versioned separately.

## 8.2 Embedded JSON Schema (Draft 2020-12)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.invalid/oop-json/schema/1.0.0",
  "title": "OOP-JSON Full Model Profile",
  "type": "object",
  "required": ["standard", "document", "model"],
  "properties": {
    "standard": {
      "type": "object",
      "required": ["name", "version"],
      "properties": {
        "name": {"const": "OOP JSON Standard"},
        "version": {"type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$"},
        "schemaUri": {"type": "string", "format": "uri-reference"}
      },
      "additionalProperties": true
    },
    "document": {
      "type": "object",
      "required": ["id", "title", "kind", "status"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "title": {"type": "string", "minLength": 1},
        "description": {"type": "string"},
        "language": {"type": "string"},
        "kind": {"enum": ["class_model", "design_pattern", "component_model", "domain_model", "architecture_model"]},
        "version": {"type": "string"},
        "status": {"enum": ["draft", "review", "approved", "deprecated", "archived"]},
        "authors": {"type": "array", "items": {"type": "string"}},
        "tags": {"type": "array", "items": {"type": "string"}}
      },
      "additionalProperties": true
    },
    "model": {
      "type": "object",
      "properties": {
        "packages": {"type": "array", "items": {"$ref": "#/$defs/package"}},
        "pattern": {"$ref": "#/$defs/pattern"},
        "classifiers": {"type": "array", "items": {"$ref": "#/$defs/classifier"}},
        "relationships": {"type": "array", "items": {"$ref": "#/$defs/relationship"}},
        "constraints": {"type": "array", "items": {"type": "object"}},
        "scenarios": {"type": "array", "items": {"type": "object"}},
        "stateMachines": {"type": "array", "items": {"type": "object"}},
        "externalActors": {"type": "array", "items": {"type": "object"}}
      },
      "additionalProperties": true
    },
    "diagrams": {"type": "array", "items": {"type": "object"}},
    "comments": {"type": "array", "items": {"type": "object"}},
    "extensions": {"type": "object"}
  },
  "$defs": {
    "id": {"type": "string", "pattern": "^[A-Za-z][A-Za-z0-9._:-]*$"},
    "package": {
      "type": "object",
      "required": ["id", "name"],
      "properties": {"id": {"$ref": "#/$defs/id"}, "name": {"type": "string"}, "namespace": {"type": "string"}, "parentId": {"$ref": "#/$defs/id"}},
      "additionalProperties": true
    },
    "pattern": {
      "type": "object",
      "required": ["name", "category", "intent", "problem", "solution"],
      "properties": {
        "name": {"type": "string", "minLength": 1},
        "category": {"enum": ["creational", "structural", "behavioral", "architectural", "integration", "concurrency", "data_access", "security", "resilience", "testing", "domain_specific", "other"]},
        "intent": {"type": "string", "minLength": 1},
        "problem": {"type": "string", "minLength": 1},
        "solution": {"type": "string", "minLength": 1},
        "forces": {"type": "array", "items": {"type": "string"}},
        "applicability": {"type": "array", "items": {"type": "string"}},
        "participants": {"type": "array", "items": {"type": "object", "required": ["classifierId", "role"], "properties": {"classifierId": {"$ref": "#/$defs/id"}, "role": {"type": "string"}, "responsibility": {"type": "string"}}, "additionalProperties": true}},
        "consequences": {"type": "object", "properties": {"benefits": {"type": "array", "items": {"type": "string"}}, "tradeoffs": {"type": "array", "items": {"type": "string"}}}, "additionalProperties": true}
      },
      "additionalProperties": true
    },
    "classifier": {
      "type": "object",
      "required": ["id", "name", "kind"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "name": {"type": "string", "minLength": 1},
        "kind": {"enum": ["class", "abstract_class", "interface", "enum", "struct", "record", "trait", "protocol", "component", "actor", "external"]},
        "packageId": {"$ref": "#/$defs/id"},
        "visibility": {"enum": ["public", "protected", "private", "internal", "package"]},
        "properties": {"type": "array", "items": {"type": "object", "required": ["id", "name", "type"], "properties": {"id": {"$ref": "#/$defs/id"}, "name": {"type": "string"}, "type": {"type": "string"}}, "additionalProperties": true}},
        "methods": {"type": "array", "items": {"type": "object", "required": ["id", "name", "kind"], "properties": {"id": {"$ref": "#/$defs/id"}, "name": {"type": "string"}, "kind": {"type": "string"}, "parameters": {"type": "array", "items": {"type": "object"}}, "returnType": {"type": "string"}}, "additionalProperties": true}}
      },
      "additionalProperties": true
    },
    "relationship": {
      "type": "object",
      "required": ["id", "kind", "from", "to"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "kind": {"enum": ["inheritance", "realization", "association", "aggregation", "composition", "dependency", "link", "containment", "message", "event", "data_flow"]},
        "from": {"$ref": "#/$defs/id"},
        "to": {"$ref": "#/$defs/id"},
        "navigability": {"enum": ["from_to", "to_from", "both", "none"]},
        "fromEnd": {"type": "object"},
        "toEnd": {"type": "object"}
      },
      "additionalProperties": true
    }
  },
  "additionalProperties": true
}
```

**Schema note.** The `$id` above uses the reserved `.invalid` domain as a non-published placeholder. Do not dereference it. A production publisher should replace it with a stable URI controlled by the specification owner. The JSON Schema validates structure; it does not prove that referenced IDs exist, that composition is acyclic, or that model and diagram semantics agree.

## 8.3 Required semantic checks

A conforming validator MUST additionally check:

1. Every `id` is unique across the complete document, including members and diagrams.
2. Every package, classifier, relationship endpoint, pattern participant, scenario actor/target, comment target, and diagram reference resolves to an existing ID of the correct kind.
3. `from` and `to` endpoints of a relationship are distinct unless a self-reference is explicitly allowed by a documented extension.
4. Relationship kinds agree with endpoint kinds; for example, a realization target is an interface or protocol.
5. Composition ownership is unambiguous; an object cannot have multiple composite owners within the same ownership scope.
6. Multiplicity bounds are valid: minimum is a non-negative integer and maximum is either null/unbounded or an integer greater than or equal to minimum.
7. Method and property IDs are unique; referenced method IDs belong to their declared classifier.
8. Diagram elements and relationships are projections of model IDs and cannot introduce unknown edges.
9. Required fields for a `design_pattern` model exist, including intent, problem, solution, and category.
10. State-machine transition targets exist; transition guards and terminal states are explicit where necessary.
11. No secrets, credentials, private keys, or personal data are embedded in examples.
12. Extensions use namespaced keys and do not overwrite core fields.

## 8.4 Reference semantic validator in Python

The following validator complements JSON Schema. It is intentionally small and readable; production tooling should add precise per-field paths, stable error codes, and tests.

```python
from __future__ import annotations
from typing import Any


def validate_oop_json(document: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    model = document.get("model", {})
    ids: dict[str, str] = {}

    def register(obj: Any, kind: str, location: str) -> None:
        if not isinstance(obj, dict):
            errors.append(f"{location}: expected object")
            return
        value = obj.get("id")
        if not isinstance(value, str) or not value:
            errors.append(f"{location}: missing string id")
        elif value in ids:
            errors.append(f"{location}: duplicate id {value!r}; first used by {ids[value]}")
        else:
            ids[value] = location

    for key in ("packages", "classifiers", "relationships", "constraints", "scenarios", "stateMachines", "externalActors"):
        for index, item in enumerate(model.get(key, [])):
            register(item, key, f"model.{key}[{index}]")

    for index, classifier in enumerate(model.get("classifiers", [])):
        if not isinstance(classifier, dict):
            continue
        for member_kind in ("properties", "methods"):
            for member_index, member in enumerate(classifier.get(member_kind, [])):
                register(member, f"{member_kind[:-1]}", f"model.classifiers[{index}].{member_kind}[{member_index}]")
                if isinstance(member, dict) and member_kind == "methods":
                    for p_index, parameter in enumerate(member.get("parameters", [])):
                        register(parameter, "parameter", f"model.classifiers[{index}].methods[{member_index}].parameters[{p_index}]")

    def require_ref(ref: Any, location: str) -> None:
        if not isinstance(ref, str) or ref not in ids:
            errors.append(f"{location}: unresolved reference {ref!r}")

    for index, relation in enumerate(model.get("relationships", [])):
        if isinstance(relation, dict):
            require_ref(relation.get("from"), f"relationship[{index}].from")
            require_ref(relation.get("to"), f"relationship[{index}].to")

    pattern = model.get("pattern")
    if pattern is not None:
        for index, participant in enumerate(pattern.get("participants", [])):
            require_ref(participant.get("classifierId"), f"pattern.participants[{index}].classifierId")

    for index, diagram in enumerate(document.get("diagrams", [])):
        if not isinstance(diagram, dict):
            continue
        for element_index, element in enumerate(diagram.get("elements", [])):
            if isinstance(element, dict):
                require_ref(element.get("ref"), f"diagrams[{index}].elements[{element_index}].ref")
        for relation_index, relation_id in enumerate(diagram.get("relationships", [])):
            require_ref(relation_id, f"diagrams[{index}].relationships[{relation_index}]")

    if document.get("document", {}).get("kind") == "design_pattern":
        for field in ("name", "category", "intent", "problem", "solution"):
            if not isinstance(pattern, dict) or not pattern.get(field):
                errors.append(f"model.pattern.{field}: required for design_pattern")
    return errors
```

## 8.5 Validation pipeline

1. Parse strict UTF-8 JSON; reject comments and trailing commas.
2. Validate against the embedded JSON Schema.
3. Run semantic reference checks.
4. Validate diagram references and render each diagram in the target Mermaid version.
5. Compile or execute each code example using a declared toolchain.
6. Run behavior tests and contract tests.
7. Record toolchain versions, command lines, results, and known exclusions.

======================================================================
PART 9 — ENGINEERING SELECTION, TESTING, AND GOVERNANCE
======================================================================

## 9.1 Pattern selection decision process

1. State the actual change or failure pressure in one sentence.
2. Identify the axis of variation (algorithm, product family, data source, protocol, lifecycle, failure, workload, policy, or test boundary).
3. Start with the simplest design that satisfies the requirement.
4. Select a pattern only when its participants and collaboration remove a real coupling or operational risk.
5. Identify the cost introduced: extra types, indirection, distributed coordination, state, memory, latency, operational burden, or test burden.
6. Define a measurable acceptance test before implementation.
7. Revisit the choice if the expected extension point never materializes.

## 9.2 Common pattern confusions

| Pair | Distinction |
|---|---|
| Strategy vs State | Strategy chooses an algorithm; State changes behavior as a consequence of lifecycle/state. |
| Factory Method vs Abstract Factory | Factory Method selects one product through a creation hook; Abstract Factory creates a compatible product family. |
| Adapter vs Facade | Adapter changes an interface; Facade simplifies a subsystem. |
| Decorator vs Proxy | Decorator adds behavior; Proxy controls access/identity/lifecycle. |
| Observer vs Publish–Subscribe | Observer is commonly in-process and direct; Pub/Sub typically uses a broker/topic and distributed delivery semantics. |
| Bridge vs Adapter | Bridge is designed to separate dimensions; Adapter reconciles existing incompatible interfaces. |
| Command vs Strategy | Command represents a request/action; Strategy represents an interchangeable algorithm. |
| State vs finite-state machine | State is an object-oriented implementation technique; FSM is a behavioral model and may be table-driven. |
| CQRS vs Event Sourcing | CQRS separates read/write models; Event Sourcing stores state changes as events. They can be used independently. |
| Saga vs distributed transaction | Saga coordinates local transactions and compensations; it does not provide atomic rollback across services. |
| Retry vs Circuit Breaker | Retry reattempts a possibly transient operation; Circuit Breaker suppresses calls during sustained failure. |
| Bulkhead vs Rate Limiting | Bulkhead isolates resource capacity; rate limiting controls admission rate. |
| Repository vs Data Mapper | Repository is a domain-facing collection abstraction; Data Mapper translates between domain and storage representation. |
| Mock vs Stub vs Fake | Mock verifies interactions; Stub supplies responses; Fake is a working simplified implementation. |
| Authentication vs Authorization | Authentication establishes identity; authorization decides access. |

## 9.3 Cross-cutting production requirements

### Reliability

Every network call should have a deadline/timeout. Retry only classified transient failures and use bounded attempts, backoff, and jitter. Make operations idempotent or use durable deduplication. Bound queues, concurrency, and payload sizes. Define graceful shutdown and recovery. Circuit breakers do not replace timeouts.

### Security

Enforce authorization at the resource boundary, not only in UI. Use least privilege, secure secret storage, audited privilege changes, input validation, safe serialization, and dependency patching. For distributed systems, define identity propagation and service-to-service trust. Do not invent cryptographic algorithms.

### Observability

Use structured logs, metrics, traces, correlation IDs, and health/readiness signals. Do not log access tokens, passwords, private keys, or sensitive payloads. Instrument pattern boundaries (adapter, gateway, broker, repository, retry, circuit breaker) so failure causes remain diagnosable.

### Performance

Measure before optimizing. Bound caches and queues. Define cache invalidation and data freshness. Avoid unbounded fan-out, N+1 queries, excessive lock contention, and unbounded parallelism. Use back-pressure or load shedding under overload.

### Maintainability

Name abstractions after domain responsibilities, not pattern labels. Do not create classes named `AbstractFactoryManagerProvider` solely to signal a pattern. Keep module boundaries explicit, minimize public APIs, and document invariants.

## 9.4 Testing matrix

| Level | Purpose | Typical technique |
|---|---|---|
| Unit | Validate local rules and algorithms | Direct tests, stubs, property-based tests |
| Component | Validate a bounded subsystem | Fakes, in-memory adapters, component harness |
| Integration | Validate real boundaries | Database/broker/API integration tests |
| Contract | Validate consumer/provider agreement | Consumer-driven contract and schema compatibility tests |
| End-to-end | Validate critical user/business flows | Small number of deterministic system tests |
| Resilience | Validate overload and failure behavior | Fault injection, chaos experiments, timeout and recovery tests |
| Security | Validate authorization and trust boundaries | Negative tests, abuse cases, penetration testing |
| Performance | Validate latency/throughput/capacity assumptions | Load, stress, soak, and capacity tests |

## 9.5 Release governance

Use semantic versioning for the document and separately version the OOP-JSON specification. A breaking change to core JSON semantics requires a MAJOR standard version increment; a backward-compatible addition to the standard requires MINOR; editorial clarification without semantic change requires PATCH. Keep the schema `$id` synchronized with the standard version when published. Catalogue additions do not automatically change OOP-JSON version.

======================================================================
APPENDIX B — RELEASE VALIDATION AND SCOPE
======================================================================

## B.1 Final document scope

This release is one self-contained Markdown publication. It includes:

- The complete embedded OOP-JSON Standard 1.0.0 from Part 0.
- The ten-group catalogue, with repeated entries normalized and cross-referenced.
- Detailed specifications for the 23 canonical GoF patterns.
- Expanded architecture, integration, concurrency, data access, security, resilience, and testing descriptions for the full additional catalogue.
- OOP-JSON modeling guidance, class/component/state/sequence diagram conventions, and Mermaid examples.
- Five complete cross-language Strategy implementations and explicit idiomatic implementation rules for C#, C++, Python, TypeScript, and JavaScript.
- An embedded JSON Schema profile and a reference semantic validator.
- Pattern selection, testing, reliability, security, observability, and versioning guidance.

## B.2 Verification status and honest limitations

The final file was structurally inspected. The embedded JSON Schema passed Draft 2020-12 meta-schema validation, a representative completed Strategy OOP-JSON document passed the embedded schema, and the semantic validator returned no unresolved-reference or duplicate-ID errors for that same model.

The five embedded Strategy implementations were checked as follows: Python 3.11+ passed execution tests; C++20 compiled and passed a runtime assertion; JavaScript (Node.js) passed syntax and runtime assertions; TypeScript passed strict compilation and runtime assertions. The C# implementation was reviewed but could not be compiled in this environment because no .NET SDK/compiler is installed. Mermaid definitions were source-checked for balanced Markdown fences but were not rendered by a Mermaid CLI in this environment.

Scope limitation: the GoF 23 receive expanded individual specifications; the extended architecture and engineering catalogue receives detailed area-specific specifications and implementation guidance. The file does not include five standalone compiled implementations for every extended catalogue entry, nor does it claim a complete automated conformance suite for all patterns. A full per-entry code corpus would be a larger deliverable than a self-contained reference specification. The embedded JSON Schema is a practical structural profile; semantic validation remains a separate required step because JSON Schema cannot establish all cross-reference and business invariants.

These statements distinguish completed documentation from checks that were actually executed. This is a complete self-contained reference edition, not a certified production SDK or a fully tested implementation library for every listed pattern.

## B.3 Final acceptance checklist

- [x] One final deliverable file; no mandatory companion documents.
- [x] OOP-JSON specification embedded in full.
- [x] Ten catalogue categories retained.
- [x] Canonical GoF 23 patterns expanded.
- [x] Broader patterns classified separately from GoF.
- [x] Duplicate catalogue topics normalized and cross-referenced.
- [x] Five-language idiomatic implementation standard defined.
- [x] Five concrete Strategy implementations embedded.
- [x] JSON Schema profile embedded.
- [x] Semantic validation rules and Python reference validator embedded.
- [x] Mermaid class/component/state/sequence examples embedded.
- [x] Selection, testing, security, reliability, and governance guidance embedded.
- [x] Verification limitations disclosed.

## B.4 Authoritative references

The following references underpin the terminology and technical guidance. The document's explanations are original summaries, not reproductions of source text.

1. Gamma, E., Helm, R., Johnson, R., Vlissides, J. *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley, 1994. [Publisher overview](https://www.pearson.com/en-us/subject-catalog/p/design-patterns-elements-of-reusable-object-oriented-software/P200000009480).
2. [JSON Schema Draft 2020-12 — Validation](https://json-schema.org/draft/2020-12/json-schema-validation).
3. [Mermaid class diagram syntax](https://mermaid.ai/open-source/syntax/classDiagram.html).
4. [Mermaid sequence diagram syntax](https://mermaid.ai/open-source/syntax/sequenceDiagram.html).
5. [NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final).
6. [Microsoft Azure Architecture Center — Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker).
7. [Microsoft Azure Architecture Center — Bulkhead](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead).
8. [Microsoft Azure Architecture Center — Queue-Based Load Leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling).
9. [Microsoft Well-Architected Framework — Reliability Patterns](https://learn.microsoft.com/en-us/azure/well-architected/resiliency/reliability-patterns).

---

**Release:** `design-patterns.md` — 1.0.0  
**Status:** Final self-contained reference edition  
**Language:** English  
**OOP-JSON Standard:** 1.0.0

======================================================================
END OF DESIGN-PATTERNS REFERENCE
======================================================================
