# 🚀 Quick Start Guide

## Prerequisites
- Python 3.8+
- pip (Python package manager)

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Quick Start (Recommended)
Run both backend and frontend with a single command:
```bash
python run.py
```

This will:
- Start the FastAPI backend API on `http://localhost:8000`
- Start the Streamlit frontend on `http://localhost:8501`
- Show URLs in your terminal

### 3. Manual Start (Alternative)

**Terminal 1 - Start Backend:**
```bash
python -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Start Frontend:**
```bash
streamlit run frontend/app.py
```

## 🌐 Access the Application

After starting:
- **Frontend (Dashboard)**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

## 📊 Features

### Invoice Processing Tab
- Upload PDF or image documents (PDF, PNG, JPG, JPEG, TIFF, GIF)
- Automatic data extraction with confidence scores
- Vendor information, financial details display
- Real-time processing statistics

### Fraud Detection Dashboard
- Risk level distribution (Low/Medium/High)
- Processing trends over time
- Suspicious invoice detection
- Risk scoring and alerts

### Analytics Dashboard
- Daily processing volume
- Top vendors by volume
- Time period filtering
- Summary metrics

## 📝 Project Structure

```
invoice-processing-ai/
├── frontend/
│   ├── app.py              # Streamlit frontend application
│   └── components/         # Reusable UI components
├── src/
│   ├── api/
│   │   ├── main.py         # FastAPI backend server
│   │   └── agent_endpoints.py
│   ├── core/
│   │   ├── ai_models.py    # AI/ML models
│   │   ├── classifier.py
│   │   └── document_processor.py
│   ├── database/
│   │   ├── connection.py
│   │   └── models.py
│   └── utils/
│       └── config.py
├── tests/                  # Test suite
├── data/                   # Sample documents and models
├── docker/                 # Docker configuration
├── helm/                   # Kubernetes Helm charts
├── requirements.txt        # Python dependencies
├── .env                    # Environment configuration
├── run.py                  # Launch script
└── README.md              # Full documentation
```

## 🔧 API Endpoints

- `GET /` - Health check
- `GET /health` - System status
- `POST /process-invoice` - Process individual invoice
- `POST /process-full` - Full AI pipeline processing
- `POST /ai-pipeline` - Advanced AI processing
- `GET /docs` - Interactive API documentation

## 🎯 Demo Features

- **Data Extraction**: Automatic extraction with mock/fallback data
- **Fraud Detection**: ML-powered fraud scoring and risk assessment
- **Real-time Analytics**: Dashboard with processing metrics
- **Professional UI**: Modern, intuitive interface
- **Production-Ready**: Handles errors gracefully with fallback modes

## ⚙️ Configuration

Edit `.env` file to customize:
```env
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
MAX_FILE_SIZE=10485760
UPLOAD_DIR=uploads
```

## 🐛 Troubleshooting

### Port Already in Use
If port 8000 or 8501 is in use:
- Change port: `python -m uvicorn src.api.main:app --port 8001`
- Kill existing processes on those ports

### Missing Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Backend Connection Error in Frontend
- Ensure backend is running on http://localhost:8000
- Check firewall settings
- Verify no antivirus is blocking local connections

## 📚 Next Steps

1. Upload a sample invoice document to test extraction
2. Navigate through tabs to explore features
3. Check terminal logs for processing details
4. Use API documentation at `/docs` for direct testing

## 💡 Tips for Demo

1. **Use Sample Documents**: Place test invoices in `data/sample_documents/`
2. **Watch Logs**: Backend logs show processing details
3. **Test API Directly**: Visit http://localhost:8000/docs for interactive testing
4. **Check Metrics**: View dashboard stats on Analytics tab
5. **Fraud Detection**: Try the Fraud Detection tab for risk scoring

---

**Need Help?** Check [README.md](README.md) for detailed documentation.
