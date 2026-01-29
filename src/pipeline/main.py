import yfinance as yf
import pandas as pd
import os
import logging
from datetime import datetime

# Configuração do Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def fetch_stock_data(ticker: str, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
    """
    Extrai dados históricos de um ticker do Yahoo Finance.
    
    Args:
        ticker: O símbolo do ativo (ex: 'PETR4.SA').
        period: Período de tempo para extração (ex: '1y').
        interval: Intervalo dos dados (ex: '1d').
        
    Returns:
        Um DataFrame do Pandas com os dados históricos.
    """
    logger.info(f"Iniciando extração para o ticker: {ticker}")
    
    try:
        stock = yf.Ticker(ticker)
        df = stock.history(period=period, interval=interval)
        
        if df.empty:
            logger.warning(f"Aviso: Nenhum dado encontrado para {ticker}. Retornando DataFrame vazio.")
            return pd.DataFrame()
        
        # Adiciona metadados
        df.reset_index(inplace=True)
        df['ticker'] = ticker
        df['extracted_at'] = datetime.now().isoformat()
        
        logger.info(f"Extração de {ticker} concluída com sucesso. {len(df)} registros.")
        return df
        
    except Exception as e:
        logger.error(f"Erro crítico ao extrair dados de {ticker}: {e}", exc_info=True)
        return pd.DataFrame()

def save_to_bronze(df: pd.DataFrame, output_dir: str = "data/bronze"):
    """
    Salva o DataFrame na camada Bronze (formato CSV).
    """
    if df.empty:
        logger.info("DataFrame vazio. Pulando a etapa de salvamento na Bronze.")
        return
        
    os.makedirs(output_dir, exist_ok=True)
    ticker = df['ticker'].iloc[0]
    filename = f"{ticker}_raw.csv"
    path = os.path.join(output_dir, filename)
    
    try:
        df.to_csv(path, index=False)
        logger.info(f"Dados de {ticker} salvos com sucesso na camada Bronze em: {path}")
    except Exception as e:
        logger.error(f"Erro ao salvar dados de {ticker} na Bronze: {e}", exc_info=True)

def run_pipeline(assets: list):
    """
    Executa o pipeline completo de extração e salvamento.
    """
    logger.info("--- Pipeline de Engenharia de Dados Iniciado ---")
    
    for asset in assets:
        df_raw = fetch_stock_data(asset)
        save_to_bronze(df_raw)
        
    logger.info("--- Pipeline de Engenharia de Dados Concluído ---")

if __name__ == "__main__":
    # Exemplo de ativos
    assets_to_process = ["PETR4.SA", "AAPL", "BTC-USD"]
    run_pipeline(assets_to_process)
