document.getElementById('profileForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Show loader and hide old results
    const resultsContainer = document.getElementById('recommendations-container');
    const loader = document.getElementById('loader');
    const list = document.getElementById('recommendations-list');
    
    resultsContainer.style.display = 'block';
    list.innerHTML = '';
    loader.style.display = 'block';

    // Gather data
    const formData = {
        age: parseInt(document.getElementById('age').value),
        weight: parseInt(document.getElementById('weight').value),
        height: parseInt(document.getElementById('height').value),
        diabetes: document.getElementById('diabetes').checked ? 1 : 0,
        bp: document.getElementById('bp').checked ? 1 : 0,
        activity_level: parseInt(document.getElementById('activity_level').value),
        time_of_day: parseInt(document.getElementById('time_of_day').value)
    };

    try {
        const response = await fetch('/api/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });

        const data = await response.json();
        
        loader.style.display = 'none';

        if (!response.ok) {
            list.innerHTML = `<p style="color: #ef4444;">Error: ${data.error || data.message}</p>`;
            return;
        }

        if (data.recommendations && data.recommendations.length > 0) {
            renderRecommendations(data.recommendations);
            updateDashboard(data.recommendations);
        } else {
            list.innerHTML = `<p>No suitable recommendations found for your profile.</p>`;
        }

    } catch (error) {
        loader.style.display = 'none';
        list.innerHTML = `<p style="color: #ef4444;">Failed to connect to the recommendation engine.</p>`;
        console.error(error);
    }
});

function renderRecommendations(recs) {
    const list = document.getElementById('recommendations-list');
    list.innerHTML = '';

    recs.forEach((rec, index) => {
        // Stagger animation delay
        const delay = index * 0.1;
        
        const item = document.createElement('div');
        item.className = 'recommendation-item';
        item.style.animationDelay = `${delay}s`;
        
        item.innerHTML = `
            <div class="food-header">
                <div class="food-name">${rec.food_item}</div>
                <div class="confidence">${rec.confidence}% Match</div>
            </div>
            <div class="food-stats">
                <div class="stat">Calories: <span>${rec.calories} kcal</span></div>
                <div class="stat">Protein: <span>${rec.protein}g</span></div>
                <div class="stat">Sugar: <span>${rec.sugar}g</span></div>
            </div>
            <div class="feedback-actions">
                <button class="btn-icon accept" onclick="sendFeedback('${rec.food_item}', 'accept')" title="I ate this">✓</button>
                <button class="btn-icon reject" onclick="sendFeedback('${rec.food_item}', 'reject')" title="Not interested">✕</button>
            </div>
        `;
        list.appendChild(item);
    });
}

function updateDashboard(recs) {
    // Just sum up the top recommendation for demo dashboard purposes
    if(recs.length > 0) {
        const topRec = recs[0];
        document.getElementById('stat-calories').innerText = topRec.calories;
        document.getElementById('stat-protein').innerText = topRec.protein + 'g';
        document.getElementById('stat-sugar').innerText = topRec.sugar + 'g';
    }
}

async function sendFeedback(foodItem, action) {
    try {
        await fetch('/api/feedback', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ food_item: foodItem, action: action })
        });
        
        // Visual feedback
        alert(action === 'accept' ? 'Great choice! Tracked.' : 'Got it. We will improve our recommendations.');
    } catch (error) {
        console.error('Feedback failed:', error);
    }
}
