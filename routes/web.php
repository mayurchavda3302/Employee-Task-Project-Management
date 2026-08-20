<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\AuthController;
use App\Livewire\Dashboard;
use App\Livewire\Projects\ProjectList;
use App\Livewire\Projects\ProjectDetail;
use App\Livewire\Kanban\KanbanBoard;
use App\Livewire\Sprints\BacklogView;
use App\Livewire\Reports\ReportDashboard;
use App\Livewire\Admin\UserManagement;
use App\Livewire\UserProfile;

// Guest Routes
Route::middleware('guest')->group(function () {
    Route::get('/login', [AuthController::class, 'showLogin'])->name('login');
    Route::post('/login', [AuthController::class, 'login']);
    Route::get('/register', [AuthController::class, 'showRegister'])->name('register');
    Route::post('/register', [AuthController::class, 'register']);
});

// Authenticated Routes
Route::middleware('auth')->group(function () {
    Route::post('/logout', [AuthController::class, 'logout'])->name('logout');

    Route::get('/', Dashboard::class)->name('dashboard');
    Route::get('/projects', ProjectList::class)->name('projects.index');
    Route::get('/projects/{id}', ProjectDetail::class)->name('projects.show');
    Route::get('/board/{projectId?}', KanbanBoard::class)->name('board');
    Route::get('/backlog/{projectId?}', BacklogView::class)->name('backlog');
    Route::get('/reports', ReportDashboard::class)->name('reports');
    Route::get('/admin/users', UserManagement::class)->name('admin.users');
    Route::get('/profile', UserProfile::class)->name('profile');
});
