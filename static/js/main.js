document.addEventListener('DOMContentLoaded', () => {
    // Sidebar items
    const sidebarItems = document.querySelectorAll('.sidebar-item');
    const listItems = document.querySelectorAll('.list-item');

    sidebarItems.forEach((sidebarItem, index) => {
        // Highlight the first item by default
        if (index === 0) {
            sidebarItem.classList.add('active');
        }

        sidebarItem.addEventListener('click', () => {
            // Remove active class from all sidebar items
            sidebarItems.forEach(item => item.classList.remove('active'));

            // Add active class to clicked item
            sidebarItem.classList.add('active');

            // Hide/show corresponding list item
            const targetId = sidebarItem.getAttribute('data-id');

            listItems.forEach(listItem => {
                if (listItem.getAttribute('data-id') === targetId) {
                    listItem.classList.add('active');
                    listItem.querySelector('.item-content').style.display = 'block';
                    listItem.querySelector('.toggle-btn').textContent = '▼';
                } else {
                    listItem.classList.remove('active');
                    listItem.querySelector('.item-content').style.display = 'none';
                    listItem.querySelector('.toggle-btn').textContent = '▶';
                }
            });
        });
    });

    // Toggle buttons
    const toggleButtons = document.querySelectorAll('.toggle-btn');

    toggleButtons.forEach(button => {
        button.addEventListener('click', () => {
            const listItem = button.closest('.list-item');
            const content = listItem.querySelector('.item-content');

            if (content.style.display === 'none' || content.style.display === '') {
                content.style.display = 'block';
                button.textContent = '▼';
            } else {
                content.style.display = 'none';
                button.textContent = '▶';
            }
        });
    });
});