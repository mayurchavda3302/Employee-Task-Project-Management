<div class="relative" x-data="{ open: false }">
    <button @click="open = !open" class="relative p-2 text-slate-500 hover:text-slate-700 dark:text-slate-400 dark:hover:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-800 rounded-full transition-colors">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158V11a6.002 6.002 0 00-4-5.659V5a2 2 0 10-4 0v.341C7.67 6.165 6 8.388 6 11v3.159c0 .538-.214 1.055-.595 1.436L4 17h5m6 0v1a3 3 0 11-6 0v-1m6 0H9"/>
        </svg>

        @if($unreadCount > 0)
            <span class="absolute top-1 right-1 w-4 h-4 bg-red-500 text-white text-[10px] font-bold rounded-full flex items-center justify-center animate-pulse">
                {{ $unreadCount }}
            </span>
        @endif
    </button>

    <div 
        x-show="open" 
        @click.away="open = false" 
        x-transition 
        class="absolute right-0 mt-2 w-80 sm:w-96 bg-white dark:bg-slate-800 rounded-xl shadow-xl border border-slate-200 dark:border-slate-700 py-2 z-50 overflow-hidden"
    >
        <div class="px-4 py-2 border-b border-slate-100 dark:border-slate-700 flex items-center justify-between">
            <span class="font-bold text-slate-900 dark:text-white text-xs uppercase tracking-wider">Notifications</span>
            @if($unreadCount > 0)
                <button wire:click="markAllAsRead" class="text-xs text-indigo-600 dark:text-indigo-400 hover:underline font-semibold">Mark all read</button>
            @endif
        </div>

        <div class="max-h-80 overflow-y-auto divide-y divide-slate-100 dark:divide-slate-700/50">
            @forelse($notifications as $item)
                <div 
                    wire:click="markAsRead('{{ $item->id }}')" 
                    class="p-3.5 hover:bg-slate-50 dark:hover:bg-slate-700/40 transition-colors cursor-pointer {{ !$item->read_at ? 'bg-indigo-50/40 dark:bg-indigo-950/20' : '' }}"
                >
                    <div class="flex items-start justify-between gap-2">
                        <p class="text-xs font-semibold text-slate-900 dark:text-slate-100">{{ $item->title }}</p>
                        @if(!$item->read_at)
                            <span class="w-2 h-2 rounded-full bg-indigo-600 mt-1 flex-shrink-0"></span>
                        @endif
                    </div>
                    <p class="text-xs text-slate-600 dark:text-slate-300 mt-0.5 line-clamp-2">{{ $item->message }}</p>
                    <span class="text-[10px] text-slate-400 mt-1 block">{{ $item->created_at->diffForHumans() }}</span>
                </div>
            @empty
                <div class="p-8 text-center text-xs text-slate-400">
                    No notifications yet
                </div>
            @endforelse
        </div>
    </div>
</div>
