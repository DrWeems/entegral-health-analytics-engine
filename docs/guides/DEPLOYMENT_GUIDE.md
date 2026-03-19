# 🚀 Deployment Guide for Genomics Dashboard

This guide provides step-by-step instructions for deploying your Streamlit genomics dashboard to various platforms.

## Table of Contents
1. [Streamlit Cloud (Recommended)](#streamlit-cloud-recommended)
2. [Heroku](#heroku)
3. [AWS EC2](#aws-ec2)
4. [Google Cloud Platform](#google-cloud-platform)
5. [Docker Deployment](#docker-deployment)
6. [Local Network Deployment](#local-network-deployment)

---

## Streamlit Cloud (Recommended)

**Pros**: Free, easy, automatic updates, HTTPS included
**Cons**: Limited resources on free tier, public repositories only (for free tier)

### Prerequisites
- GitHub account
- Code pushed to GitHub repository

### Step-by-Step Deployment

#### 1. Prepare Your Repository

Ensure your repository has these files:
```
genomics-dashboard/
├── genomics_dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

#### 2. Push to GitHub

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Genomics dashboard"

# Create repository on GitHub (via web interface)
# Then link and push:
git remote add origin https://github.com/yourusername/genomics-dashboard.git
git branch -M main
git push -u origin main
```

#### 3. Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"Sign in with GitHub"**
3. Click **"New app"**
4. Fill in the form:
   - **Repository**: `yourusername/genomics-dashboard`
   - **Branch**: `main`
   - **Main file path**: `genomics_dashboard.py`
5. Click **"Deploy!"**

#### 4. Wait for Deployment

- Initial deployment takes 2-5 minutes
- You'll see build logs in real-time
- Once complete, you'll get a URL: `https://your-app-name.streamlit.app`

#### 5. Share Your Dashboard

Your dashboard is now live! Share the URL:
- Add to your GitHub README
- Share on LinkedIn
- Include in your resume/portfolio
- Add to your GitHub profile

### Updating Your Deployed App

Streamlit Cloud automatically redeploys when you push to GitHub:

```bash
# Make changes to your code
git add .
git commit -m "Update: Added new feature"
git push origin main

# Streamlit Cloud will automatically redeploy (takes 1-2 minutes)
```

### Troubleshooting Streamlit Cloud

**Issue: App won't start**
- Check build logs for errors
- Verify `requirements.txt` has correct versions
- Ensure no syntax errors in `genomics_dashboard.py`

**Issue: Slow performance**
- Add `@st.cache_data` to expensive functions
- Reduce data size
- Optimize visualizations

**Issue: App times out**
- Free tier has resource limits
- Consider upgrading to paid tier
- Optimize code for performance

---

## Heroku

**Pros**: Free tier available, custom domains, add-ons
**Cons**: Sleeps after 30 min inactivity (free tier), requires credit card

### Prerequisites
- Heroku account (free tier available)
- Heroku CLI installed

### Step-by-Step Deployment

#### 1. Install Heroku CLI

**macOS**:
```bash
brew tap heroku/brew && brew install heroku
```

**Windows**:
Download from [heroku.com/downloads](https://devcenter.heroku.com/articles/heroku-cli)

**Linux**:
```bash
curl https://cli-assets.heroku.com/install.sh | sh
```

#### 2. Create Additional Files

**Procfile**:
```bash
echo "web: sh setup.sh && streamlit run genomics_dashboard.py" > Procfile
```

**setup.sh** (already created):
```bash
chmod +x setup.sh
```

#### 3. Login to Heroku

```bash
heroku login
```

#### 4. Create Heroku App

```bash
heroku create your-genomics-dashboard
```

#### 5. Deploy

```bash
git add .
git commit -m "Prepare for Heroku deployment"
git push heroku main
```

#### 6. Open Your App

```bash
heroku open
```

Your app will be at: `https://your-genomics-dashboard.herokuapp.com`

### Heroku Commands

```bash
# View logs
heroku logs --tail

# Restart app
heroku restart

# Check app status
heroku ps

# Set environment variables
heroku config:set VARIABLE_NAME=value

# Scale dynos (paid feature)
heroku ps:scale web=2
```

---

## AWS EC2

**Pros**: Full control, scalable, professional
**Cons**: Requires AWS knowledge, costs money, manual setup

### Prerequisites
- AWS account
- EC2 instance running Ubuntu 20.04+

### Step-by-Step Deployment

#### 1. Launch EC2 Instance

1. Go to AWS Console → EC2
2. Click "Launch Instance"
3. Choose Ubuntu Server 20.04 LTS
4. Select instance type (t2.micro for free tier)
5. Configure security group:
   - SSH (port 22) from your IP
   - Custom TCP (port 8501) from anywhere
6. Launch and download key pair

#### 2. Connect to Instance

```bash
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@your-ec2-ip
```

#### 3. Install Dependencies

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and pip
sudo apt install python3-pip python3-venv -y

# Install git
sudo apt install git -y
```

#### 4. Clone and Setup

```bash
# Clone repository
git clone https://github.com/yourusername/genomics-dashboard.git
cd genomics-dashboard

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

#### 5. Run with Screen (keeps running after logout)

```bash
# Install screen
sudo apt install screen -y

# Start screen session
screen -S streamlit

# Run app
streamlit run genomics_dashboard.py --server.port 8501 --server.address 0.0.0.0

# Detach from screen: Press Ctrl+A then D
```

#### 6. Access Your App

Visit: `http://your-ec2-ip:8501`

### Setup as Service (Recommended)

Create systemd service for automatic restart:

```bash
sudo nano /etc/systemd/system/genomics-dashboard.service
```

Add:
```ini
[Unit]
Description=Genomics Dashboard
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/genomics-dashboard
Environment="PATH=/home/ubuntu/genomics-dashboard/venv/bin"
ExecStart=/home/ubuntu/genomics-dashboard/venv/bin/streamlit run genomics_dashboard.py --server.port 8501 --server.address 0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable genomics-dashboard
sudo systemctl start genomics-dashboard
sudo systemctl status genomics-dashboard
```

### Setup HTTPS with Nginx (Optional)

```bash
# Install Nginx
sudo apt install nginx -y

# Configure Nginx
sudo nano /etc/nginx/sites-available/genomics-dashboard
```

Add:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/genomics-dashboard /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

Install SSL with Let's Encrypt:
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

---

## Google Cloud Platform

**Pros**: Generous free tier, scalable, professional
**Cons**: Complex setup, requires GCP knowledge

### Step-by-Step Deployment

#### 1. Create GCP Project

1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create new project
3. Enable Cloud Run API

#### 2. Install Google Cloud SDK

**macOS**:
```bash
brew install --cask google-cloud-sdk
```

**Linux/Windows**: Download from [cloud.google.com/sdk/docs/install](https://cloud.google.com/sdk/docs/install)

#### 3. Authenticate

```bash
gcloud auth login
gcloud config set project your-project-id
```

#### 4. Deploy to Cloud Run

```bash
# Build and deploy
gcloud run deploy genomics-dashboard \
    --source . \
    --platform managed \
    --region us-central1 \
    --allow-unauthenticated
```

Your app will be at: `https://genomics-dashboard-xxx.run.app`

---

## Docker Deployment

**Pros**: Portable, consistent environment, works anywhere
**Cons**: Requires Docker knowledge, additional overhead

### Prerequisites
- Docker installed

### Step-by-Step Deployment

#### 1. Build Docker Image

```bash
docker build -t genomics-dashboard .
```

#### 2. Run Container

```bash
docker run -p 8501:8501 genomics-dashboard
```

#### 3. Access App

Visit: `http://localhost:8501`

### Push to Docker Hub

```bash
# Tag image
docker tag genomics-dashboard yourusername/genomics-dashboard:latest

# Login to Docker Hub
docker login

# Push
docker push yourusername/genomics-dashboard:latest
```

### Deploy to Any Server

```bash
# On any server with Docker
docker pull yourusername/genomics-dashboard:latest
docker run -d -p 8501:8501 --name genomics-app yourusername/genomics-dashboard:latest
```

---

## Local Network Deployment

**Pros**: Free, private, full control
**Cons**: Only accessible on local network, requires port forwarding for external access

### Step-by-Step Setup

#### 1. Find Your Local IP

**macOS/Linux**:
```bash
ifconfig | grep "inet "
```

**Windows**:
```cmd
ipconfig
```

#### 2. Run Streamlit

```bash
streamlit run genomics_dashboard.py --server.address 0.0.0.0 --server.port 8501
```

#### 3. Access from Other Devices

On same network, visit: `http://your-local-ip:8501`

### Port Forwarding (for external access)

1. Login to your router admin panel
2. Find "Port Forwarding" settings
3. Forward external port 8501 to your local IP:8501
4. Access via: `http://your-public-ip:8501`

**Security Warning**: This exposes your app to the internet. Use with caution.

---

## Comparison Table

| Platform | Cost | Ease | Performance | Custom Domain | HTTPS | Best For |
|----------|------|------|-------------|---------------|-------|----------|
| **Streamlit Cloud** | Free | ⭐⭐⭐⭐⭐ | Good | Yes (paid) | Yes | Portfolio, demos |
| **Heroku** | Free tier | ⭐⭐⭐⭐ | Good | Yes | Yes | Small projects |
| **AWS EC2** | ~$5-20/mo | ⭐⭐ | Excellent | Yes | Yes (setup) | Production |
| **GCP Cloud Run** | Free tier | ⭐⭐⭐ | Excellent | Yes | Yes | Scalable apps |
| **Docker** | Varies | ⭐⭐⭐ | Excellent | Depends | Depends | Any environment |
| **Local Network** | Free | ⭐⭐⭐⭐⭐ | Excellent | No | No | Testing, private |

---

## Post-Deployment Checklist

After deploying to any platform:

- [ ] Test all features work correctly
- [ ] Verify data loads properly
- [ ] Check all visualizations render
- [ ] Test on mobile/tablet
- [ ] Add URL to GitHub README
- [ ] Update portfolio website
- [ ] Share on LinkedIn
- [ ] Add to resume
- [ ] Monitor performance
- [ ] Set up error tracking (optional)

---

## Monitoring & Maintenance

### Streamlit Cloud
- Built-in analytics in dashboard
- View logs in real-time
- Automatic health checks

### Heroku
```bash
# View metrics
heroku logs --tail

# Monitor dyno usage
heroku ps
```

### AWS EC2
```bash
# Check service status
sudo systemctl status genomics-dashboard

# View logs
journalctl -u genomics-dashboard -f
```

---

## Troubleshooting Common Issues

### App Won't Start

**Check logs**:
```bash
# Streamlit Cloud: View in dashboard
# Heroku: heroku logs --tail
# EC2: journalctl -u genomics-dashboard -f
```

**Common fixes**:
- Verify `requirements.txt` versions
- Check Python version compatibility
- Ensure all files are committed
- Verify port configuration

### Slow Performance

**Solutions**:
- Add caching with `@st.cache_data`
- Reduce data size
- Optimize queries
- Upgrade server resources

### Memory Errors

**Solutions**:
- Reduce dataset size
- Clear cache periodically
- Upgrade to larger instance
- Optimize data structures

---

## Security Best Practices

### For Production Deployments

1. **Use HTTPS**: Always enable SSL/TLS
2. **Environment Variables**: Store secrets in env vars, not code
3. **Authentication**: Add user login for sensitive data
4. **Input Validation**: Sanitize all user inputs
5. **Rate Limiting**: Prevent abuse
6. **Monitoring**: Set up alerts for errors
7. **Backups**: Regular data backups
8. **Updates**: Keep dependencies updated

### Streamlit Secrets Management

Create `.streamlit/secrets.toml`:
```toml
[database]
username = "your_username"
password = "your_password"
```

Access in code:
```python
import streamlit as st
username = st.secrets["database"]["username"]
```

---

## Cost Estimates

### Free Options
- **Streamlit Cloud**: Free (limited resources)
- **Heroku**: Free tier (sleeps after 30 min)
- **GCP**: $300 credit for new users
- **AWS**: Free tier (12 months)

### Paid Options
- **Streamlit Cloud**: $20/month (better resources)
- **Heroku**: $7/month (hobby tier)
- **AWS EC2**: $5-20/month (t2.micro to t2.small)
- **GCP Cloud Run**: Pay per use (~$5-15/month)

---

## Next Steps

1. **Deploy to Streamlit Cloud** (easiest for portfolio)
2. **Add URL to your GitHub README**
3. **Share on LinkedIn** with screenshots
4. **Add to your resume** under projects
5. **Consider custom domain** for professional look
6. **Monitor usage** and gather feedback
7. **Iterate and improve** based on feedback

---

## Additional Resources

### Documentation
- [Streamlit Docs](https://docs.streamlit.io)
- [Heroku Python Guide](https://devcenter.heroku.com/articles/getting-started-with-python)
- [AWS EC2 Guide](https://docs.aws.amazon.com/ec2/)
- [GCP Cloud Run](https://cloud.google.com/run/docs)

### Tutorials
- [Streamlit Deployment Tutorial](https://docs.streamlit.io/streamlit-community-cloud/get-started)
- [Docker for Data Science](https://docker-curriculum.com/)

### Community
- [Streamlit Forum](https://discuss.streamlit.io)
- [r/streamlit](https://reddit.com/r/streamlit)

---

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Search the Streamlit forum
3. Open an issue on GitHub
4. Contact: your.email@example.com

---

**Good luck with your deployment! 🚀**

*Remember: Start with Streamlit Cloud for your portfolio, then scale up as needed.*
