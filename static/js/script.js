// Tab switching functionality
function showTab(tabName) {
    // Hide all tab contents
    const tabContents = document.querySelectorAll('.tab-content');
    tabContents.forEach(content => {
        content.classList.remove('active');
    });

    // Remove active class from all buttons
    const tabButtons = document.querySelectorAll('.tab-button');
    tabButtons.forEach(button => {
        button.classList.remove('active');
    });

    // Show selected tab content
    document.getElementById(tabName).classList.add('active');

    // Add active class to clicked button
    event.target.classList.add('active');
}

// Update rate in database
function updateRate(inputElement) {
    const bankId = inputElement.getAttribute('data-bank-id');
    const productId = inputElement.getAttribute('data-product-id');
    const rate = inputElement.value;

    // Validate input
    if (rate === '' || rate === null) {
        return; // Allow empty values
    }

    const rateFloat = parseFloat(rate);
    if (isNaN(rateFloat) || rateFloat < 0 || rateFloat > 100) {
        showNotification('Please enter a valid rate between 0 and 100', 'error');
        return;
    }

    // Show loading state
    inputElement.style.opacity = '0.5';

    // Create form data
    const formData = new FormData();
    formData.append('bank_id', bankId);
    formData.append('product_id', productId);
    formData.append('rate', rateFloat);

    // Send AJAX request to update rate
    fetch('/update_rate', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        inputElement.style.opacity = '1';
        if (data.success) {
            showNotification('Rate updated successfully!', 'success');
            // Add visual feedback
            inputElement.style.borderColor = '#4CAF50';
            setTimeout(() => {
                inputElement.style.borderColor = '';
            }, 1000);
        } else {
            showNotification('Error: ' + data.message, 'error');
        }
    })
    .catch(error => {
        inputElement.style.opacity = '1';
        showNotification('Network error. Please try again.', 'error');
        console.error('Error:', error);
    });
}

// Show notification message
function showNotification(message, type = 'success') {
    const notification = document.getElementById('notification');
    notification.textContent = message;
    notification.className = 'notification ' + type;
    notification.style.display = 'block';

    // Auto-hide after 3 seconds
    setTimeout(() => {
        notification.style.display = 'none';
    }, 3000);
}

// Add keyboard navigation support
document.addEventListener('DOMContentLoaded', function() {
    const inputs = document.querySelectorAll('.rate-input');
    
    inputs.forEach((input, index) => {
        input.addEventListener('keydown', function(e) {
            if (e.key === 'Enter' || e.key === 'Tab') {
                // Move to next input
                if (index < inputs.length - 1) {
                    inputs[index + 1].focus();
                }
            }
        });
    });

    // Add number formatting on blur
    inputs.forEach(input => {
        input.addEventListener('blur', function() {
            if (this.value !== '' && !isNaN(this.value)) {
                this.value = parseFloat(this.value).toFixed(2);
            }
        });
    });
});

// Export data functionality (optional enhancement)
function exportToCSV() {
    const tables = document.querySelectorAll('.rate-table');
    let csvContent = '';

    tables.forEach(table => {
        const rows = table.querySelectorAll('tr');
        rows.forEach(row => {
            const cols = row.querySelectorAll('td, th');
            const rowData = Array.from(cols).map(col => {
                const input = col.querySelector('input');
                if (input) {
                    return input.value || '--';
                }
                return col.textContent.trim();
            });
            csvContent += rowData.join(',') + '\n';
        });
    });

    // Create download link
    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'nepal_interest_rates.csv';
    a.click();
    window.URL.revokeObjectURL(url);
}

// Search/filter functionality
function filterTable(searchTerm) {
    const tables = document.querySelectorAll('.rate-table tbody');
    searchTerm = searchTerm.toLowerCase();

    tables.forEach(table => {
        const rows = table.querySelectorAll('tr');
        rows.forEach(row => {
            const bankName = row.querySelector('.bank-name');
            if (bankName) {
                const text = bankName.textContent.toLowerCase();
                if (text.includes(searchTerm)) {
                    row.style.display = '';
                } else {
                    row.style.display = 'none';
                }
            }
        });
    });
}

// Compare rates - highlight best rates
function highlightBestRates() {
    const tables = document.querySelectorAll('.rate-table');
    
    tables.forEach(table => {
        const tbody = table.querySelector('tbody');
        const rows = tbody.querySelectorAll('tr');
        
        // Get number of columns (products)
        if (rows.length === 0) return;
        const firstRow = rows[0];
        const cells = firstRow.querySelectorAll('td');
        
        // For each product column (skip first column which is bank name)
        for (let col = 1; col < cells.length; col++) {
            let maxRate = -Infinity;
            const inputs = [];
            
            // Find max rate in this column
            rows.forEach(row => {
                const cell = row.querySelectorAll('td')[col];
                const input = cell.querySelector('input');
                if (input && input.value !== '') {
                    const rate = parseFloat(input.value);
                    if (!isNaN(rate)) {
                        inputs.push(input);
                        maxRate = Math.max(maxRate, rate);
                    }
                }
            });
            
            // Highlight the max rate(s)
            inputs.forEach(input => {
                if (parseFloat(input.value) === maxRate) {
                    input.style.background = '#d4edda';
                    input.style.fontWeight = 'bold';
                }
            });
        }
    });
}

// Call highlight function after page loads
window.addEventListener('load', function() {
    setTimeout(highlightBestRates, 500);
});
