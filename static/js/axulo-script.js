// Axulo Inc - Library Management System JavaScript
console.log('🚀 Axulo Inc Library System initialized');

// Axulo Branding Configuration
const AXULO_CONFIG = {
    company: 'Axulo Inc',
    slogan: 'Innovating Digital Solutions',
    version: '1.0.0',
    apiBase: '/api'
};

// Utility Functions
class AxuloUtils {
    static formatDate(dateString) {
        const date = new Date(dateString);
        return date.toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric'
        });
    }

    static showNotification(message, type = 'info') {
        // Create notification element
        const notification = document.createElement('div');
        notification.className = `alert alert-${type} alert-dismissible fade show`;
        notification.innerHTML = `
            <strong>${AXULO_CONFIG.company}:</strong> ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        // Add to page
        const container = document.querySelector('.container');
        container.insertBefore(notification, container.firstChild);
        
        // Auto remove after 5 seconds
        setTimeout(() => {
            if (notification.parentNode) {
                notification.remove();
            }
        }, 5000);
    }

    static async apiCall(endpoint, options = {}) {
        try {
            const response = await fetch(`${AXULO_CONFIG.apiBase}${endpoint}`, {
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                },
                ...options
            });
            
            if (!response.ok) {
                throw new Error(`API error: ${response.status}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('Axulo API Error:', error);
            this.showNotification('System temporarily unavailable', 'danger');
            throw error;
        }
    }
}

// Dashboard Functions
class AxuloDashboard {
    static async refreshStats() {
        try {
            const stats = await AxuloUtils.apiCall('/stats');
            this.updateStatsDisplay(stats);
            AxuloUtils.showNotification('Dashboard updated successfully', 'success');
        } catch (error) {
            console.error('Failed to refresh stats:', error);
        }
    }

    static updateStatsDisplay(stats) {
        // Update statistics cards
        const elements = {
            totalBooks: document.querySelector('.axulo-stat-card:nth-child(1) h3'),
            totalMembers: document.querySelector('.axulo-stat-card:nth-child(2) h3'),
            totalTransactions: document.querySelector('.axulo-stat-card:nth-child(3) h3')
        };

        if (elements.totalBooks) {
            elements.totalBooks.textContent = stats.book_statistics.total_books;
        }
        if (elements.totalMembers) {
            elements.totalMembers.textContent = stats.member_statistics.total_members;
        }
        if (elements.totalTransactions) {
            elements.totalTransactions.textContent = stats.transaction_count;
        }
    }
}

// Book Management Functions
class AxuloBooks {
    static async loadBooks() {
        try {
            const books = await AxuloUtils.apiCall('/books');
            this.displayBooks(books);
        } catch (error) {
            console.error('Failed to load books:', error);
        }
    }

    static displayBooks(books) {
        const container = document.getElementById('books-container');
        if (!container) return;

        if (books.length === 0) {
            container.innerHTML = '<p class="text-muted">No books available in the library.</p>';
            return;
        }

        const booksHTML = books.map(book => `
            <div class="col-md-6 col-lg-4 mb-4">
                <div class="card h-100 axulo-card">
                    <div class="card-body">
                        <h6 class="card-title">${book.title}</h6>
                        <p class="card-text text-muted small">by ${book.author}</p>
                        <div class="d-flex justify-content-between align-items-center">
                            <small class="text-muted">${book.genre}</small>
                            <span class="badge ${book.is_available ? 'bg-success' : 'bg-warning'}">
                                ${book.is_available ? 'Available' : 'Borrowed'}
                            </span>
                        </div>
                    </div>
                    <div class="card-footer bg-transparent">
                        <small class="text-muted">ID: ${book.book_id}</small>
                    </div>
                </div>
            </div>
        `).join('');

        container.innerHTML = booksHTML;
    }

    static async addSampleData() {
        try {
            const result = await AxuloUtils.apiCall('/add-sample-data', {
                method: 'POST'
            });
            AxuloUtils.showNotification(result.message, 'success');
            setTimeout(() => location.reload(), 1500);
        } catch (error) {
            console.error('Failed to add sample data:', error);
        }
    }
}

// Member Management Functions
class AxuloMembers {
    static async loadMembers() {
        try {
            const members = await AxuloUtils.apiCall('/members');
            this.displayMembers(members);
        } catch (error) {
            console.error('Failed to load members:', error);
        }
    }

    static displayMembers(members) {
        const container = document.getElementById('members-container');
        if (!container) return;

        if (members.length === 0) {
            container.innerHTML = '<p class="text-muted">No members registered.</p>';
            return;
        }

        const membersHTML = members.map(member => `
            <div class="col-md-6 col-lg-4 mb-4">
                <div class="card h-100 axulo-card">
                    <div class="card-body">
                        <h6 class="card-title">${member.name}</h6>
                        <p class="card-text text-muted small">${member.email}</p>
                        <div class="d-flex justify-content-between align-items-center">
                            <small class="text-muted">Joined: ${AxuloUtils.formatDate(member.date_joined)}</small>
                            <span class="badge ${member.is_active ? 'bg-success' : 'bg-secondary'}">
                                ${member.is_active ? 'Active' : 'Inactive'}
                            </span>
                        </div>
                    </div>
                    <div class="card-footer bg-transparent">
                        <small class="text-muted">ID: ${member.member_id}</small>
                    </div>
                </div>
            </div>
        `).join('');

        container.innerHTML = membersHTML;
    }
}

// Transaction Management Functions
class AxuloTransactions {
    static async loadTransactions() {
        try {
            const transactions = await AxuloUtils.apiCall('/transactions');
            this.displayTransactions(transactions);
        } catch (error) {
            console.error('Failed to load transactions:', error);
        }
    }

    static displayTransactions(transactions) {
        const container = document.getElementById('transactions-container');
        if (!container) return;

        if (transactions.length === 0) {
            container.innerHTML = '<p class="text-muted">No transactions recorded.</p>';
            return;
        }

        const transactionsHTML = transactions.map(transaction => `
            <div class="list-group-item">
                <div class="d-flex w-100 justify-content-between">
                    <h6 class="mb-1">
                        <span class="badge ${transaction.transaction_type === 'borrow' ? 'bg-warning' : 'bg-success'} me-2">
                            ${transaction.transaction_type.toUpperCase()}
                        </span>
                        Transaction ${transaction.transaction_id}
                    </h6>
                    <small>${AxuloUtils.formatDate(transaction.transaction_date)}</small>
                </div>
                <p class="mb-1">Member: ${transaction.member_id} | Book: ${transaction.book_id}</p>
                <small class="text-muted">System: ${transaction.system_developer}</small>
            </div>
        `).join('');

        container.innerHTML = transactionsHTML;
    }
}

// Initialize Axulo System
document.addEventListener('DOMContentLoaded', function() {
    console.log(`🏢 ${AXULO_CONFIG.company} - ${AXULO_CONFIG.slogan}`);
    console.log(`📚 Library System v${AXULO_CONFIG.version} initialized`);
    
    // Initialize modules based on current page
    const path = window.location.pathname;
    
    if (path === '/dashboard' || path === '/') {
        AxuloDashboard.refreshStats();
    } else if (path === '/books') {
        AxuloBooks.loadBooks();
    } else if (path === '/members') {
        AxuloMembers.loadMembers();
    } else if (path === '/transactions') {
        AxuloTransactions.loadTransactions();
    }

    // Global event listeners
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('axulo-refresh')) {
            location.reload();
        }
    });
});

// Global functions for HTML onclick attributes
function refreshData() {
    AxuloDashboard.refreshStats();
}

function addSampleData() {
    AxuloBooks.addSampleData();
}
