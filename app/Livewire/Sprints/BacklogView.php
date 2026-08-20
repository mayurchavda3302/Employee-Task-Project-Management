<?php

namespace App\Livewire\Sprints;

use Livewire\Component;
use App\Models\Project;
use App\Models\Sprint;
use App\Models\Issue;
use Illuminate\Support\Facades\Auth;

class BacklogView extends Component
{
    public $projectId;
    public $newSprintName = '';
    public $newSprintGoal = '';

    public function mount($projectId = null)
    {
        if ($projectId) {
            $this->projectId = $projectId;
        } else {
            $first = Project::first();
            $this->projectId = $first ? $first->id : null;
        }
    }

    public function createSprint()
    {
        $this->validate([
            'newSprintName' => 'required|string|max:255',
        ]);

        if (!$this->projectId) return;

        Sprint::create([
            'project_id' => $this->projectId,
            'name' => $this->newSprintName,
            'goal' => $this->newSprintGoal,
            'start_date' => now(),
            'end_date' => now()->addDays(14),
            'status' => 'future',
        ]);

        $this->reset(['newSprintName', 'newSprintGoal']);
        session()->flash('sprint_msg', 'New sprint created successfully!');
    }

    public function startSprint($sprintId)
    {
        $sprint = Sprint::find($sprintId);
        if ($sprint) {
            // Close other active sprints in project
            Sprint::where('project_id', $sprint->project_id)->where('status', 'active')->update(['status' => 'closed']);
            $sprint->update(['status' => 'active', 'start_date' => now()]);
            session()->flash('sprint_msg', 'Sprint started!');
        }
    }

    public function completeSprint($sprintId)
    {
        $sprint = Sprint::find($sprintId);
        if ($sprint) {
            $sprint->update(['status' => 'closed']);
            session()->flash('sprint_msg', 'Sprint completed and closed!');
        }
    }

    public function moveIssueToSprint($issueId, $sprintId = null)
    {
        $issue = Issue::find($issueId);
        if ($issue) {
            $issue->update(['sprint_id' => $sprintId ?: null]);
        }
    }

    public function render()
    {
        $projects = Project::orderBy('name')->get();

        $activeSprint = null;
        $futureSprints = collect();
        $backlogIssues = collect();

        if ($this->projectId) {
            $activeSprint = Sprint::where('project_id', $this->projectId)->where('status', 'active')->first();
            $futureSprints = Sprint::where('project_id', $this->projectId)->where('status', 'future')->get();
            $backlogIssues = Issue::where('project_id', $this->projectId)->with(['assignee', 'subtasks'])->whereNull('sprint_id')->get();
        }

        return view('livewire.sprints.backlog-view', [
            'projects' => $projects,
            'activeSprint' => $activeSprint,
            'futureSprints' => $futureSprints,
            'backlogIssues' => $backlogIssues,
        ])->layout('layouts.app');
    }
}
