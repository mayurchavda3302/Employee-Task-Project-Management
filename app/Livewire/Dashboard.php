<?php

namespace App\Livewire;

use Livewire\Component;
use App\Models\Issue;
use App\Models\Project;
use App\Models\ActivityLog;
use Illuminate\Support\Facades\Auth;

class Dashboard extends Component
{
    public function updateStatus($issueId, $newStatus)
    {
        $issue = Issue::find($issueId);
        if ($issue) {
            $oldStatus = $issue->status;
            $issue->update(['status' => $newStatus]);

            ActivityLog::create([
                'issue_id' => $issue->id,
                'project_id' => $issue->project_id,
                'user_id' => Auth::id(),
                'action' => 'Status Updated',
                'field_changed' => 'status',
                'old_value' => $oldStatus,
                'new_value' => $newStatus,
            ]);
        }
    }

    public function render()
    {
        $userId = Auth::id();

        $myIssues = Issue::where('assignee_id', $userId)
            ->with(['assignee', 'subtasks'])
            ->orderBy('updated_at', 'desc')
            ->take(10)
            ->get();

        $assignedCount = Issue::where('assignee_id', $userId)->count();
        $inProgressCount = Issue::where('assignee_id', $userId)->where('status', 'In Progress')->count();
        $doneCount = Issue::where('assignee_id', $userId)->where('status', 'Done')->count();
        
        $overdueCount = Issue::where('assignee_id', $userId)
            ->where('status', '!=', 'Done')
            ->where('due_date', '<', now())
            ->count();

        $projects = Project::orderBy('created_at', 'desc')->take(4)->get();
        $recentActivity = ActivityLog::orderBy('created_at', 'desc')->take(8)->get();

        return view('livewire.dashboard', [
            'myIssues' => $myIssues,
            'assignedCount' => $assignedCount,
            'inProgressCount' => $inProgressCount,
            'doneCount' => $doneCount,
            'overdueCount' => $overdueCount,
            'projects' => $projects,
            'recentActivity' => $recentActivity,
        ])->layout('layouts.app');
    }
}
