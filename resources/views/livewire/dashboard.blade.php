<div class="space-y-6">
    <!-- Welcome Header -->
    <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 bg-gradient-to-r from-indigo-900 via-slate-900 to-purple-950 p-6 sm:p-8 rounded-3xl text-white shadow-xl relative overflow-hidden">
        <div class="z-10">
            <span class="px-3 py-1 bg-white/10 backdrop-blur-md rounded-full text-xs font-semibold text-indigo-300 border border-white/10 uppercase tracking-widest">Workspace Dashboard</span>
            <h1 class="text-2xl sm:text-3xl font-extrabold tracking-tight mt-2">Welcome back, {{ Auth::user()->name }} 👋</h1>
            <p class="text-sm text-slate-300 mt-1 max-w-xl">Track your assigned tasks, active sprint goals, and team activity in real time.</p>
        </div>

        <div class="z-10 flex items-center gap-3">
            <a href="{{ route('board') }}" class="px-5 py-2.5 bg-white text-indigo-950 hover:bg-slate-100 font-bold text-sm rounded-xl shadow-md transition-transform hover:scale-105">
                Go to Kanban Board →
            </a>
        </div>

        <!-- Background glow effect -->
        <div class="absolute -right-10 -bottom-10 w-64 h-64 bg-indigo-500/20 rounded-full blur-3xl"></div>
    </div>

    <!-- Metrics Grid -->
    <div class="grid grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6">
        <!-- Assigned Tasks -->
        <div class="bg-white dark:bg-slate-900 p-5 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-xs flex items-center justify-between">
            <div>
                <p class="text-xs font-bold uppercase tracking-wider text-slate-400">Assigned To Me</p>
                <h3 class="text-2xl font-black text-slate-900 dark:text-white mt-1">{{ $assignedCount }}</h3>
            </div>
            <div class="w-12 h-12 rounded-2xl bg-indigo-50 dark:bg-indigo-950/60 text-indigo-600 dark:text-indigo-400 flex items-center justify-center font-bold">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/></svg>
            </div>
        </div>

        <!-- In Progress -->
        <div class="bg-white dark:bg-slate-900 p-5 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-xs flex items-center justify-between">
            <div>
                <p class="text-xs font-bold uppercase tracking-wider text-slate-400">In Progress</p>
                <h3 class="text-2xl font-black text-blue-600 dark:text-blue-400 mt-1">{{ $inProgressCount }}</h3>
            </div>
            <div class="w-12 h-12 rounded-2xl bg-blue-50 dark:bg-blue-950/60 text-blue-600 dark:text-blue-400 flex items-center justify-center font-bold">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
            </div>
        </div>

        <!-- Completed Tasks -->
        <div class="bg-white dark:bg-slate-900 p-5 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-xs flex items-center justify-between">
            <div>
                <p class="text-xs font-bold uppercase tracking-wider text-slate-400">Completed Tasks</p>
                <h3 class="text-2xl font-black text-emerald-600 dark:text-emerald-400 mt-1">{{ $doneCount }}</h3>
            </div>
            <div class="w-12 h-12 rounded-2xl bg-emerald-50 dark:bg-emerald-950/60 text-emerald-600 dark:text-emerald-400 flex items-center justify-center font-bold">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            </div>
        </div>

        <!-- Overdue Tasks -->
        <div class="bg-white dark:bg-slate-900 p-5 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-xs flex items-center justify-between">
            <div>
                <p class="text-xs font-bold uppercase tracking-wider text-slate-400">Overdue Warning</p>
                <h3 class="text-2xl font-black text-red-600 dark:text-red-400 mt-1">{{ $overdueCount }}</h3>
            </div>
            <div class="w-12 h-12 rounded-2xl bg-red-50 dark:bg-red-950/60 text-red-600 dark:text-red-400 flex items-center justify-center font-bold">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            </div>
        </div>
    </div>

    <!-- Content Split: Assigned Issues & Recent Activity -->
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- My Assigned Tasks List (2 Cols) -->
        <div class="lg:col-span-2 bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-xs space-y-4">
            <div class="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-4">
                <div>
                    <h3 class="text-base font-extrabold text-slate-900 dark:text-white">My Open Tasks</h3>
                    <p class="text-xs text-slate-500">Quickly update status or click to view details.</p>
                </div>
                <span class="px-2.5 py-1 bg-indigo-50 text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300 text-xs font-bold rounded-lg">
                    {{ $myIssues->count() }} Issues
                </span>
            </div>

            <div class="divide-y divide-slate-100 dark:divide-slate-800">
                @forelse($myIssues as $issue)
                    <div class="py-3.5 flex items-center justify-between gap-4 group hover:bg-slate-50/80 dark:hover:bg-slate-800/40 px-2 rounded-xl transition-colors">
                        <div class="flex items-center gap-3 min-w-0">
                            <x-type-badge :type="$issue->type" />
                            <div class="min-w-0">
                                <a 
                                    href="javascript:void(0)"
                                    @click="$dispatch('open-issue-modal', { issueId: '{{ $issue->id }}' })"
                                    class="text-sm font-bold text-slate-900 dark:text-slate-100 hover:text-indigo-600 dark:hover:text-indigo-400 truncate block"
                                >
                                    <span class="font-mono text-xs text-slate-400 mr-1.5">{{ $issue->issue_key }}</span>
                                    {{ $issue->title }}
                                </a>
                                <div class="flex items-center gap-2 mt-1">
                                    <x-priority-badge :priority="$issue->priority" />
                                    @if($issue->due_date)
                                        <span class="text-[11px] text-slate-400 font-medium">Due: {{ \Carbon\Carbon::parse($issue->due_date)->format('M d') }}</span>
                                    @endif
                                </div>
                            </div>
                        </div>

                        <!-- Status Quick Switcher -->
                        <div class="flex items-center gap-2 flex-shrink-0">
                            <select 
                                wire:change="updateStatus('{{ $issue->id }}', $event.target.value)"
                                class="text-xs font-semibold px-2.5 py-1 rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-200 outline-none"
                            >
                                @foreach(['To Do', 'In Progress', 'In Review', 'Testing', 'Done'] as $st)
                                    <option value="{{ $st }}" {{ $issue->status === $st ? 'selected' : '' }}>{{ $st }}</option>
                                @endforeach
                            </select>
                        </div>
                    </div>
                @empty
                    <div class="py-12 text-center text-slate-400 text-sm">
                        🎉 No open tasks assigned to you right now!
                    </div>
                @endforelse
            </div>
        </div>

        <!-- Sidebar: Active Projects & Activity Feed (1 Col) -->
        <div class="space-y-6">
            <!-- Active Projects Widget -->
            <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-xs space-y-4">
                <div class="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-3">
                    <h3 class="text-sm font-bold text-slate-900 dark:text-white uppercase tracking-wider">Active Projects</h3>
                    <a href="{{ route('projects.index') }}" class="text-xs font-bold text-indigo-600 dark:text-indigo-400 hover:underline">View All</a>
                </div>

                <div class="space-y-3">
                    @foreach($projects as $p)
                        <a href="{{ route('board', ['projectId' => $p->id]) }}" class="block p-3 rounded-xl border border-slate-100 dark:border-slate-800 hover:border-indigo-300 dark:hover:border-indigo-600 hover:bg-slate-50 dark:hover:bg-slate-800/60 transition-all">
                            <div class="flex items-center justify-between">
                                <span class="px-2 py-0.5 bg-indigo-100 text-indigo-800 dark:bg-indigo-950 dark:text-indigo-300 text-[10px] font-mono font-bold rounded">
                                    {{ $p->key }}
                                </span>
                                <span class="text-[11px] font-medium text-slate-400">{{ $p->type }}</span>
                            </div>
                            <h4 class="text-sm font-bold text-slate-900 dark:text-slate-100 mt-1 truncate">{{ $p->name }}</h4>
                        </a>
                    @endforeach
                </div>
            </div>

            <!-- Global Activity Feed -->
            <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-xs space-y-4">
                <h3 class="text-sm font-bold text-slate-900 dark:text-white uppercase tracking-wider border-b border-slate-100 dark:border-slate-800 pb-3">Activity Stream</h3>

                <div class="space-y-3 max-h-72 overflow-y-auto pr-1">
                    @forelse($recentActivity as $act)
                        <div class="flex items-start gap-2.5 text-xs">
                            <x-avatar :user="$act->user" size="sm" />
                            <div class="min-w-0">
                                <p class="text-slate-800 dark:text-slate-200">
                                    <span class="font-bold">{{ $act->user->name ?? 'System' }}</span>
                                    <span class="text-slate-500">{{ $act->action }}:</span>
                                    <span class="font-semibold text-indigo-600 dark:text-indigo-400">{{ $act->new_value }}</span>
                                </p>
                                <span class="text-[10px] text-slate-400 mt-0.5 block">{{ $act->created_at ? $act->created_at->diffForHumans() : 'Just now' }}</span>
                            </div>
                        </div>
                    @empty
                        <p class="text-xs text-slate-400 text-center py-4">No recent activity logged.</p>
                    @endforelse
                </div>
            </div>
        </div>
    </div>
</div>
