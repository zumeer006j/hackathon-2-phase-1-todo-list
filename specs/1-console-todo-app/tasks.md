---
description: "Task list for Phase I Console Todo App implementation"
---

# Tasks: Console Todo App

**Input**: Design documents from `/specs/1-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Project root**: `main.py`, `models.py`, `services.py`, `cli.py`
- Paths shown below assume single project structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are generated based on the user stories, data model, and API contracts from the design documents.

  Tasks are organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure with main.py, models.py, services.py, cli.py files
- [X] T002 Set up basic Python project configuration
- [X] T003 [P] Add initial project documentation files

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Todo data model in models.py with id, description, completed fields
- [X] T005 [P] Implement validation methods for Todo model (description not empty, id uniqueness)
- [X] T006 Create in-memory storage structure in services.py (list/dict for todos)
- [X] T007 [P] Implement unique ID generator for new todos
- [X] T008 Create basic CLI interface framework in cli.py with command parsing
- [X] T009 Implement basic application loop in main.py

**Checkpoint**: Foundation ready - user story implementation can now begin

---
## Phase 3: User Story 1 - Add Todo (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list by entering a description in the console application

**Independent Test**: Can be fully tested by starting the app, entering the add command with a description, and verifying the todo appears in the list with a unique ID and incomplete status.

### Implementation for User Story 1

- [X] T010 [P] [US1] Implement add_todo function in services.py that accepts description and returns new Todo
- [X] T011 [US1] Implement validation for empty descriptions in models.py
- [X] T012 [US1] Add command handling for 'add' in cli.py
- [X] T013 [US1] Implement success response for add command in cli.py: "Added todo: [ID] "description text" (Incomplete)"
- [X] T014 [US1] Implement error response for empty descriptions in cli.py: "Error: Description cannot be empty"
- [X] T015 [US1] Connect CLI add command to service layer in main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View Todos (Priority: P1)

**Goal**: Enable users to see all their todos with their completion status to track what needs to be done

**Independent Test**: Can be fully tested by adding some todos and then viewing the complete list to verify all todos are displayed with their ID, description, and completion status.

### Implementation for User Story 2

- [X] T016 [P] [US2] Implement get_all_todos function in services.py that returns all todos
- [X] T017 [US2] Add command handling for 'view'/'list' in cli.py
- [X] T018 [US2] Implement success response for view command in cli.py: display todos with format "[ID] [ ]/[[x]] "description" (Complete/Incomplete)"
- [X] T019 [US2] Implement empty list response for view command in cli.py: "No todos found."
- [X] T020 [US2] Connect CLI view command to service layer in main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Todo Complete (Priority: P2)

**Goal**: Enable users to mark a todo as complete when they finish a task to track their progress

**Independent Test**: Can be fully tested by adding a todo, marking it as complete, and verifying the status updates when viewing the list.

### Implementation for User Story 3

- [X] T021 [P] [US3] Implement complete_todo function in services.py that accepts ID and marks todo as complete
- [X] T022 [P] [US3] Implement find_todo_by_id function in services.py for lookup operations
- [X] T023 [US3] Add command handling for 'complete'/'done' in cli.py
- [X] T024 [US3] Implement success response for complete command in cli.py: "Todo [ID] marked as complete: "description""
- [X] T025 [US3] Implement error response for invalid ID in cli.py: "Error: Todo with ID [ID] not found"
- [X] T026 [US3] Connect CLI complete command to service layer in main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---
## Phase 6: User Story 4 - Update Todo Description (Priority: P3)

**Goal**: Enable users to update the description of an existing todo when they need to change what the task says

**Independent Test**: Can be fully tested by adding a todo, updating its description, and verifying the change is reflected when viewing the list.

### Implementation for User Story 4

- [X] T027 [P] [US4] Implement update_todo function in services.py that accepts ID and new description
- [X] T028 [US4] Add command handling for 'update' in cli.py
- [X] T029 [US4] Implement success response for update command in cli.py: "Updated todo [ID]: "new description""
- [X] T030 [US4] Implement error responses for update command in cli.py: "Error: Todo with ID [ID] not found" and "Error: Description cannot be empty"
- [X] T031 [US4] Connect CLI update command to service layer in main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---
## Phase 7: User Story 5 - Delete Todo (Priority: P3)

**Goal**: Enable users to remove a todo from their list when it's no longer needed

**Independent Test**: Can be fully tested by adding a todo, deleting it, and verifying it no longer appears when viewing the list.

### Implementation for User Story 5

- [X] T032 [P] [US5] Implement delete_todo function in services.py that accepts ID and removes todo
- [X] T033 [US5] Add command handling for 'delete' in cli.py
- [X] T034 [US5] Implement success response for delete command in cli.py: "Deleted todo [ID]: "description""
- [X] T035 [US5] Implement error response for delete command in cli.py: "Error: Todo with ID [ID] not found"
- [X] T036 [US5] Connect CLI delete command to service layer in main.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 8: Additional Commands & Error Handling

**Goal**: Implement remaining CLI commands and comprehensive error handling

- [X] T037 [P] Add command handling for 'help'/'?' in cli.py with available commands list
- [X] T038 [P] Add command handling for 'quit'/'exit' in cli.py
- [X] T039 Implement comprehensive error handling for invalid commands in cli.py
- [X] T040 Handle edge cases for special characters in descriptions
- [X] T041 Handle insufficient arguments to commands
- [X] T042 [P] Add help text display with all available commands

**Checkpoint**: All core functionality is implemented

---
## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T043 [P] Documentation updates in docstrings for all modules
- [X] T044 Code cleanup and refactoring
- [X] T045 [P] Add input sanitization and validation
- [X] T046 [P] Add proper error handling throughout application
- [X] T047 Final testing and validation of all features
- [X] T048 [P] Run quickstart validation to ensure app works as expected

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Additional Commands (Phase 8)**: Depends on all core user stories being complete
- **Polish (Final Phase)**: Depends on all user stories and additional commands being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May depend on US1 for basic functionality but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Models before services
- Services before CLI commands
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel by different developers
- All tasks within different user stories can run in parallel
- Tasks marked [P] within each user story can run in parallel

---
## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Todo)
4. Complete Phase 4: User Story 2 (View Todos)
5. **STOP and VALIDATE**: Test Add and View functionality together
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (Add feature!)
3. Add User Story 2 → Test independently → Deploy/Demo (View feature!)
4. Add User Story 3 → Test independently → Deploy/Demo (Complete feature!)
5. Add User Story 4 → Test independently → Deploy/Demo (Update feature!)
6. Add User Story 5 → Test independently → Deploy/Demo (Delete feature!)
7. Add Additional Commands → Test → Deploy/Demo (Full CLI!)
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add Todo)
   - Developer B: User Story 2 (View Todos)
   - Developer C: User Story 3 (Complete Todo)
   - Developer D: User Story 4 (Update Todo) and User Story 5 (Delete Todo)
3. Stories complete and integrate independently
4. Phase 8 and 9 completed after all user stories are done

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence