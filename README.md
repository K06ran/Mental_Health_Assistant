# Mental Health Assistant 🌟

A compassionate AI-powered mental health assistant that provides personalized support and wellness tips using Google's Gemini AI.

## Features ✨

- **AI-Powered Analysis**: Uses Google Gemini to analyze emotional states and provide personalized insights
- **Beautiful Web Interface**: Modern, responsive design with smooth animations and intuitive chat interface
- **Personalized Tips**: Offers actionable mental health tips based on your current emotional state
- **Privacy-First**: Your conversations are private and secure
- **Mobile Responsive**: Works perfectly on all devices

## Screenshots 📱

The application features a beautiful gradient design with:
- Elegant chat interface
- Smooth animations and transitions
- Professional mental health insights
- Mobile-responsive design

## Setup Instructions 🚀

### Option 1: Local Development
**Prerequisites:**
- Python 3.8 or higher
- Google Gemini API key

**Steps:**
1. Install dependencies: `pip install -r requirements.txt`
2. Get your [Google Gemini API key](https://makersuite.google.com/app/apikey)
3. Copy `env_example.txt` to `.env` and add your API key
4. Run: `python app.py`
5. Open: `http://localhost:5000`

### Option 2: Deploy to Vercel (Recommended for Mobile) 🌟
**Get a public URL accessible from anywhere!**

**Quick Deploy:**
1. Run the deployment script: `powershell -ExecutionPolicy Bypass -File deploy.ps1`
2. Follow the prompts to set up GitHub
3. Go to [vercel.com](https://vercel.com) and import your repo
4. Add environment variable: `GEMINI_API_KEY`
5. Deploy! Your app will be live at: `https://your-project.vercel.app`

**Manual Deploy:**
See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

**Benefits of Vercel:**
- ✅ Free hosting
- ✅ Mobile-optimized
- ✅ Global CDN
- ✅ Public URL
- ✅ Automatic HTTPS

## Usage 💬

1. **Open your browser** and navigate to `http://localhost:5000`
2. **Share your feelings** - Describe how you're feeling in the chat input
3. **Get personalized insights** - The AI will analyze your message and provide:
   - Identified emotional/mental state
   - Actionable wellness tips
   - Professional disclaimers
4. **Continue the conversation** - Ask follow-up questions or share more about your day

## Example Conversations 💭

**User**: "I've been feeling really stressed about work lately"
**Assistant**: 
- Identifies: Stress
- Provides tips like meditation, exercise, time management
- Includes professional disclaimer

**User**: "I'm feeling really happy today!"
**Assistant**:
- Identifies: Joy/Happiness
- Provides tips to maintain positive mindset
- Encourages sharing with loved ones

## File Structure 📁

```
mental-health-assistant/
├── app.py                 # Main Flask application
├── main.py               # Original CLI version
├── templates/
│   └── index.html       # Beautiful web interface
├── requirements.txt      # Python dependencies
├── env_example.txt      # Environment variables template
├── README.md            # This file
└── .env                 # Your API key (create this)
```

## Technologies Used 🛠️

- **Backend**: Python, Flask
- **AI**: Google Gemini API
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Custom CSS with gradients and animations
- **Icons**: Font Awesome

## Safety & Disclaimer ⚠️

This application is designed to provide supportive conversation and general wellness tips. It is **NOT** a substitute for professional medical advice, diagnosis, or treatment.

**If you are experiencing a mental health crisis:**
- Contact a mental health professional immediately
- Call your local crisis hotline
- In the US: 988 (Suicide & Crisis Lifeline)
- In the UK: 116 123 (Samaritans)

## Contributing 🤝

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## License 📄

This project is open source and available under the [MIT License](LICENSE).

## Support 💙

If you find this project helpful, please consider:
- Giving it a star ⭐
- Sharing it with others who might benefit
- Contributing to its development

---

**Remember**: Your mental health matters. You're not alone, and it's okay to ask for help. 💙
