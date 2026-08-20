<?php

namespace App\Models;

use MongoDB\Laravel\Eloquent\Model;

class Project extends Model
{
    protected $connection = 'mongodb';
    protected $collection = 'projects';

    protected $fillable = [
        'name',
        'key',
        'description',
        'type',
        'lead_id',
        'member_ids',
        'status',
        'start_date',
        'due_date',
    ];

    protected $casts = [
        'member_ids' => 'array',
        'start_date' => 'date',
        'due_date' => 'date',
    ];

    public function lead()
    {
        return $this->belongsTo(User::class, 'lead_id');
    }

    public function members()
    {
        return User::whereIn('_id', $this->member_ids ?? [])->get();
    }

    public function issues()
    {
        return $this->hasMany(Issue::class, 'project_id');
    }

    public function sprints()
    {
        return $this->hasMany(Sprint::class, 'project_id');
    }
}
