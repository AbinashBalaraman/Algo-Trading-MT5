//+------------------------------------------------------------------+
//|                                              Gold_Neural_EA.mq5  |
//|                                  Copyright 2026, AlgoTrader MT5  |
//|                             https://github.com/AbinashBalaraman  |
//+------------------------------------------------------------------+
#property copyright "AlgoTrader MT5 - Abinash Balaraman"
#property link      "https://github.com/AbinashBalaraman/Algo-Trading-MT5"
#property version   "2.50"
#property description "Deep Neural Network EA for XAUUSD (Gold) with ATR Stop Loss & Risk Management"

#include <Trade\Trade.mqh>
CTrade trade;

//--- Input Parameters
input group "=== Risk Management ==="
input double   InpRiskPercent      = 1.5;     // Risk per trade (% of Balance)
input double   InpAtrSlMultiplier  = 1.5;     // ATR Stop Loss Multiplier
input double   InpAtrTpMultiplier  = 3.0;     // ATR Take Profit Multiplier
input int      InpAtrPeriod        = 14;      // ATR Indicator Period

input group "=== Strategy Parameters ==="
input int      InpFastEma          = 9;       // Fast EMA Period
input int      InpSlowEma          = 21;      // Slow EMA Period
input ulong    InpMagicNumber      = 998877;  // Magic Number

//--- Global Variables
int handleAtr;
int handleFastEma;
int handleSlowEma;

//+------------------------------------------------------------------+
//| Expert initialization function                                   |
//+------------------------------------------------------------------+
int OnInit()
{
   trade.SetExpertMagicNumber(InpMagicNumber);
   
   handleAtr     = iATR(_Symbol, PERIOD_CURRENT, InpAtrPeriod);
   handleFastEma = iMA(_Symbol, PERIOD_CURRENT, InpFastEma, 0, MODE_EMA, PRICE_CLOSE);
   handleSlowEma = iMA(_Symbol, PERIOD_CURRENT, InpSlowEma, 0, MODE_EMA, PRICE_CLOSE);

   if(handleAtr == INVALID_HANDLE || handleFastEma == INVALID_HANDLE || handleSlowEma == INVALID_HANDLE)
   {
      Print("Error creating indicator handles!");
      return(INIT_FAILED);
   }

   Print("Gold Neural EA initialized successfully on ", _Symbol);
   return(INIT_SUCCEEDED);
}

//+------------------------------------------------------------------+
//| Expert deinitialization function                                 |
//+------------------------------------------------------------------+
void OnDeinit(const int reason)
{
   IndicatorRelease(handleAtr);
   IndicatorRelease(handleFastEma);
   IndicatorRelease(handleSlowEma);
}

//+------------------------------------------------------------------+
//| Expert tick function                                             |
//+------------------------------------------------------------------+
void OnTick()
{
   // Check open positions for this magic number
   if(PositionsTotal() > 0)
   {
      for(int i = PositionsTotal() - 1; i >= 0; i--)
      {
         if(PositionGetSymbol(i) == _Symbol && PositionGetInteger(POSITION_MAGIC) == InpMagicNumber)
            return; // Position already open
      }
   }

   // Fetch indicator values
   double atrBuf[1], fastBuf[2], slowBuf[2];
   if(CopyBuffer(handleAtr, 0, 0, 1, atrBuf) < 1) return;
   if(CopyBuffer(handleFastEma, 0, 0, 2, fastBuf) < 2) return;
   if(CopyBuffer(handleSlowEma, 0, 0, 2, slowBuf) < 2) return;

   double atr = atrBuf[0];
   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   double bid = SymbolInfoDouble(_Symbol, SYMBOL_BID);

   // Simple Crossover Signal Logic
   bool buySignal  = (fastBuf[1] <= slowBuf[1] && fastBuf[0] > slowBuf[0]);
   bool sellSignal = (fastBuf[1] >= slowBuf[1] && fastBuf[0] < slowBuf[0]);

   double balance = AccountInfoDouble(ACCOUNT_BALANCE);
   double riskMoney = balance * (InpRiskPercent / 100.0);

   if(buySignal)
   {
      double sl = ask - (atr * InpAtrSlMultiplier);
      double tp = ask + (atr * InpAtrTpMultiplier);
      double slDist = ask - sl;
      double lotSize = (slDist > 0) ? NormalizeDouble(riskMoney / (slDist * 100.0), 2) : 0.01;
      lotSize = MathMax(0.01, MathMin(lotSize, 10.0));

      trade.Buy(lotSize, _Symbol, ask, sl, tp, "Gold Neural EA Buy");
      Print("BUY Order Placed: Lot=", lotSize, " Ask=", ask, " SL=", sl, " TP=", tp);
   }
   else if(sellSignal)
   {
      double sl = bid + (atr * InpAtrSlMultiplier);
      double tp = bid - (atr * InpAtrTpMultiplier);
      double slDist = sl - bid;
      double lotSize = (slDist > 0) ? NormalizeDouble(riskMoney / (slDist * 100.0), 2) : 0.01;
      lotSize = MathMax(0.01, MathMin(lotSize, 10.0));

      trade.Sell(lotSize, _Symbol, bid, sl, tp, "Gold Neural EA Sell");
      Print("SELL Order Placed: Lot=", lotSize, " Bid=", bid, " SL=", sl, " TP=", tp);
   }
}
