/**
 * To-Do List Application with Local Storage
 * A fully functional task management system with persistent storage
 */

class TodoApp {
    constructor() {
        this.tasks = [];
        this.filteredTasks = [];
        this.currentEditId = null;
        this.sortBy = 'date';
        this.init();
    }

    // Initialize the app
    init() {
        this.loadTasks();
        this.setupEventListeners();
        this.render();
        this.updateDateTime();
        setInterval(() => this.updateDateTime(), 1000);
    }

    // Setup all event listeners
    setupEventListeners() {
        // Add task
        document.getElementById('addBtn').addEventListener('click', () => this.addTask());
        document.getElementById('taskInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.addTask();
        });

        // Filters
        document.getElementById('categoryFilter').addEventListener('change', () => this.applyFilters());
        document.getElementById('priorityFilter').addEventListener('change', () => this.applyFilters());
        document.getElementById('statusFilter').addEventListener('change', () => this.applyFilters());

        // Actions
        document.getElementById('sortBtn').addEventListener('click', () => this.toggleSort());
        document.getElementById('clearBtn').addEventListener('click', () => this.clearCompleted());

        // Modal
        document.getElementById('closeModal').addEventListener('click', () => this.closeModal());
        document.getElementById('cancelBtn').addEventListener('click', () => this.closeModal());
        document.getElementById('taskDetailsForm').addEventListener('submit', (e) => this.saveTaskDetails(e));

        // Close modal on outside click
        window.addEventListener('click', (e) => {
            const modal = document.getElementById('taskModal');
            if (e.target === modal) this.closeModal();
        });
    }

    // Add new task
    addTask() {
        const input = document.getElementById('taskInput');
        const title = input.value.trim();

        if (!title) {
            alert('Görev başlığı boş olamaz!');
            return;
        }

        const task = {
            id: Date.now(),
            title,
            description: '',
            category: 'other',
            priority: 'medium',
            dueDate: '',
            completed: false,
            createdAt: new Date().toISOString(),
            completedAt: null
        };

        this.tasks.unshift(task);
        this.saveTasks();
        input.value = '';
        this.applyFilters();
        this.render();
    }

    // Toggle task completion
    toggleTask(id) {
        const task = this.tasks.find(t => t.id === id);
        if (task) {
            task.completed = !task.completed;
            task.completedAt = task.completed ? new Date().toISOString() : null;
            this.saveTasks();
            this.applyFilters();
            this.render();
        }
    }

    // Edit task
    editTask(id) {
        const task = this.tasks.find(t => t.id === id);
        if (task) {
            this.currentEditId = id;
            document.getElementById('modalTitle').value = task.title;
            document.getElementById('modalDescription').value = task.description;
            document.getElementById('modalCategory').value = task.category;
            document.getElementById('modalPriority').value = task.priority;
            document.getElementById('modalDueDate').value = task.dueDate;
            this.openModal();
        }
    }

    // Save task details
    saveTaskDetails(e) {
        e.preventDefault();
        const task = this.tasks.find(t => t.id === this.currentEditId);
        if (task) {
            task.title = document.getElementById('modalTitle').value;
            task.description = document.getElementById('modalDescription').value;
            task.category = document.getElementById('modalCategory').value;
            task.priority = document.getElementById('modalPriority').value;
            task.dueDate = document.getElementById('modalDueDate').value;
            this.saveTasks();
            this.closeModal();
            this.applyFilters();
            this.render();
        }
    }

    // Delete task
    deleteTask(id) {
        if (confirm('Bu görevi silmek istediğinizden emin misiniz?')) {
            this.tasks = this.tasks.filter(t => t.id !== id);
            this.saveTasks();
            this.applyFilters();
            this.render();
        }
    }

    // Clear completed tasks
    clearCompleted() {
        const completedCount = this.tasks.filter(t => t.completed).length;
        if (completedCount === 0) {
            alert('Tamamlanan görev yok!');
            return;
        }

        if (confirm(`${completedCount} tamamlanan görevi silmek istediğinizden emin misiniz?`)) {
            this.tasks = this.tasks.filter(t => !t.completed);
            this.saveTasks();
            this.applyFilters();
            this.render();
        }
    }

    // Toggle sort
    toggleSort() {
        const sorts = ['date', 'priority', 'category', 'completion'];
        const currentIndex = sorts.indexOf(this.sortBy);
        this.sortBy = sorts[(currentIndex + 1) % sorts.length];
        this.applyFilters();
        this.render();
    }

    // Apply filters and sort
    applyFilters() {
        let filtered = [...this.tasks];

        // Category filter
        const categoryFilter = document.getElementById('categoryFilter').value;
        if (categoryFilter !== 'all') {
            filtered = filtered.filter(t => t.category === categoryFilter);
        }

        // Priority filter
        const priorityFilter = document.getElementById('priorityFilter').value;
        if (priorityFilter !== 'all') {
            filtered = filtered.filter(t => t.priority === priorityFilter);
        }

        // Status filter
        const statusFilter = document.getElementById('statusFilter').value;
        if (statusFilter === 'completed') {
            filtered = filtered.filter(t => t.completed);
        } else if (statusFilter === 'pending') {
            filtered = filtered.filter(t => !t.completed);
        }

        // Sort
        filtered = this.sortTasks(filtered);
        this.filteredTasks = filtered;
    }

    // Sort tasks
    sortTasks(tasks) {
        const sorted = [...tasks];
        const priorityOrder = { high: 0, medium: 1, low: 2 };

        switch (this.sortBy) {
            case 'priority':
                return sorted.sort((a, b) => priorityOrder[a.priority] - priorityOrder[b.priority]);
            case 'category':
                return sorted.sort((a, b) => a.category.localeCompare(b.category));
            case 'completion':
                return sorted.sort((a, b) => a.completed - b.completed);
            case 'date':
            default:
                return sorted.sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt));
        }
    }

    // Render tasks
    render() {
        const taskList = document.getElementById('taskList');
        const stats = this.getStats();

        // Update stats
        document.getElementById('totalTasks').textContent = stats.total;
        document.getElementById('completedTasks').textContent = stats.completed;
        document.getElementById('pendingTasks').textContent = stats.pending;
        document.getElementById('completionRate').textContent = stats.rate + '%';

        // Render task list
        if (this.filteredTasks.length === 0) {
            taskList.innerHTML = `
                <div class="empty-state">
                    <i class="fas fa-inbox"></i>
                    <p>Hiçbir görev bulunamadı</p>
                </div>
            `;
            return;
        }

        taskList.innerHTML = this.filteredTasks.map(task => `
            <div class="task-item ${task.completed ? 'completed' : ''} ${task.priority}">
                <input 
                    type="checkbox" 
                    class="checkbox" 
                    ${task.completed ? 'checked' : ''}
                    onchange="todoApp.toggleTask(${task.id})"
                >
                <div class="task-content" onclick="todoApp.editTask(${task.id})">
                    <div class="task-text">${this.escapeHtml(task.title)}</div>
                    <div class="task-meta">
                        <span class="task-category">${this.getCategoryLabel(task.category)}</span>
                        <span class="task-priority ${task.priority}">${this.getPriorityLabel(task.priority)}</span>
                        ${task.dueDate ? `<span class="task-due-date"><i class="fas fa-calendar"></i> ${new Date(task.dueDate).toLocaleDateString('tr-TR')}</span>` : ''}
                        ${task.description ? `<span><i class="fas fa-note-sticky"></i> ${task.description.substring(0, 30)}...</span>` : ''}
                    </div>
                </div>
                <div class="task-buttons">
                    <button class="btn-edit" onclick="todoApp.editTask(${task.id})" title="Düzenle">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button class="btn-delete" onclick="todoApp.deleteTask(${task.id})" title="Sil">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </div>
        `).join('');
    }

    // Get statistics
    getStats() {
        const total = this.tasks.length;
        const completed = this.tasks.filter(t => t.completed).length;
        const pending = total - completed;
        const rate = total === 0 ? 0 : Math.round((completed / total) * 100);

        return { total, completed, pending, rate };
    }

    // Update date and time
    updateDateTime() {
        const now = new Date();
        const options = { 
            weekday: 'long', 
            year: 'numeric', 
            month: 'long', 
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit'
        };
        document.getElementById('dateTime').textContent = now.toLocaleDateString('tr-TR', options);
    }

    // Modal functions
    openModal() {
        document.getElementById('taskModal').classList.add('show');
    }

    closeModal() {
        document.getElementById('taskModal').classList.remove('show');
        this.currentEditId = null;
        document.getElementById('taskDetailsForm').reset();
    }

    // Local Storage functions
    saveTasks() {
        try {
            localStorage.setItem('tasks', JSON.stringify(this.tasks));
        } catch (e) {
            console.error('Local Storage hatası:', e);
            alert('Görevler kaydedilemedi. Depolama alanı dolu olabilir.');
        }
    }

    loadTasks() {
        try {
            const saved = localStorage.getItem('tasks');
            this.tasks = saved ? JSON.parse(saved) : [];
        } catch (e) {
            console.error('Local Storage yükleme hatası:', e);
            this.tasks = [];
        }
    }

    // Helper functions
    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    getCategoryLabel(category) {
        const labels = {
            work: '💼 İş',
            personal: '👤 Kişisel',
            shopping: '🛍️ Alışveriş',
            health: '🏥 Sağlık',
            other: '📌 Diğer'
        };
        return labels[category] || category;
    }

    getPriorityLabel(priority) {
        const labels = {
            high: '🔴 Yüksek',
            medium: '🟡 Orta',
            low: '🟢 Düşük'
        };
        return labels[priority] || priority;
    }
}

// Initialize the app
const todoApp = new TodoApp();
