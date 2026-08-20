<?php

namespace App\Models;

use MongoDB\Laravel\Eloquent\Model;

class Attachment extends Model
{
    protected $connection = 'mongodb';
    protected $collection = 'attachments';

    protected $fillable = [
        'issue_id',
        'uploaded_by',
        'file_name',
        'file_path',
        'file_type',
        'file_size',
    ];

    public function issue()
    {
        return $this->belongsTo(Issue::class, 'issue_id');
    }

    public function uploader()
    {
        return $this->belongsTo(User::class, 'uploaded_by');
    }
}
