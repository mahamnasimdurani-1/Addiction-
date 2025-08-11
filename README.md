Social Media Addiction Prediction App
A simple Streamlit web application that predicts the likelihood of social media addiction based on user input such as age, gender, and other behavioral factors.

Live Demo: https://pgvgou4yzfmfuupowx3hdn.streamlit.app/

🚀 Features
User-friendly interface built with Streamlit

Real-time prediction using a trained Machine Learning model (.pkl file)

Supports multiple demographic and behavioral input fields

Instant results with a probability score or prediction label

📂 Project Structure
bash
Copy
Edit
.
├── social_media_model.pkl     # Trained ML model
├── app.py                     # Streamlit application script
├── requirements.txt           # Python dependencies
bash
Copy
Edit
git clone https://github.com/your-username/social-media-addiction-predictor.git
cd social-media-addiction-predictor
2️⃣ Install dependencies
bash
Copy
Edit
pip install -r requirements.txt
3️⃣ Run the Streamlit app
bash
Copy
Edit
streamlit run app.py
🧠 Model Information
Algorithm: (e.g., RandomForestClassifier, LogisticRegression — update as per your model)

Training Data: Collected survey responses on social media usage patterns

Target Variable: Likelihood of being addicted to social media

📌 Example Inputs
Field	Example Value
Age	21
Gender	Male
Hours/day on Social Media	5

🔗 Deployment
The app is deployed using Streamlit Cloud:
https://pgvgou4yzfmfuupowx3hdn.streamlit.app/
