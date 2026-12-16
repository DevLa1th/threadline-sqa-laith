import zipfile,glob,os,sys
out='dist/docs/'+(sys.argv[1] if len(sys.argv)>1 else 'Threadline_SAD_Document-02_Diagram-Source.zip')
fig={6:1,8:2,9:3,11:4,12:5,13:6,14:7,15:8}
if 'Laith' in out: fig={6:1,8:2,13:3,11:4,14:5}  # his individual document
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    z.write('docs/diagrams/src/_style2.iuml','source/_style2.iuml')
    txt=['Phase 2 design - diagram source and rendered images','PlantUML (*.puml, with the shared style _style2.iuml)'+('' if 'Laith' in out else '; wireframes in HTML'),'']
    for d,f in fig.items():
        for q in glob.glob(f'docs/diagrams/src/D{d:02d}-*')+glob.glob(f'docs/diagrams/out/D{d:02d}-*.png'):
            n=os.path.basename(q); z.write(q,('images/' if n.endswith('.png') else 'source/')+n)
            if not n.endswith('.png'): txt.append(f'Figure {f}: {n}')
    z.writestr('README.txt','\n'.join(txt)+'\n'); print(len(z.namelist()),'files'); print('\n'.join(z.namelist()))
