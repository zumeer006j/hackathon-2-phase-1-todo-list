# Tasks: Command-Line Todo List Application

**Feature**: Command-Line Todo List Application
**Branch**: 002-cli-todo-app
**Generated**: 2026-01-02
**Input**: spec.md, plan.md, data-model.md, research.md

## Phase 1: Setup

Initialize project structure and dependencies for the CLI todo application.

- [X] T001 Create project directory structure per plan.md
- [X] T002 Create requirements.txt with dependencies: argparse, pytest
- [X] T003 Create initial README.md with project description
- [X] T004 Create main entry point cli.py
- [X] T005 Create src directory structure: src/cli/, src/models/, src/services/, src/utils/

## Phase 2: Foundational

Create foundational components that support all user stories.

- [X] T006 [P] Create TodoItem data model in src/models/todo_item.py
- [X] T007 [P] Create TodoList collection model in src/models/todo_item.py
- [X] T008 Create file-based storage utility in src/utils/storage.py
- [X] T009 Create basic CLI argument parser in src/cli/main.py
- [X] T010 Create todo service in src/services/todo_service.py with empty methods

## Phase 3: User Story 1 - Add Todo Items (Priority: P1)

As a user, I want to add new todo items to my list so that I can keep track of tasks I need to complete.

**Independent Test**: Can be fully tested by running the command to add a new item and verifying it appears in the list, delivering the core value of capturing tasks.

- [X] T011 [US1] Implement add_item method in TodoService
- [X] T012 [US1] Implement CLI command for adding items in src/cli/main.py
- [X] T013 [P] [US1] Create unit test for adding todo items in tests/unit/test_todo_service.py
- [X] T014 [P] [US1] Create unit test for TodoItem model in tests/unit/test_todo_item.py
- [X] T015 [P] [US1] Create integration test for add command in tests/integration/test_cli.py
- [X] T016 [US1] Implement list_items method in TodoService to show added items
- [X] T017 [US1] Implement CLI command for listing items in src/cli/main.py

## Phase 4: User Story 2 - View and Manage Todo Items (Priority: P2)

As a user, I want to view, mark as complete, and remove todo items so that I can manage my tasks effectively.

**Independent Test**: Can be fully tested by adding items, viewing them, marking them as complete, and removing them, delivering the complete task management cycle.

- [X] T018 [US2] Implement complete_item method in TodoService
- [X] T019 [US2] Implement CLI command for completing items in src/cli/main.py
- [X] T020 [US2] Implement uncomplete_item method in TodoService
- [X] T021 [US2] Implement CLI command for uncompleting items in src/cli/main.py
- [X] T022 [US2] Implement delete_item method in TodoService
- [X] T023 [US2] Implement CLI command for deleting items in src/cli/main.py
- [X] T024 [P] [US2] Create unit tests for complete/uncomplete/delete in tests/unit/test_todo_service.py
- [X] T025 [P] [US2] Create integration test for management commands in tests/integration/test_cli.py

## Phase 5: User Story 3 - Persistent Storage (Priority: P3)

As a user, I want my todo list to persist between sessions so that my tasks remain available when I return to the application.

**Independent Test**: Can be fully tested by adding items, closing the application, reopening it, and verifying the items still exist, delivering data persistence value.

- [X] T026 [US3] Implement load_from_file method in storage utility
- [X] T027 [US3] Implement save_to_file method in storage utility
- [X] T028 [US3] Integrate persistence with TodoList model
- [X] T029 [US3] Update TodoService to use persistent storage
- [X] T030 [P] [US3] Create unit tests for persistence in tests/unit/test_todo_service.py
- [X] T031 [P] [US3] Create integration test for persistence in tests/integration/test_cli.py

## Phase 6: Polish & Cross-Cutting Concerns

Final touches, error handling, and edge cases to ensure robustness.

- [X] T032 Implement error handling for invalid item IDs
- [X] T033 Implement error handling for file access issues
- [X] T034 Add validation for empty todo descriptions
- [X] T035 Implement proper error messages per FR-007
- [X] T036 Add help text and usage instructions to CLI
- [X] T037 Create comprehensive test suite covering edge cases
- [X] T038 Update README.md with usage instructions
- [X] T039 Run full test suite to verify all functionality
- [X] T040 Perform final integration test of all features

## Dependencies

User stories can be developed independently but require the foundational components from Phase 2.

## Parallel Execution Examples

**User Story 1 tasks that can run in parallel:**
- T013, T014, T015 (unit and integration tests)

**User Story 2 tasks that can run in parallel:**
- T024, T025 (tests for management features)

**User Story 3 tasks that can run in parallel:**
- T030, T031 (persistence tests)

## Implementation Strategy

**MVP Scope**: Phases 1, 2, and 3 (T001-T017) provide the core functionality to add and list todo items with basic CLI interface.

**Incremental Delivery**: Each user story phase provides a complete, independently testable increment of functionality.