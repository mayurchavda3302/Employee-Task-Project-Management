@props(['priority'])

@php
$config = match(trim($priority ?? '')) {
    'Critical' => ['bg' => 'bg-red-50 text-red-700 border-red-200 dark:bg-red-950/60 dark:text-red-400', 'icon' => 'M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z'],
    'High' => ['bg' => 'bg-orange-50 text-orange-700 border-orange-200 dark:bg-orange-950/60 dark:text-orange-400', 'icon' => 'M5 15l7-7 7 7'],
    'Medium' => ['bg' => 'bg-yellow-50 text-yellow-700 border-yellow-200 dark:bg-yellow-950/60 dark:text-yellow-400', 'icon' => 'M5 12h14'],
    'Low' => ['bg' => 'bg-blue-50 text-blue-700 border-blue-200 dark:bg-blue-950/60 dark:text-blue-400', 'icon' => 'M19 9l-7 7-7-7'],
    default => ['bg' => 'bg-slate-50 text-slate-700 border-slate-200', 'icon' => 'M5 12h14'],
};
@endphp

<span {{ $attributes->merge(['class' => "inline-flex items-center gap-1.5 px-2 py-0.5 rounded-md text-[11px] font-semibold border whitespace-nowrap flex-shrink-0 select-none {$config['bg']}"]) }}>
    <svg class="w-3 h-3 stroke-current fill-none stroke-[2.5] flex-shrink-0" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" d="{{ $config['icon'] }}"/>
    </svg>
    <span>{{ $priority }}</span>
</span>
