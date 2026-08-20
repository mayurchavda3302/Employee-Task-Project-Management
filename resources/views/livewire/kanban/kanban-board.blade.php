<div class="space-y-6 flex flex-col h-[calc(100vh-6rem)]">
    <!-- Board Header & Controls -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 flex-shrink-0">
        <div>
            <div class="flex items-center gap-3">
                <h1 class="text-2xl font-black text-slate-900 dark:text-white">Kanban Board</h1>
                <span class="px-2.5 py-0.5 bg-indigo-50 text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300 text-xs font-bold rounded-full">
                    {{ $totalIssues }} Total Cards
                </span>
            </div>
            <p class="text-xs text-slate-500">Drag and drop issue cards across status workflow columns.</p>
        </div>

        <!-- Project Selector & Filters -->
        <div class="flex flex-wrap items-center gap-3">
            <select wire:model.live="projectId" class="px-3.5 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl text-sm font-bold text-slate-800 dark:text-slate-200 outline-none shadow-xs">
                <option value="">-- All Projects --</option>
                @foreach($projects as $p)
                    <option value="{{ $p->id }}">{{ $p->key }} - {{ $p->name }}</option>
                @endforeach
            </select>

            <!-- Search Input -->
            <div class="relative">
                <input 
                    type="text" 
                    wire:model.live.debounce.300ms="search" 
                    placeholder="Search issues..."
                    class="pl-9 pr-4 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl text-xs text-slate-800 dark:text-slate-200 outline-none w-44 focus:w-60 transition-all shadow-xs"
                >
                <svg class="w-4 h-4 text-slate-400 absolute left-3 top-2.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
            </div>

            <!-- Filters -->
            <select wire:model.live="assigneeFilter" class="px-3 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl text-xs font-medium text-slate-700 dark:text-slate-300 outline-none">
                <option value="">Assignee: All</option>
                @foreach($users as $u)
                    <option value="{{ $u->id }}">{{ $u->name }}</option>
                @endforeach
            </select>

            <select wire:model.live="priorityFilter" class="px-3 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl text-xs font-medium text-slate-700 dark:text-slate-300 outline-none">
                <option value="">Priority: All</option>
                <option value="Critical">Critical</option>
                <option value="High">High</option>
                <option value="Medium">Medium</option>
                <option value="Low">Low</option>
            </select>

            <select wire:model.live="typeFilter" class="px-3 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl text-xs font-medium text-slate-700 dark:text-slate-300 outline-none">
                <option value="">Type: All</option>
                <option value="Task">Task</option>
                <option value="Bug">Bug</option>
                <option value="Story">Story</option>
                <option value="Epic">Epic</option>
            </select>
        </div>
    </div>

    <!-- Kanban Board Columns Grid -->
    <div class="flex-1 grid grid-cols-1 md:grid-cols-5 gap-4 overflow-x-auto overflow-y-hidden pb-4">
        @foreach($columns as $statusName => $issueList)
            <div 
                class="flex flex-col bg-slate-100/70 dark:bg-slate-900/60 rounded-2xl border border-slate-200/60 dark:border-slate-800/60 p-3 overflow-hidden"
                x-data
                x-init="
                    if (typeof Sortable !== 'undefined') {
                        new Sortable($el.querySelector('.card-container'), {
                            group: 'kanban-board',
                            animation: 150,
                            ghostClass: 'opacity-40',
                            onEnd: function(evt) {
                                let issueId = evt.item.dataset.issueId;
                                let newStatus = evt.to.dataset.status;
                                if (issueId && newStatus) {
                                    $wire.updateIssueStatus(issueId, newStatus);
                                }
                            }
                        });
                    }
                "
            >
                <!-- Column Header -->
                <div class="flex items-center justify-between px-2 py-2 mb-2 border-b border-slate-200/80 dark:border-slate-800">
                    <div class="flex items-center gap-2">
                        <x-status-badge :status="$statusName" />
                    </div>
                    <span class="text-xs font-mono font-bold px-2 py-0.5 bg-slate-200 dark:bg-slate-800 text-slate-600 dark:text-slate-300 rounded-full">
                        {{ $issueList->count() }}
                    </span>
                </div>

                <!-- Cards Scroll Container -->
                <div 
                    data-status="{{ $statusName }}"
                    class="card-container flex-1 overflow-y-auto space-y-3 pr-1 min-h-[150px]"
                >
                    @forelse($issueList as $issue)
                        <div data-issue-id="{{ $issue->id }}">
                            <x-issue-card :issue="$issue" />
                        </div>
                    @empty
                        <div class="h-full flex items-center justify-center p-6 border-2 border-dashed border-slate-200 dark:border-slate-800 rounded-xl text-xs text-slate-400 text-center">
                            No cards in {{ $statusName }}
                        </div>
                    @endforelse
                </div>
            </div>
        @endforeach
    </div>
</div>
