/**
 * Axulo Inc - Custom JavaScript
 * Library Management System
 */

class AxuloLibraryUI {
    constructor() {
        this.init();
    }
    
    init() {
        this.bindEvents();
        this.loadInitialData();
    }
    
    bindEvents() {
        // Search functionality
        const searchInput = document.getElementById('searchInput');
        if (searchInput) {
            searchInput.addEventListener('input', this.debounce(this.handleSearch.bind(this), 300));
        }
        
        // Form submissions
        const forms = document.querySelectorAll('form[data-axulo-form]');
        forms.forEach(form => {
            form.addEventListener('submit', this.handleFormSubmit.bind(this));
        });
        
        // Modal handlers
        const modals = document.querySelectorAll('[data-axulo-modal]');
        modals.forEach(modal => {
            modal.addEventListener('show.bs.modal', this.handleModalShow.bind(this));
        });
    }
    
    debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }
    
    async handleSearch(event) {
        const query = event.target.value.trim();
        if (query.length < 2) return;
        
        try {
            const response = await fetch(`/api/search/books?q=${encodeURIComponent(query)}`);
            const results = await response.json();
            this.displaySearchResults(results);
        } catch (error) {
            console.error('Search failed:', error);
            this.showNotification('Search failed. Please try again.', 'error');
        }
    }
    
    displaySearchResults(results) {
        const resultsContainer = document.getElementById('searchResults');
        if (!resultsContainer) return;
        
        if (results.length === 0) {
            resultsContainer.innerHTML = '<p class="text-muted">No books found.</p>';
            return;
        }
        
        const html = results.map(book => `
            <div class="col-md-6 col-lg-4 mb-3">
                <div class="card h-100">
                    <div class="card-body">
                        <h6 class="card-title">${book.title}</h6>
                        <p class="card-text text-muted small">by ${book.author}</p>
                        <div class="d-flex justify-content-between align-items-center">
                            <span class="badge ${book.is_available ? 'bg-success' : 'bg-warning'}">
                                ${book.is_available ? 'Available' : 'Borrowed'}
                            </span>
                            <small class="text-muted">${book.genre}</small>
                        </div>
                    </div>
                </div>
            </div>
        `).join('');
        
        resultsContainer.innerHTML = `<div class="row">${html}</div>`;
    }
    
    async handleFormSubmit(event) {
        event.preventDefault();
        const form = event.target;
        const submitBtn = form.querySelector('button[type="submit"]');
        const originalText = submitBtn.innerHTML;
        
        // Show loading state
        submitBtn.innerHTML = '<span class="axulo-loading"></span> Processing...';
        submitBtn.disabled = true;
        
        try {
            const formData = new FormData(form);
            const data = Object.fromEntries(formData.entries());
            
            // For borrow/return forms, we need to send as JSON
            const isBorrowReturn = form.action.includes('/api/borrow') || form.action.includes('/api/return');
            
            const response = await fetch(form.action, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            });
            
            const result = await response.json();
            
            if (result.success) {
                this.showNotification(result.message || 'Operation completed successfully!', 'success');
                
                // Reset form only for add operations
                if (form.action.includes('/api/books') || form.action.includes('/api/members')) {
                    form.reset();
                }
                
                // Close modal if exists
                const modal = bootstrap.Modal.getInstance(form.closest('.modal'));
                if (modal) modal.hide();
                
                // Refresh page data after a short delay
                setTimeout(() => {
                    if (form.action.includes('/api/borrow') || form.action.includes('/api/return')) {
                        // For borrow/return, reload the transactions page
                        if (window.location.pathname === '/transactions') {
                            window.location.reload();
                        }
                    } else {
                        // For other operations, reload the current page
                        window.location.reload();
                    }
                }, 1500);
            } else {
                this.showNotification(result.message || 'Operation failed.', 'error');
            }
            
        } catch (error) {
            console.error('Form submission failed:', error);
            this.showNotification('An error occurred. Please try again.', 'error');
        } finally {
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        }
    }
    
    handleModalShow(event) {
        const modal = event.target;
        const modalType = modal.getAttribute('data-axulo-modal');
        
        switch (modalType) {
            case 'borrow':
                this.loadBorrowModal(modal);
                break;
            case 'return':
                this.loadReturnModal(modal);
                break;
        }
    }
    
    async loadBorrowModal(modal) {
        try {
            const [booksResponse, membersResponse] = await Promise.all([
                fetch('/api/books'),
                fetch('/api/members')
            ]);
            
            const [books, members] = await Promise.all([
                booksResponse.json(),
                membersResponse.json()
            ]);
            
            const availableBooks = books.filter(book => book.is_available);
            const activeMembers = members.filter(member => member.is_active);
            
            const booksSelect = modal.querySelector('#bookSelect');
            const membersSelect = modal.querySelector('#memberSelect');
            
            if (booksSelect) {
                booksSelect.innerHTML = '<option value="">Choose a book...</option>' + 
                    availableBooks.map(book => 
                        `<option value="${book.book_id}">${book.title} by ${book.author}</option>`
                    ).join('');
            }
            
            if (membersSelect) {
                membersSelect.innerHTML = '<option value="">Choose a member...</option>' + 
                    activeMembers.map(member => 
                        `<option value="${member.member_id}">${member.name} (${member.member_id})</option>`
                    ).join('');
            }
            
        } catch (error) {
            console.error('Modal data loading failed:', error);
            this.showNotification('Failed to load modal data', 'error');
        }
    }
    
    async loadReturnModal(modal) {
        try {
            const [booksResponse, membersResponse] = await Promise.all([
                fetch('/api/books'),
                fetch('/api/members')
            ]);
            
            const [books, members] = await Promise.all([
                booksResponse.json(),
                membersResponse.json()
            ]);
            
            const borrowedBooks = books.filter(book => !book.is_available);
            const activeMembers = members.filter(member => member.is_active);
            
            const booksSelect = modal.querySelector('#returnBookSelect');
            const membersSelect = modal.querySelector('#returnMemberSelect');
            
            if (booksSelect) {
                booksSelect.innerHTML = '<option value="">Choose a book...</option>' + 
                    borrowedBooks.map(book => 
                        `<option value="${book.book_id}">${book.title} by ${book.author}</option>`
                    ).join('');
            }
            
            if (membersSelect) {
                membersSelect.innerHTML = '<option value="">Choose a member...</option>' + 
                    activeMembers.map(member => 
                        `<option value="${member.member_id}">${member.name} (${member.member_id})</option>`
                    ).join('');
            }
            
        } catch (error) {
            console.error('Modal data loading failed:', error);
            this.showNotification('Failed to load modal data', 'error');
        }
    }
    
    showNotification(message, type = 'info') {
        // Remove existing notifications
        const existingAlerts = document.querySelectorAll('.axulo-notification');
        existingAlerts.forEach(alert => alert.remove());
        
        const alertClass = {
            'success': 'alert-success',
            'error': 'alert-danger',
            'warning': 'alert-warning',
            'info': 'alert-info'
        }[type] || 'alert-info';
        
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert ${alertClass} axulo-notification alert-dismissible fade show`;
        alertDiv.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 9999;
            min-width: 300px;
        `;
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        document.body.appendChild(alertDiv);
        
        // Auto-remove after 5 seconds
        setTimeout(() => {
            if (alertDiv.parentNode) {
                alertDiv.remove();
            }
        }, 5000);
    }
    
    loadInitialData() {
        // Load any initial data needed
        console.log('Axulo Library UI initialized');
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    window.axuloUI = new AxuloLibraryUI();
});

// Utility functions
function formatDate(dateString) {
    return new Date(dateString).toLocaleDateString();
}

function formatDateTime(dateString) {
    return new Date(dateString).toLocaleString();
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        window.axuloUI.showNotification('Copied to clipboard!', 'success');
    });
}

// Enhanced modal loading for transactions page
function loadModalData() {
    if (window.axuloUI) {
        // Load both modals
        const borrowModal = document.getElementById('borrowModal');
        const returnModal = document.getElementById('returnModal');
        
        if (borrowModal) {
            window.axuloUI.loadBorrowModal(borrowModal);
        }
        if (returnModal) {
            window.axuloUI.loadReturnModal(returnModal);
        }
    }
}

// Auto-load modals when transactions page loads
if (window.location.pathname === '/transactions') {
    document.addEventListener('DOMContentLoaded', loadModalData);
}
