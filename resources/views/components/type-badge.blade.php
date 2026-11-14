@props(['type'])

@php
$config = match(trim($type ?? '')) {
    'Bug' => ['bg' => 'bg-red-500 text-white', 'icon' => 'M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm1 15h-2v-2h2zm0-4h-2V7h2z', 'label' => 'Bug'],
    'Story' => ['bg' => 'bg-emerald-500 text-white', 'icon' => 'M4 6h16M4 12h16M4 18h7', 'label' => 'Story'],
    'Epic' => ['bg' => 'bg-purple-600 text-white', 'icon' => 'M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5', 'label' => 'Epic'],
    'Subtask' => ['bg' => 'bg-sky-500 text-white', 'icon' => 'M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2', 'label' => 'Subtask'],
    default => ['bg' => 'bg-blue-600 text-white', 'icon' => 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z', 'label' => 'Task'],
};
@endphp

<span {{ $attributes->merge(['class' => "inline-flex items-center gap-1.5 px-2 py-0.5 rounded-md text-[11px] font-semibold whitespace-nowrap flex-shrink-0 select-none {$config['bg']} shadow-xs"]) }}>
    <svg class="w-3 h-3 fill-current flex-shrink-0" viewBox="0 0 24 24">
        <path d="{{ $config['icon'] }}"/>
    </svg>
    <span>{{ $config['label'] }}</span>
</span>
