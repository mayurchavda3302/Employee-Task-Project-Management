<?php

namespace App\Models;

use MongoDB\Laravel\Eloquent\Model;

class Team extends Model
{
    protected $connection = 'mongodb';
    protected $collection = 'teams';

    protected $fillable = [
        'name',
        'department',
        'description',
        'member_ids',
    ];

    protected $casts = [
        'member_ids' => 'array',
    ];

    public function members()
    {
        return User::whereIn('_id', $this->member_ids ?? [])->get();
    }
}
