function problema_2_6()
  % Problema 2.6 (Alexander y Sadiku, 3.ª ed., sección 2.3): ramas y nodos de una estrella de seis puntas.
  % Figura 2.70: ocho nodos marcados; una rama por camino entre dos de ellos; l = b - n + 1.
  ramas = {'T' 'UL'; 'UL' 'L'; 'L' 'LL'; 'LL' 'LR'; 'LR' 'R'; 'R' 'UR'; 'UR' 'T';
           'L' 'UL'; 'UL' 'UR'; 'UR' 'R'; 'L' 'LL'; 'LL' 'B'; 'R' 'LR'; 'LR' 'B';
           'T' 'B'};
  n = numel(unique(ramas(:)));
  b = size(ramas, 1);
  printf('ramas = %.6g\n', b);
  printf('nodos = %.6g\n', n);
  printf('lazos independientes = %.6g\n', b - n + 1);
end
