# 🚀 Quick Start Guide

Get your Genomics Dashboard running in 5 minutes!

## Option 1: Run Locally (Fastest)

### Step 1: Clone or Download
```bash
# If you have the files locally
cd /path/to/genomics-dashboard
```

### Step 2: Install Dependencies
```bash
pip install streamlit pandas numpy plotly scipy
```

### Step 3: Run the App
```bash
streamlit run genomics_dashboard.py
```

### Step 4: Open in Browser
The app will automatically open at: **http://localhost:8501**

---

## Option 2: Deploy to Streamlit Cloud (Best for Portfolio)

### Step 1: Push to GitHub
```bash
git init
git add .
git commit -m "Genomics dashboard"
git remote add origin https://github.com/yourusername/genomics-dashboard.git
git push -u origin main
```

### Step 2: Deploy
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click "New app"
4. Select your repo: `yourusername/genomics-dashboard`
5. Main file: `genomics_dashboard.py`
6. Click "Deploy!"

### Step 3: Share Your Live URL
You'll get a URL like: `https://genomics-dashboard.streamlit.app`

**Add this to your:**
- ✅ GitHub README
- ✅ LinkedIn profile
- ✅ Resume
- ✅ Portfolio website

---

## Option 3: Docker (Advanced)

```bash
# Build
docker build -t genomics-dashboard .

# Run
docker run -p 8501:8501 genomics-dashboard

# Access
open http://localhost:8501
```

---

## What You'll See

### 📊 Overview Page
- Total variants analyzed
- Pathogenic variant count
- Gene distribution
- Clinical significance breakdown

### 🔬 Variant Analysis
- Interactive filters (chromosome, gene, quality)
- Quality vs allele frequency scatter plots
- Gene-level variant distribution
- Pathogenic variant identification

### 📈 Gene Expression
- Normal vs Tumor comparison
- Statistical testing (t-tests, fold change)
- Interactive heatmaps
- Differential expression analysis

### 🧪 Pathway Analysis
- Enrichment score visualization
- Statistical significance
- Pathway details

### 📋 Data Explorer
- Searchable data tables
- CSV export
- Real-time filtering

---

## Troubleshooting

### Port Already in Use
```bash
# Use a different port
streamlit run genomics_dashboard.py --server.port 8502
```

### Module Not Found
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### App Won't Load
```bash
# Check Python version (need 3.8+)
python --version

# Clear Streamlit cache
streamlit cache clear
```

---

## Next Steps

1. ✅ Run the app locally
2. ✅ Explore all features
3. ✅ Deploy to Streamlit Cloud
4. ✅ Customize with your own data
5. ✅ Share your live URL

---

## Need Help?

- 📖 See full [README.md](README.md)
- 🚀 Check [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
- 💬 Open an issue on GitHub
- 📧 Email: your.email@example.com

---

**Time to complete: 5 minutes** ⏱️

**Difficulty: Easy** ⭐

**Result: Live, shareable dashboard** 🎉
