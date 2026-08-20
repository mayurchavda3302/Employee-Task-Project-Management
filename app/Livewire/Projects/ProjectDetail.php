<?php

namespace App\Livewire\Projects;

use Livewire\Component;
use App\Models\Project;
use App\Models\User;

class ProjectDetail extends Component
{
    public $projectId;
    public $activeTab = 'overview';
    public $selectedMemberId = '';

    public function mount($id)
    {
        $this->projectId = $id;
    }

    public function addMember()
    {
        if (!$this->selectedMemberId) return;

        $project = Project::findOrFail($this->projectId);
        $members = $project->member_ids ?? [];
        if (!in_array($this->selectedMemberId, $members)) {
            $members[] = $this->selectedMemberId;
            $project->update(['member_ids' => $members]);
        }

        $this->selectedMemberId = '';
        session()->flash('member_message', 'Team member added to project successfully!');
    }

    public function removeMember($userId)
    {
        $project = Project::findOrFail($this->projectId);
        $members = array_values(array_filter($project->member_ids ?? [], fn($id) => $id !== $userId));
        $project->update(['member_ids' => $members]);

        session()->flash('member_message', 'Member removed from project.');
    }

    public function render()
    {
        $project = Project::findOrFail($this->projectId);
        $allUsers = User::orderBy('name')->get();

        $projectMembers = User::whereIn('_id', $project->member_ids ?? [])->get();
        $nonMembers = User::whereNotIn('_id', $project->member_ids ?? [])->get();

        return view('livewire.projects.project-detail', [
            'project' => $project,
            'projectMembers' => $projectMembers,
            'nonMembers' => $nonMembers,
        ])->layout('layouts.app');
    }
}
