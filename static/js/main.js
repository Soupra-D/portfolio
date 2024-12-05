document.addEventListener('DOMContentLoaded', () => {
    // Select all expandable items
    const expandableItems = document.querySelectorAll('.expandable-item');

    expandableItems.forEach(item => {
        const header = item.querySelector('.item-header');
        const toggleButton = item.querySelector('.toggle-details');
        const toggleIcon = item.querySelector('.toggle-icon');
        const content = item.querySelector('.item-content');

        // By default, items are expanded
        content.style.display = 'block';
        toggleIcon.textContent = '?';

        // Toggle functionality
        header.addEventListener('click', () => {
            if (content.style.display === 'none') {
                // Expand
                content.style.display = 'block';
                toggleIcon.textContent = '?';
            } else {
                // Collapse
                content.style.display = 'none';
                toggleIcon.textContent = '?';
            }
        });
    });
});