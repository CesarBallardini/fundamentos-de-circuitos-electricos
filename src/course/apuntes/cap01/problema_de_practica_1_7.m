function problema_de_practica_1_7()
  % Problema de práctica 1.7 (Alexander y Sadiku, 3.ª ed., sección 1.6, p. 17): potencia de cada elemento.
  % Figura 1.16; elementos 1 y 4 modelados como fuentes de corriente de 8 A y 5 A. Incógnitas [vl; vm; iH].
  % Respuesta del libro: p1 = -40 W, p2 = 16 W, p3 = 9 W, p4 = 15 W. La suma de las potencias es cero.
  i1 = 8; ictrl = 5;   % A: corriente del elemento 1 y corriente de control I (elemento 4)
  A = [0,  0, 1;    % nodo m: llegan 8 A por la fuente de 2 V; salen iH e I
       1, -1, 0;    % fuente de 2 V: vl - vm = 2
       0,  1, 0];   % fuente controlada: vm = 0.6 I
  b = [i1 - ictrl; 2; 0.6 * ictrl];
  x = A \ b;
  vl = x(1); vm = x(2); iH = x(3);
  P = [-vl*i1, (vl - vm)*i1, vm*iH, vm*ictrl];   % elemento 1, fuente de 2 V, fuente 0.6I, elemento 4
  suma = round(sum(P)*1e9)/1e9 + 0;              % sin el ruido de redondeo (ni -0)
  printf('p1 = %.6g W\n', P(1));
  printf('p2 = %.6g W\n', P(2));
  printf('p3 = %.6g W\n', P(3));
  printf('p4 = %.6g W\n', P(4));
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
