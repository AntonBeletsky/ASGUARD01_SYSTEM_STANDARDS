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
