<?php

namespace App\Models;

use MongoDB\Laravel\Eloquent\Model;

class Worklog extends Model
{
    protected $connection = 'mongodb';
    protected $collection = 'worklogs';

    protected $fillable = [
        'issue_id',
        'user_id',
        'time_spent_minutes',
        'description',
        'logged_at',
    ];

    protected $casts = [
        'time_spent_minutes' => 'integer',
        'logged_at' => 'datetime',
    ];

    public function issue()
    {
        return $this->belongsTo(Issue::class, 'issue_id');
    }

    public function user()
    {
        return $this->belongsTo(User::class, 'user_id');
    }
}
