📘 AI Educational Content Refiner

Refine educational content using AI to improve clarity, correctness, and grade-level suitability.

This project is designed as a product-style web application that uses OpenAI’s GPT models to enhance explanations, making them easier to understand for students. It is perfect for Ed-Tech platforms like Acadally.

🌟 Features

🧠 AI-Powered Content Refinement: Uses GPT-4o-mini to refine any educational explanation.

🎯 Grade-Level Adaptation: Refines content according to the student’s grade.

✏️ Friendly UI: Professional layout with colored cards, emojis, and sidebar inputs.

📚 Ed-Tech Ready: Optimized for teachers, students, and content creators.

⚡ Fast & Lightweight: Built using Python & Streamlit for quick prototyping.

🔒 Secure API Key Handling: Uses .env file to safely store OpenAI API key.

🖥 Technology Stack

Frontend: Streamlit

Backend: OpenAI API (GPT-4o-mini)

Language: Python 3.x

Libraries:

streamlit for UI

openai for GPT integration

python-dotenv for environment variables

🚀 Project Structure
ai-content-refiner/
│
├─ web_app.py          # Main Streamlit application
├─ prompt.txt          # Prompt template for content refinement
├─ .env                # Environment variables (API key)
├─ requirements.txt    # Python dependencies
└─ README.md           # Project documentation

⚙️ Setup & Installation
1️⃣ Clone the repository
git clone <your-repo-link>
cd ai-content-refiner

2️⃣ Create a virtual environment (Recommended)
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
# OR for Windows
# venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt
# If requirements.txt is not present, run:
pip install streamlit openai python-dotenv

4️⃣ Add your OpenAI API key

Create a .env file in the project root:

OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx


⚠️ Do not share this key publicly or push to GitHub.

🏃 Run the Project
streamlit run web_app.py


Open your browser at: http://localhost:8501

Fill in Topic, Grade Level, and Paste an explanation

Click “✨ Refine Content ✨”

View improved content in the output card

📄 Example Inputs

Topic: Photosynthesis
Grade Level: 7
Explanation:

Photosynthesis is a biochemical process in which autotrophic organisms utilize solar radiation to synthesize glucose from carbon dioxide and water.


Expected Output:

Simplified vocabulary

Clear explanation for grade 7

Step-by-step learning flow

Example or analogy

🎨 Frontend Highlights

Professional card layout for input and output

Colored input box for easy typing

Sidebar for topic & grade inputs

Emojis for better UX: 📚✨🤖💡

Footer with project credits

⚡ Key Learning Outcomes

Prompt engineering & LLM output optimization

Building professional Ed-Tech AI tools

Handling OpenAI API securely

Designing product-grade Streamlit interfaces

Preparing portfolio-ready projects for internships

📂 Deployment

This project can be deployed online using:

Streamlit Cloud

Heroku / Render

Any Python hosting environment





👩‍💻 Author

Yashika Sridhar

Email: yashikaedify@gmail.com

GitHub: https://github.com/yashika28062006

LinkedIn: https://www.linkedin.com/in/yashika-sridhar-922440361/