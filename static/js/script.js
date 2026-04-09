document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('uploadForm');
    const imageInput = document.getElementById('imageInput');
    const resultsContainer = document.getElementById('resultsContainer');
    const resultImage = document.getElementById('resultImage');
    const statsBox = document.getElementById('statsBox');
    const loader = document.getElementById('loader');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        if (!imageInput.files[0]) return;

        // Show loader and hide results
        loader.style.display = 'block';
        resultsContainer.style.display = 'none';

        const formData = new FormData();
        formData.append('image', imageInput.files[0]);

        try {
            const response = await fetch('/detect', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();

            loader.style.display = 'none';
            resultsContainer.style.display = 'flex';
            resultImage.src = data.image;

            statsBox.innerHTML = '';
            for (const [className, count] of Object.entries(data.stats)) {
                let itemClass = className.startsWith('no_') ? 'warning' : 'safe';
                
                statsBox.innerHTML += `
                    <div class="stat-item">
                        <span>${className.toUpperCase()}</span>
                        <span class="${itemClass}">${count} Detected</span>
                    </div>
                `;
            }

            if (Object.keys(data.stats).length === 0) {
                statsBox.innerHTML = '<p>No objects detected.</p>';
            }

        } catch (error) {
            console.error('Error:', error);
            loader.innerHTML = 'Error communicating with AI server.';
        }
    });
});