<!-- SYNC IMPACT REPORT:
Version change: N/A (initial creation) → v1.0.0
Modified principles: None (new constitution)
Added sections: All sections (new constitution)
Removed sections: None
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# Todo App Constitution

## Core Principles

### I. Python 3.13+ Standard
All code must be compatible with Python 3.13 or higher. This ensures modern language features are available and maintains consistency across the development environment.

### II. Console-Based Interface
The application must provide a command-line interface for all user interactions. The interface should follow standard CLI patterns with clear prompts, commands, and feedback mechanisms.

### III. In-Memory Storage (NON-NEGOTIABLE)
Data must be stored only in memory during runtime. No persistent storage mechanisms (databases, files, etc.) should be implemented. This keeps the application simple and focused on core functionality.

### IV. No Manual Coding Rule
All code must be generated using Claude CLI tools. No manual code editing or creation is allowed. This enforces automation-first development practices.

### V. Specification-Driven Development
Specifications serve as the single source of truth for all development activities. All features and changes must originate from and align with the official specifications.

### VI. Clean Architecture
Maintain separation of concerns with clear layers: presentation (CLI), business logic (domain), and infrastructure (though minimal for in-memory storage). Keep dependencies flowing in one direction toward core business logic.

## Additional Constraints

Technology Stack:
- Python 3.13+ only
- Standard library preferred over external dependencies
- Console/terminal interaction only
- In-memory data structures only (lists, dictionaries, etc.)

Development Policy:
- All code generation via Claude CLI tools
- Specs as single source of truth
- Clean and simple architecture patterns
- No database or file persistence
- No manual coding allowed

## Development Workflow

Specification Adherence:
- All development must follow the official specifications
- Changes to behavior require specification updates first
- Implementation must match spec requirements exactly

Quality Standards:
- Code must be generated, not manually written
- Follow clean architecture principles
- Maintain simplicity and readability
- Ensure CLI interface is intuitive and responsive

Testing Requirements:
- Generated code must be functional and tested
- CLI commands must work as specified
- Error handling for invalid inputs
- Graceful handling of edge cases

## Governance

This constitution governs all development activities for the Todo application. All team members must adhere to these principles. Changes to this constitution require explicit approval and documentation of the rationale. All implementations must comply with these principles, and deviations require documented justification and approval.

The constitution supersedes any conflicting practices or guidelines not aligned with these core principles.

**Version**: v1.0.0 | **Ratified**: 2026-01-30 | **Last Amended**: 2026-01-30