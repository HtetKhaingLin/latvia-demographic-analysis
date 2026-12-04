"""Redraw report-derived data. This does not reconstruct the original life table/projection calculations."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'data'; OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
BG='#F7F5F0'; INK='#142D3A'; MUTED='#53636B'; RED='#9E3445'; TEAL='#197C80'; GRID='#D7DDD8'; BLUE='#345D79'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13,'axes.labelcolor':MUTED,'xtick.color':MUTED,'ytick.color':MUTED,'axes.edgecolor':GRID,'text.color':INK,'axes.facecolor':BG,'figure.facecolor':BG})
def base(kicker,title,subtitle,foot):
 f=plt.figure(figsize=(8,10),dpi=135,facecolor=BG)
 f.add_artist(Rectangle((.07,.945),.1,.008,transform=f.transFigure,color=RED,linewidth=0))
 f.text(.07,.914,kicker.upper(),fontsize=11,fontweight='bold',color=RED)
 f.text(.07,.885,title,fontsize=29,fontweight='bold',va='top',linespacing=1.12)
 f.text(.07,.775,subtitle,fontsize=13,color=MUTED,va='top',linespacing=1.45)
 f.add_artist(Line2D([.07,.93],[.094,.094],transform=f.transFigure,color=GRID,lw=1))
 f.text(.07,.069,foot,fontsize=9.0,color=MUTED,va='top',linespacing=1.4)
 f.text(.07,.028,'HTET KHAING LIN  •  ECONOMIC DATA ANALYSIS  /  VŠE',fontsize=8.5,color=MUTED,fontweight='bold')
 return f
def note(f,headline,body):
 f.text(.07,.205,headline,fontsize=16,fontweight='bold',va='top')
 f.text(.07,.169,body,fontsize=11.5,color=MUTED,va='top',linespacing=1.45)
def clean(ax,axis='x'):
 for s in ax.spines.values(): s.set_visible(False)
 ax.tick_params(length=0,pad=7); ax.grid(axis=axis,color=GRID,lw=.75); ax.set_axisbelow(True)
def save(f,name):
 f.savefig(OUT/name,dpi=135,facecolor=BG); plt.close(f)
# Population balance
f=base('Latvia / 2023','A shrinking population','Deaths outnumbered births almost two to one.\nPositive net migration softened the decline.','Source: Eurostat, as reported in the Latvia 2023 assignment, pp. 4, 7.')
f.text(.07,.69,'1.88 million',fontsize=38,fontweight='bold'); f.text(.07,.653,'mid-year population',fontsize=13,color=MUTED)
ax=f.add_axes([.29,.34,.61,.26]); labels=['Live births','Deaths','Immigration','Emigration']; v=[14490,28031,18710,16295]; yy=np.arange(4); ax.barh(yy,v,color=[TEAL,RED,TEAL,RED],height=.56); ax.set_yticks(yy,labels); ax.invert_yaxis(); ax.set_xlim(0,32500); ax.set_xticks([]); clean(ax); ax.grid(False)
for i,x in enumerate(v): ax.text(x+600,i,f'{x:,}',va='center',fontsize=12,fontweight='bold')
f.text(.07,.287,'−13,541',fontsize=24,fontweight='bold',color=RED); f.text(.07,.252,'natural change',fontsize=11,color=MUTED)
f.text(.54,.287,'+2,415',fontsize=24,fontweight='bold',color=TEAL); f.text(.54,.252,'net migration',fontsize=11,color=MUTED)
note(f,'−11,126 people','Net change from births, deaths and migration (−0.59%).\nPopulation stock totals differ by 10 people; see repository notes.')
save(f,'population-change.png')
# Pyramid
f=base('Population structure / 2023','What the age pyramid\nreveals','A narrow younger base and larger middle-aged cohorts\nshow the structure of an ageing population.','Source: Eurostat; report Figure 3 (cached chart values). Age 101+ omitted.')
p=pd.read_csv(D/'population_pyramid_2023.csv'); p=p.iloc[:101]; a=np.arange(len(p)); ax=f.add_axes([.13,.27,.76,.43]); ax.barh(a,-p.male,height=1,color=BLUE,label='Male'); ax.barh(a,p.female,height=1,color=RED,label='Female'); ax.set_ylim(-.5,100.5); ax.set_xlim(-18000,18000); ax.set_yticks(range(0,101,20)); ax.set_xticks([-15000,-10000,-5000,0,5000,10000,15000]); ax.xaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{abs(x)/1000:g}k' if x else '0')); ax.axvline(0,color=BG,lw=1); clean(ax); ax.set_ylabel('Age'); ax.legend(loc='upper left',frameon=False,ncol=2,fontsize=12); ax.set_xlabel('People at mid-year',labelpad=8)
note(f,'21.2% aged 65 or older','More than one in five inhabitants were aged 65+.\nThe shape also reveals a female majority at older ages.')
save(f,'population-pyramid.png')
# Fertility
f=base('Fertility / 2023','When are children\nbeing born?','Age-specific fertility rates reveal how childbearing\nis concentrated in the late twenties and early thirties.','Source: Eurostat; report Figure 4 and p. 9. Rates for single ages 15–49.')
p=pd.read_csv(D/'fertility_by_age.csv').iloc[1:-1]; x=p.age_group.astype(int); y=p.births_per_1000_women; ax=f.add_axes([.13,.30,.78,.39]); ax.fill_between(x,y,0,color=TEAL,alpha=.12); ax.plot(x,y,color=TEAL,lw=3); ax.scatter([30],[float(y[x==30].iloc[0])],s=65,color=RED,zorder=4); ax.annotate(f'Age 30: {float(y[x==30].iloc[0]):.1f}',xy=(30,float(y[x==30].iloc[0])),xytext=(34,137),fontsize=12,color=RED,arrowprops={'arrowstyle':'-','color':RED}); ax.set_ylim(0,155); ax.set_xlim(15,49); ax.set_xticks([15,20,25,30,35,40,45]); ax.set_yticks([0,40,80,120]); ax.set_xlabel('Age of mother'); ax.set_ylabel('Births per 1,000 women'); clean(ax,'y')
note(f,'1.55 children per woman','Total fertility was below the approximate replacement\nlevel of 2.1 children per woman.')
save(f,'fertility.png')
# Survival
f=base('Life table analysis / 2023','A ten-year gap\nin life expectancy','Period life tables show how different mortality patterns\nshape survival for men and women.','Source: Eurostat; report Figure 10 and Figure 12. Hypothetical cohorts of 100,000.')
p=pd.read_csv(D/'life_table_chart_values.csv'); ax=f.add_axes([.13,.31,.78,.39]); ax.plot(p.age_index,p.male_survivors,color=BLUE,lw=3,label='Male'); ax.plot(p.age_index,p.female_survivors,color=RED,lw=3,label='Female'); ax.set_xlim(0,100); ax.set_ylim(0,105000); ax.set_yticks([0,25000,50000,75000,100000]); ax.yaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x/1000:g}k')); ax.set_xlabel('Age (years)'); ax.set_ylabel('Survivors'); clean(ax,'y'); ax.legend(frameon=False,loc='lower left')
f.text(.07,.21,'70.1 years',fontsize=23,fontweight='bold',color=BLUE); f.text(.54,.21,'80.1 years',fontsize=23,fontweight='bold',color=RED); f.text(.07,.176,'Male life expectancy at birth',fontsize=10,color=MUTED); f.text(.54,.176,'Female life expectancy at birth',fontsize=10,color=MUTED)
f.text(.07,.132,'Period estimates, not predictions of individual lifespans.',fontsize=11,color=MUTED)
save(f,'life-expectancy.png')
# projection: plot projected data only due baseline issue
f=base('Population projection / 2028','A look five years ahead','The cohort-component scenario illustrates how the\npopulation structure could evolve as cohorts age.','Source: report Figure 13, projected chart series. Sex labels inferred from bar signs.\nConditional scenario; original calculation workbook was not supplied.')
p=pd.read_csv(D/'projection_chart_values.csv'); a=p.age_index; ax=f.add_axes([.13,.28,.76,.42]); ax.barh(a,-p.male_2028,height=1,color=BLUE,label='Male'); ax.barh(a,p.female_2028,height=1,color=RED,label='Female'); ax.set_ylim(-.5,100.5); ax.set_xlim(-18000,18000); ax.set_xticks([-15000,-10000,-5000,0,5000,10000,15000]); ax.xaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{abs(x)/1000:g}k' if x else '0')); ax.set_yticks(range(0,101,20)); ax.set_ylabel('Age index'); ax.set_xlabel('Projected people'); ax.axvline(0,color=BG,lw=1); clean(ax); ax.legend(frameon=False,loc='upper left',ncol=2)
note(f,'Ageing remains a structural challenge','Under the assignment’s assumptions, older cohorts become\nmore prominent. This is a scenario, not a certain forecast.')
save(f,'population-projection.png')
