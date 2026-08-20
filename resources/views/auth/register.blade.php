<x-guest-layout>
    <div class="mb-6">
        <h2 class="text-xl font-bold text-slate-900 dark:text-white">Create Employee Account</h2>
        <p class="text-xs text-slate-500 dark:text-slate-400 mt-1">Register to join your team workspace.</p>
    </div>

    <form method="POST" action="{{ route('register') }}" class="space-y-4">
        @csrf
        <div>
            <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-1">Full Name</label>
            <input type="text" name="name" value="{{ old('name') }}" required autofocus class="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-900 dark:text-white text-sm focus:ring-2 focus:ring-indigo-500 outline-none">
            @error('name') <p class="text-xs text-red-600 mt-1 font-medium">{{ $message }}</p> @enderror
        </div>

        <div>
            <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-1">Email Address</label>
            <input type="email" name="email" value="{{ old('email') }}" required class="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-900 dark:text-white text-sm focus:ring-2 focus:ring-indigo-500 outline-none">
            @error('email') <p class="text-xs text-red-600 mt-1 font-medium">{{ $message }}</p> @enderror
        </div>

        <div>
            <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-1">System Role</label>
            <select name="role" required class="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-900 dark:text-white text-sm focus:ring-2 focus:ring-indigo-500 outline-none">
                <option value="Developer">Developer</option>
                <option value="QA / Reporter">QA / Reporter</option>
                <option value="Project Manager">Project Manager</option>
                <option value="Admin">Admin</option>
            </select>
            @error('role') <p class="text-xs text-red-600 mt-1 font-medium">{{ $message }}</p> @enderror
        </div>

        <div>
            <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-1">Password</label>
            <input type="password" name="password" required class="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-900 dark:text-white text-sm focus:ring-2 focus:ring-indigo-500 outline-none">
            @error('password') <p class="text-xs text-red-600 mt-1 font-medium">{{ $message }}</p> @enderror
        </div>

        <div>
            <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-1">Confirm Password</label>
            <input type="password" name="password_confirmation" required class="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-900 dark:text-white text-sm focus:ring-2 focus:ring-indigo-500 outline-none">
        </div>

        <button type="submit" class="w-full py-3 px-4 bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white font-bold text-sm rounded-xl shadow-md transition-all">
            Create Account & Join
        </button>
    </form>

    <div class="mt-6 text-center text-xs text-slate-500">
        Already have an account? <a href="{{ route('login') }}" class="font-bold text-indigo-600 hover:underline">Sign In</a>
    </div>
</x-guest-layout>
