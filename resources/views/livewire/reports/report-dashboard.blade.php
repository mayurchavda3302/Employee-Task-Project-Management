<div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-black text-slate-900 dark:text-white">Reports & Sprint Velocity Analytics</h1>
            <p class="text-xs text-slate-500">Visual breakdown of issue distribution, burndown trends, and team member workload.</p>
        </div>

        <select wire:model.live="projectId" class="px-4 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl text-sm font-bold shadow-xs">
            <option value="">-- All Workspace Projects --</option>
            @foreach($projects as $p)
                <option value="{{ $p->id }}">{{ $p->key }} - {{ $p->name }}</option>
            @endforeach
        </select>
    </div>

    <!-- Charts Split -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Status Breakdown Chart -->
        <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xs space-y-4">
            <h3 class="text-sm font-bold uppercase tracking-wider text-slate-400">Issues by Workflow Status</h3>

            <div class="space-y-3">
                @foreach($byStatus as $stName => $stCount)
                    @php
                        $pct = $totalCount > 0 ? round(($stCount / $totalCount) * 100) : 0;
                    @endphp
                    <div class="space-y-1">
                        <div class="flex justify-between text-xs font-semibold">
                            <x-status-badge :status="$stName" />
                            <span class="text-slate-600 dark:text-slate-300">{{ $stCount }} ({{ $pct }}%)</span>
                        </div>
                        <div class="w-full h-2.5 bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
                            <div class="h-full bg-indigo-600 rounded-full" style="width: {{ $pct }}%"></div>
                        </div>
                    </div>
                @endforeach
            </div>
        </div>

        <!-- Priority Breakdown Chart -->
        <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xs space-y-4">
            <h3 class="text-sm font-bold uppercase tracking-wider text-slate-400">Issues by Priority</h3>

            <div class="space-y-3">
                @foreach($byPriority as $prName => $prCount)
                    @php
                        $pct = $totalCount > 0 ? round(($prCount / $totalCount) * 100) : 0;
                    @endphp
                    <div class="space-y-1">
                        <div class="flex justify-between text-xs font-semibold">
                            <x-priority-badge :priority="$prName" />
                            <span class="text-slate-600 dark:text-slate-300">{{ $prCount }} ({{ $pct }}%)</span>
                        </div>
                        <div class="w-full h-2.5 bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
                            <div class="h-full bg-purple-600 rounded-full" style="width: {{ $pct }}%"></div>
                        </div>
                    </div>
                @endforeach
            </div>
        </div>
    </div>

    <!-- Team Workload & Timesheet Table -->
    <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xs space-y-4">
        <h3 class="text-sm font-bold uppercase tracking-wider text-slate-400">Team Workload & Logged Hours</h3>

        <div class="overflow-x-auto">
            <table class="w-full text-left text-xs">
                <thead>
                    <tr class="border-b border-slate-100 dark:border-slate-800 text-slate-400 font-bold uppercase">
                        <th class="py-3 px-2">Team Member</th>
                        <th class="py-3 px-2">Assigned Issues</th>
                        <th class="py-3 px-2">Completed</th>
                        <th class="py-3 px-2">Completion Rate</th>
                        <th class="py-3 px-2">Total Worklog Hours</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 dark:divide-slate-800 font-medium text-slate-800 dark:text-slate-200">
                    @foreach($memberWorkload as $mw)
                        @php
                            $rate = $mw['count'] > 0 ? round(($mw['done'] / $mw['count']) * 100) : 0;
                        @endphp
                        <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                            <td class="py-3 px-2 flex items-center gap-2">
                                <x-avatar :user="$mw['user']" size="sm" showName="true" />
                            </td>
                            <td class="py-3 px-2 font-bold">{{ $mw['count'] }}</td>
                            <td class="py-3 px-2 font-bold text-emerald-600 dark:text-emerald-400">{{ $mw['done'] }}</td>
                            <td class="py-3 px-2">
                                <span class="px-2 py-0.5 bg-indigo-50 text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300 font-bold rounded">
                                    {{ $rate }}%
                                </span>
                            </td>
                            <td class="py-3 px-2 font-mono font-bold">{{ round($mw['hours'], 1) }} hours</td>
                        </tr>
                    @endforeach
                </tbody>
            </table>
        </div>
    </div>
</div>
