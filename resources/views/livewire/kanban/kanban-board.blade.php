<div class="space-y-4 flex flex-col h-[calc(100vh-6.5rem)]">
    <!-- Top Header & Filter Controls -->
    <div class="flex flex-col gap-3 flex-shrink-0">
        <!-- Title & Stats Row -->
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <div class="flex items-center gap-3">
                <h1 class="text-2xl font-black text-slate-900 dark:text-white tracking-tight">Kanban Board</h1>
                <span class="inline-flex items-center gap-1.5 px-3 py-1 bg-indigo-50 dark:bg-indigo-950/70 text-indigo-700 dark:text-indigo-300 text-xs font-bold rounded-full border border-indigo-200/60 dark:border-indigo-800/60 shadow-2xs">
                    <span class="w-2 h-2 rounded-full bg-indigo-500 animate-pulse"></span>
                    {{ $totalIssues }} Cards
                </span>
            </div>
            <p class="text-xs text-slate-500 dark:text-slate-400">Drag and drop issue cards across workflow columns to update status.</p>
        </div>

        <!-- Cohesive Toolbar -->
        <div class="bg-white dark:bg-slate-900/90 border border-slate-200/90 dark:border-slate-800 p-2.5 rounded-2xl shadow-xs flex flex-wrap items-center justify-between gap-3">
            <!-- Left Group: Project Selector & Search -->
            <div class="flex flex-wrap items-center gap-2.5 flex-1 min-w-[280px]">
                <!-- Project Selector -->
                <div class="relative min-w-[180px] max-w-[240px]">
                    <select wire:model.live="projectId" class="w-full appearance-none pl-8 pr-8 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200/80 dark:border-slate-700 rounded-xl text-xs font-bold text-slate-800 dark:text-slate-200 outline-none hover:border-slate-300 focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 transition-all cursor-pointer">
                        <option value="">-- All Projects --</option>
                        @foreach($projects as $p)
                            <option value="{{ $p->id }}">{{ $p->key }} • {{ $p->name }}</option>
                        @endforeach
                    </select>
                    <svg class="w-4 h-4 text-slate-400 absolute left-2.5 top-2.5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 7v10a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-6l-2-2H5a2 2 0 00-2 2z"/></svg>
                    <svg class="w-3.5 h-3.5 text-slate-400 absolute right-2.5 top-3 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
                </div>

                <!-- Search Input -->
                <div class="relative flex-1 min-w-[180px] max-w-[280px]">
                    <input 
                        type="text" 
                        wire:model.live.debounce.300ms="search" 
                        placeholder="Search issues, keys..."
                        class="w-full pl-8 pr-4 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200/80 dark:border-slate-700 rounded-xl text-xs text-slate-800 dark:text-slate-200 placeholder-slate-400 outline-none hover:border-slate-300 focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 transition-all"
                    >
                    <svg class="w-4 h-4 text-slate-400 absolute left-2.5 top-2.5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
                </div>
            </div>

            <!-- Right Group: Dropdown Filters & Reset -->
            <div class="flex flex-wrap items-center gap-2">
                <!-- Assignee Filter -->
                <div class="relative">
                    <select wire:model.live="assigneeFilter" class="appearance-none pl-7 pr-7 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200/80 dark:border-slate-700 rounded-xl text-xs font-medium text-slate-700 dark:text-slate-300 outline-none hover:border-slate-300 focus:border-indigo-500 cursor-pointer">
                        <option value="">Assignee: All</option>
                        @foreach($users as $u)
                            <option value="{{ $u->id }}">{{ $u->name }}</option>
                        @endforeach
                    </select>
                    <svg class="w-3.5 h-3.5 text-slate-400 absolute left-2 top-2.5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/></svg>
                    <svg class="w-3 h-3 text-slate-400 absolute right-2 top-3 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
                </div>

                <!-- Priority Filter -->
                <div class="relative">
                    <select wire:model.live="priorityFilter" class="appearance-none pl-7 pr-7 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200/80 dark:border-slate-700 rounded-xl text-xs font-medium text-slate-700 dark:text-slate-300 outline-none hover:border-slate-300 focus:border-indigo-500 cursor-pointer">
                        <option value="">Priority: All</option>
                        <option value="Critical">Critical</option>
                        <option value="High">High</option>
                        <option value="Medium">Medium</option>
                        <option value="Low">Low</option>
                    </select>
                    <svg class="w-3.5 h-3.5 text-slate-400 absolute left-2 top-2.5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 4h18M6 8h12M9 12h6"/></svg>
                    <svg class="w-3 h-3 text-slate-400 absolute right-2 top-3 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
                </div>

                <!-- Type Filter -->
                <div class="relative">
                    <select wire:model.live="typeFilter" class="appearance-none pl-7 pr-7 py-2 bg-slate-50 dark:bg-slate-800 border border-slate-200/80 dark:border-slate-700 rounded-xl text-xs font-medium text-slate-700 dark:text-slate-300 outline-none hover:border-slate-300 focus:border-indigo-500 cursor-pointer">
                        <option value="">Type: All</option>
                        <option value="Task">Task</option>
                        <option value="Bug">Bug</option>
                        <option value="Story">Story</option>
                        <option value="Epic">Epic</option>
                    </select>
                    <svg class="w-3.5 h-3.5 text-slate-400 absolute left-2 top-2.5 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"/></svg>
                    <svg class="w-3 h-3 text-slate-400 absolute right-2 top-3 pointer-events-none" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"/></svg>
                </div>

                <!-- Clear Filters Button -->
                @if($search || $assigneeFilter || $priorityFilter || $typeFilter)
                    <button 
                        wire:click="resetFilters" 
                        title="Clear all active filters"
                        class="inline-flex items-center gap-1.5 px-3 py-2 bg-red-50 hover:bg-red-100 text-red-600 dark:bg-red-950/60 dark:hover:bg-red-900/60 dark:text-red-300 text-xs font-semibold rounded-xl border border-red-200/70 dark:border-red-800/70 transition-colors"
                    >
                        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
                        <span>Reset</span>
                    </button>
                @endif
            </div>
        </div>
    </div>

    <!-- Kanban Board Columns Container (Fluid Horizontal Scroll) -->
    <div class="flex-1 flex gap-4 overflow-x-auto overflow-y-hidden pb-4 items-stretch board-scroll">
        @foreach($columns as $statusName => $issueList)
            <div 
                wire:key="column-{{ $statusName }}"
                class="w-[300px] min-w-[300px] max-w-[320px] flex-shrink-0 flex flex-col bg-slate-100/80 dark:bg-slate-900/70 rounded-2xl border border-slate-200/80 dark:border-slate-800/80 shadow-2xs h-full"
                x-data="{
                    init() {
                        let container = this.$refs.cardsContainer;
                        if (typeof Sortable !== 'undefined' && container) {
                            new Sortable(container, {
                                group: 'kanban-board',
                                animation: 180,
                                ghostClass: 'opacity-40',
                                chosenClass: 'scale-[1.02]',
                                dragClass: 'shadow-2xl',
                                draggable: '.kanban-card',
                                onEnd: (evt) => {
                                    let issueId = evt.item.getAttribute('data-issue-id');
                                    let newStatus = evt.to.getAttribute('data-status');
                                    if (issueId && newStatus) {
                                        @this.updateIssueStatus(issueId, newStatus);
                                    }
                                }
                            });
                        }
                    }
                }"
            >
                <!-- Column Header -->
                <div class="flex items-center justify-between px-3.5 py-3 border-b border-slate-200/80 dark:border-slate-800">
                    <div class="flex items-center gap-2">
                        <x-status-badge :status="$statusName" />
                    </div>
                    <span class="text-xs font-mono font-bold px-2 py-0.5 bg-white dark:bg-slate-800 text-slate-700 dark:text-slate-300 rounded-full shadow-2xs border border-slate-200/60 dark:border-slate-700/60">
                        {{ $issueList->count() }}
                    </span>
                </div>

                <!-- Cards Scroll Container (Horizontal Scroll Disabled Inside Columns) -->
                <div 
                    x-ref="cardsContainer"
                    data-status="{{ $statusName }}"
                    class="card-container flex-1 overflow-y-auto overflow-x-hidden space-y-3 p-3 min-h-[160px]"
                >
                    @forelse($issueList as $issue)
                        <div 
                            data-issue-id="{{ $issue->id }}"
                            wire:key="card-item-{{ $issue->id }}"
                            class="kanban-card cursor-grab active:cursor-grabbing"
                        >
                            <x-issue-card :issue="$issue" />
                        </div>
                    @empty
                        <div class="h-32 flex flex-col items-center justify-center p-4 border-2 border-dashed border-slate-200/80 dark:border-slate-800 rounded-xl text-xs text-slate-400 text-center">
                            <svg class="w-6 h-6 mb-1 text-slate-300 dark:text-slate-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/></svg>
                            <span>No cards in {{ $statusName }}</span>
                        </div>
                    @endforelse
                </div>
            </div>
        @endforeach
    </div>
</div>
