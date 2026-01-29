import pytest
import pandas as pd
from src.pipeline.main import fetch_stock_data

def test_fetch_stock_data_success():
    """
    Testa se a função retorna um DataFrame não vazio para um ticker válido.
    """
    ticker = "AAPL"
    df = fetch_stock_data(ticker, period="1d", interval="1m")
    
    assert not df.empty
    assert 'ticker' in df.columns
    assert (df['ticker'] == ticker).all()
    assert 'extracted_at' in df.columns

def test_fetch_stock_data_invalid_ticker():
    """
    Testa se a função retorna um DataFrame vazio para um ticker inválido.
    """
    ticker = "INVALIDTICKER123"
    df = fetch_stock_data(ticker, period="1d", interval="1m")
    
    assert df.empty

def test_fetch_stock_data_period_interval():
    """
    Testa se os parâmetros de período e intervalo são aplicados corretamente.
    """
    ticker = "MSFT"
    df = fetch_stock_data(ticker, period="1d", interval="1h")
    
    assert not df.empty
    
    # O yfinance pode retornar 'Date' ou 'Datetime' dependendo do intervalo
    date_col = 'Date' if 'Date' in df.columns else 'Datetime'
    
    assert date_col in df.columns
    assert pd.api.types.is_datetime64_any_dtype(df[date_col])
