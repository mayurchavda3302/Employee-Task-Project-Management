<?php

namespace App\Models;

use MongoDB\Laravel\Auth\User as Authenticatable;
use Illuminate\Notifications\Notifiable;

class User extends Authenticatable
{
    use Notifiable;

    protected $connection = 'mongodb';
    protected $collection = 'users';

    protected $fillable = [
        'name',
        'email',
        'password',
        'role',          // Admin, Project Manager, Developer, QA / Reporter
        'designation',
        'department',
        'avatar',
        'bio',
        'is_active',
    ];

    protected $hidden = [
        'password',
        'remember_token',
    ];

    protected $casts = [
        'email_verified_at' => 'datetime',
        'password' => 'hashed',
        'is_active' => 'boolean',
    ];

    public function isAdmin(): bool
    {
        return strtolower($this->role ?? '') === 'admin';
    }

    public function isManager(): bool
    {
        return strtolower($this->role ?? '') === 'project manager' || $this->isAdmin();
    }

    public function isDeveloper(): bool
    {
        return strtolower($this->role ?? '') === 'developer';
    }

    public function isReporter(): bool
    {
        return strtolower($this->role ?? '') === 'qa / reporter';
    }

    public function projects()
    {
        return Project::whereIn('member_ids', [$this->id])->get();
    }

    public function assignedIssues()
    {
        return $this->hasMany(Issue::class, 'assignee_id');
    }

    public function reportedIssues()
    {
        return $this->hasMany(Issue::class, 'reporter_id');
    }
}
