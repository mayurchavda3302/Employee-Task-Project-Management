<div class="space-y-6">
    <!-- Header -->
    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
            <h1 class="text-2xl font-black text-slate-900 dark:text-white">Admin User Management</h1>
            <p class="text-xs text-slate-500">Create employee accounts directly, update system roles, or activate/deactivate accounts.</p>
        </div>

        <button 
            wire:click="$set('showCreateModal', true)"
            class="inline-flex items-center gap-2 px-4 py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-bold rounded-xl shadow-sm transition-all"
        >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M18 9v3m0 0v3m0-3h3m-3 0h-3m-2-5a4 4 0 11-8 0 4 4 0 018 0zM3 20a6 6 0 0112 0v1H3v-1z"/></svg>
            <span>Add New Employee</span>
        </button>
    </div>

    @if (session()->has('user_msg'))
        <div class="p-3 bg-emerald-50 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300 rounded-xl text-xs font-semibold">
            {{ session('user_msg') }}
        </div>
    @endif

    <!-- Users Table -->
    <div class="bg-white dark:bg-slate-900 rounded-2xl border border-slate-200 dark:border-slate-800 overflow-hidden shadow-xs">
        <table class="w-full text-left text-xs">
            <thead>
                <tr class="bg-slate-50 dark:bg-slate-800/60 border-b border-slate-100 dark:border-slate-800 text-slate-400 font-bold uppercase">
                    <th class="py-3.5 px-4">User</th>
                    <th class="py-3.5 px-4">Role</th>
                    <th class="py-3.5 px-4">Department</th>
                    <th class="py-3.5 px-4">Designation</th>
                    <th class="py-3.5 px-4">Status</th>
                    <th class="py-3.5 px-4 text-right">Actions</th>
                </tr>
            </thead>
            <tbody class="divide-y divide-slate-100 dark:divide-slate-800 font-medium text-slate-800 dark:text-slate-200">
                @foreach($users as $u)
                    <tr class="hover:bg-slate-50 dark:hover:bg-slate-800/40">
                        <td class="py-3 px-4">
                            <div class="flex items-center gap-3">
                                <x-avatar :user="$u" size="md" />
                                <div>
                                    <p class="font-bold text-slate-900 dark:text-white">{{ $u->name }}</p>
                                    <p class="text-[11px] text-slate-400">{{ $u->email }}</p>
                                </div>
                            </div>
                        </td>
                        <td class="py-3 px-4">
                            <span class="px-2.5 py-0.5 bg-indigo-50 text-indigo-700 dark:bg-indigo-950 dark:text-indigo-300 font-bold rounded">
                                {{ $u->role }}
                            </span>
                        </td>
                        <td class="py-3 px-4 text-slate-500">{{ $u->department ?: 'General' }}</td>
                        <td class="py-3 px-4 text-slate-500">{{ $u->designation ?: 'Staff Member' }}</td>
                        <td class="py-3 px-4">
                            <span class="px-2 py-0.5 rounded text-[10px] font-bold {{ $u->is_active ? 'bg-emerald-50 text-emerald-700 border border-emerald-200' : 'bg-red-50 text-red-700' }}">
                                {{ $u->is_active ? 'Active' : 'Disabled' }}
                            </span>
                        </td>
                        <td class="py-3 px-4 text-right">
                            @if($u->id !== Auth::id())
                                <button wire:click="toggleUserStatus('{{ $u->id }}')" class="text-xs font-semibold text-slate-500 hover:text-indigo-600">
                                    {{ $u->is_active ? 'Deactivate' : 'Activate' }}
                                </button>
                            @else
                                <span class="text-[11px] text-slate-400">Current User</span>
                            @endif
                        </td>
                    </tr>
                @endforeach
            </tbody>
        </table>
    </div>

    <!-- Create User Modal -->
    @if($showCreateModal)
        <div class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/60 backdrop-blur-xs">
            <div class="bg-white dark:bg-slate-900 w-full max-w-md rounded-2xl shadow-2xl border border-slate-200 dark:border-slate-800 p-6 space-y-4">
                <div class="flex items-center justify-between border-b pb-3">
                    <h3 class="text-lg font-black text-slate-900 dark:text-white">Create Employee Account</h3>
                    <button wire:click="$set('showCreateModal', false)" class="text-slate-400">✕</button>
                </div>

                <form wire:submit.prevent="createUser" class="space-y-4">
                    <div>
                        <label class="block text-xs font-bold uppercase mb-1">Full Name</label>
                        <input type="text" wire:model="name" required class="w-full px-3 py-2 border rounded-xl bg-white dark:bg-slate-800 text-sm">
                    </div>
                    <div>
                        <label class="block text-xs font-bold uppercase mb-1">Email Address</label>
                        <input type="email" wire:model="email" required class="w-full px-3 py-2 border rounded-xl bg-white dark:bg-slate-800 text-sm">
                    </div>
                    <div class="grid grid-cols-2 gap-3">
                        <div>
                            <label class="block text-xs font-bold uppercase mb-1">Role</label>
                            <select wire:model="role" class="w-full px-3 py-2 border rounded-xl bg-white dark:bg-slate-800 text-sm">
                                <option value="Developer">Developer</option>
                                <option value="QA / Reporter">QA / Reporter</option>
                                <option value="Project Manager">Project Manager</option>
                                <option value="Admin">Admin</option>
                            </select>
                        </div>
                        <div>
                            <label class="block text-xs font-bold uppercase mb-1">Password</label>
                            <input type="text" wire:model="password" required class="w-full px-3 py-2 border rounded-xl bg-white dark:bg-slate-800 text-sm">
                        </div>
                    </div>
                    <div class="grid grid-cols-2 gap-3">
                        <div>
                            <label class="block text-xs font-bold uppercase mb-1">Department</label>
                            <input type="text" wire:model="department" placeholder="Engineering" class="w-full px-3 py-2 border rounded-xl bg-white dark:bg-slate-800 text-sm">
                        </div>
                        <div>
                            <label class="block text-xs font-bold uppercase mb-1">Designation</label>
                            <input type="text" wire:model="designation" placeholder="Fullstack Dev" class="w-full px-3 py-2 border rounded-xl bg-white dark:bg-slate-800 text-sm">
                        </div>
                    </div>

                    <div class="flex items-center justify-end gap-3 pt-3 border-t">
                        <button type="button" wire:click="$set('showCreateModal', false)" class="text-xs font-bold text-slate-500">Cancel</button>
                        <button type="submit" class="px-4 py-2 bg-indigo-600 text-white font-bold text-xs rounded-xl">Create Account</button>
                    </div>
                </form>
            </div>
        </div>
    @endif
</div>
