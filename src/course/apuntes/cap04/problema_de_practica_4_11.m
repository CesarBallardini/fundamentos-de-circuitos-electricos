function problema_de_practica_4_11()
  % Problema de práctica 4.11 (Alexander y Sadiku, 3.ª ed., sección 4.6, p. 147): equivalente de Norton.
  % RN = (3 + 3) ∥ 6; IN con a-b en corto; VTh con los terminales abiertos (figura 4.42).
  % Respuesta del libro: RN = 4 Ω (errata: es 3 Ω), IN = 4.5 A.
  r_n = 1 / (1/(3 + 3) + 1/6);
  vm_cc = (15/3 + 4) / (1/3 + 1/3);
  G = [1/3 + 1/3, -1/3;        % nodo m: (vm − 15)/3 + (vm − va)/3 = 4
       -1/3,      1/3 + 1/6];  % nodo a: (va − vm)/3 + va/6 = 0
  x = G \ [15/3 + 4; 0];
  printf('RN = %.6g Ω\n', r_n);
  printf('IN = %.6g A\n', vm_cc / 3);
  printf('VTh = %.6g V\n', x(2));
end
