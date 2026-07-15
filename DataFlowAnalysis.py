#!/usr/bin/env python
# coding: utf-8

import numpy as np

#--------------------------
#  Configuration
#--------------------------
returns = np.array([
    [2.5, -1.2, 3.8, 0.5, 2.1],   # Jan
    [1.8, 0.3, -0.5, 1.2, 1.5],   # Feb
    [-0.5, 2.1, 1.8, -0.8, 0.9],  # Mar
    [3.2, 1.5, 2.5, 1.8, 2.8],    # Apr
    [1.0, -0.5, 1.2, 2.5, 1.1],   # May
    [2.8, 1.8, -1.5, 0.3, 2.2],   # Jun
    [0.5, 2.5, 3.0, 1.5, 0.8],    # Jul
    [1.5, 0.8, 1.5, -0.5, 1.8],   # Aug
    [-1.0, 1.2, 0.5, 2.8, -0.3],  # Sep
    [2.0, -0.8, 2.8, 1.0, 2.5],   # Oct
    [1.2, 2.0, -0.3, 1.8, 1.0],   # Nov
    [3.5, 1.5, 2.0, 0.5, 3.2]     # Dec
])

# wallets names
portfolios = np.array(['Portfolio_A', 'Portfolio_B', 'Portfolio_C', 'Portfolio_D', 'Portfolio_E'])

# Risk-Free Rate
riskFreeRate = (1.5 / 100)

#--------------------------
#  Annual Average
#--------------------------
walletAnnualMean = np.mean(returns,axis=0,dtype=np.float32)

#--------------------------
#  Cumulative Return
#--------------------------
CumulativeReturn = np.cumsum(returns,axis=0,dtype=np.float32)

#--------------------------
#  Best and worst wallet Depend on Average
#--------------------------
bestWalletDependOnMean = np.argmax(walletAnnualMean)
worstWalletDependOnMean = np.argmin(walletAnnualMean)

#--------------------------
#  standard deviation for each wallet
#--------------------------
standardDeviation = np.std(returns, axis = 0,dtype = np.float32)

#--------------------------
#  Sharpe Ratio
#--------------------------

#  Sharpe Ratio = (Mean - Risk-Free Rate) / Standard Deviation
sharpRatioSubtraction = (walletAnnualMean - riskFreeRate)
sharpRatio = np.divide(sharpRatioSubtraction , standardDeviation ,out = np.full_like(sharpRatioSubtraction, np.nan), where=standardDeviation != 0 )
#--------------------------
#  Sort Walletes Depend on Sharpe Ratio
#--------------------------
sortWalletsDependOnSharpeRatio = np.argsort(sharpRatio)[::-1]

#--------------------------
#  Correlation
#--------------------------
correlation = np.corrcoef(returns,dtype = np.float32,rowvar=False)
correlationCopy = np.copy(correlation)
np.fill_diagonal(correlationCopy,-np.inf)
largest_index = np.argmax(correlationCopy)
row,col = np.unravel_index(largest_index,correlationCopy.shape)

#--------------------------
#  percentage of profitable months
#--------------------------
percentageOfProfitableMonths = np.sum(returns > 0 ,axis = 0,dtype = np.float32) / 12 * 100

print("FINAL SUMMARY")
print('*'*70)
print(f'{"Wallet names":<15} {portfolios}')
print(f'{"annual average for each wallet":<15} {walletAnnualMean}')
print(f'{"Cumulative Return for each wallet":<15} {CumulativeReturn}' )
print(f'{"best wallet":<15} {portfolios[bestWalletDependOnMean]}')
print(f'{"worst wallet":<15} {portfolios[worstWalletDependOnMean]}')
print(f'{"standard deviation for each wallet":<15} {standardDeviation}')
print(f'{"Sharpe Ratio  for each wallet":<15} {sharpRatio}')
print(f'{"Rearrange  Wallets Depend On Sharp Ration":<15} {portfolios[sortWalletsDependOnSharpeRatio]}')
print(f'{"there is strong relation betweem two wallets ":<15} {portfolios[row] :<15} , {portfolios[col]}')
print(f'{"percentage of profitable months":<15} {percentageOfProfitableMonths}')

