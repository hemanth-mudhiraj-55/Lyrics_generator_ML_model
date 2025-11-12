document.getElementById('lyricsForm').addEventListener('submit', function(e) {
    const genre = document.getElementById('genre').value;
    const mood = document.getElementById('mood').value;
    const theme = document.getElementById('theme').value;
    
    if (!genre || !mood || !theme) {
        e.preventDefault();
        alert('Please fill in all fields');
        return false;
    }
    
    // Show loading state
    const submitBtn = document.querySelector('.generate-btn');
    submitBtn.textContent = 'Generating...';
    submitBtn.disabled = true;
});

function copyToClipboard() {
    const lyricsText = document.querySelector('.lyrics-box pre').textContent;
    navigator.clipboard.writeText(lyricsText).then(function() {
        alert('Lyrics copied to clipboard!');
    }, function(err) {
        console.error('Could not copy text: ', err);
    });
}

// Add some interactive effects
document.querySelectorAll('select').forEach(select => {
    select.addEventListener('focus', function() {
        this.style.borderColor = '#667eea';
        this.style.boxShadow = '0 0 0 2px rgba(102, 126, 234, 0.1)';
    });
    
    select.addEventListener('blur', function() {
        this.style.borderColor = '#ddd';
        this.style.boxShadow = 'none';
    });
});