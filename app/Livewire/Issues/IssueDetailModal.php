<?php

namespace App\Livewire\Issues;

use Livewire\Component;
use Livewire\WithFileUploads;
use App\Models\Issue;
use App\Models\User;
use App\Models\Comment;
use App\Models\Attachment;
use App\Models\ActivityLog;
use App\Models\Worklog;
use Illuminate\Support\Facades\Auth;
use Illuminate\Support\Facades\Storage;

class IssueDetailModal extends Component
{
    use WithFileUploads;

    public $show = false;
    public $issueId = null;
    public $issue = null;

    // Editable fields
    public $title;
    public $description;
    public $status;
    public $priority;
    public $assignee_id;
    public $story_points;
    public $estimated_hours;

    // Subtask input
    public $newSubtaskTitle = '';

    // Worklog input
    public $worklogMinutes = 60;
    public $worklogDesc = '';

    // Comment input
    public $newComment = '';

    // Attachment input
    public $newFile;

    protected $listeners = [
        'open-issue-modal' => 'loadIssue',
    ];

    public function loadIssue($issueId)
    {
        $this->issueId = $issueId;
        $this->issue = Issue::find($issueId);

        if ($this->issue) {
            $this->title = $this->issue->title;
            $this->description = $this->issue->description;
            $this->status = $this->issue->status;
            $this->priority = $this->issue->priority;
            $this->assignee_id = $this->issue->assignee_id;
            $this->story_points = $this->issue->story_points;
            $this->estimated_hours = $this->issue->estimated_hours;
            $this->show = true;
        }
    }

    public function saveIssue()
    {
        if (!$this->issue) return;

        $oldStatus = $this->issue->status;
        $oldPriority = $this->issue->priority;

        $this->issue->update([
            'title' => $this->title,
            'description' => $this->description,
            'status' => $this->status,
            'priority' => $this->priority,
            'assignee_id' => $this->assignee_id,
            'story_points' => $this->story_points,
            'estimated_hours' => $this->estimated_hours,
        ]);

        if ($oldStatus !== $this->status) {
            ActivityLog::create([
                'issue_id' => $this->issue->id,
                'project_id' => $this->issue->project_id,
                'user_id' => Auth::id(),
                'action' => 'Updated Status',
                'field_changed' => 'status',
                'old_value' => $oldStatus,
                'new_value' => $this->status,
            ]);
        }

        $this->dispatch('refreshBoard');
        $this->dispatch('notify', 'Issue saved successfully!');
    }

    public function addSubtask()
    {
        if (!$this->newSubtaskTitle || !$this->issue) return;

        Issue::create([
            'project_id' => $this->issue->project_id,
            'issue_key' => $this->issue->issue_key . '-SUB',
            'type' => 'Subtask',
            'title' => $this->newSubtaskTitle,
            'status' => 'To Do',
            'priority' => 'Medium',
            'parent_id' => $this->issue->id,
            'assignee_id' => $this->issue->assignee_id,
            'reporter_id' => Auth::id(),
        ]);

        $this->newSubtaskTitle = '';
        $this->loadIssue($this->issueId);
    }

    public function toggleSubtask($subtaskId)
    {
        $sub = Issue::find($subtaskId);
        if ($sub) {
            $newSt = $sub->status === 'Done' ? 'To Do' : 'Done';
            $sub->update(['status' => $newSt]);
            $this->loadIssue($this->issueId);
        }
    }

    public function addWorklog()
    {
        if (!$this->issue || !$this->worklogMinutes) return;

        Worklog::create([
            'issue_id' => $this->issue->id,
            'user_id' => Auth::id(),
            'time_spent_minutes' => (int) $this->worklogMinutes,
            'description' => $this->worklogDesc ?: 'Worked on task',
            'logged_at' => now(),
        ]);

        $totalLoggedHours = Worklog::where('issue_id', $this->issue->id)->sum('time_spent_minutes') / 60;
        $this->issue->update(['logged_hours' => round($totalLoggedHours, 1)]);

        $this->reset(['worklogMinutes', 'worklogDesc']);
        $this->loadIssue($this->issueId);
    }

    public function addComment()
    {
        if (!$this->newComment || !$this->issue) return;

        Comment::create([
            'issue_id' => $this->issue->id,
            'user_id' => Auth::id(),
            'body' => $this->newComment,
        ]);

        $this->newComment = '';
        $this->loadIssue($this->issueId);
    }

    public function uploadAttachment()
    {
        $this->validate([
            'newFile' => 'required|file|max:10240', // 10MB
        ]);

        if (!$this->issue) return;

        $path = $this->newFile->store('attachments', 'public');

        Attachment::create([
            'issue_id' => $this->issue->id,
            'uploaded_by' => Auth::id(),
            'file_name' => $this->newFile->getClientOriginalName(),
            'file_path' => '/storage/' . $path,
            'file_type' => $this->newFile->getClientOriginalExtension(),
            'file_size' => $this->newFile->getSize(),
        ]);

        $this->newFile = null;
        $this->loadIssue($this->issueId);
    }

    public function render()
    {
        $users = User::orderBy('name')->get();

        return view('livewire.issues.issue-detail-modal', [
            'users' => $users,
        ]);
    }
}
