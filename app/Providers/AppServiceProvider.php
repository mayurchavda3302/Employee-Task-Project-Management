<?php

namespace App\Providers;

use Illuminate\Support\ServiceProvider;

class AppServiceProvider extends ServiceProvider
{
    /**
     * Register any application services.
     */
    public function register(): void
    {
        //
    }

    /**
     * Bootstrap any application services.
     */
    public function boot(): void
    {
        try {
            if (config('database.default') === 'mongodb') {
                /** @var \MongoDB\Database $db */
                $db = \Illuminate\Support\Facades\DB::connection('mongodb')->getMongoDB();
                
                // Index frequently queried issue fields
                $db->selectCollection('issues')->createIndex(['project_id' => 1]);
                $db->selectCollection('issues')->createIndex(['assignee_id' => 1]);
                $db->selectCollection('issues')->createIndex(['status' => 1]);
                $db->selectCollection('issues')->createIndex(['sprint_id' => 1]);
                $db->selectCollection('issues')->createIndex(['parent_id' => 1]);
                $db->selectCollection('issues')->createIndex(['issue_key' => 1], ['unique' => true]);

                // Index projects, users, and audit collections
                $db->selectCollection('projects')->createIndex(['key' => 1], ['unique' => true]);
                $db->selectCollection('users')->createIndex(['email' => 1], ['unique' => true]);
                $db->selectCollection('comments')->createIndex(['issue_id' => 1]);
                $db->selectCollection('activity_logs')->createIndex(['issue_id' => 1]);
                $db->selectCollection('notifications')->createIndex(['user_id' => 1, 'read_at' => 1]);
            }
        } catch (\Throwable $e) {
            // Log or ignore if connection is offline during build steps
        }
    }
}
