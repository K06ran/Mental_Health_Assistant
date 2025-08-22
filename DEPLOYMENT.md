# 🚀 Deploy to Vercel - Mobile-Ready Hosting

This guide will help you deploy your Mental Health Assistant to Vercel, making it accessible from anywhere with a public URL!

## ✨ Why Vercel?

- **Free Hosting** - No cost for personal projects
- **Global CDN** - Fast loading worldwide
- **Mobile Optimized** - Perfect for mobile devices
- **Automatic HTTPS** - Secure connections
- **Easy Deployment** - One-click deployment from GitHub

## 🛠️ Prerequisites

1. **GitHub Account** - To store your code
2. **Vercel Account** - Free at [vercel.com](https://vercel.com)
3. **Google Gemini API Key** - From [Google AI Studio](https://makersuite.google.com/app/apikey)

## 📋 Step-by-Step Deployment

### Step 1: Prepare Your Code

1. **Create a GitHub repository** and push your code:
```bash
git init
git add .
git commit -m "Initial commit: Mental Health Assistant"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

### Step 2: Set Up Vercel

1. **Go to [vercel.com](https://vercel.com)** and sign up/login
2. **Click "New Project"**
3. **Import your GitHub repository**
4. **Configure project settings:**
   - Framework Preset: `Other`
   - Root Directory: `./` (leave as default)
   - Build Command: Leave empty
   - Output Directory: Leave empty

### Step 3: Configure Environment Variables

1. **In Vercel project settings, go to "Environment Variables"**
2. **Add your API key:**
   - Name: `GEMINI_API_KEY`
   - Value: `your_actual_api_key_here`
   - Environment: `Production` (and `Preview` if you want)

### Step 4: Deploy!

1. **Click "Deploy"**
2. **Wait for build to complete** (usually 1-2 minutes)
3. **Your app will be live at:** `https://your-project-name.vercel.app`

## 🔧 Configuration Files

Your project already includes:
- `vercel.json` - Vercel configuration
- `requirements.txt` - Python dependencies
- `app.py` - Flask application

## 📱 Mobile Access

Once deployed, you can:
- **Share the link** with anyone
- **Access from any device** (mobile, tablet, desktop)
- **Bookmark on mobile** for easy access
- **Send via messaging apps** to friends/family

## 🔒 Security Notes

- **API Key Protection** - Your Gemini API key is securely stored in Vercel
- **HTTPS Only** - All connections are encrypted
- **No Local Files** - Everything runs in the cloud

## 🚨 Troubleshooting

### Common Issues:

1. **Build Fails**
   - Check that all files are committed to GitHub
   - Verify `requirements.txt` has correct dependencies
   - Ensure `vercel.json` is in the root directory

2. **API Key Not Working**
   - Verify environment variable is set correctly in Vercel
   - Check that the variable name matches exactly: `GEMINI_API_KEY`

3. **App Not Loading**
   - Check Vercel deployment logs
   - Verify the domain is correct
   - Wait a few minutes for DNS propagation

## 🌟 Benefits of Vercel Deployment

- **Always Online** - 24/7 availability
- **Global Access** - Accessible from anywhere
- **Mobile Optimized** - Perfect for mobile users
- **Professional URL** - Clean, shareable links
- **Automatic Updates** - Deploy new versions easily

## 📞 Support

If you encounter issues:
1. Check Vercel deployment logs
2. Verify your GitHub repository setup
3. Ensure environment variables are correct
4. Check the Vercel documentation

---

**🎉 Congratulations!** Once deployed, your Mental Health Assistant will be accessible to anyone with an internet connection and a mobile device!
