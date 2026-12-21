function problema_de_practica_3_5()
  % Problema de práctica 3.5 (Alexander y Sadiku, 3.ª ed., sección 3.4, p. 96): dos mallas con dos fuentes.
  % LTK en las mallas 1 y 2 de la figura 3.19, con corrientes horarias, dividida por 6 y por 4.
  % Respuesta del libro: i1 = 2/3 A, i2 = 0 A.
  A = [3,  -2;    % malla 1: −12 + 2i1 + 12(i1 − i2) + 4i1 = 0, dividida por 6
       -3, 6];    % malla 2: 9i2 + 8 + 3i2 + 12(i2 − i1) = 0, dividida por 4
  b = [2; -2];
  x = A \ b;
  printf('i1 = %.6g A\n', x(1));
  printf('i2 = %.6g A\n', x(2));
end
