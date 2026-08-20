<div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-black text-slate-900 dark:text-white">Sprint Planning & Backlog</h1>
            <p class="text-xs text-slate-500">Plan upcoming sprints and drag issues from backlog into sprint scope.</p>
        </div>

        <select wire:model.live="projectId" class="px-4 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl text-sm font-bold outline-none shadow-xs">
            @foreach($projects as $p)
                <option value="{{ $p->id }}">{{ $p->key }} - {{ $p->name }}</option>
            @endforeach
        </select>
    </div>

    @if (session()->has('sprint_msg'))
        <div class="p-3 bg-indigo-50 text-indigo-800 dark:bg-indigo-950 dark:text-indigo-300 rounded-xl text-xs font-semibold">
            {{ session('sprint_msg') }}
        </div>
    @endif

    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Left: Sprints List (2 Cols) -->
        <div class="lg:col-span-2 space-y-6">
            <!-- Active Sprint -->
            <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border-2 border-indigo-500/40 dark:border-indigo-500/30 shadow-md space-y-4">
                <div class="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-3">
                    <div class="flex items-center gap-3">
                        <span class="px-2.5 py-1 bg-emerald-500 text-white text-[10px] font-black uppercase tracking-wider rounded-md">ACTIVE SPRINT</span>
                        <h3 class="text-base font-extrabold text-slate-900 dark:text-white">
                            {{ $activeSprint ? $activeSprint->name : 'No Active Sprint Running' }}
                        </h3>
                    </div>

                    @if($activeSprint)
                        <button wire:click="completeSprint('{{ $activeSprint->id }}')" class="px-3 py-1.5 bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs rounded-lg transition-all">
                            ✓ Complete Sprint
                        </button>
                    @endif
                </div>

                @if($activeSprint)
                    <p class="text-xs text-slate-500 font-medium">🎯 Goal: {{ $activeSprint->goal ?: 'No sprint goal set.' }}</p>
                    
                    <div class="divide-y divide-slate-100 dark:divide-slate-800 border rounded-xl border-slate-100 dark:border-slate-800">
                        @forelse($activeSprint->issues as $issue)
                            <div class="p-3 flex items-center justify-between hover:bg-slate-50 dark:hover:bg-slate-800/40">
                                <div class="flex items-center gap-3">
                                    <x-type-badge :type="$issue->type" />
                                    <span class="font-mono text-xs font-bold text-slate-500">{{ $issue->issue_key }}</span>
                                    <span class="text-sm font-semibold text-slate-900 dark:text-slate-100">{{ $issue->title }}</span>
                                </div>
                                <div class="flex items-center gap-2">
                                    <x-status-badge :status="$issue->status" />
                                    <button wire:click="moveIssueToSprint('{{ $issue->id }}', null)" class="text-[11px] text-slate-400 hover:text-red-500">
                                        Remove
                                    </button>
                                </div>
                            </div>
                        @empty
                            <p class="p-6 text-center text-xs text-slate-400">No issues in this sprint yet.</p>
                        @endforelse
                    </div>
                @endif
            </div>

            <!-- Future Sprints -->
            <div class="space-y-4">
                <h3 class="text-sm font-bold text-slate-900 dark:text-white uppercase tracking-wider">Future Sprints</h3>
                
                @forelse($futureSprints as $fs)
                    <div class="bg-white dark:bg-slate-900 p-5 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xs space-y-3">
                        <div class="flex items-center justify-between">
                            <h4 class="text-sm font-bold text-slate-900 dark:text-white">{{ $fs->name }}</h4>
                            <button wire:click="startSprint('{{ $fs->id }}')" class="px-3 py-1 bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-xs rounded-lg">
                                Start Sprint
                            </button>
                        </div>
                        <p class="text-xs text-slate-500">{{ $fs->issues->count() }} issues committed</p>
                    </div>
                @empty
                    <div class="p-6 text-center text-xs text-slate-400 border border-dashed rounded-xl">
                        No planned future sprints. Create one on the right!
                    </div>
                @endforelse
            </div>
        </div>

        <!-- Right: Unplanned Backlog & Create Sprint Form (1 Col) -->
        <div class="space-y-6">
            <!-- Create Sprint Widget -->
            <div class="bg-white dark:bg-slate-900 p-5 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xs space-y-3">
                <h3 class="text-sm font-bold text-slate-900 dark:text-white uppercase tracking-wider">Create Sprint</h3>
                <form wire:submit.prevent="createSprint" class="space-y-3">
                    <input type="text" wire:model="newSprintName" required placeholder="Sprint Name (e.g. Sprint 3)" class="w-full px-3 py-2 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-xs">
                    <input type="text" wire:model="newSprintGoal" placeholder="Sprint Goal..." class="w-full px-3 py-2 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-xs">
                    <button type="submit" class="w-full py-2 bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-xs rounded-lg">
                        + Create Sprint
                    </button>
                </form>
            </div>

            <!-- Backlog Pool -->
            <div class="bg-white dark:bg-slate-900 p-5 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xs space-y-3">
                <div class="flex items-center justify-between border-b pb-2">
                    <h3 class="text-sm font-bold text-slate-900 dark:text-white uppercase tracking-wider">Backlog Pool</h3>
                    <span class="text-xs font-bold text-slate-500">{{ $backlogIssues->count() }} Unassigned</span>
                </div>

                <div class="space-y-2 max-h-96 overflow-y-auto pr-1">
                    @forelse($backlogIssues as $bi)
                        <div class="p-3 bg-slate-50 dark:bg-slate-800/60 rounded-xl border border-slate-200/60 dark:border-slate-700/60 text-xs space-y-2">
                            <div class="flex items-center justify-between">
                                <span class="font-mono font-bold text-slate-500">{{ $bi->issue_key }}</span>
                                <x-priority-badge :priority="$bi->priority" />
                            </div>
                            <p class="font-bold text-slate-900 dark:text-slate-100 line-clamp-1">{{ $bi->title }}</p>
                            
                            @if($activeSprint)
                                <button wire:click="moveIssueToSprint('{{ $bi->id }}', '{{ $activeSprint->id }}')" class="w-full py-1 bg-indigo-50 hover:bg-indigo-100 text-indigo-700 font-bold text-[11px] rounded transition-colors">
                                    + Add to Active Sprint
                                </button>
                            @endif
                        </div>
                    @empty
                        <p class="text-xs text-slate-400 text-center py-4">Backlog is empty!</p>
                    @endforelse
                </div>
            </div>
        </div>
    </div>
</div>
