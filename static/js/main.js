document.addEventListener('DOMContentLoaded', () => {
    // Expand/Collapse list items on the list pages
    const listItems = document.querySelectorAll('.list-item');
    
    listItems.forEach(item => {
        const readMoreLink = item.querySelector('.read-more');
        
        if (readMoreLink) {
            readMoreLink.addEventListener('click', (e) => {
                e.preventDefault();
                const fullUrl = readMoreLink.getAttribute('href');
                
                // If already expanded, navigate to full page
                if (item.classList.contains('expanded')) {
                    window.location.href = fullUrl;
                    return;
                }
                
                // Fetch and load full content
                fetch(fullUrl)
                    .then(response => response.text())
                    .then(html => {
                        const tempDiv = document.createElement('div');
                        tempDiv.innerHTML = html;
                        
                        const fullContent = tempDiv.querySelector('.item-content');
                        
                        if (fullContent) {
                            // Create a new div to hold the full content
                            const expandedContent = document.createElement('div');
                            expandedContent.classList.add('expanded-content');
                            expandedContent.innerHTML = fullContent.innerHTML;
                            
                            // Remove any existing expanded content
                            const existingExpanded = item.querySelector('.expanded-content');
                            if (existingExpanded) {
                                existingExpanded.remove();
                            }
                            
                            // Add new expanded content
                            item.appendChild(expandedContent);
                            item.classList.add('expanded');
                            readMoreLink.textContent = 'View Full Page';
                        }
                    })
                    .catch(error => {
                        console.error('Error loading content:', error);
                        // Fallback to navigating to the full page
                        window.location.href = fullUrl;
                    });
            });
        }
    });
});
