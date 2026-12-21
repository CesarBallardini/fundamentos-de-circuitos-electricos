function problema_de_practica_3_11()
  % Problema de práctica 3.11 (Alexander y Sadiku, 3.ª ed., sección 3.8, p. 107): una fuente de corriente controlada.
  % LCK en los nodos L y R de la figura 3.36, multiplicadas por 4 y por 2, con i1 = (vL − vR)/4.
  % Respuesta del libro: i1 = −0.4286 A, i2 = 2.286 A, i3 = 2 A.
  A = [7, -1;    % nodo L: (vL − 10)/2 + vL + 2 + (vL − vR)/4 = 0, por 4
       0, 1];    % nodo R: i1 + vR/2 = 2 + i1, por 2
  b = [12; 4];
  x = A \ b;
  vL = x(1); vR = x(2);
  printf('i1 = %.6g A\n', (vL - vR)/4);
  printf('i2 = %.6g A\n', vL/1);
  printf('i3 = %.6g A\n', vR/2);
end
