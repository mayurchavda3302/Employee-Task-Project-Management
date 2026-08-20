<?php

namespace App\Livewire\Projects;

use Livewire\Component;
use App\Models\Project;
use App\Models\User;
use Illuminate\Support\Facades\Auth;

class ProjectList extends Component
{
    public $showCreateModal = false;
    public $name = '';
    public $key = '';
    public $type = 'Software';
    public $description = '';
    public $lead_id = '';
    public $status = 'Active';

    public function mount()
    {
        $this->lead_id = Auth::id();
    }

    public function createProject()
    {
        $this->validate([
            'name' => 'required|string|max:255',
            'key' => 'required|string|max:10|alpha_dash',
            'type' => 'required|string',
            'description' => 'nullable|string',
        ]);

        Project::create([
            'name' => $this->name,
            'key' => strtoupper($this->key),
            'type' => $this->type,
            'description' => $this->description,
            'lead_id' => $this->lead_id ?: Auth::id(),
            'member_ids' => [Auth::id()],
            'status' => $this->status,
            'start_date' => now(),
            'due_date' => now()->addDays(30),
        ]);

        $this->reset(['name', 'key', 'description']);
        $this->showCreateModal = false;
        session()->flash('message', 'Project created successfully!');
    }

    public function render()
    {
        $projects = Project::orderBy('created_at', 'desc')->get();
        $users = User::orderBy('name')->get();

        return view('livewire.projects.project-list', [
            'projects' => $projects,
            'users' => $users,
        ])->layout('layouts.app');
    }
}
