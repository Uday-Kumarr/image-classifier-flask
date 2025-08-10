// static/script.js

document.getElementById('imageUpload').addEventListener('change', function(event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();

        reader.onload = function(e) {
            const preview = document.getElementById('imagePreview');
            preview.innerHTML = `<img src="${e.target.result}" alt="Image preview"/>`;
        }

        reader.readAsDataURL(file);

        // Clear previous result and show loader
        const resultDiv = document.getElementById('result');
        const loader = document.getElementById('loader');
        resultDiv.innerHTML = '';
        loader.style.display = 'block';

        // Create FormData object to send the file
        const formData = new FormData();
        formData.append('file', file);

        // Send the file to the server
        fetch('/predict', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            loader.style.display = 'none'; // Hide loader
            if (data.error) {
                resultDiv.innerHTML = `Error: ${data.error}`;
                resultDiv.style.color = 'red';
            } else {
                resultDiv.innerHTML = `Prediction: <strong>${data.prediction}</strong> <br> Confidence: ${data.confidence}`;
                resultDiv.style.color = '#28a745';
            }
        })
        .catch(error => {
            loader.style.display = 'none'; // Hide loader
            resultDiv.innerHTML = `Error: Could not connect to the server.`;
            resultDiv.style.color = 'red';
            console.error('Error:', error);
        });
    }
});