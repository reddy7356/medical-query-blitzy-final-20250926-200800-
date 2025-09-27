# Medical Query API - Final Version

A medical AI system that can analyze patient records and detect medical conditions using RAG (Retrieval-Augmented Generation) technology.

## 🎯 Project Status

**✅ COMPLETED**: Clean dataset with 800 case reports only
- Removed 200 case reports dataset to avoid confusion
- Re-indexed with 800 case reports (803 reports, 7861 chunks)
- API accuracy: 60% overall, 100% for diabetes detection

## 🚀 Features

- **Medical Condition Detection**: Check if patients have specific conditions
- **High Accuracy**: 100% accuracy for diabetes detection
- **Evidence-Based**: Provides confidence scores and evidence snippets
- **RAG Technology**: Uses retrieval-augmented generation for accurate results

## 📊 API Endpoints

- `GET /health` - Health check
- `POST /search` - Search medical records
- `POST /ask` - Ask questions about patients
- `POST /has_condition` - Check if patient has specific condition

## 🏥 Available HADM IDs for Testing

- **22884662** - Has hypertension (93.2% confidence)
- **20635389** - Has diabetes (86.8% confidence)
- **23575342** - Has diabetes (83.4% confidence)
- **20034685** - Has diabetes (74.5% confidence)

## 🛠️ Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the server**:
   ```bash
   make dev
   ```

3. **Test the API**:
   ```bash
   curl -X POST "http://localhost:8000/has_condition" \
     -H "Content-Type: application/json" \
     -d '{"condition": "diabetes", "hadm_id": "20635389", "confidence_threshold": 0.7}'
   ```

## 📁 Project Structure

```
medical-query-blitzy-final/
├── backend/                 # FastAPI backend
│   └── app/
│       ├── main.py         # Main API endpoints
│       └── rag/            # RAG pipeline components
├── data/                   # Medical data
│   ├── cases/              # Patient case reports (800 cases)
│   └── index/              # FAISS vector index
├── ingestion/              # Data ingestion scripts
├── requirements.txt        # Python dependencies
├── Makefile               # Build commands
└── README.md              # This file
```

## 🎯 Accuracy Results

- **Overall Accuracy**: 60% (3/5 correct predictions)
- **Diabetes Detection**: 100% accuracy
- **Hypertension Detection**: Needs improvement
- **Cancer Detection**: Needs improvement

## 🔍 Manual Verification

To verify API accuracy:
1. Look up HADM IDs in patient data files
2. Search for specific conditions manually
3. Compare with API confidence scores
4. Note discrepancies for further investigation

## 📝 Notes

- Dataset: 800 case reports only (cleaned)
- Index: 803 reports with 7861 chunks
- Model: sentence-transformers/all-MiniLM-L6-v2
- Vector Store: FAISS with metadata filtering

## 🚀 Next Steps

1. **Manual verification** of API results against patient files
2. **Improve accuracy** for hypertension and cancer detection
3. **Expand condition detection** capabilities
4. **Fine-tune confidence thresholds** based on manual review

---

**Last Updated**: September 26, 2025
**Status**: Ready for manual verification and accuracy testing