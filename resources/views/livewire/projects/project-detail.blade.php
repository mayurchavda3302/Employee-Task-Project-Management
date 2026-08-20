<div class="space-y-6">
    <!-- Project Header -->
    <div class="bg-white dark:bg-slate-900 p-6 sm:p-8 rounded-2xl border border-slate-200/80 dark:border-slate-800 shadow-xs flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div class="space-y-2">
            <div class="flex items-center gap-3">
                <span class="px-3 py-1 bg-indigo-100 text-indigo-800 dark:bg-indigo-950 dark:text-indigo-300 font-mono font-bold text-sm rounded-lg">
                    {{ $project->key }}
                </span>
                <span class="px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-50 text-emerald-700 border border-emerald-200">
                    {{ $project->status }}
                </span>
                <span class="text-xs text-slate-400 font-medium">{{ $project->type }}</span>
            </div>
            <h1 class="text-2xl sm:text-3xl font-black text-slate-900 dark:text-white">{{ $project->name }}</h1>
            <p class="text-sm text-slate-500 max-w-3xl">{{ $project->description }}</p>
        </div>

        <div class="flex items-center gap-3">
            <a href="{{ route('board', ['projectId' => $project->id]) }}" class="px-5 py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-sm rounded-xl shadow-sm transition-all flex items-center gap-2">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 17V7m0 10a2 2 0 01-2 2H5a2 2 0 01-2-2V7a2 2 0 012-2h2a2 2 0 012 2m0 10a2 2 0 002 2h2a2 2 0 002-2M9 7a2 2 0 012-2h2a2 2 0 012 2m0 10V7m0 10a2 2 0 002 2h2a2 2 0 002-2V7a2 2 0 00-2-2h-2a2 2 0 00-2 2"/></svg>
                <span>Open Kanban Board</span>
            </a>
            <a href="{{ route('backlog', ['projectId' => $project->id]) }}" class="px-4 py-2.5 bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-700 dark:text-slate-200 font-bold text-sm rounded-xl transition-all">
                Sprints & Backlog
            </a>
        </div>
    </div>

    <!-- Navigation Tabs -->
    <div class="flex items-center border-b border-slate-200 dark:border-slate-800 space-x-6 text-sm font-bold">
        <button wire:click="$set('activeTab', 'overview')" class="pb-3 border-b-2 transition-colors {{ $activeTab === 'overview' ? 'border-indigo-600 text-indigo-600 dark:text-indigo-400' : 'border-transparent text-slate-500 hover:text-slate-700' }}">
            Overview & Stats
        </button>
        <button wire:click="$set('activeTab', 'members')" class="pb-3 border-b-2 transition-colors {{ $activeTab === 'members' ? 'border-indigo-600 text-indigo-600 dark:text-indigo-400' : 'border-transparent text-slate-500 hover:text-slate-700' }}">
            Project Members ({{ $projectMembers->count() }})
        </button>
    </div>

    @if($activeTab === 'overview')
        <!-- Overview Tab -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-4">
                <h3 class="text-sm font-bold uppercase text-slate-400 tracking-wider">Total Issues</h3>
                <p class="text-3xl font-black text-slate-900 dark:text-white">{{ $project->issues()->count() }}</p>
                <div class="text-xs text-slate-500 space-y-1">
                    <p class="flex justify-between"><span>To Do:</span> <strong>{{ $project->issues()->where('status', 'To Do')->count() }}</strong></p>
                    <p class="flex justify-between"><span>In Progress:</span> <strong>{{ $project->issues()->where('status', 'In Progress')->count() }}</strong></p>
                    <p class="flex justify-between"><span>Done:</span> <strong>{{ $project->issues()->where('status', 'Done')->count() }}</strong></p>
                </div>
            </div>

            <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-4">
                <h3 class="text-sm font-bold uppercase text-slate-400 tracking-wider">Project Lead</h3>
                <div class="flex items-center gap-3">
                    @if($project->lead)
                        <x-avatar :user="$project->lead" size="lg" />
                        <div>
                            <p class="font-bold text-slate-900 dark:text-white">{{ $project->lead->name }}</p>
                            <p class="text-xs text-slate-500">{{ $project->lead->email }}</p>
                        </div>
                    @endif
                </div>
            </div>

            <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-4">
                <h3 class="text-sm font-bold uppercase text-slate-400 tracking-wider">Sprint Info</h3>
                <p class="text-sm font-bold text-slate-900 dark:text-white">Active Sprints: {{ $project->sprints()->where('status', 'active')->count() }}</p>
                <p class="text-xs text-slate-500">Future Sprints: {{ $project->sprints()->where('status', 'future')->count() }}</p>
            </div>
        </div>
    @elseif($activeTab === 'members')
        <!-- Members Tab -->
        <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200 dark:border-slate-800 space-y-6">
            @if (session()->has('member_message'))
                <div class="p-3 bg-emerald-50 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300 rounded-xl text-xs font-semibold">
                    {{ session('member_message') }}
                </div>
            @endif

            <!-- Add Member Form -->
            <div class="flex flex-col sm:flex-row items-center gap-3 pb-6 border-b border-slate-100 dark:border-slate-800">
                <select wire:model="selectedMemberId" class="flex-1 px-3.5 py-2 rounded-xl border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-sm">
                    <option value="">-- Select Employee to Add --</option>
                    @foreach($nonMembers as $nm)
                        <option value="{{ $nm->id }}">{{ $nm->name }} ({{ $nm->role }} - {{ $nm->email }})</option>
                    @endforeach
                </select>
                <button wire:click="addMember" class="px-5 py-2 bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-sm rounded-xl transition-all">
                    + Add to Project
                </button>
            </div>

            <!-- Members List -->
            <div class="divide-y divide-slate-100 dark:divide-slate-800">
                @foreach($projectMembers as $mem)
                    <div class="py-3 flex items-center justify-between">
                        <div class="flex items-center gap-3">
                            <x-avatar :user="$mem" size="md" />
                            <div>
                                <h4 class="text-sm font-bold text-slate-900 dark:text-white">{{ $mem->name }}</h4>
                                <p class="text-xs text-slate-500">{{ $mem->email }} • <span class="font-semibold text-indigo-600 dark:text-indigo-400">{{ $mem->role }}</span></p>
                            </div>
                        </div>

                        @if($mem->id !== $project->lead_id)
                            <button wire:click="removeMember('{{ $mem->id }}')" class="text-xs text-red-600 hover:underline font-semibold">
                                Remove
                            </button>
                        @else
                            <span class="text-xs font-bold px-2 py-0.5 bg-amber-50 text-amber-700 rounded border border-amber-200">Project Lead</span>
                        @endif
                    </div>
                @endforeach
            </div>
        </div>
    @endif
</div>
