import matplotlib as mpl, matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if 'inter/Inter-' in f or 'InterDisplay' in f: fm.fontManager.addfont(f)
INK='#1f2430'; INK2='#5b6170'; INK3='#9aa0ab'; PANEL='#f6f3ed'; GRID='#ffffff'; RULE='#d9d3c7'
DS={'cdc_diabetes':('CDC Diabetes','#0a8f87','o'),'brfss_heart':('BRFSS Heart','#6c4fd8','s'),
    'sepsis_nor':('Sepsis Survival','#e05a2b','D'),'diabetes130':('Diabetes 130-US','#c9a000','^')}
SMALL={'nhanes1':('NHANES I','#1f2430','o'),'support2':('SUPPORT2','#5b6170','s'),'breast_cancer':('Breast Cancer','#8a8f99','D'),
       'heart_failure':('Heart Failure','#a8adb6','^'),'pima':('Pima Diabetes','#c3c7ce','v')}
TEAL='#0a8f87'; VERM='#e05a2b'; VIOL='#6c4fd8'; OCHRE='#c9a000'
mpl.rcParams.update({'font.family':'Inter','font.size':8.5,'axes.edgecolor':RULE,'axes.labelcolor':INK,'xtick.color':INK2,
 'ytick.color':INK2,'text.color':INK,'axes.titlesize':9.5,'axes.titleweight':'semibold','axes.titlelocation':'left',
 'axes.facecolor':PANEL,'axes.grid':True,'grid.color':GRID,'grid.linewidth':1.0,'axes.spines.top':False,'axes.spines.right':False,
 'axes.spines.left':False,'axes.spines.bottom':False,'xtick.major.size':0,'ytick.major.size':0,'xtick.minor.size':0,'ytick.minor.size':0,
 'legend.frameon':False,'savefig.dpi':400,'figure.dpi':110,'mathtext.fontset':'custom','mathtext.rm':'Inter','mathtext.it':'Inter:italic','mathtext.bf':'Inter:bold'})
def tag(ax,s,x=-0.02,y=1.06):
    ax.text(x,y,s,transform=ax.transAxes,ha='right',va='bottom',fontsize=9,fontweight='bold',color='white',
            bbox=dict(boxstyle='round,pad=0.28,rounding_size=0.35',fc=INK,ec='none'))
def head(ax,letter,text,y=1.035):
    ax.text(0,y,letter,transform=ax.transAxes,ha='left',va='bottom',fontsize=8.5,fontweight='bold',color='white',
            bbox=dict(boxstyle='round,pad=0.25,rounding_size=0.3',fc=INK,ec='none'))
    ax.text(0.075,y+0.004,text,transform=ax.transAxes,ha='left',va='bottom',fontsize=8.6,fontweight='semibold',color=INK)
