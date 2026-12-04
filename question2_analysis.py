"""Q2: Glazing and orientation versus cooling load. Run: python question2_analysis.py"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from analysis_common import load_data, linear_fit, save_report, finish, RESULTS


def main():
    data=load_data()
    summary=data.groupby(['X6','X7']).Y2.agg(['count','mean','std']).reset_index()
    summary.columns=['orientation_code','glazing_area','count','mean_cooling','sd_cooling']
    summary.to_csv(RESULTS/'question2_group_summary.csv',index=False)
    models=[]
    predictions=[]
    for orientation,g in data.groupby('X6'):
        m,fitted,residuals=linear_fit(g.X7,g.Y2)
        models.append({'orientation_code':int(orientation),'n':len(g),**m})
        predictions.append(pd.DataFrame({'row':g.index,'orientation_code':orientation,
            'glazing_area':g.X7,'cooling_load':g.Y2,'fitted':fitted,'residual':residuals}))
    models_df=pd.DataFrame(models)
    models_df.to_csv(RESULTS/'question2_fits.csv',index=False)
    pd.concat(predictions).to_csv(RESULTS/'question2_predictions.csv',index=False)
    means=summary.pivot(index='glazing_area',columns='orientation_code',values='mean_cooling')
    increase={str(int(o)):float(means[o].iloc[-1]-means[o].iloc[0]) for o in means.columns}
    spread=(means.max(axis=1)-means.min(axis=1))
    metrics={'n':len(data),'fits':models,'mean_increase_min_to_max_glazing':increase,
             'orientation_spread_at_each_glazing':{str(k):float(v) for k,v in spread.items()},
             'group_summary':summary.to_dict('records')}
    lines=['QUESTION 2: Glazing, orientation, and cooling load','='*70,
        f'Configurations analyzed: {len(data)}','Mean cooling load by glazing area and orientation code:',
        means.to_string(float_format=lambda v:f'{v:.6f}'),'','Linear models: cooling = slope * glazing + intercept',
        models_df.to_string(index=False,float_format=lambda v:f'{v:.6f}'),'']
    for o,diff in increase.items():lines.append(f'Orientation {o}: mean increase from glazing 0.00 to 0.40 = {diff:.6f}')
    lines+=['','Conclusion: Mean cooling load increases with glazing in every orientation.',
        'Orientation differences in group means are smaller than the glazing change.',
        'Glazing alone explains only a small share of individual cooling-load variation.',
        'Group means average over other designs and glazing distributions.',
        'No claim of a causal effect or a statistically significant orientation interaction.',
        'Orientation uses source category codes. Glazing uses the source area fraction.',
        'Cooling load uses original dataset units.']
    save_report(2,lines,metrics)
    colors=['#24678d','#a44721','#547a42','#80669c']
    fig,ax=plt.subplots(1,2,figsize=(12,4.8),layout='constrained')
    for (o,c) in zip(means.columns,colors):
        ax[0].plot(means.index,means[o],'o-',color=c,label=f'Orientation {o}')
        g=data[data.X6==o];m=next(f for f in models if f['orientation_code']==o)
        ax[1].scatter(g.X7,g.Y2,s=12,alpha=.12,color=c)
        xs=np.linspace(g.X7.min(),g.X7.max(),100)
        ax[1].plot(xs,m['slope']*xs+m['intercept'],color=c,label=f'Orientation {o}')
    ax[0].set(title='Mean cooling load by glazing and orientation',xlabel='Glazing area (fraction)',ylabel='Mean cooling load (dataset units)')
    ax[1].set(title='Individual loads and fitted lines',xlabel='Glazing area (fraction)',ylabel='Cooling load (dataset units)')
    for a in ax:a.legend(fontsize=9);a.grid(alpha=.2);a.set_xticks(means.index)
    finish(fig,'question2_plots.png')
    fig,ax=plt.subplots(1,2,figsize=(12,4.5),layout='constrained')
    for o,c in zip(means.columns,colors):
        g=pd.concat(predictions);g=g[g.orientation_code==o]
        ax[0].scatter(g.fitted,g.residual,s=12,alpha=.25,color=c,label=f'Orientation {o}')
    ax[0].axhline(0,color='black',linewidth=1)
    ax[0].set(title='Residuals from the glazing-only fits',xlabel='Fitted cooling load (dataset units)',ylabel='Residual (dataset units)')
    ax[0].legend(fontsize=9)
    for o,c in zip(means.columns,colors):
        vals=data.loc[data.X6==o,'Y2'];ax[1].hist(vals,bins=18,histtype='step',color=c,label=f'Orientation {o}')
    ax[1].set(title='Cooling load distributions',xlabel='Cooling load (dataset units)',ylabel='Count')
    ax[1].legend(fontsize=9)
    for a in ax:a.grid(alpha=.2)
    finish(fig,'question2_diagnostics.png')
    print('Saved Question 2 plots, diagnostics, report, metrics, and CSV files.')
    return metrics


if __name__=='__main__':main()
