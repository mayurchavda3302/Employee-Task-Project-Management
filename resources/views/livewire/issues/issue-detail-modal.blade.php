<div>
    @if($show && $issue)
        <div class="fixed inset-0 z-50 overflow-y-auto bg-slate-950/70 backdrop-blur-xs flex items-center justify-center p-4">
            <div class="bg-white dark:bg-slate-900 w-full max-w-4xl rounded-3xl shadow-2xl border border-slate-200 dark:border-slate-800 overflow-hidden max-h-[90vh] flex flex-col">
                
                <!-- Modal Top Bar -->
                <div class="p-6 border-b border-slate-100 dark:border-slate-800 flex items-center justify-between bg-slate-50/50 dark:bg-slate-900/50">
                    <div class="flex items-center gap-3">
                        <x-type-badge :type="$issue->type" />
                        <span class="font-mono text-sm font-bold text-slate-500">{{ $issue->issue_key }}</span>
                        <x-status-badge :status="$issue->status" />
                    </div>

                    <button wire:click="$set('show', false)" class="p-2 text-slate-400 hover:text-slate-600 dark:hover:text-slate-200 rounded-lg">
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
                    </button>
                </div>

                <!-- Modal Body Grid -->
                <div class="flex-1 overflow-y-auto p-6 grid grid-cols-1 lg:grid-cols-3 gap-8">
                    
                    <!-- Left: Details & Discussions (2 Cols) -->
                    <div class="lg:col-span-2 space-y-6">
                        <!-- Title Input -->
                        <div>
                            <input 
                                type="text" 
                                wire:model.blur="title" 
                                class="w-full text-xl font-black text-slate-900 dark:text-white bg-transparent border-b border-transparent hover:border-slate-300 focus:border-indigo-500 outline-none pb-1 transition-colors"
                            >
                        </div>

                        <!-- Description Input -->
                        <div class="space-y-1">
                            <label class="block text-xs font-bold uppercase text-slate-400">Description</label>
                            <textarea 
                                wire:model.blur="description" 
                                rows="4" 
                                placeholder="Add issue details, requirements, or reproduction steps..."
                                class="w-full p-3 rounded-xl border border-slate-200 dark:border-slate-700 bg-slate-50/50 dark:bg-slate-800/50 text-sm text-slate-800 dark:text-slate-200 outline-none focus:ring-2 focus:ring-indigo-500"
                            ></textarea>
                        </div>

                        <!-- Subtasks Section -->
                        <div class="space-y-3 pt-4 border-t border-slate-100 dark:border-slate-800">
                            <div class="flex items-center justify-between">
                                <h4 class="text-xs font-bold uppercase tracking-wider text-slate-400">Subtasks Checklist</h4>
                                <span class="text-xs text-slate-500 font-bold">
                                    {{ $issue->subtasks->where('status', 'Done')->count() }}/{{ $issue->subtasks->count() }} Completed
                                </span>
                            </div>

                            <div class="space-y-2">
                                @foreach($issue->subtasks as $sub)
                                    <div class="flex items-center justify-between p-2.5 bg-slate-50 dark:bg-slate-800/40 rounded-xl border border-slate-200/60 dark:border-slate-700/60">
                                        <label class="flex items-center gap-3 cursor-pointer">
                                            <input 
                                                type="checkbox" 
                                                wire:click="toggleSubtask('{{ $sub->id }}')"
                                                {{ $sub->status === 'Done' ? 'checked' : '' }}
                                                class="rounded border-slate-300 text-indigo-600 focus:ring-indigo-500"
                                            >
                                            <span class="text-xs font-semibold {{ $sub->status === 'Done' ? 'line-through text-slate-400' : 'text-slate-800 dark:text-slate-200' }}">
                                                {{ $sub->title }}
                                            </span>
                                        </label>
                                    </div>
                                @endforeach
                            </div>

                            <!-- Add Subtask Form -->
                            <form wire:submit.prevent="addSubtask" class="flex gap-2">
                                <input 
                                    type="text" 
                                    wire:model="newSubtaskTitle" 
                                    placeholder="+ Add a subtask checklist item..."
                                    class="flex-1 px-3 py-1.5 rounded-lg border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 text-xs outline-none"
                                >
                                <button type="submit" class="px-3 py-1.5 bg-slate-900 dark:bg-slate-700 text-white font-bold text-xs rounded-lg">Add</button>
                            </form>
                        </div>

                        <!-- Attachments Section -->
                        <div class="space-y-3 pt-4 border-t border-slate-100 dark:border-slate-800">
                            <h4 class="text-xs font-bold uppercase tracking-wider text-slate-400">File Attachments</h4>
                            
                            <div class="grid grid-cols-2 sm:grid-cols-3 gap-3">
                                @foreach($issue->attachments as $att)
                                    <div class="p-3 bg-slate-50 dark:bg-slate-800/50 rounded-xl border border-slate-200/60 dark:border-slate-700/60 text-xs flex flex-col justify-between">
                                        <p class="font-bold truncate text-slate-800 dark:text-slate-200">{{ $att->file_name }}</p>
                                        <a href="{{ $att->file_path }}" target="_blank" class="mt-2 text-[11px] font-semibold text-indigo-600 dark:text-indigo-400 hover:underline">Download →</a>
                                    </div>
                                @endforeach
                            </div>

                            <div class="flex items-center gap-3">
                                <input type="file" wire:model="newFile" class="text-xs text-slate-500">
                                @if($newFile)
                                    <button wire:click="uploadAttachment" class="px-3 py-1 bg-indigo-600 text-white text-xs font-bold rounded-lg">Upload</button>
                                @endif
                            </div>
                        </div>

                        <!-- Comment Thread -->
                        <div class="space-y-4 pt-4 border-t border-slate-100 dark:border-slate-800">
                            <h4 class="text-xs font-bold uppercase tracking-wider text-slate-400">Comments & Activity</h4>

                            <form wire:submit.prevent="addComment" class="space-y-2">
                                <textarea 
                                    wire:model="newComment" 
                                    rows="2" 
                                    placeholder="Add a comment... (use @name to mention team members)"
                                    class="w-full p-3 rounded-xl border border-slate-200 dark:border-slate-700 bg-white dark:bg-slate-800 text-xs outline-none"
                                ></textarea>
                                <button type="submit" class="px-4 py-2 bg-indigo-600 text-white text-xs font-bold rounded-xl shadow-xs">Post Comment</button>
                            </form>

                            <div class="space-y-3">
                                @foreach($issue->comments as $comm)
                                    <div class="p-3.5 bg-slate-50/80 dark:bg-slate-800/40 rounded-xl border border-slate-100 dark:border-slate-800 text-xs space-y-1.5">
                                        <div class="flex items-center justify-between">
                                            <x-avatar :user="$comm->user" size="sm" showName="true" />
                                            <span class="text-[10px] text-slate-400">{{ $comm->created_at ? $comm->created_at->diffForHumans() : '' }}</span>
                                        </div>
                                        <p class="text-slate-700 dark:text-slate-300">{{ $comm->body }}</p>
                                    </div>
                                @endforeach
                            </div>
                        </div>
                    </div>

                    <!-- Right: Metadata & Attributes Panel (1 Col) -->
                    <div class="space-y-6 bg-slate-50/60 dark:bg-slate-800/30 p-5 rounded-2xl border border-slate-100 dark:border-slate-800/60">
                        <div class="space-y-4">
                            <div>
                                <label class="block text-xs font-bold uppercase text-slate-400 mb-1">Status</label>
                                <select wire:model.blur="status" wire:change="saveIssue" class="w-full px-3 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-xl text-xs font-bold">
                                    @foreach(['To Do', 'In Progress', 'In Review', 'Testing', 'Done'] as $st)
                                        <option value="{{ $st }}">{{ $st }}</option>
                                    @endforeach
                                </select>
                            </div>

                            <div>
                                <label class="block text-xs font-bold uppercase text-slate-400 mb-1">Priority</label>
                                <select wire:model.blur="priority" wire:change="saveIssue" class="w-full px-3 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-xl text-xs font-bold">
                                    @foreach(['Low', 'Medium', 'High', 'Critical'] as $pr)
                                        <option value="{{ $pr }}">{{ $pr }}</option>
                                    @endforeach
                                </select>
                            </div>

                            <div>
                                <label class="block text-xs font-bold uppercase text-slate-400 mb-1">Assignee</label>
                                <select wire:model.blur="assignee_id" wire:change="saveIssue" class="w-full px-3 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-xl text-xs">
                                    <option value="">Unassigned</option>
                                    @foreach($users as $u)
                                        <option value="{{ $u->id }}">{{ $u->name }} ({{ $u->role }})</option>
                                    @endforeach
                                </select>
                            </div>

                            <div class="grid grid-cols-2 gap-3">
                                <div>
                                    <label class="block text-xs font-bold uppercase text-slate-400 mb-1">Story Points</label>
                                    <input type="number" wire:model.blur="story_points" wire:change="saveIssue" class="w-full px-3 py-1.5 bg-white dark:bg-slate-800 border rounded-lg text-xs font-bold">
                                </div>
                                <div>
                                    <label class="block text-xs font-bold uppercase text-slate-400 mb-1">Estimated Hours</label>
                                    <input type="number" step="0.5" wire:model.blur="estimated_hours" wire:change="saveIssue" class="w-full px-3 py-1.5 bg-white dark:bg-slate-800 border rounded-lg text-xs font-bold">
                                </div>
                            </div>
                        </div>

                        <!-- Worklog Section -->
                        <div class="pt-4 border-t border-slate-200/80 dark:border-slate-700/60 space-y-3">
                            <div class="flex items-center justify-between">
                                <h4 class="text-xs font-bold uppercase text-slate-400">Time Tracking</h4>
                                <span class="text-xs font-bold text-indigo-600 dark:text-indigo-400">{{ $issue->logged_hours }}h Logged</span>
                            </div>

                            <form wire:submit.prevent="addWorklog" class="space-y-2">
                                <div class="flex items-center gap-2">
                                    <input type="number" wire:model="worklogMinutes" placeholder="Minutes" required class="w-24 px-2 py-1 bg-white dark:bg-slate-800 border rounded text-xs">
                                    <input type="text" wire:model="worklogDesc" placeholder="Work description..." class="flex-1 px-2 py-1 bg-white dark:bg-slate-800 border rounded text-xs">
                                </div>
                                <button type="submit" class="w-full py-1.5 bg-slate-800 hover:bg-slate-900 text-white font-bold text-xs rounded-lg">
                                    + Log Work
                                </button>
                            </form>
                        </div>
                    </div>
                </div>

                <!-- Footer Actions -->
                <div class="p-4 border-t border-slate-100 dark:border-slate-800 flex justify-end bg-slate-50/50 dark:bg-slate-900/50">
                    <button wire:click="$set('show', false)" class="px-5 py-2 bg-indigo-600 text-white font-bold text-xs rounded-xl">
                        Done & Close
                    </button>
                </div>
            </div>
        </div>
    @endif
</div>
