# Quick Start Guide

## 🚀 Get Running in 5 Minutes

### Option 1: Using the Demo Script (Recommended)

**macOS/Linux:**
```bash
cd airbnb-listing-recommender
chmod +x run_demo.sh
./run_demo.sh
```

**Windows:**
```bash
cd airbnb-listing-recommender
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python src/data_generator.py
streamlit run app.py
```

### Option 2: Manual Setup

#### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 2: Generate Data
```bash
python src/data_generator.py
```

You'll see:
```
Generating synthetic Airbnb data...

📊 Data Generation Summary:
  Listings: 1000
  Guests: 500
  Interactions: 5000
  Bookings: 782
  Booking Rate: 15.64%

✓ Saved 1000 listings to data/listings.csv
✓ Saved 500 guest profiles to data/guest_profiles.csv
✓ Saved 5000 interactions to data/interactions.csv
```

#### Step 3: Run the App
```bash
streamlit run app.py
```

Visit: **http://localhost:8501**

---

## 🎯 What to Try First

### 1. **Overview Tab** (Start Here!)
- See project context
- Key metrics and statistics
- Problem statement and approach

### 2. **Data Exploration**
- Browse listings, guests, and interactions
- Visualize price distribution, ratings, listing types
- Understand booking patterns

### 3. **Model Performance**
- View XGBoost evaluation metrics
- See ROC curve and feature importance
- Model architecture details

### 4. **Live Recommendations**
- Select a guest ID
- Get personalized top 10 recommendations
- See predicted booking probability

### 5. **A/B Testing**
- Simulate test between baseline and ML ranking
- Adjust sample size and expected improvement
- See statistical significance results

### 6. **Business Impact**
- Calculate ROI projections
- Adjust bookings, revenue, improvement %
- See 5-year profit projections

---

## 📊 Understanding the Dashboard

### Key Sections

**Listings Dataset**
- 1,000 synthetic Airbnb listings
- Features: price, type, location, amenities, ratings
- Realistic distributions (log-normal prices, normal ratings)

**Guests Dataset**
- 500 guest profiles with booking history
- Preferences: location, room type, price sensitivity
- Trip characteristics: duration, type (leisure/business/family)

**Interactions**
- 5,000 booking interactions
- Click rank positions (simulates search results)
- Booking outcomes with features

**ML Model**
- XGBoost classifier
- 30+ engineered features
- AUC-ROC: 0.89+

**A/B Testing**
- Compare rule-based vs ML ranking
- Statistical significance testing (Z-test)
- Sample size calculator

---

## 🔧 Customizing the Simulation

### Change Data Scale
Edit `config.py`:
```python
NUM_LISTINGS = 5000  # More listings
NUM_GUESTS = 2000    # More guests
NUM_INTERACTIONS = 25000  # More interactions
```

Then regenerate:
```bash
rm data/*.csv
python src/data_generator.py
```

### Adjust Model Parameters
Edit `config.py`:
```python
XGB_PARAMS = {
    "max_depth": 8,        # Deeper trees
    "learning_rate": 0.05, # Slower learning
    "n_estimators": 200,   # More trees
}
```

---

## 📈 Analyzing Results

### After Running Streamlit App:

1. **Check Model Performance**
   - AUC-ROC > 0.88 is excellent
   - Precision > 0.75 means few false positives

2. **Review Feature Importance**
   - Top features tell you what matters most
   - Expect superhost, rating, price in top 5

3. **Examine A/B Test Results**
   - P-value < 0.05 = statistically significant
   - 20% improvement is realistic

4. **Calculate Business Impact**
   - Default case shows ~1.6 month payback
   - Adjust variables to match your assumptions

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'streamlit'"
```bash
pip install streamlit==1.27.0
```

### "Port 8501 is already in use"
```bash
streamlit run app.py --server.port 8502
```

### "data/listings.csv not found"
```bash
python src/data_generator.py
```

### "Model takes too long to train"
Reduce data size in `config.py`:
```python
NUM_INTERACTIONS = 2000  # Instead of 5000
```

---

## 📚 File Reference

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit dashboard |
| `config.py` | Configuration and constants |
| `src/data_generator.py` | Generate synthetic Airbnb data |
| `src/feature_engineering.py` | Feature extraction |
| `src/model.py` | XGBoost ranking model |
| `src/ab_testing.py` | A/B test framework |
| `README.md` | Full project documentation |
| `GITHUB_SETUP.md` | GitHub repository setup |

---

## 🎓 Learning Path

If you're new to ML/data science:

1. **Understand the problem** → Read Overview tab
2. **Explore the data** → Data Exploration tab
3. **Learn the model** → Model Performance tab
4. **See predictions** → Live Recommendations tab
5. **Understand testing** → A/B Testing tab
6. **Business value** → Business Impact tab

---

## 💡 Tips for Success

### For Learning
- Modify the code and see how results change
- Try different feature combinations
- Adjust hyperparameters

### For Interviews
- Be ready to explain each component
- Know why you chose XGBoost
- Understand the A/B testing framework
- Have ROI calculations memorized

### For GitHub
- Follow the GITHUB_SETUP.md guide
- Add this to your portfolio
- Share with recruiters

---

## 🚀 Next Steps

### Short Term
- [ ] Run the demo
- [ ] Explore all tabs
- [ ] Try adjusting parameters
- [ ] Push to GitHub

### Medium Term
- [ ] Add more features
- [ ] Improve model accuracy
- [ ] Add documentation
- [ ] Create a blog post

### Long Term
- [ ] Deploy to production
- [ ] Add real Airbnb data
- [ ] Integrate with actual system
- [ ] Monitor in production

---

## 📞 Need Help?

- **GitHub Issues:** Create an issue in your repo
- **Documentation:** Read README.md
- **Code Comments:** Check docstrings in src/

---

**Ready?** Run the demo and start exploring! 🎉
