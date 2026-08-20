@props(['user', 'size' => 'md', 'showName' => false])

@php
$sizeClasses = match($size) {
    'sm' => 'w-6 h-6 text-xs',
    'lg' => 'w-10 h-10 text-base',
    'xl' => 'w-14 h-14 text-xl',
    default => 'w-8 h-8 text-sm',
};

$name = $user->name ?? 'User';
$avatar = $user->avatar ?? null;
$initials = strtoupper(substr($name, 0, 1));
@endphp

<div class="inline-flex items-center gap-2">
    @if($avatar)
        <img src="{{ $avatar }}" alt="{{ $name }}" class="{{ $sizeClasses }} rounded-full object-cover ring-2 ring-white dark:ring-slate-800 shadow-xs" />
    @else
        <div class="{{ $sizeClasses }} rounded-full bg-gradient-to-tr from-indigo-500 to-purple-600 text-white font-bold inline-flex items-center justify-center ring-2 ring-white dark:ring-slate-800 shadow-xs">
            {{ $initials }}
        </div>
    @endif

    @if($showName)
        <span class="text-sm font-medium text-slate-700 dark:text-slate-200 truncate">{{ $name }}</span>
    @endif
</div>
