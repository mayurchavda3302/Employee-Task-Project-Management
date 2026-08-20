<?php

namespace App\Livewire\Admin;

use Livewire\Component;
use App\Models\User;
use Illuminate\Support\Facades\Hash;
use Illuminate\Support\Facades\Auth;

class UserManagement extends Component
{
    public $showCreateModal = false;

    public $name = '';
    public $email = '';
    public $password = 'password';
    public $role = 'Developer';
    public $designation = '';
    public $department = '';

    public function createUser()
    {
        // Admin authorization check
        if (!Auth::user()->isAdmin()) {
            return;
        }

        $this->validate([
            'name' => 'required|string|max:255',
            'email' => 'required|email|unique:users',
            'role' => 'required|string',
        ]);

        User::create([
            'name' => $this->name,
            'email' => $this->email,
            'password' => Hash::make($this->password),
            'role' => $this->role,
            'designation' => $this->designation,
            'department' => $this->department,
            'avatar' => 'https://api.dicebear.com/7.x/avataaars/svg?seed=' . urlencode($this->name),
            'is_active' => true,
        ]);

        $this->reset(['name', 'email', 'designation', 'department']);
        $this->showCreateModal = false;
        session()->flash('user_msg', 'New employee user account created successfully!');
    }

    public function toggleUserStatus($userId)
    {
        if (!Auth::user()->isAdmin()) return;

        $u = User::find($userId);
        if ($u && $u->id !== Auth::id()) {
            $u->update(['is_active' => !$u->is_active]);
        }
    }

    public function render()
    {
        $users = User::orderBy('created_at', 'desc')->get();

        return view('livewire.admin.user-management', [
            'users' => $users,
        ])->layout('layouts.app');
    }
}
