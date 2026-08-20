<?php

namespace App\Livewire\Issues;

use Livewire\Component;
use App\Models\Project;
use App\Models\Issue;
use App\Models\User;
use App\Models\ActivityLog;
use App\Models\Notification;
use Illuminate\Support\Facades\Auth;

class IssueCreateModal extends Component
{
    public $show = false;

    public $project_id;
    public $type = 'Task';
    public $title = '';
    public $description = '';
    public $priority = 'Medium';
    public $status = 'To Do';
    public $assignee_id = '';
    public $story_points = 3;
    public $estimated_hours = 8.0;

    protected $listeners = [
        'open-create-issue-modal' => 'openModal',
    ];

    public function openModal()
    {
        $first = Project::first();
        $this->project_id = $first ? $first->id : null;
        $this->show = true;
    }

    public function createIssue()
    {
        $this->validate([
            'project_id' => 'required',
            'title' => 'required|string|max:255',
            'type' => 'required|string',
            'priority' => 'required|string',
        ]);

        $project = Project::find($this->project_id);
        $projectKey = $project ? $project->key : 'TASK';
        $issueCount = Issue::where('project_id', $this->project_id)->count() + 101;
        $issueKey = $projectKey . '-' . $issueCount;

        $issue = Issue::create([
            'project_id' => $this->project_id,
            'issue_key' => $issueKey,
            'type' => $this->type,
            'title' => $this->title,
            'description' => $this->description,
            'priority' => $this->priority,
            'status' => $this->status,
            'assignee_id' => $this->assignee_id ?: Auth::id(),
            'reporter_id' => Auth::id(),
            'story_points' => (int) $this->story_points,
            'estimated_hours' => (float) $this->estimated_hours,
            'due_date' => now()->addDays(7),
        ]);

        ActivityLog::create([
            'issue_id' => $issue->id,
            'project_id' => $issue->project_id,
            'user_id' => Auth::id(),
            'action' => 'Created Issue',
            'field_changed' => 'status',
            'old_value' => null,
            'new_value' => $this->status,
        ]);

        if ($this->assignee_id && $this->assignee_id !== Auth::id()) {
            Notification::create([
                'user_id' => $this->assignee_id,
                'type' => 'assigned',
                'title' => 'New Issue Assigned',
                'message' => Auth::user()->name . ' assigned ' . $issueKey . ' to you.',
                'link' => '/board?projectId=' . $this->project_id,
            ]);
        }

        $this->reset(['title', 'description']);
        $this->show = false;
        $this->dispatch('refreshBoard');
        $this->dispatch('notify', 'Issue ' . $issueKey . ' created!');
    }

    public function render()
    {
        $projects = Project::orderBy('name')->get();
        $users = User::orderBy('name')->get();

        return view('livewire.issues.issue-create-modal', [
            'projects' => $projects,
            'users' => $users,
        ]);
    }
}
