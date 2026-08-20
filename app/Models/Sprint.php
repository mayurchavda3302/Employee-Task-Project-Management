<?php

namespace App\Models;

use MongoDB\Laravel\Eloquent\Model;

class Sprint extends Model
{
    protected $connection = 'mongodb';
    protected $collection = 'sprints';

    protected $fillable = [
        'project_id',
        'name',
        'goal',
        'start_date',
        'end_date',
        'status', // future, active, closed
    ];

    protected $casts = [
        'start_date' => 'date',
        'end_date' => 'date',
    ];

    public function project()
    {
        return $this->belongsTo(Project::class, 'project_id');
    }

    public function issues()
    {
        return $this->hasMany(Issue::class, 'sprint_id');
    }
}
