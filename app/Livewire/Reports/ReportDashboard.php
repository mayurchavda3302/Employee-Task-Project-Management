<?php

namespace App\Livewire\Reports;

use Livewire\Component;
use App\Models\Project;
use App\Models\Issue;
use App\Models\User;
use App\Models\Worklog;

class ReportDashboard extends Component
{
    public $projectId;

    public function mount($projectId = null)
    {
        $first = Project::first();
        $this->projectId = $projectId ?: ($first ? $first->id : null);
    }

    public function render()
    {
        $projects = Project::orderBy('name')->get();

        $query = Issue::with(['assignee']);
        if ($this->projectId) {
            $query->where('project_id', $this->projectId);
        }

        $allIssues = $query->get();

        $byStatus = [
            'To Do' => $allIssues->where('status', 'To Do')->count(),
            'In Progress' => $allIssues->where('status', 'In Progress')->count(),
            'In Review' => $allIssues->where('status', 'In Review')->count(),
            'Testing' => $allIssues->where('status', 'Testing')->count(),
            'Done' => $allIssues->where('status', 'Done')->count(),
        ];

        $byPriority = [
            'Critical' => $allIssues->where('priority', 'Critical')->count(),
            'High' => $allIssues->where('priority', 'High')->count(),
            'Medium' => $allIssues->where('priority', 'Medium')->count(),
            'Low' => $allIssues->where('priority', 'Low')->count(),
        ];

        $users = User::all();
        $memberWorkload = [];
        foreach ($users as $u) {
            $userIssues = $allIssues->where('assignee_id', $u->id);
            if ($userIssues->count() > 0) {
                $memberWorkload[] = [
                    'user' => $u,
                    'count' => $userIssues->count(),
                    'done' => $userIssues->where('status', 'Done')->count(),
                    'hours' => Worklog::where('user_id', $u->id)->sum('time_spent_minutes') / 60,
                ];
            }
        }

        return view('livewire.reports.report-dashboard', [
            'projects' => $projects,
            'byStatus' => $byStatus,
            'byPriority' => $byPriority,
            'memberWorkload' => $memberWorkload,
            'totalCount' => $allIssues->count(),
        ])->layout('layouts.app');
    }
}
