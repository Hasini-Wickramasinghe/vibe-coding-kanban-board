# Frontend — Kanban Studio

## Overview

Next.js 16 (App Router) single-page Kanban demo. All board state is currently **in-memory** in React — no backend, no auth, no persistence. This is the starting point for Parts 3–7 and 10 of the project plan.

## Run locally (standalone)

```bash
npm install
npm run dev        # http://localhost:3000
npm run test:unit  # Vitest
npm run test:e2e   # Playwright (starts dev server)
```

When integrated with Docker (Part 3+), the app is statically exported and served by FastAPI at `http://localhost:8000/`.

Static export is enabled via `output: "export"` in `next.config.ts`. Build output goes to `frontend/out/` and is copied into `backend/static/` during the Docker build.

## Tech stack

| Tool | Purpose |
|------|---------|
| Next.js 16 | App framework (App Router) |
| React 19 | UI |
| Tailwind CSS 4 | Styling via `@import "tailwindcss"` and CSS variables |
| @dnd-kit | Drag-and-drop (columns + cards) |
| Vitest + Testing Library | Unit/component tests |
| Playwright | E2e tests |

## Directory structure

```
frontend/
  src/
    app/
      layout.tsx      # Root layout, fonts (Space Grotesk, Manrope), metadata
      page.tsx        # Renders <KanbanBoard />
      globals.css     # Color tokens and base styles
    components/
      KanbanBoard.tsx       # Main board: state, DnD context, handlers
      KanbanColumn.tsx      # Single column: droppable, rename input, card list
      KanbanCard.tsx        # Sortable card with delete button
      KanbanCardPreview.tsx # Drag overlay preview (no delete button)
      NewCardForm.tsx       # Collapsible add-card form per column
    lib/
      kanban.ts             # Types, initialData, moveCard logic, createId
  tests/
    kanban.spec.ts          # Playwright e2e
  src/lib/kanban.test.ts    # moveCard unit tests
  src/components/KanbanBoard.test.tsx  # Component tests
```

## Data model (`src/lib/kanban.ts`)

```typescript
Card     = { id, title, details }
Column   = { id, title, cardIds: string[] }
BoardData = { columns: Column[], cards: Record<string, Card> }
```

- **5 fixed columns** seeded in `initialData`: Backlog, Discovery, In Progress, Review, Done
- **8 sample cards** pre-populated across columns
- Columns cannot be added or removed in the UI — only renamed
- Cards can be added, deleted, and dragged between columns

### Key functions

- `moveCard(columns, activeId, overId)` — pure function for reordering within a column or moving between columns. Used by `KanbanBoard` on drag end.
- `createId(prefix)` — generates IDs like `card-{random}{timestamp}`

## Components

### KanbanBoard

Central state owner. Holds `board: BoardData` in `useState`, initialized from `initialData`.

Handlers (all update local state only):

| Handler | Behavior |
|---------|----------|
| `handleRenameColumn` | Updates column title inline |
| `handleAddCard` | Creates card, appends ID to column's `cardIds` |
| `handleDeleteCard` | Removes card from `cards` map and column's `cardIds` |
| `handleDragEnd` | Calls `moveCard()` to update column `cardIds` |

Uses `@dnd-kit/core` (`DndContext`, `DragOverlay`, `PointerSensor` with 6px activation distance) and `@dnd-kit/sortable` in child components.

### KanbanColumn

- Droppable zone (`useDroppable`) with yellow ring highlight on hover
- Inline editable column title (`<input>`)
- Renders sortable cards via `SortableContext`
- Empty state: dashed "Drop a card here" placeholder
- `data-testid="column-{id}"`

### KanbanCard

- Sortable item (`useSortable`) — entire card is draggable
- Displays title, details, and a "Remove" button
- `data-testid="card-{id}"`

### NewCardForm

- Toggle: "Add a card" button expands to title + details form
- Submit requires non-empty title; details default to "No details yet." on the board if empty

## Styling

Colors match root `AGENTS.md` via CSS variables in `globals.css`:

| Token | Value | Usage |
|-------|-------|-------|
| `--accent-yellow` | `#ecad0a` | Accents, column indicators |
| `--primary-blue` | `#209dd7` | Links, focus states |
| `--secondary-purple` | `#753991` | Submit buttons (Add card) |
| `--navy-dark` | `#032147` | Headings |
| `--gray-text` | `#888888` | Supporting text |

Layout: max-width 1500px, 5-column grid on large screens, decorative radial gradient backgrounds.

## Tests

### Unit (`kanban.test.ts`)

Tests `moveCard`: same-column reorder, cross-column move, drop to column end.

### Component (`KanbanBoard.test.tsx`)

- Renders 5 columns
- Renames a column via input
- Adds and removes a card

### E2e (`tests/kanban.spec.ts`)

- Page loads with heading and 5 columns
- Adds a card through the form
- Drags `card-1` to Review column via mouse events

Playwright config starts `npm run dev` on port 3000. Will be updated to port 8000 when served from Docker.

## What is NOT implemented yet

These will be added in later plan parts:

- Static export config (`output: 'export'` in `next.config.ts`)
- Login / logout UI and session handling (Part 4)
- API client and backend persistence (Parts 6–7)
- Loading and error states for API calls (Part 7)
- AI chat sidebar (Part 10)
- Card inline editing (cards are display-only after creation; only column titles are editable)

## Planned changes (for agents)

When wiring to the backend, preserve the existing `BoardData` shape where possible so components need minimal changes. Replace `useState(initialData)` with fetch from `GET /api/board` and mutation handlers with API calls. The normalized DB stores tasks separately; the API should assemble the `BoardData` response the frontend already expects.
