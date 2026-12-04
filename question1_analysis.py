"""Q1: Height and surface area versus heating load. Run: python question1_analysis.py"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind
from analysis_common import load_data, linear_fit, save_report, finish, RESULTS


def main():
    data=load_data()
    heights=sorted(data.X5.unique())
    if len(heights)!=2:
        raise ValueError('This analysis expects the two height groups in the UCI dataset.')
    summary=data.groupby('X5').Y1.agg(['count','mean','std']).reset_index()
    summary.columns=['height','count','mean_heating','sd_heating']
    summary.to_csv(RESULTS/'question1_height_summary.csv',index=False)
    grouped=data.groupby(['X5','X2']).Y1.agg(['count','mean','std']).reset_index()
    grouped.to_csv(RESULTS/'question1_surface_summary.csv',index=False)
    low=data.loc[data.X5==heights[0],'Y1']
    high=data.loc[data.X5==heights[1],'Y1']
    # Matches the proposal's exploratory test. Related simulated designs limit inference.
    test=ttest_ind(high,low,equal_var=False)
    area_sets=[set(data.loc[data.X5==h,'X2']) for h in heights]
    common=sorted(area_sets[0]&area_sets[1])
    fits=[]
    for h in heights:
        g=data[data.X5==h]
        m,_,_=linear_fit(g.X2,g.Y1)
        fits.append({'height':float(h),**m})
    pd.DataFrame(fits).to_csv(RESULTS/'question1_surface_fits.csv',index=False)
    difference=float(high.mean()-low.mean())
    metrics={'n':len(data),'height_summary':summary.to_dict('records'),
             'mean_difference_high_minus_low':difference,
             'percent_difference_relative_to_low':100*difference/low.mean(),
             'welch_t':float(test.statistic),'welch_p':float(test.pvalue),
             'overlapping_surface_areas':common,'within_height_fits':fits}
    lines=['QUESTION 1: Height, surface area, and heating load','='*70,
           f'Configurations analyzed: {len(data)}','',summary.to_string(index=False,float_format=lambda v:f'{v:.6f}'),
           '',f'Mean difference (higher minus lower): {difference:.6f}',
           f'Percent difference relative to lower group: {100*difference/low.mean():.2f}%',
           f'Exploratory Welch t: {test.statistic:.6f}',f'Exploratory p-value: {test.pvalue:.6e}',
           'H0: mean heating loads are equal. Ha: the means differ. Alpha = 0.05.',
           'Under independent-sample assumptions: reject H0.' if test.pvalue<0.05 else 'Under independent-sample assumptions: do not reject H0.',
           f'Shared surface-area values between height groups: {len(common)}','']
    for f in fits:
        lines.append(f"Height {f['height']:g}: slope={f['slope']:.6f}, R2={f['r_squared']:.6f}, RMSE={f['rmse']:.6f}")
    lines+=['','Conclusion: Higher-height configurations have higher average heating load.',
            'Height and surface area cannot be isolated at a common area in this dataset.',
            'Repeated building shapes violate simple independence assumptions.',
            'The t-test is exploratory, not evidence of an independent causal height effect.',
            'Loads and design-variable axes use the original dataset units.']
    save_report(1,lines,metrics)
    colors=['#24678d','#a44721']
    fig,ax=plt.subplots(1,2,figsize=(12,4.8),layout='constrained')
    ax[0].boxplot([low,high],patch_artist=True,
                   boxprops={'facecolor':'#e0eaf3'},medianprops={'color':'#a44721','linewidth':2})
    ax[0].set_xticks([1,2],[f'{h:g}' for h in heights])
    ax[0].set(title='Heating load by height',xlabel='Overall height (dataset units)',ylabel='Heating load (dataset units)')
    for h,c,f in zip(heights,colors,fits):
        g=data[data.X5==h]
        ax[1].scatter(g.X2,g.Y1,s=14,alpha=.3,color=c)
        m=g.groupby('X2').Y1.mean()
        ax[1].plot(m.index,m.values,'o-',color=c,label=f'Height {h:g}: group means')
    ax[1].set(title='Surface area within each height group',xlabel='Surface area (dataset units)',ylabel='Heating load (dataset units)')
    ax[1].legend(fontsize=9)
    for a in ax:a.grid(alpha=.2)
    finish(fig,'question1_plots.png')
    print('Saved Question 1 plots, report, metrics, and summary CSV files.')
    return metrics


if __name__=='__main__':main()
