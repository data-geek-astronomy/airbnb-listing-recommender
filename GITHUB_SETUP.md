# GitHub Setup Guide

## Creating a New GitHub Repository

### Step 1: Create Repository on GitHub
1. Go to [GitHub.com](https://github.com)
2. Click **New** (top left, under your profile)
3. Fill in:
   - **Repository name:** `airbnb-listing-recommender`
   - **Description:** "ML-powered personalized listing recommendations for Airbnb with XGBoost ranking model, A/B testing framework, and Streamlit dashboard"
   - **Public** (to showcase to recruiters)
   - **Add a README** - uncheck (we have one)
   - **Add .gitignore** - uncheck (we have one)
4. Click **Create Repository**

### Step 2: Initialize Git Locally

```bash
cd airbnb-listing-recommender

# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: ML listing recommendation engine with Streamlit dashboard"
```

### Step 3: Connect to GitHub

```bash
# Add remote repository (replace YOUR_USERNAME and REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/airbnb-listing-recommender.git

# Verify remote
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 4: Verify on GitHub
1. Go to your repository URL: `https://github.com/YOUR_USERNAME/airbnb-listing-recommender`
2. Confirm all files are there
3. README should render automatically

---

## Making Your Repository Stand Out

### 1. Add Repository Topics
Go to Settings → About → Topics, add:
- `machine-learning`
- `airbnb`
- `xgboost`
- `recommendation-system`
- `streamlit`
- `a-b-testing`
- `data-science`

### 2. Create GitHub Badges
Add these to the top of README.md for more visual appeal:

```markdown
[![Python](https://img.shields.io/badge/Python-3.8+-blue)](https://www.python.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-2.0+-orange)](https://xgboost.readthedocs.io/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.27+-red)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
```

### 3. Add a License
1. Go to Settings → License
2. Select "MIT License"
3. Create LICENSE file automatically

Or create manually:

```bash
cat > LICENSE << 'EOF'
MIT License

Copyright (c) 2026 AK

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
EOF

git add LICENSE
git commit -m "Add MIT License"
git push
```

---

## Optimizing for Recruiters

### 1. Create a Demo Video (Optional but Impactful)

```bash
# Record Streamlit app usage
# Then upload as a GIF to GitHub
# Tools: ScreenFlow (Mac), Camtasia, or FFmpeg

# Convert video to GIF (example)
ffmpeg -i demo.mov -vf "fps=10,scale=800:-1:flags=lanczos" demo.gif
```

Add to README:
```markdown
## Demo

![Streamlit Dashboard Demo](./assets/demo.gif)
```

### 2. Create a `GETTING_STARTED.md`

```bash
cat > GETTING_STARTED.md << 'EOF'
# Getting Started

## Quick Setup (5 minutes)

### Prerequisites
- Python 3.8+
- pip

### Installation

1. Clone the repository:
```
git clone https://github.com/YOUR_USERNAME/airbnb-listing-recommender.git
cd airbnb-listing-recommender
```

2. Create virtual environment:
```
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```
pip install -r requirements.txt
```

4. Run the app:
```
streamlit run app.py
```

5. Open browser to http://localhost:8501

## Try These First
- **Overview Tab:** Business context and metrics
- **Data Exploration:** Visualize Airbnb data patterns
- **Model Performance:** See XGBoost evaluation
- **Live Recommendations:** Get personalized listings for a guest
- **A/B Testing:** Simulate test results
- **Business Impact:** ROI projections

## Troubleshooting
- Python not found? Check your PATH or use python3
- Streamlit port busy? Use `streamlit run app.py --server.port 8502`
EOF

git add GETTING_STARTED.md
git commit -m "Add getting started guide"
git push
```

### 3. Create Issues to Show You're "Maintaining" It

```bash
# Create a project board on GitHub
# Add issues like:
# - "Add deep learning models (neural networks)"
# - "Integrate collaborative filtering"
# - "Add real-time feature computation"
```

---

## GitHub Profile Optimization

### 1. Showcase This Repo
- Pin this repository to your profile (click star ⭐ then three dots)
- Include in your GitHub bio or portfolio

### 2. Write a Good Commit History
```bash
# Make meaningful commits
git commit -m "feat: Add XGBoost ranking model"
git commit -m "feat: Implement A/B testing framework"
git commit -m "docs: Add comprehensive README with business metrics"
git commit -m "refactor: Modularize feature engineering pipeline"
```

### 3. Add Releases
```bash
# Tag a release
git tag -a v1.0.0 -m "Initial release: ML recommendation engine"
git push origin v1.0.0
```

Go to GitHub → Releases → Create Release from tag

---

## Recruiters Will Notice

✅ **Code Quality**
- Well-organized structure
- Clear documentation
- Type hints and docstrings

✅ **Real-World Problem Solving**
- Business context (ROI, metrics)
- A/B testing framework
- Production-ready code

✅ **Completeness**
- Full ML pipeline end-to-end
- Interactive dashboard
- Comprehensive README

✅ **Professionalism**
- Proper Git history
- License
- Topics/Tags
- Badges

---

## Sharing Your Project

### With Recruiters
1. **LinkedIn:** "Built an ML recommendation engine for Airbnb listings using XGBoost, feature engineering, and A/B testing framework. Check it out: [GitHub link]"

2. **Resume:** "Developed ML-powered listing recommendation system achieving 20% conversion lift with XGBoost ranking model, statistical A/B testing, and Streamlit dashboard."

3. **Portfolio Website:** Embed a screenshot or demo

### Social Media
- Tweet about your project
- Share insights from the A/B testing
- Highlight the ROI calculations

---

## Update Instructions

When you make improvements:

```bash
# Make changes
# git add modified files
git commit -m "improvement: [what you improved]"
git push origin main
```

---

## Next Steps

1. ✅ Create GitHub repository
2. ✅ Push code
3. ✅ Add topics and badges
4. ✅ Share with your network
5. ⏳ Get recruited! 🚀

---

**Questions?** Check GitHub documentation: https://docs.github.com
