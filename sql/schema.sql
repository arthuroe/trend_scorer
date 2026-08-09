CREATE TABLE product_trends (
    id SERIAL PRIMARY KEY,
    keyword TEXT NOT NULL,
    source TEXT NOT NULL,
    trend_score NUMERIC,
    trend_direction TEXT,
    estimated_margin NUMERIC,
    fetched_at TIMESTAMP DEFAULT NOW()
);
