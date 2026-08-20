<?php

namespace App\Livewire;

use Livewire\Component;
use Illuminate\Support\Facades\Auth;
use Illuminate\Support\Facades\Hash;

class UserProfile extends Component
{
    public $name;
    public $email;
    public $designation;
    public $department;
    public $password;
    public $password_confirmation;

    public function mount()
    {
        $user = Auth::user();
        $this->name = $user->name;
        $this->email = $user->email;
        $this->designation = $user->designation;
        $this->department = $user->department;
    }

    public function updateProfile()
    {
        $this->validate([
            'name' => 'required|string|max:255',
            'email' => 'required|email',
        ]);

        $user = Auth::user();
        $user->update([
            'name' => $this->name,
            'email' => $this->email,
            'designation' => $this->designation,
            'department' => $this->department,
        ]);

        if ($this->password) {
            $this->validate([
                'password' => 'required|min:6|confirmed',
            ]);
            $user->update(['password' => Hash::make($this->password)]);
            $this->password = '';
            $this->password_confirmation = '';
        }

        session()->flash('profile_msg', 'Profile updated successfully!');
    }

    public function render()
    {
        return view('livewire.user-profile')->layout('layouts.app');
    }
}
