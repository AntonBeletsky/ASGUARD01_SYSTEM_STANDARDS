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

  **Hexagonal Architecture (Ports and Isolates the application core
  Adapters)**                         behind ports and uses adapters to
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

  **Command Query Responsibility      Separates operations that change
  Segregation (CQRS)**                state (commands) from operations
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

  **Bulkhead**                        Isolates resources or workloads so
                                      that a failure or overload in one
                                      area does not exhaust the entire
                                      system.

  **Circuit Breaker**                 Temporarily stops calls to a
                                      failing dependency and allows
                                      recovery checks before calls
                                      resume.

  **Retry**                           Repeats an operation after a
                                      failure, typically when the failure
                                      may be temporary.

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
