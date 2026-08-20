<?php

namespace Database\Seeders;

use App\Models\User;
use App\Models\Team;
use App\Models\Project;
use App\Models\Sprint;
use App\Models\Issue;
use App\Models\Comment;
use App\Models\ActivityLog;
use App\Models\Worklog;
use App\Models\Notification;
use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\Hash;

class DatabaseSeeder extends Seeder
{
    public function run(): void
    {
        // 1. Clear existing data
        User::truncate();
        Team::truncate();
        Project::truncate();
        Sprint::truncate();
        Issue::truncate();
        Comment::truncate();
        ActivityLog::truncate();
        Worklog::truncate();
        Notification::truncate();

        // 2. Create Users
        $admin = User::create([
            'name' => 'Sarah Admin',
            'email' => 'admin@etpms.com',
            'password' => Hash::make('password'),
            'role' => 'Admin',
            'designation' => 'CTO / System Lead',
            'department' => 'Management',
            'avatar' => 'https://api.dicebear.com/7.x/avataaars/svg?seed=Sarah',
            'bio' => 'System Administrator overseeing company projects and team workflows.',
            'is_active' => true,
        ]);

        $manager = User::create([
            'name' => 'Michael Scott',
            'email' => 'manager@etpms.com',
            'password' => Hash::make('password'),
            'role' => 'Project Manager',
            'designation' => 'Lead Project Manager',
            'department' => 'Product Delivery',
            'avatar' => 'https://api.dicebear.com/7.x/avataaars/svg?seed=Michael',
            'bio' => 'Agile Scrum Master managing sprints and developer roadmaps.',
            'is_active' => true,
        ]);

        $dev = User::create([
            'name' => 'David Miller',
            'email' => 'dev@etpms.com',
            'password' => Hash::make('password'),
            'role' => 'Developer',
            'designation' => 'Senior Full Stack Engineer',
            'department' => 'Backend Engineering',
            'avatar' => 'https://api.dicebear.com/7.x/avataaars/svg?seed=David',
            'bio' => 'Laravel & MongoDB specialist building core API components.',
            'is_active' => true,
        ]);

        $qa = User::create([
            'name' => 'Emily Watson',
            'email' => 'qa@etpms.com',
            'password' => Hash::make('password'),
            'role' => 'QA / Reporter',
            'designation' => 'Lead QA Specialist',
            'department' => 'Quality Assurance',
            'avatar' => 'https://api.dicebear.com/7.x/avataaars/svg?seed=Emily',
            'bio' => 'Testing issues, verifying bug fixes, and reporting edge cases.',
            'is_active' => true,
        ]);

        $alex = User::create([
            'name' => 'Alex Rivera',
            'email' => 'alex@etpms.com',
            'password' => Hash::make('password'),
            'role' => 'Developer',
            'designation' => 'Frontend UI Engineer',
            'department' => 'Frontend Engineering',
            'avatar' => 'https://api.dicebear.com/7.x/avataaars/svg?seed=Alex',
            'bio' => 'Crafting responsive Livewire components and Alpine interfaces.',
            'is_active' => true,
        ]);

        // 3. Create Teams
        $backendTeam = Team::create([
            'name' => 'Backend Engineering',
            'department' => 'Engineering',
            'description' => 'Responsible for core PHP 8.3 services and MongoDB data layer.',
            'member_ids' => [$dev->id, $admin->id],
        ]);

        $frontendTeam = Team::create([
            'name' => 'Frontend & UI Team',
            'department' => 'Design & UI',
            'description' => 'Responsible for Tailwind CSS, Livewire 3 components, and user experience.',
            'member_ids' => [$alex->id, $dev->id],
        ]);

        $qaTeam = Team::create([
            'name' => 'QA & Security Team',
            'department' => 'Quality Assurance',
            'description' => 'Responsible for feature testing, regression suites, and bug validation.',
            'member_ids' => [$qa->id],
        ]);

        // 4. Create Projects
        $project1 = Project::create([
            'name' => 'Employee Platform (ETPMS)',
            'key' => 'EMP',
            'description' => 'Internal enterprise Jira-inspired task & project management suite with MongoDB storage.',
            'type' => 'Software',
            'lead_id' => $manager->id,
            'member_ids' => [$admin->id, $manager->id, $dev->id, $qa->id, $alex->id],
            'status' => 'Active',
            'start_date' => now()->subDays(15),
            'due_date' => now()->addDays(45),
        ]);

        $project2 = Project::create([
            'name' => 'Customer Portal Redesign',
            'key' => 'CPR',
            'description' => 'Revamping client onboarding dashboard and ticket management UI.',
            'type' => 'Business',
            'lead_id' => $manager->id,
            'member_ids' => [$manager->id, $alex->id, $qa->id],
            'status' => 'Active',
            'start_date' => now()->subDays(5),
            'due_date' => now()->addDays(30),
        ]);

        // 5. Create Sprints
        $sprint1 = Sprint::create([
            'project_id' => $project1->id,
            'name' => 'Sprint 1 - Core MVP Launch',
            'goal' => 'Complete Kanban board, Issue CRUD, and User Worklog tracking.',
            'start_date' => now()->subDays(5),
            'end_date' => now()->addDays(9),
            'status' => 'active',
        ]);

        $sprint2 = Sprint::create([
            'project_id' => $project1->id,
            'name' => 'Sprint 2 - Advanced Analytics',
            'goal' => 'Burndown charts, exportable timesheets, and saved search filters.',
            'start_date' => now()->addDays(10),
            'end_date' => now()->addDays(24),
            'status' => 'future',
        ]);

        // 6. Create Epics
        $epic1 = Issue::create([
            'project_id' => $project1->id,
            'issue_key' => 'EMP-1',
            'type' => 'Epic',
            'title' => 'Core Issue Tracking & Kanban Architecture',
            'description' => 'Main epic covering the foundational issue models, Livewire Kanban drag-and-drop, and MongoDB collections.',
            'status' => 'In Progress',
            'priority' => 'Critical',
            'assignee_id' => $dev->id,
            'reporter_id' => $manager->id,
            'labels' => ['architecture', 'core-v1'],
            'story_points' => 13,
            'due_date' => now()->addDays(20),
            'estimated_hours' => 40.0,
            'logged_hours' => 18.5,
        ]);

        // 7. Create Sprint Issues
        $issue1 = Issue::create([
            'project_id' => $project1->id,
            'issue_key' => 'EMP-101',
            'type' => 'Task',
            'title' => 'Configure MongoDB Connection & Eloquent Models',
            'description' => 'Set up `mongodb/laravel-mongodb` package, configure `.env` and `config/database.php` for local port 27017.',
            'status' => 'Done',
            'priority' => 'High',
            'assignee_id' => $dev->id,
            'reporter_id' => $admin->id,
            'labels' => ['backend', 'mongodb'],
            'story_points' => 5,
            'due_date' => now()->subDays(1),
            'epic_id' => $epic1->id,
            'sprint_id' => $sprint1->id,
            'estimated_hours' => 10.0,
            'logged_hours' => 8.0,
            'watchers' => [$admin->id, $manager->id],
        ]);

        $issue2 = Issue::create([
            'project_id' => $project1->id,
            'issue_key' => 'EMP-102',
            'type' => 'Story',
            'title' => 'Interactive Kanban Board with Drag & Drop',
            'description' => 'Build a responsive Livewire component displaying columns for To Do, In Progress, In Review, Testing, and Done.',
            'status' => 'In Progress',
            'priority' => 'Critical',
            'assignee_id' => $alex->id,
            'reporter_id' => $manager->id,
            'labels' => ['livewire', 'frontend', 'kanban'],
            'story_points' => 8,
            'due_date' => now()->addDays(3),
            'epic_id' => $epic1->id,
            'sprint_id' => $sprint1->id,
            'estimated_hours' => 16.0,
            'logged_hours' => 10.0,
            'watchers' => [$dev->id, $qa->id],
        ]);

        $issue3 = Issue::create([
            'project_id' => $project1->id,
            'issue_key' => 'EMP-103',
            'type' => 'Bug',
            'title' => 'Fix avatar overflow in issue detail modal',
            'description' => 'User avatars wrap incorrectly when more than 4 watchers are added to an issue on tablet viewports.',
            'status' => 'To Do',
            'priority' => 'High',
            'assignee_id' => $alex->id,
            'reporter_id' => $qa->id,
            'labels' => ['bug', 'css', 'modal'],
            'story_points' => 2,
            'due_date' => now()->addDays(1),
            'sprint_id' => $sprint1->id,
            'severity' => 'High',
            'steps_to_reproduce' => "1. Open issue modal\n2. Add 5 watchers\n3. Resize browser to 768px width",
            'environment' => 'Chrome 122 / Windows 11',
            'estimated_hours' => 4.0,
            'logged_hours' => 0.0,
        ]);

        $issue4 = Issue::create([
            'project_id' => $project1->id,
            'issue_key' => 'EMP-104',
            'type' => 'Task',
            'title' => 'Implement Employee Worklog & Time Tracker',
            'description' => 'Allow developers to log spent minutes with description and generate timesheet summaries.',
            'status' => 'In Review',
            'priority' => 'Medium',
            'assignee_id' => $dev->id,
            'reporter_id' => $manager->id,
            'labels' => ['worklog', 'backend'],
            'story_points' => 5,
            'due_date' => now()->addDays(2),
            'sprint_id' => $sprint1->id,
            'estimated_hours' => 8.0,
            'logged_hours' => 6.5,
        ]);

        $issue5 = Issue::create([
            'project_id' => $project1->id,
            'issue_key' => 'EMP-105',
            'type' => 'Story',
            'title' => 'Sprint Backlog Management & Planning Screen',
            'description' => 'Interface to drag issues into active or future sprints, start sprint, and track velocity.',
            'status' => 'Testing',
            'priority' => 'High',
            'assignee_id' => $dev->id,
            'reporter_id' => $manager->id,
            'labels' => ['sprints', 'agile'],
            'story_points' => 5,
            'due_date' => now()->addDays(4),
            'sprint_id' => $sprint1->id,
            'estimated_hours' => 12.0,
            'logged_hours' => 11.0,
        ]);

        // 8. Create Comments & Activity Logs
        Comment::create([
            'issue_id' => $issue2->id,
            'user_id' => $dev->id,
            'body' => 'SortableJS integration is complete! Tested dragging cards across columns with instant Livewire update.',
            'mentions' => [$manager->name],
        ]);

        Comment::create([
            'issue_id' => $issue2->id,
            'user_id' => $manager->id,
            'body' => 'Great work David! Please verify status persistence in MongoDB collection `issues`.',
            'mentions' => [$dev->name],
        ]);

        ActivityLog::create([
            'issue_id' => $issue2->id,
            'project_id' => $project1->id,
            'user_id' => $alex->id,
            'action' => 'Status Changed',
            'field_changed' => 'status',
            'old_value' => 'To Do',
            'new_value' => 'In Progress',
        ]);

        Worklog::create([
            'issue_id' => $issue2->id,
            'user_id' => $alex->id,
            'time_spent_minutes' => 240,
            'description' => 'Built Blade x-issue-card component and wired Alpine sortable hooks.',
            'logged_at' => now()->subHours(5),
        ]);

        Worklog::create([
            'issue_id' => $issue4->id,
            'user_id' => $dev->id,
            'time_spent_minutes' => 390,
            'description' => 'Created Worklog model, validation form request, and timesheet widget.',
            'logged_at' => now()->subHours(2),
        ]);

        // 9. Create Notifications
        Notification::create([
            'user_id' => $dev->id,
            'type' => 'assigned',
            'title' => 'Issue Assigned',
            'message' => 'You were assigned to EMP-104: Implement Employee Worklog & Time Tracker.',
            'link' => '/issues/EMP-104',
            'read_at' => null,
        ]);

        Notification::create([
            'user_id' => $dev->id,
            'type' => 'mentioned',
            'title' => 'Mentioned in Comment',
            'message' => 'Michael Scott mentioned you in issue EMP-102.',
            'link' => '/issues/EMP-102',
            'read_at' => null,
        ]);
    }
}
