// ========== QUIZ DATABASE ==========
const quizData = {
    science: { name: "Science", icon: "fa-flask", desc: "Test your knowledge of scientific principles", questions: [
        { question: "What is the chemical symbol for gold?", options: ["Go", "Gd", "Au", "Ag"], answer: 2 },
        { question: "Which planet is known as the Red Planet?", options: ["Venus", "Mars", "Jupiter", "Saturn"], answer: 1 },
        { question: "What is the hardest natural substance on Earth?", options: ["Gold", "Iron", "Diamond", "Platinum"], answer: 2 },
        { question: "Which gas do plants absorb from the atmosphere?", options: ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], answer: 2 },
        { question: "What is the speed of light?", options: ["300,000 km/s", "150,000 km/s", "500,000 km/s", "1,000,000 km/s"], answer: 0 },
        { question: "Which element has the atomic number 1?", options: ["Helium", "Oxygen", "Hydrogen", "Lithium"], answer: 2 },
        { question: "What is the main gas found in the air we breathe?", options: ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"], answer: 2 },
        { question: "How many bones are in the adult human body?", options: ["206", "196", "216", "226"], answer: 0 },
        { question: "Which blood type is known as the universal donor?", options: ["A", "B", "AB", "O"], answer: 3 },
        { question: "What is the largest organ in the human body?", options: ["Liver", "Brain", "Skin", "Heart"], answer: 2 }
    ]},
    mathmetic: { name: "Mathematics", icon: "fa-calculator", desc: "Challenge your math knowledge", questions: [
        { question: "What is the value of 7 × 8?", options: ["54", "56", "58", "64"], answer: 1 },
        { question: "What is the square root of 144?", options: ["10", "11", "12", "14"], answer: 2 },
        { question: "Solve: 15 + 6 ÷ 3", options: ["7", "11", "17", "21"], answer: 2 },
        { question: "What is the value of π (approx)?", options: ["2.14", "3.14", "4.13", "3.41"], answer: 1 },
        { question: "What is 20% of 150?", options: ["25", "30", "35", "40"], answer: 1 },
        { question: "What is the perimeter of a square with side 5 cm?", options: ["10 cm", "15 cm", "20 cm", "25 cm"], answer: 2 },
        { question: "Solve: 9²", options: ["18", "72", "81", "99"], answer: 2 },
        { question: "What is the value of 100 ÷ 4?", options: ["20", "25", "30", "40"], answer: 1 },
        { question: "If x = 5, what is 2x + 3?", options: ["10", "11", "12", "13"], answer: 3 },
        { question: "What is the area of a rectangle (length=8, width=3)?", options: ["24", "11", "16", "20"], answer: 0 }
    ]},
    history: { name: "History", icon: "fa-landmark", desc: "Explore historical events", questions: [
        { question: "In which year did World War II end?", options: ["1943", "1944", "1945", "1946"], answer: 2 },
        { question: "Who was the first President of the United States?", options: ["Thomas Jefferson", "John Adams", "George Washington", "Abraham Lincoln"], answer: 2 },
        { question: "Which ancient civilization built the Machu Picchu?", options: ["Aztec", "Maya", "Inca", "Egyptian"], answer: 2 },
        { question: "Who discovered penicillin?", options: ["Marie Curie", "Alexander Fleming", "Louis Pasteur", "Albert Einstein"], answer: 1 },
        { question: "Which year did the Titanic sink?", options: ["1910", "1912", "1914", "1916"], answer: 1 },
        { question: "Who painted the Mona Lisa?", options: ["Vincent van Gogh", "Pablo Picasso", "Leonardo da Vinci", "Michelangelo"], answer: 2 },
        { question: "Which empire was ruled by Genghis Khan?", options: ["Roman", "Ottoman", "Mongol", "Persian"], answer: 2 },
        { question: "When did the French Revolution begin?", options: ["1776", "1789", "1799", "1804"], answer: 1 },
        { question: "Who was the first woman to win a Nobel Prize?", options: ["Rosalind Franklin", "Marie Curie", "Dorothy Hodgkin", "Barbara McClintock"], answer: 1 },
        { question: "Which country gifted the Statue of Liberty to the United States?", options: ["England", "Spain", "France", "Italy"], answer: 2 }
    ]},
    geography: { name: "Geography", icon: "fa-globe-americas", desc: "Test your world geography", questions: [
        { question: "What is the longest river in the world?", options: ["Amazon", "Nile", "Yangtze", "Mississippi"], answer: 1 },
        { question: "Which country has the largest population?", options: ["India", "United States", "China", "Indonesia"], answer: 2 },
        { question: "What is the capital of Australia?", options: ["Sydney", "Melbourne", "Canberra", "Perth"], answer: 2 },
        { question: "Which is the largest desert in the world?", options: ["Sahara", "Arabian", "Gobi", "Antarctic"], answer: 3 },
        { question: "How many continents are there?", options: ["5", "6", "7", "8"], answer: 2 },
        { question: "Which ocean is the largest?", options: ["Atlantic", "Indian", "Arctic", "Pacific"], answer: 3 },
        { question: "What is the smallest country in the world?", options: ["Monaco", "Vatican City", "San Marino", "Liechtenstein"], answer: 1 },
        { question: "Which mountain is the highest in the world?", options: ["K2", "Kangchenjunga", "Mount Everest", "Lhotse"], answer: 2 },
        { question: "Which country is known as the Land of the Rising Sun?", options: ["China", "Thailand", "Japan", "South Korea"], answer: 2 },
        { question: "What is the capital of Canada?", options: ["Toronto", "Vancouver", "Montreal", "Ottawa"], answer: 3 }
    ]},
    sports: { name: "Sports", icon: "fa-futbol", desc: "Challenge your sports knowledge", questions: [
        { question: "Which country won the FIFA World Cup in 2018?", options: ["Germany", "Brazil", "France", "Argentina"], answer: 2 },
        { question: "How many players are on a basketball team?", options: ["5", "6", "7", "8"], answer: 0 },
        { question: "In which sport would you perform a slam dunk?", options: ["Tennis", "Basketball", "Soccer", "Golf"], answer: 1 },
        { question: "Which country hosted the 2016 Summer Olympics?", options: ["China", "Brazil", "England", "Japan"], answer: 1 },
        { question: "What is the national sport of Japan?", options: ["Karate", "Sumo Wrestling", "Judo", "Baseball"], answer: 1 },
        { question: "Which tennis player has won the most Grand Slam titles?", options: ["Roger Federer", "Rafael Nadal", "Novak Djokovic", "Margaret Court"], answer: 3 },
        { question: "In baseball, how many strikes result in an out?", options: ["1", "2", "3", "4"], answer: 2 },
        { question: "Which sport uses terms like 'birdie' and 'eagle'?", options: ["Tennis", "Cricket", "Golf", "Badminton"], answer: 2 },
        { question: "How long is a marathon in kilometers?", options: ["26.2", "30.5", "42.195", "50"], answer: 2 },
        { question: "Which country invented cricket?", options: ["Australia", "India", "England", "South Africa"], answer: 2 }
    ]}
};

// ========== PROFILE SYSTEM ==========
let currentUser = null;
let activeTopicKey = '';
let currentQuestions = [];
let currentIndex = 0;
let userAnswers = [];

function loadProfile(phone) {
    let store = JSON.parse(localStorage.getItem('littleBoyProfilesFinal')) || {};
    if(!store[phone]) {
        store[phone] = { phone, name: "Little Scholar", totalPoints: 0, quizzesTaken: 0, totalCorrectAnswers: 0, totalAttempted: 0, history: [], rank: "🌱 Rookie" };
        localStorage.setItem('littleBoyProfilesFinal', JSON.stringify(store));
    }
    return store[phone];
}

function updateAndSaveProfile(profile, topicKey, finalScore, totalQ, correctCount) {
    profile.totalPoints += finalScore * 10;
    profile.quizzesTaken += 1;
    profile.totalCorrectAnswers += correctCount;
    profile.totalAttempted += totalQ;
    profile.history.unshift({ topic: quizData[topicKey].name, score: finalScore, total: totalQ, date: new Date().toLocaleString(), correct: correctCount });
    if(profile.totalPoints >= 500) profile.rank = "🏆 Grand Master";
    else if(profile.totalPoints >= 280) profile.rank = "🥇 Gold Legend";
    else if(profile.totalPoints >= 130) profile.rank = "🥈 Silver Challenger";
    else if(profile.totalPoints >= 40) profile.rank = "🥉 Bronze Scholar";
    else profile.rank = "🌱 Rookie";
    let all = JSON.parse(localStorage.getItem('littleBoyProfilesFinal'));
    all[profile.phone] = profile;
    localStorage.setItem('littleBoyProfilesFinal', JSON.stringify(all));
    return profile;
}

function renderSidebar(profile) {
    document.getElementById('sidebarUserName').innerHTML = `<i class="fas fa-user"></i> ${profile.name}`;
    document.getElementById('sidebarPhone').innerHTML = `${profile.phone}`;
    let acc = profile.totalAttempted ? ((profile.totalCorrectAnswers / profile.totalAttempted)*100).toFixed(1) : 0;
    document.getElementById('sidebarAccuracy').innerHTML = `Accuracy: ${acc}%`;
    document.getElementById('sidebarPoints').innerHTML = `Total Points: ${profile.totalPoints}`;
    document.getElementById('sidebarRank').innerHTML = `Rank: ${profile.rank}`;
    document.getElementById('sidebarTotalCorrect').innerHTML = `✅ Total Correct: ${profile.totalCorrectAnswers}`;
    
    const historyList = document.getElementById('historyListSidebar');
    historyList.innerHTML = '';
    if(profile.history.length === 0) {
        historyList.innerHTML = `<div style="text-align:center; opacity:0.7;">No attempts yet</div>`;
    } else {
        profile.history.slice(0, 5).forEach(item => {
            historyList.innerHTML += `<div class="history-item">
                <strong>${item.topic}</strong> - ${item.score}/${item.total} <br>
                <small>${item.date}</small>
            </div>`;
        });
    }
}

// ========== EVENT LISTENERS & LOGIC ==========
document.addEventListener('DOMContentLoaded', () => {
    // Welcome screen timeout
    setTimeout(() => {
        const welcome = document.getElementById('welcomeScreen');
        const login = document.getElementById('loginScreen');
        if (welcome) welcome.style.display = 'none';
        if (login) login.style.display = 'block';
    }, 2000);

    // Sidebar interactions
    document.getElementById('threeDotMenuBtn').addEventListener('click', () => {
        document.getElementById('sidebar').classList.add('open');
    });

    document.getElementById('closeSidebarBtn').addEventListener('click', () => {
        document.getElementById('sidebar').classList.remove('open');
    });

    // Login Form logic (using the ID "loginForm")
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const phone = document.getElementById('phone').value;
            const password = document.getElementById('password').value;
            
            if(phone === '1' && password === '1') {
                currentUser = loadProfile(phone);
                document.getElementById('loginScreen').style.display = 'none';
                document.getElementById('mainAppArea').style.display = 'block';
                document.getElementById('topMenuBar').style.display = 'flex';
                renderSidebar(currentUser);
                renderTopics();
            } else {
                document.getElementById('errorMessage').style.display = 'block';
            }
        });
    }

    // Initialize logic continues here...
    // (Ensure to add remaining event listeners for quiz navigation, etc.)
});

function renderTopics() {
    const grid = document.getElementById('topicsGrid');
    grid.innerHTML = '';
    for (let key in quizData) {
        const topic = quizData[key];
        const card = document.createElement('div');
        card.className = 'topic-card';
        card.innerHTML = `
            <i class="fas ${topic.icon} topic-icon"></i>
            <h3 class="topic-name">${topic.name}</h3>
            <p class="topic-desc">${topic.desc}</p>
        `;
        card.onclick = () => startQuiz(key);
        grid.appendChild(card);
    }
}

function startQuiz(key) {
    activeTopicKey = key;
    currentQuestions = [...quizData[key].questions].sort(() => Math.random() - 0.5).slice(0, 10);
    currentIndex = 0;
    userAnswers = new Array(10).fill(null);
    
    document.getElementById('topicsScreen').style.display = 'none';
    document.getElementById('quizScreen').style.display = 'block';
    document.getElementById('backButtonContainer').style.display = 'block';
    showQuestion();
}

function showQuestion() {
    const q = currentQuestions[currentIndex];
    document.getElementById('currentQuestion').innerText = currentIndex + 1;
    document.getElementById('questionText').innerText = q.question;
    
    const container = document.getElementById('optionsContainer');
    container.innerHTML = '';
    q.options.forEach((opt, idx) => {
        const div = document.createElement('div');
        div.className = 'option' + (userAnswers[currentIndex] === idx ? ' selected' : '');
        div.innerText = opt;
        div.onclick = () => selectOption(idx);
        container.appendChild(div);
    });

    document.getElementById('prevBtn').disabled = currentIndex === 0;
    document.getElementById('nextBtn').innerText = currentIndex === 9 ? 'Finish' : 'Next';
}

function selectOption(idx) {
    userAnswers[currentIndex] = idx;
    showQuestion();
}

document.getElementById('nextBtn').onclick = () => {
    if(currentIndex < 9) {
        currentIndex++;
        showQuestion();
    } else {
        finishQuiz();
    }
};

document.getElementById('prevBtn').onclick = () => {
    if(currentIndex > 0) {
        currentIndex--;
        showQuestion();
    }
};

function finishQuiz() {
    let correct = 0;
    userAnswers.forEach((ans, idx) => {
        if(ans === currentQuestions[idx].answer) correct++;
    });

    currentUser = updateAndSaveProfile(currentUser, activeTopicKey, correct, 10, correct);
    renderSidebar(currentUser);

    document.getElementById('quizScreen').style.display = 'none';
    document.getElementById('resultsScreen').style.display = 'block';
    document.getElementById('finalScore').innerText = `${correct}/10`;
    document.getElementById('resultsMessage').innerText = correct >= 7 ? "Excellent Work!" : "Keep Practicing!";
}

document.getElementById('retryBtn').onclick = () => {
    document.getElementById('resultsScreen').style.display = 'none';
    startQuiz(activeTopicKey);
};

document.getElementById('newTopicBtn').onclick = () => {
    document.getElementById('resultsScreen').style.display = 'none';
    document.getElementById('backButtonContainer').style.display = 'none';
    document.getElementById('topicsScreen').style.display = 'block';
};

document.getElementById('backToHomeBtn').onclick = () => {
    document.getElementById('quizScreen').style.display = 'none';
    document.getElementById('backButtonContainer').style.display = 'none';
    document.getElementById('topicsScreen').style.display = 'block';
};

document.getElementById('sidebarLogoutBtn').onclick = () => {
    location.reload();
};