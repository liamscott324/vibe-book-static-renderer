document.addEventListener('DOMContentLoaded', function() {
    const langButtons = document.querySelectorAll('.lang-btn');
    const descriptionTexts = document.querySelectorAll('.description-text');
    
    if (langButtons.length === 0 || descriptionTexts.length === 0) {
        return;
    }
    
    langButtons.forEach(button => {
        button.addEventListener('click', function() {
            const selectedLang = this.getAttribute('data-lang');
            
            langButtons.forEach(btn => btn.classList.remove('active'));
            this.classList.add('active');
            
            descriptionTexts.forEach(text => {
                const textLang = text.getAttribute('data-lang');
                if (textLang === selectedLang) {
                    text.style.display = 'block';
                } else {
                    text.style.display = 'none';
                }
            });
        });
    });
});
