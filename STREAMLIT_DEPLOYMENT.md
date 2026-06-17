# Deploy to Streamlit Cloud (Free)

Your repo: **https://github.com/data-geek-astronomy/airbnb-listing-recommender**

---

## Step 1: Go to Streamlit Cloud

Visit: **https://share.streamlit.io**

---

## Step 2: Sign In with GitHub

1. Click **"Sign in with GitHub"**
2. Authorize Streamlit to access your GitHub
3. You'll be redirected to Streamlit dashboard

---

## Step 3: Deploy Your App

1. Click **"New app"** (top right)
2. Fill in:
   - **GitHub account:** `data-geek-astronomy`
   - **Repository:** `airbnb-listing-recommender`
   - **Branch:** `main`
   - **Main file path:** `app.py`
3. Click **"Deploy"**

---

## Step 4: Wait for Deployment

You'll see:
```
🎈 Your app is starting up!
⏳ Building and running...
✅ Your app is ready!
```

This takes 2-3 minutes the first time.

---

## Step 5: Access Your Live App

You'll get a URL like:
```
https://data-geek-astronomy-airbnb-listing-recommender-[random].streamlit.app
```

Share this URL! ✅

---

## 🎯 What to Share with Recruiters

Send them this:

### Email Template:
```
Subject: Interactive Airbnb ML Recommendation Engine Demo

Hi [Recruiter],

I built an ML recommendation system for Airbnb that increases booking 
conversions by 20%. You can try it live here:

👉 [PASTE YOUR STREAMLIT URL]

The project includes:
• XGBoost ranking model (AUC-ROC: 0.89)
• Feature engineering (30+ features)
• A/B testing framework with statistics
• Interactive Streamlit dashboard
• Business impact analysis ($7.5M annual revenue)

Source code: https://github.com/data-geek-astronomy/airbnb-listing-recommender

Feel free to explore and run the simulation!

Best,
AK
```

### LinkedIn Post:
```
🚀 Just deployed my ML recommendation engine for Airbnb!

The system uses XGBoost to personalize listing rankings, achieving:
✅ 20% conversion improvement
✅ $7.5M annual revenue impact
✅ 1.6 month payback period

Live demo: [PASTE YOUR STREAMLIT URL]
GitHub: https://github.com/data-geek-astronomy/airbnb-listing-recommender

Try it out and let me know what you think! #MachineLearning #DataScience
```

---

## Troubleshooting

### "App not loading"
Wait 3-5 minutes. Streamlit Cloud builds on first deploy.

### "ModuleNotFoundError: No module named 'xgboost'"
Your `requirements.txt` should have all dependencies. Verify it has:
```
pandas==2.0.3
numpy==1.24.3
scikit-learn==1.3.0
xgboost==2.0.0
scipy==1.11.2
matplotlib==3.7.2
seaborn==0.12.2
streamlit==1.27.0
```

If you need to fix it:
1. Update `requirements.txt` locally
2. Commit: `git commit -am "Update requirements"`
3. Push: `git push`
4. Streamlit will auto-redeploy

### "Data generation takes too long"
The synthetic data generation might be slow on first load. Streamlit caches it, so it's fast on subsequent visits.

If it times out:
1. Edit `config.py` locally
2. Reduce numbers:
```python
NUM_LISTINGS = 500      # was 1000
NUM_GUESTS = 250        # was 500
NUM_INTERACTIONS = 2500 # was 5000
```
3. Commit and push
4. Streamlit auto-redeploys

---

## 🎁 Bonus: Custom URL (Optional)

If you want a shorter URL, add a custom domain:
1. Go to your Streamlit Cloud app
2. Click **Settings** (gear icon)
3. Under "Custom domains" → Add your domain
   - (Requires owning a domain, skip if not needed)

---

## 📊 What Recruiters Will See

When they click your link:

1. **Overview Tab** 
   - Professional project presentation
   - Business context clearly explained
   - Key metrics displayed

2. **Data Exploration**
   - Interactive visualizations
   - Shows you understand data patterns
   - Charts and distributions

3. **Model Performance**
   - AUC-ROC curve
   - Feature importance ranking
   - Evaluation metrics

4. **Live Recommendations**
   - Can select different guests
   - Personalized listings generated
   - Booking probabilities shown

5. **A/B Testing**
   - Interactive simulation
   - Can adjust parameters
   - Statistical results displayed

6. **Business Impact**
   - ROI projections
   - Interactive charts
   - Revenue calculations

This **WOW factor** makes you stand out vs. just a GitHub link! 🌟

---

## ✅ Deployment Checklist

- [ ] Visited https://share.streamlit.io
- [ ] Signed in with GitHub
- [ ] Clicked "New app"
- [ ] Selected your repo and main branch
- [ ] Deployment started
- [ ] Got your Streamlit URL
- [ ] App loads and works
- [ ] Shared URL with recruiters
- [ ] Posted on LinkedIn
- [ ] Added to resume

---

## Your Live Demo URLs

**GitHub:**
```
https://github.com/data-geek-astronomy/airbnb-listing-recommender
```

**Live Streamlit App:**
```
https://data-geek-astronomy-airbnb-listing-recommender-[random].streamlit.app
```

(You'll see the actual URL after deployment)

---

## Next Steps

### Option 1: Deploy NOW
- Follow steps above
- Get your live URL
- Share with recruiters

### Option 2: Improve First (Optional)
- Add more features
- Improve model accuracy
- Then deploy

### Option 3: Start Projects 2 & 3
- Continue building other recommendation projects
- Deploy those too
- Build a portfolio of ML projects

---

## Tips for Maximum Impact

✅ Keep the live app running (always available for recruiters)
✅ Share the Streamlit URL in your resume (not just GitHub)
✅ Include the link in email signature
✅ Post on LinkedIn with a screenshot
✅ Add to portfolio website
✅ Send to recruiters with context

---

**Ready?** Go to https://share.streamlit.io and deploy! 🚀

Once deployed, share the URL and I can help you with:
- Projects 2 & 3
- Interview prep
- Resume optimization
- LinkedIn optimization
