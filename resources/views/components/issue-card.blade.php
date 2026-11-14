@props(['issue'])

<div 
    wire:key="issue-{{ $issue->id }}"
    @click="$dispatch('open-issue-modal', { issueId: '{{ $issue->id }}' })"
    class="group relative bg-white dark:bg-slate-800/95 p-4 rounded-xl shadow-xs border border-slate-200/90 dark:border-slate-700/80 hover:shadow-md hover:border-indigo-400 dark:hover:border-indigo-500 hover:-translate-y-0.5 transition-all duration-200 cursor-pointer select-none"
>
    <!-- Header: Type Badge & Key + Priority -->
    <div class="flex items-center justify-between gap-2 mb-2.5">
        <div class="flex items-center gap-2 min-w-0">
            <x-type-badge :type="$issue->type" />
            <span class="text-xs font-mono font-bold text-slate-500 dark:text-slate-400 group-hover:text-indigo-600 dark:group-hover:text-indigo-400 transition-colors whitespace-nowrap">
                {{ $issue->issue_key }}
            </span>
        </div>
        <x-priority-badge :priority="$issue->priority" />
    </div>

    <!-- Title -->
    <h4 class="text-sm font-semibold text-slate-900 dark:text-slate-100 mb-2 line-clamp-2 leading-snug group-hover:text-indigo-600 dark:group-hover:text-indigo-300 transition-colors">
        {{ $issue->title }}
    </h4>

    <!-- Labels -->
    @if(!empty($issue->labels))
        <div class="flex flex-wrap gap-1.5 mb-3">
            @foreach($issue->labels as $label)
                <span class="px-2 py-0.5 text-[10px] font-medium bg-slate-100 dark:bg-slate-700/60 text-slate-600 dark:text-slate-300 rounded-md border border-slate-200/50 dark:border-slate-600/40">
                    #{{ $label }}
                </span>
            @endforeach
        </div>
    @endif

    <!-- Footer: Assignee & Story Points / Worklog -->
    <div class="flex items-center justify-between pt-2.5 border-t border-slate-100 dark:border-slate-700/60 mt-2 text-xs text-slate-500">
        <div class="flex items-center gap-2">
            @if($issue->assignee)
                <div class="relative group/avatar" title="{{ $issue->assignee->name }}">
                    <x-avatar :user="$issue->assignee" size="sm" />
                </div>
            @else
                <span class="w-6 h-6 rounded-full border border-dashed border-slate-300 dark:border-slate-600 flex items-center justify-center text-[10px] text-slate-400" title="Unassigned">?</span>
            @endif

            @if($issue->subtasks && $issue->subtasks->count() > 0)
                <span class="inline-flex items-center gap-1 text-[11px] font-semibold text-slate-500 bg-slate-100 dark:bg-slate-700/70 px-2 py-0.5 rounded-md border border-slate-200/40 dark:border-slate-600/40" title="Subtasks completed">
                    <svg class="w-3 h-3 text-slate-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/></svg>
                    {{ $issue->subtasks->where('status', 'Done')->count() }}/{{ $issue->subtasks->count() }}
                </span>
            @endif
        </div>

        <div class="flex items-center gap-2">
            @if($issue->story_points)
                <span class="px-2.5 py-0.5 bg-indigo-50 dark:bg-indigo-950/60 text-indigo-700 dark:text-indigo-300 font-bold rounded-full text-[11px] border border-indigo-100/80 dark:border-indigo-900/40">
                    {{ $issue->story_points }} pts
                </span>
            @endif
        </div>
    </div>
</div>
