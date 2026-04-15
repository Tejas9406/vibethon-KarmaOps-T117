from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import ASCENDING, DESCENDING
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.environ.get("MONGO_URI")
DB_NAME = os.environ.get("DB_NAME", "aiml_platform")

client: AsyncIOMotorClient = None
db = None


async def connect_to_mongo():
    global client, db
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[DB_NAME]
    # Create indexes
    await db.users.create_index([("email", ASCENDING)], unique=True)
    await db.progress.create_index([("user_id", ASCENDING), ("module_id", ASCENDING)])
    await db.leaderboard.create_index([("total_score", DESCENDING)])
    print("✅ Connected to MongoDB Atlas")


async def close_mongo_connection():
    global client
    if client:
        client.close()
        print("🔌 MongoDB connection closed")


def get_db():
    return db


async def seed_modules():
    """Seed learning modules into MongoDB if not already present."""
    existing = await db.modules.count_documents({})
    if existing >= 6:
        print("📚 Modules already seeded")
        return

    modules = [
        {
            "_id": "m1",
            "title": "Introduction to Artificial Intelligence",
            "slug": "intro-to-ai",
            "description": "Explore the foundations of AI — what it is, how it evolved, and why it matters in today's world.",
            "level": "beginner",
            "order": 1,
            "duration": 15,
            "icon": "Brain",
            "color": "indigo",
            "quiz_topic": "Introduction to Artificial Intelligence and Machine Learning fundamentals",
            "content": {
                "sections": [
                    {
                        "title": "What is Artificial Intelligence?",
                        "body": "Artificial Intelligence (AI) refers to the simulation of human intelligence in machines programmed to think, learn, and solve problems. AI systems are designed to perform tasks that typically require human intelligence such as visual perception, speech recognition, decision-making, and language understanding.\n\nAI is broadly categorized into two types: Narrow AI (ANI) — which is designed for specific tasks like image recognition or playing chess — and General AI (AGI) — a theoretical form of intelligence capable of performing any intellectual task a human can do.",
                        "example": "Examples of AI in daily life:\n• Google Search — understands natural language queries\n• Netflix Recommendations — predicts what you want to watch\n• Spam Filters — classifies emails automatically\n• Face Recognition — unlocks your phone",
                        "code": None
                    },
                    {
                        "title": "Machine Learning vs Traditional Programming",
                        "body": "In traditional programming, a developer explicitly codes rules: IF (condition) THEN (action). The program follows fixed instructions.\n\nIn Machine Learning (ML), the system learns rules by itself from data. You feed it examples, and it figures out the patterns. This is revolutionary because some problems are too complex to manually code rules for — like recognizing a face or translating a language.",
                        "example": "Traditional: IF email contains 'win a prize' AND 'click here' THEN mark as SPAM\n\nML Approach: Show the model 10,000 spam and non-spam emails. It learns the patterns itself and generalizes to new emails.",
                        "code": "# Traditional approach\ndef is_spam_traditional(email):\n    keywords = ['win', 'prize', 'click here', 'free money']\n    return any(kw in email.lower() for kw in keywords)\n\n# ML approach (conceptual)\n# model = train(spam_emails, not_spam_emails)\n# prediction = model.predict(new_email)"
                    },
                    {
                        "title": "Types of Machine Learning",
                        "body": "ML is categorized by how the algorithm learns from data:\n\n**Supervised Learning:** The algorithm learns from labeled training data. Each example has an input and a known correct output. Goal: learn a mapping function from input → output.\n\n**Unsupervised Learning:** The algorithm finds hidden patterns in unlabeled data. No correct answers provided. Goal: discover structure in data.\n\n**Reinforcement Learning:** An agent learns by interacting with an environment and receiving rewards or penalties. Goal: maximize cumulative reward.",
                        "example": "• Supervised: Predicting house prices from features (size, location, rooms)\n• Unsupervised: Grouping customers by purchasing behavior\n• Reinforcement: Training an AI to play chess by rewarding winning moves",
                        "code": "# Types of ML at a glance\n\n# SUPERVISED: Labels provided\n# X = features, y = labels\n# from sklearn.linear_model import LinearRegression\n# model = LinearRegression().fit(X_train, y_train)\n\n# UNSUPERVISED: No labels\n# from sklearn.cluster import KMeans\n# clusters = KMeans(n_clusters=3).fit(X)\n\n# REINFORCEMENT: Rewards-based\n# agent plays -> gets reward -> learns optimal policy"
                    }
                ]
            }
        },
        {
            "_id": "m2",
            "title": "Supervised Learning Deep Dive",
            "slug": "supervised-learning",
            "description": "Master the core paradigm of ML: learning from labeled examples with regression and classification.",
            "level": "beginner",
            "order": 2,
            "duration": 20,
            "icon": "Target",
            "color": "emerald",
            "quiz_topic": "Supervised Learning, Linear Regression, Classification, training and test data",
            "content": {
                "sections": [
                    {
                        "title": "Linear Regression",
                        "body": "Linear Regression predicts a continuous output value based on one or more input features. It finds the best-fit straight line through your data by minimizing the sum of squared errors between predictions and actual values.\n\nThe equation is: y = mx + b, where m is the slope (weight) and b is the intercept (bias). In multiple regression, we have multiple features: y = w1x1 + w2x2 + ... + b",
                        "example": "Predict house price based on square footage:\n• 500 sqft → $150,000\n• 1000 sqft → $220,000\n• 1500 sqft → $290,000\nThe model learns: price ≈ 140 × sqft + 80,000",
                        "code": "import numpy as np\nfrom sklearn.linear_model import LinearRegression\n\n# Training data\nX = np.array([[500], [1000], [1500], [2000]])\ny = np.array([150000, 220000, 290000, 360000])\n\n# Train model\nmodel = LinearRegression()\nmodel.fit(X, y)\n\n# Predict\nprice = model.predict([[1200]])\nprint(f'Predicted price: ${price[0]:,.0f}')\n# Output: Predicted price: $248,000"
                    },
                    {
                        "title": "Classification",
                        "body": "Classification predicts which category (class) an input belongs to. The output is discrete — a class label like 'spam/not spam', 'dog/cat', or 'positive/negative'.\n\nLogistic Regression is the simplest binary classifier. Despite the name, it's a classification algorithm that uses a sigmoid function to output probabilities between 0 and 1.\n\nThe decision boundary is where the model switches from predicting one class to another.",
                        "example": "Email classification:\n• Input: email text features (word frequencies)\n• Output: SPAM (1) or NOT SPAM (0)\n• Threshold: probability > 0.5 → SPAM",
                        "code": "from sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.metrics import accuracy_score\n\n# Simple binary classification\nX = [[1, 0], [0, 1], [1, 1], [0, 0], [1, 0.5]]\ny = [1, 0, 1, 0, 1]  # 1=spam, 0=not spam\n\nX_train, X_test, y_train, y_test = train_test_split(\n    X, y, test_size=0.2, random_state=42)\n\nmodel = LogisticRegression()\nmodel.fit(X_train, y_train)\n\npredictions = model.predict(X_test)\nprint(f'Accuracy: {accuracy_score(y_test, predictions):.2%}')"
                    },
                    {
                        "title": "Training, Validation & Testing",
                        "body": "A key practice in ML is splitting your dataset into three parts:\n\n**Training Set (70%):** The data the model learns from. The algorithm adjusts its parameters based on this data.\n\n**Validation Set (15%):** Used during training to tune hyperparameters and prevent overfitting. Model never trains on this data.\n\n**Test Set (15%):** Holdout data used only at the end to measure final model performance. Gives an unbiased estimate of real-world performance.\n\nOverfitting = model memorizes training data but fails on new data. Underfitting = model is too simple to capture patterns.",
                        "example": "Think of it like studying for an exam:\n• Training set = your textbook chapters\n• Validation set = practice tests\n• Test set = the actual exam (only taken once!)",
                        "code": "from sklearn.model_selection import train_test_split\n\n# Split into train+val and test\nX_trainval, X_test, y_trainval, y_test = train_test_split(\n    X, y, test_size=0.15, random_state=42)\n\n# Further split train and validation\nX_train, X_val, y_train, y_val = train_test_split(\n    X_trainval, y_trainval, test_size=0.176, random_state=42)\n# 0.176 of 0.85 ≈ 0.15 of total\n\nprint(f'Train: {len(X_train)}, Val: {len(X_val)}, Test: {len(X_test)}')"
                    }
                ]
            }
        },
        {
            "_id": "m3",
            "title": "Unsupervised Learning",
            "slug": "unsupervised-learning",
            "description": "Discover hidden patterns in unlabeled data using clustering, dimensionality reduction, and more.",
            "level": "beginner",
            "order": 3,
            "duration": 18,
            "icon": "Network",
            "color": "purple",
            "quiz_topic": "Unsupervised Learning, KMeans Clustering, PCA, dimensionality reduction",
            "content": {
                "sections": [
                    {
                        "title": "Clustering with K-Means",
                        "body": "K-Means clustering groups data points into K clusters based on similarity. The algorithm:\n1. Randomly initializes K centroids\n2. Assigns each point to the nearest centroid\n3. Recalculates centroids as the mean of assigned points\n4. Repeats steps 2-3 until convergence\n\nThe key challenge is choosing the right K. The 'Elbow Method' plots inertia (sum of squared distances) vs K — the optimal K is where the curve bends.",
                        "example": "Customer segmentation:\n• Cluster 1: High spenders, frequent buyers (VIPs)\n• Cluster 2: Occasional buyers, moderate spend\n• Cluster 3: Budget shoppers, infrequent purchases\nNo labels needed — the algorithm discovers these groups!",
                        "code": "from sklearn.cluster import KMeans\nimport numpy as np\n\n# Customer data: [annual_income, spending_score]\nX = np.array([[15, 39], [16, 81], [17, 6], [18, 77],\n              [19, 40], [20, 76], [21, 94], [22, 3]])\n\n# Fit K-Means with 3 clusters\nkmeans = KMeans(n_clusters=3, random_state=42, n_init=10)\nkmeans.fit(X)\n\nprint('Cluster labels:', kmeans.labels_)\nprint('Centroids:', kmeans.cluster_centers_)\n\n# Predict cluster for new customer\nnew_customer = np.array([[25, 70]])\ncluster = kmeans.predict(new_customer)\nprint(f'New customer belongs to cluster: {cluster[0]}')"
                    },
                    {
                        "title": "Principal Component Analysis (PCA)",
                        "body": "PCA is a dimensionality reduction technique that transforms high-dimensional data into fewer dimensions while preserving maximum variance. It finds new axes (principal components) that capture the most information.\n\nWhy reduce dimensions? Fewer features mean faster training, less overfitting, and easier visualization. PCA is often used as a preprocessing step before applying other ML algorithms.\n\nEach principal component is a linear combination of the original features, ordered by how much variance they explain.",
                        "example": "Imaging a dataset with 100 features. PCA might show that just 5 principal components explain 95% of the variance. You can drop the other 95 features with minimal information loss!",
                        "code": "from sklearn.decomposition import PCA\nfrom sklearn.preprocessing import StandardScaler\nimport numpy as np\n\n# High-dimensional data (10 features)\nnp.random.seed(42)\nX = np.random.randn(100, 10)\n\n# Standardize first (important for PCA!)\nscaler = StandardScaler()\nX_scaled = scaler.fit_transform(X)\n\n# Reduce to 2 dimensions\npca = PCA(n_components=2)\nX_reduced = pca.fit_transform(X_scaled)\n\nprint(f'Original shape: {X.shape}')  # (100, 10)\nprint(f'Reduced shape: {X_reduced.shape}')  # (100, 2)\nprint(f'Variance explained: {pca.explained_variance_ratio_.sum():.2%}')"
                    }
                ]
            }
        },
        {
            "_id": "m4",
            "title": "Decision Trees & Ensembles",
            "slug": "decision-trees",
            "description": "Understand how tree-based models make decisions and how ensemble methods boost accuracy dramatically.",
            "level": "intermediate",
            "order": 4,
            "duration": 22,
            "icon": "GitBranch",
            "color": "orange",
            "quiz_topic": "Decision Trees, Random Forests, Gini impurity, entropy, ensemble methods, overfitting",
            "content": {
                "sections": [
                    {
                        "title": "How Decision Trees Work",
                        "body": "A Decision Tree splits data by asking a series of true/false questions about features. At each node, it picks the feature and threshold that best separates the classes. It keeps splitting until it reaches a leaf node (a final decision).\n\nThe 'best split' is determined by impurity measures:\n• **Gini Impurity:** Measures how often a randomly chosen element would be misclassified. Ranges 0 (pure) to 0.5 (impure)\n• **Information Gain / Entropy:** Measures the reduction in uncertainty after a split",
                        "example": "Classifying an email:\n├── Does it contain 'free'? YES →\n│   └── Does it have a link? YES → SPAM\n│       No → Probably OK\n└── Does it contain 'invoice'? YES →\n    └── Known sender? NO → SPAM",
                        "code": "from sklearn.tree import DecisionTreeClassifier, export_text\nfrom sklearn.datasets import load_iris\n\n# Load dataset\niris = load_iris()\nX, y = iris.data, iris.target\n\n# Train decision tree\ntree = DecisionTreeClassifier(max_depth=3, criterion='gini')\ntree.fit(X, y)\n\n# Visualize the tree rules\nrules = export_text(tree, feature_names=iris.feature_names)\nprint(rules)\n\n# Predict\nprint('Prediction:', iris.target_names[tree.predict([[5.1, 3.5, 1.4, 0.2]])[0]])"
                    },
                    {
                        "title": "Random Forests — Ensemble Power",
                        "body": "A single decision tree overfits easily — it memorizes training data. Random Forests solve this by building many trees (100-1000) and combining their votes (bagging).\n\nEach tree is trained on a random subset of:\n1. **Data:** Bootstrap sampling — random rows with replacement\n2. **Features:** Random subset of features at each split\n\nThis diversity reduces variance without increasing bias. The final prediction is the majority vote (classification) or average (regression) across all trees.",
                        "example": "100 trees each vote on whether email is spam:\n• 73 trees say SPAM\n• 27 trees say NOT SPAM\n→ Final decision: SPAM (73% confidence)",
                        "code": "from sklearn.ensemble import RandomForestClassifier\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.metrics import classification_report\nfrom sklearn.datasets import load_breast_cancer\n\n# Load dataset\ndata = load_breast_cancer()\nX_train, X_test, y_train, y_test = train_test_split(\n    data.data, data.target, test_size=0.2, random_state=42)\n\n# Single tree vs Forest\nfrom sklearn.tree import DecisionTreeClassifier\ntree = DecisionTreeClassifier(random_state=42)\nforest = RandomForestClassifier(n_estimators=100, random_state=42)\n\ntree.fit(X_train, y_train)\nforest.fit(X_train, y_train)\n\nprint(f'Decision Tree Accuracy: {tree.score(X_test, y_test):.3f}')\nprint(f'Random Forest Accuracy: {forest.score(X_test, y_test):.3f}')"
                    }
                ]
            }
        },
        {
            "_id": "m5",
            "title": "Neural Networks & Deep Learning",
            "slug": "neural-networks",
            "description": "Dive into the architecture powering modern AI — from perceptrons to deep neural networks.",
            "level": "intermediate",
            "order": 5,
            "duration": 25,
            "icon": "Cpu",
            "color": "cyan",
            "quiz_topic": "Neural Networks, perceptrons, activation functions, backpropagation, deep learning layers",
            "content": {
                "sections": [
                    {
                        "title": "The Perceptron — Building Block of AI",
                        "body": "A perceptron (artificial neuron) mimics a biological neuron. It:\n1. Takes multiple inputs (x1, x2, ...xn)\n2. Multiplies each by a weight (w1, w2, ...wn)\n3. Sums them up: z = w1x1 + w2x2 + ... + b\n4. Passes the sum through an activation function\n5. Outputs a value (decision)\n\nActivation functions introduce non-linearity, allowing networks to learn complex patterns:\n• **ReLU:** max(0, x) — most common, fast\n• **Sigmoid:** 1/(1+e^-x) — outputs 0 to 1\n• **Softmax:** Converts to probability distribution (multi-class)",
                        "example": "A neuron predicting study success:\n• Input 1: Hours studied (weight: 0.7)\n• Input 2: Sleep hours (weight: 0.3)\n• z = 0.7×8 + 0.3×7 = 5.6 + 2.1 = 7.7\n• ReLU(7.7) = 7.7 → High chance of success!",
                        "code": "import numpy as np\n\n# Activation functions\ndef relu(x): return np.maximum(0, x)\ndef sigmoid(x): return 1 / (1 + np.exp(-x))\ndef softmax(x): e = np.exp(x - x.max()); return e / e.sum()\n\n# Single perceptron\nclass Perceptron:\n    def __init__(self, n_inputs):\n        self.weights = np.random.randn(n_inputs) * 0.1\n        self.bias = 0.0\n\n    def forward(self, x):\n        z = np.dot(self.weights, x) + self.bias\n        return relu(z)\n\n# Test\nneuron = Perceptron(2)\noutput = neuron.forward([8, 7])  # hours studied, sleep\nprint(f'Neuron output: {output:.4f}')"
                    },
                    {
                        "title": "Backpropagation & Gradient Descent",
                        "body": "Training a neural network means adjusting weights to minimize prediction error. This is done through:\n\n**Forward Pass:** Input → compute predictions → measure loss (error)\n\n**Backward Pass (Backpropagation):** Calculate how much each weight contributed to the error using the chain rule of calculus. Compute gradients.\n\n**Gradient Descent:** Update each weight by moving in the direction that reduces loss: w = w - learning_rate × gradient\n\nThe learning rate controls step size. Too high = overshoots. Too low = slow convergence. Adam optimizer adapts the learning rate automatically.",
                        "example": "Analogy: You're blindfolded on a hilly landscape trying to find the lowest valley.\n• Each step = one gradient descent update\n• Learning rate = step size\n• Gradient = the slope you're standing on\n• The valley = minimum loss!",
                        "code": "import numpy as np\n\n# Simple gradient descent demo\n# Loss function: L(w) = (w - 3)^2 (minimum at w=3)\n\nw = 10.0  # Start far from optimal\nlr = 0.1  # Learning rate\n\nprint('Gradient Descent:')\nfor step in range(10):\n    loss = (w - 3) ** 2\n    gradient = 2 * (w - 3)  # dL/dw\n    w = w - lr * gradient   # Update weight\n    print(f'Step {step+1}: w={w:.4f}, loss={loss:.4f}')\n\nprint(f'\\nConverged to w ≈ {w:.4f} (optimal: 3.0)')"
                    }
                ]
            }
        },
        {
            "_id": "m6",
            "title": "NLP & Transformers",
            "slug": "nlp-transformers",
            "description": "Explore Natural Language Processing — from tokenization to the Transformer architecture powering modern AI.",
            "level": "advanced",
            "order": 6,
            "duration": 30,
            "icon": "MessageSquare",
            "color": "rose",
            "quiz_topic": "Natural Language Processing, tokenization, word embeddings, attention mechanism, transformers, BERT GPT",
            "content": {
                "sections": [
                    {
                        "title": "Text Preprocessing & Tokenization",
                        "body": "Before any NLP model can process text, it must be converted into numbers. This pipeline involves:\n\n**Tokenization:** Split text into tokens (words, subwords, or characters). Modern models use subword tokenization (BPE - Byte Pair Encoding) to handle unknown words.\n\n**Stopword Removal:** Remove common words (the, is, at) that add noise.\n\n**Stemming/Lemmatization:** Reduce words to their root form (running → run, better → good).\n\n**Word Embeddings:** Represent words as dense vectors in high-dimensional space where similar words are close together (Word2Vec, GloVe).",
                        "example": "Sentence: 'The cats are running quickly'\n→ Tokenize: ['The', 'cats', 'are', 'running', 'quickly']\n→ Remove stopwords: ['cats', 'running', 'quickly']\n→ Lemmatize: ['cat', 'run', 'quickly']\n→ Embed: cat=[0.2,-0.1,0.8,...], run=[0.9,0.3,-0.2,...]",
                        "code": "# Text preprocessing pipeline\nimport re\nfrom collections import Counter\n\ndef preprocess(text):\n    # Lowercase\n    text = text.lower()\n    # Remove special characters\n    text = re.sub(r'[^a-z\\s]', '', text)\n    # Tokenize\n    tokens = text.split()\n    # Remove stopwords\n    stopwords = {'the', 'is', 'at', 'are', 'a', 'an', 'in', 'on'}\n    tokens = [t for t in tokens if t not in stopwords]\n    return tokens\n\ntext = 'The neural networks are learning at an incredible pace'\ntokens = preprocess(text)\nprint('Tokens:', tokens)\n\n# Word frequency\nfreq = Counter(tokens)\nprint('Frequency:', freq)"
                    },
                    {
                        "title": "The Transformer Architecture",
                        "body": "Transformers (introduced in 'Attention is All You Need', 2017) revolutionized NLP and now power GPT, BERT, and all modern LLMs.\n\n**Self-Attention Mechanism:** Allows the model to weigh the importance of each word in relation to every other word in the sequence. Example: In 'The bank by the river', attention helps 'bank' understand it's geographical, not financial.\n\n**Multi-Head Attention:** Runs attention multiple times in parallel with different learned projections, capturing different types of relationships simultaneously.\n\n**Positional Encoding:** Since transformers process all tokens simultaneously (not sequentially), position information is added via sinusoidal encodings.",
                        "example": "Sentence: 'It ate the fish because it was hungry'\n• 'it' (subject) attends strongly to 'ate'\n• Second 'it' attends strongly to first subject\nAttention figures out: 'it was hungry' refers to the animal, not the fish!",
                        "code": "# Simplified attention mechanism\nimport numpy as np\n\ndef softmax(x):\n    e = np.exp(x - x.max(axis=-1, keepdims=True))\n    return e / e.sum(axis=-1, keepdims=True)\n\ndef attention(Q, K, V):\n    \"\"\"Scaled Dot-Product Attention\"\"\"\n    d_k = Q.shape[-1]\n    # Compute attention scores\n    scores = Q @ K.T / np.sqrt(d_k)\n    # Apply softmax to get weights\n    weights = softmax(scores)\n    # Weighted sum of values\n    output = weights @ V\n    return output, weights\n\n# Example with 4-dim embeddings, 3 tokens\nnp.random.seed(42)\nQ = np.random.randn(3, 4)  # Queries\nK = np.random.randn(3, 4)  # Keys\nV = np.random.randn(3, 4)  # Values\n\nout, weights = attention(Q, K, V)\nprint('Attention weights (which tokens attend to which):')\nprint(weights.round(3))"
                    }
                ]
            }
        }
    ]

    await db.modules.delete_many({})
    await db.modules.insert_many(modules)
    print(f"✅ Seeded {len(modules)} learning modules")
