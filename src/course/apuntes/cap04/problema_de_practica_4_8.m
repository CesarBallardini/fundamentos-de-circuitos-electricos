function problema_de_practica_4_8()
  % Problema de práctica 4.8 (Alexander y Sadiku, 3.ª ed., sección 4.5, p. 142): equivalente de Thevenin y una carga.
  % RTh = (6 + 6) ∥ 4; VTh por análisis nodal en m y a con los terminales abiertos; I = VTh/(RTh + 1).
  % Respuesta del libro: VTh = 6 V, RTh = 3 Ω, I = 1.5 A.
  r_th = 1 / (1/(6 + 6) + 1/4);
  G = [1/6 + 1/6, -1/6;        % nodo m: (vm − 12)/6 + (vm − va)/6 = 2
       -1/6,      1/6 + 1/4];  % nodo a: (va − vm)/6 + va/4 = 0
  x = G \ [12/6 + 2; 0];
  printf('VTh = %.6g V\n', x(2));
  printf('RTh = %.6g Ω\n', r_th);
  printf('I = %.6g A\n', x(2) / (r_th + 1));
end
