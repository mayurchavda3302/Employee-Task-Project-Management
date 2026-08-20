# Employee Task & Project Management System (ETPMS)

A full-stack, Jira-inspired **Employee Task & Project Management System** built with **Laravel** (backend/API) and **MongoDB** (primary database).

> Reference product for feature parity: [Atlassian Jira](https://www.atlassian.com/software/jira)

---

## 1. Project Overview

**Goal:** Build a system where an organization can manage employees, projects, tasks/issues, bugs, sprints, and team collaboration — similar to Jira, but scoped for internal company use.

**Core idea:**
- Admin/Manager creates **Projects**
- Projects contain **Tasks / Issues / Bugs** (all under one "Issue" model, differentiated by `type`)
- Issues are assigned to **Employees**
- Issues move through a **Kanban-style workflow** (To Do → In Progress → In Review → Done)
- Everything is tracked with **comments, attachments, history/activity logs, and notifications**

**Target users / roles:**
- Super Admin (owns the platform / company)
- Project Manager / Team Lead
- Developer / Employee (assignee)
- Reporter / QA (can raise bugs, may not be a developer)
- (Optional) Client / Viewer — read-only access

---

## 2. Tech Stack

### Backend
- **Laravel 11.x** (PHP 8.2+)
- **MongoDB** as primary database — using the official `mongodb/laravel-mongodb` package (Jenssegers/Laravel-MongoDB successor)
- **Laravel's built-in session-based Auth** (via Laravel Breeze's Livewire/Blade starter kit) — since we're going full Laravel UI, use classic web-guard auth for the app itself, not token auth
  - No need for Sanctum/Passport for an academic project — keep auth simple with the default web guard
- **Spatie Laravel Permission** (or custom) for Roles & Permissions — note: needs adapting for Mongo, or keep a small roles/permissions table in MySQL if you go hybrid DB (many teams keep just auth/permissions relational and everything else in Mongo)
- **In-app notifications only** — store notification records in a MongoDB `notifications` collection and show them via a Livewire notification bell component. No email sending, no queues, no Redis required for an MVP/academic scope.

### Frontend — 100% Laravel (no separate JS framework/SPA)
Since this is meant to be **fully built in Laravel**, skip Vue/React/Inertia entirely and use Laravel's own full-stack tools:
- **Blade** — all views/pages/layouts
- **Livewire 3** — for dynamic, reactive components (Kanban board, comment threads, live search, modals) without writing a separate API + JS app. Livewire lets you write PHP that reacts to user interaction and re-renders Blade automatically.
- **Alpine.js** — bundled with Livewire, used for small client-side UI behavior (dropdowns, toggles, tabs) that doesn't need a server round-trip
- **Laravel Blade Components** — reusable UI pieces (`<x-issue-card>`, `<x-status-badge>`, `<x-modal>`, etc.)
- **wire:navigate** (Livewire SPA-mode navigation) — gives you fast, no-full-reload page transitions while still being 100% Blade/Livewire, no separate SPA framework needed

### UI/Styling
- **Tailwind CSS**
- **Livewire + Alpine drag-and-drop** for the Kanban board: use `@alpinejs/sortablejs` plugin or plain **SortableJS** wired into a Livewire component (`wire:sortable` community package `livewire-sortable` / `wireui` works well)
- Optional component kits that work great with Blade + Livewire: **WireUI**, **Livewire UI Spotlight**, **Flux UI** (official Livewire component library from Laravel), or **Filament** (see Admin Panel note below)
- Icons: `blade-ui-kit/blade-icons` or Heroicons via Blade components

### Admin Panel (optional shortcut)
- Instead of hand-building the whole Admin Panel module, you can use **Filament PHP** (built on Livewire) to auto-generate CRUD-heavy admin screens (manage users, projects, roles) fast, then hand-build the custom Jira-style board/issue UI separately in Blade+Livewire. This keeps the entire stack Laravel-native (Filament is a Laravel package, not a separate frontend).

### Database
- **MongoDB** (Atlas cloud or self-hosted) — document-based, good fit for flexible issue fields, comments, activity logs
- Optional hybrid: keep **MySQL** for strictly relational data (roles/permissions, billing) if needed — but pure MongoDB is fine for this scope

### DevOps / Tooling
- **Laravel Sail** or **Docker Compose** (PHP + MongoDB only — no Redis/Mailhog needed for this scope)
- **Git + GitHub** (version control) — you can even dogfood by tracking this project's own tasks in the system once built
- **Laravel Pint** (code style), **PHPUnit / Pest** (testing) — optional, add if your MCA project needs a testing section

---

## 3. High-Level Modules

- [ ] Authentication & Authorization
- [ ] Organization / Company & Team setup
- [ ] Project Management
- [ ] Issue/Task/Bug Tracking
- [ ] Kanban / Sprint Board
- [ ] Comments & Activity Log
- [ ] File Attachments
- [ ] Notifications
- [ ] Time Tracking / Worklogs
- [ ] Dashboard & Reports
- [ ] Search, Filters & Labels
- [ ] Admin Panel

---

## 4. Detailed Feature Checklist

### 4.1 Authentication & User Management
- [ ] User registration & login (email/password)
- [ ] ~~Email verification~~ — skipped, no mail sending in this scope
- [ ] Forgot password / reset password (can be simplified to an admin-reset flow instead of emailed reset links, to avoid mail setup)
- [ ] JWT / Sanctum token-based API auth
- [ ] Social login (optional: Google)
- [ ] User profile (name, avatar, designation, department, bio)
- [ ] Role-based access control (Admin, Manager, Employee, Reporter/Viewer)
- [ ] Permission-based access (per-project roles: e.g., a user can be Admin in one project, Viewer in another)
- [ ] Account activation/deactivation by Admin
- [ ] Activity/login history per user

### 4.2 Organization / Team Setup
- [ ] Create Company/Workspace
- [ ] Add team members (Admin creates the account directly and shares credentials — no email invite flow needed)
- [ ] Departments/Teams (e.g., Backend, Frontend, QA, DevOps)
- [ ] Assign employees to teams
- [ ] Employee directory (list of all employees with roles & teams)

### 4.3 Project Management
- [ ] Create/Edit/Delete Project
- [ ] Project key/short-code (like Jira's "PROJ-123")
- [ ] Project types (Software, Business, Bug-tracking)
- [ ] Add/remove project members
- [ ] Project roles (Lead, Member, Viewer)
- [ ] Project status (Active, On Hold, Completed, Archived)
- [ ] Project description, start date, due date
- [ ] Project-level settings (workflow, issue types allowed)
- [ ] Multiple boards per project (optional, advanced)

### 4.4 Issue / Task / Bug Tracking (Core Module)
- [ ] Create Issue with type: `Task`, `Bug`, `Story`, `Epic`, `Subtask`
- [ ] Auto-generated Issue ID (e.g., `EMP-101`)
- [ ] Title, description (rich text editor), priority (Low/Medium/High/Critical)
- [ ] Status (To Do, In Progress, In Review, Testing, Done, Reopened)
- [ ] Assignee & Reporter fields
- [ ] Due date / Start date
- [ ] Story points / estimated hours
- [ ] Labels/Tags (custom, color-coded)
- [ ] Linked issues ("blocks", "is blocked by", "relates to", "duplicates")
- [ ] Subtasks / checklist within an issue
- [ ] Epics grouping multiple stories/tasks
- [ ] Bug-specific fields: severity, steps to reproduce, environment, browser/device
- [ ] Attachments on issue (screenshots, logs, files)
- [ ] Watchers (users who get notified of updates without being assigned)
- [ ] Issue history/audit trail (who changed what & when)

### 4.5 Kanban Board / Sprint Board
- [ ] Drag-and-drop board (columns = statuses)
- [ ] Customizable columns per project
- [ ] Swimlanes (by assignee / epic / priority)
- [ ] Backlog view
- [ ] Sprint creation (start/end date, sprint goal)
- [ ] Move issues into/out of sprint
- [ ] Sprint start/complete actions
- [ ] Burndown chart per sprint
- [ ] Filter board by assignee, label, priority, issue type
- [ ] Board-level quick search

### 4.6 Comments & Collaboration
- [ ] Comment thread on each issue
- [ ] @mentions in comments (trigger notification)
- [ ] Rich text / markdown support in comments
- [ ] Edit/delete own comments
- [ ] Emoji reactions (optional, nice-to-have)

### 4.7 Activity Log / Audit Trail
- [ ] Global activity feed per project
- [ ] Per-issue activity log (status changes, assignee changes, comments, attachments)
- [ ] "Created by" / "Updated by" / timestamps everywhere
- [ ] Exportable audit log (CSV)

### 4.8 File Attachments
- [ ] Upload files/images to issues & comments
- [ ] File size/type validation
- [ ] Store via Laravel Filesystem, **local disk** (`storage/app/public`) — no S3/cloud storage needed for this scope
- [ ] Preview images inline
- [ ] Download/delete attachment (with permission checks)

### 4.9 Notifications (in-app only — kept simple)
- [ ] In-app notification bell (unread count)
- [ ] Notification triggers: assigned to you, mentioned in a comment, status changed on your issue
- [ ] Notification list/center page (mark as read/unread)
- [ ] ~~Email notifications~~ — skipped for this scope
- [ ] ~~Real-time WebSocket push (Reverb/Echo)~~ — skipped; simple polling or refresh-on-action is enough for an academic project

### 4.10 Time Tracking / Worklogs
- [ ] Log work/time spent on an issue
- [ ] Original estimate vs. time remaining vs. time logged
- [ ] Timer (start/stop) on a task (optional, nice-to-have)
- [ ] Timesheet report per employee/week/project

### 4.11 Dashboard & Reports
- [ ] Personal dashboard ("My Tasks", "Assigned to Me", "Overdue")
- [ ] Project dashboard (open vs closed issues, workload per member)
- [ ] Charts: issues by status, issues by priority, burndown/velocity chart
- [ ] Team workload/capacity view
- [ ] Export reports (PDF/Excel)

### 4.12 Search & Filters
- [ ] Global search (issues, projects, users)
- [ ] Advanced filters (status + assignee + label + priority combos)
- [ ] Saved filters ("My Open Bugs", etc.)
- [ ] Full-text search on title/description (MongoDB text index)

### 4.13 Admin Panel
- [ ] Manage all users
- [ ] Manage all projects
- [ ] System-wide settings (issue types, workflows, statuses)
- [ ] Roles & permissions management UI
- [ ] Usage/analytics overview

### 4.14 Nice-to-Have / Stretch Goals
- [ ] Calendar view (deadlines, sprints)
- [ ] Gantt chart / roadmap view (epics timeline)
- [ ] Slack/Discord/Teams integration for notifications
- [ ] REST API docs (Swagger/OpenAPI) for third-party integration
- [ ] Dark mode
- [ ] Mobile-responsive UI / PWA
- [ ] Multi-language support (i18n)
- [ ] Audit export & GDPR-style data export

---

## 5. Suggested MongoDB Collections (Schema Sketch)

> MongoDB is schema-flexible, but plan a consistent structure per collection.

```
users
  _id, name, email, password, avatar, designation, department_id,
  role, is_active, created_at, updated_at

companies (optional, for multi-tenant)
  _id, name, owner_id, created_at

teams
  _id, company_id, name, member_ids[]

projects
  _id, name, key, description, lead_id, member_ids[], status,
  start_date, due_date, created_at, updated_at

issues
  _id, project_id, issue_key ("EMP-101"), type (task/bug/story/epic/subtask),
  title, description, status, priority, assignee_id, reporter_id,
  labels[], story_points, due_date, epic_id, parent_id (for subtasks),
  linked_issues: [{ issue_id, relation_type }],
  watchers[], created_at, updated_at

comments
  _id, issue_id, user_id, body, mentions[], created_at, updated_at

attachments
  _id, issue_id (or comment_id), uploaded_by, file_path, file_name,
  file_type, file_size, created_at

activity_logs
  _id, issue_id/project_id, user_id, action, field_changed,
  old_value, new_value, created_at

sprints
  _id, project_id, name, goal, start_date, end_date, status, issue_ids[]

notifications
  _id, user_id, type, data, read_at, created_at

worklogs
  _id, issue_id, user_id, time_spent_minutes, description, logged_at
```

---

## 6. Suggested API Endpoints (REST)

```
Auth
  POST   /api/register
  POST   /api/login
  POST   /api/logout
  POST   /api/forgot-password
  POST   /api/reset-password
  GET    /api/me

Users
  GET    /api/users
  GET    /api/users/{id}
  PUT    /api/users/{id}
  DELETE /api/users/{id}

Projects
  GET    /api/projects
  POST   /api/projects
  GET    /api/projects/{id}
  PUT    /api/projects/{id}
  DELETE /api/projects/{id}
  POST   /api/projects/{id}/members

Issues
  GET    /api/projects/{id}/issues
  POST   /api/projects/{id}/issues
  GET    /api/issues/{id}
  PUT    /api/issues/{id}
  DELETE /api/issues/{id}
  PATCH  /api/issues/{id}/status
  PATCH  /api/issues/{id}/assign

Comments
  GET    /api/issues/{id}/comments
  POST   /api/issues/{id}/comments
  DELETE /api/comments/{id}

Attachments
  POST   /api/issues/{id}/attachments
  DELETE /api/attachments/{id}

Sprints
  GET    /api/projects/{id}/sprints
  POST   /api/projects/{id}/sprints
  PATCH  /api/sprints/{id}/start
  PATCH  /api/sprints/{id}/complete

Notifications
  GET    /api/notifications
  PATCH  /api/notifications/{id}/read

Worklogs
  POST   /api/issues/{id}/worklogs
  GET    /api/issues/{id}/worklogs

Dashboard/Reports
  GET    /api/dashboard/my-tasks
  GET    /api/projects/{id}/reports
```

---

## 7. Frontend Pages / Screens Checklist (all Blade + Livewire — no separate SPA)

- [ ] Login / Register / Forgot Password
- [ ] Onboarding (create company/first project)
- [ ] Dashboard (My Tasks, Overdue, Recent Activity)
- [ ] Projects list page
- [ ] Project detail page (tabs: Board, Backlog, Sprints, Settings, Members)
- [ ] Kanban board (drag & drop)
- [ ] Issue detail modal/page (description, comments, attachments, activity, subtasks)
- [ ] Create/Edit Issue modal
- [ ] Backlog view
- [ ] Sprint planning page
- [ ] Reports page (charts)
- [ ] Team/Members page
- [ ] User profile & settings page
- [ ] Notification center
- [ ] Admin panel (users, projects, roles)
- [ ] Global search results page

---

## 8. Suggested Development Roadmap (Phases)

### Phase 1 — Foundation
- [ ] Laravel project setup + MongoDB connection (`mongodb/laravel-mongodb`)
- [ ] Install **Laravel Breeze (Livewire stack)** for scaffolded auth views (login/register/profile) — pure Blade + Livewire, no JS framework
- [ ] Install & configure **Livewire 3** + **Alpine.js** + **Tailwind**
- [ ] Roles & permissions base structure

### Phase 2 — Core Project & Issue Management
- [ ] CRUD: Projects (Blade views + Livewire components, e.g. `ProjectList`, `ProjectForm`)
- [ ] CRUD: Issues (Task/Bug/Story) via Livewire components
- [ ] Assign issues to users
- [ ] Basic status workflow

### Phase 3 — Board & Collaboration
- [ ] Kanban board as a Livewire component with SortableJS drag-and-drop, `wire:sortable` for persisting column/order changes to MongoDB
- [ ] Comments on issues (Livewire component, live-updating without page reload)
- [ ] File attachments (Livewire file upload)
- [ ] Activity log (Blade partial rendered from `activity_logs` collection)

### Phase 4 — Sprints & Notifications
- [ ] Sprint management + backlog (Livewire)
- [ ] In-app notifications only (no email, no WebSockets — Livewire's built-in re-render on page interaction is enough)

### Phase 5 — Reporting & Polish
- [ ] Dashboard charts (burndown, workload)
- [ ] Time tracking/worklogs
- [ ] Global search & filters
- [ ] Admin panel
- [ ] Testing, bug-fixing, deployment

### Phase 6 — Stretch Goals
- [ ] Calendar/Gantt view
- [ ] Third-party integrations (Slack, GitHub)
- [ ] API docs (Swagger)
- [ ] PWA/mobile responsiveness

---

## 9. Non-Functional Requirements

- [ ] Responsive UI (desktop + tablet + mobile)
- [ ] Role-based data access enforced at API level, not just UI
- [ ] Input validation (Laravel Form Requests) on every endpoint
- [ ] Rate limiting on auth endpoints
- [ ] Indexes on MongoDB collections for frequently queried fields (`project_id`, `assignee_id`, `status`)
- [ ] Pagination on all list endpoints
- [ ] Proper error handling & consistent API response format
- [ ] Environment-based config (.env for dev/staging/prod)
- [ ] Automated tests (feature tests for critical flows: auth, issue CRUD, board updates)
- [ ] Basic logging/monitoring (Laravel Log + optional Sentry)

---

## 10. Suggested Folder Structure (Full Laravel — Blade + Livewire)

```
app/
  Models/               (User, Project, Issue, Comment, Attachment, Sprint, ...)
  Http/
    Controllers/          (thin controllers — mostly for simple page loads; Livewire handles the rest)
    Requests/              (Form Request validation classes)
    Middleware/
  Livewire/
    Projects/             (ProjectList, ProjectForm, ProjectShow)
    Issues/                (IssueList, IssueForm, IssueDetailModal)
    Board/                 (KanbanBoard, BoardColumn, BoardCard)
    Comments/              (CommentThread, CommentForm)
    Sprints/               (SprintList, SprintPlanner, BacklogView)
    Notifications/         (NotificationBell, NotificationList)
    Dashboard/             (MyTasksWidget, ReportsChart)
  Services/              (business logic layer, e.g., IssueService, SprintService)
  Notifications/          (IssueAssigned, CommentMentioned, ...)
  Policies/               (authorization logic per model)
  Events/ + Listeners/    (IssueUpdated -> broadcast via Reverb, etc.)
resources/
  views/
    layouts/               (app.blade.php, guest.blade.php)
    components/            (x-issue-card, x-status-badge, x-modal, x-avatar)
    livewire/               (Blade templates paired with each Livewire component)
    pages/                  (static/simple Blade pages: dashboard.blade.php, etc.)
routes/
  web.php                (all routes — no api.php needed unless you add a public API later)
config/
  database.php           (mongodb connection config)
```

---

## 11. Getting Started (once you begin coding)

1. `composer create-project laravel/laravel etpms`
2. `composer require mongodb/laravel-mongodb`
3. Configure `.env` with your MongoDB connection string
4. `composer require laravel/breeze --dev` then `php artisan breeze:install livewire` — scaffolds login/register/profile in pure Blade + Livewire (no Vue/React involved)
5. `npm install && npm run dev` — installs Tailwind + Alpine (bundled with the Livewire Breeze stack)
6. `composer require livewire/livewire` (already included via Breeze, but confirm version 3.x)
7. Build Phase 1 checklist items first, then move phase by phase — every page/feature stays inside the Laravel app, no separate frontend project, no mail server, no Redis, no cloud storage setup required

---

## 12. Notes

- Treat every checkbox above as a GitHub Issue in your own repo once you start — that's a great way to dogfood the very system you're building.
- Keep the MVP scope tight: Phases 1–3 alone already give you a usable Task/Bug tracker. Sprints, reports, and integrations can come later.
- **Everything in this project is intentionally Laravel-native end to end**: Blade for markup, Livewire for interactivity/state, Alpine for small client-side touches, and MongoDB via `mongodb/laravel-mongodb` for data — no separate Node/React/Vue frontend app, no separate API-only backend to maintain. `php artisan serve` + `npm run dev` (for Tailwind/Alpine assets only) is all you need locally.
- **Kept deliberately simple for an MCA academic project:** no mail sending, no Redis, no AWS/cloud storage, no WebSocket server. Local file storage, in-app-only notifications, and the default database/session drivers are enough to demonstrate the full feature set to an evaluator without extra infrastructure to set up or explain.
