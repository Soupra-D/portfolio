document.addEventListener('DOMContentLoaded', () => {
    // Sidebar item click handling
    const sidebarItems = document.querySelectorAll('.list-item-sidebar');

    sidebarItems.forEach(item => {
        item.addEventListener('click', () => {
            const itemId = item.getAttribute('data-id');
            const targetCard = document.getElementById(itemId);

            // Scroll to the specific item
            targetCard.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        });
    });
});