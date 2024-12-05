document.addEventListener('DOMContentLoaded', () => {
    // Add click event to item headers to toggle expansion
    const itemHeaders = document.querySelectorAll('.list-item .item-header');
    
    itemHeaders.forEach(header => {
        header.addEventListener('click', (event) => {
            // Find the parent list-item
            const listItem = event.currentTarget.closest('.list-item');
            
            // Toggle the expanded class
            listItem.classList.toggle('expanded');
        });
    });
});