# Todo App Constitution

<!--
SYNC IMPACT REPORT
===================
Version Change: 0.0.0 → 1.0.0
Modified Principles:
  - NEW: Spec-Driven Development (replacing placeholder PRINCIPLE_1)
  - NEW: No Manual Coding (replacing placeholder PRINCIPLE_2)
  - NEW: Clean Python Architecture (replacing placeholder PRINCIPLE_3)
  - NEW: Console-Based Application (replacing placeholder PRINCIPLE_4)
  - NEW: In-Memory Storage Only (replacing placeholder PRINCIPLE_5)
  - NEW: Python 3.13+ (replacing placeholder PRINCIPLE_6)
  - NEW: Spec History Updates (new principle)
  - NEW: Single Responsibility Principle (new principle)
  - NEW: Production-Ready Code Only (new principle)

Added Sections:
  - Technical Constraints
  - Development Workflow
  - Quality Standards

Removed Sections:
  - SECTION_2_NAME (replaced with Technical Constraints)
  - SECTION_3_NAME (replaced with Development Workflow)

Templates Requiring Updates:
  ✅ plan-template.md - Constitution Check section validated
  ✅ spec-template.md - Requirements alignment validated
  ✅ tasks-template.md - Task categorization validated

Follow-up TODOs: None

Rationale for MAJOR version (1.0.0):
  - Initial constitution establishing all core principles from scratch
  - Sets foundational governance rules for the project
  - Defines non-negotiable constraints (no manual coding, in-memory only, etc.)
-->

## Core Principles

### I. Spec-Driven Development

All development MUST follow strict spec-driven development workflow:
- Features begin with specification (`/sp.specify`)
- Specifications must be approved before implementation planning
- Plans must be approved before task generation
- Tasks must be approved before implementation
- No code changes without an approved specification

**Rationale**: Ensures all work is intentional, documented, and traceable. Prevents scope creep and maintains alignment with project goals.

### II. No Manual Coding

Users MUST NOT write code manually. All code changes MUST be:
- Generated through approved specifications
- Implemented by Claude Code following the spec-driven workflow
- Validated against acceptance criteria defined in specs

**Rationale**: Maintains consistency, ensures adherence to specifications, and leverages AI capabilities for production-ready code generation.

### III. Clean Python Architecture

All Python code MUST adhere to clean architecture principles:
- Clear separation of concerns (models, services, presentation)
- Domain logic isolated from infrastructure concerns
- Dependencies point inward (domain does not depend on external layers)
- Explicit interfaces and dependency injection where appropriate
- Testable components with minimal coupling

**Rationale**: Enables maintainability, testability, and scalability. Makes code easier to understand, modify, and extend.

### IV. Console-Based Application

This project is a console-based application:
- User interaction via command-line interface only
- No web server, GUI, or desktop application framework
- Text-based input and output
- Clear, user-friendly console prompts and messages

**Rationale**: Simplifies implementation, reduces dependencies, and maintains focus on core functionality without UI complexity.

### V. In-Memory Storage Only

Data persistence MUST use in-memory storage exclusively:
- NO file system persistence (no JSON files, CSV, etc.)
- NO database connections (no SQLite, PostgreSQL, etc.)
- All data stored in Python data structures (lists, dicts, objects)
- Data lifetime limited to application session

**Rationale**: Eliminates I/O complexity, simplifies testing, and keeps the application lightweight. Suitable for learning, prototyping, and session-based workflows.

### VI. Python 3.13+

All code MUST target Python 3.13 or higher:
- Use modern Python features and syntax
- Leverage type hints and modern typing module features
- Follow PEP 8 style guidelines
- Use standard library capabilities when available

**Rationale**: Ensures access to latest language features, performance improvements, and security updates.

### VII. Spec History Updates

Every specification change MUST update spec history:
- Document rationale for changes
- Track evolution of requirements
- Maintain traceability between versions
- Link to related ADRs for architectural decisions

**Rationale**: Provides audit trail, helps understand decision context, and prevents requirement drift.

### VIII. Single Responsibility Principle

Every module, class, and function MUST have a single, well-defined responsibility:
- Each component does one thing well
- Clear naming that reflects purpose
- Avoid god objects and utility dumping grounds
- Split when responsibilities diverge

**Rationale**: Improves code clarity, makes testing easier, and simplifies maintenance. Prevents tangled dependencies.

### IX. Production-Ready Code Only

All generated code MUST be production-quality:
- No TODO comments or placeholder implementations
- Complete error handling and validation
- Comprehensive docstrings and type hints
- No debugging artifacts (print statements, commented code)
- Code ready to run without manual fixes

**Rationale**: Ensures deliverables are usable immediately. Maintains professional standards and reduces technical debt.

## Technical Constraints

### Language & Runtime
- **Language**: Python 3.13+
- **Type Checking**: Required (use mypy or similar)
- **Style**: PEP 8 compliance mandatory
- **Linting**: pylint, flake8, or ruff recommended

### Storage & Persistence
- **Storage**: In-memory only (Python data structures)
- **No External Persistence**: No files, no databases
- **Session Scope**: Data exists only during application runtime

### Application Type
- **Interface**: Console/CLI only
- **No Network**: No web servers, APIs, or network communication
- **No GUI**: No graphical user interface frameworks

### Dependencies
- **Minimize External Dependencies**: Prefer standard library
- **Justification Required**: Any third-party package must be justified in spec
- **Version Pinning**: All dependencies must have pinned versions

## Development Workflow

### Spec-Driven Development Workflow (NON-NEGOTIABLE)

1. **Specification Phase** (`/sp.specify`)
   - User describes feature in natural language
   - Claude generates feature specification
   - User reviews and approves specification
   - No planning proceeds without approved spec

2. **Planning Phase** (`/sp.plan`)
   - Claude generates implementation plan from approved spec
   - Includes architecture decisions, file structure, and approach
   - User reviews and approves plan
   - No task generation proceeds without approved plan

3. **Task Generation Phase** (`/sp.tasks`)
   - Claude generates detailed task list from approved plan
   - Tasks are granular, testable, and ordered by dependencies
   - User reviews and approves tasks
   - No implementation proceeds without approved tasks

4. **Implementation Phase** (`/sp.implement`)
   - Claude executes approved tasks sequentially
   - Each task produces working, tested code
   - Progress tracked and reported
   - User validates deliverables

5. **History Recording**
   - Prompt History Records (PHRs) created for every user interaction
   - ADRs created for architecturally significant decisions (with user approval)
   - Spec history maintained for all changes

### Code Review Requirements

- All code generated through spec-driven workflow
- User validates deliverables against acceptance criteria
- Constitution compliance verified before task completion
- PHR created documenting the exchange

### Testing Requirements

- Tests written ONLY if explicitly requested in specification
- When required: Test-first approach (tests written before implementation)
- All code must be testable (clean architecture enables this)
- Test coverage requirements specified in spec when applicable

### Complexity Budget

- Default to simplest solution that meets requirements
- Any abstraction must be justified
- Prefer explicit over clever
- YAGNI principle: implement only what's specified

## Quality Standards

### Code Quality

- **Type Safety**: All functions must have type hints
- **Documentation**: Docstrings required for all public interfaces
- **Error Handling**: Explicit error handling, no silent failures
- **Validation**: Input validation at application boundaries
- **Naming**: Clear, descriptive names following Python conventions

### Acceptance Criteria

Every deliverable MUST satisfy:
- ✅ Meets all requirements in approved specification
- ✅ Follows all constitution principles
- ✅ Passes type checking (mypy or equivalent)
- ✅ Follows PEP 8 style guidelines
- ✅ Includes complete docstrings and type hints
- ✅ No TODO, FIXME, or placeholder code
- ✅ Executable without modification
- ✅ Tests pass (if tests were requested in spec)

### Rejection Criteria

Code will be rejected if:
- ❌ Violates any constitution principle
- ❌ Contains manual coding by user
- ❌ Uses file or database persistence
- ❌ Requires Python version below 3.13
- ❌ Includes incomplete or placeholder implementations
- ❌ Bypasses spec-driven workflow
- ❌ Lacks proper error handling
- ❌ Missing type hints or docstrings

## Governance

### Constitution Authority

This constitution supersedes all other development practices. When conflicts arise:
1. Constitution principles take precedence
2. Approved specifications must align with constitution
3. Plans and tasks must comply with constitution
4. Implementation must not violate constitution

### Amendment Process

Constitution amendments require:
1. **Proposal**: Document proposed change with rationale
2. **Impact Analysis**: Identify affected artifacts and workflows
3. **Approval**: User must explicitly approve amendment
4. **Versioning**: Update constitution version following semantic versioning
5. **Migration**: Update all dependent templates and documents
6. **Recording**: Create ADR documenting the amendment

### Versioning Policy

Constitution versions follow semantic versioning (MAJOR.MINOR.PATCH):
- **MAJOR**: Backward-incompatible changes (removed principles, redefined rules)
- **MINOR**: New principles added or material expansions
- **PATCH**: Clarifications, wording improvements, typo fixes

### Compliance Review

All PRs and deliverables must verify:
- Constitution principles are followed
- Spec-driven workflow was used
- PHR created for user interaction
- ADR created for significant architectural decisions (with user approval)
- Quality standards met

### Guidance Reference

For runtime development guidance, agents must:
- Follow instructions in `CLAUDE.md`
- Execute commands defined in `.claude/commands/*.md`
- Use templates from `.specify/templates/`
- Create PHRs in `history/prompts/` (routed by stage)
- Create ADRs in `history/adr/` (when approved by user)

**Version**: 1.0.0 | **Ratified**: 2025-12-25 | **Last Amended**: 2025-12-25
