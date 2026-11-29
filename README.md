# PSEB ML Regressor

A Machine Learning web application that predicts salary based on years of professional experience. Built using Python, Scikit-learn, and Streamlit, and packaged with Docker for easy deployment.

![PSEB ML Regressor](image.png)

## Features

- Predict salary based on years of experience.
- Interactive web interface using Streamlit.
- Pre-trained Machine Learning regression model.
- Docker support for containerized deployment.

## Tech Stack

- Python 3.12
- Streamlit
- Scikit-learn
- NumPy
- Pandas
- Docker

## Project Structure

```text
PSEB-ML-Regressor/
│
├── app.py
├── model.pkl
├── model.ipynb
├── image.png
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── .gitignore
```

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/laiba-irshad/PSEB-ML-Regressor.git
```

**2. Navigate to the project directory**

```bash
cd PSEB-ML-Regressor
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the environment (Windows)**

```bash
.venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## Run with Docker

**1. Build the Docker image**

```bash
docker build -t pseb-ml-regressor .
```

**2. Run the container**

```bash
docker run -d -p 8501:8501 --name pseb-ml-regressor-app pseb-ml-regressor
```

Open `http://localhost:8501` in your browser.

## Docker Hub

The Docker image is available here:

[laibairshad/pseb-ml-regressor](https://hub.docker.com/r/laibairshad/pseb-ml-regressor)

Pull the image:

```bash
docker pull laibairshad/pseb-ml-regressor:latest
```

## Acknowledgement

Special thanks to **Sagar Chhabriya** for providing the original project and guidance.

This project was further configured, Dockerized, and uploaded to my GitHub portfolio as part of my learning journey.

## Author

**Laiba Irshad**

- GitHub: [laiba-irshad](https://github.com/laiba-irshad)

---

*Developed as a Machine Learning and Docker practice project.*
