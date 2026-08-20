<?php

namespace App\Models;

use MongoDB\Laravel\Eloquent\Model;

class Issue extends Model
{
    protected $connection = 'mongodb';
    protected $collection = 'issues';

    protected $fillable = [
        'project_id',
        'issue_key',
        'type',             // Task, Bug, Story, Epic, Subtask
        'title',
        'description',
        'status',           // To Do, In Progress, In Review, Testing, Done
        'priority',         // Low, Medium, High, Critical
        'assignee_id',
        'reporter_id',
        'labels',
        'story_points',
        'due_date',
        'epic_id',
        'parent_id',
        'sprint_id',
        'linked_issues',
        'watchers',
        'severity',
        'steps_to_reproduce',
        'environment',
        'logged_hours',
        'estimated_hours',
    ];

    protected $casts = [
        'labels' => 'array',
        'linked_issues' => 'array',
        'watchers' => 'array',
        'story_points' => 'integer',
        'logged_hours' => 'float',
        'estimated_hours' => 'float',
        'due_date' => 'date',
    ];

    public function project()
    {
        return $this->belongsTo(Project::class, 'project_id');
    }

    public function assignee()
    {
        return $this->belongsTo(User::class, 'assignee_id');
    }

    public function reporter()
    {
        return $this->belongsTo(User::class, 'reporter_id');
    }

    public function sprint()
    {
        return $this->belongsTo(Sprint::class, 'sprint_id');
    }

    public function epic()
    {
        return $this->belongsTo(Issue::class, 'epic_id');
    }

    public function parent()
    {
        return $this->belongsTo(Issue::class, 'parent_id');
    }

    public function subtasks()
    {
        return $this->hasMany(Issue::class, 'parent_id');
    }

    public function comments()
    {
        return $this->hasMany(Comment::class, 'issue_id');
    }

    public function attachments()
    {
        return $this->hasMany(Attachment::class, 'issue_id');
    }

    public function activityLogs()
    {
        return $this->hasMany(ActivityLog::class, 'issue_id');
    }

    public function worklogs()
    {
        return $this->hasMany(Worklog::class, 'issue_id');
    }
}
