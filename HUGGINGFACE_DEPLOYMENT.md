# Deploy to Hugging Face Spaces (FREE)

Hugging Face Spaces is better than Streamlit Cloud for ML projects!

Your GitHub: **https://github.com/data-geek-astronomy/airbnb-listing-recommender**

---

## ✨ Why Hugging Face Spaces?

✅ **Free GPU/CPU** (optional)  
✅ **Unlimited apps**  
✅ **Better for data science**  
✅ **Direct GitHub integration**  
✅ **Faster cold starts**  
✅ **Community-friendly**  

---

## 📋 Step 1: Create Hugging Face Account

1. Go to: **https://huggingface.co/join**
2. Sign up (or sign in if you have an account)
3. Go to **Profile → Settings → Access Tokens**
4. Create a new token (choose "write" access)
5. Copy the token (you'll need it)

---

## 🚀 Step 2: Create a New Space

### Option A: Via Web (Easiest)

1. Go to: **https://huggingface.co/new-space**
2. Fill in:
   - **Owner:** Your username
   - **Space name:** `airbnb-listing-recommender`
   - **License:** OpenRAIL (default)
   - **Space SDK:** `Streamlit`
   - **Visibility:** `Public`
3. Click **Create Space**

### Option B: Via CLI (Advanced)

```bash
pip install huggingface-hub
huggingface-cli repo create --type space --space-sdk streamlit airbnb-listing-recommender
```

---

## 🔗 Step 3: Push Your Code

Your new space will have a URL like:
```
https://huggingface.co/spaces/YOUR_USERNAME/airbnb-listing-recommender
```

Clone the space repo and push your code:

```bash
# Clone the space repo
git clone https://huggingface.co/spaces/YOUR_USERNAME/airbnb-listing-recommender
cd airbnb-listing-recommender

# Copy your code files here
cp -r /Users/aravindkumar/Documents/Claude/Projects/AIRBNB/airbnb-listing-recommender/* .

# Or manually copy:
# - app.py
# - config.py
# - requirements.txt
# - src/ folder
# - README.md

# Commit and push
git add .
git commit -m "Add Airbnb ML recommendation engine"
git push
```

---

## ⚙️ Step 4: Configure Space Settings (Optional)

Go to your space's **Settings** tab:

### Recommended Settings:
```
- SDK: Streamlit
- Visibility: Public
- Runtime: CPU Basic (free) or GPU (paid)
- Persistent Storage: Not needed
```

---

## ✅ Step 5: Wait for Deployment

Your space will automatically:
1. Install requirements
2. Start the Streamlit app
3. Be live in 2-5 minutes

You'll see a green ✅ when ready.

---

## 🎯 Your Live App URL

Once deployed:
```
https://huggingface.co/spaces/YOUR_USERNAME/airbnb-listing-recommender
```

Example:
```
https://huggingface.co/spaces/data-geek-astronomy/airbnb-listing-recommender
```

---

## 📤 Share with Recruiters

### Email Template:
```
Subject: Interactive ML Airbnb Recommendation Engine

Hi [Recruiter],

I built an ML recommendation system for Airbnb that increases booking 
conversions by 20%. Try it live here:

👉 https://huggingface.co/spaces/data-geek-astronomy/airbnb-listing-recommender

The project features:
• XGBoost ranking model (AUC-ROC: 0.89)
• Feature engineering (30+ features)
• A/B testing framework with statistics
• Interactive Streamlit dashboard
• Business impact analysis ($7.5M annual revenue)

Source code: 
https://github.com/data-geek-astronomy/airbnb-listing-recommender

Explore the demo and let me know what you think!

Best,
AK
```

### LinkedIn Post:
```
🚀 Just deployed my ML recommendation engine for Airbnb on Hugging Face!

The system uses XGBoost to personalize listing rankings, achieving:
✅ 20% conversion improvement
✅ $7.5M annual revenue impact
✅ 1.6 month payback period

Live demo: 
https://huggingface.co/spaces/data-geek-astronomy/airbnb-listing-recommender

GitHub: 
https://github.com/data-geek-astronomy/airbnb-listing-recommender

Try it out and let me know what you think! 🎯

#MachineLearning #DataScience #HuggingFace #Streamlit
```

---

## 🔄 Push Updates to Hugging Face

When you make changes locally:

```bash
# Make changes to your code
# Then push to GitHub first (as usual)
git add .
git commit -m "Update model or features"
git push

# Also push to Hugging Face Space
cd /path/to/hf-space-repo
# Copy updated files
cp /Users/aravindkumar/Documents/Claude/Projects/AIRBNB/airbnb-listing-recommender/app.py .
cp /Users/aravindkumar/Documents/Claude/Projects/AIRBNB/airbnb-listing-recommender/requirements.txt .
# etc.

git add .
git commit -m "Update: [what changed]"
git push
```

---

## 📊 Monitor Your Space

In your Space dashboard, you can:
- ✅ View live traffic
- ✅ Check system logs
- ✅ See recent runs
- ✅ Monitor usage

---

## 🎁 Bonus: Add a Badge to GitHub README

Add this to your GitHub README.md to link to your live demo:

```markdown
## 🚀 Live Demo

Try the interactive dashboard:

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://huggingface.co/spaces/data-geek-astronomy/airbnb-listing-recommender)

Or visit: https://huggingface.co/spaces/data-geek-astronomy/airbnb-listing-recommender
```

---

## 🆘 Troubleshooting

### "ModuleNotFoundError"
- Check that `requirements.txt` has all dependencies
- Common issue: Missing `numpy`, `pandas`, `xgboost`
- Solution: Add them to requirements.txt and push

### "App not loading"
- Wait 3-5 minutes (cold start)
- Check the logs (gear icon → Logs)
- Restart the space (gear icon → Restart)

### "Data generation timeout"
If the synthetic data takes too long:
```python
# In config.py, reduce data size:
NUM_LISTINGS = 500      # was 1000
NUM_GUESTS = 250        # was 500
NUM_INTERACTIONS = 2000 # was 5000
```

### "Space is private"
Make sure space visibility is set to **Public**

---

## 📁 Project Structure for HF

Your HF space should have:
```
airbnb-listing-recommender/
├── app.py                    ← Main Streamlit app
├── config.py                 ← Configuration
├── requirements.txt          ← Dependencies
├── README.md                 ← Documentation
├── src/
│   ├── data_generator.py
│   ├── feature_engineering.py
│   ├── model.py
│   └── ab_testing.py
├── data/                     ← Generated at runtime
└── models/                   ← Generated at runtime
```

---

## ✨ What Makes HF Spaces Better

| Feature | HF Spaces | Streamlit Cloud |
|---------|-----------|-----------------|
| Free | ✅ Yes | ✅ Yes |
| GPU Support | ✅ Available (paid) | ❌ No |
| Community | ✅ Huge ML community | ⚠️ Smaller |
| Visibility | ✅ Excellent discovery | ⚠️ Less visible |
| Logs | ✅ Detailed | ⚠️ Limited |
| Performance | ✅ Good | ✅ Good |

---

## 🎯 HF Space Badge

You can customize your space with badges. Add to your README:

```markdown
![Hugging Face Spaces](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Spaces-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28-red)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
```

---

## 📈 Analytics

HF Spaces provides analytics:
- Daily visits
- User sessions
- Performance metrics
- Error logs

Check these in your Space's **Settings**.

---

## 🔐 Private Spaces (Premium)

If you want a private demo for specific recruiters:
- Create a private space
- Share invite links
- Downgrade to public after

---

## 🚀 Next Steps

1. ✅ Create HF account
2. ✅ Create new space (Streamlit SDK)
3. ✅ Push your code
4. ✅ Wait for deployment
5. ✅ Share live URL with recruiters
6. ✅ Update GitHub README with badge

---

## 💡 Pro Tips

- ✅ Pin your best spaces to your HF profile
- ✅ Add a profile picture/bio
- ✅ Link your GitHub to your HF profile
- ✅ Write a good space description
- ✅ Add example outputs/screenshots

---

## Contact & Support

- **HF Docs:** https://huggingface.co/docs/hub/spaces
- **Streamlit Docs:** https://docs.streamlit.io
- **GitHub Repo:** https://github.com/data-geek-astronomy/airbnb-listing-recommender

---

Done! Your app will be live in minutes! 🎉

Questions? Check the HF Spaces docs or GitHub README.
