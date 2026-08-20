<x-guest-layout>
    <div class="mb-6">
        <h2 class="text-xl font-bold text-slate-900 dark:text-white">Sign In to Your Workspace</h2>
        <p class="text-xs text-slate-500 dark:text-slate-400 mt-1">Enter your credentials to access your task dashboard.</p>
    </div>

    <!-- Quick Demo Accounts Switcher -->
    <div class="mb-6 p-3 bg-slate-50 dark:bg-slate-800/60 rounded-xl border border-slate-200/60 dark:border-slate-700/60 text-xs">
        <p class="font-bold text-slate-700 dark:text-slate-300 mb-1.5 flex items-center gap-1">
            <svg class="w-3.5 h-3.5 text-indigo-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            Click a Demo Account to Autofill:
        </p>
        <div class="grid grid-cols-2 gap-1.5" x-data="{ fill(e, p) { $refs.email.value = e; $refs.pass.value = p; } }">
            <button type="button" @click="fill('admin@etpms.com', 'password')" class="px-2 py-1 bg-white dark:bg-slate-700 text-left rounded border hover:border-indigo-400 font-medium truncate">
                👑 Admin
            </button>
            <button type="button" @click="fill('manager@etpms.com', 'password')" class="px-2 py-1 bg-white dark:bg-slate-700 text-left rounded border hover:border-indigo-400 font-medium truncate">
                📋 Manager
            </button>
            <button type="button" @click="fill('dev@etpms.com', 'password')" class="px-2 py-1 bg-white dark:bg-slate-700 text-left rounded border hover:border-indigo-400 font-medium truncate">
                💻 Developer
            </button>
            <button type="button" @click="fill('qa@etpms.com', 'password')" class="px-2 py-1 bg-white dark:bg-slate-700 text-left rounded border hover:border-indigo-400 font-medium truncate">
                🐞 QA / Reporter
            </button>
        </div>
    </div>

    <form method="POST" action="{{ route('login') }}" class="space-y-4" x-data>
        @csrf
        <div>
            <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-1">Email Address</label>
            <input x-ref="email" type="email" name="email" value="{{ old('email', 'admin@etpms.com') }}" required autofocus class="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-900 dark:text-white text-sm focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all">
            @error('email')
                <p class="text-xs text-red-600 mt-1 font-medium">{{ $message }}</p>
            @enderror
        </div>

        <div>
            <label class="block text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-300 mb-1">Password</label>
            <input x-ref="pass" type="password" name="password" value="password" required class="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-800 text-slate-900 dark:text-white text-sm focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all">
            @error('password')
                <p class="text-xs text-red-600 mt-1 font-medium">{{ $message }}</p>
            @enderror
        </div>

        <div class="flex items-center justify-between text-xs">
            <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" name="remember" class="rounded border-slate-300 text-indigo-600 focus:ring-indigo-500">
                <span class="text-slate-600 dark:text-slate-400 font-medium">Remember me</span>
            </label>
        </div>

        <button type="submit" class="w-full py-3 px-4 bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white font-bold text-sm rounded-xl shadow-md hover:shadow-lg transition-all duration-150">
            Sign In to ETPMS
        </button>
    </form>

    <div class="mt-6 text-center text-xs text-slate-500">
        Don't have an account? <a href="{{ route('register') }}" class="font-bold text-indigo-600 hover:underline">Register Here</a>
    </div>
</x-guest-layout>
