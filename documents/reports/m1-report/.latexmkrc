# latexmk config: XeLaTeX, PDF into build/ (ignored by git)
$pdf_mode = 5;          # xelatex -> xdv -> pdf
$out_dir = 'build';
$aux_dir = 'build';
@default_files = ('main.tex');
$xelatex = 'xelatex -interaction=nonstopmode -file-line-error -synctex=1 %O %S';
