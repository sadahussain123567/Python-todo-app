---
description: "Task list for In-Memory Python Console Todo App implementation"
---

# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `/specs/001-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification does not explicitly request tests, but we'll include them for better quality assurance.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Create src/todo_app/ directory structure with __init__.py files
- [x] T003 [P] Create src/todo_app/models/__init__.py
- [x] T004 [P] Create src/todo_app/storage/__init__.py
- [x] T005 [P] Create src/todo_app/commands/__init__.py
- [x] T006 [P] Create src/todo_app/cli/__init__.py
- [x] T007 Create tests/ directory structure with __init__.py files
- [x] T008 Create todo_main.py application entry point

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T009 Create Todo domain model in src/todo_app/models/todo.py
- [x] T010 Create in-memory storage implementation in src/todo_app/storage/in_memory_store.py
- [x] T011 Create command handlers interface in src/todo_app/commands/handlers.py
- [x] T012 Create CLI main application structure in src/todo_app/cli/main.py
- [x] T013 Create basic application entry point in todo_main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo via CLI (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos to the list via CLI command

**Independent Test**: Can be fully tested by running the app with an "add" command and verifying the todo appears in the list. Delivers the core value of capturing tasks.

### Implementation for User Story 1

- [x] T014 [P] [US1] Implement Todo model with id, title, completed, created_at fields in src/todo_app/models/todo.py
- [x] T015 [US1] Implement add_todo method in src/todo_app/storage/in_memory_store.py
- [x] T016 [US1] Implement add_todo command handler in src/todo_app/commands/handlers.py
- [x] T017 [US1] Add "add" command support to CLI interface in src/todo_app/cli/main.py
- [x] T018 [US1] Add CLI argument parsing for add command in src/todo_app/cli/main.py
- [x] T019 [US1] Add error handling for empty todo titles in src/todo_app/commands/handlers.py
- [x] T020 [US1] Test adding todos via CLI and verify they appear in the list

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todos via CLI (Priority: P1)

**Goal**: Enable users to see all their todos in the console with status and IDs

**Independent Test**: Can be fully tested by adding todos and then running the list command to verify all todos are displayed with their status.

### Implementation for User Story 2

- [x] T021 [P] [US2] Implement get_all_todos method in src/todo_app/storage/in_memory_store.py
- [x] T022 [P] [US2] Implement get_todo_by_id method in src/todo_app/storage/in_memory_store.py
- [x] T023 [US2] Implement list_todos command handler in src/todo_app/commands/handlers.py
- [x] T024 [US2] Add "view" command support to CLI interface in src/todo_app/cli/main.py
- [x] T025 [US2] Format output to show ID, status [ ]/[x], and title in src/todo_app/commands/handlers.py
- [x] T026 [US2] Handle case when no todos exist in src/todo_app/commands/handlers.py
- [x] T027 [US2] Test viewing todos via CLI and verify proper display format

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todo as Complete (Priority: P2)

**Goal**: Enable users to mark a todo as complete by referencing its ID

**Independent Test**: Can be fully tested by adding a todo, marking it as complete, and verifying its status changes.

### Implementation for User Story 3

- [x] T028 [US3] Implement update_todo method in src/todo_app/storage/in_memory_store.py
- [x] T029 [US3] Implement mark_complete command handler in src/todo_app/commands/handlers.py
- [x] T030 [US3] Add "complete" command support to CLI interface in src/todo_app/cli/main.py
- [x] T031 [US3] Add error handling for non-existent todo IDs in src/todo_app/commands/handlers.py
- [x] T032 [US3] Implement mark_incomplete command handler in src/todo_app/commands/handlers.py
- [x] T033 [US3] Add "incomplete" command support to CLI interface in src/todo_app/cli/main.py
- [x] T034 [US3] Test marking todos as complete/incomplete via CLI

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Todo Description (Priority: P2)

**Goal**: Enable users to update the description of an existing todo by referencing its ID

**Independent Test**: Can be fully tested by adding a todo, updating its description, and verifying the change persists.

### Implementation for User Story 4

- [x] T035 [US4] Implement update_todo_description method in src/todo_app/commands/handlers.py
- [x] T036 [US4] Add "update" command support to CLI interface in src/todo_app/cli/main.py
- [x] T037 [US4] Add CLI argument parsing for update command in src/todo_app/cli/main.py
- [x] T038 [US4] Add validation for updated todo title in src/todo_app/commands/handlers.py
- [x] T039 [US4] Test updating todo descriptions via CLI

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Todo (Priority: P3)

**Goal**: Enable users to remove a todo from their list by referencing its ID

**Independent Test**: Can be fully tested by adding a todo, deleting it, and verifying it no longer appears in the list.

### Implementation for User Story 5

- [x] T040 [US5] Implement delete_todo method in src/todo_app/storage/in_memory_store.py
- [x] T041 [US5] Implement delete_todo command handler in src/todo_app/commands/handlers.py
- [x] T042 [US5] Add "delete" command support to CLI interface in src/todo_app/cli/main.py
- [x] T043 [US5] Add error handling for delete operations in src/todo_app/commands/handlers.py
- [x] T044 [US5] Ensure IDs are not reused after deletion in src/todo_app/storage/in_memory_store.py
- [x] T045 [US5] Test deleting todos via CLI and verify they're removed from the list

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T046 [P] Add help command to display available commands in src/todo_app/cli/main.py
- [x] T047 [P] Add quit/exit command functionality in src/todo_app/cli/main.py
- [x] T048 [P] Add comprehensive error handling across all commands in src/todo_app/commands/handlers.py
- [x] T049 [P] Add input validation for all command arguments in src/todo_app/cli/main.py
- [x] T050 [P] Improve user experience with better prompts and messages in src/todo_app/cli/main.py
- [x] T051 [P] Add logging functionality for debugging in src/todo_app/cli/main.py
- [x] T052 Run quickstart.md validation to ensure all commands work as specified

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all foundational tasks together:
Task: "Create Todo model in src/todo_app/models/todo.py"
Task: "Create in-memory storage implementation in src/todo_app/storage/in_memory_store.py"
Task: "Create command handlers interface in src/todo_app/commands/handlers.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence