        // --- Client-Side JavaScript ---
        const userInput = document.getElementById('userInput');
        const aiOutput = document.getElementById('aiOutput');
        const loading = document.getElementById('loading');
        
        // **IMPORTANT**: This must match the port your Python server is running on
        const BACKEND_URL = 'http://127.0.0.1:5000/generate-content';

        userInput.addEventListener('keydown', async (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault(); // Prevent default Enter behavior
                
                const prompt = userInput.value.trim();
                if (!prompt) {
                    alert("Please enter a prompt.");
                    return;
                }

            aiOutput.innerHTML = '';
            loading.classList.add('active');

            try {
                // 1. Send the user's prompt to your Python backend
                const response = await fetch(BACKEND_URL, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    // Send the prompt as a JSON object
                    body: JSON.stringify({ prompt: prompt }) 
                });

                // Check for HTTP errors
                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }

                // 2. Get the response data from the backend
                const data = await response.json();

                // 3. Display the AI's response
                if (data.success) {
                    aiOutput.innerText = data.ai_response;
                } else {
                    aiOutput.innerText = `Error from server: ${data.error}`;
                }

            } catch (error) {
                console.error('Fetch error:', error);
                aiOutput.innerText = `Could not connect to the backend. Is your server running? Details: ${error.message}`;
            } finally {
                // Hide the loading indicator
                loading.classList.remove('active');
            }
          }
        });