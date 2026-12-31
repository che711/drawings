# The drawing with the overall dimensions for ../README.md, writes build/dimensions.html
import figs as F
F.LANG='en'; open('build/dimensions.html','w').write('<meta charset=utf-8><style>body{margin:0;background:#fff;font-family:"Noto Sans"}svg{display:block;width:1000px;margin:10px}</style>'+F.fig_dims())
