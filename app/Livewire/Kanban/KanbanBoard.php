<?php

namespace App\Livewire\Kanban;

use Livewire\Component;
use Livewire\Attributes\On;
use App\Models\Project;
use App\Models\Issue;
use App\Models\User;
use App\Models\ActivityLog;
use Illuminate\Support\Facades\Auth;

class KanbanBoard extends Component
{
    public $projectId;
    public $search = '';
    public $assigneeFilter = '';
    public $priorityFilter = '';
    public $typeFilter = '';

    protected $listeners = [
        'refreshBoard' => '$refresh',
        'updateIssueStatus' => 'updateIssueStatus',
    ];

    #[On('refreshBoard')]
    public function refreshBoard()
    {
        // Triggers full re-render of board
    }

    public function mount($projectId = null)
    {
        if ($projectId) {
            $this->projectId = $projectId;
        } else {
            $firstProject = Project::first();
            $this->projectId = $firstProject ? $firstProject->id : null;
        }
    }

    public function resetFilters()
    {
        $this->search = '';
        $this->assigneeFilter = '';
        $this->priorityFilter = '';
        $this->typeFilter = '';
    }

    #[On('updateIssueStatus')]
    public function updateIssueStatus($issueId, $newStatus)
    {
        $issue = Issue::find($issueId);
        if ($issue && $issue->status !== $newStatus) {
            $oldStatus = $issue->status;
            $issue->update(['status' => $newStatus]);

            ActivityLog::create([
                'issue_id' => $issue->id,
                'project_id' => $issue->project_id,
                'user_id' => Auth::id(),
                'action' => 'Moved Column',
                'field_changed' => 'status',
                'old_value' => $oldStatus,
                'new_value' => $newStatus,
            ]);

            $this->dispatch('notify', 'Card moved to ' . $newStatus);
        }
    }

    public function render()
    {
        $projects = Project::orderBy('name')->get();
        $users = User::orderBy('name')->get();

        $query = Issue::with(['assignee', 'subtasks']);

        if ($this->projectId) {
            $query->where('project_id', $this->projectId);
        }

        if ($this->search) {
            $query->where(function ($q) {
                $q->where('title', 'like', '%' . $this->search . '%')
                  ->orWhere('issue_key', 'like', '%' . $this->search . '%');
            });
        }

        if ($this->assigneeFilter) {
            $query->where('assignee_id', $this->assigneeFilter);
        }

        if ($this->priorityFilter) {
            $query->where('priority', $this->priorityFilter);
        }

        if ($this->typeFilter) {
            $query->where('type', $this->typeFilter);
        }

        $allIssues = $query->get();

        $columns = [
            'To Do' => $allIssues->where('status', 'To Do'),
            'In Progress' => $allIssues->where('status', 'In Progress'),
            'In Review' => $allIssues->where('status', 'In Review'),
            'Testing' => $allIssues->where('status', 'Testing'),
            'Done' => $allIssues->where('status', 'Done'),
        ];

        return view('livewire.kanban.kanban-board', [
            'projects' => $projects,
            'users' => $users,
            'columns' => $columns,
            'totalIssues' => $allIssues->count(),
        ])->layout('layouts.app');
    }
}
