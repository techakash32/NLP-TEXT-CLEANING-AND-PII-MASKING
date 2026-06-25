import pandas as pd
import re
import os
import glob

# ============================================================
# SIRF YEH DO CHEEZEIN CHANGE KARO — BAAKI SAB AUTOMATIC
# ============================================================
INPUT_PATH = r"E:\AI AGENTS\NLP\1\IMDB Dataset - IMDB Dataset.csv"  # file ya folder
OUTPUT_FOLDER = r"E:\AI AGENTS\NLP\1\CLEANED DATA\output"  # cleaned CSV yahan jayegi
# ============================================================

STOPWORDS = {
    'i', 'me', 'my', 'we', 'our', 'you', 'your', 'he', 'him', 'his', 'she', 'her',
    'it', 'its', 'they', 'them', 'their', 'this', 'that', 'these', 'those', 'am',
    'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does',
    'did', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'as', 'of', 'at', 'by', 'for',
    'with', 'about', 'to', 'from', 'in', 'out', 'on', 'off', 'so', 'than', 'too',
    'very', 'just', 'now', 's', 't', 'll', 've', 're', 'don', 'won', 'isn', 'aren',
}

POS_WORDS = {
    'love', 'excellent', 'amazing', 'happy', 'wonderful', 'fantastic', 'awesome',
    'best', 'beautiful', 'perfect', 'brilliant', 'outstanding', 'superb', 'nice',
    'enjoy', 'pleased', 'great', 'good', 'fast', 'quality', 'recommend', 'helpful',
    'resolved', 'satisfied', 'impressive', 'terrific', 'incredible', 'pleasant',
    'joyful', 'friendly', 'reliable', 'clean', 'fresh', 'glad', 'delighted', 'luv',
}

NEG_WORDS = {
    'hate', 'terrible', 'awful', 'poor', 'horrible', 'worst', 'disappointing',
    'disgusting', 'useless', 'broken', 'slow', 'rude', 'failed', 'wrong', 'waste',
    'regret', 'scam', 'fraud', 'bad', 'never', 'not', 'disappointed', 'smells',
    'broke', 'annoying', 'frustrating', 'dreadful', 'lousy', 'nasty',
}


# ── Step 1: Text Cleaning ─────────────────────────────────────────────────────
def clean_text(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'hashtag#\w+', '', text)
    text = re.sub(r'[^a-z\s]', ' ', text)
    tokens = [t for t in text.split() if len(t) > 1 and t not in STOPWORDS]
    return ' '.join(tokens).strip()


# ── Step 2: Sentiment Classification ─────────────────────────────────────────
def classify_sentiment(cleaned: str) -> str:
    words = set(cleaned.split())
    pos = len(words & POS_WORDS)
    neg = len(words & NEG_WORDS)
    if pos == 0 and neg == 0:
        return "Neutral"
    return "Positive" if pos >= neg else "Negative"


# ── Step 3: File Reader ───────────────────────────────────────────────────────
def read_file(filepath: str) -> list:
    ext = os.path.splitext(filepath)[1].lower()
    texts = []
    try:
        if ext == ".csv":
            df = pd.read_csv(filepath, encoding="utf-8", on_bad_lines="skip")
            text_col = next(
                (c for c in df.columns if any(
                    k in c.lower() for k in ["text", "review", "comment", "feedback", "desc", "content", "message"]
                )), df.columns[0]
            )
            texts = df[text_col].dropna().astype(str).tolist()
            print(f"   Column used : '{text_col}'")
        elif ext == ".txt":
            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                texts = [line.strip() for line in f if line.strip()]
        elif ext in (".xlsx", ".xls"):
            df = pd.read_excel(filepath)
            text_col = next(
                (c for c in df.columns if any(
                    k in c.lower() for k in ["text", "review", "comment", "feedback", "desc", "content", "message"]
                )), df.columns[0]
            )
            texts = df[text_col].dropna().astype(str).tolist()
            print(f"   Column used : '{text_col}'")
    except Exception as e:
        print(f"   ERROR: {e}")
    return texts


# ── Step 4: Main Pipeline ─────────────────────────────────────────────────────
def run_pipeline():
    print("=" * 60)
    print(" SENTIMENT ANALYSIS PIPELINE")
    print("=" * 60)

    if os.path.isfile(INPUT_PATH):
        files = [INPUT_PATH]
    elif os.path.isdir(INPUT_PATH):
        files = []
        for pattern in ["*.csv", "*.txt", "*.xlsx", "*.xls"]:
            files.extend(glob.glob(os.path.join(INPUT_PATH, pattern)))
    else:
        print(f"\n ERROR: Path exist nahi karta — '{INPUT_PATH}'")
        return

    # Output folder banana — pehle se ho toh bhi chalega
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    print(f"\n Input          : {INPUT_PATH}")
    print(f" Output folder  : {OUTPUT_FOLDER}")
    print(f" Files found    : {len(files)}\n")

    if not files:
        print(" Koi supported file nahi mili! (.csv / .txt / .xlsx)")
        return

    all_records = []

    for filepath in files:
        filename = os.path.basename(filepath)
        print(f" Processing : {filename}")
        texts = read_file(filepath)
        print(f"   Rows loaded : {len(texts)}")

        for text in texts:
            cleaned = clean_text(text)
            sentiment = classify_sentiment(cleaned)
            all_records.append({
                "original_text": text,
                "cleaned_text": cleaned,
                "sentiment": sentiment,
            })
        print(f"   Status : Done\n")

    if not all_records:
        print(" Koi data process nahi hua.")
        return

    # ── Step 5: CSV output folder mein save ──────────────────────────────────
    df_final = pd.DataFrame(all_records)
    output_path = os.path.join(OUTPUT_FOLDER, "cleaned_sentiment_output.csv")
    df_final.to_csv(output_path, index=False, encoding="utf-8-sig")

    print("=" * 60)
    print(" PIPELINE COMPLETE!")
    print(f" Total rows     : {len(df_final)}")
    print(f" CSV saved at   : {output_path}")
    print("\n Sentiment Breakdown:")
    print(df_final["sentiment"].value_counts().to_string())
    print("=" * 60)


if __name__ == "__main__":
    run_pipeline()