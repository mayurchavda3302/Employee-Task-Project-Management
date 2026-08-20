<div class="max-w-2xl space-y-6">
    <div>
        <h1 class="text-2xl font-black text-slate-900 dark:text-white">User Profile Settings</h1>
        <p class="text-xs text-slate-500">Update your account information, designation, and password.</p>
    </div>

    @if (session()->has('profile_msg'))
        <div class="p-3 bg-emerald-50 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300 rounded-xl text-xs font-semibold">
            {{ session('profile_msg') }}
        </div>
    @endif

    <div class="bg-white dark:bg-slate-900 p-6 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-xs space-y-6">
        <div class="flex items-center gap-4 border-b border-slate-100 dark:border-slate-800 pb-6">
            <x-avatar :user="Auth::user()" size="xl" />
            <div>
                <h3 class="text-lg font-bold text-slate-900 dark:text-white">{{ Auth::user()->name }}</h3>
                <p class="text-xs text-slate-500">{{ Auth::user()->email }} • <span class="font-bold text-indigo-600 dark:text-indigo-400">{{ Auth::user()->role }}</span></p>
            </div>
        </div>

        <form wire:submit.prevent="updateProfile" class="space-y-4">
            <div class="grid grid-cols-2 gap-4">
                <div>
                    <label class="block text-xs font-bold uppercase text-slate-700 dark:text-slate-300 mb-1">Full Name</label>
                    <input type="text" wire:model="name" required class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-sm">
                </div>
                <div>
                    <label class="block text-xs font-bold uppercase text-slate-700 dark:text-slate-300 mb-1">Email</label>
                    <input type="email" wire:model="email" required class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-sm">
                </div>
            </div>

            <div class="grid grid-cols-2 gap-4">
                <div>
                    <label class="block text-xs font-bold uppercase text-slate-700 dark:text-slate-300 mb-1">Designation</label>
                    <input type="text" wire:model="designation" placeholder="e.g. Senior Frontend Engineer" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-sm">
                </div>
                <div>
                    <label class="block text-xs font-bold uppercase text-slate-700 dark:text-slate-300 mb-1">Department</label>
                    <input type="text" wire:model="department" placeholder="e.g. Core Product Team" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-sm">
                </div>
            </div>

            <div class="pt-4 border-t border-slate-100 dark:border-slate-800 space-y-4">
                <h4 class="text-xs font-bold uppercase tracking-wider text-slate-400">Change Password (Optional)</h4>

                <div class="grid grid-cols-2 gap-4">
                    <div>
                        <label class="block text-xs font-bold uppercase text-slate-700 dark:text-slate-300 mb-1">New Password</label>
                        <input type="password" wire:model="password" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-sm">
                    </div>
                    <div>
                        <label class="block text-xs font-bold uppercase text-slate-700 dark:text-slate-300 mb-1">Confirm New Password</label>
                        <input type="password" wire:model="password_confirmation" class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-sm">
                    </div>
                </div>
            </div>

            <div class="pt-4 flex justify-end">
                <button type="submit" class="px-6 py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-sm rounded-xl shadow-sm">
                    Save Profile Changes
                </button>
            </div>
        </form>
    </div>
</div>
